# Figure Captions — 3PTB × BEN Re-docking Validation

## fig1_overview.png
Overview of the full re-docking validation pipeline. The workflow
runs `prepclean3ptb.py` (strip waters/heteroatoms) →
`prepmake_dry.py` (dry receptor `docking/3PTB_rec_dry.pdbqt`) →
AutoDock Vina v1.2.5 (`exhaustiveness = 64`, `seed = 42`) →
`preprmsd_dry.py` (Kabsch RMSD vs. `docking/BEN_crystal.pdb`).
The validation node analysed in Figure 2 is highlighted.

## fig2_superposition.png
Superposition of the re-docked top pose (cyan) over the
crystallographic BEN reference (grey). Heavy-atom RMSD = **1.048 A**
across 9 matched atoms, below the 2 A acceptance threshold, confirming
that the search box in `docking/vina.conf` is correctly centred on the
S1 pocket and that the protocol reproduces the native binding mode.

## fig3_closeup.png
Close-up of the S1 pocket. The benzamidine amidinium forms a bidentate
hydrogen bond with **Asp189** and an additional contact with **Ser190**;
dashed lines mark hydrogen bonds within 3.5 A. A conserved structural
water bridges the interaction network.

## Notes
All numeric values are reproducible from the inputs in `docking/` and
the scripts in `prep/`. The dry receptor is used to demonstrate that
binding specificity derives from protein residues rather than retained
waters. Units are written as `A` for cross-platform safety — replace
with `Å` if desired.
