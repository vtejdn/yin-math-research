---
author: Yin
---

# Independent review of conditional cross-side transport

Review time: 2026-12-01T23:31 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of L84 v2 and read no D27 or proposing-agent development discussion.
The complete fixed continuation was checked independently, including its scope comparisons and its final stopping boundary.
The earlier independent inspection of L84 v1 was retained only at its actual input scope; the new identities and hypotheses were checked separately.

## Inputs and scope

The target is the complete fixed [L84 v2](../../ledger/Yin_L_A0084_v2.md) at the review time.
Coverage includes equations (1)--(12), every unit and module-direction assertion, the complex-scalar shared-map case, the compressed identity coordinates and the entire stated outcome.
The actual input interfaces in L84 v1 and C193 v9 were checked.
The statements of C131 v3 and C171 were read for the two comparisons of objects and quantifiers, not invoked as recovery theorems under the new hypothesis.

## Conditional transport and compressed residuals

The complete bounded calculation is mathematically supported under the retained original-witness hypotheses.
No unresolved gap was found in the target.
This finding accepts its conditional identities and the stated location of missing arguments.
It does not prove that the additional left cyclic-field invariance suffices for rational recovery, nor does it provide an actual counterexample to that conditional assertion.

### Actual modules and the additional hypothesis

The common kernels are right affiliated modules in the actual subgroup algebra \(U_K\).
Their projections lie in \(\mathcal N(K)\), and the first fractions and adjoint-side fractions retain their actual original endpoint bases.
The second given module uses \(\Phi_i^*\), not the unstarred \(\Phi_i\).

The equivalence in (1) is correct.
Left invariance under \(B\) includes invariance under both \(h\) and \(h^{-1}\).
For the kernel projection \(q\), these give
\((1-q)hq=0\) and \((1-q)h^{-1}q=0\).
Taking the adjoint of the second identity gives \(qh(1-q)=0\), hence \(qh=hq\).
The same reasoning applies to \(\widetilde q\).
Conversely, commutation with \(h\) gives commutation with its polynomials and all actual rational inverses, and therefore with \(B\).
It follows that \(bqU_K\subseteq qU_K\) for every \(b\in B\), and similarly on the second side.
This is left multiplication of a right module, not a consequence of its right-module property alone.

The comparisons with C131 v3 and C171 are appropriately limited.
C131 v3 has a universal quantifier over finite-complex-rank test operators, a prescribed finite-dimensional witness space, a vanishing-vector condition and commutation on that space with every marked right translation.
Condition (1) supplies none of that full collection of data.
C171 requires tensor closure of a prescribed finite-dimensional witness space in the original complex tensor product.
The target does not assert an equivalence or logical independence theorem between these criteria and the two projection commutation hypotheses.

Equation (2) follows because \(bv\in Q\).
For (4), the difference of the two denominator products is
\((F_i-F_3)\delta_i q=0\), and the numerator calculation uses \(\gamma_i\) in the same way.
Only coefficients in \(B\) have been commuted with \(q\).
Equality of the restricted products does not by itself identify either image with \(Q\), or permit taking the two inverse actions on the unchanged module \(Q\).

### All fractions and transport factors are actual units

For any of the original labels, \((d_j,n_j)\) is a right \(B\)-basis of \(B+g_jB\), with \(d_j\) an actual unit.
Consequently
\[
 \beta_i+F_j\delta_i
       =d_j^{-1}(d_j\beta_i+n_j\delta_i).
\]
The column \((\beta_i,\delta_i)^{\mathsf T}\) is nonzero.
The corresponding binomial is nonzero and is a unit by the retained binomial-unit hypothesis.

More explicitly, formula (3) can be written
\[
 m_i(F_j)
   =(d_j\beta_i+n_j\delta_i)^{-1}
                  (-d_j\alpha_i-n_j\gamma_i).
\]
The coefficient change for this denominator and numerator is
\[
 \begin{pmatrix}\beta_i&-\alpha_i\\
                 \delta_i&-\gamma_i\end{pmatrix}.
\]
Its determinant is \(\alpha_i\delta_i-\beta_i\gamma_i\ne0\).
Thus the two new binomials remain a right \(B\)-basis.
This proves both the non-\(B\) assertion and the new binomial-fraction assertion without moving any coefficient through \(F_j\).

The identity \(\Phi_i=m_i(F_i)\) is the original operator identity from L84 v1.
Its derivation uses the invertible native coefficient matrices and the binomial denominators; it does not cancel possibly nonunit primitive legs.

### Ordered difference and individual kernel transport

Put \(A_X=\beta_i+X\delta_i\) and \(B_X=\alpha_i+X\gamma_i\).
Whenever the displayed denominators are units, direct multiplication gives
\[
 \begin{aligned}
 A_X[m_i(X)-m_i(Y)]
  &=-B_X-A_Xm_i(Y)\\
  &=-(B_X-B_Y)-(A_X-A_Y)m_i(Y)\\
  &=-(X-Y)[\gamma_i+\delta_i m_i(Y)].
 \end{aligned}
\]
This verifies the sign and every multiplication order in (5).

