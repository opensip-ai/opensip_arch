# TSR-1 erratum E4: `isolatedModules: true` admitted where module detection is forced, r5 (law author, 2026-11-21)

**Status: PROPOSED**, under two reviews; in effect only when a receipt (`ADOPTION-E4.md`) pins this file's sha256. Never
edited after review. **Changes from r4** (the coordinator's reading, verified at the lines cited in §5(c)): §5(c) now states as established that the provider closure's identity enters `PlanId`, and says the host table's carrier is not established; §6.1 names r5; nothing else changes. **Changes from r3** (`REVIEW-E4-r3-opus.md` B1; the rule, §1, §2, §3's measurements and §4's replacements unchanged byte for byte): §5 answers P-0.3's sentence "A row is immutable once bound" (:128-129) and gives the identity disclosure, with what is not established; §4's table gains two rows (:128-129 and the reviewer's :125-126); §6.1 names r4. **Changes from r2** (`REVIEW-E4-r2-sonnet.md`, `REVIEW-E4-r2-opus.md`; §1's rule, §2's proof and every measured number unchanged byte for byte): both reviews' blocking finding, a fourth classifier-equality sentence (P-0.3, :121-123): §4 now amends it and replaces r2's "no other" by a table of every hit of nine grep patterns over the law, with one general clause for the whole class; the remedy line restored to r1's (E3's clause names no option); the :682 replacement keeps "checks completeness" with the script; §3's last row made exact from `diff-run1.txt`; §7 marks the provider's census as not measured. **Earlier, from r1** (`REVIEW-E4-r1-*`): the classifier sentences :550, :682, C12; the attribution class (§5) and C13 rows; §3's last row says "files"; restriction 3 says "effective `module`"; §6 completed; JSON flag at :29170; receipt line (§6.5).

**What it amends:** the adopted TSR-1, `TSR-1-r4.md` (sha256 `be654c41dcc310206fca27aa3feaddd9c1d5d9c1f3eeb7f8652dd0026c4e99f3`;
receipt `ADOPTION-TSR-1.md`), as amended by E3 (`ERRATUM-E3-r3.md`). **Why:** `ts-small-constructs` is refused
`option-unsupported:test/tsconfig.json:isolatedModules` (scoping `../j2b-ts/c5b/c5b8/PLAN-PROFILE-OPTION.md`; rulings
PO-1 to PO-4). **Evidence:** `e4-evidence/` (scripts, raw outputs, `ts-hits.txt`, `SHA256SUMS`). `TS` = 6.0.3's `_tsc.js`.

## 1. The rule
R-3.1's test for an admitted P write (`TSR-1-r4.md`:503-505): "Its effect equals the unwritten effect, which is the
effect the analysis applies." **E4:** a written `isolatedModules` is admitted when it is `false`, and when it is `true`
and the effective `module` of the unit being resolved is `node16`, `node18`, `node20` or `nodenext`. Every other
written value refuses as today. This is the candidate condition (PO-2), proved below, not corrected. The deciding fact
in the compiler is the module-detection kind `force`; under TSR-1 that is the same condition, because the
`moduleDetection` row (:614) admits only its computed default, and that default is `force` exactly for those four
effective modules (`TS`:18062-18070).

## 2. The proof from the compiler
**Membership.** `collectExternalModuleReferences` (`TS`:124075-124092) adds the synthetic `tslib` import (under
`importHelpers`) and the automatic JSX runtime import when
`isJavaScriptFile || !file.isDeclarationFile && (getIsolatedModules(options) || isExternalModule(file))` (:124084).
The option can change that guard only for a file that is not JavaScript, not a declaration and not a module. Under
`force`, `getSetExternalModuleIndicator` sets `externalModuleIndicator` to `isFileProbablyExternalModule(file) ||
!file.isDeclarationFile || void 0` (:17975-17978): every non-declaration file is a module, so the guard already holds.
- **JSON source files** are parsed without the indicator (:28870-28881, :29017-29034) and are never modules, but they
  carry `JavaScriptFile | JsonFile` (set at :29170, the JSON case of `initializeState` :29145), so `isSourceFileJS`
  (:14883-14887) holds and the guard is true either way. Measured: same imports either way.
