---
author: Yin
---

# Comparing all pairs by two triples and testing a graph projection at period six

I obtained this result on 27 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
For two fractions commuting up to a dilation, logarithmic control of their three pairwise comparisons is equivalent to control of two normalizations by sums of three terms.
In the six-step lift one of those sums suffices.
It follows that in the independent tensor construction even a three-coordinate test of the graph has divergent negative logarithm for every nonzero scalar choice.
The argument gives a formula for the normalization of a larger finite set of monomials as well.

## Statement

Let \(M\) have a faithful normal tracial state, write \(U=L^0(M)\), and let
\[
        PQ=q^{-1}QP,\qquad P,Q\in U^\times,\quad q>1 .
\]
Use the logarithmic ring \(\mathcal L\), full logarithm \(\ell\), Brown measure and summed matrix trace of [C2025](Yin_C_A2025_v1.md#statement).
Take a finite list \(W_i\), \(1\le i\le d\), \(d\ge2\), of nonzero complex scalar multiples of \(P^a Q^b\) for distinct vectors \(v_i=(a,b)\in\mathbb Z^2\).
Use the following two conditions.

* The pair condition for this list is
  \[
               (1+W_i^{-1}W_j)^{-1}\in\mathcal L\qquad(i\ne j).      \tag{1}
  \]
* The sum condition, with \(F=\sum_i W_i\), is
  \[
             F\in U^\times,\qquad T_i=F^{-1}W_i\in\mathcal L
                                      \quad(1\le i\le d).          \tag{2}
  \]

Then (1) implies (2), even after any nonzero rescalings of the individual \(W_i\).
The simultaneous splitting in [C1988](Yin_C_A1988_v1.md#simultaneous-directions) gives weights \(p_i\ge0\), \(\sum p_i=1\), supported on vertices of the convex hull of the list.
For every square matrix of noncommutative polynomials without adjoints,
\[
                      \ell(D(T))=
                 \sum_{p_i>0} p_i\log|\det D(e_i)| .                 \tag{3}
\]
Here \(e_i\) is the corresponding coordinate vector in \(\mathbb C^d\).
The Brown measure is the same weighted sum of the eigenvalue counting measures, with algebraic multiplicity.
The formula also holds with \(T_i=W_i F^{-1}\).
The weights are unchanged by the rescalings.

For \(d=3\) and noncollinear vectors there is a converse.
The pair condition holds **if and only if** (2) holds both for the displayed list and for \(W_i^{-1}\) in place of \(W_i\).
One can use any single choice of nonzero scalings in each of the two tests, or use the right normalization in either test.

### Application to the six-step lift

Use [C1990](Yin_C_A1990_v1.md#lifting-the-periods), with group \(\Lambda=\Gamma\rtimes\mathbb Z^2\), its six operators \(Y_i\) indexed modulo six, and \(Y_0=Q,\ Y_2=P,\ Y_1=\lambda^3 P Q,\ q=\lambda^6>1\).
Here use the three entries
\[
                         (W_1,W_2,W_3)=(1,Y_0,Y_1).
\]
On right affiliated columns let \(E\) project orthogonally onto the graph with columns \((z,Y_0 z,Y_1 z)^{\mathsf T}\), and for a nonzero constant row \(t\in\mathbb C^3\) put \(B_t=t E t^*\).
Then \(B_t\) is bounded and injective.
Exactly one of the following holds.

* The resolvent \((1+Y_0)^{-1}\) belongs to \(\mathcal L\).
  Then \(c=\ell(B_{(1,1,1)})\) is finite and
  \[
                      \ell(B_t)=c+\tfrac23\sum_i\log|t_i| .          \tag{4}
  \]
* This resolvent does not belong to \(\mathcal L\), and \(\ell(B_t)=-\infty\) for **every** nonzero row \(t\).

The second alternative holds in the [six-factor construction of C1960](Yin_C_A1960_v1.md#constructing-the-periods-with-ordinary-fractions).
These statements require no common group-ring denominator.
If \(Y_j=a_j^{-1}b_j\) for injective integral elements over \(\Lambda\), \(j=0,1\), one uses just the kernel of the two rows
\[
                   L=\begin{pmatrix}b_0&-a_0&0\\ b_1&0&-a_1\end{pmatrix}.
\]
In the second alternative the square matrix obtained by adjoining **any** nonzero integral scalar row \(t\) to \(L\) is injective with logarithm \(-\infty\).
The same is true in the first alternative when a coordinate of \(t\) vanishes.
The existence of the initial ordinary fractions satisfying the dilation relation remains open on torsion-free groups.

## Argument

### Several directions decreasing under one conjugation

We use a consequence of [C1504](Yin_C_A1504_v1.md#statement) and [the logarithmic ring rules](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In a finite corner with normalized trace let \(X_j\in\mathcal L\) for a finite list of indices and suppose a single affiliated unit \(S\) satisfies
\[
            S X_j S^{-1}=\rho^{m_j} X_j,\qquad
                   0<\rho<1,\quad m_j\in\mathbb N,\quad m_j\ge1 .
\]
For every polynomial matrix \(A\) in these variables without adjoints,
\[
                          \ell(A(X))=\log|\det A(0)|                 \tag{5}
\]
when square.
The assertion extends to rational formulas using square matrix inversions at which the constant evaluations are invertible.
These inverses exist in the logarithmic ring.

Indeed first take \(I-\sum_j B_j X_j\) with constant square matrices \(B_j\).
Form an auxiliary block matrix \(T\) on copies of this same coordinate space with a central position and one directed cycle of length \(m_j\) through it per term, otherwise disjoint.
Put \(B_j X_j\) on the first arrow from the center, identities on all further arrows, adding terms on coincident positions when \(m_j=1\).
Rows are targets of arrows.
Eliminating the auxiliary positions of \(I-T\) gives the desired matrix since the part away from the center has triangular unit pivots.
Conjugate \(T\) by the diagonal copy of \(S\), multiplied on the \(l\)-th new position of cycle \(j\) by \(\rho^{l-m_j}\) for \(1\le l<m_j\), and with no extra multiplier at the center.
Each arrow is scaled by \(\rho\).
Thus the Brown measure of \(T\) is concentrated at zero by C1504.
The logarithm of \(I-T\) is zero, proving (5) for this pencil by the triangular formula of [HS07](../audits/literature/HS07/Yin_U002.md#hs07-u002).

An arbitrary affine pencil with invertible constant part follows by factoring that part.
For singular constant term apply the result after scalar shifts away from its finite spectrum and use uniqueness of the Brown potential as in [C2025](Yin_C_A2025_v1.md#evaluation-of-matrix-polynomials).
Polynomial matrices reduce to affine ones with triangular auxiliary blocks as there.
For the extension to inversions introduce variables for each inverted system, with the given square matrix as pivot.
Induct from the innermost inversion.
By (5) up to that step an invertible constant evaluation gives a finite logarithm, so the pivot is a unit over the logarithmic ring.
For instance multiplication by \(B^{-1}\) on an intermediate column \(u\) is prescribed by \(Bv=u\).
Solving all intermediate equations in order uses just the earlier pivots, identities for arithmetic and the indicated \(B\) for each inverse.
After adjoining these rows and columns the polynomial system has the desired final matrix as Schur complement.
Subtract the finite logarithms of the auxiliary pivots both at \(X\) and at zero to obtain (5).

### The simultaneous ranges and the sum

Under (1), every ordered ratio \(X_{ij}=W_i^{-1}W_j\) has all nonzero scalar resolvent parameters in the logarithmic ring by [C1988](Yin_C_A1988_v1.md#the-dichotomy).
Its idempotent selecting the range on which \(X_{ij}\) itself is logarithmically controlled is independent of its nonzero multiplier.
The opposite ratio has the complementary idempotent.
These idempotents commute with every monomial and with one another.
Take all nonzero products selecting a sign on every pair.
Their ranges are in direct sum and span all affiliated columns.

On each such range the selected exponent differences lie in an open half-plane through zero by C1988.
There is an integer linear functional strictly positive on all of them, by approximating the separating direction by a rational one.
Order the list by increasing value of this functional on \(v_i\).
The values are distinct.
For \(i\) earlier than \(j\), the restriction of \(X_{ij}\) belongs to the corner logarithmic ring.
A monomial \(S\) scales these ratios by powers of \(\rho=q^{-1}\) with exponents the values of the functional on their differences.
Indeed conjugation by the monomial of vector \(v\) uses the exponent \(\det(v,v_j-v_i)\), and every integral linear functional has this form.
It is an affiliated unit in the corner upon restriction.
Thus (5) applies to these forward ratios.
For either orientation of a pair and every \(a>0\), the resolvents
\[
                          (1+a X_{ij})^{-1}
\]
evaluate in (5) to one for a forward ratio, zero for a backward one.
For a backward ratio use \(a^{-1}X_{ji}(1+a^{-1}X_{ji})^{-1}\).

We need control of inverses on the **whole** space.
We cannot simply conjugate the inverse of a diagonal sum by a possibly unbounded similarity and assume that it stays in \(\mathcal L\).
Instead put
\[
                  D_i=\prod_{j\ne i}(1+X_{ij})^{-1}\,W_i^{-1},
                 \qquad D=\tfrac12\sum_i D_i ,                       \tag{6}
\]
fixing any order of the factors before \(W_i^{-1}\).
Then \(D_i W_s\in\mathcal L\) on the whole space.
For \(s=i\) this is immediate.
Otherwise move the last factor \(X_{is}\) left to its resolvent.
Passing through intervening resolvents only multiplies their parameters by positive powers of \(q\) or its inverse, by the scalar commutation rules.
The meeting pair gives \(1-(1+X_{is})^{-1}\).
In the evaluation of (5), \(D_i W_s\) therefore gives one exactly in the following cases and gives zero otherwise.

* The index \(i\) is first and \(s=i\).
* The index \(i\) is second and \(s\) is first.

Thus \(D W_s\) evaluates to one on the first index and zero on all others.
All these operators commute with the idempotents giving the ranges.
For \(D F=\sum_s D W_s\), (5) gives logarithm zero in each corner.
The same is true globally by the rectangular intertwiner argument of C2025, adding the range columns to identify their direct sum with the original module.
It uses only that both restrictions and the original operator are logarithmically controlled, already proved before the comparison.
Hence \(DF\in\mathcal L^\times\).
It follows that \(F\) is an affiliated unit by injectivity and finiteness, and \(T_s=(DF)^{-1}D W_s\in\mathcal L\).
Now (5) on the same ranges and recombination prove (3), with \(p_i\) the sum of the traces of the ranges putting \(i\) first.
Only a vertex can minimize a linear functional uniquely.
The formula for Brown measures follows by scalar shifts.

The same proof works for arbitrary nonzero rescalings, because both the orientations and all commutation constants persist.
For \(W_i F^{-1}\) use
\[
               W_i F^{-1}=(W_i F W_i^{-1})^{-1}W_i .
\]
The changed sum uses positive scalar multiples of the \(W_s\), with the coefficient at \(i\) still one.
Hence the right normalized entries also belong to \(\mathcal L\) and admit the same corner evaluations by (5), using (6) for the corresponding rescalings.
This proves their joint formula.

### Two triples suffice

Take three noncollinear vectors.
If (2) holds for a single rescaling of the list, it holds for every rescaling.
Indeed for that initial \(F\) the coefficients \(F^{-1}W_i\) satisfy (1) of C2025 after indexing them by the three vertices, since the determinant of their exponent differences is nonzero.
The resulting commutation scalar is a nonzero integral power of \(q\) other than one.
The sum with the initial scalars is the identity.
Thus (2) of C2025 gives a unit of \(\mathcal L\) for any combination with all three coefficients nonzero.
Multiplying by its inverse changes the normalization as asserted.
This also gives the right normalization by the preceding conjugation formula.
Conversely apply the same argument to the adjoints for a right normalization, reversing the commutation scalar and taking adjoints back.
Both normalized triples admit the range decomposition of C2025.

Now suppose the two sum conditions hold and put
\[
       T_i^+=\left(\sum_l W_l\right)^{-1}W_i,\qquad
       T_i^-=\left(\sum_l W_l^{-1}\right)^{-1}W_i^{-1}.
\]
Write \(E_i^+,E_i^-\) for the corresponding idempotents of C2025.
They all commute.
Indeed the ratios for the second triple are nonzero multiples of inverses of those for the first.
Every idempotent thus commutes with the sums of ratios defining the other idempotents, so [C1988](Yin_C_A1988_v1.md#the-dichotomy) applies.
The product \(E_i^+E_i^-\) is zero.
Otherwise a ratio and its inverse are logarithmically controlled on this range, while conjugation by the other ratio in the same corner scales the first nontrivially.

On any nonzero intersection for \(E_l^+,E_r^-\) we have \(l\ne r\).
Let \(h\) be the remaining index.
Then
\[
                           X_{lh},\quad X_{hr},\quad
                    X_{lr}=X_{lh}X_{hr}
\]
belong to the corner logarithmic ring by C2025, since \(W_r W_h^{-1}\) is a scalar multiple of \(X_{hr}\).
The first two commute up to a nontrivial positive scalar.
Conjugation by their quotient scales both by the same nontrivial positive scalar, using its inverse as conjugator if needed to get a contraction factor.
These operators commute with the two idempotents.
Thus (5) applies to these forward ratios.
In this evaluation \(T_i^+\) gives \(\mathbf1_{i=l}\) and \(T_i^-\) gives \(\mathbf1_{i=r}\).
For the first triple factor out \(W_l\) from the sum on the left.
The remaining sum is one plus the other two forward ratios.
For the second use \(W_r^{-1}\), giving scalar multiples of forward ratios besides the constant.

For distinct \(i,j\), set \(Z=T_i^++T_j^-\).
On the whole space we have
\[
                Z(1+X_{ij})=
                       T_i^++T_j^++T_j^-+\theta T_i^-              \tag{7}
\]
for a positive scalar \(\theta\), since \(W_j^{-1} W_i^{-1} W_j=\theta W_i^{-1}\).
The right side is in \(\mathcal L\).
Its evaluation on each of the indicated intersections is strictly positive.
Indeed two distinct indices \(l,r\) cannot both avoid \(i,j\).
By (5) and recombination its logarithm is finite.
Its inverse multiplied by \(Z\) on the right gives \((1+X_{ij})^{-1}\in\mathcal L\), proving the converse.
In recombining here we use only the six pairwise disjoint idempotents in the algebraic decomposition, omitting zero ones.

### The projection calculation

Put \(W=(W_i)_i\) as a column, \(C=(W^*W)^{-1/2}\).
Here \(W_1=1\) ensures \(C\) is bounded.
The column \(W C\) is an isometry of initial support one, with range projection \(E\).
Consequently
\[
              B_t=H_t H_t^*,\qquad H_t=\Big(\sum t_i W_i\Big) C .
\]
These \(H_t\) are bounded affiliated units for \(t\ne0\).
Indeed the argument for the injectivity of every nonzero scalar combination in C2025 uses just the affiliated ratios and applies to this triple, or apply it directly to the bounded triple \(W_i C\) whose ratios are simultaneously conjugated by \(C\).
The three vectors are noncollinear.

For full \(t\), finiteness of \(\ell(H_t)\) is equivalent to the right sum condition at that rescaling.
In fact
\[
                W_i\Big(\sum t_j W_j\Big)^{-1}
                               =(W_i C) H_t^{-1}.
\]
Membership on the left for all \(i\) gives \(H_t^{-1}\in\mathcal L\) on multiplying the resulting column by \((WC)^*\).
The other implication uses boundedness of the column.
If some nonzero row, even with missing terms, gives finite logarithm, C2025 on the bounded triple gives finiteness for every full row.

By [C1990](Yin_C_A1990_v1.md#rotation-and-descent-to-the-group) the rotation cubed sends every member of this list to its inverse.
Thus the two sum conditions are equivalent here.
Their conjunction is equivalent to (1), which in turn is equivalent to the single resolvent property for \(Y_0\).
Indeed the three forward differences give \(Y_0,Y_1\) and a nonzero scalar multiple of \(Y_2\), and C1990 and C1988 transfer the resolvent property to the entire orbit.

Under that property the six invariant ranges in [C1990 (2)](Yin_C_A1990_v1.md#the-six-summands) each have trace \(1/6\).
The orders in (3) run over all six permutations with equal weights.
To see this write the ratios for the comparisons \(1\) to \(2\), \(1\) to \(3\) and \(2\) to \(3\) in that order.
Their choices are the signs for \(Y_0,Y_1,Y_2\), with their inverses corresponding to indices shifted by three.
Each of the six consecutive triples of C1990 gives a different choice, and all are total orders by the half-plane argument.
Thus each first index has weight \(1/3\).
Apply (3) for the right normalization to \(H_t H_{(1,1,1)}^{-1}\) and use \(\ell(B_t)=2\ell(H_t)\).
This proves (4) and the other alternative.
For the independent six-factor construction the failure of the single resolvent property is [C2003 (2)–(3)](Yin_C_A2003_v1.md#statement).

Finally the two given rows prescribe precisely the graph on affiliated columns, by solving for the second and third entries.
Adding \(t\) gives zero kernel by injectivity of \(H_t\).
For this square matrix \(K_t\), the first two outputs vanish on \(WC\) and the last output gives \(H_t\).
The trace of its singular projection up to any threshold is at least the corresponding trace for \(H_t\).
Indeed transport the latter low space by the isometry and compare dimensions against the complementary high spectral space for \(K_t\), as in [C1114](Yin_C_A1114_v1.md#argument).
Thus infinite negative logarithm for \(B_t\) gives infinite negative logarithm for \(K_t\).
This does not require bounded inverses of the two group-ring denominators.

## Current assessment

[Selected decision](#decision-reviewed-pairs-and-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:16 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pair and sum implications, evaluation (3) on both sides, converse for two triples, projection and integral matrix conclusions at order six. |
| argument | [Argument](#argument) | Common positive grading in (5), normalization (6), the six intersections, recombination via (7), graph and weights, the independent construction and integer transfer. |
| dependency | [C2025](Yin_C_A2025_v1.md#decision-reviewed-three-coefficients) | Three terms with common denominator, finite combinations, commuting idempotents, logarithmic corner entries, triangular linearization and recombination. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Dilation invariance of Brown measures and intertwiners with unbounded change of coordinates. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvents at all parameters, commuting idempotents, complementary signs and simultaneous half-plane condition. |
| dependency | [C1990](Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The lift, its rotation, pair directions and six equal invariant summands. |
| dependency | [C2003](Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Failure of the logarithmic resolvent test for the independent six-factor construction. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Specified direct power construction from three ordinary fractions. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Dimension comparison at a singular threshold, repeated here by isometry. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and determinant multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and the triangular rule on invariant subspaces. |

### Decision reviewed-pairs-and-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:22 |
| status | proved |
| reason | I accept the joint evaluation formula, the converse for two triples and the graph dichotomy after the independent check of both global and corner arguments. The negative application still requires ordinary fractions and does not settle their existence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pair and sum implications, evaluation (3) on both sides, converse for two triples, projection and integral matrix conclusions at order six. |
| argument | [Argument](#argument) | Common positive grading in (5), normalization (6), the six intersections, recombination via (7), graph and weights, the independent construction and integer transfer. |
| dependency | [C2025](Yin_C_A2025_v1.md#decision-reviewed-three-coefficients) | Three terms with common denominator, finite combinations, commuting idempotents, logarithmic corner entries, triangular linearization and recombination. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Dilation invariance of Brown measures and intertwiners with unbounded change of coordinates. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvents at all parameters, commuting idempotents, complementary signs and simultaneous half-plane condition. |
| dependency | [C1990](Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The lift, its rotation, pair directions and six equal invariant summands. |
| dependency | [C2003](Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Failure of the logarithmic resolvent test for the independent six-factor construction. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Specified direct power construction from three ordinary fractions. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Dimension comparison at a singular threshold, repeated here by isometry. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and determinant multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and the triangular rule on invariant subspaces. |
| review | [R1993](../audits/reviews/Yin_R_A1993_v1.md#finding) | Independent verification of the full statement and argument, all direct dependencies and the scope of the torsion-free application. |
