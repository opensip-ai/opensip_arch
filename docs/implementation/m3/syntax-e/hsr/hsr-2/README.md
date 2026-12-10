# HSR-2: the table of historical schema readers, restated (identity contract successor)

2026-12-10. **Draft r1, PROPOSED, not accepted.** It is a design unit. It edits only the architecture repository, and changes no product file, code, class, exit code, route or public code. It needs an independent review whose record lists `supersededPassages`, and root assent, before it can be bound in the product's `design-lock.json`. It binds only after law HSR r3 is accepted.

**What it is.** Law HSR r3 (a delta of law HSR r2, `docs/implementation/m3/syntax-e/hsr/PROPOSAL.md`) corrects the closed table that contract successor HSR-1 bound at identity-and-evidence line 808. HSR-1's rows named the native evidence schemas at `e5834d37...` and the enumeration plan schema at `10627cb6...`. Since then the product's native source moved twice, by two bound design successors that added no row, so the table no longer matches the product: `e5834d37...` is not read by any replayed record, and the native document's current bytes (`7179d52e...`) have no row. HSR-2 restates the table for the product as it is, lists the digests that are withdrawn with the evidence that allows it, and replaces the extension rule by three cases. It restates the two other passages that carry HSR-1's wording (the exception paragraph at identity-and-evidence line 214, and the identity schema's major law string), because the capacity successor (FX-CAP-1) already superseded both and is now their tail.

**Product.** `f90b2690d406c94aeaad1cc800f5f7b7ac7c7144` (main), read only. Its `design-lock.json` binds 217 contract successors and 24 contract passage supersessions. HSR-1 is `contractSuccessors[101]` and the capacity successor is `contractSuccessors[102]`. The record is built and checked against that lock, read with `git show`. Every product citation in HSR-2's text is read at this commit unless the text names another. The architecture repository is read at `b08c2e2a2f6b6f0a9b0f2ee6ce294c7267db3be1`.

## Short names

| Name | Document | Bytes, sha256 |
|---|---|---|
| **IE** | `docs/v2/contracts/product-v1/identity-and-evidence.md` | 135,448, `c82404f3...` |
| **IDS** | `docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json`, the parent named by law HSR r3 section 3 (3) | 200,510, `73645b76...` |
| **HSR-1** | `docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json`, bound | 18,546, `224b0037...` |
| **CAP2** | `docs/implementation/fallow-expansion/capacity-r2/successor.json`, bound (contract successor FX-CAP-1) | 30,391, `9f7de1a2...` |
| **VD2** | `docs/implementation/m3/verify-design-vd2/PROPOSAL-r1.md`, the law of contract passage supersession | |
| **HSR law** | `docs/implementation/m3/syntax-e/hsr/PROPOSAL.md` (law HSR r2, accepted), items 4, 7, 8 and 9 | 47,157 |

## Files

| File | What it is |
|---|---|
| `README.md` | this proposal |
| `PASSAGES.md` | generated: the three entries, each with its exact `before`, its `after` and the word-level changes, and the table's verification |
| `successor.json` | the record: two parents, no passage override, three `passageSupersessions` entries, five candidates |
| `evidence/build_hsr_2.py` | builds `successor.json` and `PASSAGES.md` deterministically from the pinned inputs; `--check` compares instead of writing |
| `evidence/check_hsr_2.py` | read-only, independent checks, including a re-derivation of every `after` from the law's text |
| `evidence/verify_scratch.py` | the real `tools/verify_design.py` in a throwaway detached worktree of the product commit, with a scratch review and assent served from memory, plus VD2's refusals |

## What changes

Three entries, each a contract passage supersession in VD2's form (no passage override). `PASSAGES.md` has the full texts.

| # | Parent | Selector | Names (the tail of the passage) | Change |
|---|---|---|---|---|
| 1 | IE | line 808 | HSR-1's override of line 808 (the root of that passage's chain) | The subsection "Historical schema readers" keeps every paragraph except three. Its heading gains "; table restated by contract successor HSR-2". The table is replaced by the table below, followed directly by the withdrawn list (W1 to W3), the release fence and W3's account of the live provider-protocol use. The **Extension** paragraph's "adds exactly one row" and "No row is ever removed or edited" sentences are replaced by the extension rule's three cases, followed by two more law sentences: "A digest leaves the readable set only by a successor that names it in the withdrawn list with its reason and fence evidence; never silently." (at the end of the replaced span) and, after the dormant sentence under the table, "The "Retired by" cell is read by no code." |
| 2 | IE | line 214 | CAP2's supersession of line 214 | HSR-1's second reviewed exception, restated: the earlier selected bytes stay readable only for digests that have a row, and a withdrawn digest is refused. The closing sentence ("adds exactly one historical schema reader for that document") becomes the extension rule's three cases. FX-CAP-1's paragraph and every other sentence are kept. |
| 3 | IDS | `/x-opensip-evaluator-profile/majorLaw` | CAP2's supersession of that pointer | The sentence on "the earlier native evidence or enumeration plan schema bytes" is restated for the rows and the withdrawn digests. FX-CAP-1's text and the rest are kept. |

