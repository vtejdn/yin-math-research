---
author: Yin
---
# Comparing a Haar lamp field with an invariant specialization on an arbitrary transitive set

The main agent developed this argument for Yin on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the Bernoulli crossed-product question in [A0007](../strategies/Yin_S_A0021.md#route).
The [period calculation in L98](../ledger/Yin_L_A0098_v1.md#period-comparison) used a finite cycle.
Here independent resampling and a trace on the stabilizer replace the finite cycle, including for nonamenable acting groups.

## Statement

Let \(K\) be a countable discrete group acting transitively on a nonempty countable set \(X\).
Write \(L=\mathbb Z^{(X)}\) additively, with \((ga)(x)=a(g^{-1}x)\), and let \(J=L\rtimes K\).
Fix a finite matrix
\[
 A=\sum_{a,g}A_{a,g}\,a g\in M_k(\mathbb C J).
\]
For \(1\le i\le k\) and \(x\in X\), set \(d_{ix}\) equal to the difference between the maximum and minimum of
\[
       \{0\}\cup\{a(x):\text{row }i\text{ of }A_{a,g}
                              \text{ is nonzero for some }g\}.
\]
Put \(D_A=\sum_{i,x}d_{ix}\), which is finite.

For \(\omega\in\mathbb T^X\), use \(\omega^a=\prod_x\omega_x^{a(x)}\) and put
\[
       (A_\omega\xi)(r)=\sum_{a,g} A_{a,g}\,\omega^{r^{-1}a}
                                         \xi(g^{-1}r)
       \quad\text{on }\ell^2(K)^k .
\]
For an invariant probability \(\nu\) on this shift space and \(\epsilon>0\), put
\[
 F_\epsilon(\nu)=\frac12\int
      \operatorname{Tr}_k\bigl[\log(A_\omega^* A_\omega+\epsilon I)\bigr]_{e,e}
                                                        \,d\nu(\omega).
\]
The trace here is unnormalized.
Let \(F(\nu)=\lim_{\epsilon\downarrow0}F_\epsilon(\nu)\), allowing \(-\infty\).
This convention counts a kernel of positive trace as a zero ordinary determinant.
The [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#contract) agrees with \(F\) on injective inputs.

Write \(\mu\) for the product of the uniform probabilities on the circles.
Then for every invariant \(\nu\),
\[
            F_\epsilon(\mu)\ \ge\ F_\epsilon(\nu)-D_A\log 2 .       \tag{1}
\]
The estimate passes to \(F\).
For any \(q\ge1\) let \(\mu_q\) be the product of the uniform measures on the \(q\)-th roots of unity.
For these measures the sharper estimate is
\[
            F_\epsilon(\mu)\ \ge\ F_\epsilon(\mu_q)
                                             -(D_A/q)\log 2.       \tag{2}
\]
No hypothesis of amenability, approximation by permutations, determinant class or integrality of ranks is used.

### Group-ring consequences

Let \(\pi:X\to Y\) be an equivariant surjection onto a \(K\)-set.
Send the lamp at \(x\) to the lamp at \(\pi(x)\), leaving \(K\) fixed, and denote the resulting matrix by \(\pi A\).
With \(\Delta\) the ordinary determinant,
\[
      \Delta_{J}(A)\ \ge\ 2^{-D_A}
                 \Delta_{\mathbb Z^{(Y)}\rtimes K}(\pi A).         \tag{3}
\]
One can also send all lamps to the identity and use the determinant over \(K\) on the right.
The same statement with constant \(2^{-D_A/q}\) holds for reducing the lamp group modulo \(q\) at every site and using the determinant over \((\mathbb Z/q)^{(X)}\rtimes K\).
In particular a single injective specialization of positive determinant in any of these cases forces injectivity and positive determinant upstairs.
Also the kernel dimension upstairs is no larger than the kernel dimension of any of these specializations.
For finite lamp reductions it is exactly the limit of their kernel dimensions as \(q\to\infty\).

## Argument

### Fourier coordinates and the effect of one site

Write group elements in the form \(r b\) with \(r\in K\) and \(b\in L\).
Left multiplication by \(a g\) gives \((gr)((gr)^{-1}a+b)\) in this notation.
Fourier transform on \(L\) gives precisely \(A_\omega\) with law \(\mu\).
The vector at the group identity becomes the constant field on the coordinate \(e\in K\).
The finite lamp reduction has the identical formula with law \(\mu_q\).
The quotient by \(\pi\) gives the invariant law obtained by repeating one independent Haar coordinate on each fiber.
Trivial lamps give the point mass at the all-one field.
This identifies all the required traces, including after continuous functional calculus.

Let \(o\in X\) and \(H=\operatorname{Stab}_K(o)\), so \(X=K/H\).
If the value of \(\omega\) changes at \(o\) only, the possible changed scalar rows are
\[
             (r,i)\qquad\text{such that }d_{i,ro}>0 .
\]
They form finitely many right-\(H\) orbits, with one orbit for each such pair \((i,x)\).
All input columns touched by these rows also lie in finitely many right-\(H\) orbits, by the finite list of \(g\)'s.
The entire matrices have a common norm bound \(M=\sum_{a,g}\|A_{a,g}\|\).

### Trace on the changed orbits

In the following construction the field of random labels, including any auxiliary randomness, has an \(H\)-invariant distribution.
Use bounded measurable operator fields covariant under right translation of the row and column indices by \(H\) with the corresponding relabeling of the environment.
More explicitly, moving indices \(r\) to \(rh\) and replacing \(\omega_x\) by \(\omega_{hx}\) leaves the displayed formula for the matrix entries unchanged at the moved indices.
This rule is used for the other label fields as well.
The bounded covariant fields form a von Neumann algebra, since they are the fixed fields under simultaneous translation inside the algebra of decomposable operators.
For operators supported on finitely many row and column orbits, the trace \(\mathfrak t\) sums the expected diagonal entries at one representative per scalar orbit.
In particular the projection onto each scalar orbit has trace one.
The definition is independent of representatives by invariance.
To see cyclicity, for two fields \(U,V\) on such a corner expand
\[
 \sum_{\alpha,\beta}\sum_{h\in H}
   \mathbb E[U_{\alpha,\beta h}V_{\beta h,\alpha}]
    =\sum_{\beta,\alpha}\sum_{h\in H}
   \mathbb E[V_{\beta,\alpha h^{-1}}U_{\alpha h^{-1},\beta}] .
\]
Here \(\alpha,\beta\) run over representatives including the scalar index.
The equality follows by translating by \(h^{-1}\), and Cauchy–Schwarz on the rows and columns justifies absolute summation.
This also gives the rectangular trace identity between any two finite corners, by using their union.
The trace is normal and faithful by the diagonal formula and invariance.

### Resampling

Start with \(\omega^0\) of law \(\nu\), and take independent fields of Haar labels and independent Bernoulli marks of parameter \(t\), all independent of \(\omega^0\).
At each marked site use the new Haar label and elsewhere keep the original label.
Call the resulting law \(\nu_t\).
It is \(K\)-invariant.
For a real polynomial \(f\) put \(B_\omega=A_\omega^*A_\omega\) and consider
\[
   \Phi_f(t)=\tfrac12\mathbb E_{\nu_t}
                   \operatorname{Tr}_k[f(B_\omega)]_{e,e}.
\]
This depends on finitely many marks.
Differentiating their product probabilities gives a sum over sites of the change in this expectation when one specified mark is forced to one instead of zero, with the other marks still of law \(t\).
This differentiation conditions on the entire original field and therefore does not require independence of its coordinates.

Write \(B_1,B_0\) for the two operators with the mark forced at \(o\).
Translate the contribution of the site \(x=ro\) by moving all indices \(s\) to \(sr\) and replacing each label field \(\omega_y\) by \(\omega_{ry}\).
The changed site becomes \(o\), the identity index becomes \(r\), and all other distributions agree by invariance.
Summing one \(r\) per coset gives
\[
             \Phi_f'(t)=\tfrac12\mathfrak t(f(B_1)-f(B_0)).         \tag{4}
\]
The difference is supported on finitely many orbits for each polynomial.
This follows by expanding the difference of powers, since \(B_1-B_0\) is supported on finitely many orbits and the matrices have finite propagation in the \(K\)-coordinate.

Let \(E\) denote the projection onto the possible changed rows and decompose
\[
       B_i=C+R_i^*R_i,\qquad
       C=A_i^*(1-E)A_i,\qquad R_i=EA_i .
\]
The field \(C\) is common to the two choices.
The following finite-corner version of (4) avoids taking a trace of a separate logarithm on infinitely many orbits.
For \(f(s)=\log(s+\epsilon)\), the derivative of \(F_\epsilon(\nu_t)\) is
\[
 \tfrac12\mathfrak t_E\log(I_E+R_1(C+\epsilon I)^{-1}R_1^*)
 -\tfrac12\mathfrak t_E\log(I_E+R_0(C+\epsilon I)^{-1}R_0^*).        \tag{5}
\]
Here \(\mathfrak t_E\) is the finite trace above restricted to \(E\).
To verify this first write the polynomial trace difference for each \(i\) relative to \(C\) as
\[
  \mathfrak t(f(C+R_i^*R_i)-f(C))
      =\int_0^1\mathfrak t_E(R_i f'(C+sR_i^*R_i)R_i^*)\,ds .
\]
Differentiate powers, using cyclicity and the rectangular trace identity on the finitely many orbits touched at each fixed degree.
Approximate the logarithm and its derivative uniformly on \([0,M^2]\) by polynomials and their derivatives, by integrating a polynomial approximation to \(1/(s+\epsilon)\).
The right sides converge uniformly in \(t\), since their errors are bounded by \(\mathfrak t_E(I_E)M^2\) times the derivative error.
The functions \(\Phi_f\) converge uniformly too, giving the derivative formula in the limit.
Putting \(Z=R_i(C+\epsilon I)^{-1}R_i^*\), the integrand in the limit is \(\mathfrak t_E(Z(I_E+sZ)^{-1})\) by the resolvent identity.
Integration gives (5).

### A local logarithmic comparison

Keep the mark at \(o\) forced to zero and multiply its original label by a deterministic \(z\) on the circle.
Write \(R(z)\) for the resulting changed rows and put
\[
    v(z)=\tfrac12\mathfrak t_E
          \log(I_E+R(z)(C+\epsilon I)^{-1}R(z)^*).
\]
The coefficient fields remain \(H\)-covariant since \(H\) fixes \(o\).
In (5) the second term is \(v(1)\) and the first is \(\int_{\mathbb T}v(z)\,dm(z)\) for uniform probability \(m\), since a fresh Haar multiplier gives a fresh uniform coordinate.
If the starting field is independent uniform on the \(q\)-th roots, one can replace the second term by \(q^{-1}\sum_{w^q=1}v(w)\).
Indeed, the label at the forced unmarked site is then uniform on those roots independently of all other labels.

Multiply each orbit row \((i,x)\) of \(R(z)\) by the unitary monomial removing the least exponent in its defining interval.
The value of \(v\) on the circle is unchanged by conjugation.
The new rows are polynomial of degrees at most \(d_{ix}\).
Denote the new polynomial times \((C+\epsilon I)^{-1/2}\) on the right by \(Y(z)\).
Thus \(v(z)=\tfrac12\mathfrak t_E\log(I_E+Y(z)Y(z)^*)\) on the circle and we use this expression to extend \(v\) to the plane.
The extension is nonnegative, smooth and subharmonic.
Indeed, with \(S=I_E+YY^*\), cyclic differentiation of the trace logarithm, justified by the resolvent integral, gives
\[
  2\partial_{\bar z}\partial_z v=
    \mathfrak t_E\big(S^{-1}Y'(I-Y^*S^{-1}Y)Y'^*\big)\ge0
\]
since \(I-Y^*S^{-1}Y=(I+Y^*Y)^{-1}\).
Only bounded operators occur, and every trace in this formula is on \(E\).
Scaling each row by \(\max(1,|z|)^{-d_{ix}}\) gives a uniformly bounded operator.
By operator monotonicity of the logarithm and the trace-one normalization on each orbit, \(v(z)\le C_\epsilon+D_A\log^+|z|\).
If \(E=0\) the derivative is zero and the estimates are immediate.

The planar Riesz measure \(\sigma=(2\pi)^{-1}\nabla^2 v\) has mass at most \(D_A\), with \(\nabla^2\) the Laplacian.
Indeed Jensen's formula on disks centered at zero bounds
\(\int_0^R\sigma(\{|a|<s\})\,ds/s\) by \(C_\epsilon+D_A\log R-v(0)\) for \(R>1\).
Bounding the integral below by \(\sigma(\{|a|<r\})\log(R/r)\) for \(R>r>0\) proves the mass bound.
By Poisson–Jensen on a disk of radius \(R>2\),
\[
  \frac1q\sum_{w^q=1}v(w)-\int_{\mathbb T}v\,dm
                          \le (D_A/q)\log 2 .                        \tag{6}
\]
In detail, the difference of the harmonic terms is \(O_\epsilon((1+\log R)/R)\) by the Poisson kernel estimate at radius one.
For each \(|a|<R\) the difference of the logarithmic kernels is
\[
 \frac1q\log|1-a^q|-\log\max(1,|a|)
     -\frac1q\sum_{w^q=1}\log|1-\bar a w/R^2|
     \le \frac{\log 2}{q}-\log(1-1/R).
\]
This uses the factorization of \(1-a^q\) and the circle mean of \(\log|z-a|\).
Integrating and sending \(R\) to infinity gives (6).

Apply (6) with \(q=1\) for a general initial law, and with the given \(q\) for the finite product law.
The lower bounds for the derivative in (5) hold for every \(t\).
Integrating from zero to one proves (1) and (2).

### Passing to the spectrum at zero

Monotone convergence after subtracting a constant upper bound gives the assertions about ordinary determinants.
Dividing \(F_\epsilon\) by \(\frac12\log\epsilon<0\) and sending \(\epsilon\downarrow0\) gives the expected kernel trace by dominated convergence, reversing the comparison.
For the finite lamp reductions \(\mu_q\to\mu\) on continuous cylinder functions, so all moments of the positive operators converge.
Their spectra lie in \([0,M^2]\), hence the measures converge weakly.
Upper semicontinuity of the mass at zero and the preceding lower bound for each finite reduction give convergence of the nullities.

The comparison allows arbitrary nonsofic \(K\) but needs a positive ordinary determinant at a specialization to prove positivity upstairs.
For example a difference of two distinct lamps may specialize to zero when both are identified.
The bound is in terms of the lamp exponents.
It is not a bound in the coefficient norm alone and does not establish the bound of one for a general wreath product.

## Current assessment

[Selected decision](#decision-reviewed-lamp-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:03 |
| status | open |
| reason | The resampling and stabilizer trace proof is ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform regularized comparison for invariant fields and roots of unity, including the quotient, determinant and kernel conclusions. |
| argument | [Argument](#argument) | One-site differentiation, trace on finite orbit corners, local subharmonic comparison and spectral limits. |
| support | [Period comparison in L98](../ledger/Yin_L_A0098_v1.md#period-comparison) | Motivation for the degree bound and the Poisson–Jensen mechanism, reproved here for the stabilizer trace. |

### Decision reviewed-lamp-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:43 |
| status | proved |
| reason | The stabilizer trace controls the cost of each resampling, and the integrated estimate and limiting arguments give the asserted determinant and rank comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform regularized comparison for invariant fields and roots of unity, including the quotient, determinant and kernel conclusions. |
| argument | [Argument](#argument) | One-site differentiation, trace on finite orbit corners, local subharmonic comparison and spectral limits. |
| support | [Period comparison in L98](../ledger/Yin_L_A0098_v1.md#period-comparison) | Motivation for the degree bound and the Poisson–Jensen mechanism, reproved here for the stabilizer trace. |
| review | [Independent finding R409](../audits/reviews/Yin_R_A0409_v1.md#lamp-comparison) | Full comparison, the cyclic improvement, the limits and the distinction between ordinary and omitted-zero logarithms. |
