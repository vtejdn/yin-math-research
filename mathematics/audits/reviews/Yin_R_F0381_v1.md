---
author: Yin
---

# Independent proof review of the censored physical resolvent bound at an isolated root

<a id="censored-blocks-whole-proof"></a>
## Finding on the censored and original pencils

Review performed on 2026-12-01T18:35 UTC for Yin.
A separately assigned reviewer outside development of this proof checked the fixed [statement](../../claims/Yin_C_F0374_v1.md#statement), complete [argument](../../claims/Yin_C_F0374_v1.md#row), censoring and continuation.
The reviewer had inspected the earlier fixed isolated-root and complex-row formulas for the sign-pencil family.
No development dialogue, working draft, author explanation or previous review of this candidate was consulted.
The proof gives the uniform bound on all physical resolvent blocks, with arbitrary polynomial failure in the censored models and the weaker stated failure for their original versions.
The conclusion assumes positive-height uniqueness and isolation of the invertible zero-height root on the full channel algebra, at the single energy in question.

### Censoring and centered row laws

At \(N=2^j\), a raw magnitude \(v\) beyond the upper cutoff has \(j=O(\log(e+v))\), and the sum of the \(2^{2j}\) through its largest qualifying index is at most \(C(1+v^4\log^{12}(e+v))\).
Fubini for the nonnegative terms pays for all strict upper entries on the dyadics.
Through all dimensions the same threshold gives a constant upper bound on \(N^2/(T_N^4\log^{12}(e+T_N))\); the truncated expectation of the integrable moment then tends to zero.
For each fixed diagonal threshold multiplier, the second moment suffices for summability of the dyadic union bound and vanishing of the all-dimension union bound.
Choosing common successive thresholds over the finitely many colors controls both requirements at the stated deterministic sequence of multipliers tending to zero.
These are comparisons of the original and the censored samples, before any auxiliary conditioning.

For a fixed deleted-site minor with all its blocks bounded, Ward's identity gives scalar row and column squared norm \(O(K/\eta)\).
The same control with fixed coefficient factors applies to \(D=L_u^*G^{(i)}L_v\); its entries are bounded as well.
The triangular reflection merely conjugates some independent coordinates and does not split a coordinate into independent parts.
After centering, the scalar Bernstein estimate uses variance at most \(1/N\) and maximum \(2/q\).
The diagonal centered squares have maximum \(O(q^{-2})\) and variance \(O(1/(Nq^2))\), giving the displayed diagonal quadratic fluctuation.
For a random split of the off-diagonal terms, the first linear estimate gives \(O_K(\sqrt{p/(N\eta)}+p/q)\) also for the maximum over sites when \(p\ge\log(N+3)\).
The second linear estimate has its independent other sign class replaced here by the actual bounded centered coordinates; its cost is at most \(C(\sqrt p+p/q)\) times that maximum.
This proves the claimed quadratic bound and the corresponding linear bound for the off-diagonal resolvent identity.

The norm of the physical column of removed means is \(O(q^3N^{-3/2})\); this uses the fourth moment of the raw upper law and the normalization of all its entries.
Restoring those means against a centered column of norm \(O(\sqrt N/q)\) costs \(O(q^2/(N\eta))\) in the quadratic form, with the smaller mean-square term absorbed.
The row-linear mean cost is \(O(q^3/(N^{3/2}\eta))\).
Both vanish at \(\eta=N^{-31/32}\).
The centered censored variance approaches the original raw variance after rescaling, and the bounded minor diagonal makes its normalized expectation error \(o(1)\).

### Noncircular mesh continuation

At \(p=C_D\log(N+3)\), both \(p^2/q\) and \(p^2/\sqrt{N\eta}\) vanish at the stated lower height, and Markov at a fixed factor gives arbitrary polynomial accuracy for the fixed polynomial number of tests.
The concentration event is formulated as an implication from the *minor-measurable* uniform block bound, before the fresh row or any guard on the full matrix is imposed.
The rank and trace-norm cost of replacing a deleted minor with the full resolvent is \(O_m((N\eta)^{-1})\) in the normalized partial trace.
The censored on-site noise is deterministically \(O(\epsilon_N)\), and is identically zero for the diagonal-free version.

At fixed positive initial height the resolvents, including minor blocks, obey a deterministic norm bound.
Inverting the common Schur equation is legitimate by dissipativity; the imaginary part of any subsequential limiting solution is strictly positive.
The assumed uniqueness identifies that limit and gives initialization of the individual blocks and their inverses.
The fresh row-linear bound initializes all off-diagonal full blocks at \(o(1)\).
Around the invertible zero-height solution take the closed ball small enough to bound both the Dyson comparison inverse and its inverse matrix.
Its compact annulus then has a positive residual gap; small height preserves it.
Across one \(N^{-4}\) step the change in each full block is \(o(1)\) by the resolvent identity, and a uniformly invertible diagonal block retains its inverse bound with slack.
At this new point the full diagonal and off-diagonal bounds already give the guard for *all* deleted minor blocks by the block deletion formula.
The simultaneous concentration implication at that point can now be used to invert the Schur equation, restore the diagonal bounds and their inverse bounds, and exclude the annulus by averaging.
Finally the linear Schur identity restores the off-diagonal \(o(1)\) bounds.
The induction never assumes the new-height restored smallness before verifying the corresponding minor guard.
Interpolation and the deterministic high-height bound complete the whole interval.

The uncensored samples inherit failure tending to zero and summable on the dyadic sequence under every cross-size coupling.
This review establishes no arbitrary polynomial failure on the uncensored experiment and no ordinary deterministic-energy determinant result from this bound alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Censored physical blocks](#censored-blocks-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Exact statement](../../claims/Yin_C_F0374_v1.md#statement) | Weighted fourth upper moments, second diagonal moments, isolated invertible boundary root, all-site blocks and probability scopes. |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Removing censoring](../../claims/Yin_C_F0374_v1.md#censor) | Upper and diagonal union bounds, full dimensions, dyadic summability and common shrinking diagonal multiplier. |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Whole-entry concentration](../../claims/Yin_C_F0374_v1.md#row) | Complex linear and quadratic estimates on bounded physical minors, centered squares, mean restoration and variance limit. |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Mesh continuation](../../claims/Yin_C_F0374_v1.md#continuation) | Fixed-height initialization, deleted-site guard, all-block and inverse bounds, annulus and interpolation. |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Full channel root isolation](../../claims/Yin_C_F0356_v5.md#dyson-roots) | Applicability of the stated example of root hypotheses; the general theorem assumes those hypotheses directly. |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Hermitian block maps](../../claims/Yin_C_F0356_v5.md#weak-law) | Physical-index ordering, covariance coefficient maps and isolated-root continuation. |
| [Censored physical blocks](#censored-blocks-whole-proof) | [Rank and Ward estimate](../../claims/Yin_C_F0356_v4.md#weak-law) | Channel partial-trace change and norm cost of deleted resolvents. |