HSR-1's own text stays where it names the successor that introduced the table: the section heading's "(contract successor HSR-1, 2026-10-04)" and the "(contract successor HSR-1)" pointers in IE lines 662 and 678 and in the IDS payload registry law string. Those passages are not touched, and neither is any other passage.

## The table

| Row | Document | Bytes, sha256 | Accepted architecture copy | Retired by |
|---|---|---|---|---|
| H1 | `native/native-evidence.schemas.v2.json` | 295,104, `7179d52e3b7ce7400a3ab24badcae5b4242acab7c1cb4523032adf4c706d3132` | `docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/native-v2.schema.json` | the successor that next changes this document's bytes (planned: the accepted rebase of SYN-1's native copy onto main's bytes, owed before E2s, applied by E2s) |
| H2 | `foundation/enumeration-plan.schema.v1.json` | 19,975, `10627cb6a22a9ff1674c16c5fa4863a58dc86e5df8ac7ae55c45747b0e60197c` | `docs/implementation/m2/admission-runtime-selection-v1/schemas/sources/enumeration-plan-v1.schema.json` | the successor that next changes this document's bytes (planned: SYN-1F's enumeration-plan copy, `docs/implementation/m3/syntax-e/syn-1f/materialization-map.json` lines 7-16, applied by E2s) |

Withdrawn (no identity reader), each with its reason and the release fence in the text:

| Row | Document | Bytes, sha256 |
|---|---|---|
| W1 | `native/native-evidence.schemas.v2.json` | 280,357, `e5834d37aebd96d77d352975878da349033f8633ecbd83322ad0fbea461f7773` |
| W2 | `native/native-evidence.schemas.v2.json` | 294,866, `81d57d6d68bd1c310d632148fe3c4c3b9b23e224603465e1a9f43062cc8f0712` |
| W3 | `foundation/relation-payload-schemas.v2.json`, in the identity registry only | 57,623, `53380a2455490e07028e1872557044fb1b69d062143deeeec0f44006f0b2be9a` |

- **Dormant rows.** Both rows are dormant at the product commit: each digest is still its document's current digest in the product (`schemas/sources/native-v2.schema.json` and `schemas/sources/enumeration-plan-v1.schema.json` hold exactly the rows' bytes). The "Retired by" cell is read by no code. The unit that next changes a document's bytes makes its row active.
- **Why these copies.** Each is in the lock's accepted set with exactly the row's digest and length, has the row's `$id`, and holds no external reference, so each reader's closure is its own bytes. `build_hsr_2.py` and `check_hsr_2.py` verify this against the files.
- **Why W3 is withdrawn for identity only.** The relation document identity reads moved to a different digest when the product's main selected the pattern-source successor. The provider-protocol code still embeds the older bytes as a verified source and stamps no record with them. The text says on which day the fence stops holding and W3 needs a row.

