# Graphene SCF in a small vacuum cell

Case identifier: `graphene_scf_vacuum_cell`  
Task family: total energy  
Materials Project reference: [mp-48](https://materialsproject.org/materials/mp-48)  

## Prompt given to every system

> Build a reusable SCF workflow for monolayer graphene using a physically sensible two-atom periodic cell and about 18 A of vacuum normal to the layer. Save the density for follow-up analysis.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `fermi_level_defined` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-48 | materials_project_material_id = "mp-48"; target_lengths_angstrom = [2.4673, 2.4673]; tolerance_rel = 0.1; tolerance_abs = 0.15; ignore_vacuum_axis = true; minimum_matched_axes = 2 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-48 | Maximum sampled gap of 0.30 eV. |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
