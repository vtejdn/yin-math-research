---
author: Yin
---
# Independent review of the height bound for singular group-ring matrices

## Finding

At 2026-12-13T17:56 UTC I completed an independent mathematical review for Yin of the [initial C471 candidate](../../claims/Yin_C_A0471_v1.md#decision-initial), unfiltered Git blob `72a9d577729c6df1f54c8acaf56db7e188329134`.
I was a separate Codex reviewer with no role in proof development.
I received the fixed address, the review scope and the initial open status without development dialogue, defenses or prior proof verdicts.
I formed my first conclusions from the statement, argument, [original question](../../tasks/Yin_T_A0007_v1.md#original-question) and mathematical inputs before consulting the earlier assessments and the relevant parts of [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains) and [R410](Yin_R_A0410_v1.md#finding).
I checked the two dependency arguments directly.

**Conclusion.**
The whole proof establishes (1), the full-rank improvement, finiteness at each embedding and (2) with the stated constants.
The determinant hypothesis is needed only on the original group.
The bound controls the sum over embeddings and does not assert a uniform lower bound for each summand separately.
It leaves the implication from \(D(G)\) to soficity open.

### Rank and support

The trace of the initial support equals the rank by polar decomposition.
The regularized traces in the proof increase to it as \(\epsilon\downarrow0\), giving lower semicontinuity.
For evaluation at a finite list \(X\) the identity
\[
  \operatorname{ev}_{X,l+c} M_W
    =\operatorname{diag}_{x\in X}(W(x))\operatorname{ev}_{X,l}
\]
holds on polynomial vectors, with the appropriate coordinate multiplicities.
The input evaluation is invertible for the high-rank list and the output evaluation for the proposed low-rank list.
The initial and final support comparisons for a product thus give the two bounds in the stated directions.
Dividing by \(h_l\) and using \(h_{l+c}/h_l\rightarrow1\) would give \(r-\eta/2\le r-\eta\).
If \(r<\eta\) the low-rank set is already empty.
A nonzero coefficient polynomial in the last variable's expansion excludes all identically zero slices off a null set by induction.
The remaining slices have finitely many roots, giving the required Haar-null exception by Fubini.

For each fixed embedding and positive power, the rightmost factor \(\sigma B\) bounds the rank above.
The indicated specialization realizes that bound because every positive power of \((\sigma B)^*(\sigma B)\) has kernel \(\ker(\sigma B)\).
The specialization may depend on the embedding and lie off the torus.
The countably many full-measure sets on the same torus still intersect in a set of full measure.
No equality of ranks between embeddings or conjugation action on \(K\) enters.

In (3), inclusion of the two kernels and equality of their traces identify them by faithfulness.
On the common initial support, inversion reverses positive order and the resolvent integral gives the log comparison.
The decreasing limits are valid even at \(-\infty\) by subtraction from a finite upper bound.
Scaling the Gram matrix by \(M^2\) contributes \(2r'\log M\) before halving.

For (4), the initial support of \(Uq\) lies under \(q\) and has trace at least \(\operatorname{rk}_G(UV)=\operatorname{tr}(q)\).
It therefore equals \(q\).
If \(V=v|V|\) and \(Uq=w|Uq|\), the maps on the intermediate support are \(v|V|v^*\) and \(|Uq|\).
Their product in the order \(|Uq|v|V|v^*\) represents \(UV\) via the two polar identifications.
Both have trivial kernel in this corner, so their ordinary logarithms there are exactly the omitted-zero logarithms with inherited trace.
At \(r'>0\), multiplying the normalized log identity by \(r'\) restores that trace, including when a determinant vanishes.
At \(r'=0\) the assertion is immediate.
The ranks of \(qU^*\) and \(U^*\) agree, so (3) and adjoint invariance give \(\mathcal P(Uq)\le\mathcal P(U)\).
This proves (4) and allows induction in (5) after the first factor costs at most \(r_\sigma\log s\).
For a full-rank square matrix every power is injective, so \(D=I_k\) removes this cost.
Padding contributes only zero singular values, and the zero matrix has logarithm zero.

### Integral reduction and limit

The regular matrices for a finite group \(F\) multiply the unnormalized trace by \(|F|\) on every group monomial and hence on the bounded spectral calculus.
For the quotients modulo \(q\), a fixed polynomial test sees only finitely many abelian exponents, so no nonzero exponent contributes at zero for sufficiently large \(q\).
The square of the sum of the absolute values of the original coefficients, increased to at least one, bounds all Gram norms.
In C466 the nonincreasing upper bounds \(u_l\) tend to \(\log M\), and the new series coefficient \(u_{l+1}-H_{l+1}\) is nonpositive.
Summing the harmonic-number series at \(x=t/M>0\) gives \(-\log x\) after multiplication by \(x\), while every test vanishes at zero.
Consequently one can pass each nonnegative trace test to the product group first and then take the decreasing limit by subtracting from the first test.
This proves \(D(G\times\mathbb Z^m)\) without a countability restriction or a claim of determinant convergence along the quotients.

The finitely generated torsion-free \(\mathbb Z\)-module \(O\) spans \(K\) by clearing rational denominators.
Each nonzero ideal contains a nonzero integer by the constant term of a minimal polynomial of a nonzero integral element in it.
Hence every nonzero prime is maximal, with finite residue field.
For \(I\ne O\), at each maximal ideal containing \(I\), multiplication by the \(j\)-th power of a local generator of \(I\) identifies the localizations of \(O/I\) and \(I^j/I^{j+1}\).
The finite product decomposition gives equal cardinalities globally, proving (6), also immediate for \(I=O\).

Every coefficient in \(T(z)^l\) is a sum of products of \(l\) original coefficients, so multiplication takes \(I^l\) into \(O\).
Thus the lattice basis acts on the right of \(W_l\).
Reducing coordinate \(i\) using column \(i\) leaves all higher coordinates fixed.
The triangular basis has index \(\prod_i h_i\), and division of row \(i\) by \(h_i\) gives an invertible matrix of norm at most its Frobenius norm, at most \(d\).
For C347's scaling formula, the Schur complement of the compression of \(D^*D\) to the range closure has inverse the complementary compression of \((D^*D)^{-1}\).
The triangular elimination factors have determinant one since conjugation by the diagonal sign inverts them.
For scaling by \(h_i\ge1\) the complementary inverse compression is at most the identity, so the log cost is at most the full \(k\log h_i\) even with a kernel.
Applying this to the adjoint and then (3) for the final triangular factor yields (7).

The distinct conjugates of a primitive element give an invertible Vandermonde matrix, and passage to the integral basis is a fixed invertible rational change.
For the resulting similarity \(S\) one may take
\[
 C_{K,k}=kd\bigl(\log\max(1,\|S\|)+\log\max(1,\|S^{-1}\|)\bigr).
\]
The Fourier trace identity follows first on monomials by taking the constant term, hence on continuous functions of the Gram matrix and then on bounded Borel functions by equality of the finite spectral measures.
Truncating the negative part with value zero fixed at the origin justifies (8).
For fixed \(l\) the positive parts are uniformly bounded on the torus.
By (7) the sum of integrals cannot be \(-\infty\), so (5) rules out any summand \(\mathcal P_G(\sigma B)=-\infty\).
The only additional loss after division by \(l\) is \((kd\log d+C_{K,k})/l\), which tends to zero for each fixed field and basis.
No uniform control of the basis before that limit is required.
Finally \(J\) contains a common nonzero integer denominator.
A monomial of degree \(b\le a\) consumes \(b\) factors of \(J^a\), leaving \(J^{a-b}\subset O\), also for constants.
Evaluation cannot add entry and group label pairs, proving (2) even when terms vanish.

### Sources and limits

I checked [FK52, pp. 521–524](../../literature/pdf/FK52.pdf#page=2) and [pp. 528–529](../../literature/pdf/FK52.pdf#page=9) against the cited source unit.
Theorem 1(1) uses cyclicity in the traced logarithmic derivative, and Lemma 5 permits the positive sandwich approximants to converge from above in norm without division by a determinant.
These steps apply in a finite tracial corner, where the injective dense-range factors have unitary polar parts.
I accept this bounded multiplicativity at that scope.

I checked the official Stacks Project statements on 13 December 2026 and accept their applications here.
For \(\mathbb Z\) and \(K/\mathbb Q\), normality, Noetherianity and finite separability give finiteness by [032L](https://stacks.math.columbia.edu/tag/032L).
Normality of the integral closure and the dimension check above give the local discrete valuation rings by [034X](https://stacks.math.columbia.edu/tag/034X).
The finite ring \(O/I\) is Artinian as needed in [00JB](https://stacks.math.columbia.edu/tag/00JB), and finite separability also supplies the primitive element by [030N](https://stacks.math.columbia.edu/tag/030N).
I did not audit the complete proofs of those background results.

Two steps proved locally have established counterparts.
The hypersurface conclusion is the affine-space case of [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
The direct product assertion is a special case of [Sch01, Theorem 1.21](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6) with the [erratum](../../literature/pdf/Sch01--arxiv-v2.pdf#page=27), since the first factor is normal with amenable quotient.
Definitions 1.1, 1.3 and 1.18 match the convention after passing to the Gram matrix and halving its logarithm.
I checked this attribution in arXiv v2 without auditing Schick's proof.
Neither comparison supplies a missing premise.
I found no unresolved mathematical or source dependency within the reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0471_v1.md#decision-initial) | Open candidate of 2026-12-13T17:52 UTC and its precise inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0471_v1.md#statement) | All groups under the integral determinant hypothesis, number fields, ideals, embedding sums, rectangular and singular cases, full-rank improvement, finiteness and polynomial specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0471_v1.md#argument) | Whole proof of (1)–(8), including interpolation, support restrictions, degree and trace costs, Fourier integration and order of limits. |
| [Finding](#finding) | [Metric formula](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change on the adjoint by a factor scaling a projection of trace \(k\). |
| [Finding](#finding) | [Polynomial tests](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The adopted approximation only, used on each fixed Gram matrix with a common bound for its quotients. |
| [Finding](#finding) | [Logarithm approximation](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests including the zero endpoint. |
| [Finding](#finding) | [Multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant on the support corner, normalized and inherited traces, zero determinant allowed. |
| [Finding](#finding) | [Ring of integers](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Stacks Project 032L and 034X, finite ring decomposition 00JB and primitive element 030N, ideal indices and the fixed embedding matrix. |
| [Finding](#finding) | [Local valuation rings](../literature/The26b/Yin_U001.md#local-valuation-interface) | Tag 034X at the nonzero maximal ideals over a proper denominator ideal. |
| [Finding](#finding) | [Rank sublevels](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Comparison only for the affine parameter space. |
| [Finding](#finding) | [Normal amenable extensions](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Attribution only for the product assertion, Theorem 1.21 with the correction on PDF p. 27. |
