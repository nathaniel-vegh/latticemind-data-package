# Three-point MgO EOS study

Case identifier: `mgo_eos_three_point`  
Task family: total energy  
Materials Project reference: [mp-1265](https://materialsproject.org/materials/mp-1265)  

## Prompt given to every system

> Set up a deterministic three-point PBE equation-of-state study for rocksalt MgO at conventional cubic lattice constants a = 4.13 A, 4.21 A, and 4.29 A. Write exactly project_root/inputs/eos_1.input, project_root/inputs/eos_2.input, and project_root/inputs/eos_3.input. Each file must be a separate SCF input with explicit Mg/O rocksalt positions, a distinct lattice, a distinct info.savepath, and solver-ready settings.

## Expected calculation stages

1. self-consistent
2. self-consistent
3. self-consistent

## Expected input files

- `project_root/inputs/eos_1.input`
- `project_root/inputs/eos_2.input`
- `project_root/inputs/eos_3.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `three_runs_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `minimum_energy_point_identified` | yes | Structural check of the generated project | expected_minimum_position = "interior"; min_point_count = 3 |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `separate_scan_outputs_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `eos_scan_variation_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-1265 | materials_project_material_id = "mp-1265"; target_lengths_angstrom = [4.194, 4.194, 4.194]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
