---
author: Yin
---

# Independent review of the partition estimate and the unitary powers in C2685

## Finding

At 2026-12-31T06:14 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2685 v1 for Yin.
The initial inputs were the mathematical text of the claim, the relevant parts of C2682 v1, the statement of C1114 v1 and the A0006 v2 contract.
No prior findings, development discussion or author defenses were supplied.

I find both estimates and their consequences proved with the usual convention that the multiplicity bound \(b\) is nonnegative.
It is worth stating \(b\ge0\) explicitly because the collection of nonidentity products can be empty.
If negative bounds were allowed in that vacuous case, one site with \(G=H=\{e\}\), \(Y=W=V=(1)\), \(K=C=n=1\) and \(b=-1\) would give \(1\ge9\) in (1), with no kernel.
The empty array itself gives \(0\ge0\).

On traversing an edge labelled \(s\) and returning along one labelled \(t\), the left multiplier is \(t^{-1}s\).
A closed transport at \(x\) therefore stabilizes \(w_xH\) and belongs to \(w_xHw_x^{-1}\).
If every fundamental cycle of a spanning forest has trivial product, all edges preserve the representatives obtained by tree transport.
Otherwise a simple cycle, possibly of length two, has nontrivial product also when based at an input, since changing the base conjugates the product.
Its length is at most \(2|I|\).
Integrality gives \(|S|\le K\), so the word count and disjointness of input pieces bound the number of exceptional pieces by \(b(2K)^{2n+1}\).

At a fixed output \((a,zH)\), a term with indices \(a,j,s\) requires the unique possible input pair \((j,s^{-1}zH)\).
This gives the row bound, and the column bound follows by summing the terms of one column of \(Y\).
Thus \(\|M\|\le K\).
For rank \(q<|I|\), the selected invertible minor determines the extra column's dependence on all rows, with every cleared coefficient bounded by \(K^q\) by Hadamard's inequality.
Rank zero permits a single unit coefficient.
The lift preserves nonvanishing by distinctness of the input pairs and cancels exactly at each output representative, giving the required support and coefficient bounds in \(G\).

With \(v_x=w_xh_x\), the row factor is \(h_x^{-1}V_x\).
Cyclicity bounds the corresponding Gram entry by \(p_{xy}\), using \(h=h_xh_y^{-1}\), and positivity gives \(p_{xx}=\tau_H(V_xV_x^*)\).
Orthogonality of distinct output cosets within each coordinate gives the stated trace of \(M^*M R\).
In full column rank the integral Gram determinant is at least one.
For \(t_I>0\), weighting the nonnegative deficits \(\log(K^2/\lambda_i)\) by the diagonal of \(R/t_I\) costs at most \(2C\log K\).
This yields the stronger factor \(K^{2-2C}\) before weakening it on each piece.
Zero trace contributes zero.
Across pieces the multiplier after cycling the trace is \(w_y^{-1}t^{-1}s w_x\), giving zero outside \(H\) and a coefficient bounded by \(p_{xy}\) inside.
The two column sums give \(K^2\) per ordered pair before this coefficient bound.
Discarding exceptional energies removes at most \(B_nt_{\max}\) from the eligible input trace.

In C2682 the positive word and final column determine each path, and adjoints handle negative lags.
Thus each nonzero lag of absolute value \(j\) contributes at most \(4(4/5)^j/d\) per row counting both signs, giving \(C=17\).
Each cut separates at most \(j\) time pairs of lag \(j\) in increasing order.
The four row choices and both orders give \(8\sum_{j\ge1}j(4/5)^j/d=160/d\).
With at most \(rd/l\) cuts, \(T=D=2r\) and \(t_{\max}\le2l/d\), this gives exactly (2), including short final intervals.
The fixed choice of \(l\) bounds \(80K^2/l\) by \(K^{-34}/4\), and the size condition bounds the relative trace loss by \(1/4\).
For \(b=o(rd)\) the size condition eventually holds at this fixed \(l\).
Distinct projected sites in the shift give disjoint coordinate subgroups away from the identity, hence \(b=1\).
Padding preserves the original output and the enlarged row of distinct cosets is an isometry on the indicated trace Hilbert spaces, so multiplication by \(Y\) transfers the perturbation with factor at most \(K\).

A nonzero scalar with such a kernel has kernel trace in \((0,1)\) by faithfulness.
In a torsion-free group this triggers the last implication of C1114.
Its positive injective matrix has divergent negative logarithmic integral by integration of the lower tail \(a t^{-1+\eta}\) in \(t\), with the summed trace required in A0006.
This checks the use of C1114 at statement level only.
The argument neither supplies a vanishing family nor settles the full contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2685 statement](../../claims/Yin_C_A2685_v1.md#statement) | Both alternatives and the full application, with the nonnegative multiplicity convention above. |
| [Finding](#finding) | [C2685 argument](../../claims/Yin_C_A2685_v1.md#argument) | Entire proof, including transport, rank, Gram estimates, cuts, perturbations and the conditional divergence. |
| [Finding](#finding) | [C2682 statement](../../claims/Yin_C_A2682_v1.md#statement) | Shift coordinates, distinct projections and the unitary family. |
| [Finding](#finding) | [C2682 counting argument](../../claims/Yin_C_A2682_v1.md#counting-repeated-coefficients) | Conjugates of the identity coordinate and their pairwise intersections. |
| [Finding](#finding) | [C2682 unitary example](../../claims/Yin_C_A2682_v1.md#the-unitary-example) | Path coefficients, adjoints, block Gram and padding. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free implication and logarithmic tail only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and scope of the conditional individual conclusion. |
