# Adoption receipt: NSS-F4-RS, the Rust twin of NSS-F4's protocol row (`rust-semantic`/3), 2026-12-08

**Decision LD-DEC-54 (lead 1208tz, panel of three and a red team under OD-DECIDE-1; adopted by lead 1208ua): ADOPTED as an insert-only
law-class successor to NSS-F4's capability passages (DR-103 field 9, C2PM-1's analyzer selection, NE line 2839) and its schema copy.
LD-DEC-54 item 1 fixes the scope: the Rust twin of the TypeScript row only; nothing of the TypeScript row changes.**

## What it rules
- The Rust native capability surface is ONE `rust-semantic`/3 branch in the CMS successor copy: the protocol row
  `rust-semantic.protocol {capabilityTokens}` (4 to 16 tokens from RUST-CONTEXT-INPUTS-1's `RustCapabilityToken` set).
- C2PM-1's analyzer subprotocol `rust-semantic`, closure major 3, is selected by that row; an analyzer whose body declares BOTH
  protocol rows has no selected subprotocol and gets no native selection or new native admission from these fields (no shape refusal,
  no new refusal code, no order of precedence).
- The required token `native-context-bytes-v1` is a Plan-time `capability-missing` rule (NE section 9.1 step 1), as NSS-F4 does for
  TypeScript; it is in neither the schema nor the selection gate.
- No release-format byte changes; only the manifest-schema digest moves, at binding.

## What was reviewed
| Artifact | sha256 |
|---|---|
| **`NSS-F4-RS-r3.md`** (adopted text) | `007f0865dac7c4818e6bfcc3157e12f6160bf9fe093a729c9c17987134e6150e` |
| **`overrides-r3.md`** (three insert-only overrides) | `8ebaeaf345722d7239fc84a67f50aed92bf48086c8cde5765c9b0dd3dbf9aab4` |
| **`product/tools/security/inputs/manifest-schema.json`** (the CMS successor copy) | `2ad2e4ce08d1644b5e590e9576e3e1913f709bef15be078e6360b56685d9ffb0` |
| Round 1, blind, on r1: Opus 5.5 medium (R2-DEEP): REQUIRED FINDINGS, 1 blocking (two subprotocols for a both-rows body), 6 repairs | `cfeb23078b88d9748da8f483a2d60cc2ab6c69d43b4da2bce7442ec6ae25fb1a` |
| Round 1, blind, on r1: Sonnet 5.5 high (R1-BALANCED): ACCEPT WITH ADVISORIES, 0 blocking, 7 repairs | `ac262e03bbedc640c8b5a33ad4d8772c109c0cb69626233d81b64f5e23bc55ef` |
| Lead's ruling on round 1 (LD-1208ua-2) | `e33ea4c1a28c7bdd2cf9173b020c0a8244e91dff9c9bda82d2d55b608a527fdf` |
| Re-review of r2, fresh Opus 5.5 medium: ACCEPT WITH ADVISORIES, blocking FIXED, 3 repairs (made in r3; the lead read the r2->r3 diff and re-ran the insert-only check) | `8c2785df7e0f27c01f1c8dff5b878bf92a8800308b542e256f552c2416c9a7cd` |
| Decision LD-DEC-54 | `c95a21ea606a7ee9a62c6813ba284cb94b9bedd731f902492d4a515c1c04d314` |

The reviews, ruling and decision are kept in the lead's implementation cache (`rust-stage/g2v/d1/`, `decisions/LD-DEC-54-*`). Every
reviewer was fresh, none was an author; the two round-1 reviewers were blind to each other.

## The assignments
- **X-RS-P1a (the binding, LD-DEC-54 item 4):** G2-v part P1a copies the schema into the product, re-pins `sources.json`, regenerates
  the shape, updates the three branch-count tests and the host admission adapter's protocol classing (`NSS-F4-RS-r3.md` sections 4, 8);
  ONE `contractSuccessors` entry binds this successor with or right after P1a's integration; P1a does not integrate before it.
- **X-RS-P1b:** the selection and the stated facts of section 8.
