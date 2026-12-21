---
author: Yin
---

# Independent review of equivariant Betti inequalities and twisted polynomial domains

## Finding

At 2026-12-21T16:35 UTC I independently inspected the full [statement](../../claims/Yin_C_A1116_v1.md#statement) and [argument](../../claims/Yin_C_A1116_v1.md#argument) for Yin at Git blob `69d5d9945a81b3f1f1f7744f7e337379544445ec`.
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed candidate, the ES09 unit, review scope and human objective without development dialogue or author defenses.
I formed my initial findings from the mathematics and source passages before consulting assessments or prior project reviews.
I then checked the selected input decisions and the corresponding findings on [C426](Yin_R_A0368_v1.md#twisted-polynomials), [C1102](Yin_R_A1060_v1.md#finding), [C393](Yin_R_A0334_v1.md#finding) and [C430](Yin_R_A0372_v1.md#graded-rank-tests) at the uses below.

I find all four assertions proved under the stated compatibility and dimension hypotheses.
The pure decomposition and (1) hold in every positive finite dimension.
The four-variable restriction enters the integer limit argument, and the final domain and fraction conclusions extend to the stated combinations of blocks.
This review covers no Task completion.

### Twists and the lower bound

Extension through inverses preserves intertwining, including the scalar flip between the two orders of composing twists.
Invertibility of a block triangular matrix forces invertibility on the invariant subspace and quotient by finite dimension.
These observations give the bimodule tensor identification and carry the associativity of ordinary symmetric multiplication to \(S\).
The determinant twist is onto since its image contains the group generators up to nonzero complex scalars.
Its inverse implements the inverse character.
In the orbit map for a rational representation, right translation by \(B\) replaces \(A\) by \(AB\), so the row coordinates transform as \(V\) and a fixed determinant denominator contributes the inverse power of the determinant.
The bounded polynomial degree and denominator therefore give a compatible ambient representation.

For the actual group closure, the fiber conjugation of C1102 gives \(\rho(gh)\rho(h)^*=\rho(g)\).
I checked [Anantharaman and Popa, draft, pp. 102–105](../../literature/pdf/AP18.pdf#page=108), in particular Proposition 7.2.3 and Theorem 7.2.8 for polar and spectral data and closed sums and products in a tracial algebra.
Unitary conjugation preserves these data and operations.
The [issue with the adjoining commutation remark](../literature/AP18/Yin_U003.md#polar-commutation) does not enter.
An inverse in the affiliated algebra rules out a nonzero kernel column over \(D\), so matrix inversion in constructing the twist stays over \(D\).

The left span of the scalar basis is finite dimensional and each nonzero right multiplier preserving it acts bijectively there.
This proves left spanning through the division operations before equality of dimensions is used.
The tensor inclusions for \(W\) are injective by flatness on both sides.
Taking a left basis in the last factor or a right basis in the first gives the respective powers \(a^k,c^k\).
Each nonzero successive quotient in the intersection filtration embeds as a bimodule in the corresponding ambient quotient.
It contributes at least one on each side and at most the number of degree \(k\) monomials in \(b^2\) entries.
The polynomial growth of this number forces equality by taking roots, also giving a left basis in the ambient module.
For \(F\ne0\) the leading exponents of \(Fx^\beta\) are distinct with left coefficients.
The bimodule \(WS_n\) therefore has right dimension at least \(h_n\), whereas its presentation as the sum of the translates \(d_iFS_n\) bounds that dimension above by \(\dim_D(W)\dim_D(FS_n)\).
This proves (1) without assuming a domain.

### The equivariant complex and the cone

The right Koszul resolution is exact in each scalar multidegree by the contraction given in the proof.
The successive kernel sequences for an extension preserve the length bound, including at the final zero kernels.
Equal-shift cancellation and reduction of the comparison homotopies modulo positive degree give the asserted minimal table.
The Hilbert numerator gives the falling factorial moments through order \(r-1\), equivalent to (4) even at negative shifts.
The leading coefficients of the interpolation polynomials are proportional to \((-1)^i b_i(d)\) by a factor independent of \(i\).

I checked the [ES09 unit](../literature/ES09/Yin_U001.md#es09-u001) at Git blob `3222d04ed40af0eb3d86ec8f4c57ceb04852c595` against arXiv v3.
I accept [Theorems 6.2 and 6.4](../../literature/pdf/ES09--arxiv-v3.pdf#page=29) and [Propositions 6.8 and 6.9](../../literature/pdf/ES09--arxiv-v3.pdf#page=33) for the characteristic-zero bundle and dual linear resolution.
The top-cohomology vanishing test printed in the proof on p. 29 is independent of the twist and fails already for \(\mathcal O(-3)\) on \(\mathbb P^2\).
At 2026-12-21T16:37 UTC I also verified the added source note in blob `7016bc6f2351e44e4453d12ba06fbc352739b2ed`.
Each two-chart term has a nonnegative exponent in the remaining coordinate, so the Laurent monomial with all three exponents equal to \(-1\) survives in the top Čech group.
The argument of C1116 uses the equivariant existence statement and the formula of Theorem 6.4 on p. 31, which includes top cohomology below the smallest root.
With \(m=r-1\) and roots \(-a'\), the count above \(-k\) is exactly \(j(k)\), and a root gives zero in every index.
The lower cutoff \(-a-m\) on the top group can be placed below every required \(-k\) while satisfying \(a\ge-z_m-m\).
I checked the construction by dualizing on p. 33 and the conventions of Proposition 2.1, Section 4 and Theorem 7.1 on pp. 11–12, 20–22 and 34.
I did not re-audit the external proofs of Bott's theorem, regularity or the foundations of affiliated operators.

Dualizing the bundle quotient realizes the section spaces inside rational representations on vector-valued forms.
Linearity identifies each space of minimal generators with the entire kernel in its first degree, since no lower-degree generators or same-degree relations intervene.
This gives rational equivariance through the dual free complex.
The induced bimodule terms are left free by the left basis result, and vertical cohomology on each shifted summand is ordinary cohomology tensored on the right with \(D\).
Horizontal exactness eliminates the least cochain index of any cycle in positive total degree.
In cancelling vertical pairs, every new correction composes decreases of \(i\) and of the generator degree, with both labels fixed on the inverted arrow.
Thus other vertical pairs survive unchanged and the remaining arrows have precisely the stated bounds on their targets.
The kept degree-one subspace maps into the kept degree-zero subspace, even at \(j=\tau\) because an unchanged \(j\) forces a drop of at least one in \(k\).
The alternating tail from degree two equals the kernel dimension at degree one, proving (5).
For \(r=1\) the high-degree restriction counts each eligible generator once and the first differential is injective.

The moment equations are independent on the window by the distinct evaluation points.
Reading off the least occupied degrees and subtracting the minimum ratio recovers the positive support on a chain, proving independence and intersection in common faces.
The only forced pair of distinct successive moves raises the upper then the lower of two consecutive entries.
At and below \(f^-\) the nonzero weights equal \((-1)^i\prod_{a\in A}(a-k)\), killed by (4).
At and above \(f^+\) all nonzero weights are discarded, and the intervening list contributes just \(p(c)>0\).
Together with coordinate facets this covers every possible first exit, since a shared facet has a full cone on either side and the segment can avoid faces of higher codimension.

### Rank limits and extensions

For \(m>0\) the truncated presentation has no relations below degree \(m\), and the original columns and the full degree \(L+1\) piece generate all relations.
Positivity thus forces second shifts \(m\) or \(L+1\) and total mass \(q\), including redundant or zero columns.
In C426's prefix argument the limiting mass at a node dominates every finite sum of its child masses.
Finite depth recovers the whole mass, and escaping shifts contribute factors tending to one at each bounded degree.
The \(L+1\) branch therefore contributes only to the free list in the limit.
I checked the estimate of C426 on the two potentially large intervals.
On \([a,b)\) the additional term is bounded by \(C_m b/(b-a)\), with \(b/(b-a)<2\) if \(a\le N\) and \(b>2(N+1)\).
On \([b,c)\) the total is bounded by \((c-b)b_4\le m(m+1)b\) when \(b\le N\).
Thus absolute Cesàro errors vanish by bounded convergence, forcing integral free mass.
For \(r\ge2\) the summation kernel is \(O_r((n+1)^{r-2})\), giving error \(o(h_n)\).
In one variable (1) makes multiplication by \(x^m\) injective in each degree.
Constant matrices reduce over \(D\) in all dimensions.
For \(r\le4\) the integral limit for a nonzero homogeneous scalar must be one by (1) and the upper bound from the source dimension.
The image of another such scalar cannot lie in the kernel, since a fixed degree shift changes the normalizing dimension by a ratio tending to one.
Highest parts then exclude arbitrary zero products.

The two dimension counts give both Ore conditions.
Truncated multiplication loses only a fixed-width boundary of negligible relative dimension, and partial inverses have both defects of negligible rank.
Common denominators give the fraction identities in this quotient, with \(bu=cv\ne0\) giving \(b^{-1}c=uv^{-1}\).
Elimination preserves normalized ranks in both directions up to vanishing errors.
For homogeneous matrices the sum of the section ranks through \(n-m\) has the same normalized limit by weighted averaging.

For a further block, the scalar flip identifies the proposed matrix action with tensoring left multiplication by the old polynomial with the identity on the new bimodule.
This preserves injectivity over \(D\), and clearing common right denominators excludes a kernel over the fraction ring.
The added free generators act trivially on the new variables, as required for the ordered-monomial embedding.
For finite image I checked [Lück and Linnell, journal pp. 45–46](../../literature/pdf/LL18--journal.pdf#page=14), Lemmas 2.7–2.8, with the [recorded correction](../literature/LL18/Yin_U001.md#normal-crossed-product) to the coset summands.
The kernel is normal, conjugation preserves its division subring and finite dimension makes the direct sum a division subring exhausting \(D\).
The regular representation embedding in C426 preserves the cocycle.
In C393 the filtered left ideal dimensions are divisible by the index, so the top finite difference forces every component to contribute, contradicting the dimension bound for an annihilating ideal.
These steps require no sofic approximation.
The tensor substitution is injective by surjectivity on dual points using disjoint copies, and finite-degree intertwining preserves multiplication after adding coefficients.
For a filtration the induced diagonal twists agree on group elements and hence throughout \(D\), so the highest weight product survives.

Finally I checked the first family of C430 against [ES09, pp. 2–3](../../literature/pdf/ES09--arxiv-v3.pdf#page=3) and [Theorem 5.1, p. 24](../../literature/pdf/ES09--arxiv-v3.pdf#page=24) at the level of statements and applicability.
The symmetric blocks have deficiency \(u(b_1-1)\) while the successive weights fix each higher Betti entry at an integer after normalization and use total size fraction at most \(8704/9999\).
This verifies the stated limitation of the ordinary graded tests in five variables and supplies no twisted counterexample.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1116_v1.md#statement) | All four assertions, including compatibility, dimension ranges, both fraction conventions and the finite-image case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1116_v1.md#argument) | Whole argument through (1)–(5), equivariant lift, cone, truncation, rank comparison and all block extensions. |
| [Finding](#finding) | [ES09](../literature/ES09/Yin_U001.md#es09-u001) | Characteristic-zero equivariant existence, root dimensions, linear resolution, top cutoff, pairing conventions and the added note on the misprint in arXiv v3. |
| [Finding](#finding) | [C426](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Prefix limits, four-variable estimate and summation, fraction operations, finite-image block and tensor substitution. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension of unitary twists to the actual affiliated division closure. |
| [Finding](#finding) | [C393](../../claims/Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Polynomial crossed product domain argument over the finite coset decomposition. |
| [Finding](#finding) | [LL18](../literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for independence over the normal kernel closure with the actual cocycle. |
| [Finding](#finding) | [C430](../../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | The ordinary five-variable obstruction to inferring generic rank integrality from graded tests alone. |
