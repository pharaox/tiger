#!/usr/bin/env python3
"""Cross-check tiger's CK3 tables against the script docs, to find update gaps that a vanilla run can't show.

Usage: check_tables.py CHECK --old OLD_LOGS --new NEW_LOGS [options]

OLD_LOGS and NEW_LOGS are folders with the script docs (triggers.log, effects.log, event_targets.log,
on_actions.log, modifiers.log) and data_types/ of the old and the new game version. Run it from the
tiger root, or pass --repo. By default the checks cover only the docs entries that are new or changed
in the new version; --all checks every entry. Each line of output is something to look at, not
necessarily a bug: some entries are special cases.

Checks:
  traits    Each trigger's argument type against its `Traits:` and `Supported Targets:` lines.
  removed   Each name the new docs dropped, searched in all of src/: occurrences not marked removed.
  params    The fields that each entry's docs show, against the fields its validator takes.
  calls     The `name(arg)` forms the docs show, against TRIGGER_COMPLEX.
  todos     `TODO: <version>` markers whose item tiger loads now; `UncheckedTodo` entries added since
            --base (a revision of the --repo checkout); key lookup datafunctions whose argument is
            still `DType(Unknown)` (new since --base; --all adds the older ones).
  markers   `LAST UPDATED` markers below --version, with whether the source they name changed
            (needs --game, --old-tag, --new-tag for sources in the game files).
  all       All of the above.
"""
import argparse, os, re, subprocess
from collections import OrderedDict, defaultdict

# ---------------------------------------------------------------- docs

SEP = re.compile(r"^-{10,}\s*$")
ITER_PREFIX = re.compile(r"^(every|random|ordered|any)_")


def blocks(text):
    cur = []
    for line in text.splitlines():
        if SEP.match(line):
            yield cur
            cur = []
        else:
            cur.append(line.rstrip())
    yield cur


def strip_blank(lines):
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def parse_script(path):
    d = OrderedDict()
    for b in blocks(read(path)):
        b = strip_blank(b)
        if b and not b[0].endswith("Documentation:"):
            d.setdefault(b[0].split(" - ")[0].strip(), b)
    return d


def parse_on_actions(path):
    d = OrderedDict()
    for b in blocks(read(path)):
        b = strip_blank(b)
        if b and not b[0].endswith("Documentation:"):
            d.setdefault(b[0].rstrip(":").strip(), b)
    return d


def parse_modifiers(path):
    d = OrderedDict()
    cur = None
    for line in read(path).splitlines():
        if line.startswith("Tag: "):
            cur = []
            d.setdefault(line[5:].strip(), cur)
        if cur is not None and line.strip():
            cur.append(line.rstrip())
    return d


def load_docs(folder):
    eff = parse_script(os.path.join(folder, "effects.log"))
    trg = parse_script(os.path.join(folder, "triggers.log"))
    docs = {
        "triggers": OrderedDict((k, v) for k, v in trg.items() if not k.startswith("any_")),
        "effects": OrderedDict((k, v) for k, v in eff.items() if not ITER_PREFIX.match(k)),
        "iterators": OrderedDict(),
        "event_targets": parse_script(os.path.join(folder, "event_targets.log")),
        "on_actions": parse_on_actions(os.path.join(folder, "on_actions.log")),
        "modifiers": parse_modifiers(os.path.join(folder, "modifiers.log")),
    }
    # Iterators by base name; keep the text of every form, the `every_` one first.
    forms = defaultdict(list)
    for k, v in list(eff.items()) + list(trg.items()):
        if ITER_PREFIX.match(k):
            forms[ITER_PREFIX.sub("", k)].append((not k.startswith("every_"), k, v))
    for base in sorted(forms):
        lines = []
        for _, _, v in sorted(forms[base]):
            lines += v
        docs["iterators"][base] = lines
    return docs


def changed_names(old, new, kind, everything):
    """Names of `kind` in the new docs that are new or whose text changed."""
    o, n = old[kind], new[kind]
    if everything:
        return list(n)
    norm = lambda lines: " ".join(" ".join(lines).split())
    return [k for k in n if k not in o or norm(o[k]) != norm(n[k])]


