---
author: Yin
---

# Polynomial bounds on the spectrum of one integral member of a scaling relation

I obtained this project deduction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The comparison for [two integral elements in C2171 v2](Yin_C_A2171_v2.md#statement) uses a square of interchanges.
Here a rectangle allows one pair of opposite denominators to have arbitrary size.
For just one denominator the [divisibility of C2186](Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) gives an integer coefficient lattice to which one can apply a bound in measure.

## Statement

Let \(G\) be torsion-free and let \(U\) denote the affiliated operators for the group von Neumann algebra in left convolution with regular trace \(\tau\).
Suppose \(P,d\) are units of \(U\), \(d\in\mathbb ZG\), and
\[
                P d=(s/t)\,d P,\qquad
                  s,t\ge1\ \text{coprime integers},\quad s\ne t .      \tag{1}
\]
Put \(K=\operatorname{spec}(d)\) in the bounded operator algebra.
For a monic complex polynomial \(f\) of positive degree \(l\) write
\[
               M_c(f)=\max_{z\in K}|f(z/c)|,\qquad
               C(K)=\inf_{f} \left(\max_{z\in K}|f(z)|\right)^{1/l}.
\]
Thus \(C(K)\) is the Chebyshev constant, and \(C(K)\le\rho(d)=\max_{K}|z|\).
Use \(\|\cdot\|\) for the operator norm and \(\|\cdot\|_{\ell^1}\) for the sum of absolute coefficients.

### Two sides

If at some \(j\ge1\) there are \(A,B,C,D\in\mathbb ZG\) with
\[
        A P^j=B,\qquad P^j C=D,\qquad
                       \operatorname{rk} A+\operatorname{rk} C>1 ,
\]
then
\[
                C(K)\ \ge\ \max(s,t)^j,\qquad
                            \|d\|>\max(s,t)^j .                      \tag{2}
\]
Consequently no such \(P\) can have these representations for arbitrarily large \(j\).
There is no bound on the sizes of \(A,B,C,D\) in this exclusion.

In particular \(P\) cannot be a finite sum of terms \(f_i g_i\) with \(f_i\in\mathbb Q(H)=\operatorname{Frac}\mathbb Q H\) for one finitely generated abelian \(H\), and each \(g_i\) commensurating \(H\).
Here \(d\) need not commensurate \(H\).

There is also a version with two varying denominators.
Replace \(d\) in (1) by an arbitrary affiliated unit \(Q\).
If \(A P^j=B,\ P^j C=D,\ L Q^m=X,\ Q^m R=Y\) with all eight letters injective integral elements, \(AL=LA\) and \(CR=RC\), then
\[
 \max(s,t)^{jm}\ \le\
    \max\{\|L\|\|B\|\|Y\|\|C\|,\ \|A\|\|X\|\|D\|\|R\|\}.             \tag{3}
\]
For example, if the data for \(P\) are available for unbounded \(j\) and those for \(Q\) for unbounded \(m\), with the indicated commutations for every pair, growth at most exponential in \(m\) of the four norms for \(Q\) is impossible.

### One side

Assume \(A P^j=B\) for an injective \(B\in\mathbb ZG\) and primitive \(A\in\mathbb ZH\) on a finitely generated abelian subgroup \(H\).
Suppose for some \(0<\delta\le1\) the inverse satisfies
\[
         \tau\mathbf1_{(u,\infty)}(|A^{-1}|)\le C_0 u^{-\delta}
                                  \quad(u>0).
\]
Then every \(f\) as above satisfies
\[
         M_{s^j}(f)\ge1,\qquad
                   M_{s^j}(f)^{1-\delta} M_{t^j}(f)^\delta\ge1 .      \tag{4}
\]
For \(\delta=1\) the second bound means \(M_{t^j}(f)\ge1\), so the Chebyshev bound in (2) holds even with just this one denominator.
More generally
\[
              C(K)\ge s^j,\qquad \|d\|>s^j,\qquad
              \rho(d)\ge (s^{1-\delta}t^\delta)^j .                  \tag{5}
\]
Thus for \(s>1\) even the left representations alone at arbitrarily large \(j\) are impossible.
For \(s=1\) they are impossible if \(j\delta\) is unbounded on them.
The corresponding right tests follow by adjoints with \(s,t\) interchanged.

One can always take \(\delta=1/w\) if an integer coordinate on \(H\) distinguishes all labels of \(A\) and their range has width \(w\ge1\).
For a monomial take \(\delta=1\).
For a cyclic \(H\) one can take \(\delta=1\) whenever all roots of \(A\) on the unit circle are simple, including when there are none.
In this cyclic case with simple or absent unit circle roots one further has
\[
                          \|d\|_{\ell^1}>\max(s,t)^j .              \tag{6}
\]
For instance, at scale \(1/64\), a left fraction for \(P\) with denominator \(1-g\) for \(g\ne1\) requires \(C(K)\ge64\) and \(\|d\|_{\ell^1}\ge65\).

## Argument

### Polynomial observations

By [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) each nonzero polynomial in \(d\) is a unit of \(U\).
Indeed the dilation uses \(P\) or \(P^{-1}\) according to its direction, and one factors the polynomial into linear terms.
Also
\[
                \tau\mathbf1_{(0,e^{-Cn}]}(|d^n|)\longrightarrow 1
                              \qquad(C>0).                           \tag{7}
\]
A resolvent exists boundedly for a small nonzero parameter, and the large end of C1988 (2) is empty for \(C>\log^+\|d\|\), so its weight at the small end is one.
In particular \(\|(d/\|d\|)^n\|_2\to0\), by boundedness and convergence in measure.

Let \(T\) be any complex linear map from complex polynomials to \(\mathbb CG\) with \(T(z^n)\in\mathbb ZG\) for \(n\ge0\), and assume \(T\) is injective.
Write \(|Z|_{\rm coeff}\) for the maximum absolute coefficient.
Then for every monic \(f\) of positive degree
\[
                     \limsup_{n\to\infty}
                    \max_{0\le r<l}|T(f^n z^r)|_{\rm coeff}^{1/n}\ \ge1 .               \tag{8}
\]
Indeed for \(0\le i\le N\) use the polynomials \(f^{\lfloor i/l\rfloor}z^{i\bmod l}\) of degree \(i\).
The matrix of coefficient rows for their images has a minor of size \(N+1\) of modulus at least one.
The monomials have such a minor by integrality and independence, and the triangular row change preserves it.
If the limsup in (8) were below one, the determinant would be at most
\[
           (N+1)!\,C_1^{N+1}\,
               \eta^{\sum_{i=0}^N\lfloor i/l\rfloor}
                         \quad\text{for some }0<\eta<1 .
\]
This tends to zero.

Consequently an estimate
\[
             |T(h)|_{\rm coeff}\le C_2\|h(d/c)\|
\]
for all polynomials \(h\) gives \(M_c(f)\ge1\) by (8), polynomial spectral mapping and the spectral radius formula applied to \(f(d/c)\).
The extra factors \(z^r\) have uniformly bounded cost for fixed \(f\).
Using \(f(z)=c^{-l}F(cz)\) for any monic \(F\) of degree \(l\) gives \(C(K)\ge c\) for \(c>0\).

### Opposite denominators

Write \(u=s^j,\ v=t^j\).
In the first case set
\[
                T(h)= B h(d/u) C = A h(d/v) D .
\]
The two expressions agree by (1).
The images of monomials are integral by coprimality since one expression has denominator \(u^n\), the other \(v^n\).
The rank inequality gives injectivity of \(T\), since a nonzero polynomial acts invertibly and \(\operatorname{rk} B=\operatorname{rk} A\).
Both displayed expressions give the coefficient estimate by bounded multiplication.
They also give
\[
        1\le |T(z^n)|_{\rm coeff}
                 \le C_3 \|d^n\|_2/\max(u,v)^n
\]
since every coefficient is bounded by the trace square norm.
Now (7) proves the strict assertion in (2).

To justify the commensurator example, for each \(g\) commensurating \(H\) and nonzero \(a\in\mathbb QH\), there is a nonzero multiple of \(a\) in \(\mathbb Q[H\cap g^{-1}Hg]\).
For instance multiplication by \(a\) on the finite free module over this smaller Laurent ring has nonzero determinant by injectivity and passage to the fraction field.
Apply its adjugate to the coordinate of the identity.
Thus a denominator in a product \(g a^{-1}\) can be replaced by one whose conjugate by \(g\) is in \(\mathbb Q H\), with a new Laurent numerator.
Distributing that numerator on the right and repeating shows that products stay finite sums of fractions on \(H\) times commensurating labels.
Indeed commensurability is transitive, so these labels form a subgroup.
One may also move denominators to the right by the inverse conjugations.
Taking common denominators on each side and clearing scalar coefficients gives the required representations of every \(P^j\), with all four entries injective.

For (3) the cleared equality is
\[
                 t^{jm} L B Y C=s^{jm} A X D R .
\]
In fact multiply \(t^{jm} B Q^m C=s^{jm} A Q^m D\) on the left by \(L\) and on the right by \(R\).
The indicated commutations suffice.
Both unscaled products are nonzero integral elements, divisible respectively by \(s^{jm}\) and \(t^{jm}\).
The operator norm dominates every absolute coefficient, proving the bound.
For the growth assertion take \(j\) fixed so large that \(\max(s,t)^j\) exceeds the exponential base for the products of the two norms involving \(m\) on each side, then let \(m\) increase.

### A single denominator

Now
\[
                   T(h)=B h(d/u)=A h(d/v) A^{-1} B .
\]
The map is injective, and its monomial images are integral by [C2186 (5)](Yin_C_A2186_v1.md#applying-the-test) applied to \(P^j\).
The first expression gives \(M_u(f)\ge1\), \(C(K)\ge u\) and \(\|d\|>u\) as before.

Put \(a_h=\|h(d/v)\|,\ b_h=\|h(d/u)\|\).
For nonzero \(h\) both are positive.
The trace of the spectral projection of \(|T(h)|\) above \(x>0\) is at most
\[
                     \min(1,C_4(a_h/x)^\delta)
\]
and vanishes above \(\|B\| b_h\).
Indeed truncate \(A^{-1}\) in the second expression at \(x/(\|A\|\|B\|a_h)\).
The bounded part gives norm at most \(x\) and the remaining product has rank at most the tail trace at that cutoff.
Intersecting its kernel with the upper spectral space gives the estimate.

Every coefficient is bounded by \(\tau|T(h)|\) by testing against a group unitary.
Integrate the tail to get
\[
            |T(h)|_{\rm coeff}\le
            \begin{cases}
              C_5 a_h^\delta b_h^{1-\delta},&\delta<1,\\
              C_5 a_h\big(1+\log^+(b_h/a_h)\big),&\delta=1 .
            \end{cases}                                             \tag{9}
\]
For \(h=f^n z^r\) the first bound and (8) give (4) by the spectral radius formula.
For \(\delta=1\) bound the second expression by \(C_\epsilon (a_h+a_h^{1-\epsilon}b_h^\epsilon)\) for \(0<\epsilon<1\).
If \(M_v(f)<1\), both terms have \(n\)-th root limsup strictly less than one for sufficiently small \(\epsilon>0\), contradicting (8).
Taking \(f=z\) gives the remaining assertion of (5).
Adjunction replaces \(d\) by \(d^*\) with conjugate spectrum and gives the claimed right version.

For the coordinate bound use a primitive coordinate, dividing out any common divisor of its values on \(H\), which can only improve the exponent.
Complete it by complementary coordinates.
At each value of the other phases, \(A\) is a Laurent monomial times a polynomial of degree at most \(w\) in one phase with leading coefficient of modulus at least one.
Indeed the extremal label is unique.
At modulus below \(x<1\) the phase is within \(x^{1/w}\) of one of the roots.
The fraction of the circle within this distance of any point is \(O(x^{1/w})\).
Integration over the other phases gives the required tail by Fourier transformation.
A coordinate distinguishing all labels exists by avoidance of finitely many proper hyperplanes.
For a cyclic group the same estimate with exponent one follows locally at every simple unit circle root, with positive minimum away from those neighborhoods.

### Strictness at the coefficient sum

Let \(H=\langle g\rangle\) be infinite cyclic.
We need a coefficient rule only for finite sums of fractions on cyclic cosets that happen to be polynomials.
On one infinite cyclic group assign to a rational function of the generating letter the following doubly infinite sequence of coefficients.

* On the part with no poles on the circle, take the ordinary Fourier coefficients on the circle.
* On the principal parts at circle poles take the mean of the two Laurent expansions from inside and outside the circle, coefficient by coefficient.

Equivalently take the mean of the expansions on the two open annuli immediately adjacent to the circle, chosen narrow enough to avoid all other poles.
These prescriptions agree by partial fractions.
The operation is linear, respects multiplication by monomials, and commutes with the substitutions \(z\mapsto z^a\) for nonzero integers \(a\).
Indeed the two annuli are preserved in order or interchanged upon narrowing them, and substitution in each Laurent expansion inserts coefficients at the multiplied indices.
Thus it is well defined on cyclic groups independently of the generator, agrees under inclusions, and also respects translations when assigning a function on a cyclic coset.
On a singleton keep the coefficient.
By the transfer assertion of [C2186](Yin_C_A2186_v1.md#reduction-on-abelian-cosets), this rule gives the actual polynomial coefficients on adding such terms whenever their sum is polynomial.
For the present rational terms one can first multiply the relation by a common scalar so all terms are integral at a chosen prime.
Transfers on intersections use only cyclic or trivial groups, and each transfer cancels coefficientwise under this rule.

For \(A^{-1}\) its sequence is bounded by a fixed constant.
The part regular on the circle has bounded Fourier coefficients and the two geometric expansions at every simple circle pole have bounded coefficients.
Apply the rule to \(v^n T(z^n)=A d^n A^{-1}B\).
For a label \(x\) and fixed labels \(a,b\) of \(A,B\), respectively, the contributing labels of \(d^n\) lie in \(a^{-1}x b^{-1}H\).
Writing \(D_0=\|d\|_{\ell^1}\) and \(\mu(y)=|d_y|/D_0\) gives
\[
          v^n\le v^n |T(z^n)|_{\rm coeff}
                 \le C_6 D_0^n\,\sup_{x\in G}\mu^{*n}(xH).            \tag{10}
\]
Here the absolute coefficients of \(d^n\) are dominated by \(D_0^n\mu^{*n}\).

We show that the supremum tends to zero.
Otherwise the probability vectors \(\xi_n=\mu^{*n}\delta_H\) on the space of left cosets have a subsequence with a coordinate at least \(\eta>0\).
Their square norms are nonincreasing by convexity.
For fixed \(m\), put \(S=\operatorname{supp}\mu\).
Expanding
\[
        \|\xi_n\|_2^2-\|\xi_{n+m}\|_2^2
             =\tfrac12\sum_{y,z\in S^m}\mu^{*m}(y)\mu^{*m}(z)
                                      \|y\xi_n-z\xi_n\|_2^2
\]
shows that \(\xi_n\) is asymptotically invariant in square norm under every element of
\[
                       N=\langle y^{-1}z:y,z\in S^m,\ m\ge1\rangle .
\]
For any finitely generated subgroup \(J\le N\) use the finitely many elements in its word ball of integer radius \(R>2/\eta\).
At a large index in the subsequence all their translates of the heavy coordinate have mass at least \(\eta/2\).
Consequently at most \(2/\eta\) distinct cosets occur.
The entire \(J\)-orbit of that coordinate is finite, since an orbit extending beyond the ball would already contain a path of \(R+1\) different vertices there.
Thus \(J\) has a finite-index subgroup contained in a conjugate of \(H\).

Such a torsion-free \(J\) is abelian.
Indeed if infinite it has a normal cyclic subgroup of finite index by taking the finite intersection of conjugates.
Conjugation on it cannot invert a generator, since each nonidentity conjugator has a nonzero power inside this subgroup and commutes with that power.
For a central cyclic subgroup of index \(k\), choose coset representatives \(r_i\) and write
\(x r_i=r_{\pi_x(i)} h_i(x)\) with \(h_i(x)\) in the cyclic subgroup.
Then \(x\mapsto\prod_i h_i(x)\) is a homomorphism, equal to the \(k\)-th power map on the subgroup.
Its kernel is trivial by taking powers into the subgroup and using torsion-freeness.
The finite case is trivial.
Hence \(N\) is abelian.

Fix \(w\in S\).
We have \(w^{-1}Nw\subset N\) by appending \(w\) to both words, and \(S\subset wN\).
Thus the increasing union \(\bigcup_{n\ge0} w^n N w^{-n}\) is abelian and normal in \(\langle S\rangle\), with cyclic quotient.
For infinite quotient this group is locally indicable, since any finitely generated subgroup with trivial image is torsion-free abelian.
For finite quotient the group is virtually locally indicable.
By [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), \(d\) has finite logarithmic integral there and hence in \(G\) by coset decomposition.
This contradicts [C1328 (3)](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses), applied to (1) with the appropriate order of the operators.
This proves decay of the supremum, so (10) gives \(v<D_0\).
Together with (5) this proves (6).
For the trivial subgroup the denominator is a scalar, so both sides are available and (2) already suffices.

## Current assessment

[Selected decision](#decision-reviewed-spectral-rectangles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:18 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided observations of powers, the rectangle with two fractions, one-sided Chebyshev and radius bounds and strictness for cyclic denominators. |
| argument | [Argument](#argument) | Lattice minors, estimates in measure, opposite denominators, Laurent coefficients on cyclic cosets and the probability estimate. |
| dependency | [C2186](Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Integrality of every monomial observation in (5) there and compatibility of cyclic coefficient transfers. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | No nonzero eigenvalues and the two limits for the powers with a resolvent in the logarithmic ring. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant class on virtually locally indicable groups. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Divergence of the absolute logarithm of both members. |
| support | [C2171 v2](Yin_C_A2171_v2.md#decision-reviewed-automorphism-cofactor) | Comparison for integral members invertible in the affiliated algebra. |

### Decision reviewed-spectral-rectangles

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:22 |
| status | proved |
| reason | The integer minor survives the monic change of basis, and the bound in measure gives the endpoint exponent by interpolation. The cyclic estimate needs only a finite orbit for each finitely generated subgroup separately. I accept the reviewed bounds with the stated hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided observations of powers, the rectangle with two fractions, one-sided Chebyshev and radius bounds and strictness for cyclic denominators. |
| argument | [Argument](#argument) | Lattice minors, estimates in measure, opposite denominators, Laurent coefficients on cyclic cosets and the probability estimate. |
| dependency | [C2186](Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Integrality of every monomial observation in (5) there and compatibility of cyclic coefficient transfers. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | No nonzero eigenvalues and the two limits for the powers with a resolvent in the logarithmic ring. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant class on virtually locally indicable groups. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Divergence of the absolute logarithm of both members. |
| support | [C2171 v2](Yin_C_A2171_v2.md#decision-reviewed-automorphism-cofactor) | Comparison for integral members invertible in the affiliated algebra. |
| review | [R2152](../audits/reviews/Yin_R_A2152_v1.md#finding) | Independent inspection of both clearing tests, the spectral inequalities, strictness for cyclic denominators and all cited inputs at their uses. |
