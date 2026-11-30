# Architecture ablation: eight variants, 23 cases, three repeats

The same 23 RESCU cases were run three times with each of eight system variants, all using
GPT-5.4-mini and the same scoring script (552 runs). The variants are described in `arms.csv`,
together with the July configuration switches of each one.

| Variant | Passed | Mean tokens per run | Total tokens / passes |
|---|---|---|---|
| Full LatticeMind | 69/69 (100.0%) | 48,938 | 48,938 |
| Remove workflow contract | 60/69 (87.0%) | 61,630 | 70,874 |
| Remove documentation | 58/69 (84.1%) | 20,946 | 24,918 |
| Remove validation recovery | 55/69 (79.7%) | 46,177 | 57,931 |
| Trial-and-repair baseline | 49/69 (71.0%) | 72,238 | 101,723 |
| Remove validation gate | 40/69 (58.0%) | 47,569 | 82,057 |
| Direct LLM with documentation | 1/69 (1.4%) | 8,318 | 573,937 |
| Direct LLM without documentation | 0/69 (0.0%) | 1,394 | n/a |

The token totals in `arm_summary.csv` include post-execution model calls for the trial-and-repair baseline. The per-run token columns in `runs.csv` count the agent’s own calls.

| File | Content |
|---|---|
| `arms.csv` | Each variant: description and configuration switches |
| `arm_summary.csv` | Runs, passes, pass rate and token use per variant |
| `runs.csv` | One row per run: outcome, execution, input counts, validation repair cycles, runner edits before execution, and token use |
| `cases.csv` | The 23 cases with their prompts |
| `cases/<case>/` | Prompt, checks and reference values; outcome grid for all variants and repeats; executed inputs where available (`<variant>/repeat_<n>/inputs_as_executed/`) |

`harness_edits_before_execution` counts input normalization changes made automatically by the LatticeMind execution harness before launching RESCU. Model-driven validation repairs are counted separately in `validation_repair_cycles`.

## Executed inputs

The run table covers all 552 evaluations. Executed inputs are available for 216 runs.

| Executed-input status | Runs | Meaning |
|---|---|---|
| Published | 216 | The case folder contains the executed inputs for this variant and repeat. |
| No solver execution recorded | 203 | The run stopped before a solver calculation was recorded. |
| Executed inputs unavailable | 121 | Execution was recorded. The package has no input deck for the run. |
| Final repeat unverified | 7 | The available deck cannot be attributed to the final repeat. |
| Input set unverified | 5 | The available files could not be verified as the input set for the scored run. |

[Input normalization](input_normalization.csv) records alias rewrites, unsupported keywords and schema validity before and after processing for each run. The gate comparison changes normalization and validation together. The separate runner edits are counted in the run table.
