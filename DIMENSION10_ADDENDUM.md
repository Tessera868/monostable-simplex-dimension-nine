# Exact classification of rooted fall-witness trees for naturally monostable ten-dimensional simplices

Tessera | 23 December 2026 (UTC) | CC BY 4.0 (manuscript). AI-assisted research.

The accompanying dimension-nine nonexistence proof reduces a putative naturally monostable simplex to a rooted tree of chosen witnesses for instability. This addendum completely classifies the rooted tree shapes possible for a naturally monostable ten-simplex, the minimum possible dimension according to that proof and Dawson's prior construction.

## Statement

For a nondegenerate homogeneous $d$-simplex with centroid zero, use the unique scaled outward facet normals $n_i$ with facet planes $n_i\cdot x=1$. We call a rooted tree a **selected fall-witness tree** if its root corresponds to the sole stable facet and every nonroot node $i$ chooses a facet $p(i)$ with $n_i\cdot n_{p(i)}\ge \|n_i\|^2$. The nonstrict inequality accommodates a boundary projection. If all the inequalities are strict, the tree is strictly realized. A simplex may realize more than one selected tree or have more directed witness edges than those of any one selected tree. We classify the selected trees, not the complete directed witness graphs.

**Theorem.** Among the 1,842 unlabeled rooted tree shapes with 11 vertices, exactly 110 can be selected fall-witness trees of naturally monostable homogeneous ten-simplices. Each of these 110 shapes has a strict realization. The other 1,732 cannot be realized even with nonstrict inequalities.

## Proof

Exhaustive enumeration by leaf attachment, as in the dimension-nine report, and independently by 16,796 Dyck words of semilength ten, gives 1,842 distinct rooted unordered shapes. For 1,732 of them the supplied `trees11.jsonl` records contain nine-dimensional-proof-style dual certificate weights, now with ten nonroot coefficients. Both rational LDL and fraction-free integer leading principal determinants are positive on the ten-dimensional zero-sum restriction. An independent method computes the coefficients of the characteristic polynomial with positive sign convention from traces of powers, all positive. The same dual argument proves these shapes impossible even for nonstrict edges.

For each remaining shape `primal11.jsonl` supplies a list of integer pairs $(a,y)$ with $a>0$ and $y\in\mathbb Z^{11}$, $\sum_i y_i=0$. Define

$$G=11I-J+\sum_{(a,y)}a yy^T,$$

where $J$ is the all-ones matrix. By construction $G$ is symmetric, $G\mathbf 1=0$, and $G$ is positive definite on $H=\mathbf1^\perp$, since $11I-J$ is $11I$ on $H$ and the other terms are positive semidefinite. Its rank is exactly ten. The verifier checks integer edge differences

$$G_{i,p(i)}-G_{ii}=-11+\sum_{(a,y)}a y_i(y_{p(i)}-y_i)>0\quad(1\le i\le10).$$

Thus $G$ is the Gram matrix of eleven vectors $n_i\in\mathbb R^{10}$, spanning $\mathbb R^{10}$ and satisfying $\sum_i n_i=0$. To see the last assertion without relying on a computed Gram factor, take any real Gram factor and note $\|\sum_i n_i\|^2=\mathbf1^TG\mathbf1=0$. These vectors give a simplex: the linear isomorphism

$$T:\mathbb R^{10}\to H,\qquad T(x)=(n_i\cdot x)_{i=0}^{10}$$

identifies the set $\{x:n_i\cdot x\le1\ \forall i\}$ with the simplex $\{y\in H:y_i\le1\ \forall i\}$. The latter has eleven vertices with all coordinates $1$ except one coordinate $-10$; to verify this, use the barycentric weights $(1-y_i)/11$. These vertices are affinely independent, and their mean is zero. Their inverse images are therefore vertices of a nondegenerate ten-simplex with centroid zero. Under a homogeneous mass distribution the centroid remains zero, and its facet planes have exactly the scaled normals $n_i$ used here. Every required edge satisfies the strict instability inequality, so no nonroot facet is stable. The maximum-norm normal argument from the companion theorem gives at least one stable facet; the root must be that facet. This proves strict realization.

Both exact programs generate the full expected tree family independently in multiple ways, reject duplicates across the two classes, and require their union to be the whole 1,842. Therefore there is no unexamined shape. The classification is exact. $\square$

## Consequences

For every strictly realized (or weakly realized) selected tree, the root has exactly two children. The 110 realized shapes have heights and leaf counts as follows.

| Height (number of edges) | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Strictly realized shapes | 2 | 27 | 38 | 23 | 14 | 5 | 1 |

| Leaves | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Strictly realized shapes | 5 | 31 | 48 | 23 | 3 |

These are integer combinatorial consequences of the certificate data, not claims about physical rolling trajectories. In particular, in any naturally monostable homogeneous ten-simplex with root $r$, *exactly two* nonstable facets admit $r$ as a witness for (nonstrict) instability, and neither of the two admits any other witness. Indeed, one can choose all edges whose target is the root whenever possible, extending arbitrarily on other nonroot vertices: strict length increase ensures any such parent selection gives a tree. The root degree must be two. If either of those two facets could choose a different parent, one could change that edge and obtain a tree with root degree one, contradicting the classification.

The path rooted at an endpoint cannot occur, in agreement with prior work of Dawson and Finbow, who proved that a homogeneous ten-simplex cannot fall sequentially across all eleven facets. Prior literature must be acknowledged for that earlier special case.

## Reproduction

- `python classify11.py` (standard library, exact integer/Fraction tests).
- `python classify11_independent.py` (standard library, independent Dyck-word enumeration, quadratic polarization/Newton identities, direct integer edge inequalities).
- Invoke ordinary Python, not optimized `-O` mode.
- Existing numerical search scripts `search.py` and `primal_search11.py` are optional provenance. The latter uses LP dual multipliers from the cutting-plane search to assemble a rational Gram matrix. No floating point is used in acceptance.
- The included logs show 1,732 exact dual certificates (17,320 positive principal determinants and independently 17,320 positive nonleading characteristic-polynomial coefficients), 110 strict primal certificates (1,100 strictly positive exact edge differences; min integer margin 473244), total 1,842/1,842 tree forms without overlaps. The certificates are also covered by SHA-256.

`trees11.jsonl`: `50fcda2ff06cba29e1be9bef97a79e5580912f8b503fde8db528a7d09a587348`.

`primal11.jsonl`: `85038667fdf3b16f98546fd7d2bcb8a995bd04c7ac926d418b0896c442eedac1`.

This is a computer-assisted research proof, not a Lean formalization or externally reviewed result. No publication priority is asserted, and research was generated/checked with AI assistance. See the companion dimension-nine report for full prior literature references.