For \(Y=F_3\), the factor \(R_i=\gamma_i+\delta_i m_i(F_3)\) is an actual unit.
If \(\delta_i=0\), invertibility of \(Z_i\) gives \(\gamma_i\ne0\).
Otherwise
\[
 R_i=\delta_i[m_i(F_3)+\delta_i^{-1}\gamma_i].
\]
The bracket is a unit: writing \(m_i(F_3)=d'^{-1}n'\), its numerator is \(n'+d'\delta_i^{-1}\gamma_i\), a nonzero binomial because \(d',n'\) are right \(B\)-independent.
The same independence shows \(m_i(F_3)\notin B\).
If \(\delta_i\ne0\), the equation
\(m_i(F_3)=\delta_i^{-1}(R_i-\gamma_i)\) then shows \(R_i\notin B\).

The left factor in (5) is a unit and the right factor \(R_i\) is a unit.
Thus, as right affiliated modules,
\[
 \ker[\Phi_i-m_i(F_3)]
       =R_i^{-1}\ker(F_i-F_3).
\]
This proves (6) in its stated direction.
The image \(R_i^{-1}\ker(F_i-F_3)\) is not silently replaced by the original kernel.

Condition (7) is sufficient for the indicated substitution on \(Q\).
When \(\delta_i=0\), the added left \(B\)-invariance supplies that condition for the individual block.
For a general block, the present calculation supplies neither (7) nor a shared comparison of all target values \(m_i(F_3)\).
This is an absence of an established implication, not a proof that such an implication fails for an actual original witness.
The given adjoint-side common kernel is also not identified with a common kernel of the unstarred differences.

### Complex-scalar common maps remain a valid special case

For \(Z_i=\lambda_i Z\) with \(\lambda_i\in\mathbb C^\times\), the complex scalar commutes with the argument and cancels from the ordered fraction.
All three maps therefore coincide.
The transport factors satisfy \(R_i=\lambda_i R\), and left multiplication by a nonzero complex scalar preserves every right affiliated kernel module.
Applying (6) to both differences gives exactly
\[
 \ker(\Phi_1-\Phi_3)\cap\ker(\Phi_2-\Phi_3)=R^{-1}Q.
\]
No projection invariance under \(R\) is required for this transported-module identity.

The inverse-block relation becomes
\((\sum_i\lambda_i^{-1})Z^{-1}=0\), equivalently
\(\sum_i\lambda_i^{-1}=0\), which is consistent.
This condition is not promoted to an actual construction of an original nonmember witness.
The scalar qualification is material: an arbitrary noncentral multiplier from \(B^\times\) would not in general cancel in the same way.
The target correctly treats this as a sufficient shared-map case, not a classification of all such maps, and does not identify its unstarred kernel with \(\widetilde Q\).

### Real-label compression and surviving coordinates

The native basis matrices in the target are explicitly distinguished from the transport units.
The columns \(a_i\), rows \(b_i\), and the placements of the repeated third blocks in (9) agree with the original equations in L84 v1.
In particular \(K_E\) is \(4\) by \(3\) and \(K_F\) is \(3\) by \(4\).

Commuting the projections only through the \(B\)-entries of the native basis matrices gives
\[
 a_iq-(qI_2)a_i
     =R_i^{(0)\,-1}(-g_iq+qg_i,0)^{\mathsf T},
\]
and
\[
 b_i(\widetilde qI_2)-\widetilde q b_i
     =(-g_i\widetilde q+\widetilde qg_i,0)S_i^{(0)\,-1}.
\]
These are precisely (10)--(11), with the stated negative commutator signs.
No commutation with \(g\) or \(k\) is assumed.

Using the original equations once, the residual identities are
\[
 \mathsf e\Delta_E
   =-\mathsf e(qI_4)K_E,\qquad
 \Delta_F\mathsf f=K_F(\widetilde qI_4)\mathsf f.
\]
This verifies both signs and dimensions in (12).

For the coordinate identities, commute \(q\) only through the entries of the columns \(x,y\), and \(\widetilde q\) only through those of the rows \(\xi,\eta\).
This gives, in the correct distinct orders,
\[
 q=\mathsf e(qI_4)x,\quad
 uq=\mathsf e(qI_4)y,\quad
 \widetilde q=\xi(\widetilde qI_4)\mathsf f,\quad
 \widetilde q u=\eta(\widetilde qI_4)\mathsf f.
\]
Neither projection has been moved through the actual endpoint vectors.
Retaining these coordinates does not make the compressed row and column solutions of the original label equations: that requires the corresponding residual products to vanish.
The target makes no unsupported assertion that they vanish or are nonzero.

