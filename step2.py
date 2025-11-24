# BUilding Reference  graph

ref_path = "reference.hist"

ref = {}
total = 0.0

with open(ref_path) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        L_str, p_str = line.split()
        L = int(L_str)
        p = float(p_str)
        ref[L] = p
        total += p

# Normalizing the data
for L in ref:
    ref[L] /= total

print("Loaded reference lengths:", len(ref))
print("First 10 entries:")
for L in sorted(ref.keys())[:10]:
    print(L, ref[L])
