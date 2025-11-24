
# QUERY LENGHT 


import sys
import gzip
from collections import Counter

query_path = "query.bed.gz"

counts = Counter()

with gzip.open(query_path, "rt") as f:
    for line in f:
        if not line.strip():
            continue
        fields = line.rstrip("\n").split("\t")
        if len(fields) < 3:
            continue

        start = int(fields[1])
        end = int(fields[2])
        L = end - start
        if L > 0:
            counts[L] += 1

total = sum(counts.values())

print("Total fragments:", total)
print("\nlength\tcount\tprobability")

for L in sorted(counts.keys()):
    prob = counts[L] / total
    print(f"{L}\t{counts[L]}\t{prob:.8f}")
