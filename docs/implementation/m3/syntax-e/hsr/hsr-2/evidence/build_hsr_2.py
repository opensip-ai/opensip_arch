"""Build HSR-2, the identity contract successor that restates the closed table of historical schema
readers (law HSR r3, a delta of law HSR r2), with its PASSAGES.md.

Usage: build_hsr_2.py [--arch PATH] [--arch-rev REV] [--product PATH] [--rev REV] [--check]
- PATH after --arch is the architecture repository (default /Users/sb/code/opensip-ai/opensip_arch) and
  REV after --arch-rev (default b08c2e2a) the commit read from it. Every architecture file is read with
  read-only `git show REV:path`, never from the working tree.
- PATH after --product is the product repository (default /Users/sb/code/opensip-ai/opensip) and REV after
  --rev (default f90b2690) the commit whose design-lock.json and sources are read, also with `git show`.
- Without --check the two generated files are written next to this script's folder (successor.json and
  PASSAGES.md). With --check nothing is written: each generated file is rebuilt in memory and compared with
  the bytes on disk.

Deterministic: two runs give identical bytes. Run with python3 -I -B. It needs the hand-written README.md and
the two other evidence scripts to exist, because the record pins them as candidates.

The form (README, "Why this form"):
- HSR-2 has three passage supersessions and no passage overrides. Each names the tail of its passage in VD2's
  sense (VD2 rule, checks 2 to 5) and takes its `before` from that entry's `after`, never from the raw parent.
- (1) identity-and-evidence line 808: the tail is HSR-1's override, the root of that passage's chain.
- (2) identity-and-evidence line 214 and (3) the identity schema copy's `/x-opensip-evaluator-profile/majorLaw`:
  the tail of each is CAP2's supersession of an earlier link (CAP2 is the last record in the lock that names
  either passage).
- Every digest, length and path of the table comes from a file read with `git show`; the text is written here.
"""
import difflib, hashlib, json, re, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
args = list(sys.argv[1:])


def opt(name, default):
    if name in args:
        i = args.index(name)
        value = args[i + 1]
        del args[i:i + 2]
        return value
    return default


ARCH = opt('--arch', '/Users/sb/code/opensip-ai/opensip_arch')
AREV = opt('--arch-rev', 'b08c2e2a')
PROD = opt('--product', '/Users/sb/code/opensip-ai/opensip')
PREV = opt('--rev', 'f90b2690')
CHECK = '--check' in args
M = 'docs/implementation/m3/syntax-e/hsr/'
DD = M + 'hsr-2/'

IE = 'docs/v2/contracts/product-v1/identity-and-evidence.md'
IDS = 'docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json'
HSR1 = 'docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json'
CAP2 = 'docs/implementation/fallow-expansion/capacity-r2/successor.json'
MAJOR = '/x-opensip-evaluator-profile/majorLaw'
KEYS = {'bytes', 'path', 'sha256'}


def git_show(repo, rev, path):
    return subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (rev, path)], check=True,
                          capture_output=True).stdout


def arch(path):
    return git_show(ARCH, AREV, path)


def prod(path):
    return git_show(PROD, PREV, path)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin_bytes(path, raw):
    return {'path': path, 'bytes': len(raw), 'sha256': sha(raw)}


def pin_of(row):
    return {'path': row['path'], 'bytes': row['bytes'], 'sha256': row['sha256']}


def read_pinned(row):
    raw = arch(row['path'])
    assert pin_bytes(row['path'], raw) == pin_of(row), row['path']
    return raw


def selector_key(selector):
    return json.dumps(selector, sort_keys=True)


def resolve(doc, pointer):
    for token in pointer[1:].split('/'):
        doc = doc[token.replace('~1', '/').replace('~0', '~')]
    return doc


def edit(before, pairs):
    """Apply exact, single-occurrence replacements, in order."""
    text = before
    for old, new in pairs:
        assert text.count(old) == 1, old[:100]
        text = text.replace(old, new)
    assert text != before
    return text


def refs(doc):
    out = set()
    if isinstance(doc, dict):
        for k, v in doc.items():
            if k == '$ref' and isinstance(v, str):
                out.add(v)
            out |= refs(v)
    elif isinstance(doc, list):
        for v in doc:
            out |= refs(v)
    return out


