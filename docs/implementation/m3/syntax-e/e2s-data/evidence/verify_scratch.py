"""Local binding check for E2S-DATA-1: the product's own verify_design.py and the generator's own check, with every
changed input served from memory.

Usage: verify_scratch.py [--staged FOLDER] [--out PATH] [--cache DIR] [--arch ARCH_REPO] [--prod PROD_REPO]
- ARCH_REPO and PROD_REPO default to /Users/sb/code/opensip-ai/opensip_arch and
  /Users/sb/code/opensip-ai/opensip-rebase-scratch. Both are only read, with `git show`; nothing is checked out, written
  or built there. The architecture repository is read at f18ad99b and the product at 26eddb2a (which holds the real mapping-file
  edits; 0316f0a1 is read only for the unedited mapping files the refusals start from), never from a working tree.
- FOLDER holds the staged record (default: the folder above this script).
- PATH after --out receives the report (default: nothing is written; the report is printed). It must not be inside FOLDER.
- DIR after --cache keeps a copy of each `git show` read of the architecture repository (a scratch folder).
Run it with python3 -I -B. It is Python only and runs no cargo.

How it runs: tools/verify_design.py at the product commit is loaded and executed in memory with two of its functions
replaced; the rest of the file is the product's own text. Its `pinned_bytes`
(the read of an architecture file) is replaced by a reader that serves the staged record, its candidates and a scratch
subject manifest, review and assent from memory and reads everything else with `git show f18ad99b:<path>`. Its
`relative_file` is replaced, for the implementation root only, by a reader of `git show 26eddb2a:<path>`, whose
`schemas/source-map.json` and `schemas/admission-source-map.json` already hold the real edits (moved-source paths
repointed to the accepted copies); this script checks that they equal the edits it computes from 0316f0a1 by sha256.
Because `pinned_bytes` is replaced, the digest and length checks that every architecture read goes through (in the PASS and in
refusal (a), `copyBytesDifferFromItsPin`) are this script's own reader's code, not verify_design.py's: refusal (a) tests that
reader's check. Overlays are used only by the refusals. The generator's check is not re-stated: the text of lines
`accepted = ...` to `raise ValueError('generator closure is not selected ...')` of tools/generate_contracts.py at the
product commit is cut from that file by its own text and executed on the verifier's result.

Reports: (0) the baseline lock (record not yet in the lock) without an implementation; (1) the baseline with the product
as it is (refused: the edited maps name copies the lock does not yet accept); (2) the record appended (PASS); (3) the generator's check on (0) and on (2); (4) refusals; (5) pins inside the
selected files against the product files they name.
"""
import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
import textwrap
from pathlib import Path

args = list(sys.argv[1:])


def opt(name, default):
    if name in args:
        i = args.index(name)
        value = args[i + 1]
        del args[i:i + 2]
        return value
    return default


STAGED = Path(opt('--staged', str(Path(__file__).resolve().parents[1])))
OUT = opt('--out', None)
CACHE = opt('--cache', None)
A = opt('--arch', '/Users/sb/code/opensip-ai/opensip_arch')
P = opt('--prod', '/Users/sb/code/opensip-ai/opensip-rebase-scratch')
assert not args, 'unknown arguments: %r' % args
AREV, PREV, PBASE = 'f18ad99b', '26eddb2a', '12cce1b8'
BASE0 = '0316f0a1'   # the product before the mapping-file edits (P2a head); PREV holds the real edits
UNIT = 'docs/implementation/m3/syntax-e/e2s-data/'
ADMISSION = 'schemas/admission-registry.json'
CLOSURE = 'tools/contracts/generator-closure.json'
SMAP = 'schemas/source-map.json'
AMAP = 'schemas/admission-source-map.json'
IMPL = Path('/E2S-DATA-SCRATCH-IMPLEMENTATION-ROOT')     # a sentinel: nothing is read from this path
if STAGED.resolve() in Path(OUT).resolve().parents if OUT else False:
    raise SystemExit('--out must not be inside the record folder')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def pin_bytes(path, b):
    return {'path': path, 'bytes': len(b), 'sha256': sha(b)}


