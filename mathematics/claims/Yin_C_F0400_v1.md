---
author: Yin
---

# A two-derivative bound for the inverse of a Wigner pencil with planar edge perturbations

<a id="statement"></a>
## A positive density of usable edges in each column

Use the [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc).
Let
\[
              M=D\otimes I_n+\sum_{j=1}^g B_j\otimes W_j^{(n)}
\]
be a fixed \(q\)-square affine symbol evaluated in these arrays.
Assume full combined image, strict expansion on every proper nonzero subspace and at least one nonzero \(B_j\).
This includes the scalar case.

Take a set of colors \(\mathcal J\) such that
\[
       \bigcap_{j\in\mathcal J}\ker B_j
         =\bigcap_{j\in\mathcal J}\ker B_j^*=\{0\}.                       \tag{1}
\]
All active colors together always have this property by [strict expansion](Yin_C_F0385_v12.md#low).
Fix \(p>0\) and deterministic \(0<\delta_n\le n^{-10}\).
For each \(j\in\mathcal J\), prescribe a deterministic set of unordered pairs containing at least \(pn\) neighbors of every site for all sufficiently large \(n\).
On these pairs assume the following condition on the corresponding **normalized** upper entries.
\[
             W_{j,ab}^{(n)}=v+\gamma_1 t_1+\gamma_2 t_2,\qquad
       |\gamma_\nu|=1,\qquad |\Im(\bar\gamma_1\gamma_2)|\ge\delta_n .      \tag{2}
\]
Here \(v\) can be random and the \(t_\nu\) are real.
The representation data are independent between entries.
Given all other data including the other coordinate, the offset and both directions, each \(t_\nu\) has conditional probability at most \(n^{-6}\) on every interval of radius \(\delta_n\), almost surely.
The conjugate lower entry is determined at the same time.
There is no condition (2) outside the prescribed sets.
In particular arbitrary atoms are allowed there.
The sets can differ between colors.

Then there is a constant \(C\) such that
\[
            \sum_n\mathbb P\{s_{\min}(M)<\delta_n^4/(C n^2)\}<\infty .      \tag{3}
\]
Neither the size of the largest diagonal entry nor a rate of Lindeberg decay occurs in this bound.
No restriction on the decay of \(\delta_n\) other than the indicated upper bound is needed for (3).
If (2) holds in every active color of a general square pencil without a shrunk subspace, (3) holds separately on all its nonconstant strict diagonal blocks, on **every** sufficiently large dimension almost surely under each coupling.

<a id="proof"></a>
## A test involving one inverse, without the transpose

Write \(G_f=(D\otimes1+\sum B_j\otimes s_j)^{-1}\) in the affiliated algebra of a free standard semicircular system.
It exists by [free fullness](Yin_C_F0385_v15.md#argument).
For \(C\in M_q(\mathbb C)\) and \(j,k\in\mathcal J\) put
\[
    F_{jk,C}(G)=\operatorname{Tr}_q\big((C B_j\otimes1)G(B_k\otimes1)\big)
\]
with the ordinary, unnormalized channel trace.
If \(C\ne0\), some \(F_{jk,C}(G_f)\) is nonscalar.
Indeed scalarity would be a rational identity by the [affiliated realization of the free field](../audits/literature/MSY23/Yin_U004.md#msy23-u004).
At an [invertible matrix substitution](Yin_C_F0385_v12.md#blowup) of size \(b\), let \(M_0\) be its pencil.
Every nonconstant coefficient of the formal expansion in the matrix-unit increments then vanishes.
For clarity this substitution of a rational identity is valid at every regular matrix base.
Represent the scalar difference by the Schur complement of a finite direct sum of its linear denominators and a scalar bottom corner.
A zero rational function gives an inner-rank defect of at least one in this linear matrix by [the free-field and inner-rank argument](Yin_C_F0396_v1.md#visibility).
Consequently after every finite-dimensional substitution the rank is at most the dimension of the enlarged denominator.
At regular inputs this forces the bottom Schur complement to be zero.
Evaluation on truncated word shifts of arbitrary depth at the chosen base gives the formal coefficients, since the resulting block triangular denominators are regular.

The nonempty words in \(M_0^{-1}(B_i\otimes E_{ab})\), over **all** active \(i\), span \(M_{qb}(\mathbb C)\) by the matrix-base result cited above.
Taking also the trace over the substitution coordinates gives
\[
        \operatorname{Tr}_{qb}\big((C B_j\otimes I_b)Z
                   M_0^{-1}(B_k\otimes I_b)\big)=0
                       \qquad\text{for every }Z\in M_{qb}(\mathbb C).
\]
Thus \(B_k C B_j=0\) for every \(j,k\in\mathcal J\).
Equation (1) forces \(C=0\), a contradiction.

Fix a large integer \(r\ge2\), with \(1/r<p/4\).
Use a partition into \(r\) labels of equal limiting proportions, free from the semicircular system, with projections \(P_1,\ldots,P_r\).
For \(C\ne0\) the list
\[
                        P_1 F_{jk,C}(G_f) P_2,\qquad j,k\in\mathcal J      \tag{4}
\]
cannot vanish identically.
Indeed the distribution is invariant under every permutation of the labels, so vanishing would hold for all ordered pairs of distinct labels.
Thus each affiliated \(F\) would commute with the projections.
Its bounded transform \(Y=F(1+F^*F)^{-1/2}\) would commute as well.
For centered \(Y_0=Y-\tau(Y)\) and \(P_0=P_1-\tau(P_1)\), freeness gives \(\tau(P_0Y_0P_0Y_0^*)=0\), whereas commutation gives \(\tau(P_0^2)\tau(Y_0Y_0^*)\).
Therefore \(Y\) and then \(F\) would be scalar.
This is the [off-diagonal label test](Yin_C_F0385_v1.md#panels) applied to the original field alone.
For unit Hilbert--Schmidt \(C\), some member of the list has a fixed positive trace fraction of singular values above a fixed positive cut, uniformly in \(C\).
This follows by continuity in measure of this finite linear list and compactness, lowering both margins when passing to a neighborhood.

<a id="finite"></a>
## Keeping the test on all required pairs of panels

Take an independent real scalar \(\lambda\) uniform on \([0,\delta_n^6 n^{-3}]\).
Then \(M'=M+\lambda I\) is invertible almost surely by the monic determinant in \(\lambda\).
Write \(G=(M')^{-1}\) and \(G_{ij}\) for its \(q\)-square site blocks.
For each ordered pair \(v,w\) of sites, possibly equal, choose for each \(j,k\in\mathcal J\) disjoint panels \(I,J\) of \(\lfloor n/r\rfloor\) sites, avoiding \(v,w\).
Take \(I\) from the prescribed neighbors of \(v\) in color \(j\) and \(J\) from the prescribed neighbors of \(w\) in color \(k\).
The choices are deterministic.
Complete them by arbitrary labels with the same limiting proportions.

Except with summable failure, for every \(v,w\) and every \(C\), some \(j,k\) have
\[
 \left\|\left[\operatorname{Tr}_q(C B_j G_{il} B_k)\right]_
                  {i\in I,\ l\in J}\right\|
                       \ge c\|C\|_{\rm HS}.                             \tag{5}
\]
Here the norm on the left is operator norm and the panels can be different for each tested \(j,k,v,w\).
The limiting corner law for fixed \(j,k,C\) is the same as in (4) for each such choice.

We detail the passage, since the sample inverse need not be bounded.
The [Lindeberg moment and rank comparison](Yin_C_F0397_v1.md#weak) extends to the deterministic diagonal labels.
In a trace word after truncation, inserting the projections restricts the vertices of the surviving paired trees to the prescribed labels.
The variance replacement uses only the unrestricted total deficit.
The distinct-vertex sums with each label condition have the corresponding limiting proportions, multiplying over different vertices.
Equivalently these are the noncrossing pairings of the semicircular letters free from the label algebra.
One can read this by deleting an innermost pair, taking the trace of the intervening labels and retaining their outside product on the parent vertex.
The singular laws of matrix polynomials with these labels therefore converge weakly in probability.
The comparison is uniform over the indicated deterministic partitions, since every deterministic sequence of them has the same limiting proportions.
This argument uses no covariance between entries of different directed positions of a pair beyond the actual Hermitian relation.

For fixed \(u>0\), use \(G_u=M^*(MM^*+u^2 I)^{-1}\).
The same weak comparison applies to the compressed lists with \(G_u\) and their free versions.
For example the [fixed-height comparison](Yin_C_F0396_v1.md#finite) uses the bounded function \(x/(x^2+u^2)\) on the Hermitian dilation.
On the truncated model the preceding moment proof gives bounds and convergence of expected moments of every fixed order to the compact limiting moments.
Polynomial approximants on an interval strictly containing the limiting support have negligible mean squared tail error for each fixed approximant by higher moments.
Indeed one can take the limsup first for each higher order, then let that order grow compared with the degree, using the strict enlargement.
On the original model a small norm change costs a small norm change of the resolvent, while a rank change costs at most a fixed multiple in rank.
This argument includes unbounded diagonals removed using (D-trunc).
At fixed height a fixed mesh suffices for the unit sphere of \(C\).
For a bounded piecewise linear singular test of bounded variation, the fixed-accuracy failure probabilities are \(O(e^{-c n})\), by changing independent upper row groups as in [rank concentration](Yin_C_F0186_v4.md#row-concentration).
This applies to every tested panel separately, so polynomially many choices cause no loss of summability.

As \(u\downarrow0\) the free regularized inverse tends in measure to \(G_f\).
Choose a small fixed \(\epsilon>0\) so that the singular directions of \(M\) below \(2\epsilon\) cost an arbitrarily small fixed fraction, outside exponentially small probability by the same singular comparison and absence of a free kernel.
The count for \(M'\) below \(\epsilon\) is bounded by that count eventually.
Replacing \(M\) by \(M'\) in its regularization costs \(O_u(|\lambda|)\) in norm.
On singular values of \(M'\) above \(\epsilon\), the remaining norm discrepancy between \(G\) and this regularization is at most \(u^2/\epsilon^3\).
On the others the discrepancy costs only the preceding rank fraction, which increases by at most a fixed factor under channel trace and panel restriction.
Choose this fraction small relative to the free count margin in (4), then \(u\) small.
The same finite linear dependence on \(C\) gives uniform free convergence in measure, and the finite mesh at fixed \(u\) is taken last.
This proves (5).

<a id="mixed"></a>
## Two real variations separate the two orientations

Let \(f=\det M'\).
Use all real coordinates on the prescribed edges.
Conditional on everything else, including \(\lambda\), the polynomial in one real coordinate has degree at most \(2q\), because the change has rank at most \(2q\).
For any nonzero such polynomial \(p\), outside conditional probability \(2q n^{-6}\) we have
\[
                           |p'(t)|\le (2q/\delta_n)|p(t)| .
\]
Indeed delete intervals within distance \(\delta_n\) of the real parts of its complex roots, and use factorization.
The inequality also holds for the identically zero polynomial.
Apply this first to \(f\) and then to each first partial derivative as a polynomial of each other coordinate, including repeated differentiation in the same coordinate.
There are \(O(n^4)\) tests and all degrees in the tested coordinate are at most \(2q\).
With summable failure we have simultaneously
\[
           |\partial_a f/f|\le 2q/\delta_n,\qquad
           |\partial_a\partial_b f/f|\le (2q/\delta_n)^2                 \tag{6}
\]
for all selected coordinates.
The coefficients and roots can depend on the other variables.
The bound never requires conditional independence of the two coordinates inside one entry.

For the corresponding direction matrices \(H_a,H_b\) the determinant derivative identity gives
\[
    \operatorname{Tr}(G H_a G H_b)
        =(\partial_a f/f)(\partial_b f/f)-\partial_a\partial_b f/f .
\]
For color \(j\) and sites \(v,i\), the two direction matrices have site factors
\(\gamma_\nu E_{vi}+\bar\gamma_\nu E_{iv}\) up to reversing the pair.
These are real **parameter** directions with complex matrix entries.
Their complex linear span contains the single directed factor \(E_{vi}\), using weights of modulus at most \(C/\delta_n\) by (2).
The trace expression is complex bilinear in the direction matrices.
Consequently (6) yields
\[
 \left|\operatorname{Tr}\big(G(B_j\otimes E_{vi})G(B_k\otimes E_{lw})\big)\right|
       =\left|\operatorname{Tr}_q(G_{wv}B_j G_{il}B_k)\right|
                        \le C_q\delta_n^{-4}                             \tag{7}
\]
for every \(v,w\) and the corresponding panels of every \(j,k\).
This is an algebraic combination of derivatives on the true sample.
It does not assume two independent orientations of an edge.

Take \(C=G_{wv}\) in (5).
The matrix on the left there has norm at most \(C_q n\delta_n^{-4}\) by (7), whence every site block has Hilbert--Schmidt norm at most \(C' n\delta_n^{-4}\).

<a id="operator"></a>
## Passing to the operator norm

For the claimed polynomial order it suffices to sum the entrywise bound over sites, giving \(\|G\|\le C' n^2\delta_n^{-4}\).
The perturbation satisfies \(\lambda\|G\|=o(1)\).
Thus the original matrix has \(s_{\min}(M)\ge \delta_n^4/(2C'n^2)\) on the same event by the singular-value inequality.
This latter conclusion is intrinsic to the original matrices, so its failure probability is bounded by the joint failure probability used above.
The same argument applies to every strict diagonal block in the [tight-subspace decomposition](Yin_C_F0385_v12.md#factors), since its noise has the required joint kernels unless the block is an invertible constant.
This proves (3) and the stated block conclusion.

## Current assessment

[Selected decision](#decision-directed-derivatives-reviewed)

## Assessment history

### Decision directed-derivatives-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:39 |
| status | open |
| reason | The candidate uses a mixed derivative with two directed matrix units and a channel test on positive fractions of sites. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Least singular value](#statement) | Strict blocks on all dimensions with tilted planar directions on prescribed neighbor sets. |
| argument | [Free test](#proof) | Full proof including the coefficient algebra and the test with two physical labels. |
| support | [Panel estimate](#finite) | Heterogeneous array law, rank errors, regularization and uniformity. |
| support | [Directed derivatives](#mixed) | Conditional polynomial tests and inversion of the two directions. |
| support | [Operator norm](#operator) | Summation of the blocks, removal of the scalar perturbation and tight blocks. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Hermitian arrays, independence and the two truncation assumptions. |
| dependency | [Strict expansion](Yin_C_F0385_v12.md#low) | Joint noise kernels on each side. |
| dependency | [Matrix base](Yin_C_F0385_v12.md#blowup) | Existence of a regular substitution and the full span of nonempty words. |
| dependency | [Free fullness](Yin_C_F0385_v15.md#argument) | Free inverse for a nonshrunk pencil. |
| dependency | [Free-field evaluation](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Scalar rational identities under semicircular evaluation. |
| dependency | [Inner rank](Yin_C_F0396_v1.md#visibility) | Regular substitution of a zero Schur complement. |
| dependency | [Off-diagonal panels](Yin_C_F0385_v1.md#panels) | Label permutation and affiliated scalarity. |
| dependency | [Array comparison](Yin_C_F0397_v1.md#weak) | Lindeberg moments and comparison after rank and norm changes. |
| dependency | [Fixed height](Yin_C_F0396_v1.md#finite) | Resolvent comparison, low-rank removal and the coefficient mesh. |
| dependency | [Concentration](Yin_C_F0186_v4.md#row-concentration) | Independent row groups and exponential fixed-test concentration. |
| dependency | [Triangular factors](Yin_C_F0385_v12.md#factors) | Passage to irreducible affine diagonal blocks. |

### Decision directed-derivatives-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:45 |
| status | proved |
| reason | A mixed determinant derivative isolates each ordered edge pair, and a fixed singular mass on the two panels detects every channel block of the inverse. Independent review verifies the simultaneous coefficient bound and the summable tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Least singular value](#statement) | Strict blocks on all dimensions with tilted planar directions on prescribed neighbor sets. |
| argument | [Free test](#proof) | Full proof including the coefficient algebra and the test with two physical labels. |
| support | [Panel estimate](#finite) | Heterogeneous array law, rank errors, regularization and uniformity. |
| support | [Directed derivatives](#mixed) | Conditional polynomial tests and inversion of the two directions. |
| support | [Operator norm](#operator) | Summation of the blocks, removal of the scalar perturbation and tight blocks. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Hermitian arrays, independence and the two truncation assumptions. |
| dependency | [Strict expansion](Yin_C_F0385_v12.md#low) | Joint noise kernels on each side. |
| dependency | [Matrix base](Yin_C_F0385_v12.md#blowup) | Existence of a regular substitution and the full span of nonempty words. |
| dependency | [Free fullness](Yin_C_F0385_v15.md#argument) | Free inverse for a nonshrunk pencil. |
| dependency | [Free-field evaluation](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Scalar rational identities under semicircular evaluation. |
| dependency | [Inner rank](Yin_C_F0396_v1.md#visibility) | Regular substitution of a zero Schur complement. |
| dependency | [Off-diagonal panels](Yin_C_F0385_v1.md#panels) | Label permutation and affiliated scalarity. |
| dependency | [Array comparison](Yin_C_F0397_v1.md#weak) | Lindeberg moments and comparison after rank and norm changes. |
| dependency | [Fixed height](Yin_C_F0396_v1.md#finite) | Resolvent comparison, low-rank removal and the coefficient mesh. |
| dependency | [Concentration](Yin_C_F0186_v4.md#row-concentration) | Independent row groups and exponential fixed-test concentration. |
| dependency | [Triangular factors](Yin_C_F0385_v12.md#factors) | Passage to irreducible affine diagonal blocks. |
| review | [Independent review](../audits/reviews/Yin_R_F0404_v1.md#finding) | Whole proof of (3) and its blockwise extension, including the matrix base, conditional coordinates and removal of the shift. |
