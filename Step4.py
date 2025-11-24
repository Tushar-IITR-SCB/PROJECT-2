# for resampling the query 

import gzip
import random
from collections import Counter

# upLoading reference histogram -->
def load_reference(path):
    ref = {}
    total = 0
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            L_str, p_str = line.split()
            L = int(L_str)
            p = float(p_str)
            ref[L] = p
            total += p

    # again normalize 
    for L in ref:
        ref[L] /= total
    return ref

# Calculate query probability -->
def load_query_hist(query_path):
    counts = Counter()
    with gzip.open(query_path, "rt") as f:
        for line in f:
            if not line.strip():
                continue
            fields = line.split()
            start = int(fields[1])
            end = int(fields[2])
            L = end - start
            counts[L] += 1

    total = sum(counts.values())
    probs = {L: c / total for L, c in counts.items()}
    return probs

# Calculate sampling probability -->
def compute_sampling(ref_prob, query_prob):
    weights = {}
    for L, q in query_prob.items():
        p = ref_prob.get(L, 0.0)
        if p > 0 and q > 0:
            weights[L] = p / q
        else:
            weights[L] = 0.0
    max_w = max(weights.values())
    return {L: w / max_w for L, w in weights.items()}

# now resample them
def resample(query_path, out_path, sampling_probs, seed=123):
    random.seed(seed)
    with gzip.open(query_path, "rt") as fin, gzip.open(out_path, "wt") as fout:
        for line in fin:
            fields = line.split()
            start = int(fields[1])
            end = int(fields[2])
            L = end - start
            p = sampling_probs.get(L, 0.0)
            if random.random() < p:
                fout.write(line)

#file creation-->
ref_prob = load_reference("reference.hist")
query_prob = load_query_hist("query.bed.gz")
sampling_probs = compute_sampling(ref_prob, query_prob)
resample("query.bed.gz", "query.rescaled.bed.gz", sampling_probs)

print("Done! Output written to query.rescaled.bed.gz")

