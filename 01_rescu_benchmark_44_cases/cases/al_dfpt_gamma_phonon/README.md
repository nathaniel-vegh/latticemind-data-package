# Aluminum Gamma DFPT phonon smoke test

Case identifier: `al_dfpt_gamma_phonon`  
Task family: phonon band structure  
Materials Project reference: [mp-134](https://materialsproject.org/materials/mp-134)  

## Prompt given to every system

> Create a two-step DFPT smoke workflow for fcc aluminum: first a PBE SCF calculation that saves density and wavefunction data, then one Gamma-centered DFPT phonon calculation using that saved state. In the SCF input, use the one-atom fcc primitive cell, an odd Gamma-centered k mesh such as [5 5 5], metal DFPT settings kpoint.sampling = 'gauss' and kpoint.sigma = 0.025, option.saveWavefunction = 1, diffop.method = 'fft', and domain.fourierInit = false. In the phonon input, use rho.in = './results/scf.mat', psi.in = './results/scf.h5', and dfpt.qpointGridn = [1 1 1]. Write exactly project_root/inputs/scf.input and project_root/inputs/phonon.input. Do not create a phonon band-structure postprocessing step.

## Expected calculation stages

1. self-consistent
2. dfpt-phonon

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/phonon.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `phonon_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dfpt_dependencies_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-134 | materials_project_material_id = "mp-134"; target_lengths_angstrom = [2.856, 2.856, 2.856]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-134 | Metallic-character check. |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
