# CaTiO3 perovskite reference-cell SCF

Case identifier: `catio3_perovskite_scf`  
Task family: total energy  
Materials Project reference: [mp-5827](https://materialsproject.org/materials/mp-5827)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for cubic perovskite CaTiO3 using space group Pm-3m with a = 3.82 A. Keep the corner-sharing TiO6 perovskite motif explicit, save the density for later reuse, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `perovskite_structure_preserved` | yes | Structural check of the generated project | descriptor = {"species_counts": {"Ca": 1, "Ti": 1, "O": 3}, "min_atom_count": 5, "prototype": "ABO3 cubic perovskite"}; units = "structure_descriptor" |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-5827 | materials_project_material_id = "mp-5827"; target_lengths_angstrom = [3.8895, 3.8895, 3.8895]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | [pass](full_latticemind/repeat_2/) | [pass](full_latticemind/repeat_3/) |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [pass](without_validation/repeat_1/) | [pass](without_validation/repeat_2/) | fail |
| Remove validation recovery | pass | [pass](without_validation_repair/repeat_2/) | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | [fail](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
