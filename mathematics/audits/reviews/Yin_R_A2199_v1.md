---
author: Yin
---

# Independent review of the sparse spectral tests in C2234

## Finding

At 2026-12-29T03:20 UTC I completed an initial independent review for Yin of the [proposal through its initial decision](../../claims/Yin_C_A2234_v1.md#decision-initial) dated 2026-12-29T03:17, Git blob `22d24cdd20a8b0e79a0660933910f8540205c2d8`.
I was a separate agent outside proof development.
I read the statement and argument, then the named inputs at the scopes below and the two Task contracts.
I received no development discussion, author defense or prior review finding.

**The full argument establishes both tests and the conditional application.**
I found no substantive gap.
The uniform bounds concern the width and the required list lengths.
The neighborhood and positive margin may depend on the input, and the successful test may vary with the marking.

### Separation and the finite list

For \(N>d\), every nonconstant real vector of sum zero has a positive sum on some \(d\)-subset.
The nonzero minors thus give coercivity by compactness, and the derivatives at the constrained minimum give the common squared row norm \(d/N\).
The invertible complex changes preserve nullity, while the actual test keeps its original entries over \(F\).
In each off-diagonal block the distinct ratios make the squared \(L^2\) norm equal to \(N(d/N)^2\).
The kernel contributes its full dimension to (7), so (9) gives the strict upper bound even at nearby markings preserving the finite inequalities.

For (8), writing \(T\) for the stacked second factor including the projection and \(r\) for the numerical output multiplicity gives
\[
 \operatorname{rk}T\le \operatorname{rk}((Y\otimes I_r)T)+r\nu(Y).
\]
Indeed the dimension lost on the closed range of \(T\) is at most the kernel dimension of the first factor.
This controls every class on the whole selected list from \(N\) equations.
Coordinate restriction on the tuple span supplies the required minors over \(F\), and a constant tuple can be absorbed into the second factor.

### Changing the group and the action

Failure of a common margin gives a single subsequence on which the finitely many limits avoid \((0,\eta)\).
Thus all array nullities tend to zero.
Each positive limiting row increase costs at least \(\eta\) out of \(k\), allowing at most \(h\) additions and a final check at word length at most \(h\) after the commutator.
Restriction to the stack kernel gives (10).
Right-to-left substitution on \(P'\) gives (11) since the functions preserve the cut and restriction to the kernel complement preserves rank under \(C'\).

For (12), passing to the kernel of \(C'_{\Omega'}V'\) costs vanishing dimension.
The remaining image under \(D'_{\Omega'}V'\) lies in the amplified range projection and in a bounded number of action rows by finite propagation.
Its projection is dominated by the compression to those rows, of trace \(r\mathrm t(Q')\) for \(r\) rows because the conjugating permutation fixes the identity fiber.
This proves the two uses in (13) without a bound on the total amplified trace.
By (11) the intertwining error on \(P'\) has vanishing rank and uniformly bounded norm.
Continuous functions supported inside the open interval therefore give vanishing squared \(L^2\) norm, and finite row agreement and polynomial approximation transfer this to the given group.
Exhausting the interior gives (14) on a shorter cut.
The map \(BP\) now intertwines the full selfadjoint operators, so (15) and the unsplit cut identity require no global commutation.

### Splitting and elimination

The bound of \(L\) terms in the column gives at most \(bL(2s+hS)\) terms in the equations, with at most \(h+b+4\) input labels in each product.
The finite row patterns, ratio selections and proper-subspace induction have bounds independent of coefficients and germs.
At most \(b^2\) commutation restrictions leave at least \(R_a\) indices.
For \(w_j=xg_{i,j}u\), the tuple of \(w_jw_{j_0}^{-1}\) is exactly \(xc_ix^{-1}\).
Equality of these tuples is precisely constancy of \(w_j^{-1}\widetilde w_j\) for the two terms, including across terms in a moving old row.
Consequently (8) separates the new rows on the common right projection even in the limiting argument.

A fiber of relative size at least \(1/R_a\) for the violating position would force commutation on that restriction, including for a self-pair.
Distinct preimages in the old action remain distinct after the lift, so the bound on constant positions drops by at least one with \(M_{a-1}\) indices available.
The base case uses dense range on the shortened cut.
The retained contributions have at most \(bk^2\) fixed terms over a finitely generated torsion-free abelian subgroup.
C2200's left dependence and right division apply to the resulting projected identity.
After any necessary Puiseux basis change, division at order \(\alpha\) costs at most \(\lceil\alpha\rceil\) extra powers in the child estimate.
All remaining ratios decay by positive powers, and the finite tree admits one cut independent of the requested exponent.
At the root \(P=C_1XP\) controls the inverse off zero on the cut, contradicting the spectral hypothesis.

### Conditional laws and scope

The next Gram identity ensures positivity nearby even at the last index.
The integral coefficients of \(q^2 X_i\) have total absolute sum at most \(kq^2+K^2\), giving a bounded palette with at most \(1+K^2\) labels.
C2200 supplies the failure of every power bound and the distinct orders \(2^{-j}\).
The ordered polynomial of C2193 persists, and simplicity in C2190 gives the unique local branch even off the original spectrum.
The summed spectral trace outside a suitable open neighborhood of the original spectrum bounds the rank of the escaping part as in C2193 (5).
On the small rectangle the joint measure gives exact equality after the two compressions.
Removing the left compression costs at most twice the rank of \((I-Q_i')Q_{i-1}'\), by commuting each function with its own cut.
Inserting \(Q_{i-1}'+(I-Q_{i-1}')\) gives
\[
 \operatorname{rk}((I-Q_i')Q_0')
 \le \operatorname{rk}((I-Q_i')Q_{i-1}')+\operatorname{rk}((I-Q_{i-1}')Q_0').
\]
Each substitution therefore has vanishing rank error on \(Q_0'\), proving (4) with the same inverse compositions, also for two-point laws.

A gap strictly between zero and one forces a nonintegral rank among the tested matrices.
Clearing denominators preserves ranks, and the recursive torsion-free quotient preserves the finite inequalities through its map onto the given group.
Right cosets preserve the ranks upon embedding in the fixed group of C413.
This verifies the implication for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) conditional on the run.
No string is produced and neither that Task nor [A0006](../../tasks/Yin_T_A0006_v2.md#contract) is resolved.

I checked the cited mathematical interfaces and the attribution of the real objective recorded in C733.
The complex minimization is proved locally.
I used the fixed results at the scopes below without reauditing their full antecedents or original literature.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2234_v1.md#statement) | Both tests, all parameter and palette choices, and the conditional consequence for signed Gram strings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2234_v1.md#argument) | Entire proof from scaling through finite selection, amplification, elimination, spectral transfer and embedding. |
| [Finding](#finding) | [C2200](../../claims/Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Both function options, simultaneous action, reduction of constant positions, affiliated elimination, spectral failure and inverse orders. |
| [Finding](#finding) | [C2193](../../claims/Yin_C_A2193_v1.md#decision-reviewed-local-rank-increases) | Ordered polynomial, joint measure, escaping ranks and comparison with the test for at least \(k\) steps with more than two points. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Nondegenerate conditional laws, simple least root, analytic continuation and increasing quadratic branch. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Infinite signed Gram string hypotheses, positivity, coefficient bounds and small singular values. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free quotient of the finite presentation and universal embedding for any finite marking. |
| [Finding](#finding) | [C733](../../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) | Recorded attribution and formula for the real objective compared with the complex scaling argument. |