# --- The lock at PREV: accepted paths, the bound chain of each passage. -----------------------------
lock = json.loads(prod('design-lock.json'))
accepted, chains, records = {}, {}, {}
for key in ('sourceManifest', 'applicationManifest'):
    for row in json.loads(read_pinned(lock['approvals'][key]))['files']:
        accepted[row['path']] = pin_of(row)
for index, binding in enumerate(lock['contractSuccessors']):
    rec_pin = pin_of(binding['record'])
    record = json.loads(read_pinned(rec_pin))
    records[rec_pin['path']] = (index, rec_pin, record)
    accepted[rec_pin['path']] = rec_pin
    for row in record['candidates']:
        accepted[row['path']] = pin_of(row)
    for entry in record.get('passageOverrides', []) + record.get('passageSupersessions', []):
        kind = 'supersession' if 'supersedes' in entry else 'override'
        chains.setdefault((entry['parent']['path'], selector_key(entry['selector'])), []).append(
            (index, rec_pin, kind, entry))
CONTRACT_SUCCESSORS = len(lock['contractSuccessors'])
inventory_paths = {b['candidate']['path'] for b in lock['inventorySuccessors']} | {
    lock['inventorySuccessors'][0]['parent']['path']}
SUPERSESSIONS = sum(1 for _, _, r in records.values() for e in r.get('passageSupersessions', [])
                    if e['parent']['path'] not in inventory_paths)  # contract passage supersessions only (VD2)
assert records[HSR1][0] == 101 and records[CAP2][0] == 102, (records[HSR1][0], records[CAP2][0])

# The IDS parent named by law HSR r3 section 3 (3). The filter selects the candidates whose path ends in
# /design/foundation/identity-schemas.v3.json and takes the last of them. The capacity successor's own complete
# copy (under capacity-r2/schemas/) is not selected: it is later than this parent (the capacity successor is
# bound after SYN-1F) and bound before HSR-2, and the capacity successor selects it as an effective schema source
# for its numeric maxima, but the chain of the `majorLaw` passage is keyed on the parent path that the law names,
# where HSR-1 overrode it and the capacity successor itself superseded it.
copies = [row['path'] for _, _, rec in records.values() for row in rec['candidates']
          if row['path'].endswith('/design/foundation/identity-schemas.v3.json')]
assert copies[-1] == IDS, ('the last candidate whose path ends in /design/foundation/identity-schemas.v3.json'
                           ' is not the parent named by law HSR r3 section 3 (3)', copies)

ie_pin, ids_pin = accepted[IE], accepted[IDS]
ids_doc = json.loads(read_pinned(ids_pin))
registry_documents = set()
for body in ids_doc['x-opensip-payload-registry']['classes'].values():
    if 'document' in body:
        registry_documents.add(body['document'])
    for row in body.get('rows', {}).values():
        registry_documents.add(row['document'])
# Both parents are the same pins in HSR-1's and CAP2's records (CAP2 has other parents too).
for rec_path in (HSR1, CAP2):
    held = {p['path']: pin_of(p) for p in records[rec_path][2]['parents']}
    assert held[IE] == ie_pin and held[IDS] == ids_pin, rec_path

