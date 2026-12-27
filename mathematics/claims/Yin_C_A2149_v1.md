---
author: Yin
---

# Products of two group matrices whose incidence components are paths of at most three edges

Even when both factors have integral coefficients and closed range, the determinant of their product with zero omitted requires a correction on subspaces.
Here the geometry of the two kernels supplies the exact compensation needed for the nonnegative sign.
The intermediate matrix can have arbitrarily long paths and cycles, and the group can have torsion.

I obtained the proof for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The correction uses [C1881 (2)](Yin_C_A1881_v1.md#statement) for signed incidences with finite stabilizers.

## Statement

Let \(G\) be any discrete group.
Use left convolution, regular traces summed on matrix diagonals, and
\[
 b_T(u)=\mathrm t\mathbf1_{(0,u]}(|T|),\qquad
             \mathcal P(T)=\int_{x>0}\log x\,d\mu_{|T|}(x)
\]
for the trace law of the absolute value.
Write \(D_G\) for the actual division closure of \(\mathbb CG\) in the affiliated algebra.

Let \(N_1,N_2\) be finite rectangular matrices over \(\mathbb CG\) with \(n\) common intermediate coordinates, and \(T=N_1 N_2\).
Use the **finite** bipartite graph on row and column coordinates of each \(N_i\) separately, with one edge for each term \(c g\), \(c\ne0\).
Suppose each component in each graph is an isolated vertex or a path of at most **three edges**.
There are no conditions on how the two graphs meet at the intermediate coordinates.

* The kernel projections of \(T,T^*\) and the relative inverse of \(T\) have entries in \(D_G\).
  The rank is integral if \(G\) is torsion-free.
* If every term of the factors is a signed group element, then on **every** group
  \[
                 \mathcal P(T)\ge0,\qquad
                 b_T(u)\le 16 n u\qquad(u>0).                       \tag{1}
  \]

In particular both conclusions apply to the square of a single such matrix.
We prove the sign on the whole positive spectrum, with no assumption that the product has closed image.

## Argument

### Factoring each component

Factor \(N_i=B_i L_i A_i\) using an intermediate list of \(r_i\) coordinates.
On each component of the graph use the following factors, allowing coordinate permutations on either side.

* For a single edge or a three-edge path the block is square and invertible over the group ring.
  In the latter case it is triangular with two nonzero monomial diagonal entries after permutations.
  Use this block for \(L_i\), with identity factors on both sides.
* For a two-edge path the block is a single column or a single row.
  Use it respectively for \(B_i\) or \(A_i\), and use one-dimensional identities for the other factors.
* Isolated rows or columns are supplied by zero rows of \(B_i\) or zero columns of \(A_i\), with no intermediate coordinate.

Thus \(B_i\) has full column rank and at most one term per row, \(A_i\) has full row rank and at most one term per column.
Both are split by group-ring matrices, since one can choose one monomial per intermediate coordinate.
The square \(L_i\) and its inverse have at most two terms per row and per column.
For signed inputs both are signed in this description, their norms and inverse norms are at most two, and
\[
                \mathcal P(L_i)=0,\qquad B_i^* B_i\ge I,\quad
                                            A_i A_i^*\ge I .        \tag{2}
\]
Indeed triangular unit diagonal operations have logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), and the signed diagonal monomials are unitary.

Put
\[
              K=A_1 B_2,\qquad T=B_1 L_1 K L_2 A_2 .
\]
In the list for \(K\), retaining occurrences before collection, every row and column has at most two terms.
For example a row of \(A_1\) has at most two terms, each meeting at most one term of \(B_2\).
The same reasoning applies to columns.
Use this list as a multigraph, so a pair of parallel edges is a cycle of length two.

### The two kernels

In a path component of \(K\) the labels can be removed by multiplying rows and columns by group elements, working along the tree.
The remaining scalar matrix has full rank on the smaller side by the unique matching on a square subpath.
The larger side, if there is one, has one extra vertex, giving a kernel line for \(K\) or \(K^*\).
This includes isolated vertices.

In a cycle all but one group label can be removed using a spanning path.
The equations determine every input from one input by monomials, and close with the equation
\[
                                 x=c g x .
\]
Here \(g\in G,\ c\ne0\).
For \(g\) of infinite order the equation has zero kernel on square summable coefficients by the cyclic Fourier transform.
For \(g\) of finite order the projection onto its solution space is a finite polynomial in \(g\), zero unless \(c^{\operatorname{ord}(g)}=1\).
The same applies on the adjoint side.
In all cases both kernel projections of \(K\) have group-ring entries, by normalizing the column of propagated solutions.
For such a column its Gram on the initial solution space is a positive scalar multiple of the identity there, since each weight is a scalar times a unitary.
The ranks are integers for torsion-free \(G\).

