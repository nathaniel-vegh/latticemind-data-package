# Two-strain diamond SCF plus band comparison

Case identifier: `diamond_two_strain_band_gap`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-66](https://materialsproject.org/materials/mp-66)  

## Prompt given to every system

> Set up two fixed diamond strain points for band-gap comparison. For a = 3.54 A and a = 3.60 A, write one SCF input and one band-structure input using the saved density from that point. Use distinct savepaths and a standard diamond/FCC band path.

## Expected calculation stages

1. self-consistent
2. band-structure
3. self-consistent
4. band-structure

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/diamond_two_strain_band_gap/) · [Native outputs](../../outputs/latticemind/diamond_two_strain_band_gap/)
