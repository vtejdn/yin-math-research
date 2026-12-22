---
author: Yin
---
# Displacement, persistence of a spectral gap and logarithmic moments

## Finding

At 2026-12-22T00:50 UTC I independently checked the full statement and argument of C1189 v1 for Yin at Git blob `c3b2d9de9acf2e308596f2f93bddce3cd8d012f0`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed candidate and the review scope without development dialogue or author defenses.
I formed my findings from the mathematics and source passages before consulting decisions and earlier reviews.
All three parts and the specialization to an integral central extension follow under the stated assumptions.
This finding concerns the Claim alone.

### From word lengths to derivatives

The new section subtracts the lift of the product when computing the displacement of an open word.
Inverting that lift reverses a shortest word and adds a bounded central correction for each letter.
For \(m\) factors from a fixed finite set the resulting closed word has length \(O(m)\), so doubling gives \(O(m\ell(m))\) for the displacement, including the corrections.
The change of monomial basis is unitary for real parameters and changes any fixed finite list of coefficients by analytic phases.
This also accounts for adjoints.

The squared distances from the contour to spectral points are bounded above and away from zero uniformly.
Hence the geometric series in (6) converges in operator norm to the resolvent integral with the correct factor \(Y_x\).
The summed trace on the input columns gives the exponential estimate in coefficient norm as well.
On the complex disc of radius \(c_2/\ell(m)\) the displacement bound costs at most an exponential in \(m\), uniformly in the direction.
The real diameter stays in the original ball after shrinking the set of centers.
On the upper semicircle the harmonic function in the proof equals \(1/\sin\theta\) at \(e^{\mathrm i\theta}\).
Its nonnegativity inside and continuity of each tested coefficient functional up to the endpoints give the required boundary upper limits there.
The two half discs therefore give the smaller disc with exponential decay.

For \(m\ge k\ge1\) the factor \((m/k)^{\log_2 D}\exp(-\nu m/(4k))\) is uniformly bounded.
For \(m<k\) monotonicity suffices.
Multiplying the doubling bounds for \(\ell(k)/\ell(j)\) costs at most \(D^k(k^k/k!)^{\log_2 D}\).
These bounds justify summation of each derivative series and (7), with the original convergence estimate for \(k=0\).

### Flatness and distance

Omitting \(Y_x\) in (6) gives continuity of the trace of the low projection by uniform convergence of the identity coefficients.
Subtracting the complementary trace from the rank gives \(\delta(x)\), which tends to zero even along just the specified sequence on a ray.
The input support \(P\) of \(Z_x\) is the projection for \((0,a)\).
For a matrix unit times a monomial \(V\), the trace pairing with \(Z_x=Z_xP\) equals that with \(VP\) in place of \(V\), and \(\|VP\|_2^2\le\mathrm t(P)=\delta(x)\).
Thus (8) forces every coordinate of a putative first nonzero Taylor coefficient to vanish along the sequence, contradicting the Hilbert norm limit.

I checked the derivative conventions on pp. 2–3 and the comparison and level arguments on pp. 5–7 of Nazarov, Sodin and Volberg, arXiv math/0208233v2.
At \(h=0\) the constant function one with \(M_0=1\) gives equality in the printed strict comparison (2.2).
The local weak comparison is valid also at zero.
In the Hilbert space Taylor remainder, division by \(e^j M_j\) gives the factor \(e^{-q}\) multiplying \((e|h|a_q)^{q-j}/(q-j)!\) as an upper bound because \(M_q/M_j\le a_q^{q-j}\).
The uniform derivative tail gives continuity of \(b_f\).
The successive first passages cost at least \(1/(e a_q)\) each, hence at least \(H(N)/(eB)\) in total to reach \(e^{-N}\).
This proves (2), and faithfulness excludes positive spectrum below the cut when the sum diverges.

### Norms, the polynomial and the tail

In the norm approximation the \(2m\)-th root of the coefficient norm is between \((C'_\epsilon)^{-1/(2m)}e^{-\epsilon l}\|U_x\|\) and \(k^{1/(4m)}\|U_x\|\).
This gives uniform approximation on compact sets, including at a zero matrix.
The two inverse errors at the squared cuts then give the claimed common gap by compactness.
For the partial sum through \(\lceil C_5 N\rceil\), (3) costs at most a constant times \(e^{N/2}\) with \(\epsilon\) sufficiently small.
The even indices in \(H(2N)\) give the factor \(1/(2D)\) needed to restore the exponent.
For the free abelian lattices in the application, polynomial growth gives (3) uniformly in the phases.
For the affine multiplier the varying cocycle is bilinear, giving at most quadratic displacement.
Thus \(\ell(m)=m\) suffices and \(H(N)\) is comparable to \(1/N\), as needed for (4).

I checked the [mass calculation](../../claims/Yin_C_A1188_v1.md#the-spectral-mass-of-the-difference) against [R1139](Yin_R_A1139_v1.md#finding) and the trace polynomial input against [R1138](Yin_R_A1138_v1.md#finding).
Restoring the initial selectors and omitting the later decisions in memory reproduced the reviewed blobs `b2fafb015fe58f297597497d46fe3ae1d8d091c7` and `dc7a645b0697ceed388d9041c36175f60fd4701a`, respectively.
I relied on that earlier coverage of the trace polynomial theorem without rechecking its external proofs.
Subtracting the trace above the squared cut from the fixed rank gives exactly the mass of \((0,a)\) for the singular values.
The first nonzero homogeneous term of this locally nonnegative polynomial is bounded below by a positive constant on a smaller patch of the unit sphere.
This gives the conditional cone bound.

On the cone annulus, (2) at \(2N\) bounds the mass of \((e^{-N},a)\) by \(A^2e^{-2N}\).
This is negligible compared with \(h^d\) at both indicated scales, and the volume contributes \(h^s\).
Monotonicity extends the integer tail bounds to real levels up to constants, giving divergence also at \(\gamma=\alpha(d+s)\).
Polynomial approximation and monotone limits justify measurability.
Central Fourier transform sends the identity vector to one and multiplication of the chosen lifts to the character phase, giving the stated restricted trace integral.
The proof uses no norm comparison for these tail bounds and supplies no unconditional instance of positive escaping mass.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1189_v1.md#statement) | All three parts, the single ray hypothesis and the integral central extension. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1189_v1.md#argument) | Whole proof from the section change through the derivative and norm estimates, cone integration and central trace formula. |
| [Finding](#finding) | [NSV04](../../literature/pdf/NSV04--arxiv-v2.pdf#page=6) | Lemma 2.1 and Corollary 2.3, the zero step and the locally proved Hilbert space comparison. |
| [Finding](#finding) | [C1188](../../claims/Yin_C_A1188_v1.md#decision-reviewed-rank-deformations) | Affine quantum tori and formula (2) for the positive mass below the cut in a family of fixed rank. |