- **`.js` under `allowJs`:** the first disjunct. **Declaration files:** excluded either way. **`.mts`/`.cts`:** modules
  under `force` (and under `auto` by format, :17970-17971). None is affected.
- **What the guard adds:** the JSX import (base at :18305-18317, including file pragmas) and `tslib` (`importHelpers`)
  go to the same files with and without the option under `force`. R-3.6's `importHelpers` consequence is unchanged.

**Every use** (`ts-hits.txt`). `grep -n getIsolatedModules`: 18 lines; :18249 is the definition (computed :18072-18077,
`isolatedModules || verbatimModuleSyntax`). Membership: :124084 only. Resolution: none. Neither: binding label :13778
(strict mode of a script; under `force` a module anyway); checker diagnostics :19610, :48469, :71975, :85621, :85642,
:85877, :86084, :86446; alias marking for emit elision :71748, :71924; emit :95841, :113394, :113690; builder :126369,
:126830. Direct reads: :18075 (computed value); diagnostics :48194, :80981, :86074, :124757, :124882-124883.
`preserveConstEnums` is computed from it (:18157-18161), used by checker or emit. The provider reads no diagnostics,
emit or alias marks outside tests; TSR-1 already strips larger checker effects (`strictNullChecks`, `noImplicitAny`).

## 3. The measurements
`measure.cjs`: two programs per cell (option unwritten; `true`), comparing ordered `getSourceFiles()` and the resolved-
module set. Grid: `module` node16, node18, node20, nodenext; esnext, commonjs, unwritten (`target es2022`); roots
`script.ts`, `module.ts`, `script.tsx`, `pragma.ts` (`@jsxImportSource preact`), `plain.js` (`allowJs`), `data.json`
(`resolveJsonModule`), `decl.d.ts`, `esm.mts`, `cjs.cts`, all nine together; `jsx` unwritten, `react-jsx`,
`react-jsxdev`, `preserve`; `importHelpers` off/on; `moduleDetection` unwritten, at its row's value, and `force` under
auto modules; `noLib`, `types []`. **Result** (`out-run1.jsonl`, `diff-run1.txt`): 1252 cells, 132 differ; of the 808
`force` cells, 0 differ. Every differing cell is auto with a TypeScript script root:

| Roots that differ (auto only) | Files added under `isolatedModules: true` |
|---|---|
| `script.ts`, `script.tsx` with `react-jsx` / `react-jsxdev` | `react/jsx-runtime.d.ts` / `react/jsx-dev-runtime.d.ts` |
| `script.ts`, `script.tsx`, `pragma.ts` with `importHelpers` | `tslib/tslib.d.ts` |
| `pragma.ts`, every `jsx` value | `preact/jsx-runtime.d.ts` (under `react-jsxdev`, an unresolved `preact/jsx-dev-runtime` edge) |
| all roots together (`importHelpers` on) | files: `preact/jsx-runtime.d.ts` only, none under `react-jsxdev`; edges: also `tslib` for both scripts and `pragma.ts`, the scripts' JSX-runtime edges (`react-jsx`, `react-jsxdev`) and `pragma.ts`'s (`preact/jsx-runtime`; under `react-jsxdev` an unresolved `preact/jsx-dev-runtime`) |

The other roots never differ. Run twice into fresh `work/run1`, `work/run2`: outputs byte-identical (`cmp`).

## 4. The amended text
- **R-3.1 (:501-505):** unchanged (the rule is a row value). **R-3.5, :599.** "`| \`isolatedModules\` | P | pinned;
  admitted written values: \`false\` |`" is replaced by
  > `| \`isolatedModules\` | P | pinned; admitted written values: \`false\`; \`true\` only when effective \`module\` is \`node16\`, \`node18\`, \`node20\` or \`nodenext\` |`
