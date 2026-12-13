# ERRATUM E1b part 1, r4: when a project may hold a `Cargo.toml` (erratum to DISCOVERY-FLAGS-E1a r4 and M3-B r10)
**Status: r4, adopted 2026-12-13 by the lead's receipt beside it (`ADOPTION-E1b-part-1.md`).** It words the decision
LD-DEC-61 (items 1 to 9, with its amendments 1 and 2) and replaces r1 to r3 whole. Author of r2: Claude
claude-opus-5-5/medium; r3 is r2 with the corrections of its two reviews, made by the lead (claude-opus-5-5/high); r4 is
r3 with the four wording repairs of its two confirmations. Part 2 is not written yet.

```text
Capability route: R2-DEEP
Codex: gpt-6.1-sol / high
Claude: claude-opus-5-5 / medium
Claude long-horizon lead: claude-opus-5-5 / medium
longHorizonLead: false; one author
Escalate when: two accepted texts contradict each other
Escalation route: R3-FRONTIER
Independent review: two separate sessions: Opus 5.5 medium and Gemini Neon (blind)
Review strategy: CROSS-VENDOR (Gemini Neon is the other vendor)
De-escalate when: the text is adopted and only code remains
Exceptional authorization: none
```

**What it amends (no file is edited):** E1a (`m3/errata-2026-11-14c/ERRATUM-DISCOVERY-FLAGS-E1a.md`): item 1.3's list of
the flags needed (E1a:153-154), item 7's first sentence, item 7.1, control 8.12, and the line "U-2 ... not reached under
E1a" (E1a:611). M3B (`m3/config-discovery-b/PROPOSAL.md`, sha256 `c1d7be04...`): item 14's U-2 row (M3B:582), for
discovery only.
Design read at `2eec3364`, code at `ea746ba1`. Short names: `h/` = `crates/host/src/`, `hp/` =
`crates/host-priced/src/`, `id/` = `crates/identity/src/`, `sec/` = `crates/security/src/`, `pr/` =
`providers/rust/src/`; NE = `native-evidence.md` and SL = `security-and-lifecycle.md`, both in
`docs/v2/contracts/product-v1/`. C1 is E1a's first Codex verdict, quoted from E1a, not opened. The GATE is E1a item 7.1.
A MARKER is a file that shows a unit. The LEND is the list of markers and files that security's discovery step gives the
host. The METERED READER is `parse_toml_metered` (`id/toml_metered.rs`:434).
## A. The facts
1. **Read (i): what does the Rust bind do with an empty member list? IT ACCEPTS IT. No refusal.** `universe_request`
   (`h/plan_rs_manifests.rs`:204) only checks the upper limit (:228), reads no manifest (the loop at :244 runs zero
   times) and returns no edition and no crate root (:265-273). Its caller `unit_leg` (`h/plan_rs.rs`:429) goes straight
   on to `bind_rust_universe` (:436), which has an upper limit for crate roots and editions and no lower one
   (`hp/rust_universe.rs`:188, :211); tests assert that none of either passes its checks
   (`h/rust_universe_rows_tests.rs`:429, :443, :485). The evaluator's loop over the roots then has nothing to refuse
   (`crates/evaluator/src/native_universe.rs`:635). The first stop is in the provider, after the Plan: it wants exactly
   one root (`pr/data/crate_request.rs`:135-137, `root-count`) and answers `Unavailable`, every requested entry
   `unknown` (`pr/data/analysis.rs`:13-17, :103-105). So it is neither a refusal nor a full answer. No production Run
   does this today: the leg needs a witness that "has no value in a production build" (`h/plan_rs.rs`:6-7). How the Run
   as a whole would close: NOT FOUND.
2. **Read (ii): which code takes a project's `Cargo.lock` into the Plan? No production code does yet.** The parts exist:
   `read_lock` reads the sealed bytes (`h/imports.rs`:198; "No production caller yet", :196-197); the dependency set
   writes their digest as `lockfileIdentity` (`crates/evaluator/src/dependency_admission.rs`:659-664); the mint copies
   that record (`hp/rust_context.rs`:2455); the bind compares it with the snapshot (`hp/rust_universe.rs`:238-257).
   `lock_check` (`h/plan_rs_manifests.rs`:991) is called by its test only. **Does anything check for a parent manifest?
   ABOVE THE PROJECT: NOT FOUND.** Inside the snapshot, yes: the mint and the package check walk up from the unit and
   stop at the snapshot's root (`hp/rust_context.rs`:808-836, :2567-2592), and the mint refuses a `package` table that
   holds `workspace` (:800-803). The workspace copy writes snapshot rows only (`h/cargo_workspace_copy.rs`:601-604).
