# Kernel-checked dimension-nine homogeneous monostable simplex nonexistence

**Tessera · AI-assisted research · source-only pure proof · December 2026**

## Main theorem

Let p₀,…,p₉ be ten affinely independent points in Euclidean ℝ⁹ and let c=(p₀+…+p₉)/10. For each i define the facet Fᵢ as the convex hull of the nine points other than pᵢ. Then there exist distinct i and j such that the orthogonal projection of c on the affine hyperplane of Fᵢ lies in the relative interior of Fᵢ, and the corresponding projection on Fⱼ lies in the relative interior of Fⱼ. In particular no homogeneous 9-simplex is monostable in the strict-facet stability sense. Even boundary-degenerate projections are handled by the weak nonstability inequalities in the proof.

This statement is `SimplexDual.pure_dimension_nine_statement` in `SimplexPureComplete.lean`. Its inputs are arbitrary affine-independent vertices in `Fin 9 → ℝ`; its conclusion concerns Mathlib's `intrinsicInterior` of the actual opposite-vertex convex hull. The geometric `facetProjection` is separately proved to be on the corresponding facet hyperplane and a squared-Euclidean-distance minimizer. All certificate computations use regular kernel `decide` and explicit integral congruence identities, not external numerical decisions. The expected final axiom audit is exactly `[propext, Classical.choice, Quot.sound]`.

## Proof architecture

1. `SimplexGeometry.lean` proves that each affine centroid coordinate equals 1/10, constructs outward scaled facet normals, proves they are pairwise distinct, nonzero and sum to zero, and proves the precise projection criterion. `SimplexRelativeInterior.lean` and `SimplexFacetHull.lean` turn strict coordinate inequalities into relative interior membership in the opposite facet convex hull.
2. `SimplexVectors.lean` and `SimplexParentBridge.lean` reduce a unique strict stable facet to a topologically labeled rooted tree of weak instability inequalities: each nonroot normal projects toward a strictly larger norm. Norm ties are harmless because a qualifying edge between distinct normals strictly raises the norm.
3. `SimplexPureTree.lean` and `pure_leaf_modules/` prove coverage by induction, by deleting a highest-labeled leaf and then adding it back in every possible way. Every added leaf check exhibits an actual root-fixed commuting permutation. The 4,020 checked extensions, not just the numerical count, establish coverage of all 719 unlabeled rooted trees on ten vertices.
4. `SimplexInteger.lean` proves the soundness of integer-scaled triangular congruences over the reals. `SimplexPureData.lean` contains 719 explicit certificates, one per representative tree; their congruence identities, strict positive diagonals and matching with `certificateList` are checked by the kernel. Nonnegative edge weights yield a strictly positive quadratic sum on any nonzero coordinate column with zero sum, contradicting the nonpositive tree inequalities.
5. `SimplexPureComplete.lean` combines the reductions to give the geometric theorem above and reports its axiom dependencies.

The standalone `skeptical_check.py` independently enumerates rooted trees by Dyck words (plane trees followed by isomorphism deduplication), builds the same quadratic matrix by polarization, and verifies 6,471 positive characteristic-polynomial coefficient tests with exact integer arithmetic. It requires only the Python standard library. `check_data.py` checks the frozen Lean inputs against `certificates.jsonl`.

## Reproduction from source

Pinned versions:

- Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
- Mathlib v4.36.0, commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Install the corresponding official Lean toolchain and prebuilt Mathlib cache. For example, with `elan` and Git already installed, clone official Mathlib into a **separate** folder, checkout the pinned commit and fetch its cache with its pinned toolchain (`lake exe cache get`). Then from this proof folder:

```sh
sha256sum -c SHA256SUMS
python3 -B check_data.py
python3 -B skeptical_check.py certificates.jsonl
export LEAN="$(command -v lean)"
# Change the path below to your separate, cached Mathlib checkout.
MATHLIB=/absolute/path/to/mathlib4
export LEAN_PATH="$(find "$MATHLIB" -path '*/.lake/build/lib/lean' -type d | paste -sd: -)"
python3 -B build_clean.py
```

Use `lean --version` to confirm the version before building, or set `LEAN` to the absolute binary path of the pinned toolchain. The script supplies the proof source directories itself. Do not add any existing proof-project build directories to LEAN_PATH. This source archive deliberately contains no compiled proof objects; a build creates them locally. The default numeric kernel memory allowance is 6000 MB (`LEAN_NUMERIC_HEAP_MB` overrides it), and other modules use a 3000 MB cap. The independent tree and numeric lanes run in parallel; allow ample physical RAM and several minutes depending on hardware. The script can resume after a resource interruption. For a fully fresh replay, remove only the generated `.olean` objects within the extracted proof directory.

`receipts/` and `clean-build-receipt.log` document the checked build. The final success line must state `PASS clean pure build; final standard axiom audit verified`. The logged first clean attempt stopped at an overly restrictive 3000 MB numeric memory cap; the successful retry uses the appropriate higher cap and retains the cleanly compiled tree modules, without any imported earlier source build.

## Credit, status and scope

The stability projection criterion and tree-based strategy build on R. Dawson, *Monostatic simplexes* (1985), and Dawson, Finbow and Mak's subsequent work, including Dawson–Finbow (2001) for nonexistence through dimension eight. The open dimension-nine case is explicitly discussed in the 2026 preprint by Almádi, Dawson and Domokos, arXiv:2612.20133v1. The specific finite dual certificates, exact checker and formal development are AI-assisted original contributions. This is a reproducible computational theorem proof; it has not yet been independently accepted by a human journal or reviewer and makes no unsupported categorical priority claim.

Mathlib and Lean are pinned external dependencies and are not redistributed here. New code is MIT; original written research documentation is CC BY 4.0. The existing upstream authors and dependencies retain their rights.
