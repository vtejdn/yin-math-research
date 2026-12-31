---
author: Yin
---

# Comparing the spectral columns on an entire subgroup while the orbit sum diverges

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I test which right translations must be used in the reduction to one orbit in C2629.
A strategy delegate observed that a permutation on the original labels preserves the auxiliary actions.
I use a single scalar word from C2636 to keep inversion as well, and obtain operator norm comparison on an entire subgroup, uniform even over all spectral cuts.
The resulting integer operators on the torsion-free set of labels need not commute with the full right action.

## Statement

### Operators and labels

Use the positive scalar \(P_p\) and groups of C2636, denoting the groups here by \(G_p\) to reserve the letter \(H\).
Use the limit and all sufficiently large odd primes.
Take \(A=P_p\) in C2629, with \(K=2\) and
\[
  H_p=G_p\times\langle w\rangle\times\langle v\rangle,\qquad
  \Gamma_p=H_p* F_6,\qquad
  \Lambda=\langle w,v\rangle*F_6,\qquad
  g=s_{11}^{-1} w s_{11}\in\Lambda .
\]
The two cyclic factors are infinite and commute with one another.
The free letters are \(s_{ji}\) for \(1\le j\le2,\ 1\le i\le3\).
Let \(M_p=Z_p^*Z_p\) be the integral matrix in C2629, acting by left convolution on \(\ell^2(\Gamma_p)^2\).
Use \(p=\infty\) for the limit.
The absolute coefficient sum \(N=\|P_p\|_{\ell^1}\) and hence \(L=36K^2(N+K)^2\) of C2629 are common after omitting finitely many primes.
All spectra of \(M_p\) lie in \([0,L]\).

There are pointed bijections \(\Phi_p:\Gamma_p\to\Gamma_\infty\) which preserve inversion and the exponent of \(w\), and commute with both left and right multiplication by \(\Lambda\).
Use the induced unitary permutations in each coordinate to carry \(M_p\) to \(\widehat M_p\) on the single torsion-free group \(\Gamma_\infty\).

These operators are positive, injective, have integer entries, absolute row and column sums at most \(L\), and commute with every right translation by \(\Lambda\).

There are constants \(c,\beta,C>0\), independent of \(p\), with the following conclusions.
Write \(m_p=\lfloor cp\rfloor\).
In a reduced word over \(H_\infty*F_6\), measure each \(H_\infty\)-syllable by the word length of just its \(G_\infty\) component in the marked pair.
Let \(D_p\) be the set of words with each such length at most \(m_p\).
There is no bound on their number of syllables.

### Exact and uniform comparisons

1. For every polynomial \(f\) of degree at most \(m_p\),
   \[
        (f(\widehat M_p)-f(M_\infty))\xi=0                            \tag{1}
   \]
   on all vectors supported on \(D_p\).
   The same holds on the entire space supported on \(H_\infty a\) for each \(a\in\Lambda\), with no length constraint there.
   In particular the matrix columns at the identity agree for this degree range.
2. For every real function \(f\) on \([0,L]\) of total variation at most one,
   \[
         \|(f(\widehat M_p)-f(M_\infty))\xi\|_2
                                      \le C p^{-\beta}\|\xi\|_2       \tag{2}
   \]
   on the **whole** subspace supported on \(H_\infty a\), uniformly in \(a\in\Lambda\).
   It holds also on each single input site in \(D_p\), in both matrix coordinates together.
   This includes either endpoint convention for every spectral cut.
   In particular on \(\ell^2(H_\infty)^2\) the commutator of \(f(\widehat M_p)\) with any right translation by **any** \(h\in H_\infty\) has norm at most \(2Cp^{-\beta}\) as a map into the full space.
   For each fixed vector, convergence to zero of the difference in (2) is uniform in \(f\), without a specified rate in general.

3. For every bounded real Borel function \(f\), and every \(x\in\Gamma_\infty\), the columns at the identity of \(T=f(\widehat M_p)\) satisfy
   \[
                   T_{(i,x),(j,1)}
                            =\overline{T_{(j,x^{-1}),(i,1)}}.          \tag{3}
   \]
   No degree or variation restriction occurs in (3).

### Failure for the orbit sum

Use the columns in C2629 (9), now formed by applying the same polynomials to the indicated unit input at the identity, and take \(S_n\) in C2629 (2) using the right orbit of \(g\).
For each finite stage
\[
            \sup_n S_n(\widehat M_p)=\infty,
            \qquad
            \sup_n S_n(M_\infty)<\infty,                              \tag{4}
\]
over even \(n\ge4\).
The relabelling even preserves the signed coefficients at each frequency on each orbit, up to a permutation of the orbits using representatives of \(w\)-exponent zero.
Thus the failure remains after any deterministic test of these coefficient lists invariant under such permutations that is known to preserve boundedness in both directions for the original convolutions.
In particular \(\widehat M_p\) is **not** a left convolution over \(\Gamma_\infty\).
The claim does not give a torsion-free counterexample.

