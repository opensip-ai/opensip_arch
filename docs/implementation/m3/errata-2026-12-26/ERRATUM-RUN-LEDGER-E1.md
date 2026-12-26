# ERRATUM RUN-LEDGER-E1: the ledger that pays for storing a Run and for reading it back

**Status: r3.** Both reviewers accepted r2; r3 is r2 with their ten repairs. It words lead decision LD-DEC-67
(2026-12-25), items 2, 4, 6 and 8. Author: Claude claude-opus-5-6/medium. It is law when the lead's adoption receipt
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
**What it amends (no file is edited).** All under `docs/implementation/m2/`, read at design commit `dcdbec49`. X3c is
`ledger-blob-x3c/PROPOSAL.md`, X3d `commit-session-x3d/PROPOSAL.md`, X6 `carrier-recovery-x6/PROPOSAL.md`, X1
`ordinary-platform-x1/PROPOSAL.md`, OWNER `initial-root-binding-owner-selection-v1/owner.md`.

| Short name | Place | sha256 of the file |
|---|---|---|
| X3c | item 9, line 280 | `2fed6338c333a21d225dae06e7052033d357ef81940c2d061946f7d14ff9023c` |
| X3d | item 8, line 366 | `38e658d88d91ed4630c9944b3361f02456d31f5dcded0a1e28c0a53dada2b483` |
| X6 | item 5, line 98 | `1b89180259acc9e2c8748f3094f8e5b7e53b7bcecb36cfc4129d20db893c2998` |
| X1 | item 5, lines 82, 83 | `5807f0cdc401122eafd9c7a314b23814c5f91fc787985954e4b5d80c4b6506a5` |
| OWNER | lines 59, 63 | `35953d09bc34e7b3d5b68c971f2c0e0f36ee0f8122ae480dff8017f9c562bc55` |

Code is read at product commit `c43450fa`; `sec/` = `crates/security/src/`, `sto/` = `crates/storage/src/`, `plat/` =
`crates/platform/src/`. MEASURED: one Rust Run of 2026-12-25 in an unoptimised test build, with the limits opened for the
measurement. READ: read at the named line. ARITHMETIC is shown.

## 1. Why
A Run stores every byte that its replay read, the installed tool trees included. All blobs of the
measured Rust Run, its sources included, weigh about four times the TypeScript trees of erratum X5-E1's count; the
installed trees dominate them. Two ledgers with the plain byte cap, 268,435,456, therefore refuse the Rust Run
(MEASURED):
- the write attempt used 617,843,974 bytes, 11,788 of 65,536 objects and 70,721 of 131,072 edges;
- recovery, reading that Run back, used 582,652,007 bytes, 1,403 objects and 9,290 edges.

Only the bytes are too few. So only the byte cap moves, and only for these two. Two other limits stand near a Rust Run:
the 10 s trust-freshness rule, and the component admission's edges, used to 89 % (MEASURED). Neither moves here.

## 2. The new profile
**R1. One new ledger profile, the STORED-RUN PROFILE.** Its caps are 65,536 objects, 131,072 edges and 2,147,483,648
bytes: the plain ledger's objects and edges, and its own bytes. The per-record ceiling of 4 MiB stays. It has its own
constructor, as the three larger profiles have (READ, `plat/work_ledger.rs`:272, :296, :323). The plain ledger and
`with_limits` do not change.

**R2. Exactly two users.**
- *The write entry's attempt ledger.* The write entry is the durable creator-class entry (X1 item 1's third producing
  entry). Its attempt A and, on X1 item 7's creator-class sequence, its attempt B both start on the stored-Run profile.
- *Recovery's own ledger* (X6 item 5).

A test twin takes the profile of the entry whose place it takes, by purpose. Tests also get a way to build a smaller
ledger on this profile's caps; it only lowers.

