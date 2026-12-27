---
author: Yin
---

# Independent review of the phase lists in the first-power comparisons

## Finding

At 2026-12-27T16:45 UTC an isolated agent for Yin reviewed the complete statement and argument of [F0785 v1](../../claims/Yin_C_F0785_v1.md#statement) as submitted on 2026-12-27.
The reviewer had no role in development and received the fixed candidate, its specified mathematical inputs and the review instructions, without development discussions or earlier findings.
I checked the cited results at their uses below, including the parts of the preceding proofs where the original phase restrictions could matter.

**Verdict.** The argument establishes the stated extension, including the deterministic restriction of the root domain.
I found no unresolved step or missing source in this extension.
The underlying array estimates are used at their stated scopes.
This review does not certify the full chain of earlier results or completion of Axis B.

### The two variations

Fix the exposed sites and the discrete choices before testing a witness.
Removing those sites from the fresh rectangles costs \(o(n)\) rows and columns, and removes both orientations of every exposed pair.
A finite number of masks on the single tuple costs \(\exp(O(n))\) choices.
The individual visibility bound in [F0688 (6)](../../claims/Yin_C_F0688_v1.md#second) is for unprimed observations alone.
In particular its application to \(\ell' A_j\) supplies the count for the second power independently of \(p\).
In the other variation the [successive row bases](../../claims/Yin_C_F0688_v1.md#count) supply the count using \(q_{ik,j}\).
This avoids needing a new joint scalar bound for the enlarged menu in the earlier [candidate construction](../../claims/Yin_C_F0631_v1.md#fresh).
At a fixed \(l\) the ratios \(q_{il,j}\) are already available from its incident records outside the tested rectangle.

The missed axes are invariant under the unitary diagonal on the full square.
Thus (1) follows by conjugation and the derivative of the projected residual in the old variables, with \(a,p\) frozen, is the tested projected map on the permitted sources.
The rank test uses this actual projection, with no comparison of its singular values to those for a different list.
In the [abstract correction](../../claims/Yin_C_F0670_v1.md#transport) the lifted change vanishes on the fresh columns and its physical output directions are unchanged.
Likewise the joint change of the two physical outputs is along \((A_j x_l,q_{il,j} B_j y_l)\), independently of the scalar multiplier in the observation.
The [joint tables](../../claims/Yin_C_F0688_v1.md#interpolation) keep the original column values separately as parameters of fixed dimension, with no bound needed on their norms.
Neither variation differentiates a rule for choosing the witness.

### Polynomial dimensions

The selected complementary and scalar equations have independent differentials on the old variables alone.
Restricting a dependence first to these variables and then to the \(a_i\)'s gives zero coefficients, since the latter block is diagonal with nonzero entries \(D_i(w)\).
Clearing a nonvanishing coefficient denominator scales the corresponding differential at a zero.
Only the phase and fixed-parameter denominators need common clearing.
The local equations for \(a_i\) keep bounded degree in the main group, which contains \(w\) and its necessary conjugate copies.
Common rescaling of the observations can use one more scalar in the predicted numerators, keeping the initial phase parameters fixed.

With cutoff \(\lceil Ln\rceil\) in (48), the \(|J_0|\) additional coordinates cancel the same number of independent equations in the coefficient of \(\log L\).
The fresh degree remains \(O_L(n)\) as in the [original count](../../claims/Yin_C_F0626_v1.md#rank).
The enlarged parameter group has polynomial degree even after multiplying the equations to the cutoff and costs \(O_L((\log n)^2)\) in logarithmic dimension.
The positive linear saving therefore survives the menu union by fixing the losses first, taking \(L\) large for the rate and degree bounds, then taking the fresh fraction small.

### Independent rectangle

Left multiplication by \(\mathsf p^*\) preserves rank and norm in the localization on cells.
For \(M=\|s_l|_{\mathscr J_1}\|\le\theta e^{8192h}\) the zero replacement remains valid.
Otherwise use \(u_0=e^{5000h}\theta/M\) and the normalized row.
Above \(1/n\) the filter costs at most \(n\) and its defect is at most \(n^2u_0\).
The small singular directions are charged in rank since the unitary diagonal preserves the singular values of \(tU_V\).

For disjoint \(J,K,L\subset H\) avoiding the exposed sites, both lifts use only complementary and cross entries.
The projection off the row space of \((P_e)_{L,K}\) kills the term involving the arbitrary diagonal \(D\), including its dependence on the increments.
This projection uses no entry of \(L\times J\) or its reflection.
After extracting the noise block on \(L\times J\), the remaining translation uses the complementary terms and the other columns on \(L\).
Thus the rational families are fixed before those entries are drawn, even though the parameters realizing a violation may use them.

The two bounded products in (13) admit a joint mesh of width \(e^{-2h}\).
Including both positive scales among the parameters, the three-sign estimate gives log count \(O((\log n)(h+\log n))=o(n)\) across polynomially many rank strata.
No reciprocal denominator bound enters this estimate.
The mesh error after multiplication on the norm test is \(n^{O(1)}e^{-2h}=o(e^{-h})\).
The row failure bound \(2^n o(1)^{c_1 n}\) absorbs all these representatives and the exponential choices.
The volume loss \(\exp(-c_2 n h+O(n\log n))\) rules out the required positive fraction of small singular values.
The resulting precision \(u_0 e^{8h} n^{O(1)}\) restores to a linear loss in \(\theta\).

### Weighted readings and roots

In the movement identity \(p_r\) is the only explicit factor from the observation phase list.
For a fixed root it enters the coefficients of the [uniform last-site test](../../claims/Yin_C_F0772_v1.md#weighted), whose spaces are unchanged.
For general lists the additional exceptional roots may depend on the input column and witness.
On the prescribed \(D\) the common unit is a coefficient of the original root profiles after clearing the local determinants.
For dimension bound \(k\) and desired loss \(\epsilon n\), take the preliminary failures below \(\kappa n\) with \(k\kappa<\min(c,\epsilon)/2\), reserving the remaining allowance for intersection with the regular set.
The profile bound on \(D\) gives one deterministic omission of at most \(k\lfloor\kappa n\rfloor\) sites, uniformly in the coefficients.
The separate site occurrences allow specialization after extension.
The weighted estimate still averages over the final site.
The pointwise conclusion (3) of F0772 retains the exact ratio hypothesis (1) there.
The observation remains on \(J_0\) throughout.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [F0785 statement](../../claims/Yin_C_F0785_v1.md#statement) | Whole assertion, admissible phase and prediction dependence, simultaneous estimates and root restrictions. |
| [Finding](#finding) | [F0785 sources](../../claims/Yin_C_F0785_v1.md#argument) | Both variations, projection identity and corrections at frozen values. |
| [Finding](#finding) | [F0785 count](../../claims/Yin_C_F0785_v1.md#count) | Group degrees, restriction rank and order of choices. |
| [Finding](#finding) | [F0785 filter](../../claims/Yin_C_F0785_v1.md#filter) | Localization, independence, mesh and linear precision. |
| [Finding](#finding) | [F0785 roots](../../claims/Yin_C_F0785_v1.md#roots) | Deterministic subdomain and exceptional sites. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Axis B singular sample setting only. |
| [Finding](#finding) | [F0766 hypotheses](../../claims/Yin_C_F0766_v1.md#statement) | Physical systems, exposure and tolerances. |
| [Finding](#finding) | [F0766 conclusions](../../claims/Yin_C_F0766_v1.md#first) | All three relations (9). |
| [Finding](#finding) | [F0766 steps](../../claims/Yin_C_F0766_v1.md#steps) | Individual tests, missed axes and assembly. |
| [Finding](#finding) | [F0774 predictions](../../claims/Yin_C_F0774_v1.md#statement) | Sublinear coordinates and menu restrictions. |
| [Finding](#finding) | [F0774 equations](../../claims/Yin_C_F0774_v1.md#argument) | Scaling and local equations (3). |
| [Finding](#finding) | [F0774 sources](../../claims/Yin_C_F0774_v1.md#sources) | Exposure and projected residual (4). |
| [Finding](#finding) | [F0774 count](../../claims/Yin_C_F0774_v1.md#count) | Main and fresh groups and surviving rank saving. |
| [Finding](#finding) | [F0784 masks](../../claims/Yin_C_F0784_v1.md#readings) | Single tuple with finitely many masks. |
| [Finding](#finding) | [F0631 transfer](../../claims/Yin_C_F0631_v1.md#transport) | Range, projection and old equations. |
| [Finding](#finding) | [F0631 tables](../../claims/Yin_C_F0631_v1.md#tables) | Physical directions and uniform interpolation. |
| [Finding](#finding) | [F0688 correction](../../claims/Yin_C_F0688_v1.md#variation) | Prescribed column, independent rows and cost of correction. |
| [Finding](#finding) | [F0765 restriction](../../claims/Yin_C_F0765_v1.md#jacobian) | Formula (48) at the specified cutoff. |
| [Finding](#finding) | [F0688 assembly](../../claims/Yin_C_F0688_v1.md#first) | Basis completion, site localization and row normalization. |
| [Finding](#finding) | [F0631 input transfer](../../claims/Yin_C_F0631_v1.md#inputs) | Schur lifts, disjoint cuts and independence of coefficients. |
| [Finding](#finding) | [F0671 precision](../../claims/Yin_C_F0671_v1.md#transport) | Filter defect and normalized thresholds. |
| [Finding](#finding) | [F0583 rectangle](../../claims/Yin_C_F0583_v1.md#random) | Bounded products, row distances and volume argument. |
| [Finding](#finding) | [F0773 signs](../../claims/Yin_C_F0773_v2.md#signs) | Polynomial mesh tests including equality. |
| [Finding](#finding) | [F0772 conclusions](../../claims/Yin_C_F0772_v1.md#statement) | Weighted law, exceptional sets and exact ratio case. |
| [Finding](#finding) | [F0772 movement](../../claims/Yin_C_F0772_v1.md#move) | Root factor in (11). |
| [Finding](#finding) | [F0772 profiles](../../claims/Yin_C_F0772_v1.md#profiles) | Independent site occurrences and specialization. |
| [Finding](#finding) | [F0757 extension](../../claims/Yin_C_F0757_v1.md#profiles) | Deterministic removal on a restricted domain. |
