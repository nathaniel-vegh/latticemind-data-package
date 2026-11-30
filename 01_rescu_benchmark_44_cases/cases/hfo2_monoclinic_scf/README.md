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

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
