---
author: Yin
---

# Uniform logarithmic bounds from Fourier coefficients with a fixed number of commuting labels

The deletion tests in [C1920](Yin_C_A1920_v1.md#statement) use a fixed number of group labels with no bound on their lengths.
To test how much information about the trace is needed, I replace the regular trace on commuting labels by integration against an arbitrary probability measure on a torus.
I obtain a logarithmic bound from a single weighted sum of the decreasing rearrangement of its Fourier coefficients.
The exponent uses the number of labels in the formula, even if they satisfy relations of unbounded height.
In particular arbitrary repetitions and dependencies are allowed.

This is a test for Yin's torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 26 December 2026 UTC.
The regular case for abelian groups already has [stronger estimates in C1614](Yin_C_A1614_v1.md#a-power-bound-independent-of-the-exponents).
Here it matters that a trace with a small but poorly summable change of Fourier coefficients may have very different logarithms.

## Statement

Let \(\mu\) be a Borel probability measure on a torus \(\mathbb T^a\) of any finite dimension \(a\ge1\), in angular coordinates with period \(2\pi\).
Write \(m\) for Haar probability, \(\widehat\mu(k)=\int e^{-\mathrm i k\cdot x}\,d\mu(x)\).
Let \(A(j)\), \(j\ge1\), rearrange the absolute Fourier coefficients in decreasing order, with zeros appended if necessary.
Equivalently take the supremum of the minima over sets of \(j\) distinct indices.
Fix \(d\ge2,\ D\ge1\), integers, and put
\[
           p_d=\frac{2d}{d-1},\qquad
           \mathcal L_d(\mu)=\sum_{j\ge1}j^{1/p_d-1}A(j).
\]
This is the Lorentz \(\ell^{p_d,1}\) sum, including the coefficient at the origin.

Use \(d\) arbitrary characters \(g_i\) of \(\mathbb T^a\).
An allowed polynomial is a sum of complex multiples of the monomials \(\prod_i g_i^{n_i}\) with \(|n_i|\le D\).
Collect equal characters **after** substitution and assume the largest coefficient modulus is one.
Then
\[
               \boxed{\quad\int\log^- |P|\,d\mu
                            \le C_{d,D}\mathcal L_d(\mu).\quad}     \tag{1}
\]
Here \(\log^- x=\max(0,-\log x)\) for \(x>0\), with value \(+\infty\) at zero.
For \(2\le p<p_d\) there is also a power bound
\[
      \sup_{j\ge1}j^{1/p} A(j)\le M
          \quad\Longrightarrow\quad
      \mu\{|P|\le t\}\le C_{d,D,p} M t^\gamma\qquad(0<t<1),          \tag{2}
\]
with some \(\gamma=\gamma(d,D,p)>0\).
The constants are independent of \(a\), the characters, their integer relations and the measure.

In particular assume \(\mathcal L_d(\mu)<\infty\).
For a matrix with any fixed pattern of such polynomials, with fixed coefficients before collecting, its rank for integration against \(\mu\) equals its generic complex rank after substitution.
The matrix trace is the sum of the diagonal integrals.
Its negative logarithmic integral off zero is at most \(C\mathcal L_d(\mu)\) in absolute value, with \(C\) depending on the pattern.
One can also fix just the sizes, \(d,D\) and a bound on the sum of absolute integral coefficients of the polynomials.
In (2) one has the corresponding power estimate for the positive singular mass near zero.
These bounds concern formulas in commuting labels, without any assumption that the probability measure is equivalent to Haar.

## Argument

### Fourier coefficients before imposing relations

For the collected terms of \(P\), retain one exponent vector in the allowed box per term.
They give a polynomial \(Q\) on the full \(d\)-torus.
Write \(S=(2D+1)^d\), so \(\|Q\|_\infty\le S\), and put \(F=\log(S/|Q|)\).
It is nonnegative, with Haar square norm bounded in terms of \(d,D\), by [C1614 (6)](Yin_C_A1614_v1.md#a-power-bound-independent-of-the-exponents) and the coefficient normalization.
I claim
\[
     \left|\widehat F\right|^*(j)\le C_{d,D} j^{-1/2-1/(2d)},        \tag{3}
\]
where the star denotes decreasing rearrangement.

Indeed in one variable the \(k\)-th nonconstant Fourier coefficient of \(\log|e^{\mathrm i x}-z|\) has modulus at most \(1/(2|k|)\).
For \(|z|<1\) use the power series for \(\log(1-z e^{-\mathrm i x})\) and its real part.
For \(|z|>1\) factor out \(-z\) and use the inverse radius.
At \(|z|=1\) the series from inside converges in square norm by orthogonality and square summability, with the pointwise radial limit identifying the function almost everywhere.
In each variable of \(Q\) multiply by a monomial and use at most \(2D\) roots.
The exceptional fibers where the polynomial is identically zero have measure zero by integrability of \(F\).
Hence at every fixed nonzero frequency \(k\) in that variable the partial Fourier coefficient has modulus at most \(D/|k|\) almost everywhere.
By Parseval in the other variables,
\[
           \sum_{\|n\|_\infty>R}|\widehat F(n)|^2
                                    \le C_{d,D}/R\qquad(R\ge1).
\]
For large \(j\) take \(R\) comparable to \(j^{1/d}\) with at most \(j/2\) indices left in the box.
At least \(j/2\) of the first \(j\) coefficients in absolute value are outside, proving (3).
Bounded \(j\) use the square norm estimate.

### Logarithmic depths up to a first relation

Write \(g_i(x)=e^{\mathrm i k_i\cdot x}\) and \(\Lambda n=\sum_i n_i k_i\).
Let \(R\) be the smallest maximum norm of a nonzero integer vector in \(\ker\Lambda\), with \(R=\infty\) if there is none.
Write \(\phi(x)\) for the corresponding point of the \(d\)-torus, so \(P=Q\circ\phi\).
For any positive integer \(N\) with \(2N<R\), convolve \(F\) on the full torus with the product \(K_N\) of the one-variable Fejér kernels
\[
                N^{-1}\left|\sum_{j=0}^{N-1}e^{\mathrm i j y}\right|^2 .
\]
This positive kernel has integral one and frequencies in the box of radius \(N-1\).
On that box \(\Lambda\) is injective.
Thus
\[
  \int (K_N*F)(\phi(x))\,d\mu(x)
      \le \sum_{\|n\|_\infty<N}|\widehat F(n)|\,|\widehat\mu(-\Lambda n)|
      \le C_{d,D}\mathcal L_d(\mu).
\]
The last step pairs the two decreasing rearrangements using (3).
Sorting increases the bound since exchanging a reversed pair increases the sum of the products or leaves it unchanged.

The kernel has mass bounded below in the box of radii \(1/N\), since the real part of each geometric sum there is at least \(N\cos 1\).
On that box about \(y\) the modulus of \(Q\) is at most \(|Q(y)|+C_{d,D}/N\) by the bound on its derivatives.
Nonnegativity of \(F\) therefore gives
\[
         \min(\log^-|Q(y)|,\log N)
                      \le C_{d,D}\big(1+(K_N*F)(y)\big).
\]
This follows also at a zero of \(Q\) using just \(C_{d,D}/N\).
As \(A(1)=1\), taking \(N\to\infty\) proves (1) if there is no relation.
For \(R<\infty\), take \(N=\lfloor R/3\rfloor\) when \(R\ge6\).
The same bound for the integrated logarithm truncated at \(4\log R\) follows since \(4\log R\le C\log N\).
For smaller \(R\) that truncated bound is immediate.

### Smoothing in the original torus

I give the remaining estimates directly on \(\mathbb T^a\).
For \(0<t<1\) let
\[
 U_t=\{x: |g_i(x)-1|\le t\ \text{for all }i\},\qquad
       b_t=m(U_t),\qquad K=b_t^{-1}\mathbf1_{U_t}.
\]
Then
\[
        b_t\ge c_d t^d,\qquad
        b_t\ge c_d t^{d-1}/R\quad (R<\infty).                     \tag{4}
\]
Indeed partition the \(d\)-torus into boxes of equal angular side between \(t/2\) and \(t\), using an integral number per circle.
Points with images in the same box differ by a member of \(U_t\).
The probability of this event for two independent Haar points is at least the reciprocal of the number of occupied boxes by Cauchy–Schwarz, and their difference is Haar.
This proves the first bound.
For the second, the image satisfies a relation \(\sum n_i y_i=0\bmod 2\pi\) with \(\max|n_i|=R\).
Fix a box on all but a coordinate having coefficient of absolute value \(R\).
The other terms have total variation at most \(dRt\).
Solving for the last coordinate puts it in at most \(R\) arcs of length at most \(dt\) on the circle, by the \(R\) inverse branches applied to an interval on the real line.
Thus at most \(C_d R\) boxes in the last coordinate are possible.
This gives (4), even if some of the specified characters coincide.

For \(p=p_d\) we have
\[
        \|\mu*K\|_2\le C_d\mathcal L_d(\mu)b_t^{-(1/2-1/p_d)}.       \tag{5}
\]
Indeed \(\|\widehat\mu\|_{p_d}\le C_d\mathcal L_d(\mu)\).
To see this sum \(2^{j/p_d}A(2^j)\) over \(j\ge0\), bounding the terms by the Lorentz sum on the preceding dyadic blocks up to a constant.
These terms bound the respective block \(\ell^{p_d}\) norms on the following blocks.
Now apply Parseval and Hölder to \(\widehat\mu\,\widehat K\), using \(\|\widehat K\|_\infty\le1,\ \|\widehat K\|_2^2=1/b_t\).
For (2), put \(p'=(p+p_d)/2\).
Then \(\|\widehat\mu\|_{p'}\le C_{p,d} M\) by summing \(j^{-p'/p}\), so
\[
              \|\mu*K\|_2\le C_{p,d} M b_t^{-(1/2-1/p')}.          \tag{6}
\]
These estimates use the Fourier coefficients on the original torus, with no multiplicity from relations.

### A derivative with one fewer term

We induct on the number of distinct characters in \(P\).
A single normalized term has modulus one.
Otherwise choose a vector in \(\mathbb R^a\) separating the finitely many frequencies by scalar product.
Rescale the vector to \(v\) so the difference between the largest and smallest scalar products is one.
Choose one extreme at distance at least \(1/2\) from the scalar product for a coefficient of modulus one.
For its character \(\chi\) use \(Q_0=\bar\chi P\) and the derivative \(Q_1=\partial_v Q_0\).
After this shift every frequency along \(v\) has absolute value at most one.
The derivative has one fewer term and largest coefficient modulus \(b\in[1/2,1]\).
Multiplying \(Q_1\) by \(\chi\) again gives the original exponent bound, so the induction applies to \(\chi Q_1/b\).
We need no bound on the ordinary length of \(v\).

Both \(Q_0,Q_1\) change by at most \(C_{d,D}t\) under translation by any member of \(U_t\).
Indeed their characters use at most \(2D\) powers in each slot and their coefficients have modulus at most one.
For \(0<\alpha<1/2\) and all sufficiently small \(t\), each translate by such a member of the set
\[
           E_t=\{|Q_0|\le t,\ |Q_1|>t^\alpha\}
\]
lies in
\[
           E'_t=\{|Q_0|\le C_{d,D}t,\ |Q_1|>t^\alpha/2\}.
\]
On every line segment \(x+s v,\ 0\le s\le1\), the absolute second derivative of \(Q_0\) is at most \(S\).
Partition this interval into \(O_S(t^{-\alpha})\) subintervals of lengths at most \(t^\alpha/(4S)\).
If a subinterval meets \(E'_t\), rotate the value of the complex function by a constant phase making the derivative positive real at one such point.
The derivative of the real part is at least \(t^\alpha/4\) throughout that subinterval.
The time in the set there is at most \(C_{d,D} t^{1-\alpha}\) by monotonicity.
Averaging over Haar \(x\) proves \(m(E'_t)\le C_{d,D} t^{1-2\alpha}\).
Thus
\[
               \mu(E_t)\le\int_{E'_t}\mu*K\,dm
                         \le C_{d,D}t^{1/2-\alpha}\|\mu*K\|_2.       \tag{7}
\]

For (1) we only need \(R<\infty,\ t\le R^{-4}\), since smaller logarithmic depths are already covered.
By (4), \(b_t\ge c_d t^{d-3/4}\).
Use (5) with \(1/2-1/p_d=1/(2d)\) and take \(\alpha=1/(8d)\) in (7).
This yields
\[
                    \mu(E_t)\le C_{d,D}\mathcal L_d(\mu)t^{1/(4d)}.
\]
It is integrable in \(dt/t\) from zero, adding a fixed bound on the interval of \(t\)'s too large for (7).
The rest of the sublevel event lies in \(\{|Q_1|\le t^\alpha\}\), whose integral in \(dt/t\) from zero to one is \(\alpha^{-1}\int\log^-|Q_1|\,d\mu\) by layer integration.
Induction bounds this by \(C_{d,D}\mathcal L_d(\mu)\) since \(b\ge1/2\).
This proves (1).

For (2) use just \(b_t\ge c_d t^d\), (6) and
\[
              \alpha=\tfrac12\big(\tfrac12-d(1/2-1/p')\big)>0 .
\]
Equation (7) gives \(\mu(E_t)\le C_{d,D,p} M t^\alpha\).
Induction on the remaining event gives a power bound too, replacing \(t\) by \(t^\alpha/b\) and using the trivial bound for \(t^\alpha/b\ge1\).
Only finitely many steps are needed, proving (2).

### Matrices

If the rank after substitution over the Laurent fraction field is \(r>0\), take a nonzero minor of size \(r\).
All larger minors vanish identically, and (1) shows this minor is nonzero \(\mu\)-almost everywhere after normalization.
The assumption in (2) also implies \(\mathcal L_d(\mu)<\infty\) by the defining sum.
Thus the pointwise rank is \(r\) almost everywhere and its integral is \(r\).
Rank zero gives an identically zero matrix.

The chosen minor uses exponents bounded by \(rD\) in each of the \(d\) characters.
Its largest coefficient after collection is bounded below by a positive constant for a fixed pattern.
Indeed every coefficient is a sum over a subset of a fixed finite expansion, and only nonzero sums need to be considered.
In the integral case the lower bound is one.
The pointwise norm of the matrix is bounded by the total absolute coefficient sum, say by \(C\ge1\).
The product of its \(r\) positive singular values dominates the absolute value of the minor by the norm of the \(r\)-th exterior power.
Consequently the sum of their negative logarithmic parts is at most \(\log^-\) of the absolute value of the minor plus \(r\log C\).
If the smallest positive singular value is at most \(t\), the absolute value of the minor is at most \(t C^{r-1}\).
These comparisons and (1)–(2) give all the matrix assertions, counting at most \(r\) positive values per point.

## Current assessment

[Selected decision](#decision-reviewed-character-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:04 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic and small-value bounds with the Lorentz or weak power condition for arbitrary character substitutions, and the rank and spectral consequences for matrices. |
| argument | [Argument](#argument) | Rearrangement on the full torus, truncation through the first relation, smoothing on the original torus, the directional derivative with fewer terms, and the minor test. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Estimate (6) on the full torus for square integrability of the logarithm with a bound depending only on the number of terms after normalization. |

### Decision reviewed-character-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:07 |
| status | proved |
| reason | I accept both estimates. The frequency pairing only needs distinct labels up to a first relation. Beyond that depth the relation itself increases the volume available for smoothing, which gives the missing positive power in (7). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic and small-value bounds with the Lorentz or weak power condition for arbitrary character substitutions, and the rank and spectral consequences for matrices. |
| argument | [Argument](#argument) | Rearrangement on the full torus, truncation through the first relation, smoothing on the original torus, the directional derivative with fewer terms, and the minor test. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Estimate (6) on the full torus for square integrability of the logarithm with a bound depending only on the number of terms after normalization. |
| review | [R1918](../audits/reviews/Yin_R_A1918_v1.md#finding) | Independent review of both scalar estimates and the matrix consequences, including all dependencies between substituted characters and the uniform constants. |
