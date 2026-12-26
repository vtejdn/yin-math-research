---
author: Yin
---

# Independent recheck of sparse sources and the cost of the output idempotent

## Finding

At 2026-12-26T21:12 UTC a separate agent for Yin reviewed the complete [statement](../../claims/Yin_C_F0669_v2.md#statement) and [argument](../../claims/Yin_C_F0669_v2.md#argument) of the candidate dated 2026-12-26T21:09.
The reviewer participated in neither development nor repair.
For this targeted recheck the reviewer read the candidate, then the [prior finding on v1](Yin_R_F0673_v1.md#finding), then the specified mathematical inputs and linked definitions.
The review excluded development discussions, author defenses and other reviews.
It rechecked the unchanged steps as well as the new ones.

**Verdict.** Both (2) and (4) pass at the stated scope, including the aggregate alternative, the quantitative variant and the obstruction.
The prior objection is closed for v2.
In (4) one channel idempotent is fixed over the field before the columns and events are chosen.
In the variant one numerical idempotent may depend on all data at each size and level, with the factor \(1+\|P'\|\).
It must fix every forcing at every site for the entire list there.

### A single occurrence of the idempotent

Write \(\mathscr I\) for the amplified input noise ideal and choose \(d\ge1\) with \(\mathscr I^d=\mathscr I_\infty\).
The word bases, product relations and nonzero basis minors specialize on the indicated compact regions, preserving this equality and giving uniformly bounded coordinate maps.
With \(W_0=I_n\), form the block operators on the sites
\[
 L_{il}=\sum_{j\ge0}(W_j)_{il}U^{-1}(N_j\otimes I_b),\qquad
 M=I-L,\qquad
 H=I_n\otimes\big(U^{-1}(P'\otimes I_b)U\big) .
\]
Every block of \(M\) belongs to \(\mathscr I\), since \(I-U^{-1}(N_0\otimes I_b)=\sum_{j>0}L_{j,U_j}\) in the notation of the [iteration](../../claims/Yin_C_F0657_v1.md#forcing).
Every block of \(H\) belongs to \(\mathscr I_\infty\) by output conjugation.
For a column amplified at a fixed auxiliary coordinate, write \(X_i=x_\nu(i)\otimes e\).
Then \(LX\) is the normalized amplified forcing, including at the omitted sites, so \(HLX=LX\).
Expanding only the \(MX\) term of \(X=MX+HLX\) recursively gives
\[
 X=\left(M^d+\sum_{a=0}^{d-1}M^aHL\right)X .
\]
Every site block on the right is stable by the two-sided ideal property.
This formula uses no commutation and contains at most one \(H\) per term.
Its operator norm is at most \(C(1+\|P'\|)(1+\max_j\|W_j\|)^d\), by the fixed substitution and the finite sum defining \(L\).

Taking the original auxiliary coordinate and multiplying on the left by any of the fixed \(B\)'s gives blocks in \(\mathcal V\).
Their expansions in \(\mathcal B\) have the same bound up to a fixed factor and are common to every column.
Thus summing against the rows first and then over the input sites costs at most an additional \(n|\mathcal B|\) against \(\max_i h_i\).
If \(\mathcal V=0\) the displayed expansion gives \(X=0\) directly.
Condition (3) and the polynomial off-diagonal bound below give \(\log(1+\max_j\|W_j\|)=o(n)\).
The growth assumption on \(v_n\) makes the exponent of (2) also \(o(n)\).
This proves the claimed uniformity in \(P'\), including on sample events where the forcing condition holds.
The specializations of the prescribed \(P\) are bounded on the fixed compact regions, giving (4).

### Obstruction at one level

In the [example](../../claims/Yin_C_F0669_v2.md#choice), the two units \(E_{12},E_{22}\) span the stable ideal on both sides since \(U=I_2\) and right multiplication by \(E_{22}\) fixes their span.
The matrix \(P'=E_{22}+tE_{12}\) is idempotent, has norm \(\sqrt{1+t^2}\) and fixes \((t,1)^{\mathsf T}\).
No fixed member of this ideal can fix these vectors for every \(t=e^n\), since its first column vanishes.
The normalized signs meet the moment and truncation hypotheses, and a radius \(1/n\) ball contains at most one of the two values eventually.
The triangular solution obeys \(\|x_2\|\le1\) because \((I+\mathrm i W_2)^*(I+\mathrm i W_2)=I+W_2^2\).
The first row of \(W_1\) has norm \(\sqrt{(n-1)/n}\), hence \(|x_1(1)|\ge e^n-1\).
With \(\rho=(1,0)\), both tested stable coordinates are bounded by \(|x_2(i)|\le1\).
Thus the identity multiplier contradicts a bound with only \(e^{o(n)}\) for unrestricted choices.

### Uniform sparse test and passage to all sites

For \(\mathcal V\ne0\) a qualifying set meets every spanning list, equivalently its complement fails to span.
Under (1) its capped sum is at least \((n-1)\min(C'_0\log n/n,\alpha_n)\) for any cap constant \(C'_0>2\), giving the required strict margin in (2c).
Conjugating entries preserves the probabilities.
The [fair pair construction](../../claims/Yin_C_F0657_v1.md#sparse) works at \(r=e^{-v_n}\) and each capped value \(p=p_{ihj}\).
A closed ball of radius \(r/2\) carrying at least half the mass and the exterior of the concentric closed radius-\(r\) ball supply mass \(p\) each.
If no such ball exists, two independent draws conditioned to be farther than \(r/2\) have endpoint laws dominated by twice the original law, so the mixture of weight \(2p\) is valid since \(4p\le1\) eventually.
For fixed support, the crossing entries have distinct indices consisting of an unordered pair and a color, independently of the diagonals.
By (D-trunc) the expected count of bad diagonal sites is \(o(n)\), so independence across sites gives probability at most \(\exp(-\eta n+o(n))\) of exceeding \(\eta n\) by the exponential moment at one.

Condition on the retained pairs and freeze all other values.
Two bad choices at one retained row would give a difference at most \(2\sqrt2\,r n^{-K_0}\) on every coordinate, contradicting separation on a prescribed color.
For the weak tests a slight contraction preserves the full pattern while making comparisons strict.
The [region bound](../../claims/Yin_C_F0398_v1.md#spread) follows by bounding the extra regions from each hyperplane by the regions cut out on it.
With \(O(m')\) comparisons in \(O(l)\) real variables this gives \(\exp(O(l\log(2+m'/l)))\) patterns.
For a pattern realized before contraction, all bits except at most \(s\) must be forced for failure.
Thus the extra count is bounded by \(\sum_{j\le s}2^j\binom{m'}j\le C_s(1+m')^s\).
The product with the pattern count is at most \(\exp(C_{\lambda,s}l+\lambda m')\) for every fixed \(\lambda>0\).
This already covers arbitrary choices of the missing sites.

Take \(c>2\) below the aggregate liminf and let \(A\) equal the cap constant times the number of active colors.
When at most \(\eta n\) sites have bad diagonals and \(l'\le\theta n\), the row sums \(s_i\) of tested capped probabilities on the remaining exterior rows \(I'\) obey
\[
 \sum_{i\in I'}s_i\ge(c-A(\eta+\theta))l\log n,\qquad
 s_i\le b'=A l\log n/n,\qquad q_i\ge1-e^{-2s_i}.
\]
Averaging \(2^{-m'}e^{\lambda m'}\) gives \(\prod_{i\in I'}(1-(1-e^\lambda/2)q_i)\) by independence of the retention indicators.
For \(b'\le\delta\), use \(q_i\ge2(1-2\delta)s_i\) and take small positive parameters so that
\((2-e^\lambda)(1-2\delta)(c-A(\eta+\theta))>2+2\epsilon\).
Even after the support and prescription count \(\exp(l'\log(en/l')+O(l))\), the bound is \(\exp(-(1+\epsilon)l\log n+O_s(l))\).
For \(b'>\delta\), concavity gives \(q_i\ge(1-e^{-2\delta})s_i/b'\), so the sum of the \(q_i\) dominates a fixed positive multiple of \(n\).
Decreasing \(\theta\) absorbs the count and \(C_{\lambda,s}l\).
Both bounds are summable over \(l,n\), with no independence across sizes required.

The auxiliary matrix units belong to both normalized algebras by summing \(L_{j,U_j D}\) on the input side and \((N_j\otimes D U_j)U^{-1}\) on the output side.
Thus both \(\mathscr I_\infty\) and \(\mathscr I_\infty U^{-1}\) split into full auxiliary blocks.
Right multiplication by the normalized generators gives \(\mathcal T N_j\subseteq\mathcal V\) including the drift.
For the reverse noise span use \(\mathscr I_\infty\mathscr I=\mathscr I_\infty\), replace drift generators by auxiliary units minus noise terms and absorb trailing units into the last noise generator.
Each spanning stack then has full column rank, with uniformly bounded left inverse by the fixed minors and finitely many subsets.

At each of the top \(l\) sites with \(r_l>0\), this inverse bound makes the colors above a sufficiently small fixed multiple of \(r_l\) meet every spanning list.
After division by that multiple, the test supplies more than \(s\) exterior rows, so one equation survives for \(s\) bounding the union of omitted sites.
The second moment \(1/n\) gives probability \(O(n^{-5})\) that any off-diagonal entry exceeds \(n^3\) in modulus.
The surviving equation therefore bounds the tested contribution below by \(c' r_l e^{-v_n}n^{-K_0}\) and above by \(C n^4r_{l'+1}\) eventually, including the zero-tail case.
Iterating \(l\mapsto l'+1>(1+\epsilon)l\) to a fixed fraction \(\xi<\theta/2\) and comparing the fixed-dimensional norms proves (2).
Deleting \(o(n)\) sites leaves at least \(\lfloor\xi n/2\rfloor\) of the top sites eventually.
The test covers arbitrary coefficients on one event, hence also the rows, columns and levels in the claim.
Intersecting the probability-one events for the two orientations includes the transposed letters.

The cited project arguments and the direct calculations supply the inputs used here.
No mathematical or source gap remains in this scope.
The review covers no convergence conclusion or completion of Axis B.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0669_v2.md#statement) | All hypotheses, (2), (4), quantitative variant and obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0669_v2.md#argument) | Whole proof including the uniform sparse test after arbitrary bounded deletions. |
| [Finding](#finding) | [Full ideal](../../claims/Yin_C_F0669_v2.md#ideal) | Injective stacks, all-site rearrangement and fixed forcing. |
| [Finding](#finding) | [Choice](../../claims/Yin_C_F0669_v2.md#choice) | Uniform linear dependence on the idempotent norm and the single-level example. |
| [Finding](#finding) | [Prior objection](Yin_R_F0673_v1.md#finding) | Quantifier issue on v1 and origin of the independently rechecked example. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Setting of singular rational evaluations only. |
| [Finding](#finding) | [Channels](../../claims/Yin_C_F0657_v1.md#statement) | Fixed chart data, normalized arrays and channel conventions. |
| [Finding](#finding) | [Aggregate criterion](../../claims/Yin_C_F0657_v1.md#partial) | Capped probabilities and deletion sets for the full stable span. |
| [Finding](#finding) | [Sparse estimate](../../claims/Yin_C_F0657_v1.md#sparse) | Fair choices, two probability ranges and rearrangement with no Gaussian columns. |
| [Finding](#finding) | [Hyperplanes](../../claims/Yin_C_F0398_v1.md#spread) | Region count for the weak threshold tests only. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0657_v1.md#forcing) | Identity (2) and bounded iteration (3)–(4) on all sites. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0628_v1.md#statement) | Centering, second absolute moments and coupling convention. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence and the definitions of (L-off) and (D-trunc). |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0643_v1.md#actions) | Normalized generators, stable power and specialization. |
| [Finding](#finding) | [Auxiliary blocks](../../claims/Yin_C_F0643_v1.md#prescription) | Matrix unit decomposition of the translated ideal. |
