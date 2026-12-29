---
author: Yin
---

# Uniformly few scaling multipliers with moving cyclic denominators

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2222](Yin_C_A2222_v1.md#statement) gives finiteness for fixed Schur systems and uniformity for ordinary products of bounded format.
Here the two denominator labels and all numerator labels can vary, even with the group.
In the case of two directions no bound on the number of terms in the common product is required.
The point is that its value at each label in an oriented expansion needs only boundedly many input coefficients.

## Statement

Fix positive integers \(n,B\).
Let \(G\) be a countable discrete group and \(U\) the algebra of operators affiliated to its group von Neumann algebra for left regular convolution.
Let \(g,h\) have infinite order and take
\[
           P=(1-g)^{-1}b,\qquad Q=(1-h)^{-1}d,\qquad
                  b,d\in M_n(\mathbb C G)
\]
invertible as fractions in \(M_n(U)\).
The denominators act diagonally.
Allow at most \(B\) nonzero scalar coefficients in each whole numerator, counting the group labels separately in each entry.

There is one finite set of algebraic numbers depending only on \(n,B\) containing all the multipliers
\[
                       P Q=\lambda Q P,\qquad\lambda\ne0             \tag{1}
\]
in the following cases.

1. \(g=h\), with no condition on conjugate intersections.
2. The cyclic subgroups of \(g,h\) have trivial intersection.
   Whenever \(x\) occurs in \(b\) and \(g,x h x^{-1}\) have nonzero powers in common, they belong to one cyclic subgroup.
   Also every entry of \(P Q\) is a finite sum of group-ring terms and fractions \(y(1-k)^{-1}\) with complex scalar weights, \(y,k\in G\) and \(k\) of infinite order.
   There is no bound on the number of these terms.

In case 2 the condition on the common product is automatic if \(\langle g,h\rangle\) is nonamenable.
Both extra conditions there are automatic if \(g,h\) are nonzero powers of generators of distinct malnormal infinite cyclic subgroups and \(\langle g,h\rangle\) is torsion-free.
Malnormality of \(H\) means \(H\cap xHx^{-1}=\{1\}\) for \(x\notin H\).

For example if \(P_0 Q_0=\lambda_0 Q_0 P_0\) for units with \(0<|\lambda_0|\ne1\), only finitely many distinct positive integers \(ij\) can have \(P_0^i,Q_0^j\) for \(i,j>0\) represented simultaneously in the indicated format with these fixed bounds.
Allow nonzero scalar multiples of either power.
The argument gives no exclusion of the particular algebraic multiplier \(1/64\).

## Argument

### Oriented coefficients

Consider finitely many right cyclic directions, including all those needed for the given sums.
Group the cyclic subgroups by commensurability and choose in each class one infinite common cyclic subgroup with a generator and an orientation.
This is possible since every pair in the class meets in finite index in both.
An original generator \(k\) is positive if a positive power generates the chosen subgroup with the specified orientation.
For finite sums of the indicated terms use functions on \(G\), representing ordinary labels by point masses and representing \(y(1-k)^{-1}\) by
\[
 \begin{cases}
  \mathbf 1_{\{y k^r:r\ge0\}},& k\text{ positive},\\
  -\mathbf 1_{\{y k^{-r}:r\ge1\}},&\text{otherwise}.
 \end{cases}                                                       \tag{2}
\]
A term with an additional final label is first written in this form by conjugating the generator.

These functions represent the sums faithfully and linearly, with left multiplication by labels acting by left translation.
Indeed inversion of direction in (2) is the identity \((1-k)^{-1}=-k^{-1}(1-k^{-1})^{-1}\).
Passing to a positive power \(k^m\) splits a ray into \(m\) rays according to the exponent modulo \(m\), just as for the finite geometric numerator.
Use now the common generators and fixed representatives on their cosets.
Shifting the starting point changes only finitely many point masses by Laurent division.
Thus the functions encode precisely the simple principal coefficients and the polynomial part of [C2251 (8)](Yin_C_A2251_v1.md#finite-coordinates-for-rational-cyclic-fractions).
Cosets for different chosen directions intersect in at most one label.
Reading sufficiently far along each ray recovers its principal coefficient and subtraction recovers the ordinary terms.
In particular each such function can be written on disjoint rays and finitely many other individual points, and is zero elsewhere.
For this take sufficiently late starts to remove all finite intersections and keep the finite corrections.
Conversely all assignments of constants on these disjoint pieces, zero elsewhere, are represented by the same kinds of fractions.

On a left orbit \(\{g^r y:r\in\mathbb Z\}\) every such function is zero sufficiently far out in at least one of the two directions.
Indeed a coset \(z\langle k\rangle\) meeting this orbit twice has cyclic direction commensurate with \(y^{-1}\langle g\rangle y\).
All such rays are oriented the same way relative to increasing or decreasing \(r\), since their generators have coherently oriented common powers.
The finitely many other rays each meet the orbit at most once.

### Bounded linear combinations at each label

In case 2 write \(S=PQ\) and use
\[
                   (1-g)S=X=bQ,\qquad (1-h)S=Y=\lambda d P .       \tag{3}
\]
Entrywise each right side is a sum of at most \(M=B^2\) terms (2), with coefficients products of two slots and possibly the additional variable \(\lambda\).
Write the functions with the same letters.
In each entry of \(X\) the underlying lines have the form \(x\langle h\rangle t\), where \(x\) occurs in \(b\).

Fix an entry and a label \(y\).
If the left \(g\)-orbit of \(y\) meets every such line in at most one point, sum the first difference from the end at which \(S\) vanishes.
The result for \(S(y)\) is a signed sum of at most \(M\) slot products.
This choice of end is made at the given solution.

If some line meets the orbit twice, then \(g\) and \(x h x^{-1}\) have nonzero powers in common and
\[
                          y\in\langle g\rangle x\langle h\rangle t .
\]
By hypothesis this set is contained in a right coset of an infinite cyclic subgroup containing \(g\).
That coset meets the left \(h\)-orbit of \(y\) at most once, since otherwise a nonzero power of \(h\) would have a nonzero power in \(\langle g\rangle\).
Thus all the exceptional sets, one per possible line, together cover at most \(M\) points of that \(h\)-orbit.
For some \(0\le r\le M\) the label \(h^{-r}y\) falls under the first calculation.
Use the second difference for the remaining \(r\) steps.
Consequently every \(S(y)\) is a sum of at most \(M+M^2\) signed input monomials, counting repetitions.
This is independent of every exponent used in passing to common cyclic generators.

### Finitely many coefficient systems

Keep this one solution, its group labels and the choices of orientation fixed.
Use a separate variable for each numerator coefficient, together with \(\lambda,\mu\) subject to \(\lambda\mu=1\).
For each label and entry choose one of the bounded sums just obtained as a polynomial for the candidate value of \(S\).
Although there are infinitely many labels, only a finite list of polynomials depending on \(B,n\) is available.

Require these polynomials to agree within each piece of the disjoint description of the original \(S\) in (2), and to vanish outside the pieces.
Impose both equations (3) at every label with these polynomials.
All equations come from one finite list over \(\mathbb Q\) depending only on \(n,B\), since they take differences of two candidate values or compare such a difference with a signed sum of at most \(M\) input monomials.
Discard repetitions.
The given point belongs to the resulting algebraic set.
At every point of that set the piece equations give an actual finite sum representing the candidate, including its values where the original coefficients vanished.
By faithfulness both differences then hold as operator equalities.
Since the two differences are invertible in \(U\), (1) follows.

For case 1 we have directly
\[
                       b(1-g)^{-1}d=\lambda d(1-g)^{-1}b .
\]
This is equivalent to (1) on multiplying by the common denominator or its inverse on the left.
Apply (2) to this equation alone.
Each label equation compares two signed sums of at most \(M\) monomials, giving the same finiteness of possible systems.

On every irreducible component of a resulting system containing the original full point, \(\lambda\) is constant.
Indeed the full loci of \(b,d\) contain the complement in that component of a countable union of proper closed subsets by [C128](Yin_C_A0128_v1.md#statement).
On this complement (1) holds for units.
For the fixed labels the Schur systems of [C2222](Yin_C_A2222_v1.md#balanced-products) apply to the commutator word.
For example \(P\) uses internal block \((1-g)I_n\), upper right block \(b\), lower left block \(-I_n\) and lower right block zero.
Thus only finitely many multipliers occur there.
The complement is Zariski dense by the uncountable-field argument in [C2222](Yin_C_A2222_v1.md#why-the-multiplier-cannot-vary).
Irreducibility gives constancy.
Take all constant values on all components of the finitely many rational systems, whether or not they admit a full realization.
As in [C2222](Yin_C_A2222_v1.md#uniformity-for-ordinary-products) this finite set is invariant under every automorphism of \(\mathbb C\), so consists of algebraic numbers.
The application to powers follows since the multipliers are \(\lambda_0^{ij}\).

### When the product condition follows

For nonamenable \(\langle g,h\rangle\) apply [C2251 (3)](Yin_C_A2251_v1.md#closure-under-solving-a-system-of-cyclic-differences) entrywise to (3), after grouping the right cyclic directions and using simple poles at one on common powers.
For powers of generators of distinct malnormal subgroups, conjugates of the primitive subgroups have trivial intersection unless equal.
In particular the meeting condition of case 2 holds.
For the right sides of (3) one may instead use these primitive directions, with simple poles at roots of unity by partial fractions.
Apply [C2259 (2)](Yin_C_A2259_v1.md#closure-and-the-obstruction) since the subgroup generated by \(g,h\) is then torsion-free and noncyclic.
Each simple fraction on a primitive generator \(k\) at such a phase can be written with denominator \(1-k^a\) for a positive integer \(a\), so the conclusion has exactly the required form.

## Current assessment

[Selected decision](#decision-reviewed-moving-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:31 |
| status | open |
| reason | Independent verification is pending for the pointwise bound, preservation of a finite ray expansion and uniformity over all groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform algebraic finiteness in both cases, the sufficient conditions and the application to simultaneous powers. |
| argument | [Argument](#argument) | Oriented functions, bounded sums, exceptional cosets, finite systems, generic fullness and closure. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Fullness off countably many proper closed subsets of the component. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, nonvariation and arithmetic of constant values in finitely many systems. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Faithfulness for finite cyclic sums and nonamenable closure. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Closure on primitive malnormal directions for a torsion-free noncyclic subgroup. |

### Decision reviewed-moving-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:34 |
| status | proved |
| reason | The pointwise bound and the finite systems were independently checked. The orbit argument now displays its coset explicitly and the scope comment refers only to the target algebraic multiplier. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform algebraic finiteness in both cases, the sufficient conditions and the application to simultaneous powers. |
| argument | [Argument](#argument) | Oriented functions, bounded sums, exceptional cosets, finite systems, generic fullness and closure. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Fullness off countably many proper closed subsets of the component. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, nonvariation and arithmetic of constant values in finitely many systems. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Faithfulness for finite cyclic sums and nonamenable closure. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Closure on primitive malnormal directions for a torsion-free noncyclic subgroup. |
| review | [R2253](../audits/reviews/Yin_R_A2253_v1.md#finding) | Both cases and all six targets, with the two wording clarifications recorded in the finding. |
