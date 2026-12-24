---
author: Yin
---
# Common small subspaces of sparse systems and coset windows

## Finding

At 2026-12-24T10:17 UTC I completed an independent mathematical inspection for Yin of [C1628 v1 through its initial decision](../../claims/Yin_C_A1628_v1.md#decision-initial), dated 2026-12-24T10:12 UTC.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed proposal, then checked its mathematical inputs at the uses below and consulted neutral references for the elementary polynomial estimates.
I saw no development dialogue, defense or earlier review of this submission.

**The proof establishes (1)–(4) with the stated hypotheses, the scalar equivalence and the converse.**
One notation slip in the optional rate argument is identified below.
The inspection covers the whole proposed deduction with the cited project results at their invoked scopes.
It leaves the scalar hypotheses themselves and the larger determinant questions open.

### Construction and spectral mass

At one stage of C1222 the gate equations have unit triangular pivots and the retained pivot output has Schur block \(B_0\ge I\).
Inverting the gate block takes a power sum through the depth in C1620 (7).
Bounded row sums give exponential cost in that depth, and the conversion to a Hilbert space norm costs at most a polynomial in \(P\).
Eliminating the gates, solving for the pivot inputs and restoring the gates uses only a fixed number of these bounds.
On zero retained data the missing output is \(H x\), with least singular value at least \((2-\sqrt3)/Q\) and norm at most \(\exp(-\ell+O(P^{1-\epsilon}))\).
This gives the claimed full and retained inverse bounds before adjoining the copies.
The countable code of C1222 already covers the individual circuit labels, so taking the finitely presented embedding does not require adding word gates.
The two affine factors preserve torsion-freeness and supply commuting translations with the required logarithmic lengths by binary expansion.

The new rational steps have invertible pivots \(2-w\) and unitary quotients, while \(p_i\) is bounded below by \(6-2-1=3\) and invertible by the geometric series.
The first copy adds only one use of each original input.
An intermediate rational variable costs at most six in its column, and the final pivot row costs at most ten.
The new triangular system has size increment \(O(nP^{0.98})\), depth \(O(D)\) and uniformly bounded pivot logarithms, so the determinant and inverse estimates survive the extension.
Padding contributes zero logarithm and has inverse norm one.

In (6) the \(j=0\) rows alone give \(F_0^*F_0\ge I\), and the other rows have a summable geometric square bound.
Scaling by \(2^{1-D}\) absorbs the initial solution cost and the polynomial number of intermediate copies.
For (7) the difference has zero outer input and retained data bounded by the residual, giving error \(o(1)\) relative to the original vector.
Thus extraction into the \(n\) outer coordinates is bounded below as well as above on the small space.
The graph gives the reverse dimension inequality even at the smaller threshold \(\exp(-\ell+O(P^{1-\epsilon}))\).
This proves the exact count and accounts for at least \(n\ell-O(nP^{1-\epsilon})\) of the negative logarithm there.
The total positive part is at most \(M_0\log 10\), giving both assertions of (8).

### Cyclic correlations

The four residue sums are as stated and the coefficient recursion costs at most \(4/5\) per factor.
The truncation error is \(O(q2^{-3q})\) in absolute sum, so replacing at most four factors in a trace costs \(O(1/R)\).
The polynomial grid test includes every exponent collision and every three-point determinant, since each difference has coefficients of magnitude below \(K_0\) and the two pairs involve at most four indices.
The test count is polynomial even allowing all coefficients in the indicated range, since the number of monomials per test is bounded.

For three matches, take two differences from the same match.
Raising the two conjugacy identities to the opposite second exponents forces the cross products of the differences to agree.
This uses only infinite order.
The grid choice lifts this numeric identity to an identity of linear forms multiplied in pairs.
With independent initial forms, divisibility by the first forces every subsequent first difference into its span.
With proportional forms, both subsequent differences have support in the common index, of which there is at most one since equality of the index sets would force an excluded pairing.
Thus one coefficient coordinate is injective on the matched first pairs.
Their squared mass is at most \(R^{-2}\) by the maximum coefficient in the other coordinate, and the second pairs have squared mass at most one.
If one pair collapses there is at most one match, and both cannot collapse.
These checks give (5) for arbitrary intervening translations.

### Scalar exceptions and comparison

Right multiplication by \(p_i\) preserves the summands of the group ring on left cosets of \(\langle c\rangle\).
Within a nonempty surviving subset of one original entry, the ratios to a base label are conjugated by the input representative and then by the right entry multiplier.
The left factors cancel, and all coefficients retain a common sign change.
Distinct labels remain distinct, so a subset with two or more labels on one such coset generates an infinite cyclic ratio group already in \(G\).
For a fixed generator every occurrence on one such coset scales its exponent list by a single nonzero integer, possibly negative.
The irreducibility check at two and equality in the triangle inequality give a unique conjugate of modulus \(\rho_i\).
Every conjugate over the field of a nonzero power has this modulus, so separability gives (9) for both signs of the power.
Each positive root therefore permits only one index.
Removing the lowest monomial power and differentiating reduces the term count by one, so Rolle's theorem gives the claimed bound even with gaps in the exponents.
A singleton never vanishes.
Counting subsets before any lifts gives the simultaneous exception bound, independent of \(R\).

The coset bijection and distinct input positions bound both row and column sums by \(L\).
In the dyadic truncation the retained coefficient norm is at least \(2^{-t}\), and the omitted norm is less than half this amount.
Thus one can use \(2^{-Lq_0-1}\) uniformly, with at most \(3L\) labels.
The alternating tensor comparison bounds \(\tau(E)^k\) by the indicated small spectral mass of \(W\), including at zero.
Taking the weaker exponent \(1/(3L)\) is valid since the mass is at most one.
Compression against \(Q_{ii}\) loses at most the trace of the small projection, without commutativity, which proves (11).

In the squared error expansion the adjoint pair \((d,e)\) contributes \(f_e^*T_e^*T_d f_d\).
Cycling yields precisely (5).
The weights have bounded row and column sums since each \(y\) column is used once and the scalar absolute sums total at most \(19\) per copy.
Hence the exceptional pair cost is \(O_L(nR)\) before normalization.
For the other pairs the maximum block sum \(O_L(R)\) times the total \(O_L(nR)\) absorbs the correlation factor \(O(1/R)\) to give the same cost.
After dividing by \(R^2\), the trace pairing error is \(O_L(n/\sqrt R)\).
Together with (7) this yields \(O_L(nP^{-1/50})\) in the upper bound for \(\mathrm t(QB)\).
Division by \(u^2=P^{-1/100}\) leaves a power saving more than sufficient for \(\Phi_L\), and \(n\ge P\) absorbs the exceptional indices.
The restricted and stacked singular subspaces both obey the comparison with \(X\).
Above logarithmic depth \(P^{0.97}\) both satisfy the common smallness test until the inverse bound cuts off the integral.
Below that depth (8) bounds the contribution uniformly even for arbitrary identity padding.

### Scalar hypotheses, effective choice and converse

Strong Atiyah integrality forces a nonzero scalar to have rank one.
Injectivity of all the integral alternating sums under \(\mathsf I\) in turn forces every complex scalar with distinct support and nonzero coefficient vector to have zero kernel by the tensor argument at zero.
In the search, stabilizing all finite word equalities gives a congruence with distinct marked elements and torsion-free quotient.
For genuine tuples the trace powers decrease to the kernel trace, so failure of uniformity would give a limiting tuple violating injectivity.
For the resulting fixed exponent, failure of finite certification would preserve the contrary weak inequality in the limit because the trace is a fixed rational polynomial in finite equality tests.
No monotonicity on incomplete relations is needed.
The binomial bound then gives the computable modulus, and the capped search is finite since \(P^{-1/400}\) is dyadic here.
Eventually \(h\ge L\), so the certificate contributes at most \(h^{-2h/L}\le h^{-2}\) to \(\Phi_L\).
Since \(h\le\log_2 P\), both \(hP^{-\epsilon}\) and \(h^{-1}\) tend to zero while the normalized determinant loss grows on the order of \(h\).

The optional rate paragraph writes \(\Lambda(W)\) although the opening convention defines that symbol only for operators bounded below.
Injectivity alone need not give a spectral gap.
The expression there is unambiguously the negative logarithmic integral on the positive spectrum, bounded by \(\log(k!)-\mathcal P(W)\) since \(W\) is injective and has norm at most \(k!\).
This is a local notation issue only.
The bound gives the claimed rate by division by \(\lvert\log u\rvert\), and multiplication by \(\log\log P\) still gives convergence for fixed \(L\).
In the converse the cyclic cosets give exactly \(w I_M\) without zero columns.
The product projection reduces the stacked Gram and the restriction has negative logarithmic integral \(\eta\Lambda(X)\).
The intersection dimension is \(n\eta\), so the example works already without padding.

### Source scope

The seven direct project inputs below supply the stated interfaces.
I checked those passages without reopening their earlier proof chains.
[C1400](../../claims/Yin_C_A1400_v1.md#small-positive-ranks) illustrates the zero-threshold tensor argument and [C1624](../../claims/Yin_C_A1624_v1.md#approximate-full-restrictions) supplies context for the whole-matrix comparison.
The additional hypothesis uses the uniform version of [A0006 (2)](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) only at the bounded alternating sums.

For attribution, the finite grid estimate in C1628 is the Schwartz–Zippel bound of [Rote, arXiv v1, Corollary Q2, p. 6](../../literature/pdf/Rot23--arxiv-v1.pdf#page=6) on a common integer grid over the rationals.
The primitive factorization and irreducibility checks are the cases over \(\mathbb Z\) of [Hungerford, Algebra, III.6.11 and III.6.13, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) and [III.6.15, pp. 164–165](../../literature/pdf/Hun74.pdf#page=190), with prime \(2\) and constant term \(-6\).
I checked the source statements and their applicability for identification, with the local proofs supplying the mathematics.
I found no unresolved source dependence in this deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1628_v1.md#statement) | All quantifiers, allowed changes, (1)–(4), scalar hypotheses, rates and converse. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1628_v1.md#argument) | Whole proof through (5)–(11), finite certificates, both padding choices and the kernel example, with the notation observation above. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | One-stage sparse system (7)–(9), pivots and countable code in the finitely presented group. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Arithmetic input and width and depth bounds (6)–(7). |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Affine presentation, torsion-freeness and doubling. |
| [Finding](#finding) | [C1416](../../claims/Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Finite windows, retained rows and left coset rule (2). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and unit shear logarithms for the bounded invertible blocks with summed trace. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Dimension inequality (4) including the closed threshold. |
| [Finding](#finding) | [C1602](../../claims/Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) | Alternation, unitary change and tensor norm estimate (4) on the full scalar spectral projection. |
