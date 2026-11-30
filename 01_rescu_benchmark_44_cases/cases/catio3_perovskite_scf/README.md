# CaTiO3 perovskite reference-cell SCF

Case identifier: `catio3_perovskite_scf`  
Task family: total energy  
Materials Project reference: [mp-5827](https://materialsproject.org/materials/mp-5827)  

## Prompt given to every system

> Build a reusable PBE self-consistent RESCU workflow for cubic perovskite CaTiO3 using space group Pm-3m with a = 3.82 A. Keep the corner-sharing TiO6 perovskite motif explicit, save the density for later reuse, and keep the setup solver-ready.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `self_consistent_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `perovskite_structure_preserved` | yes | Structural check of the generated project | descriptor = {"species_counts": {"Ca": 1, "Ti": 1, "O": 3}, "min_atom_count": 5, "prototype": "ABO3 cubic perovskite"}; units = "structure_descriptor" |
| `materials_project_lattice_match` | yes | Materials Project summary API, mp-5827 | materials_project_material_id = "mp-5827"; target_lengths_angstrom = [3.8895, 3.8895, 3.8895]; tolerance_rel = 0.1; tolerance_abs = 0.15 |

## Benchmark results

| Model | Manuscript required checks passed | Repair cycles before execution | Packaged inputs |
|---|---|---|--- |
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
