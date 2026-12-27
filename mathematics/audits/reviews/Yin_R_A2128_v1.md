---
author: Yin
---

# Fourier multipliers and transfer on unions of double cosets

## Finding

At 2026-12-27T23:10 UTC I independently reviewed for Yin the entire statement and argument of [C2159 v1 submitted at 23:08 UTC](../../claims/Yin_C_A2159_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received no development discussion, author defenses or prior findings on this proposal.
I formed my mathematical judgment from the fixed proposal, the relevant contracts and the direct mathematical inputs before checking the selected dependency decisions and their review coverage.
The argument establishes (1)–(4), the converse to (1) in the stated sense and all the stated extensions and consequences.

### Cosets, norms and the converse

For a fixed \(g\), the pair \((Hx,Kg^{-1}x)\) is unchanged upon replacing \(x\) by \(z\) exactly when \(zx^{-1}\in H\cap gKg^{-1}\).
If \(uv^{-1}=hgk\), taking \(x=h^{-1}u\) realizes the edge \((Hu,Kv)\).
The second vertex corresponds bijectively to \((gKg^{-1})x\), so C2156 (1) applies and the loads add over disjoint double cosets.

On a red row the squared norm is at most \(d\) times the sum of the squared norms of the individual images.
Summing first over the output cosets for each input component bounds that sum by the quadratic form of the compression of \(T^*T\) to its \(K\)-coset.
Right translation identifies this compression with \(E_K(T^*T)\).
The blue columns give the adjoint estimate with \(E_H(TT^*)\).
These estimates extend from finite vectors even for an infinite graph.
Simultaneous right translation preserves the entry label \(xy^{-1}\), so the sum of the colored operators is the claimed convolution.
This argument imposes no support condition on the original \(T\).

Put \(M=2\sqrt d\).
The trace Hilbert adjoint has the conjugate weights, so the operator norm bound \(M\) gives the trace norm bound \(M\) by duality, including the rectangular case by testing with the polar partial isometry.
For \(1<p<\infty\), clipping gives the claimed excess estimate by norm displacement.
Integrating the two sides against \(t^{p-2}dt\) gives respectively \(M^{1-p}\|P_cT\|_p^p\) and \(M\|T\|_p^p\) after multiplication by \(p(p-1)\).
This yields exactly \(M\) in norm.

The test column and its image both have squared norm equal to the edge count times \(\|\xi\|^2\).
Every surviving off-diagonal label before restriction is \(x_i x_{i'}^{-1}\) or \(y_j y_{j'}^{-1}\), outside the respective subgroup.
Each restricted diagonal is an average of reciprocal neighbor degrees, hence at most \(1/b\).
Thus \(1\le 2C/\sqrt b\) on every finite subgraph of positive minimum degree.
Deleting isolated vertices costs nothing and charging each other deleted vertex its remaining degree gives the asserted integer bound, also allowing \(d=1\) for the empty graph.
The forbidden finite patterns define closed constraints with the finite intersection property, so compactness supplies a coloring of the entire graph.

### The two scales in the count inequalities

The normal positive maps send the monotone iterates in C2156 (7) to monotone strong limits.
Inversion preserves convergence here by the resolvent identity since the operators inverted dominate \(I\).
Bimodularity gives \(A^{1/2}\Phi(B)A^{1/2}=s^2(I-A)\) and the corresponding identity with \(B\).
Taking traces gives a common defect \(a\) even for unequal matrix dimensions with the summed traces.
Left \(H\) and right \(K\) multiplication act separately within the row and column cosets.
Thus scaling commutes with the weights, and (1) bounds both scaled norms by \(2\sqrt d\,s\) on the indicated support.

The least rank discarded to leave norm at most \(u\) is \(F_T(u)\) by the spectral cut in C1867.
For unbounded inputs the lower bound follows by first cutting the strict upper spectral subspace at a finite upper endpoint while still exceeding any proposed smaller rank.
Consequently \(pS\) has strict counts bounded by those of \(T\) and rank at most \(\mathrm t(p)\).
The two parts of its squared trace Hilbert norm below or at \(s/2\) and strictly above \(s/2\) cost at most \(s^2\mathrm t(p)/4\) and \(4ds^2F_T(s/2)\).
The first identity of (5) requires at least \(s^2\mathrm t(p)/2\) in total.
Hence each cut costs at most \(16d F_T(s/2)\), using adjoints for \(q\).
The two restricted inverses together cost a factor of two in norm.
The discarded terms have ranges or initial supports of total trace at most \(\mathrm t(p)+\mathrm t(q)\), proving (2) with \(t=s/2\).

The equivariant bijection intertwines both normal subgroup actions on the supported trace Hilbert spaces, entrywise after amplification.
The pairing \(\mathrm t(ATBT^*)\) thus agrees for all bounded \(A,B\), identifying both maps by trace faithfulness.
In (3) the cuts retain their original trace bound, while the retained norm is at most \(4\sqrt{d'}s\) by the second coloring.
Without this coloring, the input truncated square dominates \(a/(4d)\) in trace by contraction and the norm bound on \(S\).
The other scaled matrix still has squared trace Hilbert norm \(s^2a\).
Undoing the scaling on the retained spaces costs at most \(4a\) in the truncated square, and removing the cuts costs at most another \(4a\) by integrating strict counts at \(s\sqrt v\) over \(0<v<1\).
This gives (4) in the asserted direction.

### Limits and source scope

The FK86 neighborhoods agree with vanishing strict counts by the same spectral cut characterization.
Finite supported sums are dense by trace Hilbert approximation followed by measure closure.
The estimates on differences therefore extend the maps uniquely, with the reverse change of labels giving the inverse in (3).
For a comparison with constants \(L,D\) on approximants, convergence in measure gives
\[
 F_{Z'}(L(t+\delta)+\delta)
 \le\liminf_j F_{Z'_j}(L(t+\delta))
 \le D\limsup_j F_{Z_j}(t+\delta)
 \le D F_Z(t).
\]
Right continuity as \(\delta\downarrow0\) retains the strict counts at atoms.
Trace Hilbert convergence also identifies the maps on square summable coefficients.

Letting \(t\downarrow0\) gives rank control.
Integrating the counts against the differential of \(h(Lt)\) gives the positive moment bounds since \(h(Lt)\le L^p h(t)\) for \(h(t)=t^p\) or \(\log^p(1+t)\), \(p>0\), \(L\ge1\).
Conjugate weights invert unimodular weights on the supported closure.
Bounded truncations of the two subgroup factors converge under multiplication in measure, and approximation of each bounded factor separately in trace Hilbert norm confines the product to its double coset.
An indicator weight thus recovers the sum within each double coset, even when individual terms cancel.
For a finite sum the reverse logarithmic integrability implication follows by summing the discarded ranks at a common threshold.
Polar decomposition exchanges the positive singular values of the relative inverse with the reciprocals on the support of the original modulus.
This gives precisely the omitted-zero negative logarithm of [A0006](../../tasks/Yin_T_A0006_v2.md#contract), conditional on the stated representation of the inverse.
Neither this implication nor the rank comparison resolves the full contracts of A0006, [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

I found no missing source at the uses checked.
The selected C2156 and C1867 decisions have independent coverage in [R2125](Yin_R_A2125_v1.md#finding) and [R1830](Yin_R_A1830_v1.md#finding), respectively.
I checked the cited arguments at the uses above.
I accepted the recorded FK86 statements in §§1.2 and 1.4–1.5, pp. 271–272, for the complete topological algebra in finite trace, using finite matrix corners for rectangular products.
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2159 v1 statement](../../claims/Yin_C_A2159_v1.md#statement) | All graph and support hypotheses, (1)–(4), converse, moments, affiliated extension, relative inverse and change of group. |
| [Finding](#finding) | [C2159 v1 argument](../../claims/Yin_C_A2159_v1.md#argument) | Whole proof from the block estimate and finite graph test through the cuts, transport, limits and finite sum criterion. |
| [Finding](#finding) | [C2156 v1](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Single coset coloring, iteration and identities (7)–(8), and control of the truncated square by strict counts and discarded rank. |
| [Finding](#finding) | [C1867 v1](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Spectral truncation and comparisons under contractions, bounded displacement and rank perturbations in finite rectangular corners. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace measure neighborhoods, completeness and continuity of multiplication for affiliated products. |
