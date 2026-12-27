---
author: Yin
---

# Independent review of bounded support along a subsequence of powers

## Finding

At 2026-12-27T06:21 UTC I completed an independent review for Yin of the full statement and argument of [C2035 v1, initial decision of 2026-12-27T06:18 UTC](../../claims/Yin_C_A2035_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the parts of C2034, C2033 and C2029 used in the proof.
I had no development discussion, drafts, prior verdict on C2035 or proposed defense.
I then checked the selected decisions and review coverage of the three inputs and the source evidence used for the determinant.

**The argument proves (2) and (3) under (1) for every discrete group and proves (4) with the additional hypotheses stated there.**
I found no unresolved mathematical or source dependency in this scope.

### The two implications in (6)

For each fixed \(z\), the bound for \(zX^{n_j}\) is \(b|\operatorname{supp}z|\).
It therefore applies again to any fixed intermediate vector in a product of the operators in (6).
Taking common periods preserves the form of the coefficients, including after any fixed integer shift since all exponential bases are nonzero.
A left translate by \(s\in L\) replaces each direction \(g\) by \(sgs^{-1}\).
Shifting time by one in either direction preserves eventual expansions, so \(T\) on the quotient by \(E_L\) is injective even when \(X\) has a kernel.

After taking common powers and combining equal directions, a repeated collision \(g_i^m s=f g_l^m t\) at two indices with the same \(s,t,f\) gives \(g_i^u=f g_l^u f^{-1}\) for their positive difference \(u\).
For \(f\in H\) this contradicts separation.
Taking \(f=e\) and enlarging the fixed supports to include right multiplication by \(X^p\) and the extra direction factor gives (7) for every sufficiently large \(m\).

Write \(S=\operatorname{supp}a\).
An edge between input labels \(s,t\) gives \(st^{-1}\in S^{-1}S\).
Thus the quotient of two output labels of one component lies in
\[
 S\left(\bigcup_{q=0}^{b'-1}(S^{-1}S)^q\right)S^{-1},
\]
where \(b'\) bounds the number of input labels.
This is a fixed finite subset of \(H\).
Different components have disjoint possible outputs, so cancellation cannot conceal part of one component in another.
Multiplication by \(a\) is injective on each right coset space and hence on the matrix algebra.
At one sufficiently late selected index the entire contribution of each direction is therefore divisible by \(a\).
Equation (7) carries this forward without further sparsity assumptions.
Centrality lets one remove \(g_i^m\) before dividing.
The inverse on the span of the resulting tail coefficients has a finite union of basis supports, and each coordinate is a fixed linear functional there.
This preserves exponential polynomials.
Right multiplication by a bounded power of \(X\) supplies all residues.

For (8), periodic terms from directions of finite order have exponential polynomial sums on fixed labels.
Two distinct common labels of two infinite rays imply equal nonzero powers by taking their quotient.
Consequently only finitely many labels can be shared across different classes, and within one cyclic coset the opposite signs overlap on a finite interval.
Passing to \(N=pM+r\) converts each complete block to finitely many rays since \(d_i^{pl+t}=d^{a_i l}d_i^t\).
Neither this step nor the quotient comparison requires commuting the original directions.
Shifting the offsets modulo a positive speed changes only boundedly many end terms, each constant or of the required moving form.
Removing all such terms costs a bounded number of labels even if cancellations occur.
If a combined sequence at the largest surviving speed \(a\) is nonzero, choose \(0<\theta<1\) with \(a\theta\) above every smaller surviving speed.
On \(\theta M<l<M\) its labels are distinct and isolated from the other surviving rays for large \(M\).
A recurrence of order \(q\) with both end coefficients nonzero forbids \(q\) consecutive zeros in a nonzero sequence.
Thus the number of surviving labels grows at least linearly in \(M\), contradicting the selected bound.
The end terms give the expansion, and adding or removing a bounded number of summands gives all residues.

The difference of powers formula applies since \(T\) commutes with left translation.
After normalization the first difference is precisely \((\lambda'h')^{-m-1}T^{pm+r}y'\).
The translation preserves support size, and centrality keeps the directions in \(L\) both here and when undoing normalization on a further progression \(M=qt+s\), where \((h')^{qt+s}g^t=((h')^qg)^t(h')^s\).
The finite initial discrepancy is absorbed into the constant term.
This proves the second implication, including the case of an eventually zero forcing term.

### Cyclic spaces and torsion characters

Multiplying a cyclic vector by a fixed nonzero field scalar preserves cyclicity over the splitting field.
The projection of this vector onto every primary summand is nonzero, and invertibility preserves that property at every power.
Grouping by constant ratios therefore gives nonzero vectors in fixed finite-dimensional complex spaces even for repeated roots.

In [C2033's separation argument](../../claims/Yin_C_A2033_v1.md#separating-powers-by-differentiation) the rationally independent weights separate Laurent exponents, and differentiating the monic minimal polynomial of a constant adds no new constants in the finite extension.
For a nonconstant ratio \(\gamma\), conjugating the order \(m\) annihilator of the first space by \(\gamma^n\) gives leading map \(a_m(\partial\gamma/\gamma)^m\) in \(n\).
This is injective on the relevant finite-dimensional space, so a maximal minor stays nonzero for all large \(n\).
Induction gives separation coordinatewise.
The polynomial killing the selected Laurent vector has one root per occurring weight divided by \(n\), hence bounded degree.
The finitely many compositions after conjugation act between fixed finite-dimensional complex spaces.
After separate unit normalizations the limit equation is \(P_*(\partial\beta_i/\beta_i)u_i=0\) with both \(P_*\) and \(u_i\) nonzero.
Thus the logarithmic derivative is constant.
For minimal polynomial degree \(d\) and constant coefficient \(c\), the [coefficient calculation](../../claims/Yin_C_A2033_v1.md#the-roots-have-monomial-powers) gives \(\partial c/c=d\,\partial\beta_i/\beta_i\).
It follows that \(c\) is a scalar monomial and \(\beta_i^d/c\) is constant.
Repeating the resulting factors to cover all primary multiplicities proves (9).
Rank zero reduces to complex linear algebra.

For (10) the coefficient supports generate a countable subgroup, sufficient with \(L\) unchanged.
In each torsion character quotient, group the finitely many labels of a coefficient by their images in \(\overline H\).
The finite torsion projection \(e_\chi\) on their within-class differences satisfies \(e_\chi t=\chi(t)e_\chi\) there and maps to the identity.
It kills each coefficient with zero image.
This proves the claimed localization and shows that nonvanishing depends on finitely many character values.
An injective \(T\) on the quotient stays injective after localization by the criterion for zero fractions.

For nonzero localized \(v\), any \(c+1\) distinct selected indices give a nontrivial polynomial relation on \(v\), hence a finite cyclic space on which \(T\) is invertible.
The projection onto this space need only fix the selected powers.
A single denominator clears the finitely many projected vectors, giving uniformly sparse coordinates.
Their membership in the smaller fraction field forces them into \(\mathbb CH_1\) since multiplication by a nonzero denominator in that ring is injective separately on each coset.
The matrix and cyclicity minors are unchanged there.
Thus (9) applies without any finite generation assumption on all the moving labels.

Lifting a monomial corrects its scalar by the inverse of the character value of the lift.
Vanishing after localization gives a multiplier nonvanishing at that character, also when the localized class is zero and the product is empty.
Compactness gives finitely many such multipliers.
Their sum of adjoint squares has strictly positive identity coefficient in every character image.
A nonzero annihilated element would survive in some torsion character component of a finitely generated subgroup supporting both elements, where the component ring is a Laurent domain.
Extending that character to \(H_t\) contradicts nonvanishing since the smaller torsion-free quotient embeds in \(\overline H\).
The products commute, so multiplying the individual relations by the other factors and the corresponding adjoint multipliers and adding permits both cancellations in (6).

### The induction and its range

The [group action construction](../../claims/Yin_C_A2034_v1.md#intertwiners-indexed-by-a-group-action) uses only finite supports and the intertwining identity.
If a selected power vanishes, all later powers vanish.
When \(I(p,J)\) is empty, the finite support of \(B\) forces \(B_pX^{n_j}=0\) for all sufficiently late \(j\in J\), so the entire tail of the row vanishes.
All thinnings persist on further infinite subsets.
For the lifted identity, equality of old labels at one index holds at every retained index with the same fixed outer labels.
Taking the quotient with the equality at \(j_0\) yields equal conjugated tuples, so each cancellation takes place in one added coordinate, including cancellations at rows outside \(F\).

If \(l\) fails the commutation test for \(i\), recurrence of the lifted preimage on an infinite \(K\) would make every generator of \(A_l(K)\) commute with every coordinate of \(a_i\).
These coordinates generate \(A_i(J')\), contradicting the persistent failure on \(K\), even for \(i=l\).
Testing all of \(I(p,J')\) includes constant preimages outside \(F\).
Projection of recurring lifted preimages then gives
\[
 L((p,a_i),J')\le L(p,J')\le L(p,J).
\]
Thus induction places each discarded entry in the same \(E_L\), where \(L=L(p,J')\), and equal tuples have the same test.
No common period across those entries as \(j\) varies is needed in (10).
The retained differences are central in this \(L\), and the fixed matrix units give at most \(k^2\) fixed vectors per retained position with single-label coefficients.
The one-point action gives (2).
The finite lists of fixed supports and finitely many initial powers imply (3).
Failure of divergence to infinity would supply a bounded subsequence, proving the dichotomy.

### The integral conclusion and sources

For (4), (3) meets the [all-powers hypothesis of C2029](../../claims/Yin_C_A2029_v1.md#all-powers).
Its rational column construction uses injectivity for nonzero separated pieces and the invertible return map.
The [two-index argument](../../claims/Yin_C_A2029_v1.md#two-independent-indices) extends the separated identities by backward recurrence in each index.
Injectivity forces \(D(0,0)=I\), so \(D(-m,-m)\) gives rational inverses of \(X^{pm}\) on a bounded number of labels.
The remaining residues follow by fixed positive powers.

In the commuting splitting \(X^p=BU\), both signs of powers of \(U\) are norm bounded and \(\varepsilon(U)=I\).
The unipotent factors of the algebraic \(B\) have polynomial bounds in both directions.
[Bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) therefore gives zero logarithm for these factors using the normalized trace and then multiplying by \(k\).
The idempotents of \(B\) belong to the complex group ring.
For torsion-free \(G\), [Ope26g, Corollary 1.2(i)](../literature/Ope26g/Yin_U001.md#ope26g-u001) gives their summed traces as the ranks of their augmentations, since only the identity class survives the [support theorem](Yin_R_A0308_v1.md#support-theorem).
The resulting logarithm is \(\log|\det\varepsilon(X)|\), nonnegative by integrality and invertibility.

I checked the scope of [R2001](Yin_R_A2001_v1.md#finding), [R2000](Yin_R_A2000_v1.md#finding) and [R1996](Yin_R_A1996_v1.md#finding) against the three selected versions.
I used the retained source checks for the two external inputs above without a fresh audit of the original papers.
The trace comparison is needed only for (4).
The lower bound covers the stated injective torsion-free class with a sparse subsequence and leaves the general A0006 v2 questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2035 v1 statement](../../claims/Yin_C_A2035_v1.md#statement) | All hypotheses and conclusions (1)–(4), the dichotomy, arbitrary gaps and the class admitting a uniform lower bound. |
| [Finding](#finding) | [C2035 v1 argument](../../claims/Yin_C_A2035_v1.md#argument) | Whole proof (5)–(11), including divisibility, partial sums, scalar extension, character localization, lifting and the subgroup inclusions. |
| [Finding](#finding) | [C2034 v1](../../claims/Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Algebraic steps of (6)–(11), the finite extractions, cancellation by tuples and strict decrease including self-pairs, without the analytic hypotheses. |
| [Finding](#finding) | [C2033 v1](../../claims/Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | Euler separation and monomial powers over a finite splitting field as applied to the cyclic vector after clearing a fixed denominator. |
| [Finding](#finding) | [C2029 v1](../../claims/Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | All-powers result (1), the rational two-index splitting, inverse support bounds and the equality of the summed and augmented logarithms. |