# --- The table's documents, read from accepted copies. -----------------------------------------------
OWNER = 'docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/'
ROWS = [  # (row, registry document, $id, accepted copy, current product source, retired-by cell)
    ('H1', 'native/native-evidence.schemas.v2.json', 'urn:opensip:product-v1:native:evidence-schemas:v2',
     OWNER + 'native-v2.schema.json', 'schemas/sources/native-v2.schema.json',
     "the successor that next changes this document's bytes (planned: the accepted rebase of SYN-1's native copy"
     " onto main's bytes, owed before E2s, applied by E2s)"),
    ('H2', 'foundation/enumeration-plan.schema.v1.json', 'opensip.product.enumeration-plan.1',
     'docs/implementation/m2/admission-runtime-selection-v1/schemas/sources/enumeration-plan-v1.schema.json',
     'schemas/sources/enumeration-plan-v1.schema.json',
     "the successor that next changes this document's bytes (planned: SYN-1F's enumeration-plan copy,"
     " `docs/implementation/m3/syntax-e/syn-1f/materialization-map.json` lines 7-16, applied by E2s)"),
]
WITHDRAWN_ROWS = [  # (row, registry document (the key), accepted copy, why no identity reader, Document cell's tail)
    ('W1', 'native/native-evidence.schemas.v2.json',
     'docs/implementation/m1/source-selection-v2/schemas/sources/native.v2.schema.json',
     'retired by 2fbb75c1, not SYN-1; 13 legacy corpora carry it and no code replays them', ''),
    ('W2', 'native/native-evidence.schemas.v2.json',
     'docs/implementation/m3/native-publication/native-common-materialization-r1/sources/native-v2.schema.json',
     'interim; 13 `.current` corpora carry it; main refuses them', ''),
    ('W3', 'foundation/relation-payload-schemas.v2.json',
     'docs/implementation/m2/admission-runtime-selection-v1/schemas/sources/relation-payload-v2.schema.json',
     "identity's relation document moved to `{relation_now}...` at a62fbd7c, retiring this digest there; no"
     " replayed record needs identity to read it; E2s does not touch the document. NOT retired from the"
     " product (see W3 against the live provider-protocol use, below)", ', IDENTITY registry only'),
]
RELATION_NOW = OWNER + 'relation-payload-v2.schema.json'

table, withdrawn = [], []
for name, document, schema_id, copy_path, product_source, retired in ROWS:
    assert document in registry_documents, document
    raw = read_pinned(accepted[copy_path])
    doc = json.loads(raw)
    assert doc['$id'] == schema_id, (name, doc.get('$id'))
    assert all(r.startswith('#') for r in refs(doc)), (name, 'external reference')
    assert prod(product_source) == raw, (name, 'product source differs from the copy: the row is not dormant')
    table.append({'row': name, 'document': document, 'schemaId': schema_id, 'sha256': sha(raw), 'bytes': len(raw),
                  'copy': copy_path, 'retired': retired})
relation_now = sha(read_pinned(accepted[RELATION_NOW]))[:8]
assert prod('schemas/sources/relation-payload-v2.schema.json') == arch(RELATION_NOW)
for name, document, copy_path, why, cell_tail in WITHDRAWN_ROWS:
    assert document in registry_documents, document
    raw = read_pinned(accepted[copy_path])
    # `document` is the registry key; `cell` is what the table shows in its Document column.
    withdrawn.append({'row': name, 'document': document, 'cell': '`%s`%s' % (document, cell_tail),
                      'sha256': sha(raw), 'bytes': len(raw), 'copy': copy_path,
                      'why': why.replace('{relation_now}', relation_now)})
digests = [t['sha256'] for t in table] + [w['sha256'] for w in withdrawn]
assert len(set(digests)) == len(digests)
ALLOWED = set(digests)

# --- The new text of IE:808. ---------------------------------------------------------------------------


def table_lines():
    out = ['| Row | Document | `$id` | sha256 | Bytes | Accepted architecture copy | Retired by |',
           '|---|---|---|---|---|---|---|']
    for t in table:
        out.append('| %s | `%s` | `%s` | `%s` | %d | `%s` | %s |' % (
            t['row'], t['document'], t['schemaId'], t['sha256'], t['bytes'], t['copy'], t['retired']))
    return out


def withdrawn_lines():
    out = ['| Row | Document | sha256 | Bytes | Why no identity reader |', '|---|---|---|---|---|']
    for w in withdrawn:
        out.append('| %s | %s | `%s` | %d | %s |' % (w['row'], w['cell'], w['sha256'], w['bytes'], w['why']))
    return out


WITHDRAWN_TEXT = (
    '**Withdrawn digests (closed).** A payload-registry digest that was selected in the product and retired'
    ' without a row has no reader **in the identity registry**. A retained record carrying one refuses as'
    ' `PayloadSchemaDocument` (`crates/identity/src/closure.rs`:528-536 through `registered_record_shape`, and'
    ' :1172-1173, as main does today). Its schema blob refuses by two paths: through `registered_schema_blob` as'
    ' `UnregisteredSchemaDocument` (`crates/identity/src/closure.rs`:1446-1475), and through `record_schema` as'
    ' `SourceBytes` (`crates/identity/src/schema_registry.rs`:773-789). Product citations in this subsection are'
    ' read at the product commit f90b2690, unless another commit is named; "main" and "today" mean that commit.')

