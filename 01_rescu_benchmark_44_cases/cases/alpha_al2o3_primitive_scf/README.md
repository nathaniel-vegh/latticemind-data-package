# Primitive alpha-Al2O3 corundum SCF

Case identifier: `alpha_al2o3_primitive_scf`  
Task family: total energy  
Materials Project reference: [mp-1143](https://materialsproject.org/materials/mp-1143)  

## Prompt given to every system

> Build one reusable PBE self-consistent RESCU workflow for primitive alpha-Al2O3 corundum instead of the 30-atom conventional sapphire cell. Use the 10-atom primitive rhombohedral R-3c cell with lattice lengths about a = b = c = 5.18 A and angles about 55.3 degrees, explicit Al/O coordinates, exactly project_root/inputs/scf.input, domain.lowres around 0.30 A, a small k-point mesh such as [2 2 2], and saved density for reuse. Do not build the 30-atom hexagonal conventional cell.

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
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-1143 | materials_project_material_id = "mp-1143"; target_lengths_angstrom = [5.178, 5.178, 5.178]; tolerance_rel = 0.12; tolerance_abs = 0.15 |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
