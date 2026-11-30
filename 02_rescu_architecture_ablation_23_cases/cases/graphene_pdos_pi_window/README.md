# Graphene SCF plus PDOS near the Fermi level

Case identifier: `graphene_pdos_pi_window`  
Task family: density of states  
Materials Project reference: [mp-48](https://materialsproject.org/materials/mp-48)  

## Prompt given to every system

> Build a two-step workflow for monolayer graphene in a periodic cell with vacuum: SCF first, then PDOS focused on the carbon p contribution near the Fermi level. Use a physically sensible 2-atom graphene cell.

## Expected calculation stages

1. self-consistent
2. dos

## Expected input files

- `project_root/inputs/scf.input`
- `project_root/inputs/pdos.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `pdos_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dirac_region_feature_present` | yes | Structural check of the generated project | dos_at_fermi_abs_max = 0.001; band_gap_abs_max = 0.05; units = "signature" |
| `all_steps_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `rho_dependency_handoff_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `dos_configuration_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `pdos_projection_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-48 | materials_project_material_id = "mp-48"; target_lengths_angstrom = [2.4673, 2.4673]; tolerance_rel = 0.1; tolerance_abs = 0.15; ignore_vacuum_axis = true; minimum_matched_axes = 2 |
| `materials_project_electronic_character` | yes | Materials Project summary API, mp-48 | materials_project_material_id = "mp-48"; target_value = 0.0; units = "eV"; is_metal = true; preferred_gap_source = "dos"; observed_metal_gap_max_ev = 0.5; dirac_semimetal_note = "Graphene is a Dirac semimetal (true gap 0 at K); RESCU's finite band k-mesh yields a small apparent gap (~0.2-0.35 eV) from not sampling the Dirac point exactly, so the metal-classification gap ceiling is set to 0.5 eV. A botched insulating result (>1 eV) would still fail. DOS@EF vanishes at the node, which is why the gap (not DOS@EF) governs." |

## Outcomes by arm (three repeats)

| Arm | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|
| Full LatticeMind | [pass](full_latticemind/repeat_1/) | [pass](full_latticemind/repeat_2/) | [pass](full_latticemind/repeat_3/) |
| Remove documentation | [pass](without_documentation/repeat_1/) | [pass](without_documentation/repeat_2/) | [pass](without_documentation/repeat_3/) |
| Remove workflow contract | [pass](without_workflow_contract/repeat_1/) | [pass](without_workflow_contract/repeat_2/) | [pass](without_workflow_contract/repeat_3/) |
| Remove validation gate | [pass](without_validation/repeat_1/) | fail | fail |
| Remove validation recovery | [pass](without_validation_repair/repeat_1/) | [pass](without_validation_repair/repeat_2/) | [pass](without_validation_repair/repeat_3/) |
| Trial-and-repair baseline | [pass](trial_and_repair_baseline/repeat_1/) | fail | [pass](trial_and_repair_baseline/repeat_3/) |
| Direct LLM with documentation | fail | fail | fail |
| Direct LLM without documentation | fail | fail | fail |

Linked cells have their executed input files in this folder.

The full machine-readable definition is in `case_definition.json`.
