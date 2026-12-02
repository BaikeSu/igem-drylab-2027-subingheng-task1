reinitialize
load 3PTB_rec_dry.pdb, rec
load BEN_crystal.pdb, crys
load redock_dry.pdbqt, dock

bg_color white
set ray_trace_mode, 0
set antialias, 2
set label_size, 22
set label_color, black
set dash_color, gray40

show cartoon, rec
hide lines, rec
color gray80, rec

show sticks, crys
show sticks, dock
color blue, crys
color orange, dock
set stick_radius, 0.18

# ================= Fig1 Overview??????=================
hide sticks, dock
orient crys
zoom rec, 5
ray 2400, 1800
png fig1_overview.png, 2400, 1800, ray=1
show sticks, dock

# ================= Fig2 ????????????????=================
hide cartoon, rec
show lines, rec
color gray85, rec and not (resi 189 or resi 190 or resi 215 or resi 216 or resi 219 or resi 227)
set transparency, 0.55, rec
# ????????????? 12 ? ????????
zoom crys, 12
orient crys
ray 2400, 1800
png fig2_superposition.png, 2400, 1800, ray=1
unset transparency, rec

# ================= Fig3 ???? + ?? + ???? =================
# ????????????????????????
select pocket, rec and (resi 189 or resi 190 or resi 215 or resi 216 or resi 219 or resi 227)

# ?????????
hide cartoon, rec
show lines, rec
color gray88, rec

# ???stick + ??????? rec ?????
show sticks, pocket
color wheat, pocket

# ??????????? 1 ??????
label rec and resi 189 and name OD1, "ASP189"
label rec and resi 190 and name OG,  "SER190"
label rec and resi 215 and name NE1, "TRP215"
label rec and resi 216 and name CA,  "GLY216"
label rec and resi 219 and name CA,  "GLY219"
label rec and resi 227 and name CA,  "VAL227"

# ????
distance hb_dock, dock, pocket, cutoff=3.6, label=0
set dash_width, 2.5

# ?????????????+????????????
zoom pocket or dock, 6
orient pocket or dock
ray 2400, 1800
png fig3_closeup.png, 2400, 1800, ray=1
quit
