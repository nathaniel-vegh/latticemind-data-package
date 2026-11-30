# Zinc-blende GaAs SCF plus band structure

Case identifier: `gaas_scf_band_structure`  
Task family: band structure  
Materials Project reference: [mp-2534](https://materialsproject.org/materials/mp-2534)  

## Prompt given to every system

> Create a two-step PBE RESCU workflow for zinc-blende GaAs using the two-atom primitive cell with lattice constant 5.65 A. Step 1 should run SCF and save the density. Step 2 should run a band structure along a standard FCC high-symmetry path using the saved density.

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
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-2534 | materials_project_material_id = "mp-2534"; target_lengths_angstrom = [4.066, 4.066, 4.066]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | yes | Materials Project summary API, mp-2534 |  |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
