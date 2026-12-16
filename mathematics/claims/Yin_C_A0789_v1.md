---
author: Yin
---

# Detecting a complex central obstruction by integer matrices on direct powers

For [A0003](../tasks/Yin_T_A0003_v3.md#contract), [C778](Yin_C_A0778_v1.md#statement) leaves a possible obstruction in transcendental central elements even at finite rank denominator.
Here an alternating determinant made from these elements has a kernel of intermediate trace on a direct power.
This uses ordinary complex linear independence of functions before cutting down to the set on which they become dependent.
The resulting test needs only the integral matrices on the powers.
The growth estimate of [C455](Yin_C_A0455_v1.md#statement) then applies over the rational field, and a separate finite estimate requires no constants depending on the Fourier coefficients.

## Statement

For a countable discrete group \(J\) write \(M_J=\mathcal N(J)\) in the left regular representation and \(U_J=L^0(M_J)\).
Use the group trace \(\tau\) and its sum on matrix diagonals.
Write \(T_J\) for the trace-preserving expectation onto \(Z(M_J)\), also summed on matrix diagonals.
For a conjugation-stable subfield \(k\) of \(\mathbb C\) let \(D_k(J),R_k(J)\) be the actual division closure and \(*\)-regular closure of \(kJ\) in \(U_J\).
Use \(d_k(J)=d\) when the additive group of ranks of finite matrices over \(kJ\) is \(d^{-1}\mathbb Z\) with \(d\) a positive integer, and \(d_k(J)=\infty\) otherwise.
For \(k=\mathbb Q\) we may use integral matrices, by clearing denominators.
Omission of \(k\) means complex coefficients.
The [index of nilpotence](Yin_C_A0409_v1.md#statement) \(\iota\) concerns scalar elements.

Let \(G\) be finitely generated and torsion-free.
For the first assertion suppose
\[
                         B=\iota(R(G))<\infty.
\]
No upper bound is required on any higher power.

1. If \(R(G)\) has a nontrivial central projection, then for some \(m\ge1\) so does \(R_k(G^m)\).
   Consequently some finite matrix \(X\) over \(k[G^m]\) has nonscalar \(T_{G^m}(\pi_{\ker X})\).
   If the latter tests are scalar for **integral** matrices on every power, then
   \[
                 D(G)=R(G)\simeq M_B(L),\qquad d(G)=B               \tag{1}
   \]
   for a division ring \(L\).
   In particular solvability of [equation (1) of A0003](../tasks/Yin_T_A0003_v3.md#contract) suffices for the existence of a lift with upper limiting contraction probability strictly above \(1/2\).
   The converse implication for an input always holds.
   We do not require the matrix size \(B\) in (1) to be one.

2. Without any bound on \(B\), suppose a nontrivial projection belongs to \(R_k(G^m)\cap M_{A_1\times\cdots\times A_m}\) for abelian subgroups \(A_i\le G\).
   This includes every nontrivial central projection of \(R_k(G^m)\).
   Define
   \[
         a_n=\prod_{j=0}^{n-1}(2^j+1),\qquad
         h_1=2,\qquad h_n=8\prod_{j=2}^{n-1}(2^j+1)\quad(n\ge2).
   \]
   For every \(n\ge1\) there are at least \(a_n\) pairwise orthogonal nonzero scalar projections in \(R_k(G^{m+n-1})\).
   There is a nonzero scalar projection there of trace at most \(1/h_n\), so
   \[
       d_k(G^{m+n-1})\ge h_n,\qquad
        \liminf_{j\to\infty}\frac{\log_2 d_k(G^j)}{j^2}
                                               \ge \frac58 .        \tag{2}
   \]
   The asymptotic estimate uses [C455 (16)](Yin_C_A0455_v1.md#a-further-phase-estimate), independently of the finite estimates.
   The number of positive joint events in (4) is at least \(a_n\) and also at least \(2^{(5/8)n^2-O(n)}\), and their smallest probability is at most \(1/h_n\).

3. Thus (1) holds if \(B<\infty\) and the lower limit in (2) for the **integral** ranks is less than \(5/8\).
   For a test on just one power using complex ranks, \(d(G^n)<h_n\) for some \(n\) suffices for (1) without a separate assumption on \(B\).
   In particular \(d(G^2)<8\) suffices.

The hypothesis \(B<\infty\) alone does not enter the argument as a bound on the number of central projections.
We obtain no unconditional upper bound for the growth in (2) and no decision for all torsion-free groups.

## Argument

### Passing to the smaller center

Assume \(B<\infty\).
First suppose \(R_k(G)\) has no central projections except zero and one.
For any nonzero scalar projection \(p\in R_k(G)\), its central support in \(M_G\) belongs to \(R_k(G)\).
Indeed [C420 (2)](Yin_C_A0420_v1.md#word-balls-and-central-projections) expresses it as a finite join of group conjugates of \(p\).
Finite joins are range supports of rows, computed by the same operations over the smaller regular closure.
Thus the central support is one.
The central trace gap in [C409 (1)–(3)](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index), applied over \(\mathbb C\) with both groups equal to \(G\), gives \(T_G(p)\ge 1/B\).
Consequently \(\tau(p)\ge1/B\).

Splitting principal ideals as in [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) gives a semisimple Artinian ring, with at most \(B\) minimal summands in its regular module.
Indeed the gap bounds the length of any chain of nested principal right ideals, by the projections of the differences.
Every central idempotent is a projection, by commuting it with its range projection.
Hence
\[
                   S=R_k(G)=M_l(V),\qquad F=Z(S)=Z(V)
\]
for a division ring \(V\).
The elements of \(F\) are central affiliated operators since they commute with the group unitaries, as in [C778](Yin_C_A0778_v1.md#the-two-regular-closures).

Suppose now there are no nontrivial central projections in any \(R_k(G^m)\).
We claim every nonzero element of the **actual** span
\[
                               T=\mathbb C F\subset U_G
\]
is an affiliated unit.
For \(0\ne z\in T\) write \(z=\sum_{i=1}^m c_i u_i\) with the \(u_i\in F\) linearly independent over \(\mathbb C\) as affiliated operators, and \(0\ne c\in\mathbb C^m\).
On \(G^m\) form
\[
                     w=\det\big(u_i^{(j)}\big)_{j,i=1}^m,           \tag{3}
\]
where the superscript denotes the coordinate copy.
This is central in \(R_k(G^m)\) and nonzero by [C96, affiliated alternation](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings).
If \(p=\pi_{\ker z}\ne0\), the product of its coordinate copies has trace \(\tau(p)^m>0\).
On that product the same nonzero scalar column \(c\) is killed by the matrix in (3), so \(w\) vanishes there, by the adjugate formula.
In particular the kernel projection of \(w\) is central, nonzero and proper in \(R_k(G^m)\), a contradiction.
Only this last projection must belong to the smaller ring.
The argument uses no independence over a field containing all scalars detectable on powers.

### Rank comparison over the actual scalar span

We explain why the unit property of \(T\) forces the complex regular closure to be simple Artinian under the bound on \(B\).
This also handles the possibility that \(d(G)\) has not yet been shown finite.
Let \(K_*=\operatorname{Frac}(T)\subset U_G\), a field of central affiliated operators whose nonzero elements are invertible on every nonzero central cut.
For each field \(F\subseteq K\subseteq K_*\) finitely generated over \(F\), choose a transcendence basis \(t\) of \(K/F\).
Use the algebra of [C778 (4)–(5)](Yin_C_A0778_v1.md#central-variables-and-common-denominators).
In particular \(S\otimes_F K\) is simple by the shortest tensor argument.
Its actual evaluation on every nonzero central cut is injective by unitality.
The central polynomial ring \(V[t]\) is a left and right Ore domain with division ring of fractions \(V(t)\).

For \(0\ne v\in V[t]\), put \(P=v I_l\in S[t]\) in the chosen matrix presentation.
The actual image is in \(R(G)\), since \(T\subset R(G)\) and affiliated units in that ring have inverses there.
Suppose its kernel projection \(p\) is nonzero.
By C420 there is a finite set \(W\subseteq G\) for which the join of the range supports of \(gp\), \(g\in W\), is the nonzero central support \(z_0\) of \(p\).
In \(M_l(V(t))\) take a common left denominator \(0\ne u\in V[t]\) of all entries of all \(gP^{-1}\), \(g\in W\).
Then
\[
                   (u I_l)g=C_gP,\qquad C_g\in S[t].
\]
These polynomial identities hold under evaluation.
Thus \(u I_l\) kills all \(gp\) and vanishes on \(z_0\), contradicting injectivity on that cut.
Consequently \(P\) is an affiliated unit.
This proves the embedding of \(M_l(V(t))\) by actual fractions.

The subring generated by this matrix ring and \(K\) is therefore
\[
                   A_K=M_l(V(t))\otimes_{F(t)} K .
\]
Indeed the abstract ring is simple Artinian by the argument of C778 (5).
It has finite length over \(M_l(V(t))\), and every nonzero two-sided ideal meets the simple unital subring \(S\otimes_F K\) by clearing left denominators.
Thus its evaluation is injective.
The image is in \(R(G)\).
Every element of \(A_K\) can be written as \((u I_l)^{-1}Y\) with \(0\ne u\in V[t]\) and \(Y\in S\otimes_F K\).
Consequently this ring is contained in \(A_{K'}\) whenever \(K\subseteq K'\), even with different choices of bases.
In fact \(u I_l\) belongs to that larger ring and an affiliated unit lying in a simple Artinian subring with the same identity is a unit there, since a singular square matrix over a division ring has a nonzero right annihilator.

Take the directed union over fields \(K\) stable under adjoints, which suffice by adjoining the finitely many conjugate elements as well.
Each \(A_K\) is closed under adjoints, since \(S\otimes_F K\) is and adjoints of the inverted denominators are again affiliated units in the original tensor image.
Each is closed under relative inversion by the [idempotent and support calculation in C783](Yin_C_A0783_v1.md#translates-on-a-central-part), which uses only a regular \(*\)-subring in the affiliated algebra here.
Thus the union is a \(*\)-regular ring containing \(\mathbb CG\) and equals \(R(G)\).
A central projection of this union is central in a stage containing it and hence trivial.
Repeating the first paragraph for \(k=\mathbb C\) gives a simple Artinian complex regular closure.
Its size is \(B\), since nilpotent matrices over a division ring have index at most their size and the shift attains that size.
Equivalent primitive idempotents have equal traces of their range projections and the sum is one.
By the dimension group calculation of C399 v4, \(d(G)=B\).
The [single block case of C775](Yin_C_A0775_v1.md#decision-reviewed-radical) gives (1).

The contrapositive gives the first assertion.
A nontrivial central projection \(q\in R_k(G^m)\) has \(T_{G^m}(q)=q\).
By [C399 v4 (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) on every central cut, this equals a difference of the center-valued kernel traces of two matrices over \(k[G^m]\).
Thus one of those traces is nonscalar.
For \(k=\mathbb Q\) clear the denominators of each matrix.
Finally [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) detects membership in \(R(G)\) and the [strict test in C174](Yin_C_A0174_v1.md#decision-angular-contractivity) detects membership in \(D(G)\) with exactly the stated lifting quantifier.

### The finite number of refinements

Let \(p\) be as in part 2.
For a central projection we may take each \(A_i\) equal to the subgroup of elements of \(G\) with finite conjugacy class.
Indeed the Fourier coefficients are constant on conjugacy classes and square summable, and this subgroup is abelian by [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
Permute the factors so that some nonzero Fourier coefficient has nonidentity first coordinate.
Use the [Fourier representation and sections of C455](Yin_C_A0455_v1.md#using-coordinates-from-projections-on-different-powers).
The projection is a binary function \(f_y(x)\) on the product of the compact abelian dual \(K=\widehat{A_1}\) and the dual of the remaining factors, with product Haar probability.
For a set of \(y\) of positive measure, \(f_y\) is nonconstant up to null sets by the chosen coefficient.
With one factor only, \(y\) is trivial.

Send the first group coordinate diagonally to a nonempty subset of \(n\) new positions and leave the other \(m-1\) in their own separate positions.
These injective group homomorphisms preserve ranks and relative inverses by the actual subgroup inclusions of C399 v4.
The resulting projections are in \(R_k(G^{m+n-1})\) and commute.
Their joint values for independent Haar points \(x_i\) and \(y\) are
\[
                  \left(f_y\left(\prod_{i\in S}x_i\right)\right)_{
                       \varnothing\ne S\subseteq\{1,\ldots,n\}} .    \tag{4}
\]
Every positive probability pattern gives a nonzero projection in that ring by taking the appropriate product with complements.
Its trace is the probability of the pattern.

Fix a nonconstant section \(f=f_y\).
There are infinitely many nonidentity \(a\in A_1\) with nonzero Fourier coefficient in \(f\).
Otherwise the function is a trigonometric polynomial on a finite torus, using the [finitely generated free abelian group of its frequencies](../literature/pdf/Hun74.pdf#page=102) and the Haar marginal there.
Its idempotent identity holds everywhere by continuity, making it constant by connectedness.

For \(j\ge1\) put \(N=2^{j-1}\).
For almost every \(x_1,\ldots,x_{j-1}\), the following \(N+1\) functions of \(x\) are linearly independent over \(\mathbb C\),
\[
       1,\qquad f\left(x\prod_{i\in S}x_i\right)
                              \quad(S\subseteq\{1,\ldots,j-1\}).
\]
Indeed choose \(N\) distinct nonidentity frequencies \(a_b\) with nonzero coefficients.
Taking these Fourier coefficients reduces the test for the \(N\) translates to the determinant of
\[
                   \left(\prod_{i\in S}x_i(a_b)\right)_{b,S}.
\]
Choose \(v\in K\) with the \(v(a_b)\) distinct.
Almost every \(v\) works because each nontrivial difference frequency has infinite order and thus uniform value on the circle.
At \(x_i=v^{2^{i-1}}\) the matrix, after ordering the columns, is a Vandermonde matrix at those distinct points, with powers zero through \(N-1\).
Its determinant is nonzero since a polynomial of degree below \(N\) cannot have \(N\) distinct roots unless zero.
Thus the determinant is a nonzero trigonometric polynomial, almost everywhere nonzero by induction on the variables on the finite torus of its frequencies.
As all the chosen frequencies annihilate the constant term under Fourier pairing, this proves independence including the constant.

The finite list of translates must therefore have at least \(N+1\) distinct values of positive probability in \(x\), since all the functions are constant on the atoms of that list.
Group the entries in (4) by \(j=\max S\).
Every positive pattern of the preceding rows has at least \(2^{j-1}+1\) positive extensions, by conditioning on those input coordinates and then integrating.
Only finitely many possible patterns occur.
This proves the lower bound \(a_n\) for each nonconstant section.
It passes to the whole list because outside a null set of \(y\) no pattern of zero total probability occurs with positive conditional probability.

For \(n=1\) the two positive patterns give the asserted trace bound.
For \(n\ge2\) consider the event \(f_y(x_1)=1,\ f_y(x_2)=0\).
Its probability is positive and at most \(1/4\), by integrating \(t_y(1-t_y)\) for \(t_y=\int f_y\).
For every nonconstant section the two possible values of \(f_y(x_1x_2)\) occur with positive conditional probability on that event.
Indeed let \(E=\{x:f_y(x)=1\}\).
If the product always belongs to \(E\) up to null sets on \(E\times E^c\), almost every \(x_2\in E^c\) preserves \(E\) under translation up to null sets, by inclusion and equality of measures.
For the opposite value almost every \(x_1\in E\) preserves \(E^c\).
Either conclusion is impossible, since a period must take the value one at a fixed nonzero nonidentity Fourier frequency of \(f_y\), a null condition.
At least one of the two resulting patterns thus has probability at most \(1/8\).
Any positive extension of this pattern requires a nonconstant section up to null sets.
The preceding refinement bound therefore still applies after integrating over \(y\), at every \(j\ge3\).
Taking a smallest positive child at each step proves the bound \(1/h_n\).
By C399 v4 (8) its trace belongs to the indicated rank group, proving the first inequality in (2).

### The growth test

Choose a single nonconstant section as above on which for every \(n\) all positive patterns have positive total probability.
The countable intersection of the full measure conditions permits this choice.
By [C455 (16)](Yin_C_A0455_v1.md#a-further-phase-estimate) for this one binary function with one nonzero nonidentity frequency, its number of positive patterns is at least
\[
                              2^{(5/8)n^2-O(n)} .
\]
This estimate concerns just the Haar functions, independently of the field generating the original projection.
The corresponding orthogonal projections belong to the smaller ring because (4) was constructed there before taking a section.
Their traces sum to at most one, and at finite denominator each is at least \(1/d_k(G^{m+n-1})\).
The fixed shift \(m-1\) does not change the quadratic coefficient in the lower limit.
This proves (2).

Now apply the first assertion with \(k=\mathbb Q\) to a hypothetical nontrivial complex central projection.
The growth test excludes it under the hypothesis of part 3, and the single-block argument gives (1).
For the one-power test, \(d(G)\) is finite by subgroup inclusion, so \(R(G)\) is semisimple Artinian and \(B\) is finite.
A nontrivial central projection would contradict the first inequality in (2) for \(m=1\) and \(k=\mathbb C\).
This gives the remaining conclusion.

## Current assessment

[Selected decision](#decision-reviewed-integral-detection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:51 |
| status | open |
| reason | The integral detection theorem, the small finite projection and the two growth tests await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, including the strict probability conclusion and the distinction between rational and complex tests. |
| argument | [Argument](#argument) | Central affiliated determinant, recovery of the complex ring, sections, refinement count and growth. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Finite joins for central supports in the complex ring, used also for projections over the smaller ring. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central gap on a nonzero support under bounded nilpotence. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroup inclusions, finite systems on cuts, principal ideals, block sizes and the abelian subgroup of finite conjugacy classes. |
| dependency | [C778](Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Centrality in the affiliated algebra, the simple tensor ring and the two common denominator arguments in (4)–(5). |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Nonzero spatial determinant of a complex independent list of commuting affiliated entries. |
| dependency | [C783](Yin_C_A0783_v1.md#translates-on-a-central-part) | Relative inversion in an embedded regular ring closed under adjoints. |
| dependency | [C775](Yin_C_A0775_v1.md#decision-reviewed-radical) | Equality of the actual complex closures when the regular closure has just one simple Artinian block. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation characterizes the regular closure for the same affiliated input. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | The strict contraction probability threshold characterizes the division closure. |
| dependency | [C455](Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) | Fourier representation, diagonal copies with the other coordinates held fixed, and the one-frequency estimate (16) for a single nonconstant section. |

### Decision reviewed-integral-detection

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:01 |
| status | proved |
| reason | The actual central determinant detects a nonzero combination which vanishes on a nonzero cut. The finite translate argument recovers the full complex ring under bounded nilpotence. The section calculation gives the stated finite and asymptotic bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, including the strict probability conclusion and the distinction between rational and complex tests. |
| argument | [Argument](#argument) | Central affiliated determinant, recovery of the complex ring, sections, refinement count and growth. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Finite joins for central supports in the complex ring, used also for projections over the smaller ring. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central gap on a nonzero support under bounded nilpotence. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroup inclusions, finite systems on cuts, principal ideals, block sizes and the abelian subgroup of finite conjugacy classes. |
| dependency | [C778](Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Centrality in the affiliated algebra, the simple tensor ring and the two common denominator arguments in (4)–(5). |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Nonzero spatial determinant of a complex independent list of commuting affiliated entries. |
| dependency | [C783](Yin_C_A0783_v1.md#translates-on-a-central-part) | Relative inversion in an embedded regular ring closed under adjoints. |
| dependency | [C775](Yin_C_A0775_v1.md#decision-reviewed-radical) | Equality of the actual complex closures when the regular closure has just one simple Artinian block. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation characterizes the regular closure for the same affiliated input. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | The strict contraction probability threshold characterizes the division closure. |
| dependency | [C455](Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) | Fourier representation, diagonal copies with the other coordinates held fixed, and the one-frequency estimate (16) for a single nonconstant section. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76, applied to a finitely generated torsion-free group of frequencies as in C455. |
| review | [R741](../audits/reviews/Yin_R_A0741_v1.md#finding) | All three parts, including the strict probability threshold, the simple ring calculation and the use of C455 and Hungerford for the Haar sections. |
