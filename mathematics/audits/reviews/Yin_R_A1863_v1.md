---
author: Yin
---
# Ordinary rank of diagonal lifts and the Hilbert–Schmidt minimum

## Finding

At 2026-12-26T03:43 UTC I found the full statement and argument of [C1899 v1, initial decision of 2026-12-26T03:41 UTC](../../claims/Yin_C_A1899_v1.md#decision-initial) correct, including (1)–(16), the free group example and the limitation concerning finite tensors.
I reviewed this version for Yin as an isolated agent with no role in its development.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the relevant mathematical passages of the cited inputs, without development correspondence, drafts, defenses or prior verdicts on this argument.
I then checked the six selected dependency decisions and the coverage of their respective independent findings.

### The equations and ordinary rank

For (1), subtracting each of two distinct weights from the entire list gives two relations on strictly smaller supports whose difference recovers the original row up to a nonzero scalar.
At each split both new rows still annihilate the original kernel.
These two inclusions prove equality of kernels at termination, including the case of singleton rows.
For (2), truncation to any one left coset of \(H\) gives a relation with indicator weights, hence the whole support of a row lies in one such coset.
Conversely the rows translated individually into the generated subgroup act separately on its right cosets.
Their full kernel projection preserves those spaces, so every label of \(P\) belongs to that subgroup.

The identities \(C^\dagger C=Q\) and \(dC^\dagger=V^*\) hold with the latter product taken in the affiliated algebra.
In (3) the difference applied to \(P\) already lands in the range of \(C\), since \(CP=0\).
Thus the inverse introduces no domain condition on test vectors.
The right translation convention gives \(\rho_x\rho_s\delta_e=\delta_{sx}\), and the row at \(e\) of \(E_e\lambda_s\) evaluates at \(s^{-1}\), fixing both orders in the commutator.
For each fixed \(s\) the norm of the omitted blocks before compression is bounded by \(\|C_s\|\) times the supremum of the omitted differences, tending to zero.
The partial isometry \(V^*\) is isometric on the closed image of \(C\), while \(d\) is injective on the whole space.
The former preserves the singular values of \(CM_wP\) and the latter preserves the rank of \(X_w\).

For (4) the row map factors injectively through the space of lists modulo constants, with oscillation a norm there.
The resulting constants are uniform in \(x\) by translation and in \(i\) by finiteness.
For each normalized row, Cauchy–Schwarz bounds the squared evaluation by the sum of squared evaluations against a translated orthonormal basis of \(W_i\).
For a basis vector \(Pf\), move \(P\) to the test vector and sum the finitely many translates arising from \(f\) by the triangle inequality in \(\ell^2\).
This gives the asserted uniform \(B\) independently of the weights.
If \(l\) squared singular values of the matrix of \(k\) selected normalized rows exceed \(1/2\), its squared Hilbert–Schmidt norm satisfies \(k\le Bl+(k-l)/2\).
Thus \(l\ge k/(2B)\), and restoring the row norms gives at least \(l\) singular values exceeding \(a_0t/\sqrt2\).
The matrix of remaining rows has norm at most \(b_0\sqrt B\,t\), giving the opposite count by rank approximation.
Taking counts down to zero proves (5).
A nontrivial support difference acts in infinite orbits in the torsion-free case.
Only finitely many orbits can meet a finite difference support, and on each the two constant tails vanish since \(w\in c_0\).
If \(H\) is trivial, all oscillations vanish and so does \(X_w\).

### Approximation

The min-max inequality for a rank \(r\) perturbation and singular value truncation apply term by term, including \(0<p<1\).
In (6) the lower estimate uses \((N_{\omega_w}(t)-Lr)_+\le L(N_{Y_w}(at)-r)_+\), so the change of rank is in the correct direction.
The layer integrals are nonnegative even for infinite tails.
The two bounds in (7) follow by bounded multiplication and multiplicity \(n\) at each site.

Under minimality with \(n\ge2\), every nonzero finitely supported vector is the value of a group-ring column at \(\delta_e\).
C892 excludes it from the kernel, since a single column is thinner than \(n\).
Thus \(QM_w\) is injective on \(E_F\mathcal H^n\) for the exact support \(F\).
The rank of \(E_FP\) equals that of \(E_FPE_F\), whose eigenvalues lie in \([0,1]\) and whose trace is \(|F|\mathrm t(P)\), proving (8).

Each nonzero split row still kills \(P\), so C910 gives the expansion in (9).
For a level set \(F_t\), the oscillation of its indicator equals the indicator of \(SF_t\setminus\bigcap_{s\in S}sF_t\).
The union has cardinality at least \(2|F_t|\) and the intersection at most \(|F_t|\).
Integrating gives the lower bound for \(\sum_x\omega_{v^p}(i,x)\).
Deletion costs at most \(kT^p\), less than half of \(\|v\|_p^p\) when \(T>0\).
For \(p\le1\) use the \(p\)-Hölder bound on the power of a nonnegative argument.
For \(p>1\) the other factor after Hölder is bounded by \(|S|^{1-1/p}\|v\|_p^{p-1}\), permitting division.
The truncated \(v\) retains the entire tail past \(2k\) of \(u\), including ties.
This tail increases to the tail of \(|w|\) as \(\varepsilon\) decreases to zero.
Choosing the largest \(k=Lr\) entries in the full oscillation array leaves at most its remaining \(p\)-sum on the selected row.
This proves (9) with constants independent of \(r,w\).

### Prescribing a diagonal

For (10) the trace on \(Hy\) vanishes by cyclicity since \(P E_{Hy}Q=0\).
Conversely the annihilator of the finite evaluation image consists exactly of constant lists by (1), so conjugating the image still gives the full zero-sum subspace.
Finite inputs before \(P\) suffice by density and finite dimensionality.
Each edge moves \(s^{-1}x\) to \(t^{-1}x\) by left multiplication by \(t^{-1}s\), giving precisely the right cosets by (2).
Paths therefore realize every required finite datum by finitely many rank-one lifts.
In (11) right composition of the rank-one term with \(\lambda_{s^{-1}}\) places \(\lambda_s c_{i,s}\eta\) in its bra, so the subtracted terms sum to zero.
This cancellation concerns the sum over coordinates.

Sitewise Cauchy–Schwarz bounds the diagonal map by \(\sqrt n\), and its adjoint sends \(w\) to the Hilbert–Schmidt orthogonal projection \(QM_wP\) of \(M_w\) onto the corner.
Directly, the coefficient of \(w(y)\) in \(\mathcal D(X_w)(x)\) is \(\operatorname{Tr}_n(Q_{xy^{-1}}P_{xy^{-1}}^*)\).
Off the identity these coefficients are negative squared norms, and \(P^2=P\) gives their opposite sum at the identity.
This verifies the use of C1893 (1) even for the general group in (12), since the coefficient computation itself uses no torsion hypothesis.
Orthogonality of the adjoint range to the kernel proves (13) for any solution of \(Kw=f\).

For a torsion-free group and nonintegral nullity, \(A^*A\) has full kernel projection \(P\) with \(\mathrm t(P)-\lfloor\mathrm t(P)\rfloor>0\), and \(\mathrm t(P)+\mathrm t(Q)=n\).
C1895 (1) therefore supplies every inverse moment, and each generator selected in its subgroup argument has nonzero \(P_g\).
Hence \(H\) contains a subgroup which is not virtually nilpotent, ruling out finite index for any cyclic subgroup in \(H\).
The spectral partial sums in (14) are dominated by the inverse multiplier in \(L^2(\tau)\).
Pointwise nonnegativity and the generating support give positivity precisely on \(H\) and infinite total mass by monotone summation.
The bound on \(u^m(1-u/(2\kappa))^j\) uses the inverse moment of order \(2m\) for the vector norm.
Interpolation with unit \(\ell^1\) mass then gives a summable series in every \(\ell^p\) with \(1<p<2\) by taking \(m\) sufficiently large.
Together with \(\ell^2\subseteq\ell^p\) for \(p\ge2\), this gives \(b(\rho_u)h\in\ell^p\) for every \(p>1\), hence the claimed Schatten membership by (7).

On each left coset \(x\langle u\rangle\) in \(H\) the restriction of \(h\) is nonzero and the right shift is bilateral.
The zero set of the Laurent polynomial on the circle has measure zero, so \(b(\rho_u)h\) is nonzero on infinitely many cosets.
This proves (15) by (5), and right translation gives the asserted independence and point differences.
The condition \(b(1)=0\) gives (10), while the tail past any fixed finite rank is strictly positive by (15).
This verifies (16) without presuming that unconstrained approximants retain the diagonal.

At a smallest matrix of size at least two, (9) at \(p=2,r=0\) and (12) supply the gap.
For real \(h\), monotone truncation contracts each difference with its sign preserved, giving the mixed form bound by \(\langle Kh,\min(h,a)\rangle\le a\).
Thus the count for \(X_h\) is at most \(n/(\gamma a)\), and bounded multiplication gives weak trace class for \(Y_h\) too.
Equation (9) at \(p=1,r=0\) excludes trace class for both.
For the row on \(F_2\), \(AA^*=3I\) gives trace two for the kernel, and \(A'P=0\) equates each scalar weight to their average.
Contracting the matching gives the free tree with distinct remaining edges, so a cycle would give a nonempty closed trail in a tree.
The forest count supplies the needed expansion independently of minimality, and the gap supplies the inverse moments.
The pair \(e,a\) occurs for \(x=a\), verifying the example.

### Scope of the dependencies

I checked the selected statements and arguments at their uses and verified the independent coverage in [R278](Yin_R_A0278_v1.md#direct-construction-and-exact-constructed-rank-bounds), [R849](Yin_R_A0849_v1.md#finding), [R867](Yin_R_A0867_v1.md#finding), [R1857](Yin_R_A1857_v1.md#finding), [R1859](Yin_R_A1859_v1.md#finding) and [R1308](Yin_R_A1308_v1.md#finding).
I use the previously reviewed inverse moment theorem at its stated scope without a fresh audit of its external source proofs.
C157 v2 specifies scalar tensor factors and C1353 treats geometric sums on a cyclic orbit.
Neither comparison identifies a lift of a prescribed diagonal with a prescribed tensor.
The [trace-class example](../../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary) in L168 makes no such identification, and its [subprojection example](../../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) illustrates why homogeneous annihilation alone cannot give \(C^\dagger C=I-P\).
This review establishes the claimed rank separation and leaves the general A0001 question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1899_v1.md#decision-initial) | Fixed initial selection dated 2026-12-26T03:41 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1899_v1.md#statement) | All three assertions, hypotheses, rank notions, exponents, uniformity in the data and rank, and the free group example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1899_v1.md#argument) | Whole argument (1)–(16), including weak trace class, the integer-nullity example and the scope of the finite tensor test. |
| [Finding](#finding) | [C157 v2](../../claims/Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Relative inverse and the scalar cross-corner identity compared with (3), including the limitation of the coordinate sum. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Minimal size, defect in the open unit interval and disjointness from single-column images in (8). |
| [Finding](#finding) | [C910](../../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion for every nonzero annihilating row in (9) and the graph with three labels. |
| [Finding](#finding) | [C1893](../../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Fourier coefficient and complementary projection formula (1) applied in (12). |
| [Finding](#finding) | [C1895](../../claims/Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | Full kernel of the Gram matrix, inverse moments of all positive orders and subgroup generated by nonzero Fourier labels. |
| [Finding](#finding) | [C1353](../../claims/Yin_C_A1353_v1.md#decision-reviewed-weighted-arrays) | Infinite ordinary rank of geometric sums on one cyclic orbit as a comparison only. |
