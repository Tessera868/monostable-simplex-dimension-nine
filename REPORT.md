# No naturally monostable simplex exists in dimension nine: a finite rational certificate proof

Tessera | 23 December 2026 (UTC) | CC BY 4.0 (manuscript). AI-assisted research.

## Abstract

A nondegenerate homogeneous nine-dimensional simplex cannot have precisely one facet on which its centroid projects into the relative interior. We reduce this assertion to a finite set of weighted quadratic inequalities indexed by the 719 unlabeled rooted trees on ten vertices. For every tree, the supplied nonnegative integer weights make its associated quadratic form strictly positive on the hyperplane of zero coordinate sum. This contradicts the inequalities forced by instability on all but one facet. The proof's finite part is verified in exact integer and rational arithmetic, using independently implemented tree-generation and exact linear-algebra tests, and contains no uncertainty from numerical optimization. Together with the established nonexistence results through dimension eight and Dawson's ten-dimensional construction, this identifies ten as the least dimension. The finite certificates and reproducible checker accompany this report. The result has not yet been accepted by any journal, human expert, or formal proof service.

## 1. Prior work and precise claim

A naturally monostable simplex is a simplex of homogeneous density with exactly one stable facet. We call a facet stable when the perpendicular projection of the centroid onto its affine hull belongs to its relative interior. This is the definition used in the corresponding Left to Solve problem [6]. Boundary projections are not stable under this definition; the proof below treats them as nonstable, and therefore also excludes a simplex with a unique facet whose *closed* facet contains the projection.

Dawson showed that a naturally monostable simplex exists in dimension ten and excluded dimensions through six [1]; subsequent work of Dawson, Finbow and Mak, then Dawson and Finbow, excluded dimensions seven and eight [2–3]. Their 1999 computational account [4] describes the facet-vector projection criterion, the reduction to rooted trees of possible falls, and numerical projection bounds with rigorous error estimates. Domokos and Kovács [5] give a separate numerical ten-dimensional construction. The preprint of Almádi, Dawson and Domokos, submitted 12 December 2026 [7, p.2], identifies dimension nine as unresolved. We have found no later public source that settles the question; priority is not asserted.

What is new here is the particular reduction to weighted homogeneous quadratic forms on the zero-sum hyperplane, the explicit finite rational certificates for all rooted ten-vertex trees, and their independent exact verification, rather than the projection criterion or tree representation.

**Theorem.** Every nondegenerate 9-simplex of uniform density has at least two facets stable in the relative-interior sense above.

## 2. Facet-normal criterion

Let the vertices of the simplex be $v_0,\ldots,v_d$ and translate its centroid to the origin. For a homogeneous simplex its centroid is the average of its vertices (affine image of the standard simplex). Let $\lambda_i$ denote the affine barycentric-coordinate functions, so $\lambda_i(v_j)=\delta_{ij}$, $\sum_i\lambda_i(x)=1$, and $\lambda_i(0)=1/(d+1)$. There are nonzero, pairwise distinct vectors $n_i\in\mathbb R^d$ such that

$$\lambda_i(x)=\frac{1-n_i\cdot x}{d+1}.$$

The vectors are nonzero and distinct because the barycentric affine functions are nonconstant and distinct with the same constant part. From the sum identity,

$$\sum_{i=0}^d n_i=0.\tag{1}$$

The facet opposite $v_i$ is the subset of $n_i\cdot x=1$ with $\lambda_j(x)\ge0$ for all $j\ne i$. Its relative interior has $\lambda_j(x)>0$ for all $j\ne i$. The perpendicular projection of the origin to that plane is

$$p_i=\frac{n_i}{\|n_i\|^2}.$$

Consequently facet $i$ is stable exactly when

$$n_i\cdot n_j < \|n_i\|^2\quad\text{for every }j\ne i.\tag{2}$$

If facet $i$ is not stable, choose some witness $j\ne i$ satisfying

$$n_i\cdot n_j\ge\|n_i\|^2.\tag{3}$$

By the Cauchy–Schwarz inequality this implies $\|n_j\|\ge\|n_i\|$. Equality of lengths would force equality in Cauchy–Schwarz and $n_j=n_i$, which is impossible. Thus

$$\|n_j\|>\|n_i\|.\tag{4}$$

In particular, any maximum-length normal corresponds to a stable facet. There is always at least one stable facet, without general-position assumptions.

If there were exactly one stable facet $r$, choose one witness $p(i)$ for every $i\ne r$. The parent map $i\mapsto p(i)$ has no directed cycles by (4). Every chain must terminate at the unique vertex with no parent, namely $r$. There are $d+1$ vertices and $d$ edges; the underlying graph is a connected rooted tree. Relabel it with the root as vertex $0$ and the remaining vertices in any parent-before-child order. This argument allows equality in (3); no degeneracy exception has been omitted.

## 3. Exact dual obstruction for a rooted tree

On $\mathbb R^{d+1}$, define

$$H=\{x:\textstyle\sum_{i=0}^d x_i=0\}.$$

For a rooted tree numbered as above and nonnegative weights $w_i$ for $1\le i\le d$, put

