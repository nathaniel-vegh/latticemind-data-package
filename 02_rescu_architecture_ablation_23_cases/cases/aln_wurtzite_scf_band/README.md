# Wurtzite AlN SCF plus band structure

Case identifier: `aln_wurtzite_scf_band`  
Task family: band structure  
Materials Project reference: [mp-804](https://materialsproject.org/materials/mp-804)  

## Prompt given to every system

> Create a two-step PBE RESCU workflow for wurtzite aluminum nitride (AlN) using space group P63mc with a = 3.11 A and c = 4.98 A: first SCF, then band structure along a standard hexagonal high-symmetry path using the saved density. Keep the nitride structure explicit and solver-ready.

## Expected calculation stages

1. self-consistent
2. band-structure

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/band.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `band_path_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-661 | materials_project_material_id = "mp-661"; target_lengths_angstrom = [3.11, 3.11, 4.98]; tolerance_rel = 0.1; tolerance_abs = 0.15 |
| `materials_project_band_gap_ev` | no | Materials Project summary API, mp-661 | materials_project_material_id = "mp-661"; target_value = 4.06; units = "eV"; is_metal = false; preferred_gap_source = "band"; tolerance_abs = 1.5; min_observed_gap_ev = 0.5 |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | pass | pass | pass |
| Remove documentation | pass | pass | pass |
| Remove workflow contract | pass | pass | pass |
| Remove validation gate | pass | fail | pass |
| Remove validation recovery | pass | pass | pass |
| Trial-and-repair baseline | fail | pass | pass |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