## Argument

### Length of the marking comparison

The groups \(G_p\) in the construction of C2636 agree with \(G_\infty\) in word tests through length \(\lfloor c_0p\rfloor\) for some \(c_0>0\).
Here and below finitely many small primes may be omitted.
For the six input marks of C2179 take \(N=p\) there and use its test through length \(l\) when \(p>2l+2\).
For the additional \(J_p\) factors, pushing the letters \(s\) of C2636 to one side in a word of length \(l\) replaces each \(g\) by some \(\alpha^j(g)\), \(|j|\le l\), and similarly for inverses.

Before reducing indices modulo \(p\), each \(\alpha^j(g)\) is a lamp product times \(g\) with lamp indices in \([-l,l]\).
Indeed \(\alpha\) shifts lamp indices by \(-1\) and inserts \(e_0\) at \(g\), and its inverse shifts them by one and inserts \(e_1^{-1}\).
Inverses of the resulting words change the range by at most one more.
Moving all \(g\)-powers to the right shifts indices by at most \(l\) more.
The final rotation exponent has modulus at most \(l\).
For \(p>4l+4\) there is neither an index collision nor a nonzero constant lamp vector supported on the used sites.
Hence the tests agree in the extension.
In a direct product it suffices to check each projection.
The two successive shift constructions in C2636 only use coordinate words of length at most \(l\) to test a word of length \(l\), since a single letter contributes at most one input letter in each coordinate of either construction.
This proves the assertion.

Reduced-word testing for the direct products \(H_p\) and then the free products \(\Gamma_p\) also preserves agreement on any fixed smaller linear scale, since reductions only combine syllables of total length at most the initial length.
For marked balls of radius \(r=\lfloor c_0p/4\rfloor\) in \(G_p,G_\infty\), the map sending each word to the same word is therefore a well-defined bijection and respects inversion.
It extends to a pointed inversion-preserving bijection on the full groups.
Indeed the complements each consist of countably infinitely many pairs of distinct inverses, by absence of elements of order two and infinitude.
Apply this bijection on the original group coordinate of each \(H_p\)-syllable, leaving the two cyclic exponents and all free syllables untouched.
This gives \(\Phi_p\).
Inversion reverses the order of syllables and inverts each, so it is preserved.
Multiplication by any generator of \(\Lambda\) at either end changes only a free syllable or a cyclic exponent, with exactly the same identity tests on the end syllable.
This proves both intertwining properties and preservation of the \(w\)-exponent.

Positivity and injectivity follow from C2601 and unitary transport.
There is one finite formal word list for \(M_p\), since \(P_p\) uses a fixed polynomial and the construction of \(Z\) at \(K=2\) is fixed.
Thus collection is the same at all sufficiently late stages.
The bound \(L\) on the coefficient sum in C2629 gives the asserted row and column bounds, preserved by permutation.
The left convolution property before transport, selfadjointness of the real functional calculus and the inversion property prove (3).

### Acting by a polynomial

Each term of \(M_p\) has form \(s_{ji}^{-1}h s_{j'i'}\) for \(h\in H_p\), with the original component of length at most a fixed \(l_0\ge1\).
Choose \(c\) small enough that \((2l_0+2)m_p\le r\).
A product of at most \(2m_p\) such terms uses at most \(2l_0m_p\) original letters.
Applied on the left to a label in \(D_p\) or its preimage, all operations agree under \(\Phi_p\).
Indeed reducing a product of two reduced words cancels whole syllables at their junction, with at most one final merging of two syllables.
All affected original group coordinates use at most \(2l_0m_p+m_p\) letters, inside the identified balls.
Unchanged syllables match by definition.

For an arbitrary original input label in \(H_p\) there is a stronger observation.
A reduced nonidentity product of the above terms ends in the free factor.
For if a nontrivial \(H_p\)-syllable survives, the total exponent of the free letters to its right is one, assigning every free generator degree one.
This is so before reduction for every occurrence of \(h\) and remains so for surviving syllables, since removing a trivial segment removes degree zero and merging adjacent \(H_p\)-syllables preserves the right degree.
If none survives the product is a free word.
Thus there is never a multiplication involving the original input coordinate on the right, except the trivial action of the identity.
This proves (1), even through degree \(2m_p\), also on all \(H_\infty a\) by the exact right \(\Lambda\)-action.

