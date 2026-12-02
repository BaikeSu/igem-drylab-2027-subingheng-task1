reinitialize
fetch 3PTB, type=pdb, async=0
iterate all, print(resn, resi)
select crystal_lig, resn BEN
save BEN_crystal.pdb, crystal_lig
delete all
fetch 3PTB, type=pdb, async=0
select receptor, not resn BEN
save 3PTB_rec.pdb, receptor
quit