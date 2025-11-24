# for plot generation

import matplotlib.pyplot as plt

def load_hist(path, normalize=False):
    lengths = []
    probs = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            L_str, p_str = line.split()
            L = int(L_str)
            p = float(p_str)
            lengths.append(L)
            probs.append(p)
    if normalize:
        s = sum(probs)
        if s > 0:
            probs = [p / s for p in probs]
    return lengths, probs

# Load histograms
ref_L, ref_p = load_hist("reference.hist", normalize=True)
q_L, q_p = load_hist("query.hist", normalize=True)
rq_L, rq_p = load_hist("query.rescaled.hist", normalize=True)

plt.figure(figsize=(8, 5))

plt.plot(rq_L, rq_p, color="deepskyblue", label="Rescaled query")

# Plotting reference on top in dashed black -->
plt.plot(ref_L, ref_p, color="black", linestyle="--", linewidth=2,
         label="Reference (dashed)")

# Plotting original query -->
plt.plot(q_L, q_p, color="purple", label="Original query")

plt.xlabel("Fragment length (bp)")
plt.ylabel("Probability")
plt.title("Fragment length distributions: reference vs query vs rescaled")

plt.legend()
plt.tight_layout()
plt.savefig("fragment_length_distributions.png", dpi=600)

print("Saved plot to fragment_length_distributions.png")

