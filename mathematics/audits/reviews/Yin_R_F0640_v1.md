---
author: Yin
---

# Independent review of the mixed derivative estimate for arbitrary channel rank

## Finding

At 2026-12-26T16:53 UTC an isolated agent working for Yin reviewed the complete statement and argument of [C636 v1](../../claims/Yin_C_F0636_v1.md#statement), in its 2026-12-26T16:49 candidate revision.
The reviewer had no part in development and received the fixed candidate, its specified mathematical inputs and the review instructions, without development discussions, defenses or prior findings.

**Verdict.** The proof establishes (2), the common polynomial choices, (7) and the marked-letter specialization under the linearity convention of [the scalar statement](../../claims/Yin_C_F0634_v1.md#statement).
Here each of \(\alpha_x,\beta_x\) is complex-linear in \(x\), and each of \(\alpha_y,\beta_y\) is complex-linear in \(y\).
This is the reading used by the displayed homogeneous conditions, both derivative arguments and the explicit physical increments.
I found no remaining proof gap at this scope.

The phrase “the last two expressions are linear” should explicitly include the individual factors.
Linearity of the sums \(D_x,D_y\) alone would be insufficient.
For example take scalar matrices \(L_s=L_t=E_h=R_h=E_i=R_i=f=g=1\), zero \(u,v,\alpha_y,\beta_y\) and \(\alpha_x=-\beta_x=\sum_{j=1}^p x_j^2\).
Both increments vanish and \(F=P=1\), yet (1) would force \(\ker\Gamma_s\) to be totally isotropic for the nondegenerate symmetric form \(x^{\mathsf T}x'\) by polarization.
Its codimension would then be at least \(p/2\).
The positive finding covers the factorwise convention only.

### Recovering the actual derivatives

The product \(U\operatorname{diag}(I_r,I_r,\lambda)V\) equals \(D_X+D_Y+\lambda f g\).
Moving the rectangular factors across the determinant and expanding in the rank-one term gives exactly \(F+\lambda P\), also at singular corners.
Each monomial in either coefficient has at most \(2r+1\) factors from \(H_s\), so the weighted degree bound \(d=4r+2\) suffices.

In the first application of C570 the square-free replacement of \(H_t\) changes just the block with both arguments varying, by
\[
  \sum_{j=1}^{b}(Y_j-Y_j^2)\alpha_{e_j} Z_t\beta_{e_j}.
\]
This leaves the constant unchanged and adds only the corresponding diagonal sum with coefficients \(y_j\) to the directional derivative at zero.
Its \(r^2\) entries can be imposed separately.
The true linear coefficients at \(X=0\) use at most \(2r+2r^2\) more rows, and splitting the cross terms in (3) costs at most \(2pr^2\).
These rows use \(L_t\), the probes and primary data alone.
The two factors of \(H_s-H_t\) require at most \(4r^2\) additional scalar linear forms in the polynomial, independent of \(X\), with no diagonal replacement.
Thus C570 applies with \(h=r^2\), at most \(2r+(7+2p)r^2\) linear forms, no initial deletions and degree \(d\).
Its excluded forms depend only on the common quadratic part, and its deletions work for all the polynomials indexed by \(X,Q\).
This gives (4) with common rows and deletions bounded in terms of \(r,p\).

For the second application, first differentiate in \(Y\) without any Boolean reduction.
The sole \(X\)-dependent block of \(D_y H_s(X,0)\) has linear part \(\alpha_X Z_s\beta_y+\alpha_y Z_s\beta_X\).
Together with the reduced linear terms of \(H_s(X,0)\) this uses at most \(2r+4r^2\) forms.
The only discrepancy in differentiating the resulting polynomial at \(X=0\) comes from reducing \(H_s(X,0)\), and is killed by the \(r^2\) entries of the analogous diagonal sum at \(s\).
These and at most \((d-1)r^2\) excluded forms of C570 precede the choice of \(y\).
The deletions can depend on \(y\), with their count bounded solely in terms of \(r\).
Each \(|D_y Q(X,0)|/M_Q\) at a corner is at most \(\|Jy\|\), proving (6) for the actual mixed derivatives.

### Common equations and finite lists

The identity block of \(J\) makes \(\|Jy\|\) a Hilbert norm on all directions.
If every possible deletion set failed the enlarged estimate, one fixed unit \(x\) and one \(Q\) per set would give complex-linear functionals of norm above \(C'\).
For a standard circular Gaussian in that norm the small-ball probability at radius \(2\sqrt b C_{r,p}\) for each is at most \(4b C_{r,p}^2/(C')^2\).
The number of sets is at most \(\sum_{j\le\min(p,k_r)}\binom pj\), and the probability of exceeding radius \(2\sqrt b\) in the domain is at most \(1/4\).
Choosing \(C'\) as in the argument leaves a direction contradicting (6) for every set at once.
This needs no measurable choice of the deletion set as a function of \(y\).

For the maximal row minor \(R\), row replacement bounds \(\|JR^{-1}\|\) by \(\sqrt{b(b+2^{p+1})}\).
Applying the common bound to \(R^{-1}y\) controls \(W^*\) on the complex conjugate of \(G'\), giving the asserted singular value bound at \(k+1\).
The rank-\(k\) truncation may have smaller rank, including zero.
Replacing one vector of a maximal-volume basis bounds each expansion coefficient by one, so using those coefficients on the original columns incurs at most \(1+k\) times the truncation error per column.
The equations annihilate actual columns by ordinary transpose.
Since \(\|Ry\|\le\|Jy\|\), this proves (5) with at most \(2k_r\) rows, to which (1) adds at most \(2r+2r^2\).
The resulting row count is independent of \(p,b\).

There are at most \(\binom{b+2^{p+1}}b\) choices of rows and \(\sum_{j\le\min(2b,2k_r)}\binom{2b}j\) choices of columns per pivot.
For matrix order \(N\), multiplying \(J,T_Q\) by \(\det L_s\) gives entries of spectral degree at most \(N\) by expansion before differentiation.
Consequently \((\det L_s)^b T_Q\operatorname{adj}R\) has degree at most \(bN\), and the remaining kernel equations need at most two determinant factors.
The positive constant bounds can also be cleared.
Only nonzero denominators at the selected point are used.
The kernel projection is Borel on rank strata, and \(J^*J\) is positive definite, so the finite norm tests permit Borel selection independent of the second site and member.

### Cancellation and the physical systems

Condition (1) kills the two traces in \(D_x F\) and both terms of \(D_x B\).
On the surviving \(y\) directions (4) gives \(\|Jy\|\le (1+2^{p+1}C_{r,p,b}^2)^{1/2}\|y\|\), so (5) controls \(D_xD_yQ\) with one factor of \(M_Q\).
The product rule for \(P=FB\) at zero therefore gives the two asserted bounds with a single loss \(M_1+|g Z_s f|M_0\).
In the two orders of the inverse derivative the terms containing \(\alpha_x Z_s E_h\) and \(R_h Z_s\beta_x\) vanish, leaving \(\gamma(\alpha_y Z_s\beta_x+\alpha_x Z_s\beta_y)\delta\).
Using (3) and the indicated orders of \(Z_s-Z_t\), the unwanted part of \(-\xi_0 D_y B-D_xD_y B\) is exactly
\[
  \gamma a'(\xi_0R_i Z_s f-R_i Z_s\beta_x\delta)
  +(\xi_0g Z_s E_i-\gamma\alpha_x Z_s E_i)c'\delta .
\]
Both parentheses vanish on \(K_i\), and the remaining expression is that of (2).
This uses neither commutation nor nonvanishing of \(\gamma,\delta\).
For (7) their nonvanishing and the two ratio assumptions bound the joint Hilbert–Schmidt norm of the prescribed matrices by \(\sqrt2 H\).
The right inverse supplies \(lx=0\) and \(\|x\|\le\sqrt2 KH\), so normalizing \((1,x)\) gives the claimed bound for that row with its own exceptional sites.

In the fixed square system the marked letter changes only the middle block because all copies of \(Q\) and the supplementary slots stay fixed.
The physical forces for the ordinary and transposed inverses use \(D,E^{\mathsf T}\), respectively, with conjugate edge weights on the two sides and the same complex scalar per axis.
The omitted and Gaussian columns enter precisely the two allowed correction spaces of C631.
Writing \(v_*,w_*\) for the lifts of C626, the targets give outputs \(Ev_*\,w_*^{\mathsf T}D\) and \(D^{\mathsf T}w_*\,v_*^{\mathsf T}E^{\mathsf T}\), the latter in transposed coordinates.
As the two middle columns vary, each span contains every matrix unit by the full row ranks of \(E,D^{\mathsf T}\) on the middle channels.
The direct sum conclusion of C631 permits the two outputs independently, with bounded lifting cost on the regular compact sets.
The two drive widths contribute \(2rD_0\) in total.
For the first list add \(C_r+1\) common rows, and for the second add \(C_{r,p}\) rows and \(C_{r,p}\) deletions.
The finite union over deletion sets is allowed after reducing the exceptional fraction, and the bounded lifts preserve the stated \(\exp(C(\log n)^3)\) cost.

### Sources and limits

I checked the cited internal statements, constructions and application hypotheses, taking the simultaneous prescription as a fixed input with its signed separation, bounded support, least stretch, Gaussian and regular-level restrictions.
I found no missing substantive source for these steps.
This review does not certify the full upstream probability proofs anew.
The specialization supplies neither the site ratios for (7) nor common exceptional sets across members.
C635 supplies only the format of its matrix lists, and the argument makes no convergence or Task completion claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C636 statement](../../claims/Yin_C_F0636_v1.md#statement) | Full estimate (2), common conditions and finite polynomial choices with the factorwise linearity convention specified above. |
| [Finding](#finding) | [C636 argument](../../claims/Yin_C_F0636_v1.md#argument) | Whole proof through (7) and the marked-letter application, including identification of both true derivatives. |
| [Finding](#finding) | [C636 choices](../../claims/Yin_C_F0636_v1.md#choices) | Actual columns, pivot choices, cardinalities, spectral degrees and selection. |
| [Finding](#finding) | [C636 directions](../../claims/Yin_C_F0636_v1.md#directions) | Right inverse, ratio assumptions, physical specialization and exceptional sets. |
| [Finding](#finding) | [C570 statement](../../claims/Yin_C_F0570_v1.md#statement) | Both substitutions, exclusion order, weighted degree and deletion bounds. |
| [Finding](#finding) | [C624 determinant](../../claims/Yin_C_F0624_v1.md#derivative) | Rectangular identity with the rank-one coefficient, including singular corners. |
| [Finding](#finding) | [C624 square system](../../claims/Yin_C_F0624_v1.md#pencil) | Physical coefficient, fixed slots and ordinary transpose. |
| [Finding](#finding) | [C634 statement](../../claims/Yin_C_F0634_v1.md#statement) | Linear factors and scalar comparison. |
| [Finding](#finding) | [C634 mixed derivative](../../claims/Yin_C_F0634_v1.md#mixed) | Resolvent signs and orders, checked again with matrix products. |
| [Finding](#finding) | [C631 statement](../../claims/Yin_C_F0631_v1.md#statement) | Simultaneous targets, hypotheses, width counts and site quantifiers. |
| [Finding](#finding) | [C631 precision](../../claims/Yin_C_F0631_v1.md#precision) | Cost used in the specialization. |
| [Finding](#finding) | [C631 Gaussian slots](../../claims/Yin_C_F0631_v1.md#gaussian) | Omitted ranges and admissible physical forces in both orientations. |
| [Finding](#finding) | [C626 targets](../../claims/Yin_C_F0626_v1.md#statement) | Lifting the arbitrary middle columns for both drives. |
| [Finding](#finding) | [C626 construction](../../claims/Yin_C_F0626_v1.md#algebra) | Compatibility of the two lifts with the ordinary transpose. |
| [Finding](#finding) | [C635 setup](../../claims/Yin_C_F0635_v1.md#statement) | Matrix list format only. |
| [Finding](#finding) | [F0012 v4 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation question only. |