### A power estimate on intervals at the limit

Write \(\mu_p\) for the probability law of \(M_p\) with the summed regular trace divided by \(K\).
On all matrix inputs supported on \(H_p\), the compression of \(f(M_p)\) is
\(\int f\,d\mu_p\) times the identity, by C2628 v2 for continuous \(f\), and hence for bounded Borel \(f\) by uniqueness of the spectral measures and polarization.
The assertion also holds on all translates by a common right multiplier.
It passes to the transported operator on \(H_\infty a\) for \(a\in\Lambda\), and in particular on a single site anywhere since the transport preserves sites.
Thus every unit vector in the subspaces of part 2 has scalar spectral measures \(\mu_p,\mu_\infty\) for the two operators.
By (1) these probability measures have equal moments through order \(2m_p\).

Here we need only a power bound for the limit.
Let \(0<\alpha\le1\) be an exponent in C2636 (1).
The normalized spectral law of the limit coefficient matrix \(D\) in C2629 is the product distribution of \(|1-w|^2\) and \(|P_\infty\oplus I|^2\), with independent circle coordinate.
This follows by removing the unitary conjugation by \(U\).
Consequently
\(\mu_D([0,t])\le C_1t^{\alpha/4}\) for \(0<t\le1\), by requiring at least one of the two unsquared factors to be at most \(t^{1/4}\).
For \(u>0\) put \(s=\int u/(t+u)\,d\mu_D(t)\).
Split at \(\sqrt u\) for \(u\le1\) and use \(s\le1\) otherwise to obtain \(s\le C_2u^{\alpha/8}\).
By (7) of C2628 v2 on the positive real axis,
\[
           b=\frac{9Kus}{2+s},\qquad
           s=\int\frac{b}{t+b}\,d\mu_\infty(t),
\]
with \(b\) running through all positive values.

As \(u\le b/(3Ks)\), we get
\[
              \mu_\infty([0,b])\le2s\le C_3 b^{\alpha/(8+\alpha)}.
\]
At radius \(0<y\le1\) and center \(x\ge\sqrt y\), the transform inequality C2629 (4) instead gives
\[
    \mu_\infty([x-y,x+y])
       \le 2y\left|\int (t-x+iy)^{-1}\,d\mu_\infty(t)\right|
       \le 8y/x .
\]
Indeed the negative imaginary part of the integrand is at least \(1/(2y)\) on that interval.
For \(x<\sqrt y\) use the bound at zero through \(2\sqrt y\).
With \(\eta=\alpha/(16+2\alpha)\) we have for all centers
\[
                      \mu_\infty([x-y,x+y])\le C_4 y^\eta .            \tag{5}
\]

### Uniformity at the cuts

Take \(m=m_p\ge1\) and \(y=m^{-1/4}\).
At any real threshold \(x\), bound the indicator of the lower half-line, open or closed, by two continuous ramps.
The lower ramp descends linearly from one to zero between \(x-y\) and \(x\), the upper between \(x\) and \(x+y\).
A function \(r\) on \([0,L]\) of Lipschitz constant \(1/y\) is approximated by the degree at most \(m\) polynomial
\[
       B_m r(t)=\sum_{j=0}^m r(Lj/m)\binom mj (t/L)^j(1-t/L)^{m-j}
\]
with uniform error at most \(L/(2y\sqrt m)\).
Indeed the argument \(Lj/m\) in this binomial average has mean \(t\) and variance at most \(L^2/(4m)\).
Equality of moments and (5) now show that the half-line masses differ by at most
\[
                        C_5(y^\eta+1/(y\sqrt m)).
\]
For example, bound the mass for \(\mu_p\) by integrating the upper ramp, transfer that integral using the polynomial, and compare with the \(\mu_\infty\) mass by (5).
Use the lower ramp for the reverse bound.

By subtraction, the \(\mu_p\)-mass of \([x-y,x+y]\) is \(O(m^{-\eta/4})\), uniformly in \(x\).
Approximate the cut indicator by the polynomial for the upper ramp.
Its squared error in either measure is \(O(m^{-\eta/4})\), by the mass bound and the uniform polynomial estimate.
On any unit input covered by part 2 the error in Hilbert norm is therefore \(O(m^{-\eta/8})\) for each operator.
The polynomial actions agree by (1).
This proves (2) for the indicators with \(\beta=\eta/8\), since \(m_p\) grows linearly in \(p\).

