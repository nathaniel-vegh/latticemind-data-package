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

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 1 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 1 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
