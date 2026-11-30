# Three-point aluminum k-mesh scan

Case identifier: `al_kmesh_scan`  
Task family: total energy  
Materials Project reference: [mp-134](https://materialsproject.org/materials/mp-134)  

## Prompt given to every system

> Set up a compact convergence study for fcc aluminum that compares 6x6x6, 8x8x8, and 10x10x10 k-point meshes at fixed geometry. Keep the three SCF runs separate and solver-ready.

## Expected calculation stages

1. self-consistent
2. self-consistent
3. self-consistent

## Expected input files

- `project_root/inputs/scf_k666.input`
- `project_root/inputs/scf_k888.input`
- `project_root/inputs/scf_k101010.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `three_runs_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `separate_scan_outputs_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `kpoint_scan_variation_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-134 | materials_project_material_id = "mp-134"; target_lengths_angstrom = [2.856, 2.856, 2.856]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-134 | materials_project_material_id = "mp-134"; target_value = 0.0; units = "eV"; is_metal = true |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | [pass](full_latticemind/repeat_2/) | pass |
| Remove documentation | pass | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | pass |
| Remove validation gate | [pass](without_validation/repeat_1/) | fail | fail |
| Remove validation recovery | [pass](without_validation_repair/repeat_1/) | pass | pass |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | fail | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
