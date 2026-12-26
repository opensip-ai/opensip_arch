# ERRATUM X5-E2: replay's retained bytes become 1 GiB; the check of a project's own sources stays at 256 MiB

**Status: r3.** Both reviewers accepted r2; r3 is r2 with their ten repairs. It words lead decision LD-DEC-67
(2026-12-25), items 1, 3, 6 and 7. Author: Claude claude-opus-5-6/medium. It is law when the lead's adoption receipt
beside it names its digest.

```text
Capability route: R2-DEEP
Codex: not used
Claude: claude-opus-5-6 / medium
Claude long-horizon lead: claude-opus-5-6 / medium
longHorizonLead: false; one author
Escalate when: two accepted texts contradict each other
Escalation route: R3-FRONTIER
Independent review: two separate sessions: Opus 5.6 medium and Gemini Neon (both blind)
Review strategy: CROSS-VENDOR (Gemini Neon is the other vendor)
De-escalate when: the text is adopted and only code remains
Exceptional authorization: none
```
**What it amends (no file is edited).** All under `docs/implementation/`, read at design commit `dcdbec49`. X5 is
`m2/replay-join-x5/PROPOSAL.md`, X5-E1 `m3/errata-2026-11-13/ERRATUM-X5-E1.md`, C8
`m3/errata-2026-11-14f/ERRATUM-C8-ASSEMBLY-LEDGER-E1.md`.

| Short name | Places | sha256 |
|---|---|---|
| X5 | item 5e: lines 130, 134 | `da0676d2259c73ba2c95e8ffafb86653bfe9e5e860657cfd1eeba9149ad9a0c9` |
| X5-E1 | Part A: lines 30, 36, 83, 84 | `1375b771be97db9d7754b7f9c1a192bf4c88c4bd319eae1cd06cb3395ab2b44f` |
| C8 | statements 2, 6, 7; "Rejected" | `efdd03d0d5228e9793cfac35d78c2f8a8512ac478f90c56562f671ad2c908c19` |

X5-E1's Part B never became law. Its adoption receipt `ADOPTION-X5-E1.md` (line 7) and its reasons for 256 MiB stay as the
record of that value; the value in force is the one below. C8 statement 8 says that C8 did not change replay's limits;
this erratum does.

Code is read at product commit `c43450fa`. MEASURED means one Rust Run of 2026-12-25 in an unoptimised test build, with
the limits opened for the measurement. READ means read at the named line. ARITHMETIC is shown.

## Part A. Replay's retained bytes
**A1. The value.** Old (X5-E1 line 36, its reading of X5 line 134), the whole bullet:
> - 268 435 456 retained bytes (256 MiB). This is a local development bound, not a product limit. It is sized from the
> measured real closure trees, which every commit copies into memory and counts (erratum X5-E1). The corpus value of r3
> refuses capture of the real toolchain tree (REPLAY-CAP-1), so it would refuse a Run on those trees.

New, for the whole bullet: "- 1 073 741 824 retained bytes (1 GiB). This is a local development bound, not a product
limit. It is sized from a measured Run on the Rust provider's installed trees, which replay copies into memory and
counts (erratum X5-E2). Neither the corpus value of r3 nor X5-E1's 256 MiB admits that Run."

Old (X5-E1 line 30, its reading of X5 line 130):
> … `REPLAY_LIMITS` takes the values the host's replay corpus test (`crates/host/src/native_owner_tests.rs`) and X3d-2's
> storage tests already replay under, except retained bytes, which erratum X5-E1 sizes from the real closure trees:

New: "… `REPLAY_LIMITS` takes the values the host's replay corpus test (`crates/host/src/native_owner_tests.rs`) and
X3d-2's storage tests already replay under, except retained bytes, which erratum X5-E2 sizes from a measured Rust Run:"

**A2. The need.** Replay counts each distinct blob and each object frame it read, once (READ,
`crates/identity/src/closure.rs`:1766-1801). The commit stores exactly those (READ,
`crates/storage/src/commit.rs`:268-284). The Rust Run stored 261 objects of 543,723,959 bytes (MEASURED). The installed
tool trees dominate; the split was not measured. That is 2.03 times the old limit, so the old limit refuses the Run, and
it is 51 % of the new one. Beside it 530,017,865 bytes remain (ARITHMETIC). 512 MiB would refuse the Run too.