3. The gate ends on the first lent path named `Cargo.toml`, before any capture
   (`h/analysis/discovery_source.rs`:154-168), on `j3d-ts.discovery-flags-unimplemented:cargo`
   (`h/durable_run/refusal_end.rs`:333).
4. `rust_provider_admitted`, "whether an admitted closure could enumerate a Rust tuple", has "No lend yet"
   (`h/durable_run.rs`:115-118). It is a fact of the installation, not of the project.
5. `is_cargo_workspace` is read at `h/discovery.rs`:806 (explicit roots) and :859 (the unit's kind), each time as `==
   Some(true)`: a `None` silently becomes "package". Production always writes `None` (`discovery_source.rs`:205).
6. A marker that fails file custody is recorded as an excluded unit (`sec/custody/discovery_scan.rs`:1928-1941), but the
   lend's marker list is made from every regular file of the walk (`sec/custody/discovery_step.rs`:259, :324-331,
   :351-357). So a root `Cargo.toml` over 4 MiB is excluded AND still in the list.
7. Passing the gate is not enough for the smoke Run: the next step selects only TypeScript and JavaScript programs
   (`h/analysis/programs.rs`:97) and ends when there are none (`h/analysis.rs`:262, :326-338).
## C. The text
### 1. When the gate does not fire
**Old.** E1a:474-476: "The gate fires when any path in the step's lend (`marker_paths()`) has the basename `Cargo.toml`,
wherever it lies and whether or not it would decide a unit, before candidate identification, before any graph is read
and before any `discover_units` work." E1a:466-467: "If a lent `Cargo.toml` marker is present, ... end before deriving a
placeholder kind".
**New.**
- 1.1 "The `cargo` gate does not fire when ALL of these hold: (a) the Run has an admitted Rust provider; (b) discovery
  is automatic: no explicit root is given, and `.` counts as an explicit root; (c) `boundaries.custody_excluded_units()`
  is empty, exactly that list: nested repositories and nested projects do not count; (d) the only lent marker is the
  project root's `Cargo.toml`."
- 1.2 "In every other case item 7.1 stands unchanged: the same point, the same charges, the same key, reason `cargo`.
  The gate stays implementation unavailability. A request whose lend holds no `Cargo.toml` is not changed. Item 7's
  first sentence and the line at E1a:611 are read with the same exception."
- 1.3 "The four tests come after the gate's own scan, add no charge and read no byte of a path beyond that scan."
**Rests on.** LD-DEC-61 item 1. E1a:469: "It is implementation unavailability, not malformed user configuration". This
text defines no "Rust request". For 1.3: a list of one path, which the scan found to be a `Cargo.toml`, is the root's
exactly when the path is ten bytes long.
### 2. Condition (a) is interim
**New.** "Condition (a) is interim and says nothing about the project. The provider's presence never changes a unit, a
kind, a digest or a membership row. A Run without the provider is owed an answer (`provider-unavailable`), not a
refusal; the clause falls before the Rust Run of record."
**Rests on.** LD-DEC-61 item 2. NE:3722-3728: "A capability the release merely did not declare available carries
`provider-unavailable` with `capability-missing` only where no more specific deficiency applies", and "Neither case is a
refusal, and neither may be converted into one." INFERENCE (the decision's reading): an installation without the
provider is such a case; NE speaks there of what the release declares.
### 3. The order of the ends
**New.**
- 3.1 "When the gate does not fire, the ends come in this order: the refusals of the marker's capture, as today; every
  refusal of candidate identification; every refusal of the manifest (items 4 and 5), or a failed load of its captured
  bytes (6.2); and only then is any unit constructed."
- 3.2 "The manifest is loaded and read after candidate identification has ended without a refusal, and before the final
  construction. Beside the flags that E1a 1.3 names, the root manifest's `is_cargo_workspace` is now derived there."
- 3.3 "A refused charge is none of these ends: it ends the request where it is met."
**Rests on.** LD-DEC-61 item 3. E1a:151-155 (1.3): "Identify candidate directories and winning markers by the
mode-independent shared rules; derive the flags needed for folding and mode selection; only then construct final
U-1..U-9 output", and "A refusal of candidate identification is discovery's refusal and reads no graph." The code has
this shape: identify, refuse, derive, construct (`h/analysis.rs`:619-676). In part 1 explicit roots keep the gate, so
identification has one refusal left, `native.boundary-inventory-mismatch`, in its late arm `member-not-admitted`
(`h/discovery.rs`:978-988). Its early arm (:694-702) needs an anchor derived from the marker list, and a lone root
manifest gives none.
### 4. What is read, and the kind
**Old.** M3B:582 (U-2): "Cargo workspace folding, parsing `Cargo.toml` `[workspace]` as data with the pinned `toml`
crate".
**New.**
- 4.1 "Discovery reads the root `Cargo.toml` from the bytes its capture keeps, never again from the project, with the
  metered reader in place of the `toml` crate."
- 4.2 "When the manifest has no key `workspace`, and no `package` or `project` table that holds one,
  `is_cargo_workspace` is `Some(false)` and the result is one `cargo-package` unit at the root."
- 4.3 "A `workspace` table, also an empty one, is refused for now as not built yet: the key of item 5, reason
  `workspace-table`. It never passes as a package. A `package` or a `project` table that holds the key `workspace`,
  whatever its value, is refused the same way, reason `package-workspace`. The top-level `workspace` is judged first:
  its reason (`workspace-table`, or item 5's `workspace-not-table`) wins over `package-workspace`."
- 4.4 "When 1.1's four conditions hold, candidate identification reads no Cargo flag and chooses no kind; the final
  construction chooses it. A root manifest whose flag is `None` in the final construction is the host invariant
  `j3d-ts.marker-flag-not-derived`."
**Rests on.** LD-DEC-61 item 4. NE:752-754: "`unitKind` `cargo-workspace` when that manifest declares a workspace,
otherwise `cargo-package`"; NE:745-746: "every choice below is identity". E1a:166-167 (MC8:218): "**One set of bytes.**
So discovery and layout are always derived from the bytes the inventory holds". For 4.4: E1a:438-439 (6.3), "In the
final construction and every later reader, a `None` where 6.1 requires `Some` is a host invariant", and 6.4, by which
the kind may differ between candidate and unit. `project` is the old name of `package`, and the host's own Plan reads it
(`h/plan_rs_manifests.rs`:536). **Proposed** here: the reason names and the order in 4.3's last sentence.
### 5. One key for every refusal of the manifest
**Old.** No adopted text gives these ends. E1a:625-626 says in its own words "Accept a request rejection for invalid
UTF-8, syntax and non-table `workspace`," and then quotes C1: "with an adopted alias/row/remedy before claiming that
public termination".
**New.**
- 5.1 "Every refusal of the manifest ends as operational-failed/4, `SYSTEM.OUTCOME.ILLEGAL_STATE`, on the one key
  `j3d-ts.cargo-manifest-unread`, written with its reason after a colon. The reason is the reader's answer: `syntax`,
  `unsupported`, `duplicate-key`, `table-conflict`, `invalid-utf8`, `byte-limit`, `depth-limit`, `node-limit` or
  `table-limit`; or `workspace-not-table`, for a `workspace` that is not a table; or one of the two of item 4."
- 5.2 "The reason says what the reader answered. This text says of no file whose mistake it is."
- 5.3 "The first refusal decides. The reader stops at its first one; the keys of item 4 are looked at only in a manifest
  that was read whole."
- 5.4 "A limit of the reader stays on the host's side."
**Rests on.** LD-DEC-61 item 5. The answers are the nine of `TomlReadError` (`id/toml_metered.rs`:22-34). The reader is
TOML 1.0.0 (:1); the first review shows files Cargo takes and it refuses, so its answer proves no mistake. For 5.4:
E1a:517-518 (LD-DEC-5 item 1), "A budget or limit crossing on a lawful input is a host defect and stays on the
host-fault route".
### 6. Charges and size
**New.**
- 6.1 "On the discovery ledger, each before it happens: the load of the captured bytes, every charge of the reader's
  schedule, each lookup of a key over the table's number of keys, and the refusal's record, unless its key and reason
  are fixed texts that allocate nothing. A refused charge ends on MJ row 21, also when the manifest is within the
  reader's limits."
- 6.2 "The load's limit is the reader's own `MAX_BYTES` (4 MiB), so a longer capture is `byte-limit` and never a cut
  text read as a whole one. A load that fails for another reason than the ledger ends as a failed marker capture does
  today."
- 6.3 "Over 4 MiB custody's outcome stays, whichever it is: an explicit root refuses, automatic discovery excludes the
  unit and records it, and because the file is still lent, 1.1 (c) keeps the `cargo` gate. Neither is given a reason of
  item 5."
**Rests on.** LD-DEC-61 item 6. E1a:372-373 (MJ:793, row 21): "Discovery or snapshot ledger exhausted |
operational-failed / 4 | ... | `WORK.BUDGET_EXHAUSTED`". The prices exist: `load_captured` (`h/snapshot.rs`:950-984,
which loads at most `limit + 1` bytes) and `id/toml_metered.rs`:302-342; none is set here. SL:126-127: "regular file,
link count 1, at most 4 MiB"; SL:176-178; fact A.6. The table limit (4,096 keys) is not reached on this ledger: it holds
2^21 edges (M3B:500) and each new key costs one edge for each key already there, so a table of somewhat over 2,040 keys
(first review's probe) ends on row 21.
### 7. The seam to the Plan
**New.** "The own root of a `cargo-package` unit is the one package the Plan reads. The unit's record does not change
for this: its `memberPackageRoots` stays empty. An empty member list in the Plan, or a Rust unit that yields no crate
root, is refused before the bind, so it never closes as a success; the joining unit names the key."
**Rests on.** LD-DEC-61 item 7; fact A.1. The Plan takes its members from `WorkspaceUnit.member_package_roots`
(`h/plan_rs_manifests.rs`:201), which is empty for a package (`h/discovery.rs`:872, :906-908). INFERENCE: without this
sentence the joining unit would bind a universe with no crate root, and nothing in the host would refuse it.
### 8. Limits written down
**New.**
- 8.1 "A marker that is a link and stands alone in its folder is in no list, so it does not keep the gate. TypeScript
  and JavaScript files without a lent marker do not keep it either: they get their `no-program-unit-for-language` rows."
- 8.2 "A package whose workspace root lies ABOVE the project, and which does not name it (4.3), passes. Before its
  `Cargo.lock` is trusted, the host must see that no parent manifest claims it: owed to S6a."
**Rests on.** LD-DEC-61 item 8; NE:796-799; fact A.2. Only regular files are lent
(`sec/custody/discovery_step.rs`:310-331). A link beside a regular marker is excluded by custody
(`discovery_scan.rs`:1122-1152), and 1.1 (c) then keeps the gate.
### 9. What part 2 may change
**New.** "Part 2 may widen who passes. It may not change the unit, the kind or the digest of a project that passes now.
It must first settle the member list."
**Rests on.** LD-DEC-61 item 9. NE:755-757 folds "a `Cargo.toml` directory strictly below the root of a
`cargo-workspace` unit", by folder alone; Cargo leaves out excluded and unlisted packages (a panelist's finding, not
checked here).
### 10. Control 8.12
**Old.** E1a:588-589: "a lent `Cargo.toml` anywhere (including one under `tests/fixtures/` that decides no unit) ends on
`j3d-ts.discovery-flags-unimplemented` / `cargo` before any graph read or `discover_units` work".
**New.** "..., unless 1.1's four conditions hold; then the result is one `cargo-package` unit at the root, or an end of
items 3 to 6." **Rests on.** Items 1 to 6.
## D. What the code then needs (estimates; nothing was built)
About 150 product lines and 350 test lines (INFERENCE): the provider fact carried to `observe` (`h/durable_run.rs`:676,
`h/analysis.rs`:401); the four tests, the load, the parse, the lookups; the new ends (`refusal_end.rs`). **For the
author:** the manifest is read where the TypeScript flags are derived, between identification and construction
(`h/analysis.rs`: 619-676); the construction, not `h/discovery.rs`:859, turns the flag into the kind (:1088-1101 has the
form). The explicit arm (:806) and the folding of members are not reached in part 1; vectors that hand in a flag keep
their results.
Tests, each with the rule it turns red for:
1. A TypeScript tree plus a `Cargo.toml` (root, `a/`, `tests/fixtures/crate/`), provider value false AND true: reason
   `cargo`, same ledger level, nothing captured (1.2, 1.3). The false half exists: `h/durable_run_tests.rs`:7679-7757.
2. The smoke tree with the provider: exactly one unit, root `""`, `cargo-package`, its digest that of the captured bytes
   (4.2). Without the provider: reason `cargo` (1.1 (a)).
3. Reason `cargo` for: explicit root `.`; one `a/Cargo.toml` alone; two manifests; a root one beside a `package.json`;
   beside a linked `package.json`; a root manifest over 4 MiB, one with a second hard link and one that others may
   write, and a good root manifest beside a folder that holds a marker and fails custody, each in automatic discovery
   (1.1 (b) to (d), 6.3). ONE UNIT for a lone root manifest beside a nested repository, beside a nested `opensip.json`
   project (each with its own `Cargo.toml`), beside a linked `package.json` alone in `web/`, and beside loose `.ts`
   files, whose `no-program-unit-for-language` rows are there (1.1 (c), 8.1).
4. With a supplied boundary record that gives `member-not-admitted`: together with a broken manifest, with a manifest of
   3,000 keys, and with a load that fails, the end is the mismatch each time (3.1, 3.2).
5. `[workspace]`, empty and with members, with and without `[package]`; `workspace = ".."` under `[package]` and under
   `[project]`; `[workspace]`, and `workspace = 1`, each together with `[package] workspace`: item 4.3's reasons. A
   `None` in the final construction ends on the invariant (4.4).
6. One input for each reader answer but the byte and table limits, and `workspace = 1`: its own reason (5.1). A date
   followed by a broken line: `unsupported`; `[workspace]` followed by `1.5`: not `workspace-table` (5.3).
7. Depth 32 and 33 on the discovery ledger. 4,096 and 4,097 keys in the reader's own tests only; on the discovery ledger
   such a table ends on row 21 (item 6). The load's limit, and a load that fails for another reason than the ledger, by
   direct tests (6.2).
8. For each charge of 6.1 (the refusal's record too, where it is charged): exact headroom passes; one less ends on row
   21 and the work after it is not seen. The file changed on disk after its capture: the flag is that of the captured
   bytes (4.1).
9. At the joining unit: a `cargo-package` unit gives the Plan one member, its own root; an empty member list, and a
   package without any crate root, are refused before the bind (7).
## E. What stays owed, and what does not change
**NEW AND UNREGISTERED:** one operational key with twelve reasons. It is internal, not a public detail. **MISSING, not
invented here:** the public row with exit 2, its alias and its remedy. `invalid-utf8` and `workspace-not-table` can have
it first; `syntax` only when the reader knows TOML 1.1; for `duplicate-key` and `table-conflict` it is not decided.
Until then such a user gets exit 4 and no advice.
Owed before the Rust Run of record: part 2 (several manifests, workspaces), and the answered end without a provider
(item 2).
Owed before the smoke Run: a producer of `rust_provider_admitted`, a Rust path past the "no program" end (A.4, A.7), and
the joining unit's member list (item 7). Owed to S6a, so also before the smoke Run: the parent-manifest check (8.2), and
the mint's own test for a named workspace, which asks `package` only and not `project` (`hp/rust_context.rs`:797-803).
Later: mixed projects.
Not judged by discovery: a manifest without `[package]` (the Plan refuses it, `h/plan_rs_manifests.rs`:67-69), and an
integer too large for Cargo (the reader never narrows one, `id/toml_metered.rs`:519-520), and a manifest between 1 MiB,
the mint's limit (`hp/rust_context.rs`:701), and 4 MiB: it passes here and the Plan refuses it. Not changed: E1a 7.2 and
E1c; U-1 to U-9 as NE states them; custody; the ledger's caps; M3B:757; every stored format and price; every TypeScript
end.
## Status lines of both repositories (`git status --short`)
For r2. Product at `ea746ba1`, first and last: no line. Design, first and last, the same seven lines, all the owner's:
modified `AGENTS.md`, `CLAUDE.md`, and in `docs/implementation/`: `AGENT-MODEL-ROUTING.md`,
`m3/IMPLEMENTATION-STATUS.md`; untracked, in the same folder: `LD-DEC-15-SCALE-DIRECTION.md`, `OD-DELIVERY-1.md`,
`scale-successor/`.
