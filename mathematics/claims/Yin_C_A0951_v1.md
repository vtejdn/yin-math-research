---
author: Yin
---

# Prescribing the limiting eigenvalue law within the given rank class

In [C950](Yin_C_A0950_v1.md#statement) the first step of the construction could change normalized ranks on a full-dimensional subspace.
We remove that step.
Separate the atoms of the limiting Brown measure and make two different groupings of the remaining eigenvalues.
The first grouping permits exact assignment by small rank-one changes.
The second permits compression of the regular polygons.

## Statement

### Original matrices and relative rank

Suppose \(n_j\to\infty\), \(A_j\in M_{n_j}(\mathbb C)\), and let \(T\) be a square integrable affiliated operator with faithful normal tracial state.
Assume [C950 (1)](Yin_C_A0950_v1.md#a-complete-order-criterion), namely weak convergence of the singular laws of \(zI-A_j\) to those of \(zI-T\) for area almost every \(z\), with \(\|A_j\|_2^2\to\|T\|_2^2\).
Use normalized matrix traces.
Let \(\mu_T\) be the Brown law and \(U_\gamma\) the logarithmic potential of a probability \(\gamma\) of finite second moment.

A Borel probability \(\lambda\) on the plane is a weak limit of the empirical eigenvalue probabilities of some deterministic \(B_j\) of the **original sizes** satisfying
\[
           \operatorname{rank}(B_j-A_j)/n_j\to0,\qquad
                            \|B_j-A_j\|_2\to0                       \tag{1}
\]
if and only if
\[
                m_2(\lambda)<\infty,\qquad
                           U_\lambda\le U_{\mu_T}\quad\text{everywhere}. \tag{2}
\]
One can always impose
\(\limsup_j\|B_j\|\le\limsup_j\|A_j\|\).
When the latter is finite, requiring just a uniformly bounded sequence \(B_j\) and vanishing relative rank of the change gives the same answer.

In particular take bounded matrix models of a marked tuple converging in star moments to bounded elements with faithful normal tracial state.
In any one coordinate, exactly the laws in (2) for that coordinate are attainable as above.
The other coordinates can stay unchanged.
The new models have the same limiting star moments, and every fixed matrix expression in the tuple using sums, products, adjoints and relative inverses has the same asymptotic normalized ranks as on the **original models**.
This last assertion means the rank differences tend to zero.
Thus any already attained convergence of these ranks to ranks at the limiting tuple persists.

Even for cyclic unitary matrices with Haar unitary limit, every probability satisfying (2) is attainable in this rank comparison.
No exact finite-stage unitarity, normality or group relations are imposed on the substituted coordinate.

## Argument

### Atoms that do not have to move

Necessity follows from [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation).
For uniformly bounded matrices a change of vanishing relative rank automatically has vanishing normalized Hilbert–Schmidt norm by the bound on each singular value.
Assume (2), and abbreviate \(\mu=\mu_T\).
By [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) first choose \(X_j\) attaining \(\mu\) with both
\[
               \operatorname{rank}(X_j-A_j)/n_j\to0,\qquad
                                 \|X_j-A_j\|\to0 .
\]
The eigenvalue second moments tend to \(m_2(\mu)\) by [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero).
The squared singular values of \(X_j\) are uniformly integrable, by convergence of the singular laws at zero and the second moment hypothesis.
The same is true of squared eigenvalue moduli, by [the truncation argument of C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation).

For any point \(x\) the circular mean of \(U_\gamma\) at radius \(r<1\) around \(x\), divided by \(\log r\), tends to \(\gamma(\{x\})\).
Indeed the logarithm in the mean is \(\log\max(r,|x-w|)\).
The negative part divided by \(-\log r\) is bounded by one and tends to the point indicator, while the positive part is integrable and independent of \(r\).
The potential order gives \(\lambda(\{x\})\ge\mu(\{x\})\), since the denominator is negative.
Let \(\sigma\) be the atomic part of \(\mu\) and \(\alpha=1-\sigma(\mathbb C)\).
If \(\alpha=0\) then \(\lambda=\mu\) and we are done.
Otherwise the probabilities
\[
                  \mu'=(\mu-\sigma)/\alpha,\qquad
                  \lambda'=(\lambda-\sigma)/\alpha
\]
still satisfy the same potential order.
Cancel the common potential where all three are finite, then pass from area almost everywhere to every point by the [disk means in C947](Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero).
Here \(\mu'\) has no atoms.

Use [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) and [the rounding at fixed sizes in C950](Yin_C_A0950_v1.md#preparing-the-endpoint-lists-at-the-given-sizes) to form forests with \(\lfloor\alpha n_j\rfloor\) terminal positions for the pair \(\lambda',\mu'\).
Use the other positions as inactive ones, with a list approximating the normalized atomic part weakly and in second moment if it is nonzero.
Such lists follow by truncating to finitely many atoms, putting the remaining mass at zero, then approximating their weights by frequencies sufficiently slowly.
Use the disk bound \(R+o(1)\) on all labels when \(R=\limsup\|A_j\|<\infty\), since the spectrum of \(X_j\) forces \(\mu\) to be supported inside radius \(R\).
The combined terminal law tends to \(\mu\) in both tests.
Match the eigenvalues \(\xi_i\) of \(X_j\) to the combined labels \(y_i\) with mean squared error tending to zero by C950.
In the inactive positions leave the eigenvalues \(\xi_i\) as they are.
Their empirical measures with weight \(1/n_j\) tend weakly to \(\sigma\), by the matching.
In the forest positions the \(\xi_i\) have weak limit \(\alpha\mu'\) with the same weights.

### Assigning a nearby list inside a separated block

Fix \(h\ge2,\ M\ge1\) and \(\delta>0\).
Let \(D\) be an \(h\)-by-\(h\) matrix with \(\|D\|\le M\) and pairwise distances at least \(\delta\) between its eigenvalues \(\xi_i\).
For \(0\le\eta\le1\) and target points \(y_i\) with \(|y_i-\xi_i|\le\eta\), there is a matrix of rank at most one to add to \(D\) which gives exactly these roots and has norm at most
\[
               h^2\eta\left(\frac{2M+1}{\delta}\right)^{2h-2}.      \tag{3}
\]
For comparison see the simple-pole criterion and determinant identity in [Merzel et al., Theorem 1 and Lemma 3](../audits/literature/MMM%2B21/readme.md#yin).
Here the estimate must hold also for nonorthogonal eigenvectors.

Write \(p(z)=\prod_i(z-\xi_i),\ q(z)=\prod_i(z-y_i)\).
Use unit eigenvectors \(x_i\) and dual linear functionals \(f_i\), and set
\[
           u=\sum_i x_i,\qquad v=\sum_i c_i f_i,\qquad
                             c_i=-q(\xi_i)/p'(\xi_i).
\]
Then \(\det(zI-D-uv)=p(z)(1-v(zI-D)^{-1}u)=q(z)\).
For the first equality factor \(zI-D\) off the spectrum and use that the determinant of the identity plus a column times a row is one plus their reverse product by column expansion.
For the second, the two ratios have the same residues and value one at infinity.
Moreover
\[
      \|f_i\|=\|x_i f_i\|
        =\left\|\prod_{\ell\ne i}
                   \frac{D-\xi_\ell I}{\xi_i-\xi_\ell}\right\|
             \le(2M/\delta)^{h-1}
\]
by evaluation on the eigenbasis.
The numerator in \(c_i\) has one factor bounded by \(\eta\) and the other factors bounded by \(2M+1\).
This gives (3) by the triangle inequality for \(u,v\).

### First grouping by separation

For fixed \(h\) choose \(\delta_h>0\) so small that eventually each disk of radius \(\delta_h\) contains fewer than \(n_j/h^2\) of the forest eigenvalues of \(X_j\).
This follows from the nonatomic weak limit of those measures with weights \(1/n_j\).
Otherwise take a subsequence of shrinking disks with at least the indicated mass.
Their centers have a bounded subsequence by tightness.
Every closed neighborhood disk of a limit center then has limiting mass at least \(1/h^2\), contradicting absence of atoms.

Take \(M=h^2\) and choose \(0<\eta_h\le1\) making (3) at most \(1/h\) with \(\delta=\delta_h\).
Set aside the forest positions where \(|y_i-\xi_i|>\eta_h\), of proportion tending to zero at this fixed \(h\).
Group the others into lists of length \(h\) with separation at least \(\delta_h\) until at most \(n_j/h\) positions remain.
Indeed, as long as the remaining count exceeds \(n_j/h\), fewer than \(h\) exclusion disks cannot cover the remaining entries.
The unrecruited entries are also set aside.

Take unitary Schur coordinates with each group a contiguous diagonal block, and set aside further groups whose diagonal block has norm greater than \(M\).
The number of positions in those groups divided by \(n_j\) is at most \(h\|X_j\|_2^2/M^2\).
Indeed the sums of squared entries in disjoint diagonal blocks are bounded by the squared Hilbert–Schmidt norm without normalization, and each such block costs at least \(M^2\).
Choose \(h=h_j\to\infty\) sufficiently slowly for the disk bound to hold and the first exceptional proportion to be at most \(1/h\).
Now all the positions set aside have vanishing total proportion.

Use (3) on the retained blocks.
Their combined block diagonal update changes the full matrix by rank at most \(n_j/h\) and norm at most \(1/h\).
It gives exactly the target eigenvalues in all retained blocks since the whole matrix is block upper triangular.
Delete the rows and columns of the set-aside positions and restore those directions with the corresponding \(y_i\) as diagonal scalars.
The entire exceptional change has rank at most twice the number of these positions.
As in [C950](Yin_C_A0950_v1.md#preparing-the-endpoint-lists-at-the-given-sizes), the cost in normalized Hilbert–Schmidt norm tends to zero by uniform integrability of the singular squares on \(X_j\), the vanishing norm update and uniform integrability of the squared terminal labels.
In the bounded case the new norm is at most \(R+o(1)\), by compression and the disk bound.
This leaves the inactive diagonal entries unchanged.
Transport back by the chosen unitary and call the result \(Y_j\).
It has the exact prescribed forest eigenvalues and satisfies both limits in (1) relative to \(A_j\).

### Second grouping by siblings

The first grouping has no relation to the placement of siblings within the trees.
Now take a new Schur ordering for \(Y_j\), by the intended trees and inactive positions, and perform [the simultaneous compressions of C950](Yin_C_A0950_v1.md#performing-every-collapse-on-the-same-matrix), leaving the inactive diagonal block alone.
If \(\epsilon_j=\max d/k\) for the forest, the total rank divided by size of this change is at most \(2\epsilon_j\).
The squared normalized Hilbert–Schmidt norm increases by at most \(\epsilon_j n_j^{-1}\sum_i |y_i|^2=o(1)\).
These two bounds and the singular tail estimate (3) **of C950** for \(Y_j\) give \(\|B_j-Y_j\|_2\to0\) by subtracting the common squared norm on the kernel of the difference.
Here the tail estimate holds for \(Y_j\) because it holds for \(A_j\) and \(\|Y_j-A_j\|_2\to0\).
The operator norm remains at most \(R+o(1)\) when \(R<\infty\).
Conjugating back gives (1) in the original coordinates and the limiting law is \(\sigma+\alpha\lambda'=\lambda\).

For tuples, the [telescoping and relative inverse bounds](Yin_C_A0950_v1.md#what-the-rank-comparisons-preserve) apply with zero differences on the unchanged entries.
The same telescoping with bounded factors and the vanishing normalized Hilbert–Schmidt norm proves equality of all limiting star moments.
Cyclic unitaries have the Haar unitary limit by the averages over roots of unity and the normal limit has the uniform circle law by [C944](Yin_C_A0944_v1.md#the-two-classical-limits).
If one required the substituted matrices in this example to be unitary as well, their moments would already determine their limiting circle law.
For instance \(\delta_0\) satisfies (2) but cannot occur under that additional constraint.

## Current assessment

[Selected decision](#decision-reviewed-original-rank-class)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:22 |
| status | open |
| reason | Remove the unqualified small norm change in the realization of all lower potentials. Preserve the normalized ranks of expressions on the original sequence itself. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All target probabilities under (1), the asymptotic operator norm bound, bounded models and substitution in a tuple with asymptotic relative inverse ranks. No preservation of exact finite relations is claimed. |
| argument | [Argument](#argument) | The shared atomic measure, diffuse grouping, the quantitative secular equation, high-norm blocks, the second grouping, the global norm estimates and the cyclic example. |
| dependency | [C950](Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Necessity, matching, rounding, singular tails, global compressions and relative inverse rank comparison. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Finite trees with simultaneous moment control and the depth restriction. |
| dependency | [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | Joint vanishing relative rank and norm for recovering the upper law on the actual sequence. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Moment convergence at the selected law and the logarithmic mean comparison. |
| dependency | [C944](Yin_C_A0944_v1.md#the-two-classical-limits) | Circle law for the normal limit. |
| support | [MMM+21](../audits/literature/MMM%2B21/readme.md#yin) | Rank-one determinant identity and existence for simple spectra. The uniform estimate (3) is proved here. |

### Decision reviewed-original-rank-class

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:26 |
| status | proved |
| reason | The atomic mass can be kept, and a first grouping on the diffuse part moves nearby eigenvalues by one small rank-one change per block. A second grouping implements all polygon collapses at vanishing total relative rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All target probabilities under (1), the asymptotic operator norm bound, bounded models and substitution in a tuple with asymptotic relative inverse ranks. No preservation of exact finite relations is claimed. |
| argument | [Argument](#argument) | The shared atomic measure, diffuse grouping, the quantitative secular equation, high-norm blocks, the second grouping, the global norm estimates and the cyclic example. |
| dependency | [C950](Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Necessity, matching, rounding, singular tails, global compressions and relative inverse rank comparison. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Finite trees with simultaneous moment control and the depth restriction. |
| dependency | [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | Joint vanishing relative rank and norm for recovering the upper law on the actual sequence. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Moment convergence at the selected law and the logarithmic mean comparison. |
| dependency | [C944](Yin_C_A0944_v1.md#the-two-classical-limits) | Circle law for the normal limit. |
| support | [MMM+21](../audits/literature/MMM%2B21/readme.md#yin) | Rank-one determinant identity and existence for simple spectra. The uniform estimate (3) is proved here. |
| review | [R909](../audits/reviews/Yin_R_A0909_v1.md#finding) | All prescribed sizes, the common atoms, both groupings, high norm blocks, the moment estimate and the rank comparison on the original sequence. |
