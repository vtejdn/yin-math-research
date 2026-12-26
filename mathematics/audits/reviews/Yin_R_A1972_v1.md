---
author: Yin
---
# Information from integer parts and the test by stationary signs

## Finding

At 2026-12-26T20:51 UTC I found that the full argument of [C2005 v1 at its initial decision](../../claims/Yin_C_A2005_v1.md#decision-initial) establishes all three parts of its statement.
I reviewed the fixed text for Yin as a separate agent outside proof development.
I formed my mathematical judgment from the statement, argument, [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematics used from the five direct dependencies before checking their selected decisions and review records.
I received no development discussion, author defense or earlier verdict on this Claim.
The equivalences concern the torsion-free determinant tests, while the examples with variable signs concern the expected root trace of a field.
They leave both questions for constant group-ring coefficients open.

### The two entropies and the order of the limits

For square convolution the initial projection of the polar isometry is the identity by injectivity, so equality of traces and faithfulness give the same final projection.
Thus every nontrivial finite linear combination of rows is nonzero.
An invertible minor gives a bounded compactly supported joint output density by conditioning on the remaining inputs.
For an integral combination one nonzero integer frequency suffices to kill its Fourier coefficient by integration in the corresponding uniform variable.
This gives product Haar law for the fractional parts even when the real outputs are dependent.
The integer parts lie between \(-D\) and \(D-1\).
Splitting the conditional density into intervals gives \(h(Y_x\mid Y_F)=h(Z_x\mid Y_F)+H(K_x\mid Z_x,Y_F)\).
Knowing \(Y_F\) is equivalent to knowing \(Z_F,K_F\).
Independence of \(Z_x,Z_F\) now gives (1) and monotonicity in \(F\).

Subtracting the row projection changes only a conditional translation and leaves variance at most \(d_x(F)^2\) after dropping the conditioning.
The Gaussian comparison gives the lower bound in (2).
For the other direction, the derivative of \(2\cos^2(\pi t)\) has integral zero and its square divided by the density integrates to \(4\pi^2\).
Consequently the squared directional score has mean \(4\pi^2\) in every unit direction, independently of the number of inputs.
Integrating along the residual direction bounds the mean conditional supremum by \(2\pi\), since the normalizing line integral cancels against the marginal density.
Conditioning on the orthogonal component and the uniform inputs fixes \(Y_F\).
The remaining scale is \(d_x(F)>0\), so Jensen's inequality gives the lower bound \(\log d_x(F)-\log(2\pi)\) on the real conditional entropy.
Adding at most \(\log(2D)\) from \(K_x\) gives the asserted upper constant.

At a fixed order (3) splits the information by the chain rule.
For \(y\prec x\) both entropies in the difference eventually use increasing lists exhausting \(K_{<y},Z_{<x}\), with \(Z_x\) added in the second.
Each is bounded between zero and \(\log(2D)\), so taking the difference and averaging commute with the limit.
On any finite increasing list of such \(x\)'s the conditioning after each drop is contained in the conditioning before the next.
The sum of drops is at most \(H(K_y)\), proving (4) by nonnegativity.
Translating \((o_i,(g,j))\) to \(((g^{-1},i),o_j)\) exchanges the two root sums.
For the finite comparison symmetry places \(x\) in \(B_R(y)\), so the same nesting holds already at fixed \(R\) for \(r_R\).
Its conditioning lists exhaust the same limits.
The positive-part bounds follow by subtracting at most the summed incoming capacity and by discarding the subtraction.

The total \(J_R\) increases, while a fixed removed neighborhood contributes a finite convergent sum.
Removing it first and then exhausting the neighborhoods gives exactly \(J=\mathcal E+\sum_{i,y}q_\infty(o_i,y)\), including \(J=\infty\).
This argument does not interchange the two limits.
In [C1414 (1)](../../claims/Yin_C_A1414_v1.md#distances) the columns of \(A^*/D\) have distances \(d_x/D\).
The scale terms \(2k\log D\) cancel, and division by two gives \(\sum_i\mathbb E[-\log d_{o_i}]=-\mathcal P(A)\).
The common lower bound \(-\log D\) permits decreasing distances to zero.
Writing \(P_+\) for the positive logarithmic integral gives
\[
 L-P_+-kc_0\le J\le L-P_++k\log(4\pi D).
\]
Now \(0\le P_+\le k\log D\) and the removed sum is at most \(k\log(2D)\), giving exactly (6).
For the Task, right cosets reduce to a countable support subgroup.
At subgroup order one [C1397, parts 1 and 3](../../claims/Yin_C_A1397_v1.md#statement) give the injective tests without a rank hypothesis, including the divergent injective witness in the rank failure alternative.
The individual test ranges over torsion-free groups.
On injective tests one may choose \(D\) equal to the total coefficient sum, giving uniform constants at fixed size and sum.
The zero matrix has omitted-zero integral zero.

### Random coefficients and periodic blocks

For each fixed field the finite calculations use injectivity of the adjoint, integrality and the same bounds on both sums.
Averaging preserves the transport identities by joint stationarity.
For the logarithmic identity, the regularized Schur complement is the constrained minimum even for the empty past.
The padded compression difference has trace norm at most \(4q\), hence the trace increment at length \(j\) is at most \(4j q^j\) in absolute value.
After division by \(j\) this dominates the grouped series for fixed \(\varepsilon>0\).
Finite propagation stabilizes each length, and each walk with a distinguished start transfers once to its largest site even on repeated visits.
The expected incoming sum is therefore the power trace.
Testing finite vectors gives the limit of the minima as \(\varepsilon\) decreases.
The logarithms are bounded above by \(\log(D^2+1)\) for \(0<\varepsilon\le1\).
Cycling powers gives identical compactly supported averaged laws for \(TT^*,T^*T\), so monotone convergence gives the same distance identity and (6).

Taking \(f=\mathbf1_{(0,1)}\) in [C1222 (3)–(4)](../../claims/Yin_C_A1222_v1.md#consequences) gives the required power saving since the size tends to infinity and is polynomially bounded in the scale.
For the original \(M\) types (6) with \(D=3\) gives \(\mathcal E/M\ge M^\gamma-O(1)\).
Padding preserves the summed logarithm and the two degree bounds.
Balancing missing incidences makes the multigraph regular, so counting incidences gives Hall's condition at each matching removal.
In the paired input and output graph for one permutation, alternating colors on each even cycle give two permutations of one fewer bit, including the case of parallel edges.
Induction from a single bit gives the indicated \(2m-1\) layers.

The kernel of the pointer projection in \(H\) is torsion-free abelian, and reduction of the lamps by residue commutes with the shift.
The representatives give unique expressions \(n r(a,p)\).
Right multiplication in (7) adds \(\delta e_p\) before changing the pointer, hence the inverse sites have exactly the stated left displacement within one cell.
In the list of target pointers the extra terminal zero replaces the initial zero, so every pointer occurs at most twice, also for \(m=1\).
Distinct slots separate the two occurrences even for a step that fixes the address.
Each input feeds three first steps, and each new variable appears in its defining equation and at most one later row.
The final rows use distinct matching slots.
This proves the coefficient and degree restrictions including idle identities.
Ordering by target stage gives a unit triangular auxiliary block and Schur complement \(B\).
Bounded invertibility follows by block elimination, and the unit triangular factors have zero logarithm by the bounded product argument in C1478, proving (8).

Right translation by a kernel element \(h\) changes \(n\) to \(h^{-1}n\) and preserves the internal positions.
Uniform phase therefore averages each diagonal over \(7mN\) positions in a block with the regular trace on \(\Lambda\).
Since \(N<2M\), the loss in (9) is at least \(M^\gamma/(14m)\), which diverges.
In the two-type extension the orthogonal sum and difference split the coefficient matrices pointwise.
The second operator has lower singular bound \(2(C-|S|)=2\) and a bounded inverse by the geometric series.
Doubling the scalar operator loses at most \(\log 2\) from its negative integral because its root mass is one.
The sum over types is invariant under the change of basis.
The product at \(\theta\) cancels any input sign and forces the product of the output signs to be constant.
At the identity the input rows have no diagonal term and the auxiliary rows have a unit diagonal, giving opposite products and ruling out such a reduction to constant signs.

For the single field, simultaneous uniform phases project to uniform phases for each period and are independent of the binary residue.
Every finite initial phase image times a finite residue group is transitive under the two translation factors.
An invariant event therefore has constant conditional expectation on every such partition and is trivial since their union generates the sigma field.
This also gives ergodicity of the resulting factor.
The countably many exceptional equalities have probability zero, and each slice has index \(j\) with probability \(2^{-j}\).
The common operator bound and slice invertibility give injectivity of the direct sum and its adjoint.
Nonnegative integration gives infinite expected negative logarithmic integral and (6) then gives infinite \(\mathcal E\).
Truncation uses only finitely many phases and residues modulo \(2^h\), with a finite maximum inverse norm and probability of change at most \(2^{-h}\) at the root.

### Finite observations

Adding \(Y_y\) when \(Z_y\) is known adds exactly \(K_y\), giving the two differences of partial information in the Claim.
The real outputs on \(H\) and the folded outputs on \(F\setminus H\) suffice for the conditioning, so redundant observations create no density assumption.
Testing a frequency of \(Z_x\) against a character of \(Z_F\) and a bounded function of \(X_U\) kills the integral unless the combined row vanishes off \(U\).
Thus the zero subgroup gives conditional uniformity, including \(H=\varnothing\).
Otherwise only multiples of \(m\) survive, giving conditional invariance under translation by \(1/m\).
For a conditional density \(p\) of \(Z_x\), the density at \(t\) after multiplication by \(m\) is \(m^{-1}\sum_{a=0}^{m-1}p((t+a)/m)\).
The summands coincide almost everywhere, so the change preserves entropy without a \(\log m\) term.
The remaining shift to \(\theta\) is known given \(Z_F\).

The smaller conditioning list in (10) is measurable in \(X_U\).
For a bounded function of \(X_U\), subtracting its expectation given that list leaves zero pairing with every test formed from \(Y_H\) and a character of \(Z_F\).
Indeed indices in \(\mathcal K_0\) give measurable tests for that list and other indices vanish by integration off \(U\).
Fourier uniqueness gives equality of the conditional laws needed for (10).
Changing the lift at \(m\) adds an element of \(v(\mathcal K_0)\), and each row in \(H\) belongs to this image.
The inclusions of the two comparison sets in the real span over \(F\) give \(\rho'\ge\rho\ge m d_x(F)>0\).
Translation by any element of \(W_H+v(\mathcal K_0)\) changes the phase by a conditionally known amount.
Dropping the conditioning, unfolding and using the variance bound gives the lower estimate after taking the infimum.
For the upper estimate the residual direction annihilates the conditioning rows, and scaling the conditional line density to slope \(\rho\) divides its mean total variation bound by \(\rho\).
Periodization cannot increase the integral of the absolute derivative, so the mean supremum is at most \(1+2\pi/\rho\).
Jensen's inequality gives (11), also conditionally on the field.

### Sources and limits

I checked the selected statements and arguments at the uses above against [R1372](Yin_R_A1372_v1.md#finding), [R1352](Yin_R_A1352_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding), [R1435](Yin_R_A1435_v1.md#finding) and [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).
The recorded Hall and König attribution in C1478 and R1435 covers the regular matching step.
The Leiserson reference in C482 and R424 covers the Beneš routing argument.
I found no missing substantive source input at these uses.
I used those records without a fresh audit of the external proofs or all transitive prerequisites.
The comparisons with [C1894](../../claims/Yin_C_A1894_v1.md#a-model-with-ordinary-integer-gram-matrices) and [C1631](../../claims/Yin_C_A1631_v1.md#law-order-and-pattern-matrix) concern a weighted circle trace and a determinantal sample respectively.
The reference to S7 supplies motivation only.
No strategy record was used as evidence or inspected in this isolated review.
This finding covers C2005 v1 and makes no Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2005_v1.md#statement) | All three parts, the two levels of testing, hypotheses on the fields and restrictions of the examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2005_v1.md#argument) | Whole proof through (1)–(11), both endpoint sums, the field trace, periodic and ergodic constructions and the conditional Fourier and distance bounds. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Invariant order distances for the scaled adjoint and the closed walk argument for the field extension. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Parts 1 and 3 at subgroup order one, including the two rank alternatives and the uniformity parameters. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed finitely presented torsion-free group, fixed alphabet, sparse boundedly invertible matrices and the power saving in (4). |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Three matchings, routed equations and bounded triangular determinant elimination, with the new placement checked here. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Beneš permutation routing, bit order, layer count and recorded attribution to Leiserson. |
