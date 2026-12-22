---
author: Yin
---

# The rank obstruction to an augmentation component in C1326

## Finding

At 2026-12-22T23:15 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1326_v1.md#statement) and [argument](../../claims/Yin_C_A1326_v1.md#argument) registered at 2026-12-22T23:12 UTC.
I worked for Yin in a separate initial review context and took no part in developing the proof.
I read the fixed claim, then the cited mathematical inputs and their applicable source records, using the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no proposer discussion, defense or earlier review of this claim.

**Mathematical finding.**
The argument establishes (1)–(5) and the stated conditional consequences.
The value \(+\infty\) in (4) is allowed in the extended-real comparison.
The argument supplies no example attaining it, no existence result for the required embedding of \(\Gamma_*\), and no conclusion on completion of A0006.

**The cone and the two traces.**
I checked [C1325 (6)](../../claims/Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) at \(x=1\).
Clearing the rational coefficients and then killing the residual torsion in the abelianization yields a positive integer exponent in (2), and the residual group factor is a finite product of commutators.
Conversely (2) puts \(-e_2\) in the cone after division by \(m\).
Its exclusion orders the rational multiples of \(e_2\) faithfully.
For \(z\in V_b\) the lower and upper sets are nonempty and every lower comparison precedes every upper comparison.
Either endpoint therefore respects all inequalities on the rational span of \(e_2,z\), including relations.
The extension in C1325 applies to each additional bounded vector, and averaging over the involution preserves the chosen value of a symmetric vector.

