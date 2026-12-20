---
author: Yin
---

# Independent review of the power test for Brown spectral mapping

## Finding

At 2026-12-20T10:48 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A0927_v1.md#statement) and [argument](../../claims/Yin_C_A0927_v1.md#argument) of C927 v1 as [registered at 2026-12-20T10:43 UTC](../../claims/Yin_C_A0927_v1.md#decision-initial).
I had no part in proof development and received the fixed claim, the applicable rules and human scope, with access to the named inputs and relevant Task contracts.
This initial review used no development discussions, author defenses or prior findings on C927.
After checking the arguments I compared [R882](Yin_R_A0882_v1.md#finding), [R839](Yin_R_A0839_v1.md#finding) and [R884](Yin_R_A0884_v1.md#finding) for the corresponding unchanged inputs.

The argument proves the statement.
The power condition concerns every strict uniform contraction, with a separate sequence allowed for each.
Only the matrix being evaluated needs an integrable positive logarithm.
I found no unresolved mathematical dependency.

### Positive logarithms and a single sequence

For a contraction \(A\), truncating \(X\) at \(s\) leaves a bounded part of norm at most \(s\) and an error of rank \(N_X(s)=\tau(1_{(s,\infty)}(|X|))\).
Multiplication on either side by \(A\) preserves the norm bound and cannot increase the error rank.
Thus the [strict tail estimate](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) bounds both new tails by \(N_X(s)\).
Integration against \(ds/s\) above one proves the contraction assertion for \(H\).
With the two positive operators \(D,E\) in the claim, \(XY=(XD^{-1})(DE)(E^{-1}Y)\) has contractions on the outside by the two polar decompositions.
The bounded inverse \(E^{-1}D^{-1}\) has norm at most one, so the singular law of \(DE\) is supported on \([1,\infty)\).
The factors belong to the logarithmic ring, and multiplicativity now gives (3) since \(|Y^*|\) and \(|Y|\) have the same law.
This needs no commutation of \(D,E\).

The split at \(R^n\) charges at most \(n\log R\) on the tail above one, with excess \(H((S/R)^n)\le nH(S/R)\).
At fixed \(R>1\) the tail tends to zero on the given sequence.
The remaining bound \(H(S/R)\) decreases to zero by domination by the integrable positive logarithm of \(|S|\).
No uniform integrability of the powers is needed.

For the image of \(\mu_S\) under \(w\mapsto w^n\), the positive logarithm integral is \(n\int\log^+|w|\,d\mu_S(w)<\infty\).
The factorization of \(S^n-zI\) gives the full potential of this image even for repeated roots and zero determinant, since all positive parts are integrable.
Uniqueness therefore identifies it with \(\mu_{S^n}\).
The sharp comparison in Lemma 2.20 applies to this power.
Independently, for \(|z|=1\), truncation gives \(N_{S^n-zI}(1+s)\le N_{S^n}(s)\).
Consequently
\[
 \log\Delta(S^n-zI)\le H(S^n-zI)
 \le \tau\log(I+|S^n|)\le\log 2+H(S^n).
\]
Theorem 2.7(iii) takes the circle average at each fixed \(n\), even if some individual potentials equal \(-\infty\).
Division by \(n\) and passage along the sequence force \(\int\log^+|w|\,d\mu_S=0\) by either comparison.
This argument excludes precisely the open exterior of the unit disk.
In [C882](../../claims/Yin_C_A0882_v1.md#one-side) the weighted shift is boundedly invertible, its logarithmic sums tend to \(-\infty\) in probability and are uniformly sublinear in \(n\).
The direct and inverse root bounds confine the spectrum to the circle, and rotation invariance and Brown support there give the uniform law.
This tests only the single-operator implication.

### Compression and inversion

For the unital map, the induced rank on the commutative domain has the [regular base probability](../../claims/Yin_C_A0924_v1.md#measures-from-cutoffs).
In [C926](../../claims/Yin_C_A0926_v1.md#locality-on-the-base) the kernel of an affiliated operator on columns is its kernel projection summand by the [relative inverse identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Commuting the images through each kernel equation gives \(\Pi(a)p_C=p_C\Pi(a)p_C\).
An outer cutoff acts as the identity on this range.
A common cutoff off \(C\) bounds the join of any finite list of complementary supports, so normality and regularity give \(\tau(p_C)=\mu(C)\).
Thus compression is multiplicative and preserves convergence of the powers in measure, with tail bounds divided by the fixed positive corner trace.
No projection needs to commute with the calculus.

For \(T=\Psi(f)\) the positive logarithm is finite by compression.
Local integrability gives a conull set of shifts with finite full logarithm, separately in each fixed corner.
Off \(f(C)\) the reciprocal germ gives a two-sided inverse in that corner.
At a good shift its positive logarithm is integrable by the negative logarithm of \(|T-zI|\).
The Brown potential at \(z\) likewise gives zero mass at \(z\) and integrability of \(\log^-|w-z|\).
This is exactly the positive logarithm condition for the reciprocal image measure.
In the factorization at \(\lambda\ne0\) the subtracted potential at \(z\) is finite, so the potential at \(z+\lambda^{-1}\) may equal \(-\infty\) without ambiguity.
At zero the inverse determinant gives the negative of the finite potential at \(z\).

For each \(0<r<d\), the cutoff has compact support in \(\{|rg|<1\}\) and values in \([0,1]\).
The hypothesis applies to the resulting function before compression.
Its compression is \(r(T-zI)^{-1}\), which belongs to the corner logarithmic ring even when the uncompressed image need not.
The closed disk bound gives \(\mu_T(\{|w-z|<r\})=0\).
An increasing sequence \(r\uparrow d\) suffices, with no common subsequence of powers.
Each point off \(f(C)\) has a neighborhood in one such null disk by choosing a good center at less than a third of its distance to \(f(C)\), excluding it from the support.
For a closed set \(F\), take \(C=f^{-1}(F)\).
The invariant-corner identity bounds the full Brown mass on \(F\) below by \(\mu(C)\), including a zero cut by nonnegativity and a full cut by the corner conclusion itself.
Regularity and equal total masses yield the scalar equality.

### Matrices, trace and smooth powers

The [leading minors](../../claims/Yin_C_A0926_v1.md#all-matrix-sizes) use only entries recovered by matrix units, scalars and ring operations.
Each represented leading determinant therefore satisfies the scalar conclusion for every shift.
The root multisets vary continuously with the coefficients and remain uniformly bounded.
The absolute logarithm is locally integrable in the plane with a uniform integral bound over such translates, giving a common conull set for the finitely many leading logarithms.
There the represented minors are units of the logarithmic ring.
Their inverses still commute with the entries, so elimination yields the successive determinant ratios.
The unit triangular factors have zero logarithm by invariant coordinate corners, in reverse order for lower triangular matrices.
Summed trace gives each pivot weight one and the logarithms telescope to the last minor.
Equality of locally integrable potentials almost everywhere gives equality of the measures by distributional Laplacians.
The full potential formula then holds at every shift, including \(-\infty\), with total mass \(k\) and algebraic multiplicities.

For bounded \(T\), the linear term in \((I-vT)^*(I-vT)-I\) is \(-vT-\bar vT^*\).
Hence \(\tfrac12\tau\log((I-vT)^*(I-vT))\) equals \(-\Re(v\tau(T))+O(|v|^2)\).
The scalar expansion is uniform since \(f\) is bounded on \(K\).
The real and imaginary directions determine the two components of the trace.
For a smooth \(g\), distributing \(r\) derivatives among \(n\) factors leaves at least \(n-r\) undifferentiated and contributes at most \(n^r\) choices with bounded differentiated products at fixed order.
The exponential decay for \(\|g\|_\infty<1\) gives convergence in every smooth seminorm, including the zero function directly.

### Sources and limits

I accept the statements used from [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [U002](../literature/HS07/Yin_U002.md#hs07-u002) with the faithful normal tracial state, normalized nonzero corners and the stated conversion to summed matrix trace.
I checked the author edition at [Lemma 2.3](../../literature/pdf/HS07--author.pdf#page=4), [Propositions 2.5–2.6](../../literature/pdf/HS07--author.pdf#page=7), [Theorem 2.7 including (2.18)](../../literature/pdf/HS07--author.pdf#page=8), [Lemma 2.20](../../literature/pdf/HS07--author.pdf#page=19) and [Proposition 2.24](../../literature/pdf/HS07--author.pdf#page=22).
The [powers and reciprocals section](../literature/HS07/Yin_U002.md#powers-and-reciprocals) identifies the established translation and positive scaling, power and inversion formulas in Propositions 2.14–2.16, pp. 15–18.
I checked those statements against the source and the local factorizations above.
The complex parameter in the trace calculation uses scalar determinant factorization directly.

In [Fack and Kosaki, Theorem 4.2(iii), p. 286](../../literature/pdf/FK86.pdf#page=19), \(\log^+\) vanishes at zero and its composition with the exponential is convex.
Taking the full trace interval and using \(\log^+(ab)\le\log^+a+\log^+b\) gives (3).
The [extension on p. 288](../../literature/pdf/FK86.pdf#page=21) covers arbitrary measurable factors in (iii), so the growth assumption for the product functional in (ii) imposes no extra moment hypothesis.
I found no unresolved source reliance at these uses and did not re-audit the complete external proofs.

This review concerns full logarithms and gives no omitted-zero formula on the singular locus of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), group rank quantization for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract), or Task completion verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0927_v1.md#statement) | All quantifiers and hypotheses, the two full matrix identities, bounded scalar trace and smooth cube case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0927_v1.md#argument) | Whole proof including both power estimates, local inversion, compact cuts, matrix elimination, exceptional shifts, trace and smooth powers. |
| [Finding](#finding) | [C926](../../claims/Yin_C_A0926_v1.md#argument) | Algebraic localization, closed-set comparison and leading minors with only the required logarithmic inputs. |
| [Finding](#finding) | [C924](../../claims/Yin_C_A0924_v1.md#central-functions) | Cutoffs and the regular probability from the induced rank. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, determinants, finite-logarithm inverses and matrix units. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness, all-shift potentials, invariant corners and trace conventions. |
| [Finding](#finding) | [HS07 U002 on powers and reciprocals](../literature/HS07/Yin_U002.md#powers-and-reciprocals) | Positive scaling, translation, powers and shifted inversion with both logarithmic parts finite. |
| [Finding](#finding) | [HS07, Theorem 2.7(iii)](../../literature/pdf/HS07--author.pdf#page=8) | Circle average at each fixed power. |
| [Finding](#finding) | [HS07, Lemma 2.20](../../literature/pdf/HS07--author.pdf#page=19) | Direct positive logarithm bound. |
| [Finding](#finding) | [FK86, Theorem 4.2(iii)](../../literature/pdf/FK86.pdf#page=19) | Attribution for the product estimate. |
| [Finding](#finding) | [C882](../../claims/Yin_C_A0882_v1.md#one-side) | Single-operator boundary example only. |
