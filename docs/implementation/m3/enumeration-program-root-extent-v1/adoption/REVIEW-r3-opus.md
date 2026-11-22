VERDICT: ACCEPT WITH ADVISORIES
Opus confirmation review of PROGRAM-ROOT-EXTENT-1 r3 (R2-DEEP, medium). Subject sha256 `dcc1805e…5693` checked; 271 lines. Read only.

## 1. Diff r2 → r3
`diff` gives exactly the 9 hunks line 4 lists, each inside one of its 6 named changes. Everything else is byte for byte r2.

## 2. N1 and N2
- N1 RESOLVED. No production join or budget remains; S = 1024 appears only as the test-only `pack_join`'s constant (r3 :175).
- N2 RESOLVED. The precharge sentence is gone from §8 (r3 :201). §6 and §10 say "no production charge" (r3 :172, :176). §11 items
  11-12 now concern the test's inputs and the residual. `grep` for MAX, precharge and `join_cells` finds no charge left.

## 3. The simplification: acceptable
- Every disagreement fails closed. If the host refuses a root the evaluator would admit, the Plan ends at the Plan. If the host admits
  a root the evaluator refuses, the J-eta join refuses. No path commits a Run with a wrong extent, and replay re-runs the join with
  compiled law. I found no missing refusal and no security gap. Clauses (b) and (c) bind in all three implementations, and section
  4's laziness keeps every Plan that commits today byte-identical.
- r3's reading of the end is right. `enumeration_end` (refusal_end.rs:909-920) routes a refusal through `origin_end` (:928-933). A
  refused verdict always carries `origin: None` (execution_capture.rs:780-792), so it always ends on the host-invariant row, never on a
  provider row; only an `Error(MissingBlob)` can carry an origin (:793-803). Every other extent rule has the same end today.
- r3's "not established" (which retained records outlive that refusal, §11 item 12) can go to the code unit. The end commits no Run:
  no runId, executionId or coverage (r3 :178). Records retained before J-eta are the same for every existing late refusal, so this
  unit does not create them. That is an observation for the code unit, not a precondition of the law.
- A production Plan-time check is NOT required. The smallest one would need a sound charge (my N1 and N2) for little gain.

## 4. E-1's reworded clause (r3 :58)
Same meaning as r2's, with the three tests named: snapshot member; a membership row not excluded by §5; under no excluded prefix.
It is exact against section 1 (a)-(c) and the code-suffix sentence there. New defects in r3: none blocking.

## REPAIRS (not blocking; notes for the code unit)
A1. §6 (ii) "the join's refusals hold `EXTENT_PATHS` iff the host ends the Plan on `binding-extent-paths`". When the host refuses,
    it builds no EnumerationPlanV1, so the refusing cases have no host-built Plan to join. The test must build the Plan the host
    would have written with that root (by hand or by a test hook), or check only the admitting cases plus the refusal at the Plan.
A2. §6 (ii) uses `pack_join`'s budget (STEPS 1024). Each projection spends about 1 + rows + paths (my r2 N1), so test layouts must
    stay well under about 500 snapshot files, or the test must pass a larger S. Otherwise the join returns `Err(Limit)`, not a result.
A3. §6 (ii) relies on `ENUMERATION_INVENTORY_MISSING_RECORD` being a fault, not an `Err`, when no inventories are passed (r3 :175,
    citing :1222). I did not verify this; it belongs to §11 item 11.

NOT CHECKED: §11 items 11-12; `AssembledPlan` against `read_inputs`; outcomes.rs:452-484 and :1375-1383 (r3's reading taken).
