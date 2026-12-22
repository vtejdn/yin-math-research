---
author: Yin
---

# Singular tails after subtracting slices from a diagonal

## Finding

At 2026-12-22T20:27 UTC I completed an independent initial review for Yin of the entire [statement](../../claims/Yin_C_A1308_v1.md#statement) and [argument](../../claims/Yin_C_A1308_v1.md#argument) in the revision registered by the [initial decision](../../claims/Yin_C_A1308_v1.md#decision-initial) at 2026-12-22T20:23 UTC.
I worked as a separate agent with no role in developing the proof.
I read the claim first, then the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the cited inputs at their uses.
I received no development discussion, author defense or prior finding on this claim.

**Mathematical finding.**
The argument establishes (2) and (3), the stated transfers under tightness, and the fixed matrix and inverse assertions.
In particular the coefficient of \(J_R(Y)\) in (3) is one.
This finding concerns subtraction of slices as in (1).
It supplies no decomposition of a general inverse into such terms and makes no Task completion assessment.

### Inputs and scope of source verification

I checked [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and its [C169 v1 observation](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors).
On each right coset the restricted left regular action is a copy of the subgroup action, with the identity vector in the subgroup copy.
This gives the trace and spectral data claimed for the diagonal, the selected copies and the coordinate products, including affiliated operators by direct sums of their polar and spectral data.
No index or countability restriction enters.

I checked the [AP18 source record](../literature/AP18/readme.md#central-spectral-variables) against the undated author draft, [§2.2, pp. 31–34](../../literature/pdf/AP18.pdf#page=37) and [§7.2, pp. 102–105](../../literature/pdf/AP18.pdf#page=108).
I accept Propositions 2.2.1, 2.2.4, 7.2.1 and 7.2.3, Lemma 7.2.7 and Theorem 7.2.8 at the level of their statements and applicability, without a new audit of their proofs.
The group algebras and finite amplifications admit faithful normal tracial states, with rectangular operators realized in corners.
Rescaling traces preserves projection comparisons, and equal traces for the two supports use the same scaling on both corners.
The affiliated algebra permits the closed sums and products used here.
In particular compression of a positive square by \(E\) gives \((TE)^*(TE)\) for the square \(T^*T\), so the comparisons below require no common everywhere-defined domain.
Intersecting a projection of bounded restriction with the strictly higher spectral cut gives zero, and the trace inequality for joins bounds the trace of that cut by the discarded trace.

I checked [C581 v1 (9)](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) and its [two restrictions in (10)](../../claims/Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace) against their local derivation for rectangular columns below.
The rank definition and [Tao16, Lemma 1](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/) in the original post concern separation of one variable on a finite set and the rank of a diagonal tensor.
This verifies the attribution only.
I find no unresolved source use in the proof and make no novelty assessment.

### The two counts

For fixed complementary indices the sum of slice columns at \(i\) is the matrix of first factors multiplied on the right by a column of complementary factors.
Thus \(1-D_i\) annihilates this sum.
Polar decomposition bounds the trace of \(D_i\) before extension by \(r_i\), and the extensions commute on disjoint factors.
The diagonal meets any one full coordinate group trivially since \(h\ge2\).
Distinct choices of copies likewise give diagonals meeting only at the identity.
Only the identity Fourier coefficient contributes to each scalar product trace in (6) and (7), with no commutation assumption.
Averaging the diagonal entries of the range projections thus costs at most \(r/m\).
The same intersections persist when each of at least two fixed disjoint blocks is copied as a whole.

At the selected position the part of \(L_p\) with compression below \(1/2\) costs at most \(2r\tau(L_p)/m\).
The right support of this discarded projection times \(X_p\) has at most that trace.
Removing it from the right cut by intersection leaves trace at least \(F_x(s)/2\) and a compressed square at least \(s^2/2\) times the remaining projection, proving (8).
For the other positions, \(JS=S\) and \(\tau(J)\le\tau(S)\) bound the squared error by the sum of the off-diagonal traces.
Using \(2S+(S-J)^2-J=S^2\) and \(\tau(K-J)\le\tau(B)\) gives (9).
The two restrictions cost at most \(At\) with \(A=M+\sqrt M\), since on \(1-K\) the projected column costs \(\sqrt M\,t\) and the other \(M-1\) terms cost at most \(t\) each.
The cut inverse of norm at most \(1/(4At)\) gives both quarter bounds.
The two errors in \(R'-KP_pR'\) have right support under \(R'\), so their combined \(L^2\) norm is at most \(\sqrt{\tau(R')}/2\).
Consequently \(F_x(8At)\le 2\tau(R')\le8\tau(P_pK)\), as needed for (2).

For the whole array the discarded trace in the source is at most \(2Mra/m+M F_Y(t)\), by the support bound on \(D\mathbf X\) and the common right cut for the entries of \(\mathbf Y\).
On \(E\), \(P\mathbf X E=(P-D)\mathbf X E\), and the two bounded columns in \(QP\mathbf X E\) each cost at most \(\sqrt M\,t\).
The lower bound on \(Q(P-D)\) gives (10), hence \(ESE\le E/4\) for the sum at the new threshold.
Write \(\delta=\tau(S)-\tau(J)\ge0\) and \(V=\tau((S-J)^2)\).
The loss from \(Ma'\) to the trace strictly above \(1/4\) is at most
\[
  \delta+16V/9\le 2(\delta+V)
    =2\big(\tau(S^2)-\tau(S)\big)\le 2M^2(a')^2.
\]
This includes an atom at \(1/4\) in the loss and excludes the kernel through \(J\).
Dividing by \(M\) proves (11) since \(a'\le a\).

### Integration, uniformity and matrices

For \(0<a\le1\) the ceiling in (12) is at most \(2a^{-\beta}\), with \(2-h\beta=1+\beta\).
For \(a=0\) no shifted tail contributes.
At level \(0<q<1\), every crossing in the proof lies within \(\log C+(h\beta/2)\log(1/q)\) of the upper endpoint of \(\{g>q\}\).
This interval is bounded for each test since the spectral tail tends to zero, and an empty interval gives no crossing.
Intersecting with \([0,R]\) only shortens the length, even when the shifted argument exceeds \(R\).
Integration of the nonnegative crossing indicators, with \(\int_0^1\log(1/q)\,dq=1\), proves the claimed loss including jumps and \(R=0\).
Tightness makes \(g^\beta\le\eta\) beyond one uniform cutoff, so division by a diverging \(J_R(x)\) and then \(\eta\downarrow0\) give (4).
The scalar example \(x=jI,\ Y=0\) with one slice and \(R=\log j\) verifies the limitation.

For each exponent \(a>0\) the grid weights in the claim are comparable to successive increments of \(t^a\) and \((\log t)^a\) at \(t=C^k\), respectively.
The adjacent ratios and their reciprocals are bounded, including for \(0<a<1\).
Monotonicity sandwiches each integral of excess between the two corresponding sums with indices shifted by one.
Tightness makes the weighted recursion contract by \(1/2\) after a uniform index.
The geometric convolution preserves bounded sums and suprema, and its tail from inputs before half the tail index is exponentially small times the bounded total input.
Later inputs contribute at most a constant times their tail sum.
This verifies uniform integrability by the excess criterion and the power tail bound by monotonicity between grid points.

With normalized matrix trace, \(n^2r\) first factors suffice, and tensoring the projections by \(I_n\) preserves the scalar factorization in (6) entrywise on the diagonal.
In (7) the two positive matrices of entrywise traces have normalized traces equal to the corresponding cut traces.
Bounding one by \(n\) times its normalized trace times \(I_n\) therefore multiplies only the pairwise error by \(n\).
Restoring the sum trace multiplies both logarithmic integrals by \(n\) and the normalized error integral by \(n^{-\beta}\) relative to the sum-trace error integral.
The leading coefficient is unchanged, and fixed rescaling also preserves tightness and the moment criteria.
The reciprocal on the support takes values above \(t\) exactly on \((0,1/t)\), excluding both zero and the endpoint.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1308_v1.md#statement) | Equations (1)–(4), all uniform and individual transfers, fixed matrix sizes and the support inverse. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1308_v1.md#argument) | Whole argument including affiliated inclusions, range projections, both counts, variable shift, weighted sums, trace normalization and source uses. |
