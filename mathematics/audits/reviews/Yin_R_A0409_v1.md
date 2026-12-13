---
author: Yin
---
# Independent review of the determinant comparison for transitive lamp actions

<a id="lamp-comparison"></a>
## Comparison and spectral consequences

At 2026-12-13T17:08 UTC a separate reviewing agent for Yin checked the entire statement and argument of [C468 v1](../../claims/Yin_C_A0468_v1.md#statement), Git blob 367f71891951142fb5d79314c630e7049f9ac25b, under its initial open decision.
The reviewer had no part in developing the proof and received the fixed candidate and its scope without development dialogue, defenses or prior verdicts.
The reviewer formed the mathematical finding directly from the candidate, its declared background and the two Task contracts before consulting supporting source records.

**Mathematical finding.**
The proof establishes (1) for every invariant probability and (2) for independent uniform roots of each integer order \(q\ge1\), with the stated constants and all the group-ring consequences.
This includes infinite stabilizers, dependent coordinates in (1), and singular matrices under the ordinary determinant convention.

### Fourier coordinates, trace and differentiation

The character \(b\mapsto\omega^b\) on the lamp factor of \(rb\) gives the phase \(\omega^{r^{-1}a}\) in output row \(r\), since the input row is \(g^{-1}r\).
The characters indexed by finitely supported exponents span the cylinder trigonometric polynomials, which are dense in the product \(L^2\) space.
The identity vector therefore gives the integrated \(e,e\) entry with matrix mass \(k\).
Pullback under the lamp quotient repeats characters along the fibers of \(\pi\), and reduction modulo \(q\) gives the product of the uniform root laws, including the trivial law at \(q=1\).

The exponent at \(o\) in row \(r\) is \(a(ro)\).
The rows for a given scalar index \(i\) and site \(ro=x\) constitute one orbit \(rH\), and each left shift sends such an orbit onto another one.
Under \(r\mapsto rh\) the exponent \(a(rhy)\) pairs with the relabeled coordinate \(\omega_{hy}\), so the change of variables preserves entries.
The forced environment at \(o\) retains this invariance for \(h\in H\).
On a finite union of orbits the diagonal functional is a finite sum of vector states, hence normal.
For a positive field, zero trace forces all representative diagonal entries to vanish almost surely, then all entries by invariance, countability and positivity.
In the product trace the absolute sum over \(h\) for each pair of representatives is bounded by the product of the two operator norm bounds by Cauchy–Schwarz.
Translation by \(h^{-1}\) and inversion in \(H\) thus give cyclicity, including the rectangular identity by embedding both corners in their union.

For each fixed polynomial the identity entry depends on finitely many labels and marks.
Differentiation of the mark probabilities holds conditionally on the entire original field.
Moving \(x=ro\) to \(o\) moves the diagonal entry at \(e\) to \(r\), giving one term per orbit in (4) with no stabilizer factor.
Each term in the difference of powers contains a changed factor and has finite orbit support by the left shifts just checked.
The same support argument applies to the differentiated powers along \(C+sR_i^*R_i\).
Every such positive operator is at most \(B_i\le M^2 I\) for \(0\le s\le1\).
Consequently the uniform approximation errors for the functions and their derivatives are controlled respectively by \(k/2\) and \(\mathfrak t_E(I_E)M^2\) times the corresponding scalar errors.
This gives uniform convergence through the endpoints of the mark interval for each fixed \(\epsilon>0\).
The resolvent compression is \(Z(I_E+sZ)^{-1}\), whose integral in \(s\) is \(\log(I_E+Z)\).
Thus (5) uses only finite traces even when \(X\) is infinite.
If \(E=0\), including \(A=0\), the derivative vanishes.

### The cost of resampling

A Haar multiplier makes the selected coordinate uniform conditionally on all original labels and the other marks.
The root average in the unmarked term uses the extra independence of the original root labels.
Multiplication by the monomial on each orbit is unitary on the circle, and \(C\) is independent of the multiplier.
The polynomial \(Y\) therefore has the stated row degrees even if the original exponents have both signs.
In the mixed derivative the trace is the trace of \(WW^*\) for
\[
 W=S^{-1/2}Y'(I+Y^*Y)^{-1/2}.
\]
The inverse square roots are bounded, and the resolvent derivatives for the trace logarithm are norm integrable locally in \(z\) since \(S\ge I_E\).
For the diagonal orbit weights \(P_{ix}=\max(1,|z|)^{d_{ix}}\), the bound on \(P^{-1}Y\) gives \(S\le c_\epsilon P^2\).
Each orbit has trace one, so the factor \(1/2\) in \(v\) gives exactly \(D_A\) as the upper logarithmic growth coefficient.

The disk formula at zero gives the integrated mass bound in the argument.
Letting the outer radius grow with the inner radius fixed bounds the mass of each inner disk by \(D_A\).
The logarithmic singularities at the sample points are integrable against the smooth density of \(\sigma\), also after circle averaging by local integrability and rotation invariance of area.
The root product has modulus \(|1-a^q|\le2\max(1,|a|)^q\), whereas the reflected factor has modulus at least \(1-1/R\) and logarithmic circle mean zero.
The Poisson kernel differs from one by \(O(1/R)\) on the unit circle, and \(0\le v\le C_\epsilon+D_A\log R\) on the outer boundary.
Both error terms thus vanish as \(R\) grows, yielding (6) with the factor \(1/q\).
Subtracting the unmarked value from the Haar mean gives the lower bound on the derivative, and integrating over \(0\le t\le1\) gives the claimed direction of both comparisons.

### Spectral limits and scope

On the common spectral interval the regularized logarithms decrease from a finite upper bound as \(\epsilon\downarrow0\).
Their limit gives the ordinary log determinant, allowing \(-\infty\), and exponentiation gives (3) and its variants.
Faithfulness of the group trace makes positivity upstairs sufficient for injectivity.
For \(0<\epsilon<e^{-1}\), the ratio \(\log(s+\epsilon)/\log\epsilon\) on \([0,M^2]\) is bounded in absolute value by \(1+\log(1+M^2)\) and tends to the indicator of zero.
The negative denominator reverses the inequality and the additive cost tends to zero after division.
Thus each specialized nullity dominates the original one.
Under the root laws every moment converges by the continuous cylinder calculation, giving weak convergence on the common compact interval.
The closed singleton at zero gives the reverse upper bound on the limsup of the nullities.

For an injective input the logarithm agrees with the omitted-zero convention of A0006.
A singular specialization can give a vacuous determinant bound, and the exponent widths can grow with fixed coefficient norm.
The argument neither settles the full lower-bound hierarchy in A0006 nor establishes the threshold one or the implication to soficity in A0007.

### Source coverage

The [period calculation](../../ledger/Yin_L_A0098_v1.md#period-comparison) supplies the indicated motivation.
The proof checks the degree and disk estimates afresh and uses no finite-period theorem or assumption on the coefficient group from that material.
The [Den09 normalization record](../literature/Den09/Yin_U001.md#fk-determinant) agrees with the regularization used here.
For the operator logarithm the resolvent integral in the [local calculation accompanying HP03](../literature/HP03/Yin_U001.md#hp03-u001) applies on each compact positive spectral interval.
Order reversal of the shifted inverses follows by conjugating by the smaller positive operator's inverse square root, giving monotonicity of the logarithm on this corner directly.
No finite-dimensional Jensen theorem is used on the infinite Hilbert space.

For the classical disk formulas I checked [Saf10, arXiv v1](../../literature/pdf/Saf10--arxiv-v1.pdf), printed p. 173 (1.17), p. 179 (2.3)–(2.4), pp. 180–181 Theorem 2.4, (2.7)–(2.8) and the Green identity in the footnote.
I accept these identities in the smooth disk case used here.
The source uses \(\log(1/|z-a|)\) for the potential of a point mass and the superharmonic function is \(-v\), so its density is \(\nabla^2v/(2\pi)\).
The disk kernel \(\log|R(z-a)/(R^2-\bar a z)|\) has zero boundary values and the required positive logarithmic pole coefficient.
The harmonic boundary term consequently has the Poisson normalization just checked.
These checks cover the classical inputs and their application, without a separate audit of the general source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Comparison](#lamp-comparison) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Comparison](#lamp-comparison) | [Statement](../../claims/Yin_C_A0468_v1.md#statement) | All invariant laws, product root laws, determinants and nullities. |
| [Comparison](#lamp-comparison) | [Argument](../../claims/Yin_C_A0468_v1.md#argument) | Whole proof from the Fourier action through (4)–(6) and the spectral limits. |
| [Comparison](#lamp-comparison) | [Initial decision](../../claims/Yin_C_A0468_v1.md#decision-initial) | Open candidate and its selected statement, argument and supporting calculation. |
| [Comparison](#lamp-comparison) | [Period comparison](../../ledger/Yin_L_A0098_v1.md#period-comparison) | Degree count and disk argument as motivation only. |
| [Comparison](#lamp-comparison) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, omitted-zero distinction and limits of the lower bound. |
| [Comparison](#lamp-comparison) | [A0007 contract](../../tasks/Yin_T_A0007_v1.md#contract) | Threshold one and scope of the soficity question. |
| [Comparison](#lamp-comparison) | [Den09](../literature/Den09/Yin_U001.md#fk-determinant) | Ordinary determinant and the factor one half for the squared operator. |
| [Comparison](#lamp-comparison) | [HP03 local calculation](../literature/HP03/Yin_U001.md#hp03-u001) | Resolvent integral for the logarithm. |
| [Comparison](#lamp-comparison) | [Saf10 v1](../../literature/pdf/Saf10--arxiv-v1.pdf) | Printed pp. 173 and 179–181, circle mean, disk Poisson kernel and smooth Riesz density. |
