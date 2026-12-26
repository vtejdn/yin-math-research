---
author: Yin
---

# Independent review of the tensor intersections in A1919

## Finding

At 2026-12-26T06:43 UTC I independently checked the full statement and argument selected by the [initial decision of A1919 v1](../../claims/Yin_C_A1919_v1.md#decision-initial) dated 2026-12-26T06:41 UTC.
I was a separate reviewing agent with no role in the construction.
I read the fixed mathematics first and checked the two comparisons and the Task contract at the scopes below.
I used no development discussions, drafts, strategies, author defenses or prior review conclusions.
The proof establishes all three bounds for every positive multiple of five and the two-index assertion.

### Incidence count

Put \(m=8n/5\).
In ambient dimension \(3n^2\), the two spaces of dimension \(mn\) have intersection of dimension at least \(2mn-3n^2=n^2/5\) for every choice of the pair.
For a nonzero tensor, write \(r,s\) for its original contraction ranks on \(A_0,B_0\).
The kernel of each contraction is the annihilator of the corresponding minimal support, so the two support dimensions are \(r,s\) with \(1\le r,s\le n\).
Using bases adapted to both supports puts the tensor in their product with \(H_0\).
The support charts and tensor coefficients therefore take at most \(r(n-r)+s(n-s)+3rs\) complex parameters.

For membership in \(E_0\otimes B_0\), the \(s\)-dimensional image of contraction on \(B_0\) must lie in \(E_0\), and this suffices by expanding in a basis of \(B_0\).
The remaining choices of \(E_0\) have dimension \((m-s)(3n-m)\) in the quotient by that image.
The corresponding dimension for \(F_0\) is \((m-r)(3n-m)\).
Both choices are feasible since \(m>n\).
Subtracting the full pair dimension \(2m(3n-m)\) gives the upper bound
\[
  (r+s)\left(\frac{r+s}{4}-\frac{2n}{5}\right)-\frac54(r-s)^2 .
\]
This is strictly negative for \(0<r+s<8n/5\).
No exclusion at equality is needed.

Choosing independent contraction columns and pivot rows gives complementary coordinate spaces and quotient charts by elimination.
In each output chart the formulas extend rationally to an open set where the chosen minors and denominators are nonzero.
Thus even if the exact rank conditions restrict the parameters, the image lies in a countable union of Lipschitz images of closed cubes of strictly smaller real dimension.
Indeed \(O(\epsilon^{-p})\) subcubes of dimension \(p\) give image covers of total \(q\)-volume \(O(\epsilon^{q-p})\) for \(q>p\).
The finite union over ranks and charts cannot fill a pair chart.
For a pair outside it, each rank is at least \(8n/5-n=3n/5\).

### Tensor factors and uniform bounds

In the bases beginning with \(\omega_U,\omega_V\), membership in the first space forces the first paired index to be the initial one and puts each surviving coefficient in \(E_0\otimes B_0\).
The second space forces the other initial index and membership in \(A_0\otimes F_0\).
Conversely every coefficient in the old intersection satisfies both conditions at those indices.
This proves (2) and gives \(b\ge(n^2/5)/(2n)^2=1/20\).
For a nonzero old coefficient \(w_0\), contracting against \(u_a^{\prime *}\otimes\alpha\) produces \(u_a\otimes\omega_V\otimes w_0(\alpha)\) up to permutation.
The two images are independent and span the new image, so its rank is \(2r\).
Contraction against the dual basis on \(V'\) gives \(2s\) on the other side.
Both are at least \(6n/5\).

For arbitrary \(L\), the space \(K\) of the proof satisfies \(U\otimes K\subseteq L\) by linearity.
Coefficient extraction embeds \(E\cap(L\otimes A)\) in \(K^{\oplus n}\), since those coefficients determine the original vector.
Dividing its dimension bound by \(2n\) gives \(e(L)\le\dim K/2\le\dim L/4\).
Interchanging \(U,U'\) with \(V,V'\) gives the same estimate for \(f\).
For a summand \(H_i\) of the doubled common space and either auxiliary factor \(D\), coefficient extraction also gives
\((L\otimes D)\cap(H_i\otimes D)=(L\cap H_i)\otimes D\).
This covers mixed subspaces as well as coordinate subspaces.
Disjoint supports kill both diagonal intersections, and each off-diagonal intersection retains exactly the preceding construction.

### Normalization and scope

The two restricted spaces in \(L\otimes A\otimes B\) have dimensions \(e(L)\dim A\dim B\) and \(f(L)\dim A\dim B\).
Their dimension bound gives the stated scalar lower bound, whose maximum here is zero, attained at \(L=0\).
The projections onto \(E^\perp,F^\perp\) restricted to \(L\otimes A,L\otimes B\) have normalized ranks \(\dim L-e(L)\) and \(\dim L-f(L)\) by rank-nullity.
Substitution matches the expression in A541 (7) without invoking its free intersection identity for tensor factors.
As \(n\) increases the fixed gap coexists with both ranks tending uniformly to infinity on nonzero vectors.
The array still has only two indices, so this gives no unbounded array of the kind discussed in A1918 and settles no deletion question in A0003.
The proof supplies its own dimension argument and uses no external theorem requiring separate verification.
I checked the cited mathematical comparisons only, leaving the history of the construction and the proofs of the comparison results outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [A1919 v1 statement](../../claims/Yin_C_A1919_v1.md#statement) | All quantifiers, normalizations, three simultaneous bounds and the two-index extension. |
| [Finding](#finding) | [A1919 v1 argument](../../claims/Yin_C_A1919_v1.md#argument) | Entire incidence and measure argument, exact factorization, both contraction ranks, arbitrary subspaces, direct sums and limits of the example. |
| [Finding](#finding) | [A541 v1 formula (7)](../../claims/Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections) | Comparison of the scalar expression only. |
| [Finding](#finding) | [A1918 v1 statement](../../claims/Yin_C_A1918_v1.md#statement) | Comparison of array length, tensor placement and trace normalization only. |
| [Finding](#finding) | [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) | Scope of the original deletion question only. |