def doc_line(lines, prefix):
    return next((l[len(prefix):].strip() for l in lines if l.startswith(prefix)), None)


CAMEL_SPECIAL = {"ghw": "GreatHolyWar", "story": "StoryCycle", "boolean": "Bool", "dynasty_house": "DynastyHouse"}


def camel(s):
    s = s.strip()
    return CAMEL_SPECIAL.get(s, "".join(p.capitalize() for p in s.split("_")))


# ---------------------------------------------------------------- rust tables

def scan_strings_comments(src, i):
    """If src[i] starts a string or comment, return the index after it, else None."""
    if src.startswith("//", i):
        j = src.find("\n", i)
        return len(src) if j < 0 else j
    if src[i] == '"':
        j = i + 1
        while j < len(src) and src[j] != '"':
            j += 2 if src[j] == "\\" else 1
        return j + 1
    return None


def split_top(text, sep=","):
    parts, depth, cur, i = [], 0, [], 0
    while i < len(text):
        j = scan_strings_comments(text, i)
        if j is not None:
            if not text.startswith("//", i):
                cur.append(text[i:j])
            i = j
            continue
        c = text[i]
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        if c == sep and depth == 0:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(c)
        i += 1
    if "".join(cur).strip():
        parts.append("".join(cur).strip())
    return parts


def table(src, name):
    """Entries of `const NAME ... = &[ (..), ... ]` as (line, [fields]), comments dropped."""
    m = re.search(r"\b(?:const|static)\s+" + name + r"\b", src)
    if not m:
        return []
    eq = src.index("=", m.end())
    start = src.index("&[", eq) + 1
    out, depth, i, tup = [], 0, start, None
    while i < len(src):
        j = scan_strings_comments(src, i)
        if j is not None:
            i = j
            continue
        c = src[i]
        if c in "([{":
            depth += 1
            if c == "(" and depth == 2:
                tup = i
        elif c in ")]}":
            depth -= 1
            if c == ")" and depth == 1 and tup is not None:
                out.append((src.count("\n", 0, tup) + 1, split_top(src[tup + 1:i])))
                tup = None
            if depth == 0:
                break
        i += 1
    return out


def unquote(s):
    return s[1:-1] if s.startswith('"') and s.endswith('"') else s


class Repo:
    def __init__(self, root):
        self.root = root
        self.files = {}
        other_games = {"vic3", "imperator", "eu5", "hoi4"}
        for top in ("src",):
            for d, dirs, fs in os.walk(os.path.join(root, top)):
                dirs[:] = [x for x in dirs if x not in other_games]
                for f in fs:
                    if f.endswith(".rs"):
                        p = os.path.join(d, f)
                        self.files[os.path.relpath(p, root)] = read(p)

    def src(self, rel):
        return self.files[rel]

    def tab(self, rel, name):
        return {unquote(f[1]): (line, f) for line, f in table(self.src(rel), name) if len(f) > 1}

    def generated(self, rel, name):
        """Regexes for the generated names that the doc comment above a table lists, e.g. `<lifestyle>_xp`."""
        s = self.src(rel)
        m = re.search(r"\b(?:const|static)\s+" + name + r"\b", s)
        doc = []
        for line in reversed(s[:m.start()].splitlines()):
            if not line.strip().startswith("//"):
                break
            doc.append(line)
        pats = re.findall(r"`([^`]*<\w+>[^`]*)`", "\n".join(doc))
        out = [re.compile("^" + re.sub(r"<\w+>", r"\\w+", p.replace("$", "")) + "$") for p in pats]
        # and the prefixes and suffixes that the lookup function before the table strips
        for kind, affix in re.findall(r"strip_(prefix|suffix)\(\"(\w+)\"\)", s[:m.start()]):
            out.append(re.compile("^" + affix + r"\w+$" if kind == "prefix" else r"^\w+" + affix + "$"))
        return out

    def comment_above(self, rel, line):
        lines = self.src(rel).splitlines()
        k = line - 2
        out = []
        while k >= 0 and lines[k].strip().startswith("//"):
            out.append(lines[k].strip())
            k -= 1
        return " ".join(reversed(out))

    def fn_body(self, fname):
        for rel, s in self.files.items():
            m = re.search(r"\bfn " + re.escape(fname) + r"\s*[(<]", s)
            if m:
                i = j = s.index("{", m.end())
                depth = 0
                while j < len(s):
                    k = scan_strings_comments(s, j)
                    if k is not None and s.startswith("//", j):
                        j = k
                        continue
                    if s[j] == "{":
                        depth += 1
                    elif s[j] == "}":
                        depth -= 1
                        if depth == 0:
                            return rel, s.count("\n", 0, m.start()) + 1, s[i:j]
                    j = k if k is not None else j + 1
        return None, None, ""


