---
author: Yin
---

# Algebraic continuation and integral powers of a stationary determinant on a p-adic disk

On 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the primes outside the table in [C2936](Yin_C_A2936_v1.md#statement).
For the determinant series the distinction between the open and closed unit disk is decisive.
The following test uses the product identity in [C2244](Yin_C_A2244_v1.md#a-functional-equation) before reduction.
Taking field norms preserves the identity and determines the order of the norm at infinity.
This makes it possible to remove all finite zeros and poles in the exterior before using the characteristic \(p\) obstruction.

## Statement

### Two disks

Use the moments \(M_n\) and series \(F,D\) of [C2936](Yin_C_A2936_v1.md#two-series-and-a-finite-set-of-places) for the symmetric law \(X^2\sim1-(1-X)^2/8\), and set \(q=-8\).
In particular
\[
           D(z)=\exp\left(-\sum_{n\ge1}M_n z^n/n\right),
                  \qquad F(z)=1-zD'(z)/D(z).
\]
Use \(|p|_p=p^{-1}\) and coefficients in \(\mathbb C_p\).

**Definition.**
For \(s>0\) in the value group, take \(\mathcal A_s\) to be the ring of power series \(\sum c_i z^i\) with \(|c_i|_p s^i\to0\), analytic on the closed disk of radius \(s\).
Write \(\mathcal A_{<1}=\bigcap_{0<s<1}\mathcal A_s\) for the ring on the open unit disk, taking radii in the value group.
Use \(\mathcal M_s,\mathcal M_{<1}\) for the respective fraction fields, viewed in \(\mathbb C_p((z))\).
For \(s=1\) these are the one-variable Tate algebra and its fraction field.
The norms are the [Gauss norms of C2936](Yin_C_A2936_v1.md#coefficient-norms-under-substitution).
Compare the restricted series on the closed disk in [Berger, Section 4, p. 161](../literature/pdf/Ber21b.pdf#page=7).
We allow all \(\mathbb C_p\) coefficients.

For every odd prime \(p\), the following are equivalent.

1. \(D\) is algebraic over \(\mathcal M_{<1}\).
2. Some \(D^d\), \(d\ge1\), belongs to \(\mathcal M_{<1}\).
3. Some \(D^d\), \(d\ge1\), belongs to \(1+z\mathbb Z_p[[z]]\).

One may use the degree in part 1 for \(d\) in parts 2 and 3.
Here algebraicity is of the formal germ.
Even in part 3, \(D\) itself is not assumed to converge everywhere on the open disk.

For **every prime \(p\ne2,7\)**,
\[
                    D\text{ is transcendental over }\mathcal M_1.      \tag{1}
\]
In particular a positive power cannot be meromorphic on the closed disk in the convention above.

### Analytic substitutions

Let \(p\ne2,7\) and \(0\ne\phi\in z\mathcal A_{<1}\).
If \(D(\phi)\) is algebraic over \(\mathcal M_{<1}\) then all coefficients of \(\phi\) have absolute value at most one.
If in addition \(\phi\in\mathcal A_1\) and \(D(\phi)\) is algebraic over \(\mathcal M_1\), then
\[
                               |\phi|_1<1 .                             \tag{2}
\]
These tests are unchanged on using any nonzero integral power of \(D(\phi)\).

Consequently take separate nonconstant analytic changes fixing zero at all places of \(\mathbb Q\) as in C2936, using the open unit disks.
Require only that the determinant pullbacks be algebraic over the respective meromorphic fields at infinity and at the primes other than two and seven.
At two and seven suppose \(|\phi_2'(0)|_2\le1,\ |\phi_7'(0)|_7\le7\).
For example these last bounds follow if the first coefficient of \(D(\phi_p)\) is integral at each of those two primes.
Then
\[
                   |\phi_\infty'(0)|\prod_p|\phi_p'(0)|_p<3/4 .       \tag{3}
\]
The product includes the case of infinitely many changes by taking the decreasing limit outside the exceptional finite set.

This bounds simultaneous analytic changes even without a prescribed list of changed places.
For a realization by a matrix on a torsion-free group, [C2244](Yin_C_A2244_v1.md#the-group-obstruction) only supplies integral expansions at good primes, hence convergence on the open unit disk.
The argument gives no contradiction at those open disks.
The existence of a realization and the original torsion-free determinant questions remain open.

## Argument

### Field norms before reduction

Pass to the coordinate at infinity and put \(W(u)=uD(1/u)\).
For
\[
             P_-(x)=(x-1)^2,\quad P_+(x)=(x+1)^2,\quad
                                    P_0(x)=1+x^2/q
\]
we have the characteristic zero identity
\[
              W(P_-) W(P_+)=q^2 W(P_0)^2.                             \tag{4}
\]
Indeed [the formal factorization of C2244](Yin_C_A2244_v1.md#passing-to-the-formal-determinant) uses only symmetry and the two polynomial expectations.
Here use ordinary expectation with mass one, so the two factors involving \((1\pm X)^2\) both give \(qW(P_0)\), since \((1-X)^2\sim q(X^2-1)\).
The series have rational coefficients so (4) holds in every characteristic zero completion in question.

Suppose part 1 holds and let \(d\) be the algebraic degree.
Write \(K_u\) for \(\mathcal M_{<1}\) in the variable \(1/u\) and \(K_x\) for the corresponding field in \(1/x\).
Each substitution \(u=P_i(x)\) gives a quadratic extension \(K_u\subset K_x\).
For \(u=x^2\) this follows by separating the even and odd series in \(1/x\) in each numerator and denominator, which preserves convergence on the open disk in the squared variable.
The extension is nontrivial by the odd order of \(1/x\).
The substitutions \(x\mapsto x\pm1\) act by automorphisms in this convention, since in the inverse variable they are \(z\mapsto z/(1\pm z)\).
The same is true of \(u\mapsto1+u/q\) since \(q\) is a \(p\)-adic unit.
The resulting substitutions and their inverses preserve convergence on every smaller closed disk, by their series of norm equal to its radius there.

Just as in the [degree argument of C2244](Yin_C_A2244_v1.md#orders-of-the-three-substitutions), this quadratic extension remains quadratic over \(K_u(W)\).
Indeed that field is contained in the formal Laurent field in \(1/u\).
It cannot contain a square root of \(u\) or \(q(u-1)\), since both have odd pole order.
So each \(W(P_i)\) still has degree \(d\) over \(K_x\), and its monic minimal polynomial is obtained by substitution.
In particular its norm to \(K_x\) is \(N(P_i)\), where
\[
                       N(u)=N_{K_u(W)/K_u}(W).
\]

Take a common field \(L\) over \(K_x\) generated by the three substituted series in the formal Laurent field.
Writing \([L:K_x]=dh\), the norm of (4) gives
\[
             \big(N(P_-)N(P_+)\big)^h=q^{2dh}N(P_0)^{2h}.
\]
Indeed the determinant of multiplication by one of the three elements is the \(h\)-th power of its norm on its own field, by using a basis over that field.
If \(N(u)\) starts with \(a u^l\), \(l\in\mathbb Z\), comparison of leading coefficients gives \(q^{2h(d-l)}=1\).
Thus \(l=d\).
Now \(N/(aW^d)=1+O(1/u)\) obeys the corresponding homogeneous identity with scalar factor one.
A first nonconstant term \(b u^{-j}\) with \(j>0\) would give \(2hb=2h q^j b\) at \(x^{-2j}\), which is impossible.
Consequently \(W^d=N/a\) belongs to \(K_u\).
This gives part 2 with the asserted exponent.

### Division on a closed disk

We recall the elementary one-variable preparation argument needed for two uses of the closed disk.
For comparison [Berger, pp. 156 and 161](../literature/pdf/Ber21b.pdf#page=2) discusses preparation over a ring of integers and the corresponding factorization for the circle in [Section 4](../literature/pdf/Ber21b.pdf#page=7).
We give the details for the coefficient rings here, including when a second variable occurs.

After scaling to radius one, use the coefficient ring \(\mathbb C_p\) or \(\mathcal A_1\) in another variable with its coefficient norm.
In both cases series in \(t\) whose coefficient norms tend to zero are complete for the maximum norm, by taking the coefficient limits of Cauchy sequences and using the uniform tail bound.
This norm is submultiplicative by convolution.
Let \(f=P+g\) with \(P\) a monic polynomial of degree \(n\), all lower coefficients of norm at most one, and \(|g|_1<1\).
Every restricted series \(H\) admits a division
\[
                       H=f B+C,\qquad \deg_t C<n .
\]
First divide by \(P\).
For polynomials the usual algorithm never increases the maximum coefficient norm, so both quotient and remainder have norms at most \(|H|_1\).
The operators extend by continuity from polynomials to all the series under consideration.
With first quotient \(B_0\) the error on replacing \(P\) by \(f\) is \(-g B_0\).
Repeating on this error gives a convergent geometric estimate for the sums of quotients and remainders.
For \(n=0\) use the zero remainder.

For nonzero scalar series, division by a constant gives the indicated form by taking \(n\) the largest index of maximum coefficient magnitude and scaling its coefficient to one.
Applying division to \(H=t^n\) gives \(B=1+B'\), \(|B'|_1<1\), since the first quotient was one.
It is a unit by the geometric series.
Thus the scaled series is the product of a unit and a monic polynomial \(t^n-C\) with coefficients of magnitude at most one.
All its roots lie on the closed unit disk, since otherwise the top term would dominate.
For completeness a monic polynomial of positive degree \(n\) with integral coefficients in \(\mathbb C_p\) splits there.
Approximate it coefficientwise by monic integral polynomials over \(\overline{\mathbb Q}_p\) of the same degree, to errors tending to zero.
Starting with a root of the first polynomial, choose a root of each next polynomial at distance at most the \(n\)-th root of the coefficient norm of the difference from the preceding polynomial.
This is possible by evaluating the next product of linear factors at the previous root, of magnitude at most one.
The chosen roots are Cauchy by the ultrametric inequality, so their limit is a root.
Divide it out and repeat.

In particular a nonzero quotient of analytic functions on the open unit disk has only finitely many zeros and poles on each smaller closed disk.
One cancels the common polynomial factors there.
If the quotient has value one at zero and no zeros or poles on the open disk, it and its reciprocal are analytic on every such closed disk.
Their coefficient norms there are one by multiplicativity and their constant terms.
Letting the radii increase to one gives integral coefficients.

### Removing all zeros and poles in the exterior

Let \(D^d\in\mathcal M_{<1}\), hence \(W^d\in K_u\).
The identity (4) raised to this power holds as a meromorphic identity on \(|x|_p>1\), by clearing denominators of the series in \(1/x\).
Fix a radius \(R>1\) in the value group.
On \(|u|_p=R\) write \(\nu(u)\) for the absolute order of \(W^d\), zero except at finitely many points by the preceding argument.
For \(|x|_p=\sqrt R\) each \(P_i\) takes values of magnitude \(R\).
Every point of magnitude \(R\) has exactly two distinct preimages on this sphere under each \(P_i\), with nonzero derivatives.
Thus taking orders and then absolute values gives
\[
           2\nu(P_0(x))\le \nu(P_-(x))+\nu(P_+(x)).
\]
The two sides have equal finite sums, so this is equality everywhere.

If the support of \(\nu\) were nonempty, its two square roots over each point would form a finite nonempty symmetric set \(S_0\) not containing zero.
For \(s\in S_0\), take \(x=1+s\) in the equality.
It follows that \(1+(1+s)^2/q\) belongs to the support of \(\nu\).
Hence \((1+S_0)^2\subseteq q(S_0^2-1)\).
The right side has cardinality \(|S_0|/2\), so every fiber of \(s\mapsto(1+s)^2\) on \(S_0\) must have two elements.
Therefore \(S_0\) is invariant by \(s\mapsto-2-s\) and by negation, and hence by a nonzero translation, impossible in characteristic zero.
This is the reflection step of [C2235](Yin_C_A2235_v1.md#reflection-and-translation), with the translation now of infinite order.

Thus \(D^d\) has neither zeros nor poles on \(0<|z|_p<1\).
Its constant term is one, so the division argument gives integral coefficients.
These are rational, proving part 3.
Part 3 immediately implies part 1.

### Reduction on the closed disk

At \(p=3\) the identity substitution already contradicts [C2936 (1)](Yin_C_A2936_v1.md#statement) for algebraicity even over \(\mathcal M_{<1}\).
Now take \(p=5\) or \(p\ge11\).
If \(D\) were algebraic over \(\mathcal M_1\), it would be algebraic over \(\mathcal M_{<1}\).
Take the integral \(D^d\) just proved to exist.
In a polynomial relation for \(D^d\) with coefficients in \(\mathcal A_1\), after clearing denominators divide all coefficients by one scalar coefficient of largest magnitude.
Reduction now gives a nonzero polynomial relation for the reduced series, because the coefficient series tend to zero in their coefficients and thus reduce to polynomials, with at least one nonzero.
The reductions lie in \(\overline{\mathbb F}_p\), since every integral element in \(\mathbb C_p\) can be approximated within distance strictly less than one by an element of \(\overline{\mathbb Q}_p\).

It follows that the reduction of \(W^d\) is algebraic, monic of degree \(d\) at infinity, and satisfies
\[
           W^d(P_-) W^d(P_+)=q^{2d} W^d(P_0)^2
\]
over the residue field, since \(q\) is a unit.
For \(p\ge11\) this contradicts [C2244 (1)](Yin_C_A2244_v1.md#a-functional-equation), which allows \(p\mid d\) and applies since \(q\not\equiv0,-1\).

At five we explain the small change in that argument.
The [exclusion of algebraic solutions in C2244](Yin_C_A2244_v1.md#no-algebraic-solution) needs the finite-set assertion of C2235 twice.
Its other steps work in odd characteristic.
Indeed quadratic substitution keeps the degree by the odd pole order argument.
The orders on conjugates, with inseparable multiplicities, give the stationary finite support at finite points by summing absolute values.
At infinity equality of the three order distributions and the midpoint identity give equal orders on the two shifted terms by taking second moments.
The constant quotient and specialization argument there then produces the second finite-set test, using an odd characteristic for the square roots and a finite order of \(\bar q\).

To verify the finite-set exclusion in characteristic five put \(a=\bar q=2\).
Use the reflection argument of C2235 for a finite nonempty symmetric set \(S_0\) closed under \(s\mapsto\pm\sqrt{1+(1-s)^2/a}\).
Then \((1-S_0)^2=a(S_0^2-1)\).
The translation-invariant case of C2235 uses only \(m=(p-1)/2>1\), which holds here.
In detail the polynomial on the distinct squares has the form in [C2235, reflection and translation](Yin_C_A2235_v1.md#reflection-and-translation).
For \(0\in S_0\) it has degree \(m+1\) modulo five and zero coefficient one place below the leading term.
Otherwise its nonzero derivative has degree \(m\) modulo five and the same vanishing.
Each chosen polynomial would be an eigenvector under \(y\mapsto a(y-1)\), contradicting that coefficient.
In the remaining case [the incomplete progression of C2235](Yin_C_A2235_v1.md#a-single-incomplete-progression) has \(l=0\) or \(1\).
Use just the first power sum, for which the full cosets contribute zero since the degree two is less than four.
For \(l=0\) the required equality is \(1=-a\).
For \(l=1\) it is \(1+9=-a+3a\).
Both fail at \(a=2\) in characteristic five.
This proves (1).

### Pullback on a disk of specified size

Suppose \(0<s\le1\) belongs to the value group, \(\phi\in z\mathcal A_s\) is nonzero and \(R=|\phi|_s\).
Under \(x=\phi(z)\), the field of meromorphic functions on the closed \(z\)-disk of radius \(s\) is a finite extension of the corresponding field on the closed \(x\)-disk of radius \(R\).
For clarity, choose constants \(|a|_p=s,\ |b|_p=R\), taking \(b\) to be the last coefficient of maximal magnitude in \(\phi(a t)\).
Write \(f(t)=\phi(a t)/b\).
It has norm one and last unit coefficient one at some index \(n>0\).
For a new variable \(w\) the series \(f(t)-w\) has the form required in the division argument over \(\mathcal A_1\) in \(w\).
Divide an arbitrary restricted series in \(t\), and substitute \(w=f(t)\).
This substitution is valid since \(|f|_1=1\).
The result expresses that series as a linear combination of \(1,t,\ldots,t^{n-1}\) over the restricted series in \(f(t)\).
Substitution is injective by the positive order of \(f\) at zero.
Passing to fraction fields gives the asserted finiteness, since a finite-dimensional algebra without zero divisors over a field is a field in this commutative setting after inverting the nonzero elements of the base ring.

Consequently algebraicity of \(D(\phi)\) over \(\mathcal M_s\) implies algebraicity of \(D(x)\) over \(\mathcal M_R\).
Indeed the first germ is algebraic over the smaller embedded field by transitivity.
Clearing denominators gives a relation that descends to formal series in \(x\) by injectivity of substitution.
By (1) this is impossible at \(R\ge1\), since then \(\mathcal M_R\subseteq\mathcal M_1\).
Taking \(s=1\) gives (2).
For the open-disk assertion take each \(s<1\) in the value group, then let \(s\uparrow1\).

Finally [C2936 (1)](Yin_C_A2936_v1.md#statement) bounds the product over infinity and the thirteen primes by a number strictly less than \(15/140\).
All remaining factors are at most one except possibly the factor at seven.
The bounds on the two exceptional derivatives also follow from integrality of the linear coefficients as stated since \(D'(0)=-7/9\).
This gives (3).

## Current assessment

[Selected decision](#decision-reviewed-two-disks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence on the open disk, transcendence over the closed disk for primes other than two and seven, restrictions on substitutions and simultaneous derivative bound. |
| argument | [Argument](#argument) | Quadratic substitutions on the open disk, norm and degree comparison, elementary division, finite orders in the exterior, reduction including five, and pullback. |
| dependency | [C2936](Yin_C_A2936_v1.md#decision-reviewed-analytic-changes) | Germs, Gauss norms, finite table, coefficient and derivative bounds. |
| dependency | [C2244](Yin_C_A2244_v1.md#decision-reviewed-formal-determinant) | Functional equation, degree comparison and obstruction over finite fields. |
| dependency | [C2235](Yin_C_A2235_v1.md#decision-reviewed-residue-obstruction) | Reflection and incomplete progression arguments excluding finite invariant sets. |
| support | [Ber21b](../literature/pdf/Ber21b.pdf#page=7) | Comparison for restricted series, circle factorization and Weierstrass preparation. The division proof is supplied here. |

### Decision reviewed-two-disks

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:58 |
| status | proved |
| reason | The field norm gives an integral power on the open disk. Reduction excludes algebraic continuation on the closed disk for the stated primes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence on the open disk, transcendence over the closed disk for primes other than two and seven, restrictions on substitutions and simultaneous derivative bound. |
| argument | [Argument](#argument) | Quadratic substitutions on the open disk, norm and degree comparison, elementary division, finite orders in the exterior, reduction including five, and pullback. |
| dependency | [C2936](Yin_C_A2936_v1.md#decision-reviewed-analytic-changes) | Germs, Gauss norms, finite table, coefficient and derivative bounds. |
| dependency | [C2244](Yin_C_A2244_v1.md#decision-reviewed-formal-determinant) | Functional equation, degree comparison and obstruction over finite fields. |
| dependency | [C2235](Yin_C_A2235_v1.md#decision-reviewed-residue-obstruction) | Reflection and incomplete progression arguments excluding finite invariant sets. |
| support | [Ber21b](../literature/pdf/Ber21b.pdf#page=7) | Comparison for restricted series, circle factorization and Weierstrass preparation. The division proof is supplied here. |
| support | [Tia16](../literature/pdf/Tia16--bonn-2016.pdf#page=17) | Weierstrass division in two variables, with the monic truncation and the qualification below. |
| review | [R2927](../audits/reviews/Yin_R_A2927_v1.md#finding) | Independent review of both disk assertions, the pullbacks and the product estimate, including the division proof. |

For the attribution question in [R2927](../audits/reviews/Yin_R_A2927_v1.md#source-scope), I checked [Tian, Section 1.3](../literature/pdf/Tia16--bonn-2016.pdf#page=13) and [Definition 1.3.11 and Theorem 1.3.13](../literature/pdf/Tia16--bonn-2016.pdf#page=17) in the Bonn lecture notes.
The field can be any complete nonarchimedean field here.
Use \(K=\mathbb C_p\), variables \(w,t\) in that order, and divisor \(f(t)-w\) in the [pullback argument](#pullback-on-a-disk-of-specified-size).
The coefficient at \(t^n\) is one, the lower coefficients have norm at most one in \(K\langle w\rangle\), and the tail has norm less than one.

The unit condition matters in addition to the norm test printed in Definition 1.3.11.
For example \(wt\) meets the printed test with order one.
Division of \(t\) by \(wt\) with remainder independent of \(t\) would give \(t=r(0)\) on putting \(w=0\).
Thus the printed generality of the division statement fails.
The [polynomial division on p. 18](../literature/pdf/Tia16--bonn-2016.pdf#page=18) works for the monic truncation here.
For \(g=g'+g''\) the residual term after dividing by \(g'\) is \(-qg''\), with the same norm as the positive term printed there.
The reduction argument compares the remainder degree with the degree of the product \(\widetilde q\widetilde g\).
The [local proof](#division-on-a-closed-disk) only needs existence and uses the monic case and the negative residual directly.
The source comparison changes no mathematical input.
