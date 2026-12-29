---
author: Yin
---

# Independent review of the two cyclic pole tests and the shift recurrences

## Finding

At 2026-12-29T06:17 UTC I found the full statement of [C2265 v1](../../claims/Yin_C_A2265_v1.md#statement) proved by its argument through the [initial decision](../../claims/Yin_C_A2265_v1.md#decision-initial) of 2026-12-29T06:15 UTC, Git blob `405352b0d1ec4869d595f7312938762afe921e7e`.
I reviewed the proposal for Yin in an isolated agent context, with no role in its development.
I read the statement and proof, then the three fixed inputs at the scopes below, without proposer discussion, defenses or prior review findings.

### Principal parts

Two malnormal cyclic subgroups meeting nontrivially coincide, since each centralizes a common nonidentity element and hence lies in the other.
Thus in case 1 the powers generate a noncyclic torsion-free group, and the transported subgroups satisfy the disjointness and stabilizer hypotheses of C2259 (2).
For fixed \(y\) the labels \(xy\) occupy distinct cosets of \(y^{-1}Hy\), and distinct \(Hy\) give distinct conjugates.
Consequently C2251 separates the leading coefficients and then all lower orders, as in C2262 (3).
In case 1 the \(g^p\)-invariance confines the first index to \(H\).
Contracting the second index against any functional annihilating the residue of \(P\) gives a finite \(h^q\)-invariant vector, necessarily zero.
This proves proportionality at each simple pole, and the reverse argument works for \(Q\).

In case 2 coprimality separates the two sets of principal parts.
The extreme occupied index on any infinite orbit survives applying the relevant polynomial, so only the base coset can support the part it kills.
There the other denominator is invertible even modulo the full repeated factors.
These arguments give the asserted unique parts modulo \(R\).
In each local factor a numerator coordinate is a unit by the actual order hypothesis, so the two group-ring remainders force right divisibility by \(c\) and \(a\), respectively.
For repeated roots the conclusion is a strict drop in maximum order, which can leave a pole present.

### Simultaneous inverses and reductions

Swapping the factors also scales \(T\) by \(\lambda^{-1}\) and preserves the existence of a unit residue.
The group-ring equalities \(Xd=ub+aT\) and \(\lambda Yb=vd+cT\) suffice for both lifted identities.
In the simultaneous construction the relation maps have separate injective tensor components.
For each \(e_i\) only its own base fiber can lie in the kernel on the quotient.
Since \(e_i(1\otimes m)=m\), a kernel vector lifting the class of \(m\) forces \(m\in e_iM_j\).
This proves injectivity on \(M_{j+1}\) and gives the orbit bases for the next step.
One common inverse suffices when \(g=h\).

I checked (3)–(6) in both orders of multiplication.
In (6) the apparent extra index \(m+1\) disappears by substituting (3) at \(n-1\), also for \(n=1\).
In (5) the substitution at \(m-1\) works also for \(m=1\).
Thus neither reduction requires a further generator at the endpoint of its interval.
The finitely many nonzero residue ratios exclude only finitely many exponents.
On the remaining pairs of zero residues the relevant right multiplier has \(L\)-th power zero, whereas a unit gives the single step in \(r\).
At the boundary \(r=N+L(t-N)\) the smallest previous index is exactly \(N+L(t-1-N)\).

### Shifts and descent

In (7) the \(m\)-shift uses left \(a\), while the \(n\)-shift uses the direct formula for \(A\) and right \(c\) for the residual term in \(B\).
The identity \(S\lambda^{-r}=\lambda^{-r}\lambda^{-1}S\) gives the factors \(F(\lambda^\ell S)\) and the decay in (8).
For \(r=n\) left Bézout inversion uses \(u,a\) in (6), and for \(r=m\) right inversion uses \(v,c\) in (5).
After substitution only the current term with coefficient of size \(O(|\rho|^{-r})\) needs absorption.
Higher levels use finitely many lifts for each fixed \(t\), so their translates change the prefactor while the exponential rate stays independent of \(t\).

The original products give (9) by integral operations with fixed scalar coefficients.
For fixed \(b+s\) the shift polynomial adds a constant to the degree and denominator bounds without changing their slope in \(r\).
All branches for every embedding are covered by the fixed disks, with the point case included.
The bounded Vandermonde matrices, denominator clearing and coefficient extraction therefore cost at most a fixed exponential rate independent of \(s,t\).
One can first choose \(s\) to dominate that rate and the growth bound, then \(t\) large enough for the higher recurrences at \(t-s\), then \(r\) large enough for this \(t\).
Every cleared coefficient has integer norm of modulus less than one, hence vanishes.
The nonzero leading coefficient propagates finite support forward, even with zero constant term.
A common product of shift factors kills every level.
Mapping to \(U\) and cancelling units then makes \(P\) or \(Q\) algebraic over \(\mathbb C\).
Its minimal polynomial has nonzero constant term by invertibility, but conjugation would give infinitely many roots by dilation.

The stated project inputs suffice at the cited interfaces.
I found no missing substantive source in this argument.
This review accepts the fixed closure theorem of C2259 and does not re-audit its own prerequisites or establish the general determinant bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2265_v1.md#statement) | Both necessary zeros in (1), the two actual-pole cases of (2), uniqueness and the precise order losses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2265_v1.md#argument) | Entire proof including extraction, simultaneous lift, both choices of unit, shift identities, layer induction and all embeddings. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of leading coefficients for distinct transported directions and descent through all prescribed orders and phases. |
| [Finding](#finding) | [C2259](../../claims/Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Applicability of closure (2) to the pair of powers and the finite family of conjugate cyclic subgroups in case 1. |
| [Finding](#finding) | [C2262](../../claims/Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Principal-part congruences, inverse module and permutation bases, common denominators and specialization by multiplication matrices. |
