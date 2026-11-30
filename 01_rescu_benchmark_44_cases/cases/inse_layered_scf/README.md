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

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