def items_enum(root):
    s = read(os.path.join(root, "tiger-tables/src/item.rs"))
    e = s.index("pub enum Item")
    body = s[e:s.index("\n}\n", e)]
    out = set()
    for cfg, name in re.findall(r"^\s*(#\[cfg\([^\]]*\)\]\s*)?([A-Z]\w*)\s*,", body, re.M):
        if not cfg or '"ck3"' in cfg:
            out.add(name)
    return out


def loc(rel, line):
    return f"{rel}:{line}"


# ---------------------------------------------------------------- traits

def expected_trigger(lines):
    traits = doc_line(lines, "Traits:")
    targets = doc_line(lines, "Supported Targets:")
    if traits is None:
        return None, None
    if re.fullmatch(r"<, <=, =,( !=,)? >, >= valid date", traits):
        return "date", None
    if re.fullmatch(r"<, <=, =,( !=,)? >, >=", traits):
        return "compare", None
    if traits == "yes/no":
        return "bool", None
    if "Database key" in traits:
        return ("key+scope", camel(targets.split(",")[0])) if targets else ("key", None)
    if traits.startswith("Valid DLCs") or traits.startswith("Valid Features"):
        return "key", None
    m = re.fullmatch(r"(?:\w+ target )?(\w+) (?:scope|target)", traits)
    if m:
        return "scope", camel(m.group(1))
    if re.fullmatch(r"\w+(, \w+)+", traits):
        return "choice", None
    return None, None


ACCEPT = {
    "date": {"CompareDate"},
    "compare": {"CompareValue", "CompareValueWarnEq", "CompareChoice", "CompareChoiceOrNumber",
                "BlockOrCompareValue", "ItemOrCompareValue"},
    "bool": {"Boolean"},
    "key+scope": {"ScopeOrItem"},
    "key": {"Item", "ItemOrBlock", "ItemOrCompareValue", "Choice"},
    "scope": {"Scope", "ScopeOkThis", "ScopeOrBlock"},
    "choice": {"Choice", "CompareChoice"},
}


def check_traits(a, old, new, repo):
    rel = "src/ck3/tables/triggers.rs"
    trig = repo.tab(rel, "TRIGGER")
    cplx = repo.tab(rel, "TRIGGER_COMPLEX")
    generated = repo.generated(rel, "TRIGGER")
    print("## traits: trigger argument types against the docs' Traits and Supported Targets lines")
    n = 0
    for name in changed_names(old, new, "triggers", a.all):
        exp, scope = expected_trigger(new["triggers"][name])
        if name not in trig:
            if name not in cplx and not any(g.match(name) for g in generated):
                print(f"MISSING  {name}: in the docs but not in TRIGGER or TRIGGER_COMPLEX")
                n += 1
            continue
        line, f = trig[name]
        value = f[2]
        variant = re.match(r"\w+", value).group(0)
        note = " [TODO]" if "TODO" in repo.comment_above(rel, line) else ""
        if exp is None:
            continue
        if variant == "Block" and any(v + "(" in value or v + ")" in value or value.count(v) for v in ACCEPT[exp]):
            continue  # the docs describe the block's main field
        if variant not in ACCEPT[exp]:
            traits = doc_line(new["triggers"][name], "Traits:")
            targets = doc_line(new["triggers"][name], "Supported Targets:")
            print(f"TYPE     {loc(rel, line)} {name}: docs `{traits}`" + (f" / targets `{targets}`" if targets else "")
                  + f"; tiger {value}{note}")
            n += 1
        elif scope and scope not in re.findall(r"Scopes::(\w+)", value) and "all" not in value:
            print(f"SCOPE    {loc(rel, line)} {name}: docs {scope}; tiger {value}{note}")
            n += 1
    print(f"({n} to look at)\n")


