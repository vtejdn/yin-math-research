---
author: Yin
---

# Independent review of isolated stars, diagonal spikes and the perturbed skew determinant

## Finding

At 2026-12-15T11:24 UTC a separate Codex agent who took no part in proof development checked all six assertions and the complete argument of [Yin_C_F0392_v1](../../claims/Yin_C_F0392_v1.md#statement) in the revision identified by its [candidate decision](../../claims/Yin_C_F0392_v1.md#decision-candidate).
The agent received the fixed Claim and the review assignment, then examined the relevant Task definitions and cited source passages without prior review conclusions, development discussions or author defenses.
The arguments establish all six assertions with their stated quantifiers.

### Model and common estimates

The [triangular model](../../tasks/Yin_T_F0013_v2.md#input-model) permits real or imaginary strict-upper entries, varying laws and zero diagonal entries.
The constructions use variance \(1/N\) after normalization and preserve independence within each size.
The closed-walk bound has \(v\le e+1\) and \(2e\le h\), so a surviving pattern requires equality in both.
Every edge then occurs once in each direction and contributes the variance even for purely imaginary entries.
The resulting tree walks give the Catalan moments.
Resampling one strict-upper row changes the empirical distribution function by at most \(2/N\).
Taking the exponential parameter proportional to \(N\) with a sufficiently small constant gives summable deviations both here and for the bounded-entry second moments, whose centered summands have total variance \(O(1/N)\) and maximum size \(O(1/N)\).
The Gaussian second moments have summable variances.
The bounded second moments control the tails of the disk \(L^q\) norms of the translated logarithm, while continuity in that norm on compact intervals allows approximation by finite sums of continuous scalar functions times fixed kernels.
Integer radii and exponents suffice for the simultaneous local conclusions.

### Stars and inverses, assertions 1–3

The missing edges of each candidate star are exactly the external edges and the leaf pairs.
The absence cost is at most \(O(k^2)=o(\log N)\) in the negative logarithm of the probability.
Even with half the vertices available as centers and leaves, the count has expectation \(N^{1-o(1)}\).
The bounded effect of one edge gives conditional variance at most \(4p_e\) per exposure, so the exponent in the lower-tail bound has order \(N^{1-o(1)}\).
Each such component supplies a \(+3\) eigenvalue regardless of the signs.
In the nested array every edge incident to the last half of a dyadic corner has the current block law.
At any other size the endpoint with larger index on each edge incident to the last half lies in a block with \(N/2<M<2N\).
This gives the claimed lower bound on the expected number of isolated vertices and again summable failure probabilities.

Smoothing preserves variance and gives a joint density.
The determinant polynomial is nonzero at the zero tuple, so exact singularity has probability zero at every size.
The perturbation puts at least \(X\) eigenvalues within \(e^{-N^2/2}\) of \(3\), giving the normalized log contribution at most \(-NX/2\).
The deterministic polynomial bound for the determinant root absorbs the exceptional probabilities for every fixed positive moment.
The free spectrum is separated from \(3\), so cutting off around this point also proves the weak limit for the inverse and for the atomic pseudoinverse.
The inverse logarithmic tests have lower bound \((X/N)(N^2/2)^r\), which diverges for every \(r>0\) on the same event.
The disk lies at distance at least \(1/2\) from the real line, giving the uniform lower bound for the other terms of the inverse potential.

### Diagonal spikes, assertion 4

The two diagonal averages are \(b_N/N\) and \(a_Nb_N/N\).
Rank-one interlacing leaves the empirical distribution functions within \(1/N\).
For either spike sign the perturbed spectrum has one outlier and one eigenvalue in each intervening gap, counted with multiplicity.
On the specified disk the changes from the gaps sum in absolute value to at most the \(O(\log N)\) variation of the kernel, leaving the normalized shift \(a_N/N+o(1)\).
For \(b_N=1/N\) and \(a_N=cN\), independent sizes give two distinct subsequential limits on this disk, while a common uniform trigger gives only finitely many spikes almost surely.
For \(b_N=N^{-2}\) and \(a_N=N^2\), summability works for every coupling and the single outlier gives the divergent moment lower bound because all distances to \(i\) are at least one.

### Positive diagonal variance, assertion 5

Conditionally on the first row, orthogonal conjugation of the remaining skew block preserves its Gaussian law, which is independent of the row length.
Two-site expansion therefore contributes \(\chi^2_{h-1}/N\) at size \(h\).
The inverse quarter-moment exists even at one degree of freedom, and multiplying the normalized factors \(1+O(1/j)\) costs only a polynomial.
This gives summable lower tails at a sufficiently large polynomial cutoff.
For odd size all maximal principal determinants have the same sign by spectral pairing, so their sum in absolute value controls the nonzero product from below by the chosen minor and from above in expectation by \(Nb_m\).
Stirling's formula and the differentiated semicircle integral both give the normalized limit \(-1/2\).

In odd size the slope in \(d_1\) of the linear coefficient has absolute value \(Z_m/\sqrt N\), so the conditional interval estimate remains valid regardless of cancellation among the other terms.
The minor expectations bound the expected absolute remainder by \(O(b_mN^2\epsilon_N^2)\) for \(\epsilon_N\le N^{-A}\).
The stated Markov cutoff has failure probability \(O(N^{-2})\) and gives relative error at most \(N^{B+4}\epsilon_N\) in either parity.
This retains exactly one factor \(\epsilon_N\) in odd size.

For larger \(\epsilon_N\), the diagonal resolvent integral and the trace threshold give the summable bound \(CN^{5/2}N^{-A-5}/\epsilon_N\).
The nonzero product limit and convergence of the positive log integrals give convergence of the negative log integrals.
Subtracting bounded truncations controls their tails, since \(x\mathbf1_{\{x>2t\}}\le2(x-t)_+\) for \(x,t\ge0\).
Thus only \(o(N/\log N)\) indices, including a possible zero, need the polynomial lower bound after perturbation.
All other log changes are bounded by \(\log 2\) and vanish uniformly away from zero.
The argument holds for each deterministic sequence and each coupling separately and imposes no lower bound on the even-size diagonal scale.

### Prescribed shift, assertion 6

Strict Jensen inequality at \(2\) and continuity supply an interior root of \(\log a-U_\sigma(a)\).
The rare raw entries have unit second moment entirely in every fixed Lindeberg tail eventually, yet their occurrence probabilities summed over edges and sizes are finite.
For the moment estimate, \((1+N^{7/2}/a)^{2r/N}=1+O_r((\log N)/N)\) for this fixed \(a\).
The binomial generating function then bounds the contribution from \(J>0\) by \(o(1)\) for each \(r>0\), and the error on \(J=0\) is zero.
This is agreement at one chosen shift, with limiting empirical law \(\delta_0\).

### Sources and limits

I checked [Chin, arXiv:1907.12170v1, Theorem 1.2 and Remark 1.4, pp. 3–4](https://arxiv.org/pdf/1907.12170v1#page=3) against the centered independent entries, row variance sums \(1-1/N\), vanishing normalized tails and unrestricted coupling.
I also checked the block rotation and invariance argument in [Dumitriu and Forrester, arXiv:0904.2216v2, Section 2, (2.3)–(2.4), p. 4](https://arxiv.org/pdf/0904.2216v2#page=4).
The local calculation uses only the existence of an orthogonal map sending the row to its length times a coordinate vector and computes the scale from variance \(1/N\).
Both references serve attribution, with complete local arguments for the steps used.
I did not review the full source proofs.

The examples apply to the specified cases of [F0012](../../tasks/Yin_T_F0012_v4.md#contract), [F0013](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).
The stars can obstruct both parities away from \(P(0)\).
They do not show a failure confined to odd sizes or decide the fixed-law classification.
This finding covers the Claim alone and leaves Task completion open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0392_v1.md#statement) | All six assertions, with the input laws, shifts, couplings, parities, local norms and moment quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0392_v1.md#argument) | Complete proof including the common semicircle and potential estimates, star counts, smoothing, inverses, nested array, spikes, both skew perturbation regimes and prescribed-shift construction. |
