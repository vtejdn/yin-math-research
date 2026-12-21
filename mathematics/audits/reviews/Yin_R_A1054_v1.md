---
author: Yin
---

# Rational evaluation under the determinant bound on the identity class modulo a prime

## Finding

At 2026-12-21T14:12 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1097_v1.md#statement) and [argument](../../claims/Yin_C_A1097_v1.md#argument) for Yin at Git blob `d27e25a6d8de803710bfa743b1670fbdd35ae157`.
I worked in a separate agent context and took no part in proof development.
I formed my initial findings from the candidate mathematics and its inputs before consulting the candidate assessment or earlier review findings.
I received no development dialogue or author defense.

**The argument establishes parts 1–3 as stated.**
The implication \(x_p=0\Rightarrow x_\infty=0\) uses (1) on one group.
The converse and the rank estimate (3) use (1) on all positive powers at the same prime.
The sign for a rectangular matrix requires the specified inverse and modular hypotheses.
This review makes no decision on completion of A0008.

### The two evaluations and the logarithm

The two products with the inverse lift supply a left and a right inverse of the pivot in each ring.
With the normalized pivot, the truncation error in the completion belongs to \(p^a\mathcal B_p(G)\).
Thus \(p^{1-a}TBS_aC\) is integral and divisible by \(p\).
In the bottom left block the contribution \(-pTBZ^a\) from \(S_aA\) cancels \(pTBZ^a\), with the order of factors unchanged.
Both shear operations preserve the ordinary logarithmic determinant of a bounded matrix, so (1) yields (4).

The \(L^2\) approximation controls the integrated positive logarithms uniformly by the squared \(L^2\) norms.
By (4) it controls the negative parts as well.
For the kernel projection of the limit, compression to the spectral band above \(u\) has trace tending to zero at fixed \(0<u<1\).
The complementary compression has trace at most \(K/|\log u|\), which tends to zero as \(u\) decreases.
No common operator norm bound on the approximants is needed.
A nonzero affiliated value has nonzero spectral support on some compact band away from zero.
Conjugation fixes the partial isometry and the bounded inverse on that band, so the resulting rectangular perturbation lies in the approximated real space.
Its Schur complement \(I-\pi\) contradicts affiliated invertibility of the injective square border.
The block operations and differences now give the homomorphism without invoking an omitted-zero determinant inequality.

Stable commutators become elementary products by the displayed block identities in C748.
The lifted elementary factors and diagonal group elements each have logarithm zero, leaving exactly \(b\mathcal L(A)\) after stabilization.
For the group class in C747(ii), rationalizing kills the finite scalar unit group, so each class modulo the group units is torsion.
For rectangular \(D\), the Moore–Penrose identities give \(HJ=JH=I-E\) as \(d\times d\) matrices and both factors vanish on the kernel.
The stated prime keeps \(J\) and \(E\) integral at \(p\), so the inverse of \(A_n\) reduces for every \(n\).
On the kernel the operator is \(mI\), and off it the contribution beyond the scalar is \(2n\mathcal P(D)\).
The same \(m\) works for all \(n\), including when \(D=0\).

### Uniformity of the triangular rank estimate

For a term with \(j\) factors \(pC\), the normalized rank is at most \(\rho^{n-j}\) by multiplication of the range traces.
For the discarded indices the weight \(t^{j-\alpha n}\) is at least one.
The weighted sum over all indices is \(\gamma^n\), and the retained terms have a common integral divisor \(p^{\lfloor\alpha n\rfloor}\).
The norm bound of (6) follows by summing the products of norms.

The choice of \(\alpha\) works by continuity at zero, and increasing \(e\) makes \(\eta>\gamma\).
After fixing \(a,u\), the expression for \(\beta\) tends to \(\gamma+u<\eta\) as \(b\) increases.
Thus the threshold precedes all choices involving the entries or their norms.
Order greater than \(mM\) makes the \(m\) powers in the geometric sum distinct even if the order shares factors with \(M\).
The binomial identity gives valuation at least \(b\) in each degree below \(a\) with positive index.
Commutation within each diagonal product suffices for (7), including the trace bound by summing the individual losses.
The empty product gives \(f_i=1\).

