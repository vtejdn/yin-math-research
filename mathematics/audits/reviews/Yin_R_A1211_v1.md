---
author: Yin
---

# Independent review of the relative spectral measure from projection overlaps

## Finding

At 2026-12-22T08:53 UTC I found that the [argument of C1260 v1](../../claims/Yin_C_A1260_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1260_v1.md#statement).
The fitting formula determines the infimum in (1), with no assertion of attainment in \(\mathcal M\).
The identification with a relative modular spectral distribution in (3) concerns bounded normal weights.
This finding makes no Task completion judgment.

I reviewed the file with Git blob hash 01a7360a112af38eaa1117f801dcaf7095c6847e for Yin in an isolated agent context with no role in proof development.
I formed initial findings from the statement, argument and necessary inputs before consulting assessment rows and the independent findings [R1208](Yin_R_A1208_v1.md#finding) and [R1210](Yin_R_A1210_v1.md#finding).
I verified that the statement and argument in each supporting Claim are unchanged from those reviews and checked the steps used here.

### Measure and endpoints

The spectral change of coordinates in C1257 converts \(\theta_s\) to multiplication of the cut thresholds by \(e^s\).
The compression at \(q_\psi\) forces \(yq_\psi=0\), so the strip \(r<b<\infty\) has mass \(m_y/r\) by trace scaling.
Disjoint left spectral cuts of the restricted mark are orthogonal in the trace Hilbert space, and traciality gives the same orthogonality for disjoint right cuts.
Thus common refinements preserve the grid functional and positivity bounds its norm by the strip mass.
Uniform approximation gives a positive functional on the continuous functions on the compact square.
Separate normality permits monotone approximation of open sets in each coordinate, so its representing measure agrees on all Borel rectangles, including the endpoint rows.
Uniqueness on finite strips gives both consistency and the simultaneous scaling law without requiring the two spectral families to commute.

The ratio is defined throughout these strips.
For each Borel ratio set \(D\) the tail above \(b=r\) has mass \(\nu_y(D)/r\), giving the product in (6).
Integrating \(db/b^2\) above both \(1/t\) and \(1/\lambda\) gives \(\min(t,\lambda)\).
With only the second threshold this gives (7), including an infinite first moment.
The discarded \(b=\infty\) row contributes zero by \(yq_\psi=0\).
The two endpoint rows for \(a\) at \(b>1\) give the asserted compressions in \(\psi\).
If \(m_y=0\), the measure vanishes.
If \(\varphi\) is infinite on every nonzero positive element, only \(x=0\) has finite cost, giving \(b_y(c)=m_y\).

### Fitting

Finite cost places \(x\) in the same left ideal as \(y\).
The quadratic identities pass from rectangles on \(b>1\) to every ratio set by finite measure uniqueness.
The completed square has remainder \((1+s)\nu_{x-y/(1+s)}(D)\).
Monotone approximation to \(c\lambda\) therefore gives the lower bound even at infinity, since (7) uses the smaller positive element \(x(1-z_\psi)x^*\le xx^*\).

For (8), the two integrations by parts give an integrable inverse kernel.
The damped Fourier integral is absolutely integrable before interchange, and the Poisson kernels concentrate at zero with mass one.
Under \(\theta_s\), the factors \(A_u\) and \(B_{-u}\) acquire phases \(e^{-\mathrm i us}\) and \(e^{\mathrm i us}\), so the ultraweak integral lies in the fixed algebra.
The endpoint term keeps precisely the zero row on \(b>0\), and the entire fit vanishes on the right at both \(b=0\) and \(b=\infty\).

On a compact positive rectangle the cut of \(y\) has finite squared norm by the strip bound.
After refinement, the products of the left and right scalar multipliers add on each orthogonal component before taking the squared modulus.
The compact cuts give norm continuity of the powers, and the integrable kernel bounds the tails in both norms.
For a fixed approximant, lower semicontinuity bounds the squared distance to the operator norm limit by the lower limit of squared distances to subsequent approximants.
The \(L^2\) Cauchy estimate thus identifies the two limits.
Exhaustion and normality extend the formula to all positive finite coordinates, and the separate endpoint values give (9) with finite mass for both marks.

The right support condition makes (7) exact for the penalty of each fit.
The bound \(1+1/4\) is integrable against \(\nu_y\), with the penalty term zero at infinity.
The limiting cost density is \(c\lambda/(1+c\lambda)\), with endpoint values zero and one.
In particular \(b_y(c)\) tends to \(\nu_y(\{\infty\})\) as \(c\downarrow0\).

### Inversion and bounded functionals

Integrating the kernel in (2) from \(s\) to infinity gives \(c/(1+cs)^2\).
Its integral up to \(\lambda\) gives the cost density.
Right difference quotients of the minimum are bounded by one and converge to the strict tail indicator.
For the other inversion the geometric series gives all moments of \((1-w)d\nu_y\) in the compact coordinate.
The binomial variance bound in C1259 gives uniform polynomial approximation, so these moments determine the measure away from \(w=1\) and the total mass restores the last atom.

At \(p=1\), C1259 identifies the unit cuts, hence all translates, with those of the Haagerup densities.
Both have zero projection at infinity.
The two trace pairings integrate \((a/b)^{\mathrm i u}\) on positive coordinates with \(b>1\) and \(a>1\), respectively.
The radial masses are one and \(\lambda\), respectively, with the latter integrable by (7).
The zero extension of the powers removes the kernel contributions even at \(u=0\).
This checks the order of factors and both exponents in (4).

Hiai (12.8) gives the first pairing as the coefficient of \(\Delta_{\varphi,\psi}^{\mathrm i u}\) with \(y\xi_\psi\).
The logarithmic Fourier transforms thus agree on the positive spectrum.
Powers of the sine are finite sums of characters, so polynomial approximation determines each sine distribution.
Bounded convergence after rescaling the sine then gives equality against bounded continuous functions on the line.
The total mass restores the zero atom.
The closure of \(\mathcal M\xi_\psi\) is the range of right multiplication by \(s(\psi)\), which dominates the support of \(\Delta_{\varphi,\psi}\).
Polarization therefore gives all the claimed spectral projections there, and the operator vanishes on the complement.

### Sources and comparisons

I checked the cited statements and conventions in the indicated editions and accepted the established inputs without re-auditing the external proofs.
In Hiai's 2020 arXiv v1 I checked Definition 7.1 and Theorem 7.2(iii), (10.12) and Theorem 10.15, (11.1), Theorem 11.5 and Definition 11.6, Proposition 11.20, Theorems 11.25(b) and 11.30, and the support and power conventions on pp. 117 and 121.
The density correspondence is used for bounded functionals only.
The Riesz statement in the 2007 draft applies on the compact square even for zero mass.
In Tao's preliminary edition the measure factors in (6) are \(\sigma\)-finite, and the damped interchange uses complete Lebesgue spaces with absolute integral bounded by \(\|f\|_1/(\pi\epsilon)\).

The introductory comparisons are accurate in scope.
Hiai's 2018 arXiv v1 uses a unit mark and an integrated optimization over step functions for positive normal functionals.
C1255 (1) takes a faithful normal semifinite reference for the residual.
Neither comparison is a premise here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1260_v1.md#statement) | All normal weights with a finite mark, both transforms and endpoints, bounded functional identities and spectral recovery. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1260_v1.md#argument) | Whole proof including the rectangle extension, scaling, both fit bounds, scalar inversions and standard form identification. |
| [Finding](#finding) | [C1257](../../claims/Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Covariant contractions, translated cuts, trace compressions, fixed endpoints and annihilation of the infinite projection. |
| [Finding](#finding) | [C1259](../../claims/Yin_C_A1259_v1.md#decision-reviewed-partial-isometries) | Unit cut and all translates at exponent one for positive functionals, and uniform binomial polynomial approximation. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Finite left ideal and lower semicontinuity of the normal trace on positives, pp. 63–64. |
| [Finding](#finding) | [Hia20 U003](../literature/Hia20/Yin_U003.md#hia20-u003) | Core, fixed algebra, trace scaling and predual conventions on pp. 99–100 and 104–106. |
| [Finding](#finding) | [Hia20 U004](../literature/Hia20/Yin_U004.md#hia20-u004) | Haagerup inner product and standard form, support projections and relative imaginary powers including exponent zero. |
| [Finding](#finding) | [BHV08, Appendix A.3](../literature/BHV08/readme.md#regular-probability-measures) | Riesz representation for a positive functional on a compact square, draft p. 316. |
| [Finding](#finding) | [Tao, Section 1.7](../../literature/pdf/Tao11--author-preliminary.pdf#page=213) | Proposition 1.7.11, Theorem 1.7.15 and Corollary 1.7.23 on printed pp. 197, 200–201 and 206 for product uniqueness, Tonelli and absolutely integrable interchange. |
| [Finding](#finding) | [Hia18 comparison](../literature/Hia18/readme.md#unaudited-discovery-overview) | Lemma 3.4 and Theorem 3.5 on p. 10 of arXiv v1, integrated variational formula only. |
| [Finding](#finding) | [C1255 comparison](../../claims/Yin_C_A1255_v1.md#a-reference-weight-and-two-opposite-squares) | Opposite squares in (1) with a faithful normal semifinite reference. |
