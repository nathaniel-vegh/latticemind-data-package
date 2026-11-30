# Silicon primitive-cell LCAO SCF

Case identifier: `si_lcao_scf_primitive`  
Task family: total energy  
Materials Project reference: [mp-149](https://materialsproject.org/materials/mp-149)  

## Prompt given to every system

> Build a compact atomic-orbital PBE self-consistent workflow for bulk silicon using the two-atom primitive cell with lattice constant 5.43 A. Save the density so the run can be reused by a later analysis step.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-149 | materials_project_material_id = "mp-149"; target_lengths_angstrom = [3.8493, 3.8493, 3.8493]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | pass | pass | pass |
| Remove workflow contract | pass | pass | pass |
| Remove validation gate | pass | pass | pass |
| Remove validation recovery | pass | pass | pass |
| Trial-and-repair baseline | pass | pass | pass |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
