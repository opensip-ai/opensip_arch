"""Check the rebase record without writing anything.

Usage: check_rebase.py [--dir FOLDER] [--arch ARCH_REPO] [--prod PROD_REPO]
- ARCH_REPO and PROD_REPO are the two repositories (defaults: /Users/sb/code/opensip-ai/opensip_arch and
  /Users/sb/code/opensip-ai/opensip); they are read only, with `git show`.
- FOLDER holds successor.json, README.md, PASSAGES.md, materialization-map.json, the three copies and evidence/
  (default: the folder above this script). The one-character test runs it on a copy.
- Every file of either repository is read with read-only `git show`: the architecture repository at d17850f5 and
  the product repository at 9123d12e (and the two older product commits named below). No working tree is read.
  Run with python3 -I -B.

It re-derives, independently of build_rebase.py (it imports nothing from it):
1. the record: parents accepted in the lock with their pins, no passage override, no passage supersession,
   candidates = the folder's files, none an accepted path;
2. each product copy as "main's bytes + named edits": the hunks of main -> copy are exactly the hunks SYN-1 (or
   SYN-1F) made to the file it copied, nothing else (the identity-v3 product copy keeps main's annotation strings
   and limits); and the same at the level of JSON leaves, so no other leaf moved;
3. the design copy as CAP2ID + the tail majorLaw string, and nothing else;
4. the design copy's majorLaw string byte-equal to the tail of its chain through all bound records (and HSR-2's own
   text), and its payloadSchemaDigest string equal to the tail of its chain;
5. the maxima equal to CAP2ID's in the design copy and main's in the product copy, and the one mirror selector
   (the cause enum) equal between the design and product copies;
6. the materialization map (before = main's bytes, after = the copies) and every field of copies-report.json
   (3 copies; each base and copy pin; each edit's pointer, before and after; the hunks against the base; the mirror
   selector; the design-versus-product leaves and their prefixes; SYN-1F's foreign parents; the lock figures);
   the native-v2 lists are checked for ORDER too (equal to SYN-1's copy's list, or in code-point order with the
   member at the index SYN-1 gives);
7. SYN-1F's three other product copies still apply, and each parent of SYN-1F is unchanged;
8. the README (digests, citations, no file of the implementation cache, no ruling, decision or review id).
Also: the folder holds exactly the candidates plus successor.json, with NOTES.md the one allowed extra (staging only).
"""
import difflib
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

args = sys.argv[1:]
F = Path(args[args.index('--dir') + 1]).resolve() if '--dir' in args else Path(__file__).resolve().parents[1]
ARCH = args[args.index('--arch') + 1] if '--arch' in args else '/Users/sb/code/opensip-ai/opensip_arch'
PROD = args[args.index('--prod') + 1] if '--prod' in args else '/Users/sb/code/opensip-ai/opensip'
AREV, PREV = 'd17850f5', '9123d12e'
BASE = 'docs/implementation/m3/syntax-e'
UNIT = BASE + '/rebase'
NATIVE, IDENT = 'schemas/sources/native-v2.schema.json', 'schemas/sources/identity-v3.schema.json'
IDS = BASE + '/syn-1f/design/foundation/identity-schemas.v3.json'
CAP2ID = 'docs/implementation/fallow-expansion/capacity-r2/schemas/identity-schemas.v3.json'
HSR1, HSR2 = BASE + '/hsr/hsr-1/successor.json', BASE + '/hsr/hsr-2/successor.json'
R3 = BASE + '/hsr/PROPOSAL-r3.md'
PAYLOAD, MAJOR = '/x-opensip-payload-registry/law/payloadSchemaDigest', '/x-opensip-evaluator-profile/majorLaw'
CAUSE = '/$defs/evaluation-deficiency/properties/nativeCause/oneOf/0/enum'
NATIVE_REL = 'product/schemas/sources/native-v2.schema.json'
IDENT_REL = 'product/schemas/sources/identity-v3.schema.json'
DESIGN_REL = 'design/identity/identity-schemas.v3.json'
report = {}


def show(repo, rev, path):
    return subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (rev, path)], check=True, capture_output=True).stdout


def arch(path):
    return show(ARCH, AREV, path)


