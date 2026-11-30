# Spin-polarized iron SCF plus DOS

Case identifier: `fe_spin_scf_dos_chain`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-13](https://materialsproject.org/materials/mp-13)  

## Prompt given to every system

> Create a two-step collinear spin workflow for bcc iron: first a spin-polarized SCF calculation with explicit Fe magnetic moments and saved density, then a DOS calculation using that saved density. Do not create a band-structure input.

## Expected calculation stages

1. self-consistent
2. dos

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/fe_spin_scf_dos_chain/) · [Native outputs](../../outputs/latticemind/fe_spin_scf_dos_chain/)
