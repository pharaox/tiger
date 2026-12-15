# Changes to existing checks

Checks that existed before a game update and behave differently after it: relaxed, tightened, or both. This is what reviewers of an update need most. Checks for content new in that version, refactors, and plain additions of documented entries are left out. Fixes of pre-existing gaps (see [follow-up.md](follow-up.md)) get a row too.

- **Direction:** relaxed (fewer reports), tightened (more reports), or both.
- **Evidence:** the strongest source: the docs of that version, the binary, an in-game test ([game-tests.md](game-tests.md)), vanilla usage, or a bug fix. "Vanilla agrees" means vanilla uses the form the docs give.
- **Commit:** the commit on the update branch.

## CK3 1.20

| Change | Direction | Evidence | Commit |
| --- | --- | --- | --- |
| Faiths no longer need a holy site | relaxed | in-game test | `59a0e7af` |
| Faiths no longer accept `holy_order_maa` | tightened | in-game test | `59a0e7af` |
| `duplicate doctrine` reported for any repeated doctrine, not only grouped ones | tightened | bug fix | `c97b8f97` |
| 7 stale defines removed (`NCoatOfArms\|ENTITY_*_COA_FRAME_*`, `NReligion\|DEFAULT_FERVOR`) | tightened | 1.20 defines | `bd1e02df` |
| Holy site `parameters` accept the `name = yes` form | relaxed | 1.20 docs | `7207feb3` |
| `holy_site_<key>_effects` loc no longer required | relaxed | 1.20 docs; in-game test | `7207feb3` |
| Interaction `target_filter` values checked against the documented list | tightened | 1.20 docs; vanilla agrees | `0518d374` |
| Interaction `needs_confirmation` gets a deprecated warning | tightened | 1.20 docs | `0518d374` |
| Bookmark character `religion` compared with the rite in history (the old check never fired); a history with only a faith compared through the faith's main rite | tightened | vanilla usage; 1.20 docs (faith `main_rite`, faith history) | `39af1650`, `b368b661` |
| Map environment `tonemap_function` accepts `Filmic_Hable` instead of `Filmic` | both | 1.20 docs; binary | `09c203f8`, `a25851f5` |
| Activity `guest_join_chance`/`max_guests`: option category keys are flag scopes | both | 1.20 docs; vanilla agrees | `2db65eab` |
| Law group `can_change_law_group` no longer validated as a law | relaxed | 1.20 docs | `77ba7a8a` |
| Casus belli `on_*_desc` get the effect scopes | relaxed | 1.20 docs; vanilla agrees | `9cce01a4` |
| Casus belli `should_invalidate` gets the effect scopes (TODO: verify) | relaxed | 1.20 docs; vanilla agrees | `9cce01a4` |
| Casus belli group `allowed_for_character` gets `scope:attacker`, `scope:defender`, `list target_titles` | relaxed | 1.20 docs | `9cce01a4` |
| Casus belli lists `attackers`/`defenders` hold characters (TODO: verify) | both | 1.20 docs; vanilla agrees | `9cce01a4` |
| Innovation and era `maa_upgrade` accept both `type` and `men_at_arms` (TODO: verify) | relaxed | vanilla usage | `1ee72102` |
| Decision `advice` accepts several `per_title_hint` | relaxed | 1.20 docs; vanilla agrees | `811fcd4d` |
| Decisions with the `create_holy_order` controller get `scope:barony` | relaxed | 1.20 docs; vanilla agrees | `811fcd4d` |
| Domicile buildings: `on_canceled` -> `on_cancelled` | both | 1.20 docs; binary | `17a4c98a` |
| Game concept `texture = legitimacy` not checked as a file | relaxed | 1.20 docs; vanilla agrees | `7c9fd653` |
| Factions accept only `desc`; `<key>_desc` required only without it | both | 1.20 docs; vanilla agrees | `e8317eb1` |
| Court position `sort_order` rooted in the liege | relaxed | 1.20 docs; vanilla agrees | `e8317eb1` |
| Governments with `vassal_contract_group` need `<key>_vassals_label` (the old check never fired) | tightened | 1.20 docs; vanilla agrees | `e8317eb1` |
| Government rules outside `government_rules` are an error | tightened | 1.20 docs | `e8317eb1` |
| Government `administrative_title_maa_setup`: `main_tier_and_top_liege` | both | 1.20 docs; binary | `e8317eb1` |
| Great project `group` checked against the documented values | tightened | 1.20 docs; vanilla agrees | `2db65eab` |
| Situation-level `on_join`/`on_leave` rooted in the character, with `scope:situation` | both | 1.20 docs; vanilla agrees | `75a775f7` |
| Situation `max_duration_next_phase` takes `weighted_non_takover` (sic) | both | 1.20 docs; binary | `75a775f7` |
| Scheme `base_success_chance` rooted in the scheme, with the scheme scopes | both | 1.20 docs; vanilla agrees | `af960214` |
| Court scene role `effect` gets `scope:ruler`, its `scripted_animation` `scope:character` | relaxed | 1.20 docs; vanilla agrees | `09c203f8` |
| Court scene settings accept `requires_dlc_flag` (undocumented, but consistent vanilla usage) | relaxed | vanilla usage; binary | `09c203f8` |
| Opinion modifier `obedient` no longer reported as removed | relaxed | 1.20 docs; vanilla agrees | `e688e8b6` |
| Decisions need `ai_check_interval` or `ai_check_interval_by_tier` unless `ai_goal = yes` | tightened | 1.20 docs; vanilla agrees | `811fcd4d` |
| Opinion modifiers: `growing` with `decaying`, `monthly_change` with a duration are errors | tightened | 1.20 docs; vanilla agrees | `6e3ae8f1` |
| `field_script_value_no_breakdown_rooted` no longer checks `desc` loc (all games) | relaxed | bug fix | `b0a7aaea` |
| Activity group types need `activity_group_type_<key>` loc | tightened | 1.20 docs; vanilla agrees | `2db65eab` |
| `is_manual_participant` is a situation trigger with a character target | both | 1.20 docs; vanilla agrees | `a25851f5` |
| `change_government` accepts a government type scope | relaxed | 1.20 docs; vanilla agrees | `a25851f5` |
| Scripted rules define their documented lists (CK3, Vic3) | both | bug fix | `a25851f5` |
| Music `subsequent_playback_chance` takes any number of chances | relaxed | 1.20 docs; vanilla agrees | `b9389eab` |
| Bookmark characters with `display = no` don't need a location image | relaxed | 1.20 docs; vanilla agrees | `b9389eab` |
| Culture era `invalid_for_government` can be repeated | relaxed | 1.20 docs; vanilla agrees | `b9389eab` |
| Tutorial lesson step `interface_effect` rooted in the player character | relaxed | 1.20 docs; vanilla agrees | `b9389eab` |
| Factions accept `on_declaration` next to `on_war_start` | relaxed | 1.20 docs | `b9389eab` |
| Scripted animation `triggered_animation` accepts `scripted_animation` | relaxed | 1.20 docs; in-game test | `4a0c557c` |
| On actions with several `events`/`on_actions` blocks no longer warned about | relaxed | in-game test | `4a0c557c` |
| Governments: `primary_cultures`, AI `imprison`, `start_murders` are unknown | tightened | in-game test | `4a0c557c` |
| Culture traditions and pillars accept a dynamic `desc` rooted in the culture | relaxed | 1.20 docs; in-game test | `4a0c557c` |
| `on_tradition_added`/`on_tradition_removed`: `scope:tradition` is a tradition | both | in-game test | `4a0c557c` |
| Character history: entries before birth or after death reported; one spouse per date entry | tightened | 1.20 docs | `abd6b31a` |
| Culture `dlc_fallback_pillar` accepted, once | relaxed | 1.20 docs; binary | `abd6b31a`, `3d86ed2e` |
| Era and innovation `maa_upgrade` accept `max_size`; docs-mismatch advice for `pursue` | relaxed | 1.20 docs | `abd6b31a` |
| Flavorization: `type = domicile` needs `domicile_type`; `holding` only for baronies | tightened | 1.20 docs; vanilla agrees | `abd6b31a` |
| Great project contribution name loc key corrected | both | 1.20 docs; vanilla agrees | `abd6b31a` |
| Building `province_terrain_modifier` accepts `is_riverside` | relaxed | 1.20 docs; binary | `abd6b31a` |
| Claimant factions get `scope:claimant`, `scope:title` in `ai_create_score` | relaxed | 1.20 docs | `abd6b31a` |
| Law `<key>_effects` loc is optional | relaxed | 1.20 docs | `abd6b31a` |
| Opinion modifiers: `decaying` needs `monthly_change` or a duration; no negative `monthly_change` | tightened | 1.20 docs | `abd6b31a` |
| Undocumented scripted costs reported | tightened | 1.20 docs; vanilla agrees | `abd6b31a` |
| Game concept aliases that clash with a concept or another concept's alias are errors; an alias repeated in its own concept is a warning | tightened | 1.20 docs | `abd6b31a`, `eb8b06e9` |
| Interactions with `target_type = court_position_type` get `scope:target` | relaxed | 1.20 docs; vanilla agrees | `abd6b31a` |
| Struggles: an ending phase counts as an ending | relaxed | 1.20 docs | `abd6b31a` |
| Effect loc fallbacks `_global_past`/`_first_past` (typo fixed) | relaxed | 1.20 docs; vanilla agrees | `abd6b31a` |
| Event court scene: `scripted_animation` per role, not at the `court_scene` level | both | 1.20 docs | `abd6b31a` |
| Portrait animation variants accept several `portrait_modifier` blocks | relaxed | 1.20 docs | `abd6b31a` |
| Music accepts `reset` and `dlc` | relaxed | 1.20 docs | `abd6b31a` |
| Situation future phases: `takeover_points` and `takeover_duration` exclusive, with a matching `takeover_type` | tightened | 1.20 docs; binary | `abd6b31a` |
| `set_coa` accepts organization and confederation targets | relaxed | 1.20 docs | `abd6b31a` |
| `create_title_and_vassal_change` rejects `type = destroyed` | tightened | 1.20 docs (the full list is in the binary) | `abd6b31a`, `3d86ed2e` |
| `remove_barter_goods` takes a script value (its effect loc shows `$VALUE$`) | relaxed | vanilla usage | `abd6b31a` |
| Duplicate table entries removed (`decline_invitation_for_character`, `levies_to_liege`, `is_riverside_province`) | tightened | 1.20 docs | `abd6b31a` |
| Script value `round_to = 0` is an error | tightened | 1.20 docs | `abd6b31a` |
| Unused interaction categories are errors | tightened | 1.20 docs | `abd6b31a` |
| Music group templates and their fields checked | tightened | 1.20 docs | `abd6b31a` |
| Activity pulse action icons use `path_overrides.txt` | both | vanilla usage | `b65ee582` |
| A doctrine without an icon shows its group's icon; group icons optional | relaxed | in-game test | `84307280` |
| Council task modifier `scale` gets the task's scopes | relaxed | 1.20 docs; vanilla agrees | `9d42bbc1` |
| `great_project_type` usable as a link in chains; `cancel_great_project`/`complete_great_project = this` accepted | relaxed | 1.20 docs; vanilla agrees | `579057fa` |
| `change_struggle_phase` block without `with_transition` accepted | relaxed | 1.20 docs; vanilla agrees | `f6992d20` |
| `squared_distance` takes a title or province; `vassal_contract_obligation_level_score` a contract type | relaxed | 1.20 docs; vanilla agrees | `c2c6d07d` |
| `Faith.Custom` also takes faith custom localization | both | 1.20 docs; vanilla agrees | `0e29c958` |
| `hex { }` colors (CK3); `relative_fog_color` is three numbers | relaxed | 1.20 docs; vanilla agrees | `8469802e` |
| Portrait modifier triggers in animations, sets and packs get the portrait scopes (TODO: verify) | relaxed | vanilla usage | `c62f5c56` |
| On actions with several `first_valid`, `random_on_action` or `first_valid_on_action` blocks no longer warned about | relaxed | in-game test | `f063dca0` |
| Province history `religion` is unknown | tightened | 1.20 docs; in-game test | `f063dca0` |
| `on_artifact_durability_low` gets `scope:artifact` | relaxed | in-game test | `f063dca0` |
| Loc `#TOOLTIP:` tags: 14 more tags known (database keys or runtime ids), `GAME_FAITH_DOCTRINE` dropped, `$PARENT_KEY$` built in | both | in-game test | `f063dca0` |
| `set_relation`: `<reason>_corresponding` loc counts as used | relaxed | in-game test; vanilla agrees | `3d86ed2e` |
| Artifact `set_owner` accepts `history` once | tightened | in-game test | `8c8a2f4d` |
| Loc `#TOOLTIP:` tags `FULFILLMENT_LEVEL`, `GREAT_PROJECT`, `SITUATION` take runtime ids | relaxed | in-game test | `8c8a2f4d` |
| `accolade_type_tier` takes a tier name (`common`, `skilled`, `eminent`), not an accolade type | both | in-game test | `6caf8fc1` |
| Custom localization keys are optional with `if_invalid_loc = return_empty` or `fallback_to_next_entry` (CK3 only) | relaxed | 1.20 docs | `abd6b31a`, `568695d1` |
| A live trigger takes the place of a removed link of the same name at a chain's end (`house_power`; all games) | relaxed | script docs; vanilla usage | `eb5b2093`, `09712614` |
| `maa_upgrade` `type` takes only a base men-at-arms type, no longer a men-at-arms type as well | tightened | docs; vanilla agrees | `25cf791c` |
| Decisions with the `create_holy_order` controller no longer get `scope:ruler` outside `title_valid` | tightened | 1.20 docs; vanilla agrees | `b971a3b9` |
| Diarchy `liege_modifier` and `diarch_modifier` need a `name` | tightened | 1.20 docs; binary; vanilla agrees | `77614975` |
| A faith is unreformed if a doctrine or core tenet of the faith, its religion or its main rite makes it so, not only its own doctrines (`reformed_icon`, the `_old` locs) | both | 1.20 docs; in-game test | `027ce778`, `a15f919b` |
| Doctrine `piety_cost` no longer gets `selected_doctrines` (tenet `piety_cost` keeps it, `TODO: verify`) | tightened | 1.20 docs; vanilla agrees | `a316bc9a` |
| `parameter_opinion_override` keys need `doctrine_parameter_<key>_opinion_active` | tightened | 1.20 docs | `a316bc9a` |
| Dynasty and house `forced_coa_religiongroup` gets "not used by the game" | tightened | 1.20 docs | `e3ff46d7` |
| A name in two name equivalency lists of the same gender is an error; a name listed twice in one list is untidy | tightened | 1.20 docs | `1ee72102`, `35155926` |
| Holy site `faith_character_modifier` no longer accepts `name` (it came from the old `character_modifier`) | tightened | 1.20 docs; vanilla agrees | `c00bb8fb` |
| A message without `title` or `desc` needs the `<key>` or `<key>_desc` loc | tightened | 1.20 docs; vanilla agrees | `7064d9e7` |
| Scheme `phases_per_agent_charge` is an integer, not a script value | tightened | 1.20 docs; vanilla agrees | `6aa9390f` |
| Subject contract: the default obligation level (marked, or else the first) must not have `is_valid` or `is_shown` | tightened | 1.20 docs; vanilla agrees | `26e3bf37`, `58c380fd` |
| Tax slot type `aptitude_level_breakpoints` must be numbers, each higher than the previous one | tightened | 1.20 docs; vanilla agrees | `26e3bf37`, `58c380fd` |
| Tax obligation `tax_factor` and `levies_factor` are script values with the subject contract obligation scopes, not numbers | relaxed | 1.20 docs | `26e3bf37`, `58c380fd` |

