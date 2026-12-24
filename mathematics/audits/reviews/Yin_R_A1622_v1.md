---
author: Yin
---
# Inverse diagonals under strictly subcritical Bernoulli restriction

## Finding

On 2026-12-24T12:58 UTC I independently reviewed the full [C1662 proposal](../../claims/Yin_C_A1662_v1.md#decision-initial) of 2026-12-24T12:55 UTC for Yin.
I had no role in developing the proof.
I read the fixed statement and argument, then checked the cited mathematical inputs at their uses in isolation from development discussions, defenses and prior findings on this proposal.
The proof establishes all the stated conclusions.

### The linear coefficient

The branch energies in C1658 use the original summands, with the entering edge fixed independently of its bit.
The two zero probabilities vanish by C1660 for \(0<q<q_*\), so \(F_i(a)\to0\) as \(a\downarrow0\).
If both \(m_i=k_i-1\) are positive, the expansion in C1661 and monotonicity bound \(f_2(x)\) below by \(c_0x^2\) on the whole unit interval for some \(c_0>0\).
A maximizer for \(f_2^*(v)\) gives at least the value zero at \(x=0\), hence lies in \(0\le x\le v/c_0\).
The cubic error there is \(O(v^3)\), and testing \(x=v/m_2\) gives the matching lower estimate.
For \(q<q'<q_*\), the zero maximum in C1659 forces \(f_1(q'v)-f_2^*(v)\le0\) for every \(v\).
The coefficient of \(v^2\) at zero therefore gives \(q'^2m_1m_2\le1\).
This yields the strict inequality at \(q\), also immediate if either \(m_i=0\).

### The coset estimate

For each factor the strong convergence of the cutoffs \(P'\) to the support \(R_i\) gives uniform convergence of the entries in the root column.
The nonparallel entries of \(R_i\) have moduli bounded by \(\sqrt{p_i\rho}<p_i\) using C1661.
They therefore stay below \(p'\) at a sufficiently small fixed cutoff, while \(P'R_i=P'\) preserves each parallel relation with its unit phase.
Positive trace keeps the projected root nonzero.

By the disjoint branches in C1658 the cheap indicators off the entering edge are independent Bernoulli variables of parameter \(x=qF_j(La)\).
Write \(\Delta_{\rm np}\) for the loss to the cheap nonparallel columns alone.
With \(\epsilon\) chosen for \(P'\) as in C1661 (1), the full loss exceeds \(\epsilon\) whenever a parallel column is cheap.
Independence and subtraction of precisely that event give
\[
        (1-x)^{m_i}\mathbb P(\Delta_{\rm np}>\epsilon)\le Cx^2.
\]
For fixed \(L\) and sufficiently small \(a\) this applies with \(x\le1/2\) and the prefactor tends to one.
The probability of two or more cheap parallel columns is also \(O(x^2)\).
The probability of a selected parallel column with cost below \(ba\) is at most \(qm_iF_j(ba)\).

Outside these events the distance to the cheap nonparallel span is at least \(D=\sqrt{p'-\epsilon}|1+w|\) for the combined entering and parallel columns.
The remaining coefficients of norm \(z\) can remove at most \(z\) in projected norm.
The minimum of \(\beta(D-z)_+^2+La z^2\) is attained at \(z=\beta D/(\beta+La)\), and adding the parallel penalty gives the lower bound \(a(b|w|^2+\kappa|1+w|^2)\) of the proposal.
The minimum over complex \(w\) occurs at \(-\kappa/(b+\kappa)\).
Choosing \(L\) first so that \(L(p'-\epsilon)>b/(b-1)\) on both sides makes this bound at least \(a\) for small \(a\).
It holds for every finite competitor, including \(w=0\) when the parallel site is absent, and hence for the infimum.

### Iteration, trace and example

In the two substitutions in (4), \(Lb\le L^2\) absorbs the mixed scale in the quadratic term and the linear coefficient is \(\theta=q^2m_1m_2\).
For any \(d_0>0\) one can choose \(b>1\) before \(L\) so that \(\theta b^{2d_0}<1\), then take \(a_0\) small enough to absorb the second coefficient after division by \(a^{d_0}\).
The larger ratio in the resulting comparison is taken at an argument at least \(b^2a\), so iteration reaches the range bounded by \(a_0^{-d_0}\) in finitely many steps.
For \(\theta=0\) the normalized values on \(a_n=a_0L^{-2n}\) satisfy the squaring bound.
On \(a_{n+1}<a\le a_n\) one has \(2^n\ge (a_0/a)^\nu/2\) for the stated \(\nu\), giving the exponential estimate between the scales.
The finite stabilizer in C1661 is trivial on a torsion-free factor.

Passing to zero shift in C1658 (5) gives \(V_g^{-1}=U_{g,1}(0)+U_{g,2}(0)\) on selection of \(g\).
Independence from that bit gives the asserted conditional tail bound, with an enlarged constant for bounded \(t\), and integration with \(d_0>\gamma\) gives every scalar moment.
Monotone convergence for the shifted inverses gives the unnormalized corner trace \(q\mathbb E[V_g\mid g\in Y]\).
Injectivity excludes mass at zero, and the integral of \(\lambda^{-1}\) over \(0<\lambda\le s\) tends to zero and dominates the spectral mass divided by \(s\).
This argument concerns the inverse quadratic form at a site and makes no higher inverse trace assertion.

C1660 gives \(q_*=1\) when \(p_1+p_2\ge1\).
In C1654 the positivity set is a half circle on each infinite cyclic factor, so the two support traces are \(1/2\) regardless of the means of the functions.
The uncompressed kernel is injective and its mass up to \(e^{-j^2}\) is at least \(1/(4\pi j)\), forcing the logarithmic divergence.
The conclusion for the restriction applies separately at each \(0<q<1\).

The cited project results supply the substantive inputs at the scopes below.
I found no missing source or unresolved mathematical dependency in this argument.
This review covers neither the critical probability nor completion of a broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1662_v1.md#statement) | All strictly subcritical probabilities, scalar moments, inverse trace, conditional tail, spectral estimate and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1662_v1.md#argument) | Whole proof from the strict coefficient bound through cutoff, loss, cost minimization, iteration and trace applications. |
| [Finding](#finding) | [C1654](../../claims/Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Smooth half-circle example, support traces, injectivity and divergent logarithm. |
| [Finding](#finding) | [C1658](../../claims/Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch variational problem, independence on a coset, shift limit and conditional inverse diagonal. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Unit-interval conjugate and zero maximum at the larger subcritical probability. |
| [Finding](#finding) | [C1660](../../claims/Yin_C_A1660_v1.md#decision-reviewed-retention-threshold) | Injectivity, vanishing branch probabilities and full threshold at support sum at least one. |
| [Finding](#finding) | [C1661](../../claims/Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Parallel classes, strict entry gap, loss bound for the cutoff and quadratic expansion for the original supports. |
