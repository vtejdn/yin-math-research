---
author: Yin
---

# Pairing the last losses of a transpose-skew pencil

<a id="statement"></a>
## Removing the odd cutoff

Use [the strict algebraic pencil and the two projected spaces](Yin_C_F0509_v1.md#statement) there with (L-off), (D-trunc) and any coupling.
For an active pencil let \(p=2r-1\), where \(r\) is the smallest rank of an active coefficient over the field.
Use the same sites \(T,O\), and write \(\mathcal B=(M^{-1})_{O,O}\) on sizes where \(M\) is invertible over the field.
No principal inverse is needed.

Suppose on the sizes under consideration there is an invertible matrix \(S\) on the ordinary coordinates, with entries of bounded polynomial degree in a fixed list of field elements, such that, in measure on each bounded disk using all sheets,
\[
  \frac1n\log^+\big(\|S\|+\|S^{-1}\|\big)\longrightarrow0,\qquad
  \frac1n\log^+\|E+E^{\mathsf T}\|\longrightarrow0,\quad
                                E=\mathcal B S^{-1}.                   \tag{1}
\]
Use \(\log^+0=0\).
The matrix may depend on the size and sample, with its expressions fixed across all levels and sheets at that size.

Almost surely on such paths and sizes there is an allowed choice of \(X,Y\) for the strict comparison with
\[
     C=\pi_{X^\perp}M^{-1}|_{Y^\perp},\qquad
          \frac1n\log^+s_p^\downarrow(C)\longrightarrow0
                 \quad\text{in every finite }L^v_{\rm loc},\ v\ge1,    \tag{2}
\]
using the maximum absolute error over sheets.
Consequently its comparison holds with the smaller cutoff \(p-1=2r-2\), using \(J_0=0\).
For \(r=1\) this gives
\[
                \frac1n\log|\det M|-b_n\longrightarrow q l
                  \quad\text{in all these norms}                       \tag{3}
\]
for real scalars \(b_n\) common to the entire base and all sheets.
The conclusions apply on any subsequence satisfying the hypotheses.

One sufficient condition for (1) is that the full matrix \(M\) becomes transpose-skew after left multiplication by a block diagonal matrix on the sites, whose ordinary restriction satisfies the degree and size conditions on \(S\).
In particular use unit phases \(u_i\), signs \(\sigma_j\) on the active letters and an invertible channel matrix \(S_0\) over the field with
\[
 \begin{split}
        & (U W_j U^{-1})^{\mathsf T}=\sigma_j U W_j U^{-1},
                  \qquad U=\operatorname{diag}(u_i),\\
        & (S_0 A_0)^{\mathsf T}=-S_0 A_0,\qquad
          (S_0 A_j)^{\mathsf T}=-\sigma_j S_0 A_j.                    \tag{4}
 \end{split}
\]
Here \(U\) is independent of level and \(S_0\) is fixed across sizes.
These are the skew signs in [the compatibility test](Yin_C_F0424_v1.md#statement).

For [the general affine realization](Yin_C_F0510_v1.md#statement), assume on the sizes where its numerator polynomial is nonzero that each noisy strict block satisfies (1) with \(r=1\), or is equivalent by fixed invertible algebraic channel changes on the two sides to a level-independent tuple.
Then along those sizes the projective probabilities converge almost surely to the free Brown probability under the stated pathwise conditions.
On exact sizes this gives ordinary weak convergence on the plane, including arbitrary dependence across sizes.
If the hypotheses are met only on a subsequence the assertion applies there.
For general \(r\), in testing the same criterion for a block satisfying (1) we can use \(2r-2\) terms with the spaces chosen below.
No implication from closeness of the input phases alone to the second bound in (1) is asserted.

<a id="pairing"></a>
## Choosing the second space

Take the level-independent ordinary \(V\) of dimension \(o(n)\) given by the strict comparison, in its first orientation.
Use the following spaces in full coordinates,
\[
                      X=\mathcal T\oplus V,\qquad
                      Y=\mathcal T\oplus S^*\bar V .
\]
They have dimension sum \(o(n)\).
For the second space use a fixed basis of \(V\) as columns of a matrix \(F\).
The ordinary rows generating the adjoints are the rows of \(F^{\mathsf T} S\).
They have bounded entry degrees, and their exterior product has degree \(O(\dim V)=o(n)\) in the fixed generators.
The remaining basis vectors are constant.
Thus both spaces satisfy the [simultaneous exterior requirements](Yin_C_F0508_v1.md#statement).

On the ordinary coordinates \(S\) takes \((S^*\bar V)^\perp\) bijectively onto \(\bar V^\perp\).
Writing \(P=\pi_{V^\perp}\), we have \(\bar P=P^{\mathsf T}=\pi_{\bar V^\perp}\).
Thus the compression \(C\) is the restriction of \(P E P^{\mathsf T}\) to \(\bar V^\perp\) composed on the right with that bijection, with zero rows outside the image coordinates suppressed.
With \(s_i^\downarrow\) in decreasing order, put \(D=P E P^{\mathsf T}\).
Then
\[
     s_i^\downarrow(C)\le\|S\|s_i^\downarrow(D),\qquad
     s_i^\downarrow(D)\le\|S^{-1}\|s_i^\downarrow(C)
\]
through the dimension of \(C\), since restricting \(D\) discards only kernel directions.
The skew part \(D_-=(D-D^{\mathsf T})/2\) has paired positive singular values by [the complex skew form](../audits/literature/You61/Yin_U001.md#skew-congruence).
Consequently \(s_p^\downarrow(D_-)=s_{p+1}^\downarrow(D_-)\), also when both are zero, since \(p\) is odd and the dimensions eventually exceed \(p+1\).
Using \(\|D-D_-\|\le\|E+E^{\mathsf T}\|/2\) twice yields
\[
    s_p^\downarrow(C)\le\|S\|
           \left(\|S^{-1}\|s_{p+1}^\downarrow(C)+\|E+E^{\mathsf T}\|\right).
\]

Apply the strict comparison with the very same \(X,Y\) at cutoffs \(p\) and \(p+1\), keeping the actual minor term.
Subtract to get \(n^{-1}\log^+s_{p+1}^\downarrow(C)\to0\) in every indicated norm.
Hence (1) gives (2) first in measure.
The difference of \(J_p(C)/n\) and \(J_{p-1}(C)/n\) has the centered exponential bounds from the simultaneous exterior estimates, including at order zero.
Apply [the fixed exponent criterion](Yin_C_F0506_v1.md#limit) to conclude (2).
Subtract this one term in the strict comparison and use its scalar approximation to obtain (3) when \(r=1\).

<a id="forms"></a>
## Exact forms and block assembly

An invertible skew matrix has skew inverse by transposition.
If \(S_{\rm full} M\) is skew with \(S_{\rm full}\) invertible and site block diagonal, then \(E\) is precisely the ordinary principal restriction of \((S_{\rm full} M)^{-1}\) for \(S=(S_{\rm full})_{O,O}\).
The same skew identity for \(E\) only requires the ordinary multiplier invertible.
Indeed \(M^{-\mathsf T} S_{\rm full}=-S_{\rm full}^{\mathsf T}M^{-1}\) by multiplying the skew identity on the two sides.
Taking the ordinary block gives \(\mathcal B^{\mathsf T}S=-S^{\mathsf T}\mathcal B\), hence \((\mathcal B S^{-1})^{\mathsf T}=-\mathcal B S^{-1}\).
In (4), \((U\otimes S_0)M(U^{-1}\otimes I_q)\) is skew by the coefficient signs.
Congruence by \(U\otimes I_q\) gives the desired form with \(S_{\rm full}=U^2\otimes S_0\).
The norms of \(S,S^{-1}\) are bounded on regular compact sets, which exhaust each disk up to null sets.
The entries have bounded degree on adjoining those of \(S_0\) to the list.

For a strict block equivalent to a constant tuple, the normalized log determinant minus the free log with channel weight is exactly constant in the parameter.
Indeed both sides acquire the log absolute determinants of the same two basis factors.
For the free assertion this follows also by applying [fixed-law determinant convergence](Yin_C_F0385_v17.md#statement) at each fixed regular level on auxiliary GUE inputs, with no shrunk subspace and no supported-line obstruction.
The finite constant tuple has nonzero determinant on the sizes under consideration by field invertibility of the block.
Thus the [block comparison](Yin_C_F0510_v1.md#comparison) reduces the full difference of potentials to a scalar up to the stated local errors when all varying noisy blocks satisfy (3).
Apply the [centering and Laplacian argument](Yin_C_F0510_v1.md#centering).
For the general cutoff change use (2) in the same argument.

## Current assessment

[Selected decision](#decision-paired-reviewed)

## Assessment history

### Decision paired-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:26 |
| status | open |
| reason | The adjoint row convention permits paired projections on a skew inverse. Even positive singular multiplicities then lower the projected cutoff by one. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pairing and Brown limits](#statement) | Lower cutoff, exact signs, affine application and pathwise scope. |
| argument | [Paired projections](#pairing) | Proof beginning with the algebraic row space and the singular comparison. |
| support | [Skew form and assembly](#forms) | Exact gauge, level-independent blocks and convergence. |
| dependency | [The strict algebraic pencil and the two projected spaces](Yin_C_F0509_v1.md#statement) | Common ordinary subspace, two adjacent cutoffs and small minor approximation. |
| support | [The compatibility test](Yin_C_F0424_v1.md#statement) | Sign convention for (4) only. |
| dependency | [The general affine realization](Yin_C_F0510_v1.md#statement) | Input and projected residual criterion. |
| dependency | [Simultaneous exterior requirements](Yin_C_F0508_v1.md#statement) | Exterior condition for the second space and centered exponential estimate. |
| dependency | [The complex skew form](../audits/literature/You61/Yin_U001.md#skew-congruence) | Youla, equations (2)–(3) for positive singular multiplicities, used at the checked scope. |
| dependency | [The fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence in measure implies local norm convergence here. |
| dependency | [Fixed-law determinant convergence](Yin_C_F0385_v17.md#statement) | Identity under channel equivalence using Gaussian limits. |
| dependency | [Block comparison](Yin_C_F0510_v1.md#comparison) | Assembly at a common sheet. |
| dependency | [Centering and Laplacian argument](Yin_C_F0510_v1.md#centering) | Weak convergence when differences of potentials are constant up to small errors. |

### Decision paired-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:32 |
| status | proved |
| reason | Projection in the two matched spaces preserves skew pairing up to the stated factors. The review checked the transpose calculation also when the full multiplier is singular on eliminated sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pairing and Brown limits](#statement) | Lower cutoff, exact signs, affine application and pathwise scope. |
| argument | [Paired projections](#pairing) | Proof beginning with the algebraic row space and the singular comparison. |
| support | [Skew form and assembly](#forms) | Exact gauge, level-independent blocks and convergence. |
| dependency | [The strict algebraic pencil and the two projected spaces](Yin_C_F0509_v1.md#statement) | Common ordinary subspace, two adjacent cutoffs and small minor approximation. |
| support | [The compatibility test](Yin_C_F0424_v1.md#statement) | Sign convention for (4) only. |
| dependency | [The general affine realization](Yin_C_F0510_v1.md#statement) | Input and projected residual criterion. |
| dependency | [Simultaneous exterior requirements](Yin_C_F0508_v1.md#statement) | Exterior condition for the second space and centered exponential estimate. |
| dependency | [The complex skew form](../audits/literature/You61/Yin_U001.md#skew-congruence) | Youla, equations (2)–(3) for positive singular multiplicities, used at the checked scope. |
| dependency | [The fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence in measure implies local norm convergence here. |
| dependency | [Fixed-law determinant convergence](Yin_C_F0385_v17.md#statement) | Identity under channel equivalence using Gaussian limits. |
| dependency | [Block comparison](Yin_C_F0510_v1.md#comparison) | Assembly at a common sheet. |
| dependency | [Centering and Laplacian argument](Yin_C_F0510_v1.md#centering) | Weak convergence when differences of potentials are constant up to small errors. |
| review | [Independent review](../audits/reviews/Yin_R_F0515_v1.md#finding) | All cutoff and Brown conclusions with the stated gauge or the quantitative inverse assumptions. |
