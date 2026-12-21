---
author: Yin
---
# What a quadratic point on one real variable measures at infinity

Even the algebra of polynomials in one selfadjoint variable has points whose matrix observations are asymmetric under adjoints.
A sequence of finite dimensional tests describes exactly this freedom.
One more point at infinity measures the ordinary degree growth of determinants.
We identify which terms survive passage to rational functions without real poles.

## Statement

### Definition of the degree tests

Put \(A=\mathbb C[x]\) with \(x=x^*\), and write \(P_k\) for the complex polynomials of degree less than \(k\), for each integer \(k\ge1\).
For \(X\in M_{p,n}(A)\) define
\[
 b_k(X)=\dim_{\mathbb C}
             \operatorname{im}\big(P_k^n\xrightarrow{X} A^p/P_k^p\big),
 \qquad
 b_\infty(X)=\tfrac12\deg\det(I_n+X^*X).                            \tag{1}
\]
The arrow denotes linear multiplication followed by the vector space quotient.
The empty determinant is one.
Use [the quadratic comparison](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) without the boundedness test.

Every point is uniquely
\[
 V(X)=\int_{\mathbb R}\log_2\det(I_n+X(t)^*X(t))\,d\mu(t)
           +c_\infty b_\infty(X)+\sum_{k\ge1} c_k b_k(X),            \tag{2}
\]
where \(\mu\) is a Borel probability measure with
\(\int\log(1+t^2)\,d\mu(t)<\infty\)
and the \(c_k,c_\infty\) are nonnegative with finite sum.
Every such choice gives a point.
Equivalently the [scale invariant term](Yin_C_A1062_v1.md#the-limit-at-zero) \(w\) is determined by the sequence
\[
                h_d=w(x^d)\qquad (d\ge0).
\]
Its possible sequences are exactly the nondecreasing discretely concave sequences with \(h_0=0\).
The classification of \(w\) also holds by itself, with normalization zero.

### Extension, approximation and symmetry

For \(R\) the algebra of complex rational functions without real poles, the following are equivalent.

1. \(V(X)=V(X^*)\) for every rectangular \(X\).
2. This equality holds just for the rows \((x,x^2,\ldots,x^d)\), \(d\ge1\).
3. \(c_k=0\) for every finite \(k\), or equivalently \(h_d=d h_1\).
4. \(V\) extends to a quadratic point on \(R\).
5. \(V\) belongs to the pointwise closure of the bounded quadratic points on \(A\).

The extension in 4 is unique even without requiring continuity at zero.
It is enough in 5 to use finite convex combinations of real evaluations.
The same equivalences hold with closure of the continuous points in 5.
In particular adding \(b_1\) to evaluation at zero gives a point with no extension to \(R\).

## Argument

### Polynomial degrees of a system

For every \(k\), \(b_k\) is a scale invariant term.
It is zero on constants and respects direct sums.
For a background \(S\) of width \(n\), set
\[
                K_k(S)=\{z\in P_k^n:Sz\in P_k^{\mathrm{rows}(S)}\}.
\]
The gain \(b_k(C\mid S)\) is the rank of the map \(z\mapsto Cz\bmod P_k\) on \(K_k(S)\), with the quotient taken in each coordinate.
Under the comparison
\[
         C^*C\le L^*D^*D L,\qquad
         L^*(I+T^*T)L\le I+S^*S                                      \tag{3}
\]
the map \(L\) sends \(K_k(S)\) into \(K_k(T)\).
Indeed the norm of the stack of \(Lz\) and \(TLz\) at real \(t\) grows at most as the norm of the stack of \(z\) and \(Sz\), hence as \(O(|t|^{k-1})\) at infinity.
Moreover \(DLz\) having degree less than \(k\) forces the same for \(Cz\).
The kernel inclusion and the rank bound on a restriction prove comparison.

Now reduce the columns of \(Y=\binom{I_n}{X}\) by polynomial shears until their leading vectors are linearly independent over \(\mathbb C\).
If there is a nontrivial scalar relation, choose a column of maximal degree among the participating ones.
Add suitable monomial multiples of the others to cancel its leading term.
This lowers the sum of column degrees and preserves full column rank at every real number.
We obtain \(Y'=YU\), for a product \(U\) of shears, with column degrees \(d_1,\ldots,d_n\).
For polynomial \(z\ne0\),
\[
         \deg Y'z=\max_{z_i\ne0}(d_i+\deg z_i)
\]
by independence, where the degree of a column is the largest degree of an entry.
Since \(U\) is bijective on all polynomial columns, the dimension of \(K_k(X)\) is \(\sum_i\max(k-d_i,0)\).
The determinant of \(Y'^*Y'\) has degree \(2\sum_i d_i\) by the nonzero Gram determinant of the leading vectors.
It equals that of \(Y^*Y\) since the shears have determinant one.
Consequently
\[
            b_k(X)=\sum_i\min(k,d_i),\qquad
            b_\infty(X)=\sum_i d_i=\lim_{k\rightarrow\infty} b_k(X).  \tag{4}
\]
In particular \(b_\infty\) is itself a scale invariant term.

### Comparison with a diagonal form

We record precisely the use of univariate positivity.
A hermitian matrix polynomial positive semidefinite at every real number is a hermitian square over \(A\).
To see this, diagonalize it by congruence over \(\mathbb C(x)\), splitting off scalar pivots.
A nonzero form has a nonzero diagonal value after a constant change of basis by polarization.
At every real point outside the finite exceptional sets of these rational operations the diagonal entries are nonnegative.
Each is the squared modulus of a rational function, since after clearing a squared denominator the real roots of the resulting nonnegative polynomial have even multiplicity and the remaining roots occur in conjugate pairs.
Undoing the congruence gives a rational square.

For the passage to a polynomial square use the complex case of [Hanselka and Sinn, Proposition 2.2 and Theorem 2.6](../audits/literature/HS19/readme.md#yin).
Here is the cancellation explicitly.
Write the rational factor as \(Q/a\) with polynomial numerator and scalar polynomial denominator.
At a root \(\zeta\) of \(a\), \(Q(\overline\zeta)^*Q(\zeta)=0\).
For the projection \(\pi\) onto the image of \(Q(\zeta)\), the matrix
\[
           P=\frac{\pi Q}{x-\overline\zeta}
                         +\frac{(I-\pi)Q}{x-\zeta}
\]
is polynomial by the two vanishings, including when \(\zeta\) is real.
Then \(Q^*Q=(x-\zeta)^*(x-\zeta)P^*P\), so use \(P\) and \(a/(x-\zeta)\) and repeat.
This proof also permits singular forms.

For the reduced \(Y'\) above put \(D=\operatorname{diag}(1+x^{2d_i})\).
There are constants \(0<a\le b\) with
\[
                    a D\le Y'^*Y'\le bD.                            \tag{5}
\]
Indeed divide each column at \(t\) by \(\sqrt{1+t^{2d_i}}\).
At both ends of the line the limits have full column rank by leading independence, including the fixed factor \(1/\sqrt2\) for \(d_i=0\).
Full rank at finite \(t\) and continuity give uniform bounds above and below.
The preceding positivity result makes (5) inequalities of polynomial sums of squares.

For an arbitrary scale invariant term \(w\), use the [form function and congruence identity of C1064](Yin_C_A1064_v1.md#the-congruence-identity) at normalization zero, dividing its \(f\) by \(\log 2\).
Thus \(F(I+X^*X)=w(X)\), \(F(aP)=F(P)\) for \(a>0\), and \(F\) is increasing and additive on direct sums of forms bounded below by a positive constant.
Its change under congruence by a product of shears is zero whenever the initial and final forms have such lower bounds.
The two forms \(Y^*Y,Y'^*Y'\) do have these bounds by (5).
Consequently
\[
             w(X)=F(Y^*Y)=F(Y'^*Y')=F(D)=\sum_i h_{d_i}.            \tag{6}
\]

### Why the sequence must be concave

The sequence is nondecreasing by (5) or by comparison of \(1+x^{2j}\) with a constant multiple of \(1+x^{2j+2}\).
For \(k\ge1\) set
\[
      S=\operatorname{diag}(x^{k-1},x^k),\qquad
      T=\operatorname{diag}(x^k,x^k),\qquad C=(x^k,x^{k+1}).
\]
To compare gains first replace \(T\) by the stack of \(S,T\).
Its base dominates that of \(S\) and lies between the base of \(T\) and a constant multiple of that base, by univariate positivity.
The same comparison holds after adding \(C^*C\), so its gain equals that for \(T\).
For \(S\) with \(C\) appended, subtract \(x\) times the first column from the second in the stack including \(I_2\).
The resulting degrees are \(k,k\), with independent leading vectors, since the last row becomes \((x^k,0)\) and the second row of \(S\) remains \((0,x^k)\).
For \(T\) with \(C\) appended the original degrees \(k,k+1\) already have independent leading vectors.
Thus (6) and decreasing gains give
\[
                 h_k-h_{k-1}=w(C\mid S)\ge w(C\mid T)=h_{k+1}-h_k .
\]
Let \(a_k=h_k-h_{k-1}\), \(c_\infty=\lim_k a_k\) and \(c_k=a_k-a_{k+1}\) for \(k\ge1\).
Then \(c_\infty+\sum_k c_k=a_1<\infty\), and summing the differences gives
\[
               h_d=c_\infty d+\sum_{k\ge1}c_k\min(k,d).
\]
Equations (4) and (6) give exactly the asserted expansion of \(w\).
Conversely these positive sums have finite values by (4) and inherit comparison.
This proves uniqueness as well as sufficiency.

The [general representation of continuous points](Yin_C_A1066_v1.md#the-points-and-their-comparison) reduces on \(A\) to the spectral measure \(\mu\) of the single selfadjoint image of \(x\).
Spectral calculus and the finite matrix trace give the first summand in (2).
The logarithmic condition on \(x\) suffices for every polynomial by polynomial growth.
Conversely use the multiplication representation on the probability space \((\mathbb R,\mu)\).
The measure is unique by the uniqueness of the generated realization, which respects \(x\).
This completes (2).

### Detecting the finite terms by adjoints

The integral term in (2) is invariant under adjoints by equality of the nonzero singular values, and so is \(b_\infty\) by the polynomial determinant identity.
For the row \(L_d=(x,\ldots,x^d)\), the image modulo \(P_k\) has basis \(x^k,\ldots,x^{k+d-1}\).
Indeed the inputs \(x^{k-1}\) in successive coordinates supply all these powers.
Thus \(b_k(L_d)=d\), whereas \(b_k(L_d^*)=\min(k,d)\) by the single column degree.
Consequently \(w(L_d)=d h_1\) and \(w(L_d^*)=h_d\).
This proves equivalence of 1, 2 and 3.

### Rational functions without real poles

The ring \(R\) is precisely the iterated localization of [C1064](Yin_C_A1064_v1.md#iteration-and-scalar-inversions) for this \(A\).
All inversions there are possible in \(R\) by pointwise positivity and the adjugate formula.
Conversely for every nonreal \(\zeta\) the polynomial \((x-\zeta)^*(x-\zeta)\) is a positive constant times \(1+((x-\Re\zeta)/\Im\zeta)^2\).
Its inverse gives the inverse of \(x-\zeta\) since all these elements commute.
Indeed any two elements of the original polynomial image commute and so do their inverses with the image and with one another.
Factoring denominators now gives the inverse map by the ordinary fraction rule.
The two maps are inverse on the generators and on each successively adjoined inverse by uniqueness.
This description does not assume commutativity of target algebras.

Hence the continuous part has a unique extension.
Any extension of \(V\) splits by [C1062](Yin_C_A1062_v1.md#the-limit-at-zero), and the scale invariant term of the extension must restrict to \(w\).
Write this term as \(w_R\) and its form function as \(F_R\).
For a polynomial \(q\) without real zeros, \(q^{-1}\in R\) is algebraically bounded.
Indeed \(c q^*q-I\) is nonnegative on the line for large \(c\), hence a polynomial square, and one can divide by \(q\).
Thus \(w_R(q^{-1})=0\).
The [congruence homomorphism in C1064](Yin_C_A1064_v1.md#the-congruence-identity), divided by \(\log 2\), evaluates on \(q\) as \(w_R(q)\).
Applying it to \((x-i)^d\) gives \(h_d=d h_1\) by the scalar case of (6), proving necessity of 3.

For uniqueness, take any \(X\) over \(R\) and a common polynomial denominator \(q\) without real zeros.
The polynomial form \(q^*q I+(qX)^*qX\) has an algebraic positive lower bound.
Congruence gives
\[
            w_R(X)=F(q^*q I+(qX)^*qX)-n w(q).
\]
Here \(F_R\) agrees with \(F\) on such polynomial forms by the defining scaling formula.
For existence when 3 holds, use \(h_1\) times the limit
\[
                  \lim_{r\rightarrow+\infty}
                   \frac{\log\det(I+X(r)^*X(r))}{2\log r}
\]
on \(R\), which is a scale invariant term by [C1062](Yin_C_A1062_v1.md#recovery-and-examples) and restricts to \(b_\infty\).
This proves equivalence with 4.

### The pointwise closure

For every \(d\ge1\) and \(s>0\), every continuous point \(U\) satisfies
\[
  0\le dU(sx)-U(s^d x^d)\le
                      4d\big(U(sx)-U(sx/\sqrt 2)\big).             \tag{7}
\]
For \(y=s^2t^2\), the integrand with natural logs in the middle is
\(d\log(1+y)-\log(1+y^d)\), between zero and \(d\min(y,\log 2)\).
Also \(\log((1+y)/(1+y/2))\ge y/(2(1+y))\) by integration.
These bounds give (7) separately for \(y\le1\) and \(y\ge1\).
The inequality persists under pointwise limits.
Letting \(s\downarrow0\) now forces \(d h_1=h_d\).

Conversely the continuous term of (2) is a pointwise limit of finite convex combinations of evaluations.
For each finite set of observations truncate the measure to a compact interval, moving the tails to zero.
The integral errors tend to zero by integrability.
Partition the interval finely and put the mass of each part at a single point there, using uniform continuity of the finitely many functions.
For 3, mix these approximants with evaluation at \(r\rightarrow+\infty\) using weight \(h_1/\log_2(1+r^2)\) on that evaluation for sufficiently large \(r\).
The weighted evaluation tends to \(h_1 b_\infty\) and the weight tends to zero.
Taking the product net gives the required approximation of \(V\) by bounded points.
Finally \(b_1\) has \(h_1=h_2=1\), so the stated example fails 3.

## Sources and scope

I checked [HS19, arXiv v1, pp. 6–8](../literature/pdf/HS19--arxiv-v1.pdf#page=6) on 21 December 2026 UTC for cancellation of a complex linear denominator using orthogonal images at conjugate roots.
The polynomial square argument above spells out this step for the needed field and uses no generic determinant assumption.
The column reduction uses the elementary leading coefficient procedure from the setting of [minimal polynomial bases](../audits/literature/For75/readme.md#yin-edition-and-inspection-limits).
Only the bibliographic background is used from For75.
The termination and the degree calculation are proved here.

## Current assessment

[Selected decision](#decision-reviewed-degree-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:50 |
| status | open |
| reason | The degree tests give a proposed full classification on one selfadjoint variable and a criterion for extension and approximation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All matrix observations, their analytic and scale invariant terms, and the five conditions in the one variable case. |
| argument | [Argument](#argument) | Degree tests, diagonal comparison, concavity, representation, adjoints, rational extension and pointwise closure. |
| dependency | [C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | The quadratic comparison and the boundedness convention. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The splitting on both algebras and the degree growth example on rational functions. |
| dependency | [C1064](Yin_C_A1064_v1.md#decision-reviewed-extension) | Homomorphism for congruence at zero normalization and unique continuous extension to the iterated localization. |
| dependency | [C1066](Yin_C_A1066_v1.md#the-points-and-their-comparison) | The generated affiliated realization of the continuous point, spectral law and uniqueness. |
| dependency | [Sources and scope](#sources-and-scope) | HS19 for the complex polynomial cancellation argument, and For75 for background only. |

### Decision reviewed-degree-tests

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:57 |
| status | proved |
| reason | Column reduction and comparison of positive forms determine every value from the scalar sequence. Decreasing gains imply discrete concavity. The test rows detect exactly the terms lost upon extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All matrix observations, their analytic and scale invariant terms, and the five conditions in the one variable case. |
| argument | [Argument](#argument) | Degree tests, diagonal comparison, concavity, representation, adjoints, rational extension and pointwise closure. |
| dependency | [C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | The quadratic comparison and the boundedness convention. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The splitting on both algebras and the degree growth example on rational functions. |
| dependency | [C1064](Yin_C_A1064_v1.md#decision-reviewed-extension) | Homomorphism for congruence at zero normalization and unique continuous extension to the iterated localization. |
| dependency | [C1066](Yin_C_A1066_v1.md#the-points-and-their-comparison) | The generated affiliated realization of the continuous point, spectral law and uniqueness. |
| dependency | [Sources and scope](#sources-and-scope) | HS19 for the complex polynomial cancellation argument, and For75 for background only. |
| review | [R1024](../audits/reviews/Yin_R_A1024_v1.md#finding) | The classification and its converse, five equivalent conditions, singular polynomial squares and all sources. |
