---
author: Yin
---

# Principal logarithmic trims for the two-color quartic with repeated letters

<a id="quartic-trims-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:15 UTC a separately assigned reviewer for Yin checked the [fixed quartic theorem](../../claims/Yin_C_F0367_v3.md#statement) for \(P_4=1+x^2y^2+yx\).
I did not develop this result, see its draft, receive author explanations or development discussions, or consult an earlier quartic-proof verdict.
My prior reviews of different polynomials were not used as evidence for the quartic's directional estimates.
I find the two trim limits, their moving nonreal parameter form and the adjacent disk loss valid under the original fixed real finite-variance laws.

### Directional estimates conditional on the old inputs

If \(f\) is a unit scalar near-mode on either side at \(w\), then the absolute imaginary part of \(\langle f,P_4 f\rangle\) is at least \(|\operatorname{Im}w|-\delta\).
For \(a=\langle f,Yf\rangle\), replacing \(Y^2 f\) by \(a^2f\) in the quartic term costs at most \(2K^3\|(Y-a)f\|\); moving the left \(Y\) to \(f\) in the \(YX\) term costs at most \(K\|(Y-a)f\|\).
The comparison is real.
This gives the \(Y\)-direction inequality and the unit coefficient bound by separating large and small \(|\beta|\).

The \(X^2\) direction uses new probabilistic information.
Condition on a fixed admissible \(X\) for which at least \(7l/8\) eigenvalues of \(X^2\) exceed the fixed threshold; the semicircle mass away from zero and row-rank concentration establish this guard on the required principal minors.
For a fixed complex unit vector \(f\), one real component \(g\) has norm at least \(1/\sqrt2\).
The largest \(\lfloor l/8\rfloor\) coordinates carry a fixed fraction of its mass.
After choosing \(I,J,O\) as in the proof, restricting the input to \(O\) and deleting \(\operatorname{ran}(X^2E_I)\) from the output leaves a positive fraction of the singular directions of \(X^2\) at the same threshold.
The two disjoint rectangles and their reflected copies cover distinct independent strict upper coordinates of \(Y\); all others, including the diagonals, are frozen before applying Cartesian Cauchy--Schwarz twice.
For the four draws, the quadratic term contributes exactly
\[
  E_OVUg_I + E_IU^{\mathsf T}V^{\mathsf T}g_O .
\]
This follows by multiplying the two symmetric rectangular difference matrices in both orders; their only overlapping site group is \(J\).
On the right the left projection after \(X^2\) removes the second term.
Conditioning on \(s=Ug_I\) in the first term leaves the second difference rectangle independent.
Before normalization, the two real input maps have respectively \(|J|\) singular values \(\|g_I\|\), and a positive fraction of singular values at least \(c\|s\|\).
Thus the finite-variance weighted projection result applied to the independent raw difference coordinates (of variance two) gives exponential smallness with fixed positive relative thresholds.
A fourfold difference of four successful tests has norm no larger than four times the original width, and taking a fourth root still gives exponential smallness.
This argument is made before imposing any \(Y\) norm condition.

For the adjoint, use a real component of \(X^2f\) with norm at least \(\|X^2 f\|/\sqrt2\); the projection onto \(O\) alone removes the reverse term.
The fixed-vector threshold is consequently proportional to \(\|X^2 f\|\).
In the putative near-mode event the polynomial norm guard suffices: writing \(t=\|X^2 f\|\), the imaginary part is bounded by \(K^2t+K\sqrt t\), since \(\|Xf\|^2\le t\).
It follows on a nonreal compact set that \(t\ge cN^{-4}\) for \(K\le N^2\).
The excluded centered diagonals need no nondegeneracy and were never used in either rectangle.

### Spectral slices and net entropy

