---
author: Yin
---

# Solving a group-ring equation on one finite ball with abelian coset supports

A local solution with no size bound on its values can certify an exact solution by abelian fractions.
It suffices to solve one finite linear system with a prescribed number of abelian cosets.
Even the cosets need not be given in advance.
For integral data the test tolerates a specified error and gives a logarithmic determinant estimate at fixed combinatorial sizes.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The problem in localizing the elimination of [C2042](Yin_C_A2042_v1.md#elimination-on-cosets) is that two cosets through short labels can first meet arbitrarily far away.
Only intersections that have already appeared before a sufficiently large gap are needed.

## Statement

Let \(G\) be torsion-free, \(U=L^0(\mathcal N(G))\), \(D=\operatorname{Div}_{U}(\mathbb CG)\), with left convolution and summed regular trace on matrices.
Consider
\[
           Y L=B,\qquad L\in M_{a,c}(\mathbb CG),\qquad
                   B\in M_{d,c}(\mathbb CG).                         \tag{1}
\]
Take positive dimensions and let \(S\) be a finite set of at most \(s\) labels containing both supports, \(s\ge1\).
Write \(B_n\) for the word ball in \(\langle S\rangle\) with symmetric letters from \(S\) and their inverses, and \(B_0=\{e\}\).
Take a list of \(m\ge1\) right cosets with arbitrary abelian subgroups, and set
\[
        \Omega=\bigcup_{i=1}^m H_i x_i,\qquad
        V_\Omega=\sum_{i=1}^m (\operatorname{Frac}\mathbb CH_i)x_i
           \ \subset\ \mathcal V_G=\sum_{H\le G\ {\rm f.g.\ abelian}}
                          (\operatorname{Frac}\mathbb CH)\mathbb CG
           \ \subset D .
\]
The space \(V_\Omega\) here uses the specified list.
Fourier transformation on a finitely generated subgroup containing the labels of each nonzero denominator gives the indicated embeddings into \(U\).

There is an explicit \(R=R(a,c,d,s,m)\) in (5) below for which the following are equivalent.

* Equation (1) holds in \(U\) for a matrix \(Y\) with entries in \(V_\Omega\).
* It holds coefficientwise for a matrix of arbitrary functions on \(G\) supported in \(\Omega\), with no growth or summability condition.
* It holds just on \(B_R\) for functions supported in \(\Omega\cap B_{R+1}\).

The last test uses ordinary finite linear equations.
If one asks instead for **some** such list, partition the possible occupied sites of \(B_{R+1}\) into at most \(m\) parts and test that the differences \(y z^{-1}\) within each part commute pairwise.
One can simply allow a subset of the ball and take all such partitions on it.
All products, equalities and commutations used here are finite in number, without a claim about a word algorithm for arbitrary presentations.

For integral \(L,B\), put \(K=\max(1,\|L\|_{\ell^1},\|B\|_{\ell^1})\), using total coefficient sums, and
\[
                J= dc(2s+1)^R,\qquad
                   \epsilon=\big(2(J+1)!\,K^J\big)^{-1}.            \tag{2}
\]
In the last test each scalar coefficient of the error on \(B_R\) may have modulus at most \(\epsilon\), with the same conclusion.
When the test succeeds, each entry of the affiliated solution is a sum of at most \(m\) translates of abelian fractions whose numerator and denominator term counts are bounded in terms of \(a,c,d,s,m\) alone.
For integral data they can be taken integral in numerator and denominator with coefficient sums at most \(C(2+K)^C\) for \(C\) depending only on those five parameters.

### Applications

* For a compatible square system of [C2031 (3)](Yin_C_A2031_v1.md#the-value-of-the-two-dimensions),
  \[
                 Lx=\beta,\qquad yL=\gamma,\qquad
                     u=\gamma x=y\beta,\qquad x,y\text{ over }U,      \tag{3}
  \]
  the local test on \(Y L=\gamma\) alone gives \(u\in\mathcal V_G\).
  The same is true testing only the adjoint of the column equation.
  In fact admitting one such system with a successful test for some \(m\) is equivalent to \(u\in\mathcal V_G\).
  This is a sufficient condition for membership in \(D\) in the original commutator problem.
* Let \(A\in M_{l,k}(\mathbb CG)\) have at most \(s\) labels.
  Test the single equation
  \[
                              C A A^*=A^* .                          \tag{4}
  \]
  Use the dimensions of (4) and \(s^2+s\) as label bound in (1), with the same number \(m\) of cosets.
  Success gives the orthogonal kernel projection with entries in \(\mathcal V_G\), lifted as a selfadjoint idempotent over the formal localization inverting all nonzero abelian denominators.
  It also gives \(A^\dagger\) over \(D\), where the inverse between the supports is extended by zero.
  The descent criteria of [C2041](Yin_C_A2041_v1.md#statement) for (4) give integer rank when their additional hypotheses hold.
* Under this same test the summed trace of the positive singular space of \(A\) in \((0,t]\) is at most \(C t^\alpha\) for some \(C<\infty,\ \alpha>0\).
  For integral \(A\), the exponent depends only on \(l,k,s,m\) and \(C\) is bounded by a polynomial in \(2+\|A\|_{\ell^1}\) at fixed \(l,k,s,m\).
  In particular for the logarithm omitting zero,
  \[
                 \mathcal P_G(A)\ge
                     -C_{l,k,s,m}\log(2+\|A\|_{\ell^1})
  \]
  for integral \(A\), without an injectivity assumption.
  Here the rectangular notation integrates over the positive spectrum of \(|A|\) with the summed trace on the \(k\) input coordinates.

## Argument

### From fractions to functions

Take a solution by the specified fractions.
In each entry of (1), the sum on subtracting \(B\) is an additive relation between right translates of abelian fractions, since \(L\) is finite.
By [C2041, part 1](Yin_C_A2041_v1.md#passing-to-actual-intersections) each such relation follows by finitely many linear identities within fields, translations and identifications on actual coset intersections.
This applies by first shrinking the given groups to finitely generated ones containing all numerator and denominator labels.
Use the [compatible coefficient functions in C2042](Yin_C_A2042_v1.md#a-compatible-expansion-on-the-group) for the finite collection including the subgroups needed by these identities and closed under intersections.
They are linear, supported on the prescribed cosets, respect changes of coset representative and inclusions, and realize right multiplication by group elements as right translation.
They reproduce the finite group polynomials.
Thus the same equations hold for functions.
Truncating those functions to \(B_{R+1}\) preserves the equations on \(B_R\) because all labels of \(L\) have length at most one.

### Bounds for a local elimination

Use the following integers.
\[
 \begin{split}
        D_0&=\max(2,dam,dc,s),\qquad D_{j+1}=(2D_j)^{4D_j+10},
                       \qquad D_*=D_{2^m},\\
        E&=2D_*^5+ m+1,\qquad F_0=2,\qquad
        F_{j+1}=\big(10(D_*+1)(F_j+1)\big)^{E+1},\\
        R&= F_{2^m+1}.                                               \tag{5}
 \end{split}
\]
All lengths below use the original word metric in \(\langle S\rangle\).
First intersect each original coset with this subgroup and discard empty intersections.
Every remaining coset is for the intersection subgroup and stays inside the original one.
A fraction on such a new coset belongs to the original space by inclusion and change of representative.

For a system on at most \(2^m\) groups arising by taking nonempty index intersections of these subgroups and adjoining the trivial group, consider the unknown functions \(u_i\) supported on the respective groups themselves.
Repeated groups are allowed.
Write the equations as
\[
                       \sum_i u_i A_{ij}=b_j                         \tag{6}
\]
with finite group-ring coefficients, including the right sides, supported in \(B_\rho\), \(\rho\ge1\).
The number of possible groups counts those still available for use, including later intersections.
The initial numbers of variables and equations and the number of terms in each coefficient or right side will be at most \(D_0\).
Use the successive \(D_j\)'s as size bounds after \(j\) eliminations.
We claim that with at most \(h\) available groups left, an exact function solution on \(B_{F_h\rho}\) gives a global solution in the corresponding abelian fraction fields.
Here we only need the stages with \(j+h\le 2^m\), starting with the full intersection family and removing one maximal group per step.
With no variables the tested radius already contains the entire right sides.

Suppose a nontrivial maximal group \(H\) is selected, treating all its copies together.
For each equation separate its \(H\)-part by right cosets \(Hx\), taking \(x\) of length at most \(\rho\) from a coefficient there.
The possible intersections of these cosets with the other sides are with singletons in the right side and with cosets \(H_l y\) from other groups.
Their number over all equations is at most \(2D_*^5\) by [the counts of C2042](Yin_C_A2042_v1.md#elimination-on-cosets).
Each nonempty intersection is a coset of a proper subgroup of \(H\) in the available family.

Here is the choice that keeps the next equations local.
Set \(P=10(D_*+1)(F_{h-1}+1)\).
Among the \(E\) disjoint intervals
\[
                     (\rho P^i,\rho P^{i+1}],\qquad 0\le i<E,
\]
one contains no minimal word length of any nonempty intersection.
Write \(r=\rho P^i\) for its lower endpoint.
Keep only intersections meeting \(B_r\), choosing representatives \(z\) in that ball.
All discarded intersections miss \(B_{Pr}\), and \(Pr\le F_h\rho\).

On \(B_{Pr}\) assign every occupied label of the \(H\)-part of each equation on \(Hx\) to one kept intersection containing it.
Such an intersection exists by exact equality in that ball.
Write its assigned coefficients as \(wz\) for a new function \(w\) on the corresponding smaller group, extending by zero elsewhere.
Substitute the new terms for the \(H\)-part in the original equations.
Require the split sums on each \(Hx\) to equal their replacement terms.
After removing \(x\) on the right, the latter equations have the form \(uM=v\), with \(u\) the row for \(H\), \(M\) over \(\mathbb CH\) on \(B_{2\rho}\), and \(v\) formed by sums of the new \(w\)'s times \(zx^{-1}\in H\cap B_{r+\rho}\).
They currently hold on \(B_{Pr-\rho}\).

Use a full-rank minor \(M_{I,J'}\) of order \(e>0\) over \(\operatorname{Frac}\mathbb CH\), of determinant \(\Delta\).
Impose
\[
           v_{J'}\operatorname{adj}(M_{I,J'})M_{I,*}
                                      -\Delta v=0 ,                  \tag{7}
\]
using \(v=0\) if the rank is zero.
In this formula the factors in \(\mathbb CH\) act on functions on \(H\) by finite translation sums, on either side since \(H\) is abelian.
The polynomial matrix identity on substituting \(uM\) for \(v\) follows from the row-space calculation in [C2042 (5)](Yin_C_A2042_v1.md#elimination-on-cosets).
It holds globally for arbitrary functions \(u\) by associativity with finite coefficients.
Thus (7) is valid for our \(v\) on \(B_{Pr-\rho-2D_*\rho}\), since at most \(e\le D_*\) factors from \(M\) translate any tested coefficient.
The replaced equations hold there too.

Use (7) and the replaced equations for the smaller system.
All new coefficients and right sides have length at most
\[
             \rho'=(2D_*+2)r,\qquad
             F_{h-1}\rho'\le Pr-\rho-2D_*\rho .
\]
This follows from \(r\ge\rho\) and the choice of \(P\).
The counts of equations, variables and terms are at most \(D_{j+1}\) by the same minor expansions and intersection counts as in C2042, with no central indeterminate needed.
The eliminated maximal group cannot occur again.
By induction the smaller system has a solution in the smaller abelian fraction fields.

To lift this solution all entries of \(v\) now lie in the single field \(\operatorname{Frac}\mathbb CH\).
Equation (7) holds there since the embedding into \(U\) is injective.
Set \(u_I=v_{J'}\operatorname{adj}(M_{I,J'})/\Delta\) and set the other unknowns on \(H\) to zero, or take all zero at rank zero.
Then \(uM=v\) globally.
Restoring each \(x\) and adding gives the actual equation (6).
There is no need to reintroduce the discarded intersections.
If the maximal group is trivial then all remaining unknowns are scalars and all terms of (6) are supported in \(B_\rho\).
The tested equations are already the whole finite system, solved by ordinary scalar linear algebra.
This proves the claim on (6).

To initialize, apply the same gap choice with \(\rho=1,\ h=2^m+1\) to the minimum lengths of the at most \(m\) original cosets in \(\langle S\rangle\).
Keep the cosets meeting \(B_r\), choosing new representatives of length at most \(r\).
Split the local functions on the union of the kept cosets by assigning each label to just one of them.
All ignored labels outside \(B_{Pr}\) are irrelevant for the equations on \(B_{Pr-1}\).
Removing the new representatives from the functions and placing them on the left of the corresponding coefficients of \(L\) gives (6) with at most \(dam\) variables, \(dc\) equations, at most \(s\) terms per coefficient and length bound \(r+1\).
Since \(F_{2^m}(r+1)\le Pr-1\), the induction applies.
Restoring the representatives gives a solution of (1) with the required cosets.

When the cosets are not supplied, within each part of the partition choose \(z\) and take the subgroup generated by all \(y z^{-1}\) there.
The commutation condition makes that subgroup abelian and the part lies in its right coset through \(z\).
Conversely points in a common right coset have all such differences in its subgroup.
If the support is empty no cosets are needed and one can always pad a list.
This proves the finite test without named subgroups.

### Precision and size of the fractions

For integral data, fix the candidate sites of the finite test.
The complex linear equations on their scalar coefficients have integer matrix and right side of entry size at most \(K\), and at most \(J\) rows.
If inconsistent, take a basis of \(e\) matrix columns and a nonzero minor of size \(e+1\) after adjoining the right side.
Such a minor exists since the right side increases the rank.
Replacing that last column by the proposed residual up to sign preserves the absolute determinant.
Expansion gives at most \((e+1)!K^e\epsilon<1\), contrary to a nonzero integer determinant.
This includes \(e=0\).
Thus the same sites support an exact local solution.

The lifting uses only a bounded number of sums, products and divisions at the sizes (5), including a minor solution of the terminal scalar system with free entries zero.
In each fraction field keep the unreduced numerator and denominator, using cross multiplication for sums.
Lengths of group labels have no effect on term counts or on the inequalities for coefficient sums under products and addition.
Thus the term counts are bounded in terms of (5), and the integral coefficient sums grow at most polynomially in \(2+K\).
The initial assignment of values to sites was used only to justify consistency and none of these bounds depends on those values.

### The two one-sided tests

For (3), a successful test gives \(Y L=\gamma\) with entries in \(\mathcal V_G\).
Thus
\[
                     u=\gamma x=Y Lx=Y\beta\in\mathcal V_G
\]
by closure under right multiplication by group polynomials.
This uses no relation between \(Y\) and the particular row \(y\) on the cokernel.
Taking adjoints gives the other test since \(\mathcal V_G\) is closed under adjoints by conjugation of the subgroups.
Conversely write \(u=\sum_i a_i b_i^{-1}g_i\), with \(a_i,b_i\in\mathbb CH_i,\ b_i\ne0\).
Take \(L=\operatorname{diag}(b_i)\), \(\gamma=(a_i)_i\) a row and \(\beta=(g_i)_i\) a column.
The row of fractions solves \(yL=\gamma\), and \(x=L^{-1}\beta\) supplies the other solution.
Apply the equivalence already proved with cosets \(H_i\) to obtain the local test.
Zero permits a single zero numerator.
The link to the original commutator equation is the unrestricted system equivalence of [C2031](Yin_C_A2031_v1.md#the-value-of-the-two-dimensions).
No implication from an arbitrary compatible system to the existence of these supports is assumed.

For (4) take the lifted solution \(C\).
As in [C2041](Yin_C_A2041_v1.md#the-formal-idempotent), \(I-CA\) is the orthogonal kernel projection \(\pi\) in \(U\) and lifts to the formal localization, with the integer trace conclusion under the additional conditions specified there.
Its entries are in \(\mathcal V_G\) since \(A\) is finite.
The operator \(A^*A+\pi\) is injective and its affiliated inverse gives
\[
                       A^\dagger=(A^*A+\pi)^{-1}A^* .
\]
For clarity on division closure, any square matrix \(W\) over \(D\) that is invertible over \(U\) has inverse over \(D\).
Apply ordinary elimination first to \(W^*W\), since \(D\) is closed under adjoints by its definition.
Its first diagonal pivot has zero kernel because the first column of \(W\) is injective.
The Schur complement over \(D\) is invertible in \(U\) by triangular elimination.
Induct on the size for its inverse, reconstruct the inverse of \(W^*W\) by the same triangular factors, and multiply by \(W^*\) on the right.
This proves the assertion for \(A^\dagger\).

Let \(Q\) be the orthogonal projection onto the closure of the range of \(A\).
Equation (4) gives \(CA=A^\dagger A\) by the kernel projection formula, hence \(CQ=CAA^\dagger=A^\dagger\).
Truncate the abelian denominators of \(C\) at modulus \(v\) as in [C2037 (11)](Yin_C_A2037_v1.md#uniform-bounds-on-the-abelian-fractions).
For integral data every nonzero denominator has some coefficient of modulus at least one.
The number of terms is bounded and the numerator heights are polynomially bounded as just proved, using \(\|AA^*\|_{\ell^1}\le\|A\|_{\ell^1}^2\).
Thus for \(0<v\le1\) the truncation has norm at most \(H/v\) for \(H\ge1\) of polynomial growth, and the discarded part has rank at most \(C_0 v^\alpha\) for constants depending only on the indicated sizes.
For complex data take the constants for the actual fractions.
Multiplication on the right by \(Q\) increases neither bound.
For \(v=2Ht\le1\) the singular space of \(A^\dagger\) at or above \(1/t\) therefore has trace at most \(C_0(2Ht)^\alpha\), since it meets the kernel of the discarded part trivially.
By polar decomposition this is the desired positive small singular space of \(A\) in trace.
For \(2Ht>1\) use the total bound \(k\).
Integrating up to \(1/(2H)\) against \(dt/t\) costs at most \(C_0/\alpha\), and from there to one at most \(k\log(2H)\).
This proves all the estimates including for singular input.

## Current assessment

[Selected decision](#decision-reviewed-local-fractions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:13 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the affiliated, coefficientwise and local tests, unnamed cosets, integer precision and height bounds, both directions in (3), the lift and spectral bounds from (4). |
| argument | [Argument](#argument) | The finite radius (5), the choice of intersections across a length gap, induction and return to the original equations, precision, rational membership and singular estimates. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Additive relations via actual intersections, formal projection lift and the stated sufficient descent tests. |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Linear elimination on abelian cosets, bounds per step, and compatible coefficient functions for fractions. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Identification of the unrestricted commutator equation with compatible square systems (3). |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Uniform estimate for a nonzero abelian denominator and rank bounds on the discarded singular spaces. |

### Decision reviewed-local-fractions

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:22 |
| status | proved |
| reason | I accept the proof after independent review. The length gap controls all translations needed by the next finite system. The determinant estimates allow a singular input, while the general integral rank conclusion requires further hypotheses on descent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the affiliated, coefficientwise and local tests, unnamed cosets, integer precision and height bounds, both directions in (3), the lift and spectral bounds from (4). |
| argument | [Argument](#argument) | The finite radius (5), the choice of intersections across a length gap, induction and return to the original equations, precision, rational membership and singular estimates. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Additive relations via actual intersections, formal projection lift and the stated sufficient descent tests. |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Linear elimination on abelian cosets, bounds per step, and compatible coefficient functions for fractions. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Identification of the unrestricted commutator equation with compatible square systems (3). |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Uniform estimate for a nonzero abelian denominator and rank bounds on the discarded singular spaces. |
| review | [R2012](../audits/reviews/Yin_R_A2012_v1.md#finding) | Full independent verification of the finite ball argument, uniform data bounds, both directions of the one-sided criterion, projections and logarithms. |
