"""Build the rebase successor of SYN-1's native-v2 copy and SYN-1F's identity-v3 copy, deterministically.

Usage: build_rebase.py [--out FOLDER] [--check] [--arch ARCH_REPO] [--prod PROD_REPO]
- ARCH_REPO and PROD_REPO default to /Users/sb/code/opensip-ai/opensip_arch and /Users/sb/code/opensip-ai/opensip.
- FOLDER is the record's folder (default: the folder above this script). It receives the three copies,
  successor.json, materialization-map.json, PASSAGES.md, README.md and evidence/copies-report.json; the three
  evidence scripts are copied into it unchanged when FOLDER is not this script's own folder.
  --check compares instead of writing.
- Every input is read with read-only `git show`: the architecture repository at d17850f5 and the product
  repository at 9123d12e (main) and at the two older product commits named below. No working tree is read.
  Run with python3 -I -B.

The three copies:
  native-v2 (product form)   = main's native-v2 bytes + the edits SYN-1's product copy made to its parent.
  identity-v3 (product form) = main's identity-v3 bytes + SYN-1F's one source-parse-error line, nothing else (the
                               product copy keeps main's annotation strings and limits).
  identity (design form)     = the capacity successor's complete identity copy + the tail majorLaw string (the
                               design-form complete copy X-HSR-6 speaks of).
Each edit is found by its context in the base bytes, which must occur exactly once; otherwise the build stops.
No digest, length or count is typed here: each value is read from a file.
"""
import argparse
import difflib
import hashlib
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCH = '/Users/sb/code/opensip-ai/opensip_arch'
PROD = '/Users/sb/code/opensip-ai/opensip'
AREV = 'd17850f5'
PREV = '9123d12e'
NATIVE_OLD_REV = 'cd5958b3'     # the product commit SYN-1's materialization map names as its base
IDENT_OLD_REV = 'c9c18f74^'     # the parent of the commit that moved identity-v3 after SYN-1F's copy was made

BASE = 'docs/implementation/m3/syntax-e'
UNIT = BASE + '/rebase'
SYN1 = BASE + '/syn-1'
SYN1F = BASE + '/syn-1f'
NATIVE_PROD = 'schemas/sources/native-v2.schema.json'
IDENT_PROD = 'schemas/sources/identity-v3.schema.json'
NATIVE_MAIN_COPY = ('docs/implementation/m3/native-publication/native-owner-patterns-source-r1/sources/'
                    'native-v2.schema.json')
IDENT_MAIN_COPY = ('docs/implementation/m3/snapshot-plan-c/c1b-0-r2/product/schemas/sources/'
                   'identity-v3.schema.json')
SYN1_NATIVE = SYN1 + '/product/schemas/sources/native-v2.schema.json'
SYN1_MAP = SYN1 + '/materialization-map.json'
SYN1F_IDENT = SYN1F + '/product/schemas/sources/identity-v3.schema.json'
SYN1F_RECORD = SYN1F + '/successor.json'
SYN1F_MAP = SYN1F + '/materialization-map.json'
I1L_PRODUCT = 'docs/implementation/m3/preview-pack-i1/i1-l/product/schemas/sources/identity-v3.schema.json'
IDS = SYN1F + '/design/foundation/identity-schemas.v3.json'   # the parent path the IDS passages are keyed on
CAP2_DIR = 'docs/implementation/fallow-expansion/capacity-r2/'
CAP2 = CAP2_DIR + 'successor.json'
CAP2ID = CAP2_DIR + 'schemas/identity-schemas.v3.json'
HSR1 = BASE + '/hsr/hsr-1/successor.json'
HSR2 = BASE + '/hsr/hsr-2/successor.json'
PAYLOAD = '/x-opensip-payload-registry/law/payloadSchemaDigest'
MAJOR = '/x-opensip-evaluator-profile/majorLaw'
CAUSE = '/$defs/evaluation-deficiency/properties/nativeCause/oneOf/0/enum'
NATIVE_COPY = UNIT + '/product/schemas/sources/native-v2.schema.json'
IDENT_COPY = UNIT + '/product/schemas/sources/identity-v3.schema.json'
DESIGN_COPY = UNIT + '/design/identity/identity-schemas.v3.json'
PARENT_PATHS = sorted([NATIVE_MAIN_COPY, IDENT_MAIN_COPY, CAP2ID, SYN1_NATIVE, SYN1F_IDENT, HSR1, HSR2])
STATIC = ['evidence/build_rebase.py', 'evidence/check_rebase.py', 'evidence/verify_scratch.py']
CONTEXT = 3     # lines of context on each side of a changed hunk


def git_show(repo, rev, path):
    return subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (rev, path)], check=True,
                          capture_output=True).stdout


def arch(path):
    raw = git_show(ARCH, AREV, path)
    assert not raw.startswith(b'version https://git-lfs'), path
    return raw


def prod(rev, path):
    return git_show(PROD, rev, path)


def full_rev(repo, rev):
    return subprocess.run(['git', '-C', repo, 'rev-parse', '--verify', rev + '^{commit}'], check=True,
                          capture_output=True).stdout.decode().strip()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, raw):
    return {'path': path, 'bytes': len(raw), 'sha256': sha(raw)}


def pin_of(row):
    return {'path': row['path'], 'bytes': row['bytes'], 'sha256': row['sha256']}


def size_digest(raw):
    return {'bytes': len(raw), 'sha256': sha(raw)}


def read_pinned(row):
    raw = arch(row['path'])
    assert pin(row['path'], raw) == pin_of(row), row['path']
    return raw


