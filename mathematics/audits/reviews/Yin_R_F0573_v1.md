---
author: Yin
---

# Independent review of the Boolean derivative bound and its cofactor application

## Finding

At 2026-12-26T08:16 UTC an isolated Codex reviewer for Yin checked both statements and the full argument of the [candidate of 2026-12-26T08:13](../../claims/Yin_C_F0570_v1.md#decision-derivative-candidate).
The reviewer had no part in development and received the candidate, its specified input scopes and the review instructions, without development discussions, defenses or prior findings.

**The proof establishes (1) with the stated order of choices and both forms of (4) under their respective right inverse hypotheses.**
I found no mathematical gap requiring repair.
In particular, the constants can depend on the cube dimension while the deletion budgets are independent of it.

### Simultaneous approximation and measurability

For each fixed deletion the distance to the projected rank constraint is Lipschitz in the table, even when the projection is not closed.
Taking a finite minimum preserves continuity, and scalar multiplication preserves the rank constraint, giving the asserted homogeneity of \(e\).
The open set at each \(N\) contains a ball about zero.
Its determinant supremum over \(h\)-tuples equals the countable supremum over admissible complex rational tuples, so the first tuple attaining at least half the supremum is a Borel choice.
The strict error bound also allows rational factors of the stated sizes by density, with zero factors sufficient at rank zero.

After the common deletions, replacement in the two successive bases bounds each coordinate by one, including when the column span shrinks after removal of the row basis.
For each approximating matrix the two expansions reproduce its entries on surviving indices since its row and column factors are blocks of the concatenations.
Every sampled pair has distinct indices and avoids every initial deletion.
Symmetry of \(B\) permits averaging the errors in the two orders even for nonsymmetric approximants.
For \(h>0\), replacement in the functional basis thus bounds the error for each admissible \(w\) by \(2h(1+(hL)^2)\), uniformly in \(N\).
Zero-dimensional \(E\) needs no interpolation.

Only the finite index data and bounded expansion coefficients have to converge.
Finite rank tests and basis coordinates on each rank stratum are Borel.
The event that a given box is visited infinitely often with the selected indices is a countable intersection of countable unions of Borel events.
The nested boxes have diameters tending to zero, so their centers yield a Borel limit realized by a subsequence with increasing \(N\).
Every fixed \(w\) with \(e(w)<1\) belongs to all sufficiently large truncations along this same subsequence.
Applying the resulting bound to \(w/(e(w)+\varepsilon)\) and letting \(\varepsilon\) decrease to zero proves (2), even at a zero infimum.

### Derivatives, repetitions and descent

To check the rank bound, put \(z\) on the axes in \(A\), let \(\phi(z)=(B(z),Tz)\) and write \(d_i(z)=(\sum_{a\in A}B_{ia}z_a,Te_i)\).
For distinct \(i,j\) outside \(A\cup J\), the coefficient of \(uv\) in \(Q(\phi(z+u e_i+v e_j))\) is
\[
  \partial_{B_{ij}} Q(\phi(z))+D^2 Q(\phi(z))[d_i(z),d_j(z)] .
\]
Taking the \(z_A\) coefficient gives exactly the claimed multiplicity and one bilinear table on features of length \(l+h|A|\).
Its negative extends to the excluded rows and columns by zero, and its diagonal can be filled from the same bilinear form.
Thus \(e(w_A)\le\zeta\) with the stated \(s,L\).
The conclusion of (2) holds outside \(I\) irrespective of the deletion used to bound \(e(w_A)\).
This restores every square-free coefficient on the original restriction, even when a direction \(R_{ij}\) uses indices in \(A\).

Iteration lowers the weight by two each time.
Diagonal corrections cannot contribute to square-free monomials, and each factor of \(R(y)\) in (3) places its vector coefficient inside an already controlled derivative.
There is no loss proportional to the sizes of these vectors.
For degree \(a>0\) the coefficient on distinct columns is \(a!\) times the symmetric polar form there.
Expanding the surviving columns in separate disjoint bases bounds that form on repeated tuples as well.
An empty basis forces all surviving columns to vanish, and constants are directly covered.
The reverse Taylor expansion now uses these full coefficient bounds for all the derivatives.
Only bounded counts of summands depending on \(m\) and the fixed parameters enter these estimates.

The order-\(d\) Boolean differences isolate the top square-free terms because every contributing monomial must contain all \(d\) selected axes.
Subtracting \(Q(b+a,t)\) cancels weight \(d\), and every term involving the new variable \(a\) has smaller weight.
The new linear data \((T,D_H)\) work on all surviving corners.
On \(\ker D_H\) the subtracted term contributes zero to the linear derivative, including at \(d=2\).
At \(d=1\) a single difference bounds each surviving linear coefficient by twice the corner bound, costing at most \(2\sqrt m\) in the Euclidean norm estimate.
With \(b=b(h,l,k,d)\) the deletion budget in the proof, the recursion is \(M_d(h,l,k)=b+M_{d-1}(h,l+h,k+b)\) with \(M_1=0\).
All bases depend only on the data available before \(P\).
The diagonal maps at every stage use the original \(B\) and predetermined parameters, giving at most \((d-1)h\) Borel forms before either \(T\) or \(J\) is chosen.

### Two groups of variables

For deleted block size \(n\), the matrices \(\pi,u\) are \(r\) by \(n\) and \(\iota,v\) are \(n\) by \(r\).
Each of the eight response lists therefore contributes \(r^2\) scalar forms.
The square-free corner coefficients of \(S_t\) determine \(B_t\) and the \(p+1\) matrix coefficient maps of \(C_t\) by finite differences.
This gives \(l=(p+9)r^2\) and at most \((p+2a_0)r^2\) forms in \(\Gamma_t\) for weight \(2a_0\).
Only the latter list must be chosen from \(S_t\) alone.

Multiplying \(D_t-D_s\) by the two inverses in either order gives \(D_s^{-1}-D_t^{-1}\).
Taking the row variation in the first factorization and the column variation in the second gives (5).
Keeping the quadratic difference unreduced preserves this linear term while matching \(S_s\) at the corners.
At \(y=0\) the matrix argument is \(S_s^0(x)\), so on \(\ker\Gamma_t\) the derivative is the negative trace pairing of \(A(x)\) with (5).
The same \(T\) permits one common set of deleted coordinates for every \(x\) and every test.
After that deletion the right inverse supplies test directions independent of \(x\).
For any such direction the terms containing \(F_s^0,G_s^0\) vanish in the quotient by \(\mathcal W_s\) because the entries of \(A\) have degree at most \(2a_0-2\).
The remaining traces pair \(U_s^0 A\) with \(G_t^+\) and \(A V_s^0\) with \(F_t^+\).
Prescribing \(E_{ij}\) in one slot and zero in the other extracts the \(ji\) entry at cost at most \(K\).

When both full pencils have transpose sign \(\tau\), the signs on the border and the inverse cancel to give \(g_a=f_a^{\mathsf T}\).
The stated insertion and variation assumptions give the response symmetries.
Under the response symmetries and the separate gradient hypothesis, \((U_s^0 A)^{\mathsf T}=A V_s^0\), so the remaining traces add to twice the second trace.
The one-slot test suffices for both estimates.
For each allowed deletion \(D\) the dimension \(m-|D|-\operatorname{rank}(\Gamma_t|_{D^c})\) must be at least \(2r^2\) in the joint case or \(r^2\) in the signed case.
The claim assumes the corresponding quantitative surjections and makes no assertion of their availability on a random cube.

### Sources and limits

The fixed references supply the stated conventions, interpolation precedent and elementary identities.
I checked the required interfaces directly and found no unresolved source dependency or attribution issue.
The earlier probabilistic comparison results are unused here.
This deterministic implication leaves the planar convergence question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_F0570_v1.md#statement) | All quantifiers, Borel dependence, deletion budget and linear bound in (1). |
| [Finding](#finding) | [Cofactor application](../../claims/Yin_C_F0570_v1.md#response) | Both statements and proofs of (4), including dimensions, (5), the quotient and the sign conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0570_v1.md#argument) | Whole argument beginning with the simultaneous interpolation, including (2) and the Borel limit. |
| [Finding](#finding) | [Highest weight](../../claims/Yin_C_F0570_v1.md#homogeneous) | Rank test, iterated derivatives, both Taylor expansions and repeated columns. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_F0570_v1.md#lower) | Boolean differences, weighted induction and choices common to all polynomials. |
| [Finding](#finding) | [Pairing interpolation](../../claims/Yin_C_F0565_v1.md#argument) | Precedent for disjoint interpolation only. |
| [Finding](#finding) | [Disjoint bases](../../claims/Yin_C_F0565_v1.md#extension) | Homogeneous polarization and repeated arguments checked directly. |
| [Finding](#finding) | [Central cube](../../claims/Yin_C_F0564_v1.md#statement) | Affine borders, deleted blocks and dimensions of responses. |
| [Finding](#finding) | [Inverse difference](../../claims/Yin_C_F0564_v1.md#ordered) | Ordinary inverse identity and its use with two separate border arguments. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the motivating question only. |
