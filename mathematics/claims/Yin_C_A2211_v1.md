---
author: Yin
---

# Sharpness of the first height moment on one amenable scalar under failure of the domain conjecture

I obtained this conditional result for Yin on 28 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) on [S10](../strategies/Yin_S_A0010.md#route).
It concerns the role of integer ranks in [C2210](Yin_C_A2210_v1.md#statement) on the [A0006](../tasks/Yin_T_A0006_v2.md#contract) route [S49](../strategies/Yin_S_A0049.md#route).
The period selection is that of [C2202](Yin_C_A2202_v1.md#statement).
Here only a source term undergoes selection.
A long interval can then spread its mass over many Fourier coefficients without paying for the selecting equations at each of its sites.

## Statement

Take a finitely generated torsion-free amenable group \(J\), \(G=J\times\langle z\rangle\) with \(z\) infinite cyclic and
\[
           c=c_0+z c_1,\qquad c_i\in\mathbb ZJ,\qquad B=c^*c .
\]
Use the regular trace and write
\[
     P=\pi_{\ker B},\qquad P_n=\mathbb E_J(z^{-n} P),\qquad
     M(P)=\sum_{n\ge1} n\|P_n\|_2^2 .
\]
Use \(W_J\) for the word problem in a fixed finite marking and the usual Turing degree of a real given to arbitrary precision.

Always \(M(P)\le1/4\) by [C2210 (1)](Yin_C_A2210_v1.md#a-finite-compression) applied to \(c\).
Each of the following universal assertions is equivalent to A0002.

1. For a fixed nonnegative nondecreasing \(\psi(n)\to\infty\), every such scalar satisfies
   \[
                         \sum_{n\ge1}n\psi(n)\|P_n\|_2^2<\infty .       \tag{1}
   \]
   Any one such weight suffices.
2. On each scalar of rank \(1/2\), \(W_J\) computes \(M(P)\).

In the first test one can also restrict to rank \(1/2\).
Under failure of A0002, one example of that rank satisfies simultaneously
\[
  W_J\oplus M(P)\equiv_T W_J',\qquad
  \sum_{n\ge1} n\log^\eta(1+n)\|P_n\|_2^2=\infty\quad(\eta>0).          \tag{2}
\]
Its moment \(M(P)\) has no tail bound tending to zero computable in \(W_J\), although the individual summands are computable in \(W_J\).
All integral matrices on both groups still have nonnegative omitted-zero logarithmic integral by [C2197](Yin_C_A2197_v1.md#argument).
Thus a positive answer to the individual logarithmic problem on an amenable base alone cannot supply the extra weight in C2210 without also resolving A0002 on the class.

## Argument

### Injecting a source on one site of each period

If A0002 holds then every nonzero \(c\) here is injective by [C2189](Yin_C_A2189_v1.md#the-scalar-case).
The zero scalar has \(P=1\), so both assertions follow.

Now assume failure.
Use the base before scalar packing in [C2202](Yin_C_A2202_v1.md#selecting-periods-by-a-finite-expression), denoted by \(J_0\).
Choose a graph of pairs \((l,j)\) with at most one \(j\) for each \(l\ge0\), requiring \(j\ge l+1\).
Write
\[
       q_l=F_l E_j,\qquad N=N_l=2^{j+2},\qquad
       p=\sum_l q_l,\qquad e_l=\sum_{i=0}^{N_l-1} t^i q_l t^{-i}
\]
on its domain, with \(t\) the shift there.
The \(e_l\) are disjoint, \(t^{N_l}\) preserves \(q_l\) by conjugation and all the displayed translates within periods are mutually orthogonal.
In particular
\[
           \tau(q_l)=2^{-l-2}/(4N_l),\qquad \tau(e_l)=2^{-l-4}.
\]
The graph need not be computable unless specified.

Start with a single equation in \(r,u\) over the product with the central letter,
\[
                              (1-zt)r=p u.                            \tag{3}
\]
Implement only \(p u\) by the height-zero equations of [C2202](Yin_C_A2202_v1.md#keeping-every-window-in-a-scalar-of-rank-one-half).
We specify the evaluation order below.
There is one equation per extra variable, with actual inverses by exchanging input and output and lamp bits by
\[
                           a^2 v=a x,\qquad y=a v                     \tag{4}
\]
for the fixed positive integral scalar \(a\) of rank \(1/2\) at the site, with bit \(b=s(a)\).
The affiliated choice \(v=a^\dagger x\) gives \(y=b x\).
The freedom in \(v\) is the summand \(1-b\).
Add one zero row to get a square integral pencil \(L\) of size \(s\).
Its nullity is \(1+m/2\) for \(m\) such bit gates, since \(u\) is free and \(1-zt\) is an affiliated unit by infinite order.
Here and below the graph equations determine the visible coordinates on affiliated columns, as in C2202.
Thus \(r_*=s-1-m/2>0\) is fixed by the system size and gate count.

Let \(P^L\) denote its kernel projection and \(D=P^L_{rr}\).
Over \(q_l\) form the isometry on that initial space
\[
      V_l=\frac1{\sqrt{N_l}}\sum_{i=0}^{N_l-1} (zt)^i q_l,\qquad
      Q_l=V_l V_l^* .
\]
It is isometric by disjointness and \(Q_l\le e_l\).
One has
\[
                    0\le e_l D e_l\le Q_l .                          \tag{5}
\]
Indeed \(e_l\) commutes with \(zt\) and \(e_l p=q_l\).
The inverse of \(1-zt\) on sources from \(q_l\) factors as the finite geometric sum times \((1-(zt)^{N_l})^{-1}\), which preserves \(q_l\).
Thus the \(e_l\) part of each \(r\) lies in \(Q_l\), first on affiliated columns and hence on the bounded kernel projection.
The compression is a contraction.

### Cost of the selecting equations on a marked source

Let \(S\) send an input \(u\) to its whole column of variables other than \(r\), including \(u\), in the height-zero implementation, taking the specified choices in (4).
We show that there are projections \(g_l\le q_l\) over \(J_0\) such that, as \(j\to\infty\),
\[
         \tau(q_l-g_l)=o(\tau(q_l)),\qquad \|S g_l\|=o(\sqrt{N_l}).    \tag{6}
\]
The estimates are uniform for \(l<j\).
Only the individual lamp scalar needs a small-spectrum estimate.

Use exactly the two streams of [C2202 (3)](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) at each level, with the two fixed spare sites.
A level reads the sign of the first disagreement, searching from position zero.
In each equal-bit term of (3) there insert the same equal-bit projection on the **right** as well as on the left.
This leaves the projection unchanged because the conjugated sign test is diagonal in the lamp events.
It ensures that auxiliary equations for that branch are only run on the intended input.
When a disagreement is immediate the equal branches have zero input.
Otherwise the indicated swap makes a disagreement at zero and the next one is the original first disagreement.
Use the forward stopped shift \(W\), then the sign test and \(W^*\) to retrace that interval.

For the outer returns use \(W_1^* W_b b^{-1}\) in the notation for a shift carrying an independent array label \(b\) in [C2202 (4)–(5)](Yin_C_A2202_v1.md#selecting-periods-by-a-finite-expression).
Here \(b\) in this return formula denotes the label, distinct from a lamp bit.
For inverse powers use the same procedure with the inverse label.
Extend the power by the identity off the starting marker when required.
On \(q_l\) these complete readings act only by the indicated array powers.
Consequently any successive readings in the commutator start on the same lamp events.
Use the difference of the commutator and one **before** applying \((d-1)^{-1}\) for the central array letter \(d\).
On \(q_l\) the difference is exactly \(d-1\), so this last inverse has output the original input on the entire marked source.
No estimate on the norm of the inverse on other inputs is needed.

For precision about the intermediate variables, on a specified return of length \(h\) the inverse in
\[
                    e(1-Tb(1-e))^{-1}Tb e
\]
on the indicated starting data is the sum of the forward terms at positions \(1,\ldots,h\).
The inverse in the adjoint return on endpoint data gives the terms from the endpoint back through position one, with the final backward step reaching zero.
This follows by multiplication of the finite sums by the respective denominators, since the intervening positions are all nonmarkers and both ends are markers.
Insert the arithmetic gates in that order, using the inverse output to compute its denominator when imposing the inverse equation.
Thus every application of \(e\) or \(1-e\) in the inverse system tests only the positions from zero to \(h\).
For the outer readings these are the separate \(l+2\) ordinary sites and the \(j+2\) comparison levels.
At a comparison level with first disagreement at \(h_i\), the same description of the inner return and adjoint uses only the paired sites from zero through \(h_i\) and the two spare sites.

All these site statements concern the positions pulled back to the original input by the permutations.
In particular during an outer shift the comparison level is shifted with it, and the spare sites are fixed by those shifts.
A swap at a comparison accesses only its starting pair and the spares besides the subsequent pairs.
When expanding the variables of an inverse, keep each completed bit test or level comparison as its norm-one diagonal projection.
Its internal variables are estimated on its own input separately.
This is legitimate since an auxiliary witness in (4) is used only to compute that gate's output, and a completed comparison is exactly the projected bit event.

Here are simultaneous cuts and the resulting operator norm bound.
Conditional on \(q_l\), the first disagreement distances \(h_i\) for the \(j+2\) comparisons are independent with probabilities \(2^{-h-1}\), \(h\ge0\).
Indeed the prescribed signs are independent of the distances and of one another, by the independent site pairs and equal probabilities of the two opposite outcomes.
The event \(\sum_i(1+h_i)\le 4(j+2)\) has conditional probability tending to one by the finite variance bound.
Keep that event.
On each of its bit patterns at most \(C(j+2)\) sites just listed are accessed, including the ordinary stream.
At each require
\[
                     a\notin(0,2^{-j/8}]
\]
in spectral variables at that lamp.
The conditional loss at a specified site given its bit value is at most \(2\tau(\mathbf1_{(0,2^{-j/8}]}(a))=o(1/j)\).
Indeed the negative logarithm off zero is integrable by [C2197](Yin_C_A2197_v1.md#argument) on the amenable lamp group, so the integral on this shrinking interval tends to zero.
Conditioning on a finite inspected bit pattern leaves the same conditional estimate by independence.
A union bound on the pattern, then summation over the patterns, proves the first assertion of (6) for the resulting diagonal cut \(g_l\).

To see explicitly why no factor counting patterns occurs in the norm estimate, expand the forward and backward inverse outputs just described up to \(4(j+2)+l+2\) steps, with stopping projections still in the terms.
On the cut these sums are exact, including on sums of data with different stops, by the finite geometric identities.
The outer return variables have at most this many translated terms per inverse on a complete reading input.
Each is a product of contractions and group shifts.
For an internal comparison variable on one of those terms the inner sum adds at most the same number of terms per inverse.
There are only a fixed number of nested inverses, and a completed reading on the chosen input is an array translation, with no sum needed for the next reading.
For each partial path a site tested on a nonzero branch belongs to the list above, because the stopping projections discard all longer paths.
The pulled-back spectral cut thus bounds the application of \(a^\dagger\) by \(2^{j/8}\) there.
One can check this termwise by commuting the lamp spectral projections back through the permutations and diagonal bit tests.
No term for a witness needs earlier witnesses left unpaired with their output \(a v\), since that output is the bit projection.
It follows by the triangle inequality that the whole fixed list of variables has norm on \(g_l\) at most \(C'(j+2)^{C'}2^{j/8}\), proving (6).

### Recovering a fixed fraction of the Fourier mass

Take \(g'_l=g_l\wedge t^{-N}g_l t^N\), so \(\tau(q_l-g'_l)=o(\tau(q_l))\) by the dimension inequality and periodicity.
For a vector \(x\) on this cut over the full product choose
\[
             r=V_l x,\qquad u=N^{-1/2}(1-(zt)^N)x .
\]
This solves (3), with \(u\) in \(g_l\).
By (6) the other coordinates \(S u\) have norm \(o(1)\|x\|\).
Consequently the distance from the input supported just in coordinate \(r\) with value \(V_l x\) to the kernel of \(L\) is at most \(o(1)\|x\|\).
Thus \(V_l^* D V_l\) has compression to \(g'_l\) at least \((1-o(1))g'_l\).
Taking traces and using (5),
\[
                \|Q_l-e_l D e_l\|_2^2
                      \le\tau(Q_l-e_l D e_l)=o(\tau(q_l)).           \tag{7}
\]
These norms and traces include the central letter.

At height \(n\), \(1\le n<N\), the coefficient of \(Q_l\) is a sum of \(N-n\) partial isometries divided by \(N\), each from a distinct site of the period to the site \(n\) steps later.
Its squared norm is \((N-n)\tau(q_l)/N^2\).
On \(N/4\le n\le N/2\) their squared norms thus sum to at least \(\tau(q_l)/8\).
Parseval and (7) leave at least \(\tau(q_l)/32\) in that band for \(e_l D e_l\) for all sufficiently large \(j\).
The projections \(e_l\) have height zero, so the same lower bound holds for \(D\) and for the full projection \(P^L\).

Apply exactly the [scalar packing of C2202 (6)](Yin_C_A2202_v1.md#keeping-every-window-in-a-scalar-of-rank-one-half) with the present \(s,r_*\), taking \(\rho=4^{-s}\) and \(\alpha=1/2-\rho r_*\).
These satisfy the same strict inequalities \(0<\alpha<1/2\).
The resulting \(J\) is finitely generated torsion-free amenable and \(B=c^*c\) has rank \(1/2\).
The partial isometry in that construction has height zero.
On its corner the kernel projection identifies with \(P^L\otimes f_*\) for a projection \(f_*\) of trace \(\rho\), since the extra positive factor is injective on its support.
Hence the squared norms in the band retain at least \(\rho\) times the previous lower bound.
This proves, at every selected sufficiently large \(j\),
\[
                \sum_{N_l/4\le n\le N_l/2}n\|P_n\|_2^2
                              \ge \rho\,2^{-l-11}.                    \tag{8}
\]

### Arbitrary weights and the degree of the sum

For (1) choose \(j=j_l\) so large for each \(l\) that \(\psi(2^j)\ge2^{2l}\).
Then (8) gives unbounded lower bounds for the weighted sum.

For (2) use the [word problem control of C2202](Yin_C_A2202_v1.md#exact-degrees).
Choose an oracle \(X\) computing the fixed auxiliary word problems there.
Take the domain to be the halting set \(X'\) relative to \(X\).
When program \(l\) halts on its own index at first time \(m\), set
\[
                           j_l=2^{l^2+2}+m .
\]
This graph is decidable in \(X\), since the candidate \(j\) specifies at most one time to check.
Use the additional graph coding \(X\) as in C2202 to obtain \(W_J\equiv_T X\).
Only the first graph is used in the matrix.
The unbounded domain and (8) now give divergence simultaneously for every stated logarithmic weight.

The individual summands are computable in \(W_J\).
Indeed approximate \(P\) by powers of \(1-B/M\) for an integer \(M>\|B\|\).
The trace of each power is computable by finite expansion and the trace of \(P\) is \(1/2\).
Their trace difference bounds the squared \(2\)-norm error by spectral calculus, and coefficient extraction is contractive in that norm.
This gives lower approximations to \(M(P)\) and hence computation of the real with the jump.
Conversely with \(M(P)\) and \(W_J\) one can compute a cutoff making the remaining tail less than \(\rho\,2^{-l-11}\) by approximating finite sums.
For each sufficiently large \(l\), any selected \(j_l\) must then have \(2^{j_l}\) at most that cutoff by (8).
Finitely many graph tests decide whether \(l\) is in the domain, with the finitely many exceptional answers allowed as constants.
Thus \(W_J\oplus M(P)\) computes \(X'\), and a tail bound in \(W_J\) alone would give the same contradiction to strictness of the jump.
This proves (2) and the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-first-height-moment)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T15:14 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal tests for A0002, arbitrary extra weights, simultaneous logarithmic divergence and the exact jump for a single amenable scalar. |
| argument | [Argument](#argument) | Source equation, conditional gate estimates, Fourier mass on each selected band, scalar packing and coding. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | First moment bound at width one and the comparison with the logarithmic test. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Amenable groups, lamp comparisons, periodic selection, integral bit equations, scalar packing and word problem control. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of nonzero scalars in the amenable domain case. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The integral determinant bound on amenable groups, in particular on one lamp. |

### Decision reviewed-first-height-moment

| Field | Value |
| --- | --- |
| date | 2026-12-28T15:20 |
| status | proved |
| reason | The source equation uses the selecting gates only at the return. The controlled lifts retain a fixed part of the Fourier mass throughout the long bands. R2176 verifies the conditional cuts, packing and both equivalences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal tests for A0002, arbitrary extra weights, simultaneous logarithmic divergence and the exact jump for a single amenable scalar. |
| argument | [Argument](#argument) | Source equation, conditional gate estimates, Fourier mass on each selected band, scalar packing and coding. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | First moment bound at width one and the comparison with the logarithmic test. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Amenable groups, lamp comparisons, periodic selection, integral bit equations, scalar packing and word problem control. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of nonzero scalars in the amenable domain case. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The integral determinant bound on amenable groups, in particular on one lamp. |
| review | [R2176](../audits/reviews/Yin_R_A2176_v1.md#finding) | Independent check of both directions, the gate estimates, the lower bound on each band and the Turing degree. |
