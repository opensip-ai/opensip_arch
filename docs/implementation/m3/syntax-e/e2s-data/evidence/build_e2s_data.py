"""Build E2S-DATA-1 (E2s's data files), deterministically.

Usage: build_e2s_data.py [--out FOLDER] [--check] [--arch ARCH_REPO] [--prod PROD_REPO]
- FOLDER is the record's folder (default: the folder above this script). It receives product/<two copies>,
  README.md and successor.json. The evidence scripts are not touched. --check compares instead of writing.
- ARCH_REPO and PROD_REPO default to /Users/sb/code/opensip-ai/opensip_arch and
  /Users/sb/code/opensip-ai/opensip-rebase-scratch.
- Every input is read with read-only `git show`: the architecture repository at f18ad99b, the product repository at
  26eddb2a (the commit whose bytes are copied; it holds the real mapping-file edits), at 0316f0a1 (the P2a head, read only for
  the mapping files as they were before the edits) and at 12cce1b8 (the "before" bytes, product main). No working tree is
  read and nothing is written to either repository. Run with python3 -I -B.

The two copies are the product files `tools/contracts/generator-closure.json` and `schemas/admission-registry.json`
exactly as `git show 26eddb2a:<path>` prints them. Each is read back and compared with a second `git show` after
it is written. The parent of each copy is the one accepted architecture copy whose bytes equal the file's bytes at
12cce1b8 (the build stops if there is none or more than one). No digest, length, line number or count is typed
here: every value in README.md and successor.json is read from a file or computed from one.
"""
import argparse
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCH = '/Users/sb/code/opensip-ai/opensip_arch'
PROD = '/Users/sb/code/opensip-ai/opensip-rebase-scratch'
AREV = 'f18ad99b'
PREV = '26eddb2a'
BASE0 = '0316f0a1'
PBASE = '12cce1b8'

UNIT_NAME = 'E2S-DATA-1'
SE = 'docs/implementation/m3/syntax-e'
UNIT = SE + '/e2s-data'
CLOSURE = 'tools/contracts/generator-closure.json'
ADMISSION = 'schemas/admission-registry.json'
SELECTED = [ADMISSION, CLOSURE]            # sorted
GENERATOR = 'tools/generate_contracts.py'
VERIFIER = 'tools/verify_design.py'
SOURCE_MAP = 'schemas/source-map.json'
ADMISSION_MAP = 'schemas/admission-source-map.json'
REGISTRY = 'schemas/registry.json'
CARRIERS = 'schemas/wire/native-carriers-v1.json'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def run(repo, *args):
    return subprocess.run(['git', '-C', repo, *args], check=True, capture_output=True).stdout


def arch_show(repo, path):
    raw = run(repo, 'show', '%s:%s' % (AREV, path))
    if raw.startswith(b'version https://git-lfs.github.com/spec/v1\n'):
        fields = dict(line.split(' ', 1) for line in raw.decode().strip().split('\n'))
        oid = fields['oid'].split(':', 1)[1]
        content = Path(repo, '.git/lfs/objects', oid[:2], oid[2:4], oid).read_bytes()
        assert sha(content) == oid and len(content) == int(fields['size']), path
        return content
    return raw


def pin(path, raw):
    return {'path': path, 'bytes': len(raw), 'sha256': sha(raw)}


def dump(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


def lines_of(raw):
    return raw.decode('utf-8').split('\n')


def changed_ranges(old, new):
    """Line ranges of NEW that differ from OLD, as (first, last) 1-based inclusive."""
    ops = difflib.SequenceMatcher(None, lines_of(old), lines_of(new), autojunk=False).get_opcodes()
    return [(j1 + 1, j2) for tag, i1, i2, j1, j2 in ops if tag != 'equal' and j2 > j1]


def ranges_text(ranges):
    return ', '.join(str(a) if a == b else '%d to %d' % (a, b) for a, b in ranges)


def numstat(repo, path):
    out = run(repo, 'diff', '--numstat', PBASE, PREV, '--', path).decode().split()
    return int(out[0]), int(out[1])


def line_of(raw, anchor, start=1):
    """1-based number of the first line at or after START whose text starts with ANCHOR (after indentation)."""
    for number, text in enumerate(lines_of(raw), 1):
        if number >= start and text.lstrip().startswith(anchor):
            return number
    raise SystemExit('anchor not found: ' + anchor)


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=str(HERE.parent))
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--arch', default=ARCH)
    ap.add_argument('--prod', default=PROD)
    return ap.parse_args()


