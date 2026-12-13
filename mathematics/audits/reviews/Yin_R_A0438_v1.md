---
author: Yin
---

# Independent review of the field of definition of regular ranks and scalar recovery on direct powers

## Finding

At 2026-12-13T21:15 UTC I concluded for Yin that the complete [argument](../../claims/Yin_C_A0496_v1.md#argument) establishes all three parts of the [statement](../../claims/Yin_C_A0496_v1.md#statement) in the [initial decision of 2026-12-13T21:10 UTC](../../claims/Yin_C_A0496_v1.md#decision-initial).
The unfiltered worktree file had Git blob hash `8d2d90c1a0636725e8ed7dd8058bffb5b27189fb`.
I worked in a separate agent context and took no part in development or repair.
I received the candidate locator and hash, the scope and the review instructions without the proposer's dialogue, defenses or prior conclusions on C496.
I formed my first findings from the candidate, the contracts and the mathematical inputs before consulting the earlier proof reviews of those inputs.
I found no unresolved premise in the stated implications.
The scalar inclusion (4), individual determinant class and the lower bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) remain undecided by this proof.

### Scalars, relations and fractions

Every nonzero scalar of \(D(J)\) has its actual inverse in \(D(J)\), regardless of whether all nonzero elements are units.
Conjugation in the group basis preserves the closures of sums and products and carries the graph of an inverse to the graph of the conjugate inverse.
It thus fixes the rational division closure pointwise.
Applying it to (1) and subtracting gives \(c_i=\overline{c_i}\) by complex independence.
The one-term relation with \(x_1=1\) accounts for \(F(J)\).

I checked [Lück and Linnell, arXiv:1602.06906v3, §§2.1–2.2, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), including Definition 2.2 and Theorem 2.3(3).
Inversion of the group basis changes left convolution on columns into right multiplication on rows after transposition and inversion of group labels.
The kernel projection has the same summed trace, and rank is the input size minus this trace.
The criterion therefore applies on the given torsion-free group for both \(\mathbb Q\) and \(\mathbb C\).
In a matrix over the resulting complex division ring, invertible row and column operations preserve affiliated rank by the two rank inequalities obtained using each operation and its inverse.
The number of pivots computes that rank and tests invertibility for square matrices.
The rational division closure lies in the complex one and contains each actual inverse of its nonzero elements.

For (5), expand a finite list in a complex basis chosen from the same list, with the empty basis allowed for a zero list.
Every coefficient in this expansion belongs to \(E(J)\).
Consequently all relations are preserved in both directions, and centrality of scalars gives multiplicativity.
If \(E(J)=F(J)\), these very expansions can be performed in the first factor of the tensor product over \(F(J)\).
The coefficients left in the second factor then vanish for a tensor with zero product image.
Injectivity over \(F(J)\) is used only with this equality established.

For \(a,b\ne0\) the finite list of scalars in both presentations puts \(a,b\) in \(V_1\).
Centrality gives \(V_1 V_n\subseteq V_{n+1}\) and \(V_n V_1\subseteq V_{n+1}\).
The dimensions start at one and are polynomially bounded above, so some consecutive pair satisfies \(\dim V_{n+1}<2\dim V_n\).
The right linear map \((u,v)\mapsto au-bv\) then has nonzero kernel, and the domain property forces both entries of a nonzero solution to be nonzero.
On left spaces the map \((u,v)\mapsto ua-vb\) gives the other Ore condition.
This proof requires only finitely many coefficients for each pair in the full span.
For \(bu=dv\ne0\), equality \(ab^{-1}=cd^{-1}\) is equivalent to \(au=cv\).
For \(bu=cv\ne0\), the product \(ab^{-1}cd^{-1}\) is \(au(dv)^{-1}\).
These tests establish closure and extension of (5) to the fractions inside \(D_{\mathbb C}(J)\).
This division subring contains \(\mathbb CJ\), so minimality of the actual division closure gives equality.
Induction over the inverse gates now preserves definedness and output rank, with no adjoint applied to a transported scalar.

### Rank tests and descent

