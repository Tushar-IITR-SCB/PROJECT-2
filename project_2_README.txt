Project 2 — Fragment Length Rescaling (cfDNA Analysis)

Objective:
The goal is to rescale the fragment length distribution of query cfDNA data so that it matches a given reference distribution. The input consists of a query BED file (query.bed.gz) and a reference histogram (reference.hist). The pipeline computes sampling probabilities p(L)/q(L), normalizes them, and resamples the original BED file to generate query.rescaled.bed.gz.

Steps:
1. Compute fragment length histogram for query.bed.gz.
2. Load reference histogram reference.hist.
3. Compute sampling probabilities s(L) = p(L) / q(L).
4. Normalize s(L) so that max = 1.
5. Subsample the query BED file accordingly.
6. Verify by generating query.rescaled.hist.
7. Plot all three histograms to confirm alignment.

Scripts Included:
- Query_hist.py (STEP1)
- sampling_probs.py (STEP2)
- resample_query.py (STEP 3)
- bed_to_hist.py (STEP 4)
- plot_generate.py(STEP 5)

Output Files:
- query.hist
- query.rescaled.bed.gz
- query.rescaled.hist
- fragment_length_distributions.png

Conclusion:
The rescaled fragment distribution closely matches the reference distribution, confirming successful normalization.