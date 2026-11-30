# Zinc-blende GaAs SCF plus band structure

Case identifier: `gaas_scf_band_structure`  
Task family: band structure  
Materials Project reference: [mp-2534](https://materialsproject.org/materials/mp-2534)  

## Prompt given to every system

> Create a two-step PBE RESCU workflow for zinc-blende GaAs using the two-atom primitive cell with lattice constant 5.65 A. Step 1 should run SCF and save the density. Step 2 should run a band structure along a standard FCC high-symmetry path using the saved density.

## Expected calculation stages

1. self-consistent
2. band-structure

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/band.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `band_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_path_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-2534 | materials_project_material_id = "mp-2534"; target_lengths_angstrom = [4.066, 4.066, 4.066]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | yes | Materials Project summary API, mp-2534 | materials_project_material_id = "mp-2534"; target_value = 0.18610000000000002; units = "eV"; is_metal = false; preferred_gap_source = "band"; tolerance_abs = 0.45 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | pass | pass |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | pass | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | fail | [pass](without_validation/repeat_2/) | fail |
| Remove validation recovery | [pass](without_validation_repair/repeat_1/) | [pass](without_validation_repair/repeat_2/) | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
