---
author: Yin
---

# Kernel supports under free lifts and the difference of omitted-zero logarithms

## Finding

At 2026-12-27T20:27 UTC I found the full [statement](../../claims/Yin_C_A2131_v1.md#statement) of [C2131 v1](../../claims/Yin_C_A2131_v1.md#decision-initial) proved by its [argument](../../claims/Yin_C_A2131_v1.md#argument).
I was the independent reviewing agent and took no part in developing the proof.
I formed my initial findings from the fixed mathematics, the relevant Task contracts and the necessary mathematical inputs in isolation from development discussions, defenses and prior verdicts.
I then checked the selected decisions and review coverage of the five direct dependencies.

### Transport of coefficients

A path from a root to a site gives a left multiplier \(p\) carrying the root label to the site label after projection.
A second path with multiplier \(q\) produces the closed multiplier \(q^{-1}p\), so the two choices agree exactly under the stated test.
Conversely a multiplier fixing even one lifted group element is the identity.
Each column has at most one prescribed root, and all paths used are finite.
The property passes to subsets and any failure involves finitely many sites.

Distinct input sites in a column remain distinct by projection together with the row index.
For each output row, equality of lifted outputs implies equality downstairs by projection, and every equality downstairs is imposed by (1).
Thus the same complex summands are grouped together, including cancellations.
The diagonal trace coefficients agree by the root prescription and the fact that \(e\) projects to \(e\).
Truncation preserves the allowed supports on both sides, and boundedness of convolution gives (7) for all square summable coefficients.
The inverse assignment on any chosen lifted support gives the reverse comparison of the suprema.
In particular a single nonzero admissibly supported kernel column would lift to a nonzero kernel column at \(F\).

With distinct basis letters, a consecutive inverse pair in the expanded walk uses the same term at the same endpoint.
That term determines a unique edge there, by bijectivity of translation.
Hence a cycle without backtracking gives a nonempty reduced word, whereas a finite closed walk in a forest reduces to the empty walk.
This tests the support separately in each column.
The coefficients on retained sites remain free in (2).

### Rank and rationality

The finite set of basis letters needed for the words suffices by right-coset decomposition, which preserves the trace law and affiliated inverses.
For no letters the comparison reduces to scalar matrices.
In the other cases the Laurent realization in [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) has an invertible triangular pivot in both evaluations.
The border has free polynomial inner rank \(k=l+\operatorname{rk}_F A_F\), where \(l\) is the pivot size.
Zero padding preserves rectangular rank and inner rank by restriction of any padded factorization.
The same factorization after substitution has width \(k\), proving (8) on subtracting \(l\).
This use of [C2126](../../claims/Yin_C_A2126_v1.md#the-algebraic-upper-bound-and-equality) requires no sampling hypothesis.

At equality both factors have rank \(k\).
The first is injective and the second \(V\) has full row rank, so the border kernel is \(\ker V\).
For \(k>0\), \(VV^*\) is an affiliated unit and its inverse is rational by [C1985](../../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This gives the stated orthogonal projection, with the identity for \(k=0\).
For a rational change \(T\) on the input, the projection onto the image of a rational projection \(p\) under \(T\) is \(Tp(pT^*Tp+I-p)^{-1}pT^*\).
The middle matrix is invertible on the two complementary summands since \(T\) is invertible.
Thus elimination and removal of the invertible pivot give \(E_G\) over \(D_G\).
The formula \((A_G^*A_G+E_G)^{-1}A_G^*\) then recovers the relative inverse, and multiplication gives both supports.
This argument uses the actual division closure even in the presence of torsion.

### Maximum and limiting error

The positive operator \(B=I+e^{2s}A_H^*A_H\) acts by left multiplication on the coefficient Hilbert space.
Since \(BR_H=I\), the cross term in the squared error is \(-2\Re\mathrm tY\) and its constant term is \(\mathrm tR_H\).
This proves (9) with the summed trace.
The common supremum decreases with \(s\) and lies in \([0,b]\), giving measurability without selecting optimizers.
The singleton supports of \(I\) are allowed because the term list is collected in each position.
Testing \(I\) gives the integrable estimate (10) at the negative end.

For the indicated approximate maximizers,
\(\|Y_j-I\|_2^2+e^{2s_j}\|A_GY_j\|_2^2\le b+1\).
A weak subsequential limit lies in the kernel.
Each nonzero coordinate of the limit is eventually nonzero along the subsequence, so a finite forbidden walk in the limit would already occur on the subsequence.
Weak lower semicontinuity of the squared norm gives \(J_0(Y)\ge\lim m(s)\), and testing kernel matrices gives the reverse bound.
Since \(E_GY=Y\), the trace pairing with \(I\) equals that with \(E_G\).
Consequently the minimum in (3) is attained and equals \(h_G-\lim m(s)\).
The bound \(m(s)\le\mathrm tR_F(s)\) gives the lower bound \(h_G-h_F\), and (8) gives the ceiling bound.
A zero minimum forces \(Y=E_G\) and conversely.
This proves the equality consequences and the finite obstruction for every lift in case of failure.

### Logarithms and source scope

Under admissibility of \(E_G\), testing it gives \(m(s)\ge h_G=h_F\), including when \(A_G\) is injective.
On \(s\ge0\), integration of the positive spectral contribution to \(\mathrm tR_F(s)-h_F\) gives \(\tfrac12\log(1+x^{-2})\) at singular value \(x>0\).
For positive rank choose \(D\ge1\) bounding the finitely many word lengths.
The power bound of C1740 makes the negative logarithmic moment finite, since \(\int_0^1 b_{A_F}(u)\,du/u<\infty\).
For rank zero the positive measure is empty.
This proves both finiteness of the free logarithm and integrability of \(\eta_F\) using (10).

Differentiation under the finite spectral measure is justified by the scalar derivative in \([0,1]\).
The difference \(L_G-L_F\) has derivative \(\eta_F-\eta_G\) and vanishes at the negative end.
The equal rank slopes cancel.
On the positive singular spectrum the corrected integrands decrease to \(\log x\), and their values at \(s=0\) are bounded.
Monotone convergence applied to the differences from those initial values gives (5) even if the last integral diverges.
Without admissibility, (3) gives a strictly positive limiting cost, proving the remaining implication in (4).
For integral entries, the nonnegative free logarithm gives (6) at finite cost, and infinite cost gives the trivial extended bound.
A measurable integrable majorant suffices pointwise by (2), and an admissibly supported \(R_G(s)\) itself gives zero error there.

I checked the free rank and rationality uses against [R2095](Yin_R_A2095_v1.md#finding), [R787](Yin_R_A0787_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding).
The [corrected Haar dual](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign), [full linear matrices](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [rank equivalences](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) cover the positive free basis.
[R1700](Yin_R_A1700_v1.md#finding) uses the block counts of [C1739](../../claims/Yin_C_A1739_v1.md#decision-reviewed-word-index), separately covered by [R1699](Yin_R_A1699_v1.md#finding).
The sign argument in C2111 applies to the positive integral Gram matrix, with logarithm twice that for the positive singular values.
The [Sch01 attribution](../literature/Sch01/Yin_U001.md#sch01-u001) identified in [R2080](Yin_R_A2080_v1.md#finding) is present and matches the summed trace and kernel omission.
I found no missing source at these uses and relied on the recorded source inspections without a new audit of the original papers.

The result supplies a sufficient support condition for integrality and rationality, and a scale-dependent cost for the determinant.
It leaves open the universal questions of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2131 v1 statement](../../claims/Yin_C_A2131_v1.md#statement) | All hypotheses and conclusions, including (1)–(6), quantifiers over lifts and supports, the injectivity cases and the forest criterion. |
| [Finding](#finding) | [C2131 v1 argument](../../claims/Yin_C_A2131_v1.md#argument) | Whole proof including (7)–(10), infinite supports, the attained minimum, rationality at equality and both ends of the extended integral. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Algebraic rank comparison and equality argument of (7)–(8) under arbitrary substitution. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free polynomial inner rank, integrality, rectangular padding and common invertible Laurent pivots. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion, kernel transport and recovery of relative inverses and supports over the actual group. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular tail (1) for the fixed free matrix, used only for logarithmic integrability. |
| [Finding](#finding) | [C2111](../../claims/Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | Free integral determinant sign via the Gram matrix with zero omitted. |
| [Finding](#finding) | [C2103](../../claims/Yin_C_A2103_v1.md#statement) | Comparison only with the forest on all sites and blocks. No result from this statement is needed for the proof. |
