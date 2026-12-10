"""Check HSR-2 without writing anything.

Usage: check_hsr_2.py --r3c FILE [--dir FOLDER] [--arch PATH] [--arch-rev REV] [--product PATH] [--rev REV]
- FOLDER is the folder that holds successor.json, PASSAGES.md, README.md and evidence/ (default: the folder
  above this script). The one-character test runs it on a copy.
- Defaults: architecture /Users/sb/code/opensip-ai/opensip_arch at b08c2e2a, product
  /Users/sb/code/opensip-ai/opensip at f90b2690. Every file of either repository is read with read-only
  `git show REV:path`, never from a working tree.
- FILE (required) is the text of law HSR r3, `docs/implementation/m3/syntax-e/hsr/PROPOSAL-r3.md` in the
  architecture repository once accepted, the specification: its section 2 gives the table, the withdrawn list, the release fence and the extension
  rule, and its section 3 the three entries.

It re-derives, independently of build_hsr_2.py (it imports nothing from it):
1. the record's shape: three passage supersessions in order, no passage override, the two parents as
   accepted in the lock, five candidates that are the folder's files;
2. for each entry the chain of its passage through the lock (every bound record, in order): the entry names
   the tail by exact record pin, parent and selector, and `before` equals that tail's `after` byte for byte;
3. each `after`: it must equal the `before` with exactly the changes law HSR r3 lists. For IE:808 the
   expected text is rebuilt from the law's own table (every cell of rows H1, H2, W1, W2, W3, with each
   difference listed in CELL_SUBS), withdrawn list, release fence and extension rule, with every difference
   from the law's words listed in SUBS; for IE:214 and the identity schema's major law
   string, the replaced sentences and their restatements are stated here;
4. the table against files: each copy is in the lock's accepted set with the row's digest and length, its
   `$id`, no external reference, the product's current source of the document is its exact bytes (dormant),
   and the withdrawn digests are accepted copies of registry documents;
5. the README (names each passage and digest, cites no cache file or decision or review id), PASSAGES.md
   (holds every `before` and `after` exactly) and the digests allowed in an `after` text.
Run with python3 -I -B.
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

args = list(sys.argv[1:])


def opt(name, default):
    if name in args:
        i = args.index(name)
        value = args[i + 1]
        del args[i:i + 2]
        return value
    return default


F = Path(opt('--dir', str(Path(__file__).resolve().parents[1])))
ARCH = opt('--arch', '/Users/sb/code/opensip-ai/opensip_arch')
AREV = opt('--arch-rev', 'b08c2e2a')
PROD = opt('--product', '/Users/sb/code/opensip-ai/opensip')
PREV = opt('--rev', 'f90b2690')
_r3c = opt('--r3c', None)
if _r3c is None:
    sys.exit('usage: check_hsr_2.py --r3c FILE (the text of law HSR r3) [--dir FOLDER] ...')
R3C = Path(_r3c)
DD = 'docs/implementation/m3/syntax-e/hsr/hsr-2/'
IE = 'docs/v2/contracts/product-v1/identity-and-evidence.md'
IDS = 'docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json'
HSR1 = 'docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json'
CAP2 = 'docs/implementation/fallow-expansion/capacity-r2/successor.json'
MAJOR = '/x-opensip-evaluator-profile/majorLaw'
report = {}


def show(repo, rev, path):
    return subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (rev, path)], check=True,
                          capture_output=True).stdout


def arch(path):
    return show(ARCH, AREV, path)


def prod(path):
    return show(PROD, PREV, path)


def exists(rev, path):
    return subprocess.run(['git', '-C', PROD, 'cat-file', '-e', '%s:%s' % (rev, path)],
                          capture_output=True).returncode == 0


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, raw):
    return {'path': path, 'bytes': len(raw), 'sha256': sha(raw)}


def key(entry):
    return (entry['parent']['path'], json.dumps(entry['selector'], sort_keys=True))


def pinned(row):
    raw = arch(row['path'])
    assert pin(row['path'], raw) == {k: row[k] for k in ('path', 'bytes', 'sha256')}, row['path']
    return raw


def external_refs(doc):
    if isinstance(doc, dict):
        return any((k == '$ref' and isinstance(v, str) and not v.startswith('#')) or external_refs(v)
                   for k, v in doc.items())
    if isinstance(doc, list):
        return any(external_refs(v) for v in doc)
    return False


def sub_once(text, old, new):
    assert text.count(old) == 1, old[:80]
    return text.replace(old, new)


# --- The lock: every bound record in order, with the chain of each passage. ---------------------------
lock = json.loads(prod('design-lock.json'))
accepted, chain, order = {}, {}, {}
for name in ('sourceManifest', 'applicationManifest'):
    for row in json.loads(pinned(lock['approvals'][name]))['files']:
        accepted[row['path']] = {k: row[k] for k in ('path', 'bytes', 'sha256')}
for n, binding in enumerate(lock['contractSuccessors']):
    rec = json.loads(pinned(binding['record']))
    order[binding['record']['path']] = (n, binding['record'], rec)
    accepted[binding['record']['path']] = binding['record']
    for row in rec['candidates']:
        accepted[row['path']] = row
    for entry in rec.get('passageOverrides', []) + rec.get('passageSupersessions', []):
        chain.setdefault(key(entry), []).append((n, binding['record'], entry))
report['contractSuccessors'] = len(lock['contractSuccessors'])
assert order[HSR1][0] == 101 and order[CAP2][0] == 102

# --- 1. Shape. -------------------------------------------------------------------------------------------
record = json.loads((F / 'successor.json').read_bytes())
assert list(record) == ['schemaVersion', 'standing', 'parents', 'passageOverrides', 'passageSupersessions',
                        'candidates'], list(record)
assert record['schemaVersion'] == 1 and record['passageOverrides'] == []
assert [p['path'] for p in record['parents']] == sorted([IE, IDS])
for p in record['parents']:
    assert pinned(p) and accepted[p['path']] == p, p['path']
ie_pin, ids_pin = accepted[IE], accepted[IDS]
ie_lines = arch(IE).decode('utf-8').splitlines()
ids_doc = json.loads(arch(IDS))
sup = record['passageSupersessions']
assert [e['selector'] for e in sup] == [{'line': 808}, {'line': 214}, {'jsonPointer': MAJOR}]
assert [e['parent'] for e in sup] == [ie_pin, ie_pin, ids_pin]
expected_candidates = ['PASSAGES.md', 'README.md', 'evidence/build_hsr_2.py', 'evidence/check_hsr_2.py',
                       'evidence/verify_scratch.py']
assert [c['path'] for c in record['candidates']] == [DD + n for n in expected_candidates]
for c in record['candidates']:
    assert c['path'] not in accepted, c['path']
    assert pin(c['path'], (F / c['path'][len(DD):]).read_bytes()) == c, c['path']

# --- 2. Chains: the tail, by exact pin, and `before` equal to its `after`. ----------------------------------
tails = {}
for e in sup:
    assert set(e) == {'parent', 'selector', 'before', 'after', 'supersedes'}
    assert list(e['supersedes']) == ['record', 'parent', 'selector']
    steps = chain[key(e)]
    n, rec_pin, tail = steps[-1]
    # The tail is the last bound entry of the passage; nothing later names it.
    assert tail['parent'] == e['parent'] and tail['selector'] == e['selector']
    assert e['supersedes'] == {'record': rec_pin, 'parent': tail['parent'], 'selector': tail['selector']}
    assert e['before'] == tail['after'], e['selector']
    assert e['after'] != e['before']
    tails[json.dumps(e['selector'])] = (n, rec_pin['path'], 'supersedes' in tail, len(steps))
assert tails[json.dumps({'line': 808})] == (101, HSR1, False, 1)  # the root override of its chain
assert tails[json.dumps({'line': 214})][:3] == (102, CAP2, True)
assert tails[json.dumps({'jsonPointer': MAJOR})][1:3] == (CAP2, True)
raw808 = ie_lines[807]
assert raw808 == 'policy over that extent.' and sup[0]['before'] != raw808
assert sup[1]['before'] != ie_lines[213] and sup[2]['before'] != ids_doc['x-opensip-evaluator-profile']['majorLaw']
report['tails'] = {k: list(v) for k, v in tails.items()}
report['supersededPassages'] = [e['supersedes'] for e in sup]

# --- 3. The text of law HSR r3. --------------------------------------------------------------------------
law = R3C.read_text(encoding='utf-8').split('\n')


def law_line(prefix):
    found = [l.lstrip() for l in law if l.lstrip().startswith(prefix)]
    assert len(found) == 1, prefix
    return found[0]


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def nocomma(text):
    return re.sub(r'(?<=\d),(?=\d{3}\b)', '', text)


names = ('H1', 'H2', 'W1', 'W2', 'W3')
law_rows = {n: cells(law_line('| %s |' % n)) for n in names}
OWNER_COPY = 'docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/'
copy_of = {'H1': OWNER_COPY + 'native-v2.schema.json',
           'H2': 'docs/implementation/m2/admission-runtime-selection-v1/schemas/sources/enumeration-plan-v1.schema.json',
           'W1': 'docs/implementation/m1/source-selection-v2/schemas/sources/native.v2.schema.json',
           'W2': 'docs/implementation/m3/native-publication/native-common-materialization-r1/sources/native-v2.schema.json',
           'W3': 'docs/implementation/m2/admission-runtime-selection-v1/schemas/sources/relation-payload-v2.schema.json'}
document_of = {'H1': 'native/native-evidence.schemas.v2.json', 'H2': 'foundation/enumeration-plan.schema.v1.json',
               'W1': 'native/native-evidence.schemas.v2.json', 'W2': 'native/native-evidence.schemas.v2.json',
               'W3': 'foundation/relation-payload-schemas.v2.json'}
product_source = {'H1': 'schemas/sources/native-v2.schema.json', 'H2': 'schemas/sources/enumeration-plan-v1.schema.json'}
registry_documents = set()
for body in ids_doc['x-opensip-payload-registry']['classes'].values():
    if 'document' in body:
        registry_documents.add(body['document'])
    for row in body.get('rows', {}).values():
        registry_documents.add(row['document'])
digest_of, size_of = {}, {}
for name in names:
    document, copy = document_of[name], copy_of[name]
    assert document in registry_documents, document
    raw = pinned(accepted[copy])
    digest_of[name], size_of[name] = sha(raw), len(raw)
    row = law_rows[name]
    if name.startswith('H'):
        assert row[1].strip('`') == document and row[3].strip('`') == sha(raw), name
        assert nocomma(row[4]) == str(len(raw)), name
        assert row[5].strip('`') == copy[len('docs/implementation/'):], name
        doc = json.loads(raw)
        assert doc['$id'] == row[2].strip('`') and not external_refs(doc), name
        assert prod(product_source[name]) == raw, (name, 'the product source differs: the row is not dormant')
    else:
        assert row[2].strip('`') == sha(raw) and nocomma(row[3]) == str(len(raw)), name
report['digests'] = {k: v[:8] for k, v in digest_of.items()}
assert len(set(digest_of.values())) == 5
relation_now = sha(arch(OWNER_COPY + 'relation-payload-v2.schema.json'))[:8]
assert prod('schemas/sources/relation-payload-v2.schema.json') == arch(OWNER_COPY + 'relation-payload-v2.schema.json')

# The expected pieces, from the law's words with each difference stated.
# CELL_SUBS: every difference between a cell of the law's table rows and the cell of the record's restated
# tables, as (row, column index, law text, record text). Each entry is applied once, to that cell only; a cell
# with no entry must equal the law's cell exactly, so an unlisted difference makes the build differ and fails.
# Columns of H1 and H2: 0 Row, 1 Document, 2 `$id`, 3 sha256, 4 Bytes, 5 copy, 6 Retired by.
# Columns of W1 to W3: 0 Row, 1 Document, 2 sha256, 3 Bytes, 4 Why no identity reader.
COPY_PREFIX = ('`m3/', '`docs/implementation/m3/')
H2_MAP_OLD = '`m3/syntax-e/syn-1f/materialization-map.json`:7-16'
H2_MAP_NEW = '`docs/implementation/m3/syntax-e/syn-1f/materialization-map.json` lines 7-16'
CELL_SUBS = [
    ('H1', 4, '295,104', '295104'),                      # no thousands comma
    ('H1', 5, COPY_PREFIX[0], COPY_PREFIX[1]),            # the copy's path gains the docs/implementation/ prefix
    ('H2', 4, '19,975', '19975'),
    ('H2', 5, '`m2/', '`docs/implementation/m2/'),
    ('H2', 6, H2_MAP_OLD, H2_MAP_NEW),                    # the map's path in full, and "lines" for ":"
    ('W1', 1, 'native-v2', '`native/native-evidence.schemas.v2.json`'),   # the registry document's name
    ('W1', 3, '280,357', '280357'),
    ('W2', 1, 'native-v2', '`native/native-evidence.schemas.v2.json`'),
    ('W2', 3, '294,866', '294866'),
    ('W3', 1, 'relation payloads', '`foundation/relation-payload-schemas.v2.json`'),  # the registry's name
    ('W3', 3, '57,623', '57623'),
    ('W3', 4, '(next bullet)', '(see W3 against the live provider-protocol use, below)')]
# HEADER_SUBS: the same for the two header rows (the law's column title for the copy names its base folder).
HEADER_SUBS = [('H', 'Accepted architecture copy (under `ARCH/docs/implementation/`)', 'Accepted architecture copy')]
used = set()


def restated_cells(name, law_cells):
    out = list(law_cells)
    for n, (row, col, old, new) in enumerate(CELL_SUBS):
        if row == name:
            out[col] = sub_once(out[col], old, new)
            used.add(n)
    return out


def restated_row(name):
    return '| ' + ' | '.join(restated_cells(name, law_rows[name])) + ' |'


def restated_header(kind, prefix):
    line = law_line(prefix)
    for k, old, new in HEADER_SUBS:
        if k == kind and old in line:
            line = sub_once(line, old, new)
    return line


# The registry key of each row (document_of) is what the record's Document cell names (W3's cell adds a tail).
for name in names:
    shown = restated_cells(name, law_rows[name])[1]
    assert shown.split('`')[1] == document_of[name], (name, shown)
    assert name != 'W3' or shown == '`%s`, IDENTITY registry only' % document_of[name], shown
table_block = [restated_header('H', '| Row | Document | `$id`'), '|---|---|---|---|---|---|---|']
table_block += [restated_row(n) for n in ('H1', 'H2')]
w_block = [restated_header('W', '| Row | Document | sha256'), '|---|---|---|---|---|']
w_block += [restated_row(n) for n in ('W1', 'W2', 'W3')]
assert used == set(range(len(CELL_SUBS))), used

SUBS = {  # every difference between the law's paragraph and the text of the entry
    '- **Withdrawn digests (closed).**': [
        ('(`closure.rs`:528-536', '(`crates/identity/src/closure.rs`:528-536'),
        ('(`closure.rs`:1446-1475)', '(`crates/identity/src/closure.rs`:1446-1475)'),
        ('(`schema_registry.rs`:773-789).', '(`crates/identity/src/schema_registry.rs`:773-789). Product citations in'
         ' this subsection are read at the product commit f90b2690, unless another commit is named; "main" and'
         ' "today" mean that commit.')],
    '- **Release fence (restated).**': [
        ('**Release fence (restated).**', '**Release fence.**'),
        ('and at `PROD`:103-104', 'and at main:103-104'),
        ('(c) no minting boundary is reachable (section 1);',
         '(c) no minting boundary is reachable: `apps/cli/src/arguments.rs`:103-104 refuses default analysis and'
         ' :106-108 any other unknown word; `admit_coverage_result_v3` appears in no product Rust source (only'
         ' generated contract text, `crates/contracts/src/generated/evidence.rs`:37827, :37845, and registry and'
         ' schema text); the host\'s `run_with` is "unreachable from production... Nothing outside the tests calls'
         ' `run_with`" (`crates/host/src/durable_run.rs`:4-7), and the host sites that build a record naming a'
         ' schema digest are inside that path (`crates/host/src/fact_admission/views.rs`:428-438;'
         ' `crates/host/src/fact_admission/candidates.rs`:326);')],
    '- **W3 against the live provider-protocol use.**': [
        ('(`receive.rs`, `ts2.rs` and `send/domain.rs` refuse unless its sha256 equals the carriers pin, then',
         '(`crates/components/src/provider_protocol/rust3/receive.rs`,'
         ' `crates/components/src/provider_protocol/ts2.rs` and'
         ' `crates/components/src/provider_protocol/rust3/send/domain.rs` refuse unless its sha256 equals the'
         ' carriers pin `relationRegistry2` (`schemas/wire/native-carriers-v1.json`:91-94), then'),
        ('`launch/rust.rs`:283', '`crates/host/src/analysis/launch/rust.rs`:283'),
        ('`census.rs`:11', '`crates/components/src/provider_protocol/rust3/census.rs`:11')]}
paragraphs = {}
for prefix, subs in SUBS.items():
    text = law_line(prefix)[2:]
    for old, new in subs:
        text = sub_once(text, old, new)
    paragraphs[prefix] = text
assert paragraphs['- **W3 against the live provider-protocol use.**'].count('`%s...`' % relation_now) == 1
# The definition of "dormant": two sentences of the law's bullet after the table, each taken whole and placed
# as one paragraph directly after the restated table (the other sentences of that bullet are reasons or point
# to a later unit, and are left out).
dormant_bullet = law_line('- Both copies are the ones')
dormant = ' '.join(re.search(pattern, dormant_bullet).group(0) for pattern in (
    r'Both rows are DORMANT today: each digest is still its document\'s current digest\.',
    r'The "Retired by" cell is read by no code\.'))
ext_law = law_line("- **Extension (replaces item 8's \"When\"; otherwise kept).**").partition(').** ')[2]
assert ext_law.startswith("A successor that changes a payload-registry document's selected bytes")
# The rule that replaces item 8's "Never removed": the text of the law's "Departs from LAW item 8" bullet after
# its bold heading, up to "never silently." The reason after it ("Forced by the table: ...") and the heading
# stay in the law. One difference: the law's sentence starts in lower case after the heading, the record's
# starts a sentence.
rule_bullet = law_line('- **Departs from LAW item 8 and section E row 9')
rule_law = rule_bullet.partition('):** ')[2]
rule_law = rule_law[:rule_law.index('never silently.') + len('never silently.')]
assert rule_law.startswith('a digest leaves the readable set only by a successor')
rule_law = sub_once(rule_law, 'a digest leaves', 'A digest leaves')

# IE:808.
before = sup[0]['before']
lines = before.split('\n')
at = [i for i, l in enumerate(lines) if l.startswith('| Row | Document |')]
assert len(at) == 1
i = at[0]
assert lines[i + 1].startswith('|---') and lines[i + 2].startswith('| H1 |') and lines[i + 3].startswith('| H2 |') \
    and lines[i + 4] == ''
block = (table_block + ['', dormant, '', paragraphs['- **Withdrawn digests (closed).**'], ''] + w_block
         + ['', paragraphs['- **Release fence (restated).**'], '',
            paragraphs['- **W3 against the live provider-protocol use.**']])
expected = '\n'.join(lines[:i] + block + lines[i + 4:])
head = '### Historical schema readers (contract successor HSR-1, 2026-10-04)'
expected = sub_once(expected, head, head + '; table restated by contract successor HSR-2')
ext_old = [l for l in lines if l.startswith('**Extension.**')]
assert len(ext_old) == 1
span_start = ext_old[0].index('A successor that changes the selected bytes of a document named by the payload registry')
span_end = ext_old[0].index('nothing else adds one.') + len('nothing else adds one.')
expected = sub_once(expected, ext_old[0][span_start:span_end], ext_law + ' ' + rule_law)
assert sup[0]['after'] == expected, 'IE:808 after differs from the law'
report['ie808'] = {'lines': len(sup[0]['after'].split('\n')), 'extensionRuleFromLaw': True}

# IE:214: the HSR sentences restated, FX-CAP-1's text and every other sentence kept.
OLD_A = ('Their earlier selected bytes stay readable as historical schema readers (HSR-1, at the end of the'
         ' payload registry section below).')
NEW_A = ('Their earlier selected bytes stay readable only for digests that have a row of the closed table of'
         ' historical schema readers (contract successors HSR-1 and HSR-2, at the end of the payload registry'
         ' section below); a digest withdrawn there is refused.')
OLD_B = ('A later reviewed exception that changes the bytes of a document a retained record names by digest adds'
         ' exactly one historical schema reader for that document, by its own successor.')
NEW_B = ('A later reviewed exception that changes the bytes of a document a retained record names by digest, by'
         ' its own successor, treats the digest it retires in one of three ways under the extension rule of the'
         ' table of historical schema readers (contract successor HSR-2, at the end of the payload registry'
         ' section below): a digest that already has a dormant row adds no row, a digest a retained record needs'
         ' and that has no row adds one row, and a digest no retained record needs is withdrawn by one withdrawn'
         ' row with its reason and fence evidence.')
exp214 = sub_once(sub_once(sup[1]['before'], OLD_A, NEW_A), OLD_B, NEW_B)
assert sup[1]['after'] == exp214, 'IE:214 after differs'
for needle in ('A third narrowly scoped reviewed exception (FX-CAP-1)', 'increases from 1024 to 11264',
               'Every other schema or domain change keeps this rule.',
               'All other schema/domain changes and HSR reader-extension rules retain their prior law.'):
    assert needle in sup[1]['after'], needle
assert 'adds exactly one historical schema reader' not in sup[1]['after']
OLD_M = ('Retained records that name the earlier native evidence or enumeration plan schema bytes by digest are'
         ' read by HSR-1\'s historical schema readers and keep their identifiers.')
NEW_M = ('Retained records that name the earlier native evidence or enumeration plan schema bytes by digest are'
         ' read by the historical schema readers of the closed table (contract successors HSR-1 and HSR-2) only'
         ' for the digests that have a row there, and keep their identifiers; a digest withdrawn there has no'
         ' reader.')
assert sup[2]['after'] == sub_once(sup[2]['before'], OLD_M, NEW_M), 'major law after differs'
assert 'A third narrowly scoped reviewed exception (FX-CAP-1)' in sup[2]['after']

# Digests and dashes.
allowed = set(digest_of.values())
for e in sup:
    assert e['after'].count('—') == e['before'].count('—'), 'em dash added'
    assert set(re.findall(r'[0-9a-f]{64}', e['after'])) <= allowed
assert set(re.findall(r'[0-9a-f]{64}', sup[0]['after'])) == allowed
assert not re.findall(r'[0-9a-f]{64}', sup[1]['after'] + sup[2]['after'])

# Cited product files exist (at the product commit, or at an older commit the text names).
cited = set()
for tok in re.findall(r'`([^`\s]+)`', sup[0]['after']):
    path = re.sub(r'[:,]\d.*$', '', tok)
    if re.match(r'^(apps|crates|providers|tools|schemas)/', path) and '...' not in path:
        cited.add(path)
missing = sorted(p for p in cited if not (exists(PREV, p) or exists('b999ae34', p) or exists('436d615e', p)))
assert not missing, missing
report['citedProductFiles'] = len(cited)
for path, line, text in (('crates/identity/src/closure.rs', 1172, 'PayloadSchemaDocument'),
                         ('crates/identity/src/closure.rs', 1446, 'registered_schema_blob'),
                         ('crates/identity/src/schema_registry.rs', 773, 'record_schema')):
    assert text in '\n'.join(prod(path).decode('utf-8').splitlines()[line - 1:line + 1]), (path, line)

# --- 5. README and PASSAGES.md. ---------------------------------------------------------------------------
readme = (F / 'README.md').read_text(encoding='utf-8')
for e in sup:
    where = str(e['selector'].get('line', e['selector'].get('jsonPointer')))
    assert e['parent']['path'] in readme and where in readme, where
for d in digest_of.values():
    assert d in readme, d[:8]
assert PREV in readme
for forbidden in ('.opensip-implementation-cache', 'coordinator', 'LD-', 'OD-', 'DECISION', 'finding', 'Finding',
                  'ruling', 'Ruling', 'scratch/', '/Users/'):
    assert forbidden not in readme, forbidden
passages = (F / 'PASSAGES.md').read_text(encoding='utf-8')
for e in sup:
    assert '~~~text\n' + e['before'] + '\n~~~' in passages and '~~~text\n' + e['after'] + '\n~~~' in passages
assert passages.count('~~~text\n') == 6
report['passageSupersessions'] = len(sup)
report['passageOverrides'] = 0
report['check'] = 'pass'
print(json.dumps(report, indent=1))
