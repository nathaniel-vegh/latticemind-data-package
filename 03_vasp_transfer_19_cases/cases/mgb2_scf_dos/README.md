# MgB2 SCF plus DOS

Case identifier: `mgb2_scf_dos`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-763](https://materialsproject.org/materials/mp-763)  

## Prompt given to every system

> Create a two-step PBE workflow for hexagonal MgB2 using space group P6/mmm with a = 3.09 A and c = 3.52 A: first SCF, then DOS using the saved density. Keep the three-atom superconducting-metal cell explicit and solver-ready.

## Expected calculation stages

1. self-consistent
2. dos

The full machine-readable definition is in `case_definition.json`.
