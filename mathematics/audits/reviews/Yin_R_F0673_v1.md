---
author: Yin
---

# Independent review of spread with missing equations at sparse sources

## Finding

On 2026-12-26T21:06 UTC a separate agent for Yin, uninvolved in proof development, inspected the complete [statement](../../claims/Yin_C_F0669_v1.md#statement) and [argument](../../claims/Yin_C_F0669_v1.md#argument) of the candidate dated 2026-12-26T20:58.
This initial review used the fixed candidate, its specified mathematical inputs and the linked definitions, without development discussions, author defenses or prior review conclusions.

**Verdict.** Estimate (2) passes, including the aggregate alternative and arbitrary sample-dependent omitted sites of bounded count.
Estimate (4) passes for **one fixed channel idempotent** as in the [cited setup](../../claims/Yin_C_F0657_v1.md#statement), evaluated with the fixed multipliers on the regular compact sets.
There is a material ambiguity in the words “are fixed by a channel idempotent” in v1.
They specify the action on the forcings but do not expressly say when the idempotent is chosen.
If existence of such an idempotent is tested afresh at each size, (4) is false, as shown below.
I would specify the fixed idempotent before quantifying over the columns and sample events, and limit adoption to that scope.
Any substantive change of the quantifier requires independent rechecking of the revised statement and its use in (4).

### The sparse test with a bounded number of exceptions

Set \(r=e^{-v_n}\) and use the capped numbers \(p_{ihj}\) of (2c).
For \(\mathcal V\ne0\) the qualifying sets are the color sets meeting every list that spans \(\mathcal V\) by the spaces \(\mathcal T N_j\).
Indeed a disjoint spanning list exists precisely when the complement spans.
Every qualifying set is nonempty, so (1) gives (2c) with any cap constant \(C'_0>2\) by summing at least \(\min(C'_0\log n/n,\alpha_n)\) over the \(n-1\) partners.
Conjugation preserves these probabilities.

The fair pair construction in the [sparse argument](../../claims/Yin_C_F0657_v1.md#sparse) works for each normalized entry separately.
If a closed ball of radius \(r/2\) has mass at least half, it and the exterior of the concentric closed radius-\(r\) ball supply submeasures of mass \(p_{ihj}\) each.
Otherwise two independent draws separated by more than \(r/2\) have conditional endpoint laws dominated by twice the original law, since the conditioning event has probability at least half.
The cap gives \(4p_{ihj}\le1\) eventually, so in either case a component of weight \(2p_{ihj}\) is available, with the remaining law nonnegative.
Zero weight needs no pair.
Independence is needed only within the size.
For fixed \(E'\), each crossing entry uses a distinct unordered pair and color, with no reuse between exterior rows.
Conditioning on the diagonals preserves this independence.
By (D-trunc) the expected count of sites with a diagonal larger than one in modulus is \(o(n)\).
Independence across sites gives an exponentially small upper tail at each fixed \(\eta n\), for example by taking the exponential moment at one.

Freeze all but the selected fair bits on the \(m'\) retained rows.
The two sums on a row differ in one coordinate by modulus greater than \(r/2\), exceeding \(2\sqrt2\,r n^{-K_0}\) eventually.
Hence at most one bit gives a bad row for a given admissible array of coefficients.
The tests for both bits use \(M=O(m')\) real hyperplanes in \(D=O(l)\) variables.
Scaling down slightly preserves the weak tests and leaves every failed comparison strict, and the lower bounds on coefficients need only hold before scaling.
The region bound \(\sum_{k\le D}\binom Mk\) used in [the cited count](../../claims/Yin_C_F0398_v1.md#spread) follows by adding one hyperplane and bounding the new regions by the regions cut out on it.
This gives \(\exp(O(l\log(2+m'/l)))\) patterns, including the range \(M\le D\).
For each admissible pattern, allowing \(j\le s\) successful rows leaves at most \(2^j\binom{m'}j\) assignments for that \(j\), since every other bit is forced or impossible.
The sum over \(j\) costs at most \(C_s(1+m')^s\).
Together with the pattern count it is bounded by \(\exp(C_{\lambda,s}l+\lambda m')\) for any fixed \(0<\lambda<\log 2\).
Thus averaging \(2^{-m'}e^{\lambda m'}\) gives the claimed exponent via \(\prod_i(1-(1-e^\lambda/2)q_i)\).
This count already permits deleting any \(s\) rows after seeing the sample.

For clarity, let \(\theta n\) bound \(l'\), choose \(c>2\) below the aggregate liminf and put \(A=C'_0\) times the number of active colors.
With \(s_i\) the sum of the tested \(p_{ihj}\) on row \(i\), on the good diagonal event
\[
 \sum_{i\in I'}s_i\ge(c-A(\eta+\theta))l\log n,\qquad
 s_i\le b=A l\log n/n,\qquad q_i\ge1-e^{-2s_i}.
\]
The cost of choosing the support, tested sites, colors and coordinates is at most \(\exp(l'\log(en/l')+O(l))\).
For \(b\le\delta\), use \(q_i\ge2(1-2\delta)s_i\) and choose the small parameters so that
\[
 (2-e^\lambda)(1-2\delta)(c-A(\eta+\theta))>2+2\epsilon .
\]
The resulting bound \(\exp(-(1+\epsilon)l\log n+O_s(l))\) is summable even starting at \(l=1\).
For \(b>\delta\), concavity gives \(q_i\ge (1-e^{-2\delta})s_i/b\), hence a fixed positive multiple of \(n\) in the sum of the \(q_i\).
Decreasing \(\theta\) absorbs both \(\theta\log(e/\theta)n\) and \(O_{\lambda,s}(\theta n)\).
These summable estimates transfer to any cross-size coupling.
They require no growth rate for \(v_n\).

### Stable coordinates and the forcing term

The input and conjugate output algebras contain the auxiliary matrix units by summing \(L_{j,U_jD}\) and \((N_j\otimes D U_j)U^{-1}\), respectively, over \(j\ge0\).
Thus the stable ideal and its right translate by \(U^{-1}\) admit the full auxiliary block decompositions used in the proof.
Multiplication by \(L_{j,D}\) gives \(\mathcal T N_j\subseteq\mathcal V\), including the drift.
For the reverse noise span use \(\mathscr I_\infty\mathscr I=\mathscr I_\infty\), eliminate normalized drift factors by the substitution, and absorb trailing auxiliary units into the last noise generator.
This proves the full span without a marked coefficient.
For every spanning list the coefficient rows in the basis of \(\mathcal V\) consequently have full column rank when stacked.
There are finitely many color subsets, so fixed left inverses over the finite level extension are uniformly bounded on the indicated compact regions after the finite exclusions.

At each of the top \(l\) sites with \(r_l>0\), the colors satisfying \(\|D'_jY_h\|_\infty\ge c'r_l\) meet every spanning list by this left inverse bound for a sufficiently small fixed \(c'>0\).
Dividing the coefficients by \(c'r_l\) gives more than \(s\) successful rows outside the top \(l'\) sites.
Take \(s\) bounding the union of the omitted sites across the columns.
On a surviving equation the contribution from those top \(l'\) sites has norm exceeding \(c' r_l e^{-v_n} n^{-K_0}\).
The drift, bounded diagonal and remaining terms have total norm at most \(C n^4 r_{l'+1}\), since the second moment \(1/n\) gives probability \(O(n^{-5})\) that any off-diagonal entry exceeds \(n^3\) in modulus.
This also precludes \(r_{l'+1}=0<r_l\).
Iterating \(l\mapsto l'+1>(1+\epsilon)l\) to a fraction smaller than \(\theta/2\) takes \(O(\log n)\) steps.
The site norms and \(h_i\) are comparable in fixed dimension, also after decreasing rearrangement.
Deleting \(o(n)\) sites leaves at least half the designated fraction among the top sites eventually.
The event is uniform because the sparse test already covers every coefficient array, including those from arbitrary rows, solutions and regular levels.

For (4) write \(P\) for the fixed output idempotent.
In the [amplified iteration](../../claims/Yin_C_F0657_v1.md#forcing), insert \(U^{-1}(P\otimes I)U\in\mathscr I_\infty\) on the normalized right side before substituting the actual equations at **all** sites.
Every resulting term is stable, including the drift, and every remaining branch acquires a noise factor at each step until the fixed stabilization index.
The same scalar coefficients work for all copies because \(P\) is common.
Left multiplication by each fixed \(B\) preserves the ideal.
After contraction by the rows the cost against \(\max_i h_i\) is polynomial in \(n(1+\max_j\|W_j\|)\), using bounded expansions of these fixed matrices.
Its logarithm is \(o(n)\) by (3) and the off-diagonal bound, and the exponent in (2) is \(o(n)\) under either stated concentration option.
The argument restricts pathwise to any indicated sample event and applies equally to transposed letters.
If the ideal vanishes, (2) is vacuous and the iteration forces all columns to vanish under the hypothesis of (4).

### Why the idempotent quantifier matters

Take \(N_0=I_2,\ N_1=E_{12},\ N_2=\mathrm i E_{22}\), with scalar auxiliary substitution \(U_1=U_2=0\).
Here \(U=I_2\) and the algebra is the span of \(I_2,E_{12},E_{22}\).
The last two units span the noise ideal, which is already stable because right multiplication by \(E_{22}\) fixes every element of this ideal.
Take independent real symmetric letters with zero diagonals and independent equiprobable strict upper entries \(\pm n^{-1/2}\).
They meet the array hypotheses, (3) and (1) with \(v_n=\max(1,\log n)\) and \(\alpha_n=1/2\) eventually.
Let \(f\) be the first site vector and \(t=e^n\).
The single forcing \(\binom{tf}{f}\) is supported on one site and fixed by \(P_t=E_{22}+tE_{12}\), an idempotent in the output ideal.
The solution in its two channels is
\[
 u_2=(I+\mathrm i W_2)^{-1}f,\qquad u_1=tf-W_1u_2 .
\]
Hermiticity gives \(\|u_2\|\le1\), and the first row of \(W_1\) has norm at most one.
For \(\rho=(1,0)\) the indicated basis gives \(h_i=|u_2(i)|\le1\), whereas \(B=I_2\) gives \(|u_1(1)|\ge e^n-1\).
This contradicts (4) for a size-dependent choice of idempotent on every sample.
At a single regular level no fixed idempotent in this ideal fixes all these forcings, since its second column would have to be \((e^n,1)^{\mathsf T}\) for every \(n\).

The project references supply the required arguments at the scopes below.
No singular-evaluation convergence assertion or completion of Axis B was reviewed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0669_v1.md#statement) | All hypotheses and both estimates, with the fixed-idempotent qualification and counterexample to the size-dependent reading. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0669_v1.md#argument) | Whole proof, including both probability ranges and the limits of uniformity in (4). |
| [Finding](#finding) | [Stable ideal](../../claims/Yin_C_F0669_v1.md#ideal) | Full stack, retained equations, iteration and all fixed multipliers. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular rational evaluation problem only. |
| [Finding](#finding) | [Array and channel conventions](../../claims/Yin_C_F0657_v1.md#statement) | Fixed chart data, normalized arrays and fixed output idempotent. |
| [Finding](#finding) | [Aggregate criterion](../../claims/Yin_C_F0657_v1.md#partial) | Capped probabilities and deletion sets for the full stable span. |
| [Finding](#finding) | [Sparse estimate](../../claims/Yin_C_F0657_v1.md#sparse) | Fair pairs, uniform counting and rearrangement with no Gaussian columns. |
| [Finding](#finding) | [Hyperplanes](../../claims/Yin_C_F0398_v1.md#spread) | Region count and weak threshold comparisons only. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0657_v1.md#forcing) | Stable span and all-site expansion (3)–(4) with one fixed idempotent. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0628_v1.md#statement) | Second moments of strict upper entries. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, (L-off) and (D-trunc) definitions. |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0643_v1.md#actions) | Normalized generators, stable power and specialization. |
| [Finding](#finding) | [Auxiliary blocks](../../claims/Yin_C_F0643_v1.md#prescription) | Matrix unit decomposition of the translated ideal. |
