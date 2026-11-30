# NiO magnetic-oxide proxy SCF

Case identifier: `nio_magnetic_oxide_scf`  
Task family: magnetic ground state  
Materials Project reference: [mp-19009](https://materialsproject.org/materials/mp-19009)  

## Task description

> Set up a single-step collinear-spin PBE SCF calculation for rocksalt NiO using exactly the two-atom fcc primitive cell derived from conventional cubic a = 4.1863 A: domain.latvec = [0 2.09317 2.09317; 2.09317 0 2.09317; 2.09317 2.09317 0] so each primitive vector length is about 2.9602 A. Use those 2.09317 A off-diagonal latvec entries directly; do not halve them to 1.48 A. Put Ni at fractional [0 0 0], O at fractional [0.5 0.5 0.5], and atom.element = [1 2]. Use spin.type = 'collinear', a nonzero initial Ni moment and zero O moment, small kpoint.gridn such as [3 3 3], domain.lowres around 0.30, and exactly project_root/inputs/scf.input. This is a single fixed-cell workflow: do not create a lattice scan, do not create a2.96.input or any a*.input files, do not include DFT+U, DOS, or an antiferromagnetic supercell search.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `spin_polarized_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `magnetic_assumption_documented` | yes | Structural check of the generated project | descriptor = {"species_counts": {"Ni": 1, "O": 1}, "min_atom_count": 2, "requires_spin_setting": true, "prototype": "rocksalt NiO magnetic oxide proxy"}; units = "structure_descriptor" |
| `spin_seed_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-19009 | materials_project_material_id = "mp-19009"; target_lengths_angstrom = [4.1863, 4.1863, 4.1863]; tolerance_rel = 0.12; tolerance_abs = 0.15 |
| `materials_project_magnetic_character` | yes | Materials Project summary API, mp-19009 | materials_project_material_id = "mp-19009"; is_magnetic = true; ordering = "FM" |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | fail | fail | fail |
| Remove workflow contract | fail | fail | [fail](without_workflow_contract/repeat_3/) |
| Remove validation gate | fail | [pass](without_validation/repeat_2/) | [pass](without_validation/repeat_3/) |
| Remove validation recovery | [fail](without_validation_repair/repeat_1/) | [fail](without_validation_repair/repeat_2/) | [fail](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | fail |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
