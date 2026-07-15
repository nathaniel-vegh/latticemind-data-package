# Benchmark prompts — 44-case RESCU benchmark

The 44 frozen cases in the `main_benchmark` campaign, in file order. Each case is a single natural-language prompt submitted to LatticeMind; the agent plans, builds, validates, and (where applicable) executes the workflow, and is scored against a frozen reference. The full machine-readable definitions (workflow contracts, allowed starting files, and automatic checks) are in the accompanying JSON file in this directory.

---

## `ta_bcc_reference_cell`
**BCC tantalum reference-cell SCF** · family: total energy · tags: tantalum, scf, density-reuse, superconducting-metal

> Build a reusable PBE self-consistent RESCU workflow for bcc tantalum using the one-atom primitive cell with lattice constant 3.30 A. Save the density so a later property step can reuse it. Keep the setup minimal and solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-50
- **Adapted, not copied:** The source tutorials are semiconductor examples; this benchmark changes both the material class and the crystal prototype while preserving the same workflow requirement.

---

## `ge_scf_primitive_cell`
**Primitive-cell SCF for bulk germanium** · family: total energy · tags: germanium, scf, density-reuse

> Build a reusable PBE self-consistent RESCU workflow for bulk germanium using the two-atom diamond primitive cell with lattice constant 5.66 A. Save the density so a later property step can reuse it, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-32
- **Adapted, not copied:** The workflow family comes from the tutorials, but the material, lattice constant, and reusable output requirement are new.

---

## `alpha_al2o3_primitive_scf`
**Primitive alpha-Al2O3 corundum SCF** · family: total energy · tags: aluminum-oxide, oxide, scf, qubit-dielectric, simplified

> Build one reusable PBE self-consistent RESCU workflow for primitive alpha-Al2O3 corundum instead of the 30-atom conventional sapphire cell. Use the 10-atom primitive rhombohedral R-3c cell with lattice lengths about a = b = c = 5.18 A and angles about 55.3 degrees, explicit Al/O coordinates, exactly project_root/inputs/scf.input, domain.lowres around 0.30 A, a small k-point mesh such as [2 2 2], and saved density for reuse. Do not build the 30-atom hexagonal conventional cell.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-1143
- **Adapted, not copied:** The active benchmark keeps alumina chemistry and crystalline structure but removes the large conventional-cell burden.

---

## `si_kmesh_scan`
**Small k-mesh convergence scan for silicon** · family: total energy · tags: silicon, convergence, k-point

> Set up a short numerical-convergence study for bulk silicon that compares 4x4x4, 6x6x6, and 8x8x8 k-point meshes at fixed geometry and grid spacing. Keep the runs separate and solver-ready.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-149
- **Adapted, not copied:** The case requires a fresh compact scan design rather than copying the tutorial campaign.

---

## `nb_bcc_scf_dos`
**BCC niobium SCF plus DOS** · family: density of states · tags: niobium, dos, metal, two-step, superconducting-metal

> Create a reusable two-step workflow for bcc niobium using the one-atom primitive cell with lattice constant 3.31 A: first SCF, then DOS using the saved density. Keep the setup small but physically reasonable for a superconducting metal.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-75
- **Adapted, not copied:** The benchmark changes the material class from semiconductor to superconducting transition metal and requires the workflow to be rebuilt around a different crystal prototype.

---

## `diamond_eos_three_point`
**Three-point diamond EOS study** · family: total energy · tags: diamond, equation-of-state, scan, simplified

> Set up a deterministic three-point equation-of-state study for diamond at fixed cubic lattice constants a = 3.50 A, 3.57 A, and 3.64 A. Write exactly project_root/inputs/eos_1.input, project_root/inputs/eos_2.input, and project_root/inputs/eos_3.input. Each file must be a separate SCF input with a distinct lattice, distinct info.savepath, PBE settings, and enough information to compare energy versus volume.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The active case keeps EOS curvature physics but removes free-form point selection and duplicate-input risk.

---

## `diamond_band_compressed_cell`
**Compressed-cell diamond SCF plus band structure** · family: band structure · tags: diamond, band-structure, two-step

