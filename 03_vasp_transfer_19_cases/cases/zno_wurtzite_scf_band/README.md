# Wurtzite ZnO SCF plus band structure

Case identifier: `zno_wurtzite_scf_band`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-2133](https://materialsproject.org/materials/mp-2133)  

## Prompt given to every system

> Create a two-step PBE VASP workflow for wurtzite ZnO using space group P63mc with a = 3.25 A and c = 5.20 A: first SCF, then band structure along a standard hexagonal high-symmetry path using the saved density. Keep the setup laptop-feasible and solver-ready.

## Expected calculation stages

1. self-consistent
2. band-structure

The full machine-readable definition is in `case_definition.json`.
