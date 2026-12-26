---
author: Yin
---

# Independent review of the diagonal defect in one rank-one channel

## Finding

At 2026-12-26T04:45 UTC a separate agent for Yin reviewed the complete [candidate of 2026-12-26T04:41](../../claims/Yin_C_F0548_v1.md#decision-diagonal-candidate), including the signed product applications.
The reviewer had no part in development and received the fixed candidate, its listed mathematical inputs and the applicable rules.
No development discussion, author defense or prior review was used.
The verdict is **proved at the stated scope**.
I found no remaining mathematical gap or needed repair.
This covers arbitrary coupling across sizes and the actual field-invertible sizes satisfying (1).
It gives neither eventual invertibility nor a fixed-level estimate, and leaves the broader Task contracts open.

### The two scalar equations

At each regular evaluation strict expansion gains at least one dimension on every nonzero subspace of the last \(q-1\) inputs.
Deleting the first output loses at most one, so free affine finiteness applies to the auxiliary pencil.
Only its free assertion is used.
For \(q>1\) the channel normalization requires a cutoff with free mass below \(\xi/(q-1)\) on the closed interval up to that cutoff.
Weak singular convergence then gives the required count, even if the finite auxiliary matrix is singular.
For \(q=1\) this whole step is empty.
The upper counts follow by removing the large singular directions of each input at a sufficiently small rank fraction before the fixed channel amplifications, with the same rank bound for large diagonal entries by truncated concentration.

In (3) the strict uppers of the distinguished color occur only in \(X\).
Condition (1) is independent of \(X\), since \(X^{\mathsf T}=-X\).
Field invertibility can depend on \(X\) and remains part of the event tested under the original law.
For the truncated inverse, \((H^*H)^{\mathsf T}=HH^*\) gives \(J^{\mathsf T}=-H^*f(HH^*)=-J\).
Substituting the bottom equation thus gives the same term \(K+BJB^{\mathsf T}\) for \(M\) and \(-M^{\mathsf T}\).
The discarded terms cost at most \(5\xi n\) dimensions in total, comprising three ranks for the bounded replacement of the common term, one for \(B(I-JH)\) and one for clipping \(\Delta\).
If \(r=(2g+1)|T|+|J_0|\), the sources and both correction ranges require at most \(r\) dimensions in the first channel and \((q-1)r\) through \(BJ\).
Thus (5) fits the joint theorem with \(Q=T\), even enumerating all pairs of site sets at cost at most \(4^n\).
For each fixed pair the output space uses only independent data and entries meeting \(T\).
This allows simultaneous testing before choosing the actual sites, pivot or solution columns.

### Scale and selection of sites

Every nonzero normalized coefficient vector defines a nonzero germ on every regular sheet.
If the small-value areas failed to vanish uniformly, a converging subsequence of coefficient vectors would give a limiting germ vanishing on positive area, by uniform convergence on the compact patch.
The site average and Markov's inequality therefore give the claimed exceptional area.
For \(\epsilon>0\), among at least \(\lfloor4\eta n\rfloor+1\) sites with \(r_i\ge\epsilon\) at most \(\eta n\) fail the evaluation bound and at most \(\xi n\) are clipped.
This leaves more than \(\lfloor\eta n\rfloor\) entries of \(C_2-C_1=-2\Delta_0\) of modulus at least \(2e^{-b^2}\epsilon\).

On each positive axis the central coordinate of the column combination is \(a\), and its residual on the changed leaves has norm at least \(|b'|/(3n)\).
The force bound gives stretch at least \(1/(3\sqrt2 n^5)\) in both orientations.
The sources lie outside the reserved interval, so ordinary visibility on each orthonormalized span retains stretch at least \(\lambda_0=e^{-b^3}/(3\sqrt2 n^5)\) in the first channel after any permitted erasure.
If \(2\eta n\) rows violated (7) at the factor \(e^{-4b^3}\), the joint proportionality estimate would give
\[
 s_{\lfloor\eta n\rfloor+1}^\downarrow(C_2-C_1)
 \le C n\epsilon e^{-4b^3}/\lambda_0^2
 =18 C n^{11}\epsilon e^{-2b^3}.
\]
This contradicts (6) at every fixed stage for large \(n\), regardless of the size of positive \(\epsilon\).
When \(\epsilon=0\) the second case of (9) is impossible.

The erased coordinate set \(P\) is determined by the diagonals.
The first exterior estimate detects at least \(\alpha_0\sigma n/4\) rows and loses at most \(\alpha_0\sigma n/16\) to leakage, with \(\alpha_0>0\) depending only on the colors.
Choosing \(4\eta<\alpha_0\sigma/16\) leaves a positive margin in this count and in the second range with row fraction one.
The coordinate translations enter only at this count, so the smaller support fraction can be chosen after the joint theorem's dimension allowance.
In particular \(P\) need not fit in \(T\).
The polynomial visibility proof can include \(P\) in its initial erasure since \(|P|=o(n)\).
The original force, recovery and tail arguments keep their original correction ranges.
Both mark choices have the required imaginary support, hence every retained increment has zero transpose error.

For each fixed stage, dimension and norm cutoffs can be selected before the joint test, eventually within a finite prefix at almost every point almost surely.
The countable fixed-cutoff conclusions, Fubini and bounded convergence then suffice for vanishing failure area.
The summable tail probabilities for the deterministic stage endpoints are available separately for each coupling.
They require no conditioning of the remaining marks on successful area tests.
The union over 100 axes costs at most \(200\eta n=o(n)\) exceptional sites.

### The two projection estimates

In the first case of (9) the old error divided by the skew separation costs at most \(e^{a_*-d_*+o(n)}\), which suffices for the four-column argument.
In the second case \(\epsilon=e^{-t+a_*}\), so (7) supplies the required lower bound \(e^{-t+m_1-o(n)}\) at the minimum-\(t\) corner.
The ordered comparison uses \(t\) alone for the ordering.
Above the proposed cofactor threshold the matching error divided by \(D_*\) is at most \(e^{-m_1+\alpha n/4+o(n)}\).
Below it the error is at most \(e^{-t+m_1-\alpha n/4+o(n)}\), exponentially smaller than the separation, including when \(D_*=0\).
The restricted products then give \(e^{-m_1+o(n)}\).
In both cases the gain \(m_1-\alpha n\) exceeds the recovery cutoff \(n/(4b^3)\).
The third case uses only the original projections at the final comparison points.

At \(m_1=t/2\) the two projected leading vectors reduce the height \(t\) to at most \(4\alpha n+o(n)\), while the projected remainder has norm at most \(e^{o(n)}\).
For \(m_1<t/2\), the three cases give \(h_*-m_1\) at most \(0,10\alpha n,20\alpha n\), respectively.
Under (11) this implies \(m_2>m_1+40\alpha n\) and \(u+h_*\le2m_1+20\alpha n<t-60\alpha n\).
I checked the change of pivot in (20)–(22) of the [sublinear rank argument](../../claims/Yin_C_F0546_v1.md#second).
The change from \(Y^{\mathsf T}a'\) to \(a'\) before applying \(R\) costs at most \(e^{u-t+d_*+o(n)}\), and the row and column increments are exact negatives.
After contraction the factors involving \(XRe_i\) and \(YR^{\mathsf T}e_i\) are bounded by the alternative column differences through (21).
Thus no extra \(e^u\) remains in the pairing, and the older stronger inequality involving \(2u+a_*\) is unnecessary.
Division by \(\Gamma_j\ge e^{s_*-t}\) gives exponents \(h_*-s_*\) for the wedge and \(a_*-s_*\) for the enlarged residual, each below \(-m_2-20\alpha n\).
Only the first column needs full residual control.

For \(m_1<t/2\), whether or not (11) holds, the two determinant exponents are bounded by \(20\alpha n\) and \(80\alpha n\) before the projection slack.
This gives the claimed \(84\alpha n+o(n)\) bound.
The finitely many conditional failures remain summable after integration and the disk count.
The additional spaces cost \(O(n^{1/100+1/5})\) per chart, and the auxiliary inverse and exterior-square approximations survive compression.
Taking the allowances to zero gives vanishing normalized log test in area, also after adjoining the marks of the rank-two comparison.
That comparison with \(r=p=1\) gives (2) in area with one scalar across sheets and disks.
The centered exponential bound then yields every stated finite local norm.

### Applications and sources

The triangle argument gives a deterministic gauge from size three onward under almost-sure existence, using only independence and positive second moments of the strict uppers.
Finite initial sizes are immaterial for convergence.
In the monic flag a marked coefficient has at most one nonzero diagonal block.
The alternating form makes the specified coefficient symmetric there, and a nonzero diagonal pivot of a symmetric rank-one matrix gives \(a u u^{\mathsf T}\) over the field without extracting a square root.
Congruence and scaling preserve the other signs and produce exactly the prescribed diagonal defect.
Each basis change adds the same logarithm to the finite expression per site and the free expression weighted by channel size.
The remaining blocks use exact skewness or constancy of their unmarked simple classes.

The cyclic trace reversal multiplies each interval by \(-\sigma_w\), independently of the input diagonal.
The polynomial moment conclusions retain the extra raw diagonal hypothesis and the original ranges \(ka<1\) almost surely and \(ka\le2\) in mean for \(a>0\).
Centered norm moments use the bounded centered kernel with the exact-size indicator where required.
In the rational realization the denominator depends only on the signed \(y\)-letters.
After perturbation these inputs have a density on their signed spaces.
The denominator determinant is one at zero, so exact evaluations exist almost surely at any prescribed positive scales.
Analytic projective approximation therefore also applies to the first nonzero Taylor form without any diagonal density on the modified letter.

I found no missing substantive source at the reviewed interfaces.
I used the fixed project inputs at their stated scopes and checked the [recorded multiplicativity rule](../literature/HS07/Yin_U001.md#affiliated-logarithms) for the normalized finite tracial amplifications.
This review does not re-audit the original source proofs or the entire ancestry of the fixed input Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0548_v1.md#statement) | Full diagonal defect, field invertibility, gauges, common centering and all finite local norms. |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0548_v1.md#products) | Marked word extension, signed products, examples, moments and perturbations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0548_v1.md#argument) | Whole proof through the applications, including the two frozen equations and dimension count. |
| [Finding](#finding) | [Relative observation](../../claims/Yin_C_F0548_v1.md#relative) | Uniform small-value areas, clipping, pair stretch and relative wedge. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0548_v1.md#sites) | Fraction order, exposure, enlarged space and coupling-dependent schedule. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_F0548_v1.md#thresholds) | All three first cases, second recovery, compression and passage to the limit. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0548_v1.md#application) | Channel normalization, word traces, projective and exact limits, noise and Taylor forms. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal Lindeberg and diagonal truncation. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of almost-sure sufficiency and coupling. |
| [Finding](#finding) | [Operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Normalization and rational evaluation domains. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Auxiliary image dimension. |
| [Finding](#finding) | [Free affine finiteness](../../claims/Yin_C_F0385_v17.md#statement) | Kernel exclusion for the auxiliary free operator. |
| [Finding](#finding) | [Weak laws](../../claims/Yin_C_F0397_v1.md#weak) | Lower and upper singular counts at fixed evaluations. |
| [Finding](#finding) | [Joint observations](../../claims/Yin_C_F0547_v1.md#statement) | Common noise, permitted auxiliary data, list size, width, degree and order of constants. |
| [Finding](#finding) | [Proportionality](../../claims/Yin_C_F0547_v1.md#wedge) | Inequality (5) at the actual two minimum stretches. |
| [Finding](#finding) | [Sheets](../../claims/Yin_C_F0423_v1.md#curve) | Nonvanishing of nonzero field elements as germs. |
| [Finding](#finding) | [Force](../../claims/Yin_C_F0523_v1.md#statement) | Pivot and leaf sources in both orientations. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0502_v1.md#statement) | Two-column isometries after erasure and original tail hypotheses. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Two shrinking fractions and summable failures. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0419_v1.md#exterior) | Independent choice of coordinate loss and support fraction. |
| [Finding](#finding) | [Coefficient basis](../../claims/Yin_C_F0545_v1.md#statement) | Numerical coordinates only. |
| [Finding](#finding) | [Enlarged sites](../../claims/Yin_C_F0545_v1.md#sites) | Initial sites, exposure and retained ordinary estimates. |
| [Finding](#finding) | [Polynomial visibility](../../claims/Yin_C_F0545_v1.md#visibility) | Extra coordinate erasure and residual modulo both orientations. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Skew increments, graph and weight bounds. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0546_v1.md#argument) | Initial projection and disks without a gap. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0546_v1.md#pivots) | Leading lines, cofactors and rank-two determinant terms. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0546_v1.md#selection) | Conditional event, source counts and enlarged recovery. |
| [Finding](#finding) | [First improvement](../../claims/Yin_C_F0546_v1.md#first) | Minimum-height corner and skew separation. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0546_v1.md#matching) | Alternative ordering and both cofactor ranges. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_F0546_v1.md#second) | Pivot identities and mixed error bounds. |
| [Finding](#finding) | [Second improvement](../../claims/Yin_C_F0546_v1.md#second-recovery) | Symmetric column, projected residual and area losses. |
| [Finding](#finding) | [Area passage](../../claims/Yin_C_F0546_v1.md#finish) | Disk union, principal change, centered exponential control and final norms. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0544_v1.md#brown) | Rank-one coefficient and rank-two inverse test. |
| [Finding](#finding) | [Multiplicativity](../../claims/Yin_C_F0394_v1.md#proof) | Channel weights and affiliated Schur formula. |
| [Finding](#finding) | [Exact skew](../../claims/Yin_C_F0511_v1.md#statement) | Blocks with other marks only. |
| [Finding](#finding) | [Word criterion](../../claims/Yin_C_F0512_v1.md#statement) | Signs, coefficient tests and claimed convergence. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0512_v1.md#extension) | Extension to all words and diagonal ranks. |
| [Finding](#finding) | [Form](../../claims/Yin_C_F0512_v1.md#form) | Skew drift and symmetric distinguished coefficient. |
| [Finding](#finding) | [Unmarked blocks](../../claims/Yin_C_F0512_v1.md#constant) | Level-independent determinant differences and assembly. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Projective roots, exact spectra and potential comparison. |
| [Finding](#finding) | [Product families](../../claims/Yin_C_F0513_v1.md#statement) | Polynomial and rational scopes and moment assumptions. |
| [Finding](#finding) | [Trace reversal](../../claims/Yin_C_F0513_v1.md#trace) | Signs, centered kernel and polynomial moments. |
| [Finding](#finding) | [Noise](../../claims/Yin_C_F0513_v1.md#noise) | Deterministic gauges, signed noise, denominator and Taylor limit. |
