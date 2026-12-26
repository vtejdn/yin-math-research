---
author: Yin
---

# Factoring the middle term of a product through the two adjacent intersections

Let three affiliated units supported on three subgroups multiply to the identity.
Suppose the middle unit is a left fraction of two group-ring elements.
When both adjacent intersections are locally indicable, that fraction is a product of two rational units on the adjacent intersections with a single group element between them.
There is no normality condition or condition on the action on the triple intersection.

I obtained the result on 26 December 2026 UTC for Yin's [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the periodic equations of [C1922](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) this excludes locally indicable adjacent intersections.
It uses the exact product, whereas the exclusions in [C1930](Yin_C_A1930_v1.md#statement) and [C1933](Yin_C_A1933_v1.md#statement) apply already to a positive congruence with their extra assumptions.
The main step is to take a single nonzero coefficient after normalizing the product to three unitaries.
This gives a linear equation on two subgroups with affiliated unknowns.
A finite set of cosets of their intersection then suffices to find a rational solution.

## Statement

Let \(\Gamma\) be a discrete group with subgroups \(H_i\), indexed by \(\mathbb Z/3\).
Use left convolution, the canonical tracial state, \(M_L=\mathcal N(L)\), \(U_L=L^0(M_L)\) and the actual division closure \(D_L\) of \(\mathbb C L\) in \(U_L\).
Let \(Y_i\in U_{H_i}^\times\) satisfy
\[
                        Y_2Y_1Y_0=1 .
\]
Write
\[
            J=H_0\cap H_1,\qquad K=H_1\cap H_2,\qquad Y_1=a^{-1}b,
                      \qquad a,b\in\mathbb C\Gamma                      \tag{1}
\]
with \(a,b\) acting injectively.
They need not be supported on \(H_1\).

If \(J,K\) are locally indicable, there exist
\[
         t\in H_1,\qquad c\in D_J^\times,\qquad d\in D_K^\times,
                     \qquad \boxed{\quad Y_1=d\,t\,c^{-1}.\quad}      \tag{2}
\]
The double coset \(KtJ\) is unique.
Both \(Y_1\) and its inverse have finite trace of the positive logarithm of their modulus.
The same result holds for the other positions by cyclic permutation with the corresponding hypotheses.

Here is the exact coefficient hypothesis sufficient for the factorization.
For \(t\) obtained in (4) below set \(L=t^{-1}Kt\) and \(D=J\cap L\).
It suffices that \(D_J,D_L\) be division rings and that the two algebraic multiplication maps
\[
                D_I\otimes_{D_D} U_D\longrightarrow U_I,\qquad
                       r\otimes z\longmapsto rz\quad(I=J,L)             \tag{3}
\]
be injective.
For the logarithmic assertion require also that all nonzero elements of \(D_J,D_L\) and their inverses have the indicated integrability.
These tests can be imposed for all \(t\in H_1\) in advance.
The argument for (2) also works with a common adjoint-stable coefficient field in place of \(\mathbb C\) when the entries \(a,b\), the division closures and (3) are taken over that field.

For group automorphisms \(\alpha^2=\beta^3=\mathrm{id}\) and \(u\in\mathbb Z\Gamma\) acting injectively, put \(X=\alpha(u)^{-1}u\).
If \(X\in U_H^\times\) and \(\beta^2(X)\beta(X)X=8\), then
\[
                   H\cap\beta^2 H \ \text{is not locally indicable}.
\]
Thus it contains a nontrivial finitely generated subgroup with finite abelianization.
There is no torsion-free or integer-rank hypothesis on the ambient group in this implication.

## Argument

### One coefficient of the other two factors

Use the [actual subgroup inclusions of C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The expectation onto a subgroup algebra restricts Fourier coefficients.
In particular its restriction to a second subgroup algebra has image in their intersection.
By [C1926 (3)](Yin_C_A1926_v1.md#three-factors), for \(N_i=H_{i-1}\cap H_i\) there are positive units \(P_i\in U_{N_i}\) such that
\[
                  W_i=P_{i+1}^{-1/2}Y_i P_i^{1/2}
                        \quad\text{is a unitary in }M_{H_i}.
\]
In particular \(N_1=J,\ N_2=K\).
The product of the three unitaries in the same order is one, by cancellation.

Choose any \(s\in H_0\) with nonzero Fourier coefficient of \(W_0\).
The element \(C=E_{H_1}(W_0s^{-1})\) lies in \(M_J\) and is nonzero by its identity coefficient.
By bimodularity
\[
              W_1 C=E_{H_1}(W_2^*s^{-1})\ne0 .
\]
The right side is supported in \(H_1\cap H_2s^{-1}\).
Choose any \(t\) in this nonempty intersection.
The intersection is \(Kt\), so the right side is \(B t\) for some nonzero \(B\in M_K\).
Consequently
\[
         Y_1 v=w t,\qquad
         0\ne v=P_1^{1/2}C\in U_J,\qquad
         0\ne w=P_2^{1/2}B\in U_K .                                  \tag{4}
\]
At this point neither of the two unknowns need be invertible.
Only the two bounded products of unitaries were used in the expectations.

### Rational solutions of a linear equation on two subgroups

Put \(a'=a t\), \(w'=t^{-1}wt\in U_L\).
By (1) and (4),
\[
                       b v=a' w'=Z\ne0 .                              \tag{5}
\]
Write
\[
        b=\sum_i g_i b_i,\qquad a'=\sum_j h_j a'_j
\]
on distinct left cosets of \(J,L\), respectively, with nonzero \(b_i\) in the group ring of \(J\) and \(a'_j\) in that of \(L\).
All nonempty intersections \(g_iJ\cap h_jL\) are left cosets of the **same** \(D=J\cap L\).
Thus the exact intersection in [C1931 (2)](Yin_C_A1931_v1.md#commensurate-directions) gives
\[
                        Z=\sum_{i,j} f_{ij}z_{ij},\qquad z_{ij}\in U_D, \tag{6}
\]
using just the nonempty intersections and any representatives \(f_{ij}\) in them.
The wholly empty case is impossible by [C1928 (2)](Yin_C_A1928_v1.md#statement).
This step makes no square integrability assumption on (5).
Uniqueness on each list gives the equations
\[
      b_i v=\sum_j g_i^{-1} f_{ij}z_{ij},\qquad
      a'_j w'=\sum_i h_j^{-1} f_{ij}z_{ij}.                            \tag{7}
\]
They hold even for an empty row or column of intersections, with right side zero.
For uniqueness one may multiply all the coefficients on one list by a common right cutoff which is an affiliated unit in the appropriate subgroup, as in [C373 v3](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings).
The two multipliers on \(z_{ij}\) lie in \(J\) and \(L\), respectively.

Now impose the two division hypotheses and (3).
The actual \(D_D\) is a division ring too, by subgroup inclusion and reflection of units.
Take a left basis \(z_1,\ldots,z_r\) over \(D_D\) for the span of the finitely many \(z_{ij}\) in \(U_D\), and write
\[
             z_{ij}=\sum_\nu d_{ij,\nu} z_\nu,\qquad d_{ij,\nu}\in D_D.
\]
At least one \(d_{ij,\nu}\) is nonzero since \(Z\ne0\).
Solving any one equation on each side of (7), using \(b_i^{-1}\in D_J\) and \((a'_j)^{-1}\in D_L\), gives
\[
                   v=\sum_\nu c_\nu z_\nu,\qquad
                   w'=\sum_\nu d'_\nu z_\nu,\qquad
                  c_\nu\in D_J,\quad d'_\nu\in D_L.
\]
Apply (3) to (7) for **every** row and column.
The \(z_\nu\) stay left independent over each of \(D_J,D_L\) in its own affiliated algebra, since tensoring the inclusion of their free left span over the division ring is injective.
Consequently
\[
      b_i c_\nu=\sum_j g_i^{-1} f_{ij}d_{ij,\nu},\qquad
      a'_j d'_\nu=\sum_i h_j^{-1} f_{ij}d_{ij,\nu}.
\]
Restoring the coset representatives yields
\[
                    b c_\nu=a'd'_\nu=\sum_{i,j} f_{ij}d_{ij,\nu}.
\]
For a \(\nu\) with some \(d_{ij,\nu}\ne0\) the last sum is nonzero by independence of the distinct \(D\)-cosets.
Thus \(c_\nu,d'_\nu\) are both nonzero, hence units in their respective division rings.
Taking \(c=c_\nu\) and \(d=t d'_\nu t^{-1}\) proves (2).
This isolates one coefficient without asserting that the original \(v,w\) were rational.

### Uniqueness and logarithms

If \(d t c^{-1}=\widetilde d\, r\,\widetilde c^{-1}\) is a second such factorization, then
\[
                        \widetilde d^{-1} d t=r\,\widetilde c^{-1} c .
\]
This nonzero element lies both on the right coset \(Kt\) and on the left coset \(rJ\).
Its bounded transform has the same two support restrictions, since the transform \(z\mapsto z(1+z^*z)^{-1/2}\) respects left and right multiplication by unitaries.
Thus the cosets intersect by Fourier restriction, giving \(KtJ=KrJ\).

When \(J,K\) are locally indicable, so are \(L,D\).
The division and logarithm properties hold by [C513](Yin_C_A0513_v1.md#statement).
For (3) over \(\mathbb C\), apply [C399 v3 (5)](Yin_C_A0399_v3.md#conclusions) to the ambient group \(I=J,L\) and its subgroup \(D\), with trivial normal kernel.
Indeed each quotient is itself locally indicable and the kernel has integral ranks, so both conclusions there apply and the subgroup contains that kernel.
The multiplication needed here uses arbitrary affiliated coefficients on \(D\).
Once (2) holds, closure of the positive-logarithm class under products by [Haagerup and Schultz, Lemma 2.3 and Proposition 2.5](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) gives the assertions for \(Y_1\) and its inverse.
The group element and its inverse contribute no positive logarithm.

### The two periods

Use
\[
 H_0=\beta^2 H,\quad H_1=H,\quad H_2=\beta H,\qquad
 Y_0=\beta^2(X)/2,\quad Y_1=X/2,\quad Y_2=\beta(X)/2.
\]
The product \(Y_2 Y_1 Y_0\) is one by cyclic permutation of the exact identity for \(X\).
Take \(a=2\alpha(u)\) and \(b=u\).
If \(J=H\cap\beta^2H\) is locally indicable, then so is \(K=\beta J\).
The conclusion just proved gives finite positive logarithm for \(X\) and its inverse, contradicting [C1922 (3)](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) since \(\alpha(X)=X^{-1}\).
Failure of local indicability supplies a nontrivial finitely generated subgroup without an infinite cyclic quotient.
Its finitely generated abelianization is finite by the structure theorem for finitely generated abelian groups.

Thus under this local indicability condition, for the three-row matrix of [C1922 (4)](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group) with injective \(u\), the nullity is strictly below one.
Indeed equality would force the exact product by the two substitutions there.
With integer nullity it has full rank, excluding every width strictly below three times the number of copies.
Without integrality the intermediate widths above twice the number of copies are not excluded by this argument.
The positive equation \(XPX^*=4\beta(P)\) alone does not give the unitary product used to obtain (4).

## Current assessment

[Selected decision](#decision-reviewed-middle-fraction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:21 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Factorization of the middle fraction, uniqueness of the double coset, coefficient hypotheses, integrability and the periodic and width exclusions. |
| argument | [Argument](#argument) | One expectation after normalization, the two expressions on cosets, coefficient comparison, logarithmic control and cyclic substitution. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Unitary changes in the adjacent intersections for the exact triple product. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, inverses and independence on a finite set of cosets. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Exact intersection of two finite lists of left cosets with common direction on the intersections. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Empty common support case. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Division closure with arbitrary affiliated coefficients from a subgroup, using the trivial normal kernel in a locally indicable group. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and both logarithmic parts for nonzero rational elements on locally indicable groups. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Closure under products for affiliated operators with integrable positive logarithm. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic tail lower bounds and recovery of the exact identity at nullity one. |
| support | [C1930](Yin_C_A1930_v1.md#statement) | Comparison with earlier tests on the positive congruence. |
| support | [C1933](Yin_C_A1933_v1.md#statement) | Scope of the earlier finite action argument. |

### Decision reviewed-middle-fraction

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:24 |
| status | proved |
| reason | I accept the middle fraction factorization and its double coset uniqueness, with the specified division and coefficient independence hypotheses. The locally indicable case excludes the exact periodic product without any normality assumption, but does not replace the hypotheses for the positive congruence alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Factorization of the middle fraction, uniqueness of the double coset, coefficient hypotheses, integrability and the periodic and width exclusions. |
| argument | [Argument](#argument) | One expectation after normalization, the two expressions on cosets, coefficient comparison, logarithmic control and cyclic substitution. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Unitary changes in the adjacent intersections for the exact triple product. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, inverses and independence on a finite set of cosets. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Exact intersection of two finite lists of left cosets with common direction on the intersections. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Empty common support case. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Division closure with arbitrary affiliated coefficients from a subgroup, using the trivial normal kernel in a locally indicable group. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and both logarithmic parts for nonzero rational elements on locally indicable groups. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Closure under products for affiliated operators with integrable positive logarithm. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic tail lower bounds and recovery of the exact identity at nullity one. |
| support | [C1930](Yin_C_A1930_v1.md#statement) | Comparison with earlier tests on the positive congruence. |
| support | [C1933](Yin_C_A1933_v1.md#statement) | Scope of the earlier finite action argument. |
| review | [R1905](../audits/reviews/Yin_R_A1905_v1.md#finding) | Independent review of the unitaries, coset equations, coefficient hypotheses, integrability, periods and widths. |
