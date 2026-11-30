# Zincblende 3C-SiC SCF plus band structure

Case identifier: `sic_zincblende_scf_band`  
Task family: band structure  
Materials Project reference: [mp-8062](https://materialsproject.org/materials/mp-8062)  

## Task description

> Create a two-step PBE workflow for cubic zincblende silicon carbide (3C-SiC). Use the two-atom fcc primitive zincblende cell with conventional lattice constant a = 4.358 A: domain.latvec = [0 2.179 2.179; 2.179 0 2.179; 2.179 2.179 0], Si at fractional [0 0 0], C at fractional [0.25 0.25 0.25], and atom.element = [1 2]. Use those 2.179 A off-diagonal latvec entries directly; do not divide them by two. First run SCF with saved density, then run band structure along a short standard FCC path using rho.in from the SCF savepath. Use domain.lowres around 0.30, kpoint.gridn no denser than [3 3 3] for SCF, and band line density around 24-32. Write exactly project_root/inputs/scf.input and project_root/inputs/band.input. Do not create a hexagonal cell, vacuum direction, 15 A lattice vector, DFPT dielectric, phonon, or Raman stage.

## Expected calculation stages

1. self-consistent
2. band-structure

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/band.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_path_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-8062 | materials_project_material_id = "mp-8062"; target_lengths_angstrom = [4.358, 4.358, 4.358]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | no | Materials Project summary API, mp-8062 |  |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
