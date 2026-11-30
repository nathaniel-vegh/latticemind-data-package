# Primitive-cell SCF for bulk germanium

Case identifier: `ge_scf_primitive_cell`  
Task family: total energy  
Materials Project reference: [mp-32](https://materialsproject.org/materials/mp-32)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for bulk germanium using the two-atom diamond primitive cell with lattice constant 5.66 A. Save the density so a later property step can reuse it, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-32 | materials_project_material_id = "mp-32"; target_lengths_angstrom = [4.0127, 4.0127, 4.0127]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-32 | materials_project_material_id = "mp-32"; target_value = 0.0; units = "eV"; is_metal = true |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | [pass](full_latticemind/repeat_2/) | [pass](full_latticemind/repeat_3/) |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | pass |
| Remove validation gate | pass | [pass](without_validation/repeat_2/) | pass |
| Remove validation recovery | pass | pass | pass |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [fail](trial_and_repair_baseline/repeat_2/) | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