**R3. The purpose of the entry chooses the profile.** The entry names its purpose when it allocates the attempt.
`InitialInstallationAttempt::begin()` does not choose, because read receipts start there too (READ,
`sec/custody/read_premise.rs`:331-338). No request, flag, environment value, project or measured size chooses.
- *These stay plain:* a read receipt's attempt, recovery's read receipt included; the attempt of an
  `admit_ordinary_writer()` that is called outside the durable entry (today only the sweep, READ,
  `sec/custody/settlement_sweep.rs`:112), which stores no Run; the write gate; the read session; the sweep's own ledger.
- *What holds this.* Inside the security crate: the purpose is a closed type, only the durable entry can make its
  stored-Run value, and recovery's allocation is private to recovery. The platform's constructor must be public, because
  the security crate calls it, so the compiler does not stop a third crate. Review holds that. There is no source check.

**R4. The creator's act keeps the plain caps.** The route is known only after attempt A's producers and the presence probe
have run (READ, `sec/custody/installation_routing.rs`:245-249).
- When the probe finds the installation positively absent, `run_initial_creator` runs. The first thing it does is to
  NARROW attempt A's ledger to the plain caps: 65,536 objects, 131,072 edges, 268,435,456 bytes. This comes before
  `mint_intent` and everything in it, the ExecutionId's reservation and the notice included (READ,
  `sec/initial_installation.rs`:801-835). When the installation is present, nothing is narrowed.
- It is the same ledger, and what was used stays used. Each cap becomes the smaller of its present value and the plain
  value, so narrowing can never raise a cap.
- Narrowing refuses if any of the three dimensions has already used more than its plain cap (use equal to the cap is
  allowed), if the ledger has failed, or if the attempt is latched. The refusal latches both the ledger and the attempt,
  and takes the budget row (section 5), with no new kind of budget failure. There is no ExecutionId, no notice, no
  intent, no effect and no attempt B.
- The test comes before the caps are lowered, because `charge` subtracts the use from the cap without a check (READ,
  `plat/work_ledger.rs`:453-461). Narrowing exists on the ledger only; a scope inside a piece of work has no such method.

## 3. How much an attempt needs, and what replay may admit that the attempt refuses
**R5. The need in bytes** (READ, `sto/commit.rs`:325-337 and :404-406; `sto/ledger_store/project_commit.rs`:54-58,
:225-239):

    need = blobs + 2 x frames + 512 x objects + the rest

- *Blobs:* the length of each distinct raw blob, once, for its write, its read-back and its barriers together.
- *Frames:* the length of each object frame, twice: in `plan_cost` and in `publication_cost`. *Objects:* all distinct
  ones.
- *The rest,* about 74 MB: custody and trust checks, opening the ledger, the attempt row, the journal, the rechecks and
  the staged rows. It is not a constant. It grows with the release's members, with the depth of the home path and with
  the number of stored objects: the manifest and the inventory are charged at their length, and once more when the same
  Run is committed again (READ, `project_commit.rs`:512-558). Each is parsed under a work bound of 4 MiB (READ,
  `sto/commit.rs`:58-62), so together they add about 16,777,216 bytes at most. The bound counts work, not bytes: one
  unit for each value and one for each byte of its texts and names (READ, `crates/identity/src/schema.rs`:67-89), and
  more for the schema check. It leaves out the quotation marks and commas: a digest is 67 bytes in the file and at least
  65 units. So it is taken as a bound on length, close but not proved.

The measured Run (ARITHMETIC). It stored 261 objects of 543,723,959 bytes (MEASURED). `plan_cost` charged 57,334 bytes
(MEASURED), of which the Run id is 69 (READ, `sto/ledger_store.rs`:770). So the frames are 57,265 bytes and the blobs
543,666,694. The need is 543,666,694 + 114,530 + 133,632 + 73,929,118 = 617,843,974, which is 29 % of the cap; the last
term is what remains. A second Run into the same store needs about the same (MEASURED: 616,726,028).

**R6. Replay can admit a Run that the attempt refuses.** Replay counts blobs and frames once each. No sentence of the law
may therefore say that the attempt takes whatever replay admits. Such a commit refuses on the budget row, and no Run is
recorded. Two cases, ARITHMETIC:
- *By edges.* The attempt spends about 13 edges on each stored object, and the measured Run spent 67,328 on everything
  else: (131,072 - 67,328) / 13 is about 4,900 stored objects. More are refused whatever their bytes. This is not new.
  The refusal comes only after the whole analysis.
