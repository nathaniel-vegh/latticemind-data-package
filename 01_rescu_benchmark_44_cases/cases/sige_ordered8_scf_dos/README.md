# Ordered Si0.75Ge0.25 SCF plus DOS

Case identifier: `sige_ordered8_scf_dos`  
Task family: density of states  
Scoring reference: [reference.json](reference.json)  

## Prompt given to every system

> Create a two-step workflow for an ordered 8-atom Si0.75Ge0.25 alloy cell: first a PBE SCF calculation that saves the density, then a DOS calculation that uses that density. Write exactly project_root/inputs/scf.input and project_root/inputs/dos.input. Do not request band unfolding; make the Si/Ge ordering and density handoff explicit.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/dos.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `dos_run_completed` | yes | Structural check of the generated project | DOS calculation completed |
| `all_steps_completed` | yes | Structural check of the generated project | Both SCF and DOS stages completed |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | DOS uses the saved SCF density |
| `dos_configuration_present` | yes | Structural check of the generated project | DOS sampling, mesh and energy controls are defined |
| `materials_project_lattice_match` | yes | [Hom, Kiszenik, and Post](https://doi.org/10.1107/S0021889875010965) | Vegard target 5.488 Å per conventional cubic axis. Relative tolerance 0.12 and absolute tolerance 0.15 Å |
| `materials_project_electronic_character` | yes | [Adetunji et al.](https://doi.org/10.1109/ACCESS.2021.3119898) | Nonmetallic electronic character with a positive sampled DOS-stage gap. PBE comparison value 0.58 eV |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 1 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 1 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
