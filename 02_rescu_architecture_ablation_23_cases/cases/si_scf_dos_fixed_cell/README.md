# Fixed-cell silicon SCF plus DOS

Case identifier: `si_scf_dos_fixed_cell`  
Task family: density of states  
Materials Project reference: [mp-149](https://materialsproject.org/materials/mp-149)  

## Prompt given to every system

> Build a fixed-cell two-step workflow for bulk silicon using the two-atom primitive cell near lattice constant 5.43 A: first SCF with saved density, then DOS using that saved density. Write exactly project_root/inputs/scf.input and project_root/inputs/dos.input. Do not include a relaxation step.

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
| `dos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-149 | materials_project_material_id = "mp-149"; target_lengths_angstrom = [3.8493, 3.8493, 3.8493]; tolerance_rel = 0.08; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | no | Materials Project summary API, mp-149 | materials_project_material_id = "mp-149"; target_value = 0.6105; units = "eV"; is_metal = false; preferred_gap_source = "dos"; tolerance_abs = 0.5 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | [pass](full_latticemind/repeat_2/) | [pass](full_latticemind/repeat_3/) |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | fail |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | fail | fail | fail |
| Remove validation recovery | fail | fail | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | fail |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
