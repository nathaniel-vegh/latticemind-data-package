# Wurtzite GaN SCF plus band structure

Case identifier: `gan_wurtzite_scf_band`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-804](https://materialsproject.org/materials/mp-804)  

## Prompt given to every system

> Create a two-step PBE VASP workflow for wurtzite GaN using space group P63mc with a = 3.19 A and c = 5.19 A: first SCF, then band structure along a standard hexagonal high-symmetry path using the saved density. Keep the nitride structure explicit and solver-ready.

## Expected calculation stages

1. self-consistent
2. band-structure

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/gan_wurtzite_scf_band/) · [Native outputs](../../outputs/latticemind/gan_wurtzite_scf_band/)
