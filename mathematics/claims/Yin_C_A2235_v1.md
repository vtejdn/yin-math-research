---
author: Yin
---

# Transcendence after finite field reduction for a stationary quadratic law

I obtained this obstruction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
A delegated researcher for Yin found the finite set argument for \(q=-8\), the obstruction for stationary measures and the lifting argument.
Using one more power sum gives a common result for all parameters.
The lifting step keeps the linear equations on residue classes in characteristic zero, so cancellation of weights modulo a prime cannot remove the obstruction.

## Statement

### Reduction of an operator

Let \(G\) be any group, \(T\in M_k(\mathbb C G)\), and let \(\lambda\) take the identity coefficient of the summed matrix trace.
For \(q\in\mathbb C\setminus\{0,-1\}\) suppose that for every polynomial \(f\)
\[
 \lambda(f(T))=\lambda(f(-T)),\qquad
 \lambda(f((1-T)^2))=\lambda(f(q(T^2-1))).                          \tag{1}
\]
Here and below scalar constants in operator expressions denote multiples of the identity.
Take any finitely generated subring of \(\mathbb C\) containing \(q\) and the coefficients of \(T\), and any reduction of this ring to a finite field of characteristic \(p\ge11\) for which \(\bar q\notin\{0,-1\}\).
Then the reduction of \(T\) is **transcendental** over that field.
This also holds over its algebraic closure.
There is no exclusion for \(p\mid k\).

