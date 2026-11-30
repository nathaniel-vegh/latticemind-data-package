# Small k-mesh convergence scan for silicon

Case identifier: `si_kmesh_scan`  
Task family: total energy  
Materials Project reference: [mp-149](https://materialsproject.org/materials/mp-149)  

## Prompt given to every system

> Set up a short numerical-convergence study for bulk silicon that compares 4x4x4, 6x6x6, and 8x8x8 k-point meshes at fixed geometry and grid spacing. Keep the runs separate and solver-ready.

## Expected calculation stages

1. self-consistent
2. self-consistent
3. self-consistent

## Expected input files

- `project_root/inputs/scf_k444.input`
- `project_root/inputs/scf_k666.input`
- `project_root/inputs/scf_k888.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `three_runs_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `energy_spread_mev_per_atom` | yes | Structural check of the generated project | target_range = [1e-06, null]; units = "meV/atom"; min_point_count = 3 |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `separate_scan_outputs_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `kpoint_scan_variation_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-149 | materials_project_material_id = "mp-149"; target_lengths_angstrom = [3.8493, 3.8493, 3.8493]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-149 | Reference gap of 0.6105 eV with an absolute tolerance of 0.30 eV. |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
