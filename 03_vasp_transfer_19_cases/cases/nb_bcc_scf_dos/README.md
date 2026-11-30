# BCC niobium SCF plus DOS

Case identifier: `nb_bcc_scf_dos`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-75](https://materialsproject.org/materials/mp-75)  

## Prompt given to every system

> Create a reusable two-step workflow for bcc niobium using the one-atom primitive cell with lattice constant 3.31 A: first SCF, then DOS using the saved density. Keep the setup small but physically reasonable for a superconducting metal.

## Expected calculation stages

1. self-consistent
2. dos

The full machine-readable definition is in `case_definition.json`.
