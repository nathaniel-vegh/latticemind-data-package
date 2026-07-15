# LatticeMind benchmark data

Welcome to the public data package accompanying the LatticeMind manuscript.
This release brings together the benchmark cases, scored run records, summary
tables, and consistency checks used to support the quantitative results in the
paper.

The package is intended to make the evaluation easy to inspect and reuse.
Researchers can review the task definitions and scoring expectations, compare
results across systems, reproduce the reported summary statistics, or run the
same cases with their own LatticeMind build or another workflow system.

## Package contents

- `main_benchmark/`: 44 RESCU cases evaluated with GPT-5.4-mini, Gemini 3 Flash
  Preview, and Claude Sonnet 4.6, for 132 scored runs.
- `ablation_study/`: eight architecture variants evaluated on 23 cases with
  three repeats, for 552 scored runs.
- `solver_agnostic_vasp/`: 19 VASP transfer cases, LatticeMind results, and the
  corresponding direct-LLM baseline.
- `generated_tables/`: CSV tables supporting the benchmark, ablation, VASP,
  and photocatalyst setup-reconstruction results reported in the manuscript.
- `verify_claims.py`: a standalone script that checks the manuscript's
  quantitative claims against the released records.

Each benchmark campaign includes machine-readable case definitions and
human-readable prompts. Together, these describe the requested workflows,
expected artifacts, and scoring criteria needed to evaluate another system on
the same tasks.

## Headline results

- RESCU benchmark: 44/44 reference passes for each of GPT-5.4-mini, Gemini 3
  Flash Preview, and Claude Sonnet 4.6.
- Recovery: 119/132 runs passed on the first validated plan, and 13/132 passed
  after one validation-gated repair cycle.
- Ablation: 69/69 for full LatticeMind, 60/69 without the workflow contract,
  58/69 without documentation, 55/69 without the recovery loop, 49/69 for
  trial-and-repair, 40/69 without the validation gate, 1/69 for direct LLM with
  documentation, and 0/69 for direct LLM without documentation.
- VASP transfer: 19/19 reference passes. The direct-LLM baseline produced
  runnable inputs for 7/19 cases and completed 0/13 required density handoffs.
- Photocatalyst setup reconstruction: 12/12 workflows and 23/23 input files.

## Verify the results

Run the complete audit from the repository root:

```bash
python verify_claims.py
```

The script performs 40 checks covering the reported benchmark totals,
ablation outcomes, VASP transfer results, photocatalyst reconstruction results,
and package consistency.

## Data provenance

The records in this package were prepared from the completed LatticeMind
benchmark campaigns used for the manuscript. The main benchmark contains 132
runs, the ablation study contains 552 runs, and the VASP transfer study contains
19 runs. The included case manifests, prompts, scoring records, and generated
tables provide a traceable path from individual benchmark outcomes to the
aggregate values reported in the paper.

## License and attribution

The benchmark data, case definitions, prompts, tables, records, and
documentation are available under the Creative Commons Attribution 4.0
International license (`CC-BY-4.0`). The verification script is available under
the Apache License 2.0 (`Apache-2.0`). Full license texts are provided in
`LICENSE` and `LICENSES/Apache-2.0.txt`.

Suggested attribution:

> LatticeMind benchmark data, Vegh et al. (2026).