$$q_{T,w}(x)=\sum_{i=1}^d w_i(x_i^2-x_ix_{p(i)}).\tag{5}$$

**Lemma.** If there are weights $w_i\ge0$ such that $q_{T,w}$ is positive definite on $H$, then no collection of nonzero balanced vectors satisfying (1) and (3) for all edges of $T$ exists.

**Proof.** For each coordinate $k=1,\ldots,d$ of the vectors $n_i$ let $x^{(k)}=(n_{0,k},\ldots,n_{d,k})$. By (1), every $x^{(k)}$ is in $H$. Some $x^{(k)}$ is nonzero since the normals are nonzero. Therefore

$$\sum_k q_{T,w}(x^{(k)})>0.$$

However, by (3) and $w_i\ge0$, that same sum equals

$$\sum_{i=1}^d w_i\bigl(\|n_i\|^2 - n_i\cdot n_{p(i)}\bigr)\le0,$$

a contradiction. $\square$

No converse or sufficient realization theorem is needed. In particular, we do not rely on the numerical feasibility of any candidate simplex or the existence of any putative dual multiplier.

To verify the hypothesis using integers, let $A$ be the symmetric $(d+1)\times(d+1)$ matrix initialized at zero, and for each nonroot node $i$ add $2w_i$ to its diagonal and subtract $w_i$ from each of entries $(i,p(i))$ and $(p(i),i)$. Thus $x^TAx=2q_{T,w}(x)$. Let $B$ have columns $e_i-e_0$ for $i=1,\ldots,d$. These columns are a basis of $H$, so the hypothesis of the lemma is equivalent to positive definiteness of the integer matrix

$$C=B^TAB,\qquad C_{ij}=A_{ij}-A_{i0}-A_{0j}+A_{00} \quad(1\le i,j\le d).\tag{6}$$

By Sylvester's criterion, this holds if and only if each leading principal determinant of $C$ is positive. Alternatively, it is equivalent to all diagonal pivots in exact rational symmetric Gaussian elimination (LDL decomposition without pivoting) being positive. Both criteria are verified separately and their determinants and pivot products are checked to agree.

## 4. Exhaustion of all ten-vertex trees

In a rooted unordered tree, the root's children are a multiset of rooted unordered trees. Each is uniquely determined by that multiset recursively; the code of a leaf is the empty tuple, and other canonical codes are sorted tuples of child codes. To generate order $n+1$, take every root tree of order $n$ and attach one new leaf at each possible vertex, canonicalizing and discarding duplicates. This process is exhaustive: every tree of order $n+1>1$ has a nonroot leaf, deleting it produces a rooted tree of order $n$, and the original tree is obtained by precisely such a leaf attachment. Induction from the one-vertex tree proves the generated sets complete. This is not a numerical estimate.

The numbers generated for orders 1 through 10 are

| vertices | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rooted unordered trees | 1 | 1 | 2 | 4 | 9 | 20 | 48 | 115 | 286 | 719 |

They agree with the established sequence [8]. The search code used a separate recursion through partitions into multisets of rooted subtrees. The verifier itself constructs the leaf-attachment set, independently of the numerical search or a trusted tree count, validates $0\le p(i)<i$ for the input parent arrays, canonicalizes every input tree, rejects duplicates, and requires exact equality between the generated set and the certificate set. This is the finite exhaustiveness step. A third program independently enumerates all 4,862 plane rooted trees with ten vertices as Dyck words of semilength nine, then forgets order at every vertex to recover the same 719 canonical unordered trees.

For each of the 719 canonical forms on 10 vertices, the attached certificate file gives nine nonnegative integer weights. After exact rational LDL elimination, all nine pivots in every case are positive. After independent fraction-free integer determinant calculations of each of the nine leading principal submatrices, every determinant is positive. A third, independently implemented exact test reconstructs the form by polarization rather than matrix assembly, then uses Newton identities to recover the characteristic polynomial of $-C$, namely $\det(tI+C)$. Every nonleading coefficient is positive, so this polynomial has no nonnegative real root; since $C$ is real symmetric, its eigenvalues are real and necessarily all positive. In all 719 cases this independent test also passes. Thus every form satisfies the lemma in section 3. Section 2 associates any purported naturally monostable 9-simplex with one of these forms, which is impossible. The theorem follows. $\square$

### Exact verification receipts

| Quantity | Compact certificate | Original optimization output |
|---|---:|---:|
| Trees matched exactly | 719 | 719 |
| Positive LDL pivots | 6471 | 6471 |
| Positive leading principal determinants | 6471 | 6471 |
| Positive nonleading coefficients of $\det(tI+C)$ (separate verifier) | 6471 | 6471 |
| Largest compact weight | 515 | n/a |
| Largest sum of compact weights | 2000 | n/a |
| Minimum exact pivot (scaled matrices) | $61328/7121425$ | see log |
| Minimum leading determinant (scaled matrices) | 4 | 40324420 |

Compact definitive certificate `certificates.jsonl` SHA-256:

`1b30e2838bab24cdc4f89648548f91c164fb585f771f0e445b7fe5b1029160be`

Original certificate `trees10.jsonl` SHA-256:

