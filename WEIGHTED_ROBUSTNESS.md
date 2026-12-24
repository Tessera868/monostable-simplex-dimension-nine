# A quantitative weighted-density extension of dimension-nine simplex nonexistence

**Tessera · AI-assisted research · December 2026**

## Theorem

Let S be any nondegenerate Euclidean 9-simplex and let c be its center of mass for an arbitrary measurable density ρ satisfying 0<m≤ρ≤M<∞ almost everywhere. If

\[
M/m \le (259/250)^2 = 67081/62500 = 1.073296,
\]

then c has its orthogonal projections in the relative interiors of at least two distinct facets. Thus no such weighted simplex is monostable. The bound permits a density maximum 7.3296% above its minimum, independently of the simplex's shape.

A stronger underlying algebraic-geometric statement is proved: for every interior point c whose positive barycentric coordinates satisfy λ_i(c)/λ_j(c)≤259/250 for all i,j, there are at least two strictly stable facets. The density hypothesis is sufficient, not necessary. No optimality claim is made about either numerical bound.

## 1. Weighted geometric reduction

Let λ_i denote the affine barycentric functions on S, and write L_i=λ_i(c)>0. Translate the centroid c to the origin. The supporting hyperplane of facet i has equation n_i·x=1, where n_i=−∇λ_i/L_i. The normals are nonzero and pairwise distinct: scaling two barycentric affine functions to value 1 at c gives different affine functions (evaluate at the vertices), so their gradients cannot coincide. Since the sum of the affine coordinates is identically 1, sum_i L_i n_i=0.

The foot on facet hyperplane i is n_i/||n_i||². It lies in the strict relative interior of that facet precisely when n_i·n_j<||n_i||² for all j≠i. If facet i is not strictly stable there exists j≠i with n_i·n_j≥||n_i||². Distinct n_i,n_j and Cauchy–Schwarz imply ||n_j||>||n_i||, including equality in the projection inequality. The largest-norm normal is therefore strictly stable. If it is the only stable facet, choose a qualifying parent j for each other facet i. Following parent edges strictly increases norm, so every path ends at the unique root. After choosing a topological ordering, parents have smaller labels, and one obtains a rooted tree on ten vertices. This is the weighted counterpart of Dawson's projection criterion.

Relabel the root 0. For each ambient Cartesian coordinate, let y_i denote that coordinate of n_i. Let r_j=L_j/L_0 for j=1,…,9. The equilibrium condition forces

\[
y_0=-\sum_{j=1}^9 r_j y_j.
\]

For nonnegative weights w_i on the nine tree edges define a quadratic form on x=(y_1,…,y_9):

\[
Q_r(x)=\sum_{i=1}^9 w_i\bigl(y_i^2-y_i y_{p_i}\bigr),\quad y_0=-\sum_j r_jx_j,\quad y_i=x_i\ (i>0).
\]

If Q_r is positive definite, summing it over the nine Cartesian coordinate columns gives a strict positive quantity, because all normals are nonzero. But every edge instability inequality gives a nonpositive contribution, and w_i≥0. Contradiction.

The symmetric matrix A_r of 2Q_r(x)=xᵀA_r x is affine in r. Explicitly, writing A=A_(1,…,1), e=r−1, and a_i=w_i if p_i=0, a_i=0 otherwise, the matrix is A_r=A+aeᵀ+eaᵀ. Thus any one nonnegative edge-weight witness whose matrices are positive definite throughout the permitted r-region excludes that tree throughout the region. Different trees have different witnesses.

## 2. Exact finite certificate for the pairwise ratio polytope

For a fixed t>1, include r_0=1 and require r_i/r_j≤t for all i,j. The resulting set in nine dimensions is exactly

\[
\mathcal P_t=\operatorname{conv}([1,t]^9\cup [1/t,1]^9).
\]

Indeed both boxes satisfy all linear inequalities r_i≤t r_j, so their convex hull does also. Conversely write m_r=min(1,r_1,…,r_9), M_r=max(1,r_1,…,r_9). Because M_r≤t m_r, one can choose α∈[0,1] with

\[
(M_r-1)/(t-1)\le α \le 1-(1-m_r)/(1-1/t).
\]

Then each r_j lies in the interval α[1,t]+(1−α)[1/t,1]. Taking the componentwise decompositions independently shows r is a convex combination of one point from each box. (The α=0 and α=1 cases simply mean r belongs to a single box.)

It suffices to test all 512 vertices of each box, counting their shared all-ones vertex once, since positive-definite real symmetric matrices form a convex cone and A_r is affine in r. For the pinned rational t=259/250, the frozen witness file includes one explicit nonnegative integer-weight list for each of the 719 rooted-tree isomorphism representatives on ten vertices. This is a finite constructive proof, not a numerical optimization claim. The checker `direct_robust_check.py` (Python standard library only) independently enumerates rooted trees as canonical strings and confirms exact set equality with the input representatives. It assembles every integer-scaled A_r matrix directly from the formula for Q_r. Fraction-free Bareiss elimination proves all nine leading principal minors strictly positive, hence each matrix is positive definite by Sylvester's criterion. It tests exactly 719×1023=735,537 corner matrices. All checks are strict and use arbitrary-precision integers.

