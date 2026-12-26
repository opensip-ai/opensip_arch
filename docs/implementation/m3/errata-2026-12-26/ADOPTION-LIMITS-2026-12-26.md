# X5-E2 and RUN-LEDGER-E1: adopted at r3 (lead, 2026-12-26 UTC)

Both files beside this one are adopted as errata to the texts that each names. No named text is edited.

| File | sha256 | bytes |
|---|---|---|
| `ERRATUM-RUN-LEDGER-E1.md` | `97f2cddfdbaf0d65683ab7685bc055f49b4d796c1f51073676d78f78ead7e25c` | 21675 |
| `ERRATUM-X5-E2.md` | `ac370cc9b7dcca6068f426aba25cc0238ab1c803c3e95570900d9f2c4a8aa1e3` | 13680 |

How they were accepted (`LC` = `/Users/sb/code/.opensip-implementation-cache/lead-2026-10-25`; files under
`LC/rust-stage/smoke-unit/s9limit/`):
- Decision LD-DEC-67 (panel and red team; `LC/decisions/LD-DEC-67-*`).
- Two review rounds, by Claude Opus 5.6 (medium) and by Gemini Neon, blind to each other. r1: both REQUIRED FINDINGS.
- r2 (`4404326ff321`, `653a3818d91c`): both ACCEPT WITH ADVISORIES, nothing blocking (`seats-law-r2/opus/answer.md` `b31d8001f801`;
  `seats-law-r2/neon/law-r2-seat.answer.txt` `4a2867d045f6`).
- r3 is r2 with the ten repairs that they asked for (seven and three), and lines wrapped anew. Neither reviewer read r3's bytes; the
  lead compared r3 with r2. No number of a limit changed. Four controls became stricter or clearer (RUN-LEDGER-E1's 2, 4, 5 and 7).

What they bind (the texts govern; this is a summary): replay admits up to 1 GiB; the write entry's attempt and recovery may use up to 2 GiB
of accounted bytes; every other ledger keeps the caps it has, and the creator's act stays at 256 MiB; a project's own distinct sources stay at 256 MiB; and
recovery may never fall below what a stored Run needs. The three new values land in one change.

Owed: the implementing code and its controls; RESERVE-WHOLE-1 (the store step reserves only part of its work before the first write,
against X3d and X3c), before M3's end; the census that replaces the interim byte value (LD-DEC-23); the measurement of a Rust Run's own
memory peak, before the Run of 2027-01-22; a replay reader with bounded memory and an index on the Run id, before any build for a customer.

They accept requirements only: no implementation, price, census, integration or Run gate.