DORMANT_TEXT = ('Both rows are DORMANT today: each digest is still its document\'s current digest.'
                ' The "Retired by" cell is read by no code.')

FENCE_TEXT = (
    '**Release fence.** A digest may be withdrawn only if no build ever wrote a Run carrying it outside a test\'s'
    ' own scratch store, and no minting boundary for it exists. For W1, W2 and W3 alike: (a) the one binary that'
    ' takes a user command refuses analysis in every version of its parser: `apps/cli/src/arguments.rs` at'
    ' 436d615e:96 (its first version), at 84a8bfd7 (its only later change; the line was not read) and at'
    ' main:103-104; (b) `apps/launch/src/main.rs`:1-18 applies a sandbox profile and `execve`s a provider; the'
    ' generator `tools/contracts/src/main.rs` and the provider binaries `opensip-rust-provider` and'
    ' `opensip-rust-sidecar` (`providers/rust/Cargo.toml`:22-30) were not read for a Run write, but no `.rs` file'
    ' under `apps`, `providers` or `tools` names `prepare_commit`, `run_with(` or `admit_coverage_result` except'
    ' the provider\'s test files `wire/tests_g1a.rs` and `wire/tests_rciw.rs` (a file-name search); (c) no'
    ' minting boundary is reachable: `apps/cli/src/arguments.rs`:103-104 refuses default analysis and :106-108'
    ' any other unknown word; `admit_coverage_result_v3` appears in no product Rust source (only generated'
    ' contract text, `crates/contracts/src/generated/evidence.rs`:37827, :37845, and registry and schema text);'
    ' the host\'s `run_with` is "unreachable from production... Nothing outside the tests calls `run_with`"'
    ' (`crates/host/src/durable_run.rs`:4-7), and the host sites that build a record naming a schema digest are'
    ' inside that path (`crates/host/src/fact_admission/views.rs`:428-438;'
    ' `crates/host/src/fact_admission/candidates.rs`:326); (d) test builds did write synthetic Runs from a corpus'
    ' that carries e5834d37 (5 places) and 53380a24 (6 places), `journal-seal-cases.json` at `b999ae34`'
    ' (`crates/storage/src/crash_matrix_support/run_candidate.rs`:1-20, :30;'
    ' `crates/storage/src/commit_tests.rs`:2-3), but into a per-test scratch store that the test removes'
    ' (`commit_tests.rs`:67, :207, :252, all at `b999ae34`). Selection windows from `git log` of each file: W1'
    ' 436d615e to 2fbb75c1, W2 2fbb75c1 to a62fbd7c, W3 436d615e to a62fbd7c (identity\'s source).')

W3_TEXT = (
    '**W3 against the live provider-protocol use.** The provider code reads `53380a24...` only as a verified'
    ' source (`crates/components/src/provider_protocol/rust3/receive.rs`,'
    ' `crates/components/src/provider_protocol/ts2.rs` and'
    ' `crates/components/src/provider_protocol/rust3/send/domain.rs` refuse unless its sha256 equals the carriers'
    ' pin `relationRegistry2` (`schemas/wire/native-carriers-v1.json`:91-94), then read relation rows: `ladder`,'
    ' `schemaId`, `schemaVersion`); `crates/host/src/analysis/launch/rust.rs`:283 takes `.len()`;'
    ' `crates/components/src/provider_protocol/rust3/census.rs`:11 includes it (not read further). None of them'
    ' writes a record or a store or stamps a `payloadSchemaDigest`, and the host\'s builders stamp identity\'s copy'
    ' (`%s...`). So the fence holds for W3 today. It fails, and W3 needs a row, on the day a build that writes a'
    ' Run outside a test\'s scratch store stamps relation records with the provider\'s digest.' % relation_now)

EXTENSION_RULE = (
    'A successor that changes a payload-registry document\'s selected bytes treats the digest it retires in one'
    ' of three ways. (i) The digest already has a dormant row: no row is added; the code unit moves the current'
    ' pin, the row becomes active, and the table text does not change (a successor that names a retirer other'
    ' than the cell\'s planned one restates that cell and nothing else). (ii) A digest a record needs, with no'
    ' row: one new row. (iii) A digest no record needs: one withdrawn row with its reason, the files that carry'
    ' it and the fence evidence above (once any build can write a Run outside a test\'s scratch store, the digest'
    ' gets a row and is never withdrawn). No row is ever re-pointed. A successor that changes how patterns are'
    ' matched states which profile the retired bytes keep.'
    ' A digest leaves the readable set only by a successor that names it in the withdrawn list with its reason'
    ' and fence evidence; never silently.')

