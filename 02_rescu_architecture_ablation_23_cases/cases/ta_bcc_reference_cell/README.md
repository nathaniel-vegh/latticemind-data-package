# BCC tantalum reference-cell SCF

Case identifier: `ta_bcc_reference_cell`  
Task family: total energy  
Materials Project reference: [mp-50](https://materialsproject.org/materials/mp-50)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for bcc tantalum using the one-atom primitive cell with lattice constant 3.30 A. Save the density so a later property step can reuse it. Keep the setup minimal and solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `reusable_density_written` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-50 | materials_project_material_id = "mp-50"; target_lengths_angstrom = [2.8664, 2.8664, 2.8664]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-50 | materials_project_material_id = "mp-50"; target_value = 0.0; units = "eV"; is_metal = true |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | pass | pass | pass |
| Remove workflow contract | pass | pass | pass |
| Remove validation gate | pass | pass | pass |
| Remove validation recovery | pass | pass | pass |
| Trial-and-repair baseline | fail | pass | pass |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
