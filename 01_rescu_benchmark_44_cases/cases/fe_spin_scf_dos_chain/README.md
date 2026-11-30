# Spin-polarized iron SCF plus DOS

Case identifier: `fe_spin_scf_dos_chain`  
Task family: density of states  
Materials Project reference: [mp-13](https://materialsproject.org/materials/mp-13)  

## Prompt given to every system

> Create a two-step collinear spin workflow for bcc iron: first a spin-polarized SCF calculation with explicit Fe magnetic moments and saved density, then a DOS calculation using that saved density. Write exactly project_root/inputs/scf.input and project_root/inputs/dos.input. Do not create a band-structure input.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/dos.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `spin_polarized_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `spin_seed_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-13 | materials_project_material_id = "mp-13"; target_lengths_angstrom = [2.48, 2.48, 2.48]; tolerance_rel = 0.12; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-13 | Metallic-character check. |
| `materials_project_magnetic_character` | yes | Materials Project summary API, mp-13 | materials_project_material_id = "mp-13"; is_magnetic = true; ordering = "FM" |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
