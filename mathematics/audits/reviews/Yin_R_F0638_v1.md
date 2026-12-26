---
author: Yin
---

# Independent review of the mixed derivative at a rank-one letter

## Finding

At 2026-12-26T16:43 UTC an isolated agent with no role in proof development checked the complete [candidate of 2026-12-26T16:38](../../claims/Yin_C_F0634_v1.md#statement), including its direction estimate and physical application.
The review began with the fixed proof and its mathematical inputs, without development discussion, author defenses or prior review findings.

**Verdict.** The argument establishes (3) and (10) with their separate hypotheses and the stated application for each eligible member.
I found no mathematical gap or missing direct source in this deduction.
I checked the cited results at the interfaces used here, taking the simultaneous prescription with its stated array hypotheses as an input.
This finding does not independently certify its entire probabilistic dependency chain or establish convergence in Axis B.

### Recovering the two derivatives

In the expansion with \(\lambda f g\), three columns from \(D_x+D_y\) are dependent at every argument, so the coefficients of both \(1\) and \(\lambda\) have total degree at most two in the primary variables.
Thus each mixed coordinate derivative is exactly a four-corner difference, even if some corners are singular.
Summing against \(x_j y_k\) gives the factor \(4\sqrt{pb}\) by Cauchy–Schwarz.
Condition (1) kills the two trace terms of \(F_x\) and both summands of \(B_x\).
Since \(F(0,0)=1\), the surviving identity is \(B_{xy}=P_{xy}-B(0,0)F_{xy}\), giving (4).

For (5), the rectangular determinant identity applies because \(U\operatorname{diag}(1,1,\lambda)V=D_y+\lambda f g\).
The only quadratic entry of \(H_t\) is \(\alpha_y Z_t\beta_y\).
Boolean reduction adds its diagonal as one linear form to the four ordinary linear entries.
The unreduced difference uses only four further linear forms
\[
       \alpha_y Z_t E_i,\quad \alpha_y Z_t v,\quad
       u Z_s\beta_y,\quad R_i Z_s\beta_y .
\]
The Boolean estimate therefore applies with \((h,l,k,d)=(1,9,0,6)\), padding with zeros if necessary.
The degree bound follows from a determinant of order three with entries of weight at most two.
At most five exclusions depend on the square-free quadratic alone.
Together with the five linear forms from \(H_t\) and (6) this costs at most \(10+2p\) common conditions.
The four difference forms enter the polynomial without being set to zero.
One deletion set of bounded size works for both coefficients of \(\lambda\), and the imposed diagonal condition removes the entire discrepancy in their first derivatives at zero.
Now \(B_y=P_y-B(0,0)F_y\) gives the asserted loss \(m\).

### Cancellation and the direction estimate

For \(Z=Z_s\), (1) gives \(D_x Z f=\delta\beta_x\) and \(g Z D_x=\gamma\alpha_x\).
Both terms in the second derivative of the inverse have a plus sign.
Together they leave \(\gamma\delta(\alpha_y Z\beta_x+\alpha_x Z\beta_y)\), since the other terms contain \(R_h Z\beta_x\) or \(\alpha_x Z E_h\).
Expand \(Z-Z_t\) with \(Z_t\) next to the varying \(y\)-row or column.
The pure \(Z_t\) terms vanish by \(\alpha_y Z_t f=g Z_t\beta_y=0\) in (7) and by (6) in (8).
In \(-\xi_0 B_y-B_{xy}\) the coefficients of \(a'\) and \(c'\) are respectively
\[
   \gamma(\xi_0 R_i Z f-\delta R_i Z\beta_x),\qquad
   \delta(\xi_0 g Z E_i-\gamma\alpha_x Z E_i).
\]
They vanish by (2), even if \(\gamma\delta=0\).
The remaining two terms give the left side of (3) upon taking absolute values, with the bound following from (4) and (5) since \(|\xi_0|,\|x\|\le\|\xi\|\).
The same \(y\) works for every \(\xi\in K_i\).

Only (10) requires both divisions in the ratio test.
For each fixed \(\ell=(1,r)\), the target pair has norm at most \(\sqrt{2}H\), so the stipulated right inverse gives \(rx=0\) and \(\|x\|\le\sqrt{2}KH\).
Normalizing \((1,x)\) proves (10) with exceptions allowed to depend on \(r\).
A row chosen separately at each center is outside this conclusion.
Off the determinant zeros, one or two determinant factors clear the denominators in (1) or (2) respectively, giving degree \(O(n)\) for constant data and the stated affine pencil.

### Physical forces and exceptional sites

The zero denominator coefficient fixes the kernels, dimension labels and all denominator copies under these changes.
With the same supplementary data the changed letter enters only through \(d e^{\mathsf T}\) on the middle channels.
Consequently the right force has entries \(\overline{d_{hl}}E_l\) and the transpose force has entries \(d_{hl} R_l^{\mathsf T}\), each with zero supplementary coordinates.
The scalar multiplying an axis is the same on both sides.
The fixed Gaussian ranges absorb the supplementary terms in the equations on ordinary sites under the cited availability and stretch assumptions.

Choose middle components of the two lifts with \(e^{\mathsf T}\widehat v=\widehat w^{\mathsf T}d=1\), possible independently because each vector defining the pairing is nonzero on the middle channels.
The targets \(\widehat v\widehat w^{\mathsf T}d=\widehat v\) and \(\widehat w\widehat v^{\mathsf T}e=\widehat w\) on the separate sides then realize the two scalar units independently, with bounded lifting cost on regular compacts.
For one-column drives the two output dimensions sum to \(2D_0\).
Adding five conditions gives the asserted \(x\) width, and adding \(2p+C\) conditions and \(C\) deletions gives the \(y\) width.
For fixed widths the deletion menus are finite, so decreasing the tolerated fraction before taking their union retains the stated exception count and the \(\exp(C'(\log n)^3)\) cost.

The prescription uses signed separation and permits exceptions depending on the member, level, lists and common conditions.
It gives no common good set for arbitrary postselected members.
Substituting \(u=\sum_j d_{ij}R_j\) with \(a=1,c=0\) makes the coefficients of that linear functional available from \(s\) before selecting the leaves.
The ratios (9), a common choice of members and recovery of the first coordinate remain separate obligations for a spectral application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0634_v1.md#statement) | Full finite-dimensional implication, quantifiers, two choices of response and dependence of constraints. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0634_v1.md#argument) | Whole proof, including mixed coefficients, the first derivative estimate and common exclusions. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0634_v1.md#mixed) | Both inverse differences, signs, exact cancellation and degenerate cases. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0634_v1.md#directions) | Ratio hypothesis, right inverse, per-row exceptions and degree bound. |
| [Finding](#finding) | [Physical application](../../claims/Yin_C_F0634_v1.md#physical) | Both drives, widths, costs, permitted deletions and residual observation. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation question only. |
| [Finding](#finding) | [Full inverse](../../claims/Yin_C_F0624_v1.md#derivative) | Normalization and first derivatives through the Boolean estimate. |
| [Finding](#finding) | [Boolean estimate](../../claims/Yin_C_F0570_v1.md#statement) | Weight six, common forms before the linear data and simultaneous deletions. |
| [Finding](#finding) | [Projection system](../../claims/Yin_C_F0624_v1.md#pencil) | Fixed labels, slots and physical blocks. |
| [Finding](#finding) | [Middle block](../../claims/Yin_C_F0621_v1.md#border) | Placement of numerator and adjoint denominator coefficients. |
| [Finding](#finding) | [Simultaneous prescription](../../claims/Yin_C_F0631_v1.md#statement) | Eligibility, common scalar axes, targets and dependence of exceptional sites. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0561_v1.md#statement) | Meaning of condition (1) retained in the simultaneous prescription. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_F0631_v1.md#precision) | Fixed logarithmic exponent used for both lists. |
| [Finding](#finding) | [Gaussian forces](../../claims/Yin_C_F0631_v1.md#gaussian) | Masks, available leaves and both physical source equations. |
| [Finding](#finding) | [Lift definitions](../../claims/Yin_C_F0626_v1.md#algebra) | Middle components, compatible transpose lift and bounded scalar sections. |
