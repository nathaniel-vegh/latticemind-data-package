# BCC niobium SCF plus DOS

Case identifier: `nb_bcc_scf_dos`  
Task family: density of states  
Materials Project reference: [mp-75](https://materialsproject.org/materials/mp-75)  

## Prompt given to every system

> Create a reusable two-step workflow for bcc niobium using the one-atom primitive cell with lattice constant 3.31 A: first SCF, then DOS using the saved density. Keep the setup small but physically reasonable for a superconducting metal.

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
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-75 | materials_project_material_id = "mp-75"; target_lengths_angstrom = [2.8732, 2.8732, 2.8732]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-75 | Metallic-character check. |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
