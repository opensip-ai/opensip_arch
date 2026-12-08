# NSS-F4-RS: the Rust twin of NSS-F4's protocol row (`rust-semantic`/3), contract successor r3 (DRAFT)

2026-12-08. Author of r3 (repairs only): Claude Opus 5.5 (medium), R2-DEEP, fresh; r2 by the same route. Route preflight:
`ROUTE-OK R2-DEEP claude claude-opus-5-5/medium`. Status: **DRAFT r3**. Files: this text `NSS-F4-RS-r3.md`, its passage
overrides `overrides-r3.md`, and the schema copy `manifest-schema.json`, unchanged from r1 (SHA-256 prefix
`2ad2e4ce08d1644b`, 57 added lines against NSS-F4's copy). The adoption receipt, the `contractSuccessors` entry, the
binding record and any design-repository commit are the lead's. Documents only: no product or design file is changed.
Provenance (lead cache; not part of the text to adopt): r3 by brief `RS/g2v/d1/BRIEF-D1-R3-REPAIRS.md` on the
re-review `RS/g2v/d1/rereview/REVIEW.md` (D1RR-1 to D1RR-3); r2 by brief `RS/g2v/d1/BRIEF-D1-R2.md` under ruling
`RS/g2v/d1/RULING-LD-1208ua-2.md` (items 1, 2a-2d) on the reviews of r1 (`RS/g2v/d1/review-opus/REVIEW.md`,
`RS/g2v/d1/review-sonnet/REVIEW.md`); r1 by brief `RS/g2v/d1/BRIEF-D1-DRAFT.md`; lead decision LD-DEC-54 (item 1 fixes
this text's scope; items 2-4 review, adoption, binding); G2-v `RS/g2v/PLAN-r3.md` (O-2 :274, O-19 :300, P1a :84, P1b
:90, :94), whose values this text keeps except the two departures stated as facts in §8 X-RS-P1b (ruling LD-1208tz-4
items 1-2: they supersede PLAN-r3:90's token clause and PLAN-r3:94's version-2/major-2 expectations); the lead cache's
copies of RS-IDENTITY-CARRIER-1 (the body cites the design repository's copy at A).

**r3 changes** (r2 -> r3; the re-review's three repairs and nothing else):
- D1RR-1 (the Rust selection sentence names the both-rows exception): inside the existing C2PM insertion,
  `overrides-r3.md` line 33 (", and not the `typescript-semantic.protocol` capability as well," and the both-rows
  sentence "..., although each sentence above names one of its rows; neither selects for it, ..."); the TypeScript
  sentence is unchanged word for word.
- D1RR-2 (DR103 field 9 does not decide native admission): the both-rows sentence inside the existing DR103 field-9
  insertion, `overrides-r3.md` line 63, now refers to C2PM-1 as superseded by NSS-F4-RS.
- D1RR-3 (N4RS-2 keeps NSS-F4-r3 N4-6a's order: admission and Plan-token prerequisites first): line 220.
- Header and file names only: title (line 1), lines 3-5 and the provenance line; `overrides-r3.md` named at lines
  109, 144, 183, 190, 239; `overrides-r3.md` lines 1 and 3.

**r2 changes** (r1 -> r2; nothing else changed; line numbers are r2's):
- Ruling item 1 (both protocol rows: no selected subprotocol, no order of precedence): §2 lines 92-97, 103-104, 118-119;
  §4 lines 140, 142; §5 lines 199-201; §6 N4RS-3 and N4RS-4 lines 209-210; the one sentence inside the existing C2PM and
  DR103 field-9 insertions (`overrides-r2.md` lines 33 and 63).
- Ruling item 2a (product readers the copy moves, named for P1a; none changed): §4 lines 149-164; §5 line 187; §8
  X-RS-P1a line 228.
- Ruling item 2b (NSS-F4's other deliverable kinds, entry by entry): §4 lines 166-180; §7 lines 216-218.
- Ruling item 2c (the token and the version-2/major-2 departures as stated facts; r1's §9 deleted): §2 line 102; §8
  X-RS-P1b line 229.
- Ruling item 2d: N4RS-4 restates every clause of NSS-F4's N4-7 (line 210); the C2PM insertion reads as whole
  sentences ("here under contract successor NSS-F4 alone; ...", `overrides-r2.md` line 33); citations: the Pins name
  every abbreviation's path, `design-lock.json` entries at their opening lines, SD-2's path (lines 30-45); §1 lines
  60-63; lead-cache names moved to the provenance line (lines 8-14); N4RS-2's wording (line 208); §5 lines 192-195.

**Pins.** Design `A` = `225e9bc6`; product `K` = `e78b6ac7cd166ae02addafed2f5e8867da3b0851`. NSS-F4's bound record
`docs/implementation/m3/native-successors-fa/nss-f4/successor.json` (14,858 B, `37dfcca7…4bb2`; its entry in K's
`design-lock.json` opens at about :10356) and its schema copy `nss-f4/product/tools/security/inputs/manifest-schema.json`
(31,970 B, `e698f9d6…6af4`, byte-identical to K's `tools/security/inputs/manifest-schema.json`). The Rust token source
is RUST-CONTEXT-INPUTS-1's handshake copy `rust-context-inputs-1/design/native/provider-handshake.schemas.v1.json`
(42,482 B, `a999effa…b376`, byte-identical to K's `schemas/sources/handshake-v1.schema.json`; its record is bound, entry
in K's `design-lock.json` opening at about :10686). Names used below, all at A:
- NSS-F4-r3 = `docs/implementation/m3/native-successors-fa/nss-f4/NSS-F4-r3.md`;
- C2PM = C2PM-1 `docs/implementation/m3/snapshot-plan-c/c2pm-1-r2/CONTRACT.md`;
- NE = `docs/v2/contracts/product-v1/native-evidence.md`;
- DR103 = `docs/coop/artifacts/component-manifest-schemas.v11.json`; CMS = its completed manifest schema, now NSS-F4's
  copy;
- IE = `docs/v2/contracts/product-v1/identity-and-evidence.md`;
- IC = RS-IDENTITY-CARRIER-1 `docs/implementation/m3/native-successors-fa/rs-identity-carrier-1/CONTRACT.md`;
- RCI-1 = RUST-CONTEXT-INPUTS-1 `docs/implementation/m3/native-successors-fa/rust-context-inputs-1/CONTRACT.md`;
- SD-2 = `docs/implementation/m3/supervisor-d/sd-2/CONTRACT.md`.

**What it answers.** NSS-F4 registered the TypeScript protocol row and left Rust open: "Rust stays unselected
(X-NSS4-G2)" (NSS-F4-r3:146); "X-NSS4-G2 | G2 (Rust closures) | The same form applies to `rust-semantic`/3; not decided
here" (:290); "No decision ... on Rust's capability rows or analyzer subprotocol" (§8, :276). IC Q1 requires P_R
"admitted under a `rust-semantic`/3 protocol row" and calls the row "a change of the closed capability list, N3-1's"
(IC:118). G2-v's P1a and P1b implement it. This text is that change, in NSS-F4's form, and nothing more.

## 1. The gap, exactly

- The manifest capability vocabulary is closed. DR103 field 9 makes `capabilityId` "host-registered vocabulary" with
  "schema-checked" `declarationData`; "registering a value is a schema edit" (NSS-F4-r3:152-153). The schema copy in force
  (`e698f9d6…`) has eleven `$defs/capability` `oneOf` branches: five preview `typescript`/1 rows and NSS-F4's six
  `typescript-semantic`/2 rows. No branch admits a `rust-semantic` row, so a Rust analyzer manifest declaring one is
  refused by shape today.
- Three bound passages, as NSS-F4 overrides them, name the TypeScript row only: C2PM `CONTRACT.md:30` as NSS-F4
  overrides it ("Every other analyzer, Rust included, still has no selected subprotocol here."), DR103
  `/manifestSchema/fields/9/semantics` as NSS-F4 overrides it (the native registration lists `typescript-semantic.*`
  only) and NE:2839 as NSS-F4 overrides it (the signed row is named "for `typescript-semantic`" only).
- Already law, so not decided here: the control tuple `analyzer`/`rust-semantic`/3 (SD-2 `CONTRACT.md:12`, "Rust
  protocol3 | analyzer | rust-semantic | 3"); protocol major 3 and `HelloV3`/`HelloAckV3` (NE:2785, :2826-2835); the
  `rust-semantic` token vocabulary `RustCapabilityToken` (16 tokens) and `RustCapabilitiesV3` (`minItems` 4, `maxItems`
  16, the four identity tokens required) in RCI-1's handshake copy; the token every Rust worker needs at Plan time,
  `native-context-bytes-v1` (RCI-1 `CONTRACT.md:110`, with its supersession at NE 2862); C2PM's role table (`toolchain`
  and `rust-dev-llvm` at major 1, `CONTRACT.md:23-26`).

## 2. Lead decision LD-RS-1: the Rust native capability declaration surface

- **Register one native capability branch** in a CMS successor copy: **`rust-semantic.protocol`**, `roleSubprotocol`
  `rust-semantic`, `subprotocolVersion` 3, `declarationData: {capabilityTokens}`: an array of 4 to 16 unique
  `RustCapabilityToken` values (the enum of RCI-1's handshake copy, in its order: `symbol-census-v1`,
  `subject-scope-reference-v1` and `native-context-bytes-v1` included), in any order. **This is NE §9.1's "signed
  capability row" for `rust-semantic`**, and Hello's `expectedCapabilities` is its token set in ascending UTF-8 byte
  order. The bounds are `RustCapabilitiesV3`'s (4, 16), as the TypeScript branch's (4, 13) are its handshake type's.
- **No relation rows.** No `rust-semantic.imports`/`.references`/`.calls`/`.types`/`.reachability` branch is registered:
  G2-v's worker emits no facts (G3's), and a relation row for a relation no worker emits would be an unused vocabulary
  value. A later successor in this form adds one when a Rust worker emits that relation. So the preview pair rule
  ("`reachability` requires `calls`") gains no Rust pair.
- **The rules that already apply.** `capabilityId` is unique within a manifest, so a manifest has at most one Rust
  protocol row. The row stays **metadata-only at admission** (DR103 field 9).
- **The native selection (SD-2's session-selection boundary), the twin of NSS-F4's.** It runs only on a release the
  existing duties have already admitted (parse, shape, body semantics with C2PM's analyzer equality, closure admission in
  C2PM's guard order) and never replaces one of their refusals. Among admitted releases, a Rust native session is
  selectable only if the manifest has exactly one `rust-semantic.protocol` row, no capability row of another
  `roleSubprotocol` or version, and `compatibility.providerProtocol` and `closureProtocolMajor` both 3. An admitted release
  that fails this supplies no native selection (a session-selection failure); this text adds no manifest refusal. A
  manifest with both a TypeScript and a Rust protocol row selects neither (each predicate refuses the other's row).
- **Both protocol rows (r2).** The copy admits a body with both a `typescript-semantic.protocol` and a
  `rust-semantic.protocol` row by shape (distinct ids). Such an analyzer has no selected subprotocol under C2PM and
  cannot obtain new native admission from that field, at any `(closureProtocolMajor, providerProtocol)`; there is no
  order of precedence between the two rows. This is not a shape refusal and adds no refusal code: it is C2PM's existing
  outcome for an analyzer lacking an applicable selected subprotocol. The sentence is in the C2PM and DR103 field-9
  insertions (`overrides-r3.md` §1, §3).
- **The token rules are unchanged and stay at Plan time.** NE §9.1 step 1 refuses, with `capability-missing`, a row
  lacking any of the four identity tokens or any token the Plan needs; for every `rust-semantic` worker that includes
  `native-context-bytes-v1` (RCI-1 `CONTRACT.md:110`). Neither is written into the schema or the selection predicate:
  the product generator supports no `contains` (NSS-F4-r3:161-163 rejected the same for TypeScript), and a missing token
  is a Plan-time `capability-missing`, not a selection failure. §8 X-RS-P1b states the consequence for P1b.
- **C2PM's analyzer subprotocol is now selected for Rust.** An analyzer whose authenticated body declares the Rust
  protocol row, and not the TypeScript protocol row as well, selects the named subprotocol `rust-semantic`, whose only
  supported closure major is 3. The product's `AnalyzerSubprotocol` is constructed for it from that admitted declaration
  and nothing else. Every analyzer other than TypeScript's and Rust's stays unselected.
- **T and L (the Rust toolchain and rust-dev-llvm closures P_R pins, IC Q2, Q5 (f)).** They declare
  `closureProtocolMajor` 1 (C2PM's role table) and `capabilities: []` (CR-1, as NSS-F4 has it for TypeScript's T and
  S). Their `compatibility.providerProtocol` has no consumer; this text fixes it at 1 so that equal bytes give one
  identity. P_R declares `closureProtocolMajor` 3, `compatibility.providerProtocol` 3 and the protocol row with exactly
  the tokens its worker implements.
- **Why a schema copy, and why it is not a release-format change.** As NSS-F4-r3:152-157: the copy only **appends one
  `oneOf` branch**; no field, role, envelope, catalog, signature, manifest version or existing branch changes, and every
  existing manifest keeps its verdict (§5). It uses only keywords the existing branches use.
- **Rejected:**
  - **Requiring `native-context-bytes-v1` or the identity tokens in the schema or the selection predicate**: above.
  - **Relation rows now**: above.
  - **An order of precedence for a body with both protocol rows** (for example TypeScript first): the law states none,
    and an outcome by lookup order would make the selected subprotocol depend on the implementation.
  - **Changing the TypeScript row or its predicate** (for example one shared `native.protocol` id): out of scope
    (insert-only), and it would move every TypeScript manifest's bytes.

## 3. Within the existing law

| Changed | Not changed |
|---|---|
| one new `oneOf` branch in the manifest capability vocabulary | any manifest field, role, envelope, catalog, signature or schema version; any existing branch or verdict |
| C2PM's analyzer subprotocol selected for Rust at major 3 | the TypeScript row, its predicate and its majors; any protocol major, frame, token, limit, or SD-2's tuple |
| the values of T's, L's and P_R's `providerProtocol`/`closureProtocolMajor`, stated | any identity domain, recipe, `plan2` member or `PlanId` of an existing Plan |
| NE §9.1's signed row named for `rust-semantic` | any refusal code, route, DomainDetailCode or D9 row; NE §9.1 step 1's token rule |

## 4. What changes (exact texts in `overrides-r3.md` and the copy)

All three are passage supersessions of NSS-F4's overrides, in RCI-1's `passageSupersessions` form
(`rust-context-inputs-1/successor.json`; `supersedes.record` = NSS-F4's `successor.json` at its bytes), each insert-only
over NSS-F4's `after` text (`nss-f4/overrides.json` at A).

| Parent | Selector | Inserted |
|---|---|---|
| C2PM | line 30 (analyzer support) | the Rust analyzer subprotocol selection at major 3; no selected subprotocol for a body with both protocol rows; T/L majors and `providerProtocol` 1 |
| NE | line 2839 (§9.1 token order) | for `rust-semantic` the signed row is the one `rust-semantic.protocol` declaration; Hello's `expectedCapabilities` is its set in UTF-8 order |
| DR103 | `/manifestSchema/fields/9/semantics` | the Rust registration, the Rust selection requirement and the both-rows sentence |
| CMS | complete successor copy `manifest-schema.json` | one `oneOf` branch appended to `$defs/capability` (57 added lines, no other line changed); serialization `json.dumps(indent=2)` + LF, as the parent |

The copy is unchanged from r1: 33,831 B, SHA-256 `2ad2e4ce08d1644b5e590e9576e3e1913f709bef15be078e6360b56685d9ffb0`.
IE is not overridden: it names no registered capability (NSS-F4's IE:272 override concerns the TypeScript universe
members only). IC:118 is a requirement on N3-1, not a passage to override.

The only product file whose content this text sets is `tools/security/inputs/manifest-schema.json`, which becomes the
copy. **Product readers the copy moves** (at K; each moves in the same commit as the copy, in P1a; this text names them
and changes none):
- the generation pins: `tools/security/inputs/sources.json:13-15` pins the schema's bytes and SHA-256 (31,970,
  `e698f9d6…`), and `tools/generate_security_tables.py:82-90` refuses "input pin mismatch" until it is re-pinned
  (33,831, `2ad2e4ce…`); the shape `crates/security/src/generated/component_manifest_shape.rs` (digest header, :2) is
  regenerated by `tools/generate_security_tables.py`, which runs `tools/security/generators/manifest_shape.py`;
- tests that read the branch list: `crates/components/src/manifest_tests.rs:945` (`assert_eq!(capability.len(), 11)`
  and the loop after it; its comment at :904 asks that a change be judged against EE-4's manifest part and EE-1, EE-3b,
  EE-5a before it lands), `crates/security/src/component_closure_tests.rs:1523-1544` (one branch without `relation`),
  `crates/host/src/component_admission_tests.rs:531-541` (11 branches; the TypeScript protocol id the only one without a
  relation);
- behaviour: `crates/host/src/component_admission.rs:45` (`PROTOCOL_ID` is `typescript-semantic.protocol` only),
  `:200-209` (`class()` sends every other id to `CapClass::Relation`) and `:326` (a relation row requires `relation`):
  a shape-admitted Rust protocol row would be classed as a relation row and fail there, so it must be classed as a
  protocol declaration before any Rust release is admitted.

**NSS-F4's deliverable kinds and the twin** (every entry of `nss-f4/` at A). r2 makes no new kind of file.

| NSS-F4 entry | Twin | Why |
|---|---|---|
| `NSS-F4-r3.md` | this text | the successor text |
| `overrides.json` | `overrides-r3.md` (old -> new text) | the JSON `passageSupersessions` form is built at binding, the lead's |
| `product/tools/security/inputs/manifest-schema.json` | `manifest-schema.json` | the schema copy |
| `completion/manifest-schema.completed.v1.json` | the same `manifest-schema.json` | NSS-F4 bound the same bytes at two paths; which path names the record keeps is the lead's at binding |
| `product/tools/security/inputs/sources.json` | none | a derived pin; P1a re-pins it in the copy's commit (above) |
| `product/crates/security/src/generated/component_manifest_shape.rs` | none | derived; P1a regenerates it with the product's generator. NSS-F4 ran the generator on its copy (NSS-F4-r3 §6); this text has not run it on this copy |
| `materialization-map.json` | none | every product byte but the copy is derived by P1a in the copy's commit; whether the bound record carries a map (the copy alone) is the lead's at binding |
| `evidence/vectors.json` | none | §5's cases are P1a's vectors (N4RS-1); the copy's verdicts here are by reading |
| `evidence/build_nss_f4.py`, `evidence/build_overrides.py` | none | the copy differs from NSS-F4's by one appended branch (checked by `diff`); the insert-only check of `overrides-r3.md` is the author's (not a deliverable) and is redone at binding |
| `evidence/build_binding.py`, `successor.json` | none | the binding record, the lead's |
| `README.md`, `ADOPTION-NSS-F4.md` | none | the record's README and the adoption receipt, the lead's |

## 5. The retained-identity check

| Document whose digest moves | Class | Retained identity? |
|---|---|---|
| schema copy `e698f9d6…` → `2ad2e4ce…` | a live generation input of the product, moved at P1a | **no**: as NSS-F4-r3 §6 found for its copy, the manifest schema digest is in no `closure2` descriptor (whose `manifestDigest` is over the body bytes), catalog, envelope or Plan member |
| `tools/security/inputs/sources.json`, `crates/security/src/generated/component_manifest_shape.rs` | live generation pins, moved at P1a with the copy | **no**, as NSS-F4-r3 §6 found for the same two files |
| NE, DR103, C2PM | parents frozen; overrides live in the successor record | no change |

- **Verdict audit (by reading; not run).** The new branch matches only an object whose `capabilityId` is the const
  `rust-semantic.protocol`, which no existing branch admits, so no object matches two branches and no `oneOf` verdict of
  an existing row changes. No line of the product's shape oracle (`crates/security/tests/fixtures/manifest268-shape.ndjson`
  at K, 11,010 lines) contains `rust-semantic` or `typescript-semantic`, so none of its verdicts can move, and it cannot
  show this text's cases either: N4RS-1's new cases are their only coverage. The 186 semantic and 301 inventory cases
  NSS-F4-r3 §6 names: not applicable, since no semantic rule changes. The copy never refuses what the parent admits.
- **New cases for the implementing unit** (N4RS-1 below): valid: the protocol row alone with the four identity tokens;
  all 16 tokens; tokens in any order. Refused by both: an unknown token (for example `typescript-semantic-facts-v1`), a
  duplicate, three tokens, an extra member, `subprotocolVersion` 2, `roleSubprotocol` `typescript-semantic` under the Rust
  id, an unregistered `rust-semantic.imports`. **Both protocol rows** (r2): a body with a `typescript-semantic.protocol`
  and a `rust-semantic.protocol` row is shape-admitted by the copy (refused by the parent, which has no Rust branch);
  no selected subprotocol under C2PM (N4RS-3).

## 6. Controls the implementing units carry

| ID | Control | Owner |
|---|---|---|
| N4RS-1 | The new cases of §5 and the 11,010-case oracle, run against the regenerated product shape | P1a |
| N4RS-2 | **Positive selection**: after the existing admission and Plan-token prerequisites succeed (NSS-F4-r3 N4-6a's order; a missing token is NE §9.1 step 1's `capability-missing`), an analyzer release with exactly one `rust-semantic.protocol` row, no capability row of another `roleSubprotocol` or version, and `(closureProtocolMajor, providerProtocol)` = `(3,3)` supplies the native selection `analyzer`/`rust-semantic`/3, with no relation row | P1b |
| N4RS-3 | **Unavailable selection among admitted releases**: no protocol row; a TypeScript protocol row, a preview `typescript`/1 row or any row of another `roleSubprotocol` or version beside the Rust protocol row → no native selection, no manifest refusal, no earlier refusal replaced. Two Rust protocol rows refuse earlier, by capability-id uniqueness. **Both protocol rows** (r2): a body with a `typescript-semantic.protocol` and a `rust-semantic.protocol` row, at `(2,2)` and at `(3,3)` → no native selection, no manifest refusal, no earlier refusal replaced, and at C2PM the outcome of an analyzer lacking an applicable selected subprotocol (cannot obtain new native admission from this field); never a shape refusal, a new refusal code or a selection by lookup order | P1a / P1b |
| N4RS-4 | Earlier refusals are kept (NSS-F4-r3 N4-7's twin): unequal `(closureProtocolMajor, providerProtocol)`, for example `(3,2)` and `(2,3)`, refuse with C2PM's analyzer mismatch (`ClosureProtocolMismatch` in both body validators; `native.closure-protocol-analyzer-mismatch` at projection), never as a selection failure; `(2,2)` with the Rust protocol row (alone) and a matching descriptor reaches `native.closure-protocol-unsupported` only after its prerequisites; a missing declaration and a descriptor mismatch keep their earlier places in C2PM's order; `subprotocolVersion` 2 under the Rust id is a shape refusal; a body with both protocol rows takes N4RS-3's outcome at `(2,2)` and `(3,3)`, not the single-row outcome of either. `AnalyzerSubprotocol` for Rust is constructed only from an admitted Rust protocol row | P1a / P1b |
| N4RS-5 | Every TypeScript control of NSS-F4 (N4-4 to N4-8) keeps its outcome | P1a / P1b |
| N4RS-6 | Hello's `expectedCapabilities` is the Rust protocol row's set in UTF-8 order; a reordered manifest array gives the same Hello | the unit that builds the Rust Hello from the selection |

## 7. Not claimed

- No product, design, registry, generated or review file is changed; no release is built, signed or admitted; nothing
  was run but the route preflight and the authors' diff, JSON and insert-only checks on these files. The product's
  generator was not run on the copy.
- No decision on Rust relation rows, the Rust stage-output schema, the Rust Plan's role selection (P2), the Rust launch
  disposition, or any TypeScript value.
- The verdict audit of §5 is by reading; the implementing unit runs N4RS-1.

## 8. Cascade

| ID | For | Item |
|---|---|---|
| X-RS-B | the lead (binding) | Record this text, `overrides-r3.md` as `passageSupersessions` of NSS-F4's record, and the copy (§4's deliverable table: the copy's path names, any map); one `contractSuccessors` entry, with P1a's integration or right after. |
| X-RS-P1a | G2-v P1a | Copy the schema; in the same commit re-pin `sources.json`, regenerate the shape with `tools/generate_security_tables.py`, and update the three tests and the host adapter of §4's product readers (the manifest-test change judged against EE-4's manifest part and EE-1, EE-3b, EE-5a, as its comment asks). `component_admission.rs`'s `class()` must class a Rust protocol row as a protocol declaration: one more charged comparison, so a charge change (amount-moving). A body with both protocol rows gets no native selection or admission from the product, never one by lookup order (§2, N4RS-3). The Rust constants and `AnalyzerSubprotocol`'s second arm; N4RS-1, N4RS-3 (both rows), N4RS-4 (construction). |
| X-RS-P1b | G2-v P1b | The selection of LD-RS-1; N4RS-2 to N4RS-5. Stated facts for P1b: (1) the selection gate has **no token clause**: the required token `native-context-bytes-v1` (RCI-1 `CONTRACT.md:110`) is a Plan-time `capability-missing` rule under NE §9.1 step 1, as NSS-F4 does for TypeScript, and is in neither the schema nor the selection gate; (2) a Rust row of version 2, closure major 2 or provider protocol 2 does not reach the gate's predicate through admission: it fails **earlier** (a version-2 Rust row by schema shape; unequal majors by C2PM's analyzer mismatch; `(2,2)` with the Rust row at `native.closure-protocol-unsupported`, N4RS-4); a predicate-level unavailable result for those cases is tested only at gate level. |
| X-RS-G3 | G3 | Relation rows, if the Rust worker emits relations: a later successor in this form. |
