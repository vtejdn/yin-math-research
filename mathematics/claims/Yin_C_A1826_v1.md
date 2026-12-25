---
author: Yin
---

# Which automorphism orbits can have many points in a box?

For any fixed number of abelian labels, an orbit with a nonperiodic exponential coordinate has only logarithmically many points in the box of their short combinations.
Periodic orbits have bounded intersection.
The only remaining case is polynomial motion after passing to a power of the automorphism, and the degree of that motion improves the count.
In particular the worst uniform upper bound loses no logarithm starting with two labels.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They refine [C1800](Yin_C_A1800_v1.md#statement) for the estimation of orbit averages in [C1825](Yin_C_A1825_v1.md#statement).
I give a short discriminant proof of the particular root bound needed here.
For comparison see [Bilu, Theorem 1.1 and Section 3](../audits/literature/Bil97/readme.md) for equidistribution of small points and [Dimitrov, Theorem 1](../audits/literature/Dim19/readme.md) for a stronger bound on the maximum root modulus independent of sparsity.

## Statement

Let \(\alpha\) be an automorphism of a torsion-free abelian group \(H\).
Fix \(r\ge1\), arbitrary \(a_i\in H\), \(1\le i\le r\), and \(R\ge1\).
Put
\[
  B_R=\left\{\sum_{i=1}^r b_i a_i:\ b_i\in\mathbb Z,\ |b_i|\le R\right\},
       \qquad M(v)=\#\big(\{\alpha^jv:j\in\mathbb Z\}\cap B_R\big).
\]
Work in \(\mathbb Q\otimes H\).
For \(v\ne0\) use the monic minimal annihilating polynomial \(P\) of \(\alpha\) on \(v\), when it exists.
All constants below depend only on \(r\).

* If no such polynomial exists then \(M(v)\le r\).
* If some root of \(P\) is not a root of unity then \(M(v)\le C_r\log(2R)\).
* Otherwise let \(k+1\) be the largest root multiplicity.
  Then \(M(v)\le C_r\) for \(k=0\) or \(k\ge r\), and
  \[
                 M(v)\le C_r R^{(r-1)/k}\qquad(1\le k<r).            \tag{1}
  \]
  Here \(k\) is the degree of the orbit as a polynomial of the step number on each residue class modulo a common period of the roots.

Consequently \(M(v)\le C_r R^{r-1}\) for \(r\ge2\), including \(v=0\).
The general bound and the logarithmic count in the second case have sharp orders by the shear and doubling examples of [C1800](Yin_C_A1800_v1.md#examples), with zero padding if needed.

## Argument

### A first moment of conjugates

For each \(\eta>0\) there are \(c>0\) and an integer \(D\) with the following property.
If an algebraic integer has degree \(d\ge D\) and all its conjugates \(z_i\) satisfy \(|z_i|\le e^c\), then
\[
                        \left|d^{-1}\sum_i z_i\right|<\eta .           \tag{2}
\]
Indeed put \(w_i=e^{-c}z_i\).
The discriminant is a nonzero integer by the elementary symmetric polynomial theorem and separability.
Thus \(\sum_{i\ne j}\log|w_i-w_j|\ge -d(d-1)c\), summing ordered pairs.
For \(0<s<1\),
\[
 |w_i-w_j|\le |1-w_i\overline{w_j}|
                  \le s^{-1/2}|1-sw_i\overline{w_j}|
\]
by squaring, using \(|w_i|\le1\).
Over all pairs including the diagonal, the sum of \(\log|1-sw_i\overline{w_j}|\) is
\(-\sum_{m\ge1}s^m|\sum_i w_i^m|^2/m\) by the power series.
The diagonal terms are each at least \(\log(1-s)\).
Consequently
\[
  s\left|d^{-1}\sum_i w_i\right|^2
       \le c-\tfrac12\log s-d^{-1}\log(1-s).
\]
Choose \(s\) close to one, then \(c\) small and \(D\) large to prove (2).

The same conclusion holds with no degree bound for any nonzero algebraic integer which is not a root of unity, on making \(c\) smaller.
Indeed in degree below \(D\) only finitely many monic minimal polynomials have all roots bounded by two, by the coefficient bounds from their roots.
If all conjugate moduli are at most one, the positive powers are algebraic integers in the same finite collection of possible roots, hence the original number is a root of unity.
We may therefore exclude the remaining finite possibilities by decreasing \(c\).

An average of powers over the conjugates of an algebraic number gives the same mean as averaging over the distinct conjugates of that power.
For example factor the minimal polynomial over the field of the power to see that each embedding of the latter field extends equally often, by adjoining a root of the transported minimal polynomial.

### Sparse relations among powers

Let \(\lambda\) be an algebraic unit which is not a root of unity.
If at most \(r+1\) powers with distinct integer exponents in an interval of length \(L\ge1\) satisfy a nontrivial rational linear relation, then some conjugate \(\mu\) has
\[
                        |\log|\mu||\ge c_r/L                         \tag{3}
\]
for a constant \(c_r>0\).
Translate the exponents \(t_j\) into \([0,L]\).
Suppose all conjugates violate (3).
In the normalized Gram matrix of the vectors \((\mu^{t_j})_\mu\) using mean inner product, diagonal entries are at least \(e^{-2c_r}\).
An off-diagonal entry differs from the mean of \(\mu^{t_i-t_j}\) by at most \(e^{c_r}(e^{2c_r}-1)\) since
\(\mu^{t_i}\overline{\mu^{t_j}}=\mu^{t_i-t_j}|\mu|^{2t_j}\).
The power with exponent \(t_i-t_j\) is a nonzero algebraic integer and not a root of unity, including for negative differences.
By (2) and the bounded degree observation with \(\eta=1/(4r)\), choosing \(c_r\) sufficiently small makes the Gram matrix strictly diagonally dominant.
It is then nonsingular by looking at a largest coordinate of any possible null vector.
This contradicts the relation, which holds at every conjugate.

### Exponential coordinates

We show that for every nonzero complex number \(\lambda\) which is not a root of unity and any complex \(x_i\),
\[
 \#\left\{j\in\mathbb Z:\lambda^j=\sum_i b_i x_i,\quad
                       b_i\in\mathbb Z,\ |b_i|\le R\right\}
                         \le C_r\log(2R).                            \tag{4}
\]
All powers are distinct, so the set is finite.
For a subset of \(m\) hits with all its subset sums distinct,
\[
                         2^m\le(2mR+1)^r,
\]
by adding the integer vectors of representatives.
This implies \(m\le C_r\log(2R)\), absorbing the logarithm of \(m\) on the left for large \(m\).
If any subset sums coincide after removing common terms, \(\lambda\) satisfies a polynomial relation with constant and leading coefficients equal to signs, by clearing the least exponent.
It must be an algebraic unit.
Thus only the unit case needs work.

Write the hit times in order and assume there are at least \(r+1\).
Let \(L\) be the shortest span of \(r+1\) successive times.
Their powers lie in a space of rational dimension at most \(r\), so (3) applies.
Choose every \(rD_0\)-th time starting with the first, where \(D_0\) is a positive integer with \(D_0c_r>\log2\).
Consecutive selected times differ by at least \(D_0 L\).
At the conjugate of (3), the corresponding powers in one order of traversal have successive modulus ratios greater than two.
A largest term then dominates the sum of all previous moduli, so the subset sums are distinct there.
An equality at \(\lambda\) would also hold there.
The selection keeps at least a fraction \(1/(rD_0)\), proving (4).

If the iterates of \(v\) are rationally independent, the dimension bound gives \(M(v)\le r\).
Otherwise there is a minimal polynomial as in the statement, with nonzero constant coefficient by invertibility.
On the cyclic span of \(v\), evaluation
\[
                        F(\alpha)v\longmapsto F(\lambda)
\]
for rational Laurent polynomials \(F\) is a rational-linear functional at any root \(\lambda\) of \(P\), since every relation is divisible by \(P\) after clearing negative exponents.
Extend the functional to the ambient rational space by a basis extension.
If \(\lambda\) is not a root of unity, use (4) with \(x_i\) the images of the labels.

### Periodic coordinates

First note that a rational subspace of \(\mathbb C\) of dimension at most \(r\) contains only \(O_r(1)\) roots of unity.
Indeed let \(E\) be the finite set of roots of unity of degree less than the \(D\) in (2) for \(\eta=1/(2r)\).
Finiteness follows from the same coefficient bounds as above.
From a finite list of distinct roots of unity in the subspace, repeatedly select a point and remove all those whose quotient by it lies in \(E\), including itself.
If \(r+1\) selections occur, average the Gram matrix of their conjugate vectors over the complex embeddings of the common field they generate.
These embeddings are obtained by adjoining algebraic generators one at a time, so the equal multiplicity observation used above applies to every quotient.
The diagonal entries are one, while each off-diagonal entry is an average of conjugates of a quotient of degree at least \(D\).
Its modulus is below \(1/(2r)\) by (2).
This again contradicts rational dependence.
Thus the initial list has at most \(r\#E\) elements.

Now let all roots \(\lambda\) of \(P\) be roots of unity.
Map the cyclic span into the tuple of evaluations at the distinct roots.
On the intersection of that span with the rational span of the labels, at most \(r\) coordinates suffice to distinguish all images.
Indeed choose any coordinate that decreases the common kernel until none does.
Each retained coordinate has at most \(O_r(1)\) possible values on hits by the preceding bound.
Hence the hits give only \(O_r(1)\) different tuples.
Let \(m\) be the least common multiple of the root orders.
The tuples distinguish precisely the residues of the hit times modulo \(m\).
On one such residue \(j_0\) the orbit is
\[
           \alpha^{j_0+mn}v=\sum_{i=0}^k\binom ni w_i,\qquad
           w_i=(\alpha^m-I)^i\alpha^{j_0}v .
\]
Indeed \(T^m-1\) has simple roots, so the nilpotence index of \(\alpha^m-I\) on this cyclic span is \(k+1\), by minimality of \(P\).
The binomial expansion holds also for negative integers by the recurrence in \(n\), since \(\alpha^m\) is invertible.
The \(w_i\) are independent, by applying successive powers of \(\alpha^m-I\) to a relation starting with its least nonzero index.

The case \(k=0\) is immediate.
If \(k\ge r\), any \(r+1\) different step numbers would give independent vectors by the Vandermonde determinant on the first \(r+1\) binomial coordinates.
There are therefore at most \(r\) hits in this residue.
For \(1\le k<r\), suppose there are \(M_0\ge1\) hits in this residue.
The sums of \(k\) hits, allowing repetitions, determine the multiset of their step numbers.
Indeed they give the sums of all powers through degree \(k\) since the binomial polynomials form a triangular basis.
These determine the monic polynomial with those \(k\) roots by expanding its logarithmic derivative at infinity, or by Newton's identities.
All sums are in \(B_{kR}\) and have value \(k\) under a rational functional giving the \(w_0\) coordinate, extended to the full space.
At least one label has nonzero value under this functional because there was a hit.
Thus fixing all other coefficients determines the remaining one.
It follows that
\[
               M_0^k/k!\ \le\ (2\lfloor kR\rfloor+1)^{r-1}.
\]
Summing the resulting bounds over the bounded number of residues proves (1).

## Current assessment

[Selected decision](#decision-reviewed-orbit-degrees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:44 |
| status | open |
| reason | The uniformity in the action and all algebraic cases await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit counts, logarithmic intersection for complex powers and the polynomial degree bound. |
| argument | [Argument](#argument) | Discriminant bound on conjugate means, sparse dependence, distinct subset sums and reconstruction by power sums. |
| dependency | [C1800](Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Examples for the worst-case orders only. |
| support | [Bil97](../audits/literature/Bil97/readme.md#yin) | Comparison for the first moment of conjugates. |
| support | [Dim19](../audits/literature/Dim19/readme.md#yin) | Comparison for the bound on root moduli. |

### Decision reviewed-orbit-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:47 |
| status | proved |
| reason | I accept the proof. A sparse relation forces growth at a conjugate, and the polynomial part admits reconstruction from power sums. The two examples give the stated worst orders. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit counts, logarithmic intersection for complex powers and the polynomial degree bound. |
| argument | [Argument](#argument) | Discriminant bound on conjugate means, sparse dependence, distinct subset sums and reconstruction by power sums. |
| dependency | [C1800](Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Examples for the worst-case orders only. |
| support | [Bil97](../audits/literature/Bil97/readme.md#yin) | Comparison for the first moment of conjugates. |
| support | [Dim19](../audits/literature/Dim19/readme.md#yin) | Comparison for the bound on root moduli. |
| review | [R1789](../audits/reviews/Yin_R_A1789_v1.md#finding) | All cases, uniformity, sharpness and external comparisons. |
