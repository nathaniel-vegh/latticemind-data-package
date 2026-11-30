# Primitive-cell SCF for bulk germanium

Case identifier: `ge_scf_primitive_cell`  
Task family: total energy  
Materials Project reference: [mp-32](https://materialsproject.org/materials/mp-32)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for bulk germanium using the two-atom diamond primitive cell with lattice constant 5.66 A. Save the density so a later property step can reuse it, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-32 | materials_project_material_id = "mp-32"; target_lengths_angstrom = [4.0127, 4.0127, 4.0127]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-32 | Metallic-character check. |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
