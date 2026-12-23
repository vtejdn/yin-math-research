---
author: Yin
---
# A fixed submatrix of the ordinary inverse controls cubic covers

The ordinary inverse on selected columns and their incident rows determines an exact small matrix test for nullity and, on injective covers, for the change of logarithmic determinant.
This part of the inverse can be kept **identical** while the girth tends to infinity and the ordinary normalized logarithm tends to that of the tree.

I derived these tests for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) on 23 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [the cubic encoding](Yin_C_A1483_v1.md#statement) and [the finite graphs and joins of C1485](Yin_C_A1485_v1.md#argument).
They distinguish growing dimension with boundedly many variable labels from the sparse but growing number used to realize all limits in C1485.

## Statement

### The finite matrix

Let \(C\) be the invertible ordinary biadjacency of a finite simple connected cubic bipartite graph of side size \(N\).
Choose distinct columns \(j_1,\ldots,j_k\), \(k\ge1\).
Number their three incident rows \(i_{b,1},i_{b,2},i_{b,3}\) at each \(j_b\).
Label just these edges by arbitrary \(g_{b,l}\) in a discrete group \(G\), possibly the identity, keeping all other labels equal to the identity.
Use the resulting \(B\) and the summed regular trace of [C1483](Yin_C_A1483_v1.md#graphs-and-traces).
Define the rational \(k\)-by-\(3k\) matrix \(W\) and the \(k\)-square group matrix \(S\) by
\[
       W_{a,(b,l)}=(C^{-1})_{j_a,i_{b,l}},\qquad
       S_{ab}=\sum_{l=1}^3 W_{a,(b,l)}g_{b,l}.                      \tag{1}
\]
The three columns for a fixed \(b\) sum to \(e_b\).
With \(\nu\) denoting kernel dimension and \(\mathcal P\) the logarithmic integral omitting the kernel,
\[
 \begin{split}
       \nu(B)&=\nu(S),\\
       \mathcal P(B)&\ge
             \log|\det C|+\mathcal P(S)-\nu(S)\log3 .               \tag{2}
 \end{split}
\]
Equality holds in the logarithmic comparison for injective \(B\), including at \(-\infty\).

### The torsion-free tests

Take the fixed finitely presented torsion-free group \(V_*\) of [C561](Yin_C_A0561_v1.md#the-two-universal-groups) and put \(\lambda=\tfrac12\log(4/3)\).
Consider sequences of the graphs in (1) with
\[
        N\longrightarrow\infty,\qquad
        \operatorname{girth}\ge c\log N,\qquad
        N^{-1}\log|\det C|\longrightarrow\lambda,                  \tag{3}
\]
where \(c>0\) is fixed along the sequence.
Require the integer \(k\) and the whole matrix \(W\) in (1) to be constant along the sequence.
Allow any such \(k,W,c\).
Use labels in \(V_*\) giving connected regular covers.

1. Finite lower bounds at each fixed size and coefficient sum over all torsion-free groups in [A0006](../tasks/Yin_T_A0006_v2.md#contract) are equivalent to
   \[
                         \mathcal P(B)/N\longrightarrow\lambda       \tag{4}
   \]
   for every such sequence.
   It suffices to test injective \(B\).
   The forward implication gives a bounded error from below in (2) relative to \(\log|\det C|\), depending only on \(W\), for all group labels in any torsion-free group, without (3).
   If the uniform assertion fails, there is a single sequence of ordinary bases satisfying (3) with fixed \(k,W\) on which, for every prescribed sequence \(a_j>0\), connected injective covers can be chosen with \(\mathcal P(B_j)/N_j\le-a_j\).
2. The individual assertion of A0006 on **finitely presented** torsion-free groups is equivalent to (4) for all these sequences with each \(g_{b,l}\) itself fixed along the sequence.
   For this equivalence allow singular \(B\).
3. [A0004](../tasks/Yin_T_A0004_v2.md#contract) is equivalent to the absence of a sequence with each label fixed and \(\nu(B)\) in any one prescribed nonempty open subinterval of \((0,1)\).
   If A0004 fails, the set of constant nullities along sequences with fixed labels is dense in \([0,\infty)\).

The sequence in the failure assertion of part 1 has one fixed number of exceptional columns, with labels allowed to vary along it.
The tests leave open the actual convergence for arbitrary torsion-free labels and do not replace the individual question on groups without a finite presentation by a one-group test.

## Argument

### Exact change of determinant for injective covers

Order the chosen column coordinates last.
Then
\[
       C^{-1}B=\begin{pmatrix} I&T\\0&S\end{pmatrix}
              =\begin{pmatrix} I&0\\0&S\end{pmatrix}
                       \begin{pmatrix} I&T\\0&I\end{pmatrix}.
\]
Indeed all unchosen columns of the product are unchanged coordinate vectors, while the chosen block is given by (1).
The nullity follows immediately.
By the [metric identity of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), the right shear adds the nonnegative term
\(\tfrac12\mathrm t\log(I+K T^*T K)\) for \(K=p_{\ker S}\).
Left multiplication by \(C\) adds \(\log|\det C|\) and the logarithmic volume of \(C^{-*}\) on the complement of the closed range of \(C^{-1}B\).
This complement has trace \(\nu(S)\) by squareness.
The smallest singular value of \(C^{-*}\) is at least \(1/3\), giving (2).
Both corrections vanish when \(\nu(S)=0\).

If the uniform assertion holds, clearing one positive integer denominator of \(W\) gives a fixed integral template of size \(k\) and bounded coefficient sum.
On scaling back, the logarithm decreases by at most \(k\) times the logarithm of that denominator.
Thus \(\mathcal P(S)\) has a uniform lower bound, giving the lower limit in (4).
For fixed labels the individual assertion on \(V_*\) gives the same conclusion for each sequence, since \(S\) is fixed.
In both cases the upper limit follows from the [tree estimate](Yin_C_A1484_v1.md#the-common-local-law).
A0004 directly forces every indicated nullity to be integral.

### Starting with a finite system

Take any square integral matrix \(T_0\) on \(V_*\) with invertible ordinary augmentation.
Allow labels in its signed terms to vary with the signed positions and their multiplicities fixed.
Apply [the construction of C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) only through its cubic multigraph.
Take the fixed pair of generators of \(V_*\) for the added canceling pairs.
In completing the degrees use identity labels at all the five-by-five blocks, since we do not require a spectral gap at the ends.
The first port entry of the inverse is zero regardless of this choice.
This retains connected spanning identity edges and all generator occurrences, so the cover is connected over \(V_*\) itself.

Let \(B_0\) be the resulting labeled matrix and \(C_0\) the ordinary one, counting parallel edges separately, of common size \(k\).
The unit pivots and the five-by-five blocks give
\[
  \nu(B_0)=\nu(T_0),\qquad
  \mathcal P(B_0)>-\infty\ \Longleftrightarrow\
                         \mathcal P(T_0)>-\infty .
\]
Indeed multiplication by bounded invertible factors changes a finite logarithm by a finite amount and preserves divergence by the metric formula.
For injective \(T_0\) the correction is precisely \(p\log9\) for the number \(p\) of five-by-five blocks.
The same correction applies to the ordinary augmentation, proving invertibility of \(C_0\).
These choices can be kept fixed for the full family of labelings.
Take all \(k\) columns for the distinguished columns of this multigraph, numbering even the parallel edges separately.

### Preserving the inverse entries

For any large integer \(g\), substitute the [deleted-edge links of C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements) at **every** edge of the multigraph.
Place the old label on the attachment at the old **column**, with identity on the attachment at the old row and throughout the link.
The graph is simple, cubic and of girth at least \(g\).
The two identity attachments for an old identity edge retain a connecting identity path, and every new vertex reaches the old row by identities.
Thus the spanning identity connections and the generator labels remain.
Eliminating the links gives \(-B_0/2\) and \(-C_0/2\) since the transfer entry is \(1/2\).
In particular nullities are unchanged, and the change in logarithmic determinant from ordinary to labeled is preserved for injective inputs.

Use the old columns again, now incident to separate new rows at the attachments.
For an old edge from column \(j_b\) to old row \(i\), let \(i'\) denote the new row incident to \(j_b\).
Solving the new **ordinary** system with right side \(e_{i'}\) gives on the old variables
\[
                          (-C_0/2)x=-e_i/2 ,
\]
by the same transfer entry.
Hence the entry of the new inverse from row \(i'\) to column \(j_a\) is precisely \((C_0^{-1})_{j_a,i}\).
This fixes every entry in (1), including those corresponding to parallel edges before substitution.

Write \(a>0\) for the exponential size constant in C1484.
The enlarged graph has at most \(k(1+3e^{ag})\) vertices on each side.
Join to it one ordinary graph from [C1485 (2)](Yin_C_A1485_v1.md#finite-graphs-approaching-the-tree-value) of girth at least \(bg\), taking an integer \(b\) with \(b\log2/2>a\).
For the [join of C1485](Yin_C_A1485_v1.md#joining-components-while-preserving-the-original-matrices), take an internal edge of one link away from the distinguished columns and any edge of the added graph.
All added labels are identities.
The join leaves the old distinguished edges unchanged.
Eliminating the joining blocks and new paths returns the exact direct sum, with unchanged right sides when these are supported on the old rows.
Consequently \(W\) is unchanged, and connectivity and the identity paths persist.
For each fixed graph all pivots are boundedly invertible, so nullity and finiteness of the logarithm are preserved.
The ordinary and labeled joining corrections coincide for injective inputs.

The new ordinary component has side size at least a constant times \(2^{bg/2}\) by a tree ball and at most \(\exp(Abg)\) for an absolute \(A\).
It dominates the first component and the \(O(e^{ag})\) added vertices in the join.
Its ordinary normalized logarithm tends to \(\lambda\).
The first ordinary logarithm is between zero and its side size times \(\log3\), and the joining correction satisfies the same bounds with the added size by C1485 (5).
This gives (3), with all graph choices independent of the labels.
For injective \(T_0\) the exact identity is
\[
     \mathcal P(B)-\log|\det C|
            =\mathcal P(T_0)-\log|\det\operatorname{aug}T_0|.       \tag{5}
\]

### The three converse implications

If the uniform assertion fails, [C1397, part 3](Yin_C_A1397_v1.md#statement) gives injective integral square matrices on \(U\) of bounded size and coefficient sum with logarithms unbounded below, including the possibility of a value \(-\infty\).
Apply [C560 (1)](Yin_C_A0560_v1.md#statement) at \(t=2\).
The new matrices are injective, have identity augmentation, still have bounded size and coefficient sum, and their logarithms remain unbounded below.
Their group \(U\) times the fixed triangle lift is finitely presented torsion-free, hence embeds in \(V_*\) by [C561](Yin_C_A0561_v1.md#the-two-universal-groups).
Subgroup embeddings preserve the trace law by restriction to the identity right coset.
There are only finitely many signed position patterns with the stated bounds, so one such pattern has infimum \(-\infty\).
Use it for \(T_0\) in the construction.
For every \(j\) after the base is fixed choose the evaluation with logarithm at most \(-N_j(a_j+\log3)\).
Equation (5) gives the failure assertion since \(\log|\det C|\le N_j\log3\).

For failure of the individual assertion on a finitely presented torsion-free group, use that whole group in C560 and embed the product in \(V_*\) as before.
This gives a single \(T_0\) with identity augmentation and divergent negative logarithm.
Use the same labels throughout.
The invertible elementary operations above preserve divergence at every index, contradicting (4).

Finally, if A0004 fails, [C781, part 2 of the sparse tests](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) supplies integral square pencils on \(U\) with nullities dense in \([0,\infty)\) and determinant of absolute value one at augmentation.
Embed \(U\) in \(V_*\) and use each pencil as a fixed \(T_0\) throughout its sequence.
The unchanged nullity proves part 3.

## Current assessment

[Selected decision](#decision-reviewed-fixed-inverse)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:59 |
| status | open |
| reason | The complementary metric inequality, invariance of the submatrix and all implications of the three tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inverse submatrix test for cubic covers, equivalence of tree convergence to uniform torsion-free bounds, the individual finitely presented test with fixed labels and the dense nullity alternative for A0004. |
| argument | [Argument](#argument) | Preserve the inverse entries exactly on substituting every edge and on joining an ordinary graph with near maximal logarithm, keeping the identity augmentation and the exceptional positions fixed. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric changes on the kernel and closed range complement, with logarithm minus infinity allowed. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Cubic multigraph with scalar pivot contributions and connected identity edges. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Quantitative links and universal upper bound with zero omitted. |
| dependency | [C1485](Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) | Ordinary components and joins with the exact Schur complement. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 3 for injective tests on the universal finitely presented torsion-free group. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the logarithmic comparison at size factor two. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The fixed finitely presented group containing all finitely presented torsion-free groups. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Part 2 of the sparse tests for the complex rank assertion on finitely presented torsion-free groups. |

### Decision reviewed-fixed-inverse

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:02 |
| status | proved |
| reason | I accept the proof. Moving the label to the column attachment preserves every ordinary inverse entry in the selected table. The two determinant tests distinguish fixed labels on finitely presented groups from arbitrary labels at fixed complexity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inverse submatrix test for cubic covers, equivalence of tree convergence to uniform torsion-free bounds, the individual finitely presented test with fixed labels and the dense nullity alternative for A0004. |
| argument | [Argument](#argument) | Preserve the inverse entries exactly on substituting every edge and on joining an ordinary graph with near maximal logarithm, keeping the identity augmentation and the exceptional positions fixed. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric changes on the kernel and closed range complement, with logarithm minus infinity allowed. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Cubic multigraph with scalar pivot contributions and connected identity edges. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Quantitative links and universal upper bound with zero omitted. |
| dependency | [C1485](Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) | Ordinary components and joins with the exact Schur complement. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 3 for injective tests on the universal finitely presented torsion-free group. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the logarithmic comparison at size factor two. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The fixed finitely presented group containing all finitely presented torsion-free groups. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Part 2 of the sparse tests for the complex rank assertion on finitely presented torsion-free groups. |
| review | [R1445](../audits/reviews/Yin_R_A1445_v1.md#finding) | Independent inspection of the full fixed proposal, including prescribed losses, density of nullities, inverse entries and all prerequisite interfaces. |
