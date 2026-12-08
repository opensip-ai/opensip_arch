# NSS-F4-RS: the Rust twin of NSS-F4's protocol row (`rust-semantic`/3)

Adopted 2026-12-08 (receipt `ADOPTION-NSS-F4-RS.md`). Insert-only successor of NSS-F4's three capability passages, plus a complete
successor copy of the component manifest schema with one appended `rust-semantic.protocol` branch.

- `NSS-F4-RS-r3.md`: the successor text (adopted revision r3).
- `overrides-r3.md`: the three passage overrides, old text -> new text (C2PM-1 CONTRACT line 30; native-evidence.md line 2839;
  component-manifest-schemas.v11.json `/manifestSchema/fields/9/semantics`), each NSS-F4's `after` text plus one insertion.
- `product/tools/security/inputs/manifest-schema.json`: the schema successor copy (NSS-F4's copy + one branch, 57 added lines).

Not yet bound: the binding (one `contractSuccessors` entry, its machine-form record and the product's re-pinned generation inputs)
lands with or right after G2-v part P1a, which copies the schema into the product (`NSS-F4-RS-r3.md` section 8, X-RS-P1a).