def prod(path, rev=PREV):
    return show(PROD, rev, path)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, raw):
    return {'path': path, 'bytes': len(raw), 'sha256': sha(raw)}


def row3(row):
    return {k: row[k] for k in ('path', 'bytes', 'sha256')}


def get(doc, pointer):
    for tok in pointer[1:].split('/'):
        tok = tok.replace('~1', '/').replace('~0', '~')
        doc = doc[int(tok)] if isinstance(doc, list) else doc[tok]
    return doc


def leaves(doc, prefix=''):
    if isinstance(doc, dict):
        for k in doc:
            yield from leaves(doc[k], prefix + '/' + k.replace('~', '~0').replace('/', '~1'))
    elif isinstance(doc, list) and any(not isinstance(x, str) for x in doc):
        for n, v in enumerate(doc):
            yield from leaves(v, '%s/%d' % (prefix, n))
    else:
        yield prefix, doc


def moved(a, b):
    """JSON pointer -> (old, new) for every leaf that differs or exists on one side only."""
    la, lb = dict(leaves(a)), dict(leaves(b))
    return {k: (la.get(k), lb.get(k)) for k in set(la) | set(lb) if k not in la or k not in lb or la[k] != lb[k]}


def hunks(old_bytes, new_bytes):
    """[(removed lines, added lines)] of the line diff, as tuples."""
    a, b = old_bytes.decode('utf-8').split('\n'), new_bytes.decode('utf-8').split('\n')
    return [(tuple(a[i1:i2]), tuple(b[j1:j2])) for tag, i1, i2, j1, j2 in
            difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != 'equal']


# --- the lock: the accepted set and the order of bound records ----------------------------------------------
lock = json.loads(prod('design-lock.json'))
accepted, order, entries, n_supersessions = {}, [], [], 0
for key in ('sourceManifest', 'applicationManifest'):
    for row in json.loads(arch(lock['approvals'][key]['path']))['files']:
        accepted[row['path']] = row3(row)
for b in lock['inventorySuccessors']:
    for row in (b['parent'], b['candidate']):
        accepted[row['path']] = row3(row)
# contract passage supersessions are counted on parents outside the inventory successors' chain
inventory_paths = {b['candidate']['path'] for b in lock['inventorySuccessors']} | {lock['inventorySuccessors'][0]['parent']['path']}
for n, b in enumerate(lock['contractSuccessors']):
    rp = b['record']
    raw = arch(rp['path'])
    assert pin(rp['path'], raw) == row3(rp), rp['path']
    rec = json.loads(raw)
    order.append(rp['path'])
    accepted[rp['path']] = pin(rp['path'], raw)
    for row in rec['candidates']:
        accepted[row['path']] = row3(row)
    n_supersessions += sum(1 for e in rec.get('passageSupersessions', []) if e['parent']['path'] not in inventory_paths)
    for e in rec.get('passageOverrides', []) + rec.get('passageSupersessions', []):
        entries.append((n, rp['path'], e))
report['contractSuccessorsInLock'] = len(order)
assert order[-1] == HSR2


def chain_of(pointer):
    chain = [(n, r, e) for n, r, e in entries if e['parent']['path'] == IDS and e['selector'] == {'jsonPointer': pointer}]
    for (_n1, _r1, e1), (_n2, _r2, e2) in zip(chain, chain[1:]):
        assert e1['after'] == e2['before'], pointer
    return chain


payload_chain, major_chain = chain_of(PAYLOAD), chain_of(MAJOR)
assert payload_chain[-1][1] == HSR1 and major_chain[-1][1] == HSR2 and major_chain[-1][0] == len(order) - 1
payload_tail, major_tail = payload_chain[-1][2]['after'], major_chain[-1][2]['after']
assert major_tail in arch(BASE + '/hsr/hsr-2/PASSAGES.md').decode('utf-8')   # HSR-2's own text holds the same bytes
report['chainLinks'] = {'payloadSchemaDigest': len(payload_chain), 'majorLaw': len(major_chain)}

# --- 1. the record ---------------------------------------------------------------------------------------------
record = json.loads((F / 'successor.json').read_bytes())
assert set(record) == {'schemaVersion', 'standing', 'parents', 'passageOverrides', 'candidates'}, sorted(record)
assert record['passageOverrides'] == [] and 'passageSupersessions' not in record
for row in record['parents']:
    assert accepted.get(row['path']) == row, row['path']
    assert pin(row['path'], arch(row['path'])) == row
