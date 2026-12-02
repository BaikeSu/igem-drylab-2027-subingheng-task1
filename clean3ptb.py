import statistics as st
rec, ben = [], []
for ln in open("3PTB.pdb"):
    if ln.startswith(("ATOM","HETATM")):
        resn = ln[17:20].strip()
        if resn == "BEN":
            ben.append((float(ln[30:38]), float(ln[38:46]), float(ln[46:54])))
            continue
        if resn in ("HOH","CA"):
            continue
        rec.append(ln)
with open("3PTB_rec_raw.pdb","w") as f:
    f.writelines(rec); f.write("END\n")
with open("BEN_lig.pdb","w") as f:
    for ln in open("3PTB.pdb"):
        if ln.startswith("HETATM") and ln[17:20].strip()=="BEN":
            f.write(ln)
    f.write("END\n")
if ben:
    cx=st.mean(p[0] for p in ben); cy=st.mean(p[1] for p in ben); cz=st.mean(p[2] for p in ben)
    print("BEN atoms:", len(ben))
    print("CENTER  center_x=%.2f center_y=%.2f center_z=%.2f" % (cx,cy,cz))
print("Receptor atoms kept:", len(rec))