def dumps(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


def pointer_get(doc, pointer):
    for token in pointer[1:].split('/'):
        token = token.replace('~1', '/').replace('~0', '~')
        doc = doc[int(token)] if isinstance(doc, list) else doc[token]
    return doc


def flat(doc, ptr=''):
    """Leaves by JSON pointer; a list of strings is one leaf."""
    if isinstance(doc, dict):
        for k, v in doc.items():
            yield from flat(v, ptr + '/' + k.replace('~', '~0').replace('/', '~1'))
    elif isinstance(doc, list) and not all(isinstance(x, str) for x in doc):
        for i, v in enumerate(doc):
            yield from flat(v, '%s/%d' % (ptr, i))
    else:
        yield ptr, doc


def delta(a, b):
    fa, fb = dict(flat(a)), dict(flat(b))
    return {p: (fa.get(p), fb.get(p)) for p in sorted(set(fa) | set(fb))
            if fa.get(p) != fb.get(p) or (p in fa) != (p in fb)}


def line_edits(base, copy):
    """The hunks that turn BASE into COPY: context lines before and after, the lines removed and the lines added."""
    a, b = base.split('\n'), copy.split('\n')
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != 'equal':
            out.append({'tag': tag, 'baseLines': [i1 + 1, i2], 'copyLines': [j1 + 1, j2],
                        'pre': a[max(0, i1 - CONTEXT):i1], 'del': a[i1:i2], 'add': b[j1:j2], 'post': a[i2:i2 + CONTEXT],
                        'oldText': '\n'.join(a[i1:i2]), 'newText': '\n'.join(b[j1:j2])})
    return out


def apply_edits(text, edits, where):
    """Place each hunk by its whole line context, which must occur once among the lines; apply them together."""
    lines = text.split('\n')
    placed = []
    for e in edits:
        want = e['pre'] + e['del'] + e['post']
        hits = [i for i in range(len(lines) - len(want) + 1) if lines[i:i + len(want)] == want]
        if len(hits) != 1:
            raise SystemExit('STOP: the context of base lines %s is not found once in %s (%d)'
                             % (e['baseLines'], where, len(hits)))
        placed.append((hits[0] + len(e['pre']), len(e['del']), e['add']))
    placed.sort()
    for (s1, n1, _a1), (s2, _n2, _a2) in zip(placed, placed[1:]):
        assert s1 + n1 <= s2, 'two hunks overlap in ' + where
    for start, count, add in reversed(placed):
        lines[start:start + count] = add
    return '\n'.join(lines)


def replace_string(text, old_value, new_value, raw_unicode, where):
    old = json.dumps(old_value, ensure_ascii=not raw_unicode)
    new = json.dumps(new_value, ensure_ascii=not raw_unicode)
    if text.count(old) != 1:
        raise SystemExit('STOP: the string to replace is not found once in ' + where)
    return text.replace(old, new)


def load_lock():
    """The lock at PREV: the accepted set, the bound chain of every passage, the contract passage count."""
    lock = json.loads(prod(PREV, 'design-lock.json'))
    accepted, chains, records, supersessions = {}, {}, {}, 0
    for key in ('sourceManifest', 'applicationManifest'):
        for row in json.loads(read_pinned(lock['approvals'][key]))['files']:
            accepted[row['path']] = pin_of(row)
    for b in lock['inventorySuccessors']:
        accepted[b['parent']['path']] = pin_of(b['parent'])
        accepted[b['candidate']['path']] = pin_of(b['candidate'])
    inventory_paths = {b['candidate']['path'] for b in lock['inventorySuccessors']} | {
        lock['inventorySuccessors'][0]['parent']['path']}
    for index, b in enumerate(lock['contractSuccessors']):
        rec_pin = pin_of(b['record'])
        record = json.loads(read_pinned(rec_pin))
        records[rec_pin['path']] = index
        supersessions += sum(1 for e in record.get('passageSupersessions', [])
                             if e['parent']['path'] not in inventory_paths)
        accepted[rec_pin['path']] = rec_pin
        for row in record['candidates']:
            accepted[row['path']] = pin_of(row)
        for entry in record.get('passageOverrides', []) + record.get('passageSupersessions', []):
            key = (entry['parent']['path'], json.dumps(entry['selector'], sort_keys=True))
            chains.setdefault(key, []).append((index, rec_pin, entry))
    return lock, accepted, chains, records, supersessions


def tail_of(chains, parent_pin, pointer, first_before, last_record):
    """The tail text of one JSON-pointer passage, following its chain link by link from main's own text."""
    chain = chains[(parent_pin['path'], json.dumps({'jsonPointer': pointer}, sort_keys=True))]
    text = first_before
    for _index, rec, entry in chain:
        assert pin_of(entry['parent']) == parent_pin and entry['before'] == text, (pointer, rec['path'])
        text = entry['after']
    assert chain[-1][1]['path'] == last_record, (pointer, chain[-1][1]['path'])
    return text, [{'record': r['path'], 'index': i} for i, r, _e in chain]


def build():
    arch_full, prod_full = full_rev(ARCH, AREV), full_rev(PROD, PREV)
    lock, accepted, chains, records, supersessions = load_lock()
    assert lock['contractSuccessors'][-1]['record']['path'] == HSR2
    # --- native-v2, product form: main + SYN-1's edits ---------------------------------------------------------
    syn1_row = json.loads(read_pinned(accepted[SYN1_MAP]))['files'][0]
    assert syn1_row['productPath'] == NATIVE_PROD and syn1_row['candidatePath'] == SYN1_NATIVE
    native_old = prod(NATIVE_OLD_REV, NATIVE_PROD)
    assert size_digest(native_old) == syn1_row['before']
    syn1_copy = read_pinned(accepted[SYN1_NATIVE])
    assert size_digest(syn1_copy) == syn1_row['after']
    native_main = prod(PREV, NATIVE_PROD)
    assert pin(NATIVE_MAIN_COPY, native_main) == accepted[NATIVE_MAIN_COPY]
    native_edits = line_edits(native_old.decode('utf-8'), syn1_copy.decode('utf-8'))
    native_new = apply_edits(native_main.decode('utf-8'), native_edits, 'the native-v2 product bytes').encode('utf-8')
    native_ptrs = {p: v for p, v in delta(json.loads(native_old), json.loads(syn1_copy)).items()}
    new_delta = delta(json.loads(native_main), json.loads(native_new))
    assert sorted(new_delta) == sorted(native_ptrs)
    # --- identity-v3, product form -----------------------------------------------------------------------------
    syn1f_record = json.loads(read_pinned(accepted[SYN1F_RECORD]))
    foundation_parents = [pin_of(p) for p in syn1f_record['parents']]
    for p in foundation_parents:
        assert pin(p['path'], arch(p['path'])) == p, p['path']      # every parent of SYN-1F is unchanged at AREV
    i1l_parent = [p for p in syn1f_record['parents'] if p['path'] == I1L_PRODUCT][0]
    ident_old = prod(IDENT_OLD_REV, IDENT_PROD)
    assert pin(I1L_PRODUCT, ident_old) == pin_of(i1l_parent)
    syn1f_copy = read_pinned(accepted[SYN1F_IDENT])
    ident_main = prod(PREV, IDENT_PROD)
    assert pin(IDENT_MAIN_COPY, ident_main) == accepted[IDENT_MAIN_COPY]
    parse_edits = line_edits(ident_old.decode('utf-8'), syn1f_copy.decode('utf-8'))
    parse_ptrs = delta(json.loads(ident_old), json.loads(syn1f_copy))
    cap2_record = json.loads(read_pinned(accepted[CAP2]))
    cap2_parent = [p for p in cap2_record['parents'] if p['path'] == IDS][0]
    assert pin_of(cap2_parent) == accepted[IDS]
    ids_parent, cap2id = read_pinned(cap2_parent), read_pinned(accepted[CAP2ID])
    ids_doc, cap2_doc, main_doc = json.loads(ids_parent), json.loads(cap2id), json.loads(ident_main)
    maxima = {p: {'old': o, 'new': n} for p, (o, n) in delta(ids_doc, cap2_doc).items() if p.endswith('/maxItems')}
    assert maxima
    for p, v in maxima.items():
        assert pointer_get(main_doc, p) == v['old'], p      # main holds the values the capacity copy raised
    payload_tail, payload_chain = tail_of(chains, accepted[IDS], PAYLOAD, pointer_get(main_doc, PAYLOAD), HSR1)
    major_tail, major_chain = tail_of(chains, accepted[IDS], MAJOR, pointer_get(main_doc, MAJOR), HSR2)
    assert pointer_get(cap2_doc, PAYLOAD) == payload_tail   # the capacity copy already holds HSR-1's string
    text = ident_main.decode('utf-8')
    assert text.isascii()                                   # main spells the section sign as an escape
    text = apply_edits(text, parse_edits, 'the identity-v3 product bytes (source-parse-error)')
    ident_new = text.encode('utf-8')
    new_doc = json.loads(ident_new)
    for p, v in maxima.items():                             # the product copy keeps main's limits and strings
        assert pointer_get(new_doc, p) == v['old'] == pointer_get(main_doc, p) != pointer_get(cap2_doc, p)
    assert pointer_get(new_doc, PAYLOAD) == pointer_get(main_doc, PAYLOAD) != payload_tail
    assert pointer_get(new_doc, MAJOR) == pointer_get(main_doc, MAJOR) != major_tail
    ident_delta = delta(main_doc, new_doc)
    assert sorted(ident_delta) == sorted(parse_ptrs) == [CAUSE]
    assert len(parse_edits) == 1
    # --- identity, design form: the capacity successor's copy + the tail majorLaw string -------------------------
    text = replace_string(cap2id.decode('utf-8'), pointer_get(cap2_doc, MAJOR), major_tail, True, 'the capacity copy')
    design_new = text.encode('utf-8')
    design_doc = json.loads(design_new)
    assert sorted(delta(cap2_doc, design_doc)) == [MAJOR]
    mirrors = sorted(parse_ptrs)
    for p in mirrors:
        assert pointer_get(design_doc, p) == pointer_get(new_doc, p), p
    for p in maxima:                                        # the design copy keeps the capacity successor's maxima
        assert pointer_get(design_doc, p) == maxima[p]['new'] != pointer_get(new_doc, p), p
    versus = delta(design_doc, new_doc)
    groups = {}
    for p in versus:
        k = '/'.join(p.split('/')[:3])
        groups[k] = groups.get(k, 0) + 1
    # --- SYN-1F's three other product copies still apply --------------------------------------------------------
    keep = []
    for row in json.loads(read_pinned(accepted[SYN1F_MAP]))['files']:
        if row['productPath'] != IDENT_PROD:
            assert size_digest(prod(PREV, row['productPath'])) == row['before'], row['productPath']
            keep.append({'productPath': row['productPath'], 'before': row['before'], 'after': row['after']})
    ctx = {'arch': arch_full, 'prod': prod_full, 'contracts': len(lock['contractSuccessors']),
           'supersessions': supersessions, 'native_main': pin(NATIVE_PROD, native_main),
           'native_new': pin(NATIVE_COPY, native_new), 'native_old': pin(NATIVE_PROD, native_old),
           'syn1_copy': pin(SYN1_NATIVE, syn1_copy), 'ident_main': pin(IDENT_PROD, ident_main),
           'ident_new': pin(IDENT_COPY, ident_new), 'ident_old': pin(I1L_PRODUCT, ident_old),
           'syn1f_copy': pin(SYN1F_IDENT, syn1f_copy), 'design_new': pin(DESIGN_COPY, design_new),
           'cap2id': pin(CAP2ID, cap2id), 'ids': accepted[IDS], 'maxima': maxima, 'native_ptrs': native_ptrs,
           'parse_ptrs': parse_ptrs, 'payload_len0': len(pointer_get(main_doc, PAYLOAD)), 'major_len0': len(pointer_get(main_doc, MAJOR)),
           'major_len': len(major_tail),
           'versus': len(versus), 'groups': groups, 'mirrors': mirrors, 'keep': keep,
           'foundation': len(foundation_parents)}
    files = {NATIVE_COPY: native_new, IDENT_COPY: ident_new, DESIGN_COPY: design_new}

    def hunks(base, copy):
        return [{'kind': e['tag'], 'baseLines': e['baseLines'], 'copyLines': e['copyLines']}
                for e in line_edits(base.decode('utf-8'), copy.decode('utf-8'))]
    files[UNIT + '/evidence/copies-report.json'] = dumps({
        'schemaVersion': 1, 'baseProductRev': prod_full, 'architectureRev': arch_full,
        'copies': [
            {'productPath': NATIVE_PROD, 'copy': pin(NATIVE_COPY, native_new), 'base': pin(NATIVE_PROD, native_main),
             'edits': [{'source': 'SYN-1\'s product copy against the product bytes it was made from',
                        'jsonPointer': p, 'before': o, 'after': n} for p, (o, n) in sorted(native_ptrs.items())],
             'hunksAgainstBase': hunks(native_main, native_new)},
            {'productPath': IDENT_PROD, 'copy': pin(IDENT_COPY, ident_new), 'base': pin(IDENT_PROD, ident_main),
             'edits': [{'source': 'SYN-1F\'s product copy against the product bytes it was made from',
                        'jsonPointer': p, 'before': o, 'after': n} for p, (o, n) in sorted(parse_ptrs.items())],
             'hunksAgainstBase': hunks(ident_main, ident_new)},
            {'designPath': DESIGN_COPY, 'copy': pin(DESIGN_COPY, design_new), 'base': pin(CAP2ID, cap2id),
             'edits': [{'source': 'tail of the passage chain', 'jsonPointer': MAJOR, 'chain': major_chain,
                        'afterBytes': len(major_tail.encode('utf-8'))}],
             'hunksAgainstBase': hunks(cap2id, design_new)}],
        'mirrorSelectors': [{'jsonPointer': p, 'designEqualsProduct': True} for p in mirrors],
        'designVersusProduct': {'differingLeaves': len(versus), 'byPrefix': dict(sorted(groups.items()))},
        'syn1fForeignParentsUnchanged': len(foundation_parents),
        'lock': {'contractSuccessors': len(lock['contractSuccessors']), 'contractPassageSupersessions': supersessions,
                 'last': HSR2}})
    files[UNIT + '/materialization-map.json'] = dumps({
        'schemaVersion': 1, 'standing': STANDING_MAP, 'baseProductRev': prod_full,
        'files': [{'productPath': NATIVE_PROD, 'candidatePath': NATIVE_COPY, 'before': size_digest(native_main),
                   'after': size_digest(native_new)},
                  {'productPath': IDENT_PROD, 'candidatePath': IDENT_COPY, 'before': size_digest(ident_main),
                   'after': size_digest(ident_new)}]})
    files[UNIT + '/PASSAGES.md'] = PASSAGES.encode('utf-8')
    files[UNIT + '/README.md'] = readme(ctx).encode('utf-8')
    return files, accepted, prod_full


def finish(files, accepted):
    for rel in STATIC:
        files[UNIT + '/' + rel] = (HERE.parent / rel).read_bytes()
    parents = [accepted[p] for p in PARENT_PATHS]
    for p in parents:
        assert pin(p['path'], arch(p['path'])) == p
        assert p['path'] not in files
    for path in files:
        assert path not in accepted, 'a candidate reuses an accepted path: ' + path
    record = {'schemaVersion': 1, 'standing': STANDING, 'parents': parents, 'passageOverrides': [],
              'candidates': [pin(p, files[p]) for p in sorted(files)]}
    files[UNIT + '/successor.json'] = dumps(record)
    return files


STANDING = (
    'PROPOSED rebase successor (law HSR r3, section 6 "E2s today"; cross-law item X-HSR-6). It supplies the accepted '
    'rebase of SYN-1\'s native-v2 product copy and of SYN-1F\'s identity-v3 product copy onto main\'s bytes, as '
    'complete copies: native-v2 is main\'s bytes plus SYN-1\'s three edits; identity-v3 is main\'s bytes plus SYN-1F\'s '
    'one source-parse-error line and nothing else. The identity-v3 product copy keeps main\'s annotation strings and '
    'limits. CRC-1, CRC-2 and HSR-1 placed their overrides on the design-form copy only and left product copies '
    'untouched, and the product copy of the snapshot-plan-c c1b-0-r2 record (bound after HSR-1 and the capacity '
    'successor) kept main\'s prose and limits: the capacity successor\'s four maxima and the two '
    'identity-schema passage strings (payloadSchemaDigest and majorLaw) reach the product form in that successor\'s own '
    'later materialization unit, which moves them with their code and tests. Law HSR r3 X-HSR-6 is applied to the '
    'design-form complete identity copy, which is the capacity successor\'s complete copy plus HSR-2\'s tail majorLaw '
    'string. SYN-1\'s and SYN-1F\'s materialization maps say in their standing that E2s "copies the candidate to its '
    'product path" (SYN-1) and "copies each candidate to its product path" (SYN-1F); for native-v2 and identity-v3 '
    'the candidate E2s copies is this record\'s, and this record\'s own map and standing take the place of those two '
    'maps\' entries; SYN-1F\'s enumeration-plan, execution-inputs and subject-inventory '
    'product copies still apply. No passage text changes, so there is no passage override and no passage '
    'supersession. No new state, field, refusal code or vocabulary. Binds after HSR-2. Exact frozen candidate '
    'requires actual independent review and root assent.')
STANDING_MAP = (
    'Exact schema source bytes for unit E2s: it copies each candidate to its product path and re-points the generation '
    'and admission source maps at it. For native-v2 and identity-v3 these candidates replace the candidates of '
    'SYN-1\'s and SYN-1F\'s maps (E2s copies the rebase\'s candidate); SYN-1F\'s three other candidates stand. The '
    'before digests are main\'s bytes at the base product revision. E2s also re-pins the evaluator registries, the '
    'admission registry and the generated carriers, which this map does not fix. Independent review and root assent '
    'are required before selection.')
PASSAGES = (
    '# Rebase passages (generated by evidence/build_rebase.py; do not edit)\n\n'
    'This record has no passage entries: no `passageOverrides` and no `passageSupersessions`.\n\n'
    'No text of any accepted passage changes. The design-form identity copy carries HSR-2\'s '
    '`/x-opensip-evaluator-profile/majorLaw` string, copied byte for byte from the tail of its chain, as law HSR r3 '
    'section F (X-HSR-6) requires of a later complete identity-schema copy; its `/x-opensip-payload-registry/law/'
    'payloadSchemaDigest` string already is the tail of its chain. They are carried as copies, not '
    'superseded: no table cell, row or withdrawn row of HSR-2 changes, so no passage of HSR-2 is superseded. The '
    'identity-v3 product copy carries neither string; it keeps main\'s text. '
    'The standing sentences of SYN-1\'s and SYN-1F\'s materialization maps (line 3: E2s "copies the candidate to its '
    'product path", SYN-1; "copies each candidate to its product path", SYN-1F) are in files and are not parents of '
    'this record, because this record\'s own map and `standing` take their place for native-v2 and identity-v3; this '
    'record states the new reading in its `standing` and in its README.\n')


README = """# Rebase: SYN-1's native-v2 copy and SYN-1F's identity-v3 copy, rebased onto main's bytes (contract successor)

**Draft r1, PROPOSED, not accepted.** It is a design unit. It edits only the architecture repository and changes no product file, code, state, field, refusal code or public code. It needs an independent review and root assent before it can be bound in the product's `design-lock.json`. It binds after contract successor HSR-2, the last successor of the lock it is built against.

**What it is.** Law HSR r3 (`docs/implementation/m3/syntax-e/hsr/PROPOSAL-r3.md`, section 6, line 61, "E2s today") orders it: unit E2s's gate is "a design successor supplying the accepted rebase of SYN-1's native copy and of SYN-1F's identity-v3 copy onto main's bytes". Two bound records copy product schema files, and main has changed both files since:
- **SYN-1** (`docs/implementation/m3/syntax-e/syn-1/`) copies `schemas/sources/native-v2.schema.json`: the file's bytes at product `cd5958b3` (@@no@@ bytes, `@@noh@@`) plus three edits (@@s1@@ bytes, `@@s1h@@`). Main's native-v2 is now @@nm@@ bytes, `@@nmh@@`, so that copy no longer applies to main.
- **SYN-1F** (`.../syn-1f/`) copies four product files. Its identity-v3 copy is I1-L's product copy (@@io@@ bytes, `@@ioh@@`) plus one line (@@s1f@@ bytes, `@@s1fh@@`). Main's identity-v3 is now @@im@@ bytes, `@@imh@@`, since product commit `c9c18f74` (the vcs-observation 3 merge), so that copy no longer applies either.

This record supplies the rebase: complete copies of main's own bytes with the earlier edits re-applied, plus a design-form complete identity copy that carries what law HSR r3 section F (X-HSR-6, line 75) says a later complete identity-schema copy carries. It is copies and a materialization map only; it has no law text and no passage entry.

**Standing.** The identity-v3 product copy is main's bytes plus SYN-1F's one line and nothing else. It keeps main's annotation strings and limits. CRC-1 and CRC-2 placed their overrides on the design-form copy only and left product copies untouched (`docs/implementation/m3/syntax-e/syn-1f/README.md`, lines 9, 64 and 68; `docs/implementation/m3/syntax-e/hsr/hsr-1/README.md`, lines 71 and 77), and HSR-1 left them untouched too; the product copy of `docs/implementation/m3/snapshot-plan-c/c1b-0-r2/successor.json` (bound after HSR-1 and the capacity successor) kept main's prose and limits. The capacity successor's four maxima and the two identity-schema passage strings (`payloadSchemaDigest` and `majorLaw`) reach the product form in that successor's own later materialization unit, which moves them with their code and tests. X-HSR-6 is applied to the design-form complete copy below.

**Product.** Main at `@@prod@@` (read only). Its `design-lock.json` binds @@contracts@@ contract successors and @@sup@@ contract passage supersessions; the last, `contractSuccessors[@@lastindex@@]`, is HSR-2. The record is built and checked against that lock, read with `git show`. The architecture repository is read at `@@arch@@`.

## Short names

- **Main copies:** the accepted copies of main's own bytes: `@@nmpath@@` (@@nm@@ bytes, `@@nmh@@`) and `@@impath@@` (@@im@@ bytes, `@@imh@@`).
- **IDS:** `docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json` (@@ids@@ bytes, `@@idsh@@`), the path the identity-schema passages of HSR-1, CAP2 and HSR-2 are keyed on.
- **CAP2:** the capacity successor, `docs/implementation/fallow-expansion/capacity-r2/successor.json`. **CAP2ID** is its complete identity copy, `docs/implementation/fallow-expansion/capacity-r2/schemas/identity-schemas.v3.json` (@@cap@@ bytes, `@@caph@@`), the latest bound complete design-form identity copy.
- **HSR-1, HSR-2:** `docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json` and `.../hsr-2/successor.json`, both bound.

## Files

| File | What it is |
|---|---|
| `README.md` | this proposal (generated) |
| `PASSAGES.md` | generated: the record has no passage entries, and why |
| `successor.json` | the record: @@nparents@@ parents, no passage override, no passage supersession, the other files as candidates |
| `product/schemas/sources/native-v2.schema.json` | the native-v2 product copy (generated) |
| `product/schemas/sources/identity-v3.schema.json` | the identity-v3 product copy (generated) |
| `design/identity/identity-schemas.v3.json` | the design-form identity copy (generated); its path does not end in `/design/foundation/identity-schemas.v3.json` |
| `materialization-map.json` | generated: the two product sources E2s copies, before and after |
| `evidence/build_rebase.py` | builds every generated file and the record from `git show` reads |
| `evidence/check_rebase.py` | read-only content checks, written independently of the build |
| `evidence/verify_scratch.py` | the real `tools/verify_design.py` with a scratch subject manifest, review and assent served from memory |
| `evidence/copies-report.json` | generated: per copy, its base, its edits by JSON Pointer and its changed line ranges |

## What changes

| Copy | Base | Size, sha256 |
|---|---|---|
| `product/schemas/sources/native-v2.schema.json` | main's native-v2 (@@nm@@ bytes, `@@nmh@@`) | @@nn@@ bytes, `@@nnh@@` |
| `product/schemas/sources/identity-v3.schema.json` | main's identity-v3 (@@im@@ bytes, `@@imh@@`) | @@inw@@ bytes, `@@inh@@` |
| `design/identity/identity-schemas.v3.json` | CAP2ID (@@cap@@ bytes, `@@caph@@`) | @@dn@@ bytes, `@@dnh@@` |

Each copy is its base's raw bytes with edits at exact contexts: the build finds each hunk's context once in the base's bytes, and stops if it does not. Nothing else changes.

### native-v2, product form: main plus SYN-1's edits

The edits are the lines SYN-1's product copy changed in the file it was made from (`git diff` of the two, at product `cd5958b3`), applied to main's bytes. By JSON Pointer:
@@nptrs@@
`evidence/copies-report.json` lists each with its changed line range. No design-form native copy is made; SYN-1's own design-form native copy is left as it is.

### identity-v3, product form: main plus SYN-1F's one line

**SYN-1F's one line**, the member `source-parse-error` in the enum at `@@cause@@`, placed as SYN-1F placed it (the lines SYN-1F's product copy changed in I1-L's product copy, at product `c9c18f74^`). Nothing else changes: main's own later changes (the vcs-observation 3 records and the rest), main's annotation strings (`payloadSchemaDigest` at @@pl0@@ characters, `majorLaw` at @@ml0@@ characters) and main's limits stay as main has them. The product copy therefore holds main's value at each of the two identity maxima CAP2ID raised:
@@maxi@@
### identity, design form: CAP2ID plus one string

CAP2ID already holds `source-parse-error`, HSR-1's payload digest string and the two maxima, and holds the old `majorLaw` sentence of CAP2's own supersession. The design copy is CAP2ID with that one string replaced by HSR-2's tail, the tail of its chain (HSR-1's override, CAP2's supersession, HSR-2's supersession; @@ml@@ characters, which keep CAP2's FX-CAP-1 text): the build follows the lock's chain link by link and copies the last `after`. This is the design-form complete identity copy X-HSR-6 speaks of. It descends from CAP2ID, not from IDS, so the maxima stay selected.

### How the product and design identity copies relate

For the one selector this record carries in the product form (the enum of `source-parse-error`) the product copy equals its design copy; the build and the check assert it. The two files differ elsewhere, as their parents did before: @@versus@@ leaves, by prefix: @@groups@@. These are main's own text (the vcs-observation records of schemas 2 and 3 and the framework-recognition-plan row), the closure-role text of bound design successors (EC1, CRC-1 and CRC-2; design copy lines 287 and 4748), the two annotation strings above and the two maxima; this record moves none of them in the product form.

## Which earlier copies it replaces, and which still apply

| Copy | Status |
|---|---|
| SYN-1 `product/schemas/sources/native-v2.schema.json` | **replaced** by this record's native-v2 copy; E2s copies the rebase's candidate |
| SYN-1F `product/schemas/sources/identity-v3.schema.json` | **replaced** by this record's identity-v3 copy; E2s copies the rebase's candidate |
@@keeprows@@| SYN-1 `design/native/native-evidence.schemas.v2.json` and SYN-1F's five design foundation copies | **not touched.** Each of SYN-1F's @@foundation@@ parents is unchanged at the architecture revision (checked against the pins in SYN-1F's record). SYN-1F's design identity copy still applies against its parent, but this record's design copy is the later complete identity copy and descends from CAP2ID |

The three SYN-1F copies that still apply have a before digest equal to main's bytes (`syn-1f/materialization-map.json`), so E2s copies them as SYN-1F's map says.

## Why this form

- **Complete copies, no passage entry.** A JSON Pointer override replaces one string and cannot add an enum member, and a line selector on a JSON parent is refused; SYN-1 and SYN-1F are complete copies for that reason, and the rebase follows them. No passage text changes: the two identity-schema strings are accepted text carried as copies, as X-HSR-6 requires, so the record has `passageOverrides: []` and no `passageSupersessions`. X-HSR-4 asks a later successor to supersede HSR-2's passage only when a table cell, row or withdrawn row changes, and none does.
- **The product-form identity copy keeps main's annotation strings and limits.** Law HSR r3 section F (X-HSR-6, line 75) is labelled "later IDS copies": it speaks of a later complete identity-schema copy in the design form, as SYN-1F's design copy and CAP2ID are. The bound records leave the product copies of identity-v3 with main's annotation prose and limits: CRC-1, CRC-2 and HSR-1 placed their overrides on the design-form copy only and left product copies untouched, and the product copy of `docs/implementation/m3/snapshot-plan-c/c1b-0-r2/successor.json` (bound after HSR-1 and the capacity successor) kept main's prose and limits, holding the text of both strings as it was before HSR-1 (main's text). The capacity successor's four maxima and the two strings reach the product form in that successor's own later materialization unit, which moves them with their code and tests; this record changes none of them. X-HSR-6 is applied to the design-form complete copy.
- **The design copy descends from CAP2ID.** CAP2ID is bound after SYN-1F's design copy and selects the maxima; a copy descending from SYN-1F's would un-select them. Its path is under `design/identity/`, so HSR-2's builder, which takes the last candidate whose path ends in `/design/foundation/identity-schemas.v3.json`, still picks IDS.
- **Only two of CAP2's four maxima have a place in an identity copy.** The other two are the per-step notice array's maximum in the two workflow common schemas; no identity bundle holds that array, and this record copies neither common schema. The design copy carries the two identity maxima it inherits from CAP2ID; the product copy carries none.
- **Each copy keeps its own base's spelling.** Main spells the section sign as an escape throughout; CAP2ID's `majorLaw` line holds it raw.
- **Parents.** The two main copies, CAP2ID, SYN-1's and SYN-1F's product copies, and the HSR-1 and HSR-2 records. The two records are parents as CRC-1's record was SYN-1F's parent: the verifier then refuses this record unless both are bound before it, which is the order the carried strings need.

## Consequences for E2s

- E2s copies this record's two product candidates for native-v2 and identity-v3 (and SYN-1F's other three), re-pointing its source maps. The rebased native-v2 digest is `@@nnh@@` and the rebased identity-v3 digest is `@@inh@@`: the digests E2s-T4 (line 70) and E2s-T6 (line 71) refer to as the accepted rebase's.
- The identity-v3 digest E2s materializes is that of main's bytes plus the one `source-parse-error` line. The capacity successor's own later materialization unit moves its four maxima and the two strings into the product form, with its code and tests, and so gives identity-v3 a later digest.
- E2s retires `7179d52e…` and `10627cb6…` and no other digest (law HSR r3 section 6): the rebased native-v2 has a new digest, so HSR-2's row H1 becomes active by E2s's own change, not by this record.
- This record does not change the no-digest reads of stored native-v2 (`frame_candidate`, `current_record_shape`) or the relation-payload copy split.

## Points for the reviewer

- Is each product copy exactly main plus the named edits (`evidence/check_rebase.py` re-derives each one)?
- Is the design copy's `majorLaw` string byte-equal to the tail of its chain, and is it right that the product copy keeps main's strings and limits?
- Is it right that the design copy descends from CAP2ID and carries the two identity maxima, while the product copy carries none?
- Does the record's `standing` state correctly that, for native-v2 and identity-v3, the candidate E2s copies is this record's (the maps of SYN-1 and SYN-1F say E2s "copies the candidate to its product path" and "copies each candidate to its product path", line 3 of each) and that this record's own map and `standing` take their place?

## Binding

Binds on `tools/verify_design.py` at the product commit, after all @@contracts@@ contract successors. After an independent review accepts the record:
1. the review file carries no `supersededPassages` (the record has no passage supersession);
2. a subject manifest (`rebase-subject.json`, beside this folder) lists the files of the `candidates` list and `successor.json`, sorted by path, and a unit record (`rebase-unit.json`) carries root assent; neither is part of this folder, and both are written at binding. No staging notes are copied: the bound folder holds exactly the candidates and `successor.json`;
3. the four pins (record, subject manifest, review, assent) are appended to the product lock as `contractSuccessors[@@nextidx@@]` (the @@nextc@@th contract successor);
4. plain `tools/verify_design.py` runs and reports @@nextc@@ contract successors and @@sup@@ contract passage supersessions (the same count: this record adds none).

## Evidence runs

All runs use `python3 -I -B`. Nothing runs cargo or a test. Each of the three scripts takes `--arch <architecture repository>` and `--prod <product repository>`; the defaults are the checkout paths of the machine that built the record (each script's usage text names them). Both repositories are only read, with `git show`.
- **`evidence/build_rebase.py`** twice: identical bytes; `--check` reports identical.
- **`evidence/check_rebase.py`** re-derives each copy as its base plus the named edits, independently of the build; checks the design copy's string against the tail of its chain, the maxima against CAP2ID's, the mirror selector, that the product identity copy differs from main by SYN-1F's one line only, that the record folder holds exactly the candidates and `successor.json`, the order of every native-v2 list it edits, every pin in `successor.json` and the map, every field of `evidence/copies-report.json`, and this README. A one-character change to any copy makes it fail.
- **`evidence/verify_scratch.py`** loads the product's own `tools/verify_design.py` unchanged and serves this record, its candidates, a scratch subject manifest, review and assent from memory; every other pinned file is read by `git show` at the architecture revision. With a throwaway detached worktree of the product at `@@prodshort@@` it also runs the verifier with the worktree as implementation; without one (`--lock-only`) it reads the tool and the lock from the product with `git show`. It reports the baseline (PASS), this record appended (PASS: one more contract successor and no more passage supersessions), and refusals: a copy whose bytes differ from its pin, a candidate pin that differs from the subject manifest, a parent pin that names a file that is not accepted, a parent pin with other bytes than the accepted ones, a candidate that reuses an accepted path, a subject that omits a candidate, a review that names another manifest, and this record placed before HSR-2.

## Not changed

- No product file, code, class, exit code, route or public code. No refusal code, state, field or vocabulary is added.
- No passage of any accepted record, and no file of SYN-1 or SYN-1F.
- Not covered: the no-digest reads of stored native-v2; the relation-payload copy split; the two notice-array maxima of CAP2's common schemas; the capacity successor's four maxima and the two identity-schema strings in the product form.
"""


def readme(c):
    def sz(p):
        return '{:,}'.format(p['bytes'])

    def h(p):
        return p['sha256'][:8] + '…'
    keep = ''.join('| SYN-1F `%s` | **still applies**: its before digest (`%s`) equals main\'s bytes; after `%s` |\n'
                   % (k['productPath'].rsplit('/', 1)[1], k['before']['sha256'][:8] + '…',
                      k['after']['sha256'][:8] + '…') for k in c['keep'])
    nptrs = ''.join('- `%s`: %s\n' % (p, 'a member inserted in a list' if isinstance(o, list) else 'a string replaced')
                    for p, (o, _n) in sorted(c['native_ptrs'].items()))
    maxi = ''.join('- `%s`: main holds %s; CAP2ID and the design copy hold %s.\n' % (p, v['old'], v['new'])
                   for p, v in sorted(c['maxima'].items()))
    assert len(c['mirrors']) == 1
    values = {
        'no': sz(c['native_old']), 'noh': h(c['native_old']), 's1': sz(c['syn1_copy']), 's1h': h(c['syn1_copy']),
        'nm': sz(c['native_main']), 'nmh': h(c['native_main']), 'io': sz(c['ident_old']), 'ioh': h(c['ident_old']),
        's1f': sz(c['syn1f_copy']), 's1fh': h(c['syn1f_copy']), 'im': sz(c['ident_main']), 'imh': h(c['ident_main']),
        'prod': c['prod'], 'prodshort': PREV, 'arch': c['arch'], 'contracts': str(c['contracts']),
        'lastindex': str(c['contracts'] - 1), 'nextc': str(c['contracts'] + 1), 'nextidx': str(c['contracts']), 'sup': str(c['supersessions']),
        'nmpath': NATIVE_MAIN_COPY, 'impath': IDENT_MAIN_COPY, 'ids': sz(c['ids']), 'idsh': h(c['ids']),
        'cap': sz(c['cap2id']), 'caph': h(c['cap2id']), 'nn': sz(c['native_new']), 'nnh': h(c['native_new']),
        'inw': sz(c['ident_new']), 'inh': h(c['ident_new']), 'dn': sz(c['design_new']), 'dnh': h(c['design_new']),
        'nptrs': nptrs, 'cause': CAUSE, 'pl0': str(c['payload_len0']), 'ml0': str(c['major_len0']), 'ml': str(c['major_len']), 'maxi': maxi,
        'versus': str(c['versus']),
        'groups': '; '.join('`%s` %d' % kv for kv in sorted(c['groups'].items())), 'keeprows': keep,
        'foundation': str(c['foundation']), 'nparents': str(len(PARENT_PATHS))}
    text = README
    for k, v in values.items():
        text = text.replace('@@%s@@' % k, v)
    assert '@@' not in text, re.findall('@@[a-z0-9]+@@', text)
    return text


def main():
    global ARCH, PROD
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=HERE.parent)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--arch', default=ARCH, help='the architecture repository (read only; default: today\'s path)')
    parser.add_argument('--prod', default=PROD, help='the product repository (read only; default: today\'s path)')
    args = parser.parse_args()
    ARCH, PROD = args.arch, args.prod
    out = args.out.resolve()
    files, accepted, _prod_full = build()
    files = finish(files, accepted)
    for path, raw in sorted(files.items()):
        rel = path[len(UNIT) + 1:]
        target = out / rel
        if args.check:
            if not target.exists() or target.read_bytes() != raw:
                raise SystemExit('differs: ' + rel)
        elif not (rel in STATIC and target.exists() and target.read_bytes() == raw):
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
    record = json.loads(files[UNIT + '/successor.json'])
    print(json.dumps({'files': len(files), 'successor': pin(UNIT + '/successor.json', files[UNIT + '/successor.json']),
                      'candidates': len(record['candidates']), 'parents': len(record['parents']),
                      'checked': args.check}))


if __name__ == '__main__':
    main()
