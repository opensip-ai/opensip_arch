# Observation normalizer v1 (ONV1), design record r2

**DRAFT r2, decided rules, not yet accepted.** A design record, not law. It changes no accepted contract, schema, gate or other file. r1 listed 20 OPEN questions; the lead decided them on 2026-12-10 (a decision and an addendum, cited below as "decision item N" and "addendum AN"). This record writes those decisions as rules. Every rule carries a citation read at the line, or the word **NEW** where the decision fixes what no text says. What the decision leaves open stays **OPEN**, with the owner named. It guesses no spelling.

## 0. Why this record exists, and how to read it

The T1 quality lanes (K2a TypeScript/JavaScript, K2b Rust, K2c syntax-only) must write each case's expected answer as atoms `{kind, subject, value}` (AQ:259-262). AQ says the spelling comes from "the admitted fixture's normalizer and schema", which are "part of its pinned harness closure" (AQ:261-262). No accepted text defined that normalizer, and the lane-freeze text bars a ruling from supplying an atom spelling (KF:54, rule C10). This record is the text that does. Once reviewed and integrated, K2c's authors (and K2a/K2b's authors for the inventory and clones-fact rows) can write expected atoms by hand.

Short names (paths relative to the design repository root). `AQ` = `docs/v2/contracts/product-v1/admission-and-qualification.md`; `NE` = `.../native-evidence.md`; `IE` = `.../identity-and-evidence.md`; `WS` = `.../workflows-and-surfaces.md`; `HD` = `docs/implementation/m3/harness/DESIGN.md`; `KF` = `docs/implementation/m3/harness/k2-freeze-r1/README.md`; `AQP` = `docs/implementation/m3/analysis-quality/PLAN.md`; `SCH` = `docs/coop/design-corrections/foundation/product-quality-report.schema.v3.json`; `VAL` = `.../foundation/product-quality-validator.py`; `CAN` = `.../foundation/canonical.py`; `RPS` = `.../foundation/relation-payload-schemas.v2.json`; `IDS` = `.../foundation/identity-schemas.v3.json`; `NCM` = `docs/coop/design-corrections/native/native-capability-matrix.v2.json`; `NES` = `.../native/native-evidence.schemas.v2.json`; `E1` = `docs/implementation/m3/syntax-e/PROPOSAL.md`; `NORM` = `docs/implementation/m3/syntax-e/syn-ns/closure/opensip-interface/grammar/normalizer.v1.json` (cited by JSON selector). Line numbers were read by this record's author in each file; JSON files are cited by `#/selector` or line.

Marks. **FIXED** = an accepted text states it. **RULE n** = decided by the lead; its basis is the citation or NEW. **OPEN-n** = undecided, owner named in section 9. **HELD** = outside v1's scope (section 6). Where the record's own examples appear (section 8) they are hand-written for the byte form only and are not an oracle for any case.

## 1. What an "atom" is here, and what the foundation atom files are

1. **FIXED (observation atoms).** An observation atom has closed fields `kind`, `subject`, `value`, all strings; `value` is "the schema-defined normalized scalar or canonical JSON text for structured payloads"; report atoms sort by canonical bytes, are unique and must equal the oracle exactly (AQ:259-263). SCH:103-131: at most 100,000 atoms per cell; `kind` and `subject` are 1 to 4,096 characters (neither may be empty); `value` has no minimum and at most 1,048,576 characters; the array is `canonical-set` ordered. HD:263 repeats the shape in the case record's `cell` field (expected atoms, expected exit, bounds); HD:264 gives each case a `provenance`.
2. **FIXED (what the gate does with atoms).** VAL:24 builds `canonical(atom)` for the report's and the oracle's lists. VAL:25 refuses a report list that is not already sorted or has a duplicate. VAL:27 passes a cell only if the report list equals `sorted(expected)` and `exitStatus` equals the oracle's. So: the gate sorts the oracle list itself (only the report must arrive sorted); it checks the report, not the oracle, for duplicates; and a duplicate in the oracle can never equal a duplicate-free report, so it fails the cell forever. The gate checks nothing else about an atom's content: any spelling passes it, so the spelling is a harness-closure matter (AQ:261-262).
3. **The foundation "atoms" are another concept.** `foundation/atom-evaluation-contract.v1.md`, `atom_model.v1.py` and `check-atoms.v1.py` define **evaluator atoms** of a rule's predicate (`{op, relation, minResolution, endpoint, filters, ...}`; atom_model.v1.py:160-175; contract sections 1 to 4, lines 17-120). Their `exitStatus` (contract line 66; atom_model.v1.py:1917-1922) is the exit of a recorded test-execution payload, not a qualification cell's exit; `check-atoms.v1.py:2950` states "not compiler qualification". They fix none of the rules below.
4. **Atoms are not in the producer's wire.** No text says the producer emits atoms. The harness "observes exit/EOF and normalized actual results" of the executed closure (AQ:210-212). This record specifies the normalization from the retained result to atoms; it binds the harness, not the producer.

