# PROGRAM-ROOT-EXTENT-1 design record r3: a TypeScript program root inside the project and outside its unit's directory
STATUS: PROPOSAL, revision r3 (r2: sha256 `435f4acf…7c8e`, its law part accepted by both reviewers; r1: sha256 `cbaff131…eae`, refused on text). In effect only when adopted by a receipt after two independent reviews (Opus and Sonnet, same bytes).
Author: Claude Opus 5.5, R2-DEEP, medium; preflight printed `ROUTE-OK R2-DEEP claude claude-opus-5-5/medium`. Read only. r2 author: Claude Sonnet 5.5, R1-BALANCED, high; preflight `ROUTE-OK R1-BALANCED claude claude-sonnet-5-5/high`. r3 author: Claude Sonnet 5.5, R1-BALANCED, high; preflight `ROUTE-OK R1-BALANCED claude claude-sonnet-5-5/high`.
**Changes from r2** (r2's changes from r1 stand, r2 sha256 `435f4acf…7c8e`; the rule, E-2, E-3, sections 1 to 5, 7 and 9 and every line not named here are byte for byte r2; `diff r2 r3` shows 9 hunks (r2 lines 1-4 | 58 | 171-190 | 211 | 254 | 258 | 261-264 | 271 | 282-283), all inside the 6 changes below, which answer rulings PRE-8 to PRE-10): (1) title, status, author line, this line (PRE-10); (2) E-1's last sentence names its three tests instead of "those three tests" (Opus Q3; PRE-9); (3) s6 rewritten whole: no production Plan-time join; a test per consumer, a test-only Plan-time run of the evaluator's cell join beside the pack join, the lead's real attempt, and the residual stated (Opus N1, N2, Q1, Q2; Sonnet A1 to A3; PRE-8, PRE-9); (4) s8: the precharge sentence removed, the charge is the miss branch's lookups (PRE-8); (5) s10: two parts, the differential in part 2, "the unit integrates whole", re-sized (PRE-9); (6) s11: r2's items 11 and 12 (the production join's) replaced by item 11 (inputs of the test) and item 12 (the residual's observation), and item 5's "before Part 3" re-stated (PRE-8).
Pins: product `P` at `7a625f51`; `ENC` sha256 `b7858bc8…bc59` (24,366 bytes); `MODEL` sha256 `69b0eee3…fe85` (49,811 bytes).
H=`P/crates/host/src`, PP=`P/crates/plan-priced/src`, PM=`P/crates/plan-metered/src`, EV=`P/crates/evaluator/src`, TSR=`TSR-1-r4.md`, E1=`tsr1-e1-r1/README.md`, DEC/RT=`LD-DEC-25/DECISION.md`/`REDTEAM.md`. [R] read at file:line; [D] derived.

## 1. The rule
A rule with no dependence on other units exists; the decision stands [D].

**RULE.** A path `p` named in an available TS/JS binding's `programRootFiles` is a member of that binding's symbol extent if
(a) `p` is a snapshot member, (b) `p` has a membership row and that row is not excluded by ENC §5, and (c) `p` is under no entry
of the scope's `excludedPathPrefixes` (where `.` excludes everything). A code suffix is still required, as today. A root that
fails (a), (b) or (c) refuses `ENUMERATION_BINDING_EXTENT_PATHS`; it is never dropped from the extent. The cell `workspaceRoot`,
the scope's `pathPrefixes` and its `workspaceRoots` do not bind a root. [D]
- Why the included `pathPrefixes` cannot bind a root: when no explicit prefixes are given, the prefixes ARE the spelled unit roots
  (H/discovery.rs:1354-1367), and the stored scope descriptor records only the resulting list (`schemaVersion`, `workspaceRoots`,
  `pathPrefixes`, `excludedPathPrefixes`; H/discovery.rs:1382-1387) [R]. No reader can tell a default list from an explicit one. Any test
  against `pathPrefixes` therefore admits a root exactly when some unit contains it, which is red team S1 (RT:7) [R]/[D]. `workspaceRoots`
  is also the unit-root list (H/discovery.rs:1384) [R], so the same argument applies to it [D]. The product never sets explicit prefixes:
  `H/analysis.rs`:470-474 passes none ("The model passes no explicit path prefixes"; both reviews read it, r2 did not re-read it) [R]. Because
  `pathPrefixes` no longer binds a root, a future user scope must arrive as an excluded prefix (an `ignorePaths` entry), never as `pathPrefixes` [D].
- The rule is the profile's own candidate predicate. The host's R-4.2 candidates are "it has a membership row, that row is not
  excluded, and it is under no excluded prefix" (H/plan.rs:2171-2188), and `pathPrefixes` plays no part there [R]. So under the rule the
  symbol extent is exactly the set of roots the provider was given, filtered to code. That set already compiles today (the provider's
  extent is `programRootFiles` with nothing clipped, plus the admitted `jsRootFiles` when `jsAdmittedToProgram`; `P/providers/typescript/src/data/run.ts`:75-76, as Opus R5 read it; r2 did not re-read it; whether `jsRootFiles` ⊆ `programRootFiles` is section 11 item 10) [R]. The rule gives the provider
  no new read. It only lets the subjects the provider already examines be admitted [D].
- Security reading: what must never enter an analysis is what the exclusions name. That is the ENC §5 rows (`outside-project-boundary`,
  `host-ignore-convention`, `nested-repository`, `nested-project`, `custody-excluded`; ENC:127) and the excluded prefixes (Config2 `ignorePaths`,
  pruned and boundary anchors, conventional `.git`/`node_modules`/`target`/`.opensip`; H/discovery.rs:1339-1352) [R]. Clauses (b) and (c) keep
  both binding, so a configuration file cannot use a root to pull in an excluded path [D]. `pathPrefixes` selects what the cells' file
  extents cover. It is a selection, not a guard: a user who wants a path kept out names it in `ignorePaths`, and that binds [D].
- "Inside the project" means a snapshot member whose row is not `outside-project-boundary`. The snapshot is the project's inventory, and TSR
  R-1.5 step 4 already refuses a `..` that "rises above the project root" (TSR:211-212) [R]. Clause (a) with (b) is therefore the project
  test, with no unit test in it [D].
- Residual, settled by Opus' reading (r2 did not re-read these lines) [R]: the conventional excluded prefixes are derived per unit root (`node_modules`
  and `.git` under every unit root; `P/crates/security/src/custody/discovery_rule.rs`:463-476). But `host-ignore-convention` is given to ANY path with
  a `node_modules` or VCS segment, under a unit root or not (H/discovery.rs:1229-1237 → `classify_path` → `segment_prune`, `discovery_rule.rs`:119-128,
  :157-178), and clause (b) refuses such a row. So the residual is EMPTY for `node_modules` and `.git`. One case remains: a Cargo `target` directory,
  whose roots come from units; it applies alike to rows, prefixes and R-4.2 candidates (adopted U-4a), so this rule does not cause it. The rule has no
  unit lookup: it reads one stored, Plan-wide prefix set, and a path under it is never a candidate (H/plan.rs:2184-2186) [R]/[D].
