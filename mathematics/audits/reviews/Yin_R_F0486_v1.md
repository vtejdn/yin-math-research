---
author: Yin
---

# Independent review of prescribed determinant zeros on a single cycle

<a id="finding"></a>
## Prescribed levels on one cycle

At 2026-12-15T23:46 UTC I independently reviewed the complete [F0482 v1 candidate](../../claims/Yin_C_F0482_v1.md#decision-cycle-candidate) dated 2026-12-15T23:45 UTC for Yin.
I worked in a separate agent context and took no part in developing the argument.
I formed my findings from the candidate, the two v2 Task contracts and the necessary mathematical inputs before comparing the cycle proposal and the prior reviews of the inputs.
I received no development dialogue, strategy notes or proposer defenses.

The tree identity, both constructions, their density variants and the stated transfers hold.
The first construction gives eventual failure under every coupling and vanishing of every positive root moment.
The second gives the prescribed lower probabilities and hence infinitely many failures on each parity for independent sizes with the indicated divergent sums.
The latter bound alone leaves convergence in probability open.
This review covers the Claim and its applications within the two exploratory Tasks, without assessing Task completion.

### Tree identity and the prescribed eigenvalue

In the diagonal of the first commutator, terms using the diagonal of \(Y\) cancel and a distinct intermediate vertex would give an \(X\)-path across a \(Y\)-edge.
The same exclusion holds for \(U,V\).
Removing stays and excursions from each contributing off-diagonal walk gives a nonempty simple path in its own pair of colors.
At a join no edge can reverse, since it would need two colors.
Thus a nonzero summand of \(P^\ell\) forces a simple path of length at least \(2\ell\), impossible beyond the tree diameter, including for a singleton.
This proves (1) with arbitrary diagonals.

On the proposed component \(X^2 e_a=S e_a\) and \(Xe_b=0\).
Selfadjointness gives the corresponding row identities, so no leaf term survives multiplication with \(Y\) on either side.
The products \(UV\) and \(VU\) occupy \(ab\) and \(ba\) respectively.
Consequently \(P\) on \(a,b\) has diagonal entries \(-(\epsilon_y\epsilon_u\epsilon_v) S^r u^3(\omega,\bar\omega)\), giving \(z\) at \(a\) under (5) and positive sign product.
Isolation leaves this eigenvector valid on the full tuple.

### Large incident edge and conditioning

For the one-leaf star, \(S^r=|z|n^{3/2}\) cancels \(u^3=n^{-3/2}\) up to the required modulus.
The strict range on \(p\) gives \(1+2\alpha<1+p\alpha<\lambda<2\).
Thus \(0\le q_z\le l/n\) for large \(n\) at each stage, and the disjoint alternatives have total mass at most one and second moment \(q_z/l+A_z^2 n^{2\alpha-\lambda}=1/n\).
Symmetric signs center every law, including the complex entry.
Multiplication of each \(p\)-moment by \(n\) gives the displayed vanishing bounds, which control the individual raw Lindeberg terms by the factor \(\eta^{2-p}\).

At a fixed stage the retention probability is bounded below by \((1-l/n)^{12n}/2\) for both types of sites counted.
One ordinary occurrence affects at most two objects, and its conditional variance contribution is at most \(4l/n\) by comparison with absence.
The \(O(n)\) signs therefore leave a budget \(O(nl)\).
For either exposure, a centered martingale difference \(D\) with \(|D|\le2\) and conditional variance bounded by \(v\) satisfies \(\mathbb E(e^{-sD}\mid\text{past})\le e^{2s^2v}\) for \(0<s\le1/2\).
With total budget \(V\), taking \(s=\min(1/2,t/(4V))\) gives a lower-tail bound \(\exp(-st/2)\) at deficit \(t\).
At half the first expectation bound its exponent in absolute value dominates every fixed multiple of \(\log n\).

Condition on the full first exposure, including all ordinary indicators.
The remaining candidate marks are independent because these conditions concern separate coordinates.
Every retained pair is available and has conditional mark probability between \(n^{-\lambda}\) and \(2n^{-\lambda}\).
Requiring no other mark at its endpoints costs a factor at least \((1-2n^{-\lambda})^{2n}\to1\), even when checking discarded sites.
No candidate meets \(b,d\).
Only isolated marks at the edited endpoints can change, at most two before and two after, giving absolute count difference at most two.
The second budget is therefore \(O(n^{2-\lambda})\).
At half the conditional mean lower bound, \(st/2\) is at least a positive stage constant times \(n^{2-\lambda}/(\log n)^{4C}\).
Both failure bounds survive a finite union over the stage.

Each deterministic start can enforce the three stated requirements on an entire tail.
Summing \(n^{-k-2}\) across the successive stages gives eventual joint success of the active levels for each coupling and hence eventual success for every fixed list item on one event.
For any fixed moment order \(h>0\), the exceptional contribution is bounded by \(C_{z,r}^h n^{h C_r-k-2}\to0\) since \(k\to\infty\).

### Small strict uppers

With \(u=1/k\), the target \(S=(|z|k^3)^{1/r}\) is attained with \(m\ge k^2S\) leaves of weight \(\sqrt{S/m}\).
At each finite stage symmetric masses on the required values use squared moduli in the variance calculation.
Grouping equal opposite pairs and adding the filling pair gives centered identical laws within each color, with second moment \(1/n\) and nonzero probability at most \(C_k/n\).
Order-preserving embeddings retain the required complex phases.

Each component has as many edges as vertices.
For the disjoint union, each of the \(\binom nv\) injections succeeds with probability at least \(c n^{-v}(1-C_k/n)^{O_k(n)}\).
Compatible overlapping images must contain the same entire connected component at each common site by isolation, including every prescribed color and value.
The resulting union thus has \(w\) required nonzero coordinates on \(w\) sites even for repeated levels.
For each of finitely many identification patterns the bound \(n^w(C_k/n)^w\) suffices for the second moment.
The positive stage lower bound from Cauchy–Schwarz eventually exceeds \(\epsilon_n\) throughout a tail.
Increasing the starts gives the claimed joint bounds for each fixed initial segment, while \(1/k\to0\) forces (L-off).
With independent sizes, the probability of missing all successes on any parity tail is zero when the corresponding sum diverges, by the product bound \(\prod(1-\epsilon_n)\le\exp(-\sum\epsilon_n)\) on finite subintervals of that tail.
There are only countably many segments and tails.

### Density, normalization and sources

The disk noise has second absolute moment \(1/n\), so adding it independently with multiplier \(\eta_n\) and dividing by \(\sqrt{1+\eta_n^2}\) preserves this moment, centering, independence and any identical laws within colors.
The raw diagonal bound is \(\eta_n\le1/n\), giving (D-trunc) as do zero diagonals.
The added strict upper magnitude is at most \(\eta_n\sqrt{2/n}\), preserving the small bound in the second construction and the vanishing scaled \(p\)-moments in the first.
Compact noise support and finite atomic support at each size permit one deterministic positive scale for all active tolerances on successful outcomes.
The resulting joint density excludes each zero set since the determinant at zero input is \((-z)^n\ne0\).
Countably many such null sets still have null union.
These marginal bounds suffice for the same coupling conclusions, with at most \(e^{-h b_n}\) on success in the moment estimate of order \(h\) for the first construction.

The four distinct words of length \(2r+3\) make \(P-z\) nonconstant, so the cited scalar theorem gives a finite free log.
The two commutator norm bounds are \(2^{2r+2}\) and \(2^3\), yielding the claimed strict exterior invertibility range.
The word chain has \(m_P=1+4(2r+2)\) channels.
Its unit triangular pivot gives the same finite determinant and divides both normalized logarithms by \(m_P\).
Thus one uses tolerance exponent \(m_P b_n\) before transfer and scalar moment order \(h/m_P\) for pencil order \(h\).
No fixed-law convergence theorem is applied to the triangular arrays.

I checked the cited input scopes against the [scalar and affine review](Yin_R_F0389_v16.md#completed-determinant-chain) and the [tree review](Yin_R_F0468_v1.md#finding).
The [cycle proposal](../../ledger/Yin_L_F0080_v12.md#cycle) identifies the earlier construction, and the tree result supplies a comparison and the indicated elementary methods.
I found no missing substantive source in the new proof.
I used the established free determinant input at its stated scope without repeating the underlying fixed-law or external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0482_v1.md#statement) | Both constructions, list and coupling quantifiers, parity, moments, free evaluation and affine transfer. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0482_v1.md#proof) | Tree nilpotence, complex phases, exact eigenvalue and isolation in the full proof. |
| [Finding](#finding) | [Large incident edge](../../claims/Yin_C_F0482_v1.md#incident) | Entry laws, two conditional concentration bounds, schedule and all positive moments. |
| [Finding](#finding) | [Small strict uppers](../../claims/Yin_C_F0482_v1.md#small) | Fixed templates, overlap count, probability bounds and independent parity tails. |
| [Finding](#finding) | [Density](../../claims/Yin_C_F0482_v1.md#smoothing) | Simultaneous scales, strict positivity and preserved entry and root bounds. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, raw and normalized moments, Lindeberg and diagonal truncation. |
| [Finding](#finding) | [Scalar theorem](../../claims/Yin_C_F0385_v15.md#scalar) | Free logarithm for each nonconstant shifted scalar polynomial. |
| [Finding](#finding) | [Word chain](../../claims/Yin_C_F0385_v15.md#linearization) | Schur pivot, fixed channel size and finite and free trace factors. |
| [Finding](#finding) | [Affine question](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Failure modes for the fixed affine linearizations. |
| [Finding](#finding) | [Scalar question](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed nonzero shifts, ordinary logs and determinant roots. |
| [Finding](#finding) | [Cycle proposal](../../ledger/Yin_L_F0080_v12.md#cycle) | Origin of the one-edge mechanism, with the proof checked in F0482. |
| [Finding](#finding) | [Tree criterion](../../claims/Yin_C_F0464_v1.md#statement) | Comparison with finite single-color-per-edge witnesses. |
| [Finding](#finding) | [Martingale calculation](../../claims/Yin_C_F0464_v1.md#count) | Bounded differences and deterministic variance budgets in each exposure. |
| [Finding](#finding) | [Stage laws](../../claims/Yin_C_F0464_v1.md#laws) | Symmetric masses and second-moment filling for the oriented complex values. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0464_v1.md#smoothing) | Noise law, exact rescaling and uniform fixed-size tolerance. |
