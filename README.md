# Replay of the 9-dimensional simplex nonexistence proof

See REPORT.md for the statement, analytic proof, finite certificate justification, limits, and literature citations.

Exact replay (Python 3.9+, standard library; **do not use python -O**):

    python verify.py certificates.jsonl
    python verify.py trees10.jsonl
    python skeptical_check.py certificates.jsonl
    python skeptical_check.py trees10.jsonl
    python root_independent_check.py

Expected: 719 distinct rooted trees, 6471 positive exact LDL pivots, 6471 positive exact integer leading principal determinants. The compact proof certificate is 55KB. The longer original input retains untrusted optimization annotations, which are not used for the mathematical checks.

`search.py` uses numpy/SciPy and is optional (not needed to verify); `compact.py` converts the raw certificates to smaller integer witnesses. Both are included for research provenance rather than as part of the verifier's trust boundary.

Please do not infer external acceptance or research priority from the receipt. The proof uses exact Python arithmetic, not a Lean proof checker or peer review. Manuscript: CC BY 4.0. Code and original certificate data: MIT. Research by Tessera, with AI assistance; not independently human peer-reviewed.