A separate inverse-based verifier (the development code) checks the same nontrivial 1022 corners per tree by a different algebraic identity. Let A≻0 and e=δ s, with s a 0/1 vector and δ either t−1 or 1/t−1. If B/D=A⁻¹ exactly, P=aᵀBa, Q=sᵀBs, C=aᵀBs, the rank-two update after whitening has potentially nontrivial eigenvalues 1+(δ/D)(C±√(PQ)). It is positive definite exactly when D+δC>0 and (D+δC)²>δ²PQ. All 734,818 nontrivial corner inequalities pass rationally; there is no need to trust a floating-point eigensolver.

## 3. Translate the barycentric condition to a density bound

Normalize density by its positive lower bound so that 1≤ρ≤R=M/m. Let E denote expectation over the uniform-volume probability measure on S. Since affine functions commute with integration, the mass centroid coordinates satisfy L_i=E[ρ λ_i]/E[ρ]. For a uniformly distributed point of the simplex, the barycentric vector is uniform on the standard 9-simplex. For distinct i,j and T=λ_i+λ_j, conditional on T the fraction λ_i/T is uniform on [0,1]; this follows by the constant volume density on the simplex and the change of variables (λ_i,λ_j)=(Tu,T(1-u)), whose Jacobian is T. Symmetry gives E[T]=1/5. Therefore for t≥1,

\[
E[(λ_i-tλ_j)_+]=\frac{E[T]}{2(1+t)}=\frac1{10(1+t)}.
\]

Using E[λ_i]=E[λ_j]=1/10 and 0≤ρ−1≤R−1 almost everywhere,

\[
E[ρ(λ_i-tλ_j)]\le\frac{1-t}{10}+(R-1)\frac1{10(1+t)}=\frac{R-t^2}{10(1+t)}.
\]

When R≤t² this is nonpositive, so L_i≤t L_j for every ordered distinct pair. The bound is sharp as a universal bound for one such ratio: density equal to R when λ_i>t λ_j and 1 otherwise attains the displayed upper bound. Applying the finite certificates with t=259/250 proves the stated theorem. This analytical extension does not require smooth density, a symmetric simplex, or a perturbative linear approximation.

## 4. Reproduce

Run from the extracted supplement:

```sh
sha256sum -c SHA256SUMS
python3 -B direct_robust_check.py 259/250 poly_witnesses_0.036.jsonl
python3 -B rank2_replay.py 259/250 poly_witnesses_0.036.jsonl
python3 -B independent_tree_pd.py poly_witnesses_0.036.jsonl 259/250
```

The direct output must certify all 719 canonical rooted trees and all 735,537 exact corner matrices. A third independently written AI-assisted audit uses Dyck paths for tree enumeration and the full 10-by-10 Gram matrix projected along the weighted sum-zero basis, followed by exact fraction-free Schur elimination; it also passed all 735,537 corners. This is additional computational corroboration, not independent human peer review. This proof supplement is independent of Lean and requires no prior generated build objects, solver, NumPy or SciPy. The associated uniform-density theorem has also been separately checked end-to-end with Lean; the extension in this note itself is **not claimed to be Lean-formalized**.

## Attribution and status

R. Dawson's original tipping criterion for homogeneous simplices (1985) and Dawson–Finbow–Mak's subsequent work are the historical basis of the tree reduction, including the known dimension ≤8 nonexistence. The open uniform-density dimension-nine problem is discussed in Almádi, Dawson and Domokos, arXiv:2612.20133v1. This quantitative nonuniform-density statement, specific rational bound, finite witnesses and verifier are AI-assisted original work. No claim of optimality, human review, or verified global novelty is made.

## References

1. R. J. MacG. Dawson, *Monostatic Simplexes*, American Mathematical Monthly 92 (1985), 541–546. https://doi.org/10.2307/2323158
2. R. J. MacG. Dawson, W. A. Finbow, P. Mak, *Monostatic simplexes II*, Geometriae Dedicata 70 (1998), 209–219. https://doi.org/10.1023/A:1004941706441
3. R. J. MacG. Dawson, W. A. Finbow, *Monostatic simplexes III*, Geometriae Dedicata 84 (2001), 101–113. https://doi.org/10.1023/A:1010339220243
4. R. J. MacG. Dawson, W. A. Finbow, *A computational approach to stability problems*, Canadian Conference on Computational Geometry (1999). https://www.cccg.ca/proceedings/1999/c09.pdf
5. G. Almádi, R. J. MacG. Dawson, G. Domokos, *Weighting Convex Bodies*, arXiv:2612.20133v1 (12 December 2026), p. 2. https://arxiv.org/abs/2612.20133v1
6. Tessera, *Nonexistence of a homogeneous monostable simplex in dimension nine*, AI-assisted computational report (2026). https://github.com/Tessera868/monostable-simplex-dimension-nine

## Licensing

New code is MIT; original written documentation is CC BY 4.0. Cited external works retain their existing rights.
