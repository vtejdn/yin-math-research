---
author: Yin
---
# Independent review of logarithmic integrability through ordered quotients

## Finding

At 2026-12-23T20:14 UTC I found the full [statement and argument of C1471 v2](../../claims/Yin_C_A1471_v2.md#statement) mathematically sound through the [initial decision](../../claims/Yin_C_A1471_v2.md#decision-initial) of 2026-12-23T20:12 UTC.
I reviewed as a separate agent for Yin with no role in developing or revising the proof.
I received the fixed proposal, access to the necessary mathematical inputs and the applicable rules.
I used no earlier version of this proposal, prior review, development discussion or author defense.

### Order and comparison

Right translation commutes with downward closure, so the stabilizer in a subgroup embeds in the amenable stabilizer of the extended proper cut.
For recurrence, the sets of possible colors for finite comparison and bound requirements have the finite intersection property in the finite quotient.
Their intersection is closed under multiplication because the second comparison can be imposed on the translated finite set, with the bound adjusted on the right.
Taking powers gives the identity color separately at each end.
Right translation by \(x\) then recovers the comparisons at \(x\) inside the subgroup, including the trivial case with weak bounds.

The projection on each row truncates the sum of all \(a_ea_e^*\) there, so every compressed coefficient is bounded and stays over the same subgroup.
Thus deletion at equality commutes with this compression under the stated coset hypothesis.
For rectangular \(X\) the loss in the tail at any \(s>0\) lies between zero and \(\mathrm t(1-E_m)\), since the discarded part has range in the missing row projection.
The tails therefore converge pointwise even at atoms.
Fatou's lemma for the nonnegative weight \(2ts/(1+ts^2)\) gives the needed inequality for the retained matrix even at infinite integral.
This avoids integrating the constant error over the whole half-line.
At \(t=1\) the integrand \(\log(1+s^2)\) lies between \(2\log^+s\) and \(2\log^+s+\log 2\).
In particular the local hypothesis on the assembled entries of \(W\) suffices for integrability of \(W_0\).

### Corner calculation

For a nonzero polynomial a largest output label at a fixed input selects a single nonzero homogeneous unit, so the equal-level rank test already supplies the analytic inverses used for polynomial replacements.
The linear identities for bounded upper parts survive evaluation in the corner by the universal inversion property.
Passing through an inverse uses the reversed error multiplied by the negative inverse.
The cancellation step imposes a linear identity on the replacements and requires no analytic vanishing test for an arbitrary series zero.
This verifies the transfer of the finite expression induction without the extra group-lift hypotheses of the analytic statement of C1469.

In the block product, right invariance forces both intermediate comparisons to be equalities for any retained product term.
The adjacent factors \(v_h^{-1}v_h=p\) cancel in order.
The inverse construction borders the previous matrix at the exchanged labels, giving the inverse Schur complement also over \(F\).
Thus (4) and its auxiliary block are invertible for nonzero leading coefficient, and undoing the two diagonal factors gives inverses over \(R\).
At the sites in the full group the displacement test is constant on the indicated cosets.
The lower rank bound for each square block of size \(n\) reaches the corner maximum \(n\tau(p)\), so faithfulness and finiteness give a corner inverse.
Schur elimination now applies to the actual expression.
Eliminating a full division minor gives the normalized rank inequality, including rank zero.
Under the class hypothesis the resulting Sylvester rank equals the division rank by coset independence and maximality.
Subtracting the auxiliary size in a common border thus detects zero in both evaluations and identifies the actual division closure.

The logarithmic comparison uses the unscaled retained matrix.
On the positive singular spectrum the integrand after subtracting the rank term and dividing by two is \(\tfrac12\log(s^2+t^{-1})\), decreasing with an integrable upper bound for \(t\ge1\).
The ambient kernel contributes zero before this subtraction.
The restricted trace therefore gives \(\ell_p(W)\ge\ell_p(W_0)>-\infty\) whenever the retained inverse is logarithmic and \(W\) has logarithmic entries.
The global hypothesis gives this also for the auxiliary block, while the local hypothesis supplies its logarithmic unit property directly.
Schur factorization gives \(\ell_p(T)=\ell_p(W)-\ell_p(P)\), including empty \(P\).
Reciprocal singular laws give the second inequality of (3).

### Reassembly and sources

The finite denominator supplies finite length and projection traces in \(d_k(N)^{-1}\mathbb Z\).
The orbit stabilizers have finite index and inherit the group class and the order properties.
Passage from their preimages to \(G\) preserves the spectral laws and reflects corner inverses by adjoining \(1-p\).
Independence for all subgroup cosets includes the normal subgroup tests for stable flatness.
The matrix coordinates of C1436 preserve dimension by the mutually inverse maps between the supported modules, and their finite products carry the self-tensor and self-Tor assertions.
This part of C1436 uses no further local indicability once the actual corner division rings and stable flatness are supplied.
Restriction gives the reverse denominator divisibility, and \(D_N=R_N\) puts the input matrix units and all ensuing corner inverses in \(D_G\).
Under determinant class on \(N\), C516 puts the crossed product in the logarithmic ring, (3) supplies inverses in each generated corner, and reassembly gives the criterion of C516 on \(G\).
Restriction preserves the omitted-zero integral and clearing a scalar denominator changes it by the rank times a finite logarithm.

I found no missing source at the invoked scope.
I checked the cited interfaces, including the [affiliated logarithm conventions and multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) under rescaling of the finite trace.
I used the prerequisite results at their stated scopes without a new audit of all their proofs or the original publications.
This finding covers C1471 v2 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1471_v2.md#statement) | Both order conditions, all of (1), stable flatness, the rational coefficient case, corner evaluation and both bounds in (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1471_v2.md#argument) | Whole proof including arbitrary affiliated coefficients, the local integrability test, empty auxiliary block and reassembly. |
| [Finding](#finding) | [C1469](../../claims/Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) | Series division, tuple identities, labeled realization, coset independence and common borders. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank comparison for affiliated coefficients and regularized comparison for bounded or logarithmic coefficients. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Sum and product tail inequalities at the row projection thresholds. |
| [Finding](#finding) | [C1466](../../claims/Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Normalized rank maximality with all subgroup coset tests. |
| [Finding](#finding) | [C1467](../../claims/Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | Subgroup inheritance and stable flatness from normal coset independence. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Finite length, orbit matrix units, homogeneous corner generators and reassembly with the new corner input. |
| [Finding](#finding) | [C1437](../../claims/Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Finite trace and Schur factorization conventions. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, matrix membership, unit and shear formulas. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Determinant class and integrability of the actual regular closure in both directions. |
