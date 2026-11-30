# Zincblende BN SCF plus band structure

Case identifier: `bn_zincblende_scf_band`  
Task family: band structure  
Materials Project reference: [mp-1639](https://materialsproject.org/materials/mp-1639)  

## Task description

> Create a two-step PBE workflow for cubic zincblende boron nitride, not hexagonal h-BN. Use the two-atom fcc primitive zincblende cell with conventional lattice constant a = 3.626 A: domain.latvec = [0 1.813 1.813; 1.813 0 1.813; 1.813 1.813 0], B at fractional [0 0 0], N at fractional [0.25 0.25 0.25], and atom.element = [1 2]. Use those 1.813 A off-diagonal latvec entries directly; do not divide them by two. First run SCF with saved density, then run band structure along a short standard FCC path using rho.in from the SCF savepath. Use domain.lowres around 0.30, kpoint.gridn no denser than [3 3 3] for SCF, and band line density around 24-32. Write exactly project_root/inputs/scf.input and project_root/inputs/band.input. Do not create a hexagonal cell, h-BN slab, vacuum direction, 15 A lattice vector, DFPT dielectric, phonon, or Raman stage.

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
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-1639 | materials_project_material_id = "mp-1639"; target_lengths_angstrom = [3.626, 3.626, 3.626]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | no | Materials Project summary API, mp-1639 |  |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
