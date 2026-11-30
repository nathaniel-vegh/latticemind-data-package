# Compressed-cell diamond SCF plus band structure

Case identifier: `diamond_band_compressed_cell`  
Task family: band structure  
Materials Project reference: [mp-66](https://materialsproject.org/materials/mp-66)  

## Prompt given to every system

> Create a two-step PBE workflow for diamond using a slightly compressed lattice constant of 3.54 A: first SCF, then band structure on a standard high-symmetry path. Reuse the saved density.

## Expected calculation stages

1. self-consistent
2. band-structure

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/band.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `band_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_path_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-66 | materials_project_material_id = "mp-66"; target_lengths_angstrom = [2.524, 2.524, 2.524]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | yes | Materials Project summary API, mp-66 |  |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
