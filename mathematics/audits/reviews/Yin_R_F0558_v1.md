---
author: Yin
---

# Independent review of first-coordinate observations for complex upper entries

## Finding

At 2026-12-26T05:25 UTC I found the full statement and argument of [the fixed candidate](../../claims/Yin_C_F0555_v1.md#decision-enlargement-candidate) valid, including both transpose directions and the conditional law of the remaining marks.
I reviewed the candidate in a separate agent context for Yin, with no role in its development.
I used the fixed mathematical inputs below and their necessary definitions, without development discussions, author defenses or prior review records.

### Common threshold and simultaneous error

The lower quantile has both required inequalities by right continuity and the left limit of the distribution function, including at an atom at zero.
If the minimum in (6) is bounded below by \(c n\) along a subsequence, each fixed set of size at most \(2\delta n\) has probability at most \(\exp(-(c-2\delta)n)\) of covering every large difference, by independence across edges.
Taking \(\delta\) small makes the union bound over these sets exponentially small, so a maximal matching has at least \(\delta n\) edges except with exponentially small probability.
Conditional on the two arrays, the independent specifications and the bits off this matching, two successful choices yield a difference of rank at most \(2r_n\) up to norm \(2u_n\).
The common \(D_1+D_1^{\mathsf T}\) cancels, and each changed bit supplies a disjoint symmetric pair with both singular values strictly above \(2u_n\).
Even the weaker Hamming radius \(2r_n=o(n)\) therefore suffices.
On such a matching the conditional success probability is exponentially small by the Hamming ball bound.
Adding the exceptional probability still contradicts the unconditional lower bound \(n^{-4}\) since independent fair switches on all edges preserve the joint law.

The center tests have independent failures of total mean \(o(n)\), so the stated endpoint bound holds by the exponential moment estimate.
For \(Q\) the coordinate projection off \(I\), write \(QF_\nu Q=F_\nu^0+R_\nu+E_\nu\) with \(R_\nu\) supported on \(P\times P\) and \(\|E_\nu\|\le 2nu_n\).
Compressing a rank-\(r_n\) approximant and subtracting \(R_\nu\) gives the claimed singular value bound at index \(r_n+p_n+1\) on the endpoint event.
For \(v\) supported off \(T\), \(Qv=v\), the discarded rows lie in \(\mathbb C^T\), and the range of \(R_\nu\) lies in \(\mathbb C^P\).
The distance to \(\mathbb C^T+\mathbb C^P+\mathcal L\) is therefore at most \((\epsilon+4nu_n)\|v\|\) per coefficient, including the error from projecting off the selected left singular spaces of \(F_\nu^0\).
Thus (4) holds with \(C=5pB\) for coefficient bound \(B\ge1\) when \(u_n\le\epsilon\), even for exact zero error.
The selected spaces and their conjugates use only independent data and deterministic centers, with fixed measurable choices in singular value ties.

### The enlargement with conjugate columns

For each prescribed \(F\), the independent translations and fixed matrix images on \(F\) have complex dimension at most \(\omega n+6p_0m\).
The ordinary and conjugate coefficients together add at most \(24m\) real parameters.
The restricted rows use disjoint unordered edges, and each transformed entry keeps its two orientations together in the directional disk estimate.
For a prescribed set of \(\lfloor\alpha\sigma n/2\rfloor\) small rows with large energy, the copied tests cost the permutation factor \((2/(L+1))^{\lfloor\alpha\sigma n/2\rfloor}\).
Taking \(L\) large first, then \(\omega,\theta\) small, pays for the row choices, supports and hyperplane patterns with exponential room.
Translation magnitudes do not enter this count.

At the first crossing of \(m\) added sites at least \(m/4\) distinct sites have a normalized ordinary coefficient of modulus at least one in their own witness.
At each such site that witness has zero conjugate coefficient because the site was outside its current omitted set.
For every direction the independent phase of this term therefore gives expected truncated squared modulus at least \((2/3)/4\), regardless of the other phases.
Each good row retains at least \(m/8\) such sites for large \(n\), since \(m/n\) is fixed at the stage up to rounding.
Over the good rows in \(A\setminus F\) the expected total energy is at least \(\sigma nm/96\).
The total is at most \(6\sigma nm\), and below the required row count it is at most \(7\alpha\sigma nm\).
This gives a fixed positive success probability for sufficiently small \(\alpha\), without independence between rows in the phase experiment.

Nesting of the complements and phase orthogonality bound the expected sum of the two exterior squared norms by \(5c'm\).
For any small fixed \(\delta>0\), choosing \(c'\) sufficiently small realizes the energy test together with a sum at most \(\delta m\).
Uniform leakage for the restored ordinary input and deletion of the \(P\)-rows leave at least \(\alpha\sigma n/8\) detected rows at half threshold for small \(\delta\).
Their squared output is at least \(\alpha\sigma c_\alpha^2m/32\), contradicting that choice of \(\delta\).
In selecting the first admissible enlargement, the output test uses only \(P\cap A\), determined by entries meeting \(A\).

### Frozen tests, transpose and exposure

The large singular directions of the tight coefficients enter the auxiliary dimension test.
The unrestricted optional matrices contribute only translations.
Absorbing the bounded drift on the largest sites as in the scalar recurrence gives the lower norm \(e^{-(\log n)^2}\) off the frozen set and the relative cap there.
For prescribed frozen sets containing \(T\), both \(X\mathbb C^T\) and \(\bar X\mathbb C^T\) are known.
Enumerating every \(P'\) of size at most \(p_n\) costs \(\exp(o(n))\) and avoids conditioning on the actual endpoint set.
The extra dimension \(p_n+|T|\) fits the slack in the projection index for sufficiently small stage fractions.
The coefficient mesh error on the frozen set is absorbed by the translation space, while the error on its complement can be made smaller than half the fixed tolerance after normalization.
The original normalized residual is at most \(\exp(-(\log n)^4+(\log n)^2)\).
Thus the approximate frozen test applies, whereas \(\lceil\eta n\rceil\) small coordinates would have normalized norm at most \(\sqrt n\exp(-(\log n)^3+(\log n)^2)\), contradicting the projection bound.
Conjugating \(U^{\mathsf T}v\) gives \(X\bar v+\sum_\nu\bar b_\nu D_\nu^*\bar v\).
The same enlargement works since the coefficient list includes these adjoints and the output space is conjugation invariant.

On eligible edges each candidate has conditional mass at least \(b_n/n\) for large \(n\).
The expected loss off \(I\) is at most \((n/b_n)\sum_{i<l,\ i,l\notin I}p_{il}=o(n^2)\).
The original eligibility margin of \(0.49\) away from \(o(n^2)\) pairs leaves room for both uniform lower cut bounds by independent concentration, and the upper bounds follow by inclusion.
The two passing candidates give (5) by the triangle inequality.
The deterministic stages may depend on the given coupling, with summable tail failures for the dimension and size tests, the fixed-stage estimates and the lower quantile.
The first Borel–Cantelli lemma suffices.
Within each size, revealing entries meeting \(A\) fixes \(T\) given the independent specifications.
Revealing entries meeting \(T\) then leaves independent candidate experiments elsewhere.
Retention depends only on the candidates, so the remaining retained marks have their original product law after the other marks are read.
No conditioning on success of the error and size estimates is used.

### Scope and source coverage

I found no remaining gap or closure condition for this claim.
The cited fixed results supply the required estimates at the scopes below.
I checked their use here, without reauditing the underlying literature or proving a planar convergence conclusion.
The Schur equations give context only, and the skew identity \(X^{\mathsf T}=-X\) is unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0555_v1.md#statement) | Full hypotheses, common spaces, both observations, error and mark conclusions (1)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0555_v1.md#argument) | Quantile, matching, centers, thinning and simultaneous error estimate. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0555_v1.md#sites) | Directional tests, witness combination, leakage and measurable enlargement. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0555_v1.md#visibility) | Frozen lists, transpose, stages and conditional law. |
| [Finding](#finding) | [Scalar setting](../../claims/Yin_C_F0549_v1.md#statement) | Independent data, tightness, initial sets and optional translations. |
| [Finding](#finding) | [Scalar enlargement](../../claims/Yin_C_F0549_v1.md#argument) | Exterior tests (5)–(6), normalization and first admissible set. |
| [Finding](#finding) | [Scalar visibility](../../claims/Yin_C_F0549_v1.md#visibility) | Recurrence, cap, approximate frozen estimate and mesh. |
| [Finding](#finding) | [Frozen data](../../claims/Yin_C_F0547_v1.md#argument) | Prescribed sets, allowed data and list size in the test underlying scalar estimate (8). |
| [Finding](#finding) | [Stage choices](../../claims/Yin_C_F0549_v1.md#choices) | Deterministic tail schedule for each coupling. |
| [Finding](#finding) | [Candidates](../../claims/Yin_C_F0441_v1.md#statement) | One color, directed increments and first two graph bullets only. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Eligibility margin and conditional mark probabilities. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0545_v1.md#argument) | Vertex covers, independent switches and Hamming count. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_F0545_v1.md#centers) | Endpoint tails, singular ranges and thinning. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0419_v1.md#direction) | Weighted directions and copied-row estimates (5)–(6) with enlarged parameter space. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | First uniform input estimate for one zero-diagonal array. |
| [Finding](#finding) | [Array input](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and matrix-average (L-off). |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of heterogeneous entries and arbitrary cross-size couplings only. |
| [Finding](#finding) | [Scalar equations](../../claims/Yin_C_F0550_v1.md#argument) | Context of omitted input columns and transpose equations only. |