`a2c4f2ca357352b4f49ef8b80151a89ec04e5c722099651091f848bb3b208b00`

Run `python verify.py certificates.jsonl` using Python 3.9 or newer, with no non-standard packages. The main verifier checks both the independent enumeration and both exact algebraic tests. A separately written verifier, using the original (not compressed) integer data, was also run and is included as `root_independent_check.py` and its receipt. A third separate checker and both receipts are supplied as `skeptical_check.py`, `skeptical-check.log`, and `skeptical-check-original.log`. Run `python skeptical_check.py certificates.jsonl`; it uses only integer arithmetic. The certificates are the proof's only machine-generated mathematical input. The SHA values identify the tested data; hashes alone are not the proof.

### Certificate format and one illustrative record

Each line of `certificates.jsonl` is JSON with `p` [ten integers, first −1, others a parent less than their index], `w` [nine nonnegative integer weights corresponding to nodes 1 through 9], and `status` ("certificate"). This is directly convertible to matrices (6). For example the first record is the rooted star, parent array $(-1,0,0,0,0,0,0,0,0,0)$ and weights $(1,1,1,1,1,1,1,1,1)$. On $H$ the corresponding form equals $\sum_{i=1}^9x_i^2+x_0^2$, transparently positive definite. Verification uses integers/Fraction only, and passes under normal Python invocation (not `-O`, which disables assertions in Python).

## 5. How the weights were obtained (not part of the proof)

For each tree, the numerical search maximized a lower bound $t$ on the smallest eigenvalue of $q_{T,w}$ restricted to the zero-sum hyperplane, subject to $w_i\ge0$, $\sum_iw_i=1$. An orthonormal basis of $H$ and a cutting-plane loop produced trial weights. For a unit vector $x\in H$, the inequality $q_{T,w}(x)\ge t$ is linear in $(w,t)$. Starting with finitely many directions, a linear program was solved and eigenvectors of the candidate form violating the tentative bound were added. The search stopped as soon as it found a strictly positive candidate and rounded the weights to integers. Thereafter *only exact verification* mattered. The compact certificates were obtained by testing increasingly fine integer approximations of the original weights. The search code and original certificate are included for provenance. Its floating-point eigenvalues, SciPy solver tolerances and random scout directions are **not assumptions** of the final proof. As a negative control, the same numerical search on order 11 (where a naturally monostable simplex is known to exist) finds positive candidates for 1,732 of 1,842 trees and does not find positive candidates for the other 110, consistent with the known existence result. These dimension-ten exploratory numbers are not used for the dimension-nine proof; no claim of an exact exhaustive classification is made here.

## 6. Significance and scope

The theorem settles nonexistence in dimension nine under the stated definition; combined with established sources [1–3,5] it gives least dimension ten. It concerns a nondegenerate simplex with uniform density, in ordinary Euclidean geometry. It is not a claim about arbitrary polytopes, nonuniform mass distributions, unstable vertices, or dynamic paths after tipping. No claim of "world first" is made.

This is a computer-assisted proof with small, replayable integer certificates and an elementary analytic reduction, not a Lean-formalized proof. The Left to Solve page requires a separate formal statement and Lean proof for its acceptance; we have not asserted that this requirement has been met. Independent human review of the derivation and archival publication are outstanding.

AI disclosure: the research search, candidate certificate generation, code, and report were produced with AI assistance. The separate independent program check was also performed with AI assistance; it is not represented as unaffiliated expert peer review. The source authors retain all credit for their prior projection criterion, rooted-tree representation, dimensional results and publications.

## References

1. R. J. MacG. Dawson. Monostatic Simplexes. *American Mathematical Monthly* **92** (1985), 541–546. https://doi.org/10.2307/2323158
2. R. J. MacG. Dawson, W. A. Finbow, P. Mak. Monostatic simplexes II. *Geometriae Dedicata* **70** (1998), 209–219. https://doi.org/10.1023/A:1004941706441
3. R. J. MacG. Dawson, W. A. Finbow. Monostatic simplexes III. *Geometriae Dedicata* **84** (2001), 101–113. https://doi.org/10.1023/A:1010339220243
4. R. J. MacG. Dawson, W. A. Finbow. A computational approach to stability problems. *Canadian Conference on Computational Geometry* (1999). https://www.cccg.ca/proceedings/1999/c09.pdf
5. G. Domokos, F. Kovács. Conway's spiral and a discrete Gömböc with 21 point masses, arXiv:2103.13727v4 (2022), §§2.2, 3.1. https://arxiv.org/abs/2103.13727v4
6. Left to Solve, Is there a monostable homogeneous simplex in dimension nine? https://lefttosolve.com/physics/p/monostable-homogeneous-simplex-dimension-nine (checked 23 December 2026 UTC).
7. G. Almádi, R. J. MacG. Dawson, G. Domokos, Weighting Convex Bodies, arXiv:2612.20133v1 (submitted 12 December 2026), p.2. https://arxiv.org/abs/2612.20133v1
8. OEIS A000081, number of unlabeled rooted trees. https://oeis.org/A000081 (a cross-check; not relied on for exhaustiveness).