For \(bj<kn+2\), the bound \(b>2(k+2)\) leaves \(\ell>n/2\), hence \(a\lfloor\alpha\ell\rfloor\ge kn+2\) for all sufficiently large \(n\).
The replacement in (8) is therefore integral.
Telescoping preserves the order of the \(a\) factors, with rank loss at most \(a\gamma^\ell\) after multiplication by the remaining factors.
Summing with weights \(u^{j-(k+2)n/b}\ge1\) on these indices gives \(a\beta^n\).
The fixed exponent \(a\) and at most \(2^n\) summands keep the logarithmic norm bound linear in \(n\).

The product trace on each diagonal of \(F'_n\) gives the negative term in (9) after division by \(d^n\).
Left division by that diagonal has norm cost at most \((1-1/p)^{-1}\) and preserves the coordinatewise order of possible nonzero blocks.
Every strict step increases the sum of indices, so at most \(n(d-1)\) steps occur and the inverse has logarithmic norm \(O(n^2)\).
The spectral projection of \(|Z_n|\) above one has range disjoint from \(\ker(Z_n-I)\), since \(Z_n\) strictly increases the norm of every nonzero vector in that spectral subspace.
Projection onto the orthogonal complement of this kernel therefore bounds its trace by the rank error.
The positive logarithm contributes at most \(O(n^2\beta^n)\), smaller than \(p^{-1}\eta^n\).
This contradiction works separately for each proposed lift, so the order threshold in (5) is uniform.

### From triangular lifts to arbitrary rational relations

In (10) the lower left block reduces to zero and the lower right to \(\bar B\bar C\).
Affiliated elimination adds exactly the pivot size to the rank.
Bounded total size thus turns relative rank loss in (5) into arbitrarily small absolute loss.
For (3) division down to the first nonzero digit preserves rank.
Each unwanted label contributes a zero factor in its own coordinate, and the distinguished label gives precisely the product of differences after translation and scaling.
The \(2^{s-1}\) subgroup embeddings preserve rank, giving the stated bound also for a singleton.

The subgroup argument uses normality and local finiteness of the maximal normal locally finite \(p\)-subgroup.
When the first and third alternatives fail, the normal closure is torsion and locally \(p\)-indicable.
It contains an infinite finitely generated subgroup because local finiteness would put it in \(N\).
A bounded exponent would leave only finitely many finite images up to isomorphism by restricted Burnside.
The resulting finite residual would have finite index and a proper subgroup of index \(p\), contradicting the coset action argument in C602.
For a subgroup with no quotient of order \(p\), the integral augmentation identity of C591 v2 supplies \(V_i y_i=y_i\).

The optional-coordinate averages transfer the initial annihilation because they absorb the extra copies of \(F\).
Expanding a word by its successive suffixes keeps the list of left multipliers finite, independent of \(n\).
Grouping identical left multipliers allows each varying right polynomial to enter the last column of a fixed rational representation.
The finite number of entries, coordinates and subsets therefore gives bounded total pivot size.
The conjugates included in \(F_i,D_i\) give \(E'kE=E'k\) and \(zE'=z\) with the indicated orientations.
A generator outside \(N\) yields distinct averaged cosets, so disjoint coordinates give a fixed nonzero row even after multiplication by \(\lambda^{(0)}\).
Its rank contradicts the vanishing deficit after reordering the indices.
When there are no optional coordinates, (10) already forces full rank.

In C595 the limiting ideal gives a rational central idempotent because the traces of the finite \(p\)-power order operators over \(\mathbb Q_p\) are integers.
The nonzero limiting minor bounds the denominators of the rational coordinates of \(ef\), giving the inclusion \(p^{-1}eRF\subseteq eK^q\).
In the consecutive lattices this puts the wraparound coefficients in \(pR\), also for \(q=1\).
Distinct right cosets keep every other coefficient of the same block outside \(N\).
Thus the forbidden row is exactly of type (11), giving (12).

On the \(j\)-th power, expanding the finite factor \(J^j\) multiplies the summed trace by \(|J|^j\) and preserves the identity congruence.
The order of \(J\) is prime to \(p\), excluding a nontrivial projection of the normal locally finite \(p\)-subgroup there.
The distinct last coordinates separate the diagonal copies in one application of (12).
The same denominator bound then holds for all mixed products, survives scalar extension and restricts to any prescribed \(F^{r+1}\) without an index loss.
This is the full quantifier range of \(P^*\).
The geometric expansion uses words of length at most \(k+1\) over a fixed finite set, so the reciprocal series of C601 diverges even after restriction to a coset.
Its algebraic implication gives vanishing on every coset.
Reducing the resulting inverse identity proves stable finiteness over the prime field, and specialization keeps a chosen nonzero defect coefficient invertible in a finite extension.
The same reasoning applies to every positive power.

### Source coverage

I found no unresolved dependency or missing source at the uses checked.
I used the bounded determinant proofs retained in the two source units below, including their finite-tracial normalization and zero-determinant conventions.
I checked the cited project arguments at the indicated steps and compared the applicable earlier findings after the initial inspection.
In particular I used [R698](Yin_R_A0698_v1.md#finding) for the assembly inputs to C747(ii), [R550](Yin_R_A0550_v1.md#finding) and [R551](Yin_R_A0551_v1.md#finding) for the prime-power restricted Burnside statements in C602, and [R549](Yin_R_A0549_v1.md#finding) for the character and valuation inputs to C601(2).
I did not re-audit the original external proofs or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1097_v1.md#statement) | All quantifiers and conclusions of parts 1–3 under their respective hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1097_v1.md#argument) | Whole proof through (4)–(12), including the modular unit and Moore–Penrose cases and specialization of the field. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Summed trace, omitted-zero convention and meaning of evaluation faithfulness at a prime. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant multiplicativity on finite tracial algebras including zero determinants. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Summed logarithm of triangular matrices and unit shears. |
| [Finding](#finding) | [C587 operations](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalization, closure under ring operations and division by the prime using the inverses proved here. |
| [Finding](#finding) | [C587 border](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Affiliated elimination, regular representation over a finite extension and specialization of a defect. |
| [Finding](#finding) | [C748](../../claims/Yin_C_A0748_v1.md#lifting-a-matrix-after-stabilization) | Stabilized commutator identities and integral elementary lifts. |
| [Finding](#finding) | [C747](../../claims/Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) | Part (ii) for the stated group class with \(\mathbb F_p\) coefficients and rational localization. |
| [Finding](#finding) | [C738](../../claims/Yin_C_A0738_v1.md#bounds-preserved-by-conditioning) | Product of range dimensions under external tensor products. |
| [Finding](#finding) | [C761](../../claims/Yin_C_A0761_v1.md#an-integral-substitution-in-commuting-variables) | Laurent polynomial, positivity and binomial argument with the separate exponents and finite-order threshold of (7). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inverses and ranks under the diagonal embeddings. |
| [Finding](#finding) | [C602 subgroups](../../claims/Yin_C_A0602_v1.md#subgroups-used-in-the-proof) | Normal products, restricted Burnside consequence and alternatives for a normal closure in the whole group. |
| [Finding](#finding) | [C602 row](../../claims/Yin_C_A0602_v1.md#keeping-the-annihilator-fixed) | Fixed multipliers, subgroup averages and rank obstruction as adapted in (11). |
| [Finding](#finding) | [C602 final step](../../claims/Yin_C_A0602_v1.md#from-3-to-all-the-rational-relations) | Use of the new row obstruction and a cyclic group of order prime to \(p\) in the simultaneous tests. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | Integral identity (9) from absence of an order-\(p\) quotient. |
| [Finding](#finding) | [C595 idempotent](../../claims/Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Rational coefficients of the central projection for a finite \(p\)-group. |
| [Finding](#finding) | [C595 minor](../../claims/Yin_C_A0595_v1.md#a-consequence-of-unbounded-powers) | Limit ideal, bounded denominators and inclusion (4). |
| [Finding](#finding) | [C595 row](../../claims/Yin_C_A0595_v1.md#a-row-from-consecutive-powers) | Consecutive lattices and the construction of (6) with (11) giving the contradiction here. |
| [Finding](#finding) | [C600 bounds](../../claims/Yin_C_A0600_v1.md#the-simultaneous-bounds) | Quantifiers and independence of lifts in \(P^*\). |
| [Finding](#finding) | [C600 finite test](../../claims/Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test) | One bound on mixed products, extension of scalars and restriction to the prescribed finite subgroup. |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential support bound (7) for a normalized rational expression and its coset restrictions. |
| [Finding](#finding) | [C601](../../claims/Yin_C_A0601_v1.md#statement) | Purely algebraic implication (2) with the divergent series (1) on an arbitrary locally finite \(p\)-group. |
