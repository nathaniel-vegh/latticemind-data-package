# Monoclinic HfO2 high-k oxide SCF

Case identifier: `hfo2_monoclinic_scf`  
Task family: total energy  
Materials Project reference: [mp-352](https://materialsproject.org/materials/mp-352)  

## Task description

> Build a reusable PBE self-consistent RESCU workflow for monoclinic HfO2 using space group P21/c with approximate lattice constants a = 5.12 A, b = 5.18 A, c = 5.29 A, and beta = 99.2 degrees. Keep the high-k oxide structure explicit, save the density for later reuse, and do not use a cubic fluorite template.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `monoclinic_structure_preserved` | yes | Structural check of the generated project | descriptor = {"species_counts": {"Hf": 1, "O": 2}, "min_atom_count": 3, "prototype": "monoclinic HfO2"}; units = "structure_descriptor" |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-352 | materials_project_material_id = "mp-352"; target_lengths_angstrom = [5.0942, 5.1506, 5.2762]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | fail | [pass](without_validation/repeat_2/) | [pass](without_validation/repeat_3/) |
| Remove validation recovery | [pass](without_validation_repair/repeat_1/) | [pass](without_validation_repair/repeat_2/) | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [fail](trial_and_repair_baseline/repeat_2/) | fail |
| Direct LLM with documentation | [pass](direct_llm_with_documentation/repeat_1/) | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
