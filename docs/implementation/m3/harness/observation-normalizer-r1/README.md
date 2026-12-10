# Observation normalizer v1 (ONV1), design record r1

**DRAFT, not accepted.** A design record, not law. It changes no accepted contract, schema, gate or other file. It fixes only what accepted text fixes, each rule with a citation, and marks every other point **OPEN** with one question. It guesses no spelling. A panel and a red team judge it; the lead decides and binds it.

## 0. Why this record exists, and how to read it

The T1 quality lanes (K2a TypeScript/JavaScript, K2b Rust, K2c syntax-only) must write each case's expected answer as atoms `{kind, subject, value}` (AQ:259-262). AQ says the spelling comes from "the admitted fixture's normalizer and schema", which are "part of its pinned harness closure" (AQ:261-262). No accepted text defines that normalizer. The lane-freeze text bars a ruling from supplying an atom spelling (KF:54, rule C10: no atom, exit or bound value in a brief or ruling except one an accepted text gives), so the spelling has to be an accepted text. This record is the draft of that text. The panel's job is mostly to answer the OPEN questions of section 10.

Short names (paths relative to the design repository root). `AQ` = `docs/v2/contracts/product-v1/admission-and-qualification.md`; `NE` = `.../native-evidence.md`; `IE` = `.../identity-and-evidence.md`; `WS` = `.../workflows-and-surfaces.md`; `HD` = `docs/implementation/m3/harness/DESIGN.md`; `KF` = `docs/implementation/m3/harness/k2-freeze-r1/README.md`; `AQP` = `docs/implementation/m3/analysis-quality/PLAN.md`; `SCH` = `docs/coop/design-corrections/foundation/product-quality-report.schema.v3.json`; `VAL` = `.../foundation/product-quality-validator.py`; `CAN` = `.../foundation/canonical.py`; `RPS` = `.../foundation/relation-payload-schemas.v2.json`; `IDS` = `.../foundation/identity-schemas.v3.json`; `NCM` = `docs/coop/design-corrections/native/native-capability-matrix.v2.json`; `NES` = `.../native/native-evidence.schemas.v2.json`; `E1` = `docs/implementation/m3/syntax-e/PROPOSAL.md`; `NORM` = `docs/implementation/m3/syntax-e/syn-ns/closure/opensip-interface/grammar/normalizer.v1.json` (one line; cited by JSON selector). Line numbers were read by this record's author in each file. JSON files are cited by `#/selector` or line.

Marks. **FIXED** = an accepted text states it (cited). **DERIVED** = follows from cited text by one stated step. **OPEN-n** = no accepted text settles it; the question is in section 10. Nothing marked OPEN is a proposal.

Where the record's own examples appear (section 8) they are hand-written for the byte form only and are not an oracle for any case.

## 1. What an "atom" is here, and what the foundation atom files are

1. **FIXED (observation atoms).** An observation atom has closed fields `kind`, `subject`, `value`, all strings; `value` is "the schema-defined normalized scalar or canonical JSON text for structured payloads"; report atoms sort by canonical bytes, are unique and must equal the oracle exactly (AQ:259-263). SCH:103-131: at most 100,000 atoms per cell; `kind` and `subject` are 1 to 4,096 characters (so neither may be empty); `value` has no minimum and at most 1,048,576 characters; the array is `canonical-set` ordered. HD:263 and HD section 1.4 repeat the shape in the case record's `cell` field (expected atoms, expected exit, bounds).
2. **FIXED (what the gate does with atoms).** VAL:24-27 compares `canonical(atom)` bytes: the report's list must already be sorted and duplicate-free, and must equal the sorted oracle list, and `exitStatus` must equal the oracle's. The gate checks nothing else about an atom's content. Any spelling therefore passes the gate; the spelling is a harness-closure matter (AQ:261-262).
3. **The foundation "atoms" are another concept.** `foundation/atom-evaluation-contract.v1.md`, `atom_model.v1.py` and `check-atoms.v1.py` define **evaluator atoms** of a rule's predicate: `{op, relation, minResolution, endpoint, filters, ...}` with ops `exists`, `none`, `count-at-most`, `all-covered` (atom_model.v1.py:160-175; the contract's section 1 to 4, lines 17-120). The contract is incorporated by IE:1495 for rule evaluation. Its `exitStatus` (contract line 66; atom_model.v1.py:1917-1922) is the exit of a recorded test-execution payload, not a qualification cell's exit. `check-atoms.v1.py:2950` states "not compiler qualification". They fix **none** of items 1 to 8 below; this record cites them for nothing but this separation.
4. **Atoms are not in the producer's wire.** No text this author read says the producer emits atoms. The harness "observes exit/EOF and normalized actual results" of the executed closure (AQ:210-212). This record specifies the **normalization from the retained result to atoms**; it binds the harness, not the producer (the producer is already bound by RPS payloads and E1's candidate carrier).

