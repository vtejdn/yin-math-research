---
author: Yin
---

# Independent review of spectral growth and mean potentials for rational evaluations

## Finding

At 2026-12-26T11:36 UTC I completed an initial independent mathematical review of [Yin C F0593 v1](../../claims/Yin_C_F0593_v1.md#statement), including the full argument and the supporting sections bound below.
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed candidate, its specified dependencies and Task scopes, and the review instructions.
I formed my findings before checking the example in R594 v1 for provenance alone.
I used no earlier review verdict.

**The argument establishes the stated equivalence, growth guarantees, sharpness over the indicated classes and failure assertions.**
I found no outstanding mathematical gap or missing source at the inspected interfaces.
I treated the proved input theorems as fixed results, checking their hypotheses and the portions of their arguments used here.
This finding does not re-audit their full chains of dependencies or certify completion of either Task.

### Input laws and the exact domain

Fix the realization, then fix either input class and any one of the three choices of probability.
The guarantee in (2) quantifies over all admissible laws and couplings in that class.
The normalized diagonal hypothesis bounds the average in (D-trunc) by \(C/n\), with no use of centering.
The fixed laws satisfy (L-off) by integrability of the raw second powers and satisfy the same diagonal bound.
Thus C592 v1 supplies almost-sure weak convergence for each choice, including the conditional probability obtained by averaging the Gaussian direction at the given input.
In the exact convention the error includes the indicator of success, with no division by its probability.
For fixed laws C394 v3 gives the stronger pathwise logarithmic conclusions even without (1), since in the obstructed case all odd sizes are singular almost surely.

Free injectivity gives exact points at every sufficiently large size, so the nonempty-domain hypothesis of C591 v2 holds.
An absent denominator can equally be represented by an identity block with zero ports.
The finite-size test in that result gives the fixed-size witnesses on failure of (1) and the attained least exponent on success.
For the auxiliary four-phase law the upper variable is confined to neither axis.
A block with no active color has invertible drift and cannot have an invertible alternating matrix of odd order after the indicated change of basis.
Thus there is no parity obstruction.
The net estimate has summable exceptional probabilities for the finitely many colors, so almost surely all sufficiently late auxiliary samples are exact and have norms below a fixed \(T\).
Under (1) their output eigenvalues lie in a fixed closed disk, hence so does the weak limit \(\mu\).

### Perturbation at a fixed size

At a size admitting an exact tuple, fix any Hermitian input \(X\) and vary the Gaussian direction.
At each positive rational parameter the perturbation has a density, and the denominator determinant is a nonzero polynomial in real coordinates.
Countable intersection and analyticity at zero imply exactness on a punctured right neighborhood almost surely.
The radius of this neighborhood may depend on the direction, but the input norm is eventually below \(1+\max_j\|X_j\|\) for each direction.
Condition (1) therefore gives a common spectral disk for the limits at this \(X\).
The projective continuity argument only needs a nonzero first coefficient form, guaranteed by exactness along the path.
It requires no invertibility of a pencil at zero input.
No roots can escape to infinity.
For a nonzero constant Taylor term the resulting polynomial in \(z\) must consequently have degree \(mn\).
Its top coefficient is \((-1)^{mn}\det Q(X)\), proving the deterministic assertion even at sizes below the eventual existence threshold whenever that size admits an exact point.

On the common spectral disk the integrand in (3) is bounded and continuous, with value zero at the origin.
Pass to the limit at fixed size, using continuity of the input singular values, and then average the resulting inequality over the directions.
The right side is already independent of the direction.
Rational thresholds approaching \(u>1\) from below suffice by monotonicity and continuity of the right side, and \(1\) is included.
Increasing \(C_1\) to cover the free support makes the inequality valid on exact failures as well.
When \(\gamma=0\) the uniform spectral bound gives a common compact disk for every probability in use, so weak convergence and bounded convergence on this disk suffice for all continuous tests.

### Tails and moments

For \(\gamma>0\) the change of variables divides the positive part of the logarithm on the left by \(\gamma\), leaving the coefficient \(C_2/(m\gamma n)\) on the input sum.
For each fixed input there is a compact interval containing the transformed input list and the support of the transformed output probability.
Uniform piecewise linear interpolation on that interval works even if the conditional probability has infinitely many support points.
The slope increments are nonnegative for each convex function used, including the positive part after subtracting its value at a threshold.
In particular for \(p>0,\ t\ge0\), writing \(s_{jl}=s_l(W_j)\), the exponential comparison gives
\[
 \int_{|z|\ge C_1e^{\gamma(t+1)}} |z|^{p/\gamma}\,d\nu_n(z)
 \le
 \frac{C_1^{p/\gamma} C_2}{m\gamma(1-e^{-p})n}
 \sum_{j,l:\ s_{jl}>e^t}s_{jl}^{p}.
\]
The estimates from C393 v1 concern these input lists before passage to any polynomial.
Their first powers have vanishing tails on fixed-law paths, and their second powers have vanishing expected tails in both classes.

For triangular paths the substitution \(v=C_1u^\gamma\) gives the stated factor \(C_1^{2/\gamma}/\gamma\).
The degree-one majorant from C581 v1 applies to \(b(C_1u^\gamma)\).
The normalized diagonal squared sum has expectation \(O(1)\), so the independent entry estimate there still applies with uncentered diagonals.
Integration over the last unit interval gives \(G(y)-G(t)\ge e^{-3/2}A(e^y)\) for \(y\ge t+1\), while \(G(x)\le 2A(e^x)\).
Thus the corresponding output tail of \(b\) is at most \(2e^{3/2}C_2/(m\gamma n)\) times the sum of \(A(s_{jl})\) over \(s_{jl}>e^t\).
This tends to zero in the required iterated limit on the common input event.

Weak convergence controls the constant in \(1+b\) and every bounded continuous cutoff on the same event for a fixed envelope.
For \(r\ge1\), Jensen gives \(\left|\int h\,d\nu_n\right|^r\le\int |h|^r\,d\nu_n\) for the discarded part \(h\) of each test.
For \(0<r<1\), absolute mean convergence implies the moment conclusion by concavity.
The mean bound gives absolute integrability and convergence against the mean probabilities as well as convergence in probability.
A fixed replacement atom contributes a fixed error on failure for each test or disk norm, negligible in each positive moment when \(\mathbb P(E_n)\to1\).
If failures recur and that atom differs from \(\mu\), a bounded continuous test separating them prevents full-sequence pathwise convergence on those paths.

All finite log powers satisfy the table, including the triangular integral.
Adding the scalar \(\ell(\nu_n)-\ell(\mu)\) to the centered potential difference costs its absolute value times \(|D_a|^{1/q}\) in disk norm.
The triangle inequality and the elementary power bound for a sum give (2) for every finite \(r>0\).
Integer powers, radii and norm exponents suffice for the common pathwise event by domination, restriction and Hölder's inequality.

### Sharpness and scope

The cyclic example has \(\rho(P(X))=\|X_1\|^{a/d}\) by its \(d\)-th power, and \(\det(I-zP(t))=1-z^dt^a\) on the scalar line, including \(d=1\).
This verifies the single-coordinate hypothesis of C588 v1 exactly.
Its isolated edge examples test the radial statistic with an eigenvalue of modulus at least \(cA^\gamma\) from an edge of size \(A\).
The triangular construction covers failure of the integral criterion.
With \(F(A)=b(c2^{-\gamma/2}A^\gamma)\), failure of the respective fixed-law bounds makes \(F(A)/A\), \(F(A)/A^2\) or \(F(A)^r/A^2\) for \(r>1\) unbounded at infinity, as required by the three fixed-law constructions.
Failure in probability also precludes convergence of every positive error moment.
The word-chain denominator is unit upper triangular, so the examples apply to every convention.

These are sharp guarantees over realizations of a given exponent.
There is room for stronger bounds at an individual realization already in the mean row.
For instance \(P=x_1x_2\) has exponent two and \(\mathbb E\operatorname{tr}_n|W_1W_2|^2=\operatorname{tr}_n((\mathbb E W_1^2)(\mathbb E W_2^2))=O(1)\).
Independence gives the identity and the two second moment matrices are diagonal with bounded entries by the input assumptions.
Schur triangularization bounds the sum of squared eigenvalue moduli by the squared Hilbert–Schmidt norm, so growth \(t^{3/2}\) already has vanishing expected tails in this example.

### Failure of the spectral bound

The witness size \(d\) is fixed before \(n\) and the level \(l\) are chosen.
For every sufficiently large \(n\), the nonzero determinant polynomial at size \(n-d\) cannot vanish on the open unit ball.
Direct sum with such a point preserves both the exactness and the large eigenvalue of the witness.
Continuity on the exact domain suffices for the prescribed raw neighborhoods, regardless of how quickly their radii shrink.
For each law the contribution to any fixed positive moment of order \(k\) is bounded by the sum of \(2n^2 w_{nl}(C\sqrt n+1)^k\) over \(n,l\).
This is finite and permits the stated mass and variance adjustments.
The resulting densities give exactness simultaneously at all sufficiently large sizes under any coupling.

There are \(gn(n+1)/2\le gn^2\) independent coordinates, counting a complex upper entry once.
The probability lower bound \(w_{nl}^{gn^2}\) therefore holds even if mixture components overlap.
At fixed \(n\) the logarithm of this lower bound is \(-O_n(1+l)\).
On the specified product the logarithm of the \(r\)-th power of the log-power integral is at least \(rpl^2-r\log(mn)\), and for the \(b\)-integral the same estimate holds with \(p=1\).
Each single-event bound applies to the same expectation.
The centered kernel bounds the two centered potential norms uniformly, and the coefficient \(|D_a|^{1/q}\) of the scalar lower bound is positive for every stated disk.
The fixed-law theorem gives finite target log powers.
Thus the same laws for a given \(b\) force every asserted infinite moment, even though their samples satisfy the fixed-law pathwise conclusions.
The error assertion for \(b\) uses finiteness of its target integral exactly where needed.
These laws belong to both input classes and all conventions agree almost surely at the relevant sizes, excluding even one universal triple in (2).

Finally the example from R594 v1 has \(CQ^{-1}B\) with off-diagonal entries \(X^{-1},I\) and zero diagonal.
Subtraction gives the displayed triangular output.
The scalar lines near zero and infinity verify the unbounded inverse and output norms and the least spectral exponent one.
The semicircular law has no atom at zero and gives positive mass to every neighborhood of zero, so its affiliated inverse is unbounded.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0593_v1.md#statement) | Both models, all conventions, universal quantifiers and local potential and log-power conclusions. |
| [Finding](#finding) | [Growth classes](../../claims/Yin_C_F0593_v1.md#envelopes) | Compact support, degree, growth table, replacement and class sharpness. |
| [Finding](#finding) | [Failure](../../claims/Yin_C_F0593_v1.md#failure) | Fixed laws and all simultaneous infinite moments, including the target qualification. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0593_v1.md#argument) | Whole proof, including the auxiliary model, fixed-size limit and passage to the conditional probability. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0593_v1.md#transfer) | Convex comparison, all tail and convergence modes, and the cyclic example. |
| [Finding](#finding) | [Mixture](../../claims/Yin_C_F0593_v1.md#mixture) | Padding, neighborhoods, raw laws, probabilities and disk lower bound. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0593_v1.md#example) | Direct calculation of the spectrum and unbounded norms. |
| [Finding](#finding) | [Finite criterion](../../claims/Yin_C_F0591_v2.md#statement) | Exact domain, fixed-size dichotomy and least exponent. |
| [Finding](#finding) | [Deterministic inequality](../../claims/Yin_C_F0591_v2.md#iteration) | Threshold and normalization of the spectral tail bound. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0394_v3.md#statement) | Exact dimensions, weak convergence, log powers and pathwise potential conclusions. |
| [Finding](#finding) | [Fixed-law definitions](../../claims/Yin_C_F0385_v17.md#statement) | Entry normalization and the obstruction test used by the fixed-law theorem. |
| [Finding](#finding) | [Triangular inputs](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal assumptions and diagonal truncation. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Comparison with the stated disk and growth questions only. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Weak limits on exact events and for both Taylor choices. |
| [Finding](#finding) | [Centered limits](../../claims/Yin_C_F0592_v1.md#modes) | Disk norms, simultaneous events and scalar comparison. |
| [Finding](#finding) | [Input norm](../../claims/Yin_C_F0581_v1.md#edge) | Summable norm exceptions for bounded symmetric raw entries. |
| [Finding](#finding) | [Projective continuity](../../claims/Yin_C_F0418_v5.md#projective) | First nonzero coefficient form and convergence of root multisets at fixed size. |
| [Finding](#finding) | [Generic exactness](../../claims/Yin_C_F0418_v6.md#generic) | Existence in all sufficiently large sizes from free injectivity. |
| [Finding](#finding) | [Convex comparison](../../claims/Yin_C_F0588_v1.md#transfer) | Hinge interpolation and exponential and integral tests. |
| [Finding](#finding) | [Input paths](../../claims/Yin_C_F0393_v1.md#paths) | First-power tails of individual fixed-law inputs. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Second-power tails of individual inputs in both classes. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_F0581_v1.md#argument) | Degree-one substitution and scaling inequalities. |
| [Finding](#finding) | [Entry bound](../../claims/Yin_C_F0581_v1.md#entries) | Almost-sure input tails for the rescaled envelope. |
| [Finding](#finding) | [Polynomial sharpness](../../claims/Yin_C_F0588_v1.md#arrays) | Single-coordinate condition and all three rows. |
| [Finding](#finding) | [One-color examples](../../claims/Yin_C_F0588_v1.md#necessity) | Application of the edge constructions at a rational exponent. |
| [Finding](#finding) | [Triangular spikes](../../claims/Yin_C_F0581_v1.md#triangular) | Divergence of the threshold series and vanishing variance budget. |
| [Finding](#finding) | [Fixed-law spikes](../../claims/Yin_C_F0581_v1.md#fixed) | Three unbounded ratios and the corresponding failures of convergence. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Everywhere exact realizations of the cyclic polynomials. |
| [Finding](#finding) | [Raw mixture](../../claims/Yin_C_F0466_v1.md#mixtures) | Method of assigning small masses, with the witness supplied here by the finite criterion. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform bound in every finite disk norm after subtracting the scalar. |
| [Finding](#finding) | [Triangular example](Yin_R_F0594_v1.md#finding) | Provenance of the four displayed blocks alone, checked after forming the mathematical findings. |
