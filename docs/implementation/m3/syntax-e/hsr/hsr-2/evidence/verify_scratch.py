"""Local binding check for HSR-2, in a throwaway detached worktree of the product commit.

Usage: verify_scratch.py WORKTREE [--out PATH] [--staged FOLDER] [--subject-copy PATH]
- WORKTREE is a throwaway detached worktree of the product at f90b2690. Never run this in the product
  checkout: the script rewrites the worktree's design-lock.json (it refuses the product checkout).
- FOLDER holds the staged record and its candidates (default: the folder above this script).
- PATH after --subject-copy, if given, receives a copy of the scratch subject manifest (it is never written
  into the record's folder).

Run it with python3 -I -B. It is Python only and runs no cargo.

The worktree's own tools/verify_design.py is loaded unchanged (it must equal HEAD's bytes). The staged
record, its five candidates, a scratch subject manifest, a scratch review and a scratch assent are served
from memory by an overlay of pinned_bytes. Every other pinned file is read from the architecture repository
with read-only `git show b08c2e2a:path` (never from its working tree), and nothing is written there. The
literal verify_design command line is not run: it reads the architecture working tree.

It reports:
- the baseline: the overlay run on HEAD's lock (PASS);
- HSR-2 appended: PASS with the worktree as implementation and without it; one more contract successor and
  three more contract passage supersessions; everything else equal to the baseline;
- refusals, each on HEAD's lock plus HSR-2 (or a variant of it), or on the lock with HSR-2 appended:
  * the review omits supersededPassages;
  * the review lists [];
  * an entry whose `before` is the raw parent text (each of the three entries);
  * entry 2 names HSR-1's IE:214 supersession instead of CAP2's tail (with HSR-1's text as `before`);
  * entry 2 names I1-L's IE:214 override instead of CAP2's tail;
  * entry 3 names HSR-1's override of the major law string instead of CAP2's tail;
  * after HSR-2, a probe that supersedes HSR-1's IE:808 again (no longer the current meaning);
  * after HSR-2, a probe that overrides IE:808 plainly with other text;
- the extension route: after HSR-2, a probe that supersedes HSR-2's IE:808 entry, adding one table row,
  binds (PASS).
"""
import copy, hashlib, importlib.util, json, os, subprocess, sys
from pathlib import Path

args = list(sys.argv[1:])


def opt(name, default):
    if name in args:
        i = args.index(name)
        value = args[i + 1]
        del args[i:i + 2]
        return value
    return default


out_path = opt('--out', None)
STAGED = Path(opt('--staged', str(Path(__file__).resolve().parents[1])))
subject_copy = opt('--subject-copy', None)
W = Path(args[0])
A = '/Users/sb/code/opensip-ai/opensip_arch'
AREV = 'b08c2e2a'
DD = 'docs/implementation/m3/syntax-e/hsr/hsr-2/'
IE = 'docs/v2/contracts/product-v1/identity-and-evidence.md'
IDS = 'docs/implementation/m3/syntax-e/syn-1f/design/foundation/identity-schemas.v3.json'
HSR1 = 'docs/implementation/m3/syntax-e/hsr/hsr-1/successor.json'
I1L = 'docs/implementation/m3/preview-pack-i1/i1-l/successor.json'
MAJOR = '/x-opensip-evaluator-profile/majorLaw'
assert W.resolve() != Path('/Users/sb/code/opensip-ai/opensip').resolve(), 'not in the main checkout'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def pin_bytes(path, b):
    return {'path': path, 'bytes': len(b), 'sha256': sha(b)}


def git(*a):
    return subprocess.run(['git', '-C', str(W), *a], check=True, capture_output=True).stdout


def arch(path):
    raw = subprocess.run(['git', '-C', A, 'show', '%s:%s' % (AREV, path)], check=True, capture_output=True).stdout
    if raw.startswith(b'version https://git-lfs.github.com/spec/v1\n'):
        # A Git LFS pointer: the content is addressed by the oid in the pointer, read from the repository's
        # own LFS object store (read only), never from the working tree.
        fields = dict(line.split(' ', 1) for line in raw.decode().strip().split('\n'))
        oid = fields['oid'].split(':', 1)[1]
        content = Path(A, '.git/lfs/objects', oid[:2], oid[2:4], oid).read_bytes()
        assert sha(content) == oid and len(content) == int(fields['size']), path
        return content
    return raw


assert git('rev-parse', 'HEAD').decode().strip().startswith('f90b2690'), 'the worktree is not at f90b2690'
tool_raw = (W / 'tools/verify_design.py').read_bytes()
assert tool_raw == git('show', 'HEAD:tools/verify_design.py')
head_lock_raw = git('show', 'HEAD:design-lock.json')
head_lock = json.loads(head_lock_raw)
assert json.loads((W / 'design-lock.json').read_bytes()) == head_lock, 'worktree lock already edited'
import atexit
atexit.register(lambda: (W / 'design-lock.json').write_bytes(head_lock_raw))  # leave the worktree as found

