# Alpha-Al2O3 (sapphire) SCF plus DOS

Case identifier: `alpha_al2o3_scf_dos`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-1143](https://materialsproject.org/materials/mp-1143)  

## Prompt given to every system

> Create a reusable two-step PBE workflow for alpha-Al2O3 (sapphire) using the 30-atom corundum conventional hexagonal cell with a = 4.76 A and c = 12.99 A: first an SCF run that saves the density, then a DOS calculation using the saved density. Keep the oxide cell explicit and solver-ready.

## Expected calculation stages

1. self-consistent
2. dos

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/alpha_al2o3_scf_dos/) · [Native outputs](../../outputs/latticemind/alpha_al2o3_scf_dos/)
