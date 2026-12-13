---
author: Yin
---

# Single-site conditional laws and rates for the logarithmic determinant of lamp reductions

The main agent for Yin developed this extension of the [resampling comparison of C468](Yin_C_A0468_v1.md#statement) for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route) on 13 December 2026 UTC.
Replacing circle variables by roots of unity can introduce a nonzero kernel at every finite stage.
Here the maximal conditional atom bounds the excess dimension.
A separate estimate compares the logarithms down to exponentially small regularization, even for dependent lamp variables.

## Statement

Let a countable discrete group \(K\) act transitively on a countable set \(X\) with distinguished site \(o\).
Let \(L=\mathbb Z^{(X)}\) and \(G=L\rtimes K\) for the action permuting the basis.
Fix a square finite matrix \(A=\sum_{a,g}A_{a,g}\,a g\) over \(\mathbb CG\).
Use the notation of [C468](Yin_C_A0468_v1.md#statement).
For an invariant field law \(\nu\) on \(\mathbb T^X\), use the measure \(\sigma_\nu\) of singular values with the matrix trace summed on the diagonal, so that
\[
  (A_\omega\xi)(r)=\sum_{a,g} A_{a,g}\omega^{r^{-1}a}\xi(g^{-1}r),\qquad
  \int f(u)\,d\sigma_\nu(u)
       =\mathbb E_\nu\operatorname{Tr}\big[f(|A_\omega|)\big]_{1,1}.
\]
Write \(\mu\) for product Haar probability, whose trace is the regular group trace on \(G\).
Put
\[
  b_\nu=\sigma_\nu(\{0\}),\quad
  F_\epsilon(\nu)=\tfrac12\int\log(u^2+\epsilon)\,d\sigma_\nu(u),\qquad
  P_\epsilon(\nu)=F_\epsilon(\nu)-\tfrac12 b_\nu\log\epsilon .
\]
Thus \(P_\epsilon(\nu)\downarrow P(\nu)\), the logarithmic integral with zero omitted, as \(\epsilon\downarrow0\).
For a group quotient with its regular trace, \(P\) is the determinant logarithm of A0006.

For each matrix row \(i\) and site \(x\), let \(d_{ix}\) be the length of the smallest interval containing zero and all \(a(x)\) for which row \(i\) of some \(A_{a,g}\) is nonzero.
Define
\[
 D=\sum_{i,x}d_{ix},\quad d=\max_{i,x}d_{ix},\quad
 h=\#\{(i,x):d_{ix}>0\},\quad
 C=h\left(\sum_{a,g}\|A_{a,g}\|\right)\sum_{j=1}^d j2^{j-1},
\]
using the operator norm of the coefficient matrices.
Let \(\rho\) be the conditional law of \(\omega_o\) given all other sites under \(\nu\).
It is a random probability on the circle.
For \(0\le \delta\le1\) set
\[
 U_\delta(\rho)=\sup_{a\in\mathbb C}
   \left(\log^+|a|-\int_{\mathbb T}\log\max(\delta,|w-a|)\,d\rho(w)\right),
 \quad \alpha(\rho)=\sup_{w\in\mathbb T}\rho(\{w\}).
\]
Here \(\log^+0=0\), and \(U_0\) can be infinite.

1. For \(0<\epsilon,\delta\le1\),
   \[
     -D\,\mathbb E_\nu U_\delta(\rho)-C\delta/\sqrt\epsilon
        \ \le\ F_\epsilon(\nu)-F_\epsilon(\mu)\ \le\ D\log2 .       \tag{1}
   \]
   Consequently
   \[
                         0\le b_\nu-b_\mu
                              \le D\,\mathbb E_\nu\alpha(\rho).     \tag{2}
   \]
   In particular atomless conditional laws give the same rank as independent Haar coordinates.
   If \(\mathbb E_\nu U_0(\rho)<\infty\), finiteness of \(P\) for either law is equivalent to finiteness for the other.
   When finite their difference satisfies (1) with \(U_0\) and without the term involving \(C\).
   The quantities \(D,C\) are zero when the matrix is independent of the lamps, in which case all the assertions hold directly.

2. Suppose for some integer \(q\ge1\) the conditional law \(\rho\) is almost surely invariant under multiplication by the \(q\)-th roots of unity.
   It need not be a single uniform orbit.
   Then
   \[
   \begin{split}
          0&\le b_\nu-b_\mu\le D/q,\\
      -\frac{D\log(8/\sqrt\epsilon)+C}{q}
         &\le P_\epsilon(\nu)-P_\epsilon(\mu)
           \le\frac{D\log(2/\sqrt\epsilon)}q\qquad(0<\epsilon\le1). \tag{3}
   \end{split}
   \]
   The first upper bound is sharp even for an integral scalar.
   These conclusions apply in particular to the regular traces on
   \[
                      (L/J)\rtimes K
           \qquad(J\le qL,\quad J\text{ invariant under }K).       \tag{4}
   \]
   For any such sequence of laws \(\nu_q\) with \(q\to\infty\), and any \(\epsilon_q\downarrow0\) with \(|\log\epsilon_q|=o(q)\),
   \[
                     P(\mu)=\lim_{q\to\infty}P_{\epsilon_q}(\nu_q)   \tag{5}
   \]
   including the value \(-\infty\).
   If \(|\log\epsilon_q|=O(q)\), divergence to \(-\infty\) of the right side is still equivalent to \(P(\mu)=-\infty\).
   For the unregularized logarithms \(\limsup_q P(\nu_q)\le P(\mu)\).
   No converse for the unregularized logarithms is asserted.

No rank integrality or approximation hypothesis on \(K\) is used.
The rate concerns the exponents on the lamps.
It is not a bound in the sum of absolute coefficients alone.

## Argument

### Conditional resampling

Write \(H=\operatorname{Stab}_K(o)\).
Choose the conditional law as a measurable probability kernel in the other original labels.
For completeness, one can take simultaneous conditional expectations of the indicators of dyadic half-open arcs in an angular coordinate in \([0,1)\).
Almost surely the masses are nonnegative, add from children to parent and have total one.
These masses define a measure on infinite binary strings by the consistent cylinder probabilities.
Indeed finite additivity on clopen sets gives countable additivity whenever the union is clopen, by compactness, and hence a measure by extension.
The exceptional expansions ending in ones have zero mass almost surely by conditional continuity from above on their shrinking half-open arcs.
This gives the required kernel by the monotone class argument.
Each arc probability is \(H\)-invariant almost surely by invariance of \(\nu\) and uniqueness of conditional expectation, and there are only countably many tests and group elements.
For \(\delta>0\), \(U_\delta\) is measurable by continuity in the parameter and a countable dense set.
The limit as \(\delta\downarrow0\) is \(U_0\) by monotonicity and the supremum formula.

Mark each site independently with probability \(s\) and replace all marked values by fresh independent Haar labels.
Write \(\nu_s\) for the resulting law.
Use [C468, (4)–(5)](Yin_C_A0468_v1.md#resampling), whose differentiation treats the entire original field as fixed before the marks are drawn.
The derivative of \(F_\epsilon(\nu_s)\) is a difference of two traces on the \(h\) changed scalar row orbits over \(H\), the fresh value at \(o\) minus the original value.
Let \(\eta\) comprise the original values and the extra randomness outside \(o\).
Given \(\eta\), the original value at \(o\) still has law \(\rho=\rho(\eta)\).
Let \(R(z)\) be the changed rows with the value at \(o\) set to \(z\), and let \(C_0\) be the Gram matrix of the unchanged rows.
As in [the local comparison of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison), shift the exponents in each changed row by minus its least exponent including zero.
The monomial on each row preserves the logarithmic trace on the circle.
The new \(R(z)\) is a polynomial of degree at most \(d\), with degree on the orbit indexed by \((i,x)\) at most \(d_{ix}\).
For the finite row projection \(E\), put
\[
          Y(z)=R(z)(C_0+\epsilon I)^{-1/2},\qquad
          V(z)=\tfrac12\log(I_E+Y(z)Y(z)^*).
\]
Here \(E\) has trace \(h\) in the [stabilizer trace of C468](Yin_C_A0468_v1.md#trace-on-the-changed-orbits).
All fields use only \(\eta\) and the displayed scalar \(z\).

We spell out how to use a random conditional law with this trace.
On any \(H\)-invariant event of positive probability in \(\eta\), let \(v(z)\) be the trace of \(V(z)\) with the law of \(\eta\) conditioned on that event.
By C468, \(v\) is smooth subharmonic on the plane, nonnegative, grows at most as a constant plus \(D\log^+ |z|\), and its Riesz measure has mass at most \(D\).
These facts use only the operator polynomial and the invariant law of its coefficient fields.
If the old-label law used in the derivative is constant \(\sigma\) on that event, its contribution there, before multiplying by the event probability, is
\[
                      \int v\,dm-\int v\,d\sigma                  \tag{6}
\]
with \(m\) Haar probability on the circle.
The trace is an expected sum of diagonal entries, so this follows by conditioning and integration.
Use finite-valued approximations of \(\rho(\eta)\) to compute just this old-label integral, keeping all other randomness unchanged.
For example divide the circle into finitely many arcs of vanishing mesh, move masses to their chosen points, and approximate their vectors of masses by finite nets of probability vectors in total variation with errors tending to zero.
The level sets are invariant under \(H\), so (6) applies on each of them.
If \(\rho\) has the symmetry in part 2, average each approximating probability over the \(q\)-th roots to retain that symmetry.

For fixed \(\epsilon>0\) this procedure converges to the given derivative.
Indeed on the circle the integrands in the diagonal formula are bounded and uniformly continuous in \(z\) with common bounds independent of \(\eta\).
This follows from the uniform polynomial coefficient bounds and uniform polynomial approximation to the logarithm on the common compact spectral interval bounded away from zero.
For fixed \(\delta>0\) the corresponding \(U_\delta\) also converge uniformly in this approximation.
The functions \(w\mapsto\log\max(\delta,|w-a|)-\log^+|a|\) have a common bound and Lipschitz constant for all \(a\).
It therefore suffices to estimate (6) for fixed \(\sigma\) with the indicated conditional trace.

On \(|z|\le2\) there is a uniform Lipschitz bound
\[
                       |v(z)-v(z')|\le C |z-z'|/\sqrt\epsilon .
                                                                    \tag{7}
\]
Each polynomial coefficient of \(R\) has norm at most \(\sum_{a,g}\|A_{a,g}\|\) by Fourier integration on the unit circle.
Thus the derivative of \(Y\) has norm at most \((C/h)/\sqrt\epsilon\) there and throughout the disk for \(h>0\).
Cyclic differentiation of the trace logarithm as in C468 gives the real part of the trace of \(Y^*(I_E+YY^*)^{-1}\,dY\), read cyclically on the finite row space.
The first factor has norm at most \(1/2\) by singular value calculus.
This proves (7).

### Averaging the logarithmic kernel

Write \(\lambda\) for the Riesz measure of \(v\).
For probabilities supported in the disk of radius two, the difference of their integrals of \(v\) is obtained by integrating the difference of their logarithmic potentials against \(\lambda\).
We use this with the circle, point masses and circles of radius \(\delta\) centered on the unit circle.
Indeed [the disk formula of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) on radius \(R>4\) gives the potentials on \(|a|<R\).
The difference of the harmonic averages is \(O((1+\log R)/R)\) by the Poisson kernel and the growth of \(v\).
The correction involving \(\log|1-\bar a z/R^2|\) is uniformly \(O(1/R)\).
On compact sets the logarithmic singularity is integrable against the smooth density of \(\lambda\), uniformly for the evaluation points in this disk.
At infinity the difference of logarithms is uniformly bounded and tends to zero.
This justifies integration in either order and passage to the whole plane.

For a fixed \(a\in\mathbb C\), the circle average of \(\log|w-a|\) is \(\log^+|a|\).
Its average against any \(\sigma\) on the unit circle exceeds that number by at most \(\log2\).
For \(\sigma\) invariant under the \(q\)-th roots, averaging over a rotation of these roots gives instead
\[
             q^{-1}\log|w^q-a^q|\le\log^+|a|+q^{-1}\log2.
\]
Thus (6) is bounded below by \(-D\log2\), or \(-(D/q)\log2\) in the symmetric case.

For an upper bound on (6), replace each point \(w\) in \(\sigma\) by the circle of radius \(\delta\) centered at \(w\), with uniform angle.
By (7) the replacement changes the average by at most \(C\delta/\sqrt\epsilon\).
Its logarithmic potential is now the integral against \(\sigma\) of \(\log\max(\delta,|w-a|)\).
The mass bound \(D\) gives the upper bound \(D U_\delta(\sigma)+C\delta/\sqrt\epsilon\), since \(U_\delta(\sigma)\ge0\) by \(a=0\).
Return to the random conditional probabilities as above and integrate in \(s\) from zero to one.
The derivative is for the passage from \(\nu\) to \(\mu\), so the signs reverse in (1).

For \(0<\delta\le1\) one has
\[
  0\le U_\delta(\sigma)\le\log 2+|\log\delta|,\qquad
  \lim_{\delta\downarrow0}\frac{U_\delta(\sigma)}{|\log\delta|}
                                             =\alpha(\sigma).       \tag{8}
\]
Indeed for \(|a|\ge2\) the potential deficit is at most \(\log2\).
For \(|a|\le2\) and fixed \(0<r<1\), it is at most
\(\log2+|\log r|+|\log\delta|\sup_a\sigma(\overline B(a,r))\).
The supremum of the ball probabilities tends to the maximal atom as \(r\downarrow0\).
Otherwise a subsequence of centers of nearly maximizing balls of positive mass converges to a point all of whose closed neighborhoods have mass strictly above the maximal atom.
The reverse limit bound follows by taking \(a\) at any atom, since the rest of the logarithmic integral is at most \(\log2\).
These estimates also prove measurability of \(\alpha(\rho)\).

Divide (1) with \(\delta=\sqrt\epsilon\) by \(\tfrac12\log\epsilon<0\).
The corresponding ratios for the two \(F_\epsilon\) tend to the respective kernel traces by bounded spectral calculus.
Dominated convergence in (8) now proves (2).
For finite expected \(U_0\) the conditional laws are almost surely atomless, so the kernel terms agree.
Let \(\delta\downarrow0\) first at fixed \(\epsilon\), and then \(\epsilon\downarrow0\) after subtracting the common kernel term.
This proves part 1.

### A rotated set of roots of unity

For \(q\delta\le1\) and \(|w|=1\) one has
\[
    \prod_{\zeta^q=1}\max(\delta,|w\zeta-a|)
                   \ \ge\ (q\delta/8)\max(1,|a|^q).                \tag{9}
\]
Rotate to \(w=1\).
First suppose \(|a|=r\le1\), and rotate by a root of unity to write \(a=r e^{i\theta}\) with \(|\theta|\le\pi/q\).
For \(r\le1-1/q\) the untruncated product \(|1-a^q|\) is already at least \(1-e^{-1}\).
In the remaining range, \(q=1\) is immediate.
For \(q\ge2\) one has \(r^{q-1}\ge e^{-1}\) and \(r^q\ge1/4\), by the elementary bounds for \((1-1/q)^q\) and \((1+1/(q-1))^{q-1}\).
Thus \(1-r^q\ge(q/e)(1-r)\) and
\[
      |\sin(q\theta/2)|\ge (2q/\pi)|\sin(\theta/2)|.
\]
Using \(|1-a|^2=(1-r)^2+4r\sin^2(\theta/2)\) and the analogous identity for \(a^q\) gives \(|1-a^q|\ge(q/4)|1-a|\).
The product excluding the nearest root is at least \(q/4\), by continuity also when \(a=1\).
Truncating the nearest factor gives at least \(q\delta/4\) for the full product.
For \(1<r\le2\), divide by \(r^q\) and apply this unit disk estimate including its stronger constant \(1/4\) to \(1/\bar a\) with truncation \(\delta/r\).
For \(r>2\) the untruncated product divided by \(r^q\) is at least \(1/2\).
This proves (9).

If \(\sigma\) has the specified rotation symmetry, averaging (9) in logarithms gives \(U_\delta(\sigma)\le q^{-1}\log(8/(q\delta))\).
Take \(\delta=\sqrt\epsilon/q\).
We have proved
\[
 -\frac{D\log(8/\sqrt\epsilon)+C}{q}
   \ \le\ F_\epsilon(\nu)-F_\epsilon(\mu)
   \ \le\ \frac{D\log2}{q}.
\]
Every atom has mass at most \(1/q\), so (2) gives the kernel bound.
Subtracting the difference of the kernel terms adds between zero and \(D|\log\epsilon|/(2q)\), precisely giving the two bounds in (3).

For (4), the dual of \(L/J\) is the subgroup of the product of circles annihilating \(J\).
Its Haar measure gives the regular trace by the same Fourier calculation as in C468.
Multiplication by any \(q\)-th root at the single site \(o\) preserves the dual subgroup because all coordinates of every relation are multiples of \(q\).
Haar invariance gives the required conditional symmetry by uniqueness.
For sharpness take \(J=qL\), the basis generator \(x_o\) and \(A=1-x_o^d\), where \(d\) is a positive divisor of \(q\).
Here \(D=d\), the Haar kernel is zero and the reduced kernel has trace \(d/q\).

Finally (3) and monotone convergence with the kernel omitted give (5) and the assertion about exponential scales.
For fixed \(\epsilon>0\), \(P(\nu_q)\le P_\epsilon(\nu_q)\to P_\epsilon(\mu)\).
Letting \(\epsilon\downarrow0\) proves the stated upper limit.
This leaves open the control of the additional negative contribution below the cutoff for the quotient matrices themselves.

## Current assessment

[Selected decision](#decision-reviewed-conditional-lamp-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:48 |
| status | open |
| reason | The comparison with a conditional law, the kernel bound and the regularized two-sided estimates require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both parts including the conditional probability hypothesis, sharpness, the interval of regularization scales, and invariant module quotients. |
| argument | [Argument](#argument) | Whole proof including (6)–(9), conditioning on invariant events, smoothing and the separate contribution of the kernel. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Fourier representation and trace, differentiation over the marks, trace on the changed orbits, the subharmonic function and its Riesz mass bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Fourier representation for a discrete abelian group and the identification of the trace with Haar integration. |

### Decision reviewed-conditional-lamp-rates

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:05 |
| status | proved |
| reason | Conditioning on invariant partitions retains the finite orbit trace. The smoothed logarithmic potentials control the regularization error, and the largest conditional atom gives the optimal bound on excess kernel dimension for the cyclic reductions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both parts including the conditional probability hypothesis, sharpness, the interval of regularization scales, and invariant module quotients. |
| argument | [Argument](#argument) | Whole proof including (6)–(9), conditioning on invariant events, smoothing and the separate contribution of the kernel. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Fourier representation and trace, differentiation over the marks, trace on the changed orbits, the subharmonic function and its Riesz mass bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Fourier representation for a discrete abelian group and the identification of the trace with Haar integration. |
| review | [Independent finding R451](../audits/reviews/Yin_R_A0451_v1.md#finding) | All laws and scales, including dependent coordinates, singular inputs, module quotients and the direction of the unregularized limit bound. |
