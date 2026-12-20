---
author: Yin
---

# Independent review of the labels in a rank-one boundary

## Finding

At 2026-12-20T12:20 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0942_v1.md#statement) and [argument](../../claims/Yin_C_A0942_v1.md#argument) of C942 v1 under the [open decision](../../claims/Yin_C_A0942_v1.md#decision-initial) of 2026-12-20T12:16 UTC.
I worked in a separate agent context and took no part in proof development.
I formed my findings from the claim, its mathematical inputs and the relevant contract scopes, without proposer dialogue, author defenses or previous findings on C942.
I compared the reviews of dependencies at their recorded scopes, including [R899](Yin_R_A0899_v1.md#finding) after checking C941 directly.

**Mathematical conclusion.**
The proof establishes (4) and (5) for every solution on the given finite marking, both class-level implications and the extra tail assertion for every nonzero complex combination of the free components on the constructed marking.
I found no unresolved implication.
The construction may change the group.
It neither produces a counterexample unconditionally nor excludes the required tails.
This finding gives no Task completion verdict.

### Orbit restrictions and the closed span

For a simple tensor \(x\otimes y\) the orbit norm is bounded by \(\|x\|_2\|y\|_2\) since the two right shifts are permutations.
Finite sums suffice for every tensor restricted here.
Simultaneous translation by \(r\) replaces \((gj,gk)\) by \((r^{-1}gj,r^{-1}gk)\).
Thus \(R_{j,k}\) intertwines the action with \(\lambda_r\), and the divergence uses \(r=s^{-1}\).

By the [cyclic support calculation](../../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking), the closed left spans of the positive elements are \(Hp,Hq\).
Inversion conjugates right multiplication by \(p\) to left convolution with coefficients \(p(g^{-1},e)=p(g,e)\) by self-adjointness and reality.
The same applies to \(q\), and conjugation preserves \(qH\).
Thus the translates \(a(gj),b(gk)\) separately span dense subspaces of \(pH,qH\).
Their pointwise products have sum zero because \(qH\) is invariant under conjugation and orthogonal to \(pH\).

The bilinear form with multiplier \(h\) has norm at most \(\|h\|_\infty\), so annihilation for the independent indices \(j,k\) gives \(qM_hp=0\) on the full spaces.
Complex linear transposition gives \(pM_hq=0\) even for complex \(h\).
By the [matrix entry test](../../claims/Yin_C_A0935_v1.md#coordinate-blocks), commutation implies \(h(sg)=h(g)\) whenever \(p(s,e)\ne0\).
Condition (1) makes this annihilator exactly the constants.
Separation of closed subspaces by continuous functionals, with the bilinear \(\ell^1,\ell^\infty\) duality, therefore gives precisely (6) in norm.

### The deterministic criterion and coset sums

The factor \(K\), real proper projection, free letter, parameter and positive weights in the first assertion are exactly those of [C941](../../claims/Yin_C_A0941_v1.md#decision-reviewed-finite-diagonal-orbit).
Its norm estimate uses two free coefficients followed by spectral cuts with trace deficits tending to zero.
In (4) there the rank of the weighted product equals that of \(pM_{h^\vee}q\) by density on \(qH\) and injectivity on \(pH\).
The transpose gives the other corner, so the commutator has twice the rank.
The separated columns on distinct cyclic cosets and the triangular blocks off the finite joining tree force finite support.
The lower bound also covers rank zero.
For an affiliated deterministic input \(Z\), left cutting by \(1_{[0,n]}(|Z^*|)\) bounds the square norm of the cut product by \(\|ZF\|_2\).
The lower bound then forces \(Z\in L^2(M)\), where the orbit formula identifies the tensor and gives finite support of the coefficients of \(Z\).

For every paired row \(D=ZF\) here, [C936 (3)](../../claims/Yin_C_A0936_v1.md#two-gaussian-fields) gives \(FF^\dagger=I\) and deterministic \(E=F^\dagger F\) since the cyclic spaces are complementary and \(G\) is torsion-free.
Thus \(DE=D\) and \(DF^\dagger=Z\).
Both rows are complex Gaussian linear, so the [criterion of C940](../../claims/Yin_C_A0940_v1.md#paired-rows) applies without its later unit hypothesis on a difference of copies.
A deterministic entry is a group polynomial by C941, with zero excess for identity weights above its norm.
Otherwise (3) holds for each pair of deterministic affiliated units, allowing infinity.
Square integrability for any fixed pair would give zero liminf by domination of \(t(x-t)_+\) by \(x^2 1_{\{x>t\}}\) in the spectral integral.

Equivariance and finiteness of \(A\) keep each entry of \((AZ)F\) in the algebraic image.
If \(k=AZ\) is deterministic, the same argument gives a group polynomial in every entry.
Injectivity of \(\mathcal D\) then yields the orbit identity with the very same \(A,k\) for every pair.
Taking finite linear combinations and using continuity of left convolution by \(k\) on \(\ell^1\) gives (5) with closure only on the indicated output side.

For the restricted divergence row, the omitted entries are polynomials, so the residual \(k\) has augmentation one.
The sum map \(P\) on the right cosets \(Lx\) is contractive and kills each difference for \(s\in S_*\), hence also the closed image.
Now \(P(k\delta_g)(Lx)=P(k)(Lxg^{-1})\).
By (5) this equals \(P(k)(Lx)\) for every \(g\).
The action is transitive even for a nonnormal subgroup.
An absolutely summable constant family of sum one requires finite index and has the claimed common value.

### Class, generating set and existence

For [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0004 v2](../../tasks/Yin_T_A0004_v2.md#contract), rank and nullity add to the number of columns with the summed matrix trace.
In [C779 test 3](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests), \(\ell=1\) makes the averaging projection the identity.
The contrapositive, including the finitely generated restriction, supplies a nonzero noninjective \(x\in D_{\mathbb Q}(G_0)\) in the chosen class.
This uses no reduction of a finitely presented input to an arbitrary finitely generated subgroup in the finitely presented case.
Conjugation on the group basis fixes \(x\) since its fixed set is closed under actual unit inversion and contains \(\mathbb QG_0\).
Thus \(p_*=I-x^\dagger x\) is real, lies in the actual complex regular closure and is a proper nonzero projection.
Its identity column has a nonidentity coefficient since a scalar projection is trivial.

The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) used by [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) preserves supports and relative inverses by right coset decomposition.
Each skew-adjoint \(B_v\) yields a real unitary Cayley factor with derivative \(2B_v\) at zero.
In the derivative \(2[\sum_v B_v,p_*]\) the word \(vh\) ends in a nontrivial old syllable after a positive free letter.
Negative free letters cannot contribute and \(p_*v'\) ends in a positive free letter.
Only \(v'p_*\) with \(v'=v\) contributes, giving \(2p_*(h,e)\).
The initial values at \(vh\) are zero, while the coefficient at \(h\) persists.
Finiteness permits one common small nonzero rational parameter.
From \(vh,h\) one recovers each \(v\), hence \(u_1,\ldots,u_{l-1}\) and all \(s=(su_1)u_1^{-1}\), including for \(l=2\).
For \(k\ne e\) in the support of \(p_0\), [C941 (5)](../../claims/Yin_C_A0941_v1.md#a-norm-identity-and-a-spectral-gap) gives coefficients \(t^2p_0(k,e)\) and \(-t(1-t^2)p_0(k,e)\) at \(k,u_l k\).
These recover the last letter.
All inverses in the two changes are bounded and actual, so \(p\) remains in the regular closure.
Adjoining finitely many free letters preserves finite presentability when required, and cyclically reduced mixed words have powers of increasing length, preserving torsion-freeness.

Apply C157 with projection \(q\) to get \(bP_e a\) with supports \(p,q\) in that order.
The balanced relation uses every fixed generating set by [telescoping products and inverses](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank).
Taking \(\zeta=b,\gamma=a\) in [C936 (7)](../../claims/Yin_C_A0936_v1.md#finite-rank-boundaries) therefore gives existence on this marking.
Conversely a solution gives a rank-one commutator boundary, impossible over a division ring by the nonzero elementary tensor argument in [C157](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one).
This implies failure of complex strong Atiyah for that group.

Omitting a free generator leaves a subgroup in the kernel of an epimorphism to \(\mathbb Z\).
Omitting an old generator while retaining all free letters gives \(G'_0*F_l\) with \(G'_0\) proper by inclusion-minimality.
No nonzero power of \(h'u_1\) lies there for \(h'\notin G'_0\) in \(G_0\), so the powers give distinct right cosets.
Thus (4) forces every label for every solution of the constructed data.
The general marking conclusion remains finite index.

### Complex combinations and the derivative

If the scalar combination is deterministic, its polynomial orbit identity has zero total sum on the left by (6), giving (7).
The character sends \(\lambda_{s^{-1}}\) to \(e^{-it n_i(s)}\), so exactly one term remains in (8).
Absolute summability makes the series continuous at zero.
The derivative of the whole right side is \(-\mathrm i\sum_g R_{j,k}(w_{u_i})(g)\), with no differentiation of that series.

Conjugation by \(D_i(t)\) fixes \(p_*\) and multiplies each group letter by its character.
The bounded inverses in the construction are norm differentiable after this substitution.
Thus \((p_i(t)-p)/t\) tends in norm to \(C_i\), and \(qD_i(t)p/t=q((p_i(t)-p)/t)D_i(t)\) tends strongly to \(qC_i\) since the diagonal unitaries tend strongly to the identity.
For the translates \(x,y\) the bilinear pairing allows insertion of \(p\) on \(x\) and \(q^{\mathsf T}=q\) on \(y\).
Combining the derivatives using (7) and density gives \(qCp=0\) for \(C=\sum_i c_i C_i\).

Differentiating the projection identity kills both diagonal corners.
Since \(p_i(t)^{\mathsf T}=p_i(-t)\), complex linear transposition gives \(C^{\mathsf T}=-C\) with the same coefficients \(c_i\), hence \(pCq=0\).
Thus \(C=0\), and its identity column forces \(\sum_i c_i n_i\) to vanish on the generating support and therefore on each free letter.
Only the zero combination is possible.
Every other combination retains the algebraic tensor condition, so C941 gives (3) separately for each such combination and pair of weights.

### Sources and limits

I found the source interfaces adequate at these uses.
I compared [R731](Yin_R_A0731_v1.md#finding), [R172](Yin_R_A0172_v1.md#rank-one-separation), [R894](Yin_R_A0894_v1.md#finding), [R898](Yin_R_A0898_v1.md#finding) and R899 for the unchanged inputs.
I used [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inversion and its [Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) for balancing, [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) for products in measure and the [DW13 normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) for trivial edge groups.
The [BKW15 inspection](../literature/BKW15/readme.md#yin) covers the degree-four tree estimate in C941.
I used the [LL18 v3 inspection in R894](Yin_R_A0894_v1.md#sources-and-the-fixed-marking) for Definition 2.2 and Theorem 2.3(3) with the actual division closure and the summed column convention.
I accepted these source checks at their recorded depth without re-auditing the external proofs.
The elementary duality, spectral cuts and differentiation above use standard functional analysis.
The argument supplies no general bounded-torsion implication beyond the stated torsion-free specialization of [A0005](../../tasks/Yin_T_A0005_v1.md#contract) and makes no assertion of spectral unification under [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C942 statement](../../claims/Yin_C_A0942_v1.md#statement) | All hypotheses and conclusions, arbitrary finite marking and matrix, both classes, every allowed free rank, constructed marking, every solution, complex combination and fixed weight pair. |
| [Finding](#finding) | [C942 argument](../../claims/Yin_C_A0942_v1.md#argument) | Whole argument including (1)–(8), both orbit actions, norm closure, cosets, rational scalar, both conjugations, boundary equivalence, differentiability and complex transposition. |
| [Finding](#finding) | [C941](../../claims/Yin_C_A0941_v1.md#decision-reviewed-finite-diagonal-orbit) | Exact projection and weights, coefficients (5), lower bound and finite support at the deterministic and tail alternatives (2)–(3). |
| [Finding](#finding) | [C940](../../claims/Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | Paired numerator with deterministic common input support, all deterministic affiliated units and the zero liminf criterion. |
| [Finding](#finding) | [C936](../../claims/Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Equivariance, injectivity, complementary supports and both directions of the constrained finite-rank criterion. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#coordinate-blocks) | Diagonal commutation and the right cosets generated by identity column coefficients. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Test 3 by contraposition for torsion bound one in each class, with a finitely generated output. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Actual subgroup inclusion and preservation of supports and regular operations without passage to a rank completion. |
| [Finding](#finding) | [C157](../../claims/Yin_C_A0157_v1.md#decision-rank-one-separation) | Cyclic supports, positive factors for the complementary projection on the given marking and the division-ring criterion. |
