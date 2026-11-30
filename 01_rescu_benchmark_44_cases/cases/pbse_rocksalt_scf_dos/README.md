# Rocksalt PbSe SCF plus DOS

Case identifier: `pbse_rocksalt_scf_dos`  
Task family: density of states  
Materials Project reference: [mp-2201](https://materialsproject.org/materials/mp-2201)  

## Prompt given to every system

> Create a two-step PBE workflow for rocksalt PbSe using the conventional cubic cell with lattice constant 6.12 A: first SCF, then DOS using the saved density. Keep the thermoelectric narrow-gap semiconductor structure explicit and solver-ready.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/dos.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-2201 | materials_project_material_id = "mp-2201"; target_lengths_angstrom = [6.182, 6.182, 6.182]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | yes | Materials Project summary API, mp-2201 | materials_project_material_id = "mp-2201"; target_value = 0.425699999999999; preferred_gap_source = "dos"; tolerance_abs = 0.3 |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | — | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | — | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
