# LD-DEC-15: owner-approved scale direction

Status: architectural direction approved by the owner, 2026-11-17 UTC.
The staged successor plan is authorized for preparation. Implementation follows
the M3 owner review and the applicable accepted unit plans; the current pause
and lead handoff remain unchanged. Repository publication is pending.

## Authority and relationship to the original recommendation

Owner instruction, following the six-point Codex recommendation in this session:

> okay, approved - the architectural direction and i authorize a a staged scale-successor plan

This adopts option B / timing variant 2 with the refinements below. It resolves
the pending-owner direction in the original LD-DEC-15 recommendation. It does
not accept new schemas, identity algorithms, implementation, or qualification.

Original evidence remains byte-for-byte at
`/Users/sb/code/.opensip-implementation-cache/lead-2026-10-25/decisions/LD-DEC-15-scale-structure/`:
`BRIEF.md`, `DECISION.md`, `PANEL-trust.md`, `PANEL-cost.md`, `PANEL-codex.md`,
`REDTEAM.md` and its experiment records. Original `DECISION.md` SHA256:
`45f286947cb0654cc7e5ebe490c9aee1c30123e372a1d4772c9f5abf28971679`.
Its historical "recommended; not decided" label is superseded by this approval
for direction only. The panel/red-team evidence predates these owner-approved
wording refinements; no new independent review of those refinements is claimed.

## Approved direction

1. **One project-wide Run remains the unit of trust.** Preserve a coherent
   source snapshot, Plan, accountable publication and independent replay.
   Scale its internals through bounded, by-reference records, batched delivery
   and streaming evaluation/replay. This does not require one compiler Program
   or an entirely resident graph. Chunk roots must preserve ordering, membership,
   completeness, retention and bounded traversal, not merely valid hashes.
2. **Preserve source-based compiler semantics.** Define multi-project resolution
   and each project's compiler options explicitly; support project references
   through an accepted successor. Generated declarations are not a general
   authoritative substitute for source. This restriction does not ban genuine
   declaration inputs already admitted by the existing contracts. Correct the
   dependency-options accuracy issue before qualifying affected multi-project
   behavior; a defect affecting current M3 correctness belongs in M3 repair.
3. **Bounded caching and worker reuse are the direction.** Select their detailed
   mechanisms from measurements. Keys cover the inputs relevant to each cached
   computation, including applicable source, compiler, options and resolution
   dependencies. Retain eviction, memory accounting, cancellation, revocation
   and isolation. Reused computations require admission under the current Plan
   and snapshot; cache presence grants no authority.
4. **Finish M3 before scale implementation.** After the owner's M3 review,
   sequence baseline/accuracy, structural full-run bottlenecks, cross-edit reuse,
   then interactive qualification. Affected storage/identity changes precede
   public commitments that depend on them. Unrelated M4 work depends only on
   the successors it actually needs; the original blanket "before any M4
   surface" is replaced by this dependency rule. M4 still requires owner review.
5. **Measure complete, correct work.** The headline is the largest fixed scale
   workload completing full-scope analysis, durable commit and offline replay
   within declared time/memory on named hardware. Narrowed or refused work is
   not a successful full Run. Report cold, warm and edit performance separately,
   with semantic parity, coverage/census denominators and unresolved-edge rates.
   Prior file-count and work-unit estimates are not support or delivery promises.

## Guards for affected drafts and authorized amendments

- **G1:** Preserve compiler resolution over source; introduce no generated
  interface boundary as a general source of fact authority.
- **G2:** Records growing with files, facts or units anticipate a versioned
  by-reference successor. Retain truthful refusal at the current bound;
  truncation must not masquerade as a complete result.
- **G3:** Fact identity must not depend on positions manufactured by derived
  artifacts as substitutes for source identity.
- **G4 (replaces the original wording):** Current snapshot, fact, coverage and
  Plan identity rules remain binding for M3. Future cross-edit reuse requires an
  explicit, versioned successor with independent review and compatibility
  evidence. M3 does not commit future implementations to today's physical record
  layout, process lifetime or project-reference refusal.

These guards apply when affected drafts are next revised or an authorized
amendment is made. Frozen accepted contracts/reviews remain unchanged; this
decision is not a code-only bypass of their limits or identity rules.

## Evidence, dissent and reconsideration

All three original panelists recommended B / 2. The strongest red-team finding
was silent semantic divergence from generated declarations, including options,
paths, overloads and source attribution; source semantics and the explicit
multi-project accuracy work answer that finding. Cost estimates remain materially
different and uncertain. Neither a production ceiling nor a cheaper compiler
replacement is established by those reports.

Reconsider a mechanism if it fails semantic parity, bounded-resource accounting,
complete replay or crash/retention controls. Revise stage scope from measurements
if its presumed bottleneck is absent. Changing the single-Run trust boundary or
weakening source authority requires a new explicit decision, not a tuning change.
Existing LD-DEC-4/7 readability, compatibility and storage gates remain.

## Follow-through

[Staged scale-successor plan](scale-successor/PLAN.md).
Live scheduling remains the single `coordinator/MAP.md` selected by
`CURRENT-STATE.json` → `operatingPolicy`; this document is not another tracker.
Recorded under the owner-authorized R3 coordination session
`01a1d3d3-483e-7460-b507-6274c2b70bd9`, with actual route preflight passed.