The diagonal, triangular and bordered constructions of C7 v10 use only actual inverses in building \(uA^{-1}v\).
For the sign in (6) the Schur complement is \(u(t)A^{-1}v=y-\sum_i t_i x_i\).
The pivot contributes its size, and faithfulness makes the remaining rank zero exactly at \(c\).
This proves necessity in (2) for every generating coordinate.
With \(x_1=1\) every other parameter gives a nonzero scalar and hence full rank, even without integrality or soficity.

The coefficients of a polynomial matrix over \(\mathbb QJ\) are bounded and the parameters commute, as required by C128.
For a rank sublevel invariant under (2), transporting a polynomial and a point together transports its value, so the space of vanishing polynomials in each bounded degree is invariant.
Coefficient automorphisms preserve the ordered pivots and normalized entries of its reduced row echelon basis.
Uniqueness therefore fixes every entry.
For any intermediate field \(L\), separability moves an algebraic element outside \(L\) to a different conjugate, and translation in a transcendence basis moves a transcendental one.
Both maps extend to automorphisms of \(\mathbb C\) fixing \(L\).
Taking \(L=E(J)\) gives equations over that field in all degrees, and complex closedness recovers the sublevel from those equations.
Conversely, an \(L\)-defined singleton in (6) forces every coordinate into \(L\).

For a square output \(T\) of size \(d\), a nonzero affiliated kernel of \(T-\lambda\) entails fewer than \(d\) pivots and hence a nonzero right kernel column over \(D_{\mathbb C}(J)\).
In a right linear relation among columns at distinct eigenvalues, a scalar interpolation polynomial in \(T\) isolates each term because its coefficients are central.
Thus there are at most \(d\) eigenvalues.
The automorphisms fixing \(K E(J)\) fix the output and permute these eigenvalues.
Any element transcendental over that compositum can be included in a transcendence basis.
Its integer translations give infinitely many images, proving the claimed algebraicity.

### The center and direct powers

In the ICC case a central element of \(D(J)\) commutes with every group unitary, hence its bounded transform does too.
Its square-summable coefficients vanish on every infinite conjugacy class.
The inverse transform recovers a scalar, proving that the center is \(F(J)\).
In a shortest dependence of \(F(J)\)-independent scalars over \(D(J)\), normalizing the first coefficient is legitimate by the division property.
Commuting with each \(b\in D(J)\) removes the first term and forces every remaining coefficient into the center.
This contradicts independence over \(F(J)\).
Expanding \(1,c_1,\ldots,c_m\) in an \(F(J)\)-basis starting at \(1\) now forces every other component in (1) to give a zero complex combination of the \(x_i\).
Hence \(E(J)=F(J)\).
No normality of a subgroup or local indicability is required.

After clearing rational denominators, C96 applies to every \(G^j\) since all \((G^j)^r\) occur among the assumed powers.
Right coset decomposition replicates operators and their kernels under any subgroup inclusion.
It preserves the identity-coset trace and reflects invertibility in the affiliated algebra by the kernel criterion.
Finite expressions, including all their inverse tests, and finite relations on \(H\) therefore come from a common finite power.
The two increasing unions for \(E(H)\) and \(F(H)\) follow, since field operations also involve only finitely many elements.

For the row \(X=(x_1,\ldots,x_m)\), the bounded clearing factor \(h=(1+XX^*)^{-1/2}\) has an affiliated inverse and \((hX)(hX)^*=XX^*(1+XX^*)^{-1}\le1\).
The \(hx_i\) remain independent on the identity vector by faithfulness.
The squared norm of their alternating tensor is \(m!\) times their positive Gram determinant.
The factor \(h\) need not lie in the rational division closure.
The original alternating sum does lie there by the coordinate inclusions, and its nonvanishing makes it a unit in \(D(G^{jm})\).
Inserting \(y\) at position \(i\) leaves only the \(c_i x_i\) term by alternation.
Right division recovers \(c_i\) in \(F(G^{jm})\), also for \(m=1\) or \(c_i=0\).
Together with \(F\subseteq E\) this gives (3), the tensor embedding on \(H\) and the simultaneous field and automorphism assertions by part 1.

### Algebraic constants and determinant class