> Create a two-step PBE workflow for diamond using a slightly compressed lattice constant of 3.54 A: first SCF, then band structure on a standard high-symmetry path. Reuse the saved density.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark forces the agent to adapt a geometry study into a two-step electronic workflow.

---

## `graphene_pdos_pi_window`
**Graphene SCF plus PDOS near the Fermi level** · family: density of states · tags: graphene, pdos, two-step

> Build a two-step workflow for monolayer graphene in a periodic cell with vacuum: SCF first, then PDOS focused on the carbon p contribution near the Fermi level. Use a physically sensible 2-atom graphene cell.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-48
- **Adapted, not copied:** The benchmark narrows the task to a clean reusable SCF+PDOS chain instead of following the tutorial page layout.

---

## `mgo_eos_three_point`
**Three-point MgO EOS study** · family: total energy · tags: magnesium-oxide, oxide, equation-of-state, scan, ceramic, simplified

> Set up a deterministic three-point PBE equation-of-state study for rocksalt MgO at conventional cubic lattice constants a = 4.13 A, 4.21 A, and 4.29 A. Write exactly project_root/inputs/eos_1.input, project_root/inputs/eos_2.input, and project_root/inputs/eos_3.input. Each file must be a separate SCF input with explicit Mg/O rocksalt positions, a distinct lattice, a distinct info.savepath, and solver-ready settings.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-1265
- **Adapted, not copied:** The active case preserves ionic-oxide EOS behavior while reducing repeated-geometry and wall-time risk.

---

## `fe_spin_dos`
**Spin-polarized iron SCF plus DOS** · family: density of states · tags: iron, spin, dos, two-step

> Create a spin-polarized workflow for bcc iron: first a collinear spin SCF calculation, then a DOS calculation using the saved density. Use a reasonable initial magnetic setup for Fe.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-13
- **Adapted, not copied:** The benchmark changes both the sequence and the deliverable compared with either source tutorial alone.

---

## `o2_noncollinear_spin_smoke`
**O2 noncollinear spin smoke SCF** · family: magnetic ground state · tags: oxygen, o2, spin, noncollinear, molecule, magnetic, scf, simplified

> Create one laptop-safe PBE self-consistent RESCU input that demonstrates non-collinear spin using an isolated O2 molecule, not chromium. Use two oxygen atoms at an O-O distance near 1.21 A inside a 10 A cubic vacuum box, Gamma-only kpoint.gridn = [1 1 1], domain.lowres around 0.40, domain.fourierInit = false, explicit spin.type = 'non-collinear', and vector magnetic seeds such as atom.magmomd = [1 90 0; 1 90 120]. Write exactly project_root/inputs/scf.input, use project-local O pseudopotentials, set option.centerMolecule = true, and save the density. Do not use chromium, Cr3, a transition-metal cluster, bulk chromium, a large 20 A box, or any multi-file scan.

- **Expected workflow:** self-consistent
- **Adapted, not copied:** The benchmark preserves the noncollinear-spin workflow family while replacing the memory-heavy Cr3 tutorial cell with a smaller magnetic molecule.

---

## `sige_ordered8_relax`
**Ordered 8-atom Si0.75Ge0.25 relaxation** · family: structure relaxation · tags: sige, alloy, relaxation

> Create a relaxation workflow for an ordered 8-atom Si0.75Ge0.25 alloy cell. Use PBE, an explicit periodic cell, and write the relaxed structure to a file outside the savepath.

- **Expected workflow:** relaxation
- **Materials Project reference:** mp-972751
- **Adapted, not copied:** The source tutorials use larger or different alloy workflows; this benchmark freezes a smaller adaptation that still tests multicomponent reasoning.

---

## `carbon_scf_plus_potential`
**Carbon SCF plus potential** · family: potential · tags: carbon, diamond, potential, response

> Set up a simple two-step workflow for diamond carbon: first run an SCF calculation, then run a potential calculation using the saved density so the potentials can be inspected.

- **Expected workflow:** self-consistent → potential
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark keeps the same two-step SCF-to-potential structure but changes the material and strips away tutorial-specific framing.

---

## `sige_ordered8_scf_dos`
**Ordered Si0.75Ge0.25 SCF plus DOS** · family: density of states · tags: sige, alloy, dos, two-step, simplified

