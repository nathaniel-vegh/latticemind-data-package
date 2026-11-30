# LiCl rocksalt reference-cell SCF

Case identifier: `licl_rocksalt_scf`  
Task family: total energy  
Materials Project reference: [mp-22905](https://materialsproject.org/materials/mp-22905)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for rocksalt LiCl using the conventional cubic cell with lattice constant 5.14 A. Keep the chloride insulator structure explicit, save the density for later reuse, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `reusable_density_written` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-22905 | materials_project_material_id = "mp-22905"; target_lengths_angstrom = [5.084, 5.084, 5.084]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