In particular this is necessary at every such reduction for the stationary law of [C2218 (1)](Yin_C_A2218_v1.md#a-single-law), with \(q=-1/c\).
For \(c=1/8\) every finite field reduction in characteristic at least eleven qualifies.
This tests all group labels at once and uses no adjoint assumption in (1).

More generally take a commutative Noetherian local domain \(R\) of characteristic zero with maximal ideal \(\mathfrak m\) and finite residue field \(F\) as above, and \(q\in R\) with the same residue restriction.
Let \(\Lambda:R[x]\to R\) be linear with \(\Lambda(1)\ne0\) and satisfying (1) with \(T\) replaced by \(x\) and \(\lambda\) by \(\Lambda\) for all \(f\in R[x]\).
For every monic \(P\in R[x]\) there exists \(b\ge1\) such that for **all** \(n\ge1\)
\[
                \Lambda(P^n R[x])\not\subseteq\mathfrak m^b .         \tag{2}
\]
Thus powers of no fixed monic relation can make all of the corresponding moments tend uniformly to zero in the local topology.

### The finite field statement

In \(\overline{\mathbb F}_p\) take \(p\ge11\) and \(a\ne0,-1\).
There is no nonempty finite set \(S=-S\) closed under both branches
\[
                   x\ \longmapsto\ \pm\sqrt{1+(1-x)^2/a} .          \tag{3}
\]
There is no nonzero finite complex measure of finite total variation stationary for equal probabilities on these two branches, even allowing infinite support.
Starting with a probability measure, the Cesàro means of its iterates give mass tending to zero to every finite set.
The parameter restriction \(a\ne-1\) is needed because \(\{0\}\) is closed at \(-1\).
For the finite set assertion the characteristic restriction cannot be dropped down to seven.
There \(S=\{0,2,-2\}\) is closed for \(a=5\).

## Argument

### Reflection and translation

Suppose \(S\) is nonempty, finite, symmetric and closed.
Write \(S^2=\{x^2:x\in S\}\).
Then
\[
                 (1-S)^2\ \subseteq\ a(S^2-1).
\]
The right set has size \(\lceil |S|/2\rceil\) by symmetry.
The left set has at least that size since every fiber has at most two members.
Hence the sets agree.
If \(0\notin S\), all the left fibers over their image have size two.
If \(0\in S\), exactly one has size one.
Thus when \(0\notin S\) or \(1\in S\), reflection \(x\mapsto2-x\) preserves \(S\) and so does translation by two.
In that case \(S\) is invariant by all translations in \(\mathbb F_p\) and
\[
             S^2=a(S^2-1).
\]

Put \(H(y)=\prod_{u\in S^2}(y-u)\), \(m=(p-1)/2\) and \(U(y)=y^p-2y^{m+1}+y\).
Then \(H(a(y-1))\) is a nonzero constant times \(H(y)\).
The polynomial \(\prod_{s\in S}(x-s)\) is a polynomial in \(x^p-x\) by grouping full translation cosets.
It is even for \(0\notin S\) and odd otherwise.
As \(U(x^2)=(x^p-x)^2\) we get, for a polynomial \(K\),
\[
 H(y)=
 \begin{cases}
 K(U(y)) & (0\notin S),\\
 y(y^m-1)K(U(y)) & (0\in S).
 \end{cases}
\]
In the second line the extra factor comes from multiplying the odd product by \(x\).
In the first case differentiate, using squarefreeness of \(H\) to obtain the nonzero polynomial \(H'=K'(U)(1-y^m)\).
It too is an eigenvector under substitution \(y\mapsto a(y-1)\).
Use \(H'\) in the first case and \(H\) in the second.
Its degree \(d\) is respectively \(m\) or \(m+1\) modulo \(p\), and the coefficient of degree \(d-1\) is zero since \(m>1\).
After substitution this coefficient becomes \(-d a^d\) times the leading coefficient, a contradiction.

### A single incomplete progression

There remains \(0\in S,\ 1\notin S\).
Now exactly one element of \(S\) lacks its reflected mate, hence exactly one lacks its successor under translation by two, using symmetry.
There is one incomplete nonempty progression in a translation coset, all others being empty or full.
The coset through zero is incomplete and so contains this progression.
Its consecutive run is symmetric about zero, hence is
\(\{0,\pm2,\ldots,\pm2l\}\) for \(0\le l\le(p-3)/2\).
Indeed negation reverses this unique run and its fixed point in the run is zero.

In the equality of the two squared sets the other full cosets occur in opposite pairs.
One coset in each pair supplies exactly the corresponding distinct values for either squared set, since both reflection and negation interchange the paired cosets.
The power sums of orders \(j=1,2,3\) for those values vanish by summing a polynomial of degree at most six on a full coset, as \(6<p-1\).
For the incomplete run the distinct values on the left are \((2i+1)^2\) and on the right \(a(4i^2-1)\), \(0\le i\le l\).
Their equal power sums give
\[
       B_j=\frac1{l+1}\sum_{i=0}^l
           \big((2i+1)^{2j}-a^j(4i^2-1)^j\big)=0,\qquad j=1,2,3 .
\]
In particular \(3B_1=4l^2+8l+3-aD\), where \(D=4l^2+2l-3\).
If \(D=0\) the difference of the two quadratic polynomials would give \(6(l+1)=0\), impossible.
Substitute \(a=(4l^2+8l+3)/D\).
With \(W=l(l+2)(2l+1)(2l+3)\) we have
\[
 \begin{split}
 15D^2 B_2&=-4W R_2(l),\qquad 35D^3 B_3=-4W R_3(l),\\
 R_2(z)&=24z^3+44z^2+10z-15,\\
 R_3(z)&=1280z^7+5696z^6+6976z^5-1072z^4\\
       &\hspace{12mm}{}-6128z^3-1524z^2+1204z+183 .
 \end{split}
\]
These expansions can be checked by summing monomials recursively from
\((l+1)^{d+1}=\sum_{i=0}^l\sum_{b=0}^d\binom{d+1}b i^b\).
Here \(W\ne0\) since \(l=0\) gives \(a=-1\), \(l+2\) and \(2l+1\) are nonzero in the allowed range and \(2l+3=0\) gives \(a=0\).

For the remaining elimination put \(V(z)=15116z^2+8992z-7791\).
The remainder of \(243R_3\) modulo \(R_2\) is \(-4V\).
The determinant with first two rows the coefficient list of \(R_2\) in descending order and its shift by one, and last three rows that of \(V\) and its shifts by one and two, padding to five columns, is
\(-2^{10}3^{15}\cdot7\cdot11\cdot37\).
It must vanish at a common root by multiplying by the column of descending powers from four to zero.
For \(p=11,37\), respectively, \(R_2\) factors as \(2(z+3)(z^2-3z+3)\) and \(-13(z+14)(z^2-6z-5)\).
The discriminants of the quadratic factors are nonsquares, so the only roots in the prime field are \(8,23\), respectively.
Both exceed the allowed upper limit for \(l\).
This contradiction proves the assertion about sets.

### Mass flow

It suffices first to exclude stationary probabilities \(\mu\) on the algebraic closure.
Count edges with multiplicities, so the two edges to zero from one predecessor coincide when present.
There are two outgoing edges at every vertex.
The total incoming counts are two except at \(1,-1\), where they are one, and at zero, where the count is four.
Indeed for target \(y\) the predecessor equation is \((1-x)^2=a(y^2-1)\).
Also \(\mu(1)=\mu(1)/2\), so \(\mu(1)=0\).
The incoming masses at opposite targets agree, hence \(\mu\) is symmetric.

For any \(t>0\) giving a nonempty \(E=\{x:\mu(x)\ge t\}\), the set \(E\) is finite and symmetric, with some outgoing edge to its complement by the finite set assertion.
The incoming edges to \(E\) from positive masses outside must strictly outnumber the outgoing edges to the complement, since stationarity balances flow and every outside source has mass less than \(t\).
Including the internal edges, the number of edges from the support into \(E\) is therefore at least \(2|E|+1\).
This forces \(0\in E\) and permits at most one missing incoming edge from a zero mass.
Yet a missing edge to a nonzero target also loses its opposite, and a missing predecessor of zero costs two edges.
So every predecessor of every point of the support belongs to the support by taking \(t\) small enough.
An outgoing target of a supported \(x\) is supported, so its predecessor \(2-x\) is supported.
With symmetry this forces all translates of zero by two, contradicting \(\mu(1)=0\).

For complex measures the variation of the image is dominated pointwise by the image of the variation.
Stationarity and equality of their total masses would make the normalized variation stationary.
Finally if Cesàro means retain positive mass along a subsequence on some finite set, pass to a further coordinatewise convergent subsequence by countability.
The limit has total mass at most one, is nonzero and is stationary because each coordinate has finitely many incoming edges and the endpoint error tends to zero.
This proves escape.

### Residue indicators without loss of characteristic

Assume (2) fails for \(P\).
For each \(b\ge1\) there is an \(n\) with \(\Lambda(P^n R[x])\subseteq\mathfrak m^b\).
Choose a finite extension \(F_Q\) of \(F\) splitting the reduction of \(P\), of cardinality \(Q\).
There is a positive integer \(L\) with \((x^Q-x)^L\in(\mathfrak m,P)\) in \(R[x]\), by divisibility modulo \(\mathfrak m\).
For \(J=(\mathfrak m,x^Q-x)\) we have
\[
  \Lambda(J^N)\subseteq\mathfrak m^b \quad\text{for all sufficiently large }N ,
\]
since \(J^L\subseteq(\mathfrak m,P)\) and \((\mathfrak m,P)^{n+b}\subseteq(\mathfrak m^b,P^n)\).
Thus \(\Lambda\) extends linearly to a map from the \(J\)-adic completion to the \(\mathfrak m\)-adic completion \(\widehat R\).
This follows directly by applying it to Cauchy sequences.
The map \(R\to\widehat R\) is injective, the case of [Krull intersection, The26b, Lemma 51.4](../literature/pdf/The26b--algebra-20261002.pdf#page=121) for the ring itself.
For detail by the [graded argument of Lemma 51.2](../literature/pdf/The26b--algebra-20261002.pdf#page=121), the graded ring \(\bigoplus_{j\ge0}\mathfrak m^j t^j\) is Noetherian [as a finitely generated algebra](../literature/pdf/The26b--algebra-20261002.pdf#page=63) over the Noetherian ring \(R\).
For \(0\ne u\in\bigcap_j\mathfrak m^j\) the homogeneous ideal with degree \(j\) part \((uR\cap\mathfrak m^j)t^j\) would then have generators of bounded degree.
The next degree gives \(u\in\mathfrak m uR\), impossible in a local domain.

In \(R[x]/J=F[x]/(x^Q-x)\) take the idempotents of the orbits of the \(F\)-Frobenius \(z\mapsto z^{|F|}\) on \(F_Q\).
For an orbit \(C\) its indicator is the polynomial
\[
                        \sum_{z\in C}(1-(x-z)^{Q-1}),
\]
whose coefficients belong to \(F\).
Lift the coefficients to \(R\), giving a polynomial \(e\).
Then \(e^{p^j}\) converges in the \(J\)-adic completion to the unique idempotent over the given indicator.
Indeed arguments congruent modulo \(J^r\) for \(r\ge1\) have \(p\)-th powers congruent modulo \(J^{r+1}\) by binomial expansion and \(p\in J\).
Apply this first to \(e^p,e\) and then to \(e^2,e\), and also to any two idempotent lifts.
Denote the lifted indicators by \(E_C\).
They are orthogonal and sum to one by uniqueness for products and the sum of orthogonal idempotents.

The substitutions \(-x,(1-x)^2,q(x^2-1)\) preserve \(J\) since their reductions map \(F_Q\) into itself.
Thus they act on the completion, taking each \(E_C\) to the sum of the lifted indicators of its inverse image orbits, by uniqueness.
The equations (1) extend by continuity.
Consequently the masses \(\Lambda(E_C)\) satisfy symmetry and equality of the two pushforwards on orbits, with sum \(\Lambda(1)\ne0\).

These are linear equations with integer coefficients.
The same system with sum one must have a rational solution.
Otherwise elimination over \(\mathbb Q\) and clearing denominators would give \(d\Lambda(1)=0\) in \(\widehat R\) for some nonzero integer \(d\), contradicting injectivity on \(R\).
Spread each rational mass uniformly on its orbit.
Each reduced polynomial takes a uniform orbit measure to a uniform orbit measure since it commutes with the Frobenius.
We obtain a rational signed measure of total mass one on \(F_Q\), symmetric and with equal pushforwards by \((1-x)^2\) and \(\bar q(x^2-1)\).
This is stationary on the algebraic closure for (3) with \(a=\bar q\), because symmetry determines the conditional split above every nonzero square, and zero has a single square root.
This contradicts the measure assertion and proves (2).

### Matrix consequence and limit of the obstruction

Localize the coefficient ring at the kernel of the finite field reduction, using the image as residue field.
The ring is Noetherian by [localization and finite generation](../literature/pdf/The26b--algebra-20261002.pdf#page=63) over \(\mathbb Z\).
Take \(\Lambda(f)=\lambda(f(T))\), with \(\Lambda(1)=k\ne0\).
A monic relation of the reduction lifts to a monic \(P\) with \(P(T)\in\mathfrak m M_k(RG)\).
Then \(\Lambda(P^nR[x])\subseteq\mathfrak m^n\) for all \(n\), contradicting (2).
Extending the residue field preserves linear independence of any finite list of powers by ordinary matrix rank on their combined finite support.

This does not show that the moments require infinitely many denominator primes.
An operator may be transcendental at every reduction, and even integral moments of a group-ring law need not yield any stationary probability on the residue field for the corresponding inverse branches.
For example \(g+g^{-1}\) for a generator of \(\mathbb Z\) has integral moments, is symmetric and has square distributed as \(2+g+g^{-1}\) by doubling the circle angle.
In odd characteristic the branches \(x\mapsto\pm\sqrt{2+x}\) have no stationary probability on the algebraic closure.
A maximal atom at a nonzero target would need a single predecessor of twice its mass.
A maximal atom at zero would force one of equal mass at \(-2\).

## Current assessment

[Selected decision](#decision-reviewed-residue-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:23 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All admissible finite field reductions, uniform local obstruction, closed sets and escape of mass. |
| argument | [Argument](#argument) | Reflection, three power sums, flow, completion on the polynomial ring, lifting and the application to matrices. |
| support | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Target law and earlier denominator question. Only the two polynomial trace identities are needed here. |

### Decision reviewed-residue-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:28 |
| status | proved |
| reason | The three power sums and reflection rule exclude finite closed sets. The local moment bound follows by lifting Frobenius orbit indicators and preserving the integer equations in characteristic zero. R2200 verifies these steps, the exceptional primes, the source uses and the passage to matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All admissible finite field reductions, uniform local obstruction, closed sets and escape of mass. |
| argument | [Argument](#argument) | Reflection, three power sums, flow, completion on the polynomial ring, lifting and the application to matrices. |
| support | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Target law and earlier denominator question. Only the two polynomial trace identities are needed here. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=63) | *Commutative Algebra* ed88ff78, Lemmas 31.1 and 31.3, pp. 63–64. Finite generation over a Noetherian ring for the graded algebra, and finite generation over the integers and localization for the local coefficient ring. |
| support | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=121) | Lemmas 51.2 and 51.4, p. 121. Attribution for the graded proof of separation reproduced for the local domain here. |
| review | [R2200](../audits/reviews/Yin_R_A2200_v1.md#finding) | Independent inspection of the full statement and argument including finite elimination, escape and local separation. |