served, arch_cache = {}, {}


def load():
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader('vd', loader=None))
    exec(compile(tool_raw, str(W / 'tools/verify_design.py'), 'exec'), m.__dict__)

    def pinned_bytes(root, row):
        if isinstance(row, dict) and (row.get('path'), row.get('sha256')) in served:
            data = served[(row['path'], row['sha256'])]
            assert sha(data) == row['sha256'] and len(data) == row['bytes']
            return data
        if not isinstance(row, dict) or set(row) != {'path', 'sha256', 'bytes'}:
            raise m.DesignError('pin must contain exactly path, sha256 and bytes')
        path = row['path']
        if path not in arch_cache:
            try:
                arch_cache[path] = arch(path)
            except subprocess.CalledProcessError:
                raise m.DesignError('missing or escaping regular file: %s' % path)
        raw = arch_cache[path]
        if sha(raw) != row['sha256']:
            raise m.DesignError('design digest mismatch: %s' % path)
        if len(raw) != row['bytes']:
            raise m.DesignError('design length mismatch: %s' % path)
        return raw
    m.pinned_bytes = pinned_bytes
    return m


def serve(path, raw):
    served[(path, sha(raw))] = raw
    return pin_bytes(path, raw)


def binding(record_pin, subject_pin, tag, superseded, omit_list=False):
    review = {'verdict': 'ACCEPT-DESIGN-UNIT', 'requiredFindings': [], 'subjectManifestSha256': subject_pin['sha256']}
    if not omit_list:
        review['supersededPassages'] = superseded
    rpin = serve('SCRATCH-%s/review.json' % tag, json.dumps(review).encode())
    apin = serve('SCRATCH-%s/assent.json' % tag, json.dumps(
        {'status': 'ACCEPTED-DESIGN-UNIT', 'rootSubstantiveAssent': True, 'requiredUnitFindings': [],
         'subjectManifest': subject_pin, 'independentReview': rpin, 'acceptedSuccessor': record_pin}).encode())
    return {'record': record_pin, 'subjectManifest': subject_pin, 'review': rpin, 'assent': apin}


def serve_unit(tag, record_body, candidates):
    """A unit whose record body, subject manifest and (extra) candidates are served from memory."""
    record_pin = serve(record_body['_path'], json.dumps({k: v for k, v in dict(
        record_body, candidates=candidates).items() if k != '_path'}, indent=2, ensure_ascii=False).encode()
        + b'\n')
    subject = {'schemaVersion': 1, 'files': sorted(candidates + [record_pin], key=lambda r: r['path'])}
    subject_pin = serve('SCRATCH-%s/subject.json' % tag, (json.dumps(subject, indent=2) + '\n').encode())
    return record_pin, subject_pin


def run(m, lock, implementation=None):
    try:
        return 'PASS', m.verify(Path(A), lock, implementation)
    except m.DesignError as exc:
        return 'REFUSED: ' + str(exc), None


# --- The staged record and its candidates. ---------------------------------------------------------------
record_raw = (STAGED / 'successor.json').read_bytes()
record = json.loads(record_raw)
record_pin = serve(DD + 'successor.json', record_raw)
candidates = [serve(c['path'], (STAGED / c['path'][len(DD):]).read_bytes()) for c in record['candidates']]
assert candidates == record['candidates'], 'a candidate differs from its pin'
subject = {'schemaVersion': 1, 'files': sorted(candidates + [record_pin], key=lambda r: r['path'])}
subject_raw = (json.dumps(subject, indent=2) + '\n').encode()
subject_pin = serve('SCRATCH-HSR2/subject.json', subject_raw)
if subject_copy:
    Path(subject_copy).write_bytes(subject_raw)
superseded = [e['supersedes'] for e in record['passageSupersessions']]
assert len(superseded) == 3 and record['passageOverrides'] == []

out = {'worktreeHead': git('rev-parse', 'HEAD').decode().strip(), 'tmpdir': os.environ.get('TMPDIR'),
       'tool': pin_bytes('tools/verify_design.py@HEAD', tool_raw),
       'headLock': pin_bytes('design-lock.json@HEAD', head_lock_raw),
       'hsr2': {'record': record_pin, 'subject': subject_pin, 'supersededPassages': superseded}}
m = load()
st, base = run(m, head_lock, W)
assert st == 'PASS', st
out['baseline'] = {'status': st, 'contractSuccessors': len(base['contractSuccessors']),
                   'contractPassageSupersessions': base['contractPassageSupersessions'],
                   'generationSources': base['generationSources']['sourcesVerified'],
                   'admissionSources': base['admissionSources']['sourcesVerified'],
                   'admissionAliases': base['admissionSources']['aliasesVerified']}

