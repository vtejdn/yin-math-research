---
author: Yin
---
# Independent review of the logarithmic spectral tail on the integral Heisenberg group

## Finding

At 2026-12-22T03:04 UTC I found that the [argument of C1206 v1](../../claims/Yin_C_A1206_v1.md#argument) proves its [full statement](../../claims/Yin_C_A1206_v1.md#statement) at Git blob `fad10f405ba53d654e0202bc87808a98709dfeca`.
This finding concerns the specified Heisenberg operators and makes no Task completion assessment.

I reviewed the proof for Yin in a separate agent context and took no part in its development or repair.
I received the fixed Claim, the scope of the assignment and the applicable rules, without development dialogue or author defenses.
I formed my initial findings from the statement, argument, declared input and relevant mathematical and source passages before reading the assessment outcomes and the applicable part of [R1035](Yin_R_A1035_v1.md#quadratic-recognition-and-analytic-recovery).

### The determinant and the interval maximum

The powers of \(R\) have distinct images in the abelianization and the powers of \(z\) are distinct, giving the joint Haar trace.
The forward shift sends the diagonal coordinate at \(j-1\) to \(j\), implementing precisely \(R\mapsto zR\).
Only paths with zero shift contribute, and the number affected by a boundary is bounded at each fixed degree.
The bound \(1+\|f\|_\infty\) for the operator norms and the fixed positive regularizer justify polynomial approximation in (4).
The normalization contributes the factor \((N+1)/N\to1\).

Square integrability of \(h\) excludes zero weights almost everywhere in each finite window.
In a minor of the triangular matrix of ones the successive row differences must each select exactly one column for a nonzero determinant.
The diagonal similarity therefore gives precisely the separated products in the squared minors.
Adjacent nonempty intervals merge profitably and zero-length intervals only cost a penalty, so the largest term has the asserted exponent.
The two independent choices of index sets give the square of the binomial coefficient in the upper bound.
Cutting at block boundaries costs at most \(t\) per cut, while the integrated remainder is bounded by its length times \(\int Z_+\).
This gives (5) for each rotation.
Complementing the union in the finite line changes the component count by at most one, so switching to \(-h\) when \(\lambda>0\) subtracts exactly \(\lambda\) in the limit at fixed \(t\).
These checks give both inequalities of (6).

### The local profile and concentration

Over \(d\) steps the rational translates permute the \(d\) residues, giving the primitive of \(g_d(dx-dws)\) on the time scale \(j/t\).
On a fixed segment the positive variation bounds the number of profitable intervals for continuous weights.
Uniform primitive convergence and endpoint rounding then control the maxima.
For the passage to integrable weights, averaging over \(x\) bounds the error by the segment length times the \(L^1\) error, since no point is charged twice.

In time units of one period the penalty is \(v=d|w|\).
Folding the union of \(b\) intervals over \(\ell\) periods gives variation at most \(2b/\ell\), including the identified ends.
Integrating the jumps of the level sets recovers that variation.
Thus the integrated number of components over the proper level sets is at most \(b/\ell\), and a full level contributes nonpositive integral.
Repeated arc families attain the reverse bound up to end effects.
To obtain the maximum per site from the rescaled maximum one multiplies by \(t/N\to1/H\), which is also the error bound in (5).
This yields (7) for every fixed \(w\ne0\).

For nonzero mean, outward rounding preserves disjointness by the gap bound when \(Z\ge-B\).
Inward rounding keeps whole blocks in every profitable interval when \(Z\le B\).
In either case the loss is at most \(2B\ell\le t/2\) per interval.
Outside the stated neighborhoods, \(\|k\beta\|_{\mathbb T}\ge kR_0/t\) for \(1\le k\le D\).
After the low frequencies consume at most half the drift, the centered residual \(E\) contributes at most \(t\|E\|_2^2/(2\ell|\lambda|)\) to the scaled integral by orthogonality on the two-torus.
The same estimate with the full drift gives the global bound, using \(k_t\le\int Z_+\) for bounded \(t\).

For zero mean the Laurent factorization removes the constant by the circle logarithm identity, including unit roots.
The contraction of \(b\) factors for at most \(2\ell\) steps costs at most \(2\ell b(-\log\rho)/2=t/2\).
The integral of the \(p\)-th power of the geometric sum bound is \(O_p(\ell^{p-1})\) by splitting at distance \(1/(4\ell)\) from zero in \(k\beta\).
The Fourier weights sum to \(O_b(1+\log^+(\ell/t))\).
After multiplying (11) by \(t\), the factor \(t/\ell\) and the threshold \(t/2\) give the power \((\ell/t)^{p-2}\) alongside the logarithmic factor.
The dyadic tail is uniformly summable for \(1<p<2\).
On the remaining bounded range of \(\ell/t\) the coefficients beyond \(D\) have uniformly small sum and the first \(D\) frequencies cost at most \(t/4\) off the neighborhoods for large \(R_0\).
This proves (9) in the critical case as well, including the trivial constant-modulus case.

### The three limits and the special weight

The two sides of each reduced rational contribute the factor \(2/d\) after rescaling, including the single center of denominator one.
The uniform bound on \(k_t\) permits dominated convergence on each fixed neighborhood in the \(w\) coordinate, and (9) controls the whole complement.
Thus (1) is finite and (6) with \(u=\sqrt t\) gives the first limit.
Monotone convergence from a bounded upper logarithm gives a finite full logarithm, excluding a kernel by faithfulness.

I checked the represented direction of [C1078 (2)](../../claims/Yin_C_A1078_v1.md#what-the-points-are) through the [trace calculation in C1074](../../claims/Yin_C_A1074_v1.md#from-a-law-to-observations) and the [normalization in C1072](../../claims/Yin_C_A1072_v1.md#quadratic-forms).
Here the group von Neumann algebra itself supplies a bounded realization with faithful normal tracial state.
At width one cyclicity gives \(F(e^tX\mid\varnothing)/2=\tau(e^{2t}X^*X(1+e^{2t}X^*X)^{-1})\).
The complementary integrand is bounded by one and gives \(-J'(t)\).
The forward and backward averages give the respective scaled bounds \(c_f/(1+\delta)\) and \(c_f/(1-\delta)\), also when \(c_f=0\).
At the two shifted scales the leakage above the threshold and the reciprocal correction below it are bounded by \(e^{-2\sqrt t}\), with the upper estimate including equality at the threshold.

The \(d=1\) arc test detects a positive set for \(Z\), which by its sign and mean is equivalent to the two-set condition.
For \(M(1-u)\) the positive part of each profile occupies at most one arc up to null sets.
Integrating its linear penalty gives half the squared positive integral, yielding (3).
All denominators contribute for \(M\ge1\), whereas for \(1/2<M<1\) precisely those with \(2M^d>1\) contribute.
In both cases the positive leading constant makes the moment test at infinity exactly the integrability of \(t^{p-3}\), with divergence at \(p=2\) and for every positive inverse power.

### Source scope

I found the comparison attributions adequate.
In Kotowski and Virág, arXiv 1602.06626v1, I checked [Lemma 3.9 and its hypotheses](../../literature/pdf/KV17--arxiv.pdf#page=22) and [Theorem 3.10](../../literature/pdf/KV17--arxiv.pdf#page=23) on pp. 22–23.
I also checked the [group action](../../literature/pdf/KV17--arxiv.pdf#page=25) and [Theorem 4.2](../../literature/pdf/KV17--arxiv.pdf#page=26) on pp. 25–26.
The functional limit and additional hypotheses in the first result and the hyperbolic action in the second are not assumed for these rotations.
[Deninger, arXiv 0712.0667v2, Theorem 11(a), (44)](../../literature/pdf/Den11--arxiv-v2.pdf#page=20) gives the polynomial determinant comparison, with \(a f(R)=f(ba^{-1})a\).
Neither source supplies a premise for the tail proof, and I did not audit their proofs.
The [bidiagonal maximum in C855](../../claims/Yin_C_A0855_v1.md#an-integrable-comparison) and the [finite quotient result in C1205](../../claims/Yin_C_A1205_v1.md#statement) likewise serve as context.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1206 statement](../../claims/Yin_C_A1206_v1.md#statement) | All weight hypotheses, finite constant, positivity, injectivity, determinant, three limits, explicit family and moment thresholds. |
| [Finding](#finding) | [C1206 argument](../../claims/Yin_C_A1206_v1.md#argument) | Whole proof, including the minor expansion, crossing periods, both localization estimates, integral limits and spectral comparisons. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Normalization and represented quadratic formula for a bounded operator at width one and empty background. |
