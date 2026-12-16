---
author: Yin
---

# Independent review of Brown convergence and the scalar offset for complex Wigner sums

## Finding

At 2026-12-15T21:39 UTC I independently checked the statement and entire argument of the [F0455 v1 candidate of 2026-12-15T21:37 UTC](../../claims/Yin_C_F0455_v1.md#decision-linear-candidate) for Yin.
I worked in an isolated Codex context outside proof development.
I formed my initial findings from the candidate, relevant Task scope, mathematical inputs and applicable rules before comparing the earlier reviews of those inputs.
I received no proposer discussion or defenses.

The deductions establish (1), the mean and moment conclusions, the affine transfer, both offset criteria and (2) given the stated [isolated first direction](../../claims/Yin_C_F0454_v1.md#statement).
I checked the applicability of that input and leave its proof to the separate review of F0454 v1.
For each fixed coefficient tuple and coupling there is one almost-sure event for the full sequence.
The weak limit needs no logarithmic diagonal bound.
The potential conclusions concern planar norms, with the scalar adjustment or the stated criterion for removing it.
This is an intermediate finding for F0012.

### The two tests on the same ordinary block

Discarding inactive colors preserves the within-size product law.
The off-diagonal squared Hilbert–Schmidt norm has expectation \(n-1\) by centering, independence and coefficient normalization.
Thus failure of \(\|X^\circ\|\le n^2\) has probability at most \((n-1)n^{-4}\), summable without any cross-size hypothesis.
The site estimates give \(k=|T|=o(n)\) and ordinary diagonal moduli at most one, so \(\|P\|\le n^2+1+R\le n^3\) eventually.
This uses fixed exponent three in F0448, including when \(T\) is empty.
The loss bound in F0451 gives \(\int\ell_{h+1}\le (h+1)^{-1}\int\sum_j\ell_j=o(n)\).

One selection in F0451 has both the simultaneous approximations and \(\max |v_j|=o(n\log n)\), as required by F0452 and F0454.
The total area of the original disks is bounded.
Thus the sum of all relative point losses times their respective disk areas tends to zero, and the discarded disks cost another \(o(1)\) in area.
Every remaining annular point can use the tests from one common disk.
The subspaces may depend on that lattice selection and the sample.
Their sums across the two estimates are fixed over the spectral disk.
Conjugating the transpose vectors gives adjoint residuals and preserves the distance bounds to the conjugated spaces.
Including \(\operatorname{ran}X_{O,T}\) costs at most \(k\) dimensions, and adding at most \(h\) dimensions to \(V\) leaves both dimensions at most \(50\eta n+o(n)<N\).
The lower test of F0448 uses the same \(F\) as its upper and variation estimates.

For \(t\ge2(v_2-v_1)^++an\), F0454 with tolerance \(a\) gives the first distance bounds directly.
Otherwise, writing \(w=n/b^{40}\), the two lattice errors give
\[
 \ell_1\le t^++2w\le 2(v_2-v_1)^++an+2w
          \le 2\ell_2+an+6w .
\]
Thus half the first loss exceeds \(\ell_2\) by at most \(an/2+3w\), absorbed by \(u\) in the candidate.
F0452 applies also at index one with threshold \(\ell_2\).
For \(j\ge2\) it bounds the entire unit sphere in the first \(j\) singular space.
Whenever the nontrivial residual test is needed, \(\ell_j>0\) and the residual there is bounded by \(s_j=e^{-\ell_j}\).
The same reasoning applies on each side at index one, even if a singular basis has ties.

At fixed parameters the integrated errors beyond \(2an\) in normalized area are bounded by a constant times
\[
       h n/b^2+b^{-1}\int\sum_j\ell_j\,dm_R+h\log n=o(n).
\]
The upper estimate adds \(o(n)\) by the bound on \(\ell_{h+1}\).
The variation cost divided by \(n\) is at most \(C_R\eta+o(1)\), with \(C_R\) independent of the three small parameters.
Charging one off the good set gives
\[
 \limsup_n\inf_{A\in\mathbb R}
   \int\min(1,|L_h/n-A|)\,dm_R\le C_R\eta+2a+r^2/R^2.
\]
Countably many fixed triples tending to zero and integer radii suffice.
The positive part of an approximate minimizing constant only improves the cost since \(L_h\ge0\).
This produces convergence in area on each disk without requiring the constants to be measurable in the sample.

### Identification of the limit

Substituting \(U_n=V_{\mu_n}+\ell(\mu_n)\) into the Schur limit gives \(V_{\mu_n}-V_\mu-B_n\to0\) in area with \(B_n=a_n-A_n'-\ell(\mu_n)+\ell(\mu)\).
Uniform \(L^1\) bounds on the two centered functions force \(B_n\) bounded on that path, since eventually the error is at most one on half the disk.
The resulting uniform \(L^2\) bound gives \(L^1\) convergence by splitting at each fixed positive tolerance.
On every smooth test supported inside the disk the constant disappears under \(\Delta/(2\pi)\).
Factoring the polynomial counts its zeros with their algebraic multiplicities, and the free potential gives the Brown probability.
Smooth cutoffs capturing all but arbitrarily little of its mass give tightness, so the convergence is weak and bounded convergence gives the mean assertion.

For bounded \(x\) the Brown support lies in \(\{|z|\le\|x\|\}\).
Indeed where \(z-x\) is invertible, differentiation under the trace gives \(2\partial_z U=\tau((z-x)^{-1})\).
For the positive invertible \(B=(z-x)^*(z-x)\), the derivative of \(\tau\log B\) is \(\tau(B^{-1}\partial_z B)\) by the local norm-convergent logarithm series after scalar rescaling and trace cyclicity.
Thus the potential is harmonic outside that disk.

The centered kernel of F0393 is bounded and continuous into every finite disk \(L^p\), including its zero limit at infinity.
Weak convergence hence gives norm convergence of the centered functions and forces \(B_n\to0\).
The bounded continuous test \(\min(\log^+|y|,\log R_0)\) has limit integral \(\ell(\mu)\), giving \(c_n=a_n-A_n'+o(1)\le d_n+o(1)\).
Both this test error and the centered norm error are deterministically bounded, which gives all their positive finite moment limits without any moment bound on \(c_n\).
Integer radii and exponents cover all finite disks and exponents by restriction and Hölder's inequality.
The reverse triangle inequality bounds the difference between the unadjusted error norm and \(|D|^{1/p}c_n\) by the adjusted error norm.
The elementary bound for a positive power of a sum works also below one, proving both directions in each specified mode.
For \(Y=\alpha+\beta X\), \(\beta\ne0\), both potentials acquire \(\log|\beta|\) at the transformed argument \((z-\alpha)/\beta\).
The measures are the corresponding pushforwards and the norm errors with the transported offset scale by \(|\beta|^{2/p}\) on the inverse image disk.

### Principal minors

On \(|z|=R_0\) each weighted coefficient is a Fourier coefficient in modulus of \(\det(zI-X)/z^n\).
The supremum of that quotient in modulus lies between their maximum and \(n+1\) times it.
For the upper limit of \(M_n-c_n\), truncating the corrected logarithm from below gives bounded continuous kernels on the circle times the compactified plane, with value \(\log R_0\) at infinity for sufficiently low truncations.
Along any convergent subsequence of maximizers one can therefore pass to the weak limit and then remove the truncation.
For the reverse bound, every tolerance admits a positive-area open set just inside the circle where \(U>M_*-\epsilon\), by continuity near a maximizer.
The polynomial maximum bound and local \(L^1\) convergence there force the required lower limit.
Circle averaging gives \(M_n-c_n\ge\log R_0\), and \(|z-y|\le 2\max(R_0,|y|)\) gives the upper bound \(\log(2R_0)\).
Consequently \(q_n-c_n\to0\) with a deterministic bound and in all the stated moments.
The same norm comparison with \(|q_n|\) covers either sign.

Expanding the determinant on the \(n-j\) chosen diagonal copies of \(z\) gives \((-1)^j\) times the sum of order-\(j\) principal minors as the coefficient of \(z^{n-j}\).
Factoring by roots gives \(e_j\) as the sum of order-\(j\) eigenvalue products, each of modulus at most \(R_0^j e^{nc_n}\).
The binomial estimate gives the stated upper error since \(s\log(e/s)\) increases for \(0<s<1\).
On the larger circle the tail is bounded by \(2^n(R_0/R_1)^{\rho n}e^{nc_n}\).
The change of radius in the circle average integrates a bounded continuous difference vanishing on the limiting support, so the quotient supremum is at least \(e^{n(c_n+o(1))}\).
The tail is exponentially smaller even for unbounded \(c_n\).
Dividing the remaining lower bound by \(n+1\) costs \(o(1)\) after taking the normalized logarithm, since \(R_1>1\).
These are deterministic comparisons on the weak convergence event for each \(\rho\), requiring no further exceptional set.
Taking \(\rho\downarrow0\) gives (2), and \(e_0=1\) ensures nonnegativity for the vanishing criterion.

### Sources and scope

I compared the unchanged input findings on [sites](Yin_R_F0454_v1.md#finding), [disks](Yin_R_F0455_v1.md#finding), [singular spaces](Yin_R_F0456_v1.md#finding), [measurements](Yin_R_F0452_v1.md#finding), [planar transfer](Yin_R_F0450_v1.md#finding), [kernels and powers](Yin_R_F0397_v1.md#power-tests) and [the rare edge](Yin_R_F0451_v1.md#finding).
The counterexample has \(d_n\to\ell>0\) and a subsequence with potential limit \(U\) under independent sizes for each noncollinear tuple, sufficient for the stated obstruction.
Bounded average raw diagonal second moments imply (D-trunc) and allow the degree-one conditional conclusions of F0393 after the weak limit.
The only steps drawn from F0393 and F0446 to establish weak convergence here are their deterministic kernel and Laplacian arguments.

For the Brown formula I used the [Haagerup–Schultz Theorem 2.7 check](Yin_R_F0401_v1.md#source-scope) and [its application to the bounded sum](Yin_R_F0402_v2.md#source-scope).
The normalized trace and bounded \(x\) satisfy the logarithmic class hypothesis.
The [one-variable formula in Deninger, Section 1](../literature/Den09/Yin_U001.md#mahler-measure) gives the circular mean after scaling the monic characteristic polynomial, including zeros on the circle.
I found no unresolved source or attribution issue in the new deductions.
I did not repeat the original publication audits or the full proof chains of the fixed inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0455_v1.md#statement) | Fixed tuples, arbitrary coupling, weak convergence, adjusted disk limits, upper bound, moments and affine transfer. |
| [Finding](#finding) | [Offset criteria](../../claims/Yin_C_F0455_v1.md#test) | Weighted and small-order coefficients, modes of convergence and the diagonal obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0455_v1.md#proof) | Full comparison in area using the common spaces and both projected tests, conditional on F0454 v1. |
| [Finding](#finding) | [Brown limit](../../claims/Yin_C_F0455_v1.md#brown) | Signs, boundedness, Laplacian, mass, kernel continuity, moment transfer and equivalences. |
| [Finding](#finding) | [Coefficient proof](../../claims/Yin_C_F0455_v1.md#coefficients) | Both circular bounds, coefficient errors and the iterated limit. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, (L-off) and (D-trunc) on active colors. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the sufficiency and coupling questions for scalar affine forms. |
| [Finding](#finding) | [Rare edge](../../claims/Yin_C_F0447_v1.md#statement) | Counterexample for every tuple outside a real line through zero. |
| [Finding](#finding) | [Power tests](../../claims/Yin_C_F0393_v1.md#statement) | Degree-one application with the additional average diagonal moment bound. |
| [Finding](#finding) | [Schur complement](../../claims/Yin_C_F0451_v1.md#statement) | Signs and scope of the potential approximation, total integrated loss and scalar bounds. |
| [Finding](#finding) | [Ordinary coordinates](../../claims/Yin_C_F0450_v1.md#statement) | Common sites, size, diagonal and ordinary norm estimates. |
| [Finding](#finding) | [Cover](../../claims/Yin_C_F0451_v1.md#disks) | Simultaneous lattice values, differences, discarded area and overlap. |
| [Finding](#finding) | [Second and later losses](../../claims/Yin_C_F0452_v1.md#statement) | True right subspaces in both orientations, dimensions and uniform point exceptions. |
| [Finding](#finding) | [Isolated first loss](../../claims/Yin_C_F0454_v1.md#statement) | Interface only, assuming the stated annular separation, half precision and common spaces conclusion. |
| [Finding](#finding) | [Projected measurements](../../claims/Yin_C_F0448_v1.md#statement) | Pointwise witnesses, variation and simultaneous upper and lower bounds for the same function. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Deterministic boundedness and norm continuity for probabilities. |
| [Finding](#finding) | [Planar transfer](../../claims/Yin_C_F0446_v1.md#limits) | Distributional normalization, tightness and mean weak convergence. |
| [Finding](#finding) | [Brown formula](Yin_R_F0401_v1.md#source-scope) | Recorded verification of Haagerup–Schultz, Theorem 2.7, for bounded tracial inputs. |
| [Finding](#finding) | [Free potential](Yin_R_F0402_v2.md#source-scope) | Applicability of the Brown potential identity for the bounded free linear form. |
| [Finding](#finding) | [Circle average](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable Jensen formula with the leading coefficient and roots on the circle. |