staged = copy.deepcopy(head_lock)
staged['contractSuccessors'].append(binding(record_pin, subject_pin, 'HSR2', superseded))
(W / 'design-lock.json').write_text(json.dumps(staged, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
staged = m.decode((W / 'design-lock.json').read_bytes())
st, res = run(m, staged, W)
st_noimpl, _ = run(m, staged)
out['withHsr2'] = {'status': st, 'statusWithoutImplementation': st_noimpl}
assert st == 'PASS' and st_noimpl == 'PASS', (st, st_noimpl)
mine = res['contractSuccessors'][-1]
out['withHsr2'].update({
    'contractSuccessors': len(res['contractSuccessors']),
    'contractPassageSupersessions': res['contractPassageSupersessions'],
    'selected': mine['selected'], 'inputs': [r['path'] for r in mine['inputs']],
    'passageOverrides': [(o['parent']['path'], o['selector']) for o in mine['passageOverrides']],
    'passageSupersessions': [(s['parent']['path'], s['selector']) for s in mine['passageSupersessions']]})
assert len(res['contractSuccessors']) == len(base['contractSuccessors']) + 1
assert res['contractPassageSupersessions'] == base['contractPassageSupersessions'] + 3
for k in ('inventorySuccessors', 'selectedInventory', 'inventoryPassageInheritance',
          'inventoryPassageSupersessions', 'generationSources', 'admissionSources', 'inputsVerified'):
    assert res.get(k) == base.get(k), k
out['withHsr2']['unchangedBesidesContractChain'] = True

# --- Refusals. ---------------------------------------------------------------------------------------------
refusals = {}
lock = copy.deepcopy(head_lock)
lock['contractSuccessors'].append(binding(record_pin, subject_pin, 'HSR2-NOLIST', superseded, omit_list=True))
refusals['reviewWithoutSupersededPassages'] = run(m, lock)[0]
lock = copy.deepcopy(head_lock)
lock['contractSuccessors'].append(binding(record_pin, subject_pin, 'HSR2-EMPTY', []))
refusals['reviewWithEmptyList'] = run(m, lock)[0]

ie_raw_lines = arch(IE).decode('utf-8').splitlines()
ids_doc = json.loads(arch(IDS))
raw_before = [ie_raw_lines[807], ie_raw_lines[213], ids_doc['x-opensip-evaluator-profile']['majorLaw']]


def entry_of(path, parent_path, selector):
    for e in json.loads(arch(path)).get('passageOverrides', []) + json.loads(arch(path)).get('passageSupersessions', []):
        if e['parent']['path'] == parent_path and e['selector'] == selector:
            return e
    raise KeyError((path, selector))


def variant(tag, index, **changes):
    """HSR-2 with entry INDEX changed; the review lists the variant's own supersedes objects."""
    body = copy.deepcopy({k: v for k, v in record.items() if k != 'candidates'})
    body['_path'] = DD + 'successor.json'
    body['passageSupersessions'][index].update(changes)
    rp, sp = serve_unit(tag, body, candidates)
    lock = copy.deepcopy(head_lock)
    lock['contractSuccessors'].append(binding(rp, sp, tag, [e['supersedes'] for e in body['passageSupersessions']]))
    return run(m, lock)[0]


for index, label in enumerate(('line808', 'line214', 'majorLaw')):
    refusals['beforeIsRawParentText_' + label] = variant('RAW%d' % index, index, before=raw_before[index])

i1l_pin = [b['record'] for b in head_lock['contractSuccessors'] if b['record']['path'] == I1L][0]
hsr1_pin = [b['record'] for b in head_lock['contractSuccessors'] if b['record']['path'] == HSR1][0]
h214 = entry_of(HSR1, IE, {'line': 214})
i214 = entry_of(I1L, IE, {'line': 214})
hmaj = entry_of(HSR1, IDS, {'jsonPointer': MAJOR})
ie_pin, ids_pin = record['passageSupersessions'][1]['parent'], record['passageSupersessions'][2]['parent']
refusals['entry2NamesHsr1Line214'] = variant(
    'N214H', 1, before=h214['after'], supersedes={'record': hsr1_pin, 'parent': ie_pin, 'selector': {'line': 214}})
refusals['entry2NamesI1lLine214'] = variant(
    'N214I', 1, before=i214['after'], supersedes={'record': i1l_pin, 'parent': ie_pin, 'selector': {'line': 214}})
refusals['entry3NamesHsr1MajorLaw'] = variant(
    'NMAJ', 2, before=hmaj['after'],
    supersedes={'record': hsr1_pin, 'parent': ids_pin, 'selector': {'jsonPointer': MAJOR}})

# After HSR-2: supersede HSR-1's IE:808 again (no longer the current meaning).
h808 = entry_of(HSR1, IE, {'line': 808})
target = {'record': hsr1_pin, 'parent': ie_pin, 'selector': {'line': 808}}
note = serve('SCRATCH-DOUBLE/note.md', b'double supersession probe\n')
body = {'_path': 'SCRATCH-DOUBLE/successor.json', 'schemaVersion': 1, 'standing': 'probe', 'parents': [ie_pin],
        'passageOverrides': [],
        'passageSupersessions': [{'parent': ie_pin, 'selector': {'line': 808}, 'before': h808['after'],
                                  'after': h808['after'] + '\n\n(probe)', 'supersedes': target}]}
rp, sp = serve_unit('DOUBLE', body, [note])
lock = copy.deepcopy(staged)
lock['contractSuccessors'].append(binding(rp, sp, 'DOUBLE', [target]))
refusals['secondSupersessionOfHsr1Line808AfterHsr2'] = run(m, lock)[0]

# After HSR-2: a plain override of IE:808 with other text.
note = serve('SCRATCH-AGAIN/note.md', b'second override probe\n')
body = {'_path': 'SCRATCH-AGAIN/successor.json', 'schemaVersion': 1, 'standing': 'probe', 'parents': [ie_pin],
        'passageOverrides': [{'parent': ie_pin, 'selector': {'line': 808}, 'before': ie_raw_lines[807],
                              'after': ie_raw_lines[807] + '\n\n(probe)'}]}
rp, sp = serve_unit('AGAIN', body, [note])
lock = copy.deepcopy(staged)
lock['contractSuccessors'].append(binding(rp, sp, 'AGAIN', [], omit_list=True))
refusals['plainOverrideOfLine808AfterHsr2'] = run(m, lock)[0]

# The extension route: after HSR-2, a later successor supersedes HSR-2's IE:808 entry and adds one row.
e808 = record['passageSupersessions'][0]
row_h2 = [l for l in e808['after'].split('\n') if l.startswith('| H2 |')][0]
row_h3 = ('| H3 | `native/native-evidence.schemas.v2.json` | `urn:opensip:product-v1:native:evidence-schemas:v2` | `'
          + '0' * 64 + '` | 1 | `SCRATCH-EXTEND/probe-copy.json` | PROBE |')
extended = e808['after'].replace(row_h2, row_h2 + '\n' + row_h3)
assert extended != e808['after']
target = {'record': record_pin, 'parent': ie_pin, 'selector': {'line': 808}}
note = serve('SCRATCH-EXTEND/note.md', b'extension probe\n')
body = {'_path': 'SCRATCH-EXTEND/successor.json', 'schemaVersion': 1, 'standing': 'probe', 'parents': [ie_pin],
        'passageOverrides': [],
        'passageSupersessions': [{'parent': ie_pin, 'selector': {'line': 808}, 'before': e808['after'],
                                  'after': extended, 'supersedes': target}]}
rp, sp = serve_unit('EXTEND', body, [note])
lock = copy.deepcopy(staged)
lock['contractSuccessors'].append(binding(rp, sp, 'EXTEND', [target]))
st_ext, res_ext = run(m, lock)
out['extensionRoute'] = {'status': st_ext,
                         'contractSuccessors': len(res_ext['contractSuccessors']) if res_ext else None,
                         'contractPassageSupersessions': res_ext['contractPassageSupersessions'] if res_ext else None}
assert st_ext == 'PASS', st_ext

expected = {
    'reviewWithoutSupersededPassages': 'REFUSED: contract passage supersession is not listed by its review',
    'reviewWithEmptyList': 'REFUSED: contract review superseded passages differ from the record',
    'beforeIsRawParentText_line808': 'REFUSED: passage supersession before text differs from the superseded meaning',
    'beforeIsRawParentText_line214': 'REFUSED: passage supersession before text differs from the superseded meaning',
    'beforeIsRawParentText_majorLaw': 'REFUSED: passage supersession before text differs from the superseded meaning',
    'entry2NamesHsr1Line214': 'REFUSED: double supersession: the named passage is not the current meaning',
    'entry2NamesI1lLine214': 'REFUSED: double supersession: the named passage is not the current meaning',
    'entry3NamesHsr1MajorLaw': 'REFUSED: double supersession: the named passage is not the current meaning',
    'secondSupersessionOfHsr1Line808AfterHsr2': 'REFUSED: double supersession: the named passage is not the current meaning',
    'plainOverrideOfLine808AfterHsr2': 'REFUSED: conflicting contract passage overrides',
}
out['refusals'] = refusals
out['refusalsAsExpected'] = refusals == expected
text = json.dumps(out, indent=1) + '\n'
if out_path:
    Path(out_path).write_text(text, encoding='utf-8')
print(text, end='')
assert out['refusalsAsExpected'], refusals
