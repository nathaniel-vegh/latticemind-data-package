# NaCl rocksalt reference-cell SCF

Case identifier: `nacl_rocksalt_scf`  
Task family: total energy  
Materials Project reference: [mp-22862](https://materialsproject.org/materials/mp-22862)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for rocksalt NaCl using the conventional cubic cell with lattice constant 5.64 A. Keep the ionic structure explicit, save the density for later reuse, and keep the setup solver-ready.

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
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-22862 | materials_project_material_id = "mp-22862"; target_lengths_angstrom = [5.588, 5.588, 5.588]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | [pass](full_latticemind/repeat_2/) | [pass](full_latticemind/repeat_3/) |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [pass](without_validation/repeat_1/) | [pass](without_validation/repeat_2/) | [pass](without_validation/repeat_3/) |
| Remove validation recovery | pass | pass | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | fail | pass | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
