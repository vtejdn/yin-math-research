---
author: Yin
---

# Independent review of logarithmic errors for compression by lamp rows

## Finding

At 2026-12-29T21:58 UTC I independently checked the whole [initial proposal of C2466 v1](../../claims/Yin_C_A2466_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I used an isolated context with the fixed proposal, the necessary input texts and the relevant contract, without development discussion or prior review reports.
I find the statement proved at the declared interfaces, including the uniform estimates as the rank tends to zero.

### Rank and logarithmic comparison

The bounded truncations at integer heights together use only countably many Fourier coefficients.
Coset decomposition preserves their laws and those of the original lamps under the subgroup inclusions, including the enlargement to split a spectral atom.
In Fourier coordinates each row has identity second moment, independently at all sites and across rows.
This proves (6) with the unnormalized matrix trace.
The row estimate of C2452 gives cost at most \(48+\log c_m\le49\) in C2449.
For \(q\) copies of \(Y/\sqrt q\), the empty subset costs \(q\) in the rank minimum and the best nonempty choice costs \(r\).
In the logarithmic objective only the mean weight enters the Gram matrix, and convexity of the penalty gives (7).

For \(r\le q\), differentiation in \(\log s\) gives at most \(r-q\).
At \(Y=p\), the minimum at one and the rank calculation give the lower bound in (3) by decreasing convergence on the support.
The squared singular values have mean one there when \(r>0\).
Consequently \(Wp\) has both logarithmic parts finite and source exactly \(p\).
These are the hypotheses on the left factor in C2452 (6), so the signed and one-sided comparisons hold even if both parts for \(Y\) diverge.
The bound \(r/2\) for the positive part yields absolute error at most \(r+49q/2\).
For rank zero the integrals are empty.

For \(r>q\) the tail has strictly positive squared mass \(q\theta^2\).
If any positive measure of the leading part falls below \(\theta\), monotonicity places the tail in the interval where the chord bound for the logarithm applies.
Its integrated contribution is at least \(q\log(1+\theta^2/a)\), enough for (8) for every admissible \(a\).
Otherwise the leading term alone suffices.
For the upper error the orthogonal split increases the squared singular function pointwise by a function of integral \(q\theta^2\).
Clipping at the moving threshold \(\exp(2g(t))\ge\theta^2\) costs at most \(q/2\) in addition to the leading \(q/2\).
Twice the positive error minus the signed error is thus at most \(26.5q\).
Upper truncation gives a perturbation whose rank tends to zero and eventually leaves the tail past \(q\) fixed, so interlacing and Fatou apply directly to both nonnegative errors.
Squaring the singular values for \(WA^{1/2}\) doubles the logarithms and squares the threshold, giving (2) and the stated scaling for roots.

### Moments and the logarithmic singularity

Pairing opposite phases in \(U_g A U_g\) leaves exactly the diagonal with entries \(\operatorname{Tr}A-A_{ii}\).
Taking \(A=P\), compressing by \(p\) and summing the independent rows gives the second moment in (9).
Strict concavity gives equality in the upper bound of (3) precisely at zero variance, equivalent to \(\sum_{i\ne j}d_i d_j=0\).
Faithfulness and \(p^2=p\) then give the claimed coordinate support.

For three or four occurrences at one site, each inserted copy of \(P\) contributes total spectral weight \(r\).
The scalar moments needed for Hölder are bounded uniformly by phase matching through degree eight.
Singleton sites vanish.
For distinct paired sites the adjacent product and its removed diagonal each cost at most \(r^2\).
The nested product costs at most \(r^2\) by \(\sum_h p_{gh}p_{hg}=P\) and \(\mathbb E U_h P U_h\le rI\).
For the crossed product, positivity bounds the middle \(p_{hg}\) pairing by the two \(P\)-seminorms.
Their squared sums in expectation are exactly the nested estimates with the two endpoint vectors, in opposite site orders.
This justifies Cauchy–Schwarz without rearranging noncommuting factors.
Finite site restrictions converge strongly with a common bound for fixed \(m\).
The analogous row pairing estimate uses \(\mathbb E B_i^2\le rp\), giving fourth moment \(O((r^2+r^3)/q^3+r^2/q^2)\).
Only a single row and site survive in the cubic moment.

For the split in (10), both row fractions are at least \(1/3\).
The two squared distances are bounded by \(3/48\) and \(6x\), each at most \(1/16\).
Thus compression of \(EFE\) to \(e_q(x)\) dominates \(e_q(x)/4\).
Independence permits averaging \(F\) between the two copies of \(E\), where (9) gives the needed operator bound.
Integrating with \(48x\le1/2\) first gives \(J_q=O(r)\) from \(J_k\le49k+r\).
At \(q\ge4\lceil r\rceil\) the improved bound applies to \(k\), and (10) also gives \(a_q(1/96)=O(r^3/q^2)\).
This accounts for the endpoint term in (11).
The cubic expectation and fourth-order remainder each cost \(O(r^3/q^2)\) after taking the trace on \(p\).
The quadratic term therefore contributes \(-\mathrm t D_q^2/4\) to the singular logarithm.
Twice the positive part is at most \(\sqrt{r\,\mathrm t D_q^2}\), and subtracting the signed correction costs \(O(r^2/q)\).
The one-sided comparisons therefore give the absolute estimate in (4).

### Integral tests and limits

The second application to the adjoint has no discarded tail and the two normalizations give precisely the shift \(\log q\) in (5).
For \(q=\lceil r\rceil>0\) the signed comparisons give
\[
  \mathcal P(Y)+r\log q-49q\le\mathcal P(B)\le\mathcal P(Y)+r\log q
\]
also at negative infinity.
Each term contributes at most \(q^2\) copies and each extension has torsion-free kernel and quotient.
At fixed size only finitely many \(q\) occur, hence also finitely many enlarged templates for a fixed input template.
This verifies the reductions over the torsion-free class, with the reverse implications by restriction.
The construction changes the ambient group.
It gives no decision of finiteness for the class.

I checked the cited project results at their uses and did not re-audit their full proofs or the Task.
For source attribution, the recorded SW23 inspection identifies Algorithm 1 and Lemma 8 of the cited version and explains their dimensions.
I found no missing source input in the argument.
The Gaussian comparison supplies no proof step here, and I did not independently audit that paper.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2466 statement](../../claims/Yin_C_A2466_v1.md#statement) | All hypotheses and conclusions (1)–(5), equality, powers and integral tests. |
| [Finding](#finding) | [C2466 argument](../../claims/Yin_C_A2466_v1.md#argument) | Whole proof including unbounded inputs, site and row moments, small eigenvalues and uniformity. |
| [Finding](#finding) | [C2466 initial decision](../../claims/Yin_C_A2466_v1.md#decision-initial) | Fixed proposal and choice of inputs. |
| [Finding](#finding) | [C2449](../../claims/Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Rank and variational inequalities for the repeated blocks. |
| [Finding](#finding) | [C2452](../../claims/Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Row constant, splitting spectral atoms and composition between supports. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Haar phases and expected diagonal trace. |
| [Finding](#finding) | [C2423](../../claims/Yin_C_A2423_v1.md#singular-counts) | Rank interlacing under upper truncation. |
| [Finding](#finding) | [SW23](../literature/SW23/readme.md#yin) | Recorded source comparison only. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and quantifiers of the torsion-free reductions only. |
