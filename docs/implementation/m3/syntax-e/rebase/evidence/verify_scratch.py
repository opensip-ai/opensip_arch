"""Local binding check for the rebase record: the product's own verify_design with a scratch subject, review and assent.

Usage: verify_scratch.py (WORKTREE | --lock-only) [--out PATH] [--staged FOLDER] [--subject-copy PATH] [--cache DIR]
                         [--arch ARCH_REPO] [--prod PROD_REPO]
- ARCH_REPO and PROD_REPO default to /Users/sb/code/opensip-ai/opensip_arch and /Users/sb/code/opensip-ai/opensip.
- WORKTREE is a throwaway detached worktree of the product at 9123d12e. Never run this in the product checkout:
  the script rewrites the worktree's design-lock.json (it refuses the product checkout and restores the file on exit).
  The worktree's own tools/verify_design.py is loaded unchanged (it must equal HEAD's bytes) and runs with the
  worktree as implementation, and without it.
- --lock-only needs no worktree: it reads tools/verify_design.py and design-lock.json from the product with
  read-only `git show 9123d12e:...`, writes nothing there, and runs the verifier without an implementation.
- FOLDER holds the staged record and its candidates (default: the folder above this script).
- PATH after --subject-copy, if given, receives a copy of the scratch subject manifest (it is never written into the
  record's folder).
- DIR after --cache, if given, is a scratch folder that keeps a copy of each `git show` read of the architecture
  repository, so a second run does not start the git processes again (it holds nothing else).
Run it with python3 -I -B. It is Python only and runs no cargo.

The staged record, its candidates, a scratch subject manifest, a scratch review and a scratch assent are served from
memory by an overlay of pinned_bytes. Every other pinned file is read from the architecture repository with read-only
`git show d17850f5:path` (never from its working tree). The literal verify_design command line is not run: it reads
the architecture working tree.

It reports:
- the baseline: the overlay run on HEAD's lock (PASS);
- the rebase appended as the next contract successor: PASS; one more contract successor, no more passage supersessions,
  every other counter equal to the baseline;
- refusals, each on HEAD's lock plus the record or a variant of it:
  * a candidate whose served bytes differ from its pin;
  * a record whose candidate pin differs from the subject manifest's;
  * a subject manifest that omits a candidate;
  * a parent pin that names a file that is not accepted;
  * a parent pin with other bytes than the accepted ones;
  * a candidate that reuses an accepted path;
  * a review that names another subject manifest;
  * the record placed before HSR-2 (its HSR-2 parent is not yet bound).
The passage-supersession refusals of the HSR-2 script are not repeated: this record has no passage entry.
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


lock_only = '--lock-only' in args
if lock_only:
    args.remove('--lock-only')
out_path = opt('--out', None)
STAGED = Path(opt('--staged', str(Path(__file__).resolve().parents[1])))
subject_copy = opt('--subject-copy', None)
CACHE = opt('--cache', None)
A = opt('--arch', '/Users/sb/code/opensip-ai/opensip_arch')
AREV = 'd17850f5'
PRODUCT = opt('--prod', '/Users/sb/code/opensip-ai/opensip')
PREV = '9123d12e'
UNIT = 'docs/implementation/m3/syntax-e/rebase/'
HSR2 = 'docs/implementation/m3/syntax-e/hsr/hsr-2/successor.json'
if lock_only:
    assert not args, 'use --lock-only or a worktree, not both'
    W = None
else:
    W = Path(args[0])
    assert W.resolve() != Path(PRODUCT).resolve(), 'not in the main checkout'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def pin_bytes(path, b):
    return {'path': path, 'bytes': len(b), 'sha256': sha(b)}


def git(*a):
    return subprocess.run(['git', '-C', str(W if W else PRODUCT), *a], check=True, capture_output=True).stdout


def arch(path):
    cached = Path(CACHE, hashlib.sha256(path.encode()).hexdigest()) if CACHE else None
    if cached is not None and cached.exists():
        return cached.read_bytes()
    raw = arch_git(path)
    if cached is not None:
        cached.write_bytes(raw)
    return raw


def arch_git(path):
    raw = subprocess.run(['git', '-C', A, 'show', '%s:%s' % (AREV, path)], check=True, capture_output=True).stdout
    if raw.startswith(b'version https://git-lfs.github.com/spec/v1\n'):
        # A Git LFS pointer: the content is addressed by the oid in the pointer, read from the repository's own
        # LFS object store (read only), never from the working tree.
        fields = dict(line.split(' ', 1) for line in raw.decode().strip().split('\n'))
        oid = fields['oid'].split(':', 1)[1]
        content = Path(A, '.git/lfs/objects', oid[:2], oid[2:4], oid).read_bytes()
        assert sha(content) == oid and len(content) == int(fields['size']), path
        return content
    return raw


if lock_only:
    tool_raw = git('show', PREV + ':tools/verify_design.py')
    head_lock_raw = git('show', PREV + ':design-lock.json')
    head_rev = git('rev-parse', PREV).decode().strip()
else:
    head_rev = git('rev-parse', 'HEAD').decode().strip()
    assert head_rev.startswith(PREV), 'the worktree is not at ' + PREV
    tool_raw = (W / 'tools/verify_design.py').read_bytes()
    assert tool_raw == git('show', 'HEAD:tools/verify_design.py')
    head_lock_raw = git('show', 'HEAD:design-lock.json')
    assert json.loads((W / 'design-lock.json').read_bytes()) == json.loads(head_lock_raw), 'worktree lock already edited'
    import atexit
    atexit.register(lambda: (W / 'design-lock.json').write_bytes(head_lock_raw))  # leave the worktree as found
head_lock = json.loads(head_lock_raw)

served, arch_cache = {}, {}


def load():
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader('vd', loader=None))
    exec(compile(tool_raw, 'tools/verify_design.py', 'exec'), m.__dict__)

    def pinned_bytes(root, row):
        if isinstance(row, dict) and (row.get('path'), row.get('sha256')) in served:
            data = served[(row['path'], row['sha256'])]
            if sha(data) != row['sha256']:
                raise m.DesignError('design digest mismatch: %s' % row['path'])
            if len(data) != row['bytes']:
                raise m.DesignError('design length mismatch: %s' % row['path'])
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


def binding(record_pin, subject_pin, tag, wrong_manifest=False):
    review = {'verdict': 'ACCEPT-DESIGN-UNIT', 'requiredFindings': [],
              'subjectManifestSha256': sha(b'another manifest') if wrong_manifest else subject_pin['sha256']}
    rpin = serve('SCRATCH-%s/review.json' % tag, json.dumps(review).encode())
    apin = serve('SCRATCH-%s/assent.json' % tag, json.dumps(
        {'status': 'ACCEPTED-DESIGN-UNIT', 'rootSubstantiveAssent': True, 'requiredUnitFindings': [],
         'subjectManifest': subject_pin, 'independentReview': rpin, 'acceptedSuccessor': record_pin}).encode())
    return {'record': record_pin, 'subjectManifest': subject_pin, 'review': rpin, 'assent': apin}


def run(m, lock, implementation=None):
    try:
        return 'PASS', m.verify(Path(A), lock, implementation)
    except m.DesignError as exc:
        return 'REFUSED: ' + str(exc), None


def unit(tag, body, candidate_pins, subject_candidates=None):
    """Serve a record body with CANDIDATE_PINS as its candidates; the subject lists SUBJECT_CANDIDATES (default: the same)."""
    record_pin = serve(UNIT + 'successor.json', (json.dumps(dict(body, candidates=candidate_pins), indent=2,
                                                              ensure_ascii=False) + '\n').encode('utf-8'))
    members = sorted((subject_candidates if subject_candidates is not None else candidate_pins) + [record_pin],
                     key=lambda r: r['path'])
    subject_pin = serve('SCRATCH-%s/subject.json' % tag, (json.dumps({'schemaVersion': 1, 'files': members},
                                                                      indent=2) + '\n').encode())
    return record_pin, subject_pin


# --- The staged record and its candidates. ---------------------------------------------------------------
record_raw = (STAGED / 'successor.json').read_bytes()
record = json.loads(record_raw)
record_pin = serve(UNIT + 'successor.json', record_raw)
candidates = [serve(c['path'], (STAGED / c['path'][len(UNIT):]).read_bytes()) for c in record['candidates']]
assert candidates == record['candidates'], 'a candidate differs from its pin'
assert record['passageOverrides'] == [] and 'passageSupersessions' not in record
subject = {'schemaVersion': 1, 'files': sorted(candidates + [record_pin], key=lambda r: r['path'])}
subject_raw = (json.dumps(subject, indent=2) + '\n').encode()
subject_pin = serve('SCRATCH-REBASE/subject.json', subject_raw)
if subject_copy:
    Path(subject_copy).write_bytes(subject_raw)
body = {k: v for k, v in record.items() if k != 'candidates'}

out = {'productRev': head_rev, 'mode': 'lock-only' if lock_only else 'worktree', 'tmpdir': os.environ.get('TMPDIR'),
       'tool': pin_bytes('tools/verify_design.py@' + PREV, tool_raw),
       'headLock': pin_bytes('design-lock.json@' + PREV, head_lock_raw),
       'rebase': {'record': record_pin, 'subject': subject_pin}}
m = load()
st, base = run(m, head_lock, W)
assert st == 'PASS', st
out['baseline'] = {'status': st, 'contractSuccessors': len(base['contractSuccessors']),
                   'contractPassageSupersessions': base['contractPassageSupersessions'],
                   'generationSources': base.get('generationSources', {}).get('sourcesVerified'),
                   'admissionSources': base.get('admissionSources', {}).get('sourcesVerified'),
                   'admissionAliases': base.get('admissionSources', {}).get('aliasesVerified')}

staged = copy.deepcopy(head_lock)
staged['contractSuccessors'].append(binding(record_pin, subject_pin, 'REBASE'))
if lock_only:
    staged = m.decode(json.dumps(staged, indent=2, ensure_ascii=False).encode('utf-8') + b'\n')
    st, res = run(m, staged)
    st_noimpl = st
else:
    (W / 'design-lock.json').write_text(json.dumps(staged, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    staged = m.decode((W / 'design-lock.json').read_bytes())
    st, res = run(m, staged, W)
    st_noimpl, _ = run(m, staged)
out['withRebase'] = {'status': st, 'statusWithoutImplementation': st_noimpl}
assert st == 'PASS' and st_noimpl == 'PASS', (st, st_noimpl)
mine = res['contractSuccessors'][-1]
out['withRebase'].update({
    'contractSuccessors': len(res['contractSuccessors']),
    'contractPassageSupersessions': res['contractPassageSupersessions'],
    'selected': mine['selected'], 'inputs': [r['path'] for r in mine['inputs']],
    'passageOverrides': len(mine['passageOverrides']), 'passageSupersessions': len(mine['passageSupersessions'])})
assert len(res['contractSuccessors']) == len(base['contractSuccessors']) + 1
assert res['contractPassageSupersessions'] == base['contractPassageSupersessions']
assert mine['passageOverrides'] == [] and mine['passageSupersessions'] == []
assert [r['path'] for r in mine['inputs']] == [c['path'] for c in candidates]
for k in ('inventorySuccessors', 'selectedInventory', 'inventoryPassageInheritance', 'inventoryPassageSupersessions',
          'generationSources', 'admissionSources', 'inputsVerified'):
    assert res.get(k) == base.get(k), k
out['withRebase']['unchangedBesidesContractChain'] = True

# --- Refusals. ---------------------------------------------------------------------------------------------
refusals = {}
copy_pin = [c for c in candidates if c['path'].endswith('/product/schemas/sources/native-v2.schema.json')][0]
other_copy = [c for c in candidates if c['path'].endswith('/product/schemas/sources/identity-v3.schema.json')][0]
good = served[(copy_pin['path'], copy_pin['sha256'])]


def with_unit(tag, body_, pins, subject_pins=None, wrong_manifest=False, lock=None):
    rp, sp = unit(tag, body_, pins, subject_pins)
    lk = copy.deepcopy(lock if lock is not None else head_lock)
    lk['contractSuccessors'].append(binding(rp, sp, tag, wrong_manifest))
    return run(m, lk)[0]


# 1. A candidate whose served bytes differ from its pin.
served[(copy_pin['path'], copy_pin['sha256'])] = good[:-2] + (b'x' if good[-2:-1] != b'x' else b'y') + good[-1:]
try:
    lock = copy.deepcopy(head_lock)
    lock['contractSuccessors'].append(binding(record_pin, subject_pin, 'BYTES'))
    refusals['copyBytesDifferFromItsPin'] = run(m, lock)[0]
finally:
    served[(copy_pin['path'], copy_pin['sha256'])] = good
# 2. The record's candidate pin differs from the subject manifest's.
changed = serve(copy_pin['path'], good + b' ')
refusals['candidatePinDiffersFromSubject'] = with_unit(
    'PIN', body, [changed if c == copy_pin else c for c in candidates], candidates)
# 3. The subject manifest omits a candidate.
refusals['subjectOmitsACandidate'] = with_unit('OMIT', body, candidates, [c for c in candidates if c != other_copy])
# 4. A parent pin that names a file that is not accepted (the law file of the architecture repository).
law = 'docs/implementation/m3/syntax-e/hsr/PROPOSAL-r3.md'
refusals['parentNotAccepted'] = with_unit(
    'PARENT', dict(body, parents=sorted(body['parents'] + [pin_bytes(law, arch(law))], key=lambda r: r['path'])),
    candidates)
# 5. A parent pin with other bytes than the accepted ones.
wrong = dict(body['parents'][0], sha256=sha(b'other bytes'))
refusals['parentWithOtherBytes'] = with_unit('WRONGP', dict(body, parents=[wrong] + body['parents'][1:]), candidates)
# 6. A candidate that reuses an accepted path (an earlier record's candidate).
reused_path = 'docs/implementation/m3/syntax-e/syn-1f/product/schemas/sources/enumeration-plan-v1.schema.json'
refusals['candidateReusesAnAcceptedPath'] = with_unit(
    'REUSE', body, sorted(candidates + [pin_bytes(reused_path, arch(reused_path))], key=lambda r: r['path']))
# 7. A review that names another subject manifest.
refusals['reviewNamesAnotherManifest'] = with_unit('MANIFEST', body, candidates, wrong_manifest=True)
# 8. The record placed before HSR-2: its HSR-2 parent is not yet bound.
earlier = copy.deepcopy(head_lock)
assert earlier['contractSuccessors'][-1]['record']['path'] == HSR2
earlier['contractSuccessors'] = earlier['contractSuccessors'][:-1]
refusals['placedBeforeHsr2'] = with_unit('EARLY', body, candidates, lock=earlier)

expected = {
    'copyBytesDifferFromItsPin': 'REFUSED: design digest mismatch: ' + copy_pin['path'],
    'candidatePinDiffersFromSubject': 'REFUSED: contract candidate pin differs from reviewed subject',
    'subjectOmitsACandidate': 'REFUSED: contract candidates do not cover the reviewed subject',
    'parentNotAccepted': 'REFUSED: contract parent is not an accepted base or selected inventory',
    'parentWithOtherBytes': 'REFUSED: contract parent is not an accepted base or selected inventory',
    'candidateReusesAnAcceptedPath': 'REFUSED: contract candidate reuses an accepted path',
    'reviewNamesAnotherManifest': 'REFUSED: contract review names a different manifest',
    'placedBeforeHsr2': 'REFUSED: contract parent is not an accepted base or selected inventory',
}
out['refusals'] = refusals
out['refusalsAsExpected'] = refusals == expected
text = json.dumps(out, indent=1) + '\n'
if out_path:
    Path(out_path).write_text(text, encoding='utf-8')
print(text, end='')
assert out['refusalsAsExpected'], refusals
