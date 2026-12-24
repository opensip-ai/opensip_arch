# LD-DEC-15 staged scale-successor plan

Status: staged planning deliverable prepared under owner authorization,
2026-11-17 UTC. Direction is approved in
[LD-DEC-15](../LD-DEC-15-SCALE-DIRECTION.md). Detailed unit acceptance and execution
are pending; implementation starts after M3 owner review and applicable resume.
This plan does not select a replacement lead or replace the current M3 plan.

Capability route: R3-FRONTIER
Codex: gpt-6-astra / high
Claude: claude-fable-5-2 / high
Claude long-horizon lead: claude-fable-5-2 / high
longHorizonLead: true; successor coordinator owns architecture dependencies across staged implementation and review
Escalate when: an R2 successor review and correction leave an unresolved contradiction in identity, source semantics or replay completeness
Escalation route: R4-EXCEPTIONAL
Independent review: separate non-author sessions at each unit's eligible route; preserve stronger security, signing, durable-format and qualification reviews
Review strategy: SAME-VENDOR-SEPARATE-REVIEW under OD-REVIEW-1
De-escalate when: a bounded measurement or accepted-design implementation unit has closed invariants; dispatch on its own R1/R2 brief
Exceptional authorization: none; R4 requires an explicit authorized route transition

## Six-field work brief

1. **Product outcome:** scale complete project Runs and later edit feedback while
   preserving source accuracy, evidence binding and replay.
2. **Smallest useful deliverable:** staged dependencies and acceptance criteria
   now; after M3, a reproducible baseline plus the smallest measured successor.
   Do not commission all stages as one implementation task.
3. **Existing acceptance checks:** current identity/native/workflow/qualification
   contracts; LD-DEC-15 G1–G4; LD-DEC-4/7 compatibility/storage gates; required
   independent reviews, binding and integration lanes. Concrete unit briefs must
   name the applicable controls before code starts.
4. **Model/reviewer count:** this coordination plan was authored at verified R3
   Astra/high. Default later units: one eligible author and one independent
   review workflow; stronger protected-scope reviews remain. Use R1 for bounded
   mechanics, R2 for successor analysis and escalate only for unresolved issues.
5. **Allowance:** initial post-M3 measurement/design brief gets an estimated
   60-minute author checkpoint and 30-minute review checkpoint, not a completion
   promise or measured quota. Define machine/time/work caps before execution.
   Each later unit receives its own bounded allowance and exit criterion in
   the existing map before dispatch. After two failed corrections, reassess.
   Actual provider allowance is unknown; no blanket multi-stage allocation.
6. **Next integration dependency/action:** finish current M3 and pause for owner
   review. The incoming lead then pins the integrated baseline and opens stage
   1's bounded brief. No workers or benchmarks are dispatched by this document.

Planning evidence only: product main `e7a20dbcf99b33c0aab13b6ac6b92a9705dd79ce`,
architecture HEAD `8c463cfb5bb856e9ca094f427fac8c4fe077dc29`, M3 candidate
`27112c39d46b18cc9591ae87963a9e73a23128c7` (not integrated main).
These are not future execution pins; each stage re-pins its actual candidate.

## Stage 1 — baseline and multi-project accuracy

**Output:** one reproducible baseline and an explicit multi-project semantic
contract, with the smallest accuracy repair if required. Owners: provider/native
semantics with host/qualification review where affected.

Use pinned corpora and hardware, including a single large program, many programs
sharing dependencies, differing `paths`/strictness, re-exports/augmentations and
existing milestone fixtures. Start with existing manifest/record sizes and
bounded runs. Record compiler/provider/config identity, source bytes, programs,
facts, peak memory, stage time, work-budget headroom, commit and replay cost.
Reported historical experiments are inputs, not substituted execution results.

**Acceptance:** reproducible commands/results; typed refusals and incomplete work
visible; source oracle and cross-project options semantics explicitly defined;
current fixture regressions pass; any affected accuracy defect repaired before
claiming those semantics. Rank actual bottlenecks and name the first successor.
No public capacity/latency claim from synthetic or incomplete measurements.

**Dependency:** M3 review and accepted execution brief. If current M3 evidence is
shown to rely on incorrect semantics, return that defect to its M3 owner without
waiting for this stage. Measurement need not await unrelated feature adapters.

## Stage 2 — full-run structural capacity