Algebraic coefficients in a pencil are obtained by specializing additional parameters of a rational polynomial matrix.
If \(F_\infty\subseteq\overline{\mathbb Q}\), any strict loss from the supremum would put the parameter in a proper one-variable closed set over \(\overline{\mathbb Q}\), which excludes transcendental points.
For each fixed \(j\ge1\), one-parameter maximality on all powers supplies precisely \(P(G^{j2^r})\) for every \(r\ge0\) in C489.
Its first two parts give (1) there and the field conclusions, including agreement of embeddings on the algebraic constants in their domain and the restriction to actual inverses.
For a single transcendental parameter \(V_a=\mathbb C\), giving the converse maximality assertion.
The rational pencil (6) rules out a transcendental member of any \(F(G^j)\) under that assertion.

For (4), the finite rational expression for a scalar uses a finitely generated subgroup \(J_0\).
The free product with two infinite cyclic factors is torsion-free by cyclic reduction.
For each nonidentity word choose a cyclic generator \(a\) whose factor does not contain the word.
After stripping the two outer powers of \(a\) the nonempty remainder begins and ends outside that factor.
Conjugation by \(a^n\) gives distinct outer exponents, hence infinitely many conjugates.
The embedding preserves the scalar and all inverse tests, proving equivalence with the inclusion for every torsion-free group.

If complex strong Atiyah holds throughout this class, part 2 applies to every group in it and all its powers without a determinant hypothesis.
If it fails, C491 supplies a projection of trace \(1/2\) in the rational division closure on a finitely generated torsion-free group.
Its part 3 thus applies under \(\mathsf{DC}_{\rm tf}\) and gives both rank assertions throughout the class.
The singleton pencil then forces (4) without using a division-ring hypothesis.
Consequently simultaneous failure of (4) and complex strong Atiyah forces failure of \(\mathsf{DC}_{\rm tf}\).
The unconditional comparison in C461 then gives an injective positive integral Gram matrix of determinant zero within the torsion-free class.
Taking the subgroup generated by the supports of the entries of its Gram factor preserves the factorization, injectivity and spectral measure.
The group may change.

### Sources and limits

I accept the division-closure criterion at statement and applicability level without a new audit of its original proof.
I used the source units to check the closure definition in MSY23 and the comparison with JZLA20, §6, in particular Corollaries 6.10–6.12.
The latter's identification of the original coefficient field uses local indicability.
The sofic calculation of C7 v10 and the locally indicable case serve as comparisons only.
I found no missing substantive source input for the deductions here.
I did not repeat the author's literature search or assess priority.

I compared the unchanged realization and fixed-field arguments with [R20 v10](Yin_R_A0020_v10.md#whole-finding), the affiliated tensor and coefficient arguments with [R132](Yin_R_A0132_v1.md#whole-finding) and the interpolation step with [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support).
I used [R431](Yin_R_A0431_v1.md#finding), [R433](Yin_R_A0433_v1.md#finding) and [R403](Yin_R_A0403_v1.md#uniform-nullities) for the unchanged underlying induction, circuit construction and determinant comparison at their recorded scopes.
I checked their hypotheses and applications here without repeating those entire reviews.
This finding covers C496 alone and gives no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0496_v1.md#decision-initial) | Fixed candidate of 2026-12-13T21:10 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0496_v1.md#statement) | All three parts, the unconditional field inclusions, hypotheses on powers and both determinant implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0496_v1.md#argument) | Whole proof including (1)–(6), both Ore conditions, descent, eigenvalues, ICC, coordinate recovery and the two cases for strong Atiyah. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Division closure, coefficient transfer on all powers, affiliated alternating tensors and finite-dimensional multiplication. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Realization and fixed field without soficity, and the separate sofic comparison. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex closedness for rectangular polynomial matrices with bounded group-ring coefficients. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Parts 1 and 2 at each power, including agreement on algebraic constants and actual rational inverses. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection from failure of complex strong Atiyah and part 3 under individual torsion-free determinant class. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unconditional reduction within the torsion-free class to injective positive integral Gram matrices. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#the-actual-analytic-division-ring-and-the-consequences-in-section-6) | Comparison to the locally indicable scalar, center and tensor extension results only. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Actual scalar inverse closure in a specified ambient ring. |
| [Finding](#finding) | [Lück and Linnell](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) | arXiv v3, pp. 9–10, Definition 2.2 and Theorem 2.3(3) for rational and complex coefficients. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free groups, left convolution, rectangular matrices and summed kernel trace. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, individual torsion-free assertion and scope comparison only. |
