---
author: Yin
---

# Positive traces of unitary powers that decrease under divisibility

I obtained this project deduction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route), [S3](../strategies/Yin_S_A0003.md#route) and [S10](../strategies/Yin_S_A0010.md#route).
It concerns the torsion-free bounds of [A0006](../tasks/Yin_T_A0006_v2.md#contract), integer rank in [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract), the deletion question in [A0003](../tasks/Yin_T_A0003_v3.md#contract) and the domain question in [A0002](../tasks/Yin_T_A0002_v2.md#contract).
[C1863](Yin_C_A1863_v1.md#statement) compares traces of powers with small singular values via a positive resolvent.
Here four circle variables in an iteration of the [commutator of C2206](Yin_C_A2206_v1.md#turning-one-conjugation-into-a-scalar-phase) give positivity and order at individual powers.
The unitary and all its powers have finite support.

## Statement

### A single sequence

Let \(G\) be any discrete group and \(A\in M_k(\mathbb ZG)\), \(k\ge1\), with at most three signed terms per row and per column, counting multiplicity.
Use the group trace \(\mathrm t\) summed over matrix diagonals.
Let \(\nu(A)\) be the dimension of the kernel, \(\mathcal P\) the [omitted-zero logarithmic integral](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) and \(B=A/4\).

The [explicit construction](#four-conjugations) gives a unitary
\[
            U\in M_{128k}(\mathbb Q[G\times\mathbb Z^4]),
            \qquad 4096 U\in M_{128k}(\mathbb Z[G\times\mathbb Z^4]).
\]
Write \(T_l=\mathrm t(U^l)\) for \(l\ge1\) and \(D=32\nu(A)\).
Then
\[
 \boxed{\quad T_l>T_{ml}>D\quad(m\ge2),\qquad
                  \lim_{l\to\infty}T_l=D=\nu(I-U).\quad}              \tag{1}
\]
All \(T_l\) are rational with \(4096^l T_l\) integral.
In fact the constant term in the four new variables of \(\operatorname{Re}(U^l)\) decreases in the positive operator order on passing to a multiple of \(l\).

For every \(\eta>0\) the sums on powers of two satisfy
\[
  \sum_{j\ge0}(1+j)^{\eta-1}(T_{2^j}-D)
       \asymp_\eta k+
       \int_{(0,1]}|\log s|^\eta\,d\mu_{|B|}(s),                      \tag{2}
\]
where \(\mu\) uses \(\mathrm t\).
The constants depend only on \(\eta\) and are effective for \(\eta=1\).
There is also an exact series with nonnegative terms,
\[
  \sum_{l\ge1}\frac{T_l-D}{l}
    =-\mathcal P(I-U)
    =-32\mathcal P(B)+48(8k-2\nu(A))\log 2.                           \tag{3}
\]
All comparisons allow infinity.

### Tests without subtracting an unknown limit

For the displayed construction set \(a_j=T_{2^j}\).
Consider the following condition, involving just the positive rational traces.
\[
     \left(\exists j\ge0\quad a_j<1\right)
           \ \Longrightarrow\ \lim_{j\to\infty} a_j=0.               \tag{4}
\]
Use all sparse inputs on the indicated groups.
In each row (4) is equivalent to the assertion on the left.

| Assertion | Groups for \(A\) |
| --- | --- |
| Complex integer rank on finitely presented torsion-free groups | The universal finitely presented torsion-free group of [C2174](Yin_C_A2174_v1.md#two-scopes) |
| Complex integer rank on all torsion-free groups, equivalently universal complete deletion | All finitely generated torsion-free groups |
| A0002 | All finitely generated torsion-free amenable groups |

In the first row, under failure, a single orbit of inputs varying just one conjugate in \(A\) gives limits dense in a nontrivial interval starting at zero.
Along that orbit the set of indices at which \(\sum_j a_j<\infty\) is contained in the set of indices with limit zero.
The latter set is \(\Pi^0_2\)-complete, whereas each individual \(a_j\) is uniformly computable in \(0'\) on the orbit.

For **all torsion-free groups** or **all finitely presented torsion-free groups**, use all sparse inputs in the chosen class.
Replace the conclusion of (4) by
\[
                              \sum_{j\ge0}a_j<\infty.                 \tag{5}
\]
This test is equivalent to individual finiteness of the integral in A0006 in that class.
A bound for the sum just in terms of \(k\), on inputs satisfying the antecedent, is equivalent to the uniform integral lower bound at fixed size and bounded coefficient sum.
This equivalence preserves effectiveness.
There is no assertion here that (4) implies (5), even though the same four circle variables work for all the tests.

## Argument

### Four conjugations

Take the projections \(p,q\) of size \(N=8k\) from the [two slot partitions of C2206](Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates).
Put \(X=p+q-I\).
The [two-dimensional calculation](Yin_C_A2206_v1.md#the-two-dimensional-calculation) there gives
\[
                 \mu_{|X|}=2\mu_{|B|}+(N-2k)\delta_1.                 \tag{6}
\]
In particular \(\nu(X)=2\nu(A)\).
Take \(z_i\) to be the four coordinate generators of \(\mathbb Z^4\).
Start with the selfadjoint involution
\[
          R_1=\begin{pmatrix}p-q&X\\X&p-q\end{pmatrix}
\]
obtained by the Walsh conjugation in C2206 before adjoining \(h\).
For \(1\le i\le4\) put \(Z_i=\operatorname{diag}(I,z_i I)\) in equal halves of the size of \(R_i\).
Let \(R_i'=Z_i R_i Z_i^*\).
For \(i<4\) take
\[
               R_{i+1}=\frac12
                   \begin{pmatrix}
                    R_i+R_i'&R_i-R_i'\\
                    R_i-R_i'&R_i+R_i'
                   \end{pmatrix},
               \qquad U=R_4 R_4' .
\]
Each step conjugates the direct sum of two selfadjoint involutions by the order-two Walsh matrix.
This proves unitarity, the size and the denominator bound, since \(8R_1\) is integral.

View each \(z_i\) as an independent Haar phase by the product trace.
Write \(b_i=|1-z_i|/2\) and \(b=\prod_{i=1}^4 b_i\).
If \(Y_i\) is the upper right block of \(R_i\), then \(Y_1=X\) and \(Y_{i+1}=(R_i-R_i')/2\) are selfadjoint.
The square of \((R_i-R_i')/2\) is two copies of \(b_i^2 Y_i^2\).
Consequently
\[
         I-\operatorname{Re}U=(R_4-R_4')^2/2=2b^2 I_{16}\otimes X^2 .
                                                                        \tag{7}
\]
The trace of \(U^l\) is real since conjugation by \(R_4\) sends \(U\) to \(U^*\).
By the scalar identity for \(\cos(l\theta)\) as a polynomial of \(\cos\theta\), the constant term of \(\operatorname{Re}(U^l)\) equals \(I_{16}\otimes K_l(|X|)\), where
\[
                       K_l(s)=\mathbb E\cos(2l\arcsin(sb)),
                       \qquad 0\le s\le1 .                             \tag{8}
\]
Also \(|I-U|\) is sixteen copies of \(2b|X|\).
Each \(\log b_i\) has Haar integral \(-\log2\) by [the circle integral in C2206](Yin_C_A2206_v1.md#turning-one-conjugation-into-a-scalar-phase).
This gives the nullity and the final equality of (3) by (6), since \(b>0\) almost surely.

### A product of two uniforms inside the four phases

For \(s>0\) the estimates we need are
\[
           0<K_{ml}(s)<K_l(s)
           \asymp\frac{1+\log^2(1+ls)}{1+ls}\qquad(m\ge2).             \tag{9}
\]
The two-sided comparison uses absolute constants.

Each \(b_i\) has density \(2/(\pi\sqrt{1-x^2})\) on \(0<x<1\).
By the product density formula, \(b_1 b_2\) has density
\[
  f(v)=\frac4{\pi^2}\int_v^1\frac{dx}{\sqrt{1-x^2}\sqrt{x^2-v^2}}
       =\frac2{\pi^2}\int_0^1
         \frac{dt}{\sqrt{t(1-t)}\sqrt{v^2+(1-v^2)t}}.
\]
Use \(x^2=v^2+(1-v^2)t\) for the second equality.
This density decreases, so \(b_1 b_2\) has the law of \(C V\) with \(V\) uniform on \((0,1)\) independent of \(C\).
Indeed give \(C\) mass \(f(1-)=2/\pi\) at one and density
\[
       -v f'(v)=\frac{2v^2}{\pi^2}\int_0^1
         \frac{\sqrt{1-t}\,dt}{\sqrt t\, (v^2+(1-v^2)t)^{3/2}}
\]
elsewhere on \((0,1)\).
Differentiation is local at positive \(v\).
Mixing the uniform densities on \((0,C)\) gives \(f\) by integration, so the weights sum to one.
The displayed density of \(C\) is bounded above and below by positive absolute constants.
For the upper bound use \(v^2+(1-v^2)t\ge(v^2+t)/2\) and substitute \(t=v^2 w\), extending the integral in \(w\) to infinity.
For the lower bound restrict to \(0<t<v^2/2\).

Take independent copies \(C_1,C_2\) for the two pairs.
The remaining two independent uniforms have product with density \(-\log u\) for \(0<u<1\).
Conditioning on \(r=s C_1 C_2>0\), the integral in (8) becomes
\[
  H_l(r)=\int_0^1(-\log u)\cos(2l\arcsin(ru))\,du
             =\int_0^a g(x)\cos(2lx)\,dx ,
\quad a=\arcsin r,\quad
  g(x)=\frac{\cos x}{r}\log\frac r{\sin x}.
\]
The value \(a\) here is an angle.
Extend \(g\) by zero beyond \(a\).
It is convex since \(g(a)=0\), \(g'(a-)=-\cos^2(a)/r^2\le0\), and
\[
     g''(x)=\frac{\cos x}{r}
                 \left(2+\frac1{\sin^2 x}+\log\frac{\sin x}{r}\right)
                      \qquad(0<x<a).
\]
The parenthesis is between constant multiples of \(1/\sin^2 x\), by
\(1-1/\sin x\le\log\sin x\le\log(\sin x/r)\le0\).
Thus the measure \(\sigma\) with density \(g''\) on \((0,a)\) and mass \(-g'(a-)\) at \(a\) is positive.
Integration twice gives \(g(x)=\int(y-x)_+\,d\sigma(y)\) for \(x>0\).
The resulting double integral is absolutely convergent against the cosine since \(\int g=1\).
Hence
\[
      H_l(r)=\int_{(0,a]}\frac{1-\cos(2ly)}{4l^2}\,d\sigma(y).
\]
This is strictly positive and strictly decreases on replacing \(l\) by \(ml\), \(m\ge2\).
Use \(|\sin(mly)|\le m|\sin(ly)|\) by summing phases, with strict inequality away from the zeros of \(\sin(ly)\), and the positive density in the interior.

One has \(H_l(r)\asymp(1+lr)^{-1}\).
For the lower bound integrate on \(0<y<\min(r/2,1/(2l))\), where \(g''(y)\) is at least a constant times \(1/(r y^2)\) and the cosine kernel above is at least a constant times \(y^2\).
For \(lr\le1\) use the upper bound one.
Otherwise the density is at most a constant times \(1/(r y^2)\) throughout the interval, and the kernel is bounded by \(\min(y^2,1/l^2)\).
The integral is at most a constant times \(1/(lr)\), and the endpoint atom adds at most \(1/(lr)^2\).

Averaging over the two \(C\)'s gives strict order and positivity in (9).
The bounds on their densities and monotonicity of \((1+lsuv)^{-1}\) in each variable show that the average of this last function is comparable to its uniform integral.
Indeed even the endpoint atom is bounded in its contribution by the corresponding uniform integral times the atom mass.
For \(w=ls\) that double integral equals
\[
      \int_0^1\!\!\int_0^1\frac{du\,dv}{1+wuv}
                     =\frac1w\int_0^w\frac{\log(1+t)}{t}\,dt .
\]
Splitting at one gives (9), using \(\log t\le\log(1+t)\le\log(2t)\) beyond one.
All constants can be bounded numerically by these integral estimates.

### Recovery of the limit and the logarithms

At zero \(K_l(0)=1\).
On positive \(s\) it tends to zero by (9).
Since (6) has mass at least \(6k\) at one, strict decrease under divisibility survives the trace.
Integration in (8) now proves (1) by bounded convergence.
For \(0<s\le1\), put \(J=\lfloor\log_2(1/s)\rfloor\).
The first \(J+1\) dyadic values of \(K\) are bounded above and below by positive constants by (9).
For \(j=J+h,\ h\ge1\), the upper bound is a constant times \(2^{-h}(1+h)^2\).
Weighting by \((1+j)^{\eta-1}\) thus gives a sum comparable to \((1+J)^\eta\), since the initial sum already has this order by integral comparison.
Integrate with (6), discarding the zero atom, to obtain (2).

To verify the series in (3), remove the spectral mass of \(U\) at one.
On the remaining measure the series with an extra factor \(\rho^l\) at \(0<\rho<1\) integrates \(-\log|1-\rho u|\) for the circle variable \(u\).
At \(\rho\uparrow1\) use monotone convergence of the nonnegative series terms.
On the integral side the functions are bounded below by \(-\log2\), and above for \(\rho\ge1/2\) by \(-\log|1-u|+(\log2)/2\).
Dominated convergence applies at finite integral, and Fatou's lemma gives divergence otherwise.
This proves (3).

### The two implications on rational traces

For integer rank, \(D\) is either zero or at least \(32\), proving (4).
In the amenable row a positive answer to A0002 gives integer ranks by [the fraction argument of C2189](Yin_C_A2189_v1.md#the-scalar-case).
Elimination over that division ring preserves affiliated rank because the row and column transformations are invertible there.

If the rank assertion in either of the first two rows fails, [C2174](Yin_C_A2174_v1.md#the-possible-sequences-under-failure) supplies sparse matrices with arbitrarily small strictly positive nullities.
The same result gives the density and completeness assertions in the first row since limit zero means injectivity.
The rational traces are computable in \(0'\) there by expansion in the finite presentation and the four new commuting letters, using that equality of words in a finite presentation is computably enumerable.
Use, for example, ordered occurrences and first available slots throughout the construction, keeping formal terms even if they cancel after evaluation.
If A0002 fails, take a single rank \(63/64\) in [C1402](Yin_C_A1402_v1.md#the-amenable-question).
The resulting integral scalar square has nullity \(1/64\), unchanged by the [sparse reduction in C2206](Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs).
All these failures give \(0<D<1\) for some input.
Then (1) violates (4).
The identification with universal deletion uses [C2090](Yin_C_A2090_v1.md#statement).

Finally the integral lower bound on either torsion-free class forces integer ranks by the [injective reduction in C2206](Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs).
Thus the antecedent in (4) forces \(D=0\).
The estimate (2) at \(\eta=1\) gives (5) with the claimed uniformity when available, since
\(-\mathcal P(B)=-\mathcal P(A)+r(A)\log4\), where \(r(A)\) denotes regular rank.
Conversely for every injective sparse input \(D=0\), so the antecedent holds.
Use (2) again and the same reduction, which controls sizes and logarithms in both directions.
This proves the last equivalences.

## Current assessment

[Selected decision](#decision-reviewed-positive-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:46 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four central variables, positivity, strict decrease under divisibility, logarithms, all three rank-related tests and both integral tests. |
| argument | [Argument](#argument) | Reflection recursion, product densities, positive cosine kernels, spectral integration and the threshold. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Slot projections, Walsh involution, singular law, Haar logarithm and sparse injective reduction in both torsion-free scopes. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Small positive nullities, density and the complexity on the fixed orbit. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Affiliated division ring of fractions under the amenable domain hypothesis. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Rank \(63/64\) of an integral scalar square on a finitely generated torsion-free amenable group under failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of complete deletion with complex integer rank at universal scope. |
| support | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Prior resolvent comparison with traces of powers. |

### Decision reviewed-positive-powers

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:50 |
| status | proved |
| reason | Four conjugations give a product of four independent circle factors. The convex density after conditioning on two scales gives strict order under divisibility, and the two-sided bounds identify the weighted sums. R2172 verified the integral and all three threshold criteria. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four central variables, positivity, strict decrease under divisibility, logarithms, all three rank-related tests and both integral tests. |
| argument | [Argument](#argument) | Reflection recursion, product densities, positive cosine kernels, spectral integration and the threshold. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Slot projections, Walsh involution, singular law, Haar logarithm and sparse injective reduction in both torsion-free scopes. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Small positive nullities, density and the complexity on the fixed orbit. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Affiliated division ring of fractions under the amenable domain hypothesis. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Rank \(63/64\) of an integral scalar square on a finitely generated torsion-free amenable group under failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of complete deletion with complex integer rank at universal scope. |
| support | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Prior resolvent comparison with traces of powers. |
| review | [R2172](../audits/reviews/Yin_R_A2172_v1.md#finding) | Independent check of the construction, sine comparison, logarithmic moments, omitted zeros, ranks and both lower-bound equivalences. |
