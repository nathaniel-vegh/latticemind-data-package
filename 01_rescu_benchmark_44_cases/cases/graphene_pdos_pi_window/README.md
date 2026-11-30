# Graphene SCF plus PDOS near the Fermi level

Case identifier: `graphene_pdos_pi_window`  
Task family: density of states  
Materials Project reference: [mp-48](https://materialsproject.org/materials/mp-48)  

## Prompt given to every system

> Build a two-step workflow for monolayer graphene in a periodic cell with vacuum: SCF first, then PDOS focused on the carbon p contribution near the Fermi level. Use a physically sensible 2-atom graphene cell.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/pdos.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `pdos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dirac_region_feature_present` | yes | Structural check of the generated project | dos_at_fermi_abs_max = 0.001; band_gap_abs_max = 0.05; units = "signature" |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `pdos_projection_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-48 | materials_project_material_id = "mp-48"; target_lengths_angstrom = [2.4673, 2.4673]; tolerance_rel = 0.1; tolerance_abs = 0.15; ignore_vacuum_axis = true; minimum_matched_axes = 2 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-48 | Maximum sampled gap of 0.30 eV. |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
