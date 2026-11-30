# LatticeMind data package

This package accompanies the manuscript *LatticeMind: A Validation-Gated Agentic Framework for Density Functional Theory Workflows* and its Supplemental Material. It contains the case definitions, scoring records, and selected calculation artifacts used to evaluate how LatticeMind builds and validates multistage density functional theory (DFT) workflows. It also includes production inputs, structures, and figure source data for the Rh₆/InₓGa₁₋ₓN photocatalyst study.

## Start with the evidence

| Dataset | What the manuscript reports | Where to look |
| --- | --- | --- |
| **RESCU benchmark** | GPT-5.4-mini, Gemini 3 Flash Preview, and Claude Sonnet 4.6 each passed the required checks on all 44 cases. Across 132 runs, 119 passed on the first validated plan and 13 passed after one pre-execution validation repair cycle. | [Case inventory and prompts](01_rescu_benchmark_44_cases/cases.csv) · [Case folders and scoring records](01_rescu_benchmark_44_cases/cases/) · [Token usage](01_rescu_benchmark_44_cases/token_usage.csv) |
| **Matched architecture ablation** | Eight GPT-5.4-mini variants ran the same 23 RESCU cases three times each, for 552 runs. Full LatticeMind passed 69/69 runs. Trial-and-repair passed 49/69 (71.0%), and the direct-LLM variants passed 1/69 with documentation and 0/69 without it. | [Ablation guide](02_rescu_architecture_ablation_23_cases/README.md) · [Results by variant](02_rescu_architecture_ablation_23_cases/arm_summary.csv) · [Individual runs](02_rescu_architecture_ablation_23_cases/runs.csv) |
| **VASP transfer** | With GPT-5.4-mini, LatticeMind completed 19/19 workflows and direct generation completed 7/19. LatticeMind made the required charge-density handoff in all 13 dependency chains, compared with 0/13 for direct generation. On the nine cases with band-gap reference windows, LatticeMind passed 9/9 and direct generation passed 2/9 under the same numerical criteria. | [Case inventory](03_vasp_transfer_19_cases/cases.csv) · [Direct-generation outcomes](03_vasp_transfer_19_cases/direct_case_outcomes.csv) · [Native band-edge records](03_vasp_transfer_19_cases/native_band_edges.csv) · [Inputs and retained outputs](03_vasp_transfer_19_cases/README.md) |
| **Photocatalyst application** | A setup-reconstruction test checked whether LatticeMind could assemble parts of an expert-designed production protocol from compact prompts. All 12 setup cases passed and all 23 expected RESCU input files were generated. | [Setup scores](04_photocatalyst/setup_case_scores.csv) · [Production and supporting calculations](04_photocatalyst/calculations/) · [Processed results and figure source data](04_photocatalyst/results/) |

## Reading the records

- **RESCU.** Start in a case folder to see the prompt, expected stages, reference criteria, and the three models’ outcomes. The model folders include generated inputs, extracted values, and per-check scores. The main benchmark ran each case once per model. The case guides show pre-execution repair counts where available. The ablation used three repeats per case and variant. Its run table covers every evaluation, with executed inputs available for a subset.
- **VASP.** The workflow-completion count records whether every expected stage ran to completion. The nine-case numerical comparison additionally checks gaps from the terminal band-structure or density-of-states stages and applies a 3% cell tolerance where specified. The Supplemental Material describes the scoring procedure.
- **Photocatalyst.** The production calculations provide the electronic-structure data for the study. The 12-case setup scores measure input generation and dependency checks. The [composition-trend table](04_photocatalyst/results/photocatalyst_main_trends_source.csv) summarizes three special quasirandom structures per alloy composition. Gap-window descriptors use only configurations with a clean projected gap in the uncovered region of the same Rh₆-decorated slab. At `x = 0.25`, three of three configurations qualify. At `x = 0.375`, one of three qualifies, and the near-Fermi descriptor is defined for all three. The physical conclusions apply to the sampled structures, one Rh₆ motif, and the PBE slab protocol described in the manuscript.

A solver rerun requires access to the relevant solver and its licensed files. Installation instructions for public versions are available in the [LatticeMind documentation](https://docs.nanoacademic.com/latticemind/).

## Citation and license

> Nathaniel M. Vegh, Yu Zhu, Raphaël J. Prentki, Félix Beaudoin, Shuaishuai Yuan, and Hong Guo (2026). *LatticeMind Benchmark Data*. [GitHub repository](https://github.com/nathaniel-vegh/latticemind-data-package).

Unless a file states otherwise, the package authors' data, calculation inputs and outputs, and documentation are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). See the [license scope](LICENSE_SCOPE.md) for third-party material and separately governed software and solver assets.
