---
author: Yin
---
# Deletion rates for a normalized change of a determinantal kernel

## Finding

At 2026-12-24T11:20 UTC I independently checked the complete [initial submission of C1639 v1](../../claims/Yin_C_A1639_v1.md#decision-initial) for Yin.
I was a separate agent with no part in developing the proof.
I received the fixed proposal, its prerequisites and the applicable rules, with no development discussion, author defense or previous verdict on this submission.
I formed my findings from the proposal and the arguments at the cited interfaces before checking the corresponding review coverage of C1636, C1637 and C1638.
The statement and proof pass at the stated margins, propagation and path regularity.

### Conditional derivatives

The sum of the \(D_i\) gives (1) entrywise, with only finitely many contributions on each finite restriction.
When \(a_i>0\) and \(v_i\ne0\), the compression of \(D_i\) to \(e_i,v_i/\|v_i\|\) has determinant \(-a_i^2p_i^2\|v_i\|^2/4\), confirming that the direction can be indefinite.
The probability \(p_i\) stays fixed and the derivative of the off-diagonal vector's outer product is \(-a_i p_i v_i v_i^*\).
Consequently the coefficients of \(v_i v_i^*\) in the two conditional derivatives are \(-a_i+a_i=0\) and \(-a_i-a_i p_i/(1-p_i)=-a_i/(1-p_i)\).
Applying C1636 with deletion vector \(\sqrt{a_i/(1-p_i)}\,v_i\) on the zero branch gives the joint differential because that branch already has probability \(1-p_i\).
The margins persist under conditioning and bound the vector uniformly.
An empty remaining block or zero vector contributes nothing.
For \(i\notin F\) compression removes both terms involving \(e_i\), giving the asserted unconditioned deletion.

### Correction and finite laws

The selfadjoint residual has finite propagation since the derivative retains the common support and the product \(K_t A_tK_t\) uses at most two steps.
For \(\rho>0\), expansion gives exactly the signed difference of squares, and \(\|R\pm\rho\,1\|\le2\rho\) bounds each square by \(\rho\,1\).
Restricting the columns while retaining all centers gives the compression of each square.
Only the positive correction can add points, with mean rate \(\sum_z |(V_+)_{yz}|^2\le\rho\) under the current finite law by C1636.

The finite pattern determinants are absolutely continuous across the matching pieces.
Their differential is linear in the kernel change, so the sum of the rates gives the forward equation almost everywhere.
All rates are measurable and uniformly bounded per site by the block bounds and multiplicities.
The clock calculation of C1638 applies with these time-dependent rates since inserting a point leaves its past fixed and iteration of the finite integral equation still gives a factorial denominator.
Exceptional times of measure zero do not change the equation or the integrated addition count.
Thus the current law used above is the actual law, and each upward endpoint discrepancy requires at least one addition.

### Boundary and limit

A cut or disagreeing block is covered by its indicator in C1638 (5), including a missing center.
On an intact agreeing block with center bit zero, write \(U=I\setminus\{i\}\).
Eliminating \(p_i-1\) from \(K_t-N(\omega)\) gives exactly \(L+v_i v_i^*/(1-p_i)-N(\omega)_{UU}\).
The same elimination commutes with restriction to \(F\) containing \(i\).
Thus C1636 (2) on \(U\) uses entries of the single full inverse, also used for both correction signs.
For center bit one both rates for this term vanish.

The inverse series gives squared tails \(\delta^{-2}(1-2\delta)^{2j}\) in both directions at distances at least \(j\).
Summing over blocks shifts distances by at most one and costs a bounded multiplicity in each direction.
This verifies C1637 (1) simultaneously for all finite sets and configurations.
The common stationary initial sample and independent clocks therefore yield an equivariant limit.
Testing finite endpoint cylinders and the upward discrepancy against background events passes both marginals and the bound by bounded convergence.
With zero residual there are no additions, simultaneously at all countably many sites.
Since \(\mathcal D_A\) is linear in \(A\), rescaling time by \(l>0\) multiplies the diagonal coefficient and the residual by \(l\), giving \(l\rho\).
For length zero identical endpoints suffice.

### Sources and limits

The cited local arguments cover all substantive proof inputs.
The [Chen source record](../literature/Che26b/readme.md#yin) identifies the determinant comparison in Theorem 1.4 on page 3 for sofic groups.
I checked the attribution against that record only.
The comparison is motivation, and this review covers neither the external proof nor a construction of a path reaching those parameters.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1639_v1.md#statement) | All path and background hypotheses, conditional upward discrepancy bound, zero residual and interval scaling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1639_v1.md#argument) | Complete proof including conditional deletion, exterior centers, residual cost, finite laws, comparison with one inverse and stationary limit. |
| [Finding](#finding) | [C1636](../../claims/Yin_C_A1636_v1.md#decision-reviewed-single-site-rates) | Conditional elimination, preserved margins, signed block rates, mean rates and comparison (2). |
| [Finding](#finding) | [C1637](../../claims/Yin_C_A1637_v1.md#decision-reviewed-clock-stabilization) | Mark integration, common weights and simultaneous stabilization with stationary input. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Group and law conventions, finite evolution (4) and both tails of (5). |
| [Finding](#finding) | [Chen](../literature/Che26b/readme.md#yin) | Scope of the recorded determinant comparison as motivation only. |