assert [r['path'] for r in record['parents']] == sorted(r['path'] for r in record['parents'])
want_parents = {CAP2ID, HSR1, HSR2,
                'docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/native-v2.schema.json',
                'docs/implementation/m3/snapshot-plan-c/c1b-0-r2/product/schemas/sources/identity-v3.schema.json',
                BASE + '/syn-1/product/schemas/sources/native-v2.schema.json',
                BASE + '/syn-1f/product/schemas/sources/identity-v3.schema.json'}
parent_paths = {r['path'] for r in record['parents']}
assert parent_paths == want_parents, sorted(parent_paths ^ want_parents)
files, listed = {}, set()
for p in sorted(F.rglob('*')):
    rel = p.relative_to(F).as_posix()
    if p.is_file() and '__pycache__' not in rel:
        listed.add(rel)
        if rel not in ('NOTES.md', 'successor.json'):
            files[UNIT + '/' + rel] = p.read_bytes()
assert [c['path'] for c in record['candidates']] == sorted(files), 'the candidates are not the folder\'s files'
want_listed = {c['path'][len(UNIT) + 1:] for c in record['candidates']} | {'successor.json'}
assert listed - {'NOTES.md'} == want_listed, sorted((listed - {'NOTES.md'}) ^ want_listed)
assert 'NOTES.md' not in {c['path'][len(UNIT) + 1:] for c in record['candidates']}
for c in record['candidates']:
    assert pin(c['path'], files[c['path']]) == c, c['path']
    assert c['path'] not in accepted and c['path'] not in parent_paths
assert not any(c['path'].endswith('/design/foundation/identity-schemas.v3.json') for c in record['candidates'])
for needle in ('the candidate E2s copies is this record\'s', 'no passage override', 'no passage supersession'):
    assert needle in record['standing'], needle
report['candidates'], report['parents'] = len(record['candidates']), len(record['parents'])

# --- 2. the product copies ---------------------------------------------------------------------------------------
copy = {rel: (F / rel).read_bytes() for rel in (NATIVE_REL, IDENT_REL, DESIGN_REL)}
native_main, ident_main = prod(NATIVE), prod(IDENT)
assert native_main == arch('docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/'
                           'native-v2.schema.json')
assert ident_main == arch('docs/implementation/m3/snapshot-plan-c/c1b-0-r2/product/schemas/sources/identity-v3.schema.json')
syn1_map = json.loads(arch(BASE + '/syn-1/materialization-map.json'))['files'][0]
native_old = prod(NATIVE, 'cd5958b3')
assert syn1_map['before'] == {'bytes': len(native_old), 'sha256': sha(native_old)}
syn1_copy = arch(BASE + '/syn-1/product/schemas/sources/native-v2.schema.json')
assert syn1_map['after'] == {'bytes': len(syn1_copy), 'sha256': sha(syn1_copy)}
got = hunks(native_main, copy[NATIVE_REL])
assert got == hunks(native_old, syn1_copy), 'native-v2: the hunks are not exactly SYN-1\'s'
nm = moved(json.loads(native_main), json.loads(copy[NATIVE_REL]))
so = moved(json.loads(native_old), json.loads(syn1_copy))
assert set(nm) == set(so)
for k, (o, n) in so.items():
    if isinstance(o, list):          # an inserted member: main's list gains exactly what SYN-1's list gained, loses nothing
        assert [x for x in nm[k][1] if x not in nm[k][0]] == [x for x in n if x not in o], k
        assert [x for x in nm[k][0] if x not in nm[k][1]] == [], k
        member = [x for x in n if x not in o]
        assert len(member) == 1, k
        new_list, main_list, syn1_list = nm[k][1], nm[k][0], n
        # ORDER: main's list keeps its order around the member, and the member sits where SYN-1 put it
        assert [x for x in new_list if x != member[0]] == main_list, k
        assert new_list == syn1_list or (new_list == sorted(new_list) and syn1_list == sorted(syn1_list)
                                         and new_list.index(member[0]) == syn1_list.index(member[0])), k
    else:
        assert nm[k][1] == n, k
report['nativeHunks'], report['nativeMovedLeaves'] = len(got), len(nm)

