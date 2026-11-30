# Ordered 8-atom Si0.75Ge0.25 relaxation

Case identifier: `sige_ordered8_relax`  
Task family: structure relaxation  
Materials Project reference: [mp-972751](https://materialsproject.org/materials/mp-972751)  

## Prompt given to every system

> Create a relaxation workflow for an ordered 8-atom Si0.75Ge0.25 alloy cell. Use PBE, an explicit periodic cell, and write the relaxed structure to a file outside the savepath.

## Expected calculation stages

1. relaxation

## Expected input files

- `project_root/inputs/relaxation.input`

## Automatic checks

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `relaxation_converged` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `relaxed_structure_output_requested` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Vegard's law for the requested ordered Si0.75Ge0.25 diamond cell (a = 0.75*a_Si + 0.25*a_Ge, a_Si=5.431, a_Ge=5.658 A). | materials_project_material_id = "mp-972751"; target_lengths_angstrom = [5.488, 5.488, 5.488]; tolerance_rel = 0.12; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-972751 | Metallic-character check. |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 1 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 1 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 1 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.

The Claude relaxation output `si6ge2_relaxed_structure.mat` is a text coordinate file with an atom count followed by Cartesian positions. Read it as XYZ text.
