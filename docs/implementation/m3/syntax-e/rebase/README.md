# Rebase: SYN-1's native-v2 copy and SYN-1F's identity-v3 copy, rebased onto main's bytes (contract successor)

**Draft r1, PROPOSED, not accepted.** It is a design unit. It edits only the architecture repository and changes no product file, code, state, field, refusal code or public code. It needs an independent review and root assent before it can be bound in the product's `design-lock.json`. It binds after contract successor HSR-2, the last successor of the lock it is built against.

**What it is.** Law HSR r3 (`docs/implementation/m3/syntax-e/hsr/PROPOSAL-r3.md`, section 6, line 61, "E2s today") orders it: unit E2s's gate is "a design successor supplying the accepted rebase of SYN-1's native copy and of SYN-1F's identity-v3 copy onto main's bytes". Two bound records copy product schema files, and main has changed both files since:
- **SYN-1** (`docs/implementation/m3/syntax-e/syn-1/`) copies `schemas/sources/native-v2.schema.json`: the file's bytes at product `cd5958b3` (280,357 bytes, `e5834d37…`) plus three edits (280,738 bytes, `93a39da8…`). Main's native-v2 is now 295,104 bytes, `7179d52e…`, so that copy no longer applies to main.
- **SYN-1F** (`.../syn-1f/`) copies four product files. Its identity-v3 copy is I1-L's product copy (198,423 bytes, `eb6ec957…`) plus one line (198,461 bytes, `080a8522…`). Main's identity-v3 is now 201,224 bytes, `aa7cb474…`, since product commit `c9c18f74` (the vcs-observation 3 merge), so that copy no longer applies either.

This record supplies the rebase: complete copies of main's own bytes with the earlier edits re-applied, plus a design-form complete identity copy that carries what law HSR r3 section F (X-HSR-6, line 75) says a later complete identity-schema copy carries. It is copies and a materialization map only; it has no law text and no passage entry.

**Standing.** The identity-v3 product copy is main's bytes plus SYN-1F's one line and nothing else. It keeps main's annotation strings and limits. CRC-1 and CRC-2 placed their overrides on the design-form copy only and left product copies untouched (`docs/implementation/m3/syntax-e/syn-1f/README.md`, lines 9, 64 and 68; `docs/implementation/m3/syntax-e/hsr/hsr-1/README.md`, lines 71 and 77), and HSR-1 left them untouched too; the product copy of `docs/implementation/m3/snapshot-plan-c/c1b-0-r2/successor.json` (bound after HSR-1 and the capacity successor) kept main's prose and limits. The capacity successor's four maxima and the two identity-schema passage strings (`payloadSchemaDigest` and `majorLaw`) reach the product form in that successor's own later materialization unit, which moves them with their code and tests. X-HSR-6 is applied to the design-form complete copy below.

**Product.** Main at `9123d12e0ac453c8874baaf731f61e07c834c3a8` (read only). Its `design-lock.json` binds 218 contract successors and 27 contract passage supersessions; the last, `contractSuccessors[217]`, is HSR-2. The record is built and checked against that lock, read with `git show`. The architecture repository is read at `d17850f56180b6364996d19bac73db035e6cc6f3`.

## Short names

- **Main copies:** the accepted copies of main's own bytes: `docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/native-v2.schema.json` (295,104 bytes, `7179d52e…`) and `docs/implementation/m3/snapshot-plan-c/c1b-0-r2/product/schemas/sources/identity-v3.schema.json` (201,224 bytes, `aa7cb474…`).
- **IDS:** `docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json` (200,510 bytes, `73645b76…`), the path the identity-schema passages of HSR-1, CAP2 and HSR-2 are keyed on.
- **CAP2:** the capacity successor, `docs/implementation/fallow-expansion/capacity-r2/successor.json`. **CAP2ID** is its complete identity copy, `docs/implementation/fallow-expansion/capacity-r2/schemas/identity-schemas.v3.json` (202,676 bytes, `b3ffd2fe…`), the latest bound complete design-form identity copy.
- **HSR-1, HSR-2:** `docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json` and `.../hsr-2/successor.json`, both bound.

## Files

