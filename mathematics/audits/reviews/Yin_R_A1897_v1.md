---
author: Yin
---
# Simultaneous correction on commensurate cosets and the rank test

## Finding

At 2026-12-26T09:24 UTC I found the full [C1931 v1 argument](../../claims/Yin_C_A1931_v1.md#argument) correct for the [initial selection](../../claims/Yin_C_A1931_v1.md#decision-initial) of 2026-12-26T09:21 UTC.
I use the usual unital convention for inclusions of tracial von Neumann algebras, as in the amalgamation invoked in the proof.
I was an isolated reviewing agent outside proof development.
I formed my mathematical judgment from the fixed statement, proof, relevant Task contracts and mathematical inputs without proposer discussion, drafts or prior verdicts.
I then checked the selected dependency decisions and the scope of their review bindings.
This finding covers the three assertions of C1931 and their stated consequences.
It makes no completion judgment on A0001, A0003 or A0006.

### Selecting one correction

For \(W\ne0\), continuity and monotonicity of the two spectral integrals ensure that a first simultaneous crossing in (6) attains at least one equality.
The ratio \(v/d=t^2\) increases by a factor at least four per crossing.
If there is no next crossing, \(d(t)\to0\) forces \(v_\infty\le2v_m\), including the case of equality only at infinity.
For the endpoint approximants, write \(\alpha_j\) for the infimum of the low-part norm in the convex hull of tail \(j\).
Choices \(u_j\) approaching those infima satisfy
\[
 \|u_j-u_k\|_2^2\le2\|u_j\|_2^2+2\|u_k\|_2^2-4\alpha_j^2
 \qquad(k\ge j).
\]
The right side tends to zero since \(\alpha_j\) increases to a finite limit.
The corresponding high parts have ranks bounded by the summable tail, so the same convex combinations of approximants converge in measure to an element of the closed space with the asserted square error.

At \(s^2=v_{i+1}/d_i\) the two errors each cost at most \(2K d_i\), using the later square estimate also when the next index is infinity.
Thus (4) gives \(16K d_i\) for the difference and (5) gives the displayed \(16K^2\) bounds.
For \(B=B_0+\sum R_i\), the join of the right supports from \(i\) onward has trace at most \(32K^2 d_i\), also bounding the rank of the limiting tail by continuity in measure.
The triangle inequality gives \(\|\sum_{j<i}L_j\|_2\le4K\sqrt{v_i}/(1-2^{-1/2})\).
This proves the estimates at finite chosen scales.
On an intervening interval either \(d_i\le2d(t)\) or \(v_{i+1}\le2v(t)\), so monotonicity of the corresponding error integral covers the entire interval.
The initial rank bound covers smaller scales, and adding the last low term to the endpoint square error covers all larger scales in the finite case.
For \(W=0\) a single infimum of zero suffices by closedness.

### Rank and conditional cancellation

In the tracial product the two embeddings are normal and preserve spectral laws.
At each positive height the tail of \(x^1-x^2\) is bounded by \(2\rho\) plus the tail of \(L_j^1-L_j^2\) there, which tends to zero.
Taking heights down to zero proves the rank bound.
Over affiliated columns the graph stack has left inverse given by the first block and image equal to its range projection module by the relative inverse.
Thus taking the first block of the graph meet identifies it with the difference kernel even for unbounded rectangular inputs.

For \(P_0=P^1\wedge P^2\), faithfulness gives \(P_0\le Q=s(E(P_0))\).
The common kernel of the two restricted complementary projections is \(P_0+I-Q\), with full expected support.
The free projection argument in C7 v13 applies to a general matrix base by entrywise centering.
Its use of the invertible expected kernel theorem is valid because adjoining the low spectral cut to both kernels gives a lower bound of half the cutoff and the trace of the added cut tends to zero.
Both restricted ranks are \(s-a\) by equality of the two copies over the base, giving (7).
Inside \(Q\), the subspaces \(P\wedge Q\) and \(Q_v\) meet trivially, so removing \(Q_v\) costs at most \(s-a\) dimensions.
Projection onto the first block is injective on the remainder.
Its relative inverse over the base followed by the second projection defines an affiliated matrix whose graph therefore meets \(P\) in dimension at least \(2a-s\).
This proves the stated factor two with the summed trace.

For (3) the single-scale part of C1310 v2 applies after normalizing the trace, with a factor at most two to pass to clipped squares.
The terminal entry determined by the zero sum gives total error rank at most \((1+4(r-1)K_0)\operatorname{rk}Y\), also valid for one entry.
The common right cut preserves both zero sums, costs at most \(rD_s(A)\) in tuple rank and restricts each low entry to a subprojection of its own low cut.
Consequently (5) applies with constants independent of matrix size.
Orthogonality survives amplification by summing the entrywise trace pairings.

### The two lamp constructions

The column polar factors on distinct cosets give \(\|Vp\|_2^2=\tau p\).
On the complement of the left high cut, \((1-q)AT^{[-1]}p\) has norm at most \(1/\sqrt2\) and right support at most \(p\).
Hence the tail of \(T\) at \(s\) is at most \(2h\) times that of \(A\) at \(s/\sqrt2\), giving (8) by integration.
Each coordinate is a contraction times \(T\), proving uniqueness and measure closedness by completeness of the coordinate algebras.
The cut of \(T\) gives the required splitting with costs bounded by \(4hD_s(A)\) and \(4h^2s^2D_s(A)\).
For the rank test the distinct infinite cyclic lamps have product Haar law, so their Vandermonde inverse has entries affiliated with the abelian algebra they generate.
The order \(A z^k=\sum_j(z'_j)^k a_j z_j\) puts that inverse on the correct side.
The first row reconstructs arbitrary \(X\), so the \(h\) terms per coordinate, factor two and \(h\) reconstructed coordinates give (9).

For the involutions, selecting a slot per list in the idempotent expansion produces a tuple whose difference factor kills that term.
For an empty tuple the two upper right Fourier supports in C1928 are disjoint, so the common algebra is block diagonal.
The first upper right corner survives the C1310 correction unchanged, permitting removal of that tuple in (10).
For \(g\notin F\) different subsets change different tuple coordinates, while projection to \(G\) separates different \(g\)'s.
This proves (11) without a cardinality restriction on \(F\).
All remaining right lamps commute with \(U_D\), and each coset summand is killed by one factor.
Distinct translates share precisely the Fourier labels over \(K\), giving \(\|E_Kp\|_2^2\) for their overlap.
Here \(D\le K\le H_I\) for any tuple in the symmetric difference.
Expanding \(Z^{1/2}\) in at most \(l\) left cosets gives \(Z\le lE_D Z\) by the vector sum inequality.
Taking the trace against \(Z=E_Kp\) yields (12), with no normality requirement.

### The single-scale estimate and consequences

Clipping the positive multiplier preserves admissibility and can only lower the objective.
Right variation remains admissible in the original invertible class.
The trace logarithm of \(e^{sH}b^2e^{sH}\) has derivative \(2\tau H\) by cyclicity.
The other remainders are uniformly quadratic since \(f(A)\) and \(b^2\) are contractions.
Testing by the negative sign gives (14), and \(E_Dp\le2E_D f(A)\) gives (15) after taking the trace against \(E_Dp\).
The trace of \((A'-J')^2\) is bounded by the sum of the off-diagonal overlaps.
The additional cut for \(\Lambda Z\) costs at most \(D_1(\Lambda X)\) by the right contraction.
For the enlarged join \(J\), the partial inverse gives \(\|R(I-J)\|\le1/2\), hence \(3\tau R/4\le\tau(pJ)\), proving (16).

The bounded truncation satisfies \(\|\Lambda Z_0\|_2^2\le4n^4(D_1(\Lambda X)+n\tau R)\).
Equation (11) therefore controls the square error after removing \(C_0\).
The variation \(C_0 b^{-1}\) is bounded and admissible, so the tangent inequality bounds \(d\) with an absorbable coefficient of \(\epsilon d\).
After fixing \(\epsilon\), (14) controls the multiplier defect and completing the square removes it without a bound on \(b^{-1}\).
The rank perturbation estimate is uniform over corrections, justifying passage to affiliated inputs.
Taking scales down to zero supplies the hypothesis of (9) when \(\Lambda X\ne0\), and closedness handles zero.
The resulting single correction works in (1) by (10).

The finite-index expansion and containment of each \(a_jD\) in some \(F_I\) give both algebraic inclusions in (2), and (1) at one scale gives the closure assertion.
An empty common part uses the identity product and zero correction of C1928.
Keeping the list approximants fixed during integration permits independent infima afterwards.
The weights \(t^{p-1}\) for \(0<p<2\), the upper-tail integral with weight \(1/t\), and the limits at zero and infinity yield precisely the power, regularized logarithm, rank and second moment comparisons.
The logarithmic bound concerns the corrected error since an affiliated correction may itself have infinite logarithmic moment.
Entry compressions and finite summation cost only the fixed rectangular size in (1).

The selected decisions for C1928, C1310 v2, C1299, C7 v13 and C581 have independent bindings for the used arguments in R1894, R1263, R1250, R20 v13 and R526 respectively.
I found no missing substantive source at the uses checked.
I accepted GY19 Appendix A, FK86 §§1.2 and 1.4–1.5 and the underlying BBL21 input of C7 at their recorded statement and applicability scopes without reauditing the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1931_v1.md#decision-initial) | Fixed selection of 2026-12-26T09:21 UTC and the roles of the inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1931_v1.md#statement) | All hypotheses and assertions of (1)–(3), the approximate rank test, integral and matrix conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1931_v1.md#argument) | Whole proof through (4)–(16) and the conclusion, including both endpoints, all constants and the affiliated limits. |
| [Finding](#finding) | [C1928](../../claims/Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Scale and rank comparisons, empty tuples, mixed differences, Hilbert space identity, join estimate, integrations and rectangles. |
| [Finding](#finding) | [C1310 v2](../../claims/Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) | Prescribed-scale cancellation, trace tangent and multiplier variation, and the level selection adapted here. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial amalgamation, normal trace-preserving embeddings and their affiliated extensions. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Full expected support and the two-row dimension calculation for bounded complementary graph projections over the matrix base. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Column polar normalization, coset orthogonality and finite-index expansion (7) and (12). |
| [Finding](#finding) | [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A of arXiv v1, pp. 30 and 32, normal inclusions, freeness and compatible expectations. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace completeness and continuity of affiliated operations in measure. |
| [Finding](#finding) | [C1930](../../claims/Yin_C_A1930_v1.md#intersection-of-the-two-spaces-of-finite-sums) | Comparison only. Normality converts right cosets with left coefficients to the left coset convention, giving the earlier finite expansion as a special case. |