## 2. What the texts fix about the encoding of `value` (the byte form)

1. **FIXED.** A structured value is canonical JSON per IE:122-129 and CAN `canonical`: UTF-8 keys in byte order (CAN sorts by Unicode scalar value, which equals UTF-8 byte order, per CAN's own comment), separators `,` and `:` with no whitespace, no trailing newline, no Unicode normalization, characters unescaped except quote and backslash, `\b \t \n \f \r`, lowercase `\u00xx` for other U+0000 to U+001F controls, slash not escaped (IE:122-126; CAN `canonical`, `json.dumps(..., ensure_ascii=False, sort_keys=True, separators=(',', ':'))`).
2. **FIXED.** Integers only: no floats, no `-0`, range [-2^63, 2^64-1]; duplicate keys, non-scalar Unicode and nesting over 32 are refused; at most 4 MiB (IE:112-121; CAN `typed`, `parse`, `canonical`, `MAX_BYTES`, `MAX_DEPTH`).
3. **FIXED.** Arrays keep their admitted order; C never sorts or deduplicates them (IE:127-129). A payload array therefore keeps the order its schema or contract prescribes (for the near group: members in ascending byte order of ids and `matchedEdges` sorted by left then right, NORM#/near/law).
4. **DERIVED.** C never defaults or infers: an optional payload field that a fact does not carry (for example `resolvedTarget` of `imports` at the rung `syntactic-specifier`) is absent from the canonical text, not `null` (RPS#/$defs/ImportsPayloadV1:717-735 lists it as optional; IE:127 forbids inferring).
5. **DERIVED.** The atom `value` of a structured payload is a JSON **string** containing canonical JSON text. When the whole atom is canonicalized for sorting (VAL:24-27) that text is escaped a second time (section 8 shows the bytes). Whether a given relation's value is a scalar or structured text is OPEN-4d.
6. **FIXED (identity strings).** Atoms are compared exactly; no placeholder or split oracle for identity strings; the lane writes literal strings produced by a hashing-only calculator from authored resolved inputs and pinned closures (KF:88-99, section 5 rules 1-5). Any atom field that carries a digest (a body identity, a body id, a group digest, a content digest) depends on that rule; OPEN-10 asks which of them may enter a value at all.

## 3. Item 1: the observed objects and the atom KIND set

**Texts.**
- A fixture names its "selected capability/rung, expected normalized observations, expected exit" (AQ:241-243). The cell is `capability/mode/platform/profile/fixture` (AQ:240-241).
- A capability id and a relation@rung are "DIFFERENT CONCEPTS and are not equated"; the bridge is `capabilities[].relations`; "substituting either spelling for the other is refused" (NCM#/capabilityIdLaw/relationToRelationAtRung, NCM:161). That sentence governs analysis-spec and configuration fields; it does not mention atoms.
- The relation@rung vocabulary is closed: thirteen relations, each with its own ladder (RPS#/x-opensip-relation-registry/relations; NE:590-601). Eleven capability ids (NCM#/capabilityIdLaw/members). `clones-near` and `clones-cross-tsjs` have empty `relations`: "candidate-only, mint no fact and no relation@rung" (NCM:176; NE:2628-2630; E1:566).
- A Coverage entry is keyed by `{relation, resolution, sourceUniverse, subjectScopeCommitment, targetUniverse}` (NES#/$defs/CoverageKeyV2:1331) and its entry has `coverage` in `{complete, unknown}`, `deficiency`, `nativeCause` and more (NES#/$defs/ViewEntryV3:1250). HD:245 says "Coverage atoms are compared by exact set equality" on T1 and cites a completion record this author may not read (AQC, outside the allowed list). PLAN-level text beyond HD:245 is not cited.
- The result of a `clones-near` binding is one retained `CandidateProducerResultV1` envelope, never a fact or a Coverage entry (E1:616-624, E1:644-653).

**No accepted text** says which objects of a cell's result are observed (facts only; facts and Coverage entries; plus the candidate envelope), nor the atom kind vocabulary. **OPEN-1** (observed objects), **OPEN-2** (kind form).

Candidate vocabularies, not rules: (a) relation@rung strings for fact and Coverage atoms (the 13 registered relations); (b) capability ids; (c) a mix: relation@rung where one exists, the capability id for the two candidate-only capabilities, plus a separate kind (or a coverage form of the relation@rung) for Coverage atoms. Text pressure: (a) alone cannot name `clones-near`; (b) alone cannot tell a relation's facts from its Coverage and cannot name the three relations of `inventory` or `syntax`; NCM:161 warns against equating them.

## 4. Item 2: the SUBJECT rule

**Texts.**
- Syntax subjects are `SubjectIdV1` text `"syntax:" + esc(path) + "#" + chain` (NORM#/subjects/law; E1:583). The file is the subject with the empty chain. `esc` is injective; no offset, line or column enters (NORM#/subjects/law). A subject text is at most 4,096 characters (RPS#/$defs/SubjectIdV1:834; NORM#/subjects/law last sentence).
- Which payload field names a subject: `declares` has `declared` and `container`; `literal` has `owner`; `control-flow` has `from` and `to` (RPS:639, :737, :609; NORM#/declares/law, #/literals/law, #/controlFlow/law).
- Subject kind per relation (RPS#/x-opensip-relation-registry/relations/*/subjectKind): `source-path` for `file`, `vcs-change`, `clones` (subjects are snapshot paths: NE:496-502; RPS#/x-opensip-relation-registry/subjectKindLaw); `package-name` for `package`; `symbol` (opaque `SubjectIdV1`) for the other nine.
- Two manifests may carry one `packageName` (the foundation atom contract's package paragraph, atom-evaluation-contract.v1.md:22, shows the inventory keeping them apart by `packageManifestPath`; used only as evidence that a name alone is not unique).
- A near member is an opaque body id `sb1:` + hex SHA-256 of the canonical `{grammarId, path, startByte, endByte}`, "a producer coordinate, not a subject identity" (E1:633; NORM#/near/law).

**No accepted text** says that an atom's `subject` equals any of these, nor what the subject of a literal, edge, clone, group or Coverage atom is. **OPEN-3** (subject per relation). A constraint any answer must meet: atoms are unique (VAL:24-27), so when two facts have one subject the value (or the subject) must differ: two string literals in one owner share `owner` and may share `valueText`; they differ only by anchor (NORM#/literals/law: "the anchor locates the exact bytes").

## 5. Item 3: the VALUE rule

**Texts.** Value is canonical JSON text of "structured payloads" (AQ:260; section 2 above). The payload schemas are fixed field lists (section 7's table; RPS lines cited there). Every payload object is closed (`additionalProperties: false`). `valueText` of a literal is a representation, "not an injective encoding" (NORM#/literals/law). A fact also carries `anchors`, each `{path, blobDigest, startByte, endByte}` (IDS:1829-1865); an `inventory`-class fact has none, a `source-text` fact has at least one, a `clones` fact has exactly one (RPS#/x-opensip-relation-registry/anchorLaw; IE:1000-1006, IE:1232-1238); NORM says each syntax candidate has one anchor (NORM#/declares/law, #/literals/law, #/controlFlow/law). Fact-level fields beyond the payload: `resolution`, `sourceUniverse`, `targetUniverse`, `producerClosure`, `payloadSchemaDigest`, `payloadDigest`, `confidenceMillionths` (IDS:1753-1770).

**Rule FIXED:** the byte form (section 2). **OPEN:** which payload fields enter a value (**OPEN-4a**), whether any fact-level field does (**OPEN-4b**), the anchor spelling and whether `blobDigest` enters (**OPEN-4c**), and which relations use a scalar value rather than JSON text (**OPEN-4d**). Facts for which the payload alone makes atoms collide (equal literals, equal edges at different anchors) make OPEN-4c unavoidable for `literal` at least.

## 6. Item 4: the GROUP unit for clones-fact and clones-near

**Texts.**
- `clones-fact`: a `clones` fact has exactly one anchor, the body span (IE:1232-1238; RPS anchorLaw class `body-identity`); its payload is `{bodyIdentity, normalisationLevel, normalisationVersion}` (RPS#/$defs/ClonesPayloadV1:557). Groups arise from equal `bodyIdentity` with `minOccurrences 2` (NE:2576-2580). `languageId` is in the preimage, so a `.ts` body and a `.js` body never share an identity (NE:2600-2603; IE:1090-1096). `bodyIdentity` is a framed SHA-256 whose preimage includes the level's specification digest and the language version (IE:1090-1096): it cannot be computed from the payload text alone.
- `clones-near`: one `CloneCandidateGroupV2` record per group, `mode near`, members and `matchedEdges` in byte order, inside one retained envelope; no fact (NORM#/near/law; E1:616-641; NES#/$defs/CloneCandidateGroupV2:3573). The group digest is the raw SHA-256 of the canonical group bytes; retained groups are ordered by it (E1:637). Groups are disjoint connected components, so one body id is in at most one group (E1:641). `members` hold at most 4,096 ids and `matchedEdges` at most 8,386,560 entries by schema (NES:3573 for `members`; NES:3671 for `matchedEdges`), while one atom `value` holds at most 1,048,576 characters (SCH:125-127); at T1 sizes this is not binding, but a rule per group needs an explicit bound statement.
- The group record's canonical bytes depend on the member ids, which depend on `path` (so on the snapshot root, section 9.3's OPEN-8) and on `grammarId`.

**No accepted text** fixes whether an atom is per fact, per group or per member. **OPEN-5a** (clones-fact unit), **OPEN-5b** (clones-near unit), **OPEN-5c** (does a body with no equal twin still mint a fact; NE:2576 `minOccurrences 2` does not say). The options and their consequences, for the panel:
- per fact (one atom per body fact): matches "one anchor per fact" and needs no group object; groups are visible only through equal `bodyIdentity`; OPEN-10 applies.
- per group: one atom per group of equal bodies or per near group; the value is the group record; unique if the group digest or member list is in subject or value.
- per member: unique by body id alone (components are disjoint); loses the group unless the value names the group.

## 7. Item 8, the per-relation table (coordinates and what the texts give)

Counts from NCM only (script over `#/cells`): **K2a** (modes `ts-tsconfig`, `js-allowjs`, `js-synthesized`; 33 cells): 13 relation@rung supported, plus 2 cell-keyed candidate-only capabilities (`clones-near`, `clones-cross-tsjs`). **K2b** (`rust-cargo`, `rust-cargo-prepared`; 20 cells): the same 13 relation@rung and `clones-near`; `clones-cross-tsjs` is NOT-SELECTED (2 cells). **K2c** (`syntax-only`, per grammar, AQ:233-234; 10 cells plus 1 not selected): **7** supported relation@rung (`file`, `package`, `vcs-change`, `declares`, `literal`, `control-flow`, `clones`), the cell-keyed `clones-near`, and **6** UNSUPPORTED-TYPED relation@rung (`imports`, `references`, `calls`, `types`, `reachability`, `unresolved-edge`; NCM cell lines 694-744; E1:566); `clones-cross-tsjs` is NOT-SELECTED (NCM:933).
All rows are one table; "Atom spelling" is OPEN in every row for the reasons of sections 3 to 6. "a/b/c" = K2a/K2b/K2c supported; "c: typed" = K2c answers `unknown` with a deficiency (OPEN-6). Payload field lists are RPS#/$defs/<Payload>; "req" = required, "opt" = optional.

| Coordinate (NCM#/capabilities[].relations) | Lanes | Payload (RPS line) req / opt | Anchors | Subject kind (RPS) | Notes |
|---|---|---|---|---|---|
| `file@enumerated` | a b c | FilePayloadV1 (674): `byteLength`, `contentSha256`, `path` | 0 | source-path | Total: one fact per inventoried path (NE:352-364); `contentSha256` is a content digest (OPEN-10) |
| `package@manifest-declared` | a b c | PackagePayloadV1 (766): `manifestPath`, `packageName`, `packageVersion` | 0 | package-name | Owes nothing; empty is ordinary (NE:391-396) |
| `vcs-change@vcs-reported` | a b c | VcsChangePayloadV1 (945): `changeKind`, `path` / `previousPath` | 0 | source-path | Owes nothing; whether a T1 snapshot carries a VCS observation is no text's (OPEN-1) |
| `declares@syntactic` | a b c | DeclaresPayloadV1 (639): `container`, `declarationKind`, `declared` | >=1 (one, NORM) | symbol | Subjects `syntax:...` (NORM#/subjects/law); data-document grammars declare nothing (NORM#/declares/law; NE:590-594) |
| `literal@syntactic` | a b c | LiteralPayloadV1 (737): `literalKind`, `owner`, `valueText` | >=1 (one, NORM) | symbol | `valueText` not injective; equal literals collide without the anchor (section 4) |
| `control-flow@syntactic` | a b c | ControlFlowPayloadV1 (609): `edgeKind`, `from`, `to` | >=1 (one, NORM) | symbol | Edges are a set per body (NORM#/controlFlow/law) |
| `imports@resolved-target` | a b; c: typed | ImportsPayloadV1 (717): `importer`, `specifier` / `resolvedTarget` | >=1 | symbol | Ladder `syntactic-specifier`, `resolved-target`; which rungs a T1 cell observes: OPEN-1 |
| `references@resolved-binding` | a b; c: typed | ReferencesPayloadV1 (810): `name`, `referrer` / `resolvedBinding` | >=1 | symbol | Ladder `syntactic-name-match`, `resolved-binding` |
| `calls@resolved-callee` | a b; c: typed | CallsPayloadV1 (523): `calleeText`, `caller` / `resolvedCallee` | >=1 | symbol | Ladder `syntactic-callee-name`, `resolved-callee` |
| `types@checked` | a b; c: typed | TypesPayloadV1 (841): `subject`, `typeText` / `checkedType` | >=1 | symbol | Ladder `annotated`, `checked` |
| `reachability@from-resolved-calls` | a b; c: typed | ReachabilityPayloadV1 (793): `origin`, `reachable` | >=1 | symbol | One rung |
| `clones@normalized-body-hash` (cell `clones-fact`; modes exact, normalized, structural) | a b c | ClonesPayloadV1 (557): `bodyIdentity`, `normalisationLevel`, `normalisationVersion` | exactly 1 | source-path | Group unit OPEN-5a; OPEN-10; code grammars only (NE:590-601) |
| `unresolved-edge@observed` | a b; c: typed | UnresolvedEdgePayloadV1 (889): `detail`, `edgeKind`, `referrer`, `relation`, `targetModule`, `targetScope` | >=1 | symbol | `targetModule` is a string or `null` (the one nullable field here) |
| cell `clones-near` (no relation@rung; NCM:117-124) | a b c | none: `CandidateProducerResultV1` envelope carrying `CloneCandidateGroupV2` records (E1:616-651; NES:3573) | n/a | n/a | Group unit OPEN-5b; envelope `state` OPEN-6d |
| cell `clones-cross-tsjs` (no relation@rung; NCM:125-132) | a only | candidate-only, as `clones-near` (NE:2605-2630) | n/a | n/a | NOT-SELECTED under b and c: a typed refusal there (section 7a) |

**7a. The K2c typed answers and the refusal cell.** The six UNSUPPORTED-TYPED cells of `syntax-only` are requestable and are "answered with `unknown`, the cell's own named deficiency and its cause, never refused" (NCM#/capabilityIdLaw/modeApplicability, NCM:162; E1:566): `unknown`, `language-tier-unsupported`, `capability-missing`, from the host, with no parse. The three NOT-SELECTED cells (`clones-cross-tsjs` under `rust-cargo`, `rust-cargo-prepared`, `syntax-only`) are refused as a request: `native.requested-capability-mode-not-selected`, `request-rejected` (2), public detail `REQUEST.UNSATISFIABLE` (NE:3539), alias `PROVIDER.NOT_SELECTED` (NE:3703-3708). Their atoms (if any): OPEN-6.

The grammar parameter: a syntax-only result is per grammar, "one grammar's result does not qualify another grammar" (AQ:233-234; KF:36); a `data-document` grammar yields inventory only and no code fact or body (NE:590-601). The per-grammar rows differ in which relations are non-empty, not in the spelling rules.

## 8. Worked example of the byte form only (hand-written, no producer output)

This shows only how a structured payload becomes `value`, and how the atom is then canonicalized for sorting. `K` and `S` stand for the kind and subject, whose spelling is OPEN. The payload is one made-up `LiteralPayloadV1` object, keys in the order a writer might type them:

    {"valueText":"\"hé\"","owner":"syntax:x.ts#","literalKind":"string"}

1. `value` text (canonical JSON, section 2): `{"literalKind":"string","owner":"syntax:x.ts#","valueText":"\"hé\""}` (`é` is written unescaped; the quote characters inside `valueText` are escaped).
2. The atom's canonical bytes, used for the sort and the duplicate check (VAL:24-27): `{"kind":"K","subject":"S","value":"{\"literalKind\":\"string\",\"owner\":\"syntax:x.ts#\",\"valueText\":\"\\\"hé\\\"\"}"}`. The inner text is escaped again, so a quote inside `valueText` appears as `\\\"` in these bytes.
3. Sorting is bytewise on these atom bytes, not a field-by-field string comparison: the closing quote (byte 0x22) of `kind` takes part, so a kind `a!` sorts before a kind `a` (0x21 is below 0x22). Keys sort `kind`, `subject`, `value`, so `kind` decides first, except where one kind is a byte-prefix of another and the quote byte decides. A lane author must sort the expected list this way; another order fails `canonical-set` order (SCH:131; VAL:24-27).

## 9. Item 5 to 7 and the OPEN list

### 9.1 Item 5: Coverage, unsupported, must-abstain, not-selected atoms

**Texts.** HD:245 (Coverage atoms by exact set equality; a deficiency mismatch fails Q1). Case kinds and expected answers: `determinate-positive`, `determinate-negative`, `must-abstain` with `expectedDeficiency` (HD:217-226; AQP:293-298 as HD cites it), classes at AQP:211 ("positive, negative, must-abstain and typed-refusal"). The typed-unsupported answer: section 7a. A `clones-near` envelope carries `state` `complete` or `partial`, `deficiency` / `nativeCause` and `examinedPaths` (E1:644-653); an unsupported suffix gives `partial`, `language-tier-unsupported`, `capability-missing` (E1:652). A Coverage `ViewEntryV3` has `coverage`, `deficiency`, `nativeCause` and other fields (NES:1250).

**No accepted text** fixes the atom for any of them. **OPEN-6a** (the typed-unsupported answer: which of `coverage`, `deficiency`, `nativeCause` and key fields form the atom, and its subject), **OPEN-6b** (a must-abstain case's expected deficiency pair), **OPEN-6c** (a NOT-SELECTED refusal: the empty atom set or one atom carrying the detail code), **OPEN-6d** (a near envelope's `state` and `examinedPaths`: atoms or not). Fact-producing capabilities project onto Coverage entries and the candidate-only ones have none (NCM:176, projections `coverage-entry` and `selection-account-only`); E1:566 says the six typed cells are "answered" and does not say in which record.

### 9.2 Item 6: the EXIT

**Texts.** `exitStatus` is an integer 0 to 255 (SCH:133-137), compared by equality with the oracle (VAL:27). AQ:243 and HD:263 require an expected exit; AQ:210-212 says the harness "observes exit/EOF" of the executed closure. The only exit vocabulary in allowed text is the D9 table: success 0, policy-failed 1, request-rejected 2, indeterminate 3, operational-failed 4, interrupted 130 (WS:1355-1356); exit derives from class by that table only (WS:238); every fault row of the native table maps to a class, and "exit 0 is never used for any [fault] row" (NE:3543). A NOT-SELECTED request is `request-rejected` (2) (NE:3539).
**No accepted text** says which command or process the harness measures (the product command or the provider worker), nor that a cell's `exitStatus` is a D9 exit. **OPEN-7a** (measured process). The case-class table below holds only the entries a text gives, and only if the answer to OPEN-7a is "the product command":

| Case class (AQP:211) | Expected exit | Basis |
|---|---|---|
| typed-refusal (a NOT-SELECTED request) | 2 (`request-rejected`) | NE:3539; WS:1355 |
| typed-refusal (an UNSUPPORTED-TYPED cell, answered not refused) | OPEN-7b | NCM:162 says answered; no text names the class |
| positive | OPEN-7b | no text maps a successful observation run to a D9 class |
| negative | OPEN-7b | same |
| must-abstain | OPEN-7b | `indeterminate` (3) is the nearest D9 class; no text applies it to a cell |

### 9.3 Item 7: the SNAPSHOT ROOT

**Texts.** A canonical path is relative, with slash separators and no empty, `.` or `..` segment (RPS#/$defs/CanonicalPath:543); the project-root directory is the empty string internally (NE:636-651); a syntax subject's path is "the anchor's snapshot path" (NORM#/subjects/law); the T1 tree is `tests/qualification/fixtures/<laneId>/<fixture>/...` (KF:108-110, section 7) and each TypeScript fixture is "one package: exactly one `package.json` at its root" (KF:61); the runner runs each fixture from a copy in an isolated root whose ancestors hold no product manifest (KF:32, item (f)); a file's snapshot path is its inventory `row.path` (atom-evaluation-contract.v1.md:26 uses it for evaluation). **No accepted text** says which directory is the snapshot root of a T1 case (the fixture directory, the lane directory, or the copy's root) or whether a fixture may hold several workspace roots. **OPEN-8.** Consequence: until it is fixed, no `subject` containing a path, no near member id and no group digest can be written.

## 10. The OPEN questions (one question each; the panel answers these)

- **OPEN-1** Which objects of a cell's result become atoms: fact payloads only, fact payloads and Coverage entries, plus the near envelope; at which rungs of a ladder (the matrix names one rung per relation, the ladders have two); and does a T1 snapshot carry a VCS observation (so `vcs-change` has any atom)?
- **OPEN-2** Is `kind` the relation@rung coordinate (with a rule for the two candidate-only capabilities and for Coverage atoms), the capability id with a sub-discriminator, or another closed form?
- **OPEN-3** What is `subject` for each relation (the payload's own subject field, the path, the owner, the group), given that atoms must be unique?
- **OPEN-4a** Which payload fields of each relation enter `value`: all of them, or all but those already in `subject`?
- **OPEN-4b** Does any fact-level field beyond payload and anchors (`sourceUniverse`, `targetUniverse`, `producerClosure`, `confidenceMillionths`) enter `value`?
- **OPEN-4c** How is an anchor spelled in a value (`{startByte, endByte}`, with `path`, with `blobDigest`), and which relations carry it?
- **OPEN-4d** Which relations use a plain-string scalar value instead of JSON text, and what is that scalar's spelling?
- **OPEN-5a** Is a `clones-fact` atom per fact, per group or per member?
- **OPEN-5b** Is a `clones-near` atom per group (value = the group record), per member, or per envelope?
- **OPEN-5c** Does a body with no equal twin mint a `clones` fact at all (so is it an atom)?
- **OPEN-6a** What is the atom of an UNSUPPORTED-TYPED answer (`unknown`, deficiency, cause) and its subject?
- **OPEN-6b** What atom states a must-abstain case's expected deficiency pair?
- **OPEN-6c** Does a NOT-SELECTED refusal have no atoms, or one atom carrying its public detail code?
- **OPEN-6d** Do a near envelope's `state`, `deficiency`, `nativeCause` and `examinedPaths` become atoms?
- **OPEN-7a** Which process's exit does the harness measure: the product command of a cell's request, or the provider worker?
- **OPEN-7b** Given OPEN-7a, what D9 exit does each case class expect, in particular positive, negative, must-abstain and an answered UNSUPPORTED-TYPED cell?
- **OPEN-8** Which directory is the snapshot root of a T1 case, so a subject path is fixed?
- **OPEN-9** Status conflicts (cited, not resolved): E1:3 says r5 accepted and E1:24, E1:65 say SYN-NS was accepted and bound, while E1:7 and `syn-ns/README.md:3` carry "Draft ... not accepted" headers; NCM:4 has `status: PROPOSED` while AQ:227-228 names NCM as "the current native matrix"; RPS carries no status line and is named by IE:248 and IE:673; KF:3 states it carries no acceptance note. May this record rest on all of them as accepted law?
- **OPEN-10** `bodyIdentity` (and the near body ids, group digests, `contentSha256`) are digests: at L1 to L3 a body identity needs the level's token stream (a tokenizer), which the hash-only identity calculator of KF:92-99 is not. May an expected value contain such a digest, or must the normalizer keep digests out of `value` (carry only `normalisationLevel` and the equality classes)?
- **OPEN-11** Whether a companion `normalizer.v1.json` should exist: this record leaves it out because most rules are OPEN; the answer follows OPEN-1 to OPEN-4.

## 11. What this record does not do

It does not decide acceptance, bind itself, or pin any text's bytes. It does not answer the fixture question of the TypeScript `number` literal (out of scope). It reads no producer output and no test's expected values; it uses only accepted contracts, design and law records and the schema and normalizer files they pin. It leaves K1c's harness normalizer and K2-1's case-set check unwritten until the OPEN questions are answered; K2c, K2b and K2a authors wait for the same answers.

## 12. Reads and exclusions

The record's author kept a read list (file and line ranges) outside the design repository for the panel to compare with the input rule (KF section 4, items 1-4). Spans excluded as possible producer output or generated examples: the native case corpus file (not opened), the completion records outside the two allowed folders (AQC, not opened), and the K2c candidate archives (not opened).
