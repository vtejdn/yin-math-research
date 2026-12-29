---
author: Yin
---

# Extreme ranks on star polynomials and the free group algebra

## Finding

At 2026-12-29T18:14 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A2403_v1.md#statement) and [argument](../../claims/Yin_C_A2403_v1.md#argument) of C2403 v1.
I worked in an isolated agent context outside proof development.
I received the fixed Claim, Task scope, mathematical inputs and applicable instructions without prior verdicts on C2403, development discussions or author defenses.
I formed my findings before consulting the reviews of the inputs.
The working copies of C2403, C2402 and C2400 had Git blob identifiers `400e09a0bd4a5b2fa73a6d7502df650d81f2320b`, `d2b8eb009602750e38a9f5cbb7d723aa0ab31ed0` and `38a2cfd028f36b28b2ddadd4cbed22cd1e68604c` respectively.
The contract and other direct Claim inputs match commit `b6ac50434cfc3e08bc58926f0ba6396efabd246f`.

**The proof establishes all three assertions on both rings and the pencil bound.**
The estimates \(n+2\) and \(q+2\) are sufficient.
This finding concerns the passage from factorial traces to ranks in these examples within [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract).
It leaves optimality of the bounds and completion of the Task outside its scope.

### The two ranks at infinity

At \(\delta_\infty\) the two polynomial variables come from \(D_1,D_2\) by the invertible complex linear change to \((D_1\pm\mathrm i D_2)/(4\sqrt2)\) in C2402.
The Laurent coefficient algebra is a unital star subalgebra in the Haar model.
After clearing powers of \(u\), diagonalization over \(\mathbb C[u]\) bounds every coefficient rank by the rank over \(\mathbb C(u)\).
The Haar model attains it since each nonzero polynomial has only finitely many zeros.
C977 gives greatest rank with this restriction and gives greatest rank on the polynomial factor separately.
Every competitor on \(R\) is bounded by the greatest extension of its own two restrictions.
By C982 the bound can only increase on replacing the two restrictions by these greatest ones, since elimination fixes the scalar rank throughout.
C977 now bounds the result by \(g\) and gives integrality from the coefficient rank.
Reduced words distinguish all monomials under the bare ring embedding \(x\mapsto v,\ y\mapsto w\), so the faithful regular representation of the free group supplies the needed lower bound on nonzero elements.

The localization argument of C2398 iterates because an extension preserves the ranks of the remaining pivots.
Eliminating a common triangular denominator subtracts its size at each rank.
This preserves order and convex combinations, and rank one at each pivot survives in every component of a proper convex decomposition.
Uniqueness therefore transfers extremality in both directions.
The two signs in \(1\pm\mathrm i\eta(v)\) give \(2v/(1+v)\) and \(2/(1+v)\) respectively, with the same calculation at \(w\).
These identities and \(1+\gamma(a)=2(1-\mathrm i a)^{-1}\) give inverse changes of generators in the two localizations.
C977 gives greatest rank for the free group trace, whose Haar generators make \(1+v,1+w\) full.
Transporting it to \(R\), comparing with \(g\) there and transporting back gives equality on \(H\).

For the actual trace models both selfadjoint parts have norm at most \(1/2\).
The inverses of \(1\pm\mathrm i a\) and their counterparts for \(c\) admit uniformly convergent geometric series there.
This gives weak star continuity on group words and then on the universal algebra by density.
The bounded inverse formulas recover \(T\), so both triples generate the same tracial factor and the central vector argument of C2402 gives extremality.
Already \(\operatorname{Re}Y=(1-a^2)/(1+a^2)\ge 3/5\) in these models, distinguishing their traces from the group trace.

### The common trial and the two types of dimension loss

The point mass laws of C2402 permit the computation at \(X_j\).
At finite \(j\) the coordinate laws are product Haar, so the polynomial null set and slot assumptions of C2400 hold, including for Laurent coefficients.
This gives integer ranks and rational trials.
Each loop in (4) adds \(2l\) invertible pivots with diagonal blocks \(I_l,s_b I_l\).
Since \(U s_b=s_b V_b\) in the model, the term carrying \(s_b\) uses the \(u\) end and the other term uses the \(v_b\) end.
Both occurrences have independently varying input vectors in the image sum.
Filling the leaf costs at most the dimension gained.
Joins of trials give sums of images and meets give subspaces of the intersections, hence maximizers are closed under sums.
The bounded integer dimensions ensure a maximizer of largest total input dimension, which therefore contains every maximizer.
Permuting loops and their independent variables fixes this family.

