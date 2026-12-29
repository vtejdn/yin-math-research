---
author: Yin
---

# Bounding the number of inverses for distinct conjugate cyclic subgroups

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For distinct conjugate directions [C2283](Yin_C_A2283_v1.md#statement) finds an additional row of principal parts at a proportional pair of residues.
Here I keep that row as a third input alongside the two inverses of the denominators.
The new phases can occur only at the last inverse of an expanded word.
The other phases can increase in number on the diagonal only at a finite list of scalar coincidences.

## Statement

Let \(G\) be a finitely generated group with a malnormal infinite cyclic subgroup \(H=\langle g\rangle\), meaning \(H\cap yHy^{-1}=\{1\}\) for \(y\notin H\).
Let \(h=xgx^{-1}\) with \(x\notin H\), and assume \(\langle g,h\rangle\) torsion-free.
Take \(R=\mathbb C G\) acting by left regular convolution, and units
\[
                        P=a(g)^{-1}b,\qquad Q=c(h)^{-1}d
\]
of the affiliated algebra of the group von Neumann algebra, with \(b,d\in R\) and nonzero polynomial denominators having simple roots, all roots of unity.
For every \(\lambda\) with \(0<|\lambda|\ne1\),
\[
                             P Q\ne\lambda Q P                       \tag{1}
\]
provided the following condition holds.
Use word length in a fixed finite symmetric generating set containing \(g\).
Define \(\rho(N)\) as the maximum of \(2N+2\) and the quantities
\[
 \begin{aligned}
           |i| &\quad\text{for } |g^i|\le N,\\
      |i|+|j| &\quad\text{for } y\notin H,\quad
                                  |y|,|g^i y g^j|\le N .
 \end{aligned}
\]
The exponents in the second line are determined by the two labels, by malnormality.
The sufficient condition is
\[
              \lim_{N\to\infty}\frac{\log \rho(N)}{\log N}=1 .       \tag{2}
\]
In particular linear bounds on both lines suffice.

Here is the restriction **without** (2).
Assume \(S=P Q=\lambda Q P\) and remove unused factors from both denominators.
The ordinary cases are excluded in C2283.
Take a common multiple \(l\) of the root orders and use the formal ring adjoining \(E=(1-g^l)^{-1}\) to \(R\).
The identities lift to this ring by C2283.
Use its basis of [simple inverses in C2303 (5)](Yin_C_A2303_v1.md#keeping-the-pole-sets-separate), writing \(E_\xi=(g-\xi)^{-1}\).

At each \(\xi\), take the arrays of principal parts of \(P,Q,S\) on \(G/H\) and \(H\backslash G\) as in [C2283 (2)](Yin_C_A2283_v1.md#statement).
Let \(\Gamma\) be the phases where the array of \(S\) has a row outside \(H,xH\).
At any other phase its rows on \(H,xH\) are respectively \(u(\xi)\) times the row of \(P\) and \(v(\xi)\) times the row of \(Q\).
Use zero when that member has no pole, and set both values to zero on \(\Gamma\).
Define
\[
  \mathcal D=\{n\ge1:\lambda^n\text{ is a ratio of two nonzero values
                    of }u\text{ or of two nonzero values of }v\}.
\]
This set is finite.
For every \(n\ge0\), in the basis expansion of \(Q^n P^n\),

* a phase in \(\Gamma\) can occur only at the final inverse of a word,
* the number of other inverses in any word is at most \(1+|\mathcal D\cap[1,n]|\).

In particular all powers of \(Q P\) use at most \(2+|\mathcal D|\) inverses in each word.
No growth assumption on word length is needed for either count.
The argument leaves open arbitrary distortion and the determinant questions.

## Argument

### Three inputs

Use [C2283, recovery of the product](Yin_C_A2283_v1.md#recovering-the-product-and-lifting-the-identities).
All three arrays come from sums with just simple inverses and ordinary terms.
Use \(1,x\) as representatives for \(H,xH\) on the first index, with coordinate vectors \(e_1,e_x\).
Denote the rows of \(P,Q\) by \(p_\xi,q_\xi\).
At an unpaired phase C2283 gives the two asserted scalar multiples.
At a paired phase the whole array of \(S\) has rows proportional to \(p_\xi\), which is nonzero and proportional to \(q_\xi\).
This gives the assertion off \(\Gamma\), and on \(\Gamma\) we may write
\[
           q_\xi=k_\xi p_\xi,\qquad
           S_\xi=t_\xi\otimes p_\xi,\qquad k_\xi\ne0 ,
\]
where the finite first vector \(t_\xi\) has a nonzero coordinate outside the two rows.

Interpolate \(u,v\) by polynomials in \(g,h\), respectively.
Write \(a,c\) also for their values at \(g,h\), and put \(A=a^{-1}, B=c^{-1}\).
There exist \(F,L,T,T'\in R\) such that
\[
                S=uP+(v+F)Q+T=(u+L)P+vQ+T'.                      \tag{3}
\]
On the first coordinates at \(\xi\in\Gamma\), choose \(L e_1=t_\xi\) and \(F e_x=k_\xi^{-1}t_\xi\).
On all other actual phases of \(P,Q\) impose \(L e_1=0,\ F e_x=0\), respectively.
Indeed use on the right of each chosen sum of translations the phase selector polynomial in \(g\) for \(L\) or \(h\) for \(F\).
The array cancellations give (3), including ordinary remainders in the formal ring.

The third input is \(C=F B\).
If \(\gamma(t)=\prod_{\xi\in\Gamma}(t-\xi)\), then \(C\gamma(h)\in R\).
There is a polynomial \(k\) supported modulo \(a(t)\) on \(\Gamma\), nonzero at all those roots, with
\[
                           L A=C K+T_0,\qquad K=x k(g),\qquad T_0\in R.
                                                                        \tag{4}
\]
In fact the terms of \(A,B\) at \(\xi\) are \(E_\xi/a'(\xi)\) and \(x E_\xi x^{-1}/c'(\xi)\), respectively.
Take \(k(\xi)=k_\xi c'(\xi)/a'(\xi)\) on \(\Gamma\).
Thus the two sides before the ordinary correction have equal principal parts on both indices.
The right multiplication by \(K\) can be reversed on this input up to an ordinary term.
Choose a polynomial \(\widetilde k\) inverse to \(k\) modulo \(\gamma\).
Then \(C K\widetilde k(g)x^{-1}-C\in R\).
When \(\Gamma\) is empty take \(F=L=0\).

There are \(X,Y\in R\) with
\[
              P B=A X+B v+C,\qquad
              \lambda Q A=B Y+A u+C K+T_0 .                        \tag{5}
\]
Indeed multiply the first expression for \(S\) in (3) by \(a\) on the left.
Then \((b-a(v+F))Q\in R\), so \(b-a(v+F)=X c\).
This uses the nonzero row at every actual pole of \(Q\).
Vanishing of the first vector of the product at that root gives right divisibility by the corresponding linear factor on the cosets of \(\langle h\rangle\), as in [C2283 (7)](Yin_C_A2283_v1.md#a-third-first-index).
Likewise the second expression gives \(\lambda d-c(u+L)=Y a\).
Right multiplication by the inverses now gives (5) with (4).

### Relations modulo the previous inputs

Put \(Z_n=Q^n P^n\) and
\[
                 \mathcal W_n=(Z_n A,\ Z_n B,\ Z_n C).
\]
Use any \(R\)-bimodule inside the formal ring containing the preceding triple \(\mathcal W_{n-1}\), \(n\ge1\).
We write \(\equiv\) for equality modulo this bimodule.
Put
\[
 \begin{split}
       z&=\lambda^{-n},\qquad W=Z_{n-1},\qquad D=Z_n,\\
       I&=W P=\lambda z P W,\qquad J=Q W=\lambda z W Q,\\
       D&=Q I=J P=z P J=z I Q=z S W .
 \end{split}
\]
Both \(I=W A b\) and \(J=\lambda z W B d\) vanish modulo the bimodule, as does \(W\).
Equation (3) gives
\[
       D=\lambda^{-1}u I+z(v+F)J+z T W
        =\lambda^{-1}(u+L)I+z vJ+z T'W ,                            \tag{6}
\]
so \(D\equiv0\).
Every product involving an inverse is taken before passage to the quotient.
By (5), \(I B=W(P B)\equiv0\) and \(J A=\lambda z W(Q A)\equiv0\).
Comparing (6) after right multiplication by \(A\) or \(B\), and using (5) for \(D A=z I(Q A)\), \(D B=J(P B)\), gives
\[
 \begin{aligned}
   L I A&\equiv0,& F J B&\equiv0,\\
   \lambda D A&\equiv u I A\equiv z(I A u+I C K),&
       D B&\equiv z v J B\equiv J B v+J C,                         \tag{7}\\
   D C&\equiv\lambda^{-1}u I C+z(v+F)J C .
 \end{aligned}
\]
Also
\[
                 a I A\equiv I A a\equiv c J B\equiv J B c\equiv0    \tag{8}
\]
by the two expressions for each of \(I,J\).
These congruences use only group-ring actions on the quotient.

### The final inverse

Take as bimodule the span of basis words with phases in \(\Gamma\) allowed only at the final inverse.
This is stable under outer group translations by [C2303 (5)](Yin_C_A2303_v1.md#keeping-the-pole-sets-separate).
During normalization the list of phases can only pass to a subsequence.
The initial triple has the required property.
We prove it for all triples by induction.

By \(I A=\lambda z P(W A)\), every surviving term of \(I A\) in this quotient must begin with a phase in \(\Gamma\).
Indeed the only way to violate the condition is for the new initial inverse from \(P\) to survive with such a phase before another inverse.
If the class is nonzero, take its largest remaining level, counting all inverses.
On this level the disallowed phase lists form separate summands under both group actions.
By (8) the first coordinate in each must be on \(H\), since all other left \(g\)-orbits are infinite and we have finite support.
There the first phase is precisely the eigenvalue for \(g\), by the basis description of C2303.
On each such summand \(L\) takes the first coordinate \(e_1\) to the nonzero \(t_\xi\) with all further indices unchanged.
This contradicts \(L I A\equiv0\).
Thus \(I A\equiv0\).
Using \(J B=Q(W B)\), the only possible first coordinate for \(J B\) on such a level is \(xH\), by the \(h\)-orbits.
The action of \(F\) takes \(e_x\) to \(k_\xi^{-1}t_\xi\), again impossible.
So \(J B\equiv0\).

Now (7) gives \(I C K\equiv J C\equiv0\).
The inverse comparison following (4) gives \(I C\equiv0\), since \(I\equiv0\).
All three components at the next index therefore vanish in this quotient, proving the induction.

### The number of other inverses

Take as bimodule the span of words with at most \(m\) phases outside \(\Gamma\), where \(m\) is the corresponding maximum for the preceding triple.
Again this is a bimodule since phases can only be deleted.
Here \(I C,J C\) belong to it because \(I,J\) do, and \(C\) itself has only phases in \(\Gamma\).
This follows by expanding the actual products, regardless of the total number of inverses.
In (7) we therefore have
\[
            u I A\equiv z I A u,\qquad z v J B\equiv J B v.         \tag{9}
\]
By (8) split the class of \(I A\) under left and right \(g\) at the simple roots of \(a\).
If \(n\notin\mathcal D\), two values in (9) can agree after the indicated scaling only when both vanish.
Hence \(u I A\equiv0\).
Likewise \(v J B\equiv0\) using \(h\) and \(c\).
By (7) the next triple is in the same bimodule.
At any exceptional \(n\), the maximum increases by at most one since \(I A=\lambda z P(W A)\) and \(J B=Q(W B)\) prepend just one fraction, and (6) expresses the next triple in terms of the two adjacent triples and the preceding one.
The other adjacent components \(I B,J A,I C,J C\) already lie in the bimodule.
Starting with \(m\le1\) at zero proves the second count.
Both counts pass to \(Z_n=(Z_n A)a\), and \((Q P)^n\) is a nonzero scalar multiple of \(Z_n\).

### Metric consequence by multiplying in a balanced order

Assume (2).
Put \(J_0=2+|\mathcal D|\).
Work in the integral basis of [C2281 (9)–(10)](Yin_C_A2281_v1.md#an-integral-basis-and-the-lengths-of-its-labels), including ordinary labels, and use \(M_j\) for the span of words with at most \(j\) copies of \(E\).
By the two counts all powers of \(Q P\) are in \(M_{J_0}\).
This is a statement about exact formal coordinates.

For two such powers with all basis labels of length at most \(N\ge1\), every output label after multiplication and normalization has length at most
\[
                             \rho^{\circ k}(2N)
\]
for a fixed \(k\) by C2281 (10) with \(2J_0\) inverses.
Indeed the two adjacent ordinary labels at the join can be multiplied first.
All terms above \(J_0\) disappear in the resulting power, regardless of cancellations below.
By (2) this length bound is at most \(N^{3/2}\) for all sufficiently large \(N\), since a fixed finite number of compositions still has logarithmic ratio tending to one.
Choose \(N_0\) above that threshold to cover the labels of \(Q P\).
Splitting powers into two halves gives by induction a bound
\[
                 N_0^{(3/2)^m}
\]
on all label lengths for exponents at most \(2^m\).
Thus the logarithms of the maximum lengths, taking at least one, are \(o(n)\) uniformly for all positive exponents up to \(n\).
The same bound applies to \(Z_i=Q^i P^i\) and \(Z'_i=P^i Q^i\) for \(1\le i\le n\), since the three expressions have identical basis supports at each \(i\).

To estimate coefficient sizes return to the original orders.
The updates
\[
                     Z_i=Q Z_{i-1} P,\qquad Z'_i=P Z'_{i-1} Q
\]
apply only fixed lists of words to the two ends of a basis word of level at most \(J_0\).
By C2281 (10) the sum of absolute integral coefficients for each such normalization is bounded by a fixed power of a fixed iterate of \(\rho\) on a constant plus the preceding length bound.
This costs \(\exp(o(n))\) per step uniformly through step \(n\).
Consequently both coefficient sums are at most \(\exp(o(n^2))\).
The same bounds hold uniformly when the fixed scalar inputs are specialized on the compact sets below.
Only coordinates on the original supports need to be propagated, since zero coordinates are field identities.

For precision use the arithmetic comparison at the end of [C2281](Yin_C_A2281_v1.md#an-integral-basis-and-the-lengths-of-its-labels).
Use a transcendence basis for the finitely generated coefficient field over \(\mathbb Q(\lambda)\) when \(\lambda\) is algebraic, or over \(\mathbb Q\) with \(\lambda\) first in the basis otherwise.
In a power basis of the remaining finite extension the coordinate multiplication matrices of both products clear with a common polynomial denominator to power \(2n\) and have cleared degrees \(O(n+1)\), by integral reduction from the original \(2n\) factors.
Since \(Z'_n=\lambda^{n^2} Z_n\ne0\), the degree in the first variable rules out transcendental \(\lambda\).
Nonvanishing follows from the original affiliated units.
In the algebraic case take all embeddings and small closed polydisks avoiding poles and the discriminant of the power basis, as in C2281.
Branch inversion, clearing the denominators and applying Cauchy estimates followed by translation to the origin cost only \(\exp(O(n+1))\).
The bounds just proved give corresponding nonzero cleared polynomial coefficients \(\beta,\beta'=\lambda^{n^2}\beta\) integral over \(\mathbb Z\) and at most \(\exp(o(n^2))\) in modulus at every embedding.
Their integer norms bound each below by \(\exp(-o(n^2))\) at the given embedding.
This is impossible for \(0<|\lambda|\ne1\), proving (1).

## Current assessment

[Selected decision](#decision-reviewed-conjugate-inverse-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:27 |
| status | open |
| reason | Independent verification is pending for the three inputs, both counts and the metric consequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restrictions on all diagonal powers without a length condition and scaling exclusion under (2). |
| argument | [Argument](#argument) | Three inputs for the product, two bimodule inductions, support of balanced products and arithmetic in the two original orders. |
| dependency | [C2283](Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Simple product, formal lift, residue arrays and recovery of divisibilities for distinct conjugate directions. |
| dependency | [C2303](Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple inverse basis, subsequence property, actions at fixed level and the first coordinate of a finite eigenvector. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis and reduction bound (10), followed by comparison of the two product orders under specialization. |

### Decision reviewed-conjugate-inverse-counts

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:31 |
| status | proved |
| reason | The third input confines each extra row to a terminal inverse and permits increases elsewhere only at finitely many indices. Independent review confirms both counts and the support estimate under (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restrictions on all diagonal powers without a length condition and scaling exclusion under (2). |
| argument | [Argument](#argument) | Three inputs for the product, two bimodule inductions, support of balanced products and arithmetic in the two original orders. |
| dependency | [C2283](Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Simple product, formal lift, residue arrays and recovery of divisibilities for distinct conjugate directions. |
| dependency | [C2303](Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple inverse basis, subsequence property, actions at fixed level and the first coordinate of a finite eigenvector. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis and reduction bound (10), followed by comparison of the two product orders under specialization. |
| review | [R2273](../audits/reviews/Yin_R_A2273_v1.md#finding) | All three interfaces, the two inductions, and the balanced multiplication and arithmetic estimates. |