- Effect on the other layout of the class: a root under the unit but outside an explicit `pathPrefixes`, which PLAN-PROGRAM-ROOT §3 lists
  as owed, is admitted too. That is the same rule, not a second change [D].
- Laziness: the old test ("in the cell's scoped set") implies (a), (b) and (c), because the cell's scoped set requires snapshot
  membership, `in_scope` (excluded prefixes included), a row and no §5 exclusion (MODEL:259-275) [R]. So implementations test the old
  set first and evaluate the rule only on a miss. The miss branch never runs for any Plan that commits today [D].

## 2. The amended text (erratum form)
Search: `grep -n -i <pattern> ENC`, with hit counts: `under the cell` 1, `cell workspace` 1, `scoped` 6, `extent` 16, `programRootFiles` 1,
`first-party` 8, `candidate` 5, `immutable` 0, `successor` 0, `whole monorepo` 1. That gives 24 distinct lines. `scoped` also matches
`scopeD`igest (:13, :15, :103) [R]. r2 reran all ten: every count and line list is the same, and the table below is whole [R].

**E-1 (ENC:172), replace** "File and package candidate extents are derived and compared to `binding.extents` **before** the U-available branch;
every extent path must be a first-party scoped snapshot member." **with** "File and package candidate extents are derived and compared to
`binding.extents` **before** the U-available branch; every extent path other than a symbol extent path of an available TS/JS binding must be a first-party scoped snapshot member under the cell `workspaceRoot`. A path named in an available
TS/JS binding's `programRootFiles` is a member of that binding's symbol extent iff it has a code suffix, it is a snapshot member, its membership row exists and is not excluded by §5, and it is under no `excludedPathPrefixes` entry; the cell
`workspaceRoot`, `pathPrefixes` and `workspaceRoots` do not bind it (TSR-1 R-4.2: roots may lie outside the unit's directory). A root that is not a snapshot member, has no membership row, has an excluded row or lies under an excluded prefix
refuses `ENUMERATION_BINDING_EXTENT_PATHS` whatever its suffix and is never dropped; a root that is a snapshot member, has a membership row not excluded by §5 and lies under no excluded prefix, and has no code suffix, is not a member and is filtered, as today. (An available TS/JS binding: non-null universe, in a
cell whose `languageMode` is `ts-tsconfig`, `js-allowjs` or `js-synthesized`; ENC:24.)"
**E-2 (ENC:132), replace** "| symbol | Selected program/grammar **code** scope only |" **with** "| symbol | Selected program/grammar **code** scope only;
a TS/JS program root may lie outside the cell's scoped set (§8) |".
**E-3 (ENC:49), keep the sentence and add after** "...the Plan does not silently expand either to the whole monorepo." **:** "A TS/JS program
root outside the cell workspace (§8) is not a member of this census: like any other program file outside the cell, it is a clone candidate only of
a cell whose workspace contains it." This states the omission instead of leaving it silent. Reason: the census is per root, not per program. It is
built from the cell's file extent (H/plan.rs:1756-1760; PP/plan_census.rs:2-5) [R], so files that a program imports from outside the cell are not
candidates today either. Making the census follow roots would make it depend on the program, which is new work outside this unit [D].

| ENC line | Hit (pattern) | Disposition |
|---|---|---|
| 13, 15, 103 | `scopeDigest` (scoped) | not amended: a digest join, not an extent |
| 24 | extents[] of an available binding | not amended: which kinds, not which paths |
| 49 | census under the cell workspace; whole monorepo | amended by E-3 (addition; census law kept) |
| 51, 53, 65 | host extents populated for unavailable/unselected | not amended: the fallback symbol extent stays cell-bounded, now by E-1's general sentence (only an available TS/JS symbol extent is exempt) |
| 81 | host re-derives default-unit extents | not amended: roots stay Plan-selected; the host never re-derives programs |
| 115, 117, 118 | cardinality; file totality; package candidates | not amended: file/package law |
| 119, 120, 123 | complete symbol `examinedPaths` = extent; partial ⊆ extent | not amended: still true against the new extent |
| 129, 131, 133 | kind table: header, file, package | not amended |
| 132 (table row; found by reading the table at :129-133) | symbol row | amended by E-2 |
| 147, 170 | first-party manifests; subject minting | not amended |
| 172 | symbol extent = `programRootFiles`; every extent path scoped | amended by E-1 (general sentence, one exemption) |
| 174 | excluded `.` gives an empty extent | not amended: under E-1 clause (c), `.` excludes every root, consistently |
| 178, 186 | complete symbol totality; host recomputes extents | not amended |

MODEL search: `file_set` 0, `file_extent` 2, `symbol_extent` 3, `ExtentPaths` 0, `binding-extent-paths` 0, `scoped` 10, `path_under` 0,
`candidateSourcePaths` 1, `census_paths` 0, plus `fp_set` 3 [R].
| MODEL line | Today | Change |
|---|---|---|
| 259-275 `_first_party_scoped` | the cell-root-bounded scoped set (file helper) | unchanged; stays the file and fast-path set |
| 288 `scoped = …` in `host_symbol_extent` | computed for every mode | unchanged |
| 316-319 TS arm `if p not in snapshot_paths or p not in scoped` | fault for any root outside the cell | on a miss of `scoped`, admit iff `p in snapshot_paths`, `by_path.get(p)` exists, `not _excluded_row(row)`, and no excluded prefix covers `p` (the excluded half of `_in_scope`, :182-187); else fault. The arm is entered only with a dict universe in a TS mode (:303-307), so it is the exempt class |
| 305-306 syntax-only; 291-301 fallback; 323-334 Rust (`p in scoped`, a silent filter) | cell-bounded | unchanged (S3) |
| 731-732 `file_ext`, `fp_set` | cell file extent | unchanged |
| 767 candidate paths `not in fp_set` | census under the cell | unchanged (E-3) |
| 838-841 every extent path `not in fp_set` | applies to all kinds | only where `e["kind"] == "symbol"`, `available` (:739) and `cell["languageMode"] in TS_MODES` (:55; both are in scope in the binding loop, :825-844), test only `p not in snapshot_paths`; every other extent keeps `p not in fp_set` (Rust, syntax-only, fallback, file, package); the equality with `derived_ext` at :842 then enforces the rule for the exempt class |
| 373 `project_named_packages` scoped | file-kind | unchanged |
These are MODEL's own lines. The successor edits the copy of the current selected reference (section 10), whose line numbers I did not read [D].
TSR R-4.2 stays exactly: "Roots may lie outside the unit's directory where the specs name them, as TypeScript allows. Membership (U-3) is
unchanged." (TSR:734-735) [R].

## 3. A file analysed in two units
- Subjects are keyed by universe, kind and native id (ENC:170; the atom occupancy key includes `targetUniverse`, cited at E1:61-62) [R]. A root
  that is also another unit's file is a symbol subject in the naming program's universe. Its file subject stays with its U-3 unit (E1:52;
  TSR:734-735) [R]. The two are distinct subjects with no collision [D].
- Findings: a symbol finding names the subject of one universe and is attributed to that program's unit. Counts: a rule or total that sums
  across universes counts the file once per universe. This is the effect E1 records: "A rule that counts across universes counts these files
  twice" (E1:62-63) [R].
- Fixture: `.projenrc.ts` is a symbol subject of `projenrc` only (the root program's roots are `src/**/*.ts`), and a file subject of `.`.
  No symbol is counted twice there (PLAN-PROGRAM-ROOT:14, :42) [R]/[D].
- E1 as it stands covers nested units only. Its bullets say "Nested units" (E1:49-52) and a JavaScript monorepo with nested packages
  (E1:56-63), and its disclosure decision O3 is about `js-synthesized` (E1:70) [R]. Sibling units (`apps/web` including `../other/**`) need
  words [D]. **Disclosure sentence** (successor README and the milestone record): "A file that more than one unit's configuration names as a
  TypeScript program root, whether the units are nested or siblings, is analysed once in each such program's universe; its symbol facts and
  findings are attributed to each program's own unit, a rule or count that aggregates across universes counts it once per universe, and its
  file subject belongs to its U-3 unit alone. A root outside the directory of the unit that names it is a clone candidate (`clones-near`, `clones-cross-tsjs`) only of a cell whose workspace
  contains it; where no cell's workspace contains it (for example the naming unit and no root unit), it is analysed for symbols but is a clone candidate of no cell in any Run (E-3)."

## 4. Lazy, and the TypeScript arm only
- Host (PP/plan_extents.rs:101-124): `program_symbol_extent` gains `rows: &RowMap` and `excluded: &PrefixSet`. Per root it runs
  `set_contains(files, path)` as today. On a miss (today `inside = false; Stop`, :109-112) it runs `under_any(path, excluded)` and
  `row_lookup(rows, path)`, admits on (no prefix and a row with `!row_excluded`), and otherwise returns `None` [R]/[D]. Snapshot membership
  holds by construction, because roots come from `candidate_flags` over `snapshot.keys()` (H/plan.rs:2178-2188) [R]. `ExtentBase`
  (H/plan.rs:1644-1652) keeps `excluded`, which `extent_base` receives and today drops (:1683-1689) [R].
- Evaluator (EV/enumeration.rs:226-238), only in the TS/JS arm, which is reached only with an object universe and a TS/JS mode (:203-243): so the exempt
  class is known there with no new test. At the `!scoped.contains(path)` test (:231), on a miss, look up `membership[path]` (built at
  :169-171) and the excluded prefixes. Spend 1 step, plus 1 per excluded prefix compared (the same spend as `in_scope`, :121-125). Refuse
  only if the rule fails [R]/[D]. EV/enumeration_join.rs:745-750: skip the `file_set` test only for `kind == "symbol"` when `available` (:553) and `mode`
  (:482) is one of the three TS/JS modes (`ts`, :659, is local to the `if available` block, so the test re-states it); every other extent keeps it.
  `paths != derived` (:758) still compares against the rule-built symbol extent [R]/[D]. Host (PP/plan_extents.rs:101-124) is called for an available
  TS/JS binding's roots only (H/plan.rs:1806-1820, as r1 read it; not re-read by r2) [D].
- Model: as section 2. The Rust arm (EV/enumeration.rs:255-257; MODEL:332), the syntax-only arm (:217-222; MODEL:305-306) and the fallback
  arm are not touched [R]. Rust `#[path]` module outside its crate: today its ownership path is silently filtered by `scoped.contains(path)`
  and is absent from the symbol extent. After this unit the same holds; the asymmetry stays owed (PANEL-A:13, PANEL-B:25) [R]/[D].
- Byte identity: with no miss, every branch, charge and step is today's, so stored records and identities do not change [D]. A Plan whose root still fails the rule spends miss-branch steps before it refuses (none commits) [D].
- Proof obligations (named tests):
  - `ts_root_miss_branch_unreached_without_an_outside_root` (EV): over every `enumeration-fixtures.json` case whose roots all lie in the cell's
    scoped set, the paths, refusals and steps spent equal the case's recorded expectation. No TypeScript case with a root list qualifies today (all
    378 refuse, section 5), so it covers the 576 TS cases with no root list and the non-TS cases. `ts_outside_root_cases_admit_and_commit` (EV, data of
    step 4) is added: cases whose roots pass (a) to (c) and which commit, so that the admit path has evidence (Opus R2, Sonnet R2).
  - `plan_charges_unchanged_without_an_outside_root` (H): the existing recorded charge pins (the price pins, the SEED-PIN-NET-1 pins, and the
    sweeps at H/plan_tests.rs:9206-9211 and `P/crates/plan-alloc-tests/tests/plan_allocation_controls.rs`:533-537) pass with their recorded
    numbers unedited.
  - `rust_path_module_outside_crate_still_filtered` and `syntax_only_symbol_extent_unchanged` (EV).

## 5. Every consumer of the old assumption
Search: `grep -rn` in H, PP, PM, EV and `P/providers/typescript/src/data`, with hits as H/PP/PM/EV/data:
`file_set` 0/0/0/3/0; `file_extent` 3/1/0/0/0; `symbol_extent` 9/3/0/0/0; `ExtentPaths` 4/0/0/0/0; `binding-extent-paths` 1/0/0/0/0;
`scoped` 123/10/3/10/0; `path_under` 0/1/2/0/0; `candidateSourcePaths` 4/0/1/8/0; `census_paths` 3/1/0/0/0. MODEL is in section 2.
| Site | Assumes | Change | Test that inverts or is added |
|---|---|---|---|
| EV/enumeration.rs:231 | TS root ∈ cell scoped | miss branch (section 4) | H/plan_tests.rs:4592-4606 (evaluator half: `apps/other/c.ts` becomes ADMITTED) |
| EV/enumeration_join.rs:745-750 | every extent path ∈ cell `file_set` (:540) | exempt a symbol extent of an available TS/JS binding only | new join test with an outside root (admit); one with an unavailable binding's outside path (still refuses) |
| EV/enumeration_join.rs:606-609 | census ⊆ `file_set` | none (E-3) | none |
| EV/enumeration.rs:257, :205, :218 | Rust, fallback, syntax-only ⊆ scoped | none | section 4 tests |
| EV/enumeration_join.rs:976 (examined ⊆ own extent); EV/execution_inputs.rs:1904-1916 (census shape) | not the old assumption | none | none |
| EV/enumeration.rs:709; H/fact_admission/inventory.rs:407; H/fact_admission/capture_world.rs:544 | file-kind projection | none | none |
| PP/plan_extents.rs:101-124 (and header :7-8) | root ∈ file extent | miss branch, two new parameters | H/plan_tests.rs:4607-4615 (host half inverts) |
| PP/plan_extents.rs:18-98, :173-191 | in_scope, scoped_paths, file_extent, census | none | none |
| H/plan.rs:1644-1704 | `ExtentBase` lacks `excluded` | keep it | none |
| H/plan.rs:1661, :1806-1820 | `ExtentPaths` = "root outside the file extent" | new call; the comment says "a root failing ENC:172's root rule" | refusal cases: `apps/web/secret/s.ts` (excluded prefix), `apps/web/sub/n.ts` (nested-project), `apps/web/dist/x.js` (host-ignore), a non-snapshot path |
| H/plan.rs:1289 (key mapping); :1756-1760, :1961 (census from the cell file extent) | — | none (E-3) | none |
| H/plan.rs:2171-2188 | candidates (rows, excluded only) | none: the rule's twin | none |
| H/plan_tests.rs:4285 | host = evaluator projections | add an outside-root case | added |
| H/plan_tests.rs:4531 | near-limit symbol extent | none | none |
| H/plan_tests.rs:9199-9230; plan_allocation_controls.rs:533-537 | `program_symbol_extent(r, f, m)` signature | pass rows and excluded; inputs keep no miss | numbers unchanged |
| PM/plan_paths.rs:19, plan_api.rs:25, plan_records.rs:312, plan_passes.rs:57-59; H/plan_ts2.rs:845, plan_ts2_tests.rs:3992 | primitives; census key charge | none | none |
| `providers/typescript/src/data/run.ts`:75-76 | extent = roots (no clip) | none: already the new law | none |
| `P/crates/host/tests/fixtures/enumeration-fixtures.json` | generated from the old model | regenerate (section 10) | 954 TS symbol cases, 378 with a root list: all 378 refuse today; 198 change `paths`, 60 admit only a non-code root (no path change), 120 admit nothing; none that changes commits today (two reviews' scripts; r2 did not rerun them) [D] |
| Not classified one by one | the other 115 `scoped` hits in H | from the listing: non-test hits are allocator or ledger scopes and npm "scoped" packages; test-file hits are not classified, except Symbol tests H/plan_tests.rs:4314-4318, :4470, :4501 (may lie inside the :4285, :4531 sweeps) and `native_owner_tests.rs`:1744 (drives from the fixture; moves with step 4) (Sonnet R3; not re-read) | — |

## 6. No late disagreement
- Today the full join runs only at J-eta, after the launch (EV execution_capture, RT:9) [R]. A refusal there ends on a host-invariant row (RT:9) [R]. Today's Plan step runs no join of the cells: "The Plan step runs only `check_plan_pack` (plan.rs:1295-1358), not the join" (RT:9, the line r2 cites), and the pack join itself, `pack_join`, is `#[cfg(test)]` (H/plan.rs:1302) [R].
- DROPPED (PRE-8, the lead's ruling after the r2 reviews): r2's production Plan-time run of `join_cells` and its precharge. Opus N1 and N2 refused its charge (S = 1024 is taken from test-only code; the "exact maximum" counted steps only). The red team's S2 asked for a verification, not a production pass: "run a Plan-time differential of the full join on the constructs record before the launch, and add a test per consumer" (RT:9). The mechanism is that verification as tests; the unit adds no production join and no production charge [D].
- (i) A test per consumer of section 5's table: `H/plan_tests.rs`:4592-4606 and :4607-4615 (the evaluator and host halves, inverted), the outside-root case at :4285, the four refusal cases of the `H/plan.rs`:1661, :1806-1820 row, the new join tests of the `EV/enumeration_join.rs`:745-750 row (an outside root admits; an unavailable binding's outside path refuses), and section 4's named tests (`ts_root_miss_branch_unreached_without_an_outside_root`, `ts_outside_root_cases_admit_and_commit`, `plan_charges_unchanged_without_an_outside_root`, `rust_path_module_outside_crate_still_filtered`, `syntax_only_symbol_extent_unchanged`) [D].
- (ii) A TEST-ONLY Plan-time run of the evaluator's cell join over the Plans the host builds for outside-root layouts: the fixture's shape (a unit whose one root is one directory up, with and without a root unit), a sibling unit's file as a root, a root that belongs to no unit, several roots of which one is refused, and one case per refusal of the rule (an excluded prefix, a §5-excluded row, a rowless path, a non-snapshot path). For each Plan it asserts that the join's result equals the host's: the join's refusals hold `ENUMERATION_BINDING_EXTENT_PATHS` iff the host ends the Plan on `enumeration-plan.binding-extent-paths` (H/plan.rs:1289) [D].
- Its model is `pack_join` (H/plan.rs:1296-1312, read): `#[cfg(test)]` (:1302); entry, the evaluator's public `check_plan_pack` over `RetainedInputs` built from the just-built Plan's records; budget `STEPS` 1024, `DEPTH` 32, `DESCRIPTOR_WORK` 4 MiB, charged first in the C9 form (:1311-1313); it is called from `plan_tests.rs`:829 [R]. The new test calls `inspect_enumeration_join(&inputs, plan_id, &[], budget)` (EV/enumeration_join.rs:1415), already `pub` and re-exported (evaluator `lib.rs`:110-112); `join_cells` (:445) stays private, so no evaluator visibility change is known to be needed. With no inventories the result also holds `ENUMERATION_INVENTORY_MISSING_RECORD` (:1222), so the test reads the extent-paths key only [R]/[D]. A visibility change, if section 11 item 11 finds one, is a production-file change in the evaluator, named for the code unit [D]. No recorded charge moves: the test is charged to no production meter [D].
- (iii) The lead's real attempt over the fixture's stored tree, before any Run of record: section 11 item 5's print (rule C6) [D].
- RESIDUAL [R]: a host and evaluator disagreement on a layout no test covers is not found at the Plan. It surfaces after the launch, at J-eta: an `Enumeration` refusal with no origin ends `keyed(KeyedRow::HostInvariant, "j3d-ts.enumeration-refused:<keys>")` (H/durable_run/refusal_end.rs:909-933; `execution_end` :888), that is `SYSTEM.OUTCOME.ILLEGAL_STATE`, `Fault::HostInvariant`, `HostInvariantViolated`, with the key in the operational record only (H/outcomes.rs:1375-1383, :503-506).
- [R] Committed at that end, as read: the termination carries no runId, executionId, authority, coverageId or signal (`Termination::of`, H/outcomes.rs:452-484; this arm sets none of them). NOT ESTABLISHED: which records the host retained before J-eta (the provider's stage returns, the admitted inventories, the Plan) and whether any outlives the refusal: section 11 item 12.
- [R]/[D] Same class as every other extent rule today: the Plan step runs no join (RT:9, above), so for those rules too a host and evaluator disagreement shows only at J-eta on this row. What is new is that the host now admits outside-root Plans that it refused at the Plan (RT:9: "the host's `ExtentPaths` ... refuses at the Plan"), so they join the class [D]. Only Plans that take the new branch can newly disagree; every other Plan is byte-identical, and its agreement is already covered by H/plan_tests.rs:4285 and the corpus [D].
- Why this answers S2 (RT:9: "Any host/evaluator disagreement now surfaces AFTER the launch, as a host-invariant row"): (i) is its "test per consumer", (ii) is its Plan-time differential run as a test over the layouts the unit admits, and (iii) is the run on the constructs record before the launch. Together they find a missed site before any Run of record. They do not make a late disagreement impossible; that is the residual above [D].

## 7. Bounds
- N units each naming the whole project: each symbol extent ≤ the candidate set ≤ the snapshot [D]. The only Plan bound is the summed exact
  record bytes against `MAX_BYTES` = 4 MiB (`P/crates/identity/src/canonical.rs`:5), checked before each copy (H/plan.rs:1771-1779,
  :1812-1816) [R]. Past it the Plan ends `HostInvalid("enumeration-plan")` (H/plan.rs:1291) [R], so the user sees a host-invariant row at the Plan.
- That row is the existing RecordSize member of the class (PLAN-PROGRAM-ROOT:36), which one root unit `.` over a large monorepo already reaches.
  The rule widens who reaches it but adds no new kind of end [D]. Lookup work before the check is ≤ roots × (one ancestor scan + one row
  lookup) [D].
- Provider work: compilation is metered per stage on six dimensions (`run.ts`:63-68) [R]. The rule adds no provider work, because the roots
  are compiled today anyway [D]. Whether a Plan-side admission bounds a program's source-file count before the launch: not established
  (section 11).
- This unit adds nothing for bounds. The user row for RecordSize, together with CensusLimit, TomlUnpriced and more than 128 bindings, stays on
  the dated plan's owed list ("the other lawful layouts that end on a host-invariant row", DEC:59-60) [R]/[D].

## 8. Prices
- Priced code touched: only PP/plan_extents.rs `program_symbol_extent` (:101-124) and its caller H/plan.rs:1806-1820 [R].
- Today, per available TS binding: Σ_r [`set_contains`(files, r) + `has_code_suffix`(r) + (copy + insert if code)], stopping at the first
  miss (:106-122) [R].
- New: the same, plus Σ over missed roots r of [`under_any`: `visit(1,|r|)` + up to (d(r)+1) `set_contains` of r and its ancestors, stopping
  at the first hit (PM/plan_paths.rs:333-336), + `row_lookup` = `lookup(members, |r|)` (PM/plan_paths.rs:133-135)], plus copy and insert for
  admitted code roots [R]/[D].
- Recorded charges that can move: only those of Plans with M > 0, and there are none recorded today, because every such Plan ended
  host-invalid at its first miss [D]. Charges for a Plan with M = 0 are identical term by term [D].

## 9. Stored records and identities
- `EnumerationPlanV1` keeps `schemaVersion=1` (ENC:15) [R]. The shape does not change. Only Plans that today cannot exist carry a new kind of
  path [D]. A bump would change the bytes of every Plan and break section 4 [D]. Accepted and disclosed instead: an older reader refuses a
  new outside-root Plan on re-join, since replay re-runs the join with compiled law (RT:27). Nothing is released (DEC:76) [R].
- Identities that move: for Plans with an outside root, the EnumerationPlanV1 bytes, hence its parameter digest (ENC:9), the PlanId and
  everything downstream. For all other Plans, none [D].
- Is the law's text inside a recorded identity? ESTABLISHED that neither the contract's nor the model's sha256 appears anywhere in the
  product tree (`git grep` of both digests: 0 hits). The file names appear only in comments of three .rs files and one schema note
  [R, grep]. The evaluator's compiled law is the product's own `enumeration-registry.json` (EV/enumeration_join.rs:1252) [R]. The rule
  reuses `ENUMERATION_BINDING_EXTENT_PATHS`, so that file need not change [D]. NOT ESTABLISHED: whether `design-lock.json`'s own digest
  (`08ebe288…`) reaches a Run-recorded identity, for example through a build ID (section 11).
- Immutability: ENC has no hit for `immutable` or `successor` [R]. The design lock's 24 `immutab` hits are all in unrelated item
  descriptions (for example `design-lock.json`:10907, :11207) [R]. The binding rule is structural, not textual: the lock pins
  `candidate-subject.v45.json` by sha256 (`design-lock.json`:5-9), and that manifest pins both texts (v45:5603-5617) [R]. Answer: the texts
  change only by a successor chained through `contractSuccessors` (`design-lock.json`:6021). This is how the three model successors did it:
  each names foundation `enumeration_model.v1.py` 69b0eee3 or its successor as parent, while v45 still pins 69b0eee3 [R].

## 10. The successor chain and its size
Order. Steps marked ARCH write the design repository and need the OWNER'S LEAVE.
1. ARCH (design lane): a new successor directory (name to be chosen, for example `docs/implementation/m3/enumeration-program-root-extent-v1/`).
   Its `successor.json` (about 3 KB) has as parents ENC (24,366 bytes, b7858bc8) and, by this record's reading, the latest enumeration model successor read, `m2/enumeration-locator-totality-reference-selection-v1/successor.json`
   (3,210 bytes, sha256 fdeff745…), whose reference copy is 50,678 bytes, a02960c6 [D]. Parents as read in each `successor.json` [R]: locator-totality has TWO (integer-profile; `native-runtime-selection-v18`); integer-profile THREE
   (capability-totality; enumeration-totality; `native-runtime-selection-v17`); enumeration-totality THREE (foundation MODEL 69b0eee3; capability-totality; v17); v17 FOUR (foundation MODEL; capability-totality; `v16-r2`; inventory v25; it is the only
   `native-runtime-selection-v*` record whose text names `enumeration_model`, by one `grep -l`); v18 THREE (integer-profile; v17; inventory v26); v19 THREE (locator-totality; v18; inventory v27); v20 TWO (v19; inventory v28). The latest record in `m2` is
   `native-runtime-selection-v43`; v21 to v43 were not read. So a later record DOES take locator-totality as a parent (v19, then v20 names v19), and which record selects the current enumeration reference is not established (section 11 item 1). Candidates:
   - README with E-1 to E-3 and the section 3 sentence: about 120 lines.
   - `reference/enumeration_model.v1.py`: a copy of the selected reference (50,678 bytes, a02960c6) with about 25 changed lines.
   - the amended contract copy: 24,366 bytes plus 3 edits.
   - evidence: a case set showing old = new on every case with no miss, plus outside-root cases, with a check script (about 100 lines) and
     `result.json`. Its scale is the earlier sets' (cases.json 793,830 bytes; locator cases 38,804 bytes xz) [R].
   The earlier successors' evidence is not regenerated: each pins its own reference [R]/[D]. Re-running their checks against the new
   reference is advised. Machine minutes: not established.
2. ARCH: a subject manifest, the two reviews and the unit assent. Each is 1-6 KB, by the shape of the m2 entries (`design-lock.json`:6750-6765) [R].
3. P: one `contractSuccessors` entry in `design-lock.json` (870,349 bytes; +22 lines), then the design verification (`tools/verify_design.py`). Whether
   generated sources must be regenerated after it is not established. `candidate-subject.v45.json` and its :5604-5616 are NOT edited [D].
4. P: regenerate `enumeration-fixtures.json` (2,842,447 bytes; 3,712 cases; 198 of the 378 TS symbol cases change, all 378 refuse today, by two reviews' re-derivation
   over its data [D]; add cases that admit and commit) and its pin `tools/security/check_source_map_data.json`:206 (1 line). Check the join fixture (1,352,180 bytes; 20
   `ENUMERATION_BINDING_EXTENT_PATHS` expectations; whether any flip is not established) and its pin :207.
   The generator and its minutes are not established.
THE CUT: the two parts are ONE unit on ONE branch with one lane and one review (rule A11), written in sequence after steps 1-3; the unit integrates whole (line counts include tests):
- Part 1, about 300 lines: the evaluator. The miss branch (EV/enumeration.rs), the per-kind join test (enumeration_join.rs), evaluator tests
  (admit an outside root; refuse for excluded prefix, §5 row, rowless and non-snapshot roots; Rust and syntax unchanged), step 4's fixture
  regeneration (data), and the two named tests of section 4 for the evaluator.
- Part 2, about 450 lines: the host and the priced module WITH the test-only differential of section 6 (ii). `ExtentBase.excluded`, `program_symbol_extent`'s miss branch, the H/plan.rs call
  and comment, the inverted H/plan_tests.rs:4592-4615 with four refusal cases, the outside-root case at :4285, the two sweeps, and
  `plan_charges_unchanged_without_an_outside_root`. THIS IS THE FIRST PART THAT MAKES THE FIXTURE'S STORED TREE PASS THE PLAN [D].
  The differential is about 150 of the 450 lines: a `#[cfg(test)]` test beside `pack_join` that builds the Plans of the layouts named in section 6 (ii), calls `inspect_enumeration_join` and compares with the host (a visibility change in the evaluator is not known to be needed; section 11 item 11) [D].
Total: about 750 code+test lines in 2 parts (r2: about 900 in 3, with a production join that is dropped); ARCH about 220 text lines, 25 model lines, an evidence set; 2 regenerated fixtures (about 4.2 MB) [D].

## 11. Not established, and the observations that settle each (the lead runs them; nothing is committed)
1. Which record selects the current enumeration reference, and whether a record after v20 takes locator-totality or a later enumeration record as a parent: `grep -l "enumeration-locator-totality-reference-selection-v1/successor.json" ARCH/docs/implementation/m*/*/successor.json`, then read the latest hit's parents (r2 read v17 to v20 only).
2. The selected reference's line numbers for the two changed tests: `grep -n "p not in scoped:\|p not in fp_set:" ARCH/docs/implementation/m2/enumeration-locator-totality-reference-selection-v1/reference/enumeration_model.v1.py`
3. The fixture generator and its machine minutes: `git -C P log --stat -1 8e0b2ce8 -- tools` and `git -C P grep -l "enumeration-fixtures" -- tools`.
4. Join-fixture flips (20 expectations): after Part 1, run `cargo test -p opensip-host enumeration_join_rederives_population` and read its diff.
5. That the fixture's Plan admits the root and the J-eta join agrees (after the unit's code, before any Run of record). Uncommitted, in H/plan.rs, before
   `let roots = pc::texts_of(roots, m)?;` (:1809) add `let dbg_roots: Vec<String> = roots.to_vec();`, and as the first line of the
   `Some(s) =>` arm add `eprintln!("PROGRAM-ROOT-ADMITTED unit_root={:?} roots={:?}", root, dbg_roots);`. In EV/enumeration_join.rs, after
   the `for f in s.refusals() { fault(faults, f) }` loop (:736-738), add
   `eprintln!("JOIN-SYMBOL refusals={:?} paths={:?}", s.refusals(), s.paths());`. Expected: `unit_root="projenrc" roots=[".projenrc.ts"]`, a
   JOIN-SYMBOL line with empty refusals whose paths hold `.projenrc.ts`, and the Run committing end to end.
6. A Plan-side bound on the provider's source files for N whole-project programs: read where the Plan sets the stage budget's `sourceFilesVisited`.
7. Whether the lock's digest reaches a Run identity: `git -C P grep -n "design-lock\|08ebe28857" -- 'crates/*/build.rs' 'crates/*/src' | grep -v _tests`
8. Whether `P/tools/typescript-boundary/tests/fixtures/product/design-lock.json` (it holds the v45 pin) must follow step 3: read its test.
9. Settled by r2 (section 1: the residual is empty for `node_modules` and `.git`; only Cargo `target` remains, U-4a); kept so that item numbers stay.
10. Whether `jsRootFiles` ⊆ `programRootFiles` (provider `run.ts`:75-76): read both lists in the profile; if not, the rule's wording must cover `jsRootFiles` (not decided here).
11. Whether the Plan's assembled records are enough inputs for the section 6 (ii) test: read `read_inputs` (EV/enumeration_join.rs:78-304: plan, snapshot, analysis spec, scope, membership, enumeration plan) against `AssembledPlan` (H/plan.rs:243) and the harness at `plan_tests.rs`:829; a missing record or visibility is named for the code unit.
12. What a late J-eta refusal leaves committed (section 6, the residual): read where `AnalysisRefusal::Execution` (H/durable_run/refusal_end.rs:270) is consumed and `finalization.rs`:139; the observation is whether any Run, evidence or custody record exists after the refusal.