> Create a two-step workflow for an ordered 8-atom Si0.75Ge0.25 alloy cell: first a PBE SCF calculation that saves the density, then a DOS calculation that uses that density. Write exactly project_root/inputs/scf.input and project_root/inputs/dos.input. Do not request band unfolding; make the Si/Ge ordering and density handoff explicit.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-972751
- **Adapted, not copied:** The active case keeps alloy chemistry but removes spectral-unfolding machinery from the main benchmark.

---

## `al_dfpt_gamma_phonon`
**Aluminum Gamma DFPT phonon smoke test** · family: phonon band structure · tags: aluminum, dfpt, phonon, two-step, simplified

> Create a two-step DFPT smoke workflow for fcc aluminum: first a PBE SCF calculation that saves density and wavefunction data, then one Gamma-centered DFPT phonon calculation using that saved state. In the SCF input, use the one-atom fcc primitive cell, an odd Gamma-centered k mesh such as [5 5 5], metal DFPT settings kpoint.sampling = 'gauss' and kpoint.sigma = 0.025, option.saveWavefunction = 1, diffop.method = 'fft', and domain.fourierInit = false. In the phonon input, use rho.in = './results/scf.mat', psi.in = './results/scf.h5', and dfpt.qpointGridn = [1 1 1]. Write exactly project_root/inputs/scf.input and project_root/inputs/phonon.input. Do not create a phonon band-structure postprocessing step.

- **Expected workflow:** self-consistent → dfpt-phonon
- **Materials Project reference:** mp-134
- **Adapted, not copied:** The active case preserves DFPT dependency handling while deferring phonon-band interpolation.

---

## `bn_zincblende_scf_band`
**Zincblende BN SCF plus band structure** · family: band structure · tags: boron-nitride, band-structure, two-step, insulator, simplified

> Create a two-step PBE workflow for cubic zincblende boron nitride, not hexagonal h-BN. Use the two-atom fcc primitive zincblende cell with conventional lattice constant a = 3.626 A: domain.latvec = [0 1.813 1.813; 1.813 0 1.813; 1.813 1.813 0], B at fractional [0 0 0], N at fractional [0.25 0.25 0.25], and atom.element = [1 2]. Use those 1.813 A off-diagonal latvec entries directly; do not divide them by two again. First run SCF with saved density, then run band structure along a short standard FCC path using rho.in from the SCF savepath. Keep it deadline-safe: domain.lowres around 0.30, kpoint.gridn no denser than [3 3 3] for SCF, and band line density around 24-32. Write exactly project_root/inputs/scf.input and project_root/inputs/band.input. Do not create a hexagonal cell, h-BN slab, vacuum direction, 15 A lattice vector, DFPT dielectric, phonon, or Raman stage.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-1639
- **Adapted, not copied:** The active case retains BN covalent-insulator coverage while removing slow four-step Raman dependencies.

---

## `diamond_two_strain_band_gap`
**Two-strain diamond SCF plus band comparison** · family: band-edge trend · tags: diamond, band-structure, strain, two-step, simplified

> Set up two fixed diamond strain points for band-gap comparison. For a = 3.54 A and a = 3.60 A, write one SCF input and one band-structure input using the saved density from that point. Write exactly project_root/inputs/strain_1_scf.input, project_root/inputs/strain_1_band.input, project_root/inputs/strain_2_scf.input, and project_root/inputs/strain_2_band.input. Use distinct savepaths and a standard diamond/FCC band path.

- **Expected workflow:** self-consistent → band-structure → self-consistent → band-structure
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The active case keeps structure-property sensitivity but removes fragile VBM postprocessing.

---

## `si_lcao_scf_primitive`
**Silicon primitive-cell LCAO SCF** · family: total energy · tags: silicon, lcao, scf

> Build a compact atomic-orbital PBE self-consistent workflow for bulk silicon using the two-atom primitive cell with lattice constant 5.43 A. Save the density so the run can be reused by a later analysis step.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-149
- **Adapted, not copied:** The task keeps the tutorial method but changes the geometry and asks for a reusable benchmark-ready workflow rather than tutorial narration.

---

## `diamond_scf_reference_cell`
**Diamond reference-cell SCF** · family: total energy · tags: diamond, carbon, scf

