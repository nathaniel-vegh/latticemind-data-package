# Two-strain diamond SCF plus band comparison

Case identifier: `diamond_two_strain_band_gap`  
Task family: band-edge trend  
Materials Project reference: [mp-66](https://materialsproject.org/materials/mp-66)  

## Prompt given to every system

> Set up two fixed diamond strain points for band-gap comparison. For a = 3.54 A and a = 3.60 A, write one SCF input and one band-structure input using the saved density from that point. Write exactly project_root/inputs/strain_1_scf.input, project_root/inputs/strain_1_band.input, project_root/inputs/strain_2_scf.input, and project_root/inputs/strain_2_band.input. Use distinct savepaths and a standard diamond/FCC band path.

## Expected calculation stages

1. self-consistent
2. band-structure
3. self-consistent
4. band-structure

## Expected input files

- `project_root/inputs/strain_1_scf.input`
- `project_root/inputs/strain_1_band.input`
- `project_root/inputs/strain_2_scf.input`
- `project_root/inputs/strain_2_band.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `band_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_path_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-66 | materials_project_material_id = "mp-66"; target_lengths_angstrom = [2.524, 2.524, 2.524]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | no | Materials Project summary API, mp-66 |  |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | — |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.


## Packaged input and result files

[Inputs](gpt-5.4-mini/inputs/) · [Checks](gpt-5.4-mini/result_checks.csv) · [Execution records](gpt-5.4-mini/execution_records.json) · [Band data](gpt-5.4-mini/results/)
