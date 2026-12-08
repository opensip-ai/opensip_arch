# NSS-F4-RS r3: passage overrides (DRAFT r3), old text -> new text

For `NSS-F4-RS-r3.md` §4 (r2: the OLD texts are unchanged from r1; the C2PM and DR103 NEW texts change only inside their one insertion; NE is unchanged from r1. r3: OLD texts and NE unchanged from r2; the C2PM and DR103 NEW texts change again only inside their one insertion, for repairs D1RR-1 and D1RR-2). Design `A` = `225e9bc6`. Every passage below is already overridden by NSS-F4 (bound record
`docs/implementation/m3/native-successors-fa/nss-f4/successor.json`, 14,858 B, SHA-256
`37dfcca7f3be72ea43deb3a33b8301ac53b79d49d6c6fe9d0c25d403242a4bb2`), and no later record at A overrides the same
selectors. So "old text" is NSS-F4's `after` string exactly, and each entry is a **passage supersession** of NSS-F4's
override, in RUST-CONTEXT-INPUTS-1's form (`rust-context-inputs-1/successor.json` `passageSupersessions`: `parent`,
`selector`, `before`, `after`, `supersedes: {record, parent, selector}`). Each new text is the old text with ONE
contiguous insertion (NSS-F4's `insert_only` test, `nss-f4/evidence/build_overrides.py:121-123`); nothing of the old
text, and so nothing of the TypeScript row, is removed or changed.

Parents at A (frozen; their bytes match NSS-F4's records):
- C2PM = `docs/implementation/m3/snapshot-plan-c/c2pm-1-r2/CONTRACT.md` (13,644 B, `58d285ca…bc63`).
- NE = `docs/v2/contracts/product-v1/native-evidence.md` (329,013 B, `83b99783…2ca0`).
- DR103 = `docs/coop/artifacts/component-manifest-schemas.v11.json` (139,492 B, `1c0b8868…a005`).

Checked and NOT overridden: `docs/v2/contracts/product-v1/identity-and-evidence.md` (NSS-F4's IE:272 override is about
the TypeScript universe's artifact members; IE names no registered capability at A); NE:2984 and NE:3175 (NSS-F4's
TypeScript descriptor and universe passages; not about the capability vocabulary).

## 1. C2PM line 30 (analyzer support)

Selector `{"line": 30}`; supersedes NSS-F4's override at the same selector. Insertion point: after the old text's
"Every other analyzer, Rust included, still has no selected subprotocol here", before its ". The TypeScript toolchain".

OLD:
```text
Analyzer majors are supported only under the already selected named analyzer role subprotocol and its existing provider/native compatibility rules. This successor adds no analyzer protocol, window or numeric support union: in particular it does not treat provider/control/state numbers, TypeScript and Rust wire versions, or equal numbers from different roles as interchangeable. An analyzer lacking an applicable selected subprotocol cannot obtain new native admission from this field. Contract successor NSS-F4 makes that selection for TypeScript. An analyzer whose authenticated body declares the `typescript-semantic.protocol` capability (roleSubprotocol `typescript-semantic`, subprotocolVersion 2) selects the named analyzer subprotocol `typescript-semantic`, whose only supported closure major is 2, and the projection's analyzer subprotocol is constructed from that admitted declaration and nothing else. Every other analyzer, Rust included, still has no selected subprotocol here. The TypeScript toolchain and stdlib closures declare closure major 1 under the role table above; their `compatibility.providerProtocol` has no consumer, and NSS-F4 fixes it at 1 so that equal bytes give one identity.
```

NEW:
```text
Analyzer majors are supported only under the already selected named analyzer role subprotocol and its existing provider/native compatibility rules. This successor adds no analyzer protocol, window or numeric support union: in particular it does not treat provider/control/state numbers, TypeScript and Rust wire versions, or equal numbers from different roles as interchangeable. An analyzer lacking an applicable selected subprotocol cannot obtain new native admission from this field. Contract successor NSS-F4 makes that selection for TypeScript. An analyzer whose authenticated body declares the `typescript-semantic.protocol` capability (roleSubprotocol `typescript-semantic`, subprotocolVersion 2) selects the named analyzer subprotocol `typescript-semantic`, whose only supported closure major is 2, and the projection's analyzer subprotocol is constructed from that admitted declaration and nothing else. Every other analyzer, Rust included, still has no selected subprotocol here under contract successor NSS-F4 alone; contract successor NSS-F4-RS makes that selection for Rust. An analyzer whose authenticated body declares the `rust-semantic.protocol` capability (roleSubprotocol `rust-semantic`, subprotocolVersion 3), and not the `typescript-semantic.protocol` capability as well, selects the named analyzer subprotocol `rust-semantic`, whose only supported closure major is 3, and the projection's analyzer subprotocol is constructed from that admitted declaration and nothing else. An analyzer whose authenticated body declares both the `typescript-semantic.protocol` and the `rust-semantic.protocol` capability has no selected subprotocol here, although each sentence above names one of its rows; neither selects for it, and it cannot obtain new native admission from this field. A Rust native session's selection among admitted releases is the one stated for field 9 of the manifest schema by contract successor NSS-F4-RS. The Rust toolchain and rust-dev-llvm closures that a Rust provider closure pins declare closure major 1 under the role table above; their `compatibility.providerProtocol` has no consumer, and NSS-F4-RS fixes it at 1 so that equal bytes give one identity. Every analyzer other than TypeScript's and Rust's still has no selected subprotocol here. The TypeScript toolchain and stdlib closures declare closure major 1 under the role table above; their `compatibility.providerProtocol` has no consumer, and NSS-F4 fixes it at 1 so that equal bytes give one identity.
```

## 2. NE line 2839 (§9.1 token order)

Selector `{"line": 2839}`; supersedes NSS-F4's override at the same selector. Insertion point: after the old text's
"contract successor NSS-F4", before its closing ");".

OLD:
```text
identity tokens included. Hello carries exactly the selected signed row's tokens (for `typescript-semantic` the signed row is the release's one `typescript-semantic.protocol` capability declaration in its analyzer manifest, and Hello's array is that declaration's token set in ascending UTF-8 byte order; contract successor NSS-F4);
```

NEW:
```text
identity tokens included. Hello carries exactly the selected signed row's tokens (for `typescript-semantic` the signed row is the release's one `typescript-semantic.protocol` capability declaration in its analyzer manifest, and Hello's array is that declaration's token set in ascending UTF-8 byte order; contract successor NSS-F4; for `rust-semantic` the signed row is the release's one `rust-semantic.protocol` capability declaration in its analyzer manifest, and Hello's `expectedCapabilities` is that declaration's token set in ascending UTF-8 byte order; contract successor NSS-F4-RS);
```

## 3. DR103 `/manifestSchema/fields/9/semantics`

Selector `{"jsonPointer": "/manifestSchema/fields/9/semantics"}`; supersedes NSS-F4's override at the same selector.
Insertion point: the end of the old text (appended).

OLD:
```text
The capability domains this component serves, consumed metadata-only at admission and by DR-118's matrix (D-007: 'the manifest is the boundary source' for matrix rows). Subprotocol names/versions are opaque tokens here; negotiation semantics are DR-102's. No identity is derived from this block by this schema: capabilityManifestId is a NAMED IDENTITY GAP owned elsewhere (ID-DEP-2). An EMPTY array is a VALID declaration meaning this component serves no capability domains - the prototype's no-capabilities case made explicit rather than optional - so PB-2's cargo-clippy worked example (which declares no capabilities) translates decidably as capabilities: [] and ADMITS; only the member's outright ABSENCE is RJ-6/MISSING_REQUIRED_FIELD. M3 native registration (contract successor NSS-F4): for role analyzer the host-registered capabilityIds also include `typescript-semantic.protocol`, whose declarationData is `{capabilityTokens}` (the native-evidence §9.1 token set, unique, in any order), and `typescript-semantic.imports`, `.references`, `.calls`, `.types` and `.reachability`, whose declarationData is `{relation, rung}` with the native capability matrix's pairs; each carries roleSubprotocol `typescript-semantic` and subprotocolVersion 2. capabilityIds stay unique within a manifest, and `typescript-semantic.reachability` requires `typescript-semantic.calls`, exactly as the preview pair does, through the same refusal. The rows stay metadata-only at admission. A TypeScript native session's selection (SD-2) runs only after the existing parse, shape, body-semantic and closure-admission duties have admitted the release, and never replaces their refusals (for example C2PM-1's analyzer-declaration inequality, which both body validators refuse). Among admitted releases it requires exactly one protocol row, no capability row of another roleSubprotocol or version, and `compatibility.providerProtocol` and `closureProtocolMajor` both 2; an admitted release that fails this supplies no native selection, which is a session-selection failure and adds no new manifest refusal.
```

NEW:
```text
The capability domains this component serves, consumed metadata-only at admission and by DR-118's matrix (D-007: 'the manifest is the boundary source' for matrix rows). Subprotocol names/versions are opaque tokens here; negotiation semantics are DR-102's. No identity is derived from this block by this schema: capabilityManifestId is a NAMED IDENTITY GAP owned elsewhere (ID-DEP-2). An EMPTY array is a VALID declaration meaning this component serves no capability domains - the prototype's no-capabilities case made explicit rather than optional - so PB-2's cargo-clippy worked example (which declares no capabilities) translates decidably as capabilities: [] and ADMITS; only the member's outright ABSENCE is RJ-6/MISSING_REQUIRED_FIELD. M3 native registration (contract successor NSS-F4): for role analyzer the host-registered capabilityIds also include `typescript-semantic.protocol`, whose declarationData is `{capabilityTokens}` (the native-evidence §9.1 token set, unique, in any order), and `typescript-semantic.imports`, `.references`, `.calls`, `.types` and `.reachability`, whose declarationData is `{relation, rung}` with the native capability matrix's pairs; each carries roleSubprotocol `typescript-semantic` and subprotocolVersion 2. capabilityIds stay unique within a manifest, and `typescript-semantic.reachability` requires `typescript-semantic.calls`, exactly as the preview pair does, through the same refusal. The rows stay metadata-only at admission. A TypeScript native session's selection (SD-2) runs only after the existing parse, shape, body-semantic and closure-admission duties have admitted the release, and never replaces their refusals (for example C2PM-1's analyzer-declaration inequality, which both body validators refuse). Among admitted releases it requires exactly one protocol row, no capability row of another roleSubprotocol or version, and `compatibility.providerProtocol` and `closureProtocolMajor` both 2; an admitted release that fails this supplies no native selection, which is a session-selection failure and adds no new manifest refusal. M3 native registration for Rust (contract successor NSS-F4-RS): for role analyzer the host-registered capabilityIds also include `rust-semantic.protocol`, whose declarationData is `{capabilityTokens}` (the native-evidence §9.1 `rust-semantic` token set, unique, in any order), with roleSubprotocol `rust-semantic` and subprotocolVersion 3; no `rust-semantic` relation capabilityId is registered. The row stays metadata-only at admission. A Rust native session's selection (SD-2) runs only after the same parse, shape, body-semantic and closure-admission duties have admitted the release, and never replaces their refusals. Among admitted releases it requires exactly one `rust-semantic.protocol` row, no capability row of another roleSubprotocol or version, and `compatibility.providerProtocol` and `closureProtocolMajor` both 3; an admitted release that fails this supplies no native selection, which is a session-selection failure and adds no new manifest refusal. An analyzer whose authenticated body declares both the `typescript-semantic.protocol` and the `rust-semantic.protocol` capabilityId has no selected analyzer subprotocol under C2PM-1 as superseded by NSS-F4-RS (which, not this field, governs its native admission), and its release supplies no native selection; this adds no manifest refusal.
```

## 4. The schema copy

Not a passage: the complete successor copy `manifest-schema.json` (this directory) replaces NSS-F4's copy
`nss-f4/product/tools/security/inputs/manifest-schema.json` (and `nss-f4/completion/manifest-schema.completed.v1.json`,
the same bytes) as the current complete manifest schema. Old -> new: `e698f9d6…6af4` (31,970 B) ->
`2ad2e4ce08d1644b5e590e9576e3e1913f709bef15be078e6360b56685d9ffb0` (33,831 B); `diff` shows one hunk, `1051a1052,1108`,
57 added lines and none removed or changed: the `rust-semantic.protocol` branch appended as the last element of
`$defs/capability/oneOf`.
