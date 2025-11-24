# Sampling probabilities

import gzip
from collections import Counter

# uploading reference histo -->
ref = {}
total_ref = 0.0
with open("reference.hist") as f:
    for line in f:
        L_str, p_str = line.split()
        L = int(L_str)
        p = float(p_str)
        ref[L] = p
        total_ref += p

for L in ref:
    ref[L] /= total_ref

# uploading query histo -->
query_counts = Counter()
with gzip.open("query.bed.gz", "rt") as f:
    for line in f:
        fields = line.split()
        start = int(fields[1])
        end = int(fields[2])
        L = end - start
        query_counts[L] += 1

total_query = sum(query_counts.values())
query_prob = {L: c / total_query for L, c in query_counts.items()}

# Calculate weighs w(L) = p(L) / q(L) -->
weights = {}
for L, q in query_prob.items():
    p = ref.get(L, 0.0)
    if q > 0 and p > 0:
        weights[L] = p / q
    else:
        weights[L] = 0.0

# Normalizing weights to sampling probabilities s(L) -->
max_w = max(weights.values())
sampling_probs = {L: w / max_w for L, w in weights.items()}

# fro printing first 20 sampling probabilities -->
print("L\tp(L)/q(L)\tsampling_prob")
for L in sorted(sampling_probs)[:20]:
    print(L, weights[L], sampling_probs[L])

