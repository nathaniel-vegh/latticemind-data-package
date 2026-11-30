# Fixed-cell diamond SCF plus band structure

Case identifier: `diamond_scf_band_fixed_cell`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-66](https://materialsproject.org/materials/mp-66)  

## Prompt given to every system

> Build a fixed-cell two-step workflow for diamond using the two-atom primitive cell at lattice constant 3.57 A: first SCF with saved density, then band structure on a standard FCC/diamond path using that density. Do not include a relaxation step.

## Expected calculation stages

1. self-consistent
2. band-structure

The full machine-readable definition is in `case_definition.json`.
