---
author: Yin
---
# Independent review of spectral observations on finite sets of cosets

## Finding

At 2026-12-22T05:31 UTC I found that the [argument of C1238 v1](../../claims/Yin_C_A1238_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1238_v1.md#statement).
I reviewed the working file for Yin at Git blob `8fd825658ca20578001c823b53218226af652092` as a separate agent with no role in developing the proof.
I first inspected the mathematical text, the declared inputs at their cited scope and the original passage of VV16.
Only after forming my findings did I consult the assessments and the relevant prior reviews of the inputs.
This review covers the Claim and its interfaces and makes no Task completion judgment.

### Displacements and separation

The exponential Gram series is positive on every finite family, and the original kernel has unit diagonal and is invariant under left translation.
The squared displacement of the resulting unit vector is \(2(1-\exp(-b^2 d(g)^2/2))\).
Its square root divided by \(b\) tends to \(d(g)\) including at zero.
This argument works within each fixed group and preserves the common set of indices in (1).
Realification gives the reverse test.

I checked the event estimate in C540 and the Gaussian construction in C544 against [R483](Yin_R_A0483_v1.md#finding) and [R487](Yin_R_A0487_v1.md#finding).
In C540 the three possibly nonzero corners of the commutator with a relative inverse each cost at most the original commutator rank.
Scalar constants commute with the event projection and contribute no weight, even for arbitrarily large coefficients.
The bounded output controls the operator norm of the commutator because its two off-diagonal blocks have orthogonal inputs and outputs.
Thus the squared Fourier coefficients in (4) of C540 have precisely the event weights needed here.
The real Gaussian law on the countable orbit is invariant by its covariance, and opposite signs occupy angular measure \(2\theta\) out of \(2\pi\) for vectors at angle \(\theta\).
The disagreement is zero for coincident vectors and otherwise asymptotic to \(bd(g)/\pi\).
Taking the limit on finite subsums and then their supremum proves (6).
A coefficient bounded below in modulus by \(\epsilon>0\) along \(\omega\) contributes at least \(\epsilon^2d(g_j)\) for every test there.
The fixed occurrence counts and uniform output bound therefore give one common constant in (1), proving (7).

Symmetry, the triangle inequality and finite intersections give a subgroup and allow repeated substitution of witnesses for idempotence.
Inclusion and monotonicity follow by using the same elements of the testing subgroup.
Changing the base point by the inverse of a conjugator gives the required conjugation identity in both directions.
Pushforward decreases the translation differences in \(\ell^1\), and the ratio of the two level-set integrals bounds some nonempty level's relative boundary sum.
This proves preservation of coamenability.
The coset permutation tests have zero right side and displacement \(\sqrt 2\) at an excluded coset.
For the marking \((1,j)\) the relation \(u+jv=0\) holds along \(\omega\) only for \(u=v=0\).
For \(v\ne0\) the displacement \(|u+jv|\) escapes every fixed bound while the first letter alone generates every approximating group.

### The trace comparison

For each fixed \(F\), (8) uses finitely many marked identities and the two row maps have squared norms bounded by \(M\).
Distinct cosets give \(u_a^{-1}u_b\) and its inverse outside \(L(H)=H\).
Thus (7) kills each contributing off-diagonal trace in (9) even if some cosets merge at the approximations.
The same test applies to bounded products of entries of the coset projections.
Indeed the finitely many scales fall into fixed cases on a common set in \(\omega\), and the positive finite case uses a fixed inverse formula with the scale entering only as a scalar.

At finite positive scale the graph has the dimension of its input, and \(A_jU=VA_{F,j}\) sends each graph vector to a graph vector under \(J\).
At zero the two summands have this total dimension by polar decomposition, with projections expressible using the relative inverse.
Equation (8) carries the kernel into the kernel and the range into the range, and boundedness of \(V\) gives the inclusion for their range closures.
At infinity the input projection gives (10) directly.
Thus \(B=PJ(I-Q)\) in all cases.
The orthogonal right supports of \(JQ\) and \(B\) give \(\|PJ\|_2^2=\|JQ\|_2^2+\|B\|_2^2\).
Since \(JJ^*\le MI\) and (9) gives \(\lim_\omega\|JQ\|_2^2=nN\), this proves (11).

The extra term in \(J^*B-B^*B\) pairs with \(Z_j\) through \((I-Q)Z_jQ\), a bounded regular matrix of trace zero.
Consequently (9) removes it in the limit.
Pairing \(B^*B\) with a contraction costs at most its trace and preserves nonnegativity for positive tests.
Embedding input tests by zero on the output gives (13), with \(\|D\|_2^2\le\|B\|_2^2\) by compression.
In particular \(UU^*=NI\) and (9) yield the sign and the factor \(1/N\) in (3).

### Products, limits and ranks

Moving \(U^*\) through the first \(k-1\) factors in the \(k\)-th summand keeps their order since each \(T_i\) is selfadjoint.
The term with \(U^*D_k\) has a cyclically ordered contraction on coset coordinates, so (13) bounds it by \(n(M-N)\) in the limit.
Each of the \(k-1\) other terms pairs two errors by trace Cauchy–Schwarz with the same bound.
Summing and normalizing gives exactly \(d(d+1)n\eta/2\), including repeated factors and zero boundary.

I accept [VV16, Theorem 1](../../literature/pdf/VV16--arxiv-v1.pdf#page=1) at arXiv:1507.05235v1, page 1, for uniform Bernstein approximation on \([0,1]\).
I checked its statement and applicability without auditing the source proof.
Each \(T_i\) and \(T_{i,F}\) is a positive contraction, and both traces have mass \(n\) after dividing the coset trace by \(N\).
For a fixed polynomial product the finite sum of monomial errors tends to zero as \(\eta\to0\) after the marked limit.
Uniform approximation of real and imaginary parts then gives the claimed recovery for continuous functions, with no assertion of the same degree bound for arbitrary continuous tests.

With the summed trace, cyclicity in C1078 (2) gives \(F(s^{-1}A\mid\varnothing)/2=\mathrm t(I-T_s(A))\) for finite positive \(s\).
The complementary trace at zero is the rank by polar decomposition, consistent with the exact observation and [R1035](Yin_R_A1035_v1.md#finding).
For fixed coefficients the constant marked sequence gives the second error in the same interval \([0,n\eta]\), since the right coset decomposition preserves the subgroup rank.
Subtracting those errors costs only \(n\eta\).
In particular \(\delta(A_F)\ge N(\delta(A)-n\eta)\), giving the asserted linear growth for a positive jump.
The entry construction preserves integrality.
C811 and [R763](Yin_R_A0763_v1.md#finding) justify the comparison with transfer to a stabilizer up to arbitrary positive loss without separation.
That comparison supplies no premise for (3)–(5).
The estimates use fixed finite sets before Følner passage and give no integration bound over unbounded logarithmic scales.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1238_v1.md#statement) | All hypotheses and conclusions, including closure, examples, (1)–(5), continuous tests, order of limits and jump growth. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1238_v1.md#argument) | Whole proof, including (6)–(13), moving coefficients and scales, endpoints, products and rank normalization. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#an-estimate-for-fourier-coefficients) | Probability event estimate (4), regular operations, weighted occurrences and bounded outputs. |
| [Finding](#finding) | [C544](../../claims/Yin_C_A0544_v1.md#an-event-with-a-small-boundary) | Gaussian coordinates on the countable orbit and the real angle calculation. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#what-the-points-are) | Both observations in (2) for the group trace and empty background. |
| [Finding](#finding) | [VV16](../../literature/pdf/VV16--arxiv-v1.pdf#page=1) | Page 1, Theorem 1, statement and applicability to continuous functions of positive contractions. |
| [Finding](#finding) | [C811](../../claims/Yin_C_A0811_v1.md#statement) | Comparison with (2)–(3) for upward rank jumps to a stabilizer without separation. |
