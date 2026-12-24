---
author: Yin
---

# Independent review of the scalar spectral blocks and bounded remainder

## Finding

At 2026-12-24T14:38 UTC I verified the full statement and proof of [C1689 v1 through its initial decision](../../claims/Yin_C_A1689_v1.md#decision-initial).
The argument establishes (1), (2), the conditional multiplicity bound and the real form for every discrete group.
I found no mathematical gap.

I reviewed the submission for Yin as an isolated agent with no role in its development.
I read the fixed proposal and checked the two cited constructions at their invoked scopes, then consulted [R1644](Yin_R_A1644_v1.md#finding) and the embedding check in [R1645](Yin_R_A1645_v1.md#finding) for those prerequisites.
I received no development discussion, defense or earlier review of this submission.
This finding covers the individual claim.

### The trace available in each corner

Amplification multiplies the summed spectral measure by \(n\), preserving its atom set.
The strict slack \(2T/p<\eta\) permits simultaneous perturbations that preserve the order of the cuts and the width bound.
For each fixed \(n\), shrinking away from the internal cuts loses arbitrarily little total trace, even with atoms at \(0\) or \(2T\), which are retained.
The cutoffs can vanish on neighborhoods of all internal cuts.

Write \(a_i=\operatorname{Tr}F_i\).
The final projection in the polar decomposition of \(QF_i\) lies under the sum of the \(j-1\) previous column projections from this interval, each of summed trace one.
Its initial projection is \(F_i-(F_i\wedge(I-Q))\).
For \(j\le s_i\) this leaves trace at least \(a_i-j+1\ge2\) in the meet.
Consequently the remaining corner has size at least two and its compressed positive contraction has a \(1\)-eigenspace of summed trace at least two.

This is precisely the endpoint \(\beta=\sigma=1\) in C1684 over the group including all earlier letters.
The continuous cutoff, conjugation and coordinate compression take place in the reduced algebra.
Each earlier column projection lies under \(E_i\) or is orthogonal to it, so \(Q\) commutes with \(E_i\).
Hence the support of \((I-Q)h_i(I-Q)\) lies under \(E_i\), as required for the new column, while the extended unitary fixes the earlier coordinates.
Only finitely many letters occur.
In C1685 the distinct conjugating exponents leave nonzero intervening powers after adjacent equal indices are combined.
Free product normal form therefore gives the embedding over \(G\), and the right coset decomposition preserves norms and trace.
Real continuous functional calculus, the real column construction and this embedding preserve the real form.

### Size, multiplicity and comparison

Each \(a_i-s_i\) lies in \([0,2)\) and is at least one whenever \(s_i>0\).
Thus \(r=(N-\sum_i a_i)+\sum_i(a_i-s_i)<1+2p\).
If all selections are empty then \(r=N\ge1\) and \(W=I\) works, including \(N=1\).
Otherwise the lower bound follows from a nonempty selection.
The stated size hypothesis implies \(N\ge r(1+p(m-1))>r\), so the largest of at most \(p\) scalar classes contains at least \((N-r)/p\ge(m-1)r\) entries.

Put \(A=W^*H^{(n)}W\) and \(B=W^*DW\).
The interval widths give \(e^{-\eta}B\le A\le e^\eta B\) by scalar comparison on each spectral interval.
The chosen columns are eigenvectors of \(D\), so the first coordinates reduce \(B\).
Compressing to the last corner gives \(e^{-\eta}K\le B_{22}\le e^\eta K\).
Since the first block of \(M\) agrees with that of \(B\), this proves \(e^{-\eta}M\le B\le e^\eta M\), and the two comparisons give (2) even with nonzero cross terms in \(A\).
The actual compression \(K=A_{22}\) belongs to the reduced algebra and inherits the global bounds, as do the scalars.
This avoids any continuity requirement on the spectral step function defining \(D\).

### Source scope

The cited project inputs cover the column selection and embedding.
I found no missing source for a substantive proof step.
The three abstracts mentioned for context supply no inference here and were outside this proof audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1689 v1 statement](../../claims/Yin_C_A1689_v1.md#statement) | All parameters, (1) and (2), conditional repetition and real coefficients. |
| [Finding](#finding) | [C1689 v1 argument](../../claims/Yin_C_A1689_v1.md#argument) | Whole proof including endpoint cuts, disjoint supports, column induction, remainder count and both comparisons. |
| [Finding](#finding) | [C1684 v1 decision](../../claims/Yin_C_A1684_v1.md#decision-reviewed-free-column) | The unitary with a first column in the support at both endpoint parameters, including the real form. |
| [Finding](#finding) | [C1684 v1 argument](../../claims/Yin_C_A1684_v1.md#argument) | Applicability of the positive contraction construction to the transported corner over the enlarged group. |
| [Finding](#finding) | [C1685 v1 decision](../../claims/Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Only the finite free family embedding over the base group. |
| [Finding](#finding) | [C1685 v1 successive columns](../../claims/Yin_C_A1685_v1.md#successive-columns) | Distinct conjugates in the two-generator free group, free product normal form and the regular representation on cosets. |
