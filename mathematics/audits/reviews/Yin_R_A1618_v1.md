---
author: Yin
---
# Kernel dimension after independent erasure on a free product

## Finding

At 2026-12-24T12:49 UTC an independent agent for Yin checked the full [C1658 proposal](../../claims/Yin_C_A1658_v1.md#decision-initial) dated 2026-12-24T12:46 UTC.
The reviewer had no part in development and received only the fixed proposal, its required mathematical inputs and the applicable rules.
No proposer discussion, defense or earlier review of this proposal was available.
The identities, the bound and the nonuniqueness example all pass.

### Variational equations

The reduced word criterion excludes cycles even when one factor is trivial.
At each coset the outgoing components consequently use disjoint sets of bits, excluding every bit on the coset.
Right translations preserve their laws and identify the coset action with the factor action.
Testing finitely supported vectors with rational real and imaginary parts gives measurable infima.
Testing each fixed vector justifies the limit at zero.
Only finitely many outgoing coefficients in each test are nonzero, so approximating those branch infima gives the reverse inequality in (4).
The two components at a selected edge exclude its shift cost.
Adding that cost exactly once gives (5) by the shifted minimum formula, with no truncation or restriction on \(q\) from C1656.

Write \(N=D\wedge(1-R_i)\) and use the unnormalized trace dimension on each corner.
Before conditioning, the column operator defining \(W\) has kernel \(N\) on \(E\).
The second projection of \(W\) is dense in the space of \(E-D\).
Thus the first-coordinate intersection in (6) has dimension
\[
  \mathrm t_i(E)-\mathrm t_i(N)-\mathrm t_i(E-D)
  =\mathrm t_i(D)-\mathrm t_i(N).
\]
The intersection contains \(\overline{\operatorname{ran} B_i^{1/2}D}\oplus0\) of the same dimension, so faithfulness proves equality.
The preimage of \(\overline{\operatorname{ran} B_i^{1/2}D}\) in \(R_i\) contains \(\overline{\operatorname{ran} R_iD}\), again of that dimension.
Injectivity on \(R_i\) bounds the inverse image dimension from above by polar decomposition, even without a bounded inverse.
The resulting almost sure equality survives conditioning on the entering bit being absent.
This event has positive probability and leaves the outgoing test and the other independent \(D\)-bits unchanged, giving \(h_i(q u_j)\).

### Trace and conjugate

For \(s>0\), \(Z_s^{1/2}\) maps the space of \(N\) isomorphically onto a subspace of \(D\) fixed by \(L_s\).
This gives the lower bound in (7).
For the upper bound, \(D Z_s\le C_s\) makes the conjugated operator a contraction.
The low spectral space of \(C_s\) through \(a\) intersects the spectral space of \(C_0\) above \(a\) trivially by the form inequality.
Dimension comparison bounds the low contribution by \(\mathrm t_i\mathbf1_{[0,a]}(C_0)\).
On the complementary space cyclicity and the inverse bound give at most \(\mathrm t_i(D Z_s)/a\), which vanishes for fixed \(a\) by bounded convergence.
Normality as \(a\downarrow0\) gives the matching bound \(\mathrm t_i(N)\).

For a selected root, fixing its coordinate at one in the form of \(C_s\) gives the infimum \(Z_s(g)+U_{g,i}(s)\) by (4).
Thus the diagonal of \(L_s\) is \(Z_s(g)/(Z_s(g)+U_{g,i}(s))\).
The selected root contributes zero in the limit if exactly one energy vanishes, and neither summand is counted if both are positive.
When both vanish, the sum equals one plus the diagonal of \(s(A+sI_Y)^{-1}\).
Spectral convergence and bounded convergence therefore give \(q u_1u_2+\delta\), including the probability of selection in both terms.
This avoids assuming separate limits for the two fractions on the simultaneous zero event.

The cited [initial decision of C1657](../../claims/Yin_C_A1657_v1.md#decision-initial) is open, so the reviewer checked its invoked reasoning directly.
In the nested masks the added columns outside the old span bound the rank gain from above.
The added columns individually outside the span of all the others give the lower bound because any kernel vector with a nonzero coordinate would contradict that exclusion.
These bounds yield the supporting slope \(h\).
The projected norm estimate then yields \(p(1-x)r'(x)\ge p-r(x)\) almost everywhere, giving \(f\le\Phi_p\) by integration and continuity.
At \(x=q u_i\) the slope \(u_j\) gives \(f_j^*(u_j)=q u_i u_j-f_j(q u_i)\).
Maximization on the closed interval gives \(\Phi_{p_j}^*=\Phi_{1-p_j}\) for \(0<p_j<1\), including slopes zero and one.
The other support trace may equal one, in which case \(f_i=\Phi_1=0\).
For averaging on a group of order three either other site suffices, so the symmetric equation is \(u=2qu-q^2u^2\).
Its second root lies in \((0,1)\) for \(1/2<q<1\), confirming ambiguity of the equations alone.

### Sources and limits

The four cited local arguments supply the required interfaces.
No missing substantive source was identified.
The review covers neither the equality classification in C1657 nor completion of either research Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1658 statement](../../claims/Yin_C_A1658_v1.md#statement) | All assumptions, branch probabilities, nullity, conjugate bounds and possible nonuniqueness. |
| [Finding](#finding) | [C1658 argument](../../claims/Yin_C_A1658_v1.md#argument) | Entire proof through (4)–(7), the sum of the two diagonal contributions, dual estimate and order-three example. |
| [Finding](#finding) | [C1653](../../claims/Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Factor conventions and the coset tree from reduced words. |
| [Finding](#finding) | [C1656](../../claims/Yin_C_A1656_v1.md#decision-reviewed-branch-energies) | Finite branch tests, independence and shifted inverse diagonal by constrained minimization. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#decision-initial) | Definitions and proof of the supporting slope, universal upper bound and non-strict conjugate formulas used here. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Expected trace on covariant fields, closed image dimensions and spectral subspace comparisons. |
