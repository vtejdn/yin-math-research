---
author: Yin
---

# Small intervals for inverse Wigner blocks

## Finding

At 2026-12-15T12:22 UTC an independent agent for Yin verified the full [candidate argument](../../claims/Yin_C_F0396_v1.md#proof) for the [stated conditional bound](../../claims/Yin_C_F0396_v1.md#statement).
The reviewer had no role in proof development and received the candidate and its mathematical inputs in isolation, without prior findings on this argument or development discussion.
The inspection includes the deterministic changes of \(o(m)\) output sites, the finite-rank cycle calculation and the clarification excluding identically zero diagonals from tensor separation.
The mathematical conclusion holds with the three old-sample hypotheses and an independent source space of bounded dimension.
The review takes the [frequency estimate](../../claims/Yin_C_F0395_v1.md#statement) as an input and checks its application only.
It gives no estimate for the probability of the three hypotheses themselves.

### The exact system and the two size estimates

For an equivalent symbol the inverse becomes \(S F^{-1}T^{-1}\), which preserves the span in question since the input channels can vary independently in \(\mathcal U\).
Taking one copy for each observed coordinate therefore suffices.
For an axial pair, \(F_+-F_-=2\delta K_F\) cancels the cross term on \((y_++y_-,\delta y_-)\).
This leaves both input blocks in \(\mathbb C^q\otimes\mathcal U\) and keeps the observation fixed as \(N\) varies.
Both the diagonal shift and the enlarged source are jointly independent of the strict uppers.
Within one edge all real coordinates retain their joint law.

On a noise-kernel line the combined image would have dimension at most one, contrary to strict expansion for \(q>1\).
Duality gives spanning noise ranges, and the active coefficient suffices for \(q=1\).
Each orientation therefore gives positive definite squared coefficient sums on the enlarged channel space, since its action is block diagonal with nonzero phases on the active coordinates.
For a fixed sparse unit input the external rows use disjoint edges.
After symmetrization the retained coefficient weight is bounded above and has a positive lower bound in expectation, so it exceeds a positive constant with fixed positive probability.
Given the retention indicators with this much retained weight and the discarded values, the remaining sum is symmetric.
At the fixed cutoff, scaling by \(\sqrt m\) gives a second moment bounded below and a fourth moment bounded above.
For any shift \(a\), at least one of \(\|a+v\|,\|a-v\|\) is at least \(\|v\|\).
This verifies the lower tail for each row without a fourth moment of the original law.
The exponential estimate on the number of good rows absorbs the sparse net of mesh proportional to \(\alpha\).
Deleting the exceptional rows and the support of the source costs at most \(2\alpha m\) rows, and the remaining norm bound extends the exclusion from the net to a fixed neighborhood.
Thus all unit solutions meet the spread test with one \(\gamma>0\).

Each diagonal inverse differs from an operator of norm \(O(m^\rho)\) by rank \(O(\eta m/\log m)\).
The same decomposition holds for \(K_F\) outside an exponentially small event since each diagonal tail probability is \(O(m^{-2\rho})\).
Rank subadditivity in the three-factor product for the upper right inverse block gives the same rank order with norm \(O(m^{3\rho})\).
For \(\rho=\epsilon/5\) this is eventually below \(1/(2m^{-\epsilon})\), so decreasing \(\eta\) pays for all copies in the low singular count.

### Testing the limiting inverse

The finite free logarithm of each strict or nonconstant scalar denominator excludes a kernel, and the triangular inverse exists in the affiliated algebra.
Permuting periodic labels and summing the corresponding left projections removes \(e\).
In the axial model the same operation on equal slow intervals removes \(p\) on the right, preserving the joint diagonal law.

The maximality calculation works for every finite semicircular family used in the argument.
For commutant operators \(A,B\), taking the ordinary trace of \(\sum_j[AT_jB,s_j]r_k\) gives \(\operatorname{Tr}(AT_kB p_\Omega)=0\), since only the empty word contributes to \([s_j,r_k]\).
The translates \(B\Omega,A^*\Omega\) are dense by right semicircular words.
Thus every \(T_k\) vanishes and tracial conjugation also gives the right-action convention of the source criterion.
The resulting faithful free-field evaluation allows one to test a zero scalar expression by bordering its linear denominators.
At a regular substitution of size \(n\) the factorization of a border of size \(r+1\) through \(r\) bounds its rank by \(rn\), already attained by the denominator block.
The Schur complement vanishes, including at nilpotent word shifts over any common regular base.

At that base the derivative generators act irreducibly by strict expansion on the span of the slices of a minimal invariant subspace.
The matrix-unit equations for a similarity kill the off-diagonal blocks of both intertwiners by the spanning ranges and trivial kernels, then identify all diagonal blocks on each side.
Thus inequivalent symbols yield distinct simple quotients.
Words containing a common active color generate a two-sided ideal with nonzero projection on each summand, hence the full direct sum.
Tracing the series coefficient over the base as well as the channels pairs each arbitrary summand with \(F(T)^{-1}(B_{Fj}Z_F\otimes I_b)\).
Nondegeneracy of that trace pairing and the joint kernel condition force \(Z_F=0\).

In the axial case the common injective multipliers make the outside factors bounded.
Conditional expectation isolates the pure term, and the centered independent diagonal variables give a sum of squared tensor norms with positive variance weights after omitting the zero variables.
Undoing the multipliers preserves algebraic tensor identities by injectivity on each leg.
The tensor coefficient of a positive-variance diagonal \(H_h\) is \(-2\) times the sum of the free difference quotients for the paired second states.
Each derivative term marks one occurrence of an \(h\)-increment.
The marked letter with its two indices and its position determines the original word, so the ideal argument applies to the second states as well.

In the ordered model, contractions within either tuple integrate out a vertex with unit squared length.
Consequently the scalar multiplier of each path tensor depends only on the membership bits, a closed finite-dimensional condition for a fixed word.
At an \(h\)-edge internal to \(p\), a planar pair has noncollinear vectors.
For an oblique line, reversing just that comparison changes the tensor ratio by \(e^{\pm4i\theta_h}\ne1\), with both orientations possible on sets of positive measure for those bits.
Either case forces the common bounded-transform vector to vanish on those paths.
Exchanging the creation direction there with the fresh direction fixes this vector and the vacuum, and sends \(s_h\) to \(s_h+p(u-s_h)p\).
Faithfulness on the generated tracial algebra gives equality of the bounded transforms and hence of the affiliated expressions.

In the model with \(p=E_{11}\), opposite entries contract with weight \(1/b_0\) and off-diagonal entries in the same orientation have zero contraction.
Noncrossing recursion therefore gives the required normalized trace covariance with the scalar matrix algebra.
The real-coordinate generators can be changed invertibly over \(\mathbb C\) to the full list of entries.
Testing with word shifts only in the first diagonal block and keeping \(u\) at the base removes exactly the \(h\)-increments on the replaced side.
Every coefficient containing \(h\) on the other side vanishes.
Applying this separately to each family proves the required nonvanishing even with the right restriction.

### Finite samples and fresh draws

For fixed reciprocal \(t\), continuity in measure and compactness give uniform positive singular mass above a positive threshold.
For bounded truncations the leading doubled trees give the ordered covariances and the joint vertex labels since \(m/N\to1\).
At fixed height the dilation resolvent estimate transfers the comparison through truncation in normalized mean square.
Polynomial approximation for bounded laws is legitimate because moments of arbitrarily high fixed order bound the squared error outside any interval strictly containing the limiting support.
One row group changes the dilation and its resolvents by bounded rank, yielding exponential concentration of each fixed bounded-variation test.
Choose the low window first, then the regularization height.
Below the window only a small rank is lost, and above it the error is at most \(u^2/\lambda_0^3\) before fixed channel contractions.
A fixed net suffices at that height, and changing \(o(m)\) output sites affects only \(o(m)\) rows after padding.
This supplies \(b(t)>0\) before choosing the frequency parameters, with only finitely many such tests needed.

Write \(Y\) for the normalized state matrix and \(Q\) for the matrix of independent difference columns.
With fixed positive probability \(s_{\min}(Q)\) is bounded below by a positive constant and \(\|Q\|\) is bounded above.
Since \(\|YQ\|_{\rm HS}\ge s_{\min}(Q)\|Y\|_{\rm HS}=s_{\min}(Q)\), some column \(Yd_b\) has norm bounded above and away from zero.
Its normalization gives a unit solution with frequency \(|t|\|Yd_b\|/(2\pi)\) in \([m^{3/8},m^{P+4}]\) throughout the specified Fourier range.
The observation is real, so the lattice distance gives the sine-square bound.
Summing over the columns before averaging gives the lower bound for a single difference and exponential decay in \(\log^2m\) for the product characteristic function.
The squared sinc majorant costs \(O(m^{-P-3/2})\) in the central range and a superpolynomially small remainder.
Since \(\|Z/R\|_{\rm HS}\le\|c\|\), the requested normalized radius is covered for all nonzero choices simultaneously.
The difference law has twice the covariance, so the same argument applies to it.

### Source scope

The recorded MSY23 Theorems 3.1 and 5.6 and GGOW20 Theorems 1.4 and 1.17 with Remark 1.19 cover the stated injectivity, field and rank uses.
The source units were checked for applicability at these interfaces without repeating their original proof audits.
The other inputs below supply the fixed laws and the indicated project arguments.
No unresolved source dependency was found within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Bound](../../claims/Yin_C_F0396_v1.md#statement) | All hypotheses, output changes, simultaneous coefficients and fresh difference law. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0396_v1.md#proof) | Whole proof, including the exact four inverse operations and paired system. |
| [Finding](#finding) | [Spread and counts](../../claims/Yin_C_F0396_v1.md#spread) | Sparse net, second moments and low singular count at twice the cutoff. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0396_v1.md#visibility) | Label removal, maximality, common base, word separation and substitutions. |
| [Finding](#finding) | [Axial case](../../claims/Yin_C_F0396_v1.md#axes) | Pure and positive-variance diagonal terms, marked derivative and second states. |
| [Finding](#finding) | [Ordered case](../../claims/Yin_C_F0396_v1.md#ordered) | Bit patterns, local interchange, matrix amplification and restricted columns. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_F0396_v1.md#finite) | Uniform singular margins, height and rank estimates, deterministic output changes. |
| [Finding](#finding) | [Fourier estimate](../../claims/Yin_C_F0396_v1.md#fourier) | Basis event, frequency range, averaging, smoothing and rescaling. |
| [Finding](#finding) | [Frequency input](../../claims/Yin_C_F0395_v1.md#statement) | Both singular tests, independence, spread and uniform lattice conclusion as stated. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v16.md#statement) | Joint independence, centering, variances and normalization. |
| [Finding](#finding) | [Free determinant](../../claims/Yin_C_F0385_v15.md#statement) | Finite free logarithm with no shrunk subspace. |
| [Finding](#finding) | [Free blocks](../../claims/Yin_C_F0385_v15.md#argument) | Strict blocks and active scalars have zero kernel in the free limit. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0385_v12.md#low) | Noise kernels and ranges in both orientations. |
| [Finding](#finding) | [Matrix base](../../claims/Yin_C_F0385_v12.md#blowup) | Regular Hermitian substitutions and full derivative algebras. |
| [Finding](#finding) | [Word spans](../../claims/Yin_C_F0385_v14.md#matrix-base) | Distinct simple quotients and their nonempty words. |
| [Finding](#finding) | [Intertwiners](../../claims/Yin_C_F0385_v14.md#forms) | Matrix-unit descent to channel equivalence. |
| [Finding](#finding) | [Ordered fields](../../claims/Yin_C_F0385_v5.md#argument) | Path representation, conjugate phases, labels and doubled trees. |
| [Finding](#finding) | [Raw diagonal](../../claims/Yin_C_F0385_v13.md#tensor) | Orthogonality of the nonzero diagonal contributions. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0385_v13.md#ideal) | Marking a distinguished increment at the matrix base. |
| [Finding](#finding) | [Diagonal comparison](../../claims/Yin_C_F0385_v13.md#finite) | Fixed-height comparison with unscaled diagonals. |
| [Finding](#finding) | [Two legs](../../claims/Yin_C_F0362_v22.md#tensor) | Injective multipliers and recovery of finite tensors. |
| [Finding](#finding) | [Row groups](../../claims/Yin_C_F0186_v4.md#row-concentration) | Bounded differences with fixed rank cost per group. |
| [Finding](#finding) | [Whole-vector law](../../claims/Yin_C_F0363_v5.md#fourier) | Symmetrization and spanning difference directions. |
| [Finding](#finding) | [Full linear matrices](../literature/MSY23/Yin_U002.md#msy23-u002) | Theorem 3.1 at maximal semicircular tuples. |
| [Finding](#finding) | [Affiliated realization](../literature/MSY23/Yin_U004.md#msy23-u004) | Finite trace and Theorem 5.6 for faithful rational evaluation. |
| [Finding](#finding) | [Inner rank](../literature/GGOW20/Yin_U001.md#ggow20-u001) | Regular substitutions and polynomial factorization of singular affine borders. |
