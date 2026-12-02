reinitialize
load 3PTB_rec_wet.pdb, rec
load BEN_crystal.pdb, lig

iterate rec/resn HOH, print(resi)

bg_color white
show cartoon, rec
hide lines, rec
show sticks, lig
show spheres, rec/resn HOH
color yellow, lig
color blue_red_alpha, rec/resn HOH

distance w_ben,    rec/resn HOH, lig/resn BEN,  mode=2, label=1
distance w_ser190, rec/resn HOH, rec/resi 190,  mode=2, label=1
distance w_trp215, rec/resn HOH, rec/resi 215,  mode=2, label=1
distance w_val227, rec/resn HOH, rec/resi 227,  mode=2, label=1
distance w_asp189, lig/resn BEN, rec/resi 189,  mode=2, label=1

set label_size, 22
set dash_color, gray
zoom (rec/resn HOH), 12

ray 2400, 1800
png ben_trypsin_waterbridge.png
quit