- *By bytes.* With replay's limit at 1,073,741,824 (erratum X5-E2) and at most 4,900 objects, the attempt's bytes run out
  only when the frames alone pass about 997 MB (about 981 MB with the most that the manifest and the inventory can add),
  which leaves less than about 77 MB (93 MB) of blobs. The installed trees are blobs and weigh more than that:
  134,756,890 bytes for TypeScript in erratum X5-E1's count. If every other byte that replay admits were a frame, the
  need would be 2,089,164,676 with those trees (58 MB below the cap) and 1,680,254,872 with the Rust Run's 543,666,694
  bytes of blobs. The first margin is thin, but it is larger than the 16,777,216 bytes that the manifest and the
  inventory can add: 2,105,941,892, still 41 MB below the cap. A control holds it.

**Where the code departs from the law.** Accepted law puts all of a commit's work into one reservation before the first
write: X3d line 225; X3d line 319, which names "`publish`'s fixed SEAL, witness, staging and commit costs"; and X3c line
280, "A commit whose declared objects and staged bytes cannot be reserved refuses on the budget row before the first
object is written; it is never truncated." The code at `c43450fa` departs from all three. This erratum neither accepts
nor amends that. The code reserves only the attempt row and the objects (READ, `sto/commit.rs`:404-406). The journal,
the rechecks and the staged rows are charged later: 11,784,206 bytes in the measured Run (MEASURED). A shortage there
stops the commit before the evidence `COMMIT`, but objects are then already published, and a `SEAL` may already be
durable, so that a `REV` is owed. The unit RESERVE-WHOLE-1 owes the repair, before the end of milestone M3.

## 4. Recovery may never fall below a stored Run
**R7.** Recovery's limits may never go below what a Run that is already stored needs: not its caps, in any of the three
dimensions, and not its read limits. This binds later changes as well:
- a change that raises replay's limit, adds to what a Run stores, or enlarges the installed tool trees first shows that
  the largest Run it lets in can still be read back;
- a later design that stores less, for example no tool trees, frees no room for the Runs that are stored already;
- the attempt's cap may go down at any time (only new Runs are refused), but then recovery keeps its own.

**The three dimensions.** Recovery charges each stored object's length once, before it reads it (READ,
`sto/ledger_store/recovery_read.rs`:287-293). For the measured Run that is 543,723,959, plus 38,928,048 for the rest. For
the largest Run, 1,073,741,824 bytes in 4,900 objects (ARITHMETIC):
- bytes: about 1.12 GB, 52 % of the cap, with 1,024 bytes for each object beyond the measured 261; about 1.03 GB are left;
- edges: about 46,400, 35 %, at about 8 an object and 7,202 for the rest; about 84,600 are left. Both costs of an object
  are its opening, which has two parts (READ, `recovery_read.rs`:49-53, :267-268; `plat/filesystem.rs`:493-504), and its
  read;
- objects: at most 25,903, 40 %; 1,403 were used for 261 objects, so at most 5 each, and 1,403 more; 39,633 are left.

Even if an attempt could spend all its edges on objects, 131,072 / 13 = 10,082 of them, recovery would stay within its
caps.

**The read limits.** Recovery parses each record under a bound of 4 MiB and retains at most 16 MiB for the five bodies
of a Run: receipt, association, availability, manifest and inventory (READ, `recovery_read.rs`:34-42;
`recovery_material.rs`:39-41). Above either, it reports the ledger unreadable. Staging parses the manifest, the
inventory and the availability record under the same 4 MiB, which is about 12 MiB at most for the three (section 3 says
what that bound counts). The receipt and the association have a fixed number of scalar fields and do not grow with the
Run (READ, `sto/commit.rs`:772-806). R7 also binds a change to staging's bound.

**What can grow after the commit.** The stored objects of a Run do not. What recovery reads around them can: the registry,
the store's chain of generations and the journal's carrier are read on the same ledger (X6 item 5), and they were small in
the measured store. All of them together have the room left above. Whether bounds of their own keep them within it over a
store's life was not checked. R7 also binds a change that lets one of them grow.

