---
author: Yin
---

# Independent review of the quadratic Lindeberg converse with up to four square terms

## Finding

On 2026-12-27T21:05 UTC I independently reviewed the complete [candidate](../../claims/Yin_C_F0823_v1.md#decision-four-squares-candidate) for Yin.
I was outside proof development and received the fixed candidate, its input scopes and the review instructions in isolation.
I checked the statement and argument against the specified Task sections and fixed mathematical inputs, without development discussions or earlier review conclusions.

**Verdict.** The argument proves the converse for every polynomial admitting a fixed split that passes the finite test, including all the asserted polynomials with at most four nonzero square coefficients.
The weak and potential conclusions hold under the stated diagonal hypotheses.
The five-square example establishes the limitation of the two-moment inference.
I found no mathematical gap requiring repair at these scopes.
The unrestricted converse for five squares and completion of the broader Task remain outside this finding.

### Reduction and second moments

The normalization of the sum over ordered off-diagonal entries is \((n-1)/n\) times (L-off).
Erasing the diagonal costs vanishing rank fraction in probability above any fixed cutoff and a norm at most that cutoff below it.
The other factors can first be bounded outside a small rank fraction by their expected normalized squared Hilbert–Schmidt norms.
This preserves the weak limit of the means even when diagonal second moments are infinite.

I checked the use of the large-entry argument before any coefficient test.
A uniform positive lower bound on the average second moment in a fixed band gives a positive fraction of rows with band probability sums bounded below and individual probabilities \(O(1/n)\).
Independent disjoint groups then force a positive expected fraction of row norms above \(2L\) for any fixed \(L\).
Discarding rows above a sufficiently large constant retains a positive expected fraction.
For the compression \(G\) of the square to the retained sites, \(\mathbb E\operatorname{Tr}G^2=O(n)\) since distinct two-step paths between different sites have zero cross expectation.
Cauchy–Schwarz and interlacing yield a positive expected rank fraction above \(L\) in absolute value.
With conditional probability at least one half there is a subspace of at least half that dimension on whose unit vectors the other letters have uniformly bounded squared norms.
The signed square term therefore dominates the terms at most linear in that letter for large \(L\), contradicting the compact target.
This excludes fixed bands for each square letter.
The remaining probability above a large cutoff \(R\), summed and divided by \(n\), is at most \(R^{-2}\).
A slow common cutoff thus costs negligible rank, and the removed means cost negligible normalized squared Hilbert–Schmidt norm by Cauchy–Schwarz.

In (5) of the earlier argument the two reversed traversals give variances, and alternating distinct colors force at most two site labels and contribute \(O(1/n)\).
An edge traversed four times contributes at most \(4\eta_n^2\) in normalized expectation on a square letter.
The other letters occur at most twice in any surviving product.
Consequently the formula uses no fourth moment of an untruncated letter and tolerates arbitrary pseudovariances.
With \(v_j=1-d_j\) it gives exactly the deficit \(F_n\) in (2), up to \(o(1)\).
Bounded second moments pass the first moment to the weak limit, while lower semicontinuity of the second gives the required upper bound on the deficit.

### The table inequality and its equality cases

The two sites are independent uniform draws including equal sites.
For a symmetric table the centered row and column functions are orthogonal, and the remainder is orthogonal to both by its vanishing conditional averages.
Thus \(\mathbb E D^2=m^2+2\operatorname{Var}(d)+\mathbb E R^2\).
For a single deficit this yields (3).
For the signed sum it gives the upper bound on \(2\mathbb E T_i^2\), with the sign of \(\bar T^2\) in (4) negative after subtraction.
Conditioning the subset on the same pair gives \(\mathbb E(s_J\mid i,l)=D(i,l)\), so squaring and averaging loses only a nonnegative variance.

Each ordered mixed term in \(2F_n\) dominates its split cost since \(d_j+d_k-d_jd_k\) dominates both coordinates.
Discarded allocations off \(B\) are nonnegative.
The square contribution is \(\beta_j^2(3m_j-m_j^2+r_j)\), counting each square once.
This proves (4) for a single split fixed across all tests.
The zero-mean condition need hold only in the limit.
Removing zero-sum atoms and successively exhausting one atom of an opposite-sign pair represents every balanced limit as a convex combination of the listed laws.
The negative sum of squared marginals is concave, so (1) bounds every such limit from below.
Compactness and (2) now force \(F_n\to0\) and each \(r_j\to0\) on \(B\).

Let \(U,V\) be independent draws from a limiting marginal of a row deficit.
The two nonnegative errors in (3) force \(U+V-\mathbb E U\) to lie in \(\{0,1\}\) almost surely.
Two different support points would give three distinct sums in the support, even for nonatomic marginals.
Each marginal is therefore a point mass at zero or one.
Since there are finitely many letters this gives averaged absolute convergence to a single vertex on the extracted subsequence, without assuming independence between letters at a site.
Balance kills the negative square there, while every selected square contributes strictly positively.
Only the empty vertex survives, proving vanishing deficits along the full sequence.
For \(B=\varnothing\) the deficits already equal \(1/n\) and (4) still forces \(F_n\to0\).

For at most two coefficients of each sign, the larger absolute sign sum squared is bounded by twice the sum of squares.
In the three-against-one case the sum of the three squared weighted marginals is at most the square of their sum, equal by balance to \(\beta_{j_0}^2m_{j_0}^2\).
These bounds yield the stated nonnegative expressions even with the extra weights omitted.
For a single sign the only balanced law puts all mass on the empty subset.
For coefficients \(1,1,1,-1\) the old test indeed requires both \(\lambda\le-2\) and \(\lambda\ge0\).

### Recovery of the remaining letters and convergence modes

Lost second moments above the common cutoff are bounded by the square-letter deficits.
For the remaining letters, equality of the limiting second moments and weak convergence imply the uniform projection bound (7) by subtracting the bounded truncation of the square.
In (8) the linear case follows by conditional expectation.
For a purely mixed letter \(X\), projecting onto the centered dependence on a partner \(Y\) retains the two mixed products and a term with uniformly bounded expected square in operator order.
The latter uses a fourth moment only for a truncated square partner.
The \(YXQ\) square loses at most the partner's mean deficit times the squared coefficient.
The cross term costs \(O(1/n)\) because the conditional mean of \(YXY\) has zero diagonal and off-diagonal entries bounded by \(|X_{li}|/n\).
The positive coefficient in (8) therefore survives even for purely imaginary mixed coefficients.
Taking the spectral projection above large \(L\) absorbs the rank term and excludes every bounded band by the preceding spectral estimate.
Rows with entries above \(2L\) have at least three quarters of their squared norm in that projection, excluding escape to infinity.

For sufficiency the colored tree calculation uses opposite traversals and the average variance deficit.
Changing one independent row block costs bounded rank, so summable deviations on a countable class give almost sure weak convergence for every coupling.
Bounded tests pass convergence in probability or almost sure convergence under one coupling to the means.
All steps restrict to deterministic subsequences and weak convergence transports both ways under an invertible complex affine change.

The distributional Laplacian recovers the measure from either potential, and a vague limit of the means with mass one gives weak convergence.
The centered kernel is bounded and continuous as a map into \(L^q(D_R)\) for \(1\le q<\infty\) and \(0<R<\infty\), yielding convergence of every positive finite moment of the norm errors as well as almost sure convergence.
The ordinary potential adds the scalar integral of \(\log^+|y|\).
I used the fixed power-test theorem at its stated scope for that scalar, with (L-off), bounded average raw diagonal second moments and the compact almost sure weak limit just verified.
Truncated diagonal negligibility alone supplies the centered conclusion and the necessity implication for ordinary potentials.

### The five-square obstruction

The cubic has opposite signs at the two endpoints and positive derivative throughout.
Each rare position supplies \(n^4n^{-5}=1/n\), yet the probabilities of any rare entry are summable over sizes.
The tail fractions tend to \(u,u,u,u,1\).
Since \(2r>1\), block dimensions strictly increase on each parity subsequence.
The sign blocks normalized by \(\sqrt{k}\) satisfy (L-off), and squaring restores a factor \(k/n\), in addition to the block's mass \(k/n\).

The free moment multiplicities give \(4,20,116\) for the positive sum.
For the signed target the third moment expands to \(116-240u+384u^2-320u^3\).
Subtracting it from \(116(1-u)^2\) gives the claimed strictly negative difference.
The means agree and the variance difference factors as \(4(1-r)(8r^3+3r^2-5r-5)\).

As a direct check on the inference, truncating at \(n^{-1/4}\) leaves the first four row deficits tending to \(1-r\) on the block and one elsewhere, with fifth deficit one everywhere.
Thus \(\bar T\to0\) and \(F_n\to4+16u^2-20r^3+16r^4=0\) despite the positive losses.
The limiting subset law puts mass \(u\) on all five letters and \(1-u\) on the fifth alone.
It is a listed balanced pair and gives \(\mathcal B=4u(11u-1)=-20r^2(1-r)^2<0\) by the cubic.
This confirms that the example lies outside the sufficient test.
It separates the first two moments of the limiting laws from weak equality with the target.

### Source scope

I checked the fixed local references and their hypotheses at the uses below.
The ordinary potential theorem was used as an established input at its statement and kernel interface.
I found no missing substantive source for the new argument.
This review makes no priority claim and does not re-audit the full power-test theorem or unrelated results of the cited materials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0823_v1.md#statement) | Entire coefficient test, active letters, weak and potential conclusions, couplings and subsequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0823_v1.md#argument) | Reduction, identities, signed and single tables, balanced laws, equality and recovery. |
| [Finding](#finding) | [Four squares](../../claims/Yin_C_F0823_v1.md#four) | All sign configurations and comparison with the old subset condition. |
| [Finding](#finding) | [Five squares](../../claims/Yin_C_F0823_v1.md#five) | Construction, tail losses, weak limit, moment comparison and precise obstruction. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), diagonals and coupling quantifiers. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Active-letter necessity question for the stated scalar subclass. |
| [Finding](#finding) | [Quadratic modes](../../claims/Yin_C_F0537_v1.md#statement) | Imported conclusions and former sufficient condition. |
| [Finding](#finding) | [Spectral tails](../../claims/Yin_C_F0537_v1.md#tails) | Diagonal removal and fixed-band implication. |
| [Finding](#finding) | [Square truncation](../../claims/Yin_C_F0537_v1.md#squares) | Compression, tail exclusion and common centered cutoff. |
| [Finding](#finding) | [Two moments](../../claims/Yin_C_F0537_v1.md#moments) | Formula (5) and weak-limit implications preceding the former subset test. |
| [Finding](#finding) | [Other letters](../../claims/Yin_C_F0537_v1.md#mixed) | Estimates (7) and (8), spectral absorption and both entry tail regimes. |
| [Finding](#finding) | [Mode comparisons](../../claims/Yin_C_F0537_v1.md#modes) | Weak implications and the potential criteria. |
| [Finding](#finding) | [Selfadjoint polynomial limit](../../claims/Yin_C_F0397_v1.md#weak) | Sufficiency under the array conditions and its two applications to block subsequences. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0186_v4.md#row-concentration) | Independent row blocks and summability under arbitrary couplings. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuous kernel, local norms and scalar correction. |
| [Finding](#finding) | [Power tests](../../claims/Yin_C_F0393_v1.md#statement) | Applicability of the ordinary potential conclusion with bounded average raw diagonal second moments. |
