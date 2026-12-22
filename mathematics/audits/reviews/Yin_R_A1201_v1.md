---
author: Yin
---
# Independent review of multiplicative matrix ranks and non-Archimedean seminorms

## Finding

At 2026-12-22T07:26 UTC I found that the [argument of C1250 v1](../../claims/Yin_C_A1250_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1250_v1.md#statement) at Git blob `d0bd4324d0d547a90c6f86daed35216b83405557`.
The classification concerns seminorms bounded by one on the whole ring.
It gives no classification of points taking larger values and no Task completion verdict.

I reviewed the proof for Yin as a separate agent in an isolated context, without participating in its development.
I formed my initial findings from the fixed statement and argument, the specified calibration question and the mathematical inputs before consulting the assessments and prior review findings.

### Exact recognition and uniqueness

I checked [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) at Definitions 1–3 and the exact parts of items 1, 3 and 5.
At \(e=0\) the splitting identities give the two differences in (14), and coupling on a square matrix with a single off-diagonal block identifies the two underlying ranks on every rectangle.
The [marked block elimination](../../claims/Yin_C_A1068_v1.md#exact-observation) allows arbitrary rectangular mark substitutions, hence also the central ones.
The [unmarked comparison](../../claims/Yin_C_A1059_v1.md#exact-constraints) and its opposite-ring transpose give exactly the [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures).
I checked the corresponding coverage in [R1137 v2](Yin_R_A1137_v2.md#finding) and its [unchanged exact argument](Yin_R_A1137_v1.md#exact-bilateral-recognition-over-arbitrary-unital-rings).
In particular \(V_{\mathrm L}(M,I_p)=p-r(M)\) for \(p\) rows, so full bilateral comparison forces equality, while empty-fitting comparison retains the rank order.
The duplicate row and column contradictions at \(e=1\) use only exact comparisons, which both pairs of preorders contain.
For the zero ring normalization excludes both ranks and seminorms.

Commutativity reduces the entries of a tensor power of a two-entry row or column to at most \(k+1\) monomials.
Removing repetitions preserves rank in both directions, so the factor \(k+1\) disappears on taking roots, including when both scalar ranks vanish.
The sum factors through the row, and scalar matrices in (1) give the full scalar action on matrices.

Conversely, in (5) the column operation leaves diagonal blocks \(P\) and \(\binom{-QH}{PH}\), whereas the row operation gives rank \(r\binom{P}{Q}+r(PH)\).
With \(\operatorname{diag}(P,I)\) and \(H=\binom{I}{Q_1}\) the increment on the right is exactly that for adding \(Q_2\) to \(P\).
This justifies adjoining all the entries controlled by (4), separately in each orientation.
The stack of \(L\) and \(aI_m\) has the rank of each block, so (5) applies with either block first and gives equality of the two product ranks after multiplication by \(M\).
The upper row of \(LM\) has rank \(r(a)^2\) by scalar action, making the row bound equal to the triangular bound.
Thus (6) reduces both dimensions using only division by a positive real number.
The zero maximum and empty cases terminate the recursion even over rings with zero divisors.

### Construction, comparisons and topology

The zero set of \(x\) is a proper prime ideal and changing an entry by an element of this ideal preserves its value by the two ultrametric inequalities.
The quotient and fraction field construction therefore gives an absolute value, with the whole image of \(A\) in \(O\) and units of value one.
The expansion by intermediate subsets proves (7) in any characteristic.
Each nonzero pivot of largest absolute value divides the remaining entries in \(O\), and after clearing its row and column the absolute values in the smaller block are bounded by that of the pivot.
The successive products recover the minor maxima, so the list in (3) consists of the diagonal absolute values padded by zeros.
Block sums and tensor products preserve the invertible changes of coordinates, giving the required sum and product formulas.

For \(0<t\le1\) the maximum in (8) takes exactly the positive terms \(\log(s_j/t)\), with ties contributing zero.
Each term has finite integral \(s_j\) on \((0,s_j)\).
Thus (7) bounds products, while the union of two minor selections in a block triangular rectangle gives the sum of the two maxima as a lower bound before integration.
The same monotonicity transfers scalar order to all matrices, and restriction reflects it.
When \(d_{j-1}=0\), also \(d_j=0\), so \(s_j\le d_j^{1/j}\) gives continuity there.
Finite sums and differences suffice for both pointwise topologies.

The powered row identities give (9) with coefficients of absolute value at most one, also when the list on the right is empty.
After diagonalizing \(D\), coordinate vectors force divisibility in every pivot column and zero in every unpaired column of the transformed \(C\).
This yields the asserted factorization over \(O\), and transposition gives the other one.
Commutativity preserves central substitutions, so both valuation comparisons pull back to \(A\).
The monomial \(uv\) verifies strict enlargement over \(k[u,v]\) since its square is an allowed product but neither generator of the indicated ideal divides \(uv\).

### Examples and source scope

For the truncated polynomial rings the kernel calculation uses additivity of least total degree on nonzero products.
The weights sum to one by the coefficients of \((1-q)^{-3}\), and shifting by \(w(f)\) gives the same scalar values as \(x\).
The row image has codimension one at every level, including \(n=1\), leaving excess \(q(1-q)>0\) over \(r_x\).
This separates scalar multiplicativity from (1) on the exact space.

For the integral example all pivot operations over \(\mathbb Z_{(p)}\) descend invertibly at every level.
A pivot of order \(v\) contributes \((1-q)^2\sum_{m>v}(m-v)q^{m-1}=q^v\), with zero contribution for a missing pivot.
This verifies the weights, their normalization and the distinction from both a single finite level and the seminorm with kernel \((p)\).

For attribution of the Cauchy–Binet expansion I used the [source check in R555](Yin_R_A0555_v1.md#sources-and-limits) of Lyons, arXiv v4, pp. 7 and 11, (4.1).
The finite real identity is polynomial with integer coefficients, and C1250 proves the requisite expansion directly over \(O\).
I checked the statements of the Stacks Project, [Tag 00IG](https://stacks.math.columbia.edu/tag/00IG) and [Tag 090Q](https://stacks.math.columbia.edu/tag/090Q), including the minimum-valuation argument in the latter.
With \(v=-\log|\cdot|\) these identify the valuation ring and the pivot divisibility used in the local elimination.
These comparisons supply attribution only.
The argument requires no external diagonalization or classification theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1250_v1.md#statement) | All three conclusions for the two spectra and both preorders, including the pointwise topologies, orders, equivalent tests and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1250_v1.md#argument) | Whole proof from tensor powers and elimination through the minors, integral identity, enlarged comparisons and both examples. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3 and the exact cases of items 1, 3 and 5, including both recognition directions, (14), topology, orders and (18). |
