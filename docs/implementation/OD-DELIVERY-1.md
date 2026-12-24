# OD-DELIVERY-1: delivery discipline across lead rotations

Status: accepted owner operating decision, revision 1, recorded 2026-11-17 UTC
(2026-11-16 America/Los_Angeles). Applies equally to Codex and Claude leads.

## Authority and precedence

The owner approved the preceding delivery-process and enforcement proposal:

> i approve this. how do we ensure that whoever the lead is follows this? i tend to rotate between you (codex) and claude.

This records that approval and its shared startup/handoff enforcement. It is
an operational instruction, not technical acceptance of code or a resumption
of implementation. The owner-requested pause remains until explicit resume.

Use this decision with [OD-PACE-1](OD-PACE-1.md), including its dropped steps
and override of older procedural requirements. [OD-REVIEW-ORDER-1](OD-REVIEW-ORDER-1.md)
retains its particular review-order conditions; [OD-REVIEW-1](OD-REVIEW-1.md)
retains reviewer independence and eligibility. Older plans do not reintroduce
procedures dropped by OD-PACE-1. Preserve their frozen bytes and note the
applicable overlay in the existing brief. Product law, required tests, route
preflight, binding, security, signing, durable-format and qualification gates
remain. Do not reinterpret product one-shot semantics or an automatic safety
rejection as an infrastructure retry. If a conflict remains, stop only the
affected action and resolve it once in the existing brief.

## Every lead starts and hands over the same way

1. Read this decision through both tools' shared bootstrap, then the live
   `CURRENT-STATE.json` policy pointer, current lead selection and execution
   map. Verify the selected plan/route and product/architecture pins as usual.
2. Before any dispatch, record one short acknowledgement in the existing live
   map: lead session/provider, policy ID/revision, pause/resume state, current
   product outcome, next action and any inherited exception with its expiry.
   Re-read on takeover or context recovery; an existing acknowledgement for
   this session and revision can be reused. Do not create a receipt per step.
3. Exactly one lead owns dispatch. On an owner-authorized rotation, update
   the existing current lead selection and hand over pending work, reviews,
   exceptions and allowance information. The outgoing lead stops dispatching.
   A saved Claude or Codex session must explicitly read the current policy and
   handoff before resuming; its old conversation is not current authority.
4. Neither lead may silently waive this policy. Missing acknowledgement or
   unresolved contradictory instructions blocks the affected dispatch, not
   a new investigation into the whole governance system. Changes that set
   aside owner decisions return to the owner; routine choices stay with the lead.

## Dispatch and delivery rules

- Each task advances a named M3 product outcome. TypeScript end-to-end first,
  then Rust and remaining accepted M3 obligations; owner review before M4+.
- Use one brief, normally about a page, with these six fields: product outcome;
  smallest useful deliverable; existing acceptance checks; model/reviewer count
  and reason; investigation/correction allowance; next integration dependency
  and action. Include required route metadata and exact candidate identity.
- For accepted-design implementation, review the plan with the code. One
  independent review workflow for ordinary work; the original reviewer confirms
  repairs. Keep stronger reviews for protected scopes and law as required by
  the policies above. Do not recreate initial/final ceremonies, blanket input
  manifests, per-step grants or routine decision panels. Tool versions and
  binary hashes belong in the run log where required.
- Default staffing is one author and one reviewer. Add a worker only for an
  independently advancing deliverable or a required additional review. Use the
  lowest eligible route; escalation needs a concrete unresolved question and
  de-escalation condition. Model changes require properly launched sessions.
- Every investigation has a question, bounded attempt and stop condition.
  After two unsuccessful corrections for the same issue, reassess or simplify
  before another round. Required defects remain open until actually resolved.
  Write operation charging with implementation, rather than deriving it later,
  wherever the accepted accounting method permits.
- A tooling task must name its blocked product check, minimum repair and exit
  condition. Defer work without that connection. Ready, reviewed changes with
  satisfied dependencies and passing required macOS/Linux lanes take priority
  for integration and the already-authorized push. Never merge just to improve
  a commit count. Keep unsafe/unbound work blocked and advance independent work.
- Keep one live execution map, selected by CURRENT-STATE.json. Other status
  surfaces point to it; historical evidence remains intact. Handoffs contain
  current facts and links, not copied histories. Do not add a parallel tracker.

## Cost limits and enforcement

Target at most 20% of effort on coordination/tooling. This is an allocation
target, not permission to skip product checks. Where allowance information is
available, reserve roughly 25% for review, repair and integration. Do not guess
provider quota or equate token counters with billing. Each work brief names a
bounded allowance using available usage data or explicitly labelled agent-time
estimates; unknown usage is reported as unknown.

An exception is one short entry on the existing map: product blocker, reason,
additional allowance, displaced work and expiry/exit condition. The lead may
make bounded allocation/staffing exceptions within accepted authority, but
cannot waive correctness, owner decisions or required gates. Exceptions expire
at handoff unless the incoming lead explicitly reassesses them. No open-ended
tooling expansion or automatic renewal.

The coordinator checks the six fields before dispatch. A worker reports a
missing field or scope expansion before the affected work. The existing
independent reviewer flags departures in the same review; a lead cannot dismiss
that flag without recording the applicable rule or a permitted exception.
This adds no separate process reviewer, panel or approval round.

At each integration, report delivered behavior, review rounds, ready-to-merge
delay, recorded usage/unknowns and exceptions in the existing map. Evaluate the
trial after three integrated units, or sooner if the agreed allowance is spent
without integration. Report cost and defects, not document/review counts.
Correct drift before starting more affected work. No new analytics framework
or automated dispatch enforcement is commissioned by this decision.
