---
author: Yin
---

# Submodularity and the absolute dyadic height of translated exterior coordinates

Two candidate bounds on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) arose in a strategic investigation for Yin on 1 January 2027 UTC.
They concern the **difference** of the two prices in [C2874](Yin_C_A2874_v1.md#finite-selections).
One would use a submodular inequality on column sets, the other would choose many translates to keep the absolute height bounded per column.

## Statement

Let \(Q\) be an orthogonal word in permutations, signs, diagonal group shifts and four-coordinate reflections \(I_4-\mathbf1\mathbf1^{\mathsf T}/2\) as in [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
For a nonempty finite set \(E\) of sites, each a type and a group label, write \(D=Q_E\) for the corresponding columns of the full convolution read as coefficient arrays, and \(S=TD\) for their images under an integral group matrix \(T\) injective in regular convolution.
Right translation of the column at the identity supplies the column at each label.
Use the notation
\[
  w(A)_I=\det A_{I,:},\quad v(A)=\|w(A)\|_2,\quad
  \Phi(A)=\log(\|w(A)\|_1/v(A)),\quad
  \Delta_Q(E)=\Phi(S)-\Phi(D)
\]
for full-column-rank finite arrays, using all maximal minors on row sets \(I\) in a fixed order.
Thus \(\Delta_Q(E)\) is \(|E|\) times the quantity in C2874 (2) at \(p=1\).
A balanced set uses the same positive number of sites of each type.

1. For a fixed positive boundedly invertible integral \(T\) over a free group with a signed left inverse on every finite column restriction and \(Q=I\), one can have
   \[
        \Delta_Q(E\cap F)+\Delta_Q(E\cup F)>\Delta_Q(E)+\Delta_Q(F)      \tag{1}
   \]
   with all four sets balanced.
   The strict excess can grow linearly in the size of the union.
   The chosen left inverses each have at most one nonzero entry per column, equal to a sign.
   Even the single quantity \(\Phi(Q_E)\) admits this strict reverse inequality on ordinary subsets for some words.
2. For every integer \(n\ge1\) there is a four-coordinate word \(U_n\) over one fixed free group of rank two with
   \[
             h((U_n)_E)\ge (n-1)|E|/2,\qquad
             h(D)=-\min_{I:\,w(D)_I\ne0} v_2(w(D)_I),                 \tag{2}
   \]
   on **every** nonempty finite selection of translated columns.
   Here \(v_2(2)=1\) and \(h\) is the base-two logarithm of the covolume of the saturated lattice in the real column space.
   Two disjoint copies allow the size restriction of C2870 v2.
   These words can be adjoined to arbitrary dyadic words over a direct product with that fixed free group, preserving the column energies with repetitions and preserving the relative price per column on corresponding selections while forcing the height per column to increase without bound even on the best choice of translates.

## Argument

### A failed submodularity test

The valuation of conditional volume in [OpenAI, Adelic comparison, Proposition B.4, p. 30](../literature/pdf/Ope26k.pdf#page=30) suggests testing submodularity on selected columns.
In that paper the statement uses the presentation calculus and its limiting normalization.
Here even \(E\mapsto\Phi(Q_E)\) fails submodularity for actual words, where \(Q_E\) denotes the ordinary array of the selected columns.
The four-dimensional example for Minkowski addition in [Skorupinski, Theorem 3.1](../literature/pdf/Sko26--arxiv-v1.pdf#page=3) suggested testing four columns.
Here the variables are the selected columns and the denominator is their Euclidean exterior volume.
No result on Minkowski addition is needed.

Take the four columns of
\[
 A=\begin{pmatrix}
 1&1&-1&-1\\
 1&-1&0&1\\
 -1&-1&1&-1\\
 0&1&2&0\\
 -1&0&-2&0\\
 -1&1&0&1
 \end{pmatrix}.
\]
They are orthogonal with squared norms \(5,5,10,4\).
For the column lists \(12,123,124,1234\) the sums of absolute maximal minors are \(17,50,36,110\), respectively.
One way to check these small integers is to run over the subsets of \(\{1,\ldots,6\}\) of the indicated column count, in increasing order for the rows.
For each square subarray use the recursion
\[
       D(M)=\sum_{j=1}^{s}(-1)^{j+1}M_{1j}D(M_{\widehat1,\widehat j}),
                        \qquad D(\varnothing)=1,
\]
at order \(s\), and add \(|D(M)|\) only after completing the recursion.
Since \(17\cdot110>50\cdot36\) and the products of the Euclidean volumes agree by orthogonality, the proposed submodular inequality goes in the wrong direction.
Normalize the columns, complete to an orthogonal matrix of determinant one, and approximate by actual words on six coordinates using [the plane rotations of C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation).
Continuity preserves strict failure.
This first test concerns the individual term on unbalanced subsets.

### Failure even for the difference on balanced sets

In fact \(\Delta_Q\) itself need not be submodular on balanced sets, even for \(Q=I\) and a positive invertible integral \(T\) having the required signed lifts.
For a positive integer \(u\) form the ordinary unimodular positive matrix
\[
  B=\begin{pmatrix}I_4&uA^*\\uA&I_6+u^2 AA^*\end{pmatrix}
    =\begin{pmatrix}I_4&0\\uA&I_6\end{pmatrix}
       \begin{pmatrix}I_4&uA^*\\0&I_6\end{pmatrix}.
\]
The first four columns divided by \(u\) tend to the array with zero top rows and bottom block \(A\).
Thus the strict failure above holds for these four columns of \(B\) for any sufficiently large fixed \(u\).
For example \(u=1\) also works directly, since the four column lists then have sums \(28,132,92,436\) by the same recursion and \(28\cdot436>132\cdot92\).
The first four columns of \(B\) remain mutually orthogonal.

Let \(L\) be the \(r\)-by-\((r+1)\) array of distinct free generators of [C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates).
Set \(H_0=L^*L+I\) and \(T=H_0\otimes B\), positive and boundedly invertible.
Choose \(r\) so \(r-1\) exceeds the largest absolute row sum of the integral matrix \(B^{-1}\) by at least two.
The [signed recursion in C2865](Yin_C_A2865_v1.md#lifting-by-signed-copies) solves \(T f=y\) with every entry of \(f\) zero or one fixed signed entry of \(y\).
Indeed, at tree columns \(v\) and tree rows \(w\) the equations with \(z=Lf\) are
\[
 \sum_{w\text{ child of }v} z_w=B^{-1}y_v-f_v-z_{\rm parent\ of\ }v,
 \qquad
 \sum_{v\text{ child of }w} f_v=z_w-f_{\rm parent\ of\ }w .
\]
Start at a root column with \(f_v=0\) and omit its parent term.
In each scalar coordinate distribute the first right side, expanded with multiplicities, among distinct child rows and the second among distinct child columns, filling unused slots with zeros.
The tree has at least \(r-1\) and \(r\) available respectively.
Restrict to finitely many output rows and transpose the resulting right inverse using \(T=T^*\).
This gives exactly the signed left inverses in the finite restriction.

At a single tree column the selected images are \(x\otimes B_{:,E}\) for the common nonzero vector \(x\) given by the corresponding column of \(H_0\).
For a fixed \(x\) and \(m\)-column array \(C\),
\[
                 \Phi(x\otimes C)=\Phi(C)+m\log(\|x\|_1/\|x\|_2).
\]
Indeed a nonzero maximal minor chooses \(m\) distinct rows of \(C\) and one coefficient of \(x\) at each, so both exterior norms factor.
This extra term is additive over the selected columns and \(\Phi(D)=0\) for the identity word.
The strict failure therefore persists for \(\Delta_Q\).

To balance the sets, start with the two common types \(1,2\) at this tree column.
Supply one site of every missing type in the full matrix at distinct distant group labels.
For the increment adding type \(3\) at the given tree column, supply one more site of each other type.
For the increment adding type \(4\), make a separate such choice.
Choose each new site so its image has support disjoint from all earlier added images and the four original images, which excludes only finitely many labels.
Then the intersection, either enlarged set and their union have one, two, two and three sites per type respectively.
Disjoint blocks add their \(\Phi\) values by factorization of the minors, so all extra contributions cancel.
Repeating the four sets at mutually disjoint translates multiplies the strict defect and every cardinality by the same factor.
An error sublinear in the cardinality of the union therefore cannot restore submodularity.
The example concerns a prospective way to estimate (3) of C2874 and has finite logarithm.

### A separate test with all translates and dyadic denominators

The proof of [OpenAI, Adelic comparison, Proposition A.12, pp. 26–27](../literature/pdf/Ope26k.pdf#page=26) pairs bits in translated copies and cancels linear dyadic contributions with those of two sign matrices.
One tempting substitute for the lattice boxes there is to select arbitrarily many translates of a word until its dyadic cost per selected column is bounded.
The following test rules this out even for a fixed free group and a fixed number of types.

For the height interpretation, the coefficient array \(D\) has dyadic entries and orthonormal columns.
For the lattice given by all integer points of its real column space, the primitive exterior vector is obtained by dividing the maximal minors by their common rational content, as is seen by extending a saturated lattice basis to an integral basis of the ambient lattice.
The Euclidean norm of \(w(D)\) is one, so only the prime two can occur in that content by the sum of squares formula.
This is the same saturated lattice convention as in [C751 (4)](Yin_C_A0751_v1.md#a-height-from-finite-models).
One direct estimate is \(\log v(TD)\ge-h(D)\log2\), since a nonzero output minor is an integral combination of input minors and every nonzero input minor is an integer multiple of \(2^{-h(D)}\).
The next family makes this estimate lose arbitrarily much on every selection at once even for the identity convolution.

For \(n\ge1\) use the ordinary reflection \(R=I_4-\mathbf1\mathbf1^{\mathsf T}/2\) at each of \(n\) successive layers.
Between layers \(a\) and \(a+1\) apply the diagonal translation by four free generators \(s_{a,j}\), one per coordinate.
Take all these generators freely independent in a fixed \(\mathbb F_2=\langle x,y\rangle\), for example the conjugates \(x^t yx^{-t}\) for distinct positive \(t\), which freely generate by reduction of consecutive powers.
Call the resulting four-coordinate word \(U_n\).
To prove (2), make a vertex \((a,g)\) for each gate at level \(a\) and label \(g\).
Join it to \((a+1,s_{a,j}g)\) for each \(j\), with four separate output leaves at every last gate.
This is a forest because a nonbacktracking circuit would give a nonempty reduced word in the chosen free generators.
Root each component arbitrarily at a gate.
Each gate has at least three outgoing edges to greater depth, counting the output leaves at the last layer.

At an occupied first gate \(v\) with \(m_v\) selected columns take \(r_v=\min(m_v,3)\) of them.
Choose \(r_v\) different outgoing edges to greater depth giving a nonsingular submatrix of the first reflection on those columns.
For a single column any edge works.
For three columns any three rows work by the cofactor identity \(R^{-1}=R\).
For two columns the restriction to any three rows therefore has rank two.
Each nonzero determinant here has modulus \(1/2\), by the entries, the two-by-two expansion and the cofactor identity respectively.

Continue each chosen edge to an output leaf using directed edges to greater depth.
The chosen leaves are distinct because their depths equal the originating depths plus \(n\) and each has a unique ancestor at that distance.
Any other first gate contributing to such an output must be deeper than its chosen origin.
Indeed the directed path of length \(n\) from a first gate to that leaf increases the layer at every step.
The distance from the component root can grow by at most \(n\), and equality forces the unique ancestor at that distance.
Consequently the selected minor, ordered by depth of origin, is block triangular.
Within a block the subsequent \(n-1\) reflections multiply each chosen row by \(\pm2^{-(n-1)}\), since there is just one directed path to its leaf.
Writing \(r=\sum_v r_v\) and \(t\) for the number of occupied first gates, its valuation is \(-nr+r-t\).

Let \(m=|E|\), \(D=(U_n)_E\).
Append to those \(r\) selected output coordinate functionals the \(m-r\) rows of \(D^*\) for the omitted selected columns.
Applied to \(D\), their determinant is the preceding minor up to sign by orthonormality.
Before applying them to \(D\), all their joint maximal minors have valuation at least \(-n(m-r)\).
Cauchy–Binet now gives
\[
 h(D)\ge (2r-m)n-r+t
       =\sum_v \big((2r_v-m_v)n-r_v+1\big)
       \ge (n-1)m/2 ,
\]
where the last inequality checks \(m_v=1,2,3,4\).

This obstruction survives at any prescribed column energies.
Replace a given word \(Q_0\) by \(Q_0\otimes U_n\) over the direct product with the fixed free group, using four copies of the given input convolution and permuting coordinates as needed.
Each operation on either factor is repeated separately at each coordinate of the other factor, giving an allowed word.
Every energy is repeated four times, since the free factor contributes a unit column.
If \(2^lQ_0\) is integral, (2) gives
\[
         h((Q_0\otimes U_n)_E)\ge ((n-1)/2-l)|E|
\]
for every finite \(E\).
First apply (2) in the separate copies of the free factor for \(I\otimes U_n\), where the heights add by disjoint supports.
Then apply the inverse \(Q_0^*\otimes I\) to the final array to recover the intermediate one.
The minors of this inverse on the finitely many relevant rows have valuation at least \(-l|E|\), which gives the asserted estimate by Cauchy–Binet.
The direct product extension preserves torsion-freeness.

In contrast, choose a balanced selection for \(Q_0\) and take all four free types at the identity of the free factor above each of its sites.
Each of \(D,S\) becomes the tensor product of its old array with the four columns of \(U_n\) at the identity.
After independent right shifts of those four columns to separate their finite supports, the old subspaces occur on four disjoint blocks, each tensored with a single unit column.
For a block \(A\otimes u\) with \(m_0\) columns, a nonzero maximal minor chooses \(m_0\) distinct old rows and one coefficient of \(u\) at each.
Thus \(\Phi(A\otimes u)=\Phi(A)+m_0\log\|u\|_1\).
The terms from \(u\) cancel exactly in \(\Delta_Q(E)\), so the difference per column is unchanged.
These shifts are allowed diagonal operations and permute the sites of arbitrary selections, so they preserve (2).
Testing any estimate on this family separates growth of absolute height from the remaining question about the relative distribution of the minors.

## Current assessment

[Selected decision](#decision-reviewed-height-and-subsets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Failure of submodularity on balanced choices and a dyadic height obstruction for all finite selections at once. |
| argument | [Argument](#argument) | Explicit minor sums, embedding into signed invertible tests and a triangular minor over a free group with a tensor extension. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Ordinary rotations in the closure of the finite words. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence forest and the signed lifting argument with the integral inverse of the auxiliary matrix. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Comparison with the relative price at scale two. |
| support | [C751](Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) | Saturated lattice convention at (4). |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=26) | Propositions A.12 and B.4 for comparison with sign matrices and the valuation formula in the original setting. |
| support | [Sko26](../literature/pdf/Sko26--arxiv-v1.pdf#page=3) | Theorem 3.1 suggested testing dimension four. The proof here is separate. |

### Decision reviewed-height-and-subsets

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:16 |
| status | proved |
| reason | The strict submodularity defect persists for balanced selections, and the dyadic example obstructs small absolute height per translated column while permitting cancellation in the relative quantity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Failure of submodularity on balanced choices and a dyadic height obstruction for all finite selections at once. |
| argument | [Argument](#argument) | Explicit minor sums, embedding into signed invertible tests and a triangular minor over a free group with a tensor extension. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Ordinary rotations in the closure of the finite words. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence forest and the signed lifting argument with the integral inverse of the auxiliary matrix. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Comparison with the relative price at scale two. |
| support | [C751](Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) | Saturated lattice convention at (4). |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=26) | Propositions A.12 and B.4 for comparison with sign matrices and the valuation formula in the original setting. |
| support | [Sko26](../literature/pdf/Sko26--arxiv-v1.pdf#page=3) | Theorem 3.1 suggested testing dimension four. The proof here is separate. |
| review | [R2865](../audits/reviews/Yin_R_A2865_v1.md#finding) | Both counterexamples, the explicit minor sums, the free shifts and the scope of the source comparisons. |
