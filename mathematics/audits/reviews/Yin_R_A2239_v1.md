---
author: Yin
---

# Fixed kernels and logarithmic loss at two scales

## Finding

At 2026-12-29T06:37 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2270 v1, initial decision](../../claims/Yin_C_A2270_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal, its required inputs and the governing instructions without development discussion, author defenses or prior findings on the proposal.
**Pass** for the stated conditional assertions and the unconditional bounded operator construction.

### The two logarithms

In the product trace of C248 v2 the inner cylinder of gap \(d+1\) has mass \(2^{-d-2}\).
With independent outer copies the probability of a mark at a given site followed by a gap of length \(r\) is \(p^2q^{r-1}\).
The direct bit instead gives \(p=1/2\).
In C2267 the return and unweighted reverse return cancel the shift, so \(V_{v^2}v^{-1}\) gives exponent \(2r-1\).
C2266 with \(R=2L\) gives the claimed power tests and exactly the cut residues.
There is no cut for the free basis \(a,v\), or for empty \(D\) since \(M\) is even.
The coefficient groups and the embedding in the first row of C2267 preserve these trace calculations, using the outer wreath subgroup before embedding.

Each surviving commutator is of infinite order.
The circle calculation in C2197 gives the same integrable logarithm of its difference from one on each such cylinder, with mean zero.
With zero weights replaced by ones, the resulting coefficient is thus a unit of the logarithmic ring at height zero.
C513 (2) applies with positive generator \(S^{-1}\) and constant coefficient of full logarithm \(\log 2\).
This proves injectivity and the lower bound for the uncut operator, including the comparison after the replacement.

For \(\beta>0\), the event of no cut among \(m\) sites lies in the union of a binomial lower tail and avoidance by the first \(\lfloor mp/2\rfloor\) successive gaps starting with the first mark at or beyond the left end.
Those gaps are independent before conditioning on the count, with hit probability \(\beta/p\).
The two bounds in the proposal give \(C e^{-c\beta m}\) since \(\beta\le p\), including the empty list of gaps.
Testing both sides gives the same form of bound for the length seen from the origin.
By stationarity, the probabilities of interval starts of lengths \(j\), multiplied by \(j\), sum to one.
Thus the triangular blocks have summable positive and negative logarithms by their equal totals bounded by \(j\log 5\), and their injectivity and zero logarithm pass to the whole operator.
The inverse norm bound \(4^j\) gives error at most \(je^{-t}/2\) on \(j\log 4\le t/2\).
The remaining blocks contribute at most \(\log 6\) times the probability of a longer interval seen from the origin, proving (5).

### Fixed kernels and auxiliary determinants

The actual inversions with the bit left as a letter use the stopped shifts, the central difference and their adjoints.
The unitary weights disappear by conjugation on each finite interval, so C2197's zero logarithm calculation works at every positive mark probability.
Together with the circle law these give logarithmically invertible pivots.
The gate eliminations have zero logarithmic cost by the shear and product calculation in the recorded HS07 input, giving (6) with summed trace.

The bit in the regular closure admits a scalar expression, so the substituted relative inverse graph of C1093 has one equation for \(w_0\) and a determined output on the initial support.
The row count in this step uses scalar gates.
Solvability of (7) for all inputs forces the range condition on \(B_0\), and uniqueness kills \(C_1(1-P)\).
The support identification therefore leaves exactly the fixed discarded columns as kernel, because the two retained pivots are \(\mathcal Q\) and \(T\).
Only actual inverses are needed in the last row, giving no discarded columns there.
For finite pivot cost the logarithm gains \(m\mathcal P(L_*)\) before the fixed scaling.
For infinite negative cost the inverse block identity in the proposal would put \(\mathcal Q^{-1}\) in the logarithmic ring if the retained determinant were positive.
There is at least one copy, and its reciprocal singular law rules this out.
Normalization in the retained corner and rescaling back preserve both conclusions.

In (8) each discarded column has trace \(1/2\).
Since \(0<r_*\le s_0\) and \(s_0 4^{-s_0}<1/2\), the tuple \(1/4,1/4,\alpha\) satisfies the strict sum condition of C1402.
The rotating supports in C2267 transport the fixed kernel on the tensor corner, with the orthogonal added summand and unused complement also fixed.
The rank is \(\alpha+\rho r_*=1/2\).
The positive tensor law gives the factors \(2\rho\) and \(4r_*\) after squaring, and C2197's amenable integral bound applies to the auxiliary scalars and to a full-\(D_L\) specialization for \(C_0\).
Finiteness in the free comparison follows from the elimination, with no amenability hypothesis on the free group.

### Uniform bounds and the criterion

The correction to the output equation has rank \(\beta\) and keeps all earlier pivots and discarded columns.
Fixed rescaling, compression and squaring leave a rank bound \(C\beta\) and a common norm bound.
Intersecting each low singular space with the kernel of the difference bounds the distribution discrepancy in both directions.
The equal kernel traces allow omission of zero, so the variation \(t+O(1)\) of the regularized logarithm gives the lower bound in (2).

For the upper bound the low space of the right factor loses at most \(f_X(t)\) in dimension on requiring its image to be orthogonal to the high space of the left factor \(X\).
There the product norm is bounded by \(e^{2t}\), and \(2e^t\le e^{2t}\) suffices for addition.
Integration at doubled depth and fixed finite iteration therefore cost only constants and a fixed depth rescaling.
For a stopped denominator the rank-\(p\) comparison gives weak convergence to the circle difference law as \(p\to0\).
All full logarithms and the limiting one are zero, so a fixed continuous truncation controls the inverse tail uniformly for small \(p\).
Monotonicity and the remaining finite list of probabilities give uniform decay for all \(p\).
The remaining auxiliary inverse factors used in elimination and compression have fixed integrable positive logarithms on their supports under the finite cost hypothesis.
Consequently the bound after elimination and tensor compression is \(C I_{Y^{-1}}(ct)+o(1)\) with a uniform remainder.
The positive singular law identifies \(I_{B^\dagger}\) with the integral of \((\log(1/x)-t)_+\), so the two pointwise bounds on the regularization error and (5) give (2).

Choosing a small and a large fixed multiple of \(1/\beta\) separates the excesses by a positive constant for small \(\beta\).
Outside \(x\le e^{-a_1/(2\beta)}\) the integrated derivative contributes \(O(\beta^{-1}e^{-a_1/\beta})\) at fixed input mass.
Inside, its absolute value is at most one, giving (3).
For \(D_L\) the first run from \(\lfloor L/2\rfloor+1\) through \(L\) gives order \(1/L\) at the varying probability, and the first term and whole tail give order \(q^{\lfloor L/2\rfloor}\) at fixed probability.
Under A0002, C2189 excludes rank one half on each amenable product.
Under failure a single fixed choice of \(d\) yields the common kernel and a gap of at least \(\lambda\log 2\) for the two specializations, proving the converse.

The cited project statements, constructions and recorded HS07 source scope cover the uses checked here.
This review found no outstanding source issue at these interfaces.
It did not independently audit the original external source, the full proofs of the inputs or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2270_v1.md#statement) | All group and parameter choices, common kernels, (1)–(3), both scales, the scalar criterion and both pivot alternatives. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2270_v1.md#argument) | Whole proof from the odd return through the equivalence, including uniformity and the direct bit. |
| [Finding](#finding) | [C2267](../../claims/Yin_C_A2267_v1.md#decision-reviewed-rank-stability) | Coefficient groups, embedding, bit choices, return readings, power slot and rotating compression. |
| [Finding](#finding) | [C2266](../../claims/Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | Groups at \(R=2L\), short power tests and odd commutation residues. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent sites, stationary block summation and the last row's half projection. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Height inequality (2) for the uncut and corrected operators. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Circle law, stopped shifts, amenable bound, bit pivots and elimination. |
| [Finding](#finding) | [HS07 unit](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, multiplicativity and trace rescaling in finite corners. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) | Graph of the relative inverse for the scalar bit expression. |
| [Finding](#finding) | [C1402](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Amenable half scalar and orthogonal tuple with total rank strictly below one. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#the-scalar-case) | Regular injectivity of nonzero scalars under A0002 on the amenable products. |