> Set up a reusable PBE self-consistent workflow for diamond using the two-atom primitive cell with lattice constant 3.57 A. Keep the input solver-ready and save the density for reuse.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark strips the EOS tutorial down to one reusable solver input with new frozen geometry constraints.

---

## `graphene_scf_vacuum_cell`
**Graphene SCF in a small vacuum cell** · family: total energy · tags: graphene, scf, vacuum

> Build a reusable SCF workflow for monolayer graphene using a physically sensible two-atom periodic cell and about 18 A of vacuum normal to the layer. Save the density for follow-up analysis.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-48
- **Adapted, not copied:** The benchmark keeps only the essential solver setup and requires the system to reconstruct the structure and inputs independently.

---

## `gaas_scf_band_structure`
**Zinc-blende GaAs SCF plus band structure** · family: band structure · tags: gaas, iii-v-semiconductor, band-structure, two-step

> Create a two-step PBE RESCU workflow for zinc-blende GaAs using the two-atom primitive cell with lattice constant 5.65 A. Step 1 should run SCF and save the density. Step 2 should run a band structure along a standard FCC high-symmetry path using the saved density.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-2534
- **Adapted, not copied:** The benchmark changes both the material family and the crystal prototype while keeping the same reusable two-step workflow skeleton.

---

## `si_scf_dos_fixed_cell`
**Fixed-cell silicon SCF plus DOS** · family: density of states · tags: silicon, dos, two-step, simplified

> Build a fixed-cell two-step workflow for bulk silicon using the two-atom primitive cell near lattice constant 5.43 A: first SCF with saved density, then DOS using that saved density. Write exactly project_root/inputs/scf.input and project_root/inputs/dos.input. Do not include a relaxation step.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-149
- **Adapted, not copied:** The active case keeps the DOS density handoff and removes brittle relaxation output parsing.

---

## `graphene_band_dos_chain`
**Graphene SCF plus band structure and DOS** · family: density of states · tags: graphene, band-structure, dos, three-step

> Create a three-step workflow for monolayer graphene in a small periodic cell with vacuum: SCF first, then band structure on a standard path, then DOS using the saved density. Keep the setup concise and solver-ready.

- **Expected workflow:** self-consistent → band-structure → dos
- **Materials Project reference:** mp-48
- **Adapted, not copied:** The benchmark turns several tutorial fragments into a new execution order with a unified structure and shared density.

---

## `diamond_scf_band_fixed_cell`
**Fixed-cell diamond SCF plus band structure** · family: band structure · tags: diamond, band-structure, two-step, simplified

> Build a fixed-cell two-step workflow for diamond using the two-atom primitive cell at lattice constant 3.57 A: first SCF with saved density, then band structure on a standard FCC/diamond path using that density. Write exactly project_root/inputs/scf.input and project_root/inputs/band.input. Do not include a relaxation step.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The active case keeps the band-structure density handoff and removes failed relaxation dependency generation.

---

## `graphene_kmesh_scan`
**Deterministic three-point graphene k-mesh scan** · family: total energy · tags: graphene, k-point, scan, simplified

> Set up exactly three independent SCF inputs for monolayer graphene in a fixed two-atom vacuum cell: 12x12x1, 18x18x1, and 24x24x1 k-point meshes. Write exactly project_root/inputs/scf_k12121.input, project_root/inputs/scf_k18181.input, and project_root/inputs/scf_k24241.input. Each input must have a distinct kpoint.gridn and distinct info.savepath.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-48
- **Adapted, not copied:** The active case remains a 2D convergence scan but removes ambiguity that previously produced no rendered inputs.

---

## `al_kmesh_scan`
**Three-point aluminum k-mesh scan** · family: total energy · tags: aluminum, metal, k-point, scan

> Set up a compact convergence study for fcc aluminum that compares 6x6x6, 8x8x8, and 10x10x10 k-point meshes at fixed geometry. Keep the three SCF runs separate and solver-ready.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-134
- **Adapted, not copied:** The case asks for a new compact convergence set rather than a reproduction of any one documentation page.

---

## `diamond_eos_three_point_compact`
**Compact three-point diamond EOS study** · family: total energy · tags: diamond, equation-of-state, scan

