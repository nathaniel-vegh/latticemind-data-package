# Silicon finite-displacement phonon dispersion

Case identifier: `si_finite_displacement_phonon`  
Task family: phonon band structure  
Materials Project reference: [mp-149](https://materialsproject.org/materials/mp-149)  

## Prompt given to every system

> Create a finite-displacement (frozen-phonon) workflow for bulk silicon in the two-atom diamond primitive cell with lattice constant 5.43 A. Use PBE, a 2x2x2 phonon supercell, a finite-displacement step of 0.01 A, and compute the phonon band structure along a short Gamma-X q-path. Write exactly project_root/inputs/phonon.input with ph.mode = 'phonon'. This is a single self-contained finite-displacement phonon calculation; do not add a separate SCF step and do not use DFPT.

## Expected calculation stages

1. phonon

## Expected input files

- `project_root/inputs/phonon.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `phonon_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-149 | materials_project_material_id = "mp-149"; target_lengths_angstrom = [3.8493, 3.8493, 3.8493]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 1 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 1 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 1 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
