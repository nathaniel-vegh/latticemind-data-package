# Benchmark prompts — 19-case VASP transfer set

The 19 frozen cases in the `solver_agnostic_vasp` campaign, in file order. Each case is a single natural-language prompt submitted to LatticeMind; the agent plans, builds, validates, and (where applicable) executes the workflow, and is scored against a frozen reference. The full machine-readable definitions (workflow contracts, allowed starting files, and automatic checks) are in the accompanying JSON file in this directory.

---

## `al_kmesh_scan`
**Three-point aluminum k-mesh scan** · family: solver-agnostic (VASP) · tags: aluminum, metal, k-point, scan, solver:vasp, solver_agnostic_subset

> Set up a compact convergence study for fcc aluminum that compares 8x8x8, 12x12x12, and 16x16x16 k-point meshes at fixed geometry. Keep the three SCF runs separate and solver-ready.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-134
- **Adapted, not copied:** The case asks for a new compact convergence set rather than a reproduction of any one documentation page.

---

## `alpha_al2o3_scf_dos`
**Alpha-Al2O3 (sapphire) SCF plus DOS** · family: solver-agnostic (VASP) · tags: aluminum-oxide, oxide, dos, qubit-dielectric, two-step, solver:vasp, solver_agnostic_subset

> Create a reusable two-step PBE workflow for alpha-Al2O3 (sapphire) using the 30-atom corundum conventional hexagonal cell with a = 4.76 A and c = 12.99 A: first an SCF run that saves the density, then a DOS calculation using the saved density. Keep the oxide cell explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-1143
- **Adapted, not copied:** The source pages do not contain an alumina DOS workflow; the benchmark requires the system to reconstruct the ceramic structure and then carry out the usual DOS handoff correctly.

---

## `bn_zincblende_scf_band`
**Zincblende BN SCF plus band structure** · family: solver-agnostic (VASP) · tags: boron-nitride, band-structure, two-step, insulator, simplified, solver:vasp, solver_agnostic_subset

> Create a two-step PBE workflow for cubic zincblende boron nitride, not hexagonal h-BN. Use the two-atom fcc primitive zincblende cell with conventional lattice constant a = 3.626 A: domain.latvec = [0 1.813 1.813; 1.813 0 1.813; 1.813 1.813 0], B at fractional [0 0 0], N at fractional [0.25 0.25 0.25], and atom.element = [1 2]. Use those 1.813 A off-diagonal latvec entries directly; do not divide them by two again. First run SCF with saved density, then run band structure along a short standard FCC path using rho.in from the SCF savepath. Keep it deadline-safe: domain.lowres around 0.30, kpoint.gridn no denser than [3 3 3] for SCF, and band line density around 24-32. Do not create a hexagonal cell, h-BN slab, vacuum direction, 15 A lattice vector, DFPT dielectric, phonon, or Raman stage.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-1639
- **Adapted, not copied:** The active case retains BN covalent-insulator coverage while removing slow four-step Raman dependencies.

---

## `diamond_band_compressed_cell`
**Compressed-cell diamond SCF plus band structure** · family: solver-agnostic (VASP) · tags: diamond, band-structure, two-step, solver:vasp, solver_agnostic_subset

> Create a two-step PBE workflow for diamond using a slightly compressed lattice constant of 3.54 A: first SCF, then band structure on a standard high-symmetry path. Reuse the saved density.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark forces the agent to adapt a geometry study into a two-step electronic workflow.

---

## `diamond_eos_three_point_compact`
**Compact three-point diamond EOS study** · family: solver-agnostic (VASP) · tags: diamond, equation-of-state, scan, solver:vasp, solver_agnostic_subset

> Set up a compact three-point equation-of-state study for diamond using lattice constants just below, near, and just above equilibrium. Keep the runs separate and ready for energy-volume comparison.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark uses a different frozen scan size and leaves out the tutorial helper scripts and plotting workflow.

---

