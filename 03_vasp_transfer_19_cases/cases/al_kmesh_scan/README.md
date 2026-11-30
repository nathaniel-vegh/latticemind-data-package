# Three-point aluminum k-mesh scan

Case identifier: `al_kmesh_scan`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-134](https://materialsproject.org/materials/mp-134)  

## Prompt given to every system

> Set up a compact convergence study for fcc aluminum that compares 8x8x8, 12x12x12, and 16x16x16 k-point meshes at fixed geometry. Keep the three SCF runs separate and solver-ready.

## Expected calculation stages

1. self-consistent
2. self-consistent
3. self-consistent

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/al_kmesh_scan/) · [Native outputs](../../outputs/latticemind/al_kmesh_scan/)
