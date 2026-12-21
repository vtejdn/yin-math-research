---
author: Yin
---
# An injective integral group ring element with a heavy logarithmic tail

This is a project deduction for Yin on 21 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), using the small singular spaces of [C1108](Yin_C_A1108_v1.md#statement).
A circuit comparison usually allows a kernel in its output.
Here we impose two first-return conditions on the input of an affiliated system.
They allow the small spaces to survive without any additional kernel.
A pair of involutions in each of finitely many independent factors then suffices to pass from a matrix to one group ring element.

## Statement

Let \(\eta=10^{-10}\).
There exist a finitely presented group \(\Gamma\) and \(x\in\mathbb Z\Gamma\) with the following properties.

* Every finite subgroup of \(\Gamma\) is elementary abelian of exponent dividing two.
* The element \(B=x^*x\) is injective on \(\ell^2(\Gamma)\).
  Its spectral measure \(\sigma_B\) for the group trace is equivalent to Lebesgue measure on \([0,\|B\|]\).
  For some \(a>0\) and all sufficiently large real \(t\),
  \[
                 \sigma_B((0,e^{-t}])\ \ge\ a t^{-1+\eta}.           \tag{1}
  \]
* The element is supported on a finitely generated subgroup with decidable word problem.
  It has exactly the same spectral measure there.

In particular the logarithmic moment \(\int_{(0,1]}|\log s|^\theta\,d\sigma_B(s)\) is infinite for every \(\theta\ge 1-\eta\), including \(\theta=1\).
Thus the logarithmic integral of \(B\) is \(-\infty\).
No bound on the sizes of finite subgroups or decision procedure on the whole finite presentation is asserted.

If [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails, there is also a finitely generated torsion-free group with an injective positive **matrix** \(B\) over its integral group ring satisfying (1) for the summed trace and the same equivalence of measures.
This last implication makes no effectiveness assertion.

## Argument

Write \(b_A(u)=\mathrm t\mathbf1_{(0,u]}(|A|)\) for summed trace \(\mathrm t\), also for matrices of affiliated operators.
Spectral measures pass unchanged to overgroups by decomposition into right cosets.
We will use the dimension comparison of [C448, (4) and (5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
For an injective bounded matrix a closed invariant input space of dimension \(h\) on which the norm is at most \(u\) gives \(b_A(u)\ge h\).
Here invariance means invariance under the right action.
When a bounded matrix has an affiliated invertible pivot, its nullity equals that of the Schur complement and its \(b\) dominates that of the complement, including for an unbounded complement.

### Effective small spaces

Let \(P=2^m\) with \(m\) any sufficiently large multiple of \(2000\).
Use [C1108, (13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) and its [final repetitions](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences).
There are \(JT\) copies, \(n=JT n_0\) and a common positive multiplier \(D_0\) polynomially bounded in \(P\).
In one copy apply
\[
        K=\begin{pmatrix} B_*&V\\ U&Z\end{pmatrix}
        \quad\text{to}\quad
        \binom{-B_*^{-1}V}{I_{n_0}} .
\]
The output has zero top and bottom \(-(\zeta-1)D/Q\).
Each diagonal entry of \(D\) is a unitary times a nonzero integer of absolute value at most \(2^{N_{\rm line}}\), with \(N_{\rm line}=O(P^{1-10^{-9}})\) the parameter \(N\) of C1108.
As \(Q\) is a product of \(\lfloor P/m\rfloor\) primes larger than \(P\), the maximum over rows of the sums of absolute coefficients in the output after multiplication by \(D_0\) is at most \(2^{-P/4}\) for all sufficiently large \(m\).
The same bound holds on columns.
The input column has a coordinate left inverse of norm one.
Thus for the injective \(k\)-square integer matrix \(X=D_0\bigoplus K\) of C1108 and its number \(s_X\) of signed gates we have
\[
        b_X(2^{-P/4})\ge n,\qquad
        N_X=2k+3s_X=O(nP^{1-10^{-9}}).                              \tag{2}
\]
Moreover \(n\) is polynomially bounded in \(P\).

We detail uniform decidability of the word problems used here.
The presentations are the corrected triangle presentations of [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations).
Modulo the infinite central generator \(\zeta\) the tree change of generators there gives a free product of a free group with a fundamental group.
The latter has a finite subdivided simplicial complex with a \(\mathrm{CAT}(0)\) universal cover and a fixed finite set of shapes.

Here is a uniform finite test for a based edge loop in that subdivision.
If the loop is trivial, lift to a closed path and contract it to its starting point along constant-speed geodesics.
Parametrize the \(L\ge1\) edges on equal intervals on the bottom side of a unit square.
The map of the square has Lipschitz constant at most \(2ML\), with \(M\ge1\) an upper bound on the edge lengths.
Indeed triangle comparison bounds horizontal distances by those on the parametrized loop and each vertical segment has speed at most \(ML\).
Barycentric vertex coordinates extended by zero off the stars are uniformly \(K_0\)-Lipschitz in the path metric by the affine bounds on the finite shapes.
Choose a fixed even integer \(q>100 M(1+K_0)\), using rational upper bounds on these constants.
On the square grid of mesh \(1/(qL)\) with a diagonal in each square, label each vertex by a cover vertex with coordinate at least \(1/3\) at its image.
Use nearest endpoints along the bottom edges, fixing a tie by the earlier endpoint, and the base lift on the remaining three sides.
At the image of any point of a grid triangle all three chosen coordinates are positive by the Lipschitz bounds, so their vertices span a simplex, with repetitions allowed.
Projection gives a simplicial filling in the finite base complex with prescribed boundary.
Conversely any such filling proves triviality, since the boundary traverses the given edges with pauses.
This is a finite search.
The empty loop is trivial.
Free product reduction now tests the quotient.
For a word trivial there enumerate consequences of the corrected presentation until the word is identified with \(\zeta^l\) for some integer \(l\).
Centrality ensures existence and infinite order ensures uniqueness, so equality to the identity is decidable.

For clarity one can even choose the inputs by a search avoiding any effective threshold for the circuit estimates.
Fix a sufficiently large initial multiple of \(2000\) and work at this and larger multiples.
Enumerate presentations of the above type with the link hypotheses of C787, signed circuits, integers \(k,n\) and rational group ring matrices.
Require \(n\le 2^{m^2}\), \(N_X\le nP^{1-9\cdot10^{-10}}\), and the following two finite certificates.

1. The circuit matrix is a product of two invertible rational group ring matrices with a diagonal of copies of \(1\) and \(\zeta-1\) between them.
   Supply their inverses.
2. On a \(k\)-by-\(n\) rational group ring column with \(n\) rows forming the identity the output has absolute coefficient sums at most \(2^{-P/4}\) on each row and column.

The word tests make these conditions decidable.
Triangular elimination, the invertible diagonal \(D\) and the displayed column give both certificates in C1108, allowing row permutations and scalar factors.
Thus the searches terminate.
The first certificate gives injectivity since \(\zeta\) has infinite order.
The second gives the spectral inequality in (2) by the dimension comparison and the operator norm bound by the geometric mean of the two absolute sum bounds, by Cauchy–Schwarz.
In what follows it suffices to use this searched version of (2) with the weaker exponent and size bound just specified.

### An injective template

We give a general modification of [C491](Yin_C_A0491_v1.md#argument) for an injective input \(X\) of circuit size \(N_X\).
Start with any fixed finitely generated group \(P_{\rm bit}\) and a projection of trace \(1/2\) given by a rational expression over \(\mathbb QP_{\rm bit}\) using actual affiliated inverses.
For the unconditional assertion take \(P_{\rm bit}=C_2\) and \(p=(1+r)/2\) for its generator \(r\).
For the conditional assertion use the torsion-free choice of [C414, (4)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections).

Write \(d=\max(1,\lceil\log_2 N_X\rceil)\), \(D=2^d\), and use the [gate and copy equations of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column).
The padded matrix \(A'\) is injective, since all intermediate values are uniquely determined and padding uses identities.
Also \(b_{A'}(u)\ge b_X(u)\).
Use the bits, lists, routing, time strings and two additional shifts of C491 through its (6), with its notation.
These formulas only use the half projection and the indicated group constructions.
We make two changes.

First replace the top left zero of [C491, (6)](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) by \(1-P_{\rm start}\).
On the marker corner \(\Pi_1\) take each \(R_i\) and \(P_{\rm start}\) zero on the shorter time orbits outside \(E_t\), using the same list indicators.
Call this modified matrix \(\mathcal B_0\).
It is injective on the whole of \(\Pi_1\).
Indeed \(\Pi_1\) reduces the evaluated entries there by the power and list calculations of C491.
On the shorter orbits the matrix is the identity.
On the full orbits the lower pivot is the identity minus a nilpotent, since the instruction sequence stops at the last string of each orbit.
Its Schur complement on these orbits is
\[
           1-P_{\rm start}
                 -P_{\rm start} h_z^{2d}D_*\,\Phi(A')\,D_*^{-1}.    \tag{3}
\]
In this identity the address units of [C491, (2)–(3)](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) are taken on all addresses, without the spectral cutoff \(E\).
Indeed each \(|B_j|\) in those formulas has kernel zero, so \(D_*\) has an actual affiliated inverse on the full address space.
The flips \(\operatorname{sgn}B_j\) give the full matrix units there.
The products giving (3) are equalities in the affiliated algebra, or follow by taking the address cutoffs down to zero.
The evaluated instructions commute with the cutoffs, even though the individual letters used to read the lists need not.
The map \(\Phi\) is the copy by matrix units in a separate factor from the input group.
Thus \(\Phi(A')\) is injective, and so is \(h_z=(z-1)/2\).
They and the similarity in (3) act independently of the starting string.
This proves the assertion.

Second we impose \(\Pi_1\) by additional rows.
Use \(p_0\) the first site marker for \(V_0\) and \(p_1=W_0^*W_0\) for \(V_1\) as in [C491, (5)](Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts).
Write \(b_0=r_0,\ b_1=m_{\rm time}\) for the corresponding periods, where \(m_{\rm time}\) is the number of sites for the time strings.
For \(i=0,1\) stack the following two tests on **each** input coordinate of \(\mathcal B_0\).
\[
       1-p_i,\qquad
       p_i V_i\big(1-(1-p_i)V_i\big)^{-1}p_i-V_i^{b_i}p_i .          \tag{4}
\]
Each long power \(V_i^{b_i}\) costs one group label.
The degree character multiplying \(V_i\) by any unit scalar fixes \(p_i\), in particular the expression \(W_0\) for \(i=1\).
Hence both inverses exist globally by the countability of eigenvalues with positive kernel dimension in [C491, (4)](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift).
This works for the possibly unbounded expression \(p_1\) away from \(\Pi_0\).

By the first return calculation of [C735, (4)–(5)](Yin_C_A0735_v1.md#one-position-per-period) the joint kernel at stage zero is precisely \(\Pi_0\).
The second tests reduce \(\Pi_0\) because \(W_0\) does and \(V_1\) acts in another factor.
There \(p_1\) is the row marker projection with commuting translates and the second joint kernel is precisely \(\Pi_1\) inside \(\Pi_0\).
The proof uses that a nonzero power of the shift has no fixed vectors, also on the indicated reducing corner.
Thus the rectangular stack \(\mathcal B\) of the modified matrix and the tests has zero kernel.
All kernel assertions can equivalently be read on affiliated columns, where the null projection generates the kernel.

The small spaces in [C491, (7)–(8)](Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) survive both changes.
On \(E\Pi_1 E_t\) start in the image by \(D_*\) of the small space of \(\Phi(A')\) at \(u\), restricted to \(P_{\rm start}\).
Lift by solving the lower equations in (3).
The new top left entry vanishes on the original input and the tests vanish on every coordinate of the lift.
The original coordinate projection is a contractive left inverse to the lift.
The operators of the lower solve are bounded on this corner.
The norm of the top output is at most \((16d)^d u\) times the input norm by the cutoff bounds of C491.
For clarity, the small space before the lift has dimension at least
\[
       \frac{15\,c_0}{16\cdot32\,D T_{\rm time} m_{\rm time}^2}
                      b_X(u)
\]
by the independent factors there, where \(T_{\rm time}=O((d+1)^2)\) is the full period, \(c_0>0\) the lower bound on its probability and \(m_{\rm time}=O((1+\log(d+1))^2)\).
The lifted subspace is in the domain of the affiliated stack since multiplication on the right by its projection gives the indicated bounded restrictions.
The dimension comparison applies to this subspace as well.
Indeed intersection with the spectral space strictly above the bound must be zero, just as in the bounded case.

Use the square output \(\mathcal B^*\mathcal B\).
All its inverses in the expression are actual, so [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) gives a fixed square linearization with affiliated invertible pivot.
After clearing a fixed positive integer denominator \(a_0\), the resulting integral matrix \(Y\) is injective by elimination.
C448 now gives, for some constant \(C\),
\[
         b_Y\big(a_0(16d)^{2d}u^2\big)
           \ \ge\ \frac{b_X(u)}
                         {C N_X(d+1)^2(1+\log(d+1))^4}.              \tag{5}
\]
The word matrix \(Y\) uses the same fixed number of labels for all these inputs.
No inverse of \(P_{\rm start}\), restriction to a spectral corner or relative inverse occurs in the word calculation.

### Groups and word problems

All these constructions preserve the property that every element of finite order has order dividing two.
In direct products this follows factor by factor, in free products by reduction and in extensions by free or free abelian groups by passage to the quotient.
For an HNN extension a torsion element is conjugate into the base by the [normal form argument in C491](Yin_C_A0491_v1.md#argument).
The same reasoning uses the amalgam normal form for a free product with amalgamation.
They also preserve torsion-freeness when starting from torsion-free groups.

For the unconditional choice the markings used in (5) have uniformly decidable word problems.
The finite choices of lists, matching permutations and full orbit representatives are effective as in [C1095](Yin_C_A1095_v1.md#making-the-circuit-comparison-with-recursive-presentations).
Direct and free products and the permutation actions give explicit word tests.
For either HNN list construction the base is a direct product of the preceding data group with \(F(a_0,a_1,x_0)\), using fresh letters at each stage.
The two associated subgroups are generated by the common fixed subgroup \(K_0\), a direct factor of the data group or the trivial group, together with the respective lists
\[
      c_i=w_i x_0 w_i^{-1},\qquad g_i c_i
\]
for distinct binary words \(w_i\) of one length in \(a_0,a_1\), where \(g_i\) commutes with \(K_0\).
In the free projection record the accumulated free \(a\)-word at each \(x_0\)-run.
Membership in the projected list subgroup requires the final accumulated word to be empty and each recorded word to be one of the \(w_i\).
These conditions suffice by telescoping, and recover the unique reduced list word since a reduced product of distinct successive conjugates cannot cancel the intervening nonempty free words.
Lift using the chosen list, divide out this lift and test membership in \(K_0\) by projection and the base word problem.
This also computes the required rewriting.
The several stable letters all have their associated subgroups in the same original base for that stage, so the HNN normal form solves the word problem.
Restrict to the subgroup generated by the fixed marking in (5).

### One group and all scales

Take \(P_j=2^{10^{10}(j+j_0)}\) for \(j\ge0\), fixing \(j_0\) sufficiently large once and for all.
In (5) take the searched inputs at \(P=P_j\) and \(u=2^{-P/4}\).
Since \(d=O((\log P)^2)\), the argument of \(b_Y\) is at most \(e^{-cP}\) for an absolute \(c>0\) and large \(P\).
The resulting marked evaluations \(Y_j\) of the fixed template satisfy
\[
           b_{Y_j}(e^{-cP_j})\ \ge\
                c_1 P_j^{-1+9\cdot10^{-10}}(1+\log P_j)^{-C_1}     \tag{6}
\]
for fixed \(c_1,C_1>0\).

Apply the [pairs at prescribed distances of C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) and the [interval operator of C448, (6)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) using the same fixed choice of \(P_{\rm bit},p\).
The formulas there work unchanged with the \(C_2\) choice.
Indeed the embeddings use HNN extensions and amalgams with the same free retracts.
The direct limit and extension by the shift still have all torsion of order two in that case, as does the direct product with \(C_2\wr\mathbb Z\).
The word tests of C447 use only the uniform word problems, by projected free membership in the pair construction and retractions onto the common subgroups in each finite interval.
No extra factor for a prescribed oracle degree is taken.
The restricted wreath product with \(C_2\) has decidable word problem by its finite lamp lists.
The interval computation only uses independent translates of the half projection and its fixed actual rational expression.
It gives a finitely generated group \(J_0\) and a positive integral Gram matrix \(W\) with
\[
       \nu(W)=\sum_{j\ge0}2^{-j-2}\nu(Y_j)=0,\qquad
       b_W(a_1 u)\ge \sum_{j\ge0}2^{-j-2} b_{Y_j}(u)
                  \quad(0<u\le1),                                  \tag{7}
\]
where \(\nu\) is nullity and \(a_1\ge1\) is fixed.
Thus \(J_0\) has decidable word problem in the unconditional case.

For any sufficiently large \(t\), take the first \(j\) such that \(cP_j-\log a_1\ge t\).
Then \(P_j\) is between fixed positive multiples of \(t\) and \(2^{-j}\) is a constant times \(P_j^{-10^{-10}}\).
Use just this term of (7) with \(u=e^{-cP_j}\) and apply (6).
The logarithmic losses are absorbed by the remaining power, giving (1) for \(W\).

### From a matrix to one element

In the unconditional case pad \(W\) by identities to size \(D=2^d\), now fixed.
Adjoin \(d\) direct factors \(C_2*C_2\).
Use the same bit calculation as in (3) with \(p=(1+r)/2\) and the second involution \(s\) in each factor.
Explicitly
\[
      B_j=(s_j-r_js_jr_j)/2,\quad L_j=B_j^2,\qquad
      F_j=B_j p_j+B_j^{-1}(1-p_j).
\]
Here \(L_j\) is central in its factor since it is \((2-(r_js_j)^2-(s_jr_j)^2)/4\).
It is an injective contraction and \(L_jB_j^{-1}=B_j\).
Let \(\Phi\) be the matrix unit copy using the unitary flips.
For \(D_*=\prod_j(p_j+|B_j|(1-p_j))\) we get a **single** group ring element
\[
            y=a_2\Big(\prod_j L_j^2\Big)
                       D_*\Phi(W\oplus I)D_*^{-1}                  \tag{8}
\]
with integral coefficients for some positive integer \(a_2\).
Indeed the conjugated matrix units use \(F_j\) in place of each unitary flip and at most two flips per site, so \(L_j^2\) clears both inverse factors and only rational scalar denominators remain.
All factors in (8) are affiliated units.

On the simultaneous cutoff \(E\) of C491 each \(|B_j|\ge1/(16d)\).
Use \(d\ge1\) by extra padding if necessary.
This corner reduces (8), and on it the original matrix copy has trace scaled by \(\mathrm t(E)/D\), with \(\mathrm t(E)\ge15/16\).
Applying \(D_*\) to the small space as before gives
\[
                  b_y(a_2(16d)^d u)\ge \frac{15}{16D}\,b_W(u).
\]
Consequently \(W_0=y^*y\) still satisfies (1), since \(b_{y^*y}(v^2)=b_y(v)\) and replacing \(t\) by a positive affine function of \(t\) does not affect that bound except in its constant and threshold.
The new factors have decidable word problem by free reduction and all their torsion has order two.
In the conditional torsion-free case put \(W_0=W\) and omit (8).

### Spectral type and presentation

In both cases multiply \(W_0\) by \((1-z)^*(1-z)\) on a fresh direct infinite cyclic factor to obtain the final Gram operator \(B\).
This preserves injectivity, and \(b_B(4u)\ge b_{W_0}(u)\), proving (1).
By independence the law is the product distribution of \(W_0\) and \(2-2\cos\theta\) for uniform angle \(\theta\).
For each positive spectral value \(v\) of \(W_0\) the scaled circle law is equivalent to Lebesgue measure on \([0,4v]\) by change of variables.
There is no mass at zero and the faithful trace assigns positive mass to every neighborhood of \(\|W_0\|\).
Integration gives the claimed equivalence on \([0,4\|W_0\|]\).
Finally integrating (1) against \(\theta t^{\theta-1}\,dt\) at infinity proves the moment assertion, also at the endpoint.

In the unconditional case this gives \(B=x^*x\) on a finitely generated group with decidable word problem.
Enumerating its trivial words gives a recursive presentation.
Apply [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) to embed it in a finitely presented group \(\Gamma\) preserving the set of orders of torsion elements.
Every finite subgroup therefore has exponent dividing two and is abelian since \((ab)^{-1}=ba\) for involutions \(a,b\).
Pass the element to this group by the embedding.
The theorem is used at the [recorded statement level](../audits/literature/Chi14/readme.md#yin).

## Current assessment

[Selected decision](#decision-reviewed-scalar-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:18 |
| status | open |
| reason | Independent verification is needed of the first-return constraints, quantitative estimates, group constructions and passage to one element. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One injective integral Gram element in a finite presentation, its spectral type, logarithmic moments and supporting subgroup, and the conditional torsion-free matrix. |
| argument | [Argument](#argument) | Uniform small spaces, injective circuit template, prescribed distances, simultaneous estimates, scalar realization and embedding. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Schur complement, specified triangle groups and signed circuit costs for all sufficiently large admissible powers. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Corrected triangle presentations, quotient, central order and metric universal cover. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral comparison and interval system with no free boundary variables. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address units, similarity, lists, routing, shift inverses, marker corners and input dimensions. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Gate reduction and free-list construction. |
| dependency | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First-return kernel on a periodic family of commuting markers. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Conditional fixed half projection by actual rational operations. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual linearization with affiliated invertible pivot. |
| dependency | [C1095](Yin_C_A1095_v1.md#decision-reviewed-marked-control) | Effective choices in the circuit construction. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair embeddings, amalgams and uniform word tests. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 on embedding a recursive presentation with preservation of torsion orders. |

### Decision reviewed-scalar-tail

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:26 |
| status | proved |
| reason | The two marker tests jointly force the exact corner and preserve all small spaces. The interval weight leaves a power saving, and two involutions per extra site allow scalar realization with central denominators. C491 supplies the unbounded form of the Schur comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One injective integral Gram element in a finite presentation, its spectral type, logarithmic moments and supporting subgroup, and the conditional torsion-free matrix. |
| argument | [Argument](#argument) | Uniform small spaces, injective circuit template, prescribed distances, simultaneous estimates, scalar realization and embedding. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Schur complement, specified triangle groups and signed circuit costs for all sufficiently large admissible powers. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Corrected triangle presentations, quotient, central order and metric universal cover. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral comparison and interval system with no free boundary variables. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address units, similarity, lists, routing, shift inverses, marker corners and input dimensions. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Gate reduction and free-list construction. |
| dependency | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First-return kernel on a periodic family of commuting markers. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Conditional fixed half projection by actual rational operations. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual linearization with affiliated invertible pivot. |
| dependency | [C1095](Yin_C_A1095_v1.md#decision-reviewed-marked-control) | Effective choices in the circuit construction. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair embeddings, amalgams and uniform word tests. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 on embedding a recursive presentation with preservation of torsion orders. |
| review | [R1068](../audits/reviews/Yin_R_A1068_v1.md#finding) | All assertions including the finite presentation, word tests on the supporting subgroup, first returns, scalar reduction, spectral type and conditional torsion-free matrix. |
