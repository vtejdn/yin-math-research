---
author: Yin
---

# Independent review of scalar recovery on a smallest pair of row spaces

## Finding

At 2026-12-26T14:55 UTC I found the full argument of [Yin_C_F0622_v1](../../claims/Yin_C_F0622_v1.md#decision-rows-candidate) sound for the fixed observation row and the stated array model.
I found no remaining proof or source gap at that scope.
I reviewed the candidate in isolation as an agent outside its development, using the fixed mathematics, the indicated Task definitions and the necessary source facts.
I received no development discussion, defense or earlier review finding.
This finding concerns the recovery inequality, with no conclusion on invertibility of a random denominator or convergence of Brown measures in [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).

I read the fixed data for the exceptional points as including \(a\).
The list in the statement does not name this row separately.
The functions used to evaluate the observation and recover the quotient can depend on \(b\) through \(a=bV_*\).
A finite exceptional set uniform as \(a\) varies would require separate justification.

### The two fields and the minimum

On every pair with the image inclusions, right multiplication by the substitution embeds \(a_0\) copies of the source into \(a_0\) copies of the target.
This works for dimensions over \(F\), over \(k=\mathbb C(z)\) and on finite complex subspaces, since all auxiliary entries are complex.
Equality on the selected pair makes the compressed substitution invertible.
A smaller equal pair for its coefficients containing \(b\) on the target side would lift in the two row bases and contradict minimality.

I checked the minimum construction of Yin_C_F0493_v1 through its equation (6).
In particular, the compressed coefficients have no common left null row, so \(\sum_j L_jH_j=I_l\) has a solution over \(F\), including the drift in the sum.
In a fixed \(k\)-basis of the rows, clearing the denominators of the coefficient matrices costs bounded numerator degree independently of the finite list prescribed in the target.
This bounds the integer minima from above.
Their largest value persists on enlarging \(U_*\).
Submodularity follows since \(R\) preserves intersections and \(R(Q)+R(Q')\subseteq R(Q+Q')\).
The overlap of consecutive translates contains the required translate of \(U_*b\).
For a strict addition starting from a space containing \(S_m\), the intersection contains the corresponding translate of \(U'b\) and has smaller dimension than \(Q_*\).
It therefore costs at least \(b_*+1\) in boundary, giving (2).

The \(k\)-rank of \(Q_*\) is the linear growth coefficient of \(\dim_{\mathbb C}Q_m\) by the independent translates of a basis and a fixed denominator bound.
The identity with \(H_j\) places \(R(Q_m)\) inside \(\sum_j Q_mH_j\).
In coordinates adapted to the limiting source span this gives the same upper growth bound with its own \(k\)-rank.
Since the two complex dimensions differ by \(b_*\), the limiting pair has equal \(k\)-dimensions.
Its target contains \(Fb\) by the enlargement.
The dimension formula and the substitution inequality force equality for both sums and intersections of equal pairs.
The intersection of all simultaneous scalar translates stabilizes after finitely many intersections by finite \(k\)-dimension, still contains \(b\) on the target side and is invariant under \(F^\times\).
Dividing its dimensions by \([F:k]\) gives an equal pair over \(F\), hence the full pair.
This proves the required full spans without transferring the strict expansion assumption of the trace example.

### The common noise kernels

Here \(N_\infty\) is the row annihilator of \(K_\infty\).
For nonzero \(v\in K_\infty\), invertibility forces \(L_0v\ne0\).
If \(bv=0\), the row annihilators of \(L_0v\) and \(v\) would form a proper equal pair containing the observation in the target.
This proves injectivity of \(b\) on the kernel and leaves the two cases in (3).

A \(k\)-basis of \(N_\infty\) lies in one \(N_{m_0}\) by increasing spans.
For a fixed list of \(s\) rows in \(N_\infty\), one common polynomial denominator and a fixed increase of \(m_0\) suffice to place the cleared rows in \(N_{m_0}\).
Since \(zN_i\subseteq N_{i+1}\), imposing membership in \(H\) on a common polynomial multiple of these rows costs at most \(st\) linear conditions on \(m-m_0+1\) coefficients.
This works uniformly in \(H\), even though the multiplier can depend on it.
When \(K_\infty=0\), use a basis of \(U_*b\).
In dimension one the matching row \(\lambda\) exists by extending the functional \(L_0v\mapsto bv\) from \(L_0K_\infty\).
The listed multiples of \(\lambda L_0-b\) and \(\lambda L_j\) then give \(fU_*\lambda\subset R(H')\).
Testing on \(K_\infty\) separates \(fU_*b\) from \(H\) and, after drift, \(fU_*\lambda\) from \(R(H)\).
The target gains exactly \(\dim U_*\) dimensions and the source at least that many, proving (3).

For the finite dual maps the annihilator of the summed image of \(E\) is \(R(\operatorname{ann}E)\).
Applying the resulting gain formula to \(K_m\) uses (3) at codimension zero and forces \(D_m\) to be injective there.
Equation (2) gives positive gain on every nonzero subspace of \(\ker T_m\), so its intersection with \(K_m\) vanishes.
For \(E_0+K_m\) the codimension tested in (3) is exactly \(\dim E_0\) inside \(N_m\).
Projection drops exactly \(\dim K_m\) drift dimensions from that summed image.
Thus \(d_0\ge-b_*\) in general and \(d_0\ge0\) when \(\dim E_0\le t\).
The type one estimate uses both the gain on \(E_1\) and injectivity of the stacked noises on \(E_0\).
It gives \(d_1>0\) for nonzero pairs and \(\rho d_1>b_*\) when \(\dim E_0>t\).
This verifies the weighted inequality before fixing the finite maps for the probability estimates.
No bound on \(\dim K_m\) uniform in \(m\) was used.

### Omitted columns and evaluation

I checked the hypotheses of Yin_C_F0494_v1 and the extension in Yin_C_F0495_v1 for these maps.
The linked input model includes independent unordered entries within size, centered off-diagonal entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
Retaining \(\lceil\rho n\rceil\) observed sites meets both type proportions eventually, and restriction cannot increase either the observation error or \(\dim Z\).

In the independent rectangle test the free columns add at most \(g|T_*|\dim R(Q_m)\) dimensions.
Its dimension threshold precedes the choice of the positive count fraction, so the exceptional support and omission fractions can be chosen small enough.
The old principal block contains the omitted columns, with their rows erased.
Their projected images cost the same dimension bound while the drift estimate can use fictitious type zero columns there.
This preserves the positive rank margin and independence of the cross rows.
The zero-diagonal bounds and fixed-accuracy comparison apply to the stated arrays, including singular real covariances.
The exponential bounds allow the extra choices of \(T_*\).
The inverse argument counts only ordinary input blocks, giving error amplification at most \(n^2\) without bounding the free variables.
If both test spaces vanish, the observed input is recovered directly by injectivity of \(T_m\).

Write \(\Delta\) for the sum of discrepancies in (1).
The map \(W_*\) takes \(\mathcal J^D\) into \(\mathcal J^l\) and intertwines the pencil with the compressed system on \(x'=V_*x\).
Evaluation on \(R(Q_m)\) sends the nearest correction into the free columns of the first output.
Discarding \(K_m\) at unobserved sites preserves all noises and changes the drift only in \(\ker P_0\).
The second output lies within \(C\Delta\) of the restricted \(Z\) tensored with \(S_m^*\), since each observed row is a multiple of \(b\).
Restriction from \(K_m^\perp\) to \(N_m^*\) is a fixed isomorphism.
Each row of any fixed quotient killing \(K_\infty\) is an \(F\)-linear combination of rows in \(N_m\).
Thus the final quotient is recovered off the observation-dependent set with error \(Cn^2\Delta\).
Spanning the images under constant channel matrix units costs only \(C\dim Z\) and allows every evaluated combination.

### Common space and reverse substitution

At each stage let \(K\) be the current common noise kernel and \(D'\) the current drift.
The substitution maps \(K\otimes F^{a_0}\) isomorphically to \(D'K\otimes F^{a_0}\) by \(D'\otimes I\).
It descends to an isomorphism on the two quotients.
Each nontrivial removal reduces the channel dimension, and the composite domain quotient kills the initial \(K_\infty\).
All target changes preserve the corresponding copies of \(\mathcal J\), so the final residual is bounded modulo those copies by \(C\Delta\).

For a nonempty final quotient of dimension \(r\), the stacked noises have a left inverse over \(F\).
The common exterior estimate concerns only the arrays and permits \(T_*\) as the initial set.
For a nonempty moving set \(E\) and fixed integer \(h\ge2\), use the exterior estimate at \(s=\lceil |E|/h\rceil\).
The product \(H[H^\dagger,t\pi_{\ker H}]\) of the exterior matrix and the test matrix has squared Hilbert–Schmidt norm at most \(n\).
For large \(t\), outside fewer than \(s\) sites in \(E\), the kernel blocks vanish and the inverse blocks have norm at most \(\sqrt{n/(cs)}\).
The restricted inverse therefore recovers the stacked noise values at polynomial cost, leaving fewer than \(|E|/h\) sites.
In the iteration the channel maps cost a dimension factor \(1+g(g+1)r^4\) independent of \(h\).
Choosing \(h\) with \(\log_h(1+g(g+1)r^4)\le\alpha\) gives the claimed \(Cn^\alpha\dim Z\) cost.
At most \(1+\log_h n\) steps with polynomial loss give the stated exponential in \((\log n)^2\).
The common coordinate space uses at most \(2r\theta n\) dimensions.
For an empty quotient both starting spaces may be zero.

In reverse order a removed group equals a correction in copies of \(\mathcal J\) minus the affine block applied to the remaining coordinates, up to \(C\Delta\).
The inverse basis change and this block together use only channel matrices tensored with the identity or one ordinary array.
Spanning their matrix-unit images separately on the two spaces preserves the common space's independence of \(I,Z\).
The resulting common dimension is at most \(C_*(\theta+g\delta)n\), where \(C_*\) is independent of these fractions, since there are at most \(l\) removals.
One can therefore choose \(\theta\) and then \(\delta\) to meet \(\epsilon n\).
The other dimension grows by a fixed factor, including when \(Z=0\).

All field entries for the evaluations, quotients and inverses can be fixed before the iteration parameters.
The regular sheet convention gives bounded values on each permitted compact after finitely many base deletions.
The spaces use only sample maps and fixed complex spans.
The zero-diagonal squared Frobenius mean \(n-1\) gives a summable \(O(n^{-3})\) norm tail at \(n^2\), and every ordinary diagonal has modulus at most one.
The fixed number of reverse steps therefore preserves the precision in (1).
By (D-trunc) the expected number of sites with a large diagonal is \(o(n)\).
Concentration of independent site indicators makes the failure of the \(\delta n\) allowance exponentially unlikely.
All probabilistic failures are summable at the fixed choices, so arbitrary cross-size coupling is allowed.

I checked the indicated source interfaces as proved project inputs and the adaptations above.
I did not re-audit the external proofs underlying those inputs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0622_v1.md#statement) | All hypotheses and (1), including simultaneous sets, spaces, dimensions and regular levels for fixed data. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0622_v1.md#argument) | Whole proof, including the minimum and passage from the rational to the coefficient field. |
| [Finding](#finding) | [Noise kernel](../../claims/Yin_C_F0622_v1.md#noise) | Both cases of (3), finite duality and weighted inequality. |
| [Finding](#finding) | [Reconstruction](../../claims/Yin_C_F0622_v1.md#reconstruct) | Partial recovery, repeated quotients, exterior iteration and reverse steps. |
| [Finding](#finding) | [Sheets](../../claims/Yin_C_F0423_v1.md#curve) | Finite pole and rank exclusions, compact bounds across sheets. |
| [Finding](#finding) | [Trace and weights](../../claims/Yin_C_F0493_v1.md#statement) | Trace example and exact two-type dimension test. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_F0493_v1.md#minimum) | Substitution, submodularity and rational degree bounds. |
| [Finding](#finding) | [Saturation](../../claims/Yin_C_F0493_v1.md#saturation) | Minimum dimension and proportional gain with the enlarged generating space. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0493_v1.md#noise) | Equation (6) for equal limiting ranks. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0493_v1.md#dual) | Evaluation identities and dimension formula. |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0494_v1.md#statement) | Finite-map hypotheses, uniform spread test and inverse outside few sites. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_F0495_v1.md#omissions) | Free columns, old projection and ordinary inverse. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0495_v1.md#lift) | Observation and residual images up to restriction to the noise row span. |
| [Finding](#finding) | [Common set](../../claims/Yin_C_F0495_v1.md#exterior) | Uniform exterior estimate with arbitrary fixed reduction factor. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0495_v1.md#iteration) | Stacked left inverse on the final quotient and both growth estimates. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0428_v1.md#rows) | Dimension and count order for the free columns and exterior estimate. |
| [Finding](#finding) | [Array bounds](../../claims/Yin_C_F0399_v1.md#proof) | Zero-diagonal row and high singular count bounds used in the two-type argument. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-dimensional Lindeberg comparison for the cross rows. |
| [Finding](#finding) | [Input](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry normalization, independence, off-diagonal and diagonal hypotheses. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the motivating question only. |
