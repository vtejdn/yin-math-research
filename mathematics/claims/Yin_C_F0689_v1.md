---
author: Yin
---

# A power loss for separate identity prescriptions on repeated types

<a id="statement"></a>
<a id="scope"></a>
## A lower bound on the actual cost

In [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the second assertion of [the quantitative prescription](Yin_C_F0675_v1.md#statement).
Even for a single matrix unit repeated on every copy of a selected nonconstant type \(a\), the single-copy defect to the first power does not suffice.

More precisely, take any integers \(r,s\ge2\) and a fixed \(\kappa>0\).
There is a fixed three-group pencil with \(r\) copies of \(a\) and \(s\) copies of its distinct signed transpose partner \(c\), both of single-copy order one.
It has a freely injective denominator singular at every odd size.
There are [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) satisfying (L-off), (D-trunc) with centered strict upper entries of second absolute moment \(1/n\).
Take any coupling across sizes and fix \(0<\alpha\le 1/1000\) in the [single-copy test (1)](Yin_C_F0674_v1.md#statement).
With the representatives below, almost surely eventually
\[
                        d=d_{n,\alpha}(z)=t_n=e^{-\kappa n} .          \tag{1}
\]
The minimum is taken over all eligible signings with first type \(a\), using the whole opposite flag.
It stays the same on including \(c\) as a first type.

For any sufficiently large fixed number \(b\) of axes use the [two orientations of the identity drive](Yin_C_F0643_v1.md#prescription) on an actual bordered inverse and its ordinary transpose.
Write \(X_i^\pm y\) for the respective site matrices on the same complex axis parameter \(y\in\mathbb C^b\).
Use \(P_a\) for the pure matrix unit on every \(a\)-copy, zero everywhere else.
There are allowed lists such that, at **every** ordinary site \(i\), the prescription
\[
                      X_i^+ y=\lambda P_a,\qquad X_i^- y=0             \tag{2}
\]
requires
\[
                       \|y\|\ \ge\ c_{r,s}|\lambda|\,
                                          t_n^{-(r+s-1)} .             \tag{3}
\]
The conclusion holds on a fixed compact set of levels of positive area, uniformly in the level, with the usual finite exclusions.
It allows any complex \(\lambda\).
One can use coordinate sources or [actual groups of edge increments](Yin_C_F0664_v1.md#axes).
The bound persists up to fixed factors under the [common unit changes](#coordinates) on compact regular regions.
There are no extra leaf rows or homogeneous constraints needed for the obstruction.

In particular the linear target \(\lambda=d\) requires cost at least \(c_{r,s}e^{(r+s-2)\kappa n}\).
For this example any estimate at cost \(e^{o(n)}\) using \(\lambda=d^L\) requires \(L\ge r+s-1\).
This lower bound concerns (2) with the full other orientation zero and all off-diagonal entries of the requested unit fixed.
It does not assert optimality of the larger exponent in the quantitative prescription.

<a id="argument"></a>
<a id="realization"></a>
## A realization with a singular denominator

Let \(J_k\) have ones on the first superdiagonal of a \(k\)-square matrix and zeros elsewhere.
Use selfadjoint letters \(x,v\), output order \(m=r+s+1\), denominator order one, and
\[
 \begin{split}
      D(x,v)&=(x I_r+J_r)\oplus(-x I_s+J_s)\oplus 0,\\
      Q(x,v)&=v,\qquad C=e_m,\qquad B=e_m^{\mathsf T}.
 \end{split}
\]
Thus the numerator \(M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix}\) is the direct sum of the two Jordan pencils and \(\begin{pmatrix}-z&1\\1&v\end{pmatrix}\).
At the free standard semicirculars the denominator is injective by the semicircle law.
At size \(n\), let \(H,Y\) be independent Hermitian matrices with zero diagonals, with all strict upper entries independent and equal to \(\mathrm i/\sqrt n\) times uniform independent signs.
Take
\[
                        W=H+t_n I_n,\qquad (x,v)=(W,Y).
\]
In particular \(H^{\mathsf T}=-H,\ Y^{\mathsf T}=-Y\).
The strict upper laws have the required centering and variances, and their bounded scaled magnitudes give (L-off).
The deterministic diagonals give (D-trunc).

Every even principal submatrix of \(Y\) is invertible.
Indeed after removal of the scalar factor its reduction modulo two is identity plus the all-ones matrix.
The latter summand squares to zero in even order over the two-element field.
Thus the integer determinant is odd.
At odd order skew symmetry forces singularity, and the even principal minors give nullity one.
The actual output is
\[
       R=(I_r\otimes W+J_r\otimes I_n)
               \oplus(-I_s\otimes W+J_s\otimes I_n)\oplus(-Y^\dagger).
\]
It has real spectrum by triangularity and Hermitian symmetry of the diagonal blocks \(W,-W,-Y^\dagger\).

Use the [unbordered physical pencil and the transverse border](Yin_C_F0621_v1.md#border) of order \(D_*=m+3\) in channels, with diagonal groups \(Q^*,M_z,Q^*\).
At odd sizes use independent full circular Gaussian columns of entry variance \(1/n\), independent of the arrays, in the rank-one border and at even sizes use the empty border.
Transversality holds almost surely at every size by the nondegenerate Gaussian components on the one-dimensional kernels.
The bordered inverse \(G_z\) therefore exists for every nonreal \(z\).
The two Jordan pencils in the middle are direct summands even after the border is inserted, since both links to the outside groups act only on the denominator coordinate and the border acts between those outside groups.
The last output uses the actual pseudoinverse of the singular denominator.

Take for example the disk \(|z-2\mathrm i|\le1/4\), shrinking to a closed subdisk of positive area when needed for fixed regular exclusions.
The two repeated scalar types are
\[
                      a=x-z,\qquad c=-x-z .
\]
They are strict, nonconstant and inequivalent by the ratios of the drift to the noise coefficient.
They satisfy the [paired convention (S2)](Yin_C_F0653_v1.md#signed) with \(\sigma_x=-1,\ \tau_a=1\).
The other middle block reduces by the first scalar pivot to \(-z\) and \(v+1/z\), with a noiseless constant type at the first pivot.
The other groups have only the letter \(v\).
Consequently no further opposite type can match a signing of \(a\) or \(c\).

<a id="defect"></a>
## Both signings and the prescribed gauges

For either scalar type the equation on its nonzero noise in the [defect definition](Yin_C_F0674_v1.md#statement) forces the two comparison scalars to coincide.
Their common modulus has minimum \(1/2\), achieved at \(1/2\).
Consequently the defect for signing \(\sigma\), before clipping at one, is
\[
           \tfrac12 s^\downarrow_{\lfloor\alpha n\rfloor+1}
                             (\sigma\overline{\widehat W}-\widehat W).
\]
The sign \(-1\) matches the partner and \(+1\) matches the same type.
Both must be tested.

For the negative sign the first minimum is zero since \(n\mathbb E W_{il}^2=-1\) for \(i\ne l\).
Every minimizing phase list is constant since each summand is nonnegative and equality holds on every pair.
The first gauge is therefore scalar times a diagonal sign matrix.
For the [second gauge](Yin_C_F0584_v1.md#phase) every weighted edge phase is exactly one, since all nonzero differences are purely imaginary.
On any pairs excluded from the [direction test](Yin_C_F0584_v1.md#switch) the prescribed phase is one too.
The \(0.99\) quantile has minimum zero, and all the coordinate median lists used to form the squares of the second gauge are identical, including the prescribed diagonal entries.
In fact more than half of the optimizing phases coincide, by taking a row with at least \(0.99n\) exact agreements.
The second gauge too is scalar times signs.
Hence \(-\overline{\widehat W}-\widehat W=-2t_n I_n\), giving exactly \(t_n\).

For the positive sign it suffices to bound the singular count under **every** diagonal unitary \(U=\operatorname{diag}(u_i)\).
Write \(F=\overline{UWU^*}-UWU^*\).
Its diagonal is zero and
\[
         \|F\|_{\rm HS}^2
             =\frac4n\sum_{i\ne l}\big(\operatorname{Re}(u_i\bar u_l)\big)^2
             =2n-4+\frac2n\left|\sum_i u_i^2\right|^2 .
\]
Also \(\|F\|\le2\|H\|\le20\) eventually almost surely.
For the last inequality, for any fixed unit vector \(w\in\mathbb C^n\) the real form \(w^* H w\) is a sum of independent signs with squared coefficients summing to at most \(2/n\), since they are \(-2\operatorname{Im}(\bar w_i w_l)/\sqrt n\) on \(i<l\).
Using \(\cosh u\le e^{u^2/2}\) in exponential Markov gives \(\mathbb P\{|w^* H w|\ge5\}\le2e^{-25n/4}\).
A \(1/4\)-net of the complex unit sphere has cardinality at most \(9^{2n}\) by packing, giving a summable bound.
Approximating a maximizing vector by the net loses at most \(\|H\|/2\), as claimed.

If \(k\) singular values of \(F\) exceed one, then \(2n-4\le n+399k\).
This implies \(k>\lfloor\alpha n\rfloor\) for the indicated fixed range of \(\alpha\) and large sizes.
The positive signing contributes at least \(1/2\).
This proves (1), including arbitrary tie choices for the positive gauge.
The reversed test has the same bounds by transposition and the conjugate gauges.
Even including the other nonconstant type \(v+1/z\) in the minimum would give (1).
Only its positive signing is eligible, and the same norm and squared magnitude estimates apply with \(Y\) in place of \(H\).
Here one selects nonconstant types, leaving the noisy constant outer types unselected.

<a id="units"></a>
## The requested unit belongs to the selected ideal

Write \(A\) for the raw unbordered tuple, with \(A_x\) the coefficient of \(x\).
Use the scalar substitution \(U=A(0,1)\), invertible for the levels under consideration.
In the [normalized input algebra](Yin_C_F0643_v1.md#actions) the element
\[
           L=U^{-1}A_x
             =(J_r-z I_r)^{-1}
                  \oplus -(J_s-z I_s)^{-1}\oplus 0
\]
is displayed with the Jordan blocks first.
On the remaining coordinates \(A_x=0\).
The generalized eigenspaces for \(-1/z,\ 1/z,\ 0\) are the respective summands.
In particular the first two extensions are nonsplit, since each displayed inverse has a nonzero coefficient at its first superdiagonal and a single Jordan chain.
Indeed subtracting its constant term gives \(J_k\) times an invertible polynomial in \(J_k\), with nilpotence index \(k\).
A splitting of that repeated scalar type would make the normalized operator scalar there.

By the [polynomial selector construction](Yin_C_F0628_v1.md#units), the projection \(P_a\) is a polynomial in \(L\) with zero constant term.
It belongs to every power of the noise ideal by idempotence.
It is central in the normalized input algebra \(\mathscr R\) since every coefficient and the substitution preserve the displayed direct sum.
Thus \(\mathscr I_a=P_a\mathscr R\) is a two-sided idempotent ideal in the stable power.
It acts on just type \(a\).
On its range the inverse of \(L\) is a polynomial in \(L\), by the characteristic polynomial there.
Consequently \(P_a U\in\mathscr I_a\), since \(A_x\) is identity on the first block.
This gives \(P_a=(P_a U)U^{-1}\) in [the selected output-to-input target space](Yin_C_F0643_v1.md#fewer).
The corresponding constructions on the second orientation are obtained by transposing the coefficient blocks.

These coordinates already give the pure common units on the two repeated types for the linked orientation pair.
Indeed use \(N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\) with \(\sigma_x=-1\), taking either sign on \(v\).
At the same scalar substitution the normalized \(x\) coefficient now has generalized eigenspace at \(-1/z\) equal to the plus \(a\) and minus \(c\) copies together.
The \(x\) coefficient itself is identity there.
The polynomial argument just given puts \(P_a\oplus P_c\) in the combined output-to-input space and the same selector in both normalized algebras.
On the opposite class use that the \(x\) coefficient is minus identity and reverse the scalar sign in the inverse calculation.
This gives the [pure pair maps (S4)](Yin_C_F0653_v1.md#signed) on these classes.
No independent action on a single Jordan coordinate is being requested.

<a id="drives"></a>
## The two actual lists

Use the [ordinary sites, available supports and Gaussian ranges](Yin_C_F0631_v1.md#gaussian) with the fixed Gaussian pools of the border.
Take any fixed \(b\ge4D_*^2\).
Let \(F\) have columns \(f_1,\ldots,f_b\in\mathbb C^n\) supported on a bounded number of available sites.
For a first choice take distinct coordinate vectors there, so \(F\) has norm and least stretch one.
Use \(F\) as scalar forces on the first side and \(\gamma F\) on the other with \(\gamma=1\).
More generally take \(|\gamma|=1\), \(\|F\|\le1\) and least stretch at least \(n^{-C}\).
For site extraction \(\pi_i\) on all \(D_*\) channels and \(u=Fy\), the maps are
\[
              X_i^+ y=\pi_i G_z (u\otimes I_{D_*}),\qquad
              X_i^- y=\pi_i G_z^{\mathsf T}
                                         (\gamma u\otimes I_{D_*}),   \tag{4}
\]
in site order.
Here \(G_z\) denotes the **full** bordered inverse.
These give the [identity source equations](Yin_C_F0631_v1.md#statement) on the ordinary sites.
Indeed restricting the physical equations contributes ordinary omitted columns on both sides, and the border contributes columns of the first Gaussian list and conjugates from the second in the respective equations.
No other forcing or missing sites are needed.

For the marked letter \(x\) the two candidates on every strict upper pair may be opposite signs, with the first sign uniform and the mark independent.
This preserves the original law for every mark probability.
The directed candidate differences are purely imaginary of modulus \(2/\sqrt n\).
For a group of distinct edge changes at a primary center take the reverse differences on its leaves for \(f_j\), with the prescribed real coefficients \(1,-1\).
Use disjoint nonempty groups of bounded size.
Then \(\|F\|\le1\) eventually and its least stretch is at least \(2/\sqrt n\).
The directed lists give \(\gamma=-1\), or \(\gamma=1\) when the sign \(\sigma_x\) is included in the second drive as in [the signed identity directions](Yin_C_F0664_v1.md#axes).
In either case (4) applies.
The proof of (3) will hold for every such choice whenever available and for every member obtained by changing signs of the entries.
Only (1) needs the almost-sure norm estimate.
In particular the argument does not require a support to be chosen after inspecting the responses.

<a id="jets"></a>
## A multiple zero imposed by the opposite orientation

Fix a site and a level, abbreviate \(t=t_n\), and set
\[
       w_0=z-t,\qquad w_1=z+t,\qquad
             R(w)=(H-w I_n)^{-1},\qquad
                 f(w)=e_i^{\mathsf T}R(w)u .
\]
Here \(R(w)\) denotes the resolvent of \(H\).
Both \(R(w_0)\) and \(R(w_1)\) have norm at most one by Hermitian symmetry and \(\operatorname{Im} z\ge1\).
The plus \(a\) block of (4) and the minus \(c\) block of (4) are respectively
\[
 \begin{aligned}
           &\sum_{k=0}^{r-1}(-J_r)^k
                                \frac{f^{(k)}(w_0)}{k!},\\
           &\gamma\sum_{k=0}^{s-1}(-J_s^{\mathsf T})^k
                                \frac{f^{(k)}(w_1)}{k!}.
 \end{aligned}                                                      \tag{5}
\]
In fact the scalar pencils there are \(W-z I_n=H-w_0 I_n\) and \(-W^{\mathsf T}-z I_n=H-w_1 I_n\).
The transpose does not conjugate \(z\).
Expand the inverse by the finite geometric series in the nilpotent superdiagonal or subdiagonal and use \(f^{(k)}(w)/k!=e_i^{\mathsf T}R(w)^{k+1}u\).
Thus the zero second target forces \(f^{(k)}(w_1)=0\) for \(0\le k<s\).

Write \(a_k=f^{(k)}(w_0)/k!\).
The plus target in the displayed coordinates requires \(a_0=\lambda,\ a_k=0\) for \(1\le k<r\).
We give the estimate allowing nonzero higher coefficients for use under changes of basis.
The resolvent identity iterated \(s\) times and the zero conditions at \(w_1\) give the exact formula
\[
                  g(w)=\frac{f(w)}{(w-w_1)^s}
                        =e_i^{\mathsf T} R(w_1)^s R(w)u .
\]
Indeed the omitted polynomial consists of the terms \((w-w_1)^k f^{(k)}(w_1)/k!\) for \(0\le k<s\).
Hence \(|g^{(r-1)}(w_0)/(r-1)!|\le\|u\|\).
Taking the same coefficient in the product \(f(w)(w-w_1)^{-s}\) gives
\[
 \left|
   \sum_{k=0}^{r-1}(-1)^{r-1-k}
       \binom{s+r-2-k}{r-1-k}
           (w_0-w_1)^{-(s+r-1-k)}a_k
 \right|\le \|u\| .                                                  \tag{6}
\]
In particular
\[
    \binom{s+r-2}{r-1}|a_0|
        \le (2t)^{r+s-1}\|F\|\|y\|
           +\sum_{k=1}^{r-1}\binom{s+r-2-k}{r-1-k}(2t)^k |a_k| .     \tag{7}
\]
For the raw common unit this proves (3) with \(c_{r,s}=2^{1-r-s}\binom{s+r-2}{r-1}\).
The inequality uses only the two indicated blocks of the responses.
It holds deterministically for every Hermitian \(H\) with \(H^{\mathsf T}=-H\).

<a id="coordinates"></a>
## Changes of common units and signs

Consider any channel changes \(A'_j=B_0 A_j V_0\) realizing the strict flag with common representatives and the prescribed pure unit, with \(B_0,V_0\) and their inverses bounded on the chosen regular regions.
Use the induced changes on the full bordered system and the corresponding transpose changes on the opposite system.
This includes the [ordinary common unit bases](Yin_C_F0628_v1.md#units) and the [linked bases](Yin_C_F0653_v1.md#normalization).
The changed first response is \(V_0^{-1}(X_i^+ y)B_0^{-1}\), since the same scalar force is used in each channel.
The second target zero is unchanged on pulling back.
Let \(P'_a\) be the pure unit on all the \(a\)-copies in the new coordinates.
If the changed prescription holds, the original first response equals \(\lambda V_0 P'_a B_0\).
Thus all \(a_k\) have modulus at most \(C|\lambda|\).

We check that the coefficient \(a_0\) cannot be made small by a choice of lifts between copies.
The normalized coefficient for the changed substitution is
\[
           (B_0 U V_0)^{-1} A'_x=V_0^{-1} L V_0 .
\]
Its spectral selector at \(-1/z\) is \(E'=V_0^{-1}P_a V_0\).
In the flag the selector is upper triangular with diagonal one on the \(a\)-copies and zero on the other types.
Consequently
\[
    P_a(X_i^+ y) A_x
           = \lambda\, V_0 E' P'_a A'_x V_0^{-1}.                    \tag{8}
\]
The eigenvalues on the left are \(a_0\) with multiplicity \(r\) and zeros elsewhere, by (5) and the direct summands in the original coordinates.
On the right the nonzero diagonal entries before conjugation are \(\lambda\) times the \(x\) coefficient of the scalar \(a\)-representative when \(\lambda\ne0\).
This coefficient is one for \(x-z\).
If the representative is \(b(z)(x-z)\), the coefficient \(b(z)\) is bounded away from zero on regular compacts.
Indeed its substitution \(-b(z)z\) is a diagonal block of the triangular substitution with bounded inverse.
Thus \(|a_0|\ge c|\lambda|\) whenever the changed prescription holds.
A further similarity within a multiplicity space preserves the eigenvalue comparison.
For a rescaled scalar representative the single-copy test also changes by at most fixed factors, since its unclipped singular values scale by \(|b(z)|\).

In (7) the sum of the higher terms is now at most \(C' t|\lambda|\), which can be absorbed in the left side for large sizes.
This proves the claimed invariance of the obstruction.
If one also uses a common site gauge \(U_0\), take the scalar drives \(U_0 F,\ \gamma\bar U_0 F\) on the conjugated pair.
The responses are multiplied at \(i\) by opposite unit phases and the proof is unchanged.
For a group of increments from a common primary center the gauge introduces just the additional common phase of that center in each orientation.
The axis parameters throughout are the same complex scalars on both sides.

<a id="limit"></a>
## Scope of the obstruction

For example \(r=s=2\) gives a cost at least a constant times \(t_n^{-2}\) for the target of size \(d=t_n\).
No exceptional fraction of sites, vanishing area removal or choice of sufficiently large fixed width can give the proposed subexponential cost.
Additional homogeneous restrictions can only increase the cost.
This disproves the linear replacement for a separate pure repeated target in the quantitative identity prescription.

The obstruction comes from the forced higher coefficients in (5).
If the off-diagonal entries between the copies may be chosen together with the diagonal target, the last sum in (7) need no longer be small.
The example leaves open estimates with such coupled entries, and it gives no counterexample to the [weighted determinant implication](Yin_C_F0667_v1.md#statement) or to convergence of the empirical measures.

## Current assessment

[Selected decision](#decision-power-loss-reviewed)

## Assessment history

### Decision power-loss-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:55 |
| status | open |
| reason | Resolvent derivatives at two nearby levels lead to a proposed lower bound for isolated repeated matrix units. The gauges, cost and coordinate convention await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Power loss](#statement) | Existence of the prescribed realized pencil, full single-copy test and quantitative cost on every ordinary site, including channel changes. |
| argument | [Realization and cost](#argument) | Whole proof, signs, stable action and identity sources, exact jets, transformed targets and limits of the example. |
| support | [Defect](#defect) | Both signings and the lower singular count for arbitrary site gauges. |
| support | [Multiple zero](#jets) | Dependence on the two multiplicities and on an arbitrary target scalar. |
| support | [Coordinates](#coordinates) | Invariance under common unit changes within the prescribed class. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the test in the Moore–Penrose problem. |
| support | [the quantitative prescription](Yin_C_F0675_v1.md#statement) | Existing upper bound with a power of the defect, for comparison. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence and scaling. |
| dependency | [defect definition](Yin_C_F0674_v1.md#statement) | Eligible signings, quantifiers and normalization of the two comparison matrices. |
| dependency | [two orientations of the identity drive](Yin_C_F0643_v1.md#prescription) | Single-copy target repeated on every copy and shared axes. |
| dependency | [the signed identity directions](Yin_C_F0664_v1.md#axes) | Actual grouping of the two orientations on a star. |
| dependency | [unbordered physical pencil and the transverse border](Yin_C_F0621_v1.md#border) | Rank border and transversality for the auxiliary summand. |
| dependency | [pure pair maps (S4)](Yin_C_F0653_v1.md#signed) | Pure middle units in simultaneous coordinates. |
| dependency | [second gauge](Yin_C_F0584_v1.md#phase) | Direction median rule after the first gauge. |
| dependency | [direction test](Yin_C_F0584_v1.md#switch) | Allowed positions and weighted phases in the gauge. |
| dependency | [normalized input algebra](Yin_C_F0643_v1.md#actions) | Normalized algebra under an invertible substitution. |
| dependency | [ordinary common unit bases](Yin_C_F0628_v1.md#units) | Polynomial projection and the common units. |
| dependency | [the selected output-to-input target space](Yin_C_F0643_v1.md#fewer) | Permitted ideal for an individual target. |
| dependency | [ordinary sites, available supports and Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Available sparse sources and Gaussian spans. |
| dependency | [identity source equations](Yin_C_F0631_v1.md#statement) | Two identity lists and orientations. |
| dependency | [linked bases](Yin_C_F0653_v1.md#normalization) | Scope of the triangular coordinate changes. |
| support | [weighted determinant implication](Yin_C_F0667_v1.md#statement) | Scope of the weighted determinant criterion, for comparison. |

### Decision power-loss-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:02 |
| status | proved |
| reason | The independent review verifies the single-copy value in both gauges and the two confluent resolvent expansions. The opposite zero and prescribed higher coefficients force the product of powers in (3), including after common unit changes. The example concerns those exact response matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Power loss](#statement) | Existence of the prescribed realized pencil, full single-copy test and quantitative cost on every ordinary site, including channel changes. |
| argument | [Realization and cost](#argument) | Whole proof, signs, stable action and identity sources, exact jets, transformed targets and limits of the example. |
| support | [Defect](#defect) | Both signings and the lower singular count for arbitrary site gauges. |
| support | [Multiple zero](#jets) | Dependence on the two multiplicities and on an arbitrary target scalar. |
| support | [Coordinates](#coordinates) | Invariance under common unit changes within the prescribed class. |
| support | [the singular problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the test in the Moore–Penrose problem. |
| support | [the quantitative prescription](Yin_C_F0675_v1.md#statement) | Existing upper bound with a power of the defect, for comparison. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence and scaling. |
| dependency | [defect definition](Yin_C_F0674_v1.md#statement) | Eligible signings, quantifiers and normalization of the two comparison matrices. |
| dependency | [two orientations of the identity drive](Yin_C_F0643_v1.md#prescription) | Single-copy target repeated on every copy and shared axes. |
| dependency | [the signed identity directions](Yin_C_F0664_v1.md#axes) | Actual grouping of the two orientations on a star. |
| dependency | [unbordered physical pencil and the transverse border](Yin_C_F0621_v1.md#border) | Rank border and transversality for the auxiliary summand. |
| dependency | [pure pair maps (S4)](Yin_C_F0653_v1.md#signed) | Pure middle units in simultaneous coordinates. |
| dependency | [second gauge](Yin_C_F0584_v1.md#phase) | Direction median rule after the first gauge. |
| dependency | [direction test](Yin_C_F0584_v1.md#switch) | Allowed positions and weighted phases in the gauge. |
| dependency | [normalized input algebra](Yin_C_F0643_v1.md#actions) | Normalized algebra under an invertible substitution. |
| dependency | [ordinary common unit bases](Yin_C_F0628_v1.md#units) | Polynomial projection and the common units. |
| dependency | [the selected output-to-input target space](Yin_C_F0643_v1.md#fewer) | Permitted ideal for an individual target. |
| dependency | [ordinary sites, available supports and Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Available sparse sources and Gaussian spans. |
| dependency | [identity source equations](Yin_C_F0631_v1.md#statement) | Two identity lists and orientations. |
| dependency | [linked bases](Yin_C_F0653_v1.md#normalization) | Scope of the triangular coordinate changes. |
| support | [weighted determinant implication](Yin_C_F0667_v1.md#statement) | Scope of the weighted determinant criterion, for comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0693_v1.md#finding) | Independent review of the power loss for pure repeated units on separate identity drives. |
