"""Recompute enumeration-fixtures.json from a reference model file.

Usage (Python 3.12 with jsonschema 4.25.1; the model needs the integer profile):
  python3 -I -B -X int_max_str_digits=0 generate.py --model <enumeration_model.v1.py> \
      --support <dir holding foundation/ and native/> --cases <fixture json> --out <file>

The model file is executed with its __file__ set to <support>/foundation/<its name>, because the
model loads its sibling files (canonical.py, identity-model.v3.py, schemas, ../native/...) relative to
its own location, and a copy of the model kept elsewhere has no siblings there.
Reads no environment. Writes only --out.

How an expectation is computed (derived from the fixture's case forms; the gate proves it):
  mode enumeration-extent, kind file:
     faults=[]; paths=host_file_extent(membership, snapshotPaths, scope, workspaceRoot, faults)
  mode enumeration-extent, kind symbol:
     faults=[]; paths=host_symbol_extent(membership, snapshotPaths, scope, workspaceRoot,
                                         languageMode, universe, retained, faults)
     expected = {"result":"projected","paths":paths,"refusals":faults}
  mode enumeration-membership:
     faults=[]; snapshot=_snapshot_index(None, snapshotPaths, faults)[0];
     _admit_membership_unit_roots(membership, faults) (stop if False);
     _membership_covers_snapshot(membership, snapshot, faults); _membership_order_law(membership, faults)
     (the same three calls, in the same order, as admit_enumeration)
     expected = {"result":"checked","refusals":faults}
  A case with a "steps" key is an evaluator step-limit case ({"result":"error","detail":"Limit"}):
  the model has no step counter, so its expectation is copied unchanged and counted.
Request fields "membership", "snapshotPaths", "scope", "universe", "retained" are keys into the
fixture's "values" (extent cases) or "membershipValues" (membership cases) tables.
"""
import argparse
import copy
import json
import sys
import types
from pathlib import Path


def load_model(model_path: Path, support: Path):
    src = model_path.read_bytes().decode("utf-8")
    mod = types.ModuleType("enumeration_model_under_test")
    mod.__file__ = str(support / "foundation" / model_path.name)
    exec(compile(src, str(model_path), "exec"), mod.__dict__)
    return mod


def expect_extent(M, case, values):
    r = case["request"]
    g = lambda k: copy.deepcopy(values[r[k]])
    faults = []
    if r["kind"] == "file":
        paths = M.host_file_extent(g("membership"), g("snapshotPaths"), g("scope"), r["workspaceRoot"], faults)
    elif r["kind"] == "symbol":
        paths = M.host_symbol_extent(g("membership"), g("snapshotPaths"), g("scope"), r["workspaceRoot"],
                                     r["languageMode"], g("universe"), g("retained"), faults)
    else:
        raise ValueError("unknown kind " + repr(r["kind"]))
    return {"result": "projected", "paths": paths, "refusals": faults}


def resolve(v, table):
    """membershipValues is interned: a string child that is a key of the table stands for that entry."""
    if isinstance(v, str):
        return resolve(table[v], table) if v in table else v
    if isinstance(v, list):
        return [resolve(x, table) for x in v]
    if isinstance(v, dict):
        return {k: resolve(x, table) for k, x in v.items()}
    return v


def expect_membership(M, case, mvalues):
    r = case["request"]
    membership = resolve(mvalues[r["membership"]], mvalues)
    snap_in = resolve(mvalues[r["snapshotPaths"]], mvalues)
    faults = []
    snapshot, _idx, _mode = M._snapshot_index(None, snap_in, faults)
    if M._admit_membership_unit_roots(membership, faults):
        M._membership_covers_snapshot(membership, snapshot, faults)
        M._membership_order_law(membership, faults)
    return {"result": "checked", "refusals": faults}


def recompute(M, table, values, fn):
    out = {}
    stats = {"recomputed": 0, "stepsCopied": 0}
    for label, case in table.items():
        if "steps" in case["request"]:
            exp = case["expected"]
            stats["stepsCopied"] += 1
        else:
            try:
                exp = fn(M, case, values)
            except Exception as exc:  # reported by the gate as a difference
                exp = {"result": "error", "detail": type(exc).__name__}
            stats["recomputed"] += 1
        out[label] = {"request": case["request"], "expected": exp}
    return out, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--support", type=Path, required=True)
    ap.add_argument("--cases", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        sys.exit("run with -I -B -X int_max_str_digits=0")
    M = load_model(a.model.resolve(), a.support.resolve())
    d = json.loads(a.cases.read_bytes())
    cases, s1 = recompute(M, d["cases"], d["values"], expect_extent)
    mcases, s2 = recompute(M, d["membershipCases"], d["membershipValues"], expect_membership)
    new = {"values": d["values"], "cases": cases, "membershipValues": d["membershipValues"], "membershipCases": mcases}
    a.out.write_bytes((json.dumps(new, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8"))
    print(json.dumps({"extent": s1, "membership": s2}))


if __name__ == "__main__":
    main()
