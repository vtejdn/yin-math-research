---
author: Yin
---

# Descent to a reflection and the cost of normalizing a denominator

## Statement

Let \(K\) be a locally indicable normal subgroup of index two in a discrete group \(L\).
For \(t\in L\setminus K\) put \(h=t^2\) and \(\alpha=\operatorname{Ad}_t\).
Use \(D_J\) for the division closure of \(\mathbb CJ\) in the algebra of operators affiliated with the regular group von Neumann algebra of \(J\).
The [locally indicable theorem](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) gives division rings for \(K\) and its subgroups.
Suppose \(\chi:K\to\mathbb Z\) is onto and \(\chi\alpha=-\chi\).
Put \(N=\ker\chi\), choose \(s\in K\) with \(\chi(s)=1\), and set \(R=D_N[s^{\pm1};\operatorname{Ad}_s]\), with coefficients on the left.

For \(d\in D_K^\times\) consider the right ideal
\[
                        J_d=\{p\in R:d\alpha(p)\in R\}.
\]
It has a nonzero generator of least Laurent width, the difference between highest and lowest exponents.
Every element of least width among the nonzero elements generates it.

1. If \((dt)^2=1\), every generator \(q\) satisfies \(q^{-1}dt q\in D_N^\times s^j t\) for some integer \(j\).
   The same assertion holds if \(h\) is central in \(L\) and \((dt)^2=h\).
   Thus conjugation places the element over a reflection of \(L/N\).
   In particular, if \(L\) is torsion-free and fails complex strong Atiyah, [v1](Yin_C_A0036_v1.md#statement) gives such a witness with square one, and the preimage of that reflection fails complex strong Atiyah.
   There is no finite-generation condition on \(N\).
2. For every even \(n\ge8\) there are two examples, both with \(K\) finitely generated and \(N\) free abelian of finite rank, in which **any** generator \(q\) having at least one Laurent coefficient equal to one satisfies
   \[
             T_K(d)\ \le\ 6\exp^2(6)\ <\ \exp^2(n)
                \ \le\ \min\{T_K(q),T_K(q^{-1}d\alpha(q))\}.
   \]
   Here \(T_K\) is the [minimum rational-expression tree](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) over \(\mathbb C^\times K\), a natural number denotes the tree with that many leaf children of the root, and \(\exp\) adjoins a new root above a tree.
   The first example has \(t^2=1\) and \((dt)^2=1\).
   The second has \(L\) torsion-free and \((dt)^2=t^2\) central of infinite order.
   In both examples all coefficients of both formal Laurent expansions of \(d,d^{-1}\) lie in the localization of \(\mathbb CN\) at nonzero binomials.
   Yet for a coefficient of \(q\) and for the coefficient of the monomial \(q^{-1}d\alpha(q)\), the reduced denominator has a prime factor whose nonzero multiples in \(\mathbb CN\) all have at least \(n\) group terms.
   In each example there is also a generator \(W\in\mathbb CK\) satisfying \(W^{-1}d\alpha(W)=s\).

Part 2 tests a normalization rule under two separate relaxations.
Neither example has both \(L\) torsion-free and \((dt)^2=1\).
The test places no lower bound on complexity minimized over the entire conjugacy orbit.

## Argument

### The right ideal and the exponent of the conjugate

The character gives \(K=N\rtimes\langle s\rangle\) with \(K/N\cong\mathbb Z\), \(\alpha(N)=N\), and \(\alpha(s)\in Ns^{-1}\).
Then \(h\in N\), since \(\alpha(h)=h\).
Write \(\sigma=\operatorname{Ad}_s\) and \(R=D_N[s^{\pm1};\sigma]\) with coefficients on the left.
The width of a nonzero Laurent polynomial is the difference of its highest and lowest exponents.
The [cyclic coordinates](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) identify \(D_K\) with its skew fraction field.
Right denominators exist by the same dimension argument on right coefficient spaces.

For arbitrary \(d\in D_K^\times\) the right ideal
\[
                 J=J_d=\{p\in R:d\alpha(p)\in R\}
\]
is nonzero since \(\alpha(R)=R\) and a right denominator of \(d\) lies in \(\alpha(J)\).
Any element \(q\) of least width in \(J\setminus\{0\}\) generates \(J\).
Indeed shift \(q\) and a second element on the right so their lowest degrees are zero, then cancel top coefficients by right multiples of \(q\).
A nonzero remainder would have smaller width.
Now suppose \(d\alpha(d)=c\) for \(c\in D_N^\times\).
For \(p\in J\),
\[
                d\alpha(d\alpha(p))=c h p h^{-1}\in R.
\]
Thus \(d\alpha(q)=q b\) for some \(b\in R\) for any generator \(q\).
When \(c=h^{-1}\) or \(c=1\) with \(h\) central, \(c h q h^{-1}=q c\), and hence \(b\alpha(b)=c\).
This forces width zero for \(b\), since widths add and \(\alpha\) preserves width.
Consequently \(q^{-1}dt q=b t\) belongs to \(D_N^\times s^j t\) for an integer \(j\).
In the quotient \(L/N\), the coset \(s^j tN\) is a reflection.
Indeed \(sN\) has infinite order, \(tN\) has order two and reverses \(sN\), and the two cosets of \(K\) give the infinite dihedral normal forms.
When \(L\) is torsion-free and \((dt)^2=1\), the conjugate \(b t\) is an order-two homogeneous unit over \(N\) for the subgroup \(\langle N,s^j t\rangle\).
Since \(N\) is locally indicable, [v1](Yin_C_A0036_v1.md#statement) applies at this index-two step as well.
This argument uses no finite generation of \(N\).

The graph argument [C399 v4](Yin_C_A0399_v4.md#the-two-operations) also transfers a failure to some reflection preimage, since \(L\) is the amalgam over \(N\) of the preimages of the two generating reflections of the infinite dihedral group.
Indeed a reduced alternating product of elements from the two preimages outside \(N\) maps to a nonempty reduced word in the free product of the two groups of order two.
The preimages generate since they include \(N\) and generate modulo \(N\).
Each has rank denominator at most two and agreement with \(N\) by the finite-index result there applied to its locally indicable subgroup \(N\), so the graph formula applies.

### A bounded input and a growing denominator

Fix an even \(n\ge8\).
Let \(N_0\) be the free abelian group on \(x_i,y_i\) for \(i\in\mathbb Z/n\mathbb Z\) and one more generator \(z\).
On \(N_0\) let \(\sigma\) advance both indices by one and fix \(z\), and set
\[
   \tau(x_i)=y_{-i-1},\qquad \tau(y_i)=x_{-i-1},
   \qquad \tau(z)=z^{-1}.
\]
Thus \(\tau^2=1\) and \(\tau\sigma\tau=\sigma^{-1}\).
Form \(K_0=N_0\rtimes_\sigma\langle s\rangle\), with \(s\) of infinite order.
The involution of \(K_0\) restricting to \(\tau\) and sending \(s\) to \(s^{-1}\) acts by the generator \(t\) in \(L=K_0\rtimes\langle t\rangle\).
Take \(\langle t\rangle\) either of order two or infinite cyclic.
In both cases \(K=K_0\times\langle t^2\rangle\), \(N=N_0\times\langle t^2\rangle\), and \(\sigma,\tau\) fix \(t^2\).
Every nontrivial finitely generated subgroup of \(K\) projects nontrivially to the \(s\)-exponent or lies in the free abelian \(N\).
This proves local indicability, and the same projection argument using the \(t\)-exponent proves torsion-freeness of \(L\) in the infinite cyclic case.
The [locally indicable theorem](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) supplies the actual division ring \(D_K\).
Here \(F=D_N=\operatorname{Frac}(\mathbb CN)\), as the commutative group algebra lies in that division ring and its field of fractions already contains the group algebra.

In \(R=F[s^{\pm1};\sigma]\) put
\[
       A=(1-s)(x_0+y_0s),\qquad B=1-s^n,\qquad
       a=A+zB,\qquad d=a\alpha(a)^{-1}.
\]
Both \(a\) and \(\alpha(a)\) are sums of six group terms.
We have \(d\alpha(d)=1\) and \(dt=a t a^{-1}\).
All the coefficients of both formal Laurent expansions of \(d\) and \(d^{-1}\) lie in the same localization of \(\mathbb CN\) at nonzero binomials.
In fact the two end coefficients of \(a\) are \(x_0+z,-z\), and the ends of \(\alpha(a)\) are their images in the opposite order.
The formal inverse at either end uses just the inverse of that end coefficient, translations by powers of \(\sigma\), sums and products.
The localization is stable under \(\sigma\) and \(\tau\).

Define in \(\mathbb CN\)
\[
 \begin{split}
 D&=\prod_{i=0}^{n-1}x_i-\prod_{i=0}^{n-1}y_i,\\
 P&=\sum_{j=0}^{n-1}(-1)^j
             \left(\prod_{i=0}^{j-1}y_i\right)
             \left(\prod_{i=j+1}^{n-1}x_i\right).
 \end{split}
\]
Adjacent terms cancel in \(x_0P+y_0\sigma(P)\), leaving \(D\).
The substitution \(\tau\) pairs summands \(j\) and \(n-1-j\) with opposite signs, so \(\tau(P)=-P\).
Also \(\sigma(D)=D\).
It follows that
\[
      aP=W(1-s),\qquad W=\sum_{j=0}^{n-1}W_j s^j,
\]
where
\[
 W_0=(x_0+z)P,\qquad W_1=y_1\sigma^2(P)+zP,\qquad
 W_j=zP\quad(2\le j<n).
\]
Indeed \((x_0+y_0s)P=D-y_0\sigma(P)(1-s)\), and \(BP=P(1+s+\cdots+s^{n-1})(1-s)\).
Since \(\alpha(P)=-P\), applying \(\alpha\) yields \(\alpha(a)P=\alpha(W)s^{-1}(1-s)\).
Canceling in the fraction field gives
\[
                     d=W s\alpha(W)^{-1}.                       \tag{1}
\]

### Why this is the least Laurent denominator

We verify \(J=WR\), so the choice of a shorter denominator cannot avoid the effect.
Use left ideals first and put \(I=Ra+R\alpha(a)\).
The identity \(\alpha(A)=-s^{-2}A\) follows from \(\alpha(x_0+y_0s)=s^{-1}(x_0+y_0s)\).
Also \(\alpha(B)=-s^{-n}B\).
Consequently
\[
                  a+s^2\alpha(a)=(z-z^{-1}s^{2-n})B\in I.
\]
The central polynomial \(C=1-z^{2n}s^{n(n-2)}\) is a multiple of \(z-z^{-1}s^{2-n}\) in the commutative Laurent subring on \(z,s\), by the geometric sum.
Thus \(CB\in I\).

Right multiplication by \(a\) in \(R/(C)\) is invertible.
Indeed this quotient has the left \(F\)-basis \(1,s,\ldots,s^{n(n-2)-1}\) by polynomial division and the invertible constant term.
In this basis the matrix entries use only polynomial expressions in the \(x_i,y_i\) with coefficients in \(\mathbb C[z^{\pm1}]\).
Setting all \(x_i,y_i\) to zero **in the matrix** gives right multiplication by \(zB\).
It is invertible since \(1-S\) and \(1-z^{2n}S^{n-2}\) are coprime over \(\mathbb C(z)\) for \(S=s^n\).
The determinant is therefore nonzero over \(F\).
This specialization argument concerns the displayed polynomial entries and requires no homomorphism setting a group unit to zero.
Write \(u a+v C=1\) for \(u,v\in R\).
Multiplication by the central \(B\) now gives \(B\in I\), whence \(A\in I\).
The displayed formulas for \(\alpha(A),\alpha(B)\) give the converse inclusion, so \(I=RA+RB\).

In \(R/(B)\), right multiplication by \(x_0+y_0s\) is invertible by setting all \(y_i=0\) in its matrix and retaining the nonzero diagonal \(x_i\).
Right multiplication by \(1-s\) has rank \(n-1\), since \(s\) cyclically permutes the \(n\) basis vectors by right multiplication.
It follows that \(I\) has left \(F\)-codimension one in \(R\).
On the other hand \(IP\subseteq R(1-s)\) by the two factorizations of \(aP,\alpha(a)P\).
Right multiplication by \(P\) preserves left codimension.
The left ideal \(R(1-s)\) has codimension one, by evaluating the sum of the left coefficients, whose kernel is exactly \(R(1-s)\).
Hence \(IP=R(1-s)\).
Canceling \(1-s\) on the right gives
\[
             RW+R\alpha(W)s^{-1}=R,
       \qquad RWs+R\alpha(W)=R.                                  \tag{2}
\]
For \(p\in J\) put \(w=\alpha(W)^{-1}\alpha(p)\).
Then \(\alpha(W)w=\alpha(p)\) and \(Wsw=d\alpha(p)\) both lie in \(R\).
Equation (2) implies \(w\in R\), so \(p\in WR\).
The other inclusion follows from (1).
The units of \(R\) are the monomials \(e s^k\) for \(e\in F^\times\), since widths add.
Thus all least-width generators are \(W e s^k\).

### Every coefficient normalization has a large denominator

For \(0\le i<n\) put \(f_i=\sigma^{-i}(W_i)\).
The generator with lowest degree zero and coefficient one in position \(i\) is \(q_i=W f_i^{-1}\).
A different degree origin only adds a power of \(s\) on the right.
From (1) one obtains
\[
          q_i^{-1} d\alpha(q_i)=\frac{f_i}{\sigma\tau(f_i)}s.      \tag{3}
\]
The three cases are
\[
\begin{array}{c|c|c}
 i&f_i&\sigma\tau(f_i)\\ \hline
 0&(x_0+z)P&-(y_0+z^{-1})\sigma(P)\\
 1&y_0\sigma(P)+z\sigma^{-1}(P)&-x_0P-z^{-1}\sigma^2(P)\\
 2\le i<n&z\sigma^{-i}(P)&-z^{-1}\sigma^{i+1}(P).
\end{array}
\]

The Laurent polynomial \(P\) is prime.
Divide by \(x_1\cdots x_{n-1}\), replace \(y_{j-1}\) by the variable \(u_j=y_{j-1}/x_j\) for \(1\le j<n\), then use the independent Laurent variables \(v_j=u_1\cdots u_j\) in place of \(u_j\).
These changes have inverse Laurent monomial changes.
The result is \(1+\sum_{j=1}^{n-1}(-1)^j v_j\), which generates a prime ideal by solving for \(v_{n-1}\) and localizing.
The affine span of the exponent vectors has dimension \(n-1\).
Distinct cyclic translates of \(P\) are nonassociate since precisely one \(y\)-coordinate has width zero in each, with different missing coordinates for different translates.

For \(i=0\), the prime \(\sigma(P)\) survives in the denominator of (3).
For \(2\le i<n\), the prime \(\sigma^{i+1}(P)\) survives since \(-i\not\equiv i+1\bmod n\) for even \(n\).
For \(i=1\) both binomials in \(z\) in the table are prime up to units.
Indeed their two coefficients are coprime Laurent polynomials in the other variables, so primitivity and linearity in \(z\) after shifting prove the assertion.
They are nonassociate, since after shifting to lowest \(z\)-degree zero their constant coefficients contain the distinct primes \(\sigma(P)\) and \(\sigma^2(P)\).
The surviving denominator prime here has a slice with exponent span of dimension \(n-1\) as well.

The same lower bound occurs in \(q_i\) itself.
For \(i=0\) take its coefficient in position two, which is \(zP/((x_2+z)\sigma^2(P))\).
For \(i=1\) take its constant coefficient \((x_0+z)P/f_1\).
Here \(f_1\) is prime and divides neither \(P\) nor \(x_0+z\) by the two \(z\)-slices.
For \(i\ge2\) the constant coefficient is \((x_0+z)P/(z\sigma^{-i}(P))\).

### The comparison of minimum trees

Use the [rooted trees](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) of Jaikin-Zapirain and López-Álvarez, and let \(T_H\) denote minimum complexity on \(D_H\).
Write \(m\) in a tree expression for the root with \(m\) leaf children.
The rational operation is \(\exp^2\), with \(\exp\) adjoining one root above its argument.
Thus
\[
                 T_K(d)\le6\exp^2(6)<\exp^2(n).                  \tag{4}
\]
Indeed \(6\exp^2(6)\) has six children \(\exp(6)\), each strictly smaller than the single child \(\exp(n)\) of the tree on the right.

Any nonzero multiple of one of the surviving primes above has at least \(n\) terms.
For any real linear functional on the exponents, the width of a product is the sum of the widths of its factors, since the two extremal products are nonzero in the Laurent domain.
The annihilator of all exponent differences of a product is therefore contained in that of either factor.
This proves the affine dimension bound and hence the term count.

An expression of tree less than \(\exp^2(n)\) can only invert expressions of tree strictly less than \(n\), by monotonicity of the tree operations.
These are polynomials with fewer than \(n\) terms, since a formal inverse already gives height greater than one.
In the commutative field \(F\) such an expression belongs to the localization at nonzero Laurent polynomials having fewer than \(n\) terms, with inverse of zero interpreted as zero.
No surviving prime can divide a product of the allowed denominators.
In particular, the coefficients with this obstruction lie outside the binomial localization containing both Laurent expansions, even if all their translates and all group monomials in \(N\) are available for sums and products.
It follows that the displayed coefficients of \(q_i\) and the coefficient in (3) have \(T_N\) at least \(\exp^2(n)\).

For a homogeneous term \(b s^j\) with \(b\in F^\times\), \(T_K(bs^j)=T_N(b)\).
Indeed the [equality case for Laurent coefficients](Yin_C_A0158_v3.md#minimal-expressions-and-strict-decrease) places every minimizing expression for \(b\) over \(K\) in the rational expressions over \(N\).
Multiplication by a group unit preserves the tree.
The same result bounds the tree of each homogeneous term of \(q_i\) by \(T_K(q_i)\).
Thus for every \(i\)
\[
     \min\{T_K(q_i),\,T_K(q_i^{-1}d\alpha(q_i))\}
                            \ \ge\ \exp^2(n)>T_K(d).
\]
A right shift by \(s^k\) only translates the denominator and multiplies the conjugate on both sides by \(s^{-k}\), preserving these complexities.
On the conjugate coefficient this applies \(\sigma^{-k}\), which preserves primality and the term count of every multiple.

## Comparison and limits

The unnormalized generator \(W\) has finite group-ring support and (1) gives \(W^{-1}d\alpha(W)=s\).
Thus the loss comes from pivot normalization even when both endpoint expansions are available.
In particular, minimizing the Laurent width and normalizing at an arbitrary occupied position does not implement a general descent theorem for the two calibrations.
The first example has torsion in \(L\), and the second has torsion in \(L/\langle t^2\rangle\), violating the quotient hypothesis in the [central root test of v2](Yin_C_A0036_v2.md#the-central-root-problem).
The two examples leave open what follows from the actual order-two equation together with torsion-freeness of \(L\), and how to select a generator by another criterion.

This project deduction by Yin's research agents on 2026-12-12 UTC applies the prime-index criterion of v1 and tests a further descent under a reversed character.
The earlier reviewed results in [v1](Yin_C_A0036_v1.md#decision-prime-index-witness) and [v2](Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections) keep their original statements and proofs.
A bounded search on 2026-12-12 UTC compared the existing finite-extension and Hughes-free sources with searches for virtually locally indicable groups, infinite dihedral quotients, skew Laurent rational complexity and minimal recurrences over division rings.
We use Proposition 5.1 and the rooted-tree operations of [Jaikin-Zapirain and López-Álvarez, arXiv v4, Sections 4–5](../audits/literature/JZLA20/Yin_U001.md#key-induction) at the previously inspected scope, via the hypotheses verified in [C158 v3](Yin_C_A0158_v3.md#minimal-expressions-and-strict-decrease).
This use includes the stated tree order and monotonicity without a new proof audit of their underlying sources.
The calculation of the common right divisor and the lower bound here use direct polynomial arguments.
No external minimal-realization or localization theorem is used.

The full [A0001](../tasks/Yin_T_A0001_v1.md#contract) concerns all torsion-free discrete groups and all finite complex group-ring matrices, with unnormalized matrix trace.
The tested stronger descent does not settle it.
The construction gives no zero divisors over a torsion-free group for [A0002](../tasks/Yin_T_A0002_v1.md#contract).
For [A0003](../tasks/Yin_T_A0003_v3.md#contract), [finite-index transfer](Yin_C_A0399_v4.md#the-two-operations) already supplies deletion of the local test in the virtually locally indicable case, regardless of integrality.

## Assessment history

### Decision reflection-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:25 |
| status | open |
| reason | The candidate reflection descent and both examples quantifying the cost of every single-coefficient normalization await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The least-width generator, transfer to a reflection and the two separate calibrations of coefficient normalization. |
| argument | [Proof](#argument) | The right ideal, explicit generator, codimension calculation and tree lower bounds for every normalized generator. |
| argument | [Limits](#comparison-and-limits) | The hypotheses omitted separately in the examples and the unrestricted choice of generator. |
| dependency | [Prime-index criterion](Yin_C_A0036_v1.md#decision-prime-index-witness) | Equivalence between failure of complex strong Atiyah and an order-two homogeneous unit for the original group and a reflection preimage. |
| dependency | [Locally indicable theorem](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | The actual division rings of the locally indicable coefficient groups, over the complex numbers. |
| dependency | [Cyclic coordinates and complexity](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | The skew fraction field and the equality case for the minimum tree of a homogeneous term. |
| dependency | [Rooted trees](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | The tree operations, monotonicity and comparison of expressions. |
| dependency | [Laurent coefficients](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 on coefficient complexity and equality for the minimizing expressions, for finitely generated K in part 2. |
| dependency | [Graphs and finite extensions](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Alternative reflection transfer by the graph formula and the finite-index comparison for A0003. |
| support | [Central roots](Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections) | The torsion-free quotient requirement in the comparison. |

### Decision reviewed-reflection-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:31 |
| status | proved |
| reason | The independent review verifies the skew Laurent conjugation and the lower bounds at every nonzero normalizing coefficient in both calibrations. Neither calibration refutes the simultaneous torsion-free and order-two assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The least-width generator, transfer to a reflection and the two separate calibrations of coefficient normalization. |
| argument | [Proof](#argument) | The right ideal, explicit generator, codimension calculation and tree lower bounds for every normalized generator. |
| argument | [Limits](#comparison-and-limits) | The hypotheses omitted separately in the examples and the unrestricted choice of generator. |
| dependency | [Prime-index criterion](Yin_C_A0036_v1.md#decision-prime-index-witness) | Equivalence between failure of complex strong Atiyah and an order-two homogeneous unit for the original group and a reflection preimage. |
| dependency | [Locally indicable theorem](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | The actual division rings of the locally indicable coefficient groups, over the complex numbers. |
| dependency | [Cyclic coordinates and complexity](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | The skew fraction field and the equality case for the minimum tree of a homogeneous term. |
| dependency | [Rooted trees](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | The tree operations, monotonicity and comparison of expressions. |
| dependency | [Laurent coefficients](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 on coefficient complexity and equality for the minimizing expressions, for finitely generated K in part 2. |
| dependency | [Graphs and finite extensions](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Alternative reflection transfer by the graph formula and the finite-index comparison for A0003. |
| support | [Central roots](Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections) | The torsion-free quotient requirement in the comparison. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0067_v3.md#reflection-denominators) | Both transfer statements, all optimal-width generators, both examples and the scope of the complexity obstruction. |

## Current assessment

[Selected decision](#decision-reviewed-reflection-denominators)
