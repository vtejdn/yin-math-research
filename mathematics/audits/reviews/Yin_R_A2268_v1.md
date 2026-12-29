---
author: Yin
---

# Heights of limiting atoms along algebraic curves

## Finding

At 2026-12-29T09:50 UTC I independently reviewed for Yin the entire statement and argument of [C2300 v1 as proposed](../../claims/Yin_C_A2300_v1.md#decision-initial).
I was a separate agent outside proof development and received the fixed proposal, its required inputs and the review instructions, without development discussion, author defenses or prior findings on the proposal.
I find the argument valid, including the general condition (3), the two uniform lower bounds and the comparison with the two-parameter example.
I checked the cited results at their uses in this proof.
This review does not re-audit their proofs or establish any Task conclusion.

### Transfer and tightness

The marked subgroups preserve the traces, supports and determinant sign by the coset decomposition.
For any failed test one can choose increasing indices in the failure set with agreement on growing word balls.
On this subsequence C476 supplies the sign in the limit and the fixed ranks there.
The bounded marked letters with their adjoints give the fixed moments needed by C972, so C958 compares joint moments of the moving projected systems at each fixed shape and degree.
This uses one actual limiting tuple throughout.
C837 supplies polynomial graph equations even for relative inverses, and C973 gives compact closure for their projections after transfer to that tuple.

The limiting graph candidate has trace \(k\).
Tightness excludes an atom at zero for the input compression, since singular values above \(R\) correspond to compression values below \((1+R^2)^{-1}\).
The input map thus has rank \(k\) and zero kernel on the candidate, giving a graph on affiliated columns.
In the selfadjoint case the quarter-turn identity passes by the trace of the squared defect.
The two indicated bounded functions distinguish points on the one-point compactification, so the resulting spectral law agrees with the limiting one.

### Valuation and choice of branch

An ultrafilter chooses one of the finitely many curve components.
In transcendence degree one a nonconstant generator or its difference from its limit supplies nonzero value.
Distinct monomial values preclude cancellation, giving the reverse rank inequality and, under (3), a transcendence basis.
Representatives of distinct cosets of the resulting value lattice are linearly independent over its rational function field.
Finite degree therefore gives finite index both at this step and in the splitting field.
The ordered value group of \(K\) is now finitely generated and torsion-free, so the integral basis in (5) exists.

The normalized factors in (6) have no poles at finite conjugate limits and remain bounded at infinity.
Each tends to zero under the selected automorphism outside \(D_0\) and to one under every element of \(D_0\).
The characters are multiplicative because \(D_0\) preserves the limits of bounded ratios.
The telescoping sum for \(g(x)-x\) separates every nonidentity \(g\).
Consequently the character sum over a coset outside \(D'=D_0\cap H\) vanishes, forcing a character trivial on \(D'\) but nontrivial on \(D_0\) if the inclusion is proper.
The modification of \(x\) controls all conjugate ratios, including growth of order \(|g(z)|^{1/m}\) at infinity.
The \(H\)-sum then has ratio to \(x\) tending to \(|D'|\), so it realizes the same character inside \(K\), contradicting (5).
Thus \(D_0\subseteq H\).
The average defining \(\theta\) has stabilizer exactly \(H\) by its distinct limits on and off \(H\), proving primitivity.

### Dimension and height

The transposed multiplication matrices admit the displayed evaluation columns by the multiplication identity in the power basis.
Independence is needed only at each site.
The chosen column and the polynomial row killing the other columns have bounded limits, so both inclusion identities with the projected systems pass to the trace Hilbert space limit.
This proves (7) even when several unwanted branches merge.
By C1022 each rank shortfall by a fixed positive tolerance lies in a proper algebraic set, avoided along the ultrafilter.
The rank increment is therefore \(c\) by C837.
Interpolation on the output grid bounds the system rank above, while free interpolation of the inputs on the smaller grid bounds the augmented rank below.
The finitely many conditions for the latter grid are simultaneous since each excludes a proper algebraic subset of the grid parameters.
This gives (8) and agrees with the one-variable estimate in C2287 v2.
Dividing the retained columns of the constrained kernel projection by the leading monomial leaves only terms with ratios tending to zero beyond that slot.
Thus \(V_\alpha\subseteq V\) without any estimate on divided auxiliary coordinates.
Projection cannot increase the dimension deficit, giving (9), with equality of dimensions in the empty-variable case.

The length \(l\) input conditions lose at most \(l\) times the codimension by mapping to the corresponding quotient in each slot.
Removing the vertical part therefore costs at most \(l v(W)\).
By C676 the remaining relation has height at most \(2H(W)\), and its input image has at most that height.
Completion by zero gives a rational regular graph by C837, since the input compression of its projection has full support and its relative inverse belongs to the same ring.
The integral addition map costs at most \(q\log 2\).
C2294 on this graph gives (10) with the stated constant.

The second restriction of scalars uses the fixed coefficients of \(L\) before \(m\) varies.
At \(t\) the same change of basis on every copy respects all coordinate and chain equations.
The vertical dimensions vanish on every conjugate by C476 applied to the two ranks computing the projected vertical space.
The defining equations use the variables polynomially and require no adjoints of them.
On the cyclic models each term of the coefficient matrix is bounded by the fixed coefficient norm times contractions, and the input width is a fixed multiple of \(BM\).
C676 bounds the kernel height accordingly, and the successive coordinate inequalities telescope to (12).
For fixed \(m,l,\Lambda\), each rank defining a dimension at \(t\) is maximal by C476 and density of algebraically independent tuples over the algebraic numbers.
C1022 and the polynomial root bound give convergence of the separate Fourier grid averages to these ranks, including when their difference is not maximal.
With no transcendence variables this comparison is exact.
After division by \(B\) the vertical losses disappear, and retaining the chosen summand yields (11) with \(4C_0+bk\log 2\).
The remaining error after averaging is at most \(l\sum_{\lambda\in\Lambda}h(\lambda)\) times the mean deficit in (9).
After the grid limit, taking \(m\) to infinity and then increasing \(l\) and the finite lists proves (4).

### Consequences and source scope

For a selfadjoint graph the nullities are exactly atom masses at real points.
The dilation reflects the singular law and counts zero twice, which costs zero height.
Constant rational specializations on a line already give unbounded heights.
In either norm test a vanishing sequence gives matching limiting moments on a common compact interval.
The recursion fixes mass \(d/2\) at \(1/2\) and halves it at each successive square.
For the distance test the closed singleton inequality preserves each lower bound in the limit.
Every term thus costs at least \(d_*\log(2)/2\), contradicting (1).
C2296 is a comparison about rank only.
C2299 supplies the matching example for \(d=2^{-19}\) on an amenable group with torsion, and its analytic arc also gives convergence.
The determinant sign for this example is covered by C2294.

I checked the retained Stacks Project statements on [finite extensions](../literature/The26b/readme.md#yin-on-finite-field-extensions), Lemmas 9.19.1 and 9.12.11, for primitive elements and the embedding count in characteristic zero.
Two background inputs implicit in the proposal are [Lemma 9.26.3](../literature/The26b/readme.md#yin-on-transcendence-degree) on transcendence bases and [Lemma 15.22.11(3)](../literature/The26b/readme.md#yin-on-finitely-generated-torsion-free-abelian-groups) over \(\mathbb Z\) for the value group.
I verified these statements and their applicability in the retained editions as well.
The initial source list omits these last two locators.
I did not audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2300_v1.md#statement) | All hypotheses and conclusions, including tightness, (3), (4) and both uniform lower bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2300_v1.md#argument) | Whole proof from marked transfer to the dyadic norm tests, with the input uses specified above. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2300_v1.md#decision-initial) | Exact dependency and support selections checked at their stated interfaces. |
