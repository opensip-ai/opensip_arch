# E1b part 1: adopted at r4 (lead, 2026-12-13 UTC)

`ERRATUM-E1b-part-1.md` beside this file, sha256 `24520e11fe917afd211372341004e45f58b1665c0f63f4a8fffeea369e5ece99` (21,192 bytes), is
adopted as an erratum to DISCOVERY-FLAGS-E1a r4 and to M3-B r10 (item 14, the U-2 row, for discovery). Neither document is edited.

How it was accepted (`LC` = `/Users/sb/code/.opensip-implementation-cache/lead-2026-10-25`; files under `LC/rust-stage/e1b/`):
- Decision LD-DEC-61 (panel of three, red team; `LC/decisions/LD-DEC-61-lead-only/`), with two amendments after the reviews.
- Two review rounds, each by Claude Opus 5.5 and by Gemini Neon, blind to each other: r1 (both: required findings) and r2 (both: the
  same two blocking findings with the same cures). Both cures are in r3.
- r3 (sha256 `254b63c5...`): both reviewers answered CONFIRMED WITH REPAIRS (`review/CONFIRM-opus-r3.md`, `756cdd3d...`;
  `review/neon-seat-3/neon/e1b-r3-confirm-1.answer.txt`, `0817467e...`).
- r4 is r3 with the four wording repairs they asked for (items 3.1 and 7; controls 3 and 8). Neither reviewer read r4's bytes; the lead
  compared r4 with r3 word by word.

What it binds (the text governs; this is a summary): a project whose only marker is one `Cargo.toml` at its root passes the `cargo` gate,
when a Rust provider is there, discovery is automatic and custody excluded nothing. The manifest is read after candidate identification
and before the final construction, from the captured bytes, paid. A `[workspace]`, or a package that names one, is refused as not built
yet. Every refusal of the manifest has one key with the reader's answer as reason; none says whose mistake the file is. TypeScript is unchanged.

Owed: section E of the text. First of all the implementing code (smoke plan part S4); E1b part 2 (several manifests, workspaces) and an
answered end for a Run without a provider before the Rust Run of record; the check for a parent manifest before `Cargo.lock` is trusted.

It accepts requirements only: no implementation, price, census, integration or Run gate.
