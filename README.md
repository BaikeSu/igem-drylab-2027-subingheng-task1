# 3PTB Molecular Docking & Re-docking Validation

This repository documents the molecular docking protocol and validation workflow for the **3PTB** receptor complexed with the **BEN** ligand. This module establishes a robust and reproducible baseline using **AutoDock Vina (v1.2.5)** before proceeding to screen novel, unknown ligands.

## Project Overview & Motivation

In structure-based drug design, validating the computational pipeline is as critical as the screening itself. This module focuses on **re-docking** - a technique used to verify that our defined search space, grid dimensions, and scoring function can accurately reproduce the experimentally observed binding mode of a known co-crystallized ligand.

By successfully re-docking the native BEN ligand into the 3PTB pocket, we ensure that the subsequent virtual screening of novel compounds will be based on a reliable and deterministic energy landscape.

## Methodology & Environment

The docking simulations were performed using **AutoDock Vina v1.2.5** on a Windows environment. To ensure strict reproducibility, the random seed was fixed, and all parameters were centralized into a configuration file (`vina.conf`).

### Key Parameters

- **Receptor**: `docking/3PTB_rec_dry.pdbqt`
- **Ligand**: `docking/BEN_crystal.pdbqt`
- **Scoring Function**: `vina`
- **Exhaustiveness**: `64`
- **Random Seed**: `42`
- **Search Space**: Centered on the BEN binding site with a grid size of 24x24x24 A

## Usage & Reproducibility

To reproduce the docking results locally, note that **`vina.exe` is intentionally not committed** to this repository (it is excluded via `.gitignore`). Please download AutoDock Vina v1.2.5 and place `vina.exe` in the repository root (or add it to your system `PATH`). Then run the following command in your terminal:

```powershell
.\vina.exe --config docking\vina.conf --out docking\verify_out.pdbqt > docking\verify.log
```

The `vina.conf` file encapsulates all necessary search space coordinates and algorithm settings, guaranteeing that the output is deterministic.

## Results & Validation

### 1. Binding Affinity Reproduction

The re-docking protocol successfully reproduced the exact binding affinities of the original run. The top 5 binding modes generated are as follows:

| Mode | Affinity (kcal/mol) | RMSD to Best Pose (A) |
| :--- | :--- | :--- |
| **1** | **-6.035** | 0.000 |
| 2 | -6.023 | 0.047 |
| 3 | -5.079 | 2.600 |
| 4 | -4.929 | 2.397 |
| 5 | -4.928 | 2.402 |

### 2. Spatial Accuracy (RMSD vs. Crystal)

To validate the spatial accuracy of the top pose, we calculated the heavy-atom Root Mean Square Deviation (RMSD) between the Vina-predicted Pose 1 and the original crystallographic ligand using a custom Kabsch algorithm script (`prep/rmsd_dry.py`).

- **Matched Heavy Atoms**: 9
- **Absolute RMSD**: **1.048 A**

Based on the widely accepted **2 A convention** in structural biology, an RMSD below this threshold indicates a highly accurate spatial superposition. Therefore, our re-docking is considered **highly successful**, demonstrating that the protocol reliably recovers the native binding conformation within the 3PTB pocket.

## Methodological Reflections

During the development and validation of this pipeline, several technical challenges were addressed to ensure scientific rigor:

1. **What Re-docking Validates** - Re-docking acts as a technical control. It verifies that our configuration files accurately capture all parameters from the original command line and proves that the predicted binding mode is a robust feature of the defined energy landscape, rather than a random artifact of the Monte Carlo search.
2. **Overcoming Configuration Errors** - The most time-consuming step was troubleshooting configuration file parsing errors during the migration to Vina 1.2.5. The software initially rejected the run due to a deprecated `--log` argument (resolved via PowerShell output redirection `>`). Furthermore, a silent failure occurred where the software fell back to default values due to a single-character typo (`num_mods` instead of `num_modes`). Correcting this strict `key = value` formatting ultimately allowed the configuration to parse correctly, yielding a 100% match with the original affinity scores.
3. **Longest Time-Consuming Step & How It Was Resolved** - The step that consumed the most time was not the docking run itself (a Vina 1.2.5 execution with `exhaustiveness = 64` finishes in minutes), but getting the *prepared inputs* and the *validation metric* to agree. BEN's protonation state and auto-generated atom types repeatedly blocked a clean heavy-atom mapping against the crystal pose, and the strict `key = value` parsing of `vina.conf` (see point 2) compounded the issue. I resolved it by making every stage deterministic and independently checkable: fixing the random seed (`42`), cross-verifying the protonated (`BEN_protonated.sdf/.pdb`) and Meeko-generated (`BEN_meeko.pdbqt`) ligand variants against the crystal reference, running dry (`3PTB_rec_dry`) and wet (`3PTB_rec_wet`) receptors in parallel to isolate the influence of buried structural waters, and re-reading `docking/verify.log` after each iteration. The workflow only converged once the top-pose affinity reproduced the original run and the heavy-atom RMSD settled at **1.048 A** - safely under the 2 A acceptance threshold.

