# Spin-polarized iron SCF plus DOS

Case identifier: `fe_spin_dos`  
Task family: solver-agnostic (VASP)  
Materials Project reference: [mp-13](https://materialsproject.org/materials/mp-13)  

## Prompt given to every system

> Create a spin-polarized workflow for bcc iron: first a collinear spin SCF calculation, then a DOS calculation using the saved density. Use a reasonable initial magnetic setup for Fe.

## Expected calculation stages

1. self-consistent
2. dos

The full machine-readable definition is in `case_definition.json`.

## Inputs and outputs

[Inputs](../../inputs/latticemind/fe_spin_dos/) · [Native outputs](../../outputs/latticemind/fe_spin_dos/)