def git(repo, *a):
    return subprocess.run(['git', '-C', repo, *a], check=True, capture_output=True).stdout


def prod(rev, path):
    return git(P, 'show', '%s:%s' % (rev, path))


def arch_git(path):
    raw = git(A, 'show', '%s:%s' % (AREV, path))
    if raw.startswith(b'version https://git-lfs.github.com/spec/v1\n'):
        fields = dict(line.split(' ', 1) for line in raw.decode().strip().split('\n'))
        oid = fields['oid'].split(':', 1)[1]
        content = Path(A, '.git/lfs/objects', oid[:2], oid[2:4], oid).read_bytes()
        assert sha(content) == oid and len(content) == int(fields['size']), path
        return content
    return raw


def arch(path):
    cached = Path(CACHE, sha(path.encode())) if CACHE else None
    if cached is not None and cached.exists():
        return cached.read_bytes()
    raw = arch_git(path)
    if cached is not None:
        cached.write_bytes(raw)
    return raw


def dump(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


tool_raw = prod(PREV, 'tools/verify_design.py')
gen_raw = prod(PREV, 'tools/generate_contracts.py')
lock_raw = prod(PREV, 'design-lock.json')
head_lock = json.loads(lock_raw)
served, arch_cache, impl_over = {}, {}, {}


def load():
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader('vd', loader=None))
    exec(compile(tool_raw, 'tools/verify_design.py', 'exec'), m.__dict__)
    original_relative_file = m.relative_file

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

    class Reader:
        def __init__(self, raw):
            self.raw = raw

        def read_bytes(self):
            return self.raw

    def relative_file(root, value):
        if root != IMPL:
            return original_relative_file(root, value)
        if not isinstance(value, str) or not value or value.startswith('/') or '..' in value.split('/'):
            raise m.DesignError('noncanonical path: %r' % (value,))
        if value in impl_over:
            return Reader(impl_over[value])
        try:
            return Reader(prod(PREV, value))
        except subprocess.CalledProcessError:
            raise m.DesignError('missing or escaping regular file: %s' % value)
    m.pinned_bytes = pinned_bytes
    m.relative_file = relative_file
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


def unit(tag, body, candidate_pins):
    record_pin = serve(UNIT + 'successor.json', dump(dict(body, candidates=candidate_pins)))
    members = sorted(candidate_pins + [record_pin], key=lambda r: r['path'])
    subject_pin = serve('SCRATCH-%s/subject.json' % tag, (json.dumps({'schemaVersion': 1, 'files': members},
                                                                      indent=2) + '\n').encode())
    return record_pin, subject_pin


# --- The staged record and its candidates. ---
record_raw = (STAGED / 'successor.json').read_bytes()
record = json.loads(record_raw)
assert record['passageOverrides'] == [] and 'passageSupersessions' not in record
record_pin = serve(UNIT + 'successor.json', record_raw)
candidates = [serve(c['path'], (STAGED / c['path'][len(UNIT):]).read_bytes()) for c in record['candidates']]
assert candidates == record['candidates'], 'a candidate differs from its pin'
body = {k: v for k, v in record.items() if k != 'candidates'}
subject_members = sorted(candidates + [record_pin], key=lambda r: r['path'])
subject_pin = serve('SCRATCH-E2S/subject.json', (json.dumps({'schemaVersion': 1, 'files': subject_members},
                                                             indent=2) + '\n').encode())
admission_copy = [c for c in candidates if c['path'] == UNIT + 'product/' + ADMISSION][0]
closure_copy = [c for c in candidates if c['path'] == UNIT + 'product/' + CLOSURE][0]
adm_raw = served[(admission_copy['path'], admission_copy['sha256'])]
clo_raw = served[(closure_copy['path'], closure_copy['sha256'])]
assert adm_raw == prod(PREV, ADMISSION) and clo_raw == prod(PREV, CLOSURE)

