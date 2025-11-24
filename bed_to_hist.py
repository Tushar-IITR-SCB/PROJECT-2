#coversion for graph plot 

import sys
import gzip
from collections import Counter

if len(sys.argv) != 3:
    print(f"Usage: {sys.argv[0]} input.bed.gz output.hist", file=sys.stderr)
    sys.exit(1)

in_bed = sys.argv[1]
out_hist = sys.argv[2]

counts = Counter()

with gzip.open(in_bed, "rt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        fields = line.split()
        if len(fields) < 3:
            continue
        try:
            start = int(fields[1])
            end = int(fields[2])
        except ValueError:
            continue
        L = end - start
        if L > 0:
            counts[L] += 1

total = sum(counts.values())
if total == 0:
    print("No fragments found! Check your input.", file=sys.stderr)
    sys.exit(1)

with open(out_hist, "w") as out:
    for L in sorted(counts.keys()):
        p = counts[L] / total
        out.write(f"{L}\t{p}\n")

print(f"Wrote histogram to {out_hist}")

