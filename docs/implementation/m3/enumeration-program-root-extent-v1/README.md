# Enumeration program-root extent (PROGRAM-ROOT-EXTENT-1)

[draft] Status: PROPOSED. Prepared outside the design repository; not reviewed as a record, not assented, not bound.
Every sentence below that states law is a quotation, with its section of `adoption/DESIGN-RECORD-r3.md` (the adopted record,
sha256 `dcc1805e834582d9f0405ca2ef9e2e7127c5286b94d68da019351084357b5693`, never edited). Connectives are marked [draft].

## What this record selects

[draft] It selects, as a successor of the enumeration contract and of the selected enumeration reference
(`m2/enumeration-locator-totality-reference-selection-v1`): the rule below, three edits of the contract, and a
reference model copy that carries the rule.

[draft] The four files in `adoption/` are the adopted rule's own record (`adoption/DESIGN-RECORD-r3.md`), its receipt
(`adoption/ADOPTION.md`) and the two reviews the receipt pins (`adoption/REVIEW-r3-opus.md`, `adoption/REVIEW-r3-sonnet.md`),
filed unchanged. Paths inside them that begin with a cache directory name are historical. No sentence of them is edited.

## The rule (record section 1, quoted)

> A rule with no dependence on other units exists; the decision stands [D].
>
> **RULE.** A path `p` named in an available TS/JS binding's `programRootFiles` is a member of that binding's symbol extent if
> (a) `p` is a snapshot member, (b) `p` has a membership row and that row is not excluded by ENC §5, and (c) `p` is under no entry
> of the scope's `excludedPathPrefixes` (where `.` excludes everything). A code suffix is still required, as today. A root that
> fails (a), (b) or (c) refuses `ENUMERATION_BINDING_EXTENT_PATHS`; it is never dropped from the extent. The cell `workspaceRoot`,
> the scope's `pathPrefixes` and its `workspaceRoots` do not bind a root. [D]

## The three edits of the contract (record section 2, quoted as adopted)

[draft] The contract is a text parent, so the edits are carried as three passage overrides in `successor.json`
(selector `{"line": N}`, the whole line as `before`, the whole line with the edit as `after`); each override was
compared by script with the adopted record's text, `adoption/DESIGN-RECORD-r3.md` section 2. In each quotation a line break is the record's own wrapping
and stands for one space in the contract's single-line paragraph.

[draft] This record overrides lines 49, 132 and 172 of the contract; the earlier record ENUM-1
(`docs/implementation/m3/snapshot-plan-c/enum-1`) overrides lines 53, 75 and 145 of the same file; the contract's
effective text is the foundation file with both records' overrides.

