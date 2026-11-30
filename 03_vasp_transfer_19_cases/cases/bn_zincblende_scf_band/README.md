# Zincblende BN SCF plus band structure

Case identifier: `bn_zincblende_scf_band`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-1639](https://materialsproject.org/materials/mp-1639)  

## Task description

> Create a two-step PBE workflow for cubic zincblende boron nitride, not hexagonal h-BN. Use the two-atom fcc primitive zincblende cell with conventional lattice constant a = 3.626 Å. First run SCF and save the charge density, then reuse that density to calculate the band structure along a short standard FCC path.

## Expected calculation stages

1. self-consistent
2. band-structure

The full machine-readable definition is in `case_definition.json`.
