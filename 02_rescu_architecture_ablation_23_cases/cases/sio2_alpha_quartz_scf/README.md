# Alpha-quartz SiO2 reference-cell SCF

Case identifier: `sio2_alpha_quartz_scf`  
Task family: total energy  
Materials Project reference: [mp-7000](https://materialsproject.org/materials/mp-7000)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for alpha-quartz SiO2 using the nine-atom trigonal cell with a = 4.91 A and c = 5.40 A. Keep the quartz network and oxygen positions explicit in a structure file, save the density for later reuse, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `oxide_network_preserved` | yes | Structural check of the generated project | descriptor = {"species_counts": {"Si": 1, "O": 2}, "min_atom_count": 3, "prototype": "alpha quartz SiO2 network"}; units = "structure_descriptor" |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-7000 | materials_project_material_id = "mp-7000"; target_lengths_angstrom = [4.915, 4.915, 5.4313]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | [pass](full_latticemind/repeat_2/) | [pass](full_latticemind/repeat_3/) |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | fail | fail | fail |
| Remove validation recovery | fail | fail | fail |
| Trial-and-repair baseline | fail | fail | fail |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
