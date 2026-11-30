# Alpha-Al2O3 (sapphire) SCF plus DOS

Case identifier: `alpha_al2o3_scf_dos`  
Task family: density of states  
Materials Project reference: [mp-1143](https://materialsproject.org/materials/mp-1143)  

## Prompt given to every system

> Create a reusable two-step PBE workflow for alpha-Al2O3 (sapphire) using the 30-atom corundum conventional hexagonal cell with a = 4.76 A and c = 12.99 A: first an SCF run that saves the density, then a DOS calculation using the saved density. Keep the oxide cell explicit and solver-ready.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/dos.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `dos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-1143 | materials_project_material_id = "mp-1143"; target_lengths_angstrom = [4.807, 4.807, 13.117]; tolerance_rel = 0.12; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | no | Materials Project summary API, mp-1143 |  |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
