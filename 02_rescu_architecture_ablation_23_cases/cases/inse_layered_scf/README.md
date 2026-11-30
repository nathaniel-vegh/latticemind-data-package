# Layered InSe reference-cell SCF

Case identifier: `inse_layered_scf`  
Task family: total energy  
Materials Project reference: [mp-20485](https://materialsproject.org/materials/mp-20485)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for layered hexagonal InSe using a conventional hexagonal cell with a = 4.00 A and c = 16.64 A. Keep the van-der-Waals layered motif explicit, save the density for later reuse, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `layered_structure_preserved` | yes | Structural check of the generated project | descriptor = {"species_counts": {"In": 1, "Se": 1}, "min_atom_count": 2, "requires_2d_vacuum": true, "prototype": "layered In-Se slab or layered bulk-derived cell"}; units = "structure_descriptor" |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-20485 | materials_project_material_id = "mp-20485"; target_lengths_angstrom = [4.0417, 4.0417, 17.4284]; tolerance_rel = 0.12; tolerance_abs = 0.15 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | fail |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [pass](without_validation/repeat_1/) | [pass](without_validation/repeat_2/) | [fail](without_validation/repeat_3/) |
| Remove validation recovery | fail | fail | fail |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | pass | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
