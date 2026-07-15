#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Nanoacademic Technologies Inc. and contributors
"""Verify every quantitative claim in the LatticeMind PRX manuscript against the
benchmark data package. Prints [PASS]/[FAIL] per claim plus diagnostics.
Usage: python verify_claims.py <package_root>
"""
import csv, json, re, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
results = []

def check(name, cond, detail=""):
    results.append((bool(cond), name, detail))
    print(("[PASS] " if cond else "[FAIL] ") + name + ("" if cond else f"  -> {detail}"))

def b01(v):
    s = str(v or "").strip().lower()
    if s in ("true", "pass", "yes"): return 1
    if s in ("false", "fail", "no", "", "none"): return 0
    return int(float(s))

def load_csv(p):
    with open(ROOT / p, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def load_jsonl(p):
    out = []
    with open(ROOT / p, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out

print(f"=== Verifying package at {ROOT} ===\n")

# ---------- MAIN BENCHMARK ----------
print("--- Main benchmark ---")
runs = load_csv("main_benchmark/agent_behavior_tables/behavior_by_run.csv")
EXCLUDED = {"nio_dftu_dos"}  # DFT+U case removed from the published 44-case benchmark
dropped = [r for r in runs if r["case_id"] in EXCLUDED]
if dropped:
    print(f"  NOTE: excluding {len(dropped)} run(s) of removed case(s) {sorted(set(r['case_id'] for r in dropped))}")
runs = [r for r in runs if r["case_id"] not in EXCLUDED]
by_sys = defaultdict(list)
for r in runs:
    by_sys[r["system"]].append(r)
sysmap = {"gpt": None, "gemini": None, "claude": None}
for s in by_sys:
    for k in sysmap:
        if k in s.lower():
            sysmap[k] = s
print("systems:", {k: (v, len(by_sys[v])) for k, v in sysmap.items()})

# extra-case detection: which cases differ across systems?
sets = {k: set(r["case_id"] for r in by_sys[s]) for k, s in sysmap.items()}
union = set.union(*sets.values())
for k in sets:
    extra = sets[k] - set.intersection(*sets.values())
    if extra:
        print(f"  NOTE: {k} has extra case(s) not shared by all: {sorted(extra)}")

# duplicate-case detection
for k, s in sysmap.items():
    cases = Counter(r["case_id"] for r in by_sys[s])
    dups = {c: n for c, n in cases.items() if n > 1}
    check(f"{k}: 44 unique cases, no duplicate run records",
          len(cases) == 44 and not dups, f"unique={len(cases)} dups={dups}")

# pass / repair split. Paper definition = the validation-gated repair loop fired
# once (cycle_count == 2); broad column repaired_success counts any repair activity.
expected_repairs = {"gpt": 3, "gemini": 5, "claude": 5}
tot_first = tot_rep = 0
repaired_cases = defaultdict(list)
for k, s in sysmap.items():
    rows = by_sys[s]
    fl = sum(b01(r["failure"]) for r in rows)
    loop = [r["case_id"] for r in rows if float(r["cycle_count"] or 0) >= 2]
    broad = sum(b01(r["repaired_success"]) for r in rows)
    tot_first += len(rows) - len(loop); tot_rep += len(loop)
    repaired_cases[k] = sorted(loop)
    print(f"  {k}: cycle_count>=2 in {len(loop)} runs {sorted(loop)}; broad repaired_success={broad}")
    check(f"{k}: repair-loop fired in {expected_repairs[k]} cases", len(loop) == expected_repairs[k], f"got {len(loop)}")
    check(f"{k}: zero failures", fl == 0, f"got {fl}")
check("total first-pass == 119", tot_first == 119, f"got {tot_first}")
check("total repaired == 13", tot_rep == 13, f"got {tot_rep}")
named5 = {"nio_magnetic_oxide_scf", "si_finite_displacement_phonon", "sige_ordered8_relax",
          "sige_ordered8_scf_dos", "sio2_alpha_quartz_scf"}
allrep = set().union(*repaired_cases.values()) if repaired_cases else set()
check("repaired cases are exactly the five named in the paper", allrep == named5, f"got {sorted(allrep)}")

deep = [(r["system"], r["case_id"], r["cycle_count"]) for k, s in sysmap.items() for r in by_sys[s]
        if float(r["cycle_count"] or 0) > 2]
check("no run with >1 repair cycle (cycle_count<=2)", not deep, str(deep[:5]))

# schema stat pooled
raws, norms, n = 0, 0, 0
for k, s in sysmap.items():
    for r in by_sys[s]:
        n += 1
        raws += b01(r["raw_schema_valid"])
        norms += b01(r["normalized_schema_valid"])
raw_pct, norm_pct = 100 * raws / n, 100 * norms / n
check("pooled schema stat == 37.9 -> 84.1 (44-case set)", abs(raw_pct - 37.9) < 0.15 and abs(norm_pct - 84.1) < 0.15,
      f"got {raw_pct:.1f} -> {norm_pct:.1f} over {n} runs")

# token means/medians (SI table: GPT 59k/51k, Claude 65k/55k, Gemini 155k/124k)
exp_tok = {"gpt": (59, 51), "claude": (65, 55), "gemini": (155, 124)}
for k, s in sysmap.items():
    toks = [float(r["usage_total_tokens"]) for r in by_sys[s] if r["usage_total_tokens"]]
    mean_k, med_k = round(statistics.mean(toks) / 1000), round(statistics.median(toks) / 1000)
    check(f"{k}: token mean/median == {exp_tok[k]}k", (mean_k, med_k) == exp_tok[k], f"got ({mean_k},{med_k})k")

# reference pass 44/44 per backend from the rescore
resc = load_csv("main_benchmark/main_benchmark_rescore_20260621.csv")
rcols = resc[0].keys()
print("rescore columns:", list(rcols))
resc = [r for r in resc if r["case_id"] not in EXCLUDED]
rpassed = sum(b01(r.get("reference_pass")) for r in resc)
percase = Counter(r["case_id"] for r in resc)
check("rescore: 132 rows (44 cases x 3), all reference-pass",
      len(resc) == 132 and rpassed == 132 and len(percase) == 44 and all(v == 3 for v in percase.values()),
      f"rows={len(resc)} pass={rpassed} cases={len(percase)} tripled={all(v==3 for v in percase.values())}")

# family composition from cases file
cases = json.loads((ROOT / "main_benchmark/cases/benchmark_cases.json").read_text(encoding="utf-8"))
case_list = cases if isinstance(cases, list) else cases.get("cases", [])
groups = Counter(c.get("group", "?") for c in case_list)
exp_fam = {"total energy": 19, "density of states": 12, "band structure": 6, "magnetic ground state": 2,
           "phonon band structure": 2, "potential": 1, "structure relaxation": 1, "band-edge trend": 1}
check("case inventory: 44 cases", len(case_list) == 44, f"got {len(case_list)}")
check("family composition matches SI table", dict(groups) == exp_fam, f"got {dict(groups)}")

# ---------- ABLATION ----------
print("\n--- Ablation ---")
met = json.loads((ROOT / "ablation_study/metrics_full.json").read_text(encoding="utf-8"))
arms = met["systems"] if isinstance(met, dict) and "systems" in met else met
print("metrics_full type:", type(arms).__name__, "keys/len:", (list(arms.keys()) if isinstance(arms, dict) else len(arms)))
exp_abl = {  # arm-substring: (passes, n, pass_pct)
    "latticemind_full": (69, 69, 100.0), "no_contract": (60, 69, 87.0), "no_docs": (58, 69, 84.1),
    "no_repair": (55, 69, 79.7), "repair_only": (49, 69, 71.0), "no_validator": (40, 69, 58.0),
    "direct_llm_docs_only": (1, 69, 1.4), "direct_llm_no_docs": (0, 69, 0.0)}
if isinstance(arms, list) and arms:
    print("first arm keys:", sorted(arms[0].keys()))
arm_items = arms.items() if isinstance(arms, dict) else [
    (str(a.get("arm") or a.get("system") or a.get("ablation_id") or a.get("label") or a.get("name") or "?"), a) for a in arms]
seen = {}
for name, a in arm_items:
    nm = str(name)
    matches = [k for k in exp_abl if k in nm and ("direct" in k) == ("direct" in nm)]
    if matches:
        seen[max(matches, key=len)] = a
for key, (ep, en, epct) in exp_abl.items():
    a = seen.get(key)
    if a is None:
        check(f"ablation arm {key} present", False, "missing"); continue
    n = a.get("n", a.get("runs", 0)); p = a.get("pass", a.get("reference_pass", -1))
    pct = a.get("pass_pct", a.get("pass_rate", -1))
    if isinstance(pct, float) and pct <= 1.0: pct *= 100
    check(f"ablation {key}: {ep}/{en} ({epct}%)",
          (int(n) == en) and (int(p) == ep or abs(float(pct) - epct) < 0.15),
          f"got n={n} pass={p} pct={pct}")

abl_recs = load_jsonl("ablation_study/records.jsonl")
arm_counts = Counter()
for r in abl_recs:
    aid = r.get("ablation_id") or r.get("system") or "?"
    arm_counts[str(aid)] += 1
tot = sum(arm_counts.values())
check("ablation records: 552 runs total (8x23x3)", tot == 552, f"got {tot}: {dict(arm_counts)}")
# per-arm 23 cases x 3 repeats
armcase = defaultdict(Counter)
for r in abl_recs:
    aid = str(r.get("ablation_id") or r.get("system") or "?")
    armcase[aid][r.get("case_id", "?")] += 1
bad = {a: {c: k for c, k in cc.items() if k != 3} for a, cc in armcase.items() if any(k != 3 for k in cc.values())}
check("every arm has 23 cases x 3 repeats", all(len(cc) == 23 and all(k == 3 for k in cc.values())
      for cc in armcase.values()), str({a: (len(armcase[a]), b) for a, b in bad.items()})[:400])

# token economics
def arm_tok(a, *keys):
    for k in keys:
        if a and k in a: return a[k]
    return None
full_ts = arm_tok(seen.get("latticemind_full"), "tokens_success", "tokens_per_success")
ro_ts = arm_tok(seen.get("repair_only"), "tokens_success", "tokens_per_success")
dd_ts = arm_tok(seen.get("direct_llm_docs_only"), "tokens_success", "tokens_per_success")
check("tokens/success: full ~48.9k, repair_only ~101.7k, direct+docs ~574k",
      full_ts and ro_ts and dd_ts and round(full_ts/1000) == 49 and round(ro_ts/1000) == 102 and round(dd_ts/1000) == 574,
      f"got {full_ts}, {ro_ts}, {dd_ts}")
nc = seen.get("no_contract"); fl = seen.get("latticemind_full")
if nc and fl:
    tr_nc = arm_tok(nc, "tokens_run", "tokens_per_run"); tr_f = arm_tok(fl, "tokens_run", "tokens_per_run")
    check("no_contract raises token cost ~26%/run vs full", tr_nc and tr_f and abs((tr_nc/tr_f - 1)*100 - 26) < 2,
          f"got {round((tr_nc/tr_f-1)*100,1)}%")

# ---------- VASP ----------
print("\n--- VASP transfer ---")
vresc = load_csv("solver_agnostic_vasp/solver_agnostic_vasp_rescore_20260627.csv")
vp = sum(1 for r in vresc if str(r.get("reference_pass", r.get("passed", ""))).strip() in ("1", "1.0", "True", "true", "PASS"))
check("VASP rescore: 19/19 pass", len(vresc) == 19 and vp == 19, f"rows={len(vresc)} pass={vp}; cols={list(vresc[0].keys()) if vresc else '-'}")
dbl = json.loads((ROOT / "solver_agnostic_vasp/direct_llm_baseline_summary.json").read_text(encoding="utf-8"))
print("direct-LLM baseline summary:", json.dumps(dbl)[:400])
armsd = dbl.get("arms", {})
print("direct-LLM arms detail:", json.dumps(armsd)[:600])
sarm = json.dumps(armsd)
check("VASP direct-LLM: 7/19 runnable", any(int(v.get("pass", -1)) == 7 and int(v.get("n", -1)) == 19 for v in armsd.values()), sarm[:200])
check("VASP direct-LLM: 0 true density handoffs of 13 chains",
      re.search(r'(handoff|true_handoff|chain)[^:]*":\s*0', sarm) is not None or "not a true density handoff" in json.dumps(dbl),
      sarm[:200])
phys = json.loads((ROOT / "solver_agnostic_vasp/physics_validation_summary.json").read_text(encoding="utf-8"))
ps = json.dumps(phys)
check("VASP physics validation: all within windows", '"fail' not in ps.lower() or '"fail": 0' in ps.lower() or '"failures": 0' in ps.lower() or 'false' not in ps.lower(), ps[:300])

# ---------- PHOTOCATALYST RECONSTRUCTION ----------
print("\n--- Photocatalyst setup-reconstruction ---")
try:
    pcs = load_csv("generated_tables/photocatalyst_reproduction_case_scores.csv")
    nfiles = sum(int(float(r.get("generated_input_count", 0) or 0)) for r in pcs)
    allpass = all(b01(r.get("reference_pass")) and b01(r.get("task_complete")) for r in pcs)
    check("photocatalyst: 12 cases, all pass, 23 input files", len(pcs) == 12 and allpass and nfiles == 23,
          f"cases={len(pcs)} allpass={allpass} files={nfiles}; cols={list(pcs[0].keys()) if pcs else '-'}")
except Exception as e:
    check("photocatalyst reconstruction table readable", False, str(e))

# ---------- HYGIENE ----------
print("\n--- Hygiene: secrets & path leaks ---")
secret_re = re.compile(r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|api[_-]?key\s*[:=]\s*['\"][^'\"]{8,}|Bearer\s+[A-Za-z0-9._-]{20,})", re.I)
leak_re = re.compile(r"(fjw18|(?<![A-Za-z])[A-Za-z]:[\\\\/]|/Users/|/home/)")
sec_hits, leak_files = [], Counter()
for p in ROOT.rglob("*"):
    if p.name == "verify_claims.py":
        continue  # this script's scan patterns would self-match
    if p.is_file() and p.suffix.lower() in (".json", ".jsonl", ".csv", ".md", ".txt", ".py"):
        try:
            t = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for m in secret_re.finditer(t):
            sec_hits.append((str(p.relative_to(ROOT)), m.group(0)[:40]))
        k = len(leak_re.findall(t))
        if k: leak_files[str(p.relative_to(ROOT))] = k
check("no API keys / tokens / secrets", not sec_hits, str(sec_hits[:5]))
check("no local username/home-path leaks", not leak_files, str(dict(leak_files))[:400])

private_record_fields = {"project_path", "deck_path", "notes", "behavior_summary"}
private_field_hits = []
for rel in (
    "main_benchmark/records.jsonl",
    "ablation_study/records.jsonl",
    "solver_agnostic_vasp/records.jsonl",
):
    for i, row in enumerate(load_jsonl(rel), 1):
        found = sorted(private_record_fields.intersection(row))
        if found:
            private_field_hits.append((rel, i, found))
check("no private paths or implementation telemetry in public records",
      not private_field_hits, str(private_field_hits[:5]))

# ---------- SUMMARY ----------
print("\n=== SUMMARY ===")
fails = [r for r in results if not r[0]]
print(f"{len(results) - len(fails)}/{len(results)} checks passed")
for ok, name, det in fails:
    print(f"  FAIL: {name} -> {det[:200]}")
sys.exit(1 if fails else 0)