At the minimizing real \(\lambda=\langle f,X^2f\rangle\), round to a \(\delta^2\) grid with \(\delta=N^{-\gamma}\), \(\gamma\) sufficiently small as in the uniform real-center count.
Outside the window \(|x^2-\lambda_{\rm grid}|\le2\delta^2\) one has \(|x^2-\lambda|\ge\delta^2\).
Hence a vector with \(X^2\)-residual smaller than \(N^{-30}\) lies within \(N^{-30}\delta^{-2}\) of its spectral slice.
The preimage of that window is contained in at most two intervals in the spectrum of \(X\), each of width \(O(\delta)\), including when \(\lambda\) is near zero.
The [uniform polynomial-window count](../../claims/Yin_C_F0351_v12.md#real-trim) and bounded row differences give dimension \(O(l/\log^2 N)\).
One real-center mesh for the original eigenvalues controls all the squared windows; the additional grid for \(\lambda\le N^4\) has polynomial cardinality.
The resulting complex-sphere nets of precision \(N^{-20}\) have total log cardinality \(O(l/\log N)+O(\log N)\) per minor, including the compact parameter net.
They are chosen after fixing only \(X\), before either tested rectangle.
Rounding the near-mode and parameter changes the polynomial residual by \(O(N^{-12})\) under \(K\le N^2\), and changes \(\|X^2 f\|\) by \(o(N^{-4})\).
This permits both fixed-vector bounds to beat the net entropy.
The full norm event has summable exception by Frobenius Markov, and the remaining exponential count and rectangle exceptions remain summable over at most \(N\) prescribed near-full minors.
This proves the \(N^{-30}\) directional gap at that precise simultaneous scope.

### From the five-channel graph to the trimmed logs

Eliminating the four lower auxiliary equations gives the right graph \((f,XY^2f,Y^2f,Yf,Xf)\) and left graph \((g,Xg,X^2g,YX^2g,Yg)\).
At pencil residual \(N^{-110}\), each physical first component has norm at least \(N^{-7}\), and its scalar residual after normalization is below \(N^{-20}\).
The graph relation holds on every unit vector in the corresponding whole near-singular space.
The incoming columns \(1,3,4\) yield separate \(X\)-coefficient \(\alpha g\) and \(Y\)-coefficient \(\beta X^2g+\gamma g\).
The outgoing rows \(2,3,4\) yield, after relabeling, \(\alpha f,\beta Yf+\gamma f\).
If the separate coordinate is small, the other coefficient pair has norm bounded below.
The \(X^2\) gap times the least retained \(|\beta|\) gives order at least \(N^{-34}\) (or the constant term dominates).
The \(Y\) estimate gives order at least \(K^{-4}\).
After multiplying by the first-component norm, the graph residual \(O((1+K)^2N^{-110})\) is negligible at the chosen raw floor \(N^{-45}\).
Only one fixed auxiliary direction at a time is tested on the entire low-space unit sphere.

At \(d\ge24\) the projected old tails have at least \(\lfloor d/4\rfloor\) low directions when at least \(d/2\) old singular values are low.
Otherwise compression of the old matrix already supplies six further factors.
The [independent-coordinate estimate](../../claims/Yin_C_F0186_v41.md#flattening) then applies to the actual two stacked independent original upper columns given this old minor, with each fixed law's own bounded core of positive conditional variance.
On the raw norm guard the cost of the \(N^{-50}\) auxiliary mesh is \(O(N^{-97/2})\) in operator action, smaller than \(cN^{-45}\sqrt{d/N}\).
Each new-column norm exception is \(O(N^{-3})\) and is charged once outside this mesh.
The two sides reuse the same fresh coordinates, with their intersection justified by a union bound and with both new diagonals confined to the arbitrary corner.
The [paired-volume inequality](../../claims/Yin_C_F0366_v1.md#statement) gains six retained factors for five additional total coordinates, decreasing \(d\) by one.
Starting at \(m+j\) on \(l=n-m\) therefore reaches \(j\) exactly, with \(O(m\log N)=o(N)\) cost and a summable union of old and fresh failures.
The fresh step is conditioned on its admissible current history only.

The scaled Schur complement \(1+s^4x^2y^2+s^2yx-w\) is nonzero for the compact spectral family and \(s=\sqrt{l/N}\to1\).
Thus the compact-family finite-variance initialization applies, including the expected polynomial-window count, summable row concentration and finite positive-log controls.
On the polynomial guard the \(O(m+j)\) omitted upper contributions cost \(o(N)\); a fixed clip at the terminal size gives the matching upper limit.
The triangular transformations compare the retained scalar and pencil products with error \(O(j\log N)\), also at singularity by continuity.
The same reasoning applies to each prescribed moving nonreal parameter at the stated \(N^{-1}\) normalization.
For the planar result the restriction counts above \(L\) are bounded by those of the full independent inputs.
Rank telescoping after spectral truncation at \(L\) gives the quartic count above \(C_RL^4\), hence the almost-sure bounded positive-log envelope.
Monicity and the disk \(L^2\) bound for translated negative logarithms give the complementary integrable envelope.
Fubini followed by uniform integrability yields both disk limits, and subtracting them controls the adjacent loss with the stated negligible omitted positive terms.

All probability-one conclusions permit arbitrary dependence across sizes.
This proof removes \(h_n\) or \(2h_n\) factors and gives no bound on the untrimmed bottom \(h_n\) negative-log sum.
The conditional concentration, spectral count and determinant-comparison inputs were checked at their fixed mathematical scopes without re-auditing the proofs of the elementary or already accepted external results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#quartic-trims-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Scalar retained logarithms](../../claims/Yin_C_F0367_v3.md#statement) | Two trims, adjacent loss, moving nonreal parameters and original Wigner laws/coupling. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Five-channel graph](../../claims/Yin_C_F0367_v3.md#five-channels) | Right and left graphs, selected coefficient directions and the whole near-singular subspace. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [First directional bound](../../claims/Yin_C_F0367_v3.md#y-direction) | Rayleigh quotient comparison and the uniform two-term \(Y\) coefficient estimate. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Two-rectangle exclusions](../../claims/Yin_C_F0367_v3.md#quartic-two-rectangles) | Actual independent-copy differences, the reverse paths, projection, adjoint scale, squared spectral windows, entropy and exception scopes. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Growth and scalar transfer](../../claims/Yin_C_F0367_v3.md#products) | Input projection, coupled borders, gain of one in the deficit, initialization and local planar passage. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Finite-variance input projections](../../claims/Yin_C_F0186_v41.md#flattening) | Independent real rectangle difference coordinates and the successive fresh stacked columns. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Thin spectral spaces](../../claims/Yin_C_F0367_v1.md#thin-spaces) | Near-full minors and rank concentration on the original real-center mesh. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Uniform scalar counts](../../claims/Yin_C_F0351_v12.md#real-trim) | Small-width windows over all real centers at a sufficiently small fixed inverse-power scale. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Paired projected volumes](../../claims/Yin_C_F0366_v1.md#statement) | Six-factor gain with two three-dimensional selected directions and an arbitrary new corner. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Compact full-family initialization](../../claims/Yin_C_F0367_v1.md#trim) | Polynomial-window estimates at the original normalization and the endpoint upper bound. |
| [Whole-proof finding](#quartic-trims-whole-proof) | [Omitted-factor comparison](../../claims/Yin_C_F0186_v41.md#assembly) | Triangular shears, unit auxiliary diagonal factors and continuity at singular shifts. |