**R8. One change.** Replay's new limit (erratum X5-E2), the attempt's profile and recovery's profile land in one change.
No build has the attempt's or replay's new value without recovery's. A build from before the change cannot read back a
Run above its own cap: it refuses on the budget row, which is never absence, and writes nothing.

## 5. The amended places
**X3c item 9.** Old (line 280):
> The owner's 256 MiB cap therefore also bounds one commit's new object bytes.

New: "The byte cap of the operation's ledger therefore also bounds one commit's object bytes, together with its frames a
second time and the rest of the attempt's work. For a commit that entered through the durable creator-class entry that cap
is 2,147,483,648 (erratum RUN-LEDGER-E1). Any other writer's commit stays at the owner's 268,435,456, and a later command
that stores Runs through `admit_ordinary_writer()` needs an amendment first."

**X3d item 8.** Old (line 366, on the settlement reserve):
> Its work was charged inside the owner's caps before any effect.

New: "Its work was charged inside the caps of that attempt ledger's profile before any effect (erratum RUN-LEDGER-E1)."

**X6 item 5.** Old (line 98):
> Recovery owns one failure-latching `WorkLedger` at the owner's caps (65536 objects, 131072 edges, 256 MiB), one per
> process, allocated like 458c's session.

New: "Recovery owns one failure-latching `WorkLedger` on the stored-Run profile (65536 objects, 131072 edges,
2,147,483,648 bytes; erratum RUN-LEDGER-E1), one per process, allocated like 458c's session. Its caps never go below
what a stored Run needs (statement R7)." Recovery shares the profile's numbers with the writer, not a ledger.

**X1 item 5.** Old (lines 82 to 83):
> 5. **Budget (lead decision).** As for the creator path:
>    - the receipt's work is charged to the attempt's ledger;

New: "5. **Budget (lead decision).** Who pays is as for the creator path; the caps are not:
   - the receipt's work is charged to the attempt's ledger. On the durable creator-class entry (item 1), attempts A and B
     are on the stored-Run profile, and attempt A is narrowed to the owner's caps before the creator act (erratum
     RUN-LEDGER-E1, statement R4). Every other receipt's attempt stays at the owner's caps;"

**OWNER line 59.** Old, two sentences:
> The limit profile is fixed for this act at65536 retained objects,131072 work edges and268435456 aggregate accounted bytes,
> with a4MiB per-record ceiling. The host cannot increase or restart these counters through a new wrapper, subtree,
> candidate, retry, phase or read-error branch.

New first sentence: "The limit profile of the creator act is fixed at 65536 retained objects, 131072 work edges and
268435456 aggregate accounted bytes, with a 4 MiB per-record ceiling. Where the durable entry allocated the attempt on the
stored-Run profile, because the route was not yet known, the host narrows that same ledger once to these three numbers,
after the probe has found I positively absent and before the intent is minted. All earlier use counts, and use above any
of the three refuses and latches (erratum RUN-LEDGER-E1, statement R4)." The second sentence stays as it is, and stays
true. How this fits the two sentences:
- *"fixed for this act".* Read literally, it covers the attempt from its allocation. On this entry that is no longer true,
  so the sentence gets new words. What it protects is kept: an act that gets past the narrowing has exactly the room it
  would have had on a plain ledger from the start.
- *What does change.* Before the narrowing, the producers and the probe may do more work than before: past 268,435,456
  bytes, up to the larger cap. A refusal of another kind may then come first, and it takes its own row, where a plain
  ledger would have given the budget row. If none comes, the narrowing refuses. Nothing is created in either case.
- *"cannot increase or restart".* Narrowing raises no cap, gives back no use, opens no second ledger and clears no
  failure. The act still has one attempt, one ledger and one latch, and "The caps match the existing enclosing trust
  budget ceilings" stays true of it.