| File | What it is |
|---|---|
| `README.md` | this proposal (generated) |
| `PASSAGES.md` | generated: the record has no passage entries, and why |
| `successor.json` | the record: 7 parents, no passage override, no passage supersession, the other files as candidates |
| `product/schemas/sources/native-v2.schema.json` | the native-v2 product copy (generated) |
| `product/schemas/sources/identity-v3.schema.json` | the identity-v3 product copy (generated) |
| `design/identity/identity-schemas.v3.json` | the design-form identity copy (generated); its path does not end in `/design/foundation/identity-schemas.v3.json` |
| `materialization-map.json` | generated: the two product sources E2s copies, before and after |
| `evidence/build_rebase.py` | builds every generated file and the record from `git show` reads |
| `evidence/check_rebase.py` | read-only content checks, written independently of the build |
| `evidence/verify_scratch.py` | the real `tools/verify_design.py` with a scratch subject manifest, review and assent served from memory |
| `evidence/copies-report.json` | generated: per copy, its base, its edits by JSON Pointer and its changed line ranges |

## What changes

| Copy | Base | Size, sha256 |
|---|---|---|
| `product/schemas/sources/native-v2.schema.json` | main's native-v2 (295,104 bytes, `7179d52e…`) | 295,485 bytes, `1d0ef8d7…` |
| `product/schemas/sources/identity-v3.schema.json` | main's identity-v3 (201,224 bytes, `aa7cb474…`) | 201,262 bytes, `26dd3058…` |
| `design/identity/identity-schemas.v3.json` | CAP2ID (202,676 bytes, `b3ffd2fe…`) | 202,814 bytes, `2b8d7ab4…` |

Each copy is its base's raw bytes with edits at exact contexts: the build finds each hunk's context once in the base's bytes, and stops if it does not. Nothing else changes.

### native-v2, product form: main plus SYN-1's edits

The edits are the lines SYN-1's product copy changed in the file it was made from (`git diff` of the two, at product `cd5958b3`), applied to main's bytes. By JSON Pointer:
- `/$defs/NativeCause/enum`: a member inserted in a list
- `/x-opensip-deficiency-cause-registry/deficiencies/input-closure-incomplete/allowedCauses`: a member inserted in a list
- `/x-opensip-deficiency-cause-registry/deficiencies/input-closure-incomplete/rule`: a string replaced

`evidence/copies-report.json` lists each with its changed line range. No design-form native copy is made; SYN-1's own design-form native copy is left as it is.

### identity-v3, product form: main plus SYN-1F's one line

**SYN-1F's one line**, the member `source-parse-error` in the enum at `/$defs/evaluation-deficiency/properties/nativeCause/oneOf/0/enum`, placed as SYN-1F placed it (the lines SYN-1F's product copy changed in I1-L's product copy, at product `c9c18f74^`). Nothing else changes: main's own later changes (the vcs-observation 3 records and the rest), main's annotation strings (`payloadSchemaDigest` at 73 characters, `majorLaw` at 507 characters) and main's limits stay as main has them. The product copy therefore holds main's value at each of the two identity maxima CAP2ID raised:
- `/$defs/analysis-spec/properties/requestedCapabilities/maxItems`: main holds 1024; CAP2ID and the design copy hold 11264.
- `/$defs/plan/properties/nativeContextDigests/maxItems`: main holds 128; CAP2ID and the design copy hold 1024.

### identity, design form: CAP2ID plus one string

CAP2ID already holds `source-parse-error`, HSR-1's payload digest string and the two maxima, and holds the old `majorLaw` sentence of CAP2's own supersession. The design copy is CAP2ID with that one string replaced by HSR-2's tail, the tail of its chain (HSR-1's override, CAP2's supersession, HSR-2's supersession; 1831 characters, which keep CAP2's FX-CAP-1 text): the build follows the lock's chain link by link and copies the last `after`. This is the design-form complete identity copy X-HSR-6 speaks of. It descends from CAP2ID, not from IDS, so the maxima stay selected.

### How the product and design identity copies relate