## `diamond_scf_band_fixed_cell`
**Fixed-cell diamond SCF plus band structure** · family: solver-agnostic (VASP) · tags: diamond, band-structure, two-step, simplified, solver:vasp, solver_agnostic_subset

> Build a fixed-cell two-step workflow for diamond using the two-atom primitive cell at lattice constant 3.57 A: first SCF with saved density, then band structure on a standard FCC/diamond path using that density. Do not include a relaxation step.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The active case keeps the band-structure density handoff and removes failed relaxation dependency generation.

---

## `diamond_scf_reference_cell`
**Diamond reference-cell SCF** · family: solver-agnostic (VASP) · tags: diamond, carbon, scf, solver:vasp, solver_agnostic_subset

> Set up a reusable PBE self-consistent workflow for diamond using the two-atom primitive cell with lattice constant 3.57 A. Keep the input solver-ready and save the density for reuse.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark strips the EOS tutorial down to one reusable solver input with new frozen geometry constraints.

---

## `diamond_two_strain_band_gap`
**Two-strain diamond SCF plus band comparison** · family: solver-agnostic (VASP) · tags: diamond, band-structure, strain, two-step, simplified, solver:vasp, solver_agnostic_subset

> Set up two fixed diamond strain points for band-gap comparison. For a = 3.54 A and a = 3.60 A, write one SCF input and one band-structure input using the saved density from that point. Use distinct savepaths and a standard diamond/FCC band path.

- **Expected workflow:** self-consistent → band-structure → self-consistent → band-structure
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The active case keeps structure-property sensitivity but removes fragile VBM postprocessing.

---

## `fe_spin_dos`
**Spin-polarized iron SCF plus DOS** · family: solver-agnostic (VASP) · tags: iron, spin, dos, two-step, solver:vasp, solver_agnostic_subset

> Create a spin-polarized workflow for bcc iron: first a collinear spin SCF calculation, then a DOS calculation using the saved density. Use a reasonable initial magnetic setup for Fe.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-13
- **Adapted, not copied:** The benchmark changes both the sequence and the deliverable compared with either source tutorial alone.

---

## `fe_spin_scf_dos_chain`
**Spin-polarized iron SCF plus DOS** · family: solver-agnostic (VASP) · tags: iron, spin, dos, two-step, simplified, solver:vasp, solver_agnostic_subset

> Create a two-step collinear spin workflow for bcc iron: first a spin-polarized SCF calculation with explicit Fe magnetic moments and saved density, then a DOS calculation using that saved density. Do not create a band-structure input.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-13
- **Adapted, not copied:** The active case keeps magnetic metal electronic structure while avoiding the fragile spin band path.

---

## `gaas_scf_band_structure`
**Zinc-blende GaAs SCF plus band structure** · family: solver-agnostic (VASP) · tags: gaas, iii-v-semiconductor, band-structure, two-step, solver:vasp, solver_agnostic_subset

> Create a two-step PBE VASP workflow for zinc-blende GaAs using the two-atom primitive cell with lattice constant 5.65 A. Step 1 should run SCF and save the density. Step 2 should run a band structure along a standard FCC high-symmetry path using the saved density.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-2534
- **Adapted, not copied:** The benchmark changes both the material family and the crystal prototype while keeping the same reusable two-step workflow skeleton.

---

## `gan_wurtzite_scf_band`
**Wurtzite GaN SCF plus band structure** · family: solver-agnostic (VASP) · tags: gallium-nitride, wurtzite, piezoelectric, semiconductor, band-structure, material-breadth, solver:vasp, solver_agnostic_subset

> Create a two-step PBE VASP workflow for wurtzite GaN using space group P63mc with a = 3.19 A and c = 5.19 A: first SCF, then band structure along a standard hexagonal high-symmetry path using the saved density. Keep the nitride structure explicit and solver-ready.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-804
- **Adapted, not copied:** The case transfers the SCF-to-band workflow to a polar hexagonal semiconductor not present in the source tutorials.

---

## `ge_scf_primitive_cell`
**Primitive-cell SCF for bulk germanium** · family: solver-agnostic (VASP) · tags: germanium, scf, density-reuse, solver:vasp, solver_agnostic_subset