**OWNER line 63.** Its last sentence allows a new budget to a "separately admitted later invocation", and attempt B is in
the same invocation. The line stays as it is and gets one sentence at its end: "Attempt B of X1 item 7 is not part of this
act: it is allocated only after the act has ended, no handle, lock or receipt of the act reaches it, it pays for none of
the act's work, and it starts on the stored-Run profile (erratum RUN-LEDGER-E1)."

**The row, everywhere here.** A refusal by either ledger takes the existing budget row: exit 4, `host-invariant`,
`WORK.BUDGET_EXHAUSTED` (READ, `crates/host/src/installation_termination.rs`:123-127). No row is added.

## 6. Standing of the number
- The byte value is INTERIM. The owner decided in LD-DEC-23 that this ledger's limit is set "by the census rule after the
  freeze". That census is still owed; it replaces this value, within R7.
- How MANY FILES a project may have does not change: the edges still refuse at about 4,900 stored objects. The project's
  own files get what the trees and the frames leave of them. How many BYTES of sources may be stored grows: a TypeScript
  Run on the plain cap had less than 65 MB left (ARITHMETIC). The sources' own limit, 268,435,456 bytes (erratum X5-E2,
  Part B), stays.

## 7. Controls the code must bring
1. *The profile.* It takes exactly its three caps, refuses one more in each, and refuses a record above 4 MiB. The plain
   ledger keeps its caps, `with_limits` raises none, and the test-only smaller ledger refuses a higher cap.
2. *Who has it.* On the production allocations, not their test twins: charges of exactly 65,536 objects, 131,072 edges
   and 2,147,483,648 bytes pass, and one more in each refuses, on the write entry's attempt A, on attempt B and on
   recovery's ledger. 268,435,457 refuses on a read receipt's attempt (recovery's included), on
   `admit_ordinary_writer()`'s, on the write gate, the read session and the sweep's ledger. A twin follows its purpose.
   The allocation for attempt A is one named function without arguments. `Native::first` calls it, and the control calls
   that same function. The review names that call, attempt B's (`sec/custody/read_premise.rs`:376) and recovery's
   (`sec/custody/recovery_admission.rs`:477).
3. *The creator's act.* On the absent route, in each dimension, with one part of the use before the narrowing and one
   after it: a sum equal to the plain cap passes and one more refuses. Red if narrowing forgets earlier use.
4. *Narrowing.* On the ledger and attempt method itself: in each dimension, use equal to the plain cap passes and one
   above refuses; a failed ledger and a latched attempt on an open ledger refuse; each refusal latches both and refuses
   a later charge; a lower cap is kept. Called through `run_initial_creator` itself: one above the plain cap in each
   dimension, a failed ledger, and a latched attempt on an open ledger each end on the budget row, with no ExecutionId
   reserved, no byte of the notice, nothing created and no attempt B.
5. *The attempt's need.* With frames and blobs both present, a commit passes at exactly the need of R5. One byte less than
   the reservation needs refuses with no attempt row and no object on disk. Red if a frame is charged once or a blob
   twice. The need is computed from the stored objects' lengths and the named costs, not read from the ledger under
   test.
6. *Replay against the attempt.* From the product's constants, the need at replay's limit stays within the profile with
   each provider's trees (R6). "The rest" gets a named allowance of at least 73,929,118 + 16,777,216 bytes.
7. *Recovery's need.* On a real stored Run, recovery passes at exactly its need and refuses one byte below. Red if an
   object's length is charged twice. The need is computed as in control 5.
8. *Replay against recovery.* From the same constants, with named allowances for the rest, recovery's need for a Run at
   replay's limit stays within its caps in all three dimensions, and staging's record bound is not above recovery's (R7).
9. *The whole chain, with the final values.* A real Rust Run is stored and read back complete, a second one commits, and
   both ledgers stay within the allowances of controls 6 and 8. It runs in the optimised build profile `harness`: the 10 s
   trust-freshness rule, which does not move, refuses this Run in an unoptimised build.

## 8. Not changed
The plain ledger and the discovery, snapshot and admission profiles; the write gate, the read session, the live trust
observation (X4) and the sweep; every object and edge cap; stored formats, identities, prices, rows and remedies.