## 2. What the texts fix about the encoding of `value` (the byte form)

1. **FIXED.** A structured value is canonical JSON per IE:122-129 and CAN `canonical` (CAN:67-70, `json.dumps(..., ensure_ascii=False, sort_keys=True, separators=(',', ':'))`): UTF-8 keys in byte order, no whitespace, no trailing newline, no Unicode normalization, unescaped characters except quote and backslash, `\b \t \n \f \r`, lowercase `\u00xx` for other controls, slash not escaped.
2. **FIXED.** Integers only: no floats, no `-0`, range [-2^63, 2^64-1]; duplicate keys, non-scalar Unicode and nesting over 32 are refused; at most 4 MiB (IE:112-121; CAN:7 `MAX_BYTES, MAX_DEPTH`).
3. **FIXED.** Arrays keep their admitted order; C never sorts or deduplicates them (IE:125-129). A payload array keeps the order its schema or contract prescribes; where this record builds an array (a group's members, section 4 rule 9) it prescribes the order itself (NEW).
4. **DERIVED.** C never defaults or infers: an optional payload field a fact does not carry is absent from the canonical text, not `null` (IE:125-126). A nullable field (`deficiency`, `nativeCause` of a Coverage entry, NES:1250) is written `null`.
5. **DERIVED.** The atom `value` is a JSON **string** holding canonical JSON text. When the whole atom is canonicalized for sorting (VAL:24) that text is escaped a second time (section 8).
6. **Source spans** are half-open byte offsets (IE:163): `endByte` is the offset after the last byte.

## 3. How r1's 20 OPEN questions were settled

"Decision item N" is the numbered list of the lead's decision of 2026-12-10; "addendum AN" its addendum; "intended rule N" the rule list the decision says it amends (decision item 2 and addendum A1 keep intended rules 1, 2, 3, 4, 6, 7, 9, 10 and 11; decision item 3 amends rule 5, item 5 amends rule 8).

| r1 OPEN | Settled by | Now |
|---|---|---|
| 1 observed objects, rungs, VCS | intended rule 1; addendum A1, A5 | RULE 1, RULE 2 |
| 2 kind form | intended rule 2; addendum A2 | RULE 3 |
| 3 subject per relation | intended rule 3; addendum A1; decision item 1 | RULE 4; opaque subjects HELD, OPEN-12 |
| 4a payload fields in value | intended rule 4 | RULE 5 |
| 4b fact-level fields | intended rule 4; decision item 3 | RULE 6 |
| 4c anchor spelling | decision item 4; addendum A3 | RULE 8 |
| 4d scalar values | intended rule 4 | RULE 5 (none: every value is JSON text) |
| 5a clones-fact unit | intended rule 6; addendum A1 | RULE 9 |
| 5b clones-near unit | addendum A1 | RULE 10 |
| 5c body with no twin | addendum A5 | RULE 9 |
| 6a typed-unsupported atom | addendum A1 (rule 7), A4 | RULE 12, RULE 13 |
| 6b must-abstain atom | addendum A1 (rule 7) | RULE 12 |
| 6c not-selected | addendum A1 (rule 7) | RULE 12: no atoms |
| 6d near envelope atoms | addendum A1 | RULE 10: yes |
| 7a measured process | decision item 5; addendum A6 | OPEN-7a |
| 7b exit per case class | decision item 5; addendum A6 | OPEN-7b (every exit, not-selected included) |
| 8 snapshot root | intended rule 9 | RULE 14 |
| 9 status clashes | addendum A5 (intended rule 12); decision item 6 | RULE 18 |
| 10 digests in values | decision item 3; addendum A1 | RULE 7 and section 7 gaps |
| 11 companion JSON | brief of this revision | section 10 (not written, reason given) |

## 4. The rules

**RULE 1 (observed objects; OPEN-1).** A cell's expected atoms are exactly: (a) one fact atom per fact (clones: per group, RULE 9) of the cell's capability at its coordinate `relation@rung` and at no other rung of that relation's ladder; (b) one Coverage atom per Coverage entry of that coordinate (RULE 11); (c) for `clones-near`, one atom per group and one envelope atom (RULE 10). Nothing else is an atom. Basis: the fixture names "selected capability/rung" (AQ:241-243); the capability-to-coordinate bridge is `capabilities[].relations` (NCM:161); a ladder has more rungs than the matrix names (RPS `#/x-opensip-relation-registry/relations/*/ladder`); one coordinate per relation, no lower rung: NEW (addendum A5).

**RULE 2 (vcs-change in T1; OPEN-1).** A T1 fixture is an isolated copy with no repository (KF:32, item (f)); no `vcs-change` fact is observed, so `vcs-change@vcs-reported` gives only its Coverage atom. Basis: NEW (addendum A1); `vcs-change` owes nothing, so an empty result is ordinary (NE:393-396).

**RULE 3 (kind; OPEN-2).** `kind` = class + `:` + coordinate. The class is one word of the closed set `fact`, `coverage`, `candidate`, `refusal`; v1 uses `refusal` for no atom (RULE 12). The coordinate is `relation@rung` for `fact` and `coverage` (for example `coverage:` followed by `file@enumerated`) and the capability id for `candidate` (`candidate:clones-near`). The separator `:` was chosen because it occurs in neither vocabulary: the thirteen relation names, their rung names and the eleven capability ids (NCM `#/capabilities[]`, RPS `#/x-opensip-relation-registry/relations`) use only `a-z` and `-`; `@` is the coordinate's own joiner. Basis: a capability id and a relation@rung are different concepts and are not equated (NCM:161), and `clones-near` has no relation@rung (NCM:117-124, :176; E1:565); the class words and the separator are NEW (addendum A2).

**RULE 4 (subject; OPEN-3).** One payload field per relation, by the table of section 5. Syntax relations (K2c) use the NORM subject text `"syntax:" + esc(path) + "#" + chain` (NORM `#/subjects/law`; E1:583), at most 4,096 characters (RPS:834; fits SCH:103-131). A file's subject is its path; a package's subject is its manifest path (two manifests may share a name: NEW). Subjects that are opaque `SubjectIdV1` values are HELD (RULE 15). The subject of a clones group and of the near groups is NEW (section 5). Basis for the HELD split: symbol subjects are opaque (NE:507-509; RPS:834-839), TS/Rust-mode syntax facts come from the providers (E1:587), and near members are opaque candidate body ids (NE:2624).

**RULE 5 (value; OPEN-4a, 4d).** The value is the whole payload of the fact as canonical JSON text (section 2), with exactly the payload's own field names and no field added, except where RULE 8 or RULE 9 says so. No relation uses a plain scalar value. Payload field lists: RPS `#/$defs/<Payload>` (FilePayloadV1 :674, PackagePayloadV1 :766, DeclaresPayloadV1 :639, LiteralPayloadV1 :737, ControlFlowPayloadV1 :609). Basis: AQ:260 allows a scalar or canonical JSON text; choosing JSON text throughout: NEW (intended rule 4).

**RULE 6 (no fact-level field; OPEN-4b).** No field of the fact beyond its payload enters a fact atom: not `snapshotId`, `resolution`, `sourceUniverse`, `targetUniverse`, `producerClosure`, `payloadSchemaDigest`, `payloadDigest`, `anchors` (except by RULE 8) or `confidenceMillionths` (IDS:1753-1770). Basis: NEW (decision item 2, item 3).

**RULE 7 (no identity strings in fact atoms; OPEN-10).** A fact atom carries no universe id, closure id, framed H identity, group digest, `bodyIdentity`, `normalisationVersion` (a SHA-256 of the level specification's bytes, RPS:557 `ClonesPayloadV1`) or any digest made by tokenizing. The plain SHA-256 of a fixture file's bytes (`contentSha256` of a `file` fact, RPS:674) stays in the value: it is hashed from the fixture bytes alone, and the lane review re-derives it from them (KF:84). The one identity string v1 holds is the universe pair of a Coverage atom (RULE 11). Basis: NEW (decision item 3). What this leaves unchecked is section 7.

**RULE 8 (anchor; OPEN-4c).** The anchor enters a value only where two distinct facts could otherwise give one atom, and then as the key `anchor` holding `{"endByte":n,"path":"p","startByte":n}` (keys in byte order; spans half-open, IE:163): path, start byte, end byte, never the blob digest, even though the payload holds no anchor. In v1 that is the `literal` relation only (equal literal text in one owner, NORM `#/literals/law`: "valueText is a representation, not an injective encoding: the anchor locates the exact bytes"). The `members` of a clones-fact group spell their spans the same way (RULE 9). Basis: NEW (decision item 4, addendum A3). Anchor cardinality per relation: IE:1000-1006, :1232-1238.

**RULE 9 (clones-fact; OPEN-5a, 5c).** One atom per group, where a group is the set of bodies the producer would give one `bodyIdentity` at one normalisation level (NE:2576-2580; RPS:557). The value is the canonical JSON `{"members":[...],"normalisationLevel":"..."}`: `members` lists the group's body spans `{"endByte","path","startByte"}` ordered by `path` in UTF-8 byte order, then `startByte`, then `endByte` (NEW); `normalisationLevel` is the payload's level word (RPS:557 enum). No `bodyIdentity`, no `normalisationVersion` (RULE 7). A body with no equal twin gives no atom: `minOccurrences 2` (NE:2578). Equal bodies in files of different languages never share an identity (NE:2600-2603; IE:1090-1096), so they are not one group. The group's size bound: a value over 1,048,576 characters cannot be written (SCH:127); no T1 fixture should reach it, and one that does is cut by its author. Basis: NEW (intended rule 6, addendum A1), with the facts' anchor law (exactly one body-span anchor: IE:1005, :1232-1238) and group formation from the cited text.

**RULE 10 (clones-near; OPEN-5b, 6d).** One atom per group, and one envelope atom. A group atom has kind `candidate:clones-near`, subject = the group's first member id (members are in ascending byte order, NORM `#/near/law`), and as value the whole `CloneCandidateGroupV2` record (NES:3573; E1:632-633) as canonical JSON, every field NORM's near law gives it (`mode`, `evidenceLevel`, `language`, `authority`, `grouping`, `scoreMeaning`, `members`, `matchedEdges`, `similarityMillionths`); member ids are `sb1:` + the hex SHA-256 of the canonical `{grammarId, path, startByte, endByte}` (E1:633), a plain hash of known values, not an identity string; `matchedEdges` in the order the near law gives. The group's own digest is not in the record and is not an atom (E1:637). The envelope atom has kind `candidate:clones-near`, subject `clones-near` (the capability id), and value the canonical JSON of `{"deficiency","nativeCause","state"}` of the retained `CandidateProducerResultV1` (E1:644-653); `examinedPaths`, `groupDigests` and `sourceBodies` are not in it. A near result mints no fact and no Coverage entry (E1:565; NCM:176), so a near cell has no Coverage atom. Basis: addendum A1 (envelope subject and value); the group subject is NEW (the id is "a producer coordinate, not a subject identity", E1:633, NORM `#/near/law`, so it serves only as text here and never as a `SubjectIdV1`).

**RULE 11 (Coverage atom; OPEN-6a, 6b).** Kind `coverage:` + the coordinate; subject = the coordinate (NEW, addendum A4: no symbol subject exists); one atom per Coverage entry, not per coordinate (decision item 3). The value is the canonical JSON of `{"coverage","deficiency","nativeCause","sourceUniverse","targetUniverse"}`: the entry's answer and its typed pair (NES:1250 `ViewEntryV3`: `coverage` in `complete`/`unknown`, `deficiency` per NES `DeficiencyV2`, `nativeCause` per `NativeCause`, each nullable) and the universe fields of the entry's key (NES:1331 `CoverageKeyV2`). The entry's other fields (`closedWorld`, `confidenceMillionths`, `derivationKinds`, `examinedUniverse`, `resolutionCompleteness`) and the key's `subjectScopeCommitment` are not in it. The decision speaks of "the universe id" in the singular; the key has two universe fields and this rule carries both, which is a reading to be checked by the reviewer (NEW; decision item 3). The universe strings are written by KF section 5's identity calculator (KF:95-99), so Coverage atoms stay unique and T1 checks identity once per entry.

**RULE 12 (case classes; OPEN-6a, 6b, 6c).** (a) A must-abstain case's expected answer is the Coverage atom (RULE 11) with the expected `unknown`, deficiency and cause (HD:217-226, :245: "Coverage atoms are compared by exact set equality"). (b) A typed-unsupported cell (the six relations `imports`, `references`, `calls`, `types`, `reachability`, `unresolved-edge` under `syntax-only`) is answered, never refused, with `unknown`, `language-tier-unsupported`, `capability-missing` (NCM:162; E1:566); its expected atoms are that Coverage atom alone, subject = its coordinate (addendum A4), no fact atom. (c) A NOT-SELECTED cell (`clones-cross-tsjs` under `rust-cargo`, `rust-cargo-prepared`, `syntax-only`) is refused as a request (NE:3539; NCM:933; E1:567): its expected atoms are none. (d) Positive and negative cases follow RULES 1 to 11 without change. Basis: NEW for the atom forms (addendum A1, A4); the cited lines for the answers.

**RULE 13 (Coverage completed at freeze; addendum A4).** The universe fields of a Coverage atom can be written only once the lane's closures are admitted and pinned (KF:96-99). Until then the case is unfinished; no guessed or placeholder value enters a frozen case (KF:99), and a cell whose closures are not yet admitted is held out of the lane (KF:98). The same holds for the six typed-unsupported cells of K2c, whose universe is written by the calculator at freeze.

**RULE 14 (snapshot root; OPEN-8).** The snapshot root of a T1 case is the fixture directory `tests/qualification/fixtures/<laneId>/<fixture>/` as copied to the runner's isolated root (KF:32 item (f), :110); every path in an atom (subject, `path`, `manifestPath`, anchors, NORM subjects, member-id preimages) is relative to it, in the canonical form RPS:543 gives (relative, slash separators, no empty, `.` or `..` segment, NFC). A TypeScript fixture holds exactly one `package.json` at that root (KF:61). Basis: NEW (intended rule 9) on the cited lines.

**RULE 15 (scope; decision item 1, addendum A1).** v1 covers: all of K2c (syntax-only, whose subjects NORM spells); and, for K2a and K2b only, the inventory capability's three relations (`file`, `package`, `vcs-change`) and `clones-fact`. Everything else of K2a and K2b is HELD (section 6): the providers' syntax facts, the six semantic relations, and `clones-near` and `clones-cross-tsjs` in the TS and Rust modes, whose subjects and member ids are opaque.

**RULE 16 (uniqueness and order; intended rule 10, decision item 4).** The expected list of a cell is unique, and stored sorted by canonical atom bytes (the gate sorts it itself, VAL:27, so sorting is a storage convention; uniqueness is the gate's need, VAL:25 and section 1 item 2). K2-1's case-set check, which this record leaves unwritten (KF:116 lists K2-1's scope and does not name it), refuses a duplicate at freeze. For each relation section 5 shows why two distinct facts cannot give one atom; where they could (literals with equal text), RULE 8 puts the anchor in the atom.

**RULE 17 (versioning; intended rule 11).** Each lane freeze pins the normalizer version its cases used, through its case set: every case's `provenance` (HD:264) names "ONV1 v1" and the rules it used, and the case set's bytes are pinned by `caseSetDigest` (KF:18); no new pin is added (NEW). A later revision of this record does not void a frozen lane. Only a rule found wrong forces the supersede of KF:34 (a `supersede` of the old `lane-freeze` and a new one after a new review).

**RULE 18 (authority and status clashes; OPEN-9; decision item 6).** This record rests on the texts the product contracts name as current, though some carry a status line that disagrees; each clash, cited as found: E1:3 says r5 accepted and E1:24 and E1:65 say SYN-NS was accepted and bound, while E1:7 carries "Draft r5 (round 2), not accepted" and `syntax-e/syn-ns/README.md:3` carries "Draft r2, PROPOSED, not accepted"; NCM:4 has `"status": "PROPOSED"` while AQ:227-228 names `native-capability-matrix.v2.json` "the current native matrix"; RPS:8 calls its relation registry "Normative" but the file has no status line of its own, and IE:248 and IE:673 name it; KF:3 carried no acceptance note (the lead's note is added with this record's design integration). r1's statement that RPS carries no status line is corrected by RPS:8.

## 5. The per-relation table (v1 scope)

Kind is `fact:<relation@rung>` unless stated. "Lanes": K2c = `syntax-only`; K2a, K2b = the TS/JS and Rust modes. "Why unique": why two distinct facts cannot give the same atom; the general argument is that the facts of a relation at one coordinate are distinct only in payload or anchors, so a relation with no anchors (`inventory`, IE:1006) differs in payload, and one with anchors needs the row's own reason.

| Row (coordinate) | Lanes | Subject | Value (payload; RPS line) | Why two facts cannot give one atom |
|---|---|---|---|---|
| `file@enumerated` | K2a K2b K2c | `path` | `{"byteLength","contentSha256","path"}` (RPS:674) | One fact per inventoried path (NE:352-358), and a path is in the subject. |
| `package@manifest-declared` | K2a K2b K2c | `manifestPath` | `{"manifestPath","packageName","packageVersion"}` (RPS:766) | A manifest declares one package, so facts differ in `manifestPath`; the subject is the path because two manifests may share a name (NEW). |
| `vcs-change@vcs-reported` | K2a K2b K2c | none: Coverage atom only (RULE 2) | none | No fact atom exists. |
| `declares@syntactic` | K2c | `declared` (NORM subject) | `{"container","declarationKind","declared"}` (RPS:639) | `declared` ends in `tag:name@ordinal`; the ordinal counts earlier same-tag, same-name segments under one parent, so no two declarations share `declared` (NORM `#/subjects/law`). |
| `literal@syntactic` | K2c | `owner` (NORM subject) | `{"anchor","literalKind","owner","valueText"}` (RPS:737, plus `anchor` by RULE 8) | Equal literals in one owner share owner, kind and text; two literal nodes never share a byte span, so the anchor separates them (NORM `#/literals/law`). |
| `control-flow@syntactic` | K2c | `from` (NORM subject) | `{"edgeKind","from","to"}` (RPS:609) | Edges are a set: a repeated edge is one candidate (NORM `#/controlFlow/law`), and `from`, `to` and `edgeKind` are all in the atom. |
| `clones@normalized-body-hash` (clones-fact) | K2a K2b K2c | path of the group's first member | `{"members","normalisationLevel"}` (RULE 9) | Groups at one level are disjoint (a body has one identity at a level), so two groups differ in their members; the same members at another level differ in `normalisationLevel`. |
| cell `clones-near`, group (kind `candidate:clones-near`) | K2c | the group's first member id | the group record (RULE 10) | Groups are disjoint connected components, so one body id is in at most one group (E1:641); members differ. |
| cell `clones-near`, envelope (kind `candidate:clones-near`) | K2c | `clones-near` | `{"deficiency","nativeCause","state"}` (RULE 10) | One retained envelope per binding (E1:616-624), and its subject cannot equal a group subject (`sb1:` prefix). |
| Coverage, each supported coordinate above except near (kind `coverage:<coordinate>`) | K2a K2b K2c | the coordinate | `{"coverage","deficiency","nativeCause","sourceUniverse","targetUniverse"}` (RULE 11) | One atom per entry; entries of one coordinate differ in their key, whose universe fields are in the value (gap G5 for the rest of the key). |
| Coverage, the six typed-unsupported coordinates (`imports@resolved-target`, `references@resolved-binding`, `calls@resolved-callee`, `types@checked`, `reachability@from-resolved-calls`, `unresolved-edge@observed`) | K2c | the coordinate | as above, with the answer of RULE 12 (b) | Six distinct coordinates, so six distinct kinds and subjects; one entry each. |

Not-selected cells (RULE 12 (c)) have no row: no atoms.

## 6. HELD: rows outside v1 (one line each; decision item 1)

K2a and K2b, provider syntax facts (E1:587):
- `declares@syntactic`: the provider's subjects are opaque; HELD.
- `literal@syntactic`: as above.
- `control-flow@syntactic`: as above.

K2a and K2b, semantic relations, with opaque `symbol` subjects (NE:507-509):
- `imports@resolved-target` (both rungs, `syntactic-specifier` and `resolved-target`).
- `references@resolved-binding` (both rungs).
- `calls@resolved-callee` (both rungs).
- `types@checked` (both rungs, `annotated` and `checked`).
- `reachability@from-resolved-calls`.
- `unresolved-edge@observed`.

K2a and K2b, candidate-only capabilities (members are opaque ids, NE:2624):
- `clones-near` in the TS and Rust modes.
- `clones-cross-tsjs` (K2a only; its cells in K2b and K2c are not-selected and have no atoms).

That is 11 HELD rows. Each stays open until the opaque-subject spelling is decided (OPEN-12). The Coverage atoms of these coordinates in K2a and K2b are held with them.

## 7. Known gaps of v1 (decision items 3 and 7; stated plainly)

- **G1. No identity strings in fact atoms.** No `bodyIdentity`, group digest, `normalisationVersion`, universe, closure or payload digest in a fact atom. T1 therefore does not check that a producer minted the right identity for a right fact. The only identity string checked is the Coverage atom's universe pair.
- **G2. No tokenizer-made digests.** At normalisation levels L1 to L3 a body identity needs the level's token stream (RPS:557), which the hash-only calculator of KF:97 is not. Clones-fact groups are written by hand from the level specifications and checked by member spans only; a producer that groups right but hashes wrong is not caught here. A producer that groups wrong is.
- **G3. Held rows** (section 6): the providers' syntax facts, the six semantic relations and the TS/Rust near and cross candidates have no v1 atoms; K2a and K2b cells that need them wait for a later revision.
- **G4. The exit is not fixed** (OPEN-7a, OPEN-7b): a cell's expected exit cannot be written until the lead settles it, and no lane can freeze before.
- **G5. Coverage is partly checked.** The atom holds `coverage`, `deficiency`, `nativeCause` and the universe pair. It omits `subjectScopeCommitment`, `closedWorld`, `confidenceMillionths`, `derivationKinds`, `examinedUniverse` and `resolutionCompleteness`. Two entries of one coordinate that differ only in `subjectScopeCommitment` give equal atoms; the duplicate check then refuses the case and the case is held and reported.
- **G6. Facts are partly checked.** Fact-level fields (RULE 6), anchors other than a literal's and a clone member's, and the near envelope's `examinedPaths` are not in any atom.
- **G7. Representations.** `valueText` of a literal is a representation (NORM `#/literals/law`); two literals that differ only past its normalization are told apart by the anchor, not by the text.

## 8. Worked example of the byte form only (hand-written, no producer output)

A made-up source file `x.ts` holding the single line `let a = "hé";` (the letter `é` is two bytes in UTF-8). Its string literal spans bytes 8 to 13 (half-open). One made-up fact atom for it, by RULE 3 to RULE 8, has kind `fact:literal@syntactic` and subject `syntax:x.ts#` (the file subject, the literal being in no container). Its value text, in canonical JSON, is:

    {"anchor":{"endByte":13,"path":"x.ts","startByte":8},"literalKind":"string","owner":"syntax:x.ts#","valueText":"\"hé\""}

(`é` is written unescaped; the quote characters inside `valueText` are escaped). The atom's canonical bytes, used for the sort and the duplicate check (VAL:24), escape that text a second time, so a quote inside `valueText` appears as `\\\"`:

    {"kind":"fact:literal@syntactic","subject":"syntax:x.ts#","value":"{\"anchor\":{\"endByte\":13,\"path\":\"x.ts\",\"startByte\":8},\"literalKind\":\"string\",\"owner\":\"syntax:x.ts#\",\"valueText\":\"\\\"hé\\\"\"}"}

Sorting is bytewise on these atom bytes, not field by field: the closing quote (0x22) of `kind` takes part, so a kind `a!` sorts before a kind `a` (0x21 is below 0x22). Keys sort `kind`, `subject`, `value`, so `kind` decides first, except where one kind is a byte-prefix of another. No v1 kind is a prefix of another. The gate sorts the oracle list itself (VAL:27) but needs the report sorted (VAL:25).

## 9. What stays OPEN, and its owner

- **OPEN-7a. The measured process.** Which process's exit the harness measures: the product command of a cell's request, or the provider worker. No text says (AQ:210-212 only says the harness "observes exit/EOF"). Owner: a lead panel decision, before the first K2 lane freeze (addendum A6).
- **OPEN-7b. The exit per case class**, positive, negative, must-abstain, answered typed-unsupported and not-selected alike. The only exit vocabulary in allowed text is the D9 table (success 0, policy-failed 1, request-rejected 2, indeterminate 3, operational-failed 4, interrupted 130, WS:1355-1356; "exit code derives from class by the fixed table only", WS:238), and a NOT-SELECTED request is `request-rejected` (2) with the public detail `REQUEST.UNSATISFIABLE` (NE:3539; alias `PROVIDER.NOT_SELECTED`, NE:3703-3708); NE:3543 says exit 0 is never used for those fault rows. These lines do not decide the cell's exit, so even not-selected stays open. `exitStatus` is an integer 0 to 255 (SCH:133-137), compared by equality (VAL:27). Owed before any lane freeze: an accepted text that names the measured process and the exit per case class. Authoring may start without it (decision item 5; addendum A6).
- **OPEN-12. The spelling of an opaque subject** in an atom (for example by its anchor), for the HELD rows of section 6. Owner: a lead panel decision before K2a and K2b authoring of those rows (decision item 1; addendum A6).

## 10. The companion `normalizer.v1.json`

Not written (r1's OPEN-11). The rules of sections 4 and 5 are exact for the in-scope rows, but a machine-readable file would have to carry the three points this record's author chose beyond the decision (the group atoms' subjects, the reading of the Coverage entry's universe fields, the `members` order) before the reviewer has judged them, and blanks for the exit and the opaque subjects. A JSON written now would be a second copy that drifts. The lead may ask for it after the design integration, when K1c's normalizer program needs a machine form.

## 11. What this record does not do

It does not decide acceptance, bind itself, or pin any text's bytes. It does not answer the fixture question of the TypeScript `number` literal (out of scope). It reads no producer output and no test's expected values. It leaves K1c's harness normalizer and K2-1's case-set check unwritten. It binds no lane: K2c's freeze still waits on the grammar bundle's admission (KF:117).

## 12. Reads and exclusions

This revision's author read: the lead's decision and its intended-choice list; r1 whole; `harness/k2-freeze-r1/README.md` lines 12-120; the lines cited above in AQ, IE, NE, WS, E1, HD, AQP, SCH, VAL, CAN, RPS, IDS, NCM and NES; NORM's keys `subjects`, `declares`, `literals`, `controlFlow`, `near` and `conventions` (by a script that printed those keys only). It searched the directories the brief names, with the standard exclusions. Spans excluded as possible producer output or generated examples: the native case corpus file, the completion records outside the allowed folders, the K2c candidate archives (not opened), and any line of a probe, receipt or run record.