## CK3 1.21

| Change | Direction | Evidence | Commit |
| --- | --- | --- | --- |
| Stationed men-at-arms modifiers also apply to counties | relaxed | 1.21 modifiers.log; patch notes | `a65c659f` |
| `monthly_income` is no longer a province modifier | tightened | 1.21 modifiers.log; patch notes | `a65c659f` |
| Construction modifiers use the `MOD_BUILDING_CONSTRUCTION_*` loc keys, and `build_herd_cost` gets one (it had none since 1.20) | both | 1.21 localization | `a65c659f` |
| `on_clerical_region_faith_mismatch` has `scope:old_rite` | relaxed | 1.21 vanilla on_action comment | `eeee5b40` |
| `building_slots`, `combined_building_level`, `free_building_slots`, `has_building`, `has_building_or_higher`, `has_building_with_flag` and `has_construction_with_flag` also work in district scope | relaxed | 1.21 docs | `61d689f1` |
| `has_free_building_slot` works in district scope instead of province scope | both | 1.21 docs; patch notes | `61d689f1` |
| `add_building`, `remove_building`, `upgrade_building_effect`, `downgrade_building_effect` and `replace_building_effect` work in district scope instead of province scope, and take a building type scope too | both | 1.21 docs; patch notes | `61d689f1` |
| `can_create_maa`, `can_create_title_maa`, `has_access_to_maa`, `is_maa_type` and `create_maa_regiment`'s `type` take a men-at-arms scope too | relaxed | 1.21 docs | `61d689f1` |
| `has_cultural_pillar`, `has_holding_type` and `set_holding_type` take a scope too | relaxed | 1.21 docs | `61d689f1` |
| The `government` of `create_adventurer_title`, `create_domicile_title`, `create_nomad_title` and `give_noble_family_title` takes a scope too | relaxed | 1.21 docs | `61d689f1` |
| `government_has_mechanic` takes `merchant` and `republic`, and `is_scheme_category` takes `trade` | relaxed | 1.21 docs | `61d689f1` |
| Scripted rule `faith_creation` is unknown (vanilla dropped it in 1.20) | tightened | vanilla 1.20 and 1.21 | `30e0fbf6` |
| The `holding_type:` link takes a holding type key (it was checked as a government type since it was added) | both | `event_targets.log` ("Get the holding_type with the specified key"); bug fix | `ce6920d0` |
| 18 defines that 1.21 removed are unknown: the development, county opinion and county control ones (e.g. `NCounty\|DEFAULT_COUNTY_DEVELOPMENT`, `NDomain\|TAX_AT_ZERO_COUNTY_CONTROL`) | tightened | 1.21 defines | `71963b62` |
| Sounds table refreshed from a 1.21 Audio Events dump: 108 events added, 2 EP3 scheme events dropped | both | object browser dump (T67) | `4158f438` |
| The report of an `_xp_gain_mult`, `_xp_loss_mult` or `_xp_degradation_mult` modifier whose prefix is no trait or lifestyle names the prefix (it printed a literal `{s}` since 1.10) | neither (message) | code | `62fd1399` |
| `$X$_xp_gain_mult` and `$X$_xp_gain_add` modifiers also take a trade good category (character and trade route modifiers), and the report of an unknown prefix names trade good categories too | relaxed | 1.21 modifiers.log | `cf3331a6`, `0649639d` |
| `create_dynamic_title` takes `tier = county` | relaxed | vanilla 1.21 (merchant family titles, e.g. `common/on_action/game_start.txt`) | `b7ddb2a5` |
| `create_dynamic_title` with a landless title type needs `holder` | tightened | 1.21 `effects.log`; binary ("Missing argument 'holder'") | `cfdaeeb8` |
| The travel danger type `county_opinion` is `popular_opinion` | both | 1.21 localization (`travel_danger_type_*`) and defines (`DANGER_TYPE_COLOR_*`) | `b7f60a9c` |
| `domicile_build_speed` and `great_project_build_speed` use the `MOD_DOMICILE_CONSTRUCTION_SPEED` and `MOD_GREAT_PROJECT_CONSTRUCTION_SPEED` loc keys (false positives since 1.20) | relaxed | 1.21 localization | `72fc9d7d` |
| Building loc keys are `<key>` instead of `building_<key>`; `<key>_desc` and `building_type_<key>_desc` are optional (they were required as `building_<key>_desc` and `building_type_<key>_desc`) | both | 1.21 `_buildings.info` (the desc fallbacks end in blank); vanilla 1.21 loc | `8adbb95a` |
| Building `effect_desc` has the province as root and `scope:holder` and `scope:county` (it had no scopes) | relaxed | 1.21 `_buildings.info` | `8adbb95a` |
| A building is a duchy capital or great building if its line is in a `duchy_capital` or `great_district` district (it was its `type`); `type`, `can_rebuild` and `rebuild_cost` moved to districts (4 vanilla reports: 1.21 left `can_rebuild` in `mandala_capital_02` to `_05`, but moved `_01`'s into its district) | both | 1.21 `_buildings.info` and `_districts.info`; vanilla 1.21 | `8adbb95a` |
| The parameter-gated building modifiers take `parameter` or `not_parameter` (they required `parameter`); terrain modifiers, whose `parameter` was optional, take either but not both | both | 1.21 `_buildings.info` | `8adbb95a` |
| Holding types take `primary_district` and `districts` instead of `primary_building` and `buildings` | both | 1.21 `_holdings.info` | `1ce8753d` |
| Buildings take several `override_modifiers` blocks (tiger took one, although the docs have allowed several since at least 1.20) | relaxed | `_buildings.info` (1.20 and 1.21); PR #1 on pharaox/tiger | `8adbb95a` |
| Building `character_faith_modifier` is reported as a docs mismatch for `character_rite_modifier` (it was "removed in 1.20") | neither (message) | 1.21 `_buildings.info`; binary (`character_rite_modifier` only) | `29228247` |
| "County with no baronies" also accepts counties that are landless through their title type (explicit `type`, or the type that the key's prefix implies), and is checked once per title instead of at load | relaxed | 1.21 `_title_types.info` and `_landed_titles.info` | `756b1473` |
| Titles take `definite_form` from their title type's `properties` too, so `<key>_article` is suggested for them again (vanilla 1.21 moved it into the types) | tightened (suggestions) | 1.21 `_landed_titles.info` and `_title_types.info`; vanilla 1.21 | `cfdaeeb8` |
| Landless titles need a `capital` | tightened | binary ("Landless title {} has no capital defined") | `cfdaeeb8` |
| Title history `change_development_level` is reported as replaced by `change_prosperity_level` | both | 1.21 `effects.log`; vanilla 1.21 title history; PR #1 on pharaox/tiger | `c3264f0a` |
| Province history `buildings`, `special_building_slot`, `special_building` and `duchy_capital_building` are reported as replaced by districts; `Item::SpecialBuilding` is gone | tightened | 1.21 `history/_provinces.info` (its new part); vanilla 1.21; PR #1 on pharaox/tiger | `0b6585ea` |
| Character history `create_betrothal`, `create_betrothal_matrilineal` and `break_betrothal` take a character id (they were validated as effects); the betrothal target must be alive and of the opposite gender (`TODO: verify`, T83) | relaxed | 1.21 `history/_characters.info` | `62ee40f4` |
| Character history allows one betrothal per date entry | tightened | 1.21 `history/_characters.info`; binary ("More than one betrothal entry") | `cfdaeeb8` |
| Government `affected_by_development` and `administrative_title_maa_setup` are reported as replaced by `affected_by_prosperity` and `title_maa_setup` (also in `government_allows` and `government_disallows`); `mechanic_type` takes `merchant` and `republic`; administrative governments need `title_maa_setup` (1.20 defaulted it) | both | 1.21 `_governments.info`; `government_has_mechanic` docs; binary ("missing title_maa_setup"); PR #1 on pharaox/tiger | `86c4af33` |
| Government rules accept the undocumented `can_have_vassal_suzerain` and `can_sponsor_construction` | relaxed | vanilla 1.21 (`00_government_types.txt`, `gdp_merchant_sponsor_construction_interaction.txt`); binary | `86c4af33` |
| `title_maa_setup = main_tier_and_top_liege` is only for administrative governments, and governments with `noble_families` should have `house_power` | tightened | binary ("does not have administrative mechanics"); 1.21 `_governments.info` | `f0a3960f` |
| Domicile type `illustration` also takes a block with a trigger and a reference, and can be repeated | relaxed | 1.21 `_domicile_types.info`; PR #1 on pharaox/tiger | `5d0f0604` |
| Domicile types accept the undocumented `acumen` and `artifact_slots` | relaxed | vanilla 1.21 (`00_domicile_types.txt`) | `5d0f0604` |
| Domicile type `map_entity` blocks require `reference`, like the new `header`, `frame` and `illustration` blocks (one shared validator) | tightened | `_domicile_types.info` (the block form shows it); vanilla has it in all 3 blocks | `5d0f0604` |
| Laws accept the undocumented `assembly`, `assembly_voting_thresholds` and `succession` `use_term_length` | relaxed | vanilla 1.21 (`04_republic_laws.txt`, `00_succession_laws.txt`); binary (`use_term_length`) | `126cf7d4` |
| Situation participant groups with a character or county modifier in a modifier set need the loc key `<phase>_<set>_<group>` or `<situation>_<group>`; participant groups accept the undocumented `opposite_participant_group` and `opposite_participant_group_opinion`; negative `takeover_points` warn without `allow_negative_progress` | both | 1.21 `_situations.info`; vanilla 1.21 (`gdp_guelph_ghibelline_situation.txt`); binary (`opposite_participant_group_opinion`) | `a616e791`, `f0a3960f` |
| Character interactions accept the undocumented `target_type = district`; `request_monopoly` interactions have `scope:trade_good_category_type`, `scope:is_complete_monopoly` and `scope:is_exploitative_monopoly` | relaxed | vanilla 1.21 (`gdp_republic_interactions.txt`; the comments of the monopoly interactions and `gdp_merchant_scripted_effects.txt`) | `fdd69c31`, `f0a3960f` |
| Region `generate_modifiers` is reported as replaced by `generate_prosperity_modifiers`, which requires the `<region>_prosperity_growth(_factor)` modifier formats | both | 1.21 `_geographical_regions.info`; PR #1 on pharaox/tiger | `431d84fc` |
| Succession appointment `keep_top_tier_titles_together` is reported as replaced by `limit_to_de_jure`, with the opposite meaning (an error; it was accepted) | tightened | 1.21 `_succession_appointment.info` (in its place); vanilla 1.21 (`clerical_christian.txt:5`, `yes` became `limit_to_de_jure = no`); not in the binary | `534597a3`, `f0a3960f` |
| The culture and rite modifiers of traits and court positions take `parameter` or `not_parameter`, exactly one (they took an optional `parameter`) | both | 1.21 `_traits.info` and `_court_positions.info`; PR #1 on pharaox/tiger | `d6d51040`, `fcaf9844` |
| Holy site `faith_character_modifier` accepts `name` again, as a loc key (1.20 dropped it, `c00bb8fb`); vanilla 1.21 uses it in all 268 blocks, without loc | relaxed | vanilla 1.21; T74 | `8ed3dc31` |
| Terrain types require the `<terrain>_prosperity_growth(_factor)` modifier formats instead of `_development_growth(_factor)` | both | 1.21 `_terrains.info`; PR #1 on pharaox/tiger | `c2eab37c` |
| Lifestyle perk culture modifiers take `parameter` or `not_parameter`, exactly one (they took an optional `parameter`) | both | 1.21 `_lifestyle_perks.info`; PR #1 on pharaox/tiger | `03f14cb8` |
| Scheme `category` accepts `trade`, and schemes accept the undocumented `on_push_for_advantages` | relaxed | 1.21 `triggers.log` (`is_scheme_category`) and `modifiers.log`; vanilla 1.21 | `588ac751` |
| Accessory `required_tags` accept a negated tag, `not(tag)`, as gene settings did, in all Jomini games (the parser is Jomini's `portraittags.cpp`, and the Vic3 binary has `not(` too); a `not(` without its `)` is a syntax error in both (it was a missing tag) | both | vanilla 1.21 (`hairstyles.txt`, 186 times); binary (`not(`, "missing closing parenthesis") | `01950bc5`, `e4d5f841` |
| Accessory entities accept `inherit_scale` (CK3 only) | relaxed | vanilla 1.21 (`props.txt`); binary | `e4d5f841` |
| The GUI properties `draggable_behavior` and `drop_target` are allowed in CK3, as blocks (they were for Vic3 and EU5 only, as values, which they stay; F103) | relaxed | vanilla 1.21 (build queue, county view, trade route planner); binary (`draggable_behavior`) | `677cf63b` |
| House unities accept `icon` (undocumented) | relaxed | vanilla 1.21 (both unities); 1.21 datatype `HouseUnityType.GetIcon`, shown in `window_dynasty_house.gui` | `bd69d9f2` |
| House unity stage progress bars and backgrounds are named after the stage's `icon`, if it has one (they were named after its key) | both | vanilla 1.21 (the files of the merchant stages) | `f0a3960f` |
| 26 more code-supplied `$PARAM$` placeholders are accepted in loc (`BUILTIN_MACROS`) | relaxed | 1.21 `_situations.info` (`$PARTICIPANT_GROUP$`); the binary and engine tooltips name every key that uses the others | `6dc12744` |
| Confederation types: `house_based_confederation` is reported as replaced by `confederation_base`, which now decides where the house cohesion level modifiers (and the new title ones) are allowed | both | 1.21 `_confederation_types.info`; PR #1 on pharaox/tiger | `4803fbed` |
| Confederation types need `diplomatic_icon_frame_index` (a warning), and accept the undocumented title fields `cohesion_base_change_per_title_monthly`, `is_valid_member_title`, `on_member_title_joined` and `on_member_title_left` | both | binary ("is missing 'diplomatic_icon_frame_index'", the title keys); vanilla 1.21 | `4803fbed`, `9e7e611e` |
| Men-at-arms types accept `control_value` (undocumented) | relaxed | vanilla 1.21 (103 types); binary | `c44f059e` |
| Bookmark characters with a `character_design_type` other than `none` need no bookmark portrait (only `noble_family` was exempt), and `merchant` is accepted (undocumented) | relaxed | `_bookmarks.info` ("'none' is an existing historical character"); vanilla 1.21 (the new adventurer and merchant bookmarks have none; the merchant bookmark uses `merchant`) | `7c5558e0` |
| Assets accept `streaming = persistent` (only `Never` was accepted; undocumented) | relaxed | vanilla 1.21 (`selection_marker.asset`, 3 times); binary | `c44f059e` |
| Flat map styles accept `requires_newsletter` (undocumented) | relaxed | vanilla 1.21 (`flat_map_styles.txt`); binary | `c44f059e` |
| Bookmark portrait and character history portrait overrides accept `accessory_variation_override` with `{ R G B A }` colors (undocumented) | relaxed | vanilla 1.21 (`bookmark_merchants_sun_zhong.txt`, `han.txt`); binary | `c44f059e` |
| Data binding macro parameters are trimmed, so a parameter after `, ` matches its uses in the body (all games) | relaxed | vanilla 1.21 (`MerchantHasCharterFromScopePatron(Character, PatronCharacter)`, `gdp_data_bindings.txt`) | `a06f45cd` |
| `can_start_scheme` accepts `targets_nothing`, as `start_scheme` does | relaxed | `effects.log` (`start_scheme`, since 1.13); vanilla 1.21 (`gdp_merchant_triggers.txt`) | `55beebeb` |
| Schemes with `target_type = nothing` need no `success_desc` | relaxed | `_schemes.info` (not marked "Required", unlike `target_type` and `illustration`; "Shown in the scheme start confirmation window"); the GUI checks `InteractionSchemeInfo.HasSuccessDesc`; vanilla 1.21 (none of the 20 schemes that target nothing has one, all 45 others do) | `81a39ffc` |
| The bookmark rite check takes the faith from `religion` in character history too | relaxed | `history/_characters.info` ("also supports religion = <faith> as compatibility option"); vanilla 1.21 (the new characters use it) | `e1d68a9a` |
| `has_cb_on` `cb`/`casus_belli`, `aptitude` `court_position`, `spawn_army` men-at-arms `type`, `start_war` `cb`/`casus_belli` and `ai_start_best_war` `cb` accept scopes besides keys | relaxed | 1.21 patch notes ("Many triggers and effects now accept scopes"); T68 | `56d53252` |
| `army_number_maa_regiments_of_type` and `army_number_maa_regiments_of_base_type` (army scope) take a compared value, not a block (they were unchecked) | tightened | `triggers.log` (Traits; the link form); T70c (the block form with `type` is a load error; with `target`, as in the character version, untested: T87a) | `56d53252` |
| `add_competitiveness_modifier_for_character` accepts `duration_desc` | relaxed | T70e | `579217cb` |
| `create_commission_trade_route` requires a duration, and takes `primary_good` only as a target (it took an optional duration and a key or target) | tightened | `effects.log` ("expires after the given duration"; `years = 10` in the example); vanilla 1.21 (a scope); T70f | `579217cb` |
| Trade tasks need no `<key>` loc, only `<key>_gui_name` and `<key>_desc` | relaxed | binary ("No localized name/description for trade task type"); T71b | `579217cb` |
| Trade goods graphics `minimum_produced` takes a number or a simple named script value (it took any script value, rooted in a province) | tightened | vanilla 1.21 (`minimum_produced_default`); T71d | `579217cb` |
| `county_potential_trade_good_modifier` in buildings accepts province modifiers too | relaxed | T72b; vanilla 1.21 (215 `trade_good_<good>_production_add` in tribal buildings) | `579217cb` |
| Province history accepts `religion` (undocumented) | relaxed | vanilla 1.21 (267 provinces); T73b | `e6a29790` |
| Holy site `faith_character_modifier` `name` needs no loc (see the `8ed3dc31` row) | relaxed | T74 (the game shows `HOLY_SITE_CHARACTER_MODIFIER_NAME` with or without it) | `abc852ae` |
| Province history `province_size` must be at least 1 (0 was accepted) | tightened | binary ("Trying to set province size to invalid number"); T78 | `e6a29790` |
| Landed titles: a property before `type` that the title type also sets is a warning | tightened | `_landed_titles.info` ("Any properties defined after this 'type = bla' definition will override"); T79 | `95f2a1a2` |
| Character history `create_betrothal(_matrilineal)` accepts a character of the same gender | relaxed | T83 | `e6a29790` |
| House titles (title types with `house_title = yes`, e.g. merchant and noble families) need no `_adj` loc | relaxed | vanilla 1.21 (none of 2,530 such titles has one); T85 | `95f2a1a2` |
| `scheme_discovery_chance_mult` is reported as untidy, "may have no effect" | tightened | 1.21 patch notes ("Removed the deprecated scheme_discovery_chance_mult modifier"); T66 | `af98e780` |
| `merchant_sponsor_construction_interaction` gets `scope:barony`, `scope:building_type` and `scope:gold_cost` (undocumented) | relaxed | vanilla 1.21 (its header: "referenced in code", with the scopes it gets); binary | `dd1a84e5` |
| Inspiration `can_sponsor` has `scope:character`, the prospective sponsor | relaxed | `_inspirations.info` ("Would scope:character be a valid sponsor for this inspiration"); vanilla 1.21 (`11_gdp_triggers.txt`) | `1eb98403` |
| Asset entity `attach` blocks accept `name`, the name of the attachment that the states' `propagate_state` addresses (it was checked as an asset; all games) | relaxed | vanilla 1.21 (62 blocks: 56 in `trade_entities.asset`, 6 units in `gfx/models/units/infantry/`); T45 | `cb5bb182` |
| `create_maa_regiment` accepts the value form its docs show (it took only a block) | relaxed | `effects.log` (1.20 and 1.21) | `5672e443` |
| `$SITUATION_TYPE$_supply_limit_add` is also a province and county modifier | relaxed | `modifiers.log` (1.20 and 1.21) | `5672e443` |
| `ai_potential` with `ai_frequency = 0` isn't reported as unused when `ai_frequency_by_tier_government_override` is set | relaxed | 1.21 `_character_interactions.info` (the listed governments use the override's frequencies) | `f73e0b74` |
| Domicile building `refund` is validated once (its reports came twice) | neither (duplicate reports) | bug fix | `f73e0b74` |
| A title's property before an explicit `type` yields to the title type's, for the `_article` suggestion and the landless checks | both | `_landed_titles.info` ("Any properties defined after this 'type = bla' definition will override"); T79 | `42e46cc1` |
| `remove_decision_cooldown` takes a decision scope too (it took only a key) | relaxed | `effects.log` ("Supported Targets: decision", since at least 1.19) | `2fb9bb43` |
| A `#tooltip` or `#TOOLTIP:` id that a code block generates, wholly or in part, isn't checked (shared code). In part, e.g. `STATIC_MODIFIER,province_size_level_[GetDefine(...)]`, the literal prefix was checked as the whole id; wholly, it was checked as an empty id, since the old guard for ids that start with a code block never fired | relaxed | bug fix; vanilla 1.21.1 `MOD_*_PER_PROVINCE_SIZE_LEVEL*` loc, and Russian loc whose ids come from code-only macros | `28c9c79b` |
| 8 more code-supplied `$PARAM$` placeholders are accepted in loc (`BUILTIN_MACROS`): `BARONY`, `DESTINATION`, `EXPIRATION_DATE`, `PATH`, `STACK`, `WARNINGS`, `OLD_OBLIGATION`, `NEW_OBLIGATION` | relaxed | 1.21.1 `_subject_contracts.info` (`$OLD_OBLIGATION$`, `$NEW_OBLIGATION$`); the binary names every key that uses the others | `2854bcb7`, `928d5c2f` |
| `$EXCESS_COUNT$` is an engine-supplied loc parameter | relaxed | binary (the parameter and the 3 keys that use it) | `c6e6e469` |
| `can_add_hook` takes an optional `days`, `months` or `years` duration | relaxed | `triggers.log` ("days/months/year = whatever (optional ...)"); vanilla `years` | `7d02a243` |
| `remove_geographical_region` works in a situation sub-region (it took a situation), `add_travel_option` in a travel plan (it took a character), and `title_law_group_at_maximum_level` and `title_law_group_at_minimum_level` in a landed title (they took a character) | both | `effects.log` and `triggers.log` ("Supported Scopes", the same in 1.21.0.3); vanilla 1.21.1 (`remove_geographical_region` in `tgp_natural_disaster_events.txt` and `test_decision.txt`) | `b36a7c0a` |
| Inspiration `is_valid` and `is_sponsor_valid` get their own scope context: scopes saved in the inspiration's effects are no longer known there, and reports point at the field | tightened | review of #389 (the game runs each separately) | `5c88b9f4` |
| `move_budget_gold`, `move_budget_treasury`, `save_temporary_opinion_value_as`, `open_view_data`, `create_legend` and `trigger_situation_catalyst` written in another case get their own fields checked (e.g. `gold` was unknown in `Move_Budget_Gold`) | both | the effects table is looked up by lowercase name; review of #389 | `686e06e3` |

## CK3 1.21.2

| Change | Direction | Evidence | Commit |
| --- | --- | --- | --- |
| Great project `show_in_list` is reported as replaced by the trigger `is_shown_in_list` | both | 1.21.2 `_great_project_types.info`; vanilla agrees (it changed both its uses) | `d81aca88` |
| 28 modifiers get their real loc key instead of `MOD_` plus their name, e.g. `MOD_MAX_PIETY_LEVEL` for `character_max_piety_level_add` (they were reported as missing loc) | relaxed | 1.21.2 localization and binary | `c96bfc9b` |
