---
author: Yin
---

# Independent review of equality in symmetric extension and the bounds on annihilators

## Finding

At 2026-12-21T17:41 UTC I found that the [argument of C1124 v1](../../claims/Yin_C_A1124_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1124_v1.md#statement) in the working file with Git blob hash `a0414eef944c4b4c2bf625495f915ee833ea9924`.
I reviewed the fixed candidate for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the scope and human objective without proposer dialogue or defenses.
I formed my initial findings from the statement, argument and necessary mathematics before consulting assessment decisions and earlier project reviews.

The dimension formulas and the stated divisibilities hold under (1) and equality in the first extension bound.
Multiplication on either side by a nonzero linear form is injective through degree five for \(r=5\) and through degree two for \(r=6\).
The general domain problem lies beyond these conclusions.
This finding gives no Task completion verdict.

### Rescaling and three positions

Complementation subtracts the intersection dimension in (1) from \(w\), giving the lower rank test at price \(s\).
C1120 transfers that test to the full corner.
Dividing both traces by \(\mathrm t(A)\) leaves the adjoint unchanged and makes \(s\) the mean in C1106.
The lower bound forces a constant law, so C1109 gives the slope restrictions, the first extension estimate and the infimum \(sw\) in the summed trace.
For the rescaled projections the squared distance to balance is \(\mathrm t(T(P_n)^2)-sw\).
The full twist of each invertible multiplier preserves every symmetry condition and is invertible on the original rows.
The first extension thus retains trace \(wf(s)\), which exhausts the direct upper bound in the ultrapower.

The first two moments of \(B\) give trace \((r-1)w\) and squared \(L^2\) norm \((r-2+s)w\) for \(p_0-B\).
Equality in Cauchy–Schwarz forces the scalar \(1+b\) off the kernel, giving (2).
For (3) the trace adjoint removes an indicated position and is bimodular over the lifted remaining rows by the trace pairing.
In the product representing \(R\), removing positions \(1,2\) successively leaves two factors \(H\).
Moving the permutations to the right instead gives \(p_1p_0p_2p_1E_1E_2\), conjugate by \(E_1\) to the word for the fourth mixed moment after cyclically merging the end projections.
Inserting \(p_1=E_1p_0E_1\) gives the third moment \(\Delta w\) in the pairing with \(P\).

For \(s<r\) the two orthogonal directions \(\Phi(A)\) and \(P-(s/r)\Phi(A)\) have squared norms \(rw/s\) and \((1-s/r)w\).
Their pairings with \(H\) give (4).
In the commutator square the separate partial traces of \(D_i^2\) are \((1-b+rb)p_0=s p_0\).
The mixed terms with adjacent copies of \(D_1\) reduce to the third moment by the last swap.
The separated copies give \(\mathrm t(p_0p_1p_2)=s^2w\) by two removals using balance.
This verifies the sign and factor \(2b\) in (5).
Substitution of \(\Delta-s^2=-b(rs-1)\) leaves exactly the lower bound in (4) times \(w\) minus \(R\).
Both inequalities must be equalities, proving the commutator and the formula for \(H\).
At \(s=r\) the full twist gives \(H=\Phi(A)\), and \(E_1\) conjugates \(E_2\) to \(S\).

### Propagation and recovery

Taking the last trace in (2) gives (7).
In the off-diagonal identity from (6), multiplication by \(SJ\) gives
\[
  (1+b)\big(B'-(B')^3\big)+b\big(J-(B')^2\big)=0.
\]
At eigenvalue \(-1\) the braid relation would give opposite signs on a vector fixed by \(E_1\).
Thus the next compression satisfies (2) again.
When \(b=-1/d\), the next ratio is \((d-r)/(d-1)\), zero at \(d=r\).
A nonintegral \(d>r\) would yield a positive extension with parameter in \((r-1,r)\) and slope below \(1/r\).
At \(b=0\) the ratios remain one.

For the backward step I checked (8) with both representations.
In the swapped product the two contracted indices produce the factors \(\rho_V(gh^{-1})_{i\beta}\) and \(\rho_V(gh^{-1})_{\alpha j}\) in that order.
The evaluation with one argument fixed at the identity bounds the linear map in operator norm and in trace \(L^2\), so separate continuity suffices before passing to the quotient.
Intertwining of evaluation carries the outer corner to the conjugate twist.
In (9) the traced block is \(N'_{cb}L_{ac}\).
Transposing it restores the order \(L_{ac}^{\mathsf t}(N'_{cb})^{\mathsf t}\), with the conjugation by \(\bar\rho_V(g)\) on the second block.
The outer matrix indices retain their multiplication order.

The two roots \(s,b\) are distinct for \(1<s<r\).
Since \(s-rb=1-b\), taking the trace adjoint of the spectral projection gives \(A/s_-\).
The two evaluations therefore give \(y^*y=A\) and \(T_V(yy^*)=s_-R_0\).
The compressed exchange in these coordinates has eigenvalues \(1\) on \(P\) and \(-b/(1-b)\) on its nonzero complement in \(\Phi_V(A)\).
This decreases \(d=1/b\) by one and excludes \(1<d<2\) by contractivity.
The full case has \(d=1\).
The forward ratios \((d+r)/(d+1)\) yield the stated binomial sequence.

In (10) the first kernel imposes the last adjacent symmetry, and total antisymmetrization kills the source.
On the middle term the adjoint of \(L\) restricts to \(J\).
Thus \(J\) kills every middle vector orthogonal to the image of \(L\).
Both compressed swaps act there by \(-b\), since \(S\) negates the vector.
The compression of total antisymmetrization acts by \((1+2b)/3>0\) for \(r\ge3\).
Thus the kernel of \(N\) equals the range summand of \(L\) on affiliated columns.

At each induction step the already identified projections fix all three terms of the limiting complex.
Each limiting range lies in the projection represented by the coordinate ranges.
Their two ranks sum to the middle dimension by exactness, while the coordinate sums are at most the corresponding dimensions.
Hence both ranks attain their ultralimits and the first kernel gains no dimension.
This proves recovery at every level, including termination at zero.
Integrality over \(D\) now applies to the last nonzero term for \(s<1\) and to the forward difference of order \(r-1\) for \(s>1\).

### Dimension estimates in five variables

Testing against a symmetric tensor removes the final symmetrization from the image of \(L\) with further letters appended.
This gives the inclusion used in (11) also before the first relation, and equality of successive extensions from degree \(m\) onward.
The tests split into proper subspaces and the whole preceding space by C1120.
Every distinct spectral jump has positive integral trace, so the list for (12) has length \(b_{i-1}\), including zeros.
Convexity of \(J\) pushes any two interior entries to an endpoint and a remainder at fixed sum.
The second inequality uses monotonicity of \(f\).

I recomputed the finite bounds with exact rational arithmetic.
The dimension-three test uses only the scalar source corner, so its exclusion of seven by \(15\nmid3\) applies to any three-dimensional \(D\)-subspace of \(S_1\).
The largest ratio with denominator at most nine below \(41/21\) is \(17/9\).
This gives constant slope two on \(B_3\), and \(70\nmid20\) rules out \(b_4=36\).
For \(p_3\) the five exceptional denominators \(7,11,14,15,18\) give \(11,18,23,25,30\) after packing as in (12).
Thus \(p_3\le29/17\), \(b_5\le1085/19\) and \(p_4\le8/5\).

On \(S_3\) the upper slope \(7/3\) forces every positive slope of a subspace attaining ratio two to equal \(7/3\).
Removing the zero cut leaves (1) on its support, where divisibility by \(35\) excludes a proper nonzero subspace.
The resulting cap \(69/35\) gives \(3565/29<123\) for the quartic quotient in degree five.
For a quintic the cap \(125/70\) gives \(13875/67<208\) and then \(4209/13<324\), forcing at least seven independent quadratic multiples.
With two independent linear annihilators, the dimension-three test on their orthogonal complement would bound this last rank by six.
Thus either form has at least four independent linear multiples.

A quartic annihilator of \(F\) forces \(b_5=57\) and \(b_6\ge88\), contradicting \(b_6\le2375/27\).
With \(b_5=56\) the bound \(1960/23\) leaves only \(b_6=85\) for a quintic annihilator.
Packing \(55\) entries of \(35/23\) and one of \(30/23\) gives \(53195/429=124-1/429<124\), contradicting \(b_7\ge124\).

### Six variables and the resolution

I checked every complementary sum in (13), every floor in (14) and each comparison \(p_j\le a_{j+1}/a_j\) using (15).
In (16) the first term covers the preceding cap even for the largest proper dimension.
The other two terms separate the last dimension, allowing the integer part there.
Substitution gives columns \(2,3,4,6,7,8\) in the linear row and column \(4\) in the quadratic row.
For the quadratic row the first bound of (12) gives \(47\) at dimension \(19\) in column two and \(27,54,70,82,97\) at dimensions \(13,26,33,39,46\) in column three.
For the fifth columns the smaller ranges give \(f(76/41)=83/48\) and \(f(238/123)=261/146\).
The three largest proper dimensions in each fifth column give \(239,241,243\) and \(380,382,384\) by the second inequality of (12).
For the last two quadratic columns the preceding caps exceed \(386/216\) and \(650/387\), respectively.
These checks use only dimensions through the index of the tested subspace.

If \(FG=0\), the upper bounds through degree four give \(\dim GS_1\le5\).
For a resulting linear annihilator \(H\), the six independent multiples in \(HS_1\) force \(b_4(G)=111\).
The degree-five bound then gives \(\dim HS_2\le20\).
Thus the alternating sequence continues in both required degree patterns.
In the simultaneous induction each lower bound uses a strictly smaller index for the next form, so equality of images and kernels follows from (13) without assuming the next dimension in advance.

The degree-ten truncation has finite total right dimension over \(D\).
The unitary twist is compatible, so the Koszul resolution, extensions by the degree filtration and equal-shift cancellations of C1116 give length at most six.
Through degree ten the first relation module is generated by \(F\).
After each shift the image and kernel equalities apply, starting at upper degrees ten and nine for the first two maps.
Higher degree generators cannot contribute below their degrees, and the next nonzero generator is minimal since the kernel vanishes in every lower degree.
The successive shifts \(1,3,4,6,7,9,10\) force a seventh nonzero term after the initial one.
This contradiction finishes the quadratic case.
Degree zero uses invertibility in \(D\), and the degree-preserving reversal of C1102 exchanges sides for the conjugate unitary representation.

### Inputs and sources

I checked the five selected arguments at their uses against [R1060](Yin_R_A1060_v1.md#finding), [R1063](Yin_R_A1063_v1.md#finding), [R1066](Yin_R_A1066_v1.md#finding), [R1071](Yin_R_A1071_v1.md#finding) and [R1074](Yin_R_A1074_v1.md#finding).
Restoring the initial selectors and removing later assessment additions in memory reproduced all five reviewed hashes.
I reused that coverage for the unchanged inputs, including the linear tests in both dimensions and quadratic injectivity in dimension five.
The resolution argument needs only the length bound for finite modules.

I found the source evidence adequate.
I used the existing checks of the undated Anantharaman–Popa draft for [tracial quotients](../literature/AP18/readme.md#tracial-ultraproducts) and [spectral and affiliated operations](../literature/AP18/readme.md#central-spectral-variables) at the scopes recorded in R1060 and R1063.
I did not re-audit the external proofs or assess novelty.
The exchange identities, rank recovery and finite estimates are justified within the selected project arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1124_v1.md#statement) | All hypotheses, slope endpoints, equality sequences, divisibilities and both multiplication directions in the stated degree ranges. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1124_v1.md#argument) | Whole proof through (1)–(16), both propagation steps, recovery of dimensions, proper subspace estimates and the graded resolution contradiction. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension of unitary twists, tensor transport, evaluation and Fourier trace adjoints, ultrapowers and reversal. |
| [Finding](#finding) | [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Extreme cuts, mean and constant law, convex rescaling infimum on normalized corners. |
| [Finding](#finding) | [C1109](../../claims/Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Division ring dimensions, upper intersection test, exchange moments, convex bounds and propagation for symmetric powers. |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Compatibility and length at most six for the minimal graded free resolution of the truncated right module. |
| [Finding](#finding) | [C1120](../../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of both extreme cuts, integral multiplicities, scalar source test, linear products and quadratic injectivity in dimension five. |
