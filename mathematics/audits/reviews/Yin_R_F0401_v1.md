---
author: Yin
---

# Lindeberg necessity for products and equivalence for cyclic and real powers

<a id="finding"></a>
## Independent finding

At 2026-12-15T12:54 UTC an isolated Codex reviewer for Yin checked the full [F0397 v1 candidate](../../claims/Yin_C_F0397_v1.md#statement) and its direct interfaces.
The reviewer had no part in proof development and received the candidate, applicable Task scope, rules and mathematical inputs without development discussion, author defenses or prior project verdicts on this argument.
After the initial source check the reviewer verified the separate citations for the free determinant and the Brown potential and their corresponding dependency rows.

**Mathematical finding.**
The two necessity arguments, the singular-law comparison and the stated equivalences hold as written.
The determinant implication uses the shift \(b\) and convergence in probability along the selected sizes.
It does not turn a dimension limsup into a limit.
Sufficiency for weak convergence applies to the two specified classes.
This review does not establish general nonnormal sufficiency or completion of any Task.

### Directed comparison and volume loss

The determinant ratio and its reciprocal involve perturbations of rank at most two and norm at most \(|v|/\epsilon\) after multiplication by the resolvent.
The normalization \(1/(2N)\) therefore gives the single-entry bound used to prove (2).
The sum of the off-diagonal second moments is \(N-1\).
After deletion at \(K\), the matrix of removed means has normalized Hilbert--Schmidt norm at most \(1/(K\sqrt N)\), so recentering costs at most \(1/(\epsilon K\sqrt N)\).
The centered marginals still agree for each direction, with variance at most \(1/N\).

Independence over unordered pairs suffices for the trace expansion.
At a site visited on a tree the side of the dilation is fixed by its graph distance from the starting site.
Consequently no tree term tests the joint law of opposite entries, even when an edge occurs more than twice.
Every remaining nonsingleton pattern has \(v\le e\) and loses at least one factor of \(N\).
At length \(2k\) there are at most \(2(2k)^{2k}\) patterns including the initial side, and each contributes at most \((2K)^{2k}\) in absolute value.
This gives a finite exponential moment for the subsequential limits by the series for \(\cosh\).
Higher moments give moment convergence there, and the uniform second moment controls the tails of \(\tfrac12\log(x^2+\epsilon^2)\).
Thus (2) needs neither convergence of the untruncated entry laws nor an exchange of the two limiting parameters.

For a failing color the normalized strict-upper tail sum at threshold \(t\) is \((N-1)\Lambda^{\rm off}_{j,N}(t)/(2N)\).
With nonzero coefficient \(c_{hj}\), take \(\eta=|c_{hj}|t/2\).
Independently of that summand, the sum over the remaining colors has modulus at most \(\eta\) with probability \(1-O(1/N)\).
On this event, whenever the summand exceeds \(2\eta\) in modulus, the form retains at least one quarter of its squared modulus and exceeds \(\eta\) in modulus.
The directed model has the same tail sum (4) as the form.
Its missing diagonal makes the row covariance at most \(I/N\), which gives the correct inequality in (5) and the projection bound in (6).
The conditioning event has probability at least \(e^{-2/\eta^2}\) by independence within each row.
Every large subset retains at least \((\delta/2-\beta)N\) deficient rows, so their order can be chosen deterministically before exposing them.
Rank deficiency makes all later volumes zero.
The gain \(-\alpha\log(1-c)\) dominates the omitted initial integral of order \(\alpha^2\) for small enough \(\alpha>0\).
One can then make the terminal cost \(\beta(1-\log\beta)/2\) smaller than the remaining gain.
The principal-minor sum contributes at most \(\log(1+\epsilon)\) to the large-subset rate, whereas the other rate is at most \(\log 2+\beta\log\epsilon\).
This proves the strict loss with \(\epsilon\) tending to zero last, and taking \(m=0\) gives the universal bound.

### Products and convergence modes

Opposite parities in alternating noncrossing pairings give covariance \(\sum_j|c_{hj}|^2=1\).
The semicircle integral is \(-1/2\) since the weight \((1-\cos 2\theta)/\pi\) retains only the first nonconstant Fourier coefficient of the regularized logarithm.
Multiplicativity requires no independence between factors and gives the free log \(-d/2\) at zero.
The upper clip lies beyond the Brown support.
The exterior-power estimate holds also when no eigenvalue exceeds the lower clip or when all do, with algebraic multiplicities and no inverse.
For fixed \(\epsilon\), the diagonal cost is bounded by a constant times the sum in (1) over active colors, by \(1+\sum u_j\le\prod(1+u_j)\) for nonnegative \(u_j\) and fixed rescaling of the logarithms.
Both stated sufficient conditions for (1) follow by expectation and Markov's inequality.
On exceptional events the zero-diagonal statistic is bounded below by \(d\log\epsilon\).
This and boundedness of the clipped test justify (8) in the mean-law case, while the high-probability determinant lower bound suffices in the other case even with singular samples.
The finite sum of limsups in (3), one strictly smaller along the failing subsequence, contradicts (8).

Under (D-trunc), for every fixed positive cutoff the proportion of diagonals above it tends to zero in probability.
For each zero-diagonal input the normalized second moment bounds the expected fraction of singular values exceeding \(M\) by \(1/M^2\), uniformly in \(N\).
Telescoping then controls the rank and norm errors before any use of (L-off).
With (L-off), centering the slow truncation costs vanishing normalized mean square.
For a doubled tree with \(e\) edges, fixing one edge leaves at most \(N^{e-1}\) labelings and a factor \(N^{-(e-1)}\) from the other variances.
The normalized sum of that edge's deficits is \(o(1)\).
Higher multiplicities vanish with the truncation threshold, and double traversals use opposite orientations even for line-supported complex entries.
This proves the stated moment limit for fixed amplifications and dilations.
Each independent row group changes only bounded rank, so bounded-variation tests have summable fixed-deviation bounds in the original and truncated models under every coupling.

Both Schur eliminations have equal corner weights, and equality off zero suffices for the distributional Laplacian.
Thus diagonal removal for the necessity direction and the ordinary spectral comparison for sufficiency both take place on the selfadjoint representative before affine pushforward.
Dropping inactive letters gives precisely the array hypotheses of F0393 v1 once almost-sure weak convergence and the raw diagonal bound hold.
Its compact target condition holds for the bounded free polynomial.
In the reverse direction any stated local \(L^q\) convergence in probability gives local \(L^1\), hence convergence of compactly supported smooth tests by the Laplacian and weak convergence by full mass.

### Source scope

I checked [Bai, Cui and Hu, arXiv v2, pp. 23–24](../../literature/pdf/BCH24--arxiv-v2.pdf#page=23), equations (5.2)–(5.3), for the adapted row argument.
The independence required there is used only for the directed auxiliary array.
I checked [Haagerup and Schultz, author edition, pp. 7–8](../../literature/pdf/HS07--author.pdf#page=7), Proposition 2.5 and Theorem 2.7, including (2.16)–(2.17) at every level.
All free inputs here are bounded in finite tracial algebras and hence belong to the stipulated logarithmic class.
The separate Theorem 2.7 locator resolves the original citation's omission from the multiplication unit.
I accept these statements at the indicated scope without a fresh audit of the full source proofs.
The project inputs below were checked at the indicated interfaces, without reopening their full proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Converse](../../claims/Yin_C_F0397_v1.md#statement) | Both hypotheses, active colors, diagonal control and subsequence quantifiers. |
| [Finding](#finding) | [Exact classes](../../claims/Yin_C_F0397_v1.md#exact) | Weak equivalences under truncated diagonal control and potential modes under the raw bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0397_v1.md#proof) | Entire argument through the cyclic conclusion, including truncation and the directed comparison at zero. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0397_v1.md#volume) | Transfer of a failing tail, strict deficit, all principal minors and order of limits. |
| [Finding](#finding) | [Product](../../claims/Yin_C_F0397_v1.md#test) | Free normalization, exterior powers, exceptional diagonals and the two lower bounds. |
| [Finding](#finding) | [Array comparison](../../claims/Yin_C_F0397_v1.md#weak) | Diagonal removal, variance replacement, matrix amplifications and arbitrary couplings. |
| [Finding](#finding) | [Cyclic products](../../claims/Yin_C_F0397_v1.md#cyclic) | Selfadjoint representatives, finite and free rotation and potential transfer. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, (L-off) and diagonal conditions only. |
| [Finding](#finding) | [Directed rows](../literature/BCH24/Yin_U001.md#bch24-u001) | Section 5 strict row loss and ordered Gram--Schmidt estimates. |
| [Finding](#finding) | [Multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Proposition 2.5 applied to bounded products and equal-weight block matrices. |
| [Finding](#finding) | [Brown formula](../../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, Laplacian and potential including zero. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0394_v3.md#proof) | Product of leading singular values bounds the corresponding eigenvalue product. |
| [Finding](#finding) | [Rank concentration](../../claims/Yin_C_F0186_v4.md#row-concentration) | Bounded-rank changes on independent row groups, independent of entry laws. |
| [Finding](#finding) | [Cyclic reduction](../../claims/Yin_C_F0186_v4.md#cyclic-selfadjoint-reduction) | Finite and bounded tracial determinant identities and affine pushforward. |
| [Finding](#finding) | [Potential modes](../../claims/Yin_C_F0393_v1.md#statement) | Item 3 for fixed polynomials under the array hypotheses and almost-sure weak convergence. |