For the one selector this record carries in the product form (the enum of `source-parse-error`) the product copy equals its design copy; the build and the check assert it. The two files differ elsewhere, as their parents did before: 65 leaves, by prefix: `/$defs/analysis-spec` 1; `/$defs/closure` 1; `/$defs/plan` 1; `/$defs/vcs-member-observation` 9; `/$defs/vcs-observation` 15; `/$defs/vcs-observation-v2` 12; `/$defs/vcs-observation-v3` 18; `/x-opensip-digest-domains/closureKinds` 1; `/x-opensip-digest-domains/closureMembership` 1; `/x-opensip-evaluator-profile/majorLaw` 1; `/x-opensip-payload-registry/classes` 4; `/x-opensip-payload-registry/law` 1. These are main's own text (the vcs-observation records of schemas 2 and 3 and the framework-recognition-plan row), the closure-role text of bound design successors (EC1, CRC-1 and CRC-2; design copy lines 287 and 4748), the two annotation strings above and the two maxima; this record moves none of them in the product form.

## Which earlier copies it replaces, and which still apply

| Copy | Status |
|---|---|
| SYN-1 `product/schemas/sources/native-v2.schema.json` | **replaced** by this record's native-v2 copy; E2s copies the rebase's candidate |
| SYN-1F `product/schemas/sources/identity-v3.schema.json` | **replaced** by this record's identity-v3 copy; E2s copies the rebase's candidate |
| SYN-1F `enumeration-plan-v1.schema.json` | **still applies**: its before digest (`10627cb6…`) equals main's bytes; after `cc29483f…` |
| SYN-1F `execution-inputs-v1.schema.json` | **still applies**: its before digest (`604bd941…`) equals main's bytes; after `0c196cba…` |
| SYN-1F `subject-inventory-v1.schema.json` | **still applies**: its before digest (`6ab46925…`) equals main's bytes; after `34e49cd1…` |
| SYN-1 `design/native/native-evidence.schemas.v2.json` and SYN-1F's five design foundation copies | **not touched.** Each of SYN-1F's 11 parents is unchanged at the architecture revision (checked against the pins in SYN-1F's record). SYN-1F's design identity copy still applies against its parent, but this record's design copy is the later complete identity copy and descends from CAP2ID |

The three SYN-1F copies that still apply have a before digest equal to main's bytes (`syn-1f/materialization-map.json`), so E2s copies them as SYN-1F's map says.

## Why this form

- **Complete copies, no passage entry.** A JSON Pointer override replaces one string and cannot add an enum member, and a line selector on a JSON parent is refused; SYN-1 and SYN-1F are complete copies for that reason, and the rebase follows them. No passage text changes: the two identity-schema strings are accepted text carried as copies, as X-HSR-6 requires, so the record has `passageOverrides: []` and no `passageSupersessions`. X-HSR-4 asks a later successor to supersede HSR-2's passage only when a table cell, row or withdrawn row changes, and none does.
- **The product-form identity copy keeps main's annotation strings and limits.** Law HSR r3 section F (X-HSR-6, line 75) is labelled "later IDS copies": it speaks of a later complete identity-schema copy in the design form, as SYN-1F's design copy and CAP2ID are. The bound records leave the product copies of identity-v3 with main's annotation prose and limits: CRC-1, CRC-2 and HSR-1 placed their overrides on the design-form copy only and left product copies untouched, and the product copy of `docs/implementation/m3/snapshot-plan-c/c1b-0-r2/successor.json` (bound after HSR-1 and the capacity successor) kept main's prose and limits, holding the text of both strings as it was before HSR-1 (main's text). The capacity successor's four maxima and the two strings reach the product form in that successor's own later materialization unit, which moves them with their code and tests; this record changes none of them. X-HSR-6 is applied to the design-form complete copy.
- **The design copy descends from CAP2ID.** CAP2ID is bound after SYN-1F's design copy and selects the maxima; a copy descending from SYN-1F's would un-select them. Its path is under `design/identity/`, so HSR-2's builder, which takes the last candidate whose path ends in `/design/foundation/identity-schemas.v3.json`, still picks IDS.
- **Only two of CAP2's four maxima have a place in an identity copy.** The other two are the per-step notice array's maximum in the two workflow common schemas; no identity bundle holds that array, and this record copies neither common schema. The design copy carries the two identity maxima it inherits from CAP2ID; the product copy carries none.
- **Each copy keeps its own base's spelling.** Main spells the section sign as an escape throughout; CAP2ID's `majorLaw` line holds it raw.
- **Parents.** The two main copies, CAP2ID, SYN-1's and SYN-1F's product copies, and the HSR-1 and HSR-2 records. The two records are parents as CRC-1's record was SYN-1F's parent: the verifier then refuses this record unless both are bound before it, which is the order the carried strings need.

## Consequences for E2s

- E2s copies this record's two product candidates for native-v2 and identity-v3 (and SYN-1F's other three), re-pointing its source maps. The rebased native-v2 digest is `1d0ef8d7…` and the rebased identity-v3 digest is `26dd3058…`: the digests E2s-T4 (line 70) and E2s-T6 (line 71) refer to as the accepted rebase's.
- The identity-v3 digest E2s materializes is that of main's bytes plus the one `source-parse-error` line. The capacity successor's own later materialization unit moves its four maxima and the two strings into the product form, with its code and tests, and so gives identity-v3 a later digest.
- E2s retires `7179d52e…` and `10627cb6…` and no other digest (law HSR r3 section 6): the rebased native-v2 has a new digest, so HSR-2's row H1 becomes active by E2s's own change, not by this record.
- This record does not change the no-digest reads of stored native-v2 (`frame_candidate`, `current_record_shape`) or the relation-payload copy split.

## Points for the reviewer

- Is each product copy exactly main plus the named edits (`evidence/check_rebase.py` re-derives each one)?
- Is the design copy's `majorLaw` string byte-equal to the tail of its chain, and is it right that the product copy keeps main's strings and limits?
- Is it right that the design copy descends from CAP2ID and carries the two identity maxima, while the product copy carries none?
- Does the record's `standing` state correctly that, for native-v2 and identity-v3, the candidate E2s copies is this record's (the maps of SYN-1 and SYN-1F say E2s "copies the candidate to its product path" and "copies each candidate to its product path", line 3 of each) and that this record's own map and `standing` take their place?

## Binding

Binds on `tools/verify_design.py` at the product commit, after all 218 contract successors. After an independent review accepts the record:
1. the review file carries no `supersededPassages` (the record has no passage supersession);
2. a subject manifest (`rebase-subject.json`, beside this folder) lists the files of the `candidates` list and `successor.json`, sorted by path, and a unit record (`rebase-unit.json`) carries root assent; neither is part of this folder, and both are written at binding. No staging notes are copied: the bound folder holds exactly the candidates and `successor.json`;
3. the four pins (record, subject manifest, review, assent) are appended to the product lock as `contractSuccessors[218]` (the 219th contract successor);
4. plain `tools/verify_design.py` runs and reports 219 contract successors and 27 contract passage supersessions (the same count: this record adds none).

## Evidence runs

All runs use `python3 -I -B`. Nothing runs cargo or a test. Each of the three scripts takes `--arch <architecture repository>` and `--prod <product repository>`; the defaults are the checkout paths of the machine that built the record (each script's usage text names them). Both repositories are only read, with `git show`.
- **`evidence/build_rebase.py`** twice: identical bytes; `--check` reports identical.
- **`evidence/check_rebase.py`** re-derives each copy as its base plus the named edits, independently of the build; checks the design copy's string against the tail of its chain, the maxima against CAP2ID's, the mirror selector, that the product identity copy differs from main by SYN-1F's one line only, that the record folder holds exactly the candidates and `successor.json`, the order of every native-v2 list it edits, every pin in `successor.json` and the map, every field of `evidence/copies-report.json`, and this README. A one-character change to any copy makes it fail.
- **`evidence/verify_scratch.py`** loads the product's own `tools/verify_design.py` unchanged and serves this record, its candidates, a scratch subject manifest, review and assent from memory; every other pinned file is read by `git show` at the architecture revision. With a throwaway detached worktree of the product at `9123d12e` it also runs the verifier with the worktree as implementation; without one (`--lock-only`) it reads the tool and the lock from the product with `git show`. It reports the baseline (PASS), this record appended (PASS: one more contract successor and no more passage supersessions), and refusals: a copy whose bytes differ from its pin, a candidate pin that differs from the subject manifest, a parent pin that names a file that is not accepted, a parent pin with other bytes than the accepted ones, a candidate that reuses an accepted path, a subject that omits a candidate, a review that names another manifest, and this record placed before HSR-2.

## Not changed

- No product file, code, class, exit code, route or public code. No refusal code, state, field or vocabulary is added.
- No passage of any accepted record, and no file of SYN-1 or SYN-1F.
- Not covered: the no-digest reads of stored native-v2; the relation-payload copy split; the two notice-array maxima of CAP2's common schemas; the capacity successor's four maxima and the two identity-schema strings in the product form.