# ---------------------------------------------------------------- removed

KIND_FILE = {
    "triggers": "src/ck3/tables/triggers.rs",
    "effects": "src/ck3/tables/effects.rs",
    "iterators": "src/ck3/tables/iterators.rs",
    "event_targets": "src/ck3/tables/targets.rs",
    "modifiers": "src/ck3/tables/modifs.rs",
    "on_actions": "src/ck3/tables/on_action.rs",
}


def enclosing(src, pos):
    decls = list(re.finditer(r"^\s*(?:pub(?:\([\w:]+\))?\s+)?(?:const|static|fn)\s+(\w+)", src[:pos], re.M))
    return decls[-1].group(1) if decls else "?"


def check_removed(a, old, new, repo):
    print("## removed: names the new docs dropped, still in tiger without a removal mark")
    n = 0
    newnames = {k: set(v) for k, v in new.items()}
    for kind in KIND_FILE:
        gone = [k for k in old[kind] if k not in new[kind]]
        for name in gone:
            still = [k for k in newnames if name in newnames[k]]
            hits = []
            if kind == "on_actions":
                pats = [re.compile(r"^\s*" + re.escape(name) + r"\s*=", re.M), re.compile(r'"' + re.escape(name) + r'"')]
            else:
                pats = [re.compile(r'"' + re.escape(name) + r'"')]
            for rel, s in repo.files.items():
                if any(KIND_FILE[k] == rel for k in still):
                    continue
                for p in pats:
                    for m in p.finditer(s):
                        line_start = s.rfind("\n", 0, m.start()) + 1
                        tail = s[line_start:line_start + 400]
                        end = tail.find("),\n")
                        context = tail[: end if end >= 0 else 200]
                        decl = enclosing(s, m.start())
                        if "REMOVED" in decl.upper() or "Removed(" in context or "removed in" in context:
                            continue
                        hits.append((rel, s.count("\n", 0, m.start()) + 1, decl))
            for rel, line, decl in sorted(set(hits)):
                extra = f" (still in the new docs as {', '.join(still)})" if still else ""
                print(f"{kind[:-1]:12} {loc(rel, line)} {name} in {decl}{extra}")
                n += 1
    # Older removal messages that name a successor which is gone now too.
    gone_all = {k for kind in KIND_FILE for k in old[kind] if k not in new[kind]
                and not any(k in new[other] for other in KIND_FILE)}
    for rel, s in sorted(repo.files.items()):
        for m in re.finditer(r'Removed\(\s*"([\d.]+)",\s*"((?:[^"\\]|\\.)*)"', s):
            ver, msg = m.groups()
            if ver.startswith(a.version) or "removed in" in msg:
                continue
            named = [w for w in re.findall(r"[a-z_][a-z0-9_]+", msg) if w in gone_all]
            if named:
                print(f"message      {loc(rel, s.count(chr(10), 0, m.start()) + 1)} Removed({ver}) names {', '.join(named)}, "
                      f"which the new docs dropped too")
                n += 1
    print(f"({n} to look at)\n")


# ---------------------------------------------------------------- params

FIELD_CALL = re.compile(
    r"\.(?!advice_field|replaced_field|ban_field)(?:\w*field\w*|has_key|get_key|get_keys|exclusive_fields)\("
    r"\s*(&\[[^\]]*\]|\"[^\"]*\")")