HEAD_OLD = '### Historical schema readers (contract successor HSR-1, 2026-10-04)'
HEAD_NEW = HEAD_OLD + '; table restated by contract successor HSR-2'
EXT_OLD = (
    'A successor that changes the selected bytes of a document named by the payload registry adds exactly one row'
    ' for that document: the digest it retires, its bytes, its accepted architecture copy and the successor\'s'
    ' name. No row is ever removed or edited, and nothing else adds one.')

# --- Entry 1: HSR-1's IE:808 override, the root of that passage's chain. ----------------------------
chain808 = chains[(IE, selector_key({'line': 808}))]
assert [(c[1]['path'], c[2]) for c in chain808] == [(HSR1, 'override')], chain808
_, hsr1_pin, _, target808 = chain808[0]
assert target808['parent'] == ie_pin and target808['selector'] == {'line': 808}
before808 = target808['after']
lines808 = before808.split('\n')
at = [i for i, line in enumerate(lines808) if line.startswith('| Row | Document |')]
assert len(at) == 1
i = at[0]
assert lines808[i + 1].startswith('|---') and lines808[i + 2].startswith('| H1 |') \
    and lines808[i + 3].startswith('| H2 |') and lines808[i + 4] == '', lines808[i:i + 5]
new_block = (table_lines() + ['', DORMANT_TEXT, '', WITHDRAWN_TEXT, ''] + withdrawn_lines() + ['', FENCE_TEXT, '', W3_TEXT])
after808 = '\n'.join(lines808[:i] + new_block + lines808[i + 4:])
after808 = edit(after808, [(HEAD_OLD, HEAD_NEW), (EXT_OLD, EXTENSION_RULE)])


def tail(key, expected_record):
    chain = chains[key]
    index, rec_pin, kind, entry = chain[-1]
    assert rec_pin['path'] == expected_record and kind == 'supersession', (key, rec_pin['path'], kind)
    assert index == records[expected_record][0] and len(chain) >= 2
    return rec_pin, entry


# --- Entries 2 and 3: CAP2's supersessions of IE:214 and of the IDS major law string. -----------------
rec214, target214 = tail((IE, selector_key({'line': 214})), CAP2)
recmaj, targetmaj = tail((IDS, selector_key({'jsonPointer': MAJOR})), CAP2)
assert target214['parent'] == ie_pin and targetmaj['parent'] == ids_pin
before214, beforemaj = target214['after'], targetmaj['after']
OLD214_A = ('Their earlier selected bytes stay readable as historical schema readers (HSR-1, at the end of the'
            ' payload registry section below).')
NEW214_A = ('Their earlier selected bytes stay readable only for digests that have a row of the closed table of'
            ' historical schema readers (contract successors HSR-1 and HSR-2, at the end of the payload registry'
            ' section below); a digest withdrawn there is refused.')
OLD214_B = ('A later reviewed exception that changes the bytes of a document a retained record names by digest adds'
            ' exactly one historical schema reader for that document, by its own successor.')
NEW214_B = ('A later reviewed exception that changes the bytes of a document a retained record names by digest, by'
            ' its own successor, treats the digest it retires in one of three ways under the extension rule of the'
            ' table of historical schema readers (contract successor HSR-2, at the end of the payload registry'
            ' section below): a digest that already has a dormant row adds no row, a digest a retained record needs'
            ' and that has no row adds one row, and a digest no retained record needs is withdrawn by one withdrawn'
            ' row with its reason and fence evidence.')
OLDMAJ = ('Retained records that name the earlier native evidence or enumeration plan schema bytes by digest are'
          ' read by HSR-1\'s historical schema readers and keep their identifiers.')
NEWMAJ = ('Retained records that name the earlier native evidence or enumeration plan schema bytes by digest are'
          ' read by the historical schema readers of the closed table (contract successors HSR-1 and HSR-2) only'
          ' for the digests that have a row there, and keep their identifiers; a digest withdrawn there has no'
          ' reader.')
