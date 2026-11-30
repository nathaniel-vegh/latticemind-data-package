# Graphene SCF plus band structure and DOS

Case identifier: `graphene_band_dos_chain`  
Task family: density of states  
Materials Project reference: [mp-48](https://materialsproject.org/materials/mp-48)  

## Prompt given to every system

> Create a three-step workflow for monolayer graphene in a small periodic cell with vacuum: SCF first, then band structure on a standard path, then DOS using the saved density. Keep the setup concise and solver-ready.

## Expected calculation stages

1. self-consistent
2. band-structure
3. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/band.input`
- `project_root/inputs/dos.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `dirac_region_feature_present` | yes | Structural check of the generated project | dos_at_fermi_abs_max = 0.001; band_gap_abs_max = 0.05; units = "signature" |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_path_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-48 | materials_project_material_id = "mp-48"; target_lengths_angstrom = [2.4673, 2.4673]; tolerance_rel = 0.1; tolerance_abs = 0.15; ignore_vacuum_axis = true; minimum_matched_axes = 2 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-48 | Maximum sampled gap of 0.30 eV. |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | — |

The full machine-readable definition is in `case_definition.json`.

## Claude Sonnet 4.6 files

[Inputs](claude-sonnet-4.6/inputs/) · [Band data](claude-sonnet-4.6/results/graphene_band_edges.csv) · [DOS data](claude-sonnet-4.6/results/graphene_dos.csv)
