# Errata of 2026-12-26: the byte limits that let a Rust Run be stored (reviewed twice, adopted by the lead's receipt)

Both errata add to accepted texts; no accepted file is edited. They belong together: their three new values land in one code change.

| File | Subject |
|---|---|
| `ERRATUM-X5-E2.md` | Replay's retained bytes: 256 MiB becomes 1 GiB. The check of a project's own sources keeps 256 MiB, as a limit of its own. Amends X5 item 5e (as X5-E1 reads it), X5-E1 Part A and C8-ASSEMBLY-LEDGER-E1 statements 2, 6, 7 and "Rejected". |
| `ERRATUM-RUN-LEDGER-E1.md` | The ledger that pays for storing a Run, and recovery's ledger: 2 GiB of bytes, objects and edges unchanged. The creator's act stays at the owner's 256 MiB. Amends X3c item 9, X3d item 8, X6 item 5, X1 item 5 and the owner selection's lines 59 and 63. |
| `ADOPTION-LIMITS-2026-12-26.md` | The lead's receipt for both: what was accepted, by whom, and what stays owed. |

Owed: the implementing code, with the controls of both errata.