DURATION_HELPERS = ("validate_optional_duration", "validate_mandatory_duration", "validate_duration",
                    "validate_optional_duration_int")
ITER_STANDARD = {"limit", "alternative_limit", "order_by", "position", "min", "max", "check_range_bounds",
                 "weight", "even_if_dead", "only_if_dead", "type"}
DOC_FIELD = re.compile(r"\s*([a-z_][a-z0-9_]*)\s*(?:=|<=|>=|<|>|!=)")
QUOTED_FIELD = re.compile(r"['\"`]([a-z_][a-z0-9_]*)\s*=")


def code_fields(text):
    out = set()
    for m in FIELD_CALL.finditer(text):
        out |= set(re.findall(r'"([?+*]?[a-z_][a-z0-9_]*)"', m.group(1)))
    for m in re.finditer(r"for \w+ in &\[([^\]]*)\]", text):
        out |= set(re.findall(r'"([a-z_][a-z0-9_]*)"', m.group(1)))
    if any(h in text for h in DURATION_HELPERS):
        out |= {"days", "weeks", "months", "years"}
    return {f.lstrip("?+*") for f in out}


def doc_fields(names, lines):
    """Fields at the top level of the docs' `<name> = { ... }` blocks, plus quoted `x =` mentions."""
    text = "\n".join(lines)
    out = set()
    for name in names:
        for m in re.finditer(r"\b" + re.escape(name) + r"\s*=\s*\{", text):
            depth, i = 0, m.end() - 1
            while i < len(text):
                c = text[i]
                if c == "{":
                    depth += 1
                    if depth == 1:
                        fm = DOC_FIELD.match(text, i + 1)
                        if fm:
                            out.add(fm.group(1))
                elif c == "}":
                    depth -= 1
                    if depth == 0:
                        break
                elif c == "\n" and depth == 1:
                    fm = DOC_FIELD.match(text, i + 1)
                    if fm:
                        out.add(fm.group(1))
                i += 1
    out |= set(QUOTED_FIELD.findall(text))
    return out - set(names)


def window_fields(repo, name, rels, span=40):
    """Fields named near the literal "name" in the given files (for validators that branch on the name)."""
    out = set()
    for rel in rels:
        s = repo.src(rel)
        for m in re.finditer(r'"' + re.escape(name) + r'"', s):
            out |= code_fields(s[m.start():m.start() + span * 80])
    return out