## Directory Structure

```text
Dock3PTB/
├── README.md                # Project overview, reproduction guide, and methodological reflections
├── AI_USAGE.md              # Documentation of AI tool usage and human oversight
├── .gitignore               # Excludes vina.exe and other binaries
├── figures/                 # Validation figures with captions
│   ├── fig1_overview.png
│   ├── fig2_superposition.png
│   ├── fig3_closeup.png
│   └── captions.md          # Figure descriptions and key observations
├── pymol/                   # PyMOL visualization scripts
│   ├── extract.pml          # Extract binding site residues
│   ├── figure.pml           # Generate superposition figure
│   └── figure3_final.pml    # Generate close-up figure with interactions
├── docking/                 # All docking inputs, outputs, and logs
│   ├── vina.conf            # Centralized docking parameters
│   ├── 3PTB_rec_dry.pdbqt   # Prepared receptor (dry)
│   ├── BEN_crystal.pdbqt    # Prepared ligand (PDBQT format)
│   ├── BEN_crystal.pdb      # Reference ligand (PDB format for RMSD)
│   ├── verify_out.pdbqt     # Re-docked ligand poses
│   └── verify.log           # Docking output log
└── prep/                    # Structure preparation & analysis scripts
    ├── clean3ptb.py         # Remove waters and heteroatoms from PDB
    ├── make_dry.py          # Generate dry receptor preparation
    └── rmsd_dry.py          # Custom Kabsch algorithm for RMSD calculation
```

## Citations & References

If you use the structures, software, or scripts from this repository, please consider citing the following original works:

### 1. Crystal Structure (PDB ID: 3PTB)

The reference receptor-ligand complex structure (bovine beta-trypsin in complex with benzamidine) was retrieved from the RCSB Protein Data Bank.

- **PDB Entry**: 3PTB (released 1983-01-18; X-ray diffraction, 1.70 A resolution)
- **Original Structure Citation**:
  > Marquart, M., Walter, J., Deisenhofer, J., Bode, W., & Huber, R. (1983). The geometry of the reactive site and of the peptide groups in trypsin, trypsinogen and its complexes with inhibitors. *Acta Crystallographica Section B*, 39(3), 480-490.
- **PDB DOI**:
  > https://doi.org/10.2210/pdb3PTB/pdb
- **Database Entry**:
  > RCSB Protein Data Bank. *3PTB*. Retrieved from https://www.rcsb.org/structure/3PTB
- **Database Citation**:
  > Berman, H. M., Westbrook, J., Feng, Z., Gilliland, G., Bhat, T. N., Weissig, H., Shindyalov, I. N., & Bourne, P. E. (2000). The Protein Data Bank. *Nucleic Acids Research*, 28(1), 235-242.

### 2. Docking Software (AutoDock Vina)

Molecular docking simulations and re-docking validations were performed using AutoDock Vina.

- **Software Citation**:
  > Trott, O., & Olson, A. J. (2010). AutoDock Vina: improving the speed and accuracy of docking with a new scoring function, efficient optimization, and multithreading. *Journal of Computational Chemistry*, 31(2), 455-461.

### 3. RMSD Calculation Script (`prep/rmsd_dry.py`)

The heavy-atom Root Mean Square Deviation (RMSD) between the docked pose and the crystallographic ligand was calculated using a custom script based on the **Kabsch algorithm** (via Singular Value Decomposition).

- **Algorithm Reference**:
  > Kabsch, W. (1976). A solution for the best rotation to relate two sets of vectors. *Acta Crystallographica Section A*, 32(5), 922-923.
- **Script Availability**:
  > The lightweight NumPy implementation (`prep/rmsd_dry.py`) used in this project is provided in the `prep/` directory of this repository.

## License & Acknowledgements

This project is developed for the iGEM competition. We acknowledge the developers of AutoDock Vina for providing the core docking engine.
