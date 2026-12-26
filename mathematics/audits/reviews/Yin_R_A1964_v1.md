---
author: Yin
---

# Cyclic traces on words in an inverse and its adjoint

## Finding

At 2026-12-26T19:22 UTC I independently checked the full statement and argument of [C1997 v1](../../claims/Yin_C_A1997_v1.md#decision-initial) for Yin.
I find the proof correct, including the opposite signs, the uniform estimates in (1), the Banach algebra realization and the conditional conclusion about least size.
I took no part in developing the proof.
In an isolated context I used the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract), the instructions and the applicable rules.
I formed my mathematical judgment before consulting the selected decisions and review coverage of the inputs.
I received no prior review of C1997, development dialogue, drafts or strategy materials.

### Rank and the four splittings

I checked the construction against [C1992](../../claims/Yin_C_A1992_v1.md#construction-and-preservation-of-rank).
The disjoint free letters of the two triangular multipliers distinguish every input position within each output entry, even for an identity label.
Thus primitive normalization gives the integral coefficient identities (7) of C1992, including for \(n=1\).
In the forest of each signed sum, the children at one forward output have total squared mass at least the parent's squared mass divided by \(k-1\) for any kernel vector.
There are at least \(k-1\) such outputs with disjoint children.
Iteration excludes a nonzero square-summable vector, also for the adjoint.
Consequently \(\overline{\operatorname{im}(AV)}=\overline{\operatorname{im}A}\) and \(\ker(UAV)=\ker(AV)\).
The coset decomposition preserves the identity trace, and the balanced signs give zero augmentation.

For the adjoint the exchanged and inverted letters put \(A_{ba}(g^{-1})\) between \(v_{ar}^{-1}\) and \(u_{bs}^{-1}\), with sign \(\sigma_r\sigma_s\).
The corresponding change in \(l\) preserves the coefficient identity.
Each switched sampling set avoids the single possible cancellation and still has \(M\) elements.
Unique reading of the two letters and intervening group element then gives both left inverses for \(L_0,R_0\).
In degree zero the two letter patterns are disjoint for opposite signs.
For matching signs C1992 (11) with both sets \(S_0\) subtracts \(Y_{11}(e)I\) from \(X\) in the first component.
The second initially subtracts \(X_{11}(e)I\) from \(Y\), then adds \((X_{11}(e)-Y_{11}(e))I\), as required for (4).

For degree one the second signed letter of an appended word is \(u^\delta\), distinct from \(v^\epsilon\) even when it is its inverse.
In higher degrees a nonempty remainder after prefix removal preserves the suffix restriction, and an allowed suffix preserves the prefix sampling set.
This includes a nonidentity remainder in \(H\).
At the empty remainder with equal signs the two boundary letter types cannot cancel.
For opposite signs I checked (5) at an appended suffix \(u^\delta_{ar}g v^\delta_{js}\) in row \(b\).
The forbidden prefix index exists in \(S_0\) exactly when \(a=b\) and \(r\in S_0\).
The switch then replaces the whole average at \(e\) by the \(S_1\) average, so the difference at this position is the corresponding coefficient of \(R_0\Delta X\).
Elsewhere it is zero.
On \(P_2\) both averages are admissible, both recover \(Y\) on \(L_0Y\), and only the empty remainder can contribute on \(R_0X\).
Their difference therefore gives \(P_2R_0\Delta X\).
The absence of a row restriction on \(P_2\) retains every sample of \(D_R\) at \(e\), giving \(D_RP_2R_0\Delta X=\Delta X\).
Thus \(EZ\) cancels the entire error in \(-D_L Z\) for \(Z=\partial_0(X,Y)\).
The resulting \(Y'=Y-R_0D_LX\) gives \(Z+L_0Y'=R_0(X-L_0D_LX)\) by commutation in highest degree, proving (4).

Every lower term loses at least two letters relative to highest degree.
The scalar part drops out of \(J-J_0\), so \(K_0\) lowers degree by at least two.
The series for \((I+K_0)^{-1}\) terminates on each input and preserves \(\operatorname{im}J\) since \(K_0J=Js_0J-J\).
Consequently \(I-H_{\epsilon\delta}\partial\) takes values in \(\operatorname{im}J\) and fixes \(\ker\partial\).
This proves (2) and \(\partial H_{\epsilon\delta}\partial=\partial\).
Taking \(M=1\) uses no division, even over rings with zero divisors.

### Consistency and cost of cyclic reduction

At one position (2) reduces agreement to the double factor \(B_\epsilon T B_\delta\) and the equal-sign scalar.
Erasing both symbols at the double factor gives the same product through \(T\), up to a cyclic permutation if the circle is exhausted.
With a single symbol the required identity is \(t(B_\epsilon T)=t(TB_\epsilon)\).
The scalar commutes with the remaining equal symbol.
Comparison with the zero factorization also handles a kernel on either side separately.
Two positions aiming at the same symbol give \(X B_\delta Y\) in either order.
For distinct symbols the first merger can only multiply the other prescribed coefficient on the side away from its targeted symbol.
Both orders therefore agree by associativity and terminal cyclicity.
The projections split each coefficient module over \(K\), so multilinearity specifies the value everywhere once it is set to zero on the product of the complementary spaces.
Rotation preserves the ordered adjacent signs.
Joining the ends in the order \(X_m X_0\) gives cyclicity on ordinary words and the reductions annihilate both relations in every surrounding word.
Pairing with \(E_{ji}g^{-1}\) recovers entry \(ij\) at \(g\), proving injectivity on \(\mathcal R\).

For \(s=1,q\) and the respective weights, each length change in an extraction is bounded independently of \(k\).
Bounded reuse of samples and an average over \(M^2\) pairs give norm \(O(M^{-2/s})\), also for the restricted averages and the degree zero formulas.
Here \(M>k/9\) suffices for both bases.
The uncancelled maps cost \(O(k^{2/s})\) by unique reading.
In \(E\) the two extractions against one such multiplication leave \(O(k^{-2/s})\), giving the same order for \(h\) and the matrix component of \(s_0\).
In a lower term the first applied letter must cancel.
Disjoint input restrictions with multiplicity at most \(k\) per output cost \(O(k^{1-1/s})\), and the other letter sum costs \(O(k^{1/s})\) since \(s<2\).
Hence \(\|K_0\|=O(k^{1-2/s})\) tends to zero, also for the increasing weight at \(s=1\).
This yields (3) simultaneously for the finitely many choices.
The locally finite inverse and all subsequent reductions introduce only powers of the chosen base in denominators on integral words.

Each surviving branch has \(m\) erasures and at most \(m+(m-1)\) complementary projections, since only a merger can reset a projected coefficient.
Translation by \(g\) on either side changes the decreasing weight by at most \(D^{|g|}\), and a matrix unit selects a single row or column.
Thus a marked product keeps its \(q\)-norm bound against the other factor's increasing weighted \(1\)-norm, including when the marked factor was extracted.
The terminal trace costs at most \(n^{1/p}\) by Hölder.
The ternary tree has at most \(3^{3m}\) leaves, giving the first estimate in (1), and all unweighted \(1\)-norms give the second.
Duality reverses the weight in one variable.
Joint summability would force each translated pair of coefficient tests in the finite expansion of \(z_+ B(gI)z_+B(g^{-1}I)\) to tend to zero, contradicting trace \(n\).

### The corner and the scope of the conclusion

Adjoint reversal preserves both estimates with the mark transported, and averaging preserves dyadic values.
Concatenation bounds the product cost, and (1) after joining ends bounds the trace by every representation cost, including \(m=0\) by the elementary bound for \(t\).
The trace therefore passes to the separated completion.
In the corner, trace one and cost one force \(\|\pi\|=\|\tau\|=1\), and the group unitaries and their inverses have norm one.
The identity \(\sum_j E_{j1}E_{1j}=I\) gives multiplicativity of the matrix representation and recovery of the original trace by summing diagonal corner traces.
The cost of \(E_{1i}z_\epsilon E_{j1}\) is at most \(Ck^{-2}\).
The product \(z_+z_-\) is selfadjoint and inverts \(B^*B\), whose regular kernel is \(\ker B\).
Inserting the identity between the symbols costs only its fixed norm in (1).

Positivity would give Bessel's bound by subtracting each finite orthogonal expansion.
For \(c_y(g)=\tau((g^{-1}\pi)y)\) one has \(c_{(h\pi)y}(g)=c_y(h^{-1}g)\), so the inverse equations would give actual square-summable preimages of all identity columns.
Right translates span a dense subspace, forcing full rank.
Hermitian symmetry and cyclicity give \(c_{y^*}(g^{-1})=\overline{c_y(g)}\), so a convolution rule at the identity for \(y^*y\) would already impose this summability.

I checked the selected [C1992 review](Yin_R_A1959_v1.md#finding) for the construction and least-size implication.
Its comparison with C1401 supplies no premise here.
The contrapositive of [C96 part 2](../../claims/Yin_C_A0096_v1.md#statement) allows a rational failure on a finite direct power, still torsion-free.
I used the source check in [R132](Yin_R_A0132_v1.md#whole-finding) for the rational division-closure criterion without re-auditing the external proof.
The [C892 size argument](../../claims/Yin_C_A0892_v1.md#the-size-of-the-witness) covered by [R849](Yin_R_A0849_v1.md#finding) uses only rational submatrices and the adjoint when applied to a rational witness.
At rank \(j+\theta\), \(0<\theta<1\), deleting a column leaves integer rank \(j\).
Discarding zero increments in the preceding columns preserves the closed range by faithfulness, so \(j\) retained columns and the last one attain the original rank.
Least size forces \(j+1\) columns, also for \(j=0\), and the adjoint gives the same row count.
The nullity is \(1-\theta\).
Restriction to the generated subgroup and free extension preserve torsion-freeness and rank.
For an involution \(h\ne e\) the kernel projection of \(1+h\) is \((1-h)/2\) of trace \(1/2\).
The stated construction may depend on \(p,R\) and supplies no positivity or resolution of A0001.
I found no missing source input in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1997 statement](../../claims/Yin_C_A1997_v1.md#statement) | All ring, rank, sign and parameter quantifiers, both bounds, separate summability, the Banach realization, positivity and least size. |
| [Finding](#finding) | [C1997 argument](../../claims/Yin_C_A1997_v1.md#argument) | Whole proof including cyclic consistency, both identities in (5), the inverse series, uniform estimates, the matrix corner and the fractional-rank consequence. |
| [Finding](#finding) | [C1992](../../claims/Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Integral rank-preserving construction, equal-sign degree zero identity, extraction and cancellation estimates with the changes checked above, and the conditional least rational size. |