ident_copy = copy[IDENT_REL]
syn1f_rec = json.loads(arch(BASE + '/syn-1f/successor.json'))
old_ident = prod(IDENT, 'c9c18f74^')
i1l = [p for p in syn1f_rec['parents'] if p['path'].endswith('/i1-l/product/schemas/sources/identity-v3.schema.json')][0]
assert pin(i1l['path'], old_ident) == row3(i1l)
syn1f_copy = arch(BASE + '/syn-1f/product/schemas/sources/identity-v3.schema.json')
ids_parent, cap2id = arch(IDS), arch(CAP2ID)
maxima = {k: v for k, v in moved(json.loads(ids_parent), json.loads(cap2id)).items() if k.endswith('/maxItems')}
assert maxima
main_doc, new_doc, cap_doc = json.loads(ident_main), json.loads(ident_copy), json.loads(cap2id)
want_hunks = hunks(old_ident, syn1f_copy)
got = hunks(ident_main, ident_copy)
assert got == want_hunks and len(got) == 1, 'identity-v3: the hunks are not exactly SYN-1F\'s one line'
assert ident_main.decode('utf-8').isascii() and ident_copy.decode('utf-8').isascii()
im = moved(main_doc, new_doc)
expect_ptrs = set(moved(json.loads(old_ident), json.loads(syn1f_copy)))
assert set(im) == expect_ptrs == {CAUSE}, sorted(set(im) ^ expect_ptrs)
for k, (o, n) in maxima.items():       # the product copy keeps main's limits; CAP2ID's differ
    assert get(new_doc, k) == o == get(main_doc, k) != n == get(cap_doc, k), k
assert get(new_doc, PAYLOAD) == get(main_doc, PAYLOAD) != payload_tail      # and main's annotation strings
assert get(new_doc, MAJOR) == get(main_doc, MAJOR) != major_tail
assert 'source-parse-error' in get(new_doc, CAUSE) and 'source-parse-error' not in get(main_doc, CAUSE)
assert set(get(new_doc, CAUSE)) - set(get(main_doc, CAUSE)) == {'source-parse-error'} and set(get(main_doc, CAUSE)) <= set(get(new_doc, CAUSE))
report['identityHunks'], report['identityMovedLeaves'] = len(got), len(im)

# --- 3. the design copy ------------------------------------------------------------------------------------------
design = copy[DESIGN_REL]
assert get(cap_doc, PAYLOAD) == payload_tail and 'source-parse-error' in get(cap_doc, CAUSE)
assert get(cap_doc, MAJOR) == major_chain[-1][2]['before']      # CAP2ID holds the chain's second-last text
assert get(json.loads(design), PAYLOAD) == payload_tail             # the design copy holds both chain tails
old_text = json.dumps(get(cap_doc, MAJOR), ensure_ascii=False)
line = [l for l in cap2id.decode('utf-8').split('\n') if old_text in l]
assert len(line) == 1
assert hunks(cap2id, design) == [((line[0],), (line[0].replace(old_text, json.dumps(major_tail, ensure_ascii=False)),))]
dm = moved(cap_doc, json.loads(design))
assert set(dm) == {MAJOR} and dm[MAJOR] == (get(cap_doc, MAJOR), major_tail)
assert get(json.loads(design), MAJOR) == major_tail
for k, (o, n) in maxima.items():       # the design copy keeps CAP2ID's maxima
    assert get(json.loads(design), k) == n, k
report['designHunks'] = 1

# --- 5. mirror selectors -----------------------------------------------------------------------------------------
mirror = [CAUSE]
for pointer in mirror:
    assert get(json.loads(design), pointer) == get(new_doc, pointer), pointer
rep = json.loads((F / 'evidence/copies-report.json').read_bytes())
assert [m['jsonPointer'] for m in rep['mirrorSelectors']] == mirror
report['mirrorSelectors'] = len(mirror)

# --- 6. the map and the report ------------------------------------------------------------------------------------
mp = json.loads((F / 'materialization-map.json').read_bytes())
full_prod = subprocess.run(['git', '-C', PROD, 'rev-parse', '--verify', PREV + '^{commit}'], check=True,
                           capture_output=True).stdout.decode().strip()
