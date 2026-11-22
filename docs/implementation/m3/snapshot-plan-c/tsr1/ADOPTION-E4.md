# Adoption receipt: TSR-1 erratum E4, `isolatedModules: true` admitted where module detection is forced (2026-11-21T13:22:12.676537+00:00)

**Decision LD-COORD-E4 (Claude lead, session e563e5dc): ADOPTED as a change to the adopted law TSR-1, under the
coordinator's delegated law authority (OD-AUTO-1; precedent `ADOPTION-E3.md`), after TWO independent reviews of the
exact bytes (the owner's decision of 2026-11-21, item 2: a change to the law takes two reviewers, Opus and Sonnet,
neither seeing the other). Codex is not used (owner, 2026-11-18): SAME-VENDOR-REVIEWED.** Rulings PO-1 to PO-4 in
`../j2b-ts/c5b/LEAD-RULINGS-r1.md`.

`ERRATUM-E4-r5.md` is adopted. What it changes:
- **One row of R-3.5:** a written `isolatedModules` is admitted when it is `false`, and when it is `true` and the
  effective `module` of the unit being resolved is `node16`, `node18`, `node20` or `nodenext`. Every other written
  value refuses as before. `verbatimModuleSyntax` and every other pinned option are NOT widened.
- **Four sentences that say the option table is the evidence scripts' output** (P-0.3 :122-123, :550, :682, control
  C12 :1164-1165) and one general clause: they hold for every row except this one, whose rule is E4's text.
- **Control TSR1-C13:** the refused and admitted rows on each side of the condition, the inherited case (each
  node's own write is judged against the effective options of the unit being resolved), and three rows for
  the class of requests whose refusal now falls on a later member.
- **Restriction 3:** narrowed to "under an effective `module` other than" the four. THIS NARROWS THE DISCLOSED LIMIT
  the owner was told of at TSR-1's adoption (`ADOPTION-TSR-1.md`:50-55); flagged to the owner again here.

**Why:** the first Run's fixture `ts-small-constructs` writes `isolatedModules: true` in `test/tsconfig.json` (effective
`module node16`) and was refused before the Plan (the early real attempt of 2026-11-21).

**The basis (the reviewers' own evidence, not the author's statements):** the option's one use that bears on
program membership is the synthetic-import guard, already true for every non-declaration file when detection is
forced; no resolution function reads it. Three independent measurement grids against TypeScript 6.0.3 (author
1,252 cells; Sonnet reviewer 2,330; Opus reviewer 28,359 without and 1,449 with the real standard library):
in every configuration the rule admits, the ordered source-file list and the resolved-module set are identical
with the option written `true` and unwritten.

**Identity (P-0.3's "a correction is a new successor, and it is a disclosed identity change"):** E4 with this
receipt is that successor for the one row. DISCLOSED: (a) no identity of a context admitted before E4 moves;
(b) a context first admitted by E4 has the identity values of the same configuration without the write (two
configurations differing only in this admitted write share a native context identity, as two differing only
in `isolatedModules: false` already do); (c) the code unit changes the provider's embedded table, which is a
member of the provider closure's tree (`providers/typescript/closure/closure-expected.v1.json` lists
`dist/embedded/tsr1-tables.js` with its digest), so the provider closure's identity changes, and that identity is
a member of the Plan record (`semanticClosures`): EVERY PLAN MADE AFTER THE CODE UNIT LANDS HAS A DIFFERENT PlanId
from a Plan of the same project made before it, as after any provider source change. OPEN, carried to the code
unit (both reviewers: not blocking): whether any identity a Run records carries the host's own copy of the table.

**Unchanged:** the schema and the honored options; every refusal key; the phase order; prices (the new arm costs
one lookup); every other limit of TSR-1. A request that refused before is admitted only if its ONLY refusing
writes were this one; a request that also carries a later refusal now ends on that one.

| Artifact | sha256 |
|---|---|
| **Adopted subject: `ERRATUM-E4-r5.md`** (the reviewed bytes, never edited; the only bound file) | `7b8f85e10f50fac7de0f726bfe4969261e04321b3b854d63a3e45fee4832afed` |
| **Opus review of r5 (`VERDICT: ACCEPT WITH ADVISORIES`, no blocking finding): `REVIEW-E4-r5-opus.md`** | `cc5f3a271698fa39fd198623ce0177bc7c14f73a0aa0c3c85c05fca1c557e6a6` |
| **Sonnet review of r5 (`VERDICT: ACCEPT`): `REVIEW-E4-r5-sonnet.md`** | `f656d773143fa5a32dccf723b4b7999bd90e6e0e39ba623dc228cd30ebc6aef8` |
| The evidence: `e4-evidence/SHA256SUMS` (every listed file verified at adoption) | `3896681cca63838cea4b561f10741d3cd1be41a520691df6fbf46f02a1712a48` |
| The amended law: `TSR-1-r4.md` (receipt `ADOPTION-TSR-1.md`; amended earlier by E3) | `be654c41dcc310206fca27aa3feaddd9c1d5d9c1f3eeb7f8652dd0026c4e99f3` |
| Review history, not bound: r1 `12c13605…c09a7e` (Opus accept with advisories `7504f505…`; Sonnet required findings `f03933ef…`), r2 `1037e91c…53820e` (both required findings: `7d329a99…`, `705130d7…`), r3 `57f521da…d2cfc2` (Sonnet accept `62960e31…`; Opus required findings `87e0aebb…`), r4 `20fcd807…1b20d` (intermediate, shown to no reviewer) | |

- **The reviewers:** two fresh Claude sessions separate from every author: Opus 5.5 (R2-DEEP, medium; lens: the
  compiler) and Sonnet 5.5 (R1-BALANCED, high; lens: the law's text and the code). The rule did not change by a
  byte from r1 to r5; the four rounds closed the erratum's account of the law's own sentences.
- **The authors:** r1 and r2: Opus 5.5 (R2-DEEP, medium); r3: a fresh Sonnet 5.5; r4 and r5: a second fresh Sonnet 5.5.
- **Repairs carried (not blocking), all for the code unit or this receipt:** this receipt states disclosure (c)
  and cites the closure tree entry (done above); the code unit reports which identity, if any, carries the
  host's own table; `context-decide.test.ts`:360 becomes admitted and needs another refusing write.
- **The code unit's obligations:** the erratum's section 6 (the generator takes E4 as a pinned input beside E3;
  both tables regenerated; the pin rule on the host and its mirror in the provider; tests and vectors; the
  provider's source census; the source-map check).
- **Binding:** NOT bound in the design repository: the lead does not write it. `ERRATUM-E4-r5.md` and this receipt
  are to be copied unchanged beside `TSR-1-r4.md` there when the owner gives leave (the same owner question as
  the lane record r6: a provider source change cannot have a green TypeScript lane stage until r6 is bound).
  Until then the code unit lives on a branch and is merged only into the attempt branch.
- **Owner notification:** flagged to the owner in the lead's report of 2026-11-21 as an owner-delegated change to
  the law that narrows a disclosed limit. The owner can reverse it.
