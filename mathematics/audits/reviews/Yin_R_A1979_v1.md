---
author: Yin
---

# Independent review of exact division and bounded integral representatives on distant shells

## Finding

At 2026-12-26T22:06 UTC I found the full [statement](../../claims/Yin_C_A2012_v1.md#statement) and [argument](../../claims/Yin_C_A2012_v1.md#argument) of [C2012 v1, initial decision](../../claims/Yin_C_A2012_v1.md#decision-initial) correct with the stated inputs.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the pertinent mathematical sources before checking the selected decisions and review coverage of the dependencies.
I received no prior verdict on C2012 and consulted no development discussions, drafts or strategy materials.
This finding covers the conditional reduction and the integer-nullity example.
The existence of a fractional witness remains open.

### The modular identity and the group

I checked the Main Theorem in [Mghirbi and Douglas, arXiv:2611.04599v1, p. 2](../../literature/pdf/MD26.pdf#page=2) and accept its existence assertion at the scope of [R376](Yin_R_A0376_v1.md#input-over-each-prime-field).
It gives \(XY=1\ne YX\) in the required order for each prime, allowing a different finitely presented torsion-free group each time.
I did not recheck its existence proof or formalization.
For \(q=p^e\), the correction on the right of \(Y\) gives the finite geometric identity and leaves its reduction modulo \(p\) unchanged.
Thus \(C=1-YX\) remains nonzero modulo \(p\).
In separate direct factors the coefficients of \(C A_{ij}C=C A_{ij}\) are pairwise products, so a unit coefficient exists for a suitable entry.

In the construction of the commuting stable letters, killing the fresh central letter and the earlier stable letters retracts onto the base.
On the indicated subgroup the image is infinite cyclic, so the shear and its inverse are defined even with relations among the other generators.
The conjugations commute and fix the central letter, giving \((1-t)^{|S|}\) in the ideal.
Choosing \(r\) with \(p^r>|S|\) and \(r-v_p(j)\ge e\) for \(0<j<|S|\) gives \(1-t^{p^r}\) there as well, including the empty-list case.
Identifying the resulting cyclic subgroups by conjugation preserves the preceding inclusions.
The pairs used for the Higman amalgams are free already before the attachments.
Killing \(u\) kills \(w\), then the chosen generators and every attached factor.
Those factors generate \(D\) and are perfect.
The final amalgam separates the conjugates of \(G\) by reduced words, including \(chc\) with \(h\) in the edge group by freeness of \(c,w\).
For \(w^{\pm1}\) the earlier free product gives the separation.
All these normal forms preserve torsion-freeness.

Normal generation puts the augmentation ideal \(I\) inside each relevant two-sided ideal.
Perfectness kills the map to \(I/I^2\), so a left factor in \(I\) can be retained in every summand.
The indices in the compression are distinct across all entries.
After moving \(A_{ij}\) past the separate factor, \(C X^hY^k C\) equals \(C\) for \(h=k\) and vanishes otherwise by \(XC=CY=0\).
The augmentation correction to the simultaneous lift is divisible by \(b\).
The larger exponent in \(L_*\) kills every \(Y^hC\) in the required product, while its residue has a right inverse modulo each \(p\mid b\).
The fresh coefficient \(b\) excludes all remaining prime divisors of the content.
The dominant identity coefficient gives an inverse even in \(\ell^1\), and the direct product gives content one for \(L_*A\).

### Norms, projection and division

The tree bound counts four children at the root and three elsewhere, with total weight at most \(2\sqrt3\) per vertex.
Hence \(RR^*\ge(4-2\sqrt3)I\), and the rational polynomial approximating the identity has zero augmentation.
The conjugates of \(v_0\) used in (7) are free and remain free from \(H_*\).
In each right coset a noncancelling output of \(A_*W_k\) recovers the initial \(H_*\) element, the first free letter and the tail.
One nonzero integral coefficient therefore gives at least \(k-1\) disjoint contributions per input.
Before \(A_*\), each cancelling input contributes at most once and the multiplicity at an output is at most \(nk\).
This yields the claimed lower bound also at \(\rho=1\), and the two pieces of \(W_k\) each cost at most \(\sqrt{nk}\) on \(\ell^2\).
Inverting and reindexing the letters gives the lower estimate for \(W_k^*\), which applies to \(L_*x\) since \(L_*\) is bounded below.
Thus \(1/2<\alpha<1/\rho\) permits the large free sum to dominate in both lower estimates and to vanish after normalization in the regular norm.
The normalized operator \(L_0\) carries the full new kernel bijectively to the old one because the removed central monomial commutes with \(A\).
The two distance bounds give (2) by taking \(\delta\) small first, then \(k\) large.

The quotient killing \(D\) has additively torsion-free target.
Its kernel is the right ideal generated by the differences in \(R\), since \(1-xy=(1-x)y+(1-y)\).
This justifies division by \(b\) in (8), and \(\pi M=0\) follows from \(\ker M^*=\operatorname{ran}\pi\).
At primes dividing \(b\) the adjoint congruence reduces injectivity to an infinite-order difference.
At other primes the highest \(z_1\) coefficient survives by content one and the maximal free length test, since cancellation cannot reach length one above the maximum.
In the telescoping sum for \(M D_m\) only \(b^{-m}R-RT^m\) remains.
Rounding costs at most \(\|M\|_{\ell^1}/2\) per coefficient without enlarging the support of \(D_m\).
This proves (3) with the linear radius.
Compression on both sides gives the two displayed identities for \(D_\pi\) and \(Z_m\), with summed corner trace \(a\) multiplying the scalar logarithm.
The real right inverse of \(R\) and coefficient approximation on finite supports give (4), hence density in the real kernel upon evaluation at the identity.
Finite support injectivity and integrality give (5).

### Integer solutions and shells

In (8a) one discarded index suffices because the first inverse letter can match only one triple.
The assigned input coordinate together with its reduced label determines \(l,h,i,j,r,g\).
The matched outputs add to \(b_r\) by the Bézout identity.
Every unmatched output retains both displayed free letters, even when the intervening syllable is trivial, as the letters then fail to cancel.
Its free length increases by two.
The first two free letters determine both triples, so the remaining multiplicity is bounded solely in terms of the fixed support of \(C\).
For \(Y=\|y\|_\infty\) and \(B=4S(1+Y/k)\), the three costs \(S,SY/(k-1),SC_4B/(k-1)\) are at most \(B/4,B/2,B/4\) for large \(k\), uniformly in \(Y\).
This closes the induction even on infinite levels.
At central level \(p\) the sole new input is at \(p+3\), and its bound is at most
\[
 C_3(1+Y/k)+C_3 C_5 k^{\alpha-1}B'\le B'.
\]
The integer alphabet is finite for fixed \(Y,k\), so a diagonal subsequence solves every finite equation simultaneously.
Restricting to \(S_M^{-1}\mathcal F\) keeps the prescribed image on \(\mathcal F\) and adds at most the fixed radius of \(S_M S_M^{-1}\).
The correction has zero projection and can be multiplied by \(d\) for congruent prescriptions.
Subtracting it on the whole ball leaves support inside the allowed shell, uniformly for every sufficiently large radius.

### The subgroup tests and the remaining conclusions

The actual left coset partition stays fixed during specialization.
The one-variable rank deficit bound and measurability of nullities permit successive circle integrations, starting even at a polynomial evaluation at zero.
If \(G\) is not contained in \(H\), the zero evaluations first leave the subgroup product with \(s\), then the stack for \(G\cap H\).
Otherwise the two baseline cosets are fixed by \(G\).
For \(s\in H\), summing outside \(H\) gives a first-coordinate test in the matrix case.
For a scalar, both positions outside give \((1-s)A\xi=0\) inside.
If just the first is outside, the outside equation gives \(A\xi=0\).
If just the second is outside, the inside equation gives \((2-s)A\xi=0\).
In each case \(A\xi=Ag_j\xi=0\).
For \(s\notin H\), failure of (10) would give a nontrivial homomorphism to a central quotient or, by symmetry, an action interchanging two cosets, both impossible by perfectness.
The untouched baseline equation then gives \(A\xi=0\) and the sum gives \(A(1-g_j)E\xi=0\).
The matrix tests now use injectivity of \(Ae_1\) and the first coordinate on the kernel.
For scalars a nonzero meet has full scalar expected support, forcing trace \(2a-1\le0\) by C7 v13.

The Fourier support of \(\pi\) generates \(J\) by (1).
The phase-independent edge estimate bounds \(d(w)^2+d(c)^2\) away from zero.
Fixed words in this support and subadditivity control that sum by the weighted energy in C1893 (6), uniformly over all admissible \(Q\) and nonzero testing projections.
Bottom spectral projections give the asserted operator lower bound.

Encoding each nonrational coefficient as one affine parameter gives the rational failure by C1986, with the rational case immediate.
The two minima in C2001 supply (1) before taking the Gram matrix.
For \(n\ge2\), the ranks on the last \(n-1\) columns and the first alone are integers strictly above \(n-2\) and zero respectively by deletion.
For scalar rank \(r<1/2\), taking \(h=\lceil 1/(2r)\rceil\) gives \(1/2\le hr<1/2+r<1\).
The positive lower bound \(1-jr\) on successive meets permits C7 v13 at every step, and any proper subgroup misses part of a factor.
The index-two sign twist bounds the stacked rank by twice the scalar rank.
The construction preserves least size without requiring the term minimum afterwards.
One nonzero projected column of \(R\) disproves bounded-coefficient separation by (3) in the event of failure, and integrality forces nullity zero in the converse direction.
For the cyclic example the graph \((-tx,x)\) has dimension one and disjoint supporting cosets for each proper subgroup test.

For the indicated \(H\), adjoining \(z_1\) generates \(J\) over \(H\).
The residual has trace of its square tending to \(a<1\), and (1) supplies the vanishing side of C2001 (11).
Orthogonal projection onto the subgroup algebra gives the strictly positive derivative magnitude \(\|\pi-E_H\pi\|_2^2\le\|\pi-P\|_2^2<n\epsilon^2\).
Finally, boundedly many occupied positions and bounded integer coefficients allow extraction of a fixed column up to right translation within each class of constant quotients.
The cross terms tend to zero by square summability, so a vanishing limit would force every class already to project to zero.

I found the cited source scopes adequate.
I used the existing reviews of the direct dependencies for their selected results and checked the applications here, without a new audit of all earlier proofs.
The comparison and attribution references below supply no further hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2012_v1.md#statement) | All input hypotheses and quantifiers, (1)–(5), compression, preimages, prescribed coefficients, shells and the conclusions incorporated from the final two sections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2012_v1.md#argument) | Whole proof, (6)–(10) including (8a), the two norms, subgroup cases, diagonal bound, reduction, examples, radial and support limits. |
| [Finding](#finding) | [MD26 via R376](Yin_R_A0376_v1.md#input-over-each-prime-field) | Prime-by-prime existence and order of the one-sided inverse, accepted at statement level. |
| [Finding](#finding) | [C463](../../claims/Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | Stable letters, cyclic retraction and commuting differences for the finite list. |
| [Finding](#finding) | [C1601](../../claims/Yin_C_A1601_v1.md#decision-reviewed-optimal-displacement) | Higman vertex decompositions, free endpoints, torsion-freeness and perfectness. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Normal forms for amalgams and HNN extensions, embeddings and torsion. |
| [Finding](#finding) | [C22](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Countable exceptional set for polynomial rank on the complex line. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Scalar free projection meets in the subgroup test and scalar normalization. |
| [Finding](#finding) | [C1893](../../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Diagonal product, displacement triangle inequality and energy estimate for complementary or greater traces. |
| [Finding](#finding) | [C1986](../../claims/Yin_C_A1986_v1.md#decision-reviewed-several-parameters) | Rational failure on a finite direct power from finitely many complex parameters. |
| [Finding](#finding) | [C2001](../../claims/Yin_C_A2001_v1.md#decision-reviewed-commuting-shift) | The two minima and (7), the single commutator and (11), and the normalized negative derivative following (15). |
| [Finding](#finding) | [C1895](../../claims/Yin_C_A1895_v1.md#the-full-kernel) | Comparison with full kernel inverse moments. |
| [Finding](#finding) | [C1992](../../claims/Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Comparison with the single formal inverse test only. |
| [Finding](#finding) | [C1997](../../claims/Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) | Comparison with cyclic traces on inverse words only. |
| [Finding](#finding) | [C434](../../claims/Yin_C_A0434_v1.md#a-central-coordinate-and-an-absolutely-summable-inverse) | Antecedent for the central power and binomial valuation argument. |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) | Antecedent for the compression identity with separate exponents. |
| [Finding](#finding) | [C1401](../../claims/Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Antecedent for separating the two sequence norms. |
| [Finding](#finding) | [C1899](../../claims/Yin_C_A1899_v1.md#weak-trace-class-at-a-smallest-matrix-of-size-at-least-two) | Comparison with the complementary diagonal product when the least complex matrix size is at least two. |