**A3. The memory cost.** Replay copies every blob it read into its own store while its caller still holds the original
(READ, `closure.rs`:1795-1800; `crates/host/src/fact_admission.rs`:105-114). So the bytes are in memory at least twice:
about 1.09 GB for the measured Run, and 2 GiB at the limit, plus any blob that the caller holds and replay does not read.
The third copy that X5-E1 named, in the commit's plan, is gone: the plan borrows replay's bytes (READ, `commit.rs`:254).
Whether another owner holds the trees at the same moment was not checked, so X5-E1's "two or three times" is still the
figure to plan with: up to 3 GiB at the limit. Whether a Mac with 8 GB can carry such a Run beside the provider was not
checked. The Run's own peak is NOT MEASURED: the whole test peaked at 3.54 GB, but its set-up alone had reached 3.26 GB
(MEASURED). This erratum asks for that measurement before the Run of 2027-01-22.

**A4. The disk cost.** The measured Run's object files took 544,399,360 bytes on disk (MEASURED); the ledger's database
and the journal come on top and were not measured. A second Run into the same store adds no object that is already there
(MEASURED). Objects are kept per project (READ, `crates/storage/src/ledger_store/recovery_read.rs`:231-233), so every
project that stores a Rust Run keeps its own copy of the trees, and a new version of the tools adds its changed files
again. One Run can store at most 1 GiB of objects, by length.

**A5. A promise that changes: "before the first real Run".** Old (X5-E1 lines 83 to 84):
> The bounded-memory replay reader is a later unit, before the first real Run (LD-DEC-7 item 5), and is not designed here.

New: "The bounded-memory replay reader is a later unit, due before any build for a customer (LD-DEC-67; erratum X5-E2),
and is not designed here." This is a decision of the lead, LD-DEC-67 of 2026-12-25, and it openly moves X5-E1's date. It
sets the same date for the ledger's index on the Run id (LD-DEC-7 item 9). The development Run of 2027-01-22 comes
before both. At `c43450fa` neither is done (A3; and the table of the Runs' own material has no index on the Run id
(READ, `crates/storage/src/ledger_store/recovery_material.rs`:14-23, :369)).

**A6. The other limits.** This limit alone does not let the Run through. Erratum RUN-LEDGER-E1 raises the bytes of the
ledger that stores a Run and of the one that reads it back; the three values land in one change (its R8). It binds every
later change of this value (its R7), and names two more limits that stand near a Rust Run (its section 1).

## Part B. The check of a project's own sources (C8-ASSEMBLY-LEDGER-E1)
**B1. The decision.** The check that runs before the analysis is assembled compares B, the bytes of the project's distinct
sources, with 268,435,456. It keeps that value. In the same change as A1 it gets a constant of its own, and no longer
reads replay's limit (READ, `crates/host/src/durable_run_precheck.rs`:41). E, the number of distinct sources, is still
compared with replay's 100,000 capture entries.

**B2. Statement 2.** Four places get new words. *Its opening.* Old:
> It never refuses a Run that replay would admit, so it prevents no commit: E and B below are lower bounds of what replay
> counts, so an E or B over its limit makes replay admission impossible for a candidate holding these sealed blobs.

New: "It refuses a project whose distinct sources exceed a limit of their own, 268,435,456 bytes (B), or replay's limit on
capture entries (E). E and B below are lower bounds of what replay counts. An E over its limit makes replay admission
impossible for a candidate holding these sealed blobs, so for E the check never refuses a Run that replay would admit.
For B it can: B's limit is lower than replay's, by choice. A larger project would otherwise run the whole analysis first
and could then be refused late, at replay or at the store, beside tool trees that its owner does not control."

*What it changes.* Old:
> The only outcomes it changes are those of Runs that are over a retained limit and that, without it, would have ended on
> another row before replay (an earlier refusal or an interruption); such a Run now ends on this row instead.

New: "It changes the outcome of a Run that is over one of its two limits and that, without it, would have ended on another
row before replay (an earlier refusal or an interruption); such a Run now ends on this row instead. For B it also changes
the outcome of a Run that replay would have admitted."

*Bullet B, its first sentence.* Old:
> - **B**, the sum of `bytes` over the distinct digests, compared with "268 435 456 retained bytes (256 MiB)" (erratum X5-E1
> Part A, `ARCH/docs/implementation/m3/errata-2026-11-13/ERRATUM-X5-E1.md`:36, adopted by `ADOPTION-X5-E1.md`;
> `REPLAY_LIMITS.retained_bytes`, `fact_admission.rs`:57).