> Build a reusable PBE self-consistent VASP workflow for bulk germanium using the two-atom diamond primitive cell with lattice constant 5.66 A. Save the density so a later property step can reuse it, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-32
- **Adapted, not copied:** The workflow family comes from the tutorials, but the material, lattice constant, and reusable output requirement are new.

---

## `mgb2_scf_dos`
**MgB2 SCF plus DOS** · family: solver-agnostic (VASP) · tags: magnesium-diboride, superconductor, metal, hexagonal, dos, material-breadth, solver:vasp, solver_agnostic_subset

> Create a two-step PBE workflow for hexagonal MgB2 using space group P6/mmm with a = 3.09 A and c = 3.52 A: first SCF, then DOS using the saved density. Keep the three-atom superconducting-metal cell explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-763
- **Adapted, not copied:** The case uses the standard SCF-to-DOS handoff but changes to a multicomponent hexagonal metal.

---

## `nacl_rocksalt_scf`
**NaCl rocksalt reference-cell SCF** · family: solver-agnostic (VASP) · tags: sodium-chloride, halide, insulator, rocksalt, scf, material-breadth, solver:vasp, solver_agnostic_subset

> Build a reusable PBE self-consistent VASP workflow for rocksalt NaCl using the conventional cubic cell with lattice constant 5.64 A. Keep the ionic structure explicit, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-22862
- **Adapted, not copied:** The source tutorials are semiconductor workflows; this case transfers the setup pattern to a two-species rocksalt ionic crystal.

---

## `nb_bcc_scf_dos`
**BCC niobium SCF plus DOS** · family: solver-agnostic (VASP) · tags: niobium, dos, metal, two-step, superconducting-metal, solver:vasp, solver_agnostic_subset

> Create a reusable two-step workflow for bcc niobium using the one-atom primitive cell with lattice constant 3.31 A: first SCF, then DOS using the saved density. Keep the setup small but physically reasonable for a superconducting metal.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-75
- **Adapted, not copied:** The benchmark changes the material class from semiconductor to superconducting transition metal and requires the workflow to be rebuilt around a different crystal prototype.

---

## `si_scf_dos_fixed_cell`
**Fixed-cell silicon SCF plus DOS** · family: solver-agnostic (VASP) · tags: silicon, dos, two-step, simplified, solver:vasp, solver_agnostic_subset

> Build a fixed-cell two-step workflow for bulk silicon using the two-atom primitive cell near lattice constant 5.43 A: first SCF with saved density, then DOS using that saved density. Do not include a relaxation step.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-149
- **Adapted, not copied:** The active case keeps the DOS density handoff and removes brittle relaxation output parsing.

---

## `ta_bcc_reference_cell`
**BCC tantalum reference-cell SCF** · family: solver-agnostic (VASP) · tags: tantalum, scf, density-reuse, superconducting-metal, solver:vasp, solver_agnostic_subset

> Build a reusable PBE self-consistent VASP workflow for bcc tantalum using the one-atom primitive cell with lattice constant 3.30 A. Save the density so a later property step can reuse it. Keep the setup minimal and solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-50
- **Adapted, not copied:** The source tutorials are semiconductor examples; this benchmark changes both the material class and the crystal prototype while preserving the same workflow requirement.

---

## `zno_wurtzite_scf_band`
**Wurtzite ZnO SCF plus band structure** · family: solver-agnostic (VASP) · tags: zinc-oxide, wurtzite, piezoelectric, semiconductor, band-structure, material-breadth, solver:vasp, solver_agnostic_subset

> Create a two-step PBE VASP workflow for wurtzite ZnO using space group P63mc with a = 3.25 A and c = 5.20 A: first SCF, then band structure along a standard hexagonal high-symmetry path using the saved density. Keep the setup laptop-feasible and solver-ready.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-2133
- **Adapted, not copied:** The benchmark changes the lattice family from cubic semiconductor examples to a polar hexagonal compound.

---
