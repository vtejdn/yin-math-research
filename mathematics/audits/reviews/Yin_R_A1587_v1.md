---
author: Yin
---
# An exposed border for a homogeneous sum

## Finding

On 2026-12-24T10:02 UTC I independently checked the full statement and argument of [C1627, version 1 through its initial decision](../../claims/Yin_C_A1627_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the fixed proposal and then the cited mathematics at the points of use in an isolated context, without proposer discussions, defenses or prior findings on the proposal.
I find (3), (4) and (5) proved, including the reversal of the action and the example with prescribed total lamp exponents.
This review covers the claim alone.

### Rank and choice of degrees

The sign in the enlarged matrix is essential.
The inverse of its added diagonal on \(S\) is \(-\operatorname{diag}(Y_i:i\in S)\), so the Schur complement adds the selected terms in their given order.
In an arbitrary submatrix of the primed table, a new coordinate column or row is zero or contributes one pivot with no change to the surviving entries.
When both are included at an index in \(S\cap U\), the two pivots remove its old border coordinates.
This leaves precisely the border on \(S\triangle U\), also when one enlarges the original row and column selections.
Eliminating \(F\) first instead gives (6), and adjoining a single row and column shows that every scalar in the residual table has rank zero or one.
Faithfulness and finiteness make each nonzero such scalar invertible in the affiliated algebra.

A nonzero residual entry between original coordinates would already enlarge the feasible selection.
For a shortest path through internal vertices, a nonzero entry below the proposed diagonal would skip a vertex.
The triangular submatrix along the path therefore gives the same contradiction after restoring \(F\) and removing the paired pivots.
Reachability forces the blocks \(V_{:,R},W_{R^c,:},H[R^c,R]\) to vanish.
The resulting cut has rank \(r+|S|\) before removing one pivot per selected index, leaving \(B_i\) for \(i\in S\cap R\) and \(C_i\) for \(i\in S\setminus R\).
The two outside factors recover \(T\) for every cut, proving the upper bounds even if a set of remaining inputs or outputs is empty.

For the least cycle mean \(\theta\), subtracting it makes every closed walk nonnegative by decomposition into simple cycles.
Shortest distances thus exist and make every edge on the chosen cycle tight.
Any further tight arrow on those vertices, followed by the cycle back to its origin, would give a shorter cycle of the same mean.
Every other arrow from \(j\) within this set ends strictly below the height of the chosen successor of \(j\).
Ordering the matched pairs by increasing successor height therefore gives triangularity even in the presence of ties.
This proves invertibility of the principal block without assuming that arbitrary cycles yield invertible blocks.
The weight difference of the two feasible sets is exactly \(|U|\theta>0\), including for a loop.
In the acyclic case subtracting one also permits shortest distances.
Clearing denominators gives positive powers on all nonzero entries, with the phases \(z^{-lh_i}\) on the left and \(z^{lh_j}\) on the right after the action at \(z^l\).
Reversing the action negates all weights and preserves the singular laws.

### Truncation and the full logarithm

The spectral cuts of each entry are invariant since its absolute value has degree zero.
For the bounded polynomial the trace calculation in [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) used by C509 requires only a finite trace.
In the submean inequality add \(k\log\epsilon\) to both regularized values to integrate \(\log(t^2+\epsilon)\) including zero.
The center tends to zero and the boundary has a single law with bounded upper part.
Monotone passage from above excludes any kernel and gives the asserted bound on the lower logarithm.

The discarded rank for each entry costs at most its tail trace at \(e^u\), whose product with \(u\) is bounded by that entry's clipped upper integral.
The same clipped integral dominates the entire upper integral of the retained entry.
Hence C1585 controls the lower integral **including** the kernel penalty after restoring the discarded entries.
Its sum and product inequalities apply to \(C_1F^{-1}B_1Z\) and the displayed inverse, with only fixed-size assembly and coordinate restrictions.
The degree shifts never enter these costs.
Dividing (8) by \(u\) sends every term on its right to zero by bounded convergence after normalization, since the nonzero singular values are finite and positive almost everywhere on their support.
The kernel penalty forces injectivity, hence affiliated invertibility.
The inverse formula has \(I+C_1F^{-1}B_1Z\) in the required order, and its original corner inverts \(T_{I,J}\).
This supplies the lower rank bound.
Reciprocity of singular values gives \(J_u^+(Z_i)=J_u^-(Y_i)\) for \(i\in S\).

For the equal-rank comparison, the selected input coordinates intersected with the low spectral space of \(|T|\) at \(x>0\) lose at most the trace of the upper tail of \(|T|\).
On this intersection the compressed map has norm at most \(x\), since the low spectral space lies in the domain of \(T\).
This proves upper-tail domination also for affiliated matrices, extending the bounded comparison in C509.
Subtracting from the common rank reverses the comparison for positive lower tails.
Integration gives (4), with monotone convergence at infinity, and the same ordering applies to the full logarithms.
If \(r=0\) only the empty border is feasible and the upper bound gives \(T=0\).
With no middle terms the comparison reduces directly to the chosen full-rank submatrix.

Under the hypotheses of (5) the upper logarithms of \(T,F\) are finite.
Unless the proposed lower bound is already \(-\infty\), \(F^{-1}\) and all the \(Z_i\) have finite upper logarithm as well.
Each \(E_j\) belongs to the logarithmic ring by entrywise assembly.
The combined action fixes \(D\), and \(DE_jE_j^*D\le I\) proves boundedness of each new coefficient.
Functional calculus gives finite upper logarithm for \(D^{-1}\), so the center has finite logarithm.
The same regularized comparison and multiplicativity permit cancellation of \(\mathcal P(D)\).
All square factors used for the two block eliminations are injective, so their logarithms agree with those counting the kernel.
Both a shear and its inverse lie in the logarithmic ring and have identical singular laws by sign conjugation, giving logarithm zero.
The added diagonal contributes \(-\sum_{i\in S}\mathcal P(Y_i)\), giving the stated plus sign after removal.

### Example and sources

The lamp vectors in the example are the total exponents, as specified for the group labels.
Only finitely many coordinates occur, so an integral functional separates the distinct subset sums by avoiding finitely many proper hyperplanes.
Summation over sites is invariant under translation, giving a homomorphism on the wreath product that vanishes on the acting group.
Twisting group elements by its circle characters preserves the trace, and the subgroup inclusion preserves spectral laws by the coset decomposition.
Thus arbitrary labels of the given totals are homogeneous unitaries, and the sole lower logarithm to test for integral data is that of the integral border over the acting group.
The integral rank hypothesis on the table remains necessary for this application of the claim.
C1376 supplies the comparison setting for monomials at one site.
The proof here derives the rank formula directly.

I found the cited inputs sufficient at the indicated scopes.
I used the [HS07 source inspection](../literature/HS07/Yin_U001.md#affiliated-logarithms) of Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 on pages 3–7 of the author edition, including the passage from normalized to summed matrix traces.
I did not re-audit the original source proof or the broader group theorems in the cited claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1627_v1.md#statement) | Integral rank table, unique extremum, selected square, (3)–(5) and the example with total exponents. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1627_v1.md#argument) | Whole proof from the enlarged table through the cut, cycle argument, truncation, inverse and determinant eliminations. |
| [Finding](#finding) | [C1585](../../claims/Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Elementary upper integral estimates and rank perturbation of the lower integral including its kernel penalty. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Regularized disk comparison for bounded polynomials and the equal-rank compression argument. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion for finite logarithms and multiplicativity in summed matrix trace. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Positive common multiplier and sign conjugation of shears. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Comparison of the rank formula and the monomial example only. |
