---
author: Yin
---

# A sharp logarithmic test on the plane from densities in rational directions

On 29 December 2026 UTC a delegated strategy researcher for Yin suggested controlling the entire positive logarithm ring on each subgroup with a cost depending on the direction.
The researcher proved the power saving test below in arbitrary dimension and gave the two-dimensional obstruction with a particular logarithmic weight.
I obtained the sharp series criterion in dimension two by choosing a stopping rule for the continued fractions of the tangent slopes, and extended the obstruction to every divergent series in the criterion.

This tests a possible inference in [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The comparison is with the changed traces of [C1951](Yin_C_A1951_v1.md#statement) and [C1952](Yin_C_A1952_v1.md#statement).
It distinguishes simultaneous estimates on **all** cyclic subgroups from having the correct trace on any fixed finite list.
Here the operators commute.
The counterexamples do not have the regular trace.

## Statement

### The sharp series

Use angular coordinates of period \(2\pi\) on a torus, with \(m\) denoting Haar probability in the dimension indicated by the argument.
Let \(h:[0,\infty)\to[1,\infty)\) be finite and nondecreasing.
For a probability \(\mu\) on \(\mathbb T^2\) impose the following estimate with one constant \(D\ge1\) for all primitive pairs \((p,q)\in\mathbb Z^2\).
Write \(R=\max(|p|,|q|)\).
For every Borel set \(E\) in the circle require
\[
  \mu\{p x+q y\in E\}\le D\left(1+\frac{R}{h(\log R)}\right)m(E).    \tag{1}
\]
Then every such \(\mu\) has finite \(\int\log^- |P|\,d\mu\) for every nonzero complex Laurent polynomial \(P(e^{ix},e^{iy})\) if and only if
\[
                  \boxed{\quad\sum_{j\ge1}\frac{1}{h(2^j)}<\infty .\quad}     \tag{2}
\]
Here \(\log^- 0=+\infty\), and in the test the constant \(D\) may depend on the probability.

More precisely, under (1), with or without (2), there are \(c,C>0\) depending only on the fixed \(P\) such that for all large \(t\)
\[
      \mu\{|P|\le e^{-t}\}\le
                      C D\left(e^{-ct}+\frac1{t h(ct)}\right).        \tag{3}
\]
When (2) fails there are counterexamples equivalent to Haar for the single integral polynomial
\[
                        P(X,Y)=(2X-1)Y-(2-X).                        \tag{4}
\]
One can require equality with Haar on any prescribed finite list of cyclic subgroups.
The probabilities also satisfy
\(\mu\{p x+q y\in E\}\le C m(E)^{1/2}\)
uniformly over all nonzero pairs.
For instance the weight \(h(s)=1+\log(1+s)\) still permits divergence.

### A power estimate in higher dimension

For \(d\ge2\) and a primitive \(n\in\mathbb Z^d\), use the quotient \(\pi_n\) by the circle of direction \(n\).
Its character lattice is \(n^\perp\cap\mathbb Z^d\).
Suppose
\[
                  (\pi_n)_*\mu\le D |n|^a m
           \qquad(0\le a<d-1,\ \text{all primitive } n),              \tag{5}
\]
using Euclidean length and one constant \(D\).
Then for any fixed nonzero Laurent polynomial \(P\) on this torus
\[
                      \mu\{|P|\le\delta\}\le C_P D\delta^\gamma
                 \qquad(0<\delta<1)
\]
for some \(\gamma>0\), with parameters allowed to depend on \(d,a\).

In either dimension a bound of densities by a factor \(L\) on a quotient is equivalent to the same comparison for \(\int\log^+|f|\) on all measurable functions of that quotient with finite positive logarithm for Haar.
The sufficiency conclusions for logarithmic integrability apply to every fixed Laurent polynomial matrix with the zero singular values omitted, with rank equal to the generic rank.
No coefficient or exponent uniformity in \(P\) is asserted.

## Argument

### An adaptive interval cover

For \(T\) sufficiently large and any interval \(J\subseteq[-1,1]\), cover it up to a set of length \(O(e^{-\eta T})\) by disjoint intervals \(I\) up to endpoints, with a choice of reduced endpoint \(p_I/q_I\in[-1,1]\) for each, such that
\[
 \begin{split}
      e^{\eta T}\le q_I\le e^{T/8},\qquad \#\{I\}\le C e^{T/3},\\
      \sum_I q_I^2 |I|^2
              \le C\big(|J|+e^{-\eta T}\big)/T .                     \tag{6}
 \end{split}
\]
Here \(C,\eta>0\) are absolute, and intervals may extend beyond \(J\).

Reflect the negative half so it suffices to work on \([0,1]\).
Start with this interval and use the inverse branches \(s\mapsto1/(k+s)\) for integers \(k\ge1\).
A prefix of length \(l\) gives a fractional linear map of determinant \(\pm1\), with denominator \(q_l+q_{l-1}s\), starting with \(q_0=1,q_{-1}=0\).
Appending \(k\) gives \(q_{l+1}=k q_l+q_{l-1}\).
Hence its interval has length \(1/(q_l(q_l+q_{l-1}))\), and the endpoint at \(s=0\) has reduced denominator \(q_l\).
The fraction of the parent length occupied by children with \(k\ge A\) is
\[
                       \frac{q_l+q_{l-1}}{A q_l+q_{l-1}},
\]
between \(1/A\) and \(2/A\).
They form one interval at that endpoint.
These formulas follow by integrating \((q_l+q_{l-1}s)^{-2}\) on the relevant subinterval of \([0,1]\).

Take \(N=\lfloor\epsilon T\rfloor\) for a sufficiently small fixed \(\epsilon>0\).
Use the depth \(N\) intervals meeting \(J\).
Their total length is at most \(|J|+O(e^{-\eta T})\) since \(q_{l+2}\ge2q_l\), taking \(\eta\) small.
Discard rational endpoints throughout if necessary.
At any step discard paths on first exceeding denominator \(e^{T/8}\), up to depth \(2N\).
The lost length is exponentially small.
Indeed the conditional mean of \((q_{l+1}/q_l)^{1/2}\) on every parent is bounded by an absolute \(C_0>1\), since the individual child fractions are at most \(2/k^2\).
The length in question is at most \(e^{-T/16}C_0^{2N}\) by monotonicity and Markov's inequality.

Use \(N\) more steps after depth \(N\).
With \(s\) steps left take \(A=1+\lfloor s/16\rfloor\).
Stop on the single interval of children with \(k\ge A\), using the parent endpoint, and continue on the others.
The last step stops everything.
A stopped interval in a parent of length \(u\) costs \(q_l^2 |I|^2\le C u/s^2\), using \(q_l^2 u\le1\).
For \(s\ge16\) the stopped length fraction is at least \(8/s\).
Consequently the total length reaching the step with \(s\) left is at most
\(C((s+1)/N)^8\) times the initial total length, by multiplying the surviving fractions and using \(1-v\le e^{-v}\).
Summing the costs gives (6).
The lower denominator bound follows from depth \(N\) and the upper one is imposed on the parent before stopping.
Since the intervals have disjoint interiors, each possible reduced endpoint occurs at most twice, giving the count.

### Graphs and their slopes

Consider a graph \(y=f(x)\) on an interval \(I_0\) in one turn of the circle with
\[
           |f'|\le1,\qquad 0<w\le |f''|\le2w
\]
for a twice continuously differentiable real lift \(f\).
Use the tube of vertical radius \(e^{-T}\), with \(x\in I_0\).
Apply (6) to \(J=f'(I_0)\), whose length is at most \(2w|I_0|\).
The discarded slopes cost at most \(C D e^{-\eta T}/w\) in measure by (1) on the first coordinate and monotonicity of the slope.
For slopes in one \(I\) the corresponding \(x\)-interval has length at most \(|I|/w\).
On it the derivative of \(q_I f(x)-p_I x\) is bounded by \(q_I |I|\).
Thus the tube there projects in direction \((-p_I,q_I)\) into an interval modulo \(2\pi\) of length at most
\[
                           q_I(|I|^2/w+2e^{-T}).
\]
Its mass is at most \(C D q_I^2(|I|^2/w+2e^{-T})(e^{-\eta T}+1/h(\eta T))\) by (1).
Using (6), including the count, gives a tube bound
\[
                 C D\left(\frac{|I_0|}{T h(\eta' T)}
                           +(1+w^{-1})e^{-\eta' T}\right)             \tag{7}
\]
for an absolute \(\eta'>0\), decreasing it if needed.
Here \(|I_0|\le2\pi\), and the sum of \(q_I^2 e^{-T}\) is \(O(e^{-5T/12})\).
The estimate also holds after interchanging coordinates.

### From an arbitrary polynomial to graphs

We give details to control curvature near exceptional points.
Multiply by a monomial and factor over \(\mathbb C\).
It suffices to prove (3) for a single irreducible factor, since at a small product some factor is exponentially small with a fixed loss in \(t\), and constant factors only shift the threshold.
Monomials have modulus one.
For a factor in \(X\) alone use the first marginal and the ordinary one-variable root bound.

Take an irreducible polynomial \(P(X,Y)\) of positive \(Y\)-degree \(l\), other than \(Y\).
For \(X=e^{ix}\), cut the \(x\)-circle at a finite nonempty set including the zeros of its leading and constant coefficients in \(Y\) and its discriminant.
On each remaining interval the roots \(\beta(x)\) are nonzero simple analytic branches, by the implicit function theorem and continuation along an interval.
Write \(d(x)\) for the distance to the cuts capped by one, allowing further finite cuts below.
We use bounds above by \(C d(x)^{-M}\) and below by \(c_0 d(x)^M\) in modulus for nonzero algebraic quantities, with \(M\) increased as needed.
Here are the precise reasons they apply.

* A nonzero polynomial in \(X\) has such bounds after including its circle zeros.
  The root bound by the ratios of coefficients to the leading coefficient gives the upper estimate on every branch, and reversing coefficients gives the lower estimate.
* Include also the roots of the reflected polynomial obtained by conjugating coefficients, replacing \(X,Y\) by their inverses and clearing monomials.
  At \(|X|=1\) these roots include \(1/\overline\beta\).
  The square-free part of the product over \(\mathbb C(X)\) has nonzero discriminant.
  Clearing denominators and adding the finitely many exceptional zeros, the product formula for this discriminant and the upper bounds just proved separate any two distinct roots by at least \(c_0 d(x)^M\).
  Hence a branch either stays on the circle or has \(||\beta|-1|\ge c_0 d(x)^M\), after subdivision.
  Indeed two branches of the square-free polynomial agreeing at an interior point agree throughout that interval by simplicity.
* For a circle branch write \(\beta=e^{if(x)}\) with a real analytic lift.
  Its derivative is \(-X P_X/(Y P_Y)\) on the branch.
  The further derivatives are rational functions of \(X,Y\) there by differentiation.
  For any of the finitely many such rational functions used below, a numerator not divisible by \(P\) has a nonzero resultant with \(P\) over \(\mathbb C(X)\).
  The product formula for the resultant bounds each such value below by a power of \(d(x)\) after adding its finitely many exceptional points, using the upper bounds for all other factors.
  This applies to denominators as well.
  Thus, unless identically zero, \(f''\) is bounded on both sides in this sense.
  The same control applies to the second derivative of the inverse on \(|f'|\ge1\), given by \(-f''/(f')^3\).
  The zeros of \(f'\pm1\), of \(f'''\) and of the corresponding derivative of the inverse allow subdivision into finitely many intervals of fixed orientation and monotone curvature magnitude, with identically constant cases requiring no cuts.
  In using the inverse we split its input into single turns as needed.
  Only finitely many turns occur on a monotone piece, since an unbounded variation would take the same circle value infinitely often, contradicting the finite number of zeros in \(X\) of \(P(X,Y_0)\) for a generic fixed \(Y_0\).

Discard \(d(x)<e^{-\alpha t}\) at cost \(O(D e^{-\alpha t})\), with \(\alpha>0\) sufficiently small.
By the leading coefficient estimate, \(|P|\le e^{-t}\) now places \(e^{iy}\) within \(e^{-t/(2l)}\) of some root.
The separation from the circle excludes every noncircle branch by further reducing \(\alpha\).
Thus the angular distance to a circle branch is at most \(e^{-T}\) for \(T=t/(3l)\) and large \(t\).

An affine branch \(f(x)=a x+b\) necessarily has rational slope.
Otherwise the distinct monomials of \(P\) restrict to exponentials of distinct real frequencies, linearly independent on an interval by the Vandermonde determinant of their derivatives.
For rational slope, (1) on the corresponding fixed primitive pair gives an exponentially small bound.

On a curved branch take the orientation with slope at most one in modulus.
Where the inverse is needed it is Lipschitz with constant one, so the same tube estimate applies after swapping coordinates, discarding the parts within \(e^{-T}\) of the ends in the new input coordinate by the other marginal.
More explicitly, a value \(y\) within \(e^{-T}\) of \(f(x)\) either lies in that monotone image or is within \(e^{-T}\) of an endpoint, using suitable lifts.
On each of the finitely many pieces group the curvature magnitude into dyadic ranges \([w,2w]\).
There are \(O_P(1+\alpha t)\) resulting intervals by monotonicity and the power bounds.
Their input lengths have bounded sum, and \(w^{-1}\le C_P e^{M\alpha t}\).
Choose \(\alpha\) small enough that \(M\alpha t\le\eta'T/2\) as well.
Summing (7) proves (3), with constants adjusted for the finitely many subdivisions.
The integral of \(1/(t h(ct))\) at infinity converges exactly under (2) by dyadic subdivision and monotonicity.
This proves sufficiency.

### Concentration near the same integral curve

Suppose (2) fails.
On a nondegenerate closed interval \(I\) inside a slightly larger closed interval \(I'\subset(0,\pi)\) take the smooth argument
\[
 e^{if(u)}=\frac{2-e^{iu}}{2e^{iu}-1},\qquad
 f'(u)=-\frac3{5-4\cos u},\qquad
 f''(u)=\frac{12\sin u}{(5-4\cos u)^2}.
\]
In particular \(f''\) is bounded above and below by positive constants there.
For integers \(j\ge j_0\) put
\[
             T_j=2^j,\qquad d_j=e^{-T_j},\qquad
             w_j=\frac1{T_j h(2T_j)} .
\]
Take \(j_0\) large so \(\sum w_j<1/2\).
Then \(w_{j+1}\le w_j/2\) and \(\sum w_j T_j=\infty\).

Take a small absolute factor \(\epsilon_0>0\) depending on the intervals.
Keep \(u\in I\) in \(E_j\) if for every integer \(p\) and \(1\le q\le 1/d_j\)
\[
                     |p+q f'(u)|\ \ge\
                     \epsilon_0 w_j\,h(\log(4q))/q .                 \tag{8}
\]
Since \(\log(4q)\le 2T_j\) in the indicated range, the threshold is at most \(\epsilon_0/(q T_j)\).
For each \(q\) at most \(C q\) choices of \(p\) have a removed interval and each interval has length at most \(C\epsilon_0/(q^2 T_j)\) by the curvature.
The total removal is \(O(\epsilon_0)\), so we can ensure \(|E_j|\ge|I|/2\) for all \(j\).

At level \(j\) use the probability law of
\[
                     (x,y)=(u,f(u)+v)
\]
where \(u\) is uniform on \(E_j\) and \(v\) is independently uniform on \([d_j,2d_j]\).
Mix with weights \(w_j\) and put the remaining weight on Haar.
This gives a probability equivalent to Haar.
Since the modulus in (4) is at most \(6d_j\) on this level, the negative logarithm has infinite integral.

We check the densities, with implicit constants independent of \(p,q,j\).
For \(q=0\) the first marginal suffices, even after multiplication by any nonzero integer.
Otherwise change signs to take \(q>0\).
Levels with \(q d_j\ge1/10\) have bounded densities by the independent uniform translation modulo \(2\pi\).
Write \(\phi(u)=p u+q f(u)\).
When \(-p/q\notin f'(I')\), its derivative on \(I\) has absolute value at least a constant times \(|p|+q\) by the strict containment of \(I\) in the interior of \(I'\).
The number of turns is at most \(C(|p|+q)\), so the density before translation is bounded as well.

Otherwise let \(u_0\in I'\) be the critical point of \(\phi\).
Now \(q\le R\le 3q\).
Uniform curvature bounds give
\[
   \phi(u)-\phi(u_0)\asymp q(u-u_0)^2,\qquad
              |\phi'(u)|\asymp q|u-u_0| .
\]
Use the angular distance \(s\in[0,2\pi)\) measured in the positive direction from the critical value.
Before translation the roots with lifted difference \(s+2\pi k\), \(k\ge1\), contribute density at most
\(C\sum_{1\le k\le C q}(q k)^{-1/2}\le C'\)
by the change of variables on the two monotone intervals.
The roots with \(k=0\) contribute at most \(C(qs)^{-1/2}\).
For \(q d_j<1/10\), (8) applies, so this last contribution can be nonzero only if
\[
                       w_j\le C q^{3/2}\sqrt s/h(\log(4q)).         \tag{9}
\]
This follows from the upper derivative bound \(C\sqrt{qs}\) at the root.

After translation replace \(s\) by \((s-qv)\bmod 2\pi\), ignoring the null set of exact endpoints in the density calculation.
When \(s<q d_j\) the new argument stays away from zero.
When \(s>4q d_j\) it is comparable with \(s\).
By (9) and the geometric decrease, all contributing weights of this second kind have sum at most \(C q^{3/2}\sqrt{s}/h(\log(4q))\).
Multiplying by the density bound gives \(C q/h(\log(4q))\).
The remaining case \(q d_j\le s\le4q d_j\) occurs for at most one \(j\) since \(d_{j+1}=d_j^2\).
For this level (8) itself gives \(w_j/|\phi'|\le C q/h(\log(4q))\) for each of the at most two roots of the nearest lift.
All estimates are uniform in the indicated shifts before averaging.
Since \(q/h(\log(4q))\le R/h(\log R)\), this proves (1).

The pretranslation bound \(C(1+(q s)^{-1/2})\) on every critical level gives mass at most \(C' m(E)^{1/2}\) on any Borel set \(E\), by integration from zero for the decreasing singular term.
Translations and mixtures preserve this estimate.
For the optional finite list, use distinct primitive lines containing the nonzero directions on the list.
With \(F_0=d\mu/dm\), let \(F_i\) be its Haar conditional expectation on the corresponding primitive circle coordinate.
Each \(F_i\) is bounded by (1).
The conditional expectation of \(F_i\) on any other listed line is one, since two nonparallel integer coordinates send Haar to product Haar.
Hence the probability density
\[
                      1+\epsilon_1\big(F_0-1-\sum_i(F_i-1)\big)
\]
for sufficiently small \(\epsilon_1>0\) has the prescribed marginals and is bounded below by \(1/2+\epsilon_1 F_0\).
Its difference from \(\epsilon_1 F_0\) is bounded, so the two upper estimates persist and the logarithmic divergence remains.

### Projecting thin slabs

Assume (5) and induct on the number of terms in \(P\).
A single nonzero monomial is immediate by constant modulus.
Multiply by a monomial to make one term constant and choose a coordinate derivative \(\partial_j P\) that is nonzero as a polynomial.
It has fewer terms.
Put
\[
 b=(d-1-a)/d,\qquad \rho=\sqrt\delta,\qquad \theta=\delta^{b/8}.
\]
By induction the part with \(|\partial_j P|\le\theta\) already has the desired power bound.
On the rest split according to a choice \(u=\operatorname{Re}P\) or \(\operatorname{Im}P\) with \(|\partial_j u|\ge\theta/2\).

Use a grid of cubes of side comparable with \(\rho\).
For small \(\delta\), each cube meeting this part of the small-value set lies in
\[
                         |u|\le C_P\rho,\qquad
                         |\partial_j u|\ge\theta/4
\]
by bounded first and second derivatives.
The volume of this last set is \(O_P(\rho/\theta)\).
Indeed on each coordinate line a real trigonometric polynomial of bounded degree has a bounded number of monotone pieces unless constant, and on each piece integrate the absolute derivative over the given range.
A constant line has no points with the required derivative.
Fubini thus bounds the number of relevant cubes by \(C_P\rho^{1-d}/\theta\).

In each cube linearize at a point of the part under consideration.
Taylor's estimate puts that part inside a slab of radius \(C_d\rho\) and thickness \(C_P\rho^2/\theta\) with a unit normal \(\xi\).
For any integer \(Q\ge2\) there is a primitive integer vector \(n\) with
\[
             |n|\le C_d Q,\qquad |\xi\cdot n|\le C_d Q^{1-d}.
\]
Take differences of the two closest scalar products on \(\{0,\ldots,Q\}^d\), whose values lie in an interval of length \(O_d(Q)\), and divide by the common divisor.
The quotient Haar volume of the slab image is at most
\[
            C_P\rho^{d-1}\big(|\xi\cdot n|+|n|\rho/\theta\big).
\]
In fact orthogonal projection to \(n^\perp\) multiplies the \((d-1)\)-volume of a plate in \(\xi^\perp\) by \(|\xi\cdot n|/|n|\).
Thickening that plate along the normal adds at most \(C_P\rho^{d-2}\rho^2/\theta\) after projection, by slicing along the projected thickening direction.
The projected period lattice has covolume \((2\pi)^{d-1}/|n|\), by extending the primitive vector to an integer basis and taking volumes.
Reducing modulo this lattice can only decrease the volume counted with multiplicity.

Take \(Q\asymp(\theta/\rho)^{1/d}\).
Using (5) on each such projection and summing gives a bound
\[
        C_P D\,\theta^{-1}(\rho/\theta)^b
                       = C_P D\,\delta^{b(3-b)/8}.
\]
All exponents are positive, proving the induction after increasing constants for \(\delta\) away from zero.

### Operators and scope

The density comparison for positive logarithms follows by integration, and the converse uses \(f=\exp(\mathbf1_E)\).
For a matrix of generic rank \(k>0\), select one nonzero \(k\)-rowed minor.
In each sufficiency assertion the minor is nonzero almost surely and its negative logarithm is integrable.
All larger minors vanish identically, and the product of the first \(k\) singular values dominates the absolute value of the chosen minor by the exterior power norm.
This gives the claimed rank and the finite logarithmic bound for fixed matrices, the positive part being bounded.
Rank zero is immediate.

The sharp two-dimensional conclusion uses estimates whose cost varies with direction.
For noncommuting group labels there is no joint torus variable to which the slope argument applies.
Knowing the Haar law of every individual infinite-order group element does not provide the graph cover used here.

## Current assessment

[Selected decision](#decision-reviewed-directional-densities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:52 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp two-dimensional series test, simultaneous counterexamples with optional prescribed restrictions, power estimate in any dimension and matrix conclusions. |
| argument | [Argument](#argument) | Stopping cover of slopes, algebraic graph bounds, construction and density estimates, quotient projections and minor comparison. |
| support | [C1951](Yin_C_A1951_v1.md#statement) | Earlier sufficient criterion using Fourier coefficients. |
| support | [C1952](Yin_C_A1952_v1.md#statement) | Earlier changed traces preserving finite lists and power estimates on proper subgroups. |

### Decision reviewed-directional-densities

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:58 |
| status | proved |
| reason | The continued fraction cover yields a summable bound through the exceptional points. The converse construction verifies the same density restrictions in all directions at once. R2186 checks both implications and the higher-dimensional test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp two-dimensional series test, simultaneous counterexamples with optional prescribed restrictions, power estimate in any dimension and matrix conclusions. |
| argument | [Argument](#argument) | Stopping cover of slopes, algebraic graph bounds, construction and density estimates, quotient projections and minor comparison. |
| support | [C1951](Yin_C_A1951_v1.md#statement) | Earlier sufficient criterion using Fourier coefficients. |
| support | [C1952](Yin_C_A1952_v1.md#statement) | Earlier changed traces preserving finite lists and power estimates on proper subgroups. |
| review | [R2186](../audits/reviews/Yin_R_A2186_v1.md#finding) | Independent inspection of the whole statement and argument including optional Haar marginals and the cases of singular curvature. |
