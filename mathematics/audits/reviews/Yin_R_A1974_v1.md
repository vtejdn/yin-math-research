---
author: Yin
---

# Uniform coverings and rank tests with moving group elements

## Finding

At 2026-12-26T21:06 UTC I found the full [statement](../../claims/Yin_C_A2007_v1.md#statement) and [argument](../../claims/Yin_C_A2007_v1.md#argument) of Yin_C_A2007_v1 correct, including the two concluding tests incorporated into the statement.
I reviewed the [initial decision](../../claims/Yin_C_A2007_v1.md#decision-initial) of 2026-12-26T21:04 UTC as a separate agent for Yin with no role in developing the proof.
I formed my findings from the fixed mathematics, the relevant Task contracts and the direct mathematical inputs, without development discussions, drafts, strategies or earlier findings on this claim.
I then checked the selected decisions and review coverage of the seven inputs at the uses below.

### Scalar selection

The square partition has cell diameter at most \(\sqrt{2}q/8<q/4\).
In the normalization with endpoints \(\infty,0\), direct substitution gives \(u=x(1-y)/(1-xy)\) and \(v=y(1-x)/(1-xy)\).
The large color fails since \(|u|\le(5/4)/(15/16)\).
In a common annular cell, comparison of \(x,xy\) and of \(y,v\) gives \(|1-y|,|u|<1/4\), so \(|y-u|>1/2\).
This rules out every color except the small one.
For each fixed position the same \(h-2\) exterior vectors can be used with five interior indices since \(L-(h-2)\ge5\).
Independence of every \(h\) columns ensures that all projected pairs are bases.

In the normalized matrix \([I_h\ X]\), expansion of a maximal minor leaves either \(1\), one entry of \(X\) or a two-row minor of \(X\), up to sign.
The complementary minor of \([-X^{\mathrm t}\ I_2]\) gives the same modulus.
Thus complementing exchanges the two factors in each cross-ratio product, allowing all consecutive estimates to be used in a single projective line.
The first distance ratio is below \(q/(1-q)\), and subsequently the bound is
\[
 \frac{q(1+4q)}{1-q(1+4q)}<4q.
\]
The geometric tail is at most one third of the leading distance.
Consequently the ratio in (4) is at most \(4d_k/d_j<16q\), also when the first point is at infinity.

For (5), the first quotient gives \(|r/(1-r)|\) by the two-by-two determinant identity.
In the second quotient the coordinates of \(b_i,b_k\) along \(a_j,a_k\) give the modulus of \(C_{ji}C_{kk}/(C_{ki}C_{jk})\).
In the two orders displayed in the proof this modulus is respectively \(|r/(1-r)|\) and \(|1/(1-r)|\).
The latter is at most \(2\), which suffices in that order.
The diagonal conjugation preserves both the paired products and the ratios along a path.
Equalizing adjacent moduli gives the bound \(\sqrt{2\delta}\) there, and every additional step costs a factor at most \(2\sqrt{2\delta}<1\).
This proves (3) without any conditioning hypothesis on the scalar bases.

### Counting and covering

The two bins use at most \((1+\lfloor b/\eta\rfloor)^2\) choices since both kernel dimensions lie in \([0,b]\).
The recursion for \(N_{j-1}\) leaves \(N_j\) indices after the size-\(j\) coloring and preserves all previous homogeneities.
The final \(N_D\) allows the separate coloring by \(h-1\) projective data for whichever \(h\) is obtained.
The product of all successive dimension ratios is \(h_{m\ell}\le D\), giving the asserted slow growth step.
Evaluations span the dual of the restricted function space, so homogeneity at size \(h\) turns one basis into independence of every \(h\) evaluations.
Repeated parameters cause no problem at \(h=1\), where (3) needs only two nonzero scalar evaluations.
This also covers \(s=0\).

On affiliated rows the support formulas follow from \(XX^\dagger X=X\) and equality of the two support traces.
Restricting to a projected summand subtracts the dimension of its complement from the full nullity of the precomposed map.
Thus evaluation at a basis for degree \(d+\ell\) costs at most \((b-A_0)h_{d+\ell}\) dimensions, regardless of the output width.
Evaluation at a basis for degree \(d\) bounds the kernel of coordinate restriction by \((B_0+\eta)h\).
Subtracting both costs from \(bh\) gives at least \((A_0-B_0-2\eta)h\) since \(b-A_0\le b\).

For (6) eliminating \(uA\) leaves right multiplication by \(CD_b-D_aC\).
The two diagonal scalar changes commute with the corresponding label matrices, giving the stated \(E\) with no interchange of labels.
The perturbation has norm at most \(2h\eta/(4D)\).
Each diagonal difference has the singular value distribution of \(|1-z|\) for Haar \(z\), since the paired quotient is Haar.
In a torsion-free group this follows from distinctness because every nonzero power of the quotient has trace zero.
The lost mass below \(\eta\) is \(2\arcsin(\eta/2)/\pi\le\eta/2\).
The restriction of \(E\) to the complementary spectral projection is bounded below by \(\eta/2\), so its rank bounds the row nullity of (6) by \(\eta h/2\).
The image of \(V\) has dimension strictly below \((A_0-B_0-3\eta)h\) by summing (1) at the \(2h\) evaluations.
Even adding this nullity gives less than the lower bound for \(V\).
This checks (2) for distinct labels with separately chosen witnesses and also for the stated unitaries.

For the covering argument the first evaluation followed by \(S^{-1}\) is injective on \(V\).
Multiplication by \(W\) now gives the second evaluation followed by \(T\), so \(Q\le P_A\) and \(Q(I-P_B)=Q(I-W)(I-P_B)\).
The bounds on the two kernel dimensions give \(\max(\mathrm t(P_A),\mathrm t(P_B))\le\mathrm t(Q)+3\eta h\).
Compressing \(P_A-Q\) by \(P_B\) gives \(\mathrm t(P_AP_B)\ge\mathrm t(QP_B)\).
Hence the squared distance divided by \(h\) is at most
\[
 6\eta+b\eta^2/8
 =3\epsilon^2/(8b)+\epsilon^4/(2048b)<\epsilon^2 .
\]
This contradicts separation of the selected pairs and yields centers in any given subfamily by greedy selection.
The graph equations \(y=X^*w,\ X^*(Xy-v)=0\) specify \(y=X^\dagger v\) on affiliated columns, by the initial and final support identities.
Intermediate variables, adjoints and extra scalar parameters for conjugates thus give the claimed template bound for one fixed evaluation of the letters.

### Quotients and right translates

Summing Parseval over all entries gives total squared mass at most \(b\) per center, hence at most \(4b^3/\epsilon^2\) sites at the cutoff.
The coefficient sampled by \(\tau(P_{ij}g_jg_i^{-1})\) is at \(g_i g_j^{-1}\).
The two errors of size \(\epsilon/(2b)\) therefore cost at most \((n-1)\epsilon/b\) after division by \(n\), justified by \(\|Pv\|^2\le n\).
The identity in \(F\) excludes equal labels when \(n>1\).
For power columns both signs of each difference are handled by inverse images of \(F\cup F^{-1}\) under positive powers.
Conversely the row \(z\) with indicated entries \(-w,1\) satisfies \(zz^*=2\), so \(z^*z/2\) is a projection of trace one annihilating the entire fiber.
In the stated semidirect product any element of finite order has second coordinate zero and then first coordinate zero, yet \((a,1)^2=(0,2)\) for every \(a\).

For the last test fix one sequence and abbreviate its labels by \(g_i\).
The trace pairing gives second factors \(g_i c\) from the required adjoint range because \((g_i c)^*=c g_i^{-1}\).
They are independent by cancellation of \(c\) and orthogonality of distinct group elements.
Given local uniqueness, the boundary matrix of C2000 with the first output row deleted has zero left kernel, hence a right inverse over \(U\).
Matching the remaining coordinates gives the tensor differences \(v_i'\otimes1-1\otimes v_i'\), since multiplication kills the boundaries and detects a discrepancy along \(1\otimes U\).
Right multiplication on the second factors by \(g_i\), summation and simultaneous clearing on the two outer sides give the required witnesses at the minimum finite dimension.
The projected first factors form a basis modulo \(\mathbb C c\), so the adjoint range is exact.

Conversely, division on the two outer sides by \(c\) and application of a local map followed by multiplication kill all boundaries and the discarded term along \(1\).
This gives \(\sum_i\phi(v_i')g_i=0\), hence the projection for the relation matrix after deleting its first row kills the label column.
At fixed \(0<r<r_*(u)\), the bordered sublevel in C2002 (11) has bounded polynomial coefficients after scaling its last row by the fixed affiliated unit \((1+uu^*)^{-1/2}\).
C128 gives closedness and attainment of the maximum rank of \(K\) on a nonempty sublevel.
Full row rank would force the last row into the preceding row span by equality of nested support traces, giving a space containing \(1,u\) of dimension at most \(r+1\) with local uniqueness by C137.
This proves the positive gap uniformly in the relation coefficients for this input.
The column \(e_1\) forces the first kernel coordinate to vanish, preserving the gap on deletion.
The remaining matrix has fixed size after zero padding, so for \(0<\epsilon<\min(1,\delta/r)\) one finite set works for all its coefficients.
Eventually all ordered quotients of the first \(r\) labels at distinct indices avoid this set.
The image of their column under the kernel projection then has rank at least \(\delta/r-\epsilon>0\), contradicting annihilation.
The required arrays exist by successive avoidance of finitely many translates at each choice.
Rank zero is equivalent to scalar input, and finite unions over the smaller ranks give eventual equality for finite minimum and divergence for infinite minimum.
Thus bounded ranks on an infinite subsequence are equivalent to \(r_*(u)<\infty\), hence to membership in \(D_G\) by C137 for the given marking.
Only the separate explicit count (2) uses Haar quotients.

### Sources and limits

The selected findings in [R1969](Yin_R_A1969_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R931](Yin_R_A0931_v1.md#finding), [R1883](Yin_R_A1883_v1.md#finding), [R1967](Yin_R_A1967_v1.md#finding), [R167](Yin_R_A0167_v1.md#finite-dimensional-tests) and [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) cover the corresponding fixed inputs used below.
I checked the interfaces here and did not repeat reviews of unrelated conclusions in those materials.
The recorded [Ramsey source check](../literature/Ram30/readme.md#yin) identifies Section I, Theorem B, printed p. 267, for fixed subset size and finitely many colors.
This matches both selections.
C1918 proves the finite principle by diagonal extraction from arbitrarily large bad colorings and the infinite homogeneous subset argument, so the citation serves attribution only.
I found no missing substantive source for these steps and did not re-audit Ramsey's original proof.
The result leaves the [integrality question](../../tasks/Yin_T_A0001_v1.md#contract) and [complete deletion in the original equation](../../tasks/Yin_T_A0003_v3.md#contract) open.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2007_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T21:04 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2007_v1.md#statement) | Uniform covering bound, templates, finite quotient exclusions, explicit two-coordinate count, power fibers and escaping right translates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2007_v1.md#argument) | Whole proof including (1)–(6), both selections, dimension and metric estimates, Fourier control, counterexample and both directions of the minimum rank test. |
| [Finding](#finding) | [C2002](../../claims/Yin_C_A2002_v1.md#decision-reviewed-power-translates) | Finite interpolation, fixed-input gap (10) and the minimum over ranks with the new adjoint range. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated supports, dimensions of projected kernels and graph equations for relative inverses. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Fixed templates over arbitrary affiliated letters and their auxiliary coordinates. |
| [Finding](#finding) | [C1918](../../claims/Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | Finite homogeneous subsets and successive thinning for the two colorings. |
| [Finding](#finding) | [C2000](../../claims/Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Tensor orientation, local uniqueness construction, common denominator and projection test with distinct labels. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Part 1 and relation matrices for any finite marking, including groups with torsion. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed rank sublevels and maxima on irreducible components in the bordered argument. |
| [Finding](#finding) | [Ram30](../literature/Ram30/readme.md#yin) | Attribution for the finite coloring theorem proved locally in C1918. |