For a general real function of total variation at most one, subtract its initial value.
The positive and negative variations are increasing functions whose total increments sum to at most one.
Indeed they are half the sum and half the difference of the variation accumulated since the initial point and the change in function value.
Each is the integral of indicators of upper half-lines by its level sets, allowing either endpoint convention.
Thus the same bound follows by integration, since constants cancel and a complementary cut has the same difference norm.
Equivalently one may first use finite level steps and then take uniform limits.
This proves the operator estimate on each stated subspace.
The commutator bound follows by applying (2) before and after the right translation, since \(M_\infty\) commutes with it and the translated input stays over \(H_\infty\).
Finally all fixed finite supports lie in \(D_p\) eventually.
Use the triangle inequality there over their finitely many sites, and then density and the common norm bound two on differences after subtracting the constant.
This proves the asserted strong convergence uniform in \(f\).

### Why the orbit still sees the loss

Every integral polynomial column at the identity in C2629 (9) is carried by the permutation to the same polynomial column for \(\widehat M_p\).
For \(n\) unrestricted the degree need not be within (1).
The equality here follows from unitary transport, with the same \(L\) and thus the same rounded polynomial at all stages.
As \(\Phi_p\) preserves the exponent of \(w\) and intertwines right multiplication by \(g\), matching representatives of exponent zero preserves each labelled Fourier series, frequency by frequency.
It preserves the weighted sum exactly.
By C2636 (1) and the equivalence in C2629, the sum is unbounded on each original \(M_p\) and bounded on \(M_\infty\), proving (4).
This also proves the stated transfer for tests invariant under permutation of the orbits.

If \(\widehat M_p\) commuted with every right multiplication, (1) for the first power on the identity columns would force \(\widehat M_p=M_\infty\), since right translates of the identity columns determine the operator.
This contradicts (4).
Thus preserving (3), the exact auxiliary translations and even the uniform estimates on the full subgroup inputs does not impose the missing right action on the rest of the group.
It is this stronger condition that still has to enter a bound for genuine torsion-free convolutions.

## Current assessment

[Selected decision](#decision-reviewed-orbit-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inversion, auxiliary translations, agreement for polynomial inputs, full subgroup norm convergence at a power rate for all unit-variation functions and failure of the cyclic boundedness test. |
| argument | [Argument](#argument) | Linear-scale comparison of labels, normal forms, the subgroup law and power estimate, polynomial transfer at cuts, and the precise missing right action. |
| dependency | [C2636](Yin_C_A2636_v1.md#decision-reviewed-prime-scalars) | Scalar on odd stages, construction of the marked groups and limit, injectivity, convergence and lower and upper tails. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Length of the comparison on the original six marks. |
| dependency | [C2629](Yin_C_A2629_v1.md#decision-reviewed-cyclic-window) | Common integral matrices and polynomials, orbit evidence, the complex transform bound and the boundedness equivalence. |
| dependency | [C2628 v2](Yin_C_A2628_v2.md#decision-reviewed-exceptional-orbit) | Constant diagonal and compression to all types on H, real parameter relation and (7). |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | Construction and injectivity of the integral Gram matrix. |

### Decision reviewed-orbit-transport

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:30 |
| status | proved |
| reason | Matching inversion pairs preserves the auxiliary actions and the entire list of coefficients along every chosen orbit. The isolated review confirmed uniform norm comparison on subgroup inputs and the failure of boundedness at each prime, including why the transported operator cannot commute with every right translation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inversion, auxiliary translations, agreement for polynomial inputs, full subgroup norm convergence at a power rate for all unit-variation functions and failure of the cyclic boundedness test. |
| argument | [Argument](#argument) | Linear-scale comparison of labels, normal forms, the subgroup law and power estimate, polynomial transfer at cuts, and the precise missing right action. |
| dependency | [C2636](Yin_C_A2636_v1.md#decision-reviewed-prime-scalars) | Scalar on odd stages, construction of the marked groups and limit, injectivity, convergence and lower and upper tails. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Length of the comparison on the original six marks. |
| dependency | [C2629](Yin_C_A2629_v1.md#decision-reviewed-cyclic-window) | Common integral matrices and polynomials, orbit evidence, the complex transform bound and the boundedness equivalence. |
| dependency | [C2628 v2](Yin_C_A2628_v2.md#decision-reviewed-exceptional-orbit) | Constant diagonal and compression to all types on H, real parameter relation and (7). |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | Construction and injectivity of the integral Gram matrix. |
| review | [R2620](../audits/reviews/Yin_R_A2620_v1.md#finding) | Full statement and argument, marked length, normal forms, the subgroup law, uniform spectral comparisons and the failure for the orbit sum. |