full_arch = subprocess.run(['git', '-C', ARCH, 'rev-parse', '--verify', AREV + '^{commit}'], check=True,
                           capture_output=True).stdout.decode().strip()
assert mp['baseProductRev'] == full_prod and rep['baseProductRev'] == full_prod and rep['architectureRev'] == full_arch
assert [r['productPath'] for r in mp['files']] == [NATIVE, IDENT]
for row, main, rel in zip(mp['files'], (native_main, ident_main), (NATIVE_REL, IDENT_REL)):
    assert row['before'] == {'bytes': len(main), 'sha256': sha(main)}
    assert row['after'] == {'bytes': len(copy[rel]), 'sha256': sha(copy[rel])}
    assert row['candidatePath'] == UNIT + '/' + rel and row['candidatePath'] in {c['path'] for c in record['candidates']}
assert 'rebase\'s candidate' in mp['standing']
for c in rep['copies']:
    rel = ('product/' + c['productPath']) if 'productPath' in c else c['designPath'][len(UNIT) + 1:]
    assert c['copy'] == pin(UNIT + '/' + rel, copy[rel]), rel


def hunk_rows(base, new):
    a, b = base.decode('utf-8').split('\n'), new.decode('utf-8').split('\n')
    return [{'kind': tag, 'baseLines': [i1 + 1, i2], 'copyLines': [j1 + 1, j2]} for tag, i1, i2, j1, j2 in
            difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != 'equal']


def edit_rows(moved_leaves):
    return [{'jsonPointer': k, 'before': o, 'after': n} for k, (o, n) in sorted(moved_leaves.items())]


# --- copies-report.json: every field the docstring claims, re-derived from the bytes --------------------------------
assert set(rep) == {'schemaVersion', 'baseProductRev', 'architectureRev', 'copies', 'mirrorSelectors',
                    'designVersusProduct', 'syn1fForeignParentsUnchanged', 'lock'}, sorted(rep)
assert rep['schemaVersion'] == 1 and len(rep['copies']) == 3                       # copies count 3
design_doc = json.loads(design)
want_rows = [
    ({'productPath': NATIVE}, NATIVE_REL, pin(NATIVE, native_main), edit_rows(nm), native_main),
    ({'productPath': IDENT}, IDENT_REL, pin(IDENT, ident_main), edit_rows(im), ident_main),
    ({'designPath': UNIT + '/' + DESIGN_REL}, DESIGN_REL, pin(CAP2ID, cap2id), None, cap2id)]
for c, (key, rel, base_pin, edits, base_raw) in zip(rep['copies'], want_rows):
    assert {k: c[k] for k in key} == key and set(c) == set(key) | {'copy', 'base', 'edits', 'hunksAgainstBase'}, rel
    assert c['base'] == base_pin, rel                                                  # base
    assert c['hunksAgainstBase'] == hunk_rows(base_raw, copy[rel]), rel                # hunksAgainstBase
    if edits is not None:                                                              # edits
        assert [{k: v for k, v in e.items() if k != 'source'} for e in c['edits']] == edits, rel
        assert all(isinstance(e['source'], str) and e['source'] for e in c['edits']), rel
    else:
        assert len(c['edits']) == 1 and c['edits'][0]['jsonPointer'] == MAJOR
        assert c['edits'][0]['afterBytes'] == len(major_tail.encode('utf-8')), rel
        assert c['edits'][0]['chain'] == [{'record': r, 'index': n} for n, r, _e in major_chain], rel
assert [e['jsonPointer'] for e in rep['copies'][0]['edits']] == sorted(so)             # SYN-1's edits, by pointer
assert [e['jsonPointer'] for e in rep['copies'][1]['edits']] == [CAUSE]
assert rep['mirrorSelectors'] == [{'jsonPointer': p, 'designEqualsProduct': get(design_doc, p) == get(new_doc, p)}
                                  for p in mirror] and rep['mirrorSelectors'][0]['designEqualsProduct'] is True
versus = moved(design_doc, new_doc)
groups = {}
for p in versus:
    groups['/'.join(p.split('/')[:3])] = groups.get('/'.join(p.split('/')[:3]), 0) + 1
