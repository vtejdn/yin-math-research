---
author: Yin
---

# Exact relative independence and the largest support in a tracial ultraproduct

We give a proof of the relative independence conclusion of Popa's Theorem 4.3 without the arbitrary-corner statements of Lemmas 3.2 and 4.5.
For an uncentered family there is a spectral formula for the maximum trace of a corner supporting the same conclusion.
Even countably many further target algebras can be tested simultaneously.

## Statement

### Algebras and support constraints

Let \(M=\prod_\omega(M_n,\tau_n)\) be a tracial ultraproduct along a free ultrafilter on the positive integers, for von Neumann algebras with faithful normal tracial states, with its tracial state \(\tau\).
Take a unital von Neumann subalgebra \(Q\), with \(D=Q'\cap M\), satisfying one of the following.

1. \(Q=\prod_\omega Q_n\) for unital von Neumann subalgebras \(Q_n\subseteq M_n\) and \(Q\nprec_M D\).
2. \(M\) is of type \(\mathrm{II}_1\), \(D\) is separable for the trace \(L^2\) metric and \(Q=D'\cap M\).

The embedding notation is that of [Pop14, §1.5](../audits/literature/Pop14/Yin_U001.md#pop14-u001).
Allow a countable list \(\mathcal P\) of target von Neumann subalgebras including \(D\).
Each additional target \(P\) must satisfy \(Q\nprec_M P\) and be either a product subalgebra as in 1 or separable in the trace metric.

Take a projection \(f\in Q\), a trace-metric separable set \(X\subset M\), and another such set \(A\subset M\) containing \(I\) for the endpoints.
For a nonzero projection \(e\in Q,\ e\le f\), the following are equivalent.

- \(E_D(e x)=0\) for all \(x\in X\).
- There is a Haar unitary \(u\) of \(eQe\) for its normalized trace such that, for the diffuse abelian algebra \(B=W^*_{eQe}(u)\), we have
  \[
               E_P(a b_1 x_1 b_2\cdots x_{l-1}b_l c)=0              \tag{1}
  \]
  for every \(P\in\mathcal P,\ l\ge1,\ a,c\in A,\ x_i\in X\) and \(b_i\in B\) with \(\tau(b_i)=0\).

Allow \(e=0\) as a trivial support.
The maximum trace of a support equals
\[
 \begin{split}
 \max_{0\le h\le f,\ h\in Q,\ E_D(hx)=0\ (x\in X)}\tau(h)
      =\inf_{r,x_i,d_i}\tau\!\left(
           \left(f-f\operatorname{Re}E_Q\left(\sum_{i=1}^r x_i d_i\right) f
                 \right)_+\right),                                 \tag{2}
 \end{split}
\]
where the lists are finite, possibly empty, \(x_i\in X,\ d_i\in D\).
More generally for any feasible \(h\) and countable list \(T_j\in M\), a single support \(e\) can be required to satisfy \(\tau(e)=\tau(h)\) and \(\tau(eT_j)=\tau(hT_j)\) for every \(j\).

For the [two classes of Pop14, §4.1](../literature/pdf/Pop14--arxiv.pdf#page=51), take the ultraproduct of finite factors with dimensions tending to infinity.
Putting \(f=I\), \(\mathcal P=\{D\}\), \(X\subset M\ominus D\) separable and \(A=X\cup\{I\}\) gives [Theorem 4.3, second text p. 21](../literature/pdf/Pop14--arxiv.pdf#page=52) on the full support.
The earlier [corner counterexamples](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) and this conclusion are compatible.
Equation (1) is imposed only on the indicated endpoint and interior sets.

## Argument

### Diagonal selection and the two classes

Use the [tracial ultraproduct convention of AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts).
All variables selected below can be taken from the closed ball of radius two at each coordinate.
Indeed a contraction in the quotient has a bounded representative of norm less than two by the quotient norm.
One could truncate it to contractions by its absolute value without changing the class.
A nonnegative error function built from traces, \(L^2\) distances and bounded polynomial operations on a fixed list has its value in the ultraproduct given by the coordinate ultralimit.
The same holds for \(L^1\) norms by uniform polynomial approximation to the square root on bounded intervals.

We use the [epsilon test of Kirchberg and Rørdam, Lemma 3.1](../audits/literature/KR14b/readme.md#the-epsilon-test) for countably many such conditions.
For every finite initial list suppose all errors can be made arbitrarily small in the ultraproduct.
At coordinate \(n\) take the largest \(j\le n\) for which the first \(j\) errors are simultaneously less than \(1/j\), allowing \(j=0\) with no tests.
Every fixed lower bound on \(j\) holds on a set in \(\omega\).
Choose a solution at this very index \(j\).
Its class solves every condition.
This choice includes the errors imposing any required supports, their traces, and the endpoints at both ends of a word.

For a product subalgebra the expectation acts coordinatewise by the trace pairing against the subalgebra and \(L^2\) contraction.
In case 1 we have
\[
                           D=\prod_\omega(Q_n'\cap M_n).
\]
For a bounded \(x_n\) the distance in \(L^2\) to \(Q_n'\cap M_n\) is at most \(\sup_{v\in\mathcal U(Q_n)}\|[v,x_n]\|_2\).
Indeed the closed convex hull of the conjugates contains its least norm point, which is invariant, bounded and equal to the commutant expectation by the trace pairing, as in [C976](Yin_C_A0976_v1.md#variation-in-the-original-factor).
Choosing near-maximizers in each coordinate proves the inclusion from commutation with the product, and the reverse is immediate.
This is also the [commutant formula of Pop14, §1.6](../literature/pdf/Pop14--arxiv.pdf#page=39).
Thus membership of a variable \(v\) in the product \(Q\) can be imposed by \(\|v-E_Q(v)\|_2=0\).
For \(Q\) in case 2 impose commutation with a trace-metric dense sequence in the unit ball of \(D\).
For a target \(P\), zero expectation of a bounded word \(W\) is expressed either by the coordinatewise test \(\|E_P(W)\|_1=0\) for a product or by countably many trace tests \(|\tau(y^* W)|=0\) against a dense sequence in the unit ball of a separable \(P\).

### Nonembedding in the second class

We check the part of [Pop14, Proposition 4.2(5)](../literature/pdf/Pop14--arxiv.pdf#page=51) needed here.
For every nonzero projection \(p\in Q\) the corner \(pQp\) consists of the \(z=pzp\) commuting with \(D\).
All those conditions are expressible by countably many tests as above.
The same is true of \(pMp\) with no commutation tests.

A corner given by such tests and with no minimal projection cannot have a separable unit ball for the trace metric.
To see this, every projection in it can be divided into two of equal scalar trace.
Indeed one can find arbitrarily small nonzero subprojections by splitting and retaining a smaller part, and then take a maximal subprojection of trace at most half, using increasing joins.
A strict inequality would allow adding a small piece.
Successive halvings inside \(p\) give infinitely many pairwise \(L^2\)-orthogonal sign functions of norm one in the corner, by taking opposite signs on each pair of children at the next level.
Their mutual trace-metric distances are \(\sqrt{2\tau(p)}\).
Against any proposed countable dense list of contractions we can therefore impose, finitely at a time, distances at least \(\sqrt{\tau(p)}/2\) from its members.
The diagonal test, including the contraction condition \(\|(|z|-I)_+\|_2=0\) by continuous functional calculus, gives a contradiction to density.

In particular no nonzero \(pMp\) is separable.
If \(Q\) had a minimal projection \(p\), the corner identity \(Dp=(pQp)'\cap pMp\) from [the first part of C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence), proved there before using nonembedding, would give \(Dp=pMp\).
This contradicts separability of \(D\).
Every nonzero \(pQp\) therefore has no minimal projection, and the same diagonal argument shows its unit ball is nonseparable.

If \(Q\prec_M D\) were witnessed on \(pQp\) by \(\psi,v\) in §1.5, the functional \(x\mapsto\tau(xvv^*)\) would be faithful there by the support requirement.
For \(x\in pQp\),
\[
         \tau(x^*xvv^*)=\|xv\|_2^2=\|v\psi(x)\|_2^2
                                             \le\|\psi(x)\|_2^2 .
\]
On bounded sets the metric on the left after taking square roots induces the trace topology.
Indeed the density \(E_{pQp}^{pMp}(vv^*)\) is a positive contraction of support \(p\) by faithfulness.
Restricting to its spectral cut above \(\delta>0\) bounds the squared \(L^2\) norm there by the weighted square divided by \(\delta\), and the complement has trace tending to zero.
Thus the inverse on the image of the unit ball in the separable algebra \(D\) would be continuous in the trace metrics, making that ball separable.
This contradiction proves the required nonembedding.

### A fixed corner and countably many tests

If (1) holds, use \(a=c=I,\ l=2,\ b_1=u^*, b_2=u\) and \(P=D\).
This gives \(E_D(e x)=0\) by trace pairing since \(uu^*=e\) commutes with \(D\).
Conversely let \(e\ne0\) satisfy that centering condition, equivalently \(E_D(e x e)=0\).
Choose countable trace-metric dense lists in \(X,A\), including the identity in the endpoint list.
If \(X\) is empty only the length-one tests occur.
We impose on \(u\in Q\) the two equations \(u^*u=uu^*=e\), vanishing traces at all positive powers, and (1) for nonzero signed powers of \(u\) on the chosen lists.
Negative powers in this corner use \(u^*\).
These are countably many tests of the kind above.

For any finite set of the requirements, let \(N\) bound the absolute values of its nonzero exponents.
Split \(e\) into \(2^j>N\) equivalent projections in \(Q\) by [C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence).
Placing the \(2^j\)-th roots of unity on the pieces gives a unitary \(u_0\) in \(eQe\) with
\[
                        E_D(u_0^k)=0,\qquad 0<|k|\le N .
\]
Indeed equivalent pieces have equal expectation onto \(D\) by moving the partial isometry through each trace pairing.
Use [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) at the support \(e\) with the finite original internal list enlarged by these powers, and the prescribed endpoints.
Use \(D\) and all target algebras in the finite tests.
For the resulting unitary \(v\) of \(eQe\) set \(u=v u_0 v^*\).
Every occurrence of \(u^k\) now contributes \(v u_0^k v^*\), so a length \(l\) requirement is covered by length \(2l\) in C1004.
This gives simultaneous arbitrary accuracy in the finite list.
The two support equations are exact already and the finitely required power traces vanish.

The diagonal criterion gives one such \(u\) solving the countable list exactly.
Its nonzero power traces vanish, hence its law in the normalized corner is Haar by uniform density of trigonometric polynomials on the circle.
The generated algebra is diffuse abelian.
Extend the tests to all of \(X,A\) one entry at a time by trace \(L^2\) continuity of multiplication with the other entries fixed and contractivity of expectation.
Then extend to every centered entry of \(B\) by the same reasoning, using the \(L^2\)-density of the span of nonconstant powers in the centered subspace for Haar measure.
This proves the equivalence.
The ultraproduct of finite factors with dimensions tending to infinity is a type \(\mathrm{II}_1\) factor by [AP18, Proposition 5.4.1](../audits/literature/AP18/readme.md#tracial-ultraproducts), so this covers both indicated cases of Pop14.

### Prescribing the support by linear data

Given \(h\) as in (2), seek a projection \(e\in Q\) with \(e\le f\), \(E_D(e x)=0\) for the dense list from \(X\), and the indicated trace and pairings.
Impose \(e^*=e^2=e\), \(fe=e\) by trace norm tests, in addition to the membership and expectation tests above.
Any finite sublist can be met to arbitrary accuracy by [C1005, (1)–(2)](Yin_C_A1005_v1.md#attainable-supports), using only the target \(D\).
Indeed the approximating projections have the desired pairings in the limit, and \(E_D(e x)\) tends to zero in \(L^1\).
The diagonal choice therefore supplies a single projection satisfying all the requirements.
The centering extends by continuity in the trace metric.
A nonzero such projection supports (1) by the preceding construction with all the targets, independently of their use in choosing \(e\).
Conversely every support is already feasible in the interval.
Now [C1005, (3)](Yin_C_A1005_v1.md#a-dual-spectral-formula) gives (2).

## Current assessment

[Selected decision](#decision-reviewed-exact-independence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:37 |
| status | open |
| reason | Check the full relative independence conclusion in both ultraproduct classes without invoking the failed corner lemmas. Determine all admissible supports and maximize their traces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two classes of tracial ultraproduct inclusions, countable further targets, the full equivalence for a prescribed support, exact attainment with countably many pairings and the recovery of Pop14 Theorem 4.3. |
| argument | [Argument](#argument) | The diagonal criterion on bounded coordinates, the nonseparability argument in the commutant class, finite-order preliminary unitaries, the two uses of exact selection and the spectral formula. |
| dependency | [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Full support for finite tests, halving and the general corner commutant formula in (3) proved before any nonembedding argument. |
| dependency | [C1005](Yin_C_A1005_v1.md#decision-reviewed-support-value) | Approximation by support projections with conditional tests and the dual spectral formula. |
| dependency | [KR14b](../audits/literature/KR14b/readme.md#the-epsilon-test) | Lemma 3.1 for simultaneous diagonal selection, also written out at the needed scope. |
| dependency | [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient and Proposition 5.4.1 for the factor case. |
| dependency | [C976](Yin_C_A0976_v1.md#variation-in-the-original-factor) | Convex averaging in trace Hilbert space, with the commutant in place of the scalars. |
| support | [Pop14](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) | Theorem 4.3 in the second preprint text and the two earlier failed assertions excluded as dependencies. The commutant formula and the nonembedding for the second class are checked directly. |

### Decision reviewed-exact-independence

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:42 |
| status | proved |
| reason | The finite support correction and a countable diagonal test give the full relative independence statement in both classes and exact supports attaining the spectral maximum. Largest refers to trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two classes of tracial ultraproduct inclusions, countable further targets, the full equivalence for a prescribed support, exact attainment with countably many pairings and the recovery of Pop14 Theorem 4.3. |
| argument | [Argument](#argument) | The diagonal criterion on bounded coordinates, the nonseparability argument in the commutant class, finite-order preliminary unitaries, the two uses of exact selection and the spectral formula. |
| dependency | [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Full support for finite tests, halving and the general corner commutant formula in (3) proved before any nonembedding argument. |
| dependency | [C1005](Yin_C_A1005_v1.md#decision-reviewed-support-value) | Approximation by support projections with conditional tests and the dual spectral formula. |
| dependency | [KR14b](../audits/literature/KR14b/readme.md#the-epsilon-test) | Lemma 3.1 for simultaneous diagonal selection, also written out at the needed scope. |
| dependency | [AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient and Proposition 5.4.1 for the factor case. |
| dependency | [C976](Yin_C_A0976_v1.md#variation-in-the-original-factor) | Convex averaging in trace Hilbert space, with the commutant in place of the scalars. |
| support | [Pop14](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) | Theorem 4.3 in the second preprint text and the two earlier failed assertions excluded as dependencies. The commutant formula and the nonembedding for the second class are checked directly. |
| review | [R964](../audits/reviews/Yin_R_A0964_v1.md#finding) | All hypotheses and conclusions, including commutant-class nonembedding, the support value and the specialization to Pop14 Theorem 4.3 in the second preprint text. |
