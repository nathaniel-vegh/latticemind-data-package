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

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `phonon_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dfpt_dependencies_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-134 | materials_project_material_id = "mp-134"; target_lengths_angstrom = [2.856, 2.856, 2.856]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-134 | materials_project_material_id = "mp-134"; target_value = 0.0; units = "eV"; is_metal = true |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [pass](without_validation/repeat_1/) | fail | fail |
| Remove validation recovery | [pass](without_validation_repair/repeat_1/) | pass | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | [pass](trial_and_repair_baseline/repeat_2/) | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
