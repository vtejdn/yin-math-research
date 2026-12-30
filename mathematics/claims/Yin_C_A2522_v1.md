---
author: Yin
---

# Comparing a group height with finite restrictions using a permutation action

In [C2519 v2](Yin_C_A2519_v2.md#statement) the normal subgroup of each vertex group had to be abelian.
Here a finite part of an action on lamp positions allows us to treat certain free normal subgroups.
The projections of [C2521](Yin_C_A2521_v1.md#statement) still bound the height projections from above.
There is no need to identify the regular closure of the normal subgroup inside the larger group.

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), the investigating agent used the Vandermonde matrix of [C704](Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements) on the minimizing projection and constructed the homomorphisms below for [C700](Yin_C_A0700_v1.md#a-centralizing-letter-and-two-descriptions-of-its-group).
I used doubling on the lamps to work with general permutation actions and extended the scalar comparison to all finite restrictions.

## Statement

Take a countable torsion-free discrete group \(J\) and a subgroup \(N\).
Write \(M_J\) for the left group von Neumann algebra, \(\mathrm t\) for the regular trace summed over coordinates and \(E_A\) for restriction to a subgroup \(A\).
Use the logarithm \(\mathcal P\) of the positive singular values omitting the kernel, and write \(\ell=\mathrm t\log\) for strictly positive boundedly invertible matrices.
Write \(D(G)\) for nonnegative \(\mathcal P\) on every square integral matrix over \(G\).

Assume that for each finite \(F\subset N\) there is a \(J\)-set \(Y\) and a nonempty finite \(\langle F\rangle\)-invariant \(X\subset Y\) with
\[
   \begin{split}
      &g x\ne x\quad(g\in F\setminus\{1\},\ x\in X),\\
      &D(U),\qquad U=\mathbb Z^{(Y)}\rtimes J.                        \tag{1}
   \end{split}
\]
The action permutes the sites and the lamps have finite support.
Neither the action on \(X\) nor the set \(Y\) has to work for other \(F\)'s.
In particular \(D(J)\) holds by restriction.

Use a height \(h\) as in [C676](Yin_C_A0676_v1.md#statement), on subspaces over the actual star-regular closure of \(\mathbb QJ\).
Use closed images and \(d(W)=\mathrm t P_W\) for the projection \(P_W\) onto \(W\).
For a real positive boundedly invertible metric \(D\) in matrices over \(M_J\), use the functions and projections of [C2352](Yin_C_A2352_v1.md#statement),
\[
 F_{D,t}(W)=2h(W)+\ell_W(D)+t d(W),\qquad j_D^J(t)=\inf_W F_{D,t}(W),
 \qquad P_t^J(D).
\]
Here \(\ell_W\) uses compression with inherited trace.
Real means real entries in the group basis.
The projection uses the rank limit at a differentiability point.
Use \(b_C(t)\) for the ordinary rational minimum with metric \(C\), so the height for this minimum is the log covolume of the primitive lattice.

There is a **single** height on \(J\), fixed by all its finite permutation twists, with the following properties in every size.
For every such \(D\) over \(M_N\), put \(R=D^{-1}\), \(C=(E_1 R)^{-1}\).
Then
\[
  \begin{split}
     b_C(t)=0&\ \Longrightarrow\ j_D^J(t)=0\qquad(t\in\mathbb R),\\
     P_t^J(D)&\le \Pi_t^N(R)\qquad\text{for almost every }t.            \tag{2}
  \end{split}
\]
On the right use the intersection of ordinary lattice conditions of [C2521 (2)](Yin_C_A2521_v1.md#statement).
If \(N\) is normal and \(J/N\) is residually finite, the entries of \(P_t^J(D)\) lie in \(M_N\) at every differentiability point by [C2352 (3)](Yin_C_A2352_v1.md#statement).
We do not require this additional assertion.

For \(L>0\), \(D\ge e^{-L} I\), any abelian \(A\le N\) and \(E_A R\le R'\le e^L I\) over \(M_A\), with \(R'\) real, one has
\[
       \ell D+\int_0^L r(TP_t^J(D))\,dt
          \ \ge\ -\ell R'+\int_0^L r(T\Pi_t^A(R'))\,dt ,              \tag{3}
\]
where \(r\) is the trace rank and \(T\) is any bounded rectangular matrix over \(M_J\).
One can use different \(A,D,R'\) on finitely many separate blocks and apply \(T\) to their direct sum, with arbitrary coupling of the blocks.

In particular (1) holds for the group \(J=K=F(Q)\rtimes P_0\) before the two-generator reduction of C700, with \(N=F(Q)\) or any subgroup of it, at the simultaneous choice specified below.
It holds also for finite products of these examples and the corresponding products of the free groups.
Some of the free subgroups to which (2) applies are killed by every map from \(J\) to a sofic group.

## Argument

### Choosing a height on the larger group

Take a test \(F\) and its action as above.
The group \(U\) is torsion-free by projection to \(J\).
On \(U\) let \(\sigma\) double all lamp entries and fix \(J\).
This is an injective homomorphism, with the same notation for its induced map on the group von Neumann algebra.
It preserves the trace, all the regular operations and ranks by subgroup inclusion.
Hence pulling back a height along \(\sigma\) gives another height, since the maps in the height inequality are carried to integral maps.

Start with a height on \(U\) fixed under all finite permutation twists as in [C2352](Yin_C_A2352_v1.md#the-height-and-the-infimum).
For each permutation action of \(J\) extend it to \(U\) by projection.
Its twist commutes with \(\sigma\), so invariance under all such twists persists on averaging successive pullbacks.
A cluster point of the Cesàro averages is a height fixed under these twists and under \(\sigma\).
Indeed the space of heights is compact convex by C676, pullback is continuous for pointwise convergence, and the difference of each coordinate of an average and its pullback tends to zero by boundedness of that coordinate.
Use this height in computing \(j_D^U\).
For scalar metrics the minimum on \(U\) is the rational one by [C1286 (2)–(3)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) for the trivial subgroup.
Both hypotheses there hold since \(U\) is torsion-free.

First assume that \(D^{-1}\) is a Fourier polynomial supported on \(F\).
Put \(H=\langle F\rangle\), \(m=|X|\), and let \(u_x\) be the infinite cyclic lamp at \(x\).
At a differentiability point of \(j_D^U\) the minimizing projection \(P\) has Fourier support in
\[
                            J_X=\{g\in J:g X=X\}.
\]
In fact \(\sigma\) preserves the objective on every trial since \(D\) is fixed.
It thus sends a minimizing sequence to another, so \(\sigma(P)=P\) by uniqueness of the rank limit.
The intersection of the images of all powers of \(\sigma\) is \(J\) on group labels.
All other Fourier coefficients vanish.
Also the product of the lamps \(u_x\) over \(X\) commutes with \(D\), since \(H\) permutes \(X\).
Conjugation by this product preserves the height by C676 and fixes \(P\) by uniqueness.
A \(g\in J\) moving \(X\) as a set has distinct conjugates by every integer power, by the nonzero difference of the two indicator functions in the free abelian lamp group.
This excludes \(g\) from the support.

### The zero minimum test

Use the twist \(\Delta(g)=g\otimes\pi_X(g)\) on \(H\), with \(\pi_X\) the permutation representation on \(X\).
This is the regular amplification up to permutation on each group fiber as in C2352.
Put \(D_*=\Delta D\).
On every copy \(x\) the diagonal block of \(D_*^{-1}\) is \(C^{-1}\) since no nonidentity label in \(F\) fixes \(x\).
Suppose \(b_C(t)=0\) and take \(v>t\).
Projection \(\pi_x\) to copy \(x\) contracts from the metric \(D_*\) to \(C\), since \(C^{1/2}\pi_xD_*^{-1/2}\) is a coisometry.
The [weighted height inequality](Yin_C_A0730_v1.md#changing-the-inner-product), valid for general metrics by [C1286](Yin_C_A1286_v1.md#locating-a-minimizing-projection), gives on every trial \(W\) over \(U\)
\[
   F_{D_*,v}(W)\ge F_{D_*,v}(W\cap\ker\pi_x)+F_{C,v}(\pi_x W)
                 \ge j_{D_*}^U(v)+(v-t)d(\pi_xW).
\]
Here zero padding preserves the height.
On a minimizing sequence all these image dimensions tend to zero.
Their sum bounds the domain dimension, so nonnegative heights and the lower metric bound give \(j_{D_*}^U(v)=0\).

To go back to \(D\) we use the Vandermonde change of coordinates of [C704 (5)–(7)](Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements), now to control a compressed logarithm.
With the identity on the original coordinates suppressed, let
\[
      V_{x,i}=u_x^i\quad(x\in X,\ 0\le i<m).
\]
Then \(\Delta(g)V=Vg^{\oplus m}\) for \(g\in H\), because \(g u_y g^{-1}=u_{gy}\).
By linearity this intertwines the inverse forms, hence also the square roots by functional calculus.
Thus \(D_*^{1/2} V (D^{-1/2})^{\oplus m}=V\).
The matrix \(V\) is integral and injective with dense range and has logarithm zero by the product of differences on the lamp torus.
Each ratio of distinct lamp coordinates is Haar on the circle, and each factor has integrable logarithm of modulus with integral zero as in [C704](Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements).

Take \(v>t\) also a differentiability point for \(j_D^U\) and a minimizing sequence \(W_a\) there.
For \(Z_a=D^{1/2} W_a\), the same weighted inequality on the integral \(V\) gives
\[
      0\le F_{D_*,v}(V W_a^{\oplus m})
          \le m F_{D,v}(W_a)+2\mathcal P(V P_{Z_a}^{\oplus m}).     \tag{4}
\]
Let \(Z=D^{1/2}\operatorname{ran}P\).
The projections onto \(Z_a\) converge in rank to \(P_Z\), since an invertible linear change preserves dimensions of images and intersections.
The upper limit of the logarithm on the right of (4) is at most \(\mathcal P(VP_Z^{\oplus m})\).
Indeed the positive singular distributions converge weakly after removing the zero atoms, since the norms are bounded, the projections converge in rank and \(V\) is injective, so the kernel dimensions converge too.
Use bounded continuous lower truncations of the logarithm and then decrease the cutoff to zero.

This last compressed logarithm is zero.
Since \(H\le J_X\), both \(D\) and \(P\) are over \(M_{J_X}\), so the same holds for \(P_Z\) by taking the range of \(D^{1/2}P\).
The entries of \(V^*V\) are sums \(\sum_x u_x^{j-i}\), invariant under permutation of the sites by \(J_X\).
Thus \(P_Z^{\oplus m}\) commutes with \(V^*V\).
The group trace of a product of an entry over \(J_X\) and a lamp algebra entry factors, since these subgroups have trivial intersection.
Apply this first with bounded truncations of \(\log(V^*V)\), then use integrability from the torus determinant.
It gives
\[
       2\mathcal P(VP_Z^{\oplus m})
          =d(Z)\,\mathrm t\log(V_{\rm copies}^* V_{\rm copies})=0,
\]
where \(V_{\rm copies}\) has just the \(m\) copy indices and the logarithm is taken by spectral integration.
It follows from (4) that \(j_D^U(v)=0\).
Continuity gives \(j_D^U(t)=0\).
This use of the ambient minimizer before restricting the height is essential.
We used the support conclusion only on the limit, without any restriction on the Fourier supports of the approximating trials.

Restrict this height to \(J\).
It has the required twist invariance, and the zero minimum persists since every trial from \(J\) is still available over \(U\) with the same objective.
A finite list of tests uses the union of the supports, so the restricted height works simultaneously on all tests in that list.
For each fixed test the desired inequalities on all trials are closed in the space of heights.
Compactness in C676 gives a single height for all polynomial inverse tests.
For arbitrary \(D^{-1}\), take real selfadjoint Fourier polynomials converging in trace square norm with common positive lower and upper bounds.
One can clip arbitrary selfadjoint approximants to the original spectral interval and approximate the clipping function on each approximant's spectrum by a real polynomial with vanishing uniform error.
Clipping does not increase square distance to the original matrix by the trace pairing with the positive and negative excesses.
The resulting scalar inverse expectations converge in norm, and the metrics and their compression logarithms on each fixed trial converge by uniform polynomial approximation on a common positive interval.
For \(b_C(t)=0\) the same zero minimum holds on the approximating scalar metrics at \(t+\epsilon\) eventually, since they dominate \(e^{-\epsilon}C\).
Pass to the limit on each trial and let \(\epsilon\) decrease to zero.
This proves the first implication of (2).

### What every finite restriction sees

Use this single height on \(J\).
Take any finite nonempty \(E\subset N\) and put
\[
             B_E=\operatorname{col}_{x\in E}(x^{-1}I_n),
             \qquad R_E=E_1(B_E R B_E^*) .
\]
This is the ordinary compression of \(R\) to \(E\), since the coefficient tested in position \(x,y\) is the one at \(x y^{-1}\).
We claim
\[
             B_E\operatorname{im}P_t^J(D)
                  \ \subseteq\ V_E(t)\otimes\ell^2(J),                \tag{5}
\]
where \(V_E(t)\) is the scalar rational minimizer in [C2521 (1)](Yin_C_A2521_v1.md#statement) for \(R_E^{-1}\).
Use a differentiability point of \(j_D^J\) and avoid the breakpoints of these finite problems for all \(E\).
There are countably many \(E\)'s.
Each minimum has only finitely many slopes, and on an open interval with one slope the largest minimizer remains unchanged by the nesting.
In particular \(S=V_E(t)\) minimizes also at \(t-\delta\) for some \(\delta>0\).

If \(S\) is proper, take a unimodular basis starting with a basis of \(S\cap\mathbb Z^{n|E|}\), possible since this lattice is primitive.
Let \(\Lambda\) be the quotient map to the remaining coordinates in this basis.
The ordinary rational minimum for the metric
\[
                           C'=(\Lambda R_E\Lambda^*)^{-1}
\]
is zero at \(t-\delta\).
Indeed the inverse image of a rational subspace of the quotient has lattice basis obtained by adjoining integral lifts of its lattice basis to the basis of \(S\).
Its Gram determinant splits by the Schur complement into the determinant for the basis of \(S\) and the quotient determinant for \(C'\).
The dimension terms add as well.

Set \(B=\Lambda B_E\) and \(D'=(B R B^*+\epsilon I)^{-1}\) over \(M_N\).
The positive term \(\epsilon I\) allows any kernel of \(B^*\).
For sufficiently small \(\epsilon>0\), \((E_1(D'^{-1}))^{-1}\ge e^{-\delta/2} C'\), so its scalar minimum is zero at \(t-\delta/2\).
By the first assertion of (2) we have \(j_{D'}^J(t-\delta/2)=0\).
The map \(B\) is integral and contractive from \(D\) to \(D'\) since \(B R B^*\le D'^{-1}\).
The weighted height inequality now gives
\[
       F_{D,t}(W)\ge F_{D,t}(W\cap\ker B)+F_{D',t}(BW)
                    \ge j_D^J(t)+(\delta/2)d(BW).
\]
On a minimizing sequence the image dimensions tend to zero.
The limiting projection therefore has range in \(\ker B\), since the rank difference bounds the change of image dimensions and the limiting projection difference tends to zero in rank.
This proves (5), which is automatic for \(S\) full.

For \(z\) in this range, the column of its values at \(xg\), \(x\in E\), is the column of values of \(B_E z\) at \(g\).
By (5) these values lie in \(V_E(t)\) for every \(g\in J\).
The restrictions on all finite subsets of each right coset \(N g\) thus hold together.
This proves the second assertion of (2), even without a Fourier support assertion for the projection on the left.

### The logarithm comparison

Use the Schur identity on orthogonal complements in [C2421 (6)](Yin_C_A2421_v1.md#subspaces-quotients-and-complements).
In particular \(\ell_W(D)=\ell D+\ell_{W^\perp}(R)\) by bounded elimination on the two corners, without an integral rank hypothesis.
The height is invariant under complementation, so
\[
  \ell D+\int_0^L d(P_t^J(D))\,dt
          =\ell D-j_D^J(0)=-j_R^J(0)\ge -j_{R'}^A(0)
          =-\ell R'+\int_0^L d(\Pi_t^A(R'))\,dt .
\]
The integrals use [C2352 (4)](Yin_C_A2352_v1.md#statement) and [C2521 (8)](Yin_C_A2521_v1.md#agreement-on-a-torsion-free-abelian-group).
For the inequality test \(j_R^J(0)\) on the subspaces over the fraction field of \(A\).
Their height agrees by C1286 (1).
The compressed logarithm can only increase on replacing \(R\) by \(E_A R\), by applying \(\log x\le x-1\) to the compression conjugated by the inverse square root of its expectation in the corner.
Its trace then equals the corner dimension, and the logarithm is the difference of the two logarithms by bounded multiplicativity.
Increasing to \(R'\) also increases the compressed logarithm.

By (2) and [C2521 (3)](Yin_C_A2521_v1.md#statement), \(P_t^J(D)\le \Pi_t^A(E_A R)\le\Pi_t^A(R')\) almost everywhere.
This remains true on direct sums, and the integrated dimension comparison adds as well.
Subtract the respective integrated dimensions in the kernel of \(T\), which increase under this inclusion, to obtain (3).

### Obtaining the finite actions

One way to verify (1) is to find, for every \(F\), a group \(B\) and a homomorphism
\[
             \rho:J\longrightarrow B,\qquad
             D\big(J\times(\mathbb Z\wr B)\big),                     \tag{6}
\]
such that \(\rho(\langle F\rangle)\) is finite and \(\rho(g)\ne 1\) for each \(g\in F\setminus\{1\}\).
The wreath product uses the regular left action and finitely supported lamps.
Take \(Y=B\) with the action through \(\rho\), and \(X=\rho(\langle F\rangle)\).
The group \(U\) embeds by \((f,g)\mapsto(g,(f,\rho(g)))\), so has the sign by restriction.
We require no extension of the finite action to all of \(J\) on that set.
If \(B\) has an element of infinite order one could also use right translation by this element on the lamps in place of doubling.
It commutes with the left action, and every nonempty finite lamp support has infinite orbit, so invariance of the projection excludes those coefficients by square summability.

Take \(J=K=F(Q)\rtimes P_0\) with \(P_0\) acting on the free basis \(X_q\) by left translation through \(\pi:P_0\to Q\), as in [C700 (6)–(8)](Yin_C_A0700_v1.md#a-centralizing-letter-and-two-descriptions-of-its-group).
Use an instance from the actual [diagonal choice in C700](Yin_C_A0700_v1.md#the-diagonal-choice), with a nonhalting index for the nonsofic example.
The list tested there starts with **both** \(Q\) and \(K\) and includes all finite direct products with repetitions and all iterated restricted wreath products with cyclic lamps on the left.
In particular it gives (6) for each \(B\) obtained from \(Q\) by finitely many operations \(B_0\mapsto C_2\wr B_0\), where \(C_2\) has order two.
By [C700 (9)–(12)](Yin_C_A0700_v1.md#the-two-common-kernels-of-the-lift), at a nonhalting index a free subgroup of countably infinite rank in \(F(Q)\) is killed in every sofic image of \(J\).

Here is why those particular \(B\)'s suffice in (6).
In fact take any finite set in \(F(Q)\).
Write \(q_1,\ldots,q_a\) for distinct indices of the basis letters needed.
Their free group maps to a finite 2-group \(P\) retaining all the specified nonidentity words.
Use the [Magnus expansion in positive characteristic of C744 v2](Yin_C_A0744_v2.md#separated-powers) over \(\mathbb F_2\) and truncate above a degree retaining each difference from the identity.
The units with constant term one in the truncated free associative algebra form a finite group of order a power of two.
Write \(p_i\) for the prescribed image of \(X_{q_i}\), and take \(P\) generated by them.

Induct on the order of \(P\).
Keep the standard copy of \(Q\) at the top of each tower, and the natural projection to \(Q\).
We seek \(b\in\ker(B\to Q)\) such that the elements \(k_i=q_i b q_i^{-1}\) generate a finite subgroup with a homomorphism taking \(k_i\) to \(p_i\).
This gives the required \(\rho\) by mapping \(P_0\) through \(\pi\) to \(Q\) and mapping every \(X_q\) to \(q b q^{-1}\).
These assignments respect the semidirect product action and require no surjectivity of \(\pi|_{P_0}\).

For \(P=1\) use \(B=Q,b=1\).
Otherwise take a central subgroup of order two.
Indeed noncentral conjugacy classes have even size by the orbit formula, so the center has even order and a suitable power of a nonidentity central element has order two.
Use induction for \(P/C_2\), writing \(B_0,b_0\) for the output and \(L=\langle q_i b_0 q_i^{-1}\rangle\) with surjection \(\phi:L\to P/C_2\).
Use the section construction of [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) for \(P\).
Explicitly choose a section \(s\) with \(s(1)=1\) and let
\[
            f_p(z)=s(z)^{-1}p\,s(\bar p^{-1}z)\in C_2
             \qquad (z\in P/C_2).
\]
Then \(p\mapsto(f_p,\bar p)\) embeds \(P\) in \(C_2\wr(P/C_2)\), since \(f_{pp'}(z)=f_p(z)f_{p'}(\bar p^{-1}z)\) and a kernel element is read at \(z=1\).
In \(B=C_2\wr B_0\) choose \(b=(f,b_0)\), prescribing
\[
                 f(q_i^{-1}l)=f_{p_i}(\phi(l)),\qquad l\in L,
\]
and identity elsewhere.
The sets \(q_i^{-1}L\) are disjoint by projection to \(Q\), and finite.
The new \(k_i\)'s lie in a finite subgroup, since their top entries belong to \(L\) and the union of the \(L\)-translates of their lamp supports is finite.
Restriction of their lamps to the invariant set \(L\) is a homomorphism on this subgroup retaining the top entries.
On \(k_i\) the resulting lamp is \(f_{p_i}\circ\phi\).
Lamps factoring through \(\phi\) are preserved by the left action of \(L\).
Descending these lamps and applying \(\phi\) on the top gives a homomorphism taking \(k_i\) to \((f_{p_i},\bar p_i)\).
The section embedding proves the induction and (6) for the chosen test.

For a finite product of the selected \(J\)'s apply the construction on the coordinate projections of the finite test and take the product homomorphism into the product of the corresponding \(B\)'s.
The image of the generated subgroup is still finite, and every nonidentity test is detected in some coordinate.
The list in C700 includes the whole required direct product with one wreath product over this product of \(B\)'s.
Thus the argument applies simultaneously to all these examples, using the same diagonal choice.

### Scope

The use of lamps is related to the modular rank tests of C704.
Here we require an estimate for the actual logarithm on the minimizing space in order to pass from the enlarged coordinates back to the original ones.
The comparison works without the small widths of [C2421](Yin_C_A2421_v1.md#statement) and requires no rank denominator.
Neither residual finiteness of \(N\) nor the sign on \(J\) alone supplies the additional sign test in this proof.
We give no implication from those weaker hypotheses to (1).

On 30 December 2026 UTC I checked the local work on permutation twists, lamp coordinates, heights and graph products, including the scope of the [KM16 overview](../audits/literature/KM16/readme.md).
The public ACME topic search on that date supplied no further project.
Searches for the determinant and Vandermonde comparisons for permutational wreath products and finite coset approximations returned material on determinants over free groups and on approximation.
I used no external theorem from those searches.

## Current assessment

[Selected decision](#decision-reviewed-lamp-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:05 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single height in all sizes, (1)–(3), the optional support, the homomorphism test (6) and products of the chosen examples. |
| argument | [Argument](#argument) | The lamp action and its height, (4) on the limiting projection, compactness, finite restrictions (5), integration, and the induction for finite actions. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Restriction and invariance of heights and compactness for simultaneous selection. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Finite permutation invariance, uniqueness in rank, traces, and the optional Fourier support conclusion. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Scalar minimum on the torsion-free lamp group, weighted inequality, and uniqueness on each abelian subgroup. |
| dependency | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Weighted change of inner product for the integral maps. |
| dependency | [C704](Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons) | Vandermonde intertwining and the zero circle logarithm of a lamp difference. |
| dependency | [C2521](Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Finite rational conditions, monotonicity, subgroup inclusion and identification (8). |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Schur calculation only in (6), without using the small-width hypotheses. |
| dependency | [C700](Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Free group action, invisible subgroup, tested list and diagonal choice including all required products and wreath operations. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Separated powers via the expansion over the two-element field. |
| support | [C555](Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) | Section construction for an extension by a central subgroup, also verified here. |
| support | [C2519 v2](Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Earlier graph comparison motivating the height test. |

### Decision reviewed-lamp-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:12 |
| status | proved |
| reason | The review checks the Vandermonde logarithm on the minimizing projection, simultaneous choice of the height, all finite restrictions and the use of one diagonal choice for the product examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single height in all sizes, (1)–(3), the optional support, the homomorphism test (6) and products of the chosen examples. |
| argument | [Argument](#argument) | The lamp action and its height, (4) on the limiting projection, compactness, finite restrictions (5), integration, and the induction for finite actions. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Restriction and invariance of heights and compactness for simultaneous selection. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Finite permutation invariance, uniqueness in rank, traces, and the optional Fourier support conclusion. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Scalar minimum on the torsion-free lamp group, weighted inequality, and uniqueness on each abelian subgroup. |
| dependency | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Weighted change of inner product for the integral maps. |
| dependency | [C704](Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons) | Vandermonde intertwining and the zero circle logarithm of a lamp difference. |
| dependency | [C2521](Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Finite rational conditions, monotonicity, subgroup inclusion and identification (8). |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Schur calculation only in (6), without using the small-width hypotheses. |
| dependency | [C700](Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Free group action, invisible subgroup, tested list and diagonal choice including all required products and wreath operations. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Separated powers via the expansion over the two-element field. |
| support | [C555](Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) | Section construction for an extension by a central subgroup, also verified here. |
| support | [C2519 v2](Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Earlier graph comparison motivating the height test. |
| review | [R2498](../audits/reviews/Yin_R_A2498_v1.md#finding) | Independent review of (1)–(6), including all quantifiers and direct dependencies as used. |
