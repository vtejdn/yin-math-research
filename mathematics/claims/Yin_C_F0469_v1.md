---
author: Yin
---

# Polynomial estimates from sampling at a logarithmic number of radii

<a id="statement"></a>
## Additive precision independent of the height

Let \(D\) have center \(z_c\) and radius \(r>0\).
Write \(aD\) for the concentric disk with radius \(ar\), put \(D^+=n^\gamma D\) for fixed \(\gamma>0\), and let \(\Lambda_D\) be the probability obtained by choosing a radius \(R=4^j r\) uniformly from
\[
                  j\ge1,\qquad 8R\le n^\gamma r ,
\]
then a point uniformly in area on \(R\le |z-z_c|\le2R\).
Take \(n\) sufficiently large.
For every fixed \(0<\delta\le1\) there exist \(c,C>0\) depending only on \(\gamma,\delta\) such that, for any scalar polynomial \(P\) of degree at most \(d\) and any real \(B\),
\[
 \Lambda_D\{\log|P|\le B\}\ge\delta
             \quad\Longrightarrow\quad
             \log\sup_{2D}|P|\le B+C d n^{-c}.                        \tag{1}
\]
Use \(\log0=-\infty\).
The same conclusion holds for finite-dimensional vector or matrix polynomials with any norm in place of modulus.
In particular for \(d=O(n)\), \(A>0\) fixed and \(z_*\in D\) with \(\log\|P(z_*)\|\ge B\),
\[
         \Lambda_D\{\log\|P\|<B-n/(\log n)^A\}=o(1),                    \tag{2}
\]
uniformly in \(B\), the coefficients and the disk.

If additionally \(\log\sup_{D^+}\|P\|\le B+w\) for \(w\ge0\), then the nonnegative deficit \(B+w-\log\|P\|\) has mean at most \(C_0 w\) in each constituent annulus and in \(2D\), for an absolute constant \(C_0\).
This latter conclusion only needs holomorphy on \(D^+\) and the lower bound at \(z_*\).

<a id="columns"></a>
## Two columns recovered on the central disk