New: "- **B**, the sum of `bytes` over the distinct digests, compared with 268,435,456, the check's own constant for a
project's sources (erratum X5-E2, Part B)."

*Bullet B, its last sentence.* Old:
> B is the control that distinguishes distinct from raw totals: a raw byte sum over duplicate contents would refuse Runs
> replay admits.

New: "B is the control that distinguishes distinct from raw totals: a raw byte sum counts a duplicate content twice, and
would refuse a project whose distinct sources are within the limit."

**What this means, plainly.** For the bytes, "never refuses a Run that replay would admit" is no longer true, and this
erratum withdraws it. A project with more than 268,435,456 bytes of distinct sources is refused before the analysis,
although replay might have admitted its Run: at least 530 MB of sources would fit beside the Rust trees, and about 939 MB
beside the TypeScript trees of X5-E1 (ARITHMETIC: 1,073,741,824 less 543,666,694, which are all blobs of the measured Run,
its sources included; and less 134,756,890). Nobody loses a Run by this: the check refuses the same projects as before, at
the same value.

The rest of statement 2 stays: both proofs that E and B are lower bounds, although for B no refusal rests on it any more;
the place, once, before `produce`; the charge for the pass; the two keys; that passing the check is not replay admission.
The row stays too (X5 item 5's structural row, `PROVIDER.PROTOCOL_VIOLATION`, `EVALUATION.INPUT_REFUSED`), but for B its
reason changes: it is this check's own row, not replay's refusal foretold. It blames the provider for a limit of the host.
That known fault is listed for after M3 and is not mended here.

**B3. Statement 4: nothing changes, and it needs no new words.** It bounds the work after the mint by caps that are
enforced earlier. Neither B nor replay's byte limit is among them.

**B4. Statement 6: it stays true word for word, with one addition.** The census still covers every Run that statement 2
does not refuse, "B at most 268,435,456, rows at most 100,000", because B's limit has not moved; "B at most" now names
the check's own limit. Addition: "B does not bound the closure trees. The census therefore covers statement 3's work
with the trees installed for each provider, the Rust trees included." The census stays owed, with the same gate.

**B5. Statement 7: how two controls are read.**
- *"row equivalence, scoped"* compares two refusals. For E it stands. For B it is run with the same smaller byte limit
  injected into both, because at the product's own values the two differ on purpose (control 4 below).
- *"no false positive"* stands word for word. It compares totals, not refusals. Its check on each milestone fixture's
  committed Run, that the evidence's `byte_length` is at least B, runs at the product's own limits, with nothing injected.
- The numbers of "the pre-check, scoped", 268,435,456 and one over, stand as written.

**B6. "Rejected": the reason of one entry.** Old:
> - **An approximate pre-check** (raw row totals, or totals including the fixed parts): it could refuse a Run replay admits
> (E-2).

New: "- **An approximate pre-check** (raw row totals, or totals including the fixed parts): raw totals count a duplicate
content twice, and the fixed parts are not the project's. For E it could refuse a Run replay admits (E-2); for B it would
refuse a project whose distinct sources are within the check's own limit (erratum X5-E2)."

## Controls the code must bring
1. *Values.* Replay's byte limit is 1,073,741,824, the other eight values of X5 item 5e are what they were, and the
   closure probe's own literal equals the new one.
2. *Boundary.* A candidate at exactly its need is admitted, and one byte less refuses on the structural row (X5 item 5e's
   test, unchanged in form).
3. *The check's own limit,* through the composition and with the production constant. Distinct sources of exactly
   268,435,456 bytes pass. One byte more refuses on the structural row with the key
   `j3d-ts.assembly-precheck:retained-bytes`, with no content read. Red if the check reads replay's limit again.
4. *The gap.* Replay is run, at the product's own limits, on a candidate with 268,435,457 bytes of distinct sources, and
   admits it; the check refuses the same sources.
5. *Entries.* The check's limit on E still equals replay's.
6. *The Rust trees.* The real Rust closures pass capture at the new limit and are refused at 268,435,456. The
   refusal is expected, not yet measured: the split between the trees and the other blobs was not measured (A2).
7. *Statement 7's comparisons,* as B5 reads them.

## Not changed
- The other eight values of X5 item 5e; X5's items 4, 5, 5a to 5d and 5f; every row, key and remedy.
- X5-E1's Part B, which stays without standing, with its two open findings.
- C8 statements 1, 3, 4, 5 and 8, statement 7's other controls, and the row for an exhausted snapshot ledger.
- Custody: the tool trees stay in the Run's inventory and stay counted.
