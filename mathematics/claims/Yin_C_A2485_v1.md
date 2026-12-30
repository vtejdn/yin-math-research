---
author: Yin
---

# A finitely presented torsion-free group that is not linear sofic

I obtained this project deduction for Yin on 29 December 2026 UTC from the fixed group supports in [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels).
It tests a finite matrix approach to torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
A compression at all powers of a single prime gives an inequality for ordinary matrices in **characteristic zero**.
The order of the quantifiers matters.
For each finite model one takes arbitrarily high precision without asking the model for any more products.

## Statement

### A finite rank inequality

For a prime \(p\) let \(H,\zeta\) be the finitely presented torsion-free group and central element of infinite order in [C2484 (1)–(2)](Yin_C_A2484_v1.md#statement), choosing \(q\) so large that \(81q^4/s^5\le1/16\).
Take the two fixed support sets \(S,T\) there.
For a field \(K\) of characteristic zero or \(p\), use \(r(M)=\operatorname{rank}_K(M)/d\) on \(d\times d\) matrices.
For any assignment of invertible \(d\times d\) matrices \(\phi\) over \(K\) to \(S\cup T\cup ST\cup\{1,\zeta\}\), with \(\phi(1)=I\), one has
\[
  \boxed{\quad r(I-\phi(\zeta))\le
           6\sum_{g\in S,\ h\in T} r\big(\phi(g)\phi(h)-\phi(gh)\big).\quad} \tag{1}
\]
In particular every homomorphism from \(H\) to a metric ultraproduct of general linear groups over these fields with normalized rank distance kills \(\zeta\).
Over the complex numbers this excludes linear soficity in the sense of [Arzhantseva and Păunescu, Definition 4.1](../literature/pdf/AP17.pdf#page=7).
The group \(H\) is nontrivial even at the single element that all these models kill.

There is also a **single** infinite-order element \(z\) in the finitely presented torsion-free universal group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) killed by all such homomorphisms for every fixed field, in any characteristic.
Here the finite lists testing it may depend on the characteristic.
This last conclusion gives no comparison for unbounded positive characteristics along one ultraproduct.

In the regular representation of either group the corresponding difference from the identity is injective, since a square-summable vector constant along infinite cyclic orbits vanishes.
Thus (1) fails for the regular unitaries with von Neumann rank, even with zero multiplication errors.
The argument rules out rank approximations.
It gives no obstruction by itself to approximation in normalized Hilbert–Schmidt distance or to integral values of the regular rank.

### Comparison before amplification

More generally let \(G\) be a group and \(x\in\mathbb ZG\).
Suppose for an unbounded set of positive integers \(m\)
\[
 \begin{split}
   x I_{n_m} &= U_m V_m\qquad\text{over }(\mathbb Z/p^m\mathbb Z)G ,\\
    U_m&\in M_{n_m,b_m},\qquad V_m\in M_{b_m,n_m},
       \qquad \kappa=\liminf_{m\to\infty} b_m/n_m<\infty                         \tag{2}
 \end{split}
\]
with \(n_m>0\) and supports contained in fixed finite \(S,T\) respectively.
Take any assignment of \(d\times d\) matrices over \(K\) to \(S,T,ST\) and the support of \(x\), using one value for each element.
Extend by linearity to \(x\).
Then
\[
      r(\phi(x))\le\kappa+
        \frac{\dim_K\sum_{g\in S,\ h\in T}
               \operatorname{im}(\phi(g)\phi(h)-\phi(gh))}{d}.          \tag{3}
\]
No invertibility or normalization is needed for (3).

## Argument

### Passing to rational matrices

In characteristic zero the ranks on both sides of (3) can be realized simultaneously over \(\mathbb Q\) with the same normalization by the new matrix size.
For the right side use the horizontal concatenation of the listed defects.
The field generated over \(\mathbb Q\) by the finitely many entries is finite over a rational function field in finitely many variables.
Indeed take a maximal algebraically independent subset of the generators and adjoin the remaining algebraic generators.
Restriction of scalars to the rational function field multiplies all ranks and the size by the same extension degree, as seen by restricting each image space.
Products and sums are unchanged as operations on the underlying linear maps.
Specialize the variables to rational numbers avoiding the finitely many denominators and preserving one nonvanishing maximal minor for each positive rank being tested.
This is possible over an infinite field, and all larger minors remain zero.
This also works for an empty transcendence basis.

### A fixed model at increasing precision

First use rational matrices.
Write \(E\) for the sum of images in (3).
Choose an integral matrix \(L\) with \(d\) columns and rational kernel \(E\), by clearing denominators of a quotient map.
Take a common positive integer \(D\) clearing the entries of all \(\phi\).
Consequently
\[
                 L(D\phi(g))(D\phi(h))=D^2 L\phi(gh)
                       \qquad(g\in S,\ h\in T).
\]
Replacing each \(g\) in \(U_m\) by \(D\phi(g)\) and each \(h\) in \(V_m\) by \(D\phi(h)\), then applying \(L\) to every output block, gives a factorization
\[
                  I_{n_m}\otimes B\quad\text{through }b_m d
                  \text{ coordinates modulo }p^m,\qquad
                  B=D^2 L\phi(x).                                    \tag{4}
\]
All substitutions here are of integral matrices, and the identity follows by summing the products with the same group label in (2).
It requires no ring homomorphism on the group algebra.

The integer matrix \(B\) is fixed.
If its rational rank is \(a>0\), restrict (4) on each block to a nonsingular \(a\)-square minor and multiply by the adjugate.
For its nonzero determinant \(c\), the map \(c I_{n_m a}\) has image of size \(p^{(m-v_p(c))n_m a}\) when \(m>v_p(c)\).
The intermediate module has size \(p^{m b_m d}\).
Therefore
\[
                 (1-v_p(c)/m)a/d\le b_m/n_m .
\]
Taking the lower limit yields \(a/d\le\kappa\), also true for \(a=0\).
The rank lost by applying \(L\) is at most \(\dim E\).
This proves (3) in characteristic zero.
In characteristic \(p\), reduce (2) modulo \(p\) and use the same quotient map over \(K\) without denominators.
Ordinary matrix rank gives the bound at every \(m\) directly.

### Removing the additive error

Use (3) for \(x=1-\zeta\) and \(\kappa\le1/16\) by C2484.
Put \(a=r(I-\phi(\zeta))\) and write \(\Delta\) for the sum on the right of (1) without its factor six.
We have \(a\le1/16+\Delta\).
If \(a\ge1/8\) this gives \(a\le2\Delta\), and \(a=0\) needs no argument.

Suppose \(0<a<1/8\) and take \(l=\lceil1/(4a)\rceil\).
Apply (3) to \(\phi(g)^{\otimes l}\) on the same list, with normalization \(d^l\).
The defect sum is at most \(l\Delta\) by telescoping each tensor difference one factor at a time.
Put \(A=\phi(\zeta)\).
There is a direct summand \(W\) for \(A\), fixed pointwise, of dimension at least \(d(1-2a)\).
Indeed take a complement in \(\ker(I-A)\) to its intersection with \(\operatorname{im}(I-A)\).
A vector space complement to \(W\) containing \(\operatorname{im}(I-A)\) is invariant.
On that complement \(I-A\) has its full rank \(ad\).
Using just the \(l\) direct summands with one such complement factor and all remaining factors \(W\), we have
\[
  \frac{\operatorname{rank}(I-A^{\otimes l})}{d^l}
           \ge la(1-2a)^{l-1}\ge la(1-2a(l-1))\ge 1/8 .
\]
Thus \(l\Delta\ge1/16\), and \(la\le1/4+a\le3/8\) gives \(a\le6\Delta\).

### Consequences for groups

Use the rank distance \(r(A-B)\).
In the metric ultraproduct two sequences represent the same element if the ultralimit of their distances is zero.
For a homomorphism take any representative at each of our finitely many elements, using identities at the identity.
Each multiplication defect has normalized rank tending to zero along the ultrafilter.
Now (1) gives the identity at \(\zeta\).
This also applies to every overgroup by restriction.

For each prime take one such \(H_p,\zeta_p\), choosing \(q\) effectively.
Start with their restricted direct product and adjoin, for every odd prime \(p\), a stable letter conjugating \(\zeta_p\) to \(\zeta_2\) by the isomorphism of their infinite cyclic subgroups.
The [HNN argument of C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes) preserves injectivity and torsion-freeness at each finite stage, hence in the union.
This is a countably generated recursive presentation by the effective choices in C2484 and the commuting relations between different factors.
Embed it in \(U\) by C413 and let \(z\) be the image of \(\zeta_2\).
Use \(H_2\) in characteristic zero and \(H_p\) in characteristic \(p\), proving the simultaneous assertion.

## Relation to linear soficity

On 29 December 2026 UTC I checked the [author manuscript of Arzhantseva and Păunescu](../literature/pdf/AP17.pdf#page=5), Definition 2.5 and [Definition 4.1 on p. 7](../literature/pdf/AP17.pdf#page=7).
Their countable group condition is an embedding into a metric ultraproduct of complex general linear groups for the normalized rank distance used here.
The [tensor amplification of §5](../literature/pdf/AP17.pdf#page=9) and the [passage to rational matrices of §6](../literature/pdf/AP17.pdf#page=15) are precedents for the two operations.
I checked the formulations and selected arguments including Definition 5.5, Proposition 5.6, Proposition 6.4 and Theorem 6.5.
The [separation clause as printed](../audits/literature/AP17/Yin_U001.md#separation-at-the-identity) in Proposition 6.4 needs to exclude the identity.
The proof above supplies the finite rank preservation and the quantitative bound directly, with no reliance on the general amplification or rational approximation theorems.

To check the scope of the obstruction I searched the project, the web and the paper index for linear soficity, linearly sofic groups, nonsofic hyperbolic groups and rank approximation in characteristic zero.
The group and algebra notions must be distinguished, as in [Definitions 4.1–4.2](../literature/pdf/AP17.pdf#page=7).
The obstruction here already concerns the group and uses the finite products in (2).
The comparison search supplied no additional input for this implication and was stopped after repeated hits on the definitions and amplification.
I make no priority assertion.

## Current assessment

[Selected decision](#decision-reviewed-linear-sofic)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:51 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite normalized rank inequalities from modular factorizations, failure of linear soficity for an explicit torsion-free family and one element undetected over every fixed field in a universal group. |
| argument | [Argument](#argument) | Restricting and specializing scalars, projecting out all errors, counting images at high precision, tensor amplification and simultaneous embedding. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | One finitely presented torsion-free group with a central difference admitting (2) on fixed supports at each prime separately. |
| dependency | [C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes) | HNN extensions along infinite cyclic subgroups preserve the base and torsion-freeness. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Simultaneous embedding of the countably generated recursively presented torsion-free group. |
| support | [AP17](#relation-to-linear-soficity) | Definition of linear soficity in the complex rank metric and attribution for the related amplification and field reduction. |

### Decision reviewed-linear-sofic

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:02 |
| status | proved |
| reason | I accept the proof after R2457 and the additional R2458 inspection of the single-prime chain. Formula (2) now spells out the limit by increasing precision used in both reviews. The qualification on AP17 concerns a comparison only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite normalized rank inequalities from modular factorizations, failure of linear soficity for an explicit torsion-free family and one element undetected over every fixed field in a universal group. |
| argument | [Argument](#argument) | Restricting and specializing scalars, projecting out all errors, counting images at high precision, tensor amplification and simultaneous embedding. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | One finitely presented torsion-free group with a central difference admitting (2) on fixed supports at each prime separately. |
| dependency | [C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes) | HNN extensions along infinite cyclic subgroups preserve the base and torsion-freeness. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Simultaneous embedding of the countably generated recursively presented torsion-free group. |
| support | [AP17](#relation-to-linear-soficity) | Definition of linear soficity in the complex rank metric and attribution for the related amplification and field reduction. |
| review | [R2458](../audits/reviews/Yin_R_A2458_v1.md#finding) | Independent inspection through the construction, topology and source statements for the single-prime family, excluding the simultaneous embedding. |
| review | [R2457](../audits/reviews/Yin_R_A2457_v1.md#finding) | Independent inspection of both C2484 and the whole deduction including all fixed fields in the universal-group corollary. |