# --- The accepted copies of the moved schema sources, by sha256. ---
tree = [n for n in git(A, 'ls-tree', '-r', '--name-only', AREV).decode().split('\n') if n]
old_rows = {r['sourcePath']: r for r in json.loads(prod(PBASE, ADMISSION))['sources']}
new_rows = {r['sourcePath']: r for r in json.loads(adm_raw)['sources']}
accepted_copy = {}
for path in new_rows:
    if old_rows[path] != new_rows[path]:
        leaf = '/product/' + path
        found = [n for n in tree if n.endswith(leaf) and sha(arch(n)) == new_rows[path]['sha256']]
        assert len(found) == 1, (path, found)
        accepted_copy[path] = found[0]


def repointed(raw, new_registry_path=None, keep=()):
    """RAW (a mapping file) with each moved source's architectureSource.path set to its accepted copy."""
    value = json.loads(raw)
    assert dump(value) == raw, 'the mapping file is not in the canonical two-space form'
    if new_registry_path is not None:
        value['registryArchitectureSource']['path'] = new_registry_path
    for row in value['sources']:
        p = row['implementationPath']
        if p in accepted_copy and p not in keep:
            assert row['architectureSource']['sha256'] == new_rows[p]['sha256']
            row['architectureSource']['path'] = accepted_copy[p]
    return dump(value)


smap_in_src = {r['implementationPath'] for r in json.loads(prod(PREV, SMAP))['sources']}
edited_smap = repointed(prod(BASE0, SMAP))
edited_amap = repointed(prod(BASE0, AMAP), UNIT + 'product/' + ADMISSION)
assert edited_smap == prod(PREV, SMAP) and edited_amap == prod(PREV, AMAP), 'the real mapping edits differ from the computed ones'
only_brief_amap = None        # the admission map with the registry path and no row repointed (made below)
amap_value = json.loads(prod(BASE0, AMAP))
amap_value['registryArchitectureSource']['path'] = UNIT + 'product/' + ADMISSION
only_brief_amap = dump(amap_value)

out = {'productRev': git(P, 'rev-parse', PREV).decode().strip(), 'architectureRev': git(A, 'rev-parse', AREV).decode().strip(),
       'tool': pin_bytes('tools/verify_design.py@' + PREV, tool_raw), 'lock': pin_bytes('design-lock.json@' + PREV, lock_raw),
       'record': record_pin, 'subject': subject_pin,
       'movedSourcesAndTheirAcceptedCopies': accepted_copy,
       'sourceMapRowsRepointed': sorted(p for p in accepted_copy if p in smap_in_src),
       'admissionSourceMapRowsRepointed': sorted(accepted_copy)}
m = load()


def with_files(files, fn):
    impl_over.clear()
    impl_over.update(files)
    try:
        return fn()
    finally:
        impl_over.clear()


# (0) the baseline lock, no implementation.
st0, base = run(m, head_lock)
assert st0 == 'PASS', st0
out['0_baselineNoImplementation'] = {'status': st0, 'contractSuccessors': len(base['contractSuccessors']),
                                      'contractPassageSupersessions': base['contractPassageSupersessions']}
# (1) the baseline lock with the product as it is (the real edits, the record not yet in the lock).
st1, _ = with_files({}, lambda: run(m, head_lock, IMPL))
out['1_baselineWithProductAsItIs'] = st1

