---
author: Yin
---
# Independent review of the Fourier bounds for finite sections

## Finding

At 2026-12-31T06:26 UTC I found the full [statement](../../claims/Yin_C_A2686_v2.md#statement) and [argument](../../claims/Yin_C_A2686_v2.md#argument) of C2686 v2 correct, including the simultaneous tests and the conditional applications.
I reviewed the fixed text in an isolated agent context for Yin, outside proof development, with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs identified below and the applicable rules.
I received no earlier findings, development discussion or author defense.

### The finite inequalities

For each fixed letter \(s\), left multiplication sends the distinct input cosets to distinct output cosets.
Thus each letter contributes at most \(|Y_s|\) per row and per column in coefficient sum norm, including after any homomorphism of \(H\).
These bounds give the operator norm bound \(K\) and a row sum bound \(2^j\) for \(P_j\).
The disjoint output cosets identify the trial norm with \(\|TV\|_2\) even for von Neumann algebra entries.
Pairing \(P_j\ge I-jT^*T/K^2\) with \(R\ge0\) under the trace needs no commutation.
On a separated column the diagonal Gram entry is \(t_0 I\), so \(P_j\le I-T^*T/K^2\) bounds the diagonal contribution by \(D(1-\alpha\eta)\).

Going from input \(y\) through \(z\) to input \(x\) gives the label \(w_x^{-1}s^{-1}z\,z^{-1}t w_y\) for forward letter \(t\) and reversed letter \(s\).
Concatenation cancels the intermediate representatives.
Two distinct products \(u,v\) in this entry therefore give \(uv^{-1}\in w_x H w_x^{-1}\setminus\{e\}\), of length at most \(4j\).
This tests the row \(x\), including comparisons with empty walks.
At most \(\sum_{i=1}^{4j}(2K)^i\le(2K)^{4j+1}\) words need testing.
In every unexceptional row each entry has at most one collected label, so its coefficient sum norm survives as the trace Hilbert norm in every image.
Exceptional rows cost at most \(Na_j4^j\) in the sum of squared entry norms.
The reversed entries \(R_{yx}\) supply exactly the same ordered sum \(M\) after exchanging indices.
Squaring the off-diagonal Cauchy–Schwarz bound and dividing by \(D^2\) gives (1), including \(M=0\).

For squared singular value \(u\ge K^2/\sqrt j\) the power is at most \(e^{-2\sqrt j}\).
The positive spectrum below this threshold costs at least \((\log j)/4\) per unit mass in the logarithmic deficit.
Its available total deficit over all positive values, normalized by \(N\), is \((1-\kappa_\rho)\log K-\mathcal P(T_\rho)/N\).
Since \(K\ge1\), adding the zero atom separately yields (2), even at infinite deficit.

For (3) the [C1474 section](../../claims/Yin_C_A1474_v1.md#a-whole-row-section) for \(Y^*\) sends the row index \(Hw_x^{-1}\) by right multiplication with \(s^{-1}\) to \(Hz_y^{-1}\).
The coefficient \(Y_s w_x^{-1}s^{-1}z_y\) is the corresponding adjoint term, with only zero columns potentially added by the identity displacement.
Changing representatives on either side acts by unitaries.
Injectivity on the full space implies injectivity on the selected input cosets, giving rank \(N\) for \(T\) and \(T^*\).
In [C1477 (1)](../../claims/Yin_C_A1477_v1.md#two-finite-bounds) the first bound has \(p=b=s=N\) and \(r=1\) in that claim's notation.
The correction is zero and both positive logarithmic parts are finite.
This gives the asserted upper bound on the scalar logarithm and hence (4) when \(\Delta>0\).

### Varying the trial matrices

The upper bound after division in (1) is independent of the width and choice of \(V\), so each supremum may be taken separately, including the empty class.
After subtracting the kernel contribution at each \(j\), the sum of the weighted powers in (6) is bounded on \(0<u\le K^2\) by \(\log(K^2/u)\) since \(1-(1-u/K^2)^2\ge u/K^2\).
Integrating this bound gives twice the positive-spectrum deficit above.
For (7), the zero extension of \(F^{1/2}\) gives an admissible finite width trial when \(F\ne0\).
Functional calculus gives \(D(\alpha\eta-j\epsilon/K^2)=\eta\,\mathrm t(F^2)>0\).
Equation (1) then forces \(M>0\), while summing all squared Fourier coefficients gives \(M\le\mathrm t(F^2)\).
The quotient is \(\eta^2\mathrm t(F^2)^2/(NM)\), proving the lower bound.
If \(F=0\) or the separated list is empty, nonnegativity suffices.

### Limits and group images

For fixed \(j\), integrality gives \(\eta\ge K^{-2}\), so the lower limit of the left side in (1) is at least \(K^{-4}\).
With \(\Delta\le C\) and \(\mathcal P(T_\rho)/N\ge L\), the remaining error after taking the lower limit is at most \(e^{-2\sqrt j}+4(\log K-L)/\log j\) in the bound for \(\kappa_\rho\).
Sending \(j\) to infinity gives (5).
The integral Gram characteristic polynomial gives \(L=0\) for the numerical test, including the empty product case.
The [sofic determinant argument of C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) applies to the square integral Gram matrix over \(\rho(H)\), doubling the omitted-zero logarithm.
Restriction to the support subgroup and passage to the ambient image space preserve the regular law by right cosets.
The common bound \(L=0\) gives uniformity, and rational elimination gives the claimed eventual dimension with the factor \(1/2\).

If \(j\) varies as in the divergence test, the positive part in (1) is eventually at least \(1/(2K^2)\), so \(\Delta>0\).
The loss in (4) is at least \((\log j)/(16K^4\Delta)\) before the two vanishing error terms.
This diverges under the stated growth assumption.
With bounded integral coefficient sum a subsequence also fixes the list of coefficients, hence a formal scalar template on the support generators.
For fixed \(G,Y\) the upper bounds force the single value \(-\infty\).

For the [C2575 section](../../claims/Yin_C_A2575_v1.md#the-full-section) with at least two inputs, every position \(y\) belongs to a nonidentity right translate \(F x^{-1}y\) by choosing \(x\in F\) different from \(y\).
The two-edge closed walk there equates parallel labels as in [C2680](../../claims/Yin_C_A2680_v1.md#separation-of-the-labels-and-sites).
Thus the position projection preserves the collected support, separates the inputs and kills \(H_e\).
At the [independent coordinates of C2682](../../claims/Yin_C_A2682_v1.md#counting-repeated-coefficients) the conjugates at different sites intersect only at the identity, so one may take \(b=1\).
Coordinatewise maps commute with the shift.
For any projection killing \(H\), distinct projected support elements ensure separation by right cancellation.
For a projection \(R\), each discarded diagonal has trace at most one, giving the stated sufficient condition on their number.

After clearing denominators the numerical kernel gives a nonzero right factor at distinct projected inputs.
For a general extension \(\pi\), the embedding \(f\mapsto\sum_x\pi(w_x)f_x\) from the sum of copies of \(\ell^2(\rho(H))\) is isometric by disjointness.
Multiplication by \(\pi(Y)\) factors through \(T_\rho\) on this input even if output cosets coincide.
With \(\pi(Y)\ne0\) and nonzero kernel, faithfulness gives scalar nullity strictly between zero and one.
For torsion-free \(P\) this violates complex strong Atiyah, precisely the conditional premise of [C1114](../../claims/Yin_C_A1114_v1.md#statement).
Its divergent integral matrix may live on a different torsion-free group.

In the final shift example the only unseparated site is zero, where \((1-g)\sum_{i=0}^{N-1}g^i=1-g^N\).
Orthogonality gives \(D=N\), \(\epsilon=2/N\), \(M=\alpha=0\), and all nonidentity words tested stabilize at most that site.
The other numerical columns have disjoint two-point supports, so the nullity is exactly one despite injectivity of \(1-g\) on the infinite translation orbits.
This verifies the failure of the density conclusion without separated mass.

### Sources and limits

The identified local inputs cover the substantive uses above.
I found no missing source for a step in C2686 v2.
I checked C1114 at its statement and [C2685](../../claims/Yin_C_A2685_v1.md#a-partition-estimate) only for the introductory comparison.
This review covers the applications of the cited inputs and does not recertify their entire proofs or external sources.
No sequence realizing the conditional hypotheses or resolution of the full Task follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2686_v2.md#statement) | All hypotheses, estimates (1)–(7), simultaneous choices, limiting quantifiers, conditional group applications and separated mass requirement. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2686_v2.md#argument) | Whole proof, including walk orientation, constants, trace normalization, section and image maps, direct dependency uses and the shift example. |