For the common trial \(V\), projection onto the constraint rows contributes \(j(\dim A+\dim B)+l-\dim Y_j\) dimensions.
On the kernel of this projection the free horizontal and vertical choices contribute \(Z_j\), and lifting \(z\in Y_j\) leaves \(P_jz\) modulo that space.
Subtracting both contributions from \(l+j\dim V\) gives (5).
For \(e>0\), identifying all \(v_b\) with \(v\) preserves the univariate bases and cannot increase the concatenation rank by the minor test.
The relation \(V\) induces an isomorphism \(A/A_0\to B/B_0\), so lifting this map and its inverse along complements gives \(G,F\) of rank \(e\).
After identification \(P_j-P=j(Q_0F(u)+D_0G(v))\) has rank at most \(2e\).
Discarding \(Z_j\) bounds the specialized defect by the perturbed nullity minus \(je\), hence by \(n-(j-2)e\le0\) for \(j\ge n+2\).

For \(e=0\) write \(f_m=\dim K-\dim Z\) with \(K=Y\cap P^{-1}Z\).
Restricting to \(Y_a'\) loses \(\dim K-\dim(K\cap Y_a')\), then adding \(Z_a'\) loses its image dimension modulo \(PY_a'+Z\).
Both losses vanish at equality, also for the fresh argument \(b\) by symmetry.
The double restriction still retains \(K\).
In \(Y/K\) the images of \(L_a,L_b\) modulo \(E_a\cap E_b\) intersect trivially because each lies in the corresponding \(E\).
Interchanging \(a,b\) gives equal image dimensions, so a positive next loss is at least two.

