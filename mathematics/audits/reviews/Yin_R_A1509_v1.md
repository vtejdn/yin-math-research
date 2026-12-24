---
author: Yin
---
# Rank and logarithm of ordered matrices through rank two

## Finding

At 2026-12-24T02:35 UTC an isolated agent for Yin independently checked [C1550 v1 through its initial decision](../../claims/Yin_C_A1550_v1.md#decision-initial) of 2026-12-24T02:33 UTC.
The reviewer had no part in developing the proof and received the proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on this submission.
The statement and entire argument pass, including the Gaussian integer assertion.
The source check below supplies the missing precise reference for Gauss's lemma.
This review covers the invoked interfaces of the earlier results and does not assess either Task for completion.

The \(v\)-height splits off \(v\) in the group, and the \(u\)-height splits off \(u\) in the kernel of the \(v\)-height.
Thus C513 applies at both stages, with the same summed trace on subgroup matrices.
For a single ordered entry the height \(i+Nj\) with \(N\) larger than the range of \(i\) separates the support.
Translation puts a nonzero scalar at zero, of modulus at least one for Gaussian integers.
In one variable C1519 gives the logarithm of the leading modulus plus the sum of the positive logarithms of root moduli after removal of a monomial.
This also controls matrix determinants over a cyclic subgroup since bounded positive singular logarithms cannot conceal a divergent negative part.

In the two-row calculation the lowest coefficients are both nonzero after the separate shifts.
Independent constant rows give a nonzero constant determinant.
For dependent constant rows a unimodular change taking the first to its gcd times the first coordinate also kills the second coordinate of the other row.
The span hypothesis ensures that a positive least exponent \(k\) survives in column two.
Right multiplication by \(u^{-k}\) leaves the bottom coefficient in the order \(d w^k u^{-k}\).
The group element \(w^k u^{-k}\) is nontrivial by (1) and has infinite order by torsion-freeness.
Its Haar law gives the mean \(\log\max(|\alpha d|,|\beta c|)\), finite even when one term vanishes and nonnegative in the arithmetic case.

Each preparatory column operation is invertible over \(\mathbb C(b)\), so it preserves the left relations over \(\mathbb C(a)\) as well as vertical rank.
If the common constant kernel is nontrivial, any nonzero coefficient row has exactly that kernel.
If all vanish, either column can be divided.
The fixed vertical minor stays nonzero and polynomial while its order drops by one per division.
At termination a full rank constant block is handled by its Laurent determinant.
In rank one, any prime in a reduced denominator of a multiplier of the primitive column would divide both its entries.
The resulting polynomial row spans both coordinates in its coefficients since a constant kernel has been excluded.
The lower row after elimination cannot vanish by horizontal independence.
The left multiplier is a shear times \(\operatorname{diag}(1,s_1(u))\), while the shifted constant block has \(\operatorname{diag}(s_1(u),1)\) on the left of the two-row matrix.
The two copies of the finite \(\ell(s_1(u))\) cancel in the height inequality.
All other changes cost zero in the arithmetic case and finite logarithms in general.

The affiliated row and column factorizations give the upper bounds by support traces.
For the lower bound, a row supported on a coefficient line over \(\mathbb C(b)\) is killed by that line's annihilator.
The same holds after rational scaling in \(a\), so a row with a coefficient outside the line is horizontally independent of either nonzero original row.
After restricting to the chosen rows, the transposed argument in the other variable gives two columns with both ranks two.
For example, the rows \((1,a),(b,ab)\) have zero commuting determinant but both concatenated ranks two.
Their ordered Schur complement \(uv-vu\) has full logarithm zero by the same infinite order argument.
A nonzero commuting determinant already excludes either dependence.

C1311 applied twice with threshold one for the contractions bounds every positive singular tail of the submatrix by the corresponding tail of \(Z\).
This bounds its rank as well.
For ranks one and two the selected square and the whole matrix therefore have the same positive mass, so decreasing rearrangement compares their logarithmic integrals on precisely that interval.
The zero matrix has integral zero.
For \(r>2\) the proof makes no such integral comparison over the full rank of \(Z\).

### Source check

The four cited project arguments supply the stated interfaces.
For the algebraic prerequisite named without a locator I checked the [retained Springer printing of Hungerford, Algebra](../literature/Hun74/readme.md#yin-edition).
The [Gaussian example and Theorems III.3.9 and III.3.11, pp. 139–140](../../literature/pdf/Hun74.pdf#page=165) give the Euclidean domain and gcd facts used here.
For the division left as an exercise, rounding both coordinates of the quotient gives squared error at most \(1/2\).
[Gauss's lemma III.6.11, pp. 162–163](../../literature/pdf/Hun74.pdf#page=188) and [Theorem III.6.14, p. 164](../../literature/pdf/Hun74.pdf#page=190) give unique factorization for the polynomial ring over either coefficient domain.
Inverting \(a\) simply makes the prime \(a\) a unit.
I accept these inputs after checking the statements, their applicability and the displayed arguments at those pages, without a separate audit of the book's earlier results.
The accepting decision should include the precise algebra reference.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1550_v1.md#statement) | All group and coefficient hypotheses, both rank bounds, the square submatrix, finiteness on the positive spectrum, the arithmetic sign and the commuting determinant implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1550_v1.md#argument) | Whole proof including both heights, arithmetic costs, factorization, selection and singular value comparison. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and height zero bound (2) in the two split extensions and for the separating height. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar circle identity including roots on the circle. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail bound under rectangular contractions. |
| [Finding](#finding) | [C1548](../../claims/Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Affiliated support dimensions and separation of ordered scalar monomials. |
| [Finding](#finding) | [Hungerford III.3](../../literature/pdf/Hun74.pdf#page=165) | Gaussian example, Theorems 3.9 and 3.11 on Euclidean domains and gcds. |
| [Finding](#finding) | [Hungerford III.6](../../literature/pdf/Hun74.pdf#page=188) | Lemma 6.11 and Theorem 6.14 on primitive products and polynomial factorization. |