By the splittings for \(B_1,A_2\) and invertibility of \(L_i\), \(T\) has rank equal to that of \(K\).
In fact the splittings can be made into invertible changes of coordinates giving \(K\) with added zero rows and columns, by choosing a monomial per coordinate and eliminating the remaining terms using their disjoint supports.
Use [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) for invariance of rationality of the kernel projection under these operations, and for passage to the relative inverse.
All matrices use finitely many labels, and these assertions pass from their countable subgroup to the ambient group by the copies on right cosets.

For signed inputs [C1881 (1)](Yin_C_A1881_v1.md#statement) gives \(b_K(u)\le4 r_2 u\).
The positive singular values in trace order can only increase under \(B_1\) on the left and \(A_2\) on the right, by (2).
For the former compare the input Gram operators, and for the latter the output Gram operators.
The corresponding kernels are unchanged on the compared side, and nonzero spectral counts agree on both sides by polar decomposition.
For \(L_1,L_2\) the same comparisons cost at most two per factor by the inverse bounds.
Thus \(b_T(u)\le b_K(4u)\), proving the estimate since \(r_2\le n\).
The monotonicity here follows by comparing high spectral projections by dimension, as in [C1311](Yin_C_A1311_v1.md#statement).
It also gives \(\mathcal P(T)\ge\mathcal P(L_1 K L_2)\).

### Determinant carried by each kernel line

Keep the signed hypothesis.
Each nonzero contribution to \(\ker K\) described above can be parametrized by a column
\[
           J_i=s_i^{-1/2} W_i p_i,\qquad
       p_i=d_i^{-1}\sum_{h\in H_i}\chi_i(h)h .
\]
Here \(H_i\) is a finite cyclic subgroup of order \(d_i\), \(\chi_i\) is a character with values in \(\{\pm1\}\), and \(W_i\) has a single signed group element in each of \(s_i\) occupied coordinates and no other entries.
For a path \(H_i\) is trivial and for a cycle it is generated by the closing label \(g\).
The columns have disjoint supports in the coordinate list and \(J_i^*J_i=p_i\).
Use the analogous list for \(\ker K^*\), with parameters \(\widetilde s_i,\widetilde d_i\).
We have
\[
        \mathcal P(K)\ge
         \sum_{\ker K} \frac{\log(s_i d_i)}{2d_i}
                 +\sum_{\ker K^*}
                        \frac{\log(\widetilde s_i\widetilde d_i)}
                             {2\widetilde d_i} .                   \tag{3}
\]

On a path with both sides of equal size the scalar determinant has modulus one.
For a path with one extra input, deleting any one of the \(s_i\) inputs gives a minor with determinant of modulus one by the unique matching on the remaining pieces.
The Gram determinant on the output is \(s_i\) by Cauchy–Binet.
The extra output case is the adjoint, and an isolated vertex costs zero.

On a cycle with \(s\) inputs normalize one perfect matching to the identity.
Up to unitaries \(K\) on this component is \(I-U\), with \(U\) a cyclic permutation carrying signed group labels.
Its \(s\)-th power has diagonal entries conjugate to \(\sigma g\), with \(\sigma=\pm1\) and \(g\) the cyclic group product in this orientation.
With trace divided by \(s\), the moments of \(U\) vanish off multiples of \(s\), and at \(s k\) equal \(\sigma^k\) if \(g^k=e\) and zero otherwise.
Thus for finite order \(d\) of \(g\) the law is uniform on the \(s d\) solutions of \(z^{sd}=\sigma^d\), by the moments on the circle.
When \(\sigma^d=1\) the product of \(|1-z|\) over all these roots except one at \(1\) is \(s d\) by differentiation.
In summed trace this gives \(\log(sd)/d\), exactly the two terms in (3) since both kernels occur with the same \(s,d\).
When \(\sigma^d=-1\) there is no kernel and the contribution is \(\log(2)/d\).
When \(g\) has infinite order there is again no kernel and the contribution is nonnegative by C1881 applied to that component alone.
This proves (3).

### Restricting the triangular factors

For bounded invertible \(L\) on a finite matrix space and a projection \(q\), write
\[
        \ell_q(L)=\tfrac12\mathrm t\log(qL^*Lq+I-q).
\]
For a bounded matrix \(Y\) with closed image projection \(q\) one has
\[
 \mathcal P(LY)=\mathcal P(Y)+\ell_q(L),\qquad
             \ell_q(L)=\mathcal P(L)+\ell_{I-q}(L^{-*}),            \tag{4}
\]
where \(L^{-*}=(L^{-1})^*\).
For the first identity write \(Y=J|Y|\) with \(J^*J=p,\ JJ^*=q\).
The positive Gram of \(LY\) after filling its kernel by the identity is
\[
       (|Y|+I-p)(J^* L^*L J+I-p)(|Y|+I-p).
\]
Use ordinary determinant multiplicativity from C513 and transfer the middle logarithm from \(p\) to \(q\) by \(J\).
For the second identity eliminate the \(q\) corner of \(L^*L\).
The complementary Schur block has inverse \((I-q)(L^*L)^{-1}(I-q)\) on that corner, by the inverse block formula.
The eliminating triangular shears have logarithm zero, again by C513, giving the second identity including the sign shown.

Apply (4) first on the right by adjoints and then on the left.
Right multiplication by \(L_2\) preserves the image, so (2) gives
\[
 \mathcal P(L_1 K L_2)
      =\mathcal P(K)+\ell_{\pi_{\ker K^*}}(L_1^{-*})
                             +\ell_{\pi_{\ker K}}(L_2^{-1}).        \tag{5}
\]
We estimate the last term.
On \(\ker K\) use the isometric identification \(J=[J_i]\) from the sum of the \(p_i\) spaces.
Set \(W=[W_i]\) and \(p=\operatorname{diag}(p_i)\).
The matrix \(L_2^{-1}W\) has at most two signed terms per row since each row of \(W\) has at most one, and \(L_2^{-1}Wp\) is injective on \(p\).
Thus [C1881 (2)](Yin_C_A1881_v1.md#statement) bounds the logarithm on this restricted domain below by
\(-\sum_i\log(d_i)/(2d_i)\), using half the logarithm of its Gram matrix.
The remaining input scaling \(s_i^{-1/2}\) in \(J\) costs \(\sum_i\log(s_i)/(2d_i)\) by multiplicativity on the Gram after inserting the identity on the complement, since \(\tau(p_i)=1/d_i\).
Consequently
\[
                  \ell_{\pi_{\ker K}}(L_2^{-1})
                    \ge -\sum_i\frac{\log(s_i d_i)}{2d_i}.
\]
The same argument for \(L_1^{-*}\) uses the other kernel list.
These two bounds are paid for by (3), giving the nonnegative sign in (5) and hence (1).

## Current assessment

[Selected decision](#decision-reviewed-three-edge-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:07 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Products of two matrices with paths of length at most three, the kernel projections on both sides, integer rank for torsion-free groups, the uniform linear positive tail and the nonnegative signed integral logarithm on arbitrary groups. |
| argument | [Argument](#argument) | Three factors, effective incidence matrix, path and cycle computations, two support restrictions of the logarithm, the complementary subspace identity, stabilizer weights and transfer to the product. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Signed incidence bound (1) without stabilizers for the tail and (2) on one-dimensional character spaces for determinant corrections. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithmic multiplicativity for bounded square matrices, with triangular shears of zero logarithm. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rationality of the kernel projection under invertible operations and Gram inversion on affiliated columns. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular comparison under bounded multipliers, used with inverses on the indicated subspaces. |

### Decision reviewed-three-edge-paths

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:12 |
| status | proved |
| reason | I accept the two-factor conclusions on paths of at most three edges, including the compensation on each kernel and the linear positive tail on arbitrary groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Products of two matrices with paths of length at most three, the kernel projections on both sides, integer rank for torsion-free groups, the uniform linear positive tail and the nonnegative signed integral logarithm on arbitrary groups. |
| argument | [Argument](#argument) | Three factors, effective incidence matrix, path and cycle computations, two support restrictions of the logarithm, the complementary subspace identity, stabilizer weights and transfer to the product. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Signed incidence (1) for the positive tail and the sign on infinite-order cycles. Estimate (2) on one-dimensional character spaces for determinant corrections. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithmic multiplicativity for bounded square matrices, with triangular shears of zero logarithm. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rationality of the kernel projection under invertible operations and Gram inversion on affiliated columns. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Comparison of high spectral dimensions in the elementary comparisons and minimality section. |
| review | [R2118](../audits/reviews/Yin_R_A2118_v1.md#finding) | Independent review through (5), both kernel lists and the bounded multiplicative changes on the active supports. |
