---
author: Yin
---

# Independent review of the interval test for small singular values

## Finding

At 2026-12-30T06:46 UTC I independently reviewed the entire statement and argument of the uncommitted [C2517 v1](../../claims/Yin_C_A2517_v1.md#statement) dated 2026-12-30T06:43.
I was a separate agent with no role in developing the proof.
I read the fixed claim and then the relevant mathematical passages of its seven declared dependencies in isolation from development discussions, prior reviews and subsequent arguments.
I find that the proof establishes (3)–(5), including the arbitrary finite column counts, the error estimate for a measure limit and the stated freedom to vary the abelian data.

### Uniformity in the number of columns

In C2516 the number of shared cosets and their multiplicities bound the number of changes per output coordinate over \(K\).
The number of input columns can affect the construction of the fixed point, but the absorption constants in (5)–(10) use operator norms and summed traces with no factor for that number.
For the small spectral projection of the right weight, (11) keeps its actual trace, which is absorbed using the lower bound of half that trace.
For the identity projection the small part of \(W\) has squared Hilbert norm at most \(m\|W_0\|^2\) by using its output space.
Thus one can choose the small parameter using \(m\), and the trivial bound for \(h\) summands is \(hm\).
The closure argument uses arbitrarily accurate approximations when the upper count is positive and arbitrarily small auxiliary cuts when it vanishes.
Neither choice changes the final constant.

### The equations after a small left cut

The number of blocks of \(D_v\) is bounded by the number of products of occupied positions in \(A,M_v\), and collecting labels gives \(|D_v|_1\le B^2\).
Each shared slot comes from a pair of blocks and one of at most \(b\) common cosets.
Conjugating back gives the finite intersection required for that slot, with order bounded by \(j\) since any finite subgroup acts freely on the cosets of a torsion-free subgroup.
Thus the equations use boundedly many labels even if the original supports contain infinitely many double cosets.

For a basis of length \(l>0\), its alternating tensor survives \(Q\), giving a rank increment of at least \(j^{-l}\) on \(H_v^l\) by C2162.
The discarded rank for \(I-R\) is \(a^l-(a-\mathrm t p)^l\le l a^{l-1}\mathrm t p\).
The decomposition of \(w\) in the proof puts \((I-Q)w\) in the range of \(U\) over the affiliated ring and bounds the rank of \((I-R)Qw\) by that of \(I-R\), regardless of commutation.
Hence \(\delta=0\) contradicts the increment, and discarding the part of \(RQw\) above \(2j^{l/2}\delta\) costs at most another \(j^{-l}/4\).
At least \(j^{-l}/2\) of the positive count remains below or at that level.
C1271 (3) on the direct power and the norm bound control the negative logarithmic integral by \(O(\log B)\), forcing \(\delta\ge B^{-c}\).
The tensor norm squared is \(l!\) times the Gram determinant, and the Gram trace is at most \(l\).
This yields (6) uniformly over the cuts in question.

In (8) the fiber of \((h,k)\mapsto hgk\) has exactly \(|L_g|\) points.
Each coordinate of the tensor is the full convolution coefficient at the corresponding point.
Separation of different double cosets and expansion in the chosen bases therefore give exactly (7), with bounded right truncations sufficing for affiliated columns.
The coordinate bound of C2162 applies to the arbitrary rectangular \(D_v\) used here.
The realization by companion matrices includes the actual \(C\) among the blocks, and the bounded invertible changes preserve total rank even for singular blocks.
Subtracting strict upper counts from rank gives the required comparison with \(C_0\) at atoms as well.
All these choices precede the test.

The map on first vertices \(H_v x\mapsto H'_{vi}a_{vi}x\) preserves the colored graph with the second vertices fixed.
C2159 at scale \(2s\) thus gives cuts with total trace at most \(32d N_{W_v}(s)\) and remaining norm at most \(8\sqrt d\,s\).
If this trace bound is too large to guarantee (6), the fixed row counts already give (9).
Otherwise left multiplication by \(I-p\) preserves the basis expansions and the cut vectors satisfy (6).
Right multiplication by \((I-f)z\) preserves the double cosets.
The tensor norm on each coset is bounded by \(\sqrt{|L_g|}\,8\sqrt d\,s\|z\|_2\), so the Gram bound controls the operator on the complement of \(f\) by density of bounded columns.
The sum of discarded ranks costs at most the bounded number of cosets times \(\mathrm t f\).
For unbounded inputs the right truncation contracts the upper count of \(W_v\) and restoring each output costs at most \(N_{Y_v}(R)\to0\).
This proves (9) without assuming a finite Hilbert norm for the error.

### Reconstruction, endpoints and integration

The output rank of every trial is at most \(\operatorname{rk} A\), and increasing \(u\) enlarges both the test set and the interval.
The upper count above \(u\) is at most the trial deficit \(a\).
Removing \(AE\) costs at most \(Bu\) in norm, so C2516 applies at \((1+B)u\).
Undoing the translations preserves the counts, and the changes sum to zero on every shared coset.
This yields (10) and then the bound on \(CY\) by (9) since \(P_vJ_vY_v=-P_vR_v\).

Discarding \(AM_v=0\) leaves \(Q_0X\) unchanged since \(Q_0M_v=A^\dagger AM_v=0\).
For the remaining blocks the identity \(Q_0 M=A^\dagger[L_v]_vD\) shows that \(Q_0M\) kills \(\ker D\).
For \(y\in\ker C\) over \(U_K\), the second equations put \(Jy\) in the image of \(D\) and the first gives \(AM D^\dagger Jy=0\).
These two cancellations justify (11) without injectivity.
Factoring out \(D^\dagger\) counts its discarded rank only once.
The strict upper counts for the two inverses at \(1/t\) are bounded by the corresponding positive counts through \(t\), and the two remaining norms cost at most \(t^{-2}\) together.
Including \(Q_0E\) gives the stated scale \(s=B^cu/t^2\).
The two cuts at \(1/s,s\) leave a product of norm at most one, so subtracting from \(\operatorname{rk}A\) bounds \(b_A(1/s)\) with the extra deficit \(a\).
Taking the infimum is legitimate since all bounds are uniform.
With no remaining summands the same estimate uses only \(Q_0E\).

The doubled inverse truncated through \(u/2\) recovers the part at singular values at least \(2/u\), also when \(u=2\).
Integrating the resulting upper bound \(b_A(2/u)\) gives \(L_-(A)\) by the change of variable \(r=2/u\).
For an inverse with error \(Y\), the rank difference from the doubled range projection is at most \(N_Y(u/2)\).
The window count is the difference of two strict upper counts, so the loss is at most twice this rank.
For a measure limit and \(u>2\), the narrower interval still contains \(2\) and the additional upper count at either endpoint tends to zero.
The single omitted endpoint has no effect on the integral, giving the factor \(2\mathrm t\log^+|Y|\).

Substituting \(t=1/u\) gives a factor \(1/3\) for the integral up to \(1/(8B^c)\).
Bounded dimensions control the missing interval and the extra levels for \(C_0\) by \(O(\log B)\).
C1271 applies to every \(D_v\) by the index bound on \(H_v\).
The extra index hypothesis on \(K\) allows the same estimate for \(C_0\).
The inequalities also hold for infinite integrals.
In the abelian case compression to a full generic rank minor bounds the least positive singular value from below almost everywhere.
Its nonzero integral determinant has bounded term count and a coefficient of modulus at least one, so C1790 (4) gives a null zero set and the uniform power bound, with zero rank and constant minors immediate.
The choice \(t=B^{-c'}/u\) absorbs the coefficient costs before taking the infimum over admissible data with common bounds.
This proves (5) and its integrated consequence.

### Sources and limits

The declared sources cover the mathematical inputs used here.
I checked their indicated statements and proof passages for applicability, treating the underlying results as inputs without repeating their full proofs or external source audits.
I found no missing source or unresolved implication in this claim.
The estimate leaves control of the integral of the deficit to the application.
This review makes no finding on completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2517 statement](../../claims/Yin_C_A2517_v1.md#statement) | All support and complexity assumptions, arbitrary finite widths, (3)–(5), the inverse error and varying abelian data. |
| [Finding](#finding) | [C2517 argument](../../claims/Yin_C_A2517_v1.md#argument) | Whole proof from width independence through the uniform abelian estimate and integration. |
| [Finding](#finding) | [C2516](../../claims/Yin_C_A2516_v1.md#decision-reviewed-threshold-splitting) | Splitting (1), column dependence in (2)–(11) and both cases of passage to the closures. |
| [Finding](#finding) | [C2164](../../claims/Yin_C_A2164_v1.md#decision-reviewed-relative-inverses) | Finite intersections, alternating tensor, arbitrary rank equations and singular realization. |
| [Finding](#finding) | [C2162](../../claims/Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Direct power rank gap, coordinates in (5), tensor equations and integral realization. |
| [Finding](#finding) | [C2159](../../claims/Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Coloring and dimension-independent cuts from (5) at twice the threshold. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Omitted-zero logarithm (3) for integral rectangles of bounded complexity and bounded subgroup index. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Spectral truncation, rank perturbations, contractions and reciprocal law on the supports. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform sublevel estimate (4) for normalized sparse Laurent polynomials. |