## Why this form

`build_hsr_2.py` reads the lock at the product commit and finds each passage's chain.
- **IE:808 is HSR-1's override.** It is the only bound entry for that line, so it is the root of the chain, and VD2 check 2 admits an override as the named entry. Entry 1's `supersedes` names HSR-1's record by exact pin, with the same parent and selector, and its `before` is that override's `after`.
- **IE:214 and the IDS major law string end in CAP2.** The chain of IE:214 is I1-L's override, HSR-1's supersession and CAP2's supersession; the chain of the IDS major law string is HSR-1's override and then CAP2's supersession (two links). CAP2 is the last bound record that names either passage, so each is a tail, and entries 2 and 3 name CAP2's record by exact pin. CAP2's two entries are in its `passageSupersessions`. Naming HSR-1's entries instead is refused as a double supersession (shown by `verify_scratch.py`). A later successor that supersedes CAP2's text must name HSR-2.
- **No override.** VD2 check 6 refuses an ordinary override of a passage that has a supersession; HSR-2 has no ordinary override and no passage it could restate.
- **The IDS parent.** Entry 3's parent is the path and bytes that law HSR r3 section 3 (3) names, and that CAP2 names as its own parent; the passage is keyed on that parent path. CAP2's own candidate `docs/implementation/fallow-expansion/capacity-r2/schemas/identity-schemas.v3.json` (202,676 bytes, `b3ffd2fe...`) is a complete copy of the same bundle under another path. It is LATER than the parent (CAP2 is bound after SYN-1F) and bound before HSR-2. CAP2 selects it as an effective schema source for its numeric maxima, and its `majorLaw` string keeps the old sentence ("read by HSR-1's historical schema readers"). The `majorLaw` text's passage chain is keyed on the parent path, where HSR-1 overrode it and CAP2 itself superseded it; HSR-2's entry 3 names the tail of that chain, as law HSR r3 section 3 (3) says, and restates the sentence for the table's rows and withdrawn digests. The next complete copy of the bundle carries HSR-2's string (law X-HSR-6). `build_hsr_2.py` selects the last candidate whose path ends in `/design/foundation/identity-schemas.v3.json`, and asserts that it is the parent; it does not select CAP2's copy.
- **Placement.** The table replaces the old table in place. The withdrawn list, the release fence and W3's account follow it directly, before "Minting". The extension rule's three cases replace the two sentences that said when a row is added and that no row is removed or edited, and the sentence "A digest leaves the readable set only by a successor that names it in the withdrawn list with its reason and fence evidence; never silently." closes that span. "The "Retired by" cell is read by no code." follows the dormant sentence under the table.
- **Untouched on purpose.** IE lines 662 and 678 and the IDS payload registry law string, which name HSR-1 as the successor that introduced the table. No digest is named in any passage but IE:808's.

## Binding

HSR-2 binds on `tools/verify_design.py` at the product commit, after all 217 contract successors. After law HSR r3 is accepted and an independent review accepts the record:
1. the review file carries `supersededPassages`, exactly:

