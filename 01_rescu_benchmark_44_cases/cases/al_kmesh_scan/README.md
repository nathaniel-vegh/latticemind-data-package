# Three-point aluminum k-mesh scan

Case identifier: `al_kmesh_scan`  
Task family: total energy  
Materials Project reference: [mp-134](https://materialsproject.org/materials/mp-134)  

## Prompt given to every system

> Set up a compact convergence study for fcc aluminum that compares 6x6x6, 8x8x8, and 10x10x10 k-point meshes at fixed geometry. Keep the three SCF runs separate and solver-ready.

## Expected calculation stages

1. self-consistent
2. self-consistent
3. self-consistent

## Expected input files

- `project_root/inputs/scf_k666.input`
- `project_root/inputs/scf_k888.input`
- `project_root/inputs/scf_k101010.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `three_runs_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `separate_scan_outputs_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `kpoint_scan_variation_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-134 | materials_project_material_id = "mp-134"; target_lengths_angstrom = [2.856, 2.856, 2.856]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-134 | Metallic-character check. |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
