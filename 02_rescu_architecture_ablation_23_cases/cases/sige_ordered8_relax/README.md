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

A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `relaxation_converged` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `relaxed_structure_output_requested` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Vegard's law for the requested ordered Si0.75Ge0.25 diamond cell (a = 0.75*a_Si + 0.25*a_Ge, a_Si=5.431, a_Ge=5.658 A). | materials_project_material_id = "mp-972751"; target_lengths_angstrom = [5.488, 5.488, 5.488]; tolerance_rel = 0.12; tolerance_abs = 0.15 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-972751 | materials_project_material_id = "mp-972751"; target_value = 0.0; units = "eV"; is_metal = true |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | fail | fail | fail |
| Remove workflow contract | fail | fail | fail |
| Remove validation gate | fail | fail | fail |
| Remove validation recovery | fail | fail | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | fail | fail | fail |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
