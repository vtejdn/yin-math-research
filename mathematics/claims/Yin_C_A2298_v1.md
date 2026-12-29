---
author: Yin
---

# Ratios forced at different cyclic poles by a scaling equation

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For simple poles on one malnormal cyclic subgroup, [C2281](Yin_C_A2281_v1.md#statement) imposes a growth condition on cyclic exponents in double cosets.
Here I impose no metric condition.
A comparison of singular values in long blocks forces some diagonal product to require more than one cyclic inverse.
The first such step detects a specific coincidence among scalar data.

## Statement

Take a countable discrete group \(G\) with a malnormal infinite cyclic subgroup \(H=\langle g\rangle\).
Thus \(H\cap x H x^{-1}=\{1\}\) for \(x\notin H\).
Let \(R=\mathbb C G\), and use the affiliated algebra \(U\) of the left group von Neumann algebra with the regular trace.
Let \(a\) be a monic squarefree polynomial whose roots are roots of unity.
Suppose
\[
      P=a(g)^{-1}b,\qquad Q=a(g)^{-1}d,\qquad b,d\in R
\]
are units in \(U\).
A common denominator can be used for any two such fractions.
Consider
\[
                         P Q=\lambda Q P,\qquad
                   0<|\lambda|\ne1.                                 \tag{1}
\]
Assume that \(\lambda\) is algebraic and **not** an algebraic unit.
This includes the target \(1/64\).

First remove unused poles and cancel common right factors as in [C2281](Yin_C_A2281_v1.md#formal-ring-and-the-two-comparisons).
Explicitly, remove a root \(\xi\) of \(a\) if both numerators are in \((g-\xi)R\), dividing both on the left.
If both are in \(R(g-\xi)\), divide both on the right, removing that root from \(a\) and conjugating the pair by \(g-\xi\).
Continue until neither operation applies.
For rational original data remove each full Galois orbit together, using the same side for its factors.
Keep the same notation for the reduced expressions.
On the cosets \(Hy\) write \(b=\sum b^y(g)y,\ d=\sum d^y(g)y\), using \(1\) for the coset \(H\).
An actual pole of \(P\) is a root of \(a\) with some \(b^y(\xi)\ne0\), and likewise for \(Q\).
Make the following three lists, each indexed by its indicated roots.

* At each shared pole take the nonzero scalar \(k(\xi)\) such that \(d^y(\xi)=k(\xi)b^y(\xi)\) for all \(y\).
  Its existence follows from (1).
* At a pole of \(P\) alone take \(q(\xi)=(d^1/a)(\xi)\) after regular cancellation.
* At a pole of \(Q\) alone take \(h(\xi)=(b^1/a)(\xi)\) in the same sense.

Then some **one** of these lists has two distinct indices \(\xi,\eta\) and nonzero values \(c(\xi),c(\eta)\) with
\[
                         c(\eta)=\lambda^j c(\xi)
                                    \quad\text{for some }j\ge1.       \tag{2}
\]
In fact the diagonal products defined just below must eventually all lie outside the first level of the formal ring.
At the first exit, say at step \(n\), (2) holds with \(j=2n-1\) or \(2n\) on the shared list, or \(j=n\) on one of the other lists.

For rational \(\lambda\) and rational original data \(a,b,d\), the two roots in (2) must have **different orders**.
In particular (1) is impossible for denominators \(1-g^p,1-g^q\) with \(p,q\) distinct primes and rational numerators, whether or not all the indicated poles are used.
This result leaves open cases admitting the required ratios.

## Argument

### Diagonal products and the first level

Choose \(l\ge1\) divisible by all surviving root orders, and put \(E=(1-g^l)^{-1}\).
Work in the formal ring over \(R\) adjoining this two-sided inverse.
Write \(M_j\) for the span of words with at most \(j\) copies of \(E\) and ordinary labels between and at the ends, so \(M_0=R\).
We use the integral bases and formal ring description of [C2262 (5)](Yin_C_A2262_v1.md#an-integral-module-for-adjoining-a-cyclic-inverse) and [C2281](Yin_C_A2281_v1.md#formal-ring-and-the-two-comparisons).
They give integral coordinates for integral words and a homomorphism to \(U\), with no injectivity assumption on the full ring.

As in [C2262 (3)](Yin_C_A2262_v1.md#two-congruences-from-the-product), the equation \(b a^{-1}d=\lambda d a^{-1}b\) lifts formally.
On writing also \(b=\sum_x x b_x(g),\ d=\sum_x x d_x(g)\) over \(G/H\), it gives
\[
                        b_x d^y=\lambda d_x b^y\pmod a.              \tag{3}
\]
After the cancellations the two vectors on each side of the denominator cannot both vanish at any remaining root.
At shared poles (3) gives the asserted \(k\) and \(d_x=\lambda^{-1}k b_x\) there.
At poles of \(P\) alone it gives \(d_x=0\) for every \(x\), and at poles of \(Q\) alone it gives \(b_x=0\).

Write
\[
            W_n=Q^n P^n a^{-1},\qquad
             (QP)^n=\lambda^{n(n-1)/2} W_n a,\qquad n\ge0.           \tag{4}
\]
The diagonal recurrence [C2281 (5)](Yin_C_A2281_v1.md#a-consequence-without-the-length-condition) applies since the roots are simple.
For all sufficiently large \(n\), \(W_n\) is a linear combination of a bounded number of two-sided translates of \(W_{n-1}\).
The translating labels range in a fixed finite set.
Thus if \(W_n\in M_1\) for arbitrarily large \(n\), the same holds on a whole tail.
On that tail it has an expression of at most \(C^{n+1}\) terms \(x\) or \(x E y\) for one fixed \(C>1\).
We prove that this is impossible.

### Cutting long blocks

We record the estimate with a little more generality.
Suppose \(T\in U\) and for each sufficiently large fixed \(m\) the power \(T^m\) is a finite sum of words with bounded factors and at most \(J\ge1\) cyclic inverses per word, the same \(J\) for all \(m\).
Here each inverse is of \(1-\beta k\) for \(|\beta|=1\) and \(k\) of infinite order.
Allow arbitrary finite scalar coefficients.
For every \(D>0\), on a right projection of trace at least \(1-e^{-Dn}\),
\[
                             \|T^n\|_{\rm restricted}
                                               \le \exp(o(n^2)).     \tag{5}
\]
The norm means the norm after right multiplication by that projection.
The estimate is uniform over any family with bounded term counts, factor counts and bounded-factor norms for each fixed power used, with constants allowed to depend arbitrarily on that power.

Indeed, for \(0<s<1\) the inverse of each cyclic difference has norm at most \(1/s\) off a projection of trace at most \(s\) by Haar measure.
For a product, at each step require the preceding output to avoid the next excluded subspace, which costs at most its trace by the rank of the map into that subspace.
For a sum take intersections.
Thus each fixed \(T^m\) has norm at most \(C_m s^{-J}\) off trace \(s\), by dividing the budget among occurrences.
For \(n\) large write \(n\) as a sum of \(k=\lfloor n/m\rfloor\) integers in \([m,2m-1]\) and take \(s=e^{-Dn}/k\) for each block.
For this fixed \(m\), the upper limit of the logarithm of the resulting norm bound divided by \(n^2\) is at most \(JD/m\).
Letting \(m\) increase gives (5), choosing projections for successively smaller positive rates.
The same proof permits a final fixed factor \(a^{-1}\) in (5), by increasing the block count by one and bounding that factor separately.

### Arithmetic of a sparse expansion

On \(M_1\) use the coefficient function \(F\) on \(G\) replacing an ordinary label by its point mass and \(x E y\) by the indicator of \(x g^{lj} y,\ j\ge0\).
To use [C2253](Yin_C_A2253_v1.md#statement), move the right label through the fraction by conjugation.
Different conjugates of \(\langle g^l\rangle\) have trivial intersection by malnormality of \(H\), and equal subgroups have the same transported generator since the normalizer is \(H\).
Thus the function depends only on the affiliated value, and it is nonzero for every \(W_n\) under consideration by (4) and invertibility.
It takes integer values on the first level of the integral basis, whose lifts are ordinary labels and words \(x E y\) as in [C2281 (9)](Yin_C_A2281_v1.md#an-integral-basis-and-the-lengths-of-its-labels).

Here and below use the original expression for \(W_n\) in (4) to estimate denominators, and the sparse expression only for the size estimate.
Let \(K=\mathbb Q(\lambda)\).
In the field of the finite scalar data over \(K\), including the rational recurrence data and the starting expression on the tail, choose a transcendence basis \(s\) and represent multiplication over \(K(s)\) in a power basis.
Write \(M(c)\) for multiplication by \(c\).
Since \(a\) divides \(1-X^l\) up to a scalar, \(a^{-1}\) is a polynomial multiple of \(E\).
For a fixed nonzero \(\Delta\in\mathcal O_K[s]\),
\[
                \Delta^{2n+1} M\big(F_{W_n}(x)\big)                  \tag{6}
\]
has polynomial entries over the integers of \(K\), of degrees \(O(n+1)\), for every label \(x\).
Indeed clear the fixed multiplication matrices for the coefficients of each of \(P,Q,a^{-1}\).
The products of \(2n+1\) factors use integral basis reductions.
All coordinates above the first level vanish identically, and evaluating \(F\) uses only integer linear combinations on the remaining levels.
The same assertion with the **same** denominator holds for \(P^n Q^n a^{-1}=\lambda^{n^2} W_n\).

For each embedding \(\sigma:K\to\mathbb C\), on a sufficiently small closed polydisk in \(s\) and on all root branches, put \(\zeta=\sigma(\lambda)\).
We may take all needed fixed data bounded and invert the change between evaluations and multiplication matrices uniformly as in [C2255](Yin_C_A2255_v1.md#size-estimates-from-pure-powers-and-sparse-sums).
For clarity, avoid the poles of the fixed rational data in the power basis and the zeros of the discriminant of the monic minimal polynomial of its generator.
On a small closed polydisk of positive radii the roots are bounded and uniformly separated, so the Vandermonde matrices and their inverses are bounded.
Use the point case if there are no variables.
For the size argument one can first work on a dense subset avoiding the exceptional zeros of all the countably many denominators occurring in the tail identities.
Each nonzero field denominator excludes at most the zero set of its cleared field norm, taking only those denominators actually defined and nonzero before specialization.
Finite products and the formal coordinate equalities specialize on these branches by polynomial reduction.
In particular \(a\) still divides \(1-X^l\) up to a scalar.
For any fixed finite range of powers, bounds for their first-level expressions hold on the entire disk using the integral basis reductions of the original expressions, without dividing by the varying recurrence denominators.

Apply (5) to \(T=QP\) on each branch.
For all large fixed \(m\), (4) and the first-level assumption put \(T^m\) in \(M_1\), also after specialization, so \(J=1\) suffices.
The constants for each fixed power are uniform by the preceding paragraph.
In (5) append \(a^{-1}\) and take \(D\) so large that \(e^{-Dn}\) is strictly smaller than the trace lower bound of C2253 (2) at \(C^{n+1}\) terms for all large \(n\).
The factor lost there in detecting a coefficient is only exponential in \(n\).
Using (4) gives, uniformly on the dense subset,
\[
              |F_{W_n}(x)|\ \le\
                  |\zeta|^{-n(n-1)/2}\exp(o(n^2))                    \tag{7}
\]
at all labels.
This uses no invertibility of specialized numerators.

Returning to multiplication matrices and multiplying by \(\Delta^{2n+1}\) costs at most an exponential in \(n\).
By continuity the bounds for (6) hold on the full polydisk.
Cauchy estimates at its center followed by binomial expansion in the original coordinates cost at most another exponential by the linear degree bound.
Thus each ordinary polynomial coefficient \(\gamma\) of (6) satisfies the bound in (7) for \(|\sigma(\gamma)|\), uniformly with the subquadratic term enlarged.

Take a nonzero such coefficient for each \(n\).
Both \(\gamma\) and \(\gamma'=\lambda^{n^2}\gamma\) are algebraic integers in \(K\).
Writing \(N=|N_{K/\mathbb Q}(\lambda)|\), their absolute norms are at least one and bounded above respectively by
\[
           N^{-n(n-1)/2}\exp(o(n^2)),\qquad
           N^{n(n+1)/2}\exp(o(n^2)).
\]
Hence \(N=1\).
If \(\lambda\) is not integral, the lattices
\[
                  L_i=\sum_{j=0}^i \lambda^j\mathcal O_K
\]
increase strictly at every step.
Otherwise multiplication by \(\lambda\) would preserve a full lattice and its integral characteristic polynomial would give integrality.
All \(\gamma\lambda^j\) for \(0\le j\le n^2\) are integral since their \(n^2\)-th powers are \(\gamma^{n^2-j}(\gamma')^j\).
Consequently \(\gamma L_{n^2}\subset\mathcal O_K\) and
\[
              |N_{K/\mathbb Q}(\gamma)|
                  =[\mathcal O_K:\gamma\mathcal O_K]
                  \ \ge\ [L_{n^2}:\mathcal O_K]\ \ge\ 2^{n^2}.
\]
This contradicts the preceding bound.
Thus \(\lambda\) is integral of absolute norm one, contrary to the hypothesis.
We have proved the eventual exclusion from \(M_1\).

### The first step leaving the level

Since \(W_0=a^{-1}\in M_1\), let \(n\ge1\) be the first index with \(W_n\notin M_1\).
We check the possible failures of [the recurrence argument of C2281](Yin_C_A2281_v1.md#a-recurrence-regardless-of-growth-at-zero) at this particular integer.
Put \(a=u v w\) on the poles exclusive to \(P\), shared, and exclusive to \(Q\), in that order.
Let \(p,r\) be the selectors modulo \(a\) of the roots of \(u,w\), respectively.
Take polynomials \(f,k\) supported modulo \(a\) on the roots of \(v\), with values \(k(\xi)^{-1},k(\xi)\) there.
Write \(\widehat P=b a^{-1},\widehat Q=d a^{-1}\).
We have
\[
 \begin{split}
       uP&= f uQ+L,\qquad \widehat P w k=\lambda\widehat Q w+M,\\
       p Q&=q+T u,\qquad \widehat Q p=q+u T',\\
       r P&=h+S w,\qquad \widehat P r=h+w S' .                       \tag{8}
 \end{split}
\]
Here \(L,M,T,T',S,S'\in R\) and \(q,h\) are Laurent polynomials giving the values of the lists on \(u,w\).
Indeed the first line follows from (3) and left and right Laurent division.
Off \(H\), each double coset has two free exponent coordinates by malnormality.
Divisibility of \(d\) by \(u\) on both sides therefore gives a factor on each side simultaneously off \(H\).
On \(H\) keep the single factor and use \(q=p d^1/a\).
This gives the second line, and the same argument with \(h=r b^1/a\) gives the third.

Set \(z=\lambda^{-n}\), \(W=W_{n-1},\ D=W_n\).
In the formal ring put
\[
 \begin{split}
       I&=Q^{n-1}P^n a^{-1}=\lambda z P W=W\widehat P,\\
       J&=Q^n P^{n-1} a^{-1}=Q W=\lambda z W\widehat Q,\\
       D&=Q I=z P J=J\widehat P=z I\widehat Q,\qquad
                                QJ=\lambda z J\widehat Q .           \tag{9}
 \end{split}
\]
Use the quotient by \(M_1\) as an \(R\)-bimodule.
All inverse products in the following calculations are expanded by (8) and (9) **before** passage to this quotient.
The class of \(W\) is zero.
Suppose none of the coincidences specified at step \(n\) holds.

In the quotient
\[
        a I=I a=a J=J a=0,\qquad
              u I=\lambda z f u J,\qquad J w=z I w k .
\]
Thus \(u I w=\lambda z^2 f u I w k\).
On simultaneous left and right root coordinates for \(a\), the multiplier \(\lambda z^2 f(x)k(y)\) can be one only on a pair of shared poles with \(k(y)=\lambda^{2n-1} k(x)\).
Here \(x,y\) are the two commuting actions of \(g\), and the root decomposition follows from squarefreeness.
Hence \(u I w=u J w=0\).
Since \(I r=W(h+w S')\) and \(p J=(q+T u)W\) before passage, these classes are zero too.
By the selectors and the preceding identities
\[
                   u I=0,\quad J w=0,\quad f u J=0,\quad I w k=0 .
\]
The right support of \(I\) excludes \(w\) by \(I r=0\), and excludes \(v\) by \(I w k=0\).
Thus \(I u=0\).
Likewise \(w J=0\) by \(p J=f u J=0\).

For \(V=u D w\), (8) and (9) give before passage
\[
                   V=z^2 f u(D w k-J M)+z L J w .
\]
So \(V=z^2 f V k\) in the quotient.
Also \(a D w=z b J w=0\) there, and \(u D a=u J b=0\) since \(b\in wR\).
Thus \(a V=V a=0\), and the same root test gives \(V=0\) since \(k(y)=\lambda^{2n} k(x)\) is excluded.

Finally (8) and (9) give
\[
             pD=q I,\quad Dp=z I q,\qquad rD=z h J,\quad Dr=J h .
\]
Here \(p I=I p=I\) and \(r J=J r=J\).
Comparing the two expressions for \(p D p\) yields \(q I=z I q\).
On the root pairs for \(u\) this forces \(q I=0\), since a nonzero contribution would give \(q(y)=\lambda^n q(x)\).
Likewise \(r D r\) gives \(J h=0\) since \(h(x)=\lambda^n h(y)\) is excluded for nonzero values on \(w\).
Consequently \(pD=Dr=uDw=0\).
Since \(u\mid1-p,\ w\mid1-r\), the class of \(D\) is zero, contradicting the choice of \(n\).
This proves (2).

### Rational data

With rational data we can remove all conjugates of a cancelled root together.
Indeed left or right divisibility is Laurent divisibility on all the corresponding cosets, and rational coefficients give the whole cyclotomic factor.
Division by it keeps the data rational.
Each list is then equivariant under automorphisms of the cyclotomic field, by evaluation and the uniqueness of the nonzero ratios at shared roots.
If the two roots in (2) have the same order, a field automorphism carries the first to the second.
Iteration through its finite order would give a positive power of the rational \(\lambda\) equal to one, impossible.
Use this simultaneous cancellation convention for the rational assertion.

For the two prime denominators the only possible orders are \(1,p,q\).
If all three lists have indices, the shared list can use only order one and each exclusive list has only its own prime order.
If a list has no indices, apply the following existing exclusions at the stated rational multiplier.
With disjoint actual pole sets [C2268](Yin_C_A2268_v1.md#statement) applies, including an ordinary member.
With one actual pole set contained in the other [C2271](Yin_C_A2271_v1.md#statement) applies, including equality by [C2262](Yin_C_A2262_v1.md#statement).
These exclusions apply after the cancellations, which preserve squarefreeness.
This proves the prime case.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-ratios)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:30 |
| status | open |
| reason | Independent verification is pending for the block estimate, coefficient arithmetic, exceptional indices and rational application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Eventual exit, forced ratios at the first exit, different orders over rational data and the two prime denominators. |
| argument | [Argument](#argument) | Formal reduction, cutting long blocks, arithmetic at every embedding, first step analysis and cyclotomic orbits. |
| dependency | [C2253](Yin_C_A2253_v1.md#decision-reviewed-sparse-cyclic-coefficients) | Detection of the oriented coefficients at exponential trace cost. |
| dependency | [C2255](Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Coefficient specialization via power bases and the passage to polynomial coefficients. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Product congruences, integral basis, formal lift and equal pole exclusion. |
| dependency | [C2268](Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Rational exclusion for the disjoint case and ordinary members. |
| dependency | [C2271](Yin_C_A2271_v1.md#decision-reviewed-nested-poles) | Rational exclusion for nested actual pole sets. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Formal ring interpretation, reduced pole data and eventual recurrence by two-sided translates. |

### Decision reviewed-cyclic-ratios

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:34 |
| status | proved |
| reason | Independent review verified the block estimates and the arithmetic at every embedding, including the forced exit and the cyclotomic restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Eventual exit, forced ratios at the first exit, different orders over rational data and the two prime denominators. |
| argument | [Argument](#argument) | Formal reduction, cutting long blocks, arithmetic at every embedding, first step analysis and cyclotomic orbits. |
| dependency | [C2253](Yin_C_A2253_v1.md#decision-reviewed-sparse-cyclic-coefficients) | Detection of the oriented coefficients at exponential trace cost. |
| dependency | [C2255](Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Coefficient specialization via power bases and the passage to polynomial coefficients. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Product congruences, integral basis, formal lift and equal pole exclusion. |
| dependency | [C2268](Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Rational exclusion for the disjoint case and ordinary members. |
| dependency | [C2271](Yin_C_A2271_v1.md#decision-reviewed-nested-poles) | Rational exclusion for nested actual pole sets. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Formal ring interpretation, reduced pole data and eventual recurrence by two-sided translates. |
| review | [R2265](../audits/reviews/Yin_R_A2265_v1.md#finding) | Complete statement and argument with the six fixed inputs at their uses. |
