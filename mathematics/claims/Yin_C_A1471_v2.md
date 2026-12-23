---
author: Yin
---
# Passing logarithmic integrability through ordered quotients at a finite rank denominator

For the quotients below the kernel may have several simple blocks and nonintegral ranks.
The denominator stays unchanged.
The logarithmic bound uses the whole matrix of terms at equality in an affiliated corner.
It avoids a determinant cost for choosing compatible homogeneous units at all sites.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C1469](Yin_C_A1469_v1.md#statement) with the [block decomposition of C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) and the [equal-level comparison of C1425](Yin_C_A1425_v1.md#levels-and-ordered-cosets).

### Revision of the level comparison

I retained the [statement of v1](Yin_C_A1471_v1.md#statement) and supplied a proof of the local assertion by spectral projections on the rows.
The [new comparison](#equal-levels-with-arbitrary-affiliated-coefficients) works for arbitrary affiliated coefficients, allowing infinite regularized integrals.

## Statement

### Quotients and kernels

We use the following two conditions on an order on \(Q\), denoted by (i) and (ii).

1. In a right-invariant total order on \(Q\), every nonempty proper lower segment has amenable stabilizer for the right action.
2. All finite comparisons recur at both ends as in [C1469, (1)](Yin_C_A1469_v1.md#order-and-division).

Both conditions pass to finite-index subgroups in the restricted order.
Suppose \(N\lhd G\) are discrete groups, \(Q=G/N\) has such an order and \(Q\) belongs to the [class of C1466](Yin_C_A1466_v1.md#maximality-under-an-independence-condition).
For a conjugation-stable subfield \(k\subseteq\mathbb C\), use [the rank denominator and actual closures of C1436](Yin_C_A1436_v1.md#statement).
Let \(\mathrm{DC}_k(J)\) mean finiteness of the integral of the logarithm on the positive singular values of every finite matrix over \(kJ\), using the sum of regular traces on the diagonal.

If \(d_k(N)<\infty\), then
\[
      d_k(G)=d_k(N),\qquad D_N=R_N\ \Longrightarrow\ D_G=R_G,\qquad
                   \mathrm{DC}_k(N)\iff \mathrm{DC}_k(G).             \tag{1}
\]
The intermediate map \(R_N*Q\to R_G\) is stably flat.
For \(k=\mathbb Q\) the last equivalence in (1) is the individual integral matrix question by clearing scalar denominators.
The finiteness of the denominator is required only on the kernel.
No order on \(N\), splitting of the extension or bound on the number of blocks is assumed apart from this finiteness.

### A bound in one corner

Let \(p\ne0\) be any projection in \(\mathcal N(N)\).
Suppose \(R=F*Q\) is represented in \(pU_Gp\) by a division ring \(F\subseteq pU_Np\) with identity \(p\) and homogeneous units \(v_s\) whose terms lie in \(U_N\dot s\), where \(\dot s\) are group lifts.
Use \(v_1=p\), with inverses homogeneous of the inverse degrees.
Use (i) and (ii) here without requiring the group class.
Let \(D\) be the series division ring of C1469 for \(R\).
Every written rational expression over \(R\) with nonzero inverse inputs in \(D\) evaluates in \(pU_Gp\).
Every nonzero series value yields a corner unit, so normalized regular rank dominates the division rank.
For \(Q\) in the group class these ranks agree and the generated division ring is the actual corner division closure.

Write \(L_\pm\) for the trace integrals of \(\max(0,\pm\log t)\) on positive singular values, and \(\ell_p\) for the ordinary logarithm in the corner counting its kernel.
Use the restricted group trace here, without normalization.
Assume for this bound that the homogeneous terms of \(R\) belong to the [logarithmic ring](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For the evaluation \(T\) of an expression with nonzero series value take a leading expression as in C1469 and form the labeled realization
\[
                      W=\begin{pmatrix}P&B\\ C&A_0\end{pmatrix},
                      \qquad T=A_0-CP^{-1}B .                        \tag{2}
\]
Write \(W_0\) for the matrix retaining just terms at equality of levels, before any normalization of rows and columns.
Then \(W_0\) is invertible over \(R\), \(T\) is a logarithmic unit in the corner and
\[
 \ell_p(T)\ge\ell_p(W_0)-\ell_p(P),\qquad
 L_+(T^{-1})\le L_+(T)+L_+(P)+L_+(W_0^{-1}).                         \tag{3}
\]
Only the finitely many entries used for each inversion need be tested for these inequalities as detailed below.

## Argument

### Finite-index subgroups

For any subgroup \(H\), extend a nonempty proper lower segment of \(H\) to its downward closure in \(Q\).
This is proper because every point of \(H\) outside the segment is strictly above the segment.
Its stabilizer contains the original stabilizer in \(H\), giving (i).

For (ii) first work at \(1\), on the lower side.
Take a finite-index normal subgroup \(K\) of \(Q\) contained in \(H\), using the kernel of the action on the finite coset space for \(H\) of finite index.
In \(Q/K\) consider the set of colors \(\gamma\) with the following property.
For every finite \(F\subset Q\) and bound \(b\in Q\), some \(z\le b\) of color \(\gamma\) satisfies \(z a<z a'\) exactly when \(a<a'\) for \(a,a'\in F\).
This set is nonempty by finiteness of the colors and (ii), since finitely many requirements can be combined by taking the union of the finite sets and the least bound.

It is closed under products.
For colors \(\alpha,\beta\) in the set and a given \(F,b\), first choose \(h\) of color \(\beta\) preserving the comparisons on \(F\).
Then take \(z\) of color \(\alpha\) preserving those on \(hF\) and satisfying \(z\le b h^{-1}\).
Now \(z h\) has the desired property for \(F,b\) and color \(\alpha\beta\).
Thus the identity color occurs by taking powers.
For \(x\in H\), use the identity color on \(xF\) and with bound \(b x^{-1}\), giving the required \(z x\in H\) below \(b\).
Reverse the inequalities for the upper side.
This proves inheritance.

### Equal levels with arbitrary affiliated coefficients

Use the finite matrix \(A\), the subgroup \(K\), the terms \(a_e g_e\) with \(a_e\in U_K\) and the level hypotheses of [C1425, (5)](Yin_C_A1425_v1.md#levels-and-ordered-cosets).
Let \(A_0\) retain the terms at equality.
We claim that \(\Phi_A(t)\ge\Phi_{A_0}(t)\) holds in \([0,+\infty]\) without an integrability assumption on any coefficient.
Here \(\Phi_A(t)\) is the sum trace of \(\log(1+t A^*A)\), for \(t>0\).

For each row \(i\) put \(H_i=\sum_{e=(i,j)} a_e a_e^*\), summing all terms in that row in the affiliated algebra.
Let \(E_m\) be diagonal with entries \(\mathbf 1_{[0,m]}(H_i)\).
The projections lie over \(K\) and the sum trace of \(1-E_m\) tends to zero.
Every compressed coefficient is bounded by \(\sqrt m\) since
\[
      (E_m)_{ii}a_e a_e^*(E_m)_{ii}\le (E_m)_{ii}H_i(E_m)_{ii}
                                                   \le m(E_m)_{ii}.
\]
Thus C1425 applies to \(E_m A\), and its retained matrix is \(E_m A_0\).

For \(s>0\) write \(n_X(s)\) for the trace of the spectral projection of \(|X|\) on \((s,\infty)\).
The [product and sum tail comparisons of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) give
\[
          n_{E_m X}(s)\le n_X(s)
                \le n_{E_m X}(s)+\mathrm t(1-E_m).
\]
Use product thresholds \(1,s\) for the first inequality and sum thresholds \(s,0\) on \(E_m X+(1-E_m)X\) for the second, bounding the rank of the last term by its output projection.
Integrating the tails against \(2ts/(1+ts^2)\,ds\) gives \(\Phi_X(t)\).
Consequently
\[
   \Phi_A(t)\ge\Phi_{E_m A}(t)\ge\Phi_{E_m A_0}(t),\qquad
                    \Phi_{A_0}(t)\le\liminf_m\Phi_{E_m A_0}(t)
\]
by Fatou's lemma.
This proves the claim.
In particular logarithmic entries of \(A\) suffice for logarithmic entries of \(A_0\), since finiteness at \(t=1\) controls the positive logarithm and conversely.
Here the matrix and entry conditions are equivalent by finite sums and coordinate compression, or by the same tail comparisons.

### Finite calculations in a corner

Use the proof of [C1469](Yin_C_A1469_v1.md#homogeneous-terms-and-the-opposite-action) with the analytic component of the tuple replaced by the corner evaluation.
All identities leading to the finite expressions there use only the crossed product, ring operations and the two inverse equations of previously inverted elements, including nonzero polynomials.
In particular the replacement of bounded series is in the universal ring inverting those polynomials.
The errors in passing an upper part through an expression are obtained by these identities and operations on the errors of its children.
The final sum of upper parts is imposed as a polynomial linear identity on the replacements.
Neither vanishing of the analytic value of a formal zero nor any additional relation in the analytic component is used.
Thus the same induction works as soon as the analytic unit test for nonzero coefficients is proved, starting with polynomials by the same test without auxiliary inversions.

For row labels \(r_i\) and column labels \(t_j\), keep the term \((W_{ij})_{r_i^{-1}t_j}\) in each position of \(W_0\).
The matrix
\[
             \operatorname{diag}(v_{r_i})\,W_0\,
                               \operatorname{diag}(v_{t_j}^{-1})      \tag{4}
\]
is over \(F\).
The [block arithmetic in C1469, (6)](Yin_C_A1469_v1.md#passing-to-the-affiliated-algebra) works with identity \(p\) and these units.
At a multiplication, equality in the resulting comparison requires equality in both factors and \(v_h^{-1}v_h=p\) cancels at each matching label.
Consequently the auxiliary part of (4) is invertible over \(F\) and its Schur complement for an expression from \(x\) to \(y\) with coefficient \(c\) is \(v_x c v_y^{-1}\).
For nonzero coefficient this proves invertibility of (4) over \(F\) and hence of \(W_0\) over \(R\).
No determinant comparison is made across (4), whose multipliers need not be unitary.

Apply [C1425, (5)](Yin_C_A1425_v1.md#levels-and-ordered-cosets) to \(W\) in the full group.
The row and column levels at \(g\) are \(r_i\bar g,t_j\bar g\) in \(Q\).
Terms of a fixed degree have constant comparison throughout their displacement coset.
The rank of \(W\) therefore dominates the rank of \(W_0\), which is the size times \(\tau(p)\).
This is already the maximum for a matrix supported on the corner, so \(W\) is invertible in that corner.
The same reasoning applies to \(P\) using its auxiliary labels.
Thus \(T\) is invertible there, proving the unit test and completing the tuple induction.

For every matrix over \(R\), elimination on a submatrix of maximum division rank now gives the lower bound on normalized rank.
If \(Q\) belongs to the group class, the coset independence in C1469 gives equality by [C1466](Yin_C_A1466_v1.md#maximality-under-an-independence-condition).
The common border argument in [C1469](Yin_C_A1469_v1.md#matrix-and-group-consequences) identifies the actual corner closure.

For the logarithmic assertion the same comparison of C1425 gives
\[
                            \Phi_W(t)\ge\Phi_{W_0}(t).
\]
The integrand \(\log(1+t s^2)\) is zero on the kernel.
Thus the comparison in the full algebra gives exactly the corner comparison with the restricted trace.
Both ranks are full in the corner.
Passing to ordinary logarithms by subtracting the common rank times \(\log t\), dividing by two and letting \(t\) increase gives
\(\ell_p(W)\ge\ell_p(W_0)>-\infty\).
Indeed the inverse of \(W_0\) has entries in the logarithmic ring by its membership in matrices over \(R\).
The same argument for \(P\) and its retained submatrix gives a logarithmic inverse.
Now [Schur multiplicativity in the finite trace convention of C1437](Yin_C_A1437_v1.md#polynomial-pivots) yields the first inequality of (3).
The second follows from \(L_+(T^{-1})=L_+(T)-\ell_p(T)\), \(\ell_p(P)\le L_+(P)\) and \(-\ell_p(W_0)\le L_+(W_0^{-1})\).

For local use the second inequality only needs \(W\) with logarithmic entries, the retained \(W_0\) with logarithmic inverse in the corner and \(P\) already a logarithmic unit there.
Indeed the [projection argument](#equal-levels-with-arbitrary-affiliated-coefficients) gives \(\Phi_W\ge\Phi_{W_0}\) and logarithmic entries of \(W_0\) under this hypothesis on the sum in each entry of \(W\).
Apply the same equal-rank limit and Schur factorization.
These conditions may be imposed on the specified matrices in (2) even when no global integrability of \(R\) is given.
With an empty \(P\) the auxiliary logarithms are zero.

### Passing through the blocks

Use the matrix units of [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) for \(R_N*Q\).
In an orbit of primitive central idempotents of \(R_N\), take a minimal projection \(p\) in a representative block \(z\).
The corner input is the crossed product of \(F=pR_Np\) by the stabilizer \(H\) of \(z\), with units \(a_q\dot q\) and homogeneous inverses as there.
This \(H\) has finite index because \(R_N\) has finite length.
It inherits the class by [C1467](Yin_C_A1467_v1.md#subgroups-and-the-two-rank-tests) and both order conditions by the preceding argument.
Use the preimage of \(H\) in \(G\) for the corner calculation, preserving all spectral laws under inclusion since the right cosets give copies.
This gives a division ring on each actual corner, with stable flatness over the corresponding crossed product by C1467 and the coset independence of C1469.
The [reassembly in C1436](Yin_C_A1436_v1.md#reassembling-the-blocks) consequently proves the rank denominator, closure and stable flatness assertions.
It uses only the actual division ring description on the corners and the stable flatness there.

Assume \(\mathrm{DC}_k(N)\).
Then \(R_N\) lies in the logarithmic ring by [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), so the entire crossed product in the actual group belongs to that ring.
Every nonzero member of each corner division ring is obtained by a rational expression over its corner input and has a logarithmic inverse by (3).
Each member itself is logarithmic by addition and multiplication starting with the inputs and using these inversions.
The reassembled ring \(R_G\) is generated by the crossed product and these corner rings, using the matrix units in the crossed product.
It is therefore logarithmic, giving \(\mathrm{DC}_k(G)\) by C516.
Restriction gives the reverse implication.

## Current assessment

[Selected decision](#decision-reviewed-projected-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:12 |
| status | open |
| reason | The revised comparison and the whole proof await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order restrictions at finite index, logarithmic inequality on arbitrary corners and determinant class at a finite rank denominator. |
| argument | [Argument](#argument) | Return colors in a finite quotient, realization in a projected algebra, spectral projection comparison for arbitrary affiliated coefficients and block reassembly. |
| dependency | [C1469](Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) | Division on series, finite leading expressions, matrix realization and coset independence. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Equal-level rank and logarithmic comparison for affiliated coefficients. |
| dependency | [C1466](Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Maximality on the group class. |
| dependency | [C1467](Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | Heredity and stable flatness of each corner division ring. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Block decomposition and reassembly under the finite denominator hypothesis. |
| dependency | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Logarithmic ring and Schur rules with finite trace. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Criterion for determinant class through the regular closure. |
| support | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring convention. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Sum and product inequalities for spectral tails after a row compression. |

### Decision reviewed-projected-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:16 |
| status | proved |
| reason | I accept the proof after R1428. The spectral projection argument resolves the [local issue in v1](../audits/reviews/Yin_R_A1427_v1.md#the-local-qualification) by comparing the retained entries before passing to the logarithmic limit. Finite-index recurrence and the corner calculation then apply on every orbit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order restrictions at finite index, logarithmic inequality on arbitrary corners and determinant class at a finite rank denominator. |
| argument | [Argument](#argument) | Return colors in a finite quotient, realization in a projected algebra, spectral projection comparison for arbitrary affiliated coefficients and block reassembly. |
| dependency | [C1469](Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) | Division on series, finite leading expressions, matrix realization and coset independence. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Equal-level rank and logarithmic comparison for affiliated coefficients. |
| dependency | [C1466](Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Maximality on the group class. |
| dependency | [C1467](Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | Heredity and stable flatness of each corner division ring. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Block decomposition and reassembly under the finite denominator hypothesis. |
| dependency | [C1437](Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Logarithmic ring and Schur rules with finite trace. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Criterion for determinant class through the regular closure. |
| support | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring convention. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Sum and product inequalities for spectral tails after a row compression. |
| review | [R1428](../audits/reviews/Yin_R_A1428_v1.md#finding) | Independent inspection of v2 including the new projection argument, local and global bounds and all block conclusions. |
