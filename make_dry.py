src = "3PTB_rec.pdb"
out = []
n_wat = 0
n_ca  = 0
for l in open(src):
    if l.startswith(("ATOM", "HETATM")):
        resn = l[17:20].strip()
        if resn == "HOH":
            n_wat += 1
            continue
        if resn == "CA":
            n_ca += 1
            continue
    out.append(l)
out.append("END\n")
open("3PTB_rec_dry.pdb", "w").writelines(out)
kept = sum(1 for x in out if x.startswith(("ATOM", "HETATM")))
print("dropped water atoms =", n_wat)
print("dropped Ca atoms    =", n_ca)
print("kept (dry receptor) =", kept)