def check_params(a, old, new, repo):
    print("## params: fields in the docs' examples against the fields the validator takes")
    n = 0
    trig = repo.tab("src/ck3/tables/triggers.rs", "TRIGGER")
    eff = repo.tab("src/ck3/tables/effects.rs", "SCOPE_EFFECT")
    shared = ["src/validate.rs", "src/ck3/validate.rs", "src/trigger.rs", "src/effect.rs",
              "src/ck3/effect_validation.rs", "src/effect_validation.rs", "src/ck3/trigger.rs"]
    shared = [r for r in shared if r in repo.files]

    def report(kind, where, name, docs_f, tiger_f, lines, extra_ok):
        nonlocal n
        missing = sorted(docs_f - tiger_f)
        text = "\n".join(lines)
        mentioned = lambda f: re.search(r"\b" + f + r"\b", text)
        durations = {"days", "weeks", "months", "years"}
        if any(mentioned(f) for f in durations | {"duration", "timed", "duration_desc"}):
            tiger_f = tiger_f - durations
        extra = sorted(f for f in tiger_f - docs_f if not mentioned(f)) if extra_ok else []
        if missing:
            print(f"MISSING  {where} {name}: docs show {', '.join(missing)}")
            n += 1
        if extra:
            print(f"EXTRA    {where} {name}: tiger takes {', '.join(extra)}, which the docs don't mention")
            n += 1

    for name in changed_names(old, new, "triggers", a.all):
        if name not in trig:
            continue
        lines = new["triggers"][name]
        docs_f = doc_fields([name], lines)
        line, f = trig[name]
        value = f[2]
        where = loc("src/ck3/tables/triggers.rs", line)
        if "Block" in value or "(&[" in value:
            report("trigger", where, name, docs_f, {x.lstrip("?+*") for x in re.findall(r'\("([?+*]?\w+)"', value)}, lines, True)
        elif docs_f - {"value"}:
            if re.match(r"(UncheckedTodo|Special|Unchecked)", value):
                report("trigger", where, name, docs_f, window_fields(repo, name, shared), lines, False)
            else:
                print(f"BLOCK?   {where} {name}: docs show a block with {', '.join(sorted(docs_f))}; tiger {value}")
                n += 1
    for name in changed_names(old, new, "effects", a.all):
        if name not in eff:
            continue
        lines = new["effects"][name]
        docs_f = doc_fields([name], lines)
        line, f = eff[name]
        value = f[2]
        where = loc("src/ck3/tables/effects.rs", line)
        m = re.match(r"V\w*\((\w+)\)", value)
        literals = re.findall(r'"([a-z_][a-z0-9_]*)"', value)
        if m:
            rel, fline, body = repo.fn_body(m.group(1))
            report("effect", where, name, docs_f, code_fields(body), lines, True)
        elif literals and re.match(r"(Target|Item|Scope)\w*\(", value):
            report("effect", where, name, docs_f, set(literals), lines, True)
        elif docs_f:
            if re.match(r"(Unchecked|UncheckedTodo|Special|Control)", value):
                report("effect", where, name, docs_f, window_fields(repo, name, shared), lines, False)
            else:
                print(f"BLOCK?   {where} {name}: docs show a block with {', '.join(sorted(docs_f))}; tiger {value}")
                n += 1
    iters = repo.tab("src/ck3/tables/iterators.rs", "ITERATOR")
    for base in changed_names(old, new, "iterators", a.all):
        if base not in iters:
            continue
        lines = new["iterators"][base]
        names = [base] + [p + base for p in ("every_", "random_", "ordered_", "any_")]
        docs_f = doc_fields(names, lines) - ITER_STANDARD
        if docs_f:
            tiger_f = window_fields(repo, base, shared)
            report("iterator", loc("src/ck3/tables/iterators.rs", iters[base][0]), base, docs_f, tiger_f, lines, False)
    print(f"({n} to look at)\n")


# ---------------------------------------------------------------- calls

def check_calls(a, old, new, repo):
    print("## calls: `name(arg)` forms in the docs against TRIGGER_COMPLEX")
    rel = "src/ck3/tables/triggers.rs"
    cplx = repo.tab(rel, "TRIGGER_COMPLEX")
    trig_names = set(new["triggers"])
    target_names = set(new["event_targets"])
    seen = {}
    for kind in ("triggers", "effects", "event_targets", "iterators"):
        for name, lines in new[kind].items():
            for m in re.finditer(r"\b([a-z_][a-z0-9_]*)\((?!optional\))(?=[\w$:|. '\"]*\))", "\n".join(lines)):
                seen.setdefault(m.group(1), f"{kind}/{name}")
    n = 0
    for call, where in sorted(seen.items()):
        if call in trig_names:
            if call not in cplx:
                print(f"MISSING  {call}(...): shown in the docs of {where}, not in TRIGGER_COMPLEX")
                n += 1
            elif "Removed(" in cplx[call][1][2]:
                print(f"REMOVED  {loc(rel, cplx[call][0])} {call}(...): marked removed, but the docs of {where} show it")
                n += 1
        elif call in target_names:
            print(f"TARGET   {call}(...): a link written as a call, shown in the docs of {where}")
            n += 1
    for name, (line, f) in sorted(cplx.items()):
        if name not in trig_names and "Removed(" not in f[2]:
            print(f"EXTRA    {loc(rel, line)} {name}: in TRIGGER_COMPLEX, but not a trigger in the new docs")
            n += 1
    print(f"({n} to look at)\n")


# ---------------------------------------------------------------- todos