With two successive equalities, expanding defining rows in the fresh variable gives \(K\subseteq\operatorname{span} A_{\rm c}\).
For \(z\in D_0B(a)\), the first equality gives \(z=Py+z_0\) with \(y\in Y_a'\), \(z_0\in Z\).
Thus \(y\) lies in the new kernel modulo \(Z+Z_a'\), which the second equality puts in \(A(b)\).
That kernel is defined before adjoining \(b\), so the same coefficient argument puts it in the span of \(A_{\rm c}\).
Now \(Y'=B(u)\cap\operatorname{span} A_{\rm c}\) is defined over \(\mathbb C(u)\).
Expanding polynomial columns in \(a\) gives \(D_0B_{\rm s}\subseteq PY'+Z\).
Restricting to \(Y'\) preserves \(K\), and enlarging to \(Z'\) adds no output modulo \(PY'+Z\).
Consequently \(f_m>0\) would give a subspace \(Y'\cap P^{-1}Z'\) of dimension greater than \(\dim Z'\) over \(\mathbb C(u)\).
Elimination preserves these dimensions over the division stalk.
The constant right spans of \(A_{\rm c},B_{\rm s}\) contain this subspace after extension and are stable under left multiplication by the letters.
Since \(\lambda\ne0\), all three terms of (3) map it into the right span of \(Z'\), contradicting fullness.
Thus if \(f_j>0\), each zero loss except possibly the last pairs with a distinct next loss of at least two.
The total loss is at least \(j-1\), impossible already at \(j\ge n+1\) since \(f_0\le n\).

### Uniformity on matrices

For a full square of size \(h\) the auxiliary block stays invertible at \(x=y=0\), since the chart denominators there are one.
Its size is the increase in matrix size, giving constant term nullity at most \(h\) regardless of word lengths.
This proves point mass agreement on both rings by the pencil bound.
Over the division stalk independent columns and then rows give the required full submatrix at any positive rank \(h\le q\).
Greatestness supplies the reverse bound and covers rank zero.
For mixtures the inequality of C2402 on a common border subtracts the same pivot size on both sides.
The point mass comparison has already been made on the original group matrix, so no cutoff on the larger border is needed here.
Taking \(q\ge1\) includes every scalar, proving faithfulness on the asserted tails.

### The outer loop and rational descent

Eliminating \(b,h\) by \(b=x^{-1}ux,\ h=yx\) recovers the presentation with \(x\) inverted.
C2402 gives full \(X_j\), hence full \(X,T\) and affiliated inverses.
Commutation of \(U,W\) and unitarity of \(W\) put \(b,h\) in the product vertex with exactly the displayed values.
The unstarred marginal and uniqueness at \(x^{-1}\) give the domination of C2398 on \(u,b\) at each index, hence for \(\sigma\).
Every matrix reduces to the stated pencil with unit pivots.
Right multiplication by \(X^{-1}\) gives coefficients \(A,DX^{-1}\) for the \(W\)-loop.
C981 allows these affiliated coefficients, and its summed range trace is the weighted sum of the coordinate ranks with a single diagonal edge projection.
This proves (7).

The sign \(-M_1\) in (9) gives the plus sign in (8) on eliminating \(L\).
The two preliminary equations introduce identity pivots and isolate the two independent column blocks with range \(V(U)\).
In the subsequent incidence reduction a reverse crossing imposes \(s_b r=z\), with unit pivot \(s_b\) as in C983.
Every rank shift is independent of \(V\).
At infinity the two tree crossings for a multiplication give identity pivots.
Fixing the complex trial on that edge leaves the semicircular vertex cost constant in \(V\).
The other joins now have fixed rational columns and separate images of trials, with repeated \(U\) using a single slot.
For finite support the negated objective therefore fits C2400 with nonnegative image weights \(\mu_j\).
Taking the remaining infimum over the scalar trial preserves equality.
The infimum in (7), whether over measurable or rational trials, changes by at most \(p\sum_j|\mu_j-\nu_j|\), since the optimized coordinate costs lie in \([0,p]\).
This justifies finite support approximation even with unbounded numbers of inner loops.

Cleared polynomial basis columns and \(F\) have the same affiliated image by pointwise elimination.
Moving \(X_j^{-1}\) through these columns conjugates \(U\) to \(b\) and leaves an invertible right factor of size \(s\).
Thus (10) is exactly C2398 (4), including \(s=0\).
Its greatest extension is extreme among all normalized ranks by the domination just checked.
The localization comparisons give the assertion on both original rings.

After substitution of the basis columns, (9) has \(\ell+p\) rows for every degree and width.
Thus (2) makes each cost constant from \(\ell+p+2\) through infinity, with zero rows immediate.
The integers \(0\le s\le d\) and \(0\le L_j\le p\) give finitely many affine functions after eliminating the tail mass.
Their minimum is continuous since each finite index is clopen.
The Hankel increments recover all tails, also on \(H\) by common borders, and equal traces force equal ranks by the spectral measures of bounded Gram matrices.
Compactness gives both embeddings and the compact restricted families.
A nontrivial tail probability forces a nonintegral Hankel rank, while every point mass gives integer ranks, exactly the division criterion.

### Source scope

I checked the cited Claim arguments and the applicable coverage in [R935](Yin_R_A0935_v1.md#finding), [R939](Yin_R_A0939_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding), [R2366](Yin_R_A2366_v1.md#finding), [R2370](Yin_R_A2370_v1.md#finding) and [R2372](Yin_R_A2372_v1.md#finding).
The localization and division conventions agree with [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) and [C844](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts).
I found no unresolved source use and relied on the earlier source inspections at their recorded depths without reauditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2403 statement](../../claims/Yin_C_A2403_v1.md#statement) | Both rings, all three family assertions, all rectangular matrices in (2) and the separate nullity bound for (3). |
| [Finding](#finding) | [C2403 argument](../../claims/Yin_C_A2403_v1.md#argument) | Whole proof through (1)–(10), including both types of trials, passage to arbitrary matrices, the outer extension, rational descent and uniformity. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Tracial specialization and comparison of rank tests on the two indicated rings only. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank and integrality with Laurent or scalar coefficients for free semicircular or Haar letters. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Affiliated incidence ranks, separate loop images, scalar tree and common outer projection. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Greatest coproduct rank and monotonicity at fixed scalar rank. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Orientation, elimination with unit pivots and full identity leaf. |
| [Finding](#finding) | [C2398](../../claims/Yin_C_A2398_v1.md#decision-reviewed-unbounded-matrix-tests) | Inversion, division stalks, dominance at the two letters, polynomial edge formula and unrestricted extremality. |
| [Finding](#finding) | [C2400](../../claims/Yin_C_A2400_v1.md#decision-reviewed-rational-optimizers) | Repeated slots and common choices for finitely many costs, rational graph ranks on Haar coordinates. |
| [Finding](#finding) | [C2402](../../claims/Yin_C_A2402_v1.md#decision-reviewed-factorial-realization) | Factorial trace models, continuity, full letters, marginal and Hankel ranks, point mass laws and inequality (2) on star matrices. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Existence of a full matrix realization and triangular denominators as used by C2398. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) | Border computation and correspondence of integral ranks with division rings. |
