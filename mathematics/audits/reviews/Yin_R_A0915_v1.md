---
author: Yin
---
# Separate eigenvalue constraints for coalescing labels in C957

## Finding

At 2026-12-20T13:58 UTC I completed the initial independent review for Yin of the [open C957 v1 revision](../../claims/Yin_C_A0957_v1.md#decision-initial) registered at 2026-12-20T13:55 UTC.
I worked in a separate agent context and took no part in proof development.
I read the statement, argument, governing rules and named mathematical inputs, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no proposer discussion, defense or earlier finding on C957.
After forming my findings I compared the unchanged dependency passages with [R905](Yin_R_A0905_v1.md#finding), [R909](Yin_R_A0909_v1.md#finding), [R907](Yin_R_A0907_v1.md#finding) and [R912](Yin_R_A0912_v1.md#finding).

**Mathematical assessment.**
The whole argument establishes both directions of (2), the two different attainable sets, items 1–3 with their respective quantifiers and the failure of simultaneous uniformity for the metric tests.
This finding concerns a fixed finite list of labels with positive limiting weights and exact commutation.
It makes no assessment of completion of A0009.

### Invariant spaces and prescribed laws

Write \(r=\operatorname{rank}(Y_j-C_j)\), \(E=E_{a,j}\) and \(V=\operatorname{ran}P_{a,j}\).
The distinctness at this size makes \(V\) the entire eigenspace of \(C_j\) for the label.
Intersecting either \(V\) or \(E\) with \(\ker(Y_j-C_j)\) gives precisely \(V\cap E\).
Hence both codimensions are at most \(r\), so the dimension difference is at most \(r\).
The projection difference kills both \(V\cap E\) and \((V+E)^\perp\), giving rank at most \(2r\) regardless of angles.

For \(P=P_{a,j}\) and \(Q=Q_{a,j}\), the rank of \(QX_jQ-PA_jP\) is at most \(4r+\operatorname{rank}(X_j-A_j)\) by changing the projections one at a time.
In each fixed nonempty star word the telescoping terms therefore have bounded norm and rank \(o(n_j)\), giving ambient normalized trace \(o(1)\).
Both dimension fractions tend to \(t_a>0\), so passing to the normalized corner traces preserves agreement.
The identity has trace one in each corner.
Commutation makes \(E\) invariant for \(X_j\), and the adjoint of the restriction there is the orthogonal compression of \(X_j^*\).
No invariance under \(X_j^*\) is required.

The algebraic sum of the \(E_{a,j}\) is direct by distinct eigenvalues, and its codimension is at most \(br\).
A concatenation of triangularizing bases on these invariant spaces followed by lifts of a triangularizing basis on the commuting quotient gives one joint list.
[C954](../../claims/Yin_C_A0954_v1.md#passing-to-joint-brown-probability) ensures independence of the flag, since all complex linear forms have the prescribed diagonal pushforwards with multiplicities.
The quotient contributes vanishing mass.
No norm bound on this change of basis is used for the corner traces.

Along any convergent subsequence of joint laws, bounded norms and finitely many labels permit a common further subsequence of first-coordinate corner laws with compactly supported limits.
Bounded star moment convergence gives the second trace moment and, by polynomial approximation for each squared translated modulus, all translated singular laws required by C947.
Its potential order applies everywhere, even at poles.
The varying weights and labels tend to \(t_a,c_a\), so the joint limit has (2) even if some label limits coincide.
Uniqueness of the decomposition is unnecessary.

Conversely each original block size tends to infinity, and the same singular tests hold there.
The prescribed laws have finite second moments by compact support.
C951 realizes each such law on the actual block sequence with vanishing relative rank and bounded norms.
Finitely many blocks give a common norm bound and total relative rank tending to zero by weighting the individual fractions by the original dimension fractions.
The direct sum commutes with the unchanged \(C_j\), giving the desired law on the full sequence.

### Rigidity and the two meshes

Each half mesh converges to normalized arclength on its semicircle, and each parity mesh converges to uniform circle probability.
These are the Brown laws of the corresponding normal limits by [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits).
For either arc law \(\rho\), C949 forces a lower law \(\lambda\) into the unit disk.
At every radius greater than one both circular averages equal the logarithm of the radius.
Continuity and the sign of the difference give equality throughout the exterior.

Off the closed arc \(K\), \(U_\rho\) is harmonic and \(U_\lambda-U_\rho\) is nonpositive and subharmonic.
Its zero set is relatively closed by upper semicontinuity.
At a zero, every sufficiently small disk has mean zero, and a negative value anywhere inside would force a negative integral by upper semicontinuity.
Thus this set is open as well.
The complementary semicircle gives a passage from the interior to the exterior, so equality holds off \(K\).
The potentials are locally integrable and \(K\) has zero planar area, hence their distributional Laplacians give equal laws.
The two equal weights now yield exactly \(\sigma\otimes\delta_0\).
For the parity meshes convex averaging preserves the order below \(\sigma\), and choosing the same law twice realizes every such law, including \(\delta_0\) in the first coordinate by the circular mean formula.
For each fixed matrix star polynomial, changing the second coordinate to zero gives a uniformly vanishing error at all sites.
Mesh averages and maxima then give the claimed moments and norms.

### Variable coefficients and normalized ranks

The site decomposition respects all listed operations, including rectangular Moore–Penrose inverses by orthogonality.
At each fixed sign and coefficient choice, conjugation replaces \(z\) by \(z^{-1}\) and conjugates scalar coefficients.
Clearing denominators preserves a degree bound depending only on the finite template.
For the inverse step the singular values give the factors \(s/(s^2+v)\) with finite limits also at \(s=0\).
After clearing denominators the monic determinant before clearing guarantees a nonzero polynomial in \(v\).
If the first generically nonzero determinant coefficient has index \(k\), every numerator coefficient below \(k\) vanishes off the previous exceptions and the zeros of that coefficient, hence identically.
The ratio at index \(k\) gives the rational entries there.
Specializing coefficients can change \(k\), but the matrix sizes bound its choices and the degrees throughout the recursion.

All larger minors than a largest generically nonzero minor vanish identically, and its numerator has boundedly many zeros.
The zero matrix on the generic set also gives a constant generic rank.
Each sign has \(n\) distinct sites in either mesh, with the same generic rank for the shared coefficients.
Each exceptional site costs at most the fixed matrix size in rank, proving the uniform \(O_F(1/n)\) difference after division by \(2n\).

### Fixed coefficients and all positive scales

For real \(t\), a nonzero polynomial in \(z,t\) cannot vanish on a relatively open patch of the cylinder, by first fixing \(t\) and then varying it.
Thus the same inverse calculation works on a dense open set jointly in \(z,t\).
For each excluded polynomial and each nonzero minor numerator or denominator, its first nonzero coefficient in \(t\) has only finitely many circle zeros.
On a compact set avoiding all these zeros the leading coefficients are bounded away from zero, and all the remaining coefficients are bounded.
Factoring the leading power therefore gives uniform relative errors tending to zero for both signs.
Even negative powers have the same squared modulus at opposite signs.
Identically zero minors contribute zero on both sides.

For \(m\) input columns, expansion in principal minors followed by the minor product formula gives the coefficients \(a_r\) of \(P(v)=\det(I+vF_t^*F_t)\), including zeros for impossible sizes.
Diagonalization gives the trace as \((mP-vP')/P\).
For \(m>0\) both polynomials in this quotient have positive constant terms and nonnegative coefficients.
The common relative error bound on squared minors passes to both sums for every \(v>0\).
The quotient lies in \([0,m]\), so the absolute trace error tends to zero uniformly in \(v\), also for deficient rank.

For \(s=(1+x^2)^{-1}\), the test \((1+a x^2)^{-1}\) becomes \(s/(s+a(1-s))\).
Its denominator stays bounded below near \(a=1\) on the entire compact interval, so uniform difference quotients give the derivatives \((-1)^j j!s(1-s)^j\) there at one.
These span the positive powers of \(s\) by triangularity.
With constants, polynomial approximation now applies including \(x=\infty\).
Taking \(v=ah^2\) preserves uniformity over \(h>0\), and a uniform approximation error \(\eta\) costs at most \(2m\eta\) in the difference of traces.
The two lists have exactly the same \(z\)-sites.
Inside any fixed finite union of small arcs covering the exceptional set, each difference costs at most \(2m\|f\|_\infty\).
Their limiting mesh fraction is the normalized arc length, which can be made arbitrarily small after the uniform estimate on the complement.

Finally the signed sine average tends to \(2/\pi\) for the halves and to zero for the two parity meshes.
Since \(|z+is|^2=2+2s\operatorname{Im}z\) for a sign \(s\), the two squared tests differ in the limit by \(4/\pi\).
The continuous test \(\min(x^2,4)\), extended by four at infinity, suffices at scale one.
This uses a varying relative coefficient \(i/\epsilon_n\), outside item 3.

### Source assessment

I found no missing substantive source input at this scope.
I used [HS07, Theorem 2.7](../literature/HS07/Yin_U002.md#affiliated-brown-probability) and [CDSZ20, Theorem 11.5 (67)](../literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) at the recorded statement and applicability depth.
Bounded operators have finite positive logarithmic moment, and for matrices the normalized log determinant gives the empirical eigenvalue potential with zeros included.
The commuting matrices have normalized faithful trace and the linear forms are entire, as required for the joint pushforwards.
I used the existing reviews for the unchanged supporting results at the indicated interfaces without re-auditing the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C957 statement](../../claims/Yin_C_A0957_v1.md#statement) | Both directions of (2), both meshes, items 1–3 and separation by varying coefficients. |
| [Finding](#finding) | [C957 argument](../../claims/Yin_C_A0957_v1.md#argument) | Whole argument including nonorthogonal spaces, corner normalization, rigidity, both rational calculations, uniform trace approximation and the pencil. |
| [Finding](#finding) | [C947](../../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Everywhere potential comparison in normalized corners with bounded star moment convergence. |
| [Finding](#finding) | [C951](../../claims/Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) | Bounded realization of each prescribed law at the original block sizes with vanishing relative rank. |
| [Finding](#finding) | [C949](../../claims/Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Disk support, circular means and Laplacian normalization for compactly supported laws. |
| [Finding](#finding) | [C954](../../claims/Yin_C_A0954_v1.md#consequence-for-commuting-operators) | Common triangular lists, algebraic multiplicity and identification with joint Brown probability for commuting matrices. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits) | Normal spectral probabilities of the limiting meshes. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Scalar Brown potential convention in normalized finite traces. |
| [Finding](#finding) | [CDSZ20](../literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) | Pushforwards under complex linear forms on the commuting matrix pair. |
