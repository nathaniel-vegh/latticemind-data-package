# Compressed-cell diamond SCF plus band structure

Case identifier: `diamond_band_compressed_cell`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-66](https://materialsproject.org/materials/mp-66)  

## Prompt given to every system

> Create a two-step PBE workflow for diamond using a slightly compressed lattice constant of 3.54 A: first SCF, then band structure on a standard high-symmetry path. Reuse the saved density.

## Expected calculation stages

1. self-consistent
2. band-structure

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/diamond_band_compressed_cell/) · [Native outputs](../../outputs/latticemind/diamond_band_compressed_cell/)
