# Carbon SCF plus potential

Case identifier: `carbon_scf_plus_potential`  
Task family: potential  
Materials Project reference: [mp-66](https://materialsproject.org/materials/mp-66)  

## Prompt given to every system

> Set up a simple two-step workflow for diamond carbon: first run an SCF calculation, then run a potential calculation using the saved density so the potentials can be inspected.

## Expected calculation stages

1. self-consistent
2. potential

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/potential.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `potential_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `potential_outputs_written` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `potential_dependency_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-66 | materials_project_material_id = "mp-66"; target_lengths_angstrom = [2.524, 2.524, 2.524]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