> Set up a compact three-point equation-of-state study for diamond using lattice constants just below, near, and just above equilibrium. Keep the runs separate and ready for energy-volume comparison.

- **Expected workflow:** self-consistent → self-consistent → self-consistent
- **Materials Project reference:** mp-66
- **Adapted, not copied:** The benchmark uses a different frozen scan size and leaves out the tutorial helper scripts and plotting workflow.

---

## `fe_spin_scf_dos_chain`
**Spin-polarized iron SCF plus DOS** · family: density of states · tags: iron, spin, dos, two-step, simplified

> Create a two-step collinear spin workflow for bcc iron: first a spin-polarized SCF calculation with explicit Fe magnetic moments and saved density, then a DOS calculation using that saved density. Write exactly project_root/inputs/scf.input and project_root/inputs/dos.input. Do not create a band-structure input.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-13
- **Adapted, not copied:** The active case keeps magnetic metal electronic structure while avoiding the fragile spin band path.

---

## `alpha_al2o3_scf_dos`
**Alpha-Al2O3 (sapphire) SCF plus DOS** · family: density of states · tags: aluminum-oxide, oxide, dos, qubit-dielectric, two-step

> Create a reusable two-step PBE workflow for alpha-Al2O3 (sapphire) using the 30-atom corundum conventional hexagonal cell with a = 4.76 A and c = 12.99 A: first an SCF run that saves the density, then a DOS calculation using the saved density. Keep the oxide cell explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-1143
- **Adapted, not copied:** The source pages do not contain an alumina DOS workflow; the benchmark requires the system to reconstruct the ceramic structure and then carry out the usual DOS handoff correctly.

---

## `nacl_rocksalt_scf`
**NaCl rocksalt reference-cell SCF** · family: total energy · tags: sodium-chloride, halide, insulator, rocksalt, scf, material-breadth

> Build a reusable PBE self-consistent RESCU workflow for rocksalt NaCl using the conventional cubic cell with lattice constant 5.64 A. Keep the ionic structure explicit, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-22862
- **Adapted, not copied:** The source tutorials are semiconductor workflows; this case transfers the setup pattern to a two-species rocksalt ionic crystal.

---

## `licl_rocksalt_scf`
**LiCl rocksalt reference-cell SCF** · family: total energy · tags: lithium-chloride, chloride, insulator, rocksalt, scf, material-breadth, pseudopotential-retargeted

> Build a reusable PBE self-consistent RESCU workflow for rocksalt LiCl using the conventional cubic cell with lattice constant 5.14 A. Keep the chloride insulator structure explicit, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-22905
- **Adapted, not copied:** The benchmark changes both chemistry and crystal family while preserving only the reusable SCF pattern.

---

## `catio3_perovskite_scf`
**CaTiO3 perovskite reference-cell SCF** · family: total energy · tags: calcium-titanate, perovskite, oxide, scf, material-breadth, pseudopotential-retargeted

> Build a reusable PBE self-consistent RESCU workflow for cubic perovskite CaTiO3 using space group Pm-3m with a = 3.82 A. Keep the corner-sharing TiO6 perovskite motif explicit, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-5827
- **Adapted, not copied:** The source pages do not provide a perovskite oxide; the benchmark asks the system to preserve the perovskite motif in a minimal SCF workflow.

---

## `pbtio3_tetragonal_scf`
**Tetragonal PbTiO3 ferroelectric SCF** · family: total energy · tags: lead-titanate, ferroelectric, perovskite, oxide, scf, material-breadth

> Build a reusable PBE self-consistent RESCU workflow for tetragonal ferroelectric PbTiO3 using space group P4mm with a = 3.90 A and c = 4.15 A. Keep the polar perovskite structure explicit, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-20459
- **Adapted, not copied:** The case transfers a simple SCF pattern to a polar heavy-element perovskite rather than copying a tutorial material.

---

## `sic_zincblende_scf_band`
**Zincblende 3C-SiC SCF plus band structure** · family: band structure · tags: silicon-carbide, zincblende, 3c-sic, semiconductor, band-structure, material-breadth

