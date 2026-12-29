---
author: Yin
---

# Scalar spectra from equation kernels and the ranks lying above traces

On 29 December 2026 UTC I investigated the forgetful comparisons of [A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria) on [S116](../strategies/Yin_S_A0116.md#route).
A rank measures a system of equations on the compact group.
Positive paths give the state and trace measurements.
On a \(C^*\)-algebra there is a further question in passing between the two kinds of measurement.
Which ranks come from traces, and which only dominate such ranks?

## Statement

### Equations on the compact group

Use \(X,\epsilon,\mathscr T,\mathscr L\) as in [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction).
For \(p,n\ge0\), use all arrays of translations \(T_A=(T_{a_{ij}}):X^n\to X^p\), summing the entries in each output coordinate.
Denote by \(\mathcal N_n\) all kernels of these maps with \(n\) inputs.
Take nonnegative real functions \(\rho_n\) on \(\mathcal N_n\) with the following properties.

1. They reverse inclusion, vanish at \(X^n\), have \(\rho_1(\{0\})=1\) and add on Cartesian products.
2. For every array \(T_B:X^n\to X^m\) and \(N\in\mathcal N_m\),
   \[
                   \rho_n(T_B^{-1}N)\le \rho_m(N).
   \]
3. For \(N\in\mathcal N_{n+q}\) and \(M\in\mathcal N_q\) with \(N\subseteq X^n\times M\), put \(N_0=\{x\mid(x,0)\in N\}\).
   Then
   \[
                   \rho_{n+q}(N)\ge\rho_n(N_0)+\rho_q(M).
   \]

These functions, with pointwise topology and order, give exactly the normalized Sylvester matrix rank space \(\mathbb P(\mathcal R)\) of the sections, affinely, by
\[
                        r(A)=\rho_n(\ker T_A).
 \tag{1}
\]
For an arrow \(f:Y\to X\) use the following operation on kernels, with each map acting on every coordinate.
\[
      f^\sharp N=\bigcap_{L\in\mathscr L_Y}((fL)^{\times n})^{-1}N,
       \qquad
       \rho^Y\longmapsto\big(N\mapsto\rho^Y_n(f^\sharp N)\big).
 \tag{2}
\]
This gives a functor from the structured spaces to compact convex sets with continuous affine maps.
It includes the empty rank space and works for all unital ring maps.

### The two scales

Use the compatible spaces and the two types of scalar valuation in [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations).
Here are the forgetful constructions, with the pointwise topologies throughout.

* At scale zero with exact factorization preorders, (1) gives all tracial valuations \(V(A)=r(A)\) and also gives all bilateral valuations by
  \[
       V_{\rm L}(B,C)=r([B\ C])-r(B),\qquad
       V_{\rm R}(B',C')=r\binom{B'}{C'}-r(B').
   \tag{3}
  \]
* On the unital complex \(C^*\) specialization, take the state paths of [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests), equivalently the level \(F_1\) of [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes), giving \(S(\mathcal A)\).
  The paths \(p\) within this set satisfying \(T_a p=L_a p\) for all sections give \(T(\mathcal A)\), the tracial states.
  At scale one with Hermitian-square preorders the former give all bilateral valuations by
  \[
       V_{\rm L}(B,C)=\sum_j \varphi\big(c_j^*(I+BB^*)^{-1}c_j\big),\qquad
       V_{\rm R}(B',C')=V_{\rm L}((B')^*,(C')^*),
    \tag{4}
  \]
  where \(c_j\) are the columns of \(C\).
  The latter give all tracial valuations by
  \[
       V_\tau(A)=\tau_n\big(\log_2(I_n+A^*A)\big),
       \qquad \tau_n=\operatorname{Tr}_n\otimes\tau,\qquad A\in M_{p,n}(\mathcal A)
   \tag{5}
  \]
  with unnormalized matrix trace.

These identifications are natural affine homeomorphisms, for unital ring maps at scale zero and unital \(*\)-homomorphisms at scale one.
At scale one the stabilized multiplier-norm preorders of C1258 v2 give precisely the same comparisons on these \(C^*\)-algebras.
Unital \(2\)-positive maps still act on (4) via states, with limitations described below.
We distinguish the rank order in (1) from pointwise order on the whole of (3).

### When a rank lies above a trace

For a unital \(C^*\)-algebra use the natural affine map
\[
         T(\mathcal A)\longrightarrow\mathbb P(\mathcal A),\qquad
         \tau\longmapsto r_\tau,\qquad
         r_\tau(A)=\lim_{s\to\infty}
                       \frac{V_\tau(sA)}{\log_2(1+s^2)}.
 \tag{6}
\]
For any rank \(r\) on that algebra, write
\[
      J_r(H)=\int_0^{\|H\|} r((H-tI_n)_+)\,dt,\qquad H\in M_n(\mathcal A)_+ ,
 \tag{7}
\]
where the subscript \(+\) on an element denotes its positive part.
We abbreviate \(H-tI_n\) to \(H-t\).
The following are equivalent.

1. There is a tracial state \(\tau\) with \(r_\tau\le r\).
2. The rank \(r\) is connected by a finite chain of pointwise comparable ranks to some \(r_\tau\).
3. For every positive matrix \(H=(h_{ij})\),
   \[
                  J_r(H)=\sum_i J_r(h_{ii}).
   \tag{8}
   \]
4. The function \(A\mapsto J_r(\log_2(I+A^*A))\) is a scale-one tracial valuation for the Hermitian-square comparisons.

In this case the tracial state is unique, \(J_r(H)=\tau_n(H)\), and
\[
             r_\tau(A)=\sup_{t>0} r((A^*A-t)_+)\le r(A).
 \tag{9}
\]
Thus (8) and equality on the right of (9) at every matrix are an exact test for the image of (6).
This also identifies the components for the finite-chain relation in item 2 which contain a trace rank.
Each such component has that rank as its least element.

Condition (8) defines a closed convex subset of the rank space, with a continuous affine map onto \(T(\mathcal A)\) given by \(J_r\) in size one.
The section (6) is in general only lower semicontinuous in each rank coordinate.
For the topology generated by \(r(A)>c\) with arbitrary matrices \(A\) and real \(c\), it is a homeomorphism onto its image.
All these assignments commute with restriction along unital \(*\)-homomorphisms.
We do not assume that every rank passes (8).

## Argument

### Reading kernels and transporting them

Use the Sylvester axioms in [JZLA20, Section 2.4](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), allowing zero dimensions.
The annihilator of \(\ker T_A\) in the group of sections on \(X^n\) is exactly the left span of the rows of \(A\).
In fact the test \(T_A x=0\) means
\[
           \sum_j x_j(t a_{ij})=0\qquad\text{for every }i,\ t\in\mathcal R,
\]
in the evaluation coordinates of C2346.
If a row is outside that span, a character of the discrete additive quotient by the span separates it from zero, by the character separation used in C2346.
This proves the assertion and shows that
\(\ker T_A\subseteq\ker T_D\) is equivalent to \(D=UA\) for some matrix \(U\).

Hence a rank descends to an inclusion-reversing function on these kernels.
The zero and unit axioms and additivity give condition 1.
Since \(T_{AB}=T_A T_B\), the rank bound by the first factor gives condition 2.
In condition 3 take \(N=\ker T_{[P\ Q]}\), \(M=\ker T_D\).
The hypothesis says that adjoining the rows \([0\ D]\) leaves \(N\) unchanged, and \(N_0=\ker T_P\).
The triangular inequality for the enlarged array gives condition 3.
Conversely apply condition 3 to the kernel of any block upper triangular matrix with \(M\) the kernel of the bottom diagonal block.
This gives the triangular axiom.
For the product bound by the second factor use \(\ker T_B\subseteq\ker T_{AB}\), and for the first factor use condition 2.
The remaining axioms are immediate from condition 1.
This proves (1), including independence of all choices in either direction.
Both directions use only coordinates and are affine, continuous and order preserving.
Compactness follows from the closed axioms in the product of the intervals \([0,\min(p,n)]\), since a matrix factors through the two identity matrices of its sizes.

Let \(h:\mathcal R\to\mathcal S\) be the map of sections dual to \(f\).
With \(N=\ker T_A\) the intersection in (2) requires
\[
          \sum_j y_j(s h(t)h(a_{ij}))=0\qquad
                   (s\in\mathcal S,\ t\in\mathcal R,\ \text{every }i).
\]
Taking \(t=1\) and conversely absorbing \(h(t)\) in \(s\) identifies it with \(\ker T_{h(A)}\).
This proves closure and functoriality, including the direction of (2).
Already for the inclusion \(\mathbb R\subset\mathbb C\), the ordinary preimage of \(\ker T_1=\{0\}\) contains nonzero characters vanishing on \(\mathbb R\), whereas (2) gives zero.

This is a construction on spaces of equations, with no necessary map from each individual point to a rank.
For instance in the endomorphism ring of a countably infinite-dimensional vector space the even and odd coordinate subspaces give maps \(i_j,p_j\) with \(p_j i_k=\delta_{jk}1\) for \(j,k=1,2\).
A rank would give \(2=r(I_2)\le1\) by this factorization through a single coordinate.
That ring has spectral points by C2346.
For the zero ring the requirements of condition 1 at \(\{0\}=X\) are inconsistent, giving the required empty rank space there as well.

### From paths and ranks to scalar valuations

By item 1 of [C1258 v2](Yin_C_A1258_v2.md#equivalence-bootstrap-complementarity-sharpness-and-monoid-duality) both pairs of preorders used here are compatible, the bilateral sign correction is trivial for them and the tracial valuations agree with the earlier ones.
For the exact preorders, items 1 and 3 of [C1186 v2](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) give \(V=r\) and (3), inverted by evaluating at an empty first entry.
The full pointwise order on the bilateral functions here is discrete.
Rank comparison uses only these empty first entries.
Substitution of the section homomorphism in every matrix proves naturality.

On the \(C^*\) specialization every positive matrix is a square of its positive square root.
Thus the Hermitian-square comparisons are \(A^*A\le B^*B\) for columns and \(AA^*\le BB^*\) for rows.
The column inequality implies all stabilized norm tests by adjoining identities and conjugating by arbitrary arrays.
Conversely use just
\[
                 X=(\delta I+B^*B)^{-1/2},\qquad \delta>0 ,
\]
without stabilization.
Then \(\|AX\|\le\|BX\|\le1\) gives \(A^*A\le B^*B+\delta I\).
Take the limit and use adjoints for the row case.
These and later uses of continuous functional calculus are the elementary \(C^*\)-algebra facts of [Con90](../audits/literature/Con90/readme.md#yin), Chapter VIII, Sections 1–3.

By C2351 the state and trace paths are as stated.
The \(F_1\) test of C2353 is the unital contractive functional test.
A positive unital functional passes it by Cauchy–Schwarz and \(a^*a\le\|a\|^2 1\), and the reverse implication follows from the norm-one extension argument of C2353.
Every bilateral valuation has a state with the empty evaluations of (15) in C1186 v2.
In particular
\[
        V_{\rm L}(\varnothing,ax)
        =\varphi(x^*a^*ax)\le\|a\|^2 V_{\rm L}(\varnothing,x).
\]
The right bound follows by adjoints in those evaluations.
Every state has these same GNS bounds by positivity on the same squares.
Item 2 of C1186 v2 therefore applies with one fixed family of bounds.
In the representation there, the inverse of \(I+BB^*\) is the image of its inverse in the matrix algebra, so its formula (16) gives (4).
The inverse map reads the values on squares and polarizes.
Both directions give affine continuous maps.

For tracial valuations apply (13) of C1258 v2 with empty baselines, \(X=1\), and matrices \(ab,R_a b\) in the two lower blocks for \(R_a=\max(1,\|a\|)\).
The comparison follows from \(a^*a\le R_a^2 1\), so \(V(ab)\le V(R_a b)\).
By item 3 of C1186 v2 the entire tracial spectrum is (5).
The logarithm in the represented formula is the image of the logarithm in the matrix algebra by functional calculus.
The inverse reads \(\tau(h)=V((2^h-1)^{1/2})\) for \(h\ge0\), which suffices by linearity.
Thus this identification is also an affine homeomorphism.
Precomposition commutes with the formulas by preservation of products, adjoints, inverses and continuous functional calculus under unital \(*\)-homomorphisms.

For a unital \(2\)-positive map take the induced state of (4), precompose and then apply (4) again.
Even for a unital completely positive map this action need not agree with entrywise substitution.
Take the first vector state on \(M_2(\mathbb C)\) mapping to the scalars and the identity state there.
The value for the empty baseline and \(E_{21}\) is \(1\) after pulling the state back, while direct substitution yields zero.
The pulled-back state is not tracial since its values on \(E_{11}\) and \(E_{22}\) differ.
Entrywise substitution into scalar rank cannot give a rank here either.
Those two projections are carried to \(1,0\), whereas conjugation by an invertible permutation matrix preserves every rank.
The additional multiplicative arrow test thus matters to the comparisons.

### Logarithmic growth gives a rank

We include the growth argument to keep the comparison within the two valuation rules.
For earlier rank extraction and the distinction between sections and dense subalgebras, see [C1078](Yin_C_A1078_v1.md#what-rank-and-logarithms-retain).
Write
\[
       h_{t,\delta}(\lambda)=\min(1,(\lambda-t)_+/\delta),\qquad \delta>0,\quad t\ge0 .
\]
For \(H=A^*A\), the limit in (6) exists and equals
\[
                       \sup_{\delta>0}\tau_n(h_{0,\delta}(H)).
 \tag{10}
\]
Indeed \(g_s(\lambda)=\log(1+s^2\lambda)/\log(1+s^2)\) is increasing and continuous, vanishes at zero and tends to \(1\) at each positive \(\lambda\).
Its maximum on \([0,\|H\|]\) tends to \(1\) if \(H\ne0\).
For a fixed \(\delta\) and error \(\eta>0\), \(g_s\ge h_{0,\delta}-\eta\) for large \(s\) by first excluding a neighborhood of zero where \(h_{0,\delta}<\eta\).
In the other direction any continuous function in \([0,1]\) vanishing at zero is bounded above by \(h_{0,\delta}+\eta\) for sufficiently small \(\delta\).
Apply this to \(g_s\) divided by its maximum at each fixed \(s\), use positivity of \(\tau_n\) and let the errors tend to zero.
The zero case is immediate.
The same reasoning permits replacing \(\lambda\) in the cutoff family by \(\lambda^2\), since each fixed member of either family is dominated up to arbitrarily small error by a member of the other.

Normalization, zero and direct sums follow from (5)–(6).
For \(XY\), (13) of C1258 v2 with empty baselines and identity multiplier gives
\(V_\tau(sXY)\le V_\tau(s\|X\|Y)\) by column comparison.
The row comparison in (14) gives \(V_\tau(sXY)\le V_\tau(s\|Y\|X)\).
A fixed positive rescaling of \(s\) does not change the limit, and zero factors are immediate.
For the triangular axiom use (14) with the following blocks written in its order.
\[
      A_0=\varnothing,\quad B_0=sD,\quad
      C_0=s\binom{P}{0},\quad D_0=s\binom{Q}{D},\quad Y=[0\ I].
\]
The two comparisons hold since \(Y D_0=B_0\) and \(Y[I\ C_0]=[Y\ 0]\) has row square \(I\).
Thus
\[
       V_\tau(sD)\le V_\tau\left(s\begin{pmatrix}P&Q\\0&D\end{pmatrix}\right)
                             -V_\tau(sP),
\]
where adjoining zero rows leaves (5) unchanged.
Divide by the denominator in (6) and pass to the limit.
This proves all the rank axioms and the affineness follows by taking limits.

For \(H\ge0\), (10) and the permitted change of cutoff give
\[
          r_\tau((H-t)_+)=\sup_{\delta>0}\tau_n(h_{t,\delta}(H)).
 \tag{11}
\]
Consequently \(J_{r_\tau}(H)=\tau_n(H)\).
Indeed with \(c=\|H\|\) take a uniform right-endpoint sum of mesh \(d=c/m\) and replace each rank by (11).
For the finite sum one may take the same \(\delta\downarrow0\) for all terms.
The scalar sum \(d\sum_{k=1}^m h_{kd,\delta}(\lambda)\) differs from \(\lambda\) by at most \(d+\delta\) uniformly on \([0,c]\), by counting the steps fully below \(\lambda-\delta\) and those below \(\lambda\).
Functional calculus gives the conclusion as \(d\downarrow0\), with \(c=0\) immediate.
In particular (6) is injective.

### Why the integral is constant on comparable ranks

For any rank and positive \(H\), the integrand in (7) decreases weakly with \(t\), since a higher cutoff factors through a lower one by a continuous scalar quotient taken zero where both vanish.
It lies in \([0,n]\), so right sums of mesh \(d\) differ from the integral by at most \(nd\).
In particular \(J_r(H)\) is continuous affine in \(r\).

We claim
\[
           J_r(H)+J_r(cI_n-H)=cn,\qquad 0\le H\le cI_n .
 \tag{12}
\]
Put \(U_t=(H-t)_+\), \(W_t=(t-H)_+\) for real \(t\).
For \(d>0\), take a continuous function \(g\) equal to zero through \(t\) and to one from \(t+d\) onward.
Then
\[
       \binom{g(H)}{I-g(H)}[U_{t+d}\ W_t]
                         =\operatorname{diag}(U_{t+d},W_t).
\]
Thus \(r(U_{t+d})+r(W_t)\le n\).
On the other hand \(U_{t-d}+W_t\ge dI_n\) is invertible, so \(n\le r(U_{t-d})+r(W_t)\), using subadditivity by factoring a sum through a block diagonal.
Integrate on \([0,c]\) and take \(d\downarrow0\).
The shifts change the integrals by at most \(2nd\), and the change of variable \(t\mapsto c-t\) gives (12).
In particular no assumption on the rank at a discontinuity of the cutoff was needed.

Comparable ranks have ordered integrals for both terms of (12), hence equal integrals.
This proves \(1\Rightarrow2\Rightarrow3\) in the equivalence, using \(J_{r_\tau}=\tau_n\).
It also proves uniqueness.

### Diagonal sums and the least rank

Suppose (8) holds.
The functional \(J_r\) on positive elements is positively homogeneous by change of variable and invariance of rank under multiplication by a nonzero scalar.
It is normalized and unitarily invariant, as is clear by applying conjugation to the cutoffs.
To see additivity conjugate \(\operatorname{diag}(a,b)\), \(a,b\ge0\), by the unitary
\[
             \frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]
Both resulting diagonal entries are \((a+b)/2\).
By (8) this gives \(J_r(a)+J_r(b)=J_r(a+b)\).
Thus \(J_r\) extends by differences of positive elements, then complex-linearly, to a state \(\tau\).
Additivity makes the differences well defined.
Unitary invariance gives \(\tau(ua)=\tau(au)\) for unitaries \(u\) by applying it to \(au\).
Unitaries span the algebra, since every selfadjoint contraction \(x\) is the real part of \(x+\mathrm i(1-x^2)^{1/2}\).
Thus \(\tau\) is tracial and (8) gives \(J_r(H)=\tau_n(H)\).
This implies 4 by (5).
Conversely 4 implies this last identity for the state supplied by (5), by taking \(A=(2^H-I)^{1/2}\), hence implies (8).

For \(H=A^*A\) and \(d>0\), shifting the integration variable gives
\[
  \frac1d\int_0^d r((H-t)_+)\,dt
     =\frac{J_r(H)-J_r((H-d)_+)}d
     =\tau_n(h_{0,d}(H)).
\]
As \(d\downarrow0\) the left side tends to the right limit of the decreasing integrand and the right side tends to (10).
Each positive cutoff factors through \(A^*A\), so has rank at most \(r(A)\).
This proves (9) and the remaining implication to 1.
For comparison, the regularization in (9) is the threshold operation of [Hung and Li](../audits/literature/HL23/readme.md#yin), Proposition 5.12 on pp. 20–21 of arXiv v4.
Indeed \((A^*A-t)_+=(|A|-\sqrt t)_+(|A|+\sqrt t)\) for \(t>0\), and the last factor is invertible.
The conclusion here about landing in the tracial states uses exactly (8).
Applying the equivalence to \(r=r_\tau\) proves the necessity of equality in (9) for such ranks.
Conversely equality recovers \(r=r_\tau\).
For a rank connected to \(r_\tau\) by a finite chain, (12) gives the same state and then (9) gives \(r_\tau\le r\).
This proves the assertion about least elements.

### Topology and restriction

By the uniform sum estimates (8) defines a closed convex subset with a continuous affine map onto the tracial states.
Formula (10) gives lower semicontinuity of every rank coordinate on states restricted to traces.
In the topology generated by the strict lower bounds on rank coordinates, (7) is lower semicontinuous as a supremum of right sums.
On the image of (6), \(J_r(a)=\tau(a)\) for \(a\ge0\), and upper bounds follow from lower bounds on \(J_r(c1-a)\) for \(c\ge\|a\|\).
These evaluations generate the whole topology on traces by linearity.
This proves the homeomorphism assertion.

For the failure in the usual pointwise rank topology take \(\mathcal A=C([0,1])\), \(\tau_m\) evaluation at \(1/m\), and \(\tau_0\) evaluation at zero.
Then \(\tau_m\to\tau_0\) but on the coordinate function \(x\) the ranks from (6) take the constant value one for \(m\ge1\) and zero at \(\tau_0\).
A convergent subnet of \(r_{\tau_m}\) exists by compactness, and its limit still satisfies (8) with state \(\tau_0\), yet has value one on \(x\).
Thus the last equality required in (9) is essential.

Finally (5)–(11) commute with unital \(*\)-homomorphisms by continuous functional calculus and coordinate restriction.
In (7) one may integrate to any larger common bound, since terms beyond the norm vanish.
This proves the stated naturality.

## Current assessment

[Selected decision](#decision-reviewed-equations-and-trace-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:14 |
| status | open |
| reason | The kernel and path functors and the exact trace-rank image test await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Kernel measurements and arrows, the scalar functors, trace ranks, order components and topology. |
| argument | [Argument](#argument) | Character separation, the two scales, growth and cutoffs, complementary integrals and the image test. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Translations, duality and separation for equation kernels and unital homomorphisms. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | State paths, traciality and pointwise topology. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Level one as the unital contractive functionals and the norm and positivity argument. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Items 1–3 on the two valuation spectra, bounded state recognition and logarithmic formula. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatibility and equivalence in item 1, definitions of the multipliers and the two tracial comparisons. |
| support | [C1078](Yin_C_A1078_v1.md#what-rank-and-logarithms-retain) | Earlier extraction of rank and uniqueness of a tracial state given its ranks. |
| support | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Convention for normalized Sylvester matrix ranks. |
| support | [HL23](../audits/literature/HL23/readme.md#yin) | Attribution for the threshold regularization, Proposition 5.12. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Order and continuous functional calculus on positive matrices. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Product compactness, Theorem 37.3. |

### Decision reviewed-equations-and-trace-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:21 |
| status | proved |
| reason | I accept the proof of the equation-kernel functor, both scalar comparisons and the exact trace-rank image test. The level-one analytic choice is the nonzero unital case of C2353. Entrywise restriction and transport through states have different domains. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Kernel measurements and arrows, the scalar functors, trace ranks, order components and topology. |
| argument | [Argument](#argument) | Character separation, the two scales, growth and cutoffs, complementary integrals and the image test. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Translations, duality and separation for equation kernels and unital homomorphisms. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | State paths, traciality and pointwise topology. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Level one as the unital contractive functionals and the norm and positivity argument. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Items 1–3 on the two valuation spectra, bounded state recognition and logarithmic formula. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Compatibility and equivalence in item 1, definitions of the multipliers and the two tracial comparisons. |
| support | [C1078](Yin_C_A1078_v1.md#what-rank-and-logarithms-retain) | Earlier extraction of rank and uniqueness of a tracial state given its ranks. |
| support | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Convention for normalized Sylvester matrix ranks. |
| support | [HL23](../audits/literature/HL23/readme.md#yin) | Attribution for the threshold regularization, Proposition 5.12. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Order and continuous functional calculus on positive matrices. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Product compactness, Theorem 37.3. |
| review | [R2329](../audits/reviews/Yin_R_A2329_v1.md#finding) | Full independent verification, including arbitrary unital ring maps, normalization, cutoff limits, the order criterion and the two topologies. |
