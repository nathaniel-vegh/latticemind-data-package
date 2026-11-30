# Deterministic three-point graphene k-mesh scan

Case identifier: `graphene_kmesh_scan`  
Task family: total energy  
Materials Project reference: [mp-48](https://materialsproject.org/materials/mp-48)  

## Prompt given to every system

> Set up exactly three independent SCF inputs for monolayer graphene in a fixed two-atom vacuum cell: 12x12x1, 18x18x1, and 24x24x1 k-point meshes. Write exactly project_root/inputs/scf_k12121.input, project_root/inputs/scf_k18181.input, and project_root/inputs/scf_k24241.input. Each input must have a distinct kpoint.gridn and distinct info.savepath.

## Expected calculation stages

1. self-consistent
2. self-consistent
3. self-consistent

## Expected input files

- `project_root/inputs/scf_k12121.input`
- `project_root/inputs/scf_k18181.input`
- `project_root/inputs/scf_k24241.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `three_runs_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `energy_order_stable` | yes | Structural check of the generated project | target_range = [0.0, 250.0]; units = "meV/atom"; min_point_count = 3 |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `separate_scan_outputs_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `kpoint_scan_variation_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-48 | materials_project_material_id = "mp-48"; target_lengths_angstrom = [2.4673, 2.4673]; tolerance_rel = 0.1; tolerance_abs = 0.15; ignore_vacuum_axis = true; minimum_matched_axes = 2 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-48 | Maximum sampled gap of 0.30 eV. |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