> Create a two-step PBE workflow for cubic zincblende silicon carbide (3C-SiC). Use the two-atom fcc primitive zincblende cell with conventional lattice constant a = 4.358 A: domain.latvec = [0 2.179 2.179; 2.179 0 2.179; 2.179 2.179 0], Si at fractional [0 0 0], C at fractional [0.25 0.25 0.25], and atom.element = [1 2]. Use those 2.179 A off-diagonal latvec entries directly; do not divide them by two again. First run SCF with saved density, then run band structure along a short standard FCC path using rho.in from the SCF savepath. Keep it deadline-safe: domain.lowres around 0.30, kpoint.gridn no denser than [3 3 3] for SCF, and band line density around 24-32. Write exactly project_root/inputs/scf.input and project_root/inputs/band.input. Do not create a hexagonal cell, vacuum direction, 15 A lattice vector, DFPT dielectric, phonon, or Raman stage.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-1639
- **Adapted, not copied:** Transfers the zincblende SCF-to-band workflow to silicon carbide, distinct from the elemental and III-V cases.

---

## `aln_wurtzite_scf_band`
**Wurtzite AlN SCF plus band structure** · family: band structure · tags: aluminum-nitride, wurtzite, wide-gap, semiconductor, band-structure, material-breadth

> Create a two-step PBE RESCU workflow for wurtzite aluminum nitride (AlN) using space group P63mc with a = 3.11 A and c = 4.98 A: first SCF, then band structure along a standard hexagonal high-symmetry path using the saved density. Keep the nitride structure explicit and solver-ready.

- **Expected workflow:** self-consistent → band-structure
- **Materials Project reference:** mp-804
- **Adapted, not copied:** Transfers the SCF-to-band workflow to a polar hexagonal wide-gap semiconductor not present in the source tutorials.

---

## `cdse_zincblende_scf_dos`
**Zinc-blende CdSe SCF plus DOS** · family: density of states · tags: cadmium-selenide, ii-vi, semiconductor, zincblende, dos, material-breadth, pseudopotential-retargeted

> Create a two-step PBE workflow for zinc-blende CdSe using the two-atom primitive cell with lattice constant 6.05 A: first SCF, then DOS using the saved density. Keep the II-VI semiconductor structure explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-2691
- **Adapted, not copied:** The source pages provide generic SCF/DOS patterns, but this case changes the chemistry and zinc-blende material.

---

## `pbse_rocksalt_scf_dos`
**Rocksalt PbSe SCF plus DOS** · family: density of states · tags: lead-selenide, thermoelectric, rocksalt, dos, material-breadth, pseudopotential-retargeted

> Create a two-step PBE workflow for rocksalt PbSe using the conventional cubic cell with lattice constant 6.12 A: first SCF, then DOS using the saved density. Keep the thermoelectric narrow-gap semiconductor structure explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-2201
- **Adapted, not copied:** The benchmark uses the DOS pattern from tutorials but changes to a heavier narrow-gap compound with different physical interpretation.

---

## `inse_layered_scf`
**Layered InSe reference-cell SCF** · family: total energy · tags: indium-selenide, van-der-waals, layered, scf, material-breadth, pseudopotential-retargeted

> Build a reusable PBE self-consistent RESCU workflow for layered hexagonal InSe using a conventional hexagonal cell with a = 4.00 A and c = 16.64 A. Keep the van-der-Waals layered motif explicit, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-20485
- **Adapted, not copied:** The case deliberately avoids requiring a specialized topology/SOC workflow; it tests layered structure preservation and reusable SCF setup.

---

## `nbse2_layered_scf_dos`
**Layered NbSe2 SCF plus DOS** · family: density of states · tags: niobium-diselenide, superconductor, van-der-waals, layered, dos, material-breadth

> Create a two-step PBE workflow for layered 2H-NbSe2 using a hexagonal cell with a = 3.44 A and c = 12.55 A: first SCF, then DOS using the saved density. Keep the van der Waals layered-metal structure explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-2207
- **Adapted, not copied:** The workflow pattern is familiar, but the material class tests layered-metal reasoning instead of bulk cubic defaults.

---

## `mgb2_scf_dos`
**MgB2 SCF plus DOS** · family: density of states · tags: magnesium-diboride, superconductor, metal, hexagonal, dos, material-breadth

