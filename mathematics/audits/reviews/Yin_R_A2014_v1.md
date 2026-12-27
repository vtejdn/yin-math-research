---
author: Yin
---

# Central localization and the dimensions of projective classes

## Finding

At 2026-12-27 07:27 UTC I independently reviewed the full [C2047 v1 submission](../../claims/Yin_C_A2047_v1.md#decision-initial) of 07:24 UTC for Yin.
I was assigned a separate context and took no part in developing the proof.
I formed my mathematical judgment from the fixed statement and argument, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs, without development dialogue, drafts or prior findings on C2047.
I then checked the decisions and review coverage of the inputs, including the applicable findings for [C2041](Yin_R_A2008_v1.md#finding), [C424](Yin_R_A0366_v1.md#formal-vertex-localization), [C457](Yin_R_A0399_v1.md#abelian-denominators) and [C2045](Yin_R_A2012_v1.md#finding).
I find the statement and argument correct, including the example, with no unresolved source issue for these uses.
The regular rank argument assumes (4), and the sufficient integrality conditions leave the unrestricted Task open.

### Descent

Each nonzero central denominator acts injectively with dense range on each copy of the subgroup regular space, since a nonzero Laurent polynomial vanishes on a Haar null set.
The resulting affiliated inverse commutes with the group.
Clearing a common denominator thus both reflects equality in \(T\) and preserves the free coset bases over the localized subgroup rings.
In particular (1) makes \(T_E\) a domain of dimension \([E:Z]\) over \(K\).
Multiplication by any nonzero member is injective and hence surjective, even when \(Z\) is not saturated in \(E\).

At a finite stage a product of commuting factors is invertible exactly when every factor is invertible, since each factor commutes with the inverse of the product.
The finite stage needs no adjoint closure.
Over \(T_{H_i}\), localization of the Laurent resolutions used in C2041 bounds projective dimension, and Noetherianity gives finite projective resolutions for finitely generated modules.
Consequently truncations preserve perfect complexes with cohomology killed by powers of \(p_i\).
The cone of \(p_i\) generates these complexes by the triangles for powers, tensoring with perfect objects, splitting off a module on which a power acts as zero, and taking the truncation filtration.

For induction on left modules, the summand in (5) maps to the double coset summand by \(b\otimes m\mapsto bg\otimes m\).
Transport by \(g^{-1}\) on \(E\) fixes \(Z\), so this is balanced also on the central fractions.
Representatives for \(H_i/E\) index both direct sums of copies of the fiber, proving the identification.
Each extra summand is free over \(T_{H_i}\) by a vector space basis over \(T_E\).
A map from the \(p_i\)-power torsion source therefore has zero projection to every extra summand, including for an infinite family of double cosets.
Adjunction leaves exactly the original maps on the matching identity summand.
The mapping spaces on these modules are discrete by vanishing of negative Ext.

Induction is exact and preserves perfect objects by freeness and extension of finite projectives.
The finite direct sum inherits the bounded \(t\)-structures, and the target is thick in the perfect category.
All shifts of the generating cones lie in the image, so finite colimits and retracts suffice.
I checked Burklund and Levy, arXiv v1, Theorem 1.3 and Definition 3.4 with Remark 3.7, and accept the theorem at this scope without a new audit of its proof.
The vanishing of \(K_{-1}\) applies to the target.
C424 (2) applies with ordinary ring \(T\) and the remaining one-by-one matrices.
Its splitting through the idempotent-completed quotient uses neither stable flatness nor injectivity of evaluation.
This gives surjectivity, also immediate if all inversions are vacuous.
The full localization has the filtered colimit property even for noninjective transition maps.
A finite matrix and its idempotence relations descend to a common stage, which suffices for generators of \(K_0\).
The two dimension images coincide by composition into \(U\).

### The trace without a boundedness hypothesis

I checked the use of C457 before its bounded specialization.
Two conjugate lifts over the same \(q\) have central ratio of \(a\)-th power one, hence agree.
This makes the weight of a closed word in the class functional invariant under rotation.
The finite coefficient reduction of C457 preserves a selected nonzero coefficient or the nonzero minor witnessing nonproportionality, and the prime avoids all relevant orders.
For \(N\) a power of this prime congruent to one modulo these orders, every nonconstant orbit has size divisible by the prime.
A fixed word repeats a diagonal matrix entry and one label.
Infinite-order labels still have infinite order after powering.
The surviving factor for \(q\in C\) is \((u_qv_q^{-1})^N(v_q^a)^{(N-1)/a}\), as required in (6).
A nonzero reduced class sum would then have each coordinate valuation equal to minus the corresponding exponent of \(v_q^a\) divided by \(a\).
For \(a>1\) this gives \(v_q^a=b^a\) in \(Z\) for some \(b\in Z\), contradicting torsion-freeness via \(v_qb^{-1}\).
For the identity class a nonzero reduced sum has finite multiplicative order and is constant, contradicting any preserved nonproportionality.
This part uses only idempotence.

Write \(r(P)\) for the orthogonal projection onto the closure of the range.
On the central cut \(e_n\), the inverse of the common denominator is bounded by \(n\), and \(r(e_nP)=e_nr(P)\) by the central direct sum decomposition.
For \(B=e_nP\) and \(r=r(B)\), the identities \(rB=B\) and \(Br=r\) give equal traces.
All bounded nonidentity coset terms have zero trace since their Fourier supports miss the identity.
Thus
\[
  \mathrm t(e_nr(P))=\mathrm t(e_nP)=c_P\tau(e_n).
\]
Normality on projections and \(e_n\uparrow I\) prove the dimension formula without taking an unbounded trace.
Adjunction of rows exchanges the two supports, which have equal trace by polar decomposition.

### Specializations and quantifiers

Both substitutions can be made over \(\mathbb CZ[f^{-1}]\) on the finite coefficients involved.
A torsion character avoiding \(f\) exists by density, including for trivial \(Z\).
In \(\mathbb C[G/N]\) the central corner absorbs the factor \(u_xu_yu_{xy}^{-1}\) by its character.
Only \(u_1N\) can have its translate by \(D\) meet the identity, with coefficient \(1/|D|\) from \(e_\chi\).
I checked Burger and Valette, journal pp. 219–220 and 225, against BV98b U001.
Corollary 1.2 applies to the summed matrix trace for any group, with factor \(|H|/n\) in the source's reduction to a finite group summand of degree \(n\).
I accept this input without a new proof check of the scalar theorem.
It yields \(c_P/|D|\in\mathbb Q\), hence rationality of \(c_P\).

In (7), \(\rho(u_x)\rho(u_y)=\chi(u_xu_yu_{xy}^{-1})\rho(u_{xy})\) proves multiplicativity even for nonunitary \(\rho\).
The class contribution is \(f_C(\chi)\operatorname{Tr}\rho(v_q)\) because the lifts used in each class are conjugate.
This leaves \(d c_P\) at the identity and zero on all other finite-order classes.
I checked the statement of Ope26g, 24 September 2026, p. 3, and rely on R308 for the necessary proof of Theorem 1.1.
It kills the infinite-order classes of the ordinary group ring of \(Q\), allowing torsion in \(Q\).
Only finitely many classes contribute before cancellation.
Their sum is the trace of the augmented idempotent, an integer.

For a difference of two projective classes, the product of clearing denominators works simultaneously for every allowed representation.
Each prime dividing a reduced denominator of \(c\) would have to divide every such \(d\).
To exclude a given prime \(p\), use a product of finite quotients of orders coprime to \(p\) to separate all the distinct support labels of \(f\).
The image \(F\) still has order coprime to \(p\) and \(f\) has nonzero image in \(\mathbb CD\), where \(D\) is the image of \(Z\).
Finite Fourier inversion supplies a character at which this element is nonzero.
The left representation on \(e_\chi\mathbb CF\) has scalar central action and a basis indexed by \(F/D\), so its dimension has the required divisibility property.
A singleton support allows the trivial quotient.

### Equation and example

Taking adjoints of the entries of (4) gives sums on left cosets, including those for \(Z\).
In C2041 (7) each transfer uses only an intersection subgroup of the groups already allowed.
Its field maps into both corresponding fields and the maps agree in \(S\) by uniqueness of inverses.
The full inverted family is adjoint closed, so the equality returns to (4) in \(S\).
For \(P=I-CA\), \(PA^*=0\) gives \(PP^*=P\), hence \(P=P^*\) and \(P^2=P\).
In \(U\), \(AP=0\) and \(P\) fixes the kernel of \(A\), so the complement has dimension \(\operatorname{rk} A\) with the summed trace on the \(k\) input coordinates.
C2045 applies with \(L=AA^*\), \(B=A^*\), \((a,c,d)=(l,l,k)\) and label bound \(s^2+s\) for \(s\) bounding the support of \(A\).
Its reconstruction retains the prescribed right cosets, whose subgroup fields embed in their parent fields.
The radius uses the number of cosets, which may exceed the number of listed subgroups.

In the amalgam, retraction embeds the central copy of \(Z\), and the free product quotient is torsion-free by cyclic reduction.
The two distinct cyclic factors have trivial intersections with one another's conjugates and with their own conjugates outside their respective factors.
Taking preimages gives exactly (1).
Every one-dimensional character sends the commutator \(z\) to \(1\), while reduction of the retraction modulo \(q^n\) has image of order \(q^{3n}\) and detects \(z^b\) for \(q^n\nmid b\).
For conjugation by \(y\) the intersection and its saturation in \(H_1\) are \(Z\).
Both generators of the earlier ideal test reduce to the same nonunit \(z+z^{-1}-2\) in the conjugate subgroup ring, vanishing at augmentation.
This verifies the claimed distinction without a hypothesis on ranks over \(B\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2047_v1.md#statement) | All hypotheses and conclusions (1)–(4), the finite group criterion and the finite ball application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2047_v1.md#argument) | Whole proof, including (5)–(7), the trace on arbitrary idempotents, both specializations, lifting and the amalgam example. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Induction and the heart, actual intersection transfers, the formal projection, support traces and the earlier ideal test. |
| [Finding](#finding) | [C424](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Cokernel injection (2) for the ordinary central localization and finite inversion sets. |
| [Finding](#finding) | [BL23 Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group for the target of induction under the checked hypotheses. |
| [Finding](#finding) | [C457](../../claims/Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Algebraic class calculation (3)–(4) before the bounded specialization. |
| [Finding](#finding) | [BV98b U001](../literature/BV98b/Yin_U001.md#bv98b-u001) | Corollary 1.2 and the matrix trace normalization for the finite central corner in the group algebra of \(G/N\). |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Theorem 1.1 on infinite-order classes of \(Q\) for the algebraic matrix (7). |
| [Finding](#finding) | [R308](Yin_R_A0308_v1.md#support-theorem) | Independent proof coverage of Theorem 1.1 for every discrete group at the stated edition. |
| [Finding](#finding) | [C2045](../../claims/Yin_C_A2045_v1.md#decision-reviewed-local-fractions) | Recovery of (4) on the prescribed cosets with the indicated dimensions and support bound. |
| [Finding](#finding) | [BL23 p. 8](../../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Definition 3.4 and Remark 3.7 clarify generation by finite colimits and retracts. |