```json
[{"record": {"path": "docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json", "bytes": 18546, "sha256": "224b0037105fd7aa896e2d83425136688e38c09c6bdfb7c51225da50aeb9c61e"}, "parent": {"path": "docs/v2/contracts/product-v1/identity-and-evidence.md", "bytes": 135448, "sha256": "c82404f3a0cf56fa6cc02e99cc3ebbd5356fedc3b36aeb38f9ef284077fbd31f"}, "selector": {"line": 808}}, {"record": {"path": "docs/implementation/fallow-expansion/capacity-r2/successor.json", "bytes": 30391, "sha256": "9f7de1a2a27414d24834ee41ddbd8fa7017580e70c75a526fa4fa55540c51d16"}, "parent": {"path": "docs/v2/contracts/product-v1/identity-and-evidence.md", "bytes": 135448, "sha256": "c82404f3a0cf56fa6cc02e99cc3ebbd5356fedc3b36aeb38f9ef284077fbd31f"}, "selector": {"line": 214}}, {"record": {"path": "docs/implementation/fallow-expansion/capacity-r2/successor.json", "bytes": 30391, "sha256": "9f7de1a2a27414d24834ee41ddbd8fa7017580e70c75a526fa4fa55540c51d16"}, "parent": {"path": "docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json", "bytes": 200510, "sha256": "73645b7633d95f5d7b8e5183d789b8aab028148be0dd158e0b503a4cc3e2bd19"}, "selector": {"jsonPointer": "/x-opensip-evaluator-profile/majorLaw"}}]
```

2. a subject manifest (`hsr-2-subject.json`, beside this folder) lists the five candidates and `successor.json`, sorted by path, and a unit record (`hsr-2-unit.json`) carries root assent; neither is part of this folder, and both are written at binding;
3. the four pins (record, subject manifest, review, assent) are appended to the product lock as the 218th contract successor;
4. the whole product tree at the binding's base is searched, as law HSR r3 requires, for each table and withdrawn digest (in full, as its first 8 hex characters, and as a byte array), and every carrier not named in the law is settled before binding;
5. plain `tools/verify_design.py` runs and reports 218 contract successors and 27 contract passage supersessions.

## Evidence runs

All runs use `python3 -I -B`. Nothing runs cargo or a test.
- **`evidence/build_hsr_2.py`** twice: identical bytes; `--check` reports identical.
- **`evidence/check_hsr_2.py`** passes at `b08c2e2a` and `f90b2690`. It checks the shape, each entry's chain through all 217 bound records, `before` against the tail's `after`, every `after` against the law's text (the expected text is rebuilt from the law's own table, withdrawn list, release fence and extension rule, with each difference stated in a list), the table against the accepted copies and the product's current sources, the digests allowed in an `after`, that cited product files exist, this README and `PASSAGES.md`. A one-character change to any `after` makes it fail.
- **`evidence/verify_scratch.py`** needs a throwaway detached worktree of the product at `f90b2690`, passed as its argument; never run it in the product checkout, because it rewrites that worktree's `design-lock.json`. It loads the worktree's own `tools/verify_design.py` unchanged and serves the record, its five candidates, a scratch subject manifest, a scratch review carrying `supersededPassages` and a scratch assent from memory, and every other pinned file by `git show` at `b08c2e2a` (a Git LFS pointer is resolved from the repository's own LFS object store by its oid, never from the working tree). It reports the baseline (PASS), HSR-2 appended (PASS; one more contract successor and three more contract passage supersessions; everything else equal to the baseline), and the refusals that fit: a review without `supersededPassages`, a review with `[]`, an entry whose `before` is the raw parent text, an entry that names HSR-1's or I1-L's line 214 instead of CAP2's tail, and, after HSR-2, a second supersession of HSR-1's line 808 (not the current meaning). It also shows the extension route: after HSR-2, a probe that supersedes HSR-2's line 808 and adds one row binds.

## Not changed

- No refusal code, class, exit or route is added; no schema shape, kind, domain, recipe, registry or generated file moves.
- No product file is touched. No digest is re-minted: HSR-2 changes which bytes read a retained record, and which digests have no reader. It changes no recipe, domain, prefix or major.
- Every item of the HSR law that law HSR r3 lists as standing stands. The **Extension** paragraph keeps HSR-1's first sentence ("The table changes only by a reviewed contract successor that supersedes this passage in law VD2's form") and its last two ("This table keeps records that name a document by digest readable..."). The code that holds the table is unit HSR-a's, after this record is bound.