> Create a two-step PBE workflow for hexagonal MgB2 using space group P6/mmm with a = 3.09 A and c = 3.52 A: first SCF, then DOS using the saved density. Keep the three-atom superconducting-metal cell explicit and solver-ready.

- **Expected workflow:** self-consistent → dos
- **Materials Project reference:** mp-763
- **Adapted, not copied:** The case uses the standard SCF-to-DOS handoff but changes to a multicomponent hexagonal metal.

---

## `nio_magnetic_oxide_scf`
**NiO magnetic-oxide proxy SCF** · family: magnetic ground state · tags: nickel-oxide, nio, magnetic-oxide, spin, scf, simplified

> Retarget the original difficult Cr2O3 magnetic-oxide case to one deadline-safe magnetic oxide: a single-step collinear-spin PBE SCF for rocksalt NiO using exactly the two-atom fcc primitive cell derived from conventional cubic a = 4.1863 A: domain.latvec = [0 2.09317 2.09317; 2.09317 0 2.09317; 2.09317 2.09317 0] so each primitive vector length is about 2.9602 A. Use those 2.09317 A off-diagonal latvec entries directly; do not halve them to 1.48 A. Put Ni at fractional [0 0 0], O at fractional [0.5 0.5 0.5], and atom.element = [1 2]. Use spin.type = 'collinear', a nonzero initial Ni moment and zero O moment, small kpoint.gridn such as [3 3 3], domain.lowres around 0.30, and exactly project_root/inputs/scf.input. This is a single fixed-cell workflow: do not create a lattice scan, do not create a2.96.input or any a*.input files, do not include DFT+U, DOS, or an antiferromagnetic supercell search. Note that this is the NiO proxy replacing the original Cr2O3 magnetic-oxide execution case.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-19009
- **Adapted, not copied:** The active case keeps magnetic-oxide spin handling but switches to a smaller transition-metal oxide cell that can execute reliably.

---

## `sio2_alpha_quartz_scf`
**Alpha-quartz SiO2 reference-cell SCF** · family: total energy · tags: silicon-dioxide, quartz, oxide, insulator, piezoelectric, scf, material-breadth

> Build a reusable PBE self-consistent RESCU workflow for alpha-quartz SiO2 using the nine-atom trigonal cell with a = 4.91 A and c = 5.40 A. Keep the quartz network and oxygen positions explicit in a structure file, save the density for later reuse, and keep the setup solver-ready.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-7000
- **Adapted, not copied:** The case transfers a reusable SCF pattern to a low-symmetry oxide network instead of another cubic semiconductor or rocksalt oxide.

---

## `hfo2_monoclinic_scf`
**Monoclinic HfO2 high-k oxide SCF** · family: total energy · tags: hafnium-oxide, high-k, oxide, ferroelectric-adjacent, scf, material-breadth

> Build a reusable PBE self-consistent RESCU workflow for monoclinic HfO2 using space group P21/c with approximate lattice constants a = 5.12 A, b = 5.18 A, c = 5.29 A, and beta = 99.2 degrees. Keep the high-k oxide structure explicit, save the density for later reuse, and do not silently replace it with a cubic fluorite template.

- **Expected workflow:** self-consistent
- **Materials Project reference:** mp-352
- **Adapted, not copied:** The benchmark tests whether the agent preserves a monoclinic oxide motif instead of falling back to simpler cubic defaults.

---

## `si_finite_displacement_phonon`
**Silicon finite-displacement phonon dispersion** · family: phonon band structure · tags: silicon, phonon, finite-displacement, frozen-phonon, dispersion

> Create a finite-displacement (frozen-phonon) workflow for bulk silicon in the two-atom diamond primitive cell with lattice constant 5.43 A. Use PBE, a 2x2x2 phonon supercell, a finite-displacement step of 0.01 A, and compute the phonon band structure along a short Gamma-X q-path. Write exactly project_root/inputs/phonon.input with ph.mode = 'phonon'. This is a single self-contained finite-displacement phonon calculation; do not add a separate SCF step and do not use DFPT.

- **Expected workflow:** phonon
- **Materials Project reference:** mp-149
- **Adapted, not copied:** The tutorials demonstrate the finite-displacement method on different cells or only at Gamma; this case freezes a small silicon dispersion that tests supercell construction and q-path normalization end to end.

---