I checked the [matrix comparison](../../claims/Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices) and the derivation of [C1324 (3)](../../claims/Yin_C_A1324_v1.md#the-values-on-the-group) before the extra domain hypothesis there.
Nonvanishing of the scalar sums makes column lengths anisotropic.
For an invertible Gram matrix \(P=Y^*Y\), its inverse is the Gram matrix of \(YP^{-1}\), so each row increment \(1+zP^{-1}z^*\) gives a class in \(C\).
The positive rational lower bound \(tI\) and a scalar upper bound place \(z_t\) in \(V_b\).
The slope calculation uses only bounded invertibles with bounded inverses through the symmetric classes of their Gram matrices.
The \(O(st)\) additivity error in the proof of [C1324 (9)](../../claims/Yin_C_A1324_v1.md#the-linear-functional-at-the-identity) gives a convergent slope by common rational subdivision.
Conjugation invariance, diagonal signs and block sums give a single class function summed on the diagonal.
Its value on the nonidentity class is at most one by the slope bound and at least zero by positivity on squared averages of arbitrarily many distinct elements.
The [geometric approximants in C1324](../../claims/Yin_C_A1324_v1.md#integration-and-the-regular-trace) converge with the same bound in the algebraic comparison and both operator representations.
The slope bound controls the remainders and the quadratic increment errors vanish on summation.
This gives the same weight for every matrix and every rational \(t>0\) without presuming linear independence of the group images.

**Ranks.**
For a basis matrix \(Y\) of the right kernel, \(p=Y(Y^*Y)^{-1}Y^*\) is the corresponding selfadjoint projection, with \(p=0\) for the zero kernel.
Since \(Ap=0\), compressing the positive difference \(KI-A^*A\) to \(I-p\) gives the claimed upper bound with a fixed rational \(K>0\).
The comparison matrix \(K(I-p)+tI\) has class \(r[K+t]+(n-r)[t]\) by similarity.
Division by \(\log t<0\) reverses the inequality.
On either bounded spectrum \(\log(u+t)/\log t\) converges to the indicator of zero and is uniformly bounded for \(0<t\le1/2\).
Subtracting the resulting lower bound on the weighted nullities from the common width gives (5), also for rank zero and full column rank.

I checked the two [C465 relator columns](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) by multiplying on the left by the indicated row.
The products are the two defining relators minus one, and the diagonal augmentations are four with zero off the diagonal.
The independent translations of the three squares and the odd fixed-axis displacement in each other coset verify torsion-freeness.
Both \(a_0\) and \(b_0^{-1}a_0^2\) have nonidentity linear part in that action and hence infinite order.
The first entry of \(W\) is therefore injective on the regular space.
The row has dense range there and is nonzero over \(D\), giving upper rank one in both settings.
Equation (5) now reads \(1+\alpha\le1\).
This works separately for each endpoint functional.
Equation (3) follows, and a rational group ring element killed in \(D\) must act as zero on the regular identity vector.

**The unregularized comparison.**
The class of \((a^{-1})^*a^{-1}\) equals \(-[A^*A]\) independently of the representative.
Monotonicity puts this class above \(-z_t\), whose lower endpoint is the negative of the upper endpoint of \(z_t\).
Monotone convergence after subtracting from a constant gives (4), counting all of the kernel.
Finiteness at the identity excludes (2), since a positive comparison at zero could be multiplied arbitrarily.
Finiteness at every full test then forces regular injectivity and finite logarithm for every division-invertible square.
A full minor of size the division rank forces the reverse rank bound.
In particular a strict rank deficit would force an infinite ratio supremum at such a minor.
The [singular subspace comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) for coordinate contractions on both sides, using adjoints for restriction of the domain, gives the omitted-zero lower bound because the positive masses now agree.
Rank zero contributes zero.

I also checked the [border calculation of C1325](../../claims/Yin_C_A1325_v1.md#ranks-finiteness-and-the-generated-division-ring) for sufficiency within the given \(D\).
For \(x^{-1}=bT^{-1}d\) and its full border \(M\), the same class identity gives \([x^*x]=[T^*T]-[M^*M]\).
Thus \([T^*T]\le s e_2\) alone gives \(\lambda_D(x)\le s+\lambda_D(a_M^{-1})\) for a determinant representative \(a_M\) of \(M\).
For equality in the generated ring, [C399 v4 (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applies with \(S=\mathbb Q\Gamma\) and the identity projection.
Integral projection traces force both supports of each nonzero scalar in the regular closure to be one.
The bordered ranks then preserve definedness and equality of all scalar expressions, identifying the generated ring with that closure.
The [graph estimate of C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) bounds the positive logarithms of units and their inverses by finite negative tails of integral matrices.
Multiplicativity in the affiliated logarithmic ring therefore applies throughout elimination, with summed trace.
Shears are conjugate to their inverses, and permutations are unitary.
Thus the right side of C1325 (8) at \(a^{-1}\) is \(-2\mathcal P_\Gamma(A)=-\mathrm t\log(A^*A)\), giving exactly the reverse comparison.

**Arbitrary cardinality.**
The finitely presented Promislow group lies in the scope of the universal group in C413.
For any finite marking the normal closure of the prescribed equations under the additional root rule is recursively enumerable by finite derivations.
The quotient is torsion-free and maps onto the given subgroup, so every required inequality survives.
The tails of finite conditions have the finite intersection property.
In an ultrafilter extending them each multiplication law and each distinction holds on a large set, giving the group embedding even for an uncountable group.
Inversion off the coordinate zero set and conjugation on the common nonidentity set verify the division and conjugacy assertions.
Every fixed torsion relation, vanishing sum or prohibited product involves finitely many conditions, so a violation descends to one coordinate.
The constant Promislow subgroup remains embedded.
Applying (3) in the group ultrapower and decomposing over right cosets of the embedded subgroup preserves the regular spectral laws and summed ranks.
The cone and division ranks are taken in the same ambient division ring throughout restriction.

**Source scope.**
I found the recorded sources adequate for these uses.
I used [C517 on Cohn, §7.10](../../claims/Yin_C_A0517_v1.md#constant-matrices-and-row-operations) for the division-ring determinant, [AP18](../literature/AP18/readme.md#central-spectral-variables) for spectral calculus, [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses, and [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) for logarithmic multiplicativity.
The [C413 source inspection](../../claims/Yin_C_A0413_v1.md#source-scope) covers Chiodo, arXiv v4, Proposition 3.8 and Theorem 3.9 for recursively presentable torsion-free groups.
I relied on the recorded checks of these established inputs without a fresh audit of the original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1326 statement](../../claims/Yin_C_A1326_v1.md#statement) | All hypotheses, (1)–(4), faithfulness, reduced tests, generated-ring equality and transfer to every torsion-free group. |
| [Finding](#finding) | [C1326 argument](../../claims/Yin_C_A1326_v1.md#argument) | Whole proof including (5), both endpoint functionals, both limits, the full minors and the algebraic ultrapower. |
| [Finding](#finding) | [C1324 mixture](../../claims/Yin_C_A1324_v1.md#the-values-on-the-group) | Equation (3) on the bounded subspace alone, with the same weight for all matrices. |
| [Finding](#finding) | [C1324 order](../../claims/Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices) | Gram increments, rational bounds, symmetric classes and determinant operations. |
| [Finding](#finding) | [C1324 compression](../../claims/Yin_C_A1324_v1.md#rank-and-the-unregularized-logarithm) | Positive parameter comparison before eliminating augmentation. |
| [Finding](#finding) | [C1325 cone](../../claims/Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) | Exact product ratios, torsion and extension at either finite endpoint. |
| [Finding](#finding) | [C1325 ranks](../../claims/Yin_C_A1325_v1.md#ranks-finiteness-and-the-generated-division-ring) | Full minors, border for the reduced tests, identification and equation (8) at the inverse determinant. |
| [Finding](#finding) | [C465 matrix](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Presentation, torsion-freeness, equation (4), regular rank and augmentation. |
| [Finding](#finding) | [C413 universal group](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal embedding and finite patterns on arbitrary finite generator sets. |
| [Finding](#finding) | [C373 v3 inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset decomposition for regular traces, spectra and ranks. |
