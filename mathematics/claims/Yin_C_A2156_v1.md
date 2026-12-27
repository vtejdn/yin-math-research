---
author: Yin
---

# Comparing singular distributions on a product of two subgroups

Take a finite sum of products of affiliated operators from two subgroup algebras.
Its trace above each singular threshold can be compared on different ambient groups by cutting down on the left in the first subgroup and on the right in the second.
The constants are independent of matrix sizes, numbers of summands and coefficient norms.
For two quasiconvex orbits in a hyperbolic graph we obtain a two-sided comparison with the free product over the intersection.
One direction for truncated second moments works on every group.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The [single double coset test in C1973](Yin_C_A1973_v1.md#relations-on-one-double-coset) detects exact zero.
Here the same subgroup expectations give quantitative bounds at all thresholds.

## Statement

Let \(H,K\) be subgroups of a discrete group \(G\), with \(L=H\cap K\).
Use \(M_H=\mathcal N(H)\) for the left group algebra in the regular representation, \(U_H\) for its ring of affiliated operators, and likewise for the other groups.
Traces \(\mathrm t\) are the regular traces summed on matrix diagonals.
Use arbitrary finite matrices
\[
           X\in M_{m,r}(U_H),\quad Y\in M_{r,n}(U_K),\qquad T_G=XY .
\]
This includes any finite sum of such products in a fixed output and input size by taking blocks.
Another realization in \(G'\) uses the same \(H,K\) meeting in exactly the same \(L\) with the same identifications there.
Use the same matrices in this realization and write \(T_{G'}\) for the product.
In particular put \(G_* = H *_L K\), \(T_*=T_{G_*}\).

For a positive integer \(d\) consider the following condition on \(G\).
Color every right coset \(Lz\) red or blue so that
\[
    \text{every }Hz\text{ contains at most }d\text{ red cosets and
          every }Kz\text{ at most }d\text{ blue cosets}.              \tag{1}
\]
No invariance of the coloring is imposed.
The amalgam \(G_*\) admits \(d=1\).
Every pair with quasiconvex orbits in a common free vertex action on a connected bounded-valence hyperbolic graph admits some \(d\), including when the intersection is infinite.
For fixed such \(H,K\), a common \(d\) works for \(H,gKg^{-1}\) over all \(g\) with \(H\cap gKg^{-1}\) finite.

### Comparisons

For \(\lambda>0\) put
\[
 F_T(\lambda)=\mathrm t\mathbf1_{(\lambda,\infty)}(|T|),\qquad
             D_T(\lambda)=\mathrm t\min(I,|T|^2/\lambda^2).
\]
If (1) holds in \(G\), then for every \(G'\)
\[
                     D_{T_{G'}}(\lambda)\le32d\, D_{T_G}(\lambda).
                                                                    \tag{2}
\]
When (1) also holds with \(d'\) in \(G'\),
\[
             \boxed{\quad F_{T_{G'}}(8\sqrt{d'}\,\lambda)
                          \le32d\,F_{T_G}(\lambda) .\quad}           \tag{3}
\]
In particular the comparison of the strict upper tails works both ways with \(G_*\).
It gives simultaneous boundedness and membership in any given \(L^p\), \(0<p<\infty\), as well as comparison of the ranks and of all positive logarithmic moments with logarithm \(\log(1+|T|)\).
It preserves uniform integrability at infinity for these moments on families with common color bounds.
From the free product to an arbitrary \(G'\), (2) alone gives transfer of \(L^p\) integrability for \(0<p\le2\) and of all positive logarithmic moments, with uniform tail transfer for the logarithmic moments when the input widths are bounded.

For rank one has the sharper upper estimate
\[
       \operatorname{rk}T_G\le\operatorname{rk}T_* ,
          \qquad
       \operatorname{rk}T_G\ge(32d)^{-1}\operatorname{rk}T_*
                         \quad\text{under (1)}.                    \tag{4}
\]
The first bound holds without (1).
Equality with the free product rank for **all** these matrices holds precisely when the natural map \(G_*\to G\) is injective.
It suffices to test equality on square matrices with entries single signed group elements of the two subgroups or zero, with the two parallel occurrences allowed in a one-site cycle.

The estimates concern upper tails.
For example (2) transfers integrability of \(\log^+|A^\dagger|\) when a relative inverse on one group is given by the corresponding products with that integrability on the free product.
No assertion identifies the two relative inverses just from a common formula for \(A\).
Nor do the rank inequalities imply integrality or rationality of the kernel projection on a general ambient group.

## Argument

### Two conditional expectations and one norm bound

For bounded coefficients use trace-preserving conditional expectation \(E_H\), and similarly \(E_K,E_L\), applied to entries.
It is Fourier restriction, obtained by compression to the subgroup in the regular representation.
In particular \(E_H\) on \(M_K\) is \(E_L\) and conversely.
For \(A\in M_m(M_H), B\in M_n(M_K)\) the two maps
\[
 \Phi(B)=E_H(T_G B T_G^*)=X E_L(Y B Y^*)X^*,\qquad
 \Psi(A)=E_K(T_G^* A T_G)=Y^*E_L(X^* A X)Y                            \tag{5}
\]
are common to every realization.
They are positive normal maps.

Under (1) we claim
\[
  \|T_G\|\le\sqrt d\Big(
             \|E_H(T_G T_G^*)\|^{1/2}
                      +\|E_K(T_G^*T_G)\|^{1/2}\Big).                 \tag{6}
\]
Let \(P\) be multiplication by the red indicator on the middle space, with the same indicator on all coordinates.
For \(\xi\) in its range, the block in each \(Hz\) has at most \(d\) parts on individual \(L\)-cosets.
The images under \(X\) stay in that \(Hz\).
Separate the parts there by Cauchy–Schwarz and sum over the orthogonal \(H\)-cosets.
The compression of \(X^*X\) to any one \(L\)-coset is that of \(E_L(X^*X)\).
Thus
\[
                \|X\xi\|^2\le d\|E_L(X^*X)^{1/2}\xi\|^2 .
\]
This square root commutes with \(P\), since the colors are constant on \(L\)-cosets.
Consequently \(\|X P Y\|\le\sqrt d\,\|E_K(T_G^*T_G)\|^{1/2}\).
Apply the adjoint argument on the blue set to \(Y^*(I-P)X^*\) and add.
This proves (6), also after any bounded multiplications on the left over \(H\) and on the right over \(K\).

### Simultaneous cuts

Fix \(s>0\).
Use a common solution by positive contractions \(A,B\) of
\[
        A=(I+s^{-2}\Phi(B))^{-1},\qquad
        B=(I+s^{-2}\Psi(A))^{-1}.                                   \tag{7}
\]
Indeed both assignments reverse order.
Start with \(A_0=0\), use the right equation for \(B_0\), the left for \(A_1\) and so on.
The \(A_j\) increase and the \(B_j\) decrease, so their strong limits solve the equations by normality and continuity of inversion on bounded intervals bounded away from zero.
There is no need to identify every solution.
Write
\[
          S_G=A^{1/2}T_G B^{1/2},\qquad
             p=\mathbf1_{[0,1/2)}(A),\quad q=\mathbf1_{[0,1/2)}(B).
\]
By (5)–(7)
\[
  E_H(S_G S_G^*)=s^2(I-A),\qquad E_K(S_G^* S_G)=s^2(I-B),\qquad
  \|S_G\|_2^2=s^2 a,\qquad
       a=\mathrm t(I-A)=\mathrm t(I-B).                             \tag{8}
\]
Here \(\|Z\|_2^2=\mathrm t(Z^*Z)\).
By (6) we have \(\|S_G\|\le 2\sqrt d\,s\).
Multiplication by contractions decreases singular values.
Thus
\[
                D_{T_G}(s)\ge D_{S_G}(s)\ge a/(4d).                \tag{9}
\]
For \(G'\) no norm estimate is needed for (2).
Remove \(p\) on the left and \(q\) on the right of \(T_{G'}\).
This costs rank at most \(\mathrm t(p)+\mathrm t(q)\le4a\).
On the retained spaces \(A^{-1/2},B^{-1/2}\) have norm at most \(\sqrt2\), so the retained operator has squared Hilbert norm \(\|\cdot\|_2^2\) at most \(4s^2 a\) by (8).
A change by rank \(u\) changes \(F\) and hence \(D\) by at most \(u\), using
\[
                     D_T(s)=\int_0^1 F_T(s\sqrt v)\,dv .
\]
This gives \(D_{T_{G'}}(s)\le8a\), proving (2).
The singular comparisons here use the [spectral cut argument of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).

To prove (3), (8) gives
\[
     \tfrac12s^2\mathrm t(p)\le\|p S_G\|_2^2
       \le \tfrac14s^2\mathrm t(p)+4d s^2 F_{T_G}(s/2).
\]
Indeed the rank of the compression is at most \(\mathrm t(p)\), its norm is at most \(2\sqrt d\,s\), and its strict upper counts are bounded by those of \(T_G\).
It follows that \(\mathrm t(p)\le16d F_{T_G}(s/2)\).
The same holds for \(q\) by adjoints.
If \(G'\) has the indicated coloring, \(\|S_{G'}\|\le2\sqrt{d'}s\).
So the retained part \((I-p)T_{G'}(I-q)\) has norm at most \(4\sqrt{d'}s\).
The discarded rank proves (3) at \(\lambda=s/2\).

Approximate affiliated \(X,Y\) by setting their parts above a finite singular threshold to zero.
The ranks of the changes tend to zero in every group by the common subgroup traces.
The product changes by rank at most their sum.
The rank comparison for both distribution functions is uniform in the threshold, so (2)–(3) hold with strict counts even at atoms for the original affiliated inputs.

### Consequences for moments

Inequality (3) and its reverse compare the integrals of powers of \(x\) and of \(\log(1+x)\), by integrating the strict counts and using \(\log(1+C x)\le C\log(1+x)\) for \(C\ge1\).
The same applies to the tails above any cutoff after scaling the cutoff, including its boundary term for mass strictly above it.
Operator norm comparison follows by vanishing of the strict counts.

For (2) alone and \(0<p<2\), integrate against \(s^{p-1}\,ds\).
The integral for one singular value \(x\) is \(x^p(1/p+1/(2-p))\) by splitting at \(s=x\).
At \(p=2\) take the limit of \(s^2 D_T(s)\) as \(s\to\infty\) by monotone convergence.
For logarithmic moments one may use
\[
           F_{T_{G'}}(s)\le32d\big(F_{T_G}(\sqrt s)+n/s\big)
                                                \qquad(s\ge1)
\]
by splitting \(D_{T_G}(s)\) at \(\sqrt s\).
The term \(n/s\) has finite integral against the derivative of \(\log^p(1+s)\) at infinity.
For the first term use \(\log(1+x^2)\le2\log(1+x)\) in the tail integrals.
This proves the stated transfer, including uniform tails at bounded width.

### The rank comparison

Use the projections \(P=\pi_{(\ker X)^\perp}\), \(Q=\pi_{(\overline{\operatorname{im}Y})^\perp}\) on the \(r\) middle coordinates.
Over the affiliated modules the image of \(Y\) is the module of \(I-Q\) by its polar decomposition and relative inverse, and the kernel of \(X\) is that of \(P\).
Consequently
\[
       \operatorname{rk}T_G=\operatorname{rk}Y-\nu_G\binom P Q .
\]
Equivalently the loss is the dimension of \(\ker X\cap\overline{\operatorname{im}Y}\).
These support calculations use [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), and do not require the coefficients to be rational.

In \(G_*\) the two projections are free over \(M_r(M_L)\).
Indeed the normal form for the amalgam, as in [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions), excludes \(L\) from every nonempty alternating product of elements from the two factors outside \(L\).
This gives zero expectation for the corresponding centered alternating products, also for bounded entries by trace square approximation one entry at a time with the other factors fixed.
For the approximation, approximate a centered entry by a finite group sum with its \(L\) terms removed and transfer the vanishing by induction on the number of entries outside the group ring.

The nullity in \(G_*\) equals
\[
         \lim_{\epsilon\downarrow0}\sup_W
               \{\mathrm t(W)-F_{P W}(\epsilon)-F_{Q W}(\epsilon)\}
\]
by [C1613 (1)](Yin_C_A1613_v1.md#statement), where \(W\) ranges over projections in \(M_r(M_L)\).
In every realization these three numbers are unchanged at each \(W,\epsilon\).
Their indicated difference is at most the spectral mass of the stack on \([0,\sqrt2\,\epsilon]\), by intersecting the two low subspaces inside \(W\).
This gives the first inequality of (4), with no finite dimensionality assumption on the amalgamated algebra.
The other follows by letting the threshold tend to zero in (2) with \(G'=G_*\).

An embedding preserves ranks by the copies on right cosets.
In the opposite case take a nonidentity element of the kernel of \(G_*\to G\), expressed as a word of length \(k\) in the two subgroups.
Use a cyclic sequence of equations \(x_{i+1}=g_i x_i\) with the factors ordered so that one return multiplies by this element.
The matrix has the required product form since each term alone is from one subgroup.
Its kernel dimension in \(G\) is one by propagation.
In \(G_*\) it is zero for a return of infinite order and \(1/b\) for one of finite order \(b>1\), by the absence of nonzero square summable constants on infinite orbits and the averaging projection in the finite case.
This proves strict failure of equality in some size.

### Coloring the cosets

The graph with vertices \(Hz,Kz\) in two separate parts and edges \(Lz\) joining the corresponding vertices is a tree in \(G_*\), by the normal form, or by inversion from the ordinary tree of left cosets.
Root it at a vertex and charge each edge to its farther endpoint.
Assign red when this is on the \(H\) side and blue otherwise.
This proves (1) with \(d=1\).

For the geometric assertions take a left action on a connected hyperbolic graph \(X_0\) of bounded valence, free on vertices.
Choose \(o\) with \(Ho,Ko\) quasiconvex.
Use the [nearest point estimates of C1411](Yin_C_A1411_v1.md#quasiconvex-sets-and-nearest-points), with uniform constants for these two orbits and their translates.
For every vertex \(x\) choose a nearest \(u(x)\) in \(Ho\) equivariantly under \(H\), and a nearest \(v(x)\) in \(Ko\) equivariantly under \(K\).
The choices exist by freeness, choosing on orbit representatives.

For a fixed pair \(H,K\), at least one of \(u(x),v(x)\) has bounded distance from \(Lo\), uniformly in \(x\).
In fact both are within a fixed distance of \([o,x]\), and the initial segments of that geodesic up to these nearby points stay within bounded distance of the respective orbits by quasiconvexity and thin triangles.
The earlier of the two points on the geodesic is thus within bounded distance of both orbits.
Any intersection of two such fixed neighborhoods is contained in a bounded neighborhood of \(Lo\).
Indeed \(ho,ko\) at bounded distance give only finitely many \(h^{-1}k\), by bounded valence and freeness.
For each fixed value, all pairs \((h,k)\) form one orbit under simultaneous left multiplication by \(L\), since \(h^{-1}k=h'^{-1}k'\) implies \(h'h^{-1}=k'k^{-1}\in L\).
This proves the assertion.

Color \(Lz\) red if \(u(zo)\) is within the indicated bound of \(Lo\), blue otherwise.
The test is well defined by equivariance under \(L\).
In each \(Hz\), equivariance and freeness give a bijection from its elements to \(Ho\) by \(hz\mapsto h u(zo)\), respecting the \(L\)-action.
Only finitely many \(L\)-orbits in \(Ho\) meet the designated neighborhood, by translating back to a fixed ball around \(o\).
The same argument on each \(Kz\) bounds the blue count, proving (1).

Finally use \(D=Ho,\ E=gKo\) and \(L_g=H\cap gKg^{-1}\) finite, allowing \(g\) to vary.
For each fixed radius the common neighborhood of \(D,E\) has uniformly bounded diameter.
As in [C1411](Yin_C_A1411_v1.md#the-graph-and-the-paths), the values \(a=h^{-1}g k\) for nearby \(ho,gko\) range over a fixed finite set.
For two choices the possible differences \(h^{-1}h'\) belong to \(H\cap aK(a')^{-1}\).
This is empty or a translate of \(H\cap aKa^{-1}=h^{-1} L_g h\), so over all occurring \(a,a'\) only finitely many differences arise.
This gives the uniform bound.

Choose a closest pair \(p\in D,q\in E\) and use equivariant nearest points \(u(x)\in D,v(x)\in E\) for \(H,gKg^{-1}\) respectively.
By [C1411 (3)](Yin_C_A1411_v1.md#quasiconvex-sets-and-nearest-points) the point \(p\) lies uniformly close to \([u(x),v(x)]\), hence close to \([u(x),x]\) or \([v(x),x]\).
In the first case \(u(x)\) lies uniformly close to \(p\) by the distance to \(D\) along a nearest segment.
In the second \(d(p,v(x))\le d(p,E)+O(1)\) by the same distance formula for \(E\).
But \(d(p,v(x))\ge d(p,q)+d(q,v(x))-O(1)\) by the nearest point estimate at \(q\).
Thus \(v(x)\) is uniformly close to \(q\).
Color as before using \(L_g p\) and \(L_g q\) in place of \(Lo\).
The numbers of orbits are bounded by the sizes of balls of a fixed radius at \(p,q\), uniformly bounded by valence.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-coset-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:53 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparisons (2)–(4) for arbitrary finite matrices of affiliated products in two subgroups, directions of transfer with and without (1), moment consequences, equality for all ranks, and the geometric coloring conditions. |
| argument | [Argument](#argument) | Simultaneous cuts by (5)–(8), strict counts even at atoms, moment integrals, rank maximality via free subspaces, strict failure from a relation and the nearest-point colorings. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Spectral comparisons under bounded multiplication and changes of given trace rank for affiliated matrices. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Images and kernels as projection modules and relative inverses. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Group normal forms and Bass–Serre tree for the amalgam. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Identity at zero from (1) for the free stack over the full intersection algebra. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Nearest segments and the estimate (3) for separated quasiconvex orbits, with the finite-intersection verification adapted here. |
| support | [C1973](Yin_C_A1973_v1.md#relations-on-one-double-coset) | Earlier exact zero test using subgroup conditional expectations. |

### Decision reviewed-coset-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:58 |
| status | proved |
| reason | I accept the upper-tail, moment and rank comparisons and the colorings for quasiconvex orbits. The rank maximum requires no coloring. Applying the upper-tail result to a relative inverse still requires a representation of that inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparisons (2)–(4) for arbitrary finite matrices of affiliated products in two subgroups, directions of transfer with and without (1), moment consequences, equality for all ranks, and the geometric coloring conditions. |
| argument | [Argument](#argument) | Simultaneous cuts by (5)–(8), strict counts even at atoms, moment integrals, rank maximality via free subspaces, strict failure from a relation and the nearest-point colorings. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Spectral comparisons under bounded multiplication and changes of given trace rank for affiliated matrices. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Images and kernels as projection modules and relative inverses. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Group normal forms and Bass–Serre tree for the amalgam. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Identity at zero from (1) for the free stack over the full intersection algebra. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Nearest segments and the estimate (3) for separated quasiconvex orbits, with the finite-intersection verification adapted here. |
| support | [C1973](Yin_C_A1973_v1.md#relations-on-one-double-coset) | Earlier exact zero test using subgroup conditional expectations. |
| review | [R2125](../audits/reviews/Yin_R_A2125_v1.md#finding) | Independent review of the complete argument including both threshold comparisons, the diffuse amalgamated rank step, all quantifiers on the moment bounds and the uniform coloring. |