def main():
    args = parse_args()
    out = Path(args.out)
    prod_full = run(args.prod, 'rev-parse', PREV).decode().strip()
    base_full = run(args.prod, 'rev-parse', PBASE).decode().strip()
    arch_full = run(args.arch, 'rev-parse', AREV).decode().strip()
    assert len(prod_full) == 40 and len(base_full) == 40
    subprocess.run(['git', '-C', args.prod, 'merge-base', '--is-ancestor', base_full, prod_full], check=True)

    # --- The copies: the product bytes at PREV. ---
    copies = {}
    for path in SELECTED:
        raw = run(args.prod, 'show', '%s:%s' % (PREV, path))
        assert raw == run(args.prod, 'show', '%s:%s' % (prod_full, path)), path
        copies[path] = raw
    base = {path: run(args.prod, 'show', '%s:%s' % (PBASE, path)) for path in SELECTED}

    # --- Parents: the accepted architecture copy equal to each file's bytes at PBASE. ---
    tree = [name for name in run(args.arch, 'ls-tree', '-r', '--name-only', AREV).decode().split('\n') if name]
    parents = {}
    for path in SELECTED:
        want = sha(base[path])
        leaf = '/' + path.split('/')[-1]
        found = [name for name in tree if name.endswith(leaf) and sha(arch_show(args.arch, name)) == want]
        if len(found) != 1:
            raise SystemExit('OPEN FOR THE LEAD: %d architecture copies equal %s at %s: %r' % (len(found), path, PBASE, found))
        parents[path] = found[0]

    # --- The rows that move. ---
    closure_old, closure_new = json.loads(base[CLOSURE]), json.loads(copies[CLOSURE])
    assert set(closure_old) == set(closure_new) and all(
        closure_old[k] == closure_new[k] for k in closure_old if k != 'files'), 'closure differs outside its files'
    old_rows = {r['path']: r for r in closure_old['files']}
    new_rows = {r['path']: r for r in closure_new['files']}
    assert list(old_rows) == list(new_rows)
    closure_moves = [(p, old_rows[p], new_rows[p]) for p in new_rows if old_rows[p] != new_rows[p]]
    assert all(set(o) == {'path', 'bytes', 'sha256'} and o['path'] == n['path'] for _, o, n in closure_moves)

    adm_old, adm_new = json.loads(base[ADMISSION]), json.loads(copies[ADMISSION])
    assert set(adm_old) == set(adm_new) and all(
        adm_old[k] == adm_new[k] for k in adm_old if k not in ('sources', 'aliases'))
    adm_moves = {}
    for section, keys in (('sources', ('schemaId', 'sourcePath')), ('aliases', ('logicalDocument', 'schemaId', 'sourcePath'))):
        o, n = adm_old[section], adm_new[section]
        assert [tuple(r[k] for k in keys) for r in o] == [tuple(r[k] for k in keys) for r in n]
        moves = []
        for ro, rn in zip(o, n):
            if ro != rn:
                assert {k for k in ro if ro[k] != rn[k]} == {'bytes', 'sha256'}, ro
                moves.append((ro, rn))
        adm_moves[section] = moves

    # The moved schema sources: each new admission row equals the product file at PREV and exactly one accepted copy.
    moved = {}
    for ro, rn in adm_moves['sources']:
        path = rn['sourcePath']
        raw = run(args.prod, 'show', '%s:%s' % (PREV, path))
        assert len(raw) == rn['bytes'] and sha(raw) == rn['sha256'], path
        leaf = '/product/' + path
        found = [name for name in tree if name.endswith(leaf) and sha(arch_show(args.arch, name)) == rn['sha256']]
        if len(found) != 1:
            raise SystemExit('OPEN FOR THE LEAD: %d accepted copies for %s' % (len(found), path))
        record = found[0][:-len(leaf)] + '/successor.json'
        cands = {c['path'] for c in json.loads(arch_show(args.arch, record))['candidates']}
        assert found[0] in cands, (found[0], record)
        moved[path] = (found[0], record, ro, rn)
    assert all(p in moved for p, _, _ in closure_moves if p.startswith('schemas/sources/')), 'a closure schema row moved alone'
    other_closure = [(p, o, n) for p, o, n in closure_moves if p not in moved]
    for p, o, n in other_closure:
        raw = run(args.prod, 'show', '%s:%s' % (PREV, p))
        assert pin(p, raw) == n, p

    # --- Where the tools read these files (line numbers found by anchor). ---
    gen = run(args.prod, 'show', '%s:%s' % (PREV, GENERATOR))
    ver = run(args.prod, 'show', '%s:%s' % (PREV, VERIFIER))
    g_load = line_of(gen, "closure_raw = admission.checked(")
    g_first = line_of(gen, 'accepted = [row for unit in approval')
    g_last = line_of(gen, "raise ValueError('generator closure is not selected", g_first)
    g_verify = line_of(gen, 'approval = verifier.verify(')
    v_def = line_of(ver, 'def admission_sources(')
    v_reg = line_of(ver, 'registry_raw = selected_bytes(', v_def)
    v_cmp = line_of(ver, "if relative_file(implementation, 'schemas/admission-registry.json')", v_reg)
    v_sel = line_of(ver, 'def selected_bytes(', v_def)
    v_end = line_of(ver, "if accepted.get(pin['path']) != pin:", v_sel)
    v_call = line_of(ver, "if any(path.endswith('/schemas/admission-registry.json')")
    v_gen = line_of(ver, 'def generation_sources(')
    v_genchk = line_of(ver, "if expected is None or any(pin.get(key) != expected.get(key)", v_gen)
    g_regline = line_of(gen, 'registry, sources, recipes, registry_sha = admission.registry(root)')

    stat = {p: numstat(args.prod, p) for p in SELECTED}
    all_changed = [p for p in run(args.prod, 'diff', '--name-only', PBASE, PREV).decode().split('\n') if p]
    other_changed = [p for p in all_changed if p not in SELECTED]
    regfile = run(args.prod, 'show', '%s:%s' % (PREV, REGISTRY))
    carriers_new = run(args.prod, 'show', '%s:%s' % (PREV, CARRIERS))
    carriers_old = run(args.prod, 'show', '%s:%s' % (PBASE, CARRIERS))
    smap_new = run(args.prod, 'show', '%s:%s' % (PREV, SOURCE_MAP))
    amap_new = run(args.prod, 'show', '%s:%s' % (PREV, ADMISSION_MAP))
    amap_old = run(args.prod, 'show', '%s:%s' % (PBASE, ADMISSION_MAP))
    at_unit_registry = '%s/product/%s' % (UNIT, ADMISSION)
    amap = json.loads(amap_new)
    reg_old_path = json.loads(run(args.prod, 'show', '%s:%s' % (BASE0, ADMISSION_MAP)))['registryArchitectureSource']['path']
    assert reg_old_path == parents[ADMISSION], 'admission source map did not name the parent before the edit'
    assert amap['registryArchitectureSource']['path'] == at_unit_registry, 'the product admission map does not name the copy'
    assert amap['registryArchitectureSource']['sha256'] == sha(copies[ADMISSION])
    amap_rows = {r['implementationPath']: r['architectureSource'] for r in amap['sources']}
    smap_rows = {r['implementationPath']: r['architectureSource'] for r in json.loads(smap_new)['sources']}
    for path, (new_copy, _, o, n) in moved.items():
        assert path not in smap_rows or (smap_rows[path]['sha256'] == n['sha256'] and smap_rows[path]['path'] == new_copy)
        assert amap_rows[path]['sha256'] == n['sha256'] and amap_rows[path]['path'] == new_copy
    recipe_sha = json.loads(regfile)['recipes'][0]['generatorClosureSha256']
    assert recipe_sha == sha(copies[CLOSURE])
    smap_old_closure_row = old_rows[SOURCE_MAP]
    smap_new_closure_row = new_rows[SOURCE_MAP]
    assert pin(SOURCE_MAP, smap_new) == smap_new_closure_row

    # --- Generated outputs and embeds that carry the old registry, closure or carriers digests at PREV. ---
    report_path = 'apps/report/src/generated/report.ts'
    report_head = lines_of(run(args.prod, 'show', '%s:%s' % (PREV, report_path)))
    r_reg = line_of(run(args.prod, 'show', '%s:%s' % (PREV, report_path)), '// Registry SHA-256: ')
    r_clo = line_of(run(args.prod, 'show', '%s:%s' % (PREV, report_path)), '// Generator closure SHA-256: ', r_reg)
    assert r_clo == r_reg + 1
    stale_registry = report_head[r_reg - 1].split(': ', 1)[1]
    stale_closure = report_head[r_clo - 1].split(': ', 1)[1]
    assert stale_closure == sha(base[CLOSURE]) and stale_registry != sha(regfile)
    stale_carriers = sha(carriers_old)
    assert stale_carriers != sha(carriers_new)
    holders = sorted(l.split(':', 1)[1] for l in run(
        args.prod, 'grep', '-l', stale_carriers, PREV, '--', '.').decode().split('\n') if l)
    closure_members = [r['path'] for r in json.loads(copies[CLOSURE])['files']]
    in_closure = [p for p in [report_path] + holders if p in closure_members]
    assert not in_closure, in_closure
    closure_dirs = sorted({p.split('/')[0] for p in closure_members})
    v_sel_first = line_of(ver, 'expected = accepted.get(pin', v_gen)
    v_sel_last = line_of(ver, 'raw = pinned_bytes(architecture, pin)', v_genchk)
    v_regcmp_last = line_of(ver, "raise DesignError('admission registry differs", v_cmp)

    # --- README.md ---
    def at(path, folder='product/'):
        return '%s/%s%s' % (UNIT, folder, path)

    def bs(row):
        return '%d bytes, sha256 `%s`' % (row['bytes'], row['sha256'])

    pc = {p: pin(p, copies[p]) for p in SELECTED}
    pb = {p: pin(p, base[p]) for p in SELECTED}
    lines = []
    w = lines.append
    w('# E2s\'s data files: the generator closure and the admission registry (%s)' % UNIT_NAME)
    w('')
    w('PROPOSED. A contract successor selecting, by value, two product data files as they stand at product commit `%s` '
      '(a descendant of product main `%s`): `%s` and `%s`, each with its parent. Two tools refuse these bytes until an '
      'accepted design unit selects them. The contract generator (`%s`, lines %d to %d) requires the closure\'s bytes '
      'to be an input of an accepted design unit. The design verifier (`%s`, `admission_sources`, from line %d) requires '
      '`%s` to equal an accepted architecture copy, named by `%s`\'s `registryArchitectureSource` (lines %d to %d), and '
      'runs only when a selected input\'s path ends with `/%s` (line %d). It is a design unit: it edits only the '
      'architecture repository and changes no product file. The product edits the binding needs are already made at that commit; '
      'the section "Binding" names them.'
      % (prod_full, base_full, CLOSURE, ADMISSION, GENERATOR, g_first, g_last, VERIFIER, v_def, ADMISSION, ADMISSION_MAP,
         v_reg, v_regcmp_last, ADMISSION, v_call))
    w('')
    w('## What it binds')
    w('')
    for p in SELECTED:
        a, d = stat[p]
        w('- `product/%s`: the product file at `%s`, %s; against product main `%s` (%s) it has %d lines added and %d removed, '
          'at lines %s of the new file.'
          % (p, prod_full, bs(pc[p]), base_full, bs(pb[p]), a, d, ranges_text(changed_ranges(base[p], copies[p]))))
    w('')
    w('The moved schema sources (`%s`) are not copied again here: each equals exactly one accepted architecture copy, '
      'listed under "Why each of the two files moves".' % '`, `'.join(sorted(moved)))
    w('')
    w('Parents: each copy succeeds the accepted architecture copy whose bytes equal the product file at `%s` byte for byte.' % base_full)
    for p in SELECTED:
        w('- `product/%s` succeeds `%s` (%s).' % (p, parents[p], bs(pb[p])))
    w('')
    w('## Why each of the two files moves')
    w('')
    w('- `%s`: %d of its file rows move; no other row and no other member differs (checked by the build). Rows, by path '
      '(old bytes and sha256 to new bytes and sha256):' % (CLOSURE, len(closure_moves)))
    for p, o, n in closure_moves:
        w('  - `%s`: %s, to %s.' % (p, bs(o), bs(n)))
    w('')
    w('  The row of `%s` takes the carriers file at `%s` (%s; against `%s` it has %d lines added and %d removed, at lines %s). '
      'The row of `%s` takes that file at `%s` (%s; against `%s` it has %d lines added and %d removed, at lines %s).'
      % (CARRIERS, prod_full, bs(pin(CARRIERS, carriers_new)), base_full, numstat(args.prod, CARRIERS)[0],
         numstat(args.prod, CARRIERS)[1], ranges_text(changed_ranges(carriers_old, carriers_new)),
         SOURCE_MAP, prod_full, bs(smap_new_closure_row), base_full, numstat(args.prod, SOURCE_MAP)[0],
         numstat(args.prod, SOURCE_MAP)[1],
         ranges_text(changed_ranges(run(args.prod, 'show', '%s:%s' % (PBASE, SOURCE_MAP)), smap_new))))
    w('')
    w('- `%s`: %d rows of `sources` and %d rows of `aliases` move, and only their `bytes` and `sha256` change (checked by '
      'the build; every other member, row order and row key is equal). Each moved `sources` row takes the bytes and sha256 of '
      'the product file it names at `%s`; the rows of `%s` and `%s` are also rows of the closure above:'
      % (ADMISSION, len(adm_moves['sources']), len(adm_moves['aliases']), prod_full,
         *[p for p, _, _ in closure_moves if p.startswith('schemas/sources/')]))
    for ro, rn in adm_moves['sources']:
        w('  - `%s` (`%s`): %s, to %s.' % (rn['schemaId'], rn['sourcePath'], bs(ro), bs(rn)))
    w('')
    w('  Each of those product files equals one accepted architecture copy, a candidate of the record named beside it:')
    for p in sorted(moved):
        copy_path, record, o, n = moved[p]
        w('  - `%s` = `%s` (candidate of `%s`).' % (p, copy_path, record))
    w('')
    w('  The moved `aliases` rows are the logical documents ' + ', '.join(
        '`%s`' % rn['logicalDocument'] for _, rn in adm_moves['aliases']) + ', each equal to its `sources` row.')
    w('')
    w('## What it does not bind')
    w('')
    w('- `%s` (product, %s): no tool compares its bytes with an accepted design input. The generator reads `%s` at line %d '
      'and compares the recipe\'s `generatorClosureSha256` (`%s`, the sha256 of the closure copy above) with the closure '
      'file (line %d) and with the accepted inputs (lines %d to %d): the closure is what the accepted unit selects. The '
      'design verifier\'s `generation_sources` (from line %d) reads the registry\'s `sourceSha256` rows and compares them with '
      'the accepted pins of `%s` (lines %d to %d: the lookup of the accepted pin, its comparison with the mapped pin and the '
      'read of the copy), not with an accepted copy of the registry.'
      % (REGISTRY, bs(pin(REGISTRY, regfile)), REGISTRY, g_regline, recipe_sha, g_load, g_first, g_last, v_gen, SOURCE_MAP,
         v_sel_first, v_sel_last))
    w('- `%s`: read by the generator from the closure\'s pin (the closure\'s row above), never against an accepted design input; '
      'no tool compares its bytes with an accepted design input.' % CARRIERS)
    w('- `%s` and `%s`: product mapping files, edited at product commit `%s` (see "Binding"); no tool compares their bytes with an '
      'accepted design input.' % (SOURCE_MAP, ADMISSION_MAP, prod_full))
    w('- The moved schema sources: accepted already, as copies of the records named above.')
    w('- The other product files changed between `%s` and `%s` and not copied here: `%s`.'
      % (base_full, prod_full, '`, `'.join(other_changed)))
    w('- The generated contract outputs and the TypeScript embeds: they are stale at product commit `%s` and are not bound '
      'here. `%s` (lines %d to %d) still carries registry sha256 `%s` and generator closure sha256 `%s`, while the registry '
      'is now `%s` and the closure `%s`. %s still carry the old carriers sha256 `%s` (`%s` is now `%s`). The generator refuses '
      'until this record is bound (`%s`, lines %d to %d), so none of them can be regenerated before the binding. None of them '
      'is a member of the generator closure (its file rows are all under %s), so regenerating them after the binding moves '
      'neither copy of this record. Their bytes follow from the bytes bound here. The order is: bind this record, then '
      'regenerate the contract outputs and the embeds, then the lane.'
      % (prod_full, report_path, r_reg, r_clo, stale_registry, stale_closure, sha(regfile), recipe_sha,
         ', '.join('`%s`' % h for h in holders), stale_carriers, CARRIERS, sha(carriers_new), GENERATOR, g_first, g_last,
         ' and '.join('`%s/`' % d for d in closure_dirs)))
    w('- Until the binding lands, plain `%s` with `--implementation` refuses the product at `%s` (report (1) of '
      '`evidence/verify_scratch.py`: "admission source is not selected by accepted design").' % (VERIFIER, prod_full))
    w('- No passage of a parent text is overridden (`passageOverrides` is empty) and none is superseded.')
    w('')
    w('## Binding')
    w('')
    w('Binds on `%s` at the product commit, after all contract successors of the lock, with the product edits below, already made at the product commit `%s`. After '
      'an independent review accepts the record:' % (VERIFIER, prod_full))
    w('1. the review file carries no `supersededPassages` (the record has no passage supersession);')
    w('2. a subject manifest (`e2s-data-subject.json`, beside this folder) lists every file of this folder, sorted by path, '
      'each with its path, bytes and sha256, as the accepted rebase record\'s subject manifest does: %s, each under `%s/`. A '
      'unit record (`e2s-data-unit.json`) carries root assent; neither is part of this folder, and both are written at '
      'binding. The folder holds no other file (staging notes are kept outside it). All five files other than `successor.json` '
      'are `candidates` of `successor.json`, as the accepted rebase record\'s are: the two product copies are the selected '
      'product inputs; `README.md` and the two evidence scripts are the record\'s text and evidence;'
      % (', '.join('`%s`' % n for n in ('README.md', 'evidence/build_e2s_data.py', 'evidence/verify_scratch.py',
                                         'product/' + ADMISSION, 'product/' + CLOSURE, 'successor.json')), UNIT))
    w('3. the four pins (record, subject manifest, review, assent) are appended to the product lock as the next '
      '`contractSuccessors` entry, with the four fields `record`, `subjectManifest`, `review`, `assent` of the entry before it;')
    w('4. `%s` has `registryArchitectureSource.path` set to `%s` (it named `%s` before); its bytes and sha256 are the copy\'s '
      'already;' % (ADMISSION_MAP, at(ADMISSION), reg_old_path))
    smap_moved = sorted(p for p in moved if p in smap_rows)
    w('5. `%s` names each moved schema source it lists at the accepted copy that holds its bytes (a row\'s '
      '`architectureSource.path`; its bytes and sha256 stay as they are): %s;'
      % (SOURCE_MAP, '; '.join('`%s` at `%s`' % (p, moved[p][0]) for p in smap_moved)))
    w('6. `%s` does the same for each moved schema source (all of them are rows there): %s;'
      % (ADMISSION_MAP, '; '.join('`%s` at `%s`' % (p, moved[p][0]) for p in sorted(moved))))
    w('7. plain `%s` with `--implementation` runs and reports one more contract successor and no more passage supersessions; '
      'the generator\'s check of the closure (lines %d to %d) accepts. The closure row of `schemas/source-map.json` and the '
      'registry\'s `generatorClosureSha256` (the closure copy above) were moved with the edits, by a script that computed them. The generated contract outputs and the TypeScript embeds are '
      'not part of this binding (see "What it does not bind"); after it lands they are regenerated (`%s --write`, then the '
      'embeds), and the lane runs after that.' % (VERIFIER, g_first, g_last, GENERATOR))
    w('')
    w('## Evidence runs')
    w('')
    w('All runs use `python3 -I -B`. Nothing runs cargo or a test. Each script takes `--arch <architecture repository>` and '
      '`--prod <product repository>`. Both repositories are only read, with `git show`.')
    w('- **`evidence/build_e2s_data.py`** twice: identical bytes; `--check` reports identical. It checks each copy against a '
      'second `git show`.')
    w('- **`evidence/verify_scratch.py`** loads the product\'s own `%s` and `%s` at `%s`, with two functions of the verifier '
      'replaced (`pinned_bytes`, the read of an architecture file, and `relative_file`, for the implementation root only), and '
      'serves this record, its candidates, a scratch subject manifest, review and assent from memory; the product files, with '
      'the real mapping edits, are read at `%s`. Because `pinned_bytes` is replaced, the digest and length checks of the PASS and '
      'of refusal (a) are the scratch reader\'s own, not the verifier\'s. It reports the baseline lock (record not yet in the lock) with the product as it is (refused), this record appended (PASS: one more '
      'contract successor, no more passage supersessions), the generator\'s own lines %d to %d run on the result (accepted; refused '
      'on the baseline lock), refusals (a copy whose bytes differ from its pin; this record without the admission registry copy; '
      'the old admission registry path kept; one old moved-source path kept in each of `%s` and `%s`; the moved-source rows of '
      '`%s` not repointed; a parent that is not accepted), and the pins inside the two copies against the product files they '
      'name.'
      % (VERIFIER, GENERATOR, prod_full, prod_full, g_first, g_last, SOURCE_MAP, ADMISSION_MAP, ADMISSION_MAP))
    readme = ('\n'.join(lines) + '\n').encode('utf-8')

    # --- successor.json ---
    # Every file of the folder except successor.json is a candidate: the README, the two evidence scripts (read from the
    # folder this script runs from, its own bytes included) and the two product copies.
    cand_paths = {UNIT + '/README.md': readme}
    for name in ('build_e2s_data.py', 'verify_scratch.py'):
        cand_paths['%s/evidence/%s' % (UNIT, name)] = (HERE / name).read_bytes()
    for p in SELECTED:
        cand_paths[at(p)] = copies[p]
    record = {
        'schemaVersion': 1,
        'unit': UNIT_NAME,
        'standing': ('PROPOSED contract successor of the data files a tool checks: the product generator closure and the '
                     'product admission registry as they stand at product commit %s, by value, each with the accepted copy '
                     'it succeeds as its parent; the moved schema sources are not copied again (each equals an accepted '
                     'copy). No passage overridden. No product qualification.' % prod_full),
        'parents': sorted((pin(parents[p], base[p]) for p in SELECTED), key=lambda r: r['path']),
        'candidates': sorted((pin(path, raw) for path, raw in cand_paths.items()), key=lambda r: r['path']),
        'passageOverrides': [],
        'productHead': prod_full,
    }
    result = {'README.md': readme, 'successor.json': dump(record)}
    for p in SELECTED:
        result['product/' + p] = copies[p]

    # --- write or check ---
    differ = []
    for name, raw in sorted(result.items()):
        target = out / name
        if args.check:
            if not target.is_file() or target.read_bytes() != raw:
                differ.append(name)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
    if not args.check:
        for p in SELECTED:     # read each copy back and compare it with a fresh git show
            assert (out / 'product' / p).read_bytes() == run(args.prod, 'show', '%s:%s' % (prod_full, p)), p
    if args.check:
        print('identical' if not differ else 'DIFFERENT: ' + ', '.join(differ))
        sys.exit(1 if differ else 0)
    for name, raw in sorted(result.items()):
        print('%s %d %s' % (name, len(raw), sha(raw)))


if __name__ == '__main__':
    main()