def git_show(root, rev, rel):
    r = subprocess.run(["git", "-C", root, "show", f"{rev}:{rel}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def check_todos(a, old, new, repo):
    items = items_enum(repo.root)
    print(f"## todos: `TODO: {a.version}` markers")
    n = 0
    for rel, s in sorted(repo.files.items()):
        for m in re.finditer(r"TODO: " + re.escape(a.version) + r"\b(.*)", s):
            text = m.group(1)
            wanted = re.findall(r"Item::(\w+)", text)
            if not wanted:
                wanted = [camel(p.replace(" ", "_")) for p in re.findall(r"the ([a-z ]+?) (?:keys|key|once)\b", text)]
            have = [w for w in wanted if w in items]
            status = ("item loaded: " + ", ".join(have)) if have else ("waiting for " + ", ".join(wanted) if wanted else "?")
            if have or a.all:
                print(f"{status:32} {loc(rel, s.count(chr(10), 0, m.start()) + 1)} {text.strip()[:100]}")
                n += 1
    print(f"({n} to look at; --all lists the waiting ones too)\n")

    if a.base:
        print(f"## todos: `UncheckedTodo` entries added since {a.base}")
        k = 0
        for rel, name in (("src/ck3/tables/triggers.rs", "TRIGGER"), ("src/ck3/tables/effects.rs", "SCOPE_EFFECT"),
                          ("src/ck3/tables/iterators.rs", "ITERATOR")):
            before = {unquote(f[1]) for _, f in table(git_show(repo.root, a.base, rel), name) if "UncheckedTodo" in ",".join(f)}
            for key, (line, f) in sorted(repo.tab(rel, name).items()):
                if "UncheckedTodo" in ",".join(f) and key not in before:
                    print(f"NEW      {loc(rel, line)} {key}")
                    k += 1
        print(f"({k} to look at)\n")

    print("## todos: key lookup datafunctions with an untyped argument")
    lookups = {}
    folder = os.path.join(a.new, "data_types")
    for fname in sorted(os.listdir(folder)):
        for m in re.finditer(r"^(\w+)\( Arg0 \)\nDescription: Get the (\w+) object with the provided key in their database\n"
                             r"Definition type: (Global promote|Global function)", read(os.path.join(folder, fname)), re.M):
            lookups.setdefault(m.group(1), m.group(2))
    k = 0
    for rel in ("tiger-tables/src/ck3/include/data_global_promotes.rs", "tiger-tables/src/ck3/include/data_global_functions.rs"):
        cur = read(os.path.join(repo.root, rel))
        base = git_show(repo.root, a.base, rel) if a.base else ""
        for m in re.finditer(r'^\s*\("(\w+)", Args::Args\(&\[DType\(Unknown\)\]\)', cur, re.M):
            fn = m.group(1)
            if fn not in lookups:
                continue
            dt = lookups[fn]
            cands = [c for c in (dt, re.sub(r"Type$", "", dt)) if c in items]
            is_new = a.base and f'("{fn}",' not in base
            if is_new or a.all:
                tag = "NEW" if is_new else "OLD"
                hint = f"Item::{cands[0]}?" if cands else "no item yet"
                print(f"{tag:8} {loc(rel, cur.count(chr(10), 0, m.start()) + 1)} {fn} ({dt}): {hint}")
                k += 1
    print(f"({k} to look at; --all lists the older ones too)\n")


# ---------------------------------------------------------------- markers

def vtuple(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def find_doc(docs, name):
    for kind in ("triggers", "effects", "iterators", "event_targets", "on_actions", "modifiers"):
        if name in docs[kind]:
            return kind, docs[kind][name]
    base = ITER_PREFIX.sub("", name)
    if base in docs["iterators"]:
        return "iterators", docs["iterators"][base]
    return None, None


def game_changed(a, path):
    r = subprocess.run(["git", "-C", a.game, "diff", "--name-only", a.old_tag, a.new_tag, "--", path],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return len([l for l in r.stdout.splitlines() if l.strip()])


def check_markers(a, old, new, repo):
    print(f"## markers: `LAST UPDATED CK3 VERSION` below {a.version}")
    target = vtuple(a.version)
    rows = []
    for rel, s in sorted(repo.files.items()):
        lines = s.splitlines()
        for i, l in enumerate(lines):
            m = re.search(r"LAST UPDATED CK3 VERSION (\S+)", l)
            if not m or vtuple(m.group(1)) >= target:
                continue
            src = [l.split(m.group(1), 1)[1]]
            k = i - 1
            while k >= 0 and k >= i - 3 and lines[k].strip().startswith("//"):
                src.insert(0, lines[k].strip().lstrip("/").strip())
                k -= 1
            j = i + 1
            while j < len(lines) and j <= i + 4 and lines[j].strip().startswith("//"):
                src.append(lines[j].strip().lstrip("/").strip())
                j += 1
            text = " ".join(x for x in src if x.strip())
            status = "source not named"
            ent = re.search(r"\b([a-z_][a-z0-9_]{3,})\b (?:trigger|effect|iterator|event target|on_action)? ?(?:doc|docs|description)\b", text)
            paths = re.findall(r"\b((?:common|localization|gfx|gui|music|sound|events|history|map_data|dlc|content_source|fonts|notifications)/[\w/.*\-]*)", text)
            info = re.findall(r"\b(_?\w+\.info)\b", text)
            if ent:
                kind, o = find_doc(old, ent.group(1))
                _, nw = find_doc(new, ent.group(1))
                if nw is None:
                    status = f"docs of {ent.group(1)}: gone"
                else:
                    status = f"docs of {ent.group(1)}: " + ("unchanged" if o == nw else "changed")
            elif paths or info:
                if not a.game:
                    status = "needs --game"
                else:
                    targets = paths[:]
                    for name in info:
                        if any(t.endswith("/" + name) for t in targets):
                            continue
                        r = subprocess.run(["git", "-C", a.game, "ls-tree", "-r", "--name-only", a.new_tag],
                                           capture_output=True, text=True)
                        targets += [p for p in r.stdout.splitlines() if p.endswith("/" + name)]
                    counts = [(t, game_changed(a, t)) for t in targets]
                    status = "; ".join(f"{t}: {'?' if c is None else ('unchanged' if c == 0 else f'{c} files changed')}"
                                       for t, c in counts) or "path not found"
            elif re.search(r"\w+\.log", text):
                status = "a whole log: check by hand"
            rows.append((status, loc(rel, i + 1), m.group(1), text.strip()[:90]))
    order = lambda r: (0 if "unchanged" in r[0] and "changed" not in r[0].replace("unchanged", "") else 1, r[1])
    for status, where, v, text in sorted(rows, key=order):
        print(f"{where} {v}: {status} | {text}")
    print(f"({len(rows)} markers)\n")


# ---------------------------------------------------------------- main

CHECKS = {"traits": check_traits, "removed": check_removed, "params": check_params, "calls": check_calls,
          "todos": check_todos, "markers": check_markers}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("check", choices=list(CHECKS) + ["all"])
    p.add_argument("--old", required=True, help="folder with the old version's script docs")
    p.add_argument("--new", required=True, help="folder with the new version's script docs")
    p.add_argument("--repo", default=".", help="tiger root (default: .)")
    p.add_argument("--all", action="store_true", help="check every docs entry, not only new or changed ones")
    p.add_argument("--base", help="tiger revision before the update, for `todos`")
    p.add_argument("--version", default="1.21", help="the new game version, e.g. 1.21 (for `todos` and `markers`)")
    p.add_argument("--game", help="git repository of the game files, for `markers`")
    p.add_argument("--old-tag", help="the old version's tag in --game")
    p.add_argument("--new-tag", help="the new version's tag in --game")
    a = p.parse_args()
    old, new = load_docs(a.old), load_docs(a.new)
    repo = Repo(a.repo)
    for name in (CHECKS if a.check == "all" else [a.check]):
        CHECKS[name](a, old, new, repo)


if __name__ == "__main__":
    main()