> **E-1 (ENC:172), replace** "File and package candidate extents are derived and compared to `binding.extents` **before** the U-available branch;
> every extent path must be a first-party scoped snapshot member." **with** "File and package candidate extents are derived and compared to
> `binding.extents` **before** the U-available branch; every extent path other than a symbol extent path of an available TS/JS binding must be a first-party scoped snapshot member under the cell `workspaceRoot`. A path named in an available
> TS/JS binding's `programRootFiles` is a member of that binding's symbol extent iff it has a code suffix, it is a snapshot member, its membership row exists and is not excluded by §5, and it is under no `excludedPathPrefixes` entry; the cell
> `workspaceRoot`, `pathPrefixes` and `workspaceRoots` do not bind it (TSR-1 R-4.2: roots may lie outside the unit's directory). A root that is not a snapshot member, has no membership row, has an excluded row or lies under an excluded prefix
> refuses `ENUMERATION_BINDING_EXTENT_PATHS` whatever its suffix and is never dropped; a root that is a snapshot member, has a membership row not excluded by §5 and lies under no excluded prefix, and has no code suffix, is not a member and is filtered, as today. (An available TS/JS binding: non-null universe, in a
> cell whose `languageMode` is `ts-tsconfig`, `js-allowjs` or `js-synthesized`; ENC:24.)"
>
> **E-2 (ENC:132), replace** "| symbol | Selected program/grammar **code** scope only |" **with** "| symbol | Selected program/grammar **code** scope only;
> a TS/JS program root may lie outside the cell's scoped set (§8) |".
>
> **E-3 (ENC:49), keep the sentence and add after** "...the Plan does not silently expand either to the whole monorepo." **:** "A TS/JS program
> root outside the cell workspace (§8) is not a member of this census: like any other program file outside the cell, it is a clone candidate only of
> a cell whose workspace contains it." This states the omission instead of leaving it silent. Reason: the census is per root, not per program. It is
> built from the cell's file extent (H/plan.rs:1756-1760; PP/plan_census.rs:2-5) [R], so files that a program imports from outside the cell are not
> candidates today either. Making the census follow roots would make it depend on the program, which is new work outside this unit [D].

## The disclosure sentence (record section 3, quoted exactly)

> **Disclosure sentence** (successor README and the milestone record): "A file that more than one unit's configuration names as a
>   TypeScript program root, whether the units are nested or siblings, is analysed once in each such program's universe; its symbol facts and
>   findings are attributed to each program's own unit, a rule or count that aggregates across universes counts it once per universe, and its
>   file subject belongs to its U-3 unit alone. A root outside the directory of the unit that names it is a clone candidate (`clones-near`, `clones-cross-tsjs`) only of a cell whose workspace
>   contains it; where no cell's workspace contains it (for example the naming unit and no root unit), it is analysed for symbols but is a clone candidate of no cell in any Run (E-3)."

## What is unchanged (adoption receipt, quoted)

> **Unchanged, as established by both reviewers' own scripts over the generated fixture:** every Plan that commits
> today keeps its bytes, charges and steps (the old test implies the new one; the new branch runs only on a
> miss): of 954 TypeScript symbol cases, 378 name program roots and ALL 378 expect the refusal today; 198 change
> their paths under the rule; NONE commits today. The Rust and syntax-only arms are untouched. The Plan record's
> version does not move.

## Evidence and how to re-run it

[draft] The case set is the product's enumeration fixture: the 3,712 extent cases and 2,025 membership cases of
product main (sha256 `16d873d3...b2a2`) with the selected reference's recorded output (`before`), the same cases
as regenerated by the draft model at product commit `153a2899` of branch `program-root-extent-r1` (`after`), and
the 18 new cases of that commit. Ten step-limit cases are copied, not run.

| Result of `evidence/check-reference.py` | Count |
|---|---|
| cases | 5,755 (5,737 original + 18 new) |
| recorded outputs not reproduced by the models | 0 |
| original cases: old output equals new output | 5,539 |
| original cases that change (all TypeScript symbol cases; only `paths` changes, no `refusals`) | 198 |
| original cases that newly admit a path | 198 |
| original TypeScript symbol cases that name program roots | 378; 198 change; all 378 refuse `ENUMERATION_BINDING_EXTENT_PATHS` before and after |
| original cases that refuse `ENUMERATION_BINDING_EXTENT_PATHS` under both | 378 |
| new cases: old equals new / change | 9 / 9 |
| new cases that newly admit a path | 8 |
| new cases that no longer refuse `ENUMERATION_BINDING_EXTENT_PATHS` | 8 |
| new cases that refuse it under both | 6 |
| parent record's own `admit_enumeration` cases (`m2/enumeration-locator-totality-reference-selection-v1/evidence/cases.ndjson.xz`, 38,804 bytes, sha256 `cb8bb436...c707`; read from there, not copied) | 1,537; reference output reproduced for all; draft output identical for 1,536 |
| the one that differs | `14:['enumeration_plan', 'cells', 0, 'workspaceRoot']:string`: only `refusals` differs, `ENUMERATION_BINDING_EXTENT_PATHS` is gone and the case still refuses on other keys |

[draft] The differing case sets the cell's `workspaceRoot` to a value that is no unit root, so the cell's scoped set is
empty; the parent model then refuses every program root by the extent test; this model applies the rule's own tests to
each root; the case still refuses on `ENUMERATION_PLAN_CELL_TUPLE_MISMATCH`, `ENUMERATION_BINDING_PROGRAM_ENTRY` and
`ENUMERATION_INVENTORY_ORDINAL_UNBOUND`.

[draft] The models were run with CPython 3.12.16 (the parent's own check pins 3.12.13); this check requires CPython 3.12
with UCD 15.0.0, and the result does not record the patch version.

[draft] Re-run (CPython 3.12 with jsonschema 4.25.1, `<design repository>` is the checkout holding this directory):

    python3 -I -B -X int_max_str_digits=0 evidence/check-reference.py --output <fresh-directory> --arch <design repository>

[draft] It pins both models, the parent's `reference-fixture.tar.xz` and the parent's own case file `cases.ndjson.xz`
(both read from the parent's directory, not copied: the case file is the parent record's own evidence, 38 KB, and the
parent does not copy its own parent's either), and the uncompressed case set; it requires the draft to differ from the reference by exactly the two hunks of
`evidence/MODEL.diff`; it runs both models with the part 0 driver `evidence/generate.py` (and over the parent's cases with their own
`admit_enumeration`) and compares its result
with `evidence/expected-result.json`. These are bounded development controls, not a proof for every input.

## Identity of what was adopted

| Item | sha256 |
|---|---|
| Adopted record `adoption/DESIGN-RECORD-r3.md` (39,093 bytes) | `dcc1805e834582d9f0405ca2ef9e2e7127c5286b94d68da019351084357b5693` |
| Adoption receipt `adoption/ADOPTION.md` (8,257 bytes), decision LD-DEC-25 | `afcf225c9cea7c548c9e6df69fedfc95aa92b7eb4f8b1fd8d61581a16e7ad783` |
| Opus review of r3, `adoption/REVIEW-r3-opus.md` | `212d53a56ff1c47fb5a3b03f5959a58fab9e83d558ebbc8e0385cdaa67bbecb8` |
| Sonnet review of r3, `adoption/REVIEW-r3-sonnet.md` | `a433d336374a0d26f3b707d0951701557f2a6bb9fc90bb004aac8ac8e7bb2fa6` |
| Contract parent `enumeration-contract.v1.md` (24,366 bytes) | `b7858bc8a70a41280bb6d7d1b461cc267ae22598b0dc851d4f1061bcbfa1bc59` |

[draft] This unit is unselected pending independent review of these bytes, root assent, and the owner's leave to
bind it in the design repository and the product's design lock. Selecting it changes the contract's effective text
and the selected reference. It does not accept the product code of PROGRAM-ROOT-EXTENT-1, any Run, or release
qualification.