### Complete conclusion and limits

All equations and all stated special cases in the fixed continuation have been checked.
The additional hypothesis removes the specified coefficient action obstruction.
The individual fractional transports and the shared-map special case are valid.
The remaining non-\(B\) transport action and the external-label residuals have not been controlled in this calculation.

Accordingly no conditional rational-recovery theorem, counterexample, stack injectivity, cross-side orthogonality or new trace estimate is accepted here.
The result is the complete bounded conditional calculation at its stated stopping boundary.
The inspection paragraph is understood as pending adoption by the responsible main agent, not as evidence for a mathematical conclusion.
No numerical computation, formal proof verification or new review of unrelated foundations is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [L84 v2 complete continuation](../../ledger/Yin_L_A0084_v2.md) | Entire fixed text, equations (1)--(12), all unit and module assertions, special cases, coordinate identities, outcome and inspection boundary. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Additional hypothesis](../../ledger/Yin_L_A0084_v2.md#exact-additional-hypothesis-and-its-scope) | Actual first and adjoint-side common kernels; equivalence of projection commutation and left B-invariance; exact comparisons with the local and tensor criteria. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Coefficient action](../../ledger/Yin_L_A0084_v2.md#what-the-additional-invariance-actually-removes) | Equations (2)--(4), all m_i(F_j) denominators, non-B binomial fractions and the limitation of inverse substitution on the unchanged module. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Individual inverse transport](../../ledger/Yin_L_A0084_v2.md#the-exact-inverse-transport-still-required) | Ordered difference identity, actual R_i units, exact kernel transport, sufficient inclusion (7), the delta_i=0 case and the adjoint/unstarred distinction. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Common-map special case](../../ledger/Yin_L_A0084_v2.md#the-common-map-special-case-is-retained) | Nonzero complex scalar multiples, transported common kernel (8), inverse-sum compatibility and the stated limits of this special case. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Real-label compression](../../ledger/Yin_L_A0084_v2.md#compressing-the-real-label-equations-leaves-group-commutators) | Actual K_E,K_F block placements, equations (9)--(12), both residual signs and all four surviving identity coordinates. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Exact stopping boundary](../../ledger/Yin_L_A0084_v2.md#outcome-and-exact-stopping-boundary) | Valid conditional calculation; neither a proof of sufficiency nor an actual counterexample to the additional hypothesis; no added invariance assumptions. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [L84 v1 actual bases](../../ledger/Yin_L_A0084_v1.md#original-planes-and-their-actual-two-by-two-blocks) | Retained original mixed labels, right and left endpoint bases, native coefficient matrices and binomial-unit hypotheses. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [L84 v1 inverse-block relation](../../ledger/Yin_L_A0084_v1.md#the-four-by-four-coefficient-matrix) | Exact inverse-sum relation used to assess the complex-scalar common-map instance. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [L84 v1 actual coordinates](../../ledger/Yin_L_A0084_v1.md#the-actual-coordinates-of-the-identity-and-the-detected-element) | Actual first-side columns and second-side rows representing 1,u; their coefficient directions. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [L84 v1 fractions and labels](../../ledger/Yin_L_A0084_v1.md#individual-operator-pairings-and-the-retained-label-equations) | Original ordered fractional identity, actual adjoint fractions, unit derivation without cancelling primitives, and K_E,K_F. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [L84 v1 missing connection](../../ledger/Yin_L_A0084_v1.md#the-missing-connection-to-the-two-common-kernel-stacks) | Earlier left coefficient-action gap and correctly restricted absence of an established shared transform. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [Accepted C193 v9 input](../../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels) | Accepted original-witness scope and actual common-kernel input, not a new whole-proof finding about C193 v9. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [C193 v9 common kernel](../../claims/Yin_C_A0193_v9.md#a-nonmember-forces-a-common-kernel-not-just-two-separate-kernels) | Actual simultaneous right module in U_K and kernel preservation under subgroup embedding. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [C193 v9 shared transform](../../claims/Yin_C_A0193_v9.md#the-shared-fractional-coefficients-give-one-common-transform) | Exact previously proved shared-coefficient kernel transport and its conditions; not presumed for arbitrary Z_i. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [C193 v9 second endpoints](../../claims/Yin_C_A0193_v9.md#what-is-and-is-not-used-from-the-second-endpoints) | Actual adjoint-flipped endpoint fractions, inverse labels and the retained cross-side limitation. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [C131 v3 statement](../../claims/Yin_C_A0131_v3.md#statement) | Comparison only: finite-rank test operators, all marked translations, finite witness space and prescribed vanishing vector. |
| [Conditional transport and compressed residuals](#conditional-transport-and-compressed-residuals) | [C171 statement](../../claims/Yin_C_A0171_v1.md#statement) | Comparison only: tensor closure on the prescribed finite-dimensional original witness space; no application of its recovery criterion. |
