---
author: Yin
---
# Independent review of the recovery and realization of wreath depth distributions

## Finding

At 2026-12-22T05:07 UTC I found that the [argument of C1232 v1](../../claims/Yin_C_A1232_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1232_v1.md#statement) at Git blob `76bd15060556bafdba7a1af98475b0469658a458`.
The inverse assertion and the sharp oscillation bound for integral elements concern the specified family of operators.
I make no Task completion assessment.

I reviewed the fixed input for Yin in a separate Codex context with no part in development or repair.
I received the scope and requirements without development discussions or author defenses.
The candidate's open initial decision and input list appeared with its argument.
I formed my initial mathematical findings before reading the dependencies' assessments or any prior review findings.

### Depth and normalization

The trace, initial variable and strict tail agree with [C1226](../../claims/Yin_C_A1226_v1.md#preliminary-estimates) and [C1229](../../claims/Yin_C_A1229_v1.md#statement).
In the middle range \(s/N\in[v/2,2v]\), C1229 (1) is uniform and supplies the factor \(a_*(s/N)C(s/N)\) after removing \(e^{-s}\) from the tail.
The power of \(N\) left after division by the mesh is accounted for by \(\kappa(a)+\beta(a)=1/2\).
In the logarithm its varying part costs \(O(|y-z_N|\log N/\sqrt N)\), absorbed by the quadratic loss from the strictly positive minimum of \(I''\) on this interval.
On bounded windows the cost tends uniformly to zero.
The coefficient of \((y-z_N)^2\) in the loss tends to \(2v/D_a\), while \(\sqrt N d_N\to\sqrt v/2\).
Thus the limiting density has variance \(D_a/(4v)\) and height \(2aC(v)/\sqrt v\) at zero, giving the stated \(K_a\).

For \(N<s/(2v)\), a secant slope below \(5v/4\) leaves a gap at least \(3s/8\) between \(s\) and \(N\) times the slope.
For \(N>2s/v\), a slope above \(3v/4\) leaves a gap at least \(vN/4\) in the other direction.
C1226 (4) applied at half the threshold therefore absorbs the polynomial factors and gives the exterior Gaussian bound, with an exponentially small separate term at depth zero.
This estimate needs no prior summability.
The central lower bound on \([y,y+1]\) gives necessity by positivity.
Conversely the mass bound on unit intervals and (2) give \(h_N=O(\sqrt N e^{Lz_N})\), sufficient since \(q<1\).
For translated measures, (12) multiplies the Gaussian bound by at most an exponential in the distance.
The resulting summable tails and the compact window estimate prove (4), with the error still \(o(b(y))\) under bounded shifts by (2).

### Recovery from an open interval

The uniform compact mass bounds permit the diagonal selection and extension to all compactly supported continuous tests.
Cutoffs enlarged by one unit give the limit the same exponential growth bound, even for atoms at endpoints.
The Gaussian and its derivative have uniformly summable tails against these bounds on every compact set of shifts, giving the local uniformity in (5).

For the difference of two possible limits the Gaussian weight yields finite total variation with every exponential moment.
Consequently the power series at any point in the observed interval converges absolutely under the integral for every complex argument.
Vanishing on the interval kills all coefficients, including the constant one.
At imaginary arguments this yields every integer Fourier coefficient of each circle image.
The periodic extension of a compact test agrees with it on a growing fundamental interval and is uniformly bounded, hence the finite variation outside the interval controls the error.
Removing the positive weight on each compact set gives uniqueness, also against the signed density used for oscillations.
Every subsequence has a vaguely convergent subsequence, so uniqueness implies convergence of the whole sequence.
For (6) either the finite limit of \(H\) or the compact majorant applied to the translates gives the bound for \(b=1\).
The argument includes \(c=0\).

### Exact transfer from intervals

I checked [C1228 (7)–(11)](../../claims/Yin_C_A1228_v1.md#one-group-for-the-tests) directly at Git blob `7e35bc641f6d90f8246dbc543826865362eb9d5d`.
The central coordinates for distinct forbidden bits are independent generators, and the displacement \((j,r,i)\) selects just the intended row.
The forward shift samples the \(n\) arrivals, so the bit product after the two transfers gives precisely \(m(n)\) independent restrictions.
The third transfer uses the ordered suffixes in [C1223 (1)](../../claims/Yin_C_A1223_v1.md#realization-in-two-generators).
Conjugation by the shift in its direct limit preserves the embeddings, and multiplication by \(s^n\) conjugates the squared modulus without changing its law.
The injectivity from [C1220 (7)](../../claims/Yin_C_A1220_v1.md#integral-examples-of-each-depth) applies to every such start entry, with identity at \(n=0\).
On failure the commutator has infinite order, so its circle law bounds the small mass exponentially.

Each possible origin in the interval has the same start pattern probability.
Summing the origin diagonals counts one successful start with weight \((1-q_0)^2q_0^n2^{-m(n)}\), with no further length factor.
The triangular inverses have polynomial norm in \(n+2\), so both shear comparisons shift the negative logarithm by \(O(\log(t+2))\) for \(n\le t\).
Strict inequalities on transported spectral subspaces preserve the open threshold convention.
The complementary register block contributes zero there for large \(t\), and the sum of the dimensions for \(n>t\) costs \(O(\sum_{n>t}(n+1)q_0^n)\).
The matrix units contribute \(2^{-l}\) against the summed trace.
Squaring \(x\) in modulus and the square at the successful start each halve the threshold, giving \(t/4\) in (13) with the fixed denominator absorbed in the error.
These checks use only the increment restrictions, prior to choosing any target weights.

Since \(t_+\le t\) eventually, monotonicity gives the reverse bound from \(H_B\) to \(H\).
At \(y_\pm=y+O(1/y)\) the derivative estimate from (12) permits shifting back to \(y\) without any continuity of \(b\).
The coefficient \(2^{-l}4^p A K_a\) is one by (10).
For each fixed \(r>0\) the exponential remainders are integrable at infinity against \(rt^{r-1}dt\).
Bounding \(t_\pm\) between \(t/5\) and \(t/3\) and using summability at bounded thresholds proves (14) in both directions.

### Realizing measures and rounding

The kernel integral in (16) is locally bounded because \(\lambda(u)\ge 2(L+1)\) dominates the allowed growth of the masses.
For a compact test, the nearby error tends to zero uniformly per unit mass as the kernel concentrates.
After division by \(b(y)\), the distant bands cost at most a constant times \(e^{-(L+2)j}\) and each fixed band tends to zero.
This proves (17) for singular measures as well as densities.
The extra term is negligible relative to \(b(y)\), even for exponential decay.
It dominates the integrated contribution beyond \(2z+2\) in (18), since \(6/5>11/10\).
On the remaining range the log kernel varies by \(O_M(z^{-4/5})\), sufficient for relative control on every mesh cell.
The compact majorant in (17) then bounds both the integrated mass and its sampled counterpart by \(O(b(y))\).

The increment \(x_{n+1}-x_n\) in (19) tends to \(\log_2(q_0/q)\) because the adjacent sampled values have ratio tending to one.
The positive lower bound on increments limits the length of each block with constant \(\lfloor x_n\rfloor\).
The upper bound \(k-1\) leaves one unit for changes of the rounding choice.
At a block boundary the floor increases by at least one, so even a downward change of choice preserves monotonicity.
The initial value is reachable from zero.
Each signed adjustment within a block moves in one direction, and the overshoot after any crossing is bounded by the block length.
Thus (20) controls partial sums throughout all blocks.
Uniform continuity, (18) and the adjacent mesh ratio bound the variation of the sampled test by \(o(1)\) times its window mass, including the boundary cells.
Summation by parts proves (15).
Its compact majorant transfers the unit interval bound to \(\eta\), allowing the Gaussian tails to be cut off for both measures in (7).

For a compact parameter interval \(q\) stays away from zero and one.
The same dyadic start law and number of bits therefore work throughout, with \(l\) and the denominator fixed before the choice of relations.
Different displacements in the commutator group allow all countably many rows with the same translations and generators.
The torsion-free components and the two shift quotients annihilate every finite subgroup, leaving only elementary abelian lamp groups.

### Moment and profile boundaries

For \(r<p\) the factor \(e^{-(p-r)y^2}\) in the tail integral dominates \(b(y)\).
For \(r>p\), C1229 (2) at \(a<d<\min(1,r-1)\) gives a positive exponential gain in \(N\) against a loss \(O(N^{11/20})\) in the logarithm.
This covers even the zero target measure.
At \(r=p\) the powers and exponentials cancel, and the rounding factors stay between \(1/2\) and two.
The finitely many initial moments are finite by C1226 (4) with \(d>a\).
By (18) and the exact cell integral \(v/2\), the remaining sum of \(g(z_N)\) converges exactly when \(\int_0^\infty z g(z)\,dz\) does.
The right half of \(k_u\) contributes at least \(u/2\) to its first moment on the half-line, while the mean absolute displacement is \(1/\lambda(u)\).
Local finiteness thus gives precisely (8).
For \(b=h\) the positive lower bound on the convolution divided by \(h(y)\) follows from (2) on \([y,y+1]\), justifying the relative error in (9).

The translated copies centered at \(4j^2\) are separated by gaps growing to infinity, so each fixed compact test eventually sees exactly the desired restriction.
This realizes all the asserted bounded local limits.
The Gaussian Fourier multiplier is \(e^{-\sigma^2\omega^2/2}\) by the differential equation for \(J\) in the claim.
Along the period sequence uniqueness forces the signed preimage to be positive, which permits exactly \(|c|\le e^{-\sigma^2\omega^2/2}\).
At equality its density can vanish, and restriction to the half-line still costs only a vanishing Gaussian tail.

### Inputs and source coverage

I checked the cited interfaces against [R1176](Yin_R_A1176_v1.md#finding), [R1179](Yin_R_A1179_v1.md#finding) and [R1178](Yin_R_A1178_v1.md#finding), using their unchanged supporting arguments at the indicated scopes.
For the embedding and injectivity I also compared [R1175](Yin_R_A1175_v1.md#finding) and [R1172](Yin_R_A1172_v1.md#finding).
Removing each appended decision and restoring its initial selector reproduced the five reviewed candidate blobs.

I checked the statements in the 23 February 2007 BHV08 draft and Tao11 author's preliminary edition directly and accept them at the following scopes.
[BHV08, Appendix A.3, p. 316](../../literature/pdf/BHV08--draft-2007.pdf#page=322) represents the positive functional on the locally compact line, with no total mass restriction.
The circle images are finite signed regular Borel measures, and [Example A.2.5(iv), p. 315](../../literature/pdf/BHV08--draft-2007.pdf#page=321) identifies all characters of the circle.
The injectivity after [Definition D.1.1, pp. 392–393](../../literature/pdf/BHV08--draft-2007.pdf#page=399) applies with either Fourier sign.
For attribution the locally computed Gaussian multiplier agrees with [Example D.2.1, pp. 394–395](../../literature/pdf/BHV08--draft-2007.pdf#page=400) at \(t=\sigma^2/2\) and frequency \(\omega/(2\pi)\).
[Tao11, Theorem 1.7.15, pp. 200–201](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) applies to nonnegative Borel kernels for the sigma-finite measures here, with positive and negative parts of the compact tests integrable by the preceding bounds.
I found no missing source input at these uses and did not audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1232_v1.md#statement) | All hypotheses and (1)–(10), including the converse for the specified operators, compact parameter intervals, simultaneous examples, local limits and sharp oscillation bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1232_v1.md#argument) | Whole argument from the uniform Gaussian estimates through inversion, trace normalization, smoothing, rounding, moments and realization of the boundary profiles. |
| [Finding](#finding) | [C1226](../../claims/Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) | Exponent smoothness, curvature of the rate function and (4) at all depths including zero. |
| [Finding](#finding) | [C1229](../../claims/Yin_C_A1229_v1.md#decision-reviewed-amplitude) | Compact uniformity, positivity and normalization in (1), and the moment equivalent (2) at and above the critical order. |
| [Finding](#finding) | [C1228](../../claims/Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Construction (7)–(11) for arbitrary admissible increments, trace on intervals, three transfers, elimination, matrix units, finite subgroups, fixed word and simultaneous rows. |
| [Finding](#finding) | [BHV08, Appendix A.3](../literature/BHV08/readme.md#regular-probability-measures) | Positive functionals on compactly supported continuous tests on the line and regular Borel measures. |
| [Finding](#finding) | [BHV08, Appendix D.1](../../literature/pdf/BHV08--draft-2007.pdf#page=399) | Fourier uniqueness for finite signed measures pushed to each circle. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the product integrals in the moment tests and approximation by kernels. |
