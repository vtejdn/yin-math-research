---
author: Yin
---

# An integrable logarithm on the identity coset and the scaled Gram equation

## Finding

At 2027-01-01T19:21 UTC an isolated agent for Yin independently checked the full statement and argument of [C2944 v1](../../claims/Yin_C_A2944_v1.md#statement).
The agent had no role in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the review scope and the applicable rules.
No prior verdict on this argument, development discussion or author defense was used.
The proof establishes (3) and all the stated consequences for (4).
The review checks the upstream results at their uses here and makes no independent finding on their entire proofs or on completion of A0006.

### The common coefficient and the trace

In [C2943 (5)–(6)](../../claims/Yin_C_A2943_v1.md#retaining-a-fixed-list-of-initial-words) each support count can only decrease after a further letter.
Minimizing their sum therefore works with repetitions and forces every surviving label into \(D\).
The identity coset survives all the restrictions, and the largest initial length gives \(\alpha=2^{-|v|-\max_{u\in I}|u|}\) since \(P\) is a contraction.
These steps precede any use of a lower bound on the coefficient.
Invariance of \(K\) gives \(Y_w=wvY_0\) with unchanged law, while (2) puts each such matrix in the same algebra over \(L\).

Pairing (6) with a bounded invariant test function amounts to multiplying by a central scalar matrix in the summed regular trace.
This proves cyclicity, since the functions being compared are themselves invariant.
Distinct quotient parts have cross products after adjunction killed by \(E_{A_0}\).
In the [coset representation](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index), normality of \(A_0\) makes each diagonal block a conjugate of the same compression.
Each representative permutes the full \(J\)-average, even at characters with stabilizers.
Thus the divisor in (7) is \(h|J|\), the mass of the identity is \(k\), and a single bad eigenvalue costs at least \(1/(h|J|)\) in conditional trace.
All cuts, word subsets, rational weight vectors and associated range projections used for integer \(t,T\) form a countable family.
Consequently one exceptional null set suffices, including for the trace identities after the choices at a character.

### The two estimates

The strict spectral cut in (8) counts precisely the failure of the weak lower bound.
Summing the rejection probabilities over the allowed suffixes and averaging over the longer words gives (10) without independence.
The [multiplicity bound of C2942](../../claims/Yin_C_A2942_v1.md#large-sets-of-words) removes at most a further \(N/4\) uniformly in the character and the length.
For \(m\ge N/2\) retained matrices the objective in (12) is coercive on the sum-zero hyperplane by the largest coordinate and the common positive floor.
The equal derivatives sum to \(d_0\), and continuity permits positive rational weights with the stated slack, including \(m=1\).
At this character the floor on \(R\) is inactive, so the resulting positive blocks sum to the identity and satisfy \(\|D_i^\flat(\chi)\|\le\operatorname{Tr}D_i^\flat(\chi)\le2d_0/m\).

The [positive form estimate C2943 (8)](../../claims/Yin_C_A2943_v1.md#an-invariant-positive-form) only uses positivity and finite quotient support.
Congruence preserves the order, and cyclicity gives \(\tau_\chi(V_i^2)\le s\tau_\chi(V_iD_i)\le s^2\tau_\chi(D_i^2)\).
Multiplication on either side by the subgroup factors preserves each quotient label.
Thus (14) holds with \(C_2=8s^3 b_0 k d_0^2\), using at most \(s b_0\) contributions per nonidentity coset.
The invertible factor defining \(Q_R\) preserves the trace of the range projection by polar decomposition.
For \(\xi\in\operatorname{ran}Q\), testing \(V\) on \(\widetilde R^{1/2}\xi\) cancels both inverse factors.
By (9) and the global floor, the Rayleigh quotient on this range is bounded by \(C e^{T-\alpha cT}\le e^{-T}/64\).
Compression contracts the trace seminorm, yielding \(p_\chi\le4C_2/N\) and hence (11), with the trivial \(k\) bound when \(t<cT\).

For (15) the retained sets may vary arbitrarily with the characters.
After the multiplicity cut the [selection in C2942](../../claims/Yin_C_A2942_v1.md#choosing-cosets-on-a-dense-family-of-words) uses positive density in all words at the given lengths.
In particular the energy lower bound passes to distinct quadruples at a loss of at most \(b_0^4\), and the frequent suffix test counts successful prefixes among all possible prefixes.
Neither requires a prescribed initial subset.
The final common prefix makes deletion injective and changes the shorter images by one automorphism, preserving the difference counts.
Every required shortening was tested before this selection.
The floor inverse acts on the left in \(Z_u^*Q-Q\), so its norm bound \(e^T\) combines with (9) to give (16) without commuting \(Y_u\) with \(P_u\).
The identity part of \(Z_u\) vanishes in seminorm, a property preserved by bounded multiplication on both sides.
For empty \(S\) this already contradicts (16) when \(p_\chi>0\).
Otherwise the [coset product calculation](../../claims/Yin_C_A2943_v1.md#products-supported-on-cosets) costs at most \(\sqrt{k}e^{2T}\) per label pair times the scalar norm in C2942 (3).
With \(T\) fixed this gives \(o(N^{-1/2})\) along the selected subsequence even for varying characters.
The two errors in (16) cost at most \(17p_\chi/64\) in the inner product, forcing \(Np_\chi\to0\) in contradiction to the failing sequence.

### Integration and consequences

Integration of the strict cuts gives \(\int_0^\infty f=h|J|\,\mathrm t(-\log Y_0)\).
First success at \(j\ge1\) entails failure at \(j-1\) even though the sets need not be nested.
The intervals \([T_{j-1}/2,T_{j-1}]\) have disjoint interiors and length \(T_j/4\), giving the factor \(16\) in the final bound.
Taking the integer limit first and then sending \(T_0\) to infinity is justified by (15) and integrability.
Comparison with \(\lfloor t\rfloor\) gives the real limit.

The normalized Gram equation gives both order bounds by contractivity of the opposite factor.
In [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) the phase-adjusted product is \(P/|\lambda|\), the comparison product is \(P\), and all four injective factors have the singular law of \(P^{1/2}\).
At threshold \(t/2\) the two equal tails cancel the factor \(1/2\), and the summed trace contributes \(k\).
The strict tail is bounded above by the closed cut of (3), so the lower bound \(k\log|\lambda|\) contradicts (3).

For finite support, positivity and injectivity persist under subgroup compression and positive averaging.
The two finite-index representations multiply the summed spectral measures by their respective indices, while restriction to the subgroup generated by the finitely many labels preserves the law.
The resulting complex polynomial over a free abelian group has no zero atom, so [C1746 (2)](../../claims/Yin_C_A1746_v1.md#statement) gives the required full logarithmic integral.
In the torsion-free case the [finite conjugacy argument of C399 v4](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) applies to every finitely generated subgroup of \(K\) by the finite-index center and determinant calculation alone.
Thus \(K\) acts trivially on the chosen generators.
Their conjugacy classes have uniformly bounded size under all the translates, so finite generation of \(H\) leaves only finitely many permutation homomorphisms after numbering the classes, hence a common finite-index kernel.
The separate quotient hypothesis matters even for the full subgroup of elements with finite conjugacy class.
For instance in the torsion-free group \(\mathbb Z\rtimes_{-1}\mathbb Z\) the elements with even second coordinate have classes of size at most two, and conjugation by the first factor gives infinitely many images for each odd second coordinate.
The quotient by this subgroup of index two has torsion.

### Source scope

I found no missing source input in the new argument.
The [calculation in C733](../../claims/Yin_C_A0733_v1.md#an-average-intersection-estimate) is used only for the determinant derivative with common variables on blocks.
I checked the attribution of the real objective to Barthe in [HM13, Theorem 18, PDF p. 11](../../literature/pdf/HM13.pdf#page=11) and the [boundary issue in U001](../literature/HM13/Yin_U001.md#hm13-u001).
The local minimization proves existence directly and needs neither the disputed attainment assertion nor the determinant-class hypothesis of C733.
The tail estimate supplies no integrable rate for \(P\) and settles neither lower-bound question of the contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2944_v1.md#statement) | All hypotheses, tail limit, Gram obstruction, finite support and finite conjugacy specializations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2944_v1.md#argument) | Whole proof, including conditional traces, both word estimates, cutoff integration, applications and citation interfaces. |
