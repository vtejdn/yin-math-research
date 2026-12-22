---
author: Yin
---
# Independent review of simultaneous state choices for marked groups

## Finding

At 2026-12-22T03:14 UTC I found that the [argument of C1209 v1](../../claims/Yin_C_A1209_v1.md#argument) establishes its [whole statement](../../claims/Yin_C_A1209_v1.md#statement).
I checked the [initial proposal](../../claims/Yin_C_A1209_v1.md#decision-initial) at Git blob `7f785288c87e29fe092fd3cb6e523eb565a537cb`.
I reviewed it for Yin in an isolated agent context without participating in the development or repair of the proof.
I received the fixed input, scope, research objective and applicable instructions without proposer dialogue or defenses.
I formed my initial findings from the statement, argument and necessary mathematics before consulting assessment outcomes or earlier reviews of the inputs.
This finding makes no Task completion judgment.

### Uniformity at zero and infinity

For each template the norm bound is independent of word identifications, and each moment uses just finitely many word tests.
Thus continuous functions on the common compact singular interval give continuous integrals, including for rectangular matrices with mass equal to the input width.
Zero padding preserves the nonzero singular law under the [summed trace convention](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
In (4) the difference between a cutoff integral and the kernel mass bounds the mass of the positive singular values where the cutoff equals one.
With continuous kernel mass, the open sets where this difference is below any fixed tolerance increase to cover the compact family.
The same uniform argument works for the increasing approximants to the omitted negative logarithm.
For a cutoff \(T\) exceeding the maximum of one such approximant, the excess over \(T\) is bounded by the approximation error.
Conversely (1) controls the mass on \((0,e^{-T-1}]\) and hence the error from cutting out zero after any fixed truncation.
These comparisons allow an atom at zero, including the zero template.

The homogeneous graph equations of C1191 (6) prescribe the output for every input even when the auxiliary coordinates are nonunique.
Clearing denominators only there leaves the selector rows integral.
This construction uses the same matrix in every group and does not require the deviation hypothesis of C1191.
Cutting its inverse changes the selected entry by rank at most the mass in (4).
For the bounded transform the direct difference costs one copy of that rank, and the difference of the two Gram matrices costs at most two more.
For fixed \(a>0\) the resulting trace error is bounded by three times the discarded mass divided by \(\sqrt a\).
At a fixed spectral cutoff, norm approximation of the inverse cutoff and then of the bounded transform gives trace continuity.
Letting \(a\) decrease uses only the uniform bound on the original expression.

Polar decomposition exchanges the nonzero tails with those of the relative inverse.
The comparisons of spectral subspaces use summed traces in all corners.
On integrating in the logarithmic variable, the sum estimate shifts the lower endpoint by \(-\log 2\), and the product estimate halves it with a factor two outside.
These changes preserve both bounded integrals and vanishing excess tails.
Taking entries and assembling matrices thus work in both directions, including finite complex linear combinations.
The positive logarithm of the original integral template is uniformly bounded, so its lower determinant bound controls exactly the required negative integral.

### The infimum and the order of quantifiers

Every marked group here is countable and every integral matrix over it is an evaluation of a word template.
C1200 identifies the extension algebra, and C1201 gives the finite-cost premise of C1202 separately in each group under individual finiteness.
In (5) the squares use the factors \(e^{-T/2}x_j\), also for \(T=0\).
Both terms in the infimum are nonnegative for arbitrary extending states.
The two scalar bounds compare the suprema at \(T\) and \(T/2\) up to an error tending to zero.
An assignment with uniformly bounded expectation makes its second term tend uniformly to zero, proving the lower bound even for an infinite limiting supremum.
For a finite limit, choose one \(T\) and a common error so that the near minimizers have objective at most \(M\) arbitrarily close to that limit.
Their expectations are bounded by \(e^T(e^M-1)\) without any attainment or continuity requirement.

For \(l=2r+1\) the squares for \(Y^l\) use \(x_jY^r\), and for \(l=2r\) a single square of \(Y^r\) suffices.
The logarithms compared in the proof differ by at most \((l-1)\log 2\), so the cutoff displacement preserves the limit, including infinity.
C1202 supplies the variational identity for all amplified states with normalized trace by the corner construction and the amplified admissible density.
There is no dimension factor in (3).

For criterion 2 a bound on the sum controls every individual expected square by positivity.
In reverse, the list consisting of zero gives the finite-cost premise and the singleton lists control each logarithmic integral by (5).
For criterion 3 the same assignment works on every power separately.
Its fixed cost bound dominates every integer multiple of the excess limit, forcing zero.
This use of a common bound is essential to the inference.

### Continuous choices

Uniform tightness gives (6) by first controlling the large singular values and then shrinking each rational weight on the bounded interval.
For (7) the excess integral above \(T\) bounds half the first moment on the region where the positive logarithm exceeds \(2T\).
Thus the large values cost arbitrarily little uniformly even for the logarithmic test.

The resolvent factorization holds in the affiliated algebra.
The two positive products of \(U_N^{1/2}R^{1/2}\) with its adjoint have the same nonzero law, and the product with \(R\) in the middle is dominated by \(U_N\).
This bounds the trace loss by (6) without any commutation assumption.
Under (7) each \(R_N^{-1}\) has integrable positive logarithm, so multiplicativity gives (8) with finite terms and the indicated sign.
Summing the bounds for indices greater than \(N\) gives the uniform remainder \(2^{-N}\delta\) in both estimates.
For the logarithm, the regularized integrals increase in \(N\) by spectral order and converge at fixed regularization by strong convergence of bounded contractions.
Taking the supremum also over decreasing regularization then gives the integral at the strong limit.

The limit with weights divided by \(l\) vanishes on the kernel of \(R_\infty\) by the bound \(lR_\infty\).
Its trace tends to one by summable domination, excluding any such kernel by faithfulness.
Conjugating the positive differences gives the asserted bounded products, including the bound for \(x_j(R_N-R_\infty)^{1/2}\) used in the trace error.
Normalization divides by at least \(1-\delta\) and costs at most another \(\delta\) in trace norm.
The normal vector criterion therefore gives faithful extensions, and the uniform trace errors give continuity on each expression.
The graph bounds of C1200 apply to each group because the rational subring supplies the common bounded denominators.
The test columns chosen at the limit lift to fixed expressions, so their two bounds remain continuous across groups and squeeze both marked observations.
For fixed \(N\) the moments of \(R_N\) are continuous and the logarithmic tails of \(R_N^{-1}\) vanish uniformly under (1).
Truncation and the uniform remainder in (8) give continuity of the cost by the normal formula in C1201.
The normalization adds \(\log\tau(R_\infty)\le0\) to the negative logarithmic integral, keeping the cost at most \(\delta\).
Conversely the error in the rank test is at most the input width times \(\eta\) by normality and uniqueness of extension.

### Evidence and source scope

I checked the invoked arguments against [R1142](Yin_R_A1142_v1.md#finding), [R1151](Yin_R_A1151_v1.md#finding), [R1152](Yin_R_A1152_v1.md#finding) and [R1153](Yin_R_A1153_v1.md#finding).
Restoring each initial selector and omitting the later decision reproduced the reviewed blobs for C1191, C1200, C1201 and C1202.
I checked [HS07, author edition, pp. 3–7](../../literature/pdf/HS07--author.pdf#page=3), including the fraction arguments and the two printing errors recorded in U001.
I accept Propositions 2.5–2.6 for the faithful normal tracial state, using the [bounded formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without a new audit of its original proof.
HS07 counts the kernel, and the factors in the resolvent identity are injective with finite logarithms.

For attribution of the local dimension estimates I checked [FK86, published pp. 271–276](../../literature/pdf/FK86.pdf#page=4), §§1.2–1.3, Proposition 2.2 and Lemma 2.5(iii), (v)–(vii) at statement and applicability depth.
The operators are measurable in finite trace.
Taking singular number parameters just above the discarded masses gives the strict upper tail bounds for order, addition, compression and multiplication, also at atoms.
The Claim gives its own projection arguments for these comparisons.
I found no unresolved source dependency in the reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1209_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1209_v1.md#statement) | All three criteria, continuous choices, marked observations, the cost infimum, powers and amplifications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1209_v1.md#argument) | Whole proof through (1)–(8), including the uniform estimates and both directions of each criterion. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Uniform realization of rational regular expressions by integral relative inverses in (6). |
| [Finding](#finding) | [C1200](../../claims/Yin_C_A1200_v1.md#decision-reviewed-common-domains) | Extension algebra, normal vector test, uniqueness, graph bounds and product tails. |
| [Finding](#finding) | [C1201](../../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost) | Measured cost, normal density formula and individual criterion on countable groups. |
| [Finding](#finding) | [C1202](../../claims/Yin_C_A1202_v1.md#decision-reviewed-energy-ratios) | Variational identity (1) for sums of squares and all states at each normalized amplification. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic class and multiplicativity for the injective resolvents in (8). |
| [Finding](#finding) | [FK86](../../literature/pdf/FK86.pdf#page=9) | Attribution of the locally proved singular tail comparisons via Proposition 2.2 and Lemma 2.5. |
