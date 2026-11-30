# MgB2 SCF plus DOS

Case identifier: `mgb2_scf_dos`  
Task family: density of states  
Materials Project reference: [mp-763](https://materialsproject.org/materials/mp-763)  

## Prompt given to every system

> Create a two-step PBE workflow for hexagonal MgB2 using space group P6/mmm with a = 3.09 A and c = 3.52 A: first SCF, then DOS using the saved density. Keep the three-atom superconducting-metal cell explicit and solver-ready.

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
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-763 | materials_project_material_id = "mp-763"; target_lengths_angstrom = [3.0628, 3.0628, 3.5209]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-763 | materials_project_material_id = "mp-763"; target_value = 0.0; units = "eV"; is_metal = true |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | pass | [pass](full_latticemind/repeat_3/) |
| Remove documentation | pass | fail | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [fail](without_validation/repeat_1/) | fail | [fail](without_validation/repeat_3/) |
| Remove validation recovery | [pass](without_validation_repair/repeat_1/) | [pass](without_validation_repair/repeat_2/) | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
