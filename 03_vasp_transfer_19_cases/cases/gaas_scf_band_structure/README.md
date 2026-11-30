# Zinc-blende GaAs SCF plus band structure

Case identifier: `gaas_scf_band_structure`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-2534](https://materialsproject.org/materials/mp-2534)  

## Prompt given to every system

> Create a two-step PBE VASP workflow for zinc-blende GaAs using the two-atom primitive cell with lattice constant 5.65 A. Step 1 should run SCF and save the density. Step 2 should run a band structure along a standard FCC high-symmetry path using the saved density.

## Expected calculation stages

1. self-consistent
2. band-structure

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/gaas_scf_band_structure/) · [Native outputs](../../outputs/latticemind/gaas_scf_band_structure/)
