---
author: Yin
---

# Locating the outputs of a finite system on independent right translates

A delegated researcher for Yin on 30 December 2026 UTC developed the section and the output count under integer ranks for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I use minors with entries commuting across columns to remove the rank hypothesis and keep track of the ordinary coefficient spaces.

## Statement

For the realization below the logarithmic comparison (2) holds if the full matrix is injective.
For bounded trial columns with some infinite Fourier support but finitely supported outputs, (3) bounds the number of possible centers of the output supports.
More precisely, one can select independent scalar coefficient vectors in (4), one for each center.
For an injective array of trial columns, (6) bounds the number with small output diameter.
There is no bound assumed on the number of repetitions of a word or on closed walks within the original patch.

This excludes keeping the single outputs of [C1222](Yin_C_A1222_v1.md#connecting-successive-outputs) at fixed order before its triangle and Gram operations.
For the [divisibility test of C2006](Yin_C_A2006_v1.md#statement) almost all the actual output supports in this realization have to attain at least logarithmic diameter in the number of trial columns.
This leaves open the transfer with widely separated outputs.

## Argument

### The full section

Let \(P,H\) be torsion-free discrete groups.
Use a fixed list of integral \(k\)-square matrices \(A_i\), \(1\le i\le d\), and elements \(s_i\in P\).
In the bipartite graph over \(P\) give the edge \(x\to s_i x\) a label \(a_i(x)\in H\), retaining parallel edges and using a separate copy of the sites on the output side.
Use \(k,d\ge1\) and a nonempty finite set \(F\) of inputs, all their edges and the set \(R\) of all reached outputs.
Assume that for every \(u\ne e\) all closed walks in the corresponding graph on \(Fu\) have identity transport.
Products act on the left with inverses on reversed edges.
Let \(M\) be the matrix on \(F\) with terms \(A_i a_i(x)\) from \(x\) to \(s_i x\).

Write \(K=H^P\) for the unrestricted direct product, \(H_x\) for its coordinate subgroup at \(x\), and \(G=K\rtimes P\) with \((p f p^{-1})(u)=f(p^{-1}u)\).
The group \(G\) is torsion-free by projection to \(P\) and then to the coordinates of \(K\).
Put \(t_i=s_i a_i\in G\) using the whole function \(a_i\), and \(Y=\sum_i A_i t_i\).
For \(x\in F,\ y\in R\) there are representatives \(w_x=x b_x,\ z_y=y c_y\) with \(b_x,c_y\in K\) such that
\[
             t_i w_x=z_{s_i x}\,a_i(x)_e .                         \tag{1}
\]
Indeed \(x^{-1}a_i x\) has value \(a_i(xu)\) at \(u\).
At every \(u\ne e\) take the vertex transports from a root in each component to get \(a_i(xu)b_x(u)=c_{s_i x}(u)\), well defined by the closed walks.
At \(e\) take all vertex values to be the identity.
The subscript on the right of (1) embeds \(H\) at \(e\).

Use left convolution, regular traces summed on matrix diagonals and the logarithmic integral omitting zero.
Assume from now on that \(Y\) is injective.
Under (1), \(M\) extended to \(K\) is its restriction to all input cosets \(xK\) for \(x\in F\), with no output deleted.
Consequently \(M\) is injective and
\[
               \mathcal P_G(Y)\le |F|^{-1}\mathcal P_H(M).           \tag{2}
\]
Apply [C1477 (1)](Yin_C_A1477_v1.md#two-finite-bounds) to \(Y^*\) with row cosets \(Kx^{-1}\) and mass \(k|F|\).
In the notation of [C1474 (1)](Yin_C_A1474_v1.md#a-whole-row-section), take \(w_x^{-1}\) on the rows and \(z_y^{-1}\) on the reached columns.
Indeed \(w_x^{-1}t_i^{-1}z_{s_ix}=a_i(x)_e^{-1}\), giving the adjoint of the section.
Independent choices of representatives on the two sides just multiply rows and columns by group elements of \(K\), preserving the singular law.
The section has rank \(k|F|\) by injectivity of \(M\), so the correction vanishes.
The extra identity displacement can only add zero columns, and replacing \(K\) by \(H_e\) preserves the singular law by right cosets.
Without injectivity the prescribed upper mass can discard precisely the large loss, as in [C1478](Yin_C_A1478_v1.md#statement).

### An obstruction from independent group coordinates

Take finitely many bounded columns \(v_j\) over the group von Neumann algebra of \(H\) on the inputs of \(M\).
Require each \(v_j\) to have at least one entry outside \(\mathbb C H\) and require \(e_j=Mv_j\) to have all entries in \(\mathbb C H\).
Here \(e_j\) denotes an output column, with no restriction on its coefficients or the number of its occupied rows.
Write \(S_j\subset R\) for its nonempty set of occupied sites.
Measure distances in edges of the graph on \(F,R\), using infinite distance between components.
For every integer \(r\ge0\),
\[
 \left|\{y\in R:\ \exists j,\ S_j\subseteq B(y,2r)\}\right|
                   \le k\sum_{l=0}^r d^{2l}.                       \tag{3}
\]
In particular a site counted here need not itself occur in the corresponding output.
This test uses no upper bound on the repetitions in [C2518](Yin_C_A2518_v1.md#an-estimate-for-a-finite-set-of-inputs).

For each counted \(y\) choose a qualifying \(j=j(y)\).
Identify \(H\) with \(H_e\) and form the bounded \(k\)-column
\[
          U_y=\sum_{x\in F} w_x(v_j)_x z_y^{-1}.
\]
It is supported on the finite union of distinct left cosets \(w_x z_y^{-1}H_y\), since \(z_y H_e z_y^{-1}=H_y\).
On at least one of these cosets a component has infinite Fourier support.
For each \(z\in S_j\), a path of length at most \(2r\) from \(y\) to \(z\) gives a word \(g\) in the \(t_i^{\pm1}\) such that \(g z_y=z_z p\) with \(p\in H_e\), by (1).
The signs alternate starting with an inverse in the order of traversal.
Thus
\[
              YU_y=\sum_{z\in S_j} z_z(e_j)_z z_y^{-1}
                    = Z C_y,\qquad C_y\in(\mathbb C H_y)^q ,        \tag{4}
\]
where \(Z\) is one common horizontal list of \(g I_k\) over all such words of even length through \(2r\), including the empty word, and \(q\le k\sum_{l=0}^r d^{2l}\).
Indeed the coefficient after \(g\) is \(z_y p^{-1}(e_j)_z z_y^{-1}\).
One can use any common bounded \(k\)-by-\(q\) matrix \(Z\) over the group von Neumann algebra of \(G\) when (4) holds with these coefficient rings.

For each counted \(y\) take the ordinary complex \(q\)-vectors of coefficients of \(C_y\) at the individual elements of \(H_y\).
There are independent choices of one vector per \(y\).
To prove it, take the largest possible family of independent choices with distinct indices, say the indices in \(I\).
Write \(l=|I|\) and choose \(l\) coordinate rows on which their minor is nonzero.
Let \(D\) be the determinant on these rows of the columns \(C_i,\ i\in I\) in some fixed order.
The empty minor is one.
In the determinant expansion multiply one entry from each column, in column order.
Different columns commute entrywise by the direct product, and \(D\ne0\) in the group algebra of \(J=\prod_{i\in I}H_i\).
Indeed the coefficient at the tuple of chosen elements is exactly the nonzero scalar minor.

If \(y\notin I\), every minor of order \(l+1\) on the columns indexed by \(I\) followed by \(y\) vanishes by the same coefficient calculation and maximality.
For each coordinate row append it to the \(l\) selected rows and expand along that last row.
Even if the row is repeated the determinant vanishes, by pairing permutations using the two occurrences.
The cofactors are independent of the last row, giving
\[
                    C_y D=\sum_{i\in I} C_i D_i,\qquad
                    U_y D=\sum_{i\in I} U_i D_i .                    \tag{5}
\]
Here \(D_i\) are the signed minors in the group algebras of the products of the other coordinates, with the sign chosen after moving the terms.
The second identity follows by (4) and cancellation of the injective \(Y\).
No two entries from the same column have been interchanged.

Every term on the right in the second identity is supported on finitely many left \(J\)-cosets.
Indeed \(U_i\) is supported on finitely many left \(H_i\)-cosets and \(D_i\) has finite support in \(J H_y\), with \(H_y\) commuting with \(J\).
Fix a nonzero coefficient of \(D\) at \(d_0\in J\).
On \(w_x z_y^{-1}H_y d_0\) the coefficients of \(U_yD\) are this scalar times the corresponding coefficients of \(U_y\) on \(w_x z_y^{-1}H_y\).
Distinct \(x\)'s project to distinct \(xy^{-1}\in P\), and \(H_y\cap J=\{e\}\) gives uniqueness of the coordinate in \(J\).
One such coset therefore still carries infinitely many nonzero coefficients.
But it meets each left \(J\)-coset in at most one element, a contradiction.
Thus all counted sites are in \(I\), proving (3).

In particular, for any chosen paths in (4) and any subset of the centers the span of their coefficient vectors has dimension at least the number of those centers.
A common list of paths can also use arbitrarily long words.
Only the number of scalar coordinates of the resulting list in (4) matters.

If the matrix with columns \(v_j\) is injective, so is every subfamily of the \(e_j\).
Taking the subfamily with \(\operatorname{diam}S_j\le2r\), every occupied site of every member is counted in (3).
The summed output trace therefore gives
\[
             \#\{j:\operatorname{diam}S_j\le 2r\}
                       \le k^2\sum_{l=0}^r d^{2l}.                    \tag{6}
\]

### Consequences for the actual small vectors

First use the signed system of [C1222 (7)–(9)](Yin_C_A1222_v1.md#connecting-successive-outputs) before the triangle and Gram operations.
The input obtained by solving its defining equations from one original variable has that variable equal to the identity and all the other original variables at stage zero equal to zero.
Its only output is \(\lambda_j^n h^n\) on a separate final coordinate, where \(n\ge1\) is the number of stages, \(\lambda_j\) is a nonzero rational and \(h=2-\zeta_1-\zeta_2\) has bounded inverse by [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
Right multiply the column by \(\lambda_j^{-n}h^{-n}\).
This gives a unit output and a nonpolynomial entry because augmentation rules out a group-ring inverse of \(h^n\).
If the output includes a left group label, cancel that label by a final right multiplication by its inverse, which preserves infinite support.

When these columns and their unit residuals are realized in \(M\), at most \(k\) distinct such final coordinates are possible in (1) with global injectivity.
Two at the same matrix index and different sites \(y,y'\) would give \(YU_y=YU_{y'}\), the same constant coordinate column, using each output itself as center.
Then \(U_y=U_{y'}\), whereas their Fourier supports intersect in only finitely many points by the distinct coordinate groups.
This excludes preserving the single final outputs for the growing family, even with arbitrarily many extra equations vanishing on those columns.

Next take [the actual finite trial columns \(V\) of C2006](Yin_C_A2006_v1.md#the-finite-input-columns) on distinct input coordinates in the finite section, with the coefficient group embedded in \(H\).
Assume only \(M V=E h^m\) with \(E\) over \(\mathbb Q H\) and \(m\ge1\).
For the scalar test with representatives (1) this is exactly the divisibility of \(Y\sum_x w_x V_{x,\bullet}\) on the right by \(h^m\) in \(\mathbb Q G\), with the coefficients at \(e\).
Indeed right multiplication by \(h^{-m}\) recovers the unique quotient, and (1) places it on the disjoint cosets \(z_y H_e\) with coefficients \((M V h^{-m})_{y,\bullet}\).
Its being a finite rational group sum is equivalent to that condition on each of these coefficients.
Take \(v_j=V_j h^{-m}\), so \(e_j=E_j\).
The retained coordinates give the diagonal \((a-1)h^{-m}\), injective because \(a\) has infinite order.
This entry cannot be in \(\mathbb C H\).
Otherwise multiply by \(h^m\) and sum the coefficients on \(\Lambda=\langle\zeta_1,\zeta_2\rangle\), where \(a\) is the infinite-order triangle generator of C2006, outside \(\Lambda\).
The sum would be zero by augmentation of \(h^m\) on that subgroup, but it is \(-1\) since \(a\notin\Lambda\).
Thus (6) applies to these actual outputs, whose site supports are unchanged by the invertible right factor \(h^m\).
For \(D\) trial columns and fixed \(k,d\), taking \(r=\lfloor\log D/(4\log(2d))\rfloor\) leaves only \(O_k(\sqrt D)\) columns of diameter at most \(2r\), using \(\sum_{l=0}^r d^{2l}\le 2(2d)^{2r}\).
This conclusion allows additional outputs and arbitrary repeated closed walks.
It concerns the graph on the actual inputs and reached outputs of the section.

The argument does not force local residuals from the norm bound or divisibility alone.
A realization with widely separated residual sites, or small vectors without these group-ring equations, remains open.
In particular (2) gives the needed logarithmic comparison if one can arrange the full injectivity and superlinear loss together, and no such example is established here.

The bounded search for this test on 30 December 2026 used the local records on graph lifts, independent lamps and coset inverses, and the same-day public discovery in [C2516](Yin_C_A2516_v1.md#scope-of-the-comparison).
Web results on voltage assignments, lifted graph actions and graphical small cancellation concerned graph coverings and cycle constraints at search-result level.
No external theorem from those results enters the argument.

## Current assessment

[Selected decision](#decision-reviewed-independent-outputs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T16:55 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Section, independent scalar coefficients, support counts and both applications. |
| argument | [Argument](#argument) | Right translations, distinct coordinate groups, minors and infinite Fourier support. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Whole row lower estimate (1) at full input mass. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Convention for the whole section (1). |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Equations (7) to (9), invertibility of h and the signed circuit before the triangle and Gram operations. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Finite input columns, the retained diagonal and the subgroup positions in the divisibility test. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Context for the noninjective case. |
| support | [C2518](Yin_C_A2518_v1.md#decision-reviewed-common-transport) | Comparison with repeated paths. |

### Decision reviewed-independent-outputs

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:02 |
| status | proved |
| reason | The complete section uses all outputs. The independent coordinates give the coefficients of ordinary minors without any integer-rank assumption, and the two circuit applications keep precisely their stated output conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Section, independent scalar coefficients, support counts and both applications. |
| argument | [Argument](#argument) | Right translations, distinct coordinate groups, minors and infinite Fourier support. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Whole row lower estimate (1) at full input mass. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Convention for the whole section (1). |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Equations (7) to (9), invertibility of h and the signed circuit before the triangle and Gram operations. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Finite input columns, the retained diagonal and the subgroup positions in the divisibility test. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Context for the noninjective case. |
| support | [C2518](Yin_C_A2518_v1.md#decision-reviewed-common-transport) | Comparison with repeated paths. |
| review | [R2554](../audits/reviews/Yin_R_A2554_v1.md#finding) | Independent check of (1) through (6), both applications and the scope of the section. |
