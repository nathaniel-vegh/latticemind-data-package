# Spin-polarized iron SCF plus DOS

Case identifier: `fe_spin_dos`  
Task family: density of states  
Materials Project reference: [mp-13](https://materialsproject.org/materials/mp-13)  

## Prompt given to every system

> Create a spin-polarized workflow for bcc iron: first a collinear spin SCF calculation, then a DOS calculation using the saved density. Use a reasonable initial magnetic setup for Fe.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/dos.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `spin_polarized_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `spin_seed_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-13 | materials_project_material_id = "mp-13"; target_lengths_angstrom = [2.48, 2.48, 2.48]; tolerance_rel = 0.12; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-13 | materials_project_material_id = "mp-13"; target_value = 0.0; units = "eV"; is_metal = true |
| `materials_project_magnetic_character` | yes | Materials Project summary API, mp-13 | materials_project_material_id = "mp-13"; is_magnetic = true; ordering = "FM" |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | pass | [pass](full_latticemind/repeat_3/) |
| Remove documentation | pass | [pass](without_documentation/repeat_2/) | pass |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [pass](without_validation/repeat_1/) | [pass](without_validation/repeat_2/) | [pass](without_validation/repeat_3/) |
| Remove validation recovery | pass | [pass](without_validation_repair/repeat_2/) | pass |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