assert rep['designVersusProduct'] == {'differingLeaves': len(versus), 'byPrefix': dict(sorted(groups.items()))}
assert rep['syn1fForeignParentsUnchanged'] == len(syn1f_rec['parents'])
assert rep['lock'] == {'contractSuccessors': len(order), 'contractPassageSupersessions': n_supersessions, 'last': HSR2}
report['copiesReportFieldsRederived'] = True
# --- 7. SYN-1F's other copies, and every parent of SYN-1F ----------------------------------------------------------
kept = 0
for row in json.loads(arch(BASE + '/syn-1f/materialization-map.json'))['files']:
    if row['productPath'] != IDENT:
        main = prod(row['productPath'])
        assert row['before'] == {'bytes': len(main), 'sha256': sha(main)}, row['productPath']
        kept += 1
for p in syn1f_rec['parents']:
    assert pin(p['path'], arch(p['path'])) == row3(p), p['path']
report['syn1fCopiesStillApplying'], report['syn1fParentsUnchanged'] = kept, len(syn1f_rec['parents'])

# --- 8. README and PASSAGES.md -----------------------------------------------------------------------------------
readme = (F / 'README.md').read_text(encoding='utf-8')
for raw in (native_main, ident_main, native_old, old_ident, syn1_copy, syn1f_copy, cap2id, copy[NATIVE_REL], ident_copy,
            design):
    assert sha(raw)[:8] in readme, sha(raw)[:8]
assert full_prod in readme and full_arch in readme
for forbidden in ('.opensip-implementation-cache', 'coordinator', 'LD-', 'OD-', 'DECISION', 'finding', 'Finding', 'ruling',
                  'Ruling', 'scratch/', '/Users/', 'E2s-T1'):
    assert forbidden not in readme, forbidden
assert 'NOTES' not in readme and 'No staging notes are copied' in readme   # the README names no staging file
# the two maps' own words, quoted exactly (line 3 of SYN-1's and SYN-1F's maps), never the paraphrase in quotation marks
for name, quote in (('syn-1', 'copies the candidate to its product path'), ('syn-1f', 'copies each candidate to its product path')):
    assert quote in json.loads(arch(BASE + '/%s/materialization-map.json' % name))['standing'], name
    assert '"%s"' % quote in readme and '"%s"' % quote in record['standing'], name
passages_text = (F / 'PASSAGES.md').read_text(encoding='utf-8')
for text in (readme, record['standing'], passages_text):
    assert 'E2s copies this candidate' not in text
assert 'because this record\'s own map and `standing` take their place' in passages_text
for needle in ('keeps main\'s annotation strings and limits', 'syn-1f/README.md', 'hsr-1/README.md',
               'c1b-0-r2/successor.json', 'own later materialization unit', '`--arch <architecture repository>`',
               'contractSuccessors[%d]' % len(order), 'the %dth contract successor' % (len(order) + 1)):
    assert needle in readme, needle
r3 = arch(R3).decode('utf-8').splitlines()
assert 'E2s today' in r3[60] and 'E2s-T4' in r3[69] and 'E2s-T6' in r3[70] and 'X-HSR-6' in r3[74]
for cite in ('`docs/implementation/m3/syntax-e/hsr/PROPOSAL-r3.md`, section 6, line 61', 'line 75', 'line 70', 'line 71'):
    assert cite in readme, cite
cited = 0
for tok in re.findall(r'`([^`\s]+)`', readme):
    path = re.sub(r':\d+$', '', tok)
    if '...' in path or '…' in path or path.startswith('.') or '/' not in path:
        continue
    if path.startswith('docs/'):
        subprocess.run(['git', '-C', ARCH, 'cat-file', '-e', '%s:%s' % (AREV, path)], check=True)
        cited += 1
    elif re.match(r'^(apps|crates|providers|tools|schemas)/', path):
        subprocess.run(['git', '-C', PROD, 'cat-file', '-e', '%s:%s' % (PREV, path)], check=True)
        cited += 1
report['citedFilesChecked'] = cited
passages = (F / 'PASSAGES.md').read_text(encoding='utf-8')
assert 'no `passageOverrides` and no `passageSupersessions`' in passages and '~~~' not in passages
assert not re.search(r'^(import|from) +build_' + 'rebase', Path(__file__).read_text(), re.M)
report['passageEntries'] = 0
report['check'] = 'pass'
print(json.dumps(report, indent=1))
