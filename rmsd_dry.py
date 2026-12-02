import numpy as np

def read(path, model=None):
    atoms = []
    cur = 0
    for l in open(path):
        rec = l[:6].strip()
        if rec == "MODEL":
            p = l[10:].split()
            cur = int(p[0]) if p else cur + 1
        elif rec == "ENDMDL":
            if model is not None and cur == model:
                break
        elif rec in ("ATOM", "HETATM"):
            if model is not None and cur not in (0, model):
                continue
            if model is None and cur != 0:
                continue
            name = l[12:16].strip()
            if name.startswith("H"):
                continue
            xyz = np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
            atoms.append((name, xyz))
    d = {}
    for n, c in atoms:
        d.setdefault(n, c)
    return d

ref  = read("BEN_crystal.pdb")
dock = read("redock_dry.pdbqt", model=1)
common = sorted(set(ref) & set(dock))
print("matched heavy atoms =", len(common))
if len(common) < 3:
    print("ERROR: ??????????????")
    raise SystemExit

P = np.array([dock[n] for n in common])
Q = np.array([ref[n]  for n in common])
P = P - P.mean(0)
Q = Q - Q.mean(0)
U, S, Vt = np.linalg.svd(P.T @ Q)
d = np.sign(np.linalg.det(Vt.T @ U.T))
D = np.eye(3); D[2, 2] = d
R = Vt.T @ D @ U.T
rmsd = np.sqrt(np.mean(np.sum((P @ R.T - Q) ** 2, axis=1)))
print("TOP-pose heavy-atom RMSD vs crystal = %.3f A" % rmsd)
