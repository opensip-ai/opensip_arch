"""Reproduce the bounded PROGRAM-ROOT-EXTENT-1 comparison: the selected reference model against the draft model.

  python3 -I -B -X int_max_str_digits=0 check-reference.py --output <fresh-directory> [--arch <design repository root>]

Needs CPython 3.12 with jsonschema 4.25.1 (the model validates schemas). Runs BOTH models, with the part 0 driver
(`generate.py`, byte copy, used for `load_model`, `expect_extent`, `expect_membership`), over the pinned case set
(`cases.json.xz`: each case has the SEL reference's recorded output `before` and the draft's `after`), requires both
recorded outputs to be reproduced exactly, classifies every case, and compares the result with `expected-result.json`.
The reference's sibling files come from the parent record's `reference-fixture.tar.xz`, which is pinned here and read
from the design repository (the parent's own directory), never copied.
It also runs both models over the parent record's own 1,537 `admit_enumeration` cases (`cases.ndjson.xz` in the parent's
directory, pinned here, never copied) and names every case where the draft's output differs from the reference's.
"""
from pathlib import Path
import argparse, copy, difflib, hashlib, json, lzma, sys, tarfile, unicodedata

HERE = Path(__file__).resolve().parent
SEL = "docs/implementation/m2/enumeration-locator-totality-reference-selection-v1"
PINS = {"selModel": "a02960c631df0f0342f039fcef395dbba402d67453dbc9aba760fad0e6719d5c",
        "draftModel": "60c9c3a50a75ea585fb1c41b418a5a30d428d4eb2c49523e3eba59fb89b9750d",
        "selTar": ("a8ea0495b255e9f38341810a5c9ca20e46232d82d500a7c4876be9e2105c2483", 1082784),
        # the parent record's own admit_enumeration cases: read from the parent's directory, never copied
        "selCases": ("cb8bb436a20a7c8130a2a0b38f189e697b87cc8ef9dc6498405b54acc6b1c707", 38804),
        "selCasesRaw": ("f8a3fe77a0990bf0e2347488430d814037ffb281677a68d8c75919ee674faf8b", 18215825, 1537)}
KEY = "ENUMERATION_BINDING_EXTENT_PATHS"
REFS = ("membership", "snapshotPaths", "scope", "universe", "retained")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def run(driver, model, case, values, mode):
    try:
        fn = driver.expect_extent if mode == "cases" else driver.expect_membership
        return fn(model, case, values)
    except Exception as exc:  # the driver's own rule: an exception is a recorded output
        return {"result": "error", "detail": type(exc).__name__}


def names_roots(case, values, ts_modes):
    r = case["request"]
    if r.get("kind") != "symbol" or r.get("languageMode") not in ts_modes:
        return False
    u = values.get(r.get("universe")) if "universe" in r else None
    return isinstance(u, dict) and isinstance(u.get("programRootFiles"), list)


def run_admit(model, query):
    q = copy.deepcopy(query)
    q["source_blobs"] = {k: bytes.fromhex(v) for k, v in q["source_blobs"].items()}
    try:
        return model.admit_enumeration(**q)
    except Exception as exc:  # the parent's own rule: an exception is a recorded output
        return {"exception": type(exc).__name__, "message": str(exc)}


def parent_cases(old, new, sel):
    """Run both models over the parent record's own admit_enumeration cases (the draft's hunk 2 is exercised here).
    The reference must reproduce the parent's recorded `expected` output; every case where the draft differs is named."""
    packed = (sel / "evidence/cases.ndjson.xz").read_bytes()
    require((digest(packed), len(packed)) == PINS["selCases"], "parent case file pin mismatch")
    raw = lzma.decompress(packed)
    require((digest(raw), len(raw)) == PINS["selCasesRaw"][:2], "parent case set pin mismatch")
    rows = [json.loads(line) for line in raw.splitlines()]
    require(len(rows) == PINS["selCasesRaw"][2], "parent case count")
    identical, not_reproduced, differing = 0, [], []
    for row in rows:
        b, a = run_admit(old, row["input"]), run_admit(new, row["input"])
        if b != row["expected"]:
            not_reproduced.append(row["label"])
        if b == a:
            identical += 1
            continue
        keys = sorted(k for k in set(b) | set(a) if b.get(k) != a.get(k))
        bl, al = b.get("refusals", []), a.get("refusals", [])
        differing.append({"label": row["label"], "differingKeys": keys,
                          "refusalsRemoved": [x for x in bl if x not in al], "refusalsAdded": [x for x in al if x not in bl],
                          "referenceResult": b.get("result"), "draftResult": a.get("result")})
    return {"file": SEL + "/evidence/cases.ndjson.xz", "bytes": PINS["selCases"][1], "sha256": PINS["selCases"][0],
            "cases": len(rows), "referenceOutputNotReproduced": not_reproduced, "identical": identical,
            "differ": len(differing), "differing": differing}