after214 = edit(before214, [(OLD214_A, NEW214_A), (OLD214_B, NEW214_B)])
aftermaj = edit(beforemaj, [(OLDMAJ, NEWMAJ)])


def supersession(parent, selector, before, after, target_record, target):
    return {'parent': parent, 'selector': selector, 'before': before, 'after': after,
            'supersedes': {'record': target_record, 'parent': target['parent'], 'selector': target['selector']}}


supersessions = [
    supersession(ie_pin, {'line': 808}, before808, after808, hsr1_pin, target808),
    supersession(ie_pin, {'line': 214}, before214, after214, rec214, target214),
    supersession(ids_pin, {'jsonPointer': MAJOR}, beforemaj, aftermaj, recmaj, targetmaj),
]
for entry in supersessions:
    assert entry['after'].count('—') == entry['before'].count('—'), 'em dash added'
    assert entry['after'] != entry['before']
    found = set(re.findall(r'[0-9a-f]{64}', entry['after']))
    assert found <= ALLOWED, found - ALLOWED
assert set(re.findall(r'[0-9a-f]{64}', after808)) == ALLOWED
assert not re.findall(r'[0-9a-f]{64}', after214 + aftermaj)
assert ie_pin['bytes'] and len(arch(IE).decode('utf-8').splitlines()) >= 808
assert arch(IE).decode('utf-8').splitlines()[807] == 'policy over that extent.'

# --- PASSAGES.md. ---------------------------------------------------------------------------------------


def selector_text(selector):
    return 'line %d' % selector['line'] if 'line' in selector else 'pointer `%s`' % selector['jsonPointer']


def fence(text):
    return '~~~text\n' + text + '\n~~~\n'


def changes(before, after):
    """Word-level changes, so that each fragment reads as text."""
    a, b = re.findall(r'\S+|\s+', before), re.findall(r'\S+|\s+', after)
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != 'equal':
            out.append('- %s: `%s` to `%s`' % (tag, ''.join(a[i1:i2]).strip().replace('`', "'") or '(nothing)',
                                                ''.join(b[j1:j2]).strip().replace('`', "'") or '(nothing)'))
    return '\n'.join(out) + '\n'


def pin_text(pin):
    return '`%s` (%d bytes, `%s`)' % (pin['path'], pin['bytes'], pin['sha256'])


NAMES = {HSR1: 'HSR-1', CAP2: 'CAP2'}
SOURCES = ['HSR-1\'s override of identity-and-evidence line 808, the root of that passage\'s chain',
           'CAP2\'s supersession of identity-and-evidence line 214, the tail of that passage\'s chain',
           'CAP2\'s supersession of the identity schema copy\'s major law string, the tail of that passage\'s chain']
parts = ['# HSR-2 passages (generated)\n',
         'Generated by `evidence/build_hsr_2.py` from the same data as `successor.json`; do not edit by hand. Each'
         ' entry gives the parent, the selector, the exact `before` and the candidate `after`, then the word-level'
         ' changes. Product lock: `%s`, %d contract successors, %d contract passage supersessions.\n'
         % (PREV, CONTRACT_SUCCESSORS, SUPERSESSIONS),
         '## Passage supersessions (law VD2)\n',
         'Each `before` is the `after` of the entry that `supersedes` names, never the raw parent text, and the'
         ' record has no passage override.\n']
for n, (entry, source) in enumerate(zip(supersessions, SOURCES), 1):
    named = entry['supersedes']['record']
    parts.append('### %d. `%s` %s (supersedes %s)\n' % (n, entry['parent']['path'], selector_text(entry['selector']),
                                                       NAMES[named['path']]))
    parts.append('Names %s: record %s.\n' % (source, pin_text(named)))
    parts += ['Before:\n', fence(entry['before']), 'After:\n', fence(entry['after']), 'Changes:\n',
              changes(entry['before'], entry['after'])]
parts.append('## The table, verified\n')
parts.append('Each row\'s accepted architecture copy is in the product lock\'s accepted set with exactly these pins.'
             ' Its `$id` is the row\'s, it holds no external reference, and the product\'s current source of the'
             ' same document has exactly its bytes, so both rows are dormant at `%s`.\n' % PREV)