staged = copy.deepcopy(head_lock)
staged['contractSuccessors'].append(binding(record_pin, subject_pin, 'E2S'))
FILES = {}     # the product's own mapping files are the edited ones
# (2) the record appended.
st2, res = with_files(FILES, lambda: run(m, staged, IMPL))
st2b, _ = run(m, staged)
mine = res['contractSuccessors'][-1] if res else None
out['2_recordAppended'] = {'status': st2, 'statusWithoutImplementation': st2b}
assert st2 == 'PASS' and st2b == 'PASS', (st2, st2b)
out['2_recordAppended'].update({
    'contractSuccessors': len(res['contractSuccessors']),
    'contractPassageSupersessions': res['contractPassageSupersessions'],
    'selected': mine['selected'], 'inputs': [r['path'] for r in mine['inputs']],
    'passageOverrides': len(mine['passageOverrides']), 'passageSupersessions': len(mine['passageSupersessions']),
    'generationSources': res['generationSources'], 'admissionSources': res['admissionSources']})
assert len(res['contractSuccessors']) == len(base['contractSuccessors']) + 1
assert res['contractPassageSupersessions'] == base['contractPassageSupersessions']
assert [r['path'] for r in mine['inputs']] == [c['path'] for c in candidates]

# (3) the generator's own lines, cut from tools/generate_contracts.py by their text and executed.
gen_lines = gen_raw.decode('utf-8').split('\n')
first = next(i for i, t in enumerate(gen_lines) if t.strip().startswith('accepted = [row for unit in approval'))
last = next(i for i, t in enumerate(gen_lines) if i > first and "raise ValueError('generator closure is not selected" in t)
snippet = textwrap.dedent('\n'.join(gen_lines[first:last + 1]))
registry = json.loads(prod(PREV, 'schemas/registry.json'))
assert len(registry['recipes']) == 1 and registry['recipes'][0]['recipeId'] == 'contracts-v1'
recipe = registry['recipes'][0]
closure_raw = prod(PREV, CLOSURE)
assert sha(closure_raw) == recipe['generatorClosureSha256']     # the generator's line `admission.checked(...)`, restated


def generator_check(approval):
    try:
        exec(snippet, {'approval': approval, 'recipe': recipe, 'closure_raw': closure_raw})
        return 'ACCEPTED'
    except ValueError as exc:
        return 'REFUSED: ' + str(exc)


out['3_generatorCheck'] = {'source': 'tools/generate_contracts.py at ' + PREV + ', lines %d to %d, executed as text' % (first + 1, last + 1),
                           'onBaselineLock': generator_check(base), 'onRecordAppended': generator_check(res)}
assert out['3_generatorCheck']['onRecordAppended'] == 'ACCEPTED'

# (4) refusals.
refusals = {}


def with_unit(tag, body_, pins, files, lock=None):
    rp, sp = unit(tag, body_, pins)
    lk = copy.deepcopy(lock if lock is not None else head_lock)
    lk['contractSuccessors'].append(binding(rp, sp, tag))
    return with_files(files, lambda: run(m, lk, IMPL))[0]


# a. a copy whose bytes differ from its pin (tests this script's own digest check in `pinned_bytes`, not the verifier's)
good = clo_raw
served[(closure_copy['path'], closure_copy['sha256'])] = good[:-2] + (b'x' if good[-2:-1] != b'x' else b'y') + good[-1:]
try:
    lk = copy.deepcopy(head_lock)
    lk['contractSuccessors'].append(binding(record_pin, subject_pin, 'BYTES'))
    refusals['copyBytesDifferFromItsPin'] = with_files(FILES, lambda: run(m, lk, IMPL))[0]
finally:
    served[(closure_copy['path'], closure_copy['sha256'])] = good
# b. the record without the admission registry copy (its path in the admission map, but not accepted)
refusals['recordWithoutAdmissionRegistryCopy'] = with_unit(
    'NOADM', body, [c for c in candidates if c != admission_copy], FILES)
# c. the old admission registry path kept in the admission source map
old_path = json.loads(prod(BASE0, AMAP))['registryArchitectureSource']['path']
refusals['oldAdmissionRegistryPathKept'] = with_files(
    {SMAP: edited_smap, AMAP: repointed(prod(BASE0, AMAP), old_path)}, lambda: run(m, staged, IMPL))[0]