**Output:** the smallest end-to-end successor relieving the measured full-run
bottleneck, then additional slices as justified. Owners: identity, host,
components/protocol, evaluator and storage/lifecycle for the affected chain.

Specify versioned bounded record trees, canonical boundaries/order, counts,
membership, duplicate/omission checks and retention closure before changing
writers/readers. Address root fan-out as well as leaf size. Introduce batching
and streaming where the measured path needs them. Stage immutable objects and
publish one accountable complete root; preserve replay and charge work before
performing it. Recheck whether accounting laws need successors as algorithms
change; lower resident memory does not erase cumulative work charges.

**Acceptance:** small-corpus parity; complete larger-corpus commit/replay;
missing/duplicate/reordered chunk refusals; exact-bound controls; crash/publication
and GC/retention controls; old-domain readability or truthful unavailability per
the accepted compatibility rules; required independent reviews and integration
lanes. No silent record truncation or independent partial Runs presented as a
complete project Run.

**Dependency:** stage 1 identifies the actual blocker; owned schemas/protocols
are accepted before implementation. End this stage's slice when the declared
workload completes correctly; do not rewrite every record speculatively.

## Stage 3 — safe reuse and bounded persistent workers

**Output:** reviewed INC-1/relevant protocol successors and an implementation
showing useful warm/edit improvement with equivalent current-Run evidence.
Owners: identity, provider/components, host and lifecycle/security as affected.

Separate parse sharing from semantic result reuse. Define keys/invalidation for
the applicable source, compiler/options, resolution inputs and negative probes;
never transfer old-Run authority through a cache. Define bounded memory/eviction,
process isolation, cancellation/revocation and terminal-state behavior before
making one-shot workers persistent. Implement reuse only where the measurements
justify the complexity.

**Acceptance:** fresh versus reused result parity across body/signature edits,
config changes, dependency additions/deletions, resolution changes and compiler
updates; cold fallback when invalidation is uncertain; stale/poisoned-cache
refusals; bounded retained memory and truthful accounting; cancellation,
revocation and worker-failure controls. Current Plan/snapshot admission remains
mandatory. Independent review precedes adoption of changed identity semantics.

**Dependency:** stage 1 accuracy contract and the specific stage 2 formats this
path consumes. Design can proceed independently where those interfaces are
settled; no need to complete unrelated structural slices first.

## Stage 4 — editor/watch performance qualification

**Output:** measured interactive behavior over the accepted reusable core,
followed by concrete supported-corpus/hardware SLOs. Owners: workflow/editor
surface, provider/host and qualification.

Keep completed-snapshot diagnostics, watch-triggered fresh runs and unsaved-buffer
analysis explicit. Define overlay/document-version identity and stale-response
rejection before accepting editor buffers. Ephemeral/advisory results cannot
supply durable repair/baseline authority. Bound query/context output and preserve
the exact Run across pagination.

**Acceptance:** late diagnostics cannot certify newer text; cancellation and
rapid edits stay bounded; cold/warm/edit latency, p95 query time, memory and store
size are measured on declared workloads; incomplete/refused runs stay visible;
semantic parity and existing privacy/authority checks pass. Publish no sub-second
or large-repository claim until its qualifying evidence exists.

**Dependency:** only the accepted reuse/overlay/query successors the advertised
behavior needs. A completed-snapshot editor view need not wait for cross-edit
reuse; its claims must match its actual behavior.

## Interface sequencing and stage control

| Commitment | Required before that commitment |
| --- | --- |
| Real durable user data / supported stored formats | Existing LD-DEC-4/7 gates and the affected stage 2 compatibility/retention obligations |
| Multi-project semantic support | Stage 1's defined and verified compiler/config semantics |
| Cross-edit reuse / persistent worker support | Stage 3 identity, invalidation and lifecycle acceptance |
| Interactive latency / unsaved-buffer authority claims | Applicable stage 4 qualification and authority limits |
| Context, intent, remediation or test-plan interfaces | Their versioned workflow/evidence contracts; only scale successors they consume |

At each stage checkpoint, the lead records the delivered behavior, evidence,
remaining uncertainty, measured cost/unknowns and next smallest unit in the
existing live map. Reuse original LD-DEC-15 panel/red-team evidence; do not create
new decision panels for already approved direction. New consequential choices
follow the applicable decision policy. Ordinary accepted-design work follows
OD-DELIVERY-1's combined plan/code review. This plan is a dependency sequence,
not a second live status board or blanket execution grant.
