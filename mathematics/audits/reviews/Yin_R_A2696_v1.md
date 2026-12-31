---
author: Yin
---

# Independent review of the two-region test and sparse elimination in C2712

## Finding

At 2026-12-31T09:02 UTC an isolated agent for Yin independently checked the entire statement and argument of C2712 v1.
The reviewer had no role in developing the proof and received the fixed mathematics, the A0006 v2 contract and the rules, without prior findings or development discussion.
The sufficient condition, both norm estimates and all three consequences hold at the stated scope.

The reflection fixes both regions, the second pair of lamps and \(d\).
The difference on \(B_1\) is \(V=d\,a_f/F'\) by C2621 and C2622, with integrable logarithm of its modulus by the two circle factors and strict positivity of \(F'\) on the compact torus.
If \(R\in U_L^\iota\), invariance of \(E\) permits subtraction of the reflected errors even for unbounded \(R\).
The squared error bound gives \(\mu(E\cap B_1\cap\{|V|>e^{-T/2}\})\le4e^{-T}\).
Below it, \(T\) times the measure is bounded by twice the integral of \(\log^-|V|\) on that tail, which tends to zero.
Thus \(R\notin U_L^\iota\) eventually, since \(T\rho_1\to\infty\).
On \(B_0\) the difference vanishes, so both \(D\mathbf1_{B_0}\) and \(P_{E\cap B_0}\) are fixed.
Right compression decreases the error, and \(\rho_0\ge e^{-T}\) eventually.
The same pair qualifies in C2710 throughout \([0,T/2]\), giving \(I(R;L,\iota)\ge T\rho_0/2\to\infty\).

One occurrence of the fractional nullity alternative suffices for individual divergence by C2710.
Otherwise its injective matrices have bounded order and coefficient cost, hence bounded positive logarithmic parts, while their negative parts grow without bound.
The summed matrix trace and omission of zero agree with the contract.
One divergent example gives one template directly.
In the sequence case integrality bounds both the number of positions and all coefficient matrices, so a single template recurs on a subsequence.
C2590 transfers the infimum under unrestricted substitutions, without requiring attainment.

Right multiplication by \(M_A\) acts separately on the left cosets \(gA\), giving (6) also for trace \(L^2\) rows.
For \(m_g>0\) the distinct formal degrees of \(u_g t-h_g\) give a largest coefficient at least \(m_g/\sqrt{2m}\).
With constants \(C_0,\gamma\) of C2709 for degree one and \(2m\) terms, choose \(c\sqrt{2m}\le\min(1,(2C_0)^{-1/\gamma})\).
The exceptional measure is then at most \(\rho/2\) for each pair, so its contribution to (6) is at least \(c^2\rho^{1+2/\gamma}m_g^2/2\).
Summation needs no common good subset and no bound on the number of cosets.
Zero mass contributes nothing.
Associativity of the closed affiliated products gives \(u((D-R)P_E)\).
The bounded factor acts on the left in (2) and on the right in (3), giving the respective upper bounds \(\|u\|\epsilon\sqrt\rho\) and \(\|u\|_2\epsilon\).

Functional calculus gives \(\operatorname{ran}U^{1/2}=\operatorname{dom}R^*\) and the graph isometry in C2712.
Its range projection has summed trace and squared Hilbert norm one.
Each first entry is a contraction, so separate applications of (2) give the factor two even for different coset selections.
Since \(\rho T\to\infty\), the power loss in \(\rho\) is at most polynomial in \(T\).

A nonzero annihilating row has \(v=-ucK^{-1}\), hence \(u\ne0\) and \(ua+vb=uR\).
The bounded support counts and \(\|u\|\le\sqrt m\|u\|_2\) allow cancellation of the nonzero Hilbert norm in (2).
For (5) the right cosets \(Ay\) keep coefficients on the left, so \(ys=dy'\) acts by \(p\mapsto pd\) over the commutative domain \(\mathbb C A\).
There are more unknowns than equations.
Over the fraction field a maximal independent column set spans the extra column on all rows, so clearing the chosen minor gives a genuine dependence with uniformly bounded term count by determinant expansion.
Distinct representatives preserve nonvanishing.
Rank zero and the empty pivot admit a single nonzero component.

For finite \(X\) the intersection of cuts for \(|Y_x^*|\) loses at most the sum of their trace deficits.
This bounds every \(Y_x^*u\), hence every \(uY_x\), with no uniform bound needed.
The two intersection hypotheses give at most one position from \(B\) and one from each \(Bx\) in each \(gA\).
Thus (2) applies with \(M\ge1/\sqrt2\), including empty \(X\).
For a pivot over \(B\), decomposition over \(By\) repeats the same matrix action, reflecting affiliated invertibility as in C158.
In the direct product example all conjugates of \(A\) equal \(A\), and \(\|b_0/2\|<1\).
At a fixed lamp position distinct nonzero row coefficients select distinct edges of the free Cayley tree, each with two nonzero endpoint weights.
A finite forest with an edge has a leaf, precluding cancellation.

The listed project inputs cover the substantive invocations at the checked interfaces.
I found no missing source for a further substantive step in C2712.
This review does not re-audit the underlying dependency chains or external sources.
It establishes neither existence of a sequence satisfying (1) nor a resolution of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2712 v1 statement](../../claims/Yin_C_A2712_v1.md#statement) | All quantifiers, both norm estimates, the sufficient test and its three sparse obstructions. |
| [Finding](#finding) | [C2712 v1 argument](../../claims/Yin_C_A2712_v1.md#argument) | Whole proof, including all direct applications, degenerate cases and the free group example. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Logarithm, budgets and scope comparison only. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Subgroup inclusion and reflection of affiliated invertibility. |
| [Finding](#finding) | [C2590 v1](../../claims/Yin_C_A2590_v1.md#consequences-for-the-logarithm) | Equation (2) for the torsion-free template infimum. |
| [Finding](#finding) | [C2621 v1](../../claims/Yin_C_A2621_v1.md#statement) | Positivity and the reflected difference in (2). |
| [Finding](#finding) | [C2622 v1](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Equations (5) and (6) and integrability of the logarithm. |
| [Finding](#finding) | [C2709 v1](../../claims/Yin_C_A2709_v1.md#scalar-tests) | Uniform scalar estimate for degree one in arbitrary torsion-free abelian extensions. |
| [Finding](#finding) | [C2710 v1 test](../../claims/Yin_C_A2710_v1.md#integrated-approximation) | Noninvariance and admissibility in (1). |
| [Finding](#finding) | [C2710 v1 comparisons](../../claims/Yin_C_A2710_v1.md#quantitative-comparisons) | Nullity alternative, matrix costs and (3). |