parts.append('| Row | Document | Copy (bytes, sha256) |\n|---|---|---|')
for t in table:
    parts.append('| %s | `%s` | %d, `%s` |' % (t['row'], t['document'], t['bytes'], t['sha256']))
parts.append('\n## The withdrawn rows, verified\n')
parts.append('Each withdrawn digest is the digest of an accepted architecture copy, and its document is a payload'
             ' registry document.\n')
parts.append('| Row | Document | Accepted copy (bytes, sha256) |\n|---|---|---|')
for w in withdrawn:
    parts.append('| %s | `%s` | `%s`, %d, `%s` |' % (w['row'], w['document'], w['copy'], w['bytes'], w['sha256']))
parts.append('')
outputs = {DD + 'PASSAGES.md': '\n'.join(parts).encode()}

# --- The record. ---------------------------------------------------------------------------------------


def current(path):
    return outputs[path] if path in outputs else (D / path[len(DD):]).read_bytes()


HAND = [DD + 'README.md', DD + 'evidence/build_hsr_2.py', DD + 'evidence/check_hsr_2.py',
        DD + 'evidence/verify_scratch.py']
candidates = sorted([pin_bytes(p, current(p)) for p in HAND + [DD + 'PASSAGES.md']], key=lambda r: r['path'])
for row in candidates:
    assert row['path'] not in accepted, 'candidate reuses an accepted path: ' + row['path']
STANDING = (
    'PROPOSED HSR-2 identity contract successor (law HSR r3, a delta of law HSR r2), in law VD2\'s form: it'
    ' restates the closed table of historical schema readers that HSR-1 introduced, for the product\'s main (H1:'
    ' the native evidence schemas at %s..., H2: the enumeration plan schema at %s..., both dormant until the'
    ' successor that next changes their bytes), withdraws three digests with their reasons and a release fence'
    ' (W1 %s..., W2 %s..., W3 %s..., the last for the identity registry only), and replaces the extension rule'
    ' by three cases (a dormant row, a needed digest with no row, an unneeded digest withdrawn). Three contract'
    ' passage supersessions, each naming the tail of its passage by exact record pin: HSR-1\'s override of'
    ' identity-and-evidence line 808 (the table subsection), the capacity successor\'s (FX-CAP-1) supersession of'
    ' line 214 (the reviewed exceptions to the major rule), and its supersession of the evaluator profile major'
    ' law string of the parent on which that passage\'s chain is keyed (HSR-1\'s override, then the capacity'
    ' successor\'s supersession). No passage override, schema shape, kind, domain, recipe,'
    ' registry, refusal code, generated code, inventory or product change. Exact frozen candidate requires actual'
    ' independent review, listing supersededPassages, and root assent.'
    % tuple(d[:8] for d in digests))
record = {
    'schemaVersion': 1,
    'standing': STANDING,
    'parents': sorted([ie_pin, ids_pin], key=lambda r: r['path']),
    'passageOverrides': [],
    'passageSupersessions': supersessions,
    'candidates': candidates,
}
outputs[DD + 'successor.json'] = (json.dumps(record, indent=2, ensure_ascii=False) + '\n').encode()
record_pin = pin_bytes(DD + 'successor.json', outputs[DD + 'successor.json'])

if CHECK:
    stale = [p for p, b in outputs.items() if not (D / p[len(DD):]).exists() or (D / p[len(DD):]).read_bytes() != b]
    print(json.dumps({'check': 'identical' if not stale else 'DIFFERS', 'differs': stale}, indent=1))
    sys.exit(1 if stale else 0)
for path, raw in outputs.items():
    (D / path[len(DD):]).write_bytes(raw)
print(json.dumps({'archRev': AREV, 'rev': PREV, 'contractSuccessors': CONTRACT_SUCCESSORS,
                  'contractPassageSupersessionsBefore': SUPERSESSIONS,
                  'passageSupersessions': len(supersessions), 'passageOverrides': 0,
                  'candidates': len(candidates), 'successor': record_pin,
                  'table': [{k: t[k] for k in ('row', 'document', 'sha256', 'bytes')} for t in table],
                  'withdrawn': [{k: w[k] for k in ('row', 'document', 'sha256', 'bytes')} for w in withdrawn],
                  'supersededPassages': [e['supersedes'] for e in supersessions]}, indent=1))
