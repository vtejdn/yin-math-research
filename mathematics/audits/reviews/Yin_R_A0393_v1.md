---
author: Yin
---

# Independent review of Fourier support from determinants on direct powers

## Determinants and center

At 2026-12-13T07:26 UTC I completed the independent review for Yin of the [C451 v1 candidate dated 2026-12-13T07:06 UTC](../../claims/Yin_C_A0451_v1.md#decision-determinants-and-center).
I received the fixed worktree candidate, the research objectives and the review questions in a separate context.
I had no part in developing or repairing the proof and saw no drafts, development discussion, proposer defenses or prior verdict on C451.
I was told that C450 had been reviewed.
I reconstructed the argument and reported my first findings before reading the earlier reviews of the inputs.

The [whole argument](../../claims/Yin_C_A0451_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0451_v1.md#statement), including both coefficient arguments at their respective scopes and the consequence for complete deletion.
I found no unresolved mathematical dependency.
The conclusion on the center leaves the scalar rank undetermined, even for torsion-free sofic groups.
The determinant hypothesis suffices for (1), and the proof gives no converse.

### Singular fibers and the sign of the series

I checked [Lück, arXiv:1901.00827v2, Definitions 14.11 and 14.14, pp. 22–23](../../literature/pdf/Luc22.pdf#page=22) with the [corrected spectral convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
Only the nonnegative spectral parameter is used, and the atom at zero contributes zero to the logarithm.
In particular, the zero operator has logarithmic determinant zero.
The integral for a bounded operator of fixed size has bounded positive part.

Both positive summands of \(Y\) kill every vector in \(\ker Y\), since their two nonnegative quadratic forms sum to zero there.
Their kernel projections \(p\otimes I_n\) and \(I_n\otimes p\) commute and have product \(p\otimes p\).
The unitary \(v=(h,h^{-1})\) commutes with \(Y\), and all its nonzero integral powers have trace zero since \(h\) has infinite order.
Thus the joint trace measure for \(Y,vI_{n^2}\) has mass \(n^2\) and circle marginal \(n^2m_{\mathbb T}\).
The restriction to \(Y=0\) gives the positive measure \(\mu\) bounded by this marginal.
For \(j\ge1\) its moment at \(-j\) is
\[
  \operatorname{tr}_{J^2}\big(v^{-j}(p\otimes p)\big)
   =\operatorname{tr}_J(h^{-j}p)\operatorname{tr}_J(h^jp)
   =\big|\operatorname{tr}_J(h^{-j}p)\big|^2
\]
by the product trace, adjunction and cyclicity.
In particular the square is taken after summing the diagonal entries.

The two block coordinates of \(B_l\) carry the ordinary sum of traces.
For \(t>0\) the two singular values have product \(t^2\).
At \(t=0\) there is one strictly positive singular value \(|1-z|^l\) except on the null set \(z=1\).
Integrating bounded truncations and then increasing the negative parts proves the fiber calculation also for \(\mathcal L(Y)=-\infty\).
For \(1/2\le r<1\), the bounds
\[
               |1-z|/\sqrt 2\ \le |1-rz|\le 2
\]
give an integrable majorant for the absolute logarithm against \(\mu\).
For each \(r<1\) with \(r\ge0\), absolute convergence permits termwise integration.
After changing sign the integrated terms are \(r^j|\operatorname{tr}_J(h^{-j}p)|^2/j\).
Monotone convergence on this series and dominated convergence on the circle prove (4) and finiteness of the series.
When \(\mathcal L(Y)\) is finite the slope in \(l\) is the negative of that series, and otherwise every logarithm on the left is \(-\infty\).
Thus the weaker limit superior assumption already forces (5).
The calculation requires no spectral gap at zero for \(Y\).

### The two coefficient arguments

I checked the [coefficient transfer in C450](../../claims/Yin_C_A0450_v1.md#passing-through-coefficient-fields) with the [independent review R392](Yin_R_A0392_v1.md#trace-pairing).
For \(0\le j\le s\), set \(J=W^{2^j}\) and \(h=g^{[2^j]}\).
The bound is required on \(J^2\), so the last exponent used is \(2^{s+1}\).
Formula (4) uses \((h,h^{-1})\) on \(J^2\) to test \(h\) on \(J\).
Consequently adjacent levels supply exactly the tests at \(h\) and \((h,h)\) required by C450.
Integer denominator clearing starts the induction at \(\mathbb Q\).
At each single adjunction the two kernel terms for the pairing projection vanish on the upper level, and the scalar tests vanish on the lower level.
The error \(2m/N\) tends to zero, leaving the next field test at the lower level.
The available levels at stage \(k\) are \(0\le j\le s-k\).
Adjoining \(i\) and then the real and imaginary parts of the finitely many coefficients respects conjugation stability.
The [right cosets in C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), checked in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), give identical copies of a subgroup operator and read the spectral measure on the identity coset.
Hence the required bounds descend to the powers of each centralizer, without a division-ring hypothesis.

For the other proof fix \(F,t,b\) and the matrix \(A\) in (6)–(7).
The degree \(b\) is finite because the remaining finitely many generators are algebraic over \(\mathbb Q(t)\).
After a single embedding \(\sigma\), each coordinate kernel projection acts on its own tensor factor, so stacking gives the product of those commuting projections.
The trace at \(g_r\) is \(c_\sigma^r\) with no additional rank factor.
In the [restriction of scalars of C159](../../claims/Yin_C_A0159_v1.md#transporting-inner-inverses-between-coefficient-fields) I used only the multiplication matrices checked in [R172 v1](Yin_R_A0172_v1.md#countable-coefficient-test).
At algebraically independent \(w\), the base field isomorphism preserves all nonzero denominators and separability.
Successive simple adjunctions give exactly \(b\) embeddings over \(w\) by counting the distinct roots at each stage.
A rational linear combination of the generators separating the embeddings at \(t\) exists by avoiding finitely many proper linear conditions.
It has degree \(b\), giving the power basis used in the proof.
Evaluation at its distinct conjugates over \(w\) gives the joint diagonalization.
The right change of coordinates restricted to the kernel is a bounded isomorphism onto the other kernel.
Its polar partial isometry intertwines the central diagonal unitary, so cyclicity identifies the two trace pairings.
This proves (8) as a sum over \(b\) embeddings, without division by \(b\) or any compatibility with adjoints.

For fixed positive rational radii the scalar clearing polynomial is nonzero almost everywhere.
Indeed each nonzero polynomial has null zero set on that torus by taking sections in the last variable off the null set of a nonzero coefficient, and there are only countably many rational polynomials.
The resolvents of the cleared matrix have norm at most one, so their fiberwise strong limits give the kernel projection after Fourier transform.
One may restrict to the countable subgroup generated by the supports and \(g\) for this step.
The sum in (8) is therefore measurable and bounded by \(bn^r\), without a measurable numbering of the roots.
Testing \((g_r,v)\) for every \(v\in\mathbb Z^s\) kills all its Fourier coefficients by (5) and (6), since \(g_r\) alone has infinite order.
The characters span a dense subspace of \(L^2(\mathbb T^s)\).
Intersecting the \(b\) full-measure sets leaves all the power sums zero for the same embeddings over each remaining \(w\).
If there are \(c>0\) distinct nonzero values, the first \(c\) sums give a nonsingular Vandermonde system on those values times their positive multiplicities, a contradiction.
For \(s=0\) this includes the identity embedding directly, requiring only \(W^{2r}\) for \(1\le r\le b\).

When \(s>0\), the rational radii can approach the nonzero moduli at \(t\), and each prescribed open neighborhood of its phases meets the good set on the corresponding torus.
For the monic polynomial of the primitive element, evaluation at its original root tends to zero along these tuples.
This value is the product of the differences from the new roots, so a nearest root tends to the given one.
The fixed finite supports and convergence of the power-basis expressions then imply norm convergence of \(\sigma_l A\) to \(A\).
With \(e=\mathbf 1_{(\varepsilon,\infty)}(|A|)\), the bound \(e\le\varepsilon^{-2}A^*A\) gives
\[
 \operatorname{tr}_W(p_l e p_l)
 \le \varepsilon^{-2}\operatorname{tr}_W((Ap_l)^*Ap_l)
 \le n\varepsilon^{-2}\|A-\sigma_l A\|^2 .
\]
The spectral projection for the remaining interval \((0,\varepsilon]\) has trace tending to zero.
Only at this point do equal ranks give \(\|p_l-p\|_2^2=2\operatorname{tr}_W((I-p)p_l)\), and the pairing error is at most \(\sqrt n\|p_l-p\|_2\).
The hypothesis concerns \(A\) alone.
For example \(F=\mathbb Q(t_1)\) with real transcendental \(t_1\) uses just \((W\times\mathbb Z)^2\) in this proof, with the additional rank assumption.

### Sofic groups and source applicability

I checked [Jaikin-Zapirain, GAFA 29, pp. 470–471](../../literature/pdf/JZ19.pdf#page=7) with the [rank conventions](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) and the [coefficient audit](../literature/JZ19/Yin_U001.md#base-change-proof).
Corollary 1.7 applies to a sofic \(W\) and two embeddings of any field \(F\) into \(\mathbb C\), including the inclusion and \(\sigma_l\).
To use the source's row convention, transpose the matrix and invert the group elements in its entries, leaving scalars unchanged.
The linear unitary \(\delta_h\mapsto\delta_{h^{-1}}\) on each component turns left convolutions into these right multiplications and fixes the trace vector.
Thus the conversion commutes with the embeddings.
I accept this rank equality for the alternative proof at statement and application level, reusing the source audit at its stated limits.
The main proof via C450 does not depend on complex rank approximation.
Corollary 1.6 concerns scalar intersection for countable sofic groups and conjugation-stable fields, with a center conclusion in the ICC case.

Every finite marking of a subgroup of a finite product uses finitely generated coordinate groups.
On the product of their permutation sets, each relation fixes a proportion tending to one by the finite union bound.
A nonrelation has a nontrivial projection and hence fixed proportion tending to zero.
Word substitution handles a subgroup marking and large finite tori handle the free abelian factor.
This suffices for arbitrary cardinalities by restriction to the support of each matrix.

For the determinant calculation, permutations may act by inverse right translations to give a left representation.
The lifted matrix has a uniform norm bound by the sum of absolute coefficients.
The word tests give convergence of the moments of \(B_i^*B_i\) with the ordinary trace divided only by the size of the permutation set.
Polynomial approximation and the continuous square root yield weak convergence for singular values with total mass the input width.
The first nonzero coefficient in ascending order in the characteristic polynomial of \(B_i^*B_i\) has absolute value the product of its positive eigenvalues, at least one even for the empty product.
The logarithmic integral for \(|B_i|\) is half the logarithm of this product divided by the set size.
The line interpolating from zero to \(-L\) on \([0,\delta]\) majorizes the truncated function there.
At fixed \(L\) these continuous majorants are uniformly bounded and converge pointwise to the truncation as \(\delta\downarrow0\).
The limiting integral is therefore nonnegative for each \(L\), and monotone convergence of the negative parts proves the claimed bound.

For attribution I followed [C347 v7](../../claims/Yin_C_A0347_v7.md#statement) to Knebusch, arXiv:0804.0530v2, [Definitions 2.3 and 2.5, p. 3](https://arxiv.org/pdf/0804.0530v2#page=3) and [Definition 4.1 and Theorem 4.4, p. 6](https://arxiv.org/pdf/0804.0530v2#page=6).
For \(B^*B\) over the integral group ring the field \(\mathbb Q\) leaves an empty sum in (2.6), and the logarithmic determinant of \(B^*B\) is \(2\mathcal L(B)\).
The proof above uses neither convergence of untruncated logarithms nor the broader algebraic-integer assertion.

### The class average and the rank closure

Fix \(g\) of infinite order with finite class \(C\), put \(W=C_G(g)\), and let \(m=|C|\).
The identification \(\delta_w\mapsto\delta_{uw}\) on the component indexed by \(uW\) realizes the group operator as a matrix over \(W\), preserving kernels by unitary conjugation.
Its diagonal block for a scalar entry \(x\) is \(\mathbb E_W(u^{-1}xu)\).
Consequently for a projection \(P\) and its coset matrix \(\rho(P)\),
\[
 \operatorname{tr}_W(g^{-1}\rho(P))
   =\sum_{x\in C}\operatorname{tr}_G(x^{-1}P)
   =m\,\tau_G(g^{-1}T_G(P)).
\]
Indeed \(uW\mapsto ugu^{-1}\) is bijective, and the class average is central, so pairing against it is unchanged by center expectation.
This uses just the [coset identity in C419](../../claims/Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) checked in [R361](Yin_R_A0361_v1.md#coefficients-of-center-valued-dimensions).
For a group-ring kernel the proof at \(W\) applies to that amplified matrix.
In the alternative argument the rank hypothesis is needed there whenever its field has positive transcendence degree.
Soficity supplies it there as well.

For \(P\) over \(R_G\), the coordinate description in [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) and [R341 v4](Yin_R_A0341_v4.md#from-finite-systems-to-8) realizes \(P U_G^n\) as the image of an affiliated kernel under coordinate selection.
The kernel of that selection consists of the auxiliary solutions with all selected coordinates zero.
The two supports of the restricted map have equal trace on every central cut, giving precisely [C409, (7)](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences), with a zero correction for no auxiliary coordinates.
Hence both terms have the required vanishing.
By [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) and [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema), taking left supports of matrix approximants produces projections over \(R_G\) converging in rank to any projection over \(E_G\).
Indeed the three terms for the difference of the relative inverses each have rank at most that of the initial difference.
A projection difference has norm at most one, so its trace norm is bounded by its rank.
This controls the pairing error against the class average of norm at most one.
On infinite classes square summability forces the central coefficients to vanish.
The remaining support lies in \(\Delta^+(G)\), so subgroup expectation onto \(M_{\Delta^+(G)}\) fixes \(T_G(P)\).
The local finiteness argument below already makes this set a subgroup without a uniform bound.

### Denominators, blocks and deletion

For torsion-free \(G\) only the identity coefficient remains.
I checked the [last implication in C417](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) with [R359](Yin_R_A0359_v1.md#center-valued-comparison-and-the-three-questions) and [C409, (2)–(3)](../../claims/Yin_C_A0409_v1.md#statement) with [R351](Yin_R_A0351_v1.md#nilpotence-index).
At \(H=G\) the quotient is free of rank zero and every character reads the same additive group \(\Lambda(G)\) since the nullities are constant.
Finite \(d(G)\) therefore gives a uniform grid and every character denominator equals \(d(G)\).
Their maximum is the index of nilpotence for scalars in \(R_G\).
Conversely a finite nilpotence bound forces such a grid, so \(d(G)=\infty\) forces \(\iota(R_G)=\infty\).
This uses no filtration hypothesis and counts zero with index one.

For any \(G\), a finite set of torsion elements with finite conjugacy classes generates a group \(J\) whose center has finite index \(k\), by intersecting the centralizers of the generators.
The determinant of left translation on \(\mathbb CJ\) over \(\mathbb C Z(J)\) has finite image on \(J\), being generated by finitely many commuting elements of finite order.
It sends \(z\in Z(J)\) to \(z^k\).
Thus the center is torsion and finitely generated by finite coset rewriting, hence finite, so \(J\) is finite.
For finite \(d(G)\) the averaging projection makes each finite subgroup order divide \(d(G)\).
This bounds every such \(J\), forcing \(\Delta^+(G)\) finite.

By [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) finite denominator gives the trace gap \(1/d(G)\) for nonzero supports in \(R_G\).
It makes this ring rank closed and bounds splitting of its regular module into simple right ideals.
Each central block identity is its own range projection since it commutes with that projection, and it commutes with every group element.
By (1) it belongs to \(\mathbb C\Delta^+(G)\subseteq D_G\).
This gives condition 2 in [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring).
I reuse [R354](Yin_R_A0354_v1.md#from-inequalities-to-actual-inverses) for the implication to condition 1, which recovers supports by Gram inversion on each block and then relative inverses.
This proves (3) also with torsion.
In the torsion-free case only one block survives.
In size \(k\) the equivalent primitive summands have trace \(1/k\) and diagonal reduction over the division ring gives only multiples of \(1/k\) in all matrix sizes.
The coordinate difference and the converse inclusion of all group-ring kernel projections identify this trace group with \(\Lambda(G)\), giving \(k=d(G)\).

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) the direct input is [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected).
Its original finding was a self-review.
I checked the equivalence with the [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The [epimorphism and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) identify the equalizer in \(U_G\otimes_{\mathbb CG}U_G\) with \(R_G\).
Word balancing telescopes into generator differences, and clearing the two outer legs including the same \(u\) gives the required fractions.
Negating the associated finite-rank tuple gives the sign \(sP_e b-aP_e t\).
Conversely the two \(L^2\) tensor legs of each finite-rank map belong to \(U_G\), and balancing and cancellation of the outer units yield the equalizer identity.
Thus for each finite marking and every affiliated \(u\), existential solvability detects \(R_G\).
Failure of deletion implies \(D_G\ne R_G\), and hence by (3) and (2) unbounded scalar nilpotence in the stated torsion-free sofic case.
The converse is not asserted.

### Source completeness and limits

The source evidence suffices for the stated uses.
I checked the [KLS17 lattice](../../literature/pdf/KLS17.pdf#page=3) and [Proposition 4.4, pp. 673–674](../../literature/pdf/KLS17.pdf#page=15) with the [source audit](../literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting).
The lattice uses finite-subgroup projections, giving integers in the torsion-free case, and the quotient argument requires algebraic coefficients, finite-subgroup lifting and its quotient hypotheses.
Neither assertion supplies the determinant identity.
The [phase test](../../claims/Yin_C_A0419_v1.md#finite-conjugacy-classes) and [random partitions](../../claims/Yin_C_A0422_v1.md#kernel-and-center-conclusions) impose additional centralizer hypotheses absent here.
For the warning about torsion-freeness I checked [C434](../../claims/Yin_C_A0434_v1.md#statement) with [R376](Yin_R_A0376_v1.md#rational-determinants).
Taking \(r=1/2\) suffices under its stated external existence input.
Those invertible examples do not test failure of (1).
I did not re-audit the external proofs, the existence construction or any formalization.
I used the earlier findings only for the unchanged inputs identified above.
I assessed neither priority nor completion of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or the other Tasks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Determinants and center](#determinants-and-center) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Determinants and center](#determinants-and-center) | [Statement](../../claims/Yin_C_A0451_v1.md#statement) | All groups under the determinant hypothesis, the sofic case, (1)–(3), the single block and the necessary condition for failure of deletion. |
| [Determinants and center](#determinants-and-center) | [Argument](../../claims/Yin_C_A0451_v1.md#argument) | Whole proof, (4)–(8), both coefficient arguments at their separate scopes, all limits, the class average and the consequences. |
| [Determinants and center](#determinants-and-center) | [Determinant convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Corrected nonnegative parameter and exclusion of the atom at zero in Definitions 14.11 and 14.14. |
| [Determinants and center](#determinants-and-center) | [Central coefficients](../../claims/Yin_C_A0450_v1.md#statement) | Adjacent dyadic tests, a conjugation-stable tower and arbitrary complex coefficients. |
| [Determinants and center](#determinants-and-center) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset copies and trace preservation on every finite power. |
| [Determinants and center](#determinants-and-center) | [Field extension](../../claims/Yin_C_A0159_v1.md#transporting-inner-inverses-between-coefficient-fields) | Multiplication matrices only, with the coefficient of a kernel checked after changing basis. |
| [Determinants and center](#determinants-and-center) | [Sofic approximations](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Finite right permutation sets and the row to column convention. |
| [Determinants and center](#determinants-and-center) | [Embedding invariance](../literature/JZ19/Yin_U001.md#base-change-proof) | Corollary 1.7 for the given matrix, including the application to a centralizer. |
| [Determinants and center](#determinants-and-center) | [Corollaries 1.6 and 1.7](../../literature/pdf/JZ19.pdf#page=8) | Journal p. 471, the comparison with scalar intersection and the actual field hypothesis. |
| [Determinants and center](#determinants-and-center) | [Finite index](../../claims/Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) | Left coset diagonal entries and exact class-size factor. |
| [Determinants and center](#determinants-and-center) | [Central ranks](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Formula (7) for coordinate images. |
| [Determinants and center](#determinants-and-center) | [Denominator and nilpotence](../../claims/Yin_C_A0409_v1.md#statement) | Equations (2)–(3) with both groups equal, including the unbounded case. |
| [Determinants and center](#determinants-and-center) | [Rank closure](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Approximation by projections and closedness at finite denominator. |
| [Determinants and center](#determinants-and-center) | [Constancy](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) | Last implication from constancy alone to the common character group and the index. |
| [Determinants and center](#determinants-and-center) | [Block criterion](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Condition 2 implies condition 1 at finite denominator. |
| [Determinants and center](#determinants-and-center) | [Finite conjugacy subgroup](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Local finiteness of the torsion subgroup and finiteness under a uniform order bound. |
| [Determinants and center](#determinants-and-center) | [Rank groups](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8), projection traces, semisimplicity and the single block size. |
| [Determinants and center](#determinants-and-center) | [Sofic determinant bound](../../claims/Yin_C_A0347_v7.md#statement) | Attribution and scope of the integral bound, with a direct proof in C451. |
| [Determinants and center](#determinants-and-center) | [Center-valued Atiyah](../literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) | Lattice and quotient hypotheses for comparison only. |
| [Determinants and center](#determinants-and-center) | [Scope of determinant assumptions](../../claims/Yin_C_A0434_v1.md#statement) | Subunit determinant under the stated external existence input, for scope only. |
| [Determinants and center](#determinants-and-center) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure by existential finite-rank witnesses for every affiliated input. |
| [Determinants and center](#determinants-and-center) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Necessary condition for failure of complete deletion under the stated marking and group hypotheses. |