def tally(rows):
    out = {"cases": len(rows), "oldEqualsNew": 0, "changed": 0, "changedPaths": 0, "changedRefusals": 0, "newlyAdmit": 0,
           "noLongerRefuseExtentPaths": 0, "newlyRefuseExtentPaths": 0, "refuseExtentPathsUnderBoth": 0}
    for b, a, _ in rows:
        if b == a:
            out["oldEqualsNew"] += 1
            out["refuseExtentPathsUnderBoth"] += KEY in b.get("refusals", [])
            continue
        out["changed"] += 1
        out["changedPaths"] += b.get("paths") != a.get("paths")
        out["changedRefusals"] += b.get("refusals") != a.get("refusals")
        out["newlyAdmit"] += bool(set(a.get("paths", [])) - set(b.get("paths", [])))
        bk, ak = KEY in b.get("refusals", []), KEY in a.get("refusals", [])
        out["noLongerRefuseExtentPaths"] += bk and not ak
        out["newlyRefuseExtentPaths"] += ak and not bk
        out["refuseExtentPathsUnderBoth"] += bk and ak
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--arch", type=Path, default=HERE.parents[4])
    args = ap.parse_args()
    require(sys.version_info[:2] == (3, 12) and unicodedata.unidata_version == "15.0.0", "CPython 3.12 with UCD 15 required")
    require(sys.flags.isolated and sys.flags.dont_write_bytecode and sys.get_int_max_str_digits() == 0, "use -I -B -X int_max_str_digits=0")
    require(not args.output.exists(), "fresh output required")
    sys.path.insert(0, str(HERE))
    import generate as driver
    sel = args.arch / SEL
    old_path, new_path = sel / "reference/enumeration_model.v1.py", HERE.parent / "reference/enumeration_model.v1.py"
    require(digest(old_path.read_bytes()) == PINS["selModel"] and digest(new_path.read_bytes()) == PINS["draftModel"], "model pin mismatch")
    require(new_path.read_bytes() == (HERE / "candidate.py").read_bytes(), "candidate.py is not the reference copy")
    tar_raw = (sel / "evidence/reference-fixture.tar.xz").read_bytes()
    require((digest(tar_raw), len(tar_raw)) == PINS["selTar"], "parent reference fixture pin mismatch")
    manifest = {r["path"]: r for r in json.loads((sel / "evidence/reference-fixture.json").read_bytes())["files"]}
    support = args.output / "support"
    with tarfile.open(sel / "evidence/reference-fixture.tar.xz", "r:xz") as tar:
        members = tar.getmembers()
        require(len(members) == len(manifest) == 159 and {m.name for m in members} == set(manifest), "reference census")
        for m in members:
            require(m.isfile() and not m.name.startswith("/") and ".." not in m.name.split("/"), "unsafe archive member")
            raw = tar.extractfile(m).read()
            require(len(raw) == manifest[m.name]["bytes"] and digest(raw) == manifest[m.name]["sha256"], "pin mismatch: " + m.name)
            (support / m.name).parent.mkdir(parents=True, exist_ok=True)
            (support / m.name).write_bytes(raw)
    support = support / "archroot/docs/coop/design-corrections"
    old, new = driver.load_model(old_path, support), driver.load_model(new_path, support)
    # the draft differs from the reference by exactly the two hunks of MODEL.diff (compared by body lines)
    a_lines, b_lines = old_path.read_text().splitlines(), new_path.read_text().splitlines()
    got = [x for x in difflib.unified_diff(a_lines, b_lines, lineterm="", n=3) if not x.startswith(("---", "+++"))]
    want = [x for x in (HERE / "MODEL.diff").read_text().splitlines() if not x.startswith(("---", "+++"))]
    require(got == want and sum(x.startswith("@@") for x in got) == 2, "model difference is not the two recorded hunks")
    raw = lzma.decompress((HERE / "cases.json.xz").read_bytes())
    pin = json.loads((HERE / "cases-pin.json").read_bytes())
    require(len(raw) == pin["bytes"] and digest(raw) == pin["sha256"], "case set pin mismatch")
    data = json.loads(raw)
    groups = {"original": [], "new": []}
    roots, mismatches, steps = [], [], 0
    for table, values in (("cases", data["values"]), ("membershipCases", data["membershipValues"])):
        for label, case in data[table].items():
            b, a = case["before"], case["after"]
            if "steps" in case["request"]:  # evaluator step-limit case: copied, the model has no step counter
                steps += 1
                require(b == a, "step case differs: " + label)
            else:
                rb, ra = run(driver, old, case, values, table), run(driver, new, case, values, table)
                if (rb, ra) != (b, a):
                    mismatches.append({"label": label, "reference": rb, "draft": ra})
            groups["new" if label.startswith("new-") else "original"].append((b, a, case))
            if table == "cases" and names_roots(case, values, old.TS_MODES):
                roots.append((label, b, a))
    named = [r for r in roots if not r[0].startswith("new-")]
    result = {"cases": pin["cases"], "stepsCasesCopiedNotRun": steps, "mismatches": mismatches,
              "original": tally(groups["original"]), "new": tally(groups["new"]),
              "originalTsSymbolCasesNamingProgramRoots": {
                  "cases": len(named), "changed": sum(b != a for _, b, a in named),
                  "refuseExtentPathsBefore": sum(KEY in b["refusals"] for _, b, _ in named),
                  "refuseExtentPathsAfter": sum(KEY in a["refusals"] for _, _, a in named),
                  "refusalFreeBefore": sum(not b["refusals"] for _, b, _ in named),
                  "refusalFreeAfter": sum(not a["refusals"] for _, _, a in named)},
              "parentAdmitEnumerationCases": parent_cases(old, new, sel),
              "referenceSha256": PINS["selModel"], "draftSha256": PINS["draftModel"],
              "standing": "Proposed: the draft model equals the selected reference except for the two hunks that carry PROGRAM-ROOT-EXTENT-1; not selected"}
    args.output.mkdir(exist_ok=True)
    (args.output / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    require(result == json.loads((HERE / "expected-result.json").read_bytes()), "comparison result differs from expected-result.json")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
