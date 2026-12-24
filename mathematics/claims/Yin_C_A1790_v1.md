---
author: Yin
---

# Uniform logarithmic tails over all torsion-free abelian kernels and all cyclic actions

For a sum on two levels of an infinite cyclic extension of a torsion-free abelian group, the number of terms on each level controls a logarithmic moment strictly above one.
The group, the action, the exponents and the relative scale of the two weights can all vary.
The main estimate counts how many Fourier characters of a short polynomial can lie in one orbit of the action.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the stationary comparison of C1789](Yin_C_A1789_v1.md#statement).
For the sparse sublevel estimate compare the [circle theorem of Nazarov, Theorem 1.4, p. 14](../literature/pdf/Naz93.pdf#page=12) and the [weaker exponent in C1614](Yin_C_A1614_v1.md#a-power-bound-independent-of-the-exponents).
I give a direct proof of the required bound.

## Statement

Let \(H\) be any discrete torsion-free abelian group and let \(u\) generate an infinite cyclic group acting on it by any automorphism.
Use the regular probability trace on \(H\rtimes\langle u\rangle\).
Fix \(s\ge2\) and take
\[
           X=f-u g,\qquad f,g\in\mathbb C H ,
\]
where each coefficient polynomial has at most \(s\) terms, and at least one of the two is nonzero.
Let \(b\) be the largest modulus of all group coefficients of \(X\).
Set
\[
        \beta_s=\frac{1}{2(s-1)^2},\qquad p_s=\frac1{1-\beta_s},
        \qquad l_s=4\mathbf1_{\{s=2\}}.
\]
There is a constant depending only on \(s\) such that for every \(t\ge2\)
\[
       \boxed{\quad \tau\mathbf1_{[0,b e^{-t}]}(|X|)
                       \le C_s t^{-p_s}(1+\log t)^{l_s}.\quad}        \tag{1}
\]
In particular \(X\) is injective.
For \(0<p<p_s\) the \(p\)-th moments of \((-\log(|X|/b))_+\) are uniformly bounded and uniformly integrable.
For Gaussian integer coefficients \(\tau\log|X|\ge0\).
The assertions for one operator apply in any ambient group and after unitary translations, in particular on any two levels of the infinite cyclic quotient.

### A bound for the weight alone

On the compact dual of \(H\) with Haar probability let \(\sigma\) be the dual action in the convention of C1789.
Write \(S_n\) for the sum along \(n\) successive iterates, and put a bar over a function for the invariant conditional expectation.
For any nonzero \(f\) as above, \(F=\log|f|\) satisfies
\[
     \left\|\frac{S_n(F-\bar F)}n\right\|_2
          \le C_s n^{-\beta_s}(1+\log n)^{\mathbf1_{\{s=2\}}}.          \tag{2}
\]
For \(f,g\) both nonzero, \(G=\log|g|\), we consequently have
\[
  0\le\frac1n\mathbb E\max(S_n F,S_n G)-\tau\log|X|
              \le C_s n^{-\beta_s}(1+\log n)^{\mathbf1_{\{s=2\}}}.      \tag{3}
\]

## Argument

### Sublevel sets independent of the frequencies

For this step normalize the largest coefficient modulus of \(f\) to one.
We show with \(a=1/(s-1)\) that
\[
                \Pr\{|f|\le x\}\le C_s x^a,\qquad 0<x\le1 .           \tag{4}
\]
The support generates a free abelian group of finite rank, with the same Haar law by checking the integrals of characters.
Choose a circle direction on that torus making all exponents distinct, possible by avoiding finitely many proper hyperplanes in the integer lattice.
Integrating on its translates reduces (4) to a univariate Laurent polynomial with distinct frequencies and the same coefficient moduli.

For one term the result is immediate.
For \(m\ge2\) terms use induction with exponent \(1/(m-1)\).
Multiply by a monomial so one extreme frequency is zero and a term of modulus one has absolute frequency at least \(D/2\), with \(D\) the span of the frequencies.
Write \(P\) for the resulting function of the angle in radians.
Its derivative divided by \(D\) has at most \(m-1\) terms and a coefficient of modulus at least \(1/2\).
For \(m=2\) the derivative has constant modulus \(D\).
For \(m>2\) the exceptional set \(|P'|<D y\) has measure at most \(C_m y^{1/(m-2)}\) by induction, for \(0<y\le1\), increasing the constant for \(y\ge1/2\).

On the rest, the real or imaginary part has derivative of modulus at least \(D y/\sqrt2\).
Each nonconstant part has at most \(2D+1\) intervals of monotonicity on one period, by the zero count for its trigonometric derivative.
On each such interval the integral of the absolute derivative over the portion where that part has modulus at most \(x\) is at most \(2x\).
Thus the measure where \(|P|\le x\) and \(|P'|\ge D y\) is at most \(C x/y\).
Take \(y=x^{(m-2)/(m-1)}\) for \(m>2\) and one for \(m=2\).
This proves (4), including the bound when the actual number of terms is smaller than \(s\).

### Short Fourier approximations

The normalization above gives \(|f|\le s\).
Write \(|f|=s\sin(\theta/2)\) with \(0\le\theta\le\pi\).
For an integer \(R\ge1\) put
\[
         P_R=\log(s/2)-\sum_{j=1}^R \frac{\cos(j\theta)}{j}.
\]
It is a polynomial of degree at most \(R\) in \(|f|^2\), by the cosine recurrence.
Its Fourier support has at most \((2R+1)^{s-1}\) characters since differences of the support labels are generated by the differences from one fixed label, with each resulting exponent between \(-R\) and \(R\).
We have
\[
                 \|F-P_R\|_2\le C_s R^{-a/2},\qquad
                 \|P_R\|_\infty\le C_s(1+\log R).                     \tag{5}
\]
Indeed the infinite cosine expansion follows from \(\log|1-e^{i\theta}|\) by radial limits of the power series.
For \(|f|\ge1/R\) summation by parts using the bounded geometric sums gives error at most \(C_s/(R|f|)\).
On \(|f|<1/R\) use \(\theta\le\pi |f|/s\) and
\(\sum_{j\le R}(1-\cos(j\theta))/j=O(1)\) to obtain the error bound \(C_s+|\log(R|f|)|\).
Squaring and integrating over dyadic ranges of \(R|f|\) proves (5) since \(0<a\le1\).
The same bounds give
\[
         \|F-P_R\|_1\le C_s R^{-a}(1+\mathbf1_{\{a=1\}}\log R) .      \tag{6}
\]

### How many frequencies can add along an orbit

For any finite Fourier polynomial \(P\) let \(m(P)\) be the largest number of its frequencies in one orbit of the automorphism of \(H\).
Then
\[
           \|S_n(P-\bar P)/n\|_2
                    \le \min(1,\sqrt{m(P)/n})\,\|P\|_2 .              \tag{7}
\]
The contraction bound follows by orthogonal projection and averaging.
On an infinite orbit the average of a single character has norm \(1/\sqrt n\) by orthogonality and its invariant projection vanishes.
On a finite orbit of length \(q\), subtracting the invariant projection cancels all full cycles.
The remaining sum before projection has norm the square root of the remainder of \(n\) modulo \(q\), at most \(\sqrt n\).
These descriptions of the invariant projection follow either by averaging or by constancy of invariant Fourier coefficients along an orbit.
Use the triangle inequality and Cauchy–Schwarz on each orbit and orthogonality between the orbits to obtain (7).

Apply (7) to \(P_1\) and to the differences \(P_{2^j}-P_{2^{j-1}}\) for \(j\ge1\).
By (5) the norms of the differences are at most \(C_s 2^{-ja/2}\).
Their support size is \(O_s(2^{j(s-1)})\).
Thus the left side in (2) is bounded by
\[
           C_s\sum_{j\ge0} 2^{-ja/2}\min(1,2^{j(s-1)/2}/\sqrt n).
\]
Splitting at \(2^{j(s-1)}=n\) gives (2), since \(a=s-1\) only for \(s=2\).
Normalization adds a constant to \(F\) and does not change the centered average.

### The two levels

Fourier transformation on the abelian kernel gives the system of [C1789](Yin_C_A1789_v1.md#statement).
Indeed moving powers of \(u\) past a kernel element applies the automorphism, and the regular trace kills nonzero degrees and integrates the coefficient at degree zero.
This identifies all the moments of the bounded Gram operator and hence its law.
One can restrict throughout to the countable invariant subgroup generated by all translates of the finite supports.

For one nonzero weight only, (1) follows immediately from (4).
Otherwise scale both weights by \(1/(sb)\), using the larger one in coefficient modulus as the first, reversing the shift by unitary multiplication when necessary.
This makes both bounded by one and gives the exponential estimate for the first weight in [C1789 (3)](Yin_C_A1789_v1.md#statement) with positive rate \(a\), by (4).
By (2) the centered sum of the difference has variance
\[
                 V_n\le C_s n^{2-2\beta_s}
                             (1+\log n)^{2\mathbf1_{\{s=2\}}}.
\]
Thus C1789 gives (1) after undoing the scale, since \(b e^{-t}\le sb e^{-t}\).
Integration of the tail gives the stated uniform moment bounds, also at some higher power for each \(p<p_s\), proving uniform integrability.
The logarithm formula in C1789 is unchanged in form after rescaling, with the constant added back to both log weights.
Conditional Jensen gives the first inequality in (3), and (2) for the two weights gives the second by the Lipschitz bound for the maximum.

For Gaussian integer coefficients each nonzero polynomial has mean logarithm at least zero.
Indeed use the circle direction in (4), shift the lowest frequency to zero and apply the [ordinary circle mean formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) with the resulting constant term of modulus at least one.
The determinant formula dominates either mean.
Finally subgroup inclusion preserves regular traces on group polynomials, and any two levels become \(0\) and a nonzero power of the generator by translation.
Use that power as the infinite cyclic generator of the corresponding subgroup.

## Current assessment

[Selected decision](#decision-reviewed-uniform-levels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:45 |
| status | open |
| reason | The exponents, uniformity in all coefficients and actions, and determinant comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments above one, a tail bound and block approximation using only the number of terms per level. |
| argument | [Argument](#argument) | A circle estimate, cosine truncations of logarithms, orthogonality on orbits and the stationary two-weight bound. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Formula for the logarithm and estimate (3) for the exponent \(\beta_s\) and positive decay rate \(1/(s-1)\). |
| dependency | [Den09 U1](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Ordinary circle mean formula for the extreme coefficient on each translate. |

### Decision reviewed-uniform-levels

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:48 |
| status | proved |
| reason | I accept the proof. The orbit estimate includes incomplete finite periods, and normalizing the larger weight keeps the endpoint bound uniform even when the other scale tends to zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments above one, a tail bound and block approximation using only the number of terms per level. |
| argument | [Argument](#argument) | A circle estimate, cosine truncations of logarithms, orthogonality on orbits and the stationary two-weight bound. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Formula for the logarithm and estimate (3) for the exponent \(\beta_s\) and positive decay rate \(1/(s-1)\). |
| dependency | [Den09 U1](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Ordinary circle mean formula for the extreme coefficient on each translate. |
| review | [R1752](../audits/reviews/Yin_R_A1752_v1.md#finding) | Independent inspection of the full statement, sparse comparison, two truncation errors, orbit estimates and transfer to the singular law. |
