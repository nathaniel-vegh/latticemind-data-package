# O2 noncollinear spin smoke SCF

Case identifier: `o2_noncollinear_spin_smoke`  
Task family: magnetic ground state  

## Task description

> Create one laptop-safe PBE self-consistent RESCU input that demonstrates non-collinear spin using an isolated O2 molecule. Use two oxygen atoms at an O-O distance near 1.21 A inside a 10 A cubic vacuum box, Gamma-only kpoint.gridn = [1 1 1], domain.lowres around 0.40, domain.fourierInit = false, explicit spin.type = 'non-collinear', and vector magnetic seeds such as atom.magmomd = [1 90 0; 1 90 120]. Write exactly project_root/inputs/scf.input, use project-local O pseudopotentials, set option.centerMolecule = true, and save the density. Do not use a large 20 A box or any multi-file scan.

## Expected calculation stages

1. self-consistent

## Expected input files

- `project_root/inputs/scf.input`

## Automatic checks

Targets and tolerances are copied from `reference.json`. A run passes the case when every required check passes.

| Check | Required | Reference source | Criterion |
|---|---|---|---|
| `noncollinear_run_completed` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `spin_seed_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `noncollinear_setup_present` | yes | Structural check of the generated project | evaluated by the scoring script on the inputs, stage links and solver outputs |
| `molecular_bond_length_angstrom` | yes | NIST Chemistry WebBook SRD 69, constants of diatomic molecules for oxygen, O2 X 3Sigma_g^- equilibrium distance r_e | source_url = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447&Units=SI&Mask=1000#Diatomic"; target_value = 1.20752; target_bond_length_angstrom = 1.20752; tolerance_abs = 0.08; units = "Angstrom" |

## Benchmark results

| Model | Passed all required checks | Repair cycles before execution | Executed deck used for scoring |
|---|---|---|---|
| [GPT-5.4-mini](gpt-5.4-mini/) | yes | 0 | [Inputs](gpt-5.4-mini/inputs/) |
| [Gemini 3 Flash Preview](gemini-3-flash-preview/) | yes | 0 | [Inputs](gemini-3-flash-preview/inputs/) |
| [Claude Sonnet 4.6](claude-sonnet-4.6/) | yes | 0 | [Inputs](claude-sonnet-4.6/inputs/) |

The full machine-readable definition is in `case_definition.json`.
