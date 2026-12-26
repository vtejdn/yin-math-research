---
author: Yin
---

# Independent review of the frozen rank test with linearly many parameters

## Finding

At 2026-12-26T05:14 UTC I independently checked the full [candidate](../../claims/Yin_C_F0552_v1.md#decision-parameters-candidate) dated 2026-12-26T05:11.
I worked in a separate agent context, took no part in developing the proof and received the fixed candidate and its mathematical inputs without development discussion or prior findings on the candidate.
I checked the statement and argument against the two Task scopes and the cited inputs at their uses.

**Verdict.**
The proof establishes (1) with exponentially small failure for the whole prescribed list and the stated almost-sure exceptional-area conclusion.
I found no mathematical gap requiring repair.
The comparison with the fixed-parameter result concerns the number of parameters only.
Here the degree and width are fixed, the output has at most \(Cn\) rows and the relative tolerance is \(n^{-3}\).
The result supplies an intermediate estimate for Axis A and leaves the Brown measure and potential questions open.

### The complex image tested by real Gaussians

Write \(\ell=s-u\).
The finite packing in the tube argument needs one regular preimage per real center.
At each preimage the complex derivative is onto, so the image of each chosen neighborhood contains a neighborhood of zero.
The finite intersection still contains a regular value by Sard's theorem for the smooth realification.
Thus even if the original regular locus is not closed, the approximants lie on one closed smooth complex fiber.
The graph with a sufficiently small positive scaling on the source coordinates is a closed embedding and keeps all finitely many distance errors within the packing allowance.

I checked the volume comparison in the cited proof.
The Stokes identity for the squared distance gives the ball lower bound by positivity of the complex Hessian of its logarithm away from the center and the tangent-plane limit.
At a regular point of a projection onto \(\ell\) complex coordinates, its affine equations have rank \(\ell\) on the source.
Their kernel intersects the tangent of the fiber trivially, so the \(u\) polynomial differentials restrict to an isomorphism on this kernel.
Every finite collection of these nonsingular solutions persists under the indicated degree-\(D_1+1\) perturbation.
Reduction by total degree leaves at most \((D_1+1)^u\) spanning monomials, so interpolation bounds the number of regular preimages by the same quantity even for coupled equations.
The Jacobian sum is one by Cauchy–Binet.
At tube radius \(a\sqrt N\), the imaginary coordinates contribute \(a^\ell\) in the upper volume while the disjoint balls cost \(a^{2\ell}\) in the lower bound.
The resulting \(O(C_0^N a^{-\ell})\) covering balls each have Gaussian mass at most \((C_1' a)^N\).
Consequently the tube inside the fixed outer cutoff has Gaussian mass at most \(C_*^N a^{N-\ell}\).
The deficit \(N-\ell\ge\beta N\) allows any prescribed exponential rate after choosing the outer cutoff for the Gaussian tail.
Counting covers \(\ell=0\), and an empty regular locus costs zero probability.

For each normalized row, the covariance bounds give a uniformly invertible complex basis among the \(2h\) real Gaussian coefficient vectors by Cauchy–Binet and fixed \(h\).
Conditioning on the unused coordinates and applying the inverse bases changes only the affine map and a bounded distance factor.
This covers singular real covariances and heterogeneous support directions.

### From a violation to regular equations

The ceiling defining \(k\) includes equality in the forbidden count.
If \(k>\min(m,n)\) a violation is impossible.
For the left singular frame \(Q\), maximality gives \(\|Q_R^{-1}\|=\|Q Q_R^{-1}\|\le\sqrt{mk}\) by bounding each entry of the latter matrix by one.
Restricting to the top right singular space gives \(B_R B_R^*\succeq r^2Q_R Q_R^*\).
The right inverse therefore cancels the factor \(r\) in the residual, giving (2) even for arbitrarily small positive \(r\).
Variation of the full \(Z'\) maps onto all \(k\)-by-\(h\) outputs.
Thus the witness is regular for \(kh\) complex equations of degree at most \(D+1\), without a derivative assumption in \(x\).
No cap or covariance test is needed on \(Z'\).

### Conditioning, dimensions and errors

In the sampling of \(J\), the expected squared Hilbert–Schmidt deviation of \(Z_J^*Z_J\) from \(s_0 Z_E^*Z_E\) is at most \(\sum_{i\in E}\|Z_i\|^4\le hL^2/n\), and the sample size has variance at most \(n\).
For fixed \(s_0\) the two desired bounds thus hold together with positive sampling probability for large \(n\).
Enumerating \(J\) avoids conditioning on this adaptive choice or on \(E\).
For each prescribed choice the unordered edges in the new rectangle are disjoint from the exposed edges and from one another.
The auxiliary data, edges meeting this entry's \(I\) and principal block on \(J^c\) determine the full polynomial family and affine map for this entry and each prescribed center and retained set.
Conditioning on the polynomial families of other entries could expose new edges and is unnecessary.

The common leakage test applies to the zero extensions of the \(h\) column errors on \(J\), losing at most \(\tau n\) rows in total.
The high singular count applies to every principal compression by the singular value inequality for contractions.
Only the count for the exposed compression is needed in the conditional bound.
The restrictions of its high left singular space absorb the large part of the old error, leaving operator norm at most \(3+K\) before scaling.
The restrictions of \(W\) absorb the unbounded part of the original output.
The two common tests have exponentially small failure under the zero-diagonal model and are imposed once outside the union over choices.

Counting all rows of \(Z'\), including the rows absent from the affine output, gives
\[
 N-(s-u)\ \ge\ h n(\delta-2s_0-3\tau).
\]
The same \(p\) variables occur across all \(h\) columns, so their contribution to the count threshold is \(p/h\).
Taking \(2s_0+3\tau\le\delta/2\) gives \(N\ge\delta hn/2\), \(s=O(N)\) and \(N-(s-u)\ge\delta N/2\).
No identification of \(Z'_J\) with the net center is used.

For a fixed center the row covariance in column coordinates is the transpose of \(Z_0^*Z_0\), with the same eigenvalue bounds.
After division by \(\sqrt{s_0}\) the bounds are \(\kappa/2\) and \(2\).
The cap bounds each scaled summand by \(L|X_{il}|\).
The matrix-average tail condition gives a uniform row Lindeberg bound off \(o(n)\) deterministic rows by choosing a slowly decreasing cutoff and applying Markov's inequality to the row sums.
The cited subsequence argument applies the scalar Lindeberg theorem in directions of positive limiting variance and the second moment bound in the remaining directions.
Matching masses in small cells with null boundaries yields uniform coupling error probability \(q_n=o(1)\) at fixed accuracy \(d s_0\) on the good rows.
Independence gives an upper bound \(2^n q_n^{\tau n/2}\) for exceeding the further deletion allowance eventually.
The Gaussian estimate is summed over all prescribed retained sets without conditioning on coupling success.

Given a violation on the common tests, choose the corresponding row set, cross set and center.
Within the deletion allowance, the distance of the retained Gaussian vector to the affine image of the regular locus, divided by \(\sqrt{N s_0}\), is at most
\[
 \sqrt{\frac{n}{N s_0}}\,
 \bigl(\gamma+(C'+1)d s_0+(3+K)\sqrt{mk}\,n^{-3}\bigr).
\]
The list and choices of \(J,R,U\) cost at most \(e^{An}2^{(2+C)n}\).
The fixed lower bound on \(N/n\) permits choosing a tube rate covering this and \(e^{2n}\) before shrinking \(s_0\).
At fixed \(d\), the log net cost is at most \(4hs_0 n\log(C_h/(d s_0))\).
Taking \(s_0\) small makes the log net cost less than \(n\) and both normalized approximation errors small enough for the tube radius.
One can then fix small \(\gamma\) and take \(n\) large since \(\sqrt{mk}\,n^{-3}=O(n^{-2})\).
Separate couplings bound probabilities of events on the original rows, so no simultaneous coupling over the list is required.

### Sources and area

I checked Coste's October 2002 text, Theorem 2.6 on printed p. 28 (PDF p. 29), including the reduction to projection and complementation.
I accept this first-order formulation with real parameters for the present use.
Represent \(W\) by its orthogonal projection and express the forbidden count by existence of an orthonormal \(k\)-frame on which \(B(x)^*B(x)\) compresses to at least \(r^2 I_k\).
All tests then use real polynomial conditions and quantifiers at fixed size, including unbounded witnesses, so failure is Borel in the finite data.
For measurable specifications, pointwise summability gives eventual success almost surely at each point.
Fubini followed by dominated convergence on the bounded patch gives vanishing exceptional area almost surely, also for the finite union over sheets.
This works even if the onset of the bound depends on the point and requires no independence across sizes.

I found no outstanding source issue at these interfaces.
I used the recorded scalar Lindeberg input and the stated common array estimates at their cited scopes.
This finding does not re-audit the underlying literature proofs or the other conclusions of the supporting Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0552_v1.md#statement) | Full simultaneous implication, cost \(p/h\), exponential failure and area conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0552_v1.md#argument) | Entire proof including the regular-locus tube extension and both sections below. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_F0552_v1.md#rows) | Singular threshold, correction and surjectivity for all columns. |
| [Finding](#finding) | [New rows](../../claims/Yin_C_F0552_v1.md#cross) | Exposure, dimension and error bounds, simultaneous probability and area. |
| [Finding](#finding) | [Array](../../tasks/Yin_T_F0013_v2.md#input-model) | Single zero-diagonal input, normalization, independence and (L-off). |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application and coupling scope only. |
| [Finding](#finding) | [Fixed parameters](../../claims/Yin_C_F0409_v2.md#statement) | Comparison of parameter count and other hypotheses only. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0539_v1.md#volume) | Smooth graph, projection count and packing for real inputs. |
| [Finding](#finding) | [Real covariance](../../claims/Yin_C_F0539_v1.md#gaussian) | Uniform row bases and conditioning at fixed width. |
| [Finding](#finding) | [Frozen drift](../../claims/Yin_C_F0547_v1.md#argument) | Common leakage, high singular count and restricted output spaces. |
| [Finding](#finding) | [Array bounds](../../claims/Yin_C_F0399_v1.md#proof) | Uniform leakage and high count at zero diagonal. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0399_v1.md#cross) | Uniform fixed-accuracy coupling with singular covariance allowed. |
| [Finding](#finding) | [Scalar input](../literature/Chi21/Yin_U001.md#lindeberg-array) | Normalized projections with positive limiting variance. |
| [Finding](#finding) | [Site comparison](../../claims/Yin_C_F0539_v1.md#cross) | Sampling, net, binomial estimate and union over erasures. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#ordered-real-field) | October 2002, Theorem 2.6, real quantifiers and measurability. |