- **The classifier equality (B1, class closed).** I ran `grep -n -i` over the law for `generat`, `classif`, `equals`,
  `evidence script`, `work/evidence`, `source-pinned`, `option-table` (no hit), `128`, `checked against`. Every hit is
  below; four sentences say where the R-3.5 table comes from and are amended by exact replacement (a line break in the
  law reads as a space). **General clause:** wherever TSR-1 says the option table, or every table, is generated by or
  equals the output of the evidence scripts, that holds for every row except the `isolatedModules` row of R-3.5, whose
  rule is this erratum's text; the replacements are its instances.

| Line (first words) | Disposition |
|---|---|
| :121 "Every table in TSR-1 is source-pinned host data" | Not amended: true of the E4 row (product source keyed by the profile row; §6.1). |
| :122-123 P-0.3 "Each table is generated from the pinned archive" | **Amended:** "...by the evidence scripts in `work/evidence/`, and checked against them by C2b-1b's controls." becomes "...by the evidence scripts in `work/evidence/`, and checked against them by C2b-1b's controls, except the R-3.5 `isolatedModules` row, which is erratum E4's text and is neither generated nor checked by them." |
| :550 "<!-- generated by work/evidence/classify_options.py" | **Amended:** "`; 128 names -->`" becomes "`; 128 names; the isolatedModules row is erratum E4's -->`". |
| :682 "The classifier is generated by" | **Amended:** "The classifier is generated by `work/evidence/classify_options.py`, which checks completeness" becomes "The classifier is generated by `work/evidence/classify_options.py`, except the `isolatedModules` row, whose rule is erratum E4's text; the script checks completeness". |
| :1164-1165 C12 "the product table equals" | **Amended:** "the product table equals `classify_options.py`'s." becomes "the product table equals `classify_options.py`'s, except the `isolatedModules` row, which equals erratum E4's row; the classifier's row for it is the replaced text." and "RF-1's membership probe, and `measured-references-r2-6.0.3.json`." becomes "RF-1's membership probe, `measured-references-r2-6.0.3.json`, and E4's `e4-evidence/`." |
| :125-126 P-0.3 "the data is taken from the pinned compiler release" (outside the nine patterns; r3 review repair 1) | Not amended: true of the E4 row, proved from 6.0.3's source (§2) and keyed by that version. |
| :128-129 P-0.3 "A row is immutable once bound." (outside the nine patterns; r3 review B1) | Not amended: answered in §5 (E4 with `ADOPTION-E4.md` is the successor, and the identity disclosure is there). |
| :1115 "generated T-LIB, T-DEF and option tables" | Not amended: a finding's repair cell naming the table kinds, not a row-by-row claim; the general clause reaches it. |
| :495 "Every `compilerOptions` member name ... (128 names"; :503 "Its effect equals the unwritten effect"; :493 (heading "the closed option classification") | Not about the table's origin: the count of names (E4 adds none), R-3.1's test for a P write (unchanged, §1), a heading. |
| :27, :74, :1114, :1218 ("Evidence", the differential reference, its seed, C27) | Not the option table: a definition and the differential corpus, whose C27 sends P admission to C13. |
| :346, :355, :1155, :1156 (`lib` tables, C10, C11); :385, :401 (`lib` names); :66, :1030, :1090-1093, :1095, :1101 (RF-9, schemas, generated carriers) | Not the option table: the `lib` tables and `lib_tables.py`; schema sources and contract generators. |
| :587, :588, :686 (`generateCpuProfile`, `generateTrace`); :693 ("generated specifier spellings"); :201, :275, :1161 ("equals" of a string, `moduleResolutionMode`, the `lib` list) | Not about a table's origin: option names, a compiler behaviour, values. |
- **TSR1-C13.** At :1168, "`` `isolatedModules: true`; ``" becomes "`` `isolatedModules: true` under `module esnext`;
  `isolatedModules: true` with `module` unwritten; ``". At :1173, "`` `isolatedModules: false`; ``" becomes
  "`` `isolatedModules: false`; `isolatedModules: true` under `module node16`; `isolatedModules: true` under `module
  nodenext`; ``". Added, **the inherited case:** `tsconfig.base.json` writes `module node16` and `isolatedModules:
  true`; unit A extends it and writes nothing else; unit B extends it and writes `module esnext`. A admits; B refuses
  `option-unsupported` at `tsconfig.base.json`, member `isolatedModules`. Each node's own write, overridden or not
  ("wherever written", :502), is judged against the effective options of the unit being resolved, as for
  `moduleDetection` (`pin_admits` reads the entry's `cx.module()`: `typescript_profile_options.rs`:1083-1095, :1782-1792).
  Added, **the attribution class (§5)**, each with `module node16` and `isolatedModules: true` in one node: with
  `moduleDetection: "auto"`, `option-unsupported` at member `moduleDetection`; with `typeRoots ["./types"]`, at member
  `typeRoots`; with a `package.json` of `[]`, `package-json-malformed` at that `package.json` (phase 5).
- **Restriction 3, :1275.** "(`isolatedModules: true`, `verbatimModuleSyntax: true`," becomes "(`isolatedModules: true`
  under an effective `module` other than `node16`, `node18`, `node20` or `nodenext`, `verbatimModuleSyntax: true`,".
- **Remedy (:1015):** no change (E3's clause names no option). **Not widened:** `verbatimModuleSyntax` (:678), other P rows.

## 5. What is unchanged (checked), and the one class that moves
- **Schema, `TypeScriptHonoredOptionsV1`, identities:** an admitted P write is "neither honored nor stripped" (:503);
  P-0.4 (:131-139) lists every value TSR-1 fixes and it is in none; R-3.3 (:532-545) lists only S names.
- **"A row is immutable once bound. A correction is a new successor, and it is a disclosed identity change, as a synthesizer change is (NE:1428)." (P-0.3, :128-129).** E4 with its receipt `ADOPTION-E4.md` is that successor, for the one row `isolatedModules` of R-3.5 (as E3 is for its rows): the bound row is not edited, E4's text replaces it and is bound beside `TSR-1-r4.md` (§6.1). NE:1420-1428 ends "A synthesizer change is a universe change." The disclosure, each part read at the cited lines:
  **(a)** P-0.4 lists the values TSR-1 fixes. E4 changes only which written `isolatedModules` value is admitted, so no value on that list changes for a context admitted before E4 (those wrote `false` or nothing), and no existing identity moves.
  **(b)** A context first admitted by E4 has the P-0.4 values of the same configuration without the write: an admitted P write is "neither honored nor stripped" and "Its effect equals the unwritten effect" (:503-505), measured in §3 (0 of 808 `force` cells differ). So two configurations differing only in this admitted write share one `nativeContextId`, as two differing only in `isolatedModules: false` already do.
  **(c)** The code unit changes the provider's embedded table and the host's (§6.2). **Established:** the provider closure's identity enters `PlanId`. The Plan record requires `semanticClosures` (`schemas/sources/identity-v3.schema.json`:463, the field at :491-500, whose description ends "Extra admissible retained closures may be selected; their selection changes PlanId."); `identity-and-evidence.md`:1360 says "`plan.semanticClosures` records the Plan's explicit selection" and that the producing closure must be selected; `crates/host/src/plan_ts2.rs`:3782-3783 puts "the selected provider closure (step 8, copied)" in that field (`semantic_closures`, :3793-3797). The code unit changes the provider's embedded table, so the provider closure's identity changes, so every Plan made after the code unit lands has a different `PlanId` from a Plan of the same project made before it, as after any provider source change. This is the disclosed identity change of P-0.3 (:128-129) for the carriers, separate from (a) and (b), which concern the values P-0.4 lists. **Not established:** whether the host's own table (`crates/host-metered/src/typescript_profile_tables.rs`) is carried by any identity a Run records; that part stays open.
- **Refusals before the write** (phases 1, 2, 3a, and `allowArbitraryExtensions` in 3b), the phase order (§7), R-1.2's
  `option-malformed` for `null` or a non-boolean (:161-166), the public alias and exit: unchanged.
- **The attribution class (B2).** `isolatedModules` is the second of the 14 P options in table order (:944); today a
  `true` write ends every request carrying it. Under E4, with the unit's effective `module` one of the four, the
  request ends on its first later refusal, with a different member, node and possibly key: the 12 later P options in
  table order, `jsxImportSource`, `libReplacement`, `maxNodeModuleJsDepth`, `moduleDetection`, `moduleSuffixes`,
  `noLib`, `noResolve`, `preserveSymlinks`, `resolvePackageJsonExports`, `resolvePackageJsonImports`, `typeRoots`,
  `verbatimModuleSyntax` (`option-unsupported`); 3c's `path-outside-project` and `bound` (:945-947); 3d's `bound`
  (:948-949); phase 4's `root-unsupported`, `references` and `bound` (:950-952); phase 5's `package-json-malformed` and
  `bound` (:953-954). No request that refused before is admitted, except one whose only refusing writes were
  `isolatedModules: true` under one of the four effective modules.
- **Prices:** §9 (:978-982) unchanged. The pin check's charge is the metered operations inside `pin_admits`, so a
  function of the rule; the new `true` arm costs one `dispatch` over `NODE_MODULES`, no more than `ComputedDetection`.

## 6. The code unit's obligations
1. `tools/host/typescript_profile_tables.py` (law by `--tsr1 <dir>`, inputs by sha256) holds both B1 facts: the old row
   stays required in `TSR-1-r4.md` and in `work/evidence/option-table.json` (the classifier's output, unchanged); the
   product row is E4's, by exact match, for `isolatedModules` only. E4 is a pinned input like `ERRATUM_E3`; its row is a
   new `PIN_RULES` key (:30-42) for a new `PinRule`; P count stays 14. Bound first: the reviewed `ERRATUM-E4-r5.md` and
   `ADOPTION-E4.md` pinning its sha256, beside `TSR-1-r4.md` in the architecture repository and in `LC/tsr1/`.
2. `providers/typescript/scripts/gen-tsr1-tables.mjs` (default `--tsr1` is `LC/tsr1/`) the same way: `PIN_RULES` (:86-94), `RUST_PIN` (:147-148), the emitted `PinRule` type (:232).
   Regenerate `crates/host-metered/src/typescript_profile_tables.rs` and `providers/typescript/src/embedded/tsr1-tables.ts`.
3. The `PinRule` variant (`crates/host-metered/src/typescript_profile_types.rs`:85); its value shape (Bool) at
   `typescript_profile_options.rs`:482; the `pin_admits` arm (:1051); the provider's `PinRule`, `PIN_SHAPES`,
   `pinAdmits` (`providers/typescript/src/context/tsr1/options.ts`:116-118, :282-292, with its `NODE_MODULES`).
   Regenerate `providers/typescript/src/embedded/source-census.ts`; run `tools/security/check_source_map.py` (rule B6).
4. Tests: the host support case `refused-p` (`typescript_profile_support.rs`:299) and vector `p-refused`
   (`typescript_profile_tests.rs`:594) write no `module` and still refuse; `p-refused` pays the added `dispatch`, so any
   charge recorded for it moves. `context-decide.test.ts`:360 ("phase 3") becomes ADMITTED (base `module node16`,
   `test/fixtures/context-support.ts`:182) and needs another refusing P write (e.g. `verbatimModuleSyntax: true`).
   `context-tsr1.test.ts`:148, :156; C13's new, inherited and attribution cases on both sides; the stored fixture tree.
5. For `ADOPTION-E4.md`: restriction 3's disclosure in `ADOPTION-TSR-1.md`:51-52 ("These include `isolatedModules:
   true`, ...") is narrowed to `isolatedModules: true` under an effective `module` other than the four (owner notice).

## 7. The fixture `ts-small-constructs` (scoping §3), and what is not established
Root (`module node16`) and `projenrc` write no `isolatedModules`: admitted, unchanged. `test` (writes `isolatedModules:
true`, inherits `module node16`, no `moduleDetection`): **admitted** by E4; no phase-3b refusal remains (both reviewers
read the three files). **Not established:** later phases for this tree; per-reference options (refused with roots);
checker symbol and type output under the option; whether the provider's census reads diagnostics or alias marks (§2's statement is from reading the code, **not measured**).
