# Adoption receipt: PROGRAM-ROOT-EXTENT-1, the rule for a TypeScript program root outside its unit's directory (2026-11-21T16:05:11.401895+00:00)

**Decision LD-DEC-25, completed (Claude lead, session 6b2c967a): the design record `DESIGN-RECORD-r3.md` is ADOPTED
as the rule and the amended text of the enumeration contract for this layout, under the owner's delegation of
decisions to the lead (OD-DECIDE-1; the direction was decided on 2026-11-21 after a panel of three and a red
team: `../decisions/LD-DEC-25-program-root-extent/DECISION.md`, whose item 2 commissioned this record), after TWO
independent reviews of the exact bytes (the owner's decision of 2026-11-21, item 2: a change to the law takes
two reviewers, Opus and Sonnet, neither seeing the other). Codex is not used (owner, 2026-11-18):
SAME-VENDOR-REVIEWED.** Rulings PRE-1 to PRE-10 in `LEAD-RULINGS.md`.

What is adopted:
- **The rule.** A path named in an AVAILABLE TypeScript or JavaScript binding's program roots is a member of that
  binding's symbol extent when it has a code suffix, is a snapshot member, has a membership row not excluded by
  the contract's section 5, and lies under no excluded prefix. The cell's root, the scope's included prefixes
  and its workspace roots do not bind it. A root that is not a snapshot member, has no row, has an excluded row
  or lies under an excluded prefix REFUSES with the existing key and is never dropped. Every other extent path
  (file, package, the fallback symbol extent of an unavailable binding, syntax-only, Rust) stays bound to the
  cell as today.
- **Three edits of the enumeration contract** (the record's section 2: E-1 replaces the sentence at :172, E-2 the
  symbol row at :132, E-3 adds a sentence at :49: the clones census stays under the cell and the omission is
  stated), with the class closed by ten search patterns and a table of every hit.
- **The disclosure sentence** (section 3): a file named as a program root by more than one unit is analysed once
  in each such program's universe, counted once per universe by a rule that aggregates across universes; and
  an outside root is a clone candidate only of a cell whose workspace contains it, of none when no such cell
  exists.
- **How the code is checked for a late disagreement** (section 6, ruling PRE-8): a test per consumer; a test-only
  Plan-time run of the evaluator's cell join over outside-root layouts; the lead's real attempt over the
  fixture's stored tree before any Run of record. NO production Plan-time join and no new production charge.

**Why:** the named milestone fixture `ts-small-constructs` has a unit (`projenrc`) whose configuration includes
`../.projenrc.ts`; TSR-1 R-4.2 calls that layout lawful; the enumeration contract, its model and the evaluator
faulted it, so the Plan ended on a host-invariant row (observed by the lead, 2026-11-21).

