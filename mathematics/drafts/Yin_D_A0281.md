---
author: Yin
---

# DoS on reading one smooth coefficient on shrinking subsets of a torus

On 31 December 2026 UTC a strategy delegate for Yin tested a possible transfer for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
This is an unreviewed conditional test.
It has no known successful realization here.

## A sufficient target

Use the single coefficient \(D=dF/F'\) on \(L=\mathbb Z^6\) in [C2622 (5)](../claims/Yin_C_A2622_v1.md#operations-on-the-lamps).
Let \(\iota\) invert the first lamp and fix the other five.
The function \(U=D-D^\iota\) vanishes on \(B_0=\{x<y\}\) and is nonzero almost everywhere on \(B_1=\{x>y\}\), where \(x,y\) are the cosines of the first two angles.
Indeed [C2621 (2)](../claims/Yin_C_A2621_v1.md#statement) gives \(U=(da/F')\mathbf1_{B_1}\) with \(\log|da/F'|\) integrable.
Use Haar probability \(\mu\) and denote multiplication by an indicator on this torus by \(P_E\).

Can one find torsion-free overgroups \(H_j\) of \(L\) and integral matrices
\[
  W_j=\begin{pmatrix}a_j&c_j\\ b_j&K_j\end{pmatrix},\qquad
  R_j=a_j-c_j K_j^{-1}b_j,
\]
of one fixed order \(1+r\) and bounded total absolute coefficient sum, with \(K_j\) invertible in affiliated matrices, such that for \(T_j\to\infty\)
\[
 \|(R_j-D)P_{E_j}\|\le e^{-T_j},\qquad
 \iota E_j=E_j,\qquad
 T_j\eta_j\longrightarrow\infty,\qquad
 \eta_j=\min_{i=0,1}\mu(E_j\cap B_i)?
 \tag{1}
\]
The norm is that of the bounded extension of the indicated affiliated product.
Only the two observed portions matter.
The ambient groups need carry neither the clock of C2622 nor an action implementing the reflection.

Unlike the joint moment test of [C2677](../claims/Yin_C_A2677_v1.md#statement), (1) requires no approximation of a tuple or a full law.
Unlike the growing orders of [C2658 (3)](../claims/Yin_C_A2658_v1.md#size-of-the-loss), the order in (1) must stay fixed.
The test moves the issue to the accuracy on sets of traces that may tend to zero.
It is sufficient for a negative answer to the uniform question, with no claimed converse.

## Why the transfer would work

Adjoin a stable letter \(t\) to \(H_j\) conjugating \(L\) by \(\iota\).
The HNN normal form embeds \(H_j\) and keeps the group torsion-free since every finite order element is conjugate into the base.
Omit \(j\) and denote conjugation by \(t\) by a prime.
The integral square
\[
 M=\begin{pmatrix}
 a-a' & c & -c'\\ b&K&0\\ b'&0&K'
 \end{pmatrix}
\]
has Schur complement \(Z=R-R'\) and \(\|(Z-U)P_E\|\le2e^{-T}\).
In particular \(Z\) is nonzero for all large \(j\).
Otherwise \(|U|\le 2e^{-T}\) almost everywhere on \(E\cap B_1\), of measure at least \(\eta\), contradicting integrability of \(\log|da/F'|\) and \(T\eta\to\infty\).

Affiliated elimination gives \(0\le\nu(M)=\nu(Z)<1\) in the summed regular trace.
A strictly positive value violates integer ranks, giving an individual torsion-free divergence by [C1114](../claims/Yin_C_A1114_v1.md#statement).
In the other case lift \(P=P_{E\cap B_0}\) by the affiliated column \((P,-K^{-1}bP,-(K')^{-1}b'P)^{\mathsf T}\).
Its first entry gives right support \(P\), its closed image has dimension at least \(\eta\), and on this image \(M\) has norm at most \(2e^{-T}\), by the graph argument of [C448 (5)](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Thus
\[
 \mathcal P(M)\le (1+2r)\log C-\eta(T-\log 2)
\]
for a common norm bound \(C\ge1\).
The kernel is omitted throughout.
By passing to a subsequence one gets a single integral word template and constant collected coefficient sum, since the budgets are bounded integers.
The uniform failure also holds on the fixed group \(V_0\) by [C2590 (2)](../claims/Yin_C_A2590_v1.md#consequences-for-the-logarithm).
This argument alone in the injective case gives no individual divergence.
If \(\inf_j\eta_j>0\), it would force a rank jump at a convergent subsequence of the marked groups, by convergence of moments and the mass accumulating at zero.
This extra obstruction need not follow for shrinking sets.

## One short exclusion and the remaining test

Suppose \(w=(u,v)\ne0\) is a group polynomial row with \(uc+vK=0\).
Then \(u\ne0\) by invertibility and \(uR=ua+vb=:h\).
If \(w\) has at most \(m\) terms, then \(u,h\) have a bounded number of terms.
Normalize \(\|u\|_2^2+\|h\|_2^2=1\) using coefficient norms.
For representatives \(g\) of the cosets \(gL\) write \(u=\sum g u_g\) and \(h=\sum g h_g\).
By (1) and orthogonality,
\[
 \sum_g\int_E|u_gD-h_g|^2\,d\mu
   =\|(uD-h)P_E\|_2^2\le m e^{-2T}\mu(E).
 \tag{2}
\]
Here \(\|u\|\le\sqrt m\).
If within each coset the frequencies of \(u_g,h_g\) lie in a translate of a common fixed finite box, this is impossible.
Indeed one pair has coefficient norm bounded below.
After translation and normalization, [C2622](../claims/Yin_C_A2622_v1.md#individual-polynomial-tests) gives no flat point for any such linear combination.
Compactness of the coefficient sphere times the torus gives finitely many neighborhoods with a directional derivative of a real or imaginary part bounded away from zero, allowing order zero.
The one-dimensional divided difference estimate on lines in those neighborhoods gives a common power bound on sublevel measure.
Equation (2) puts at least half of \(E\) below a constant times \(e^{-T}\), contradicting (1).

A bounded row \(w\) in term count already exists if the union \(S\) of the supports of \(c,K\) admits a nonempty finite set \(F_0\subset H_j\) of bounded cardinality with \(r|F_0S|<(r+1)|F_0|\).
Use all \(r+1\) row components supported in \(F_0\) and count equations on \(F_0S\).
One can take \(F_0\) in the coset space \(L\backslash H_j\) instead, using representatives with coefficients on the left in \(\mathbb C L\).
Solve over its fraction field and clear denominators by maximal minors, which still give bounded term count at bounded sizes.
This count alone does not bound the frequency box.

The next discriminating question is whether for every fixed \(m\) there is \(C_m<\infty\) such that
\[
 \sup_{s\ge1}\ s\,\mu\{|pD-q|\le e^{-s}\}\le C_m
\]
for all Laurent pairs of combined coefficient norm one with at most \(m\) terms, allowing arbitrary moving frequencies.
A positive answer rules out all bounded term counts for \(w\) in (1) by (2), even on expanding ambient groups if a sparse row is available.
A failure would locate the frequencies and shrinking sets to test for actual integral realizability.
The compactness argument for a fixed box gives no such estimate by itself.
Even a positive answer would leave genuinely coupled pivots.
For example \(c=1-a_0,\ K=2-b_0\) on \(L\times F(a_0,b_0)\) admit no such nonzero row of any finite support.
The pivot is invertible by a geometric series and a finite dependence would give weighted edges on a finite subforest of the free Cayley tree with nonzero contribution at a leaf.
No success of (1) follows from this absence.
