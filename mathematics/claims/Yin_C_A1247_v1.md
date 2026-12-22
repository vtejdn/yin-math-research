---
author: Yin
---
# Recognizing logarithmic limits on sums of cyclic modules

If a sum of cyclic modules at a character gives a logarithmic limit, each summand must have a unique chain of submodules.
When their dimensions are distinct, each summand must itself come from a scalar unitary arc.
One test compares the two Gram matrices of a row of words.
A second uses the submodules visible at two successive lengths to exclude fractional orders between those lengths.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of logarithmic precision and algebraic ranks in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
All limits concern varying unitary representations.
There is no assertion here on determinant bounds for the regular representation.

## Statement

Let \(A=\mathbb C F_d\) with free generators \(u_i,\ 1\le i\le d<\infty\), \(u_i^*=u_i^{-1}\), augmentation ideal \(J\) and \(h_i=(u_i-u_i^{-1})/(2\mathrm i)\).
Let \(M\ne0\) be a finite-dimensional left module killed by a power of \(J\).
Use \(r_M,\mathcal L,\mathcal C\) as in [C1244](Yin_C_A1244_v1.md#statement).
Thus \(r_M\) is ordinary matrix rank on \(M\) divided by \(N=\dim M\), and \(\mathcal L\) consists of pointwise limits on all rectangular matrices of the singular value observations \((1-L^{-1}\log^-s)_+\) as \(L\rightarrow\infty\), using varying unitary representations in finite tracial von Neumann algebras.
Use summed trace, value zero at \(s=0\) and the pointwise closed convex hull \(\mathcal C\).

### Sums of cyclic modules

Suppose \(M\) is a direct sum of nonzero cyclic modules.
If \(r_M\in\mathcal C\), then each such summand \(B\) is uniserial.
Its submodules are exactly the \(J^k B\), with each nonzero layer \(J^k B/J^{k+1}B\) one-dimensional.
Moreover a single real linear combination \(T=\sum c_i h_i\) acts by a single nilpotent block on each summand.

Suppose further that the summands have pairwise distinct dimensions.
Then the following are equivalent.

1. \(r_M\in\mathcal C\).
2. On each summand of dimension \(n\), there are coordinates on \(\mathbb C[t]/t^n\) in which the \(h_i\) act by multiplication by real polynomials with zero constant terms.
3. \(r_M\in\mathcal L\).

In 2, the variable \(t\) can be taken to act by the same \(T\) on each summand.
In 3 one can use a direct sum of scalar arcs for all large \(L\), with \(t=e^{-L/n}\) on the summand of dimension \(n\), using \(n\) copies under the normalized matrix trace.

### A consequence for two generators of a module

For an arbitrary \(M\) with \(\dim M/JM\le2\), membership of \(r_M\) in \(\mathcal C\) is equivalent to membership in \(\mathcal L\).
It has the following finite test.

* For a cyclic module, or two cyclic summands of different dimensions, use item 2 on each summand.
* For two cyclic summands of the same dimension \(n\), first require uniseriality of each.
  For \(n=1\) this suffices.
  Otherwise use the [two models of C1245](Yin_C_A1245_v1.md#layers-of-dimension-at-most-two) at \(q=n\).
  The order \(n\) model suffices since the module is decomposable.
* For an indecomposable module with a two-dimensional top, use [C1246](Yin_C_A1246_v1.md#statement).

The criterion gives actual analytic unitary matrix arcs in every positive case.

## Argument

### The first layer of dimension greater than one

Each cyclic summand is indecomposable, since the top has dimension one and each nonzero summand must have nonzero top by nilpotence.
Conversely a one-dimensional top implies cyclicity by lifting a basis and iterating the containment modulo \(J\).
For a finite module the top dimension is the least number of generators by the same argument.
By [C1212, (4) and iteration](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits), membership in \(\mathcal C\) implies
\[
             r_M(X^*)=r_M(X),\qquad r_M(X^*X)=r_M(XX^*)              \tag{1}
\]
for every rectangular matrix \(X\).
The conjugate dual action has the same ranks, so the multiset of indecomposable summands is closed under conjugate duality by [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices).

Let \(k\) be the smallest index at which some \(J^k B/J^{k+1}B\) has dimension greater than one.
Assume it exists, so \(k\ge1\).
Let \(X\) be the row of all words of length \(k\) in the \(h_i\).
The images of \(X\) on each \(B\) are \(J^kB\) and the kernel of \(X^*\) there is the annihilator of \(J^k\), by [the formal coordinates of C1213](Yin_C_A1213_v1.md#a-formal-unitary-identification) and invertibility of sine under formal composition.
Indeed each word of length at least \(k\) has a prefix and suffix of length \(k\) in those coordinates.

Write \(a\) for the least integer with \(J^aB=0\) and \(n=\dim B\).
If \(a\ge2k\), the conjugate dual \(B'\) has the same order and the first \(k\) layers of each have dimension one.
Hence \(\dim J^k B=n-k\) and the annihilator of \(J^k\) in \(B\) has dimension \(k\), by duality.
It follows that
\[
       \operatorname{rank}_B(X^*X)\ \ge\ n-2k\ \ge\
           \dim J^{2k} B\ \ge\ \operatorname{rank}_B(XX^*),           \tag{2}
\]
where the ranks are ordinary complex ranks on columns from \(B\).
If the layer at \(k\) is larger than one, the second comparison is strict.

If \(a<2k\), then \(XX^*=0\) on \(B\), so the outside comparison is again valid.
In this case \(J^k B\) lies in the annihilator of \(J^k\), which is the conjugate dual of \(B'/J^kB'\).
The latter quotient is uniserial, since its nonzero layers are one-dimensional by minimality of \(k\).
Indeed a submodule containing an element in one layer with nonzero class fills the power of \(J\) at that layer if it is contained there, by iteration with \(J\).
Thus its submodules are exactly the powers, and annihilators show the same chain property for its dual.
A submodule of such a module is uniserial, so the layer at \(k\) on \(B\) cannot be larger than one.

Now (2) and the other case sum to a strict inequality, contrary to (1).
This proves uniseriality.
The \(h_i\) jointly map each layer onto the next in the sense that their images span it.
A real linear combination avoiding finitely many proper real linear subspaces therefore acts by a single block on every summand.
Fix such a \(T=T^*\).

### What adjacent lengths detect

Suppose now that the dimensions are distinct.
Write \(B_n\) for the summand of dimension \(n\), using zero for an absent summand.
Each nonzero \(B_n\) is its own conjugate dual by (1) and C990.
It admits a nonsingular invariant Hermitian form by the phase argument of [C1244](Yin_C_A1244_v1.md#the-extremal-dimensions-force-translations).

A surjection \(B_{n+1}\rightarrow B_n\) between two present summands gives an injection in the reverse direction by duality, and conversely.
Their composition on \(B_{n+1}\) has image \(J B_{n+1}\), hence is a single nilpotent block.
Indeed it takes each power of \(J\) onto the next by commutation with \(A\).
All \(h_i\) commute with it, so they are polynomials in it by evaluation on a cyclic vector.
Thus they commute with the regular block \(T\) on this summand and are polynomials in \(T\).
The same holds on the quotient \(B_n\).
Their polynomials in \(T\) have real coefficients by selfadjointness on the respective modules and zero constant terms by nilpotence.

We need to treat a present length \(n\ge2\) for which there is no such surjection on either side.
Use the [product ring of C1244](Yin_C_A1244_v1.md#passing-to-an-algebra-with-a-variable-scalar), variable module \(V\), and identification in dimension.
For \(a\ge0\) denote the central scalar \(e^{-aL}\) by \(s_a\), so \(s_1=0\) in the ring.
The ring construction uses no dimension hypothesis on the layers.
Every \(\operatorname{End}_A M\)-invariant subspace in a finite power of \(M\) has a formula given by projected linear equations over \(A\).
Its dimension is the ordinary dimension divided by \(N\).
As in [C1245](Yin_C_A1245_v1.md#transferring-a-scalar-between-subquotients), isomorphisms of such subquotients over \(\operatorname{End}_A M\) preserve the dimensions of images of every scalar, and a direct sum gives the sum of those dimensions.

Use \(x=\min(1,L^{-1}\log^-|T|)\) in functional calculus on the representing tuples.
Pass to subnets with limiting probability measures on \([0,1]\) for \(x\), and use their same weighted average \(\mu\) as for the ranks.
For a continuous nonnegative \(f\) on this interval write \(V_f\) for the image of \(e^{-Lf(x)}\).
Then
\[
         d(V_f)=\int(1-f)_+\,d\mu,\qquad
         V_f+V_g=V_{\min(f,g)},\quad V_f\cap V_g=V_{\max(f,g)}.        \tag{3}
\]
Indeed the projection onto \(f\le g\) and its complement split the two commuting multipliers, and the larger exponent gives a bounded multiple of the smaller there.
Also \(s_a V_f=V_{a+f}\), and exponents can be cut at one.
The sign and the factor \(\max(1,|T|)\) can be removed from \(T\) in this calculation by bounded invertible multipliers commuting with the spectral functions, extending the sign by one at zero.
It follows that
\[
            T^j V=V_{\min(1,jx)},\qquad K_j:=\ker T^j=V_{(1-jx)_+}.  \tag{4}
\]
In the second formula inclusion follows by multiplication, and dimensions agree by (3).
The same notation for kernels and images on \(M\) uses ordinary module operations.

Put \(X_j=K_j+TV\), so \(X_0=TV\).
On \(M\), modulo \(TM\), this consists of the tops of all summands of dimensions at most \(j\).
Consequently \(X_j/X_{j-1}\) is the top at length \(j\) or zero.
Its dimension over the product ring is the integral of
\[
                w_j(x)=a_{j-1}(x)-a_j(x),\qquad
                a_j(x)=\min\{x,(1-jx)_+\}                            \tag{5}
\]
by (3) and (4).
The dimension of the image of \(s_c\) on that quotient is \(\int(w_j-c)_+\,d\mu\).

Whenever no surjection goes from length \(j+1\) to \(j\), the two top spaces in \(X_{j+1}/X_{j-1}\) split over \(\operatorname{End}_A M\).
In fact maps to a longer summand are zero on tops and so are all nonsurjective maps between two summands.
This applies also if either length is missing.
By the scalar image formula,
\[
           \int(w_j+w_{j+1}-c)_+\,d\mu
                =\int\big((w_j-c)_++(w_{j+1}-c)_+\big)\,d\mu .
\]
The left integrand dominates the right, strictly where both widths exceed \(c>0\).
Taking small positive rational \(c\) excludes simultaneous positivity almost everywhere.
By (5) this gives
\[
                           \mu\big((1/(j+1),1/j)\big)=0 .           \tag{6}
\]
Thus for our fixed length \(n\), \(w_n\) vanishes almost everywhere except at \(x=1/n\).
There it is \(1/n\), so \(\mu\{1/n\}=n/N\).

### The first two layers at one length

Use
\[
                 P=K_n+T^2V,\qquad Y_j=T K_j+T^2V .
\]
On a summand of length \(l\), \(Y_j\) is \(J B_l\) for \(l\le j\), and \(J^2 B_l\) otherwise.
The corresponding exponents from (3) and (4) are
\[
            f_P=\min\{1,2x,(1-nx)_+\},\qquad
            f_{Y_j}=\min\{1,2x,x+(1-jx)_+\}.
\]
It follows that \(Y_n/Y_{n-1}\) contributes to the dimension only at \(1/n\).
Indeed the difference \(f_{Y_{n-1}}-f_{Y_n}\) is nonnegative and bounded by \(w_n\), since \(f_{Y_j}=\min(1,x+a_j)\).
At \(x=1/n\), the exponents of \(P,Y_n,Y_{n-1}\) are respectively \(0,1/n,2/n\).
Therefore
\[
          d\big((s_{1/n}P\cap Y_n)+Y_{n-1}\big)-d(Y_{n-1})
                         =1/N.                                    \tag{7}
\]

On \(M\), the subgroup \(P\) consists of all \(B_l\) for \(l\le n\), together with \(JB_{n+1}\) and \(J^2 B_l\) for \(l>n+1\).
Replace its component \(B_n\) by \(J^2 B_n\) to obtain \(Q\).
This space is \(\operatorname{End}_A M\)-invariant.
Indeed \(P\) is invariant already, and it suffices to check images in \(B_n\).
Maps from lengths at most \(n-2\) have image in \(J^2B_n\) by uniseriality and dimension.
There is no injection from \(B_{n-1}\) when present, so the same holds there.
Every map from \(B_{n+1}\) has image in \(J B_n\), taking \(J B_{n+1}\) into \(J^2 B_n\).
The other components lie in second powers already.
Thus \(Q\) has a projected equation formula, and \(Q\cap Y_n=Y_{n-1}\) in dimension by the identity on \(M\).
In particular (7) says \(s_{1/n}P\) does not lie in \(Q\) in dimension.

If no endomorphism of \(B_n\) takes it onto \(J B_n\), then each endomorphism acts by a scalar modulo \(J^2 B_n\).
Indeed subtract its scalar on the top and use uniseriality on the resulting image.
In this case \(P/Q\) on \(M\) is a direct sum over \(\operatorname{End}_A M\) of two copies of \(X_n/X_{n-1}\).
But the latter is killed in dimension by \(s_{1/n}\) by (5) and (6).
This contradicts (7).
Hence the endomorphism exists, and the same polynomial argument as for the adjacent surjection proves item 2 on \(B_n\).
On a one-dimensional summand the \(h_i\) vanish.

### Realization

In item 2 use the scalar unitaries \((1-h_i(t)^2)^{1/2}+\mathrm i h_i(t)\) near zero for the given real polynomial representatives.
The [analytic pivot calculation of C1221](Yin_C_A1221_v1.md#realization-on-equal-layers) with \(t=e^{-L/n}\) realizes each normalized module rank.
The indicated copies give the dimension weights, proving item 3.
The inclusion \(\mathcal L\subset\mathcal C\) completes the equivalence.
For a module with two-dimensional top that decomposes, there are exactly two nonzero indecomposable summands, both cyclic.
The tests in the statement now follow from the first part, C1245 and C1246.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-summands)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:43 |
| status | open |
| reason | Two successive lengths detect a nonscalar action on the first two layers. The comparison and both tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniseriality, the distinct dimension equivalence, the test for modules with at most two generators and the arcs. |
| argument | [Argument](#argument) | First branching obstruction, adjacent lengths, the two-layer subquotient and realization. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Adjoint and Gram symmetries of limits and their closed convex hull. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Conjugate dual multiplicities from the normalized rank and dimension. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Selfadjoint coordinates through finite order. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Dual forms, scalar extension of the rank, formula dimensions and invariant subspaces. |
| dependency | [C1245](Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Scalar transfers and classification for equal layers of size two. |
| dependency | [C1246](Yin_C_A1246_v1.md#statement) | Recognition for indecomposables with two-dimensional top. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Realization by analytic unitaries after (15). |

### Decision reviewed-cyclic-summands

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:50 |
| status | proved |
| reason | The first failure of uniseriality contradicts equality of the two Gram ranks. Two adjacent lengths then give the test for distinct dimensions and complete the classification for modules with at most two generators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniseriality, the distinct dimension equivalence, the test for modules with at most two generators and the arcs. |
| argument | [Argument](#argument) | First branching obstruction, adjacent lengths, the two-layer subquotient and realization. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Adjoint and Gram symmetries of limits and their closed convex hull. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Conjugate dual multiplicities from the normalized rank and dimension. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Selfadjoint coordinates through finite order. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Dual forms, scalar extension of the rank, formula dimensions and invariant subspaces. |
| dependency | [C1245](Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Scalar transfers and classification for equal layers of size two. |
| dependency | [C1246](Yin_C_A1246_v1.md#statement) | Recognition for indecomposables with two-dimensional top. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Realization by analytic unitaries after (15). |
| review | [R1198](../audits/reviews/Yin_R_A1198_v1.md#finding) | All statements and proofs including the contribution of the indecomposable case from C1246. |
