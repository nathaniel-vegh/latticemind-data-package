# Fixed-cell silicon SCF plus DOS

Case identifier: `si_scf_dos_fixed_cell`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-149](https://materialsproject.org/materials/mp-149)  

## Prompt given to every system

> Build a fixed-cell two-step workflow for bulk silicon using the two-atom primitive cell near lattice constant 5.43 A: first SCF with saved density, then DOS using that saved density. Do not include a relaxation step.

## Expected calculation stages

1. self-consistent
2. dos

The full machine-readable definition is in `case_definition.json`.
