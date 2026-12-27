---
author: Yin
---

# Independent review of Gaussian probes with masks chosen from the draws

## Finding

At 2026-12-27T16:36 UTC an isolated agent for Yin reviewed the complete [candidate](../../claims/Yin_C_F0784_v1.md#statement) of 2026-12-27T16:33.
The reviewer had no part in developing the argument and received the fixed mathematics, its specified inputs and the review assignment without prior findings or proposer discussion.
The verdict is **pass** for the majority estimate, the reduction of one failed ordered test, the change of masks in the observations and the specified translation count.
The review checks the cited interfaces at their stated scopes and takes the underlying estimates as inputs.
It does not certify the full chain of the Axis B problem.

### Gaussian selection

Fix the independent data and a mask assignment before testing a polynomial.
After combining identical monomials, the coefficient of the selected coordinate still contains the product of the selected coordinates in all other groups with its original coefficient.
The induction with parameter \((d-1)g_0/d\) in \(d-1\) groups costs at most \((d-1)n e^{-2g_0/d}\).
The remaining coordinate is independent even after the other coordinates in its group are exposed.
Its density bound \(n/\pi\) gives the remaining \(n e^{-2g_0/d}\), including the one-group case.
A mask deleting a whole used group gives no positive coefficient to test.

For \(c\) masks the logarithm of the union bound for failure of (1) is at most
\[
  (C_1+c\log 2)n+M\log 2+\tfrac M2\log(kn)-Mg_0/k.
\]
It tends to minus infinity since \(k,c\) are fixed and \(Mg_0\ge n\log n\).
Independence is needed across draws for each fixed polynomial only.
The squared norm of each unmasked argument has bounded expectation, so the extra probability for a norm above \(n\) is \(O(M/n^2)\) for the fixed tuple width.

### Polarization and choice of index

In the ordered tests the pairings use ordinary transpose.
Thus the scalar rotations extract genuine multidegrees, and the coefficient of the product of \(d\) scalar variables in a degree \(d\) group gives \(d!\) times its symmetric multilinear form.
Using radius \(1/d\) keeps the sum in the ball and bounds the form by \(d^d/d!\) times the original norm.
Evaluation at coordinate units bounds each unprobed coefficient by the polarized norm.
The domains are held fixed in differentiation, so each copy retains its own original mask.
The earlier endpoints already present in (5) remain separate variables.

If \(S\) is the largest modulus over all derivative coefficients after expanding the two current endpoints, the tested derivative norm is at most \(C' n^2(Cn)^k S\) with fixed bounds covering the polarized degrees.
Indeed each coordinate of a unit argument has modulus at most one, and restriction to the diagonal recovers the original polynomial.
This polynomial loss and the polarization constants fit within \(e^{100g_0}\) for large \(n\).
The same estimate applies when splitting the derivative into a fixed number of prescribed summands, retaining the scale of the original unprobed part.
No comparison with separate norms of arbitrarily cancelling summands is needed.
If the original norm vanishes, failure forces a nonzero derivative coefficient and the threshold in (2) is zero.

Write \(E\) for the relative failure and \(G\) for simultaneous majority success.
With a witness fixed on \(E\) before the extra uniform index, the probability of \(E\) together with the asserted indexed lower bound is at least \(\Pr(E\cap G)/2\).
This follows by conditioning on the whole bank and using (1) on the selected polynomial.
The conclusion survives passage to one of finitely many test types on a subsequence.
The site units can still vary.
With the masks and probe draws fixed across the corners of a box, a common index gives identical masked arguments there.

### First-power observations

At a fixed mask assignment the added source columns are prescribed in each tested rectangle.
Masking each independent vector separately leaves the number of source coefficients and the rank allowances unchanged.
The projected test allows an increase of the exponential rate by \(c\log 2\).
In the cap count the number of copies can be increased before reducing the fraction of large coordinates.
Both source variations admit the same additional menu cost by choosing the interpolation degree after the tolerances and the total rate.
For the rational predictions the extra masks alter only prescribed coefficients.
The invertible diagonal block in the predicted coordinates and the saving in the old variables are unchanged.
The weighted argument uses the resulting three site relations and a comparison uniform in the coefficients of the fixed profile spaces.
The restrictions on incident data, exceptional roots and the final noise remain in force.
The use of the full equations concerns the source spaces only.
A separate exterior argument requiring probes to vanish on a reserve still requires that vanishing.

The independently indexed unmasked tuple has the original joint law with the arrays and independent border lists.
The upper failure probability is therefore \(o(1)\) for that index, simultaneously over the masks, before any restriction to \(E\).
Subtracting this probability from the preceding positive lower bound needs no conditional independence after selection and no success guarantee for every index.

### Translations on the complementary square

For fixed \(F\) and fixed masks, let \(B_a\) be the common prescribed spanning list of complementary restrictions.
The span of \(B_a Z D g\) over that list, the masks, profiles and all scalar probe columns has dimension \(O(M)\).
Arbitrary coefficients in the restrictions do not increase it.
This adds \(o(n)\) to the prescribed translation dimension in (80), within any fixed positive slack.
The two-orientation test keeps the same translation space and still treats each entry with its reflection as one draw.

Every temporary omission \(T\) lies in the final union \(F\).
Hence \(\pi_{F^c} Z(I-\pi_T)=\pi_{F^c}Z\) for the fixed current coordinate mask \(Z\).
All violations thus use one span after the intermediate and output restrictions, even when the number of violations grows.
The union over fixed mask choices costs at most \(2^{cn}\) and is taken before selecting any mask from tested entries.
This reasoning leaves the fresh intermediate columns \(A_t\mathbb C^F\) to the actual restoration argument.
It gives no general omission rule for a changing norm or an unrestricted equation.

No mathematical gap or missing source was found in the reviewed scope.
The added estimates are direct calculations from the listed inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0784_v1.md#statement) | All mask, polynomial, tuple and probability quantifiers and the stated applications. |
| [Finding](#finding) | [Majority](../../claims/Yin_C_F0784_v1.md#argument) | Coefficient induction, independent repetitions, simultaneous cost and norms. |
| [Finding](#finding) | [Relative failure](../../claims/Yin_C_F0784_v1.md#relative) | Polarization, coordinate expansion, zero scale and independent index. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0784_v1.md#readings) | Fixed tuple width, mask unions and marginal upper event. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_F0784_v1.md#support) | Common prescribed span on the complementary square and scope of selection. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Ordered tests](../../claims/Yin_C_F0781_v1.md#statement) | Domains, directions and relative norms. |
| [Finding](#finding) | [Test formulas](../../claims/Yin_C_F0781_v1.md#argument) | Formulas (4) and (5), repeated arguments and earlier endpoints. |
| [Finding](#finding) | [Gaussian coefficient](../../claims/Yin_C_F0720_v1.md#probe) | Single-tuple disk estimate. |
| [Finding](#finding) | [Physical observations](../../claims/Yin_C_F0766_v1.md#statement) | Allowed forces, fixed lists and simultaneous comparisons. |
| [Finding](#finding) | [Projected and cap tests](../../claims/Yin_C_F0766_v1.md#steps) | Mask costs and the order of the interpolation choices. |
| [Finding](#finding) | [Rational predictions](../../claims/Yin_C_F0774_v1.md#statement) | Exposed coefficients, menu rate and rank saving in the two variations. |
| [Finding](#finding) | [Weighted readings](../../claims/Yin_C_F0772_v1.md#statement) | Reliance on site relations, uniform profiles and retained exceptions. |
| [Finding](#finding) | [Full equations](../../claims/Yin_C_F0758_v1.md#regular) | Border and probe source spaces, with the separate reserve restriction distinguished. |
| [Finding](#finding) | [Conditional estimate](../../claims/Yin_C_F0770_v1.md#statement) | Translation dimension and arbitrary fixed rate in (80). |
| [Finding](#finding) | [Reflected entries](../../claims/Yin_C_F0780_v1.md#rectangle) | Same translation allowance with the paired entry test. |
| [Finding](#finding) | [Disjoint violations](../../claims/Yin_C_F0764_v1.md#choice) | Containment of the temporary omissions in the final support. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0770_v1.md#restore) | Complementary restrictions and separately accounted intermediate columns. |
