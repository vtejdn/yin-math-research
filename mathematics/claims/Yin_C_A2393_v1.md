---
author: Yin
---

# Which ranks are mixtures of division points?

For a unital ring an integer Sylvester rank has a division ring as its rational stalk.
A convex average can lose integrality even if all its constituents have this property.
On 29 December 2026 UTC I investigated [the proposed simplex and stalk test of A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
There is a test by projected equations for exactly this part of the spectrum.
Even among extreme ranks, the values on individual ring elements need not suffice.

## Statement

### Two tests on the same equations

Use [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) and [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) to read a unital ring \(R\) and its space \(P(R)\) of normalized Sylvester matrix ranks from the base spectrum.
Give ranks the pointwise topology.
Let \(X(R)\) be the subspace of ranks taking integer values on **all** matrices.
Equivalently they are the division points of [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts), the ranks with division rational stalk.

Use the positive primitive formulas of [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
Such a formula defines an additive subgroup on each left \(R\)-module by projecting a homogeneous system of finitely many linear equations.
For a possibly unnormalized rank \(\rho\), the dimension of a formula in \(n\) variables is
\[
  d_\rho(\{x:\exists y,\ Bx+Cy=0\})
                     =n\rho(1)-\rho([B\ C])+\rho(C).
\]
We write \(d=d_\rho\) and compute sums, intersections, products and matrix images of formulas on each module.
For every **one-variable** formula \(E\) and every \(m\times n\) matrix \(M\), form
\[
         A=M(E^n),\qquad B=\operatorname{im}M\cap E^m,
                  \qquad D=A\cap B.
\]
We ask for the two equalities
\[
                             d(A)=d(D)=d(B).
 \tag{1}
\]
They test invariance and solvability within \(E\), both up to dimension zero.
Each test uses just finitely many matrix ranks.

### The division face

1. A normalized rank passes all of (1) exactly when
   \[
                  \rho(M)=\int_{X(R)} \xi(M)\,d\mu(\xi)
                                    \qquad\text{for every }M
    \tag{2}
   \]
   for a regular Borel probability measure \(\mu\).
   The measure is unique.
   The ranks in (2) form a closed face \(F(R)\) of \(P(R)\), the closed convex hull of \(X(R)\).
   The compact space \(X(R)\) has a clopen basis.
   If nonempty, \(F(R)\) is a Bauer simplex with that space as its extreme boundary, affinely homeomorphic to its probability measures in the weak star topology.
   We allow the empty face and take the probability space of the empty set to be empty.
2. More generally, fix a single \(E\) and impose (1) only for that \(E\) and all \(M\).
   The resulting closed face consists precisely of the convex mixtures of ranks with \(d_\rho(E)=1\) and ranks with \(d_\rho(E)=0\), allowing one part absent.
   The two **unnormalized** parts of \(\rho\) in such a splitting are unique, of respective masses \(d_\rho(E)\) and \(1-d_\rho(E)\).
   The first part is
   \[
                             \rho_E(M)=d_\rho(M(E^n)).
    \tag{3}
   \]
3. The division face is natural under every unital ring map, by pushforward of measures along restriction of integer ranks.
   On commutative rings its extreme points give the ordinary prime spectrum as a set, with the constructible topology.
   This set-valued functor vanishes on \(M_n(\mathbb C)\) already for \(n=2\) and for all larger \(n\), whereas the full rank space there is a singleton and the base spectrum is nonempty.
4. Over every field \(k\) there are two faithful extreme ranks on \(k\langle x,y,z,t\rangle\) agreeing on **every scalar**.
   One belongs to \(F(R)\) and the other does not.
   They differ by \(1/2\) on a two by two matrix.
   Their rational stalks are a division ring and the dual numbers over that division ring, respectively.

## Argument

### Computing modulo zero dimension

We use the well-definedness, monotonicity, direct products and projection formula of C982.
They apply homogeneously by scaling.
For two formulas \(H,L\) in the same variables, apply the image and kernel formula to addition on \(H\times L\).
The kernel has dimension \(d(H\cap L)\) by its first projection.
Thus
\[
                  d(H+L)+d(H\cap L)=d(H)+d(L).
 \tag{4}
\]
Compare the valuation on formulas in [Liu and Zhang, Lemma 4.9](../audits/literature/LZ26/readme.md#yin).
Their Theorem C implies the general Choquet simplex result, but we will prove the face assertion and uniqueness directly.

Write \(H\subseteq_d L\) when \(d(H)=d(H\cap L)\), equivalently \(d(H+L)=d(L)\), and \(H=_d L\) for mutual inclusion in this sense.
The deficit \(d(H)-d(H\cap L)\) decreases when \(H\) shrinks or \(L\) grows, by (4).
For \(H\subseteq H'\) of equal dimension, adding the same formula preserves equality of dimensions by (4) and monotonicity.
Intersecting with the same formula does also by (4).
Likewise the dimensions of their images under the same matrix agree by subtracting kernel dimensions.
Replacing \(H\) first by \(H\cap L\) proves that \(\subseteq_d\) is preserved by these operations.
It is transitive, since for \(H\subseteq_d L\subseteq_d N\) one has \(d(H\cap L\cap N)=d(H\cap L)=d(H)\).
Products preserve the relation by additivity.
We may therefore use these inclusions in dimension comparisons.
The two tests in (1) are exactly
\[
                 M(E^n)\subseteq_d E^m,\qquad
           \operatorname{im}M\cap E^m\subseteq_d M(E^n).
 \tag{5}
\]
Each defect is nonnegative, continuous and affine on ranks, and its zero set is a closed face.

### Splitting at one formula

Fix \(E\) satisfying (5) for all matrices.
Put \(e=d(E)\).
Define \(\rho_E\) by (3), and set
\[
      \sigma(M)=d(\operatorname{im} M+ E^m)-m e .
\]
Then \(\rho_E+\sigma=\rho\) by (1), (4) and \(d(\operatorname{im}M)=\rho(M)\).
Both terms are nonnegative, vanish at zero, add on block sums and take the stated masses at the unit.
We check the other Sylvester axioms.

For \(\rho_E\), composing two matrices cannot increase the dimension of the first image, and that image is contained up to zero dimension in the appropriate power of \(E\) by (5).
Thus the product is bounded in rank by either factor.
For an upper block triangular matrix the last projection of its image on \(E\) gives the second diagonal image, and the kernel contains the first diagonal image.
Dimensions add under this projection, giving the triangular inequality.

For \(\sigma\), let \(H\) be the image of the right factor with \(n\) output coordinates and let \(M\) be the left factor with \(m\) outputs.
Monotonicity gives the bound by \(\sigma(M)\).
For the other bound take \(V=H+E^n\) and \(W=M^{-1}E^m\).
The image and kernel formula and (4) give
\[
 \begin{aligned}
 d(MH+E^m)-me &\le d(MV+E^m)-me \\
             &= d(V)-d(V\cap W)\\
             &\le d(V)-ne .
 \end{aligned}
\]
Indeed \(M(V\cap W)=MV\cap E^m\) and \(E^n\subseteq_d W\) by (5) and the image and kernel formula on \(E^n\).
The last expression is the rank of the right factor under \(\sigma\).
For a triangular matrix add \(E^m\) to its image before projecting to the second output block.
The projection gives the second diagonal image plus its power of \(E\), and the kernel contains the first diagonal image plus its power of \(E\).
Subtracting the two masses gives the required inequality.
This proves both unnormalized rank assertions, with zero mass giving the zero rank by the matrix size bound.

For every \(n\)-variable formula \(H\) we have
\[
                        d_{\rho_E}(H)=d_\rho(H\cap E^n).
 \tag{6}
\]
Write \(H=\{x:\exists y,\ Bx+Cy=0\}\) with \(l\) witness variables and \(m\) equations.
By (3),
\[
 d_{\rho_E}(H)= ne-d(BE^n+CE^l)+d(CE^l)
              = ne-d(BE^n)+d(BE^n\cap CE^l).
\]
Using \(BE^n\subseteq_d E^m\) and \(CE^l=_d\operatorname{im} C\cap E^m\) we can replace \(CE^l\) by \(\operatorname{im} C\) in the last intersection.
The image and kernel formula for \(B\) restricted first to \(E^n\) and then to \(H\cap E^n\) proves (6).
In particular \(d_{\rho_E}(E)=e\) and \(d_\sigma(E)=0\).

Conversely \(d_\rho(E)=0\) or \(1\) for a normalized rank implies (1) since the powers of \(E\) then agree in dimension with zero or the whole space.
In the first case (3) gives zero, and in the second it gives the original rank.
This proves the asserted face description, since (1) is affine.
It also proves uniqueness of its two parts by applying the linear formula (3) to any such decomposition.

### Identifying the boundary and the measure

For a division point, dimensions of projected equations are ordinary dimensions over the target division ring, evaluated on that ring as a left \(R\)-module and using right vector spaces.
Indeed matrix images and projections give the displayed dimension formula over a division ring by elimination.
Conversely for any ring the full-matrix localization modulo zero rank, as in [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units), converts an integer rank to a faithful integer rank with full square matrices invertible.
The border formula of C844 preserves integrality, so every nonzero scalar there is a unit.
This justifies the division description for all unital rings.
The totality of integer ranks is closed, with clopen level sets for each matrix, so \(X(R)\) is compact with a clopen basis by product compactness.

In particular division points have only zero and one as unary dimensions.
A rank admitting only these unary values is integral.
Indeed project the formula \(\operatorname{im}M\) to its first coordinate and repeat on the kernel of that projection, omitting the fixed zero coordinate each time.
The unary dimensions sum to \(\rho(M)\).
Furthermore every integer rank is extreme, since in a nontrivial convex decomposition all its unary dimensions, being at endpoints of \([0,1]\), must agree in both terms.
They determine the whole rank by the projection argument.

The intersection of the faces (1) contains all these integer ranks.
Any of its extreme points is extreme in \(P(R)\), so (6) and the splitting force every unary dimension to be zero or one.
This proves that the extreme points of that intersection are exactly \(X(R)\).
The intersection is their closed convex hull.
For completeness, in a nonempty compact convex set here any continuous linear functional attains its maximum on a face containing an extreme point.
Choose a minimal nonempty compact face inside the maximizing face by intersecting chains.
If this minimal face had two different points some coordinate would separate them and maximizing that coordinate would give a proper nonempty compact subface.
Separation from a closed convex hull now gives the assertion.

On \(X(R)\) the functions \(d(E)\) for unary \(E\) separate points and are clopen indicators.
Their products are the indicators \(d(E\cap E')\) by the one-dimensional interpretation.
Their span contains the constants and by compactness contains every clopen indicator, since finite Boolean combinations of the separating tests form a basis.
Thus their span is uniformly dense in the real continuous functions there.
Each test is a constant plus a difference of two matrix ranks.
Integrating the matrix values consequently determines the measure uniquely by [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures).
The probabilities form a compact space by the identification with normalized positive functionals and product compactness.
Their image is closed, convex and contains the integer ranks, and is contained in the intersection by (1).
This proves (2) and the affine homeomorphism.
Restriction along a unital ring map preserves integer ranks, and evaluating each matrix proves the pushforward assertion.

### Why the prime spectrum obstruction remains valid

For commutative \(R\) the image of a map into a division ring is a commutative domain, and the division ring it generates is its fraction field.
Thus \(X(R)\) identifies naturally with the primes of \(R\).
The constructible topology here is generated by membership and nonmembership of each element in a prime.
These tests are scalar rank levels, and conversely every matrix rank level is a finite Boolean combination of such tests on minors.
This gives the claimed topology.

Theorem 1.1 of [Reyes](../audits/literature/Rey12/readme.md#yin) excludes nonempty values at \(M_n(\mathbb C)\), \(n\ge3\), for set-valued contravariant functors extending the prime spectrum naturally on commutative rings.
The integer points meet that hypothesis.
Directly, for all \(n\ge2\) a normalized rank assigns \(1/n\) to each diagonal matrix unit.
Indeed equivalent coordinate projections have equal rank by the product inequality and orthogonal idempotents add in rank, since \(\operatorname{diag}(e,f)\) and \(e+f\) factor through each other by the row and column of \(e,f\).
Every rectangular block matrix reduces by complex row and column operations on its underlying scalar matrix to a partial identity.
These operations are invertible block matrices over \(M_n(\mathbb C)\).
Block sums and a partial last block thus give exactly ordinary complex rank divided by \(n\), which itself satisfies the axioms.
So there is just one rank and no integer point.
The full rank functor has more points than the prime spectrum even on \(\mathbb C\times\mathbb C\), by mixing its two projections.
The compact base construction likewise makes no such set-valued identification on commutative rings.
For instance on the field of three elements its additive character group has three elements and two visible points, whereas the prime spectrum has one point.
The full contravariant arrows act on the compact groups.
Their restrictions need not map all visible points to visible points.
This explains the scope of the comparison using just the hypothesis of the obstruction.

### Two extreme ranks with the same scalar values

Let \(K=k(X_i,Y_i,Z_i:i\in\mathbb Z)\) be a commutative field of independent rational variables.
Use Laurent series in \(s\) with coefficients on the left, exponents bounded below and multiplication \(s c=\alpha(c)s\) for the shift of subscripts by one.
This gives a division ring since the shift is an automorphism and, after factoring out the leading monomial, the geometric series gives a two-sided inverse coefficientwise.
Write
\[
           a=X_0s,\qquad b=Y_0s,\qquad c=Z_0s,
                \qquad h=ab^{-1}c=(X_0Z_0/Y_0)s.
\]
Let \(D_0\) be the division subring generated by \(k,a,b,c\).
The map
\[
             k\langle x,y,z,t\rangle\longrightarrow D_0,\qquad
                  (x,y,z,t)\longmapsto(a,b,c,h)
\]
is injective.
A word of length \(l\) gives the product of one of four distinct Laurent monomials at each of the subscripts \(0,\ldots,l-1\), times \(s^l\).
These choices can be read separately at every subscript.
Hence distinct words are linearly independent over \(k\).

Use this evaluation for the first rank.
For the second, put \(L=D_0[\epsilon]/(\epsilon^2)\) with central \(\epsilon\), replace \(h\) by \(h+\epsilon\), and use right \(D_0\)-dimension of matrix images on columns of \(L\) divided by two.
This is a Sylvester rank by the vector space axioms, including the triangular inequality by projection to the second output block.
Every nonzero original scalar has nonzero reduction and is therefore a unit in \(L\), giving identical faithful scalar ranks.
The matrix
\[
                             \begin{pmatrix} y&z\\ x&t\end{pmatrix}
\]
has ranks \(1\) and \(3/2\), respectively, by elimination at \(b\).

The second rational stalk is \(L\).
The rank on \(L\) is faithful and full square matrices over it are invertible, since a bijective right \(L\)-module map has a right \(L\)-linear inverse.
The map from the full-matrix localization therefore exists, and the rank on it is the one forced by the border formula.
Its kernel consists precisely of the elements of extended rank zero.
Its image in \(L\) contains \(D_0\) because full matrices over the stalk are invertible, in particular the nonzero constants from \(D_0\) already reached at each step of division generation.
It consequently contains \(\epsilon\) and equals \(L\).
The first stalk is \(D_0\) by division generation.

In any convex decomposition of the second rank each component inverts the same prescribed full matrices in its own stalk.
It therefore extends as a rank to their common localization.
The original weighted sum agrees there with the extended rank by the border formula.
Hence each component vanishes on all elements of extended rank zero and descends to \(L\), by subadditivity and inserting entries.
On \(L\) any normalized rank has value at most \(1/2\) at \(\epsilon\).
Indeed the matrix
\(\left(\begin{smallmatrix}\epsilon&1\\0&\epsilon\end{smallmatrix}\right)\)
has rank at least twice that value by triangularity and rank exactly one by pivoting at the unit.
Moreover every matrix over \(L\) reduces to a diagonal of ones, copies of \(\epsilon\) and zeros.
Eliminate unit entries first.
All remaining entries belong to \(\epsilon D_0\), where constant row and column operations suffice.
Thus the value at \(\epsilon\) determines the rank.
Our extended rank attains \(1/2\), so both components are that rank.
This proves extremality, and the nonintegral value rules out membership in the division face.

## Current assessment

[Selected decision](#decision-reviewed-numbered-results-only)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:20 |
| status | open |
| reason | The closed face, the two-part splitting test and the example at two extreme ranks await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two linear tests, the closed face, unary splitting, naturality and the scalar counterexample. |
| argument | [Argument](#argument) | Dimensions on the subgroup and quotient, clopen tests, measures, functor comparison and the dual number example. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Base ring, its additive characters and visible points. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Recovery of normalized Sylvester rank spaces with their topology and arrows. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Well-defined dimensions of positive primitive formulas and dimension identities under projection and matrix images. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Full-matrix localization with a faithful rank after dividing out rank zero. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Border computation of ranks, division points and rational stalks. |
| support | [LZ26](../audits/literature/LZ26/readme.md#yin) | Lemma 4.9 on the valuation and comparison with Theorem C for the full simplex. |
| support | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Appendix A.3 on regular probabilities for compact Hausdorff spaces. |
| support | [Rey12](../audits/literature/Rey12/readme.md#yin) | Theorem 1.1 and the comparison of set-valued functors. |

### Decision reviewed-numbered-results-only

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:30 |
| status | proved |
| reason | I accept only the four numbered conclusions. The ancillary assertion denying preservation of visibility is false by the unit equation of C2346. It is not used in their deductions. Use the corrected proof in v2 for the whole comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two linear tests, the closed face, unary splitting, naturality and the scalar counterexample. |
| argument | [Argument](#argument) | The proof of the four assertions only, excluding the incorrect aside on visibility in the prime spectrum comparison. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Base ring, its additive characters and visible points. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Recovery of normalized Sylvester rank spaces with their topology and arrows. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Well-defined dimensions of positive primitive formulas and dimension identities under projection and matrix images. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Full-matrix localization with a faithful rank after dividing out rank zero. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Border computation of ranks, division points and rational stalks. |
| support | [LZ26](../audits/literature/LZ26/readme.md#yin) | Lemma 4.9 on the valuation and comparison with Theorem C for the full simplex. |
| support | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Appendix A.3 on regular probabilities for compact Hausdorff spaces. |
| support | [Rey12](../audits/literature/Rey12/readme.md#yin) | Theorem 1.1 and the comparison of set-valued functors. |
| review | [R2363](../audits/reviews/Yin_R_A2363_v1.md#finding) | Independent check of all four conclusions, excluding the incorrect ancillary sentence. |
| review | [R2369](../audits/reviews/Yin_R_A2369_v1.md#finding) | Check of the isolated change in v2 and its effect on the four deductions. |