**The basis (the reviewers' own evidence):** neither reviewer could construct a project that the rule admits
against an exclusion or refuses against R-4.2; every excluded class is carried by a section 5 row or a
Plan-wide excluded prefix, and the rule keeps both binding; the product never sets explicit included prefixes
(`analysis.rs`:470-474), and with none they are the unit roots, so a prefix test would make the answer depend on
which other units exist (the red team's first finding against the withdrawn rule). The rule is the host's
own candidate predicate for roots: the provider gains no read.

**Unchanged, as established by both reviewers' own scripts over the generated fixture:** every Plan that commits
today keeps its bytes, charges and steps (the old test implies the new one; the new branch runs only on a
miss): of 954 TypeScript symbol cases, 378 name program roots and ALL 378 expect the refusal today; 198 change
their paths under the rule; NONE commits today. The Rust and syntax-only arms are untouched. The Plan record's
version does not move.

**DISCLOSED:**
- Identity: only Plans with an outside root (which cannot exist today) get new bytes and so a new PlanId; an
  older reader refuses such a Plan on re-join (nothing is released).
- THE RESIDUAL of dropping the production Plan-time join: a host and evaluator disagreement on a layout that no
  test covers surfaces after the launch, on a host-invariant row that commits no Run (the join after the
  launch remains the commit gate; a refused join carries no origin). This is the same end every other extent
  rule has today. Both reviewers judged it acceptable and neither requires a production check. It narrows how
  the decision's answer to the red team's S2 is carried out (PRE-8); the owner can reverse it.
- A user's own scope: if a user scope of included prefixes is ever offered, it must arrive as an EXCLUDED prefix
  to bind program roots (the record's section 1).

| Artifact | sha256 |
|---|---|
| **Adopted subject: `DESIGN-RECORD-r3.md`** (the reviewed bytes, never edited) | `dcc1805e834582d9f0405ca2ef9e2e7127c5286b94d68da019351084357b5693` |
| **Opus review of r3 (`VERDICT: ACCEPT WITH ADVISORIES`, no blocking finding): `REVIEW-r3-opus.md`** | `212d53a56ff1c47fb5a3b03f5959a58fab9e83d558ebbc8e0385cdaa67bbecb8` |
| **Sonnet review of r3 (`VERDICT: ACCEPT WITH ADVISORIES`, no blocking finding): `REVIEW-r3-sonnet.md`** | `a433d336374a0d26f3b707d0951701557f2a6bb9fc90bb004aac8ac8e7bb2fa6` |
| The amended contract as read: `enumeration-contract.v1.md` (design repository, not edited) | `b7858bc8a70a41280bb6d7d1b461cc267ae22598b0dc851d4f1061bcbfa1bc59` |
| Its reference model as read: `enumeration_model.v1.py` (design repository, not edited) | `69b0eee39a45a941d7ab1ef22c0c8be161edd436b1441b27017f98fd1bcffe85` |
| Review history, not bound: r1 `cbaff131be71…` (both required findings: Opus `d45b45bc…`, Sonnet `ff17381a…`); r2 `435f4acf854b…` (Sonnet accept with advisories `b3878081…`; Opus required findings `984b2110…`) | |
| The lead's rulings: `LEAD-RULINGS.md` (as of adoption) | `ba5abe5a3a2f6105bc84ecf5f1111a26d98f191f9a181b0633a688b4736a8110` |

- **The reviewers:** two Claude sessions separate from every author, the same two through all three rounds:
  Opus 5.5 (R2-DEEP, medium; lens: the rule's soundness and security, the consumers, the late disagreement) and
  Sonnet 5.5 (R1-BALANCED, high; lens: the texts and search tables, the fixture count, identities). The RULE did
  not change from r1 to r3; the rounds corrected the contract sentence (r2) and replaced one mechanism (r3).
- **The authors:** r1: Opus 5.5 (R2-DEEP, medium); r2 and r3: two fresh Sonnet 5.5 sessions.
- **Repairs carried (not blocking), all for the code unit:** the test-only differential must build a refused
  Plan by hand or check the admitting cases and the refusal at the Plan (the host builds no enumeration plan
  when it refuses); its layouts stay under the borrowed step budget or pass a larger one; whether a join with
  no inventories returns a fault or an error; an unavailable binding's outside path (which must still refuse)
  joins the layout list; the real attempt is a gate for each new layout class; which retained records outlive
  a late refusal (the record's section 11 item 12).
- **The code unit:** the record's section 10: TWO parts on one branch (the evaluator with the regenerated
  fixture, about 300 lines; the host and the priced module with the test-only differential, about 450 lines),
  one lane, one review; the record's section 11 lists what must be established first (the current selected
  model successor; the fixture generator).
- **Binding:** NOT bound in the design repository: the lead does not write it. The contract and its model are
  hash-pinned there and in the product's design lock; the change is carried by a NEW SUCCESSOR record in the
  design repository (its text, a model copy with about 25 changed lines, an evidence set, reviews and assent)
  and one entry in the product's design lock: made only with the owner's leave (the same kind of leave as the
  lane record r6 and the erratum TSR-1 E4). Until then the code lives on a branch and cannot be integrated.
- **Owner notification:** in the lead's report of 2026-11-21, as the completion of an owner-delegated decision
  that changes a design contract. The owner can reverse it.
