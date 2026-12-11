# Build report — Tiny LIS
- Slug: u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817
- Repo: isyaweb-a11y/tiny-lis-1211
- Algorithm: O(N log N) LIS via bisect_left on tails (strictly increasing); reads /input/<id>.in, writes /output/<id>.out; stdlib only; main.py 297 bytes.
- Public examples: 3/3 MATCH (ex1-brief, p01-edges, p02-big).
- Fuzz: 78 cases vs independent O(N^2) DP reference, 0 mismatches.
- Benchmark (cap 4s): 1x50k random 0.28s, increasing 0.38s, decreasing 0.37s, constant 0.27s, 4x50k narrow 0.58s, 50x4000 0.59s, sawtooth 0.28s.
- Kit check: 5 passed (competition_open, snapshot, license_osi, entrypoint, entry_source), 1 failed (transcripts_present — expected pre-bundle, finisher bundles), 15 skipped, 5 checked at submission.
- Repo status: see below.