# d. one old path kept in source-map.json, then in admission-source-map.json
one = sorted(p for p in accepted_copy if p in smap_in_src)[0]
refusals['oneOldSourceMapPathKept'] = with_files(
    {SMAP: repointed(prod(BASE0, SMAP), keep=(one,)), AMAP: edited_amap}, lambda: run(m, staged, IMPL))[0]
refusals['oneOldAdmissionSourceMapPathKept'] = with_files(
    {SMAP: edited_smap, AMAP: repointed(prod(BASE0, AMAP), UNIT + 'product/' + ADMISSION, keep=(one,))},
    lambda: run(m, staged, IMPL))[0]
# e. only the edits the first request named: the registry path and source-map.json, no admission-source-map row
refusals['admissionSourceMapRowsNotRepointed'] = with_files(
    {SMAP: edited_smap, AMAP: only_brief_amap}, lambda: run(m, staged, IMPL))[0]
# f. a parent that is not accepted (the architecture law file)
law = 'docs/implementation/m3/syntax-e/hsr/PROPOSAL-r3.md'
refusals['parentNotAccepted'] = with_unit(
    'PARENT', dict(body, parents=sorted(body['parents'] + [pin_bytes(law, arch(law))], key=lambda r: r['path'])),
    candidates, FILES)
out['4_refusals'] = refusals
expected = {
    'copyBytesDifferFromItsPin': 'REFUSED: design digest mismatch: ' + closure_copy['path'],
    'recordWithoutAdmissionRegistryCopy': 'REFUSED: admission source is not selected by accepted design',
    'oldAdmissionRegistryPathKept': 'REFUSED: admission source is not selected by accepted design',
    'oneOldSourceMapPathKept': 'REFUSED: generation source is not selected by accepted design',
    'oneOldAdmissionSourceMapPathKept': 'REFUSED: admission source is not selected by accepted design',
    'admissionSourceMapRowsNotRepointed': 'REFUSED: admission source is not selected by accepted design',
    'parentNotAccepted': 'REFUSED: contract parent is not an accepted base or selected inventory',
}
out['4_refusalsAsExpected'] = refusals == expected

# (5) pins inside the selected files against the product files they name (at the product commit; and, for the closure,
# against the scratch source-map.json that the binding would put there).
closure = json.loads(clo_raw)
mismatch, mismatch_after, not_in_git = [], [], []
for row in closure['files']:
    try:
        raw = prod(PREV, row['path'])
    except subprocess.CalledProcessError:
        not_in_git.append(row['path'])      # a toolchain file that git does not hold: not checked here
        continue
    if pin_bytes(row['path'], raw) != row:
        mismatch.append(row['path'])
    after = edited_smap if row['path'] == SMAP else edited_amap if row['path'] == AMAP else raw
    if pin_bytes(row['path'], after) != row:
        mismatch_after.append(row['path'])
adm = json.loads(adm_raw)
adm_mismatch = [r['sourcePath'] for r in adm['sources'] if pin_bytes(r['sourcePath'], prod(PREV, r['sourcePath'])) !=
                {'path': r['sourcePath'], 'bytes': r['bytes'], 'sha256': r['sha256']}]
out['5_pins'] = {
    'closureRowsNotInProductGitNotChecked': len(not_in_git),
    'closureRowsThatDifferFromProductFilesAtProductCommit': mismatch,
    'closureRowsThatWouldDifferAfterTheMappingEdits': mismatch_after,
    'sourceMapAfterEdit': pin_bytes(SMAP, edited_smap), 'closureRowForSourceMap': [r for r in closure['files'] if r['path'] == SMAP][0],
    'admissionRegistrySourceRowsThatDifferFromProductFiles': adm_mismatch,
    'registryRecipeClosureSha256EqualsClosureCopy': recipe['generatorClosureSha256'] == sha(clo_raw)}

text = json.dumps(out, indent=1) + '\n'
if OUT:
    Path(OUT).write_text(text, encoding='utf-8')
print(text, end='')
assert out['4_refusalsAsExpected'], refusals