Fix \(\eta,\gamma>0\), \(0<\delta\le1\), \(0<\chi<1,\ \xi>0\), \(\xi+2\chi<1\), and a degree bound \(C_1 n\).
Let \(P\) now be an \(n\)-by-two matrix polynomial of at most that degree with
\(\sup_{D^+}\|P\|\le e^l\), \(l\ge0\), in operator norm.
Let \(V_0\subset[n]\).
Suppose that at a point \(z_*\in D\) two disjoint sets \(I_1,I_2\subset V_0\) of sizes at least \(\eta n\) have
\[
             |P_i(z_*)\wedge P_k(z_*)|\ge e^{-l}
                              \qquad (i\in I_1,\ k\in I_2),
\]
using rows and the bilinear two-by-two determinant.
Let \(U\subset V_0\) be a common set of at most \(n^\xi\) indices.
For each \(a=1,2\) and every \(J\subset V_0\) with \(|J|\ge\eta n\), suppose at least \(n^{2-\chi}\) ordered pairs in \(I_a\times J\) satisfy the following condition.
There are constants \(b_{ijv}\) such that
\[
        \left|P_i\wedge\left(P_j-\sum_{v\in U}b_{ijv}P_v\right)\right|
                           \le e^{-t}
\]
on a set of \(\Lambda_D\)-measure at least \(\delta\), possibly different for each pair.
The common real \(t\) has no upper bound.
Then for some \(E\supset[n]\setminus V_0,\ |E|\le n-|V_0|+3\eta n\) and some subspace \(V\subset\mathbb C^n\) of dimension at most \(2\eta^{-1}n^{\xi+2\chi}\), fixed throughout \(D\),
\[
        \sup_D\|(1-\pi_{\mathbb C^E+V})P\|
                 \le \exp\{-t+C(n^{1-c}+l+\log n)\}.                   \tag{3}
\]
Here \(c,C>0\) may depend on the fixed parameters alone.
In particular one may apply this with \(P_i C(z)\) instead of \(P_i\) in the measured pair tests if \(\|C(z)^{-1}\|\le e^{l'}\) on the tested sets, replacing \(t\) by \(t-2l'\).
The same determinant comparison passes a central lower bound on the transformed anchors to the original ones if \(\|C(z_*)\|\le e^{l'}\), enlarging \(l\) by \(2l'\) for \(l'\ge0\).
This addresses the analytic part of the [annular proposal](../ledger/Yin_L_F0080_v11.md#annuli) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Iterating the area inequality

For a nonzero scalar polynomial let
\[
                M(R)=\sup_{|z-z_c|\le R}(\log|P(z)|-B)^+ .
\]
A proportion at least \(\delta/2\) of the sampled radii have area fraction at least \(\delta/2\) of points passing the test.
For each such \(R\) and any \(|x-z_c|\le R\), the radius-\(3R\) disk about \(x\) contains that annulus and lies in the radius-\(4R\) disk about \(z_c\).
Submean for the positive part of a shifted log modulus gives
\[
                         M(R)\le(1-\delta/6)M(4R).
\]
Indeed the positive part is zero on at least \(3\pi R^2\delta/2\) area there, and one can apply submean to the log at any center where the positive part is nonzero.

At the outermost passing radius, \(M(4R)\le C_\delta d\) by the [polynomial log deficit bound](Yin_C_F0449_v1.md#transfer).
Indeed the passing part occupies at least \(3\delta/32\) of that disk and the mean deficit from the log supremum is at most a constant times the degree.
This estimate follows by factoring and bounding the mean deficit separately for each linear factor.
The annuli have successive radii in ratio four.
Thus monotonicity between the good radii and the \(\Omega_{\delta,\gamma}(\log n)\) contractions down to \(2D\) prove (1).
The zero polynomial requires no estimate.
Applying the scalar result to norm-one functionals and taking the supremum gives the vector result.
For (2), any fixed positive lower bound on the displayed measure would give a contradiction to the lower bound at \(z_*\) by (1), since \(n^{1-c}=o(n/(\log n)^A)\).

For the mean deficit assertion take a norm-one functional attaining the norm at \(z_*\).
The deficit of its scalar log dominates the norm deficit, is nonnegative and has mean at most \(w\) on disks centered at \(z_*\) inside \(D^+\).
Use radius \(3R\) for each annulus and \(3r\) for \(2D\), with an absolute area ratio.

<a id="proof-columns"></a>
## Division after transferring the wedges

Use the [covering by pairs](Yin_C_F0431_v1.md#proof).
For each of the two source sets fewer than \(\eta n\) sites can have less than \(n^{1-\chi}\) incoming admissible pairs.
Otherwise take all such sites for \(J\).
The remaining sites have at least \(n^{2-2\chi}\) choices of an anchor pair from \(I_1\times I_2\).
While at least \(\eta n\) remain, some pair covers at least \(\eta n^{1-2\chi}\) of them by averaging.
Assign those sites as one group and remove them.
This produces at most \(\eta^{-1}n^{2\chi}\) groups and gives \(E\) as the unused indices.

For each group \(J_0\) with anchors \(i,k\), span the vectors \((b_{ijv})_{j\in J_0},(b_{kjv})_{j\in J_0}\) for \(v\in U\).
Let \(V\) be the direct sum of these spaces supported on their groups.
This has the required dimension.
By (1) every used wedge has modulus at most \(\exp(-t+C n^{1-c})\) on \(2D\), by its degree at most \(2C_1 n\), with no bound needed on the coefficients.
For a unit vector \(v\) in the group orthogonal to this span, take \(u=\sum_{j\in J_0}\bar v_j P_j\).
The offset terms cancel.
Writing \(a=P_i\wedge P_k\), the [two-by-two determinant identity](Yin_C_F0431_v1.md#division) gives
\[
                 \sup_{2D}\|a u\|\le 2e^l\sqrt n\exp(-t+C n^{1-c}).
\]
The deficit \(2l-\log|a|\) on \(2D\) has mean \(O(l)\) by the central lower bound and the final assertion following (2), with \(B=-l,\ w=3l\).
Its mean on any radius-\(r\) disk centered in \(D\) is therefore \(O(l)\).
Apply log submean to each nonzero scalar entry of \(u\) on such a disk, bounding its log by the product estimate minus \(\log|a|\) almost everywhere.
This gives (3) for the contracted row up to changing the constants.
Taking the supremum over the unit vectors and summing over the disjoint groups costs only polynomial factors.
This proves (3).
The change of coordinates follows by multiplying each wedge by the same \(\det C(z)\) at a fixed point.

## Current assessment

[Selected decision](#decision-annuli-reviewed)

## Assessment history

### Decision annuli-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:42 |
| status | open |
| reason | Sampling the radii on a geometric progression gives uniform additive errors even at unbounded log height. Division retains them on a common central disk. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial transfer](#statement) | Sample law, uniform bounds and deficit comparison. |
| argument | [Log submean](#proof) | Iteration across the separated annuli and uniformity of the converse. |
| support | [Compression on one disk](#columns) | Row pairs, fixed subspace and changes of basis. |
| support | [Division](#proof-columns) | Central lower bounds, linear combinations and submean for the quotients. |
| dependency | [Annular proposal](../ledger/Yin_L_F0080_v11.md#annuli) | Exploratory source of the question. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure comparison problem. |
| dependency | [Polynomial log deficit bound](Yin_C_F0449_v1.md#transfer) | Degree bound on the disk mean log deficit. |
| dependency | [Covering by pairs](Yin_C_F0431_v1.md#proof) | Counting the required pairs. |
| dependency | [Two-by-two determinant identity](Yin_C_F0431_v1.md#division) | Group spans and determinant division. |

### Decision annuli-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:47 |
| status | proved |
| reason | A fixed fraction of the annuli gives logarithmically many contractions. The independent inspection verifies the height-free error and the submean bounds for division, including the two transformations of coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial transfer](#statement) | Sample law, uniform bounds and deficit comparison. |
| argument | [Log submean](#proof) | Iteration across the separated annuli and uniformity of the converse. |
| support | [Compression on one disk](#columns) | Row pairs, fixed subspace and changes of basis. |
| support | [Division](#proof-columns) | Central lower bounds, linear combinations and submean for the quotients. |
| dependency | [Annular proposal](../ledger/Yin_L_F0080_v11.md#annuli) | Exploratory source of the question. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure comparison problem. |
| dependency | [Polynomial log deficit bound](Yin_C_F0449_v1.md#transfer) | Degree bound on the disk mean log deficit. |
| dependency | [Covering by pairs](Yin_C_F0431_v1.md#proof) | Counting the required pairs. |
| dependency | [Two-by-two determinant identity](Yin_C_F0431_v1.md#division) | Group spans and determinant division. |
| review | [Independent review](../audits/reviews/Yin_R_F0473_v1.md#finding) | All three estimates, their uniformity, the covering count and use of central lower bounds for the analytic columns. |
