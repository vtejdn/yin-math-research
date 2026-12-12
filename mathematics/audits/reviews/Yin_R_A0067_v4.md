---
author: Yin
---

# Independent review of scalar zero products, flatness and two-coset ranks

## Two-coset tensors

At 2026-12-12T22:49 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-12T22:40](../../claims/Yin_C_A0036_v4.md#decision-two-coset-tensors).
I received the fixed candidate, review assignment and human research objective.
I had no part in developing or repairing the proof and read no drafts, development discussion or author defenses.
I reconstructed the argument and reported my initial findings before reading the earlier reviews of its inputs.
I reuse their coverage only for the unchanged inputs identified below.

The [argument](../../claims/Yin_C_A0036_v4.md#argument) establishes the entire [statement](../../claims/Yin_C_A0036_v4.md#statement) under its respective hypotheses.
I found no unresolved mathematical dependency.
In particular the tensor assertion applies to every specified pair, whereas the simultaneous width and inner-rank conclusions select a witness for each test separately.
The [comparison and limits](../../claims/Yin_C_A0036_v4.md#comparison-and-limits) correctly leave the general questions open.

### The two finite-index arguments

In (P) the lift of the tensor is the matrix \(M\) in the direct sum of \(n\) copies of the left row module \(J_M\).
Its vanishing in the quotient means precisely that \(M=\sum z_j b_j\) with \(Fz_j=0\) and \(b_j\in J_M\).
Writing \(b_j=a_jM\) gives \(B=\sum z_ja_j\), with \(FB=0\) and \(BM=M\).
Conversely \(BM=M\) expands \(M\) as a sum of columns of \(B\) times rows of \(M\), and each such column lies in the kernel when \(FB=0\).
This checks both directions using only the image of the tensor map from the kernel.
Embedding \(J_M\) into the free row module kills the tensor by the original column relations.
Flatness of \(XA\) would make this induced map injective, forcing (P) for each finite list.

For \(\ell g_i=g_jk_i\), the identity \(k_i g_i^{-1}=g_j^{-1}\ell\) puts the new right factor on the correct side in (A).
The permutation of left cosets proves right \(A\)-linearity without normality, also for index one.
The image remains in \(\Sigma_X\) since it is a right ideal.
Fixing the \(Yg_i\) gives \(eY=Y\), while fixing all of \(\Sigma_X\) would also give \(e^2=e\).
The former forces \(e\ne0\) for \(Y\ne0\), and \(Xe=0\) excludes \(e=1\).

I checked [Ope26g](../literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) against the 24 September 2026 preprint, p. 3 and Section 10, pp. 30–31.
I accept Theorem 1.1 at the [independently reviewed scope](Yin_R_A0308_v1.md#support-theorem).
The earlier [corollary recheck](Yin_R_A0308_v1.md#torsion-free-consequences) is self-reviewed.
I checked the complex scalar deduction directly.
For a torsion-free discrete group only the identity class can contribute, so the trace of a scalar idempotent equals its augmentation, zero or one.
For any such idempotent \(f\), the operator \(a=f^*f+(1-f)^*(1-f)\ge\tfrac12\) satisfies \(af=f^*a\).
Thus \(a^{1/2}fa^{-1/2}\) is a projection with the same trace and faithfulness forces the claimed alternatives.
The averaged element lies in the original group algebra, exactly the scope needed here.

Consequently \(e-e^2\ne0\) even if all one knows is \(eY=Y\) with \(0\ne Y\in\Sigma_X\) and \(e\in\Sigma_X\).
The range of \(Y\) lies in the fixed space of \(e\), so inserting \(\pi_e-\pi_Y\) between \(1-e\) and \(e\) leaves the product unchanged.
Its rank is at most \(r_L(e)-r_L(Y)\) by the trace of this difference projection and polar decomposition.
The ranks in the nonzero ideal have a positive supremum at most one.
Choosing \(Y\) strictly within \(\varepsilon\) of it gives the strict upper bound even without attainment.
Under a positive lower bound this rules out vanishing of the tensor for the \(n\) columns \(Yg_i\).
In the other branch one can choose from the kernel a right \(D\)-basis of its span in \(D^n\).
Fixing that basis would fix the whole kernel by matrix multiplication and give the forbidden idempotent.
Zero padding preserves the row module and its tensor, giving the required ambient size.
No scalar extension needs to preserve an injection.
For zero kernel \(F\) itself supplies the asserted free basis.

### The single column and analytic rank

Multiplying \(X\) by \(1,t^{-1}\) on the right gives (1) with \(\alpha(q)h\) in the lower left corner.
A nonzero annihilated column forces rank one over any of the stated division rings.
If just one of \(p,q\) vanished, the diagonal or antidiagonal matrix would be invertible.
Hence the first relation also forces both coordinates of the column to be nonzero.
Every such column spans the right kernel line.
The second row is a left multiple of the first, so first-coordinate projection identifies \(XA\) with \(pR+qR\).
The preceding tensor then becomes (T) for this very column.
Either inclusion of an ideal into \(R\) sends it to \(pu+qv=0\), proving both failures of flatness.

I checked the [restriction formula](../../claims/Yin_C_A0036_v1.md#restriction-to-a-subgroup-and-the-actual-crossed-product) and its [independent review](Yin_R_A0067_v1.md#whole-argument-finding).
Right translations equate the two diagonal trace contributions, and invertible elimination over \(D_K\) preserves the [affiliated rank](../literature/Lin93/Yin_U001.md#affiliated-closure-and-rank-conventions).
Thus \(2r_L(X)\) is the division-ring rank in the actual analytic setting.
For \(0\ne X\) and \(r_L(X)<1\) the same projection isomorphism applies even without a finite kernel vector.
Zero algebraic kernel now gives a free right ideal of rank two.
The ordered product in (3) uses \(\alpha^2(p)=hph^{-1}\), giving \(\alpha(d^{-1})d^{-1}=h\) in the convention of v1, with \(d^{-1}=\alpha(p)q^{-1}\).
In the abelian example \(A\) is a Laurent domain, and the two partial derivatives descend on \(I/I^2\) and separate \(p,q\).
Thus \(p\otimes q-q\otimes p\) has nonzero image in \((I/I^2)\otimes_{\mathbb C}(I/I^2)\) and vanishes under multiplication, verifying the need for the analytic hypothesis.

### The subgroup and minimization

I checked [JZLA20, arXiv v4](../literature/JZLA20/Yin_U001.md#atiyah-proof), pp. 30–31, especially Corollaries 6.2–6.3, for the actual complex regular closure and division closure of a locally indicable group.
For [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) I checked the [independent finding](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Identical copies on right cosets give equality of traces for supported coefficients and reflect affiliated units.
Each rational expression involves finitely many group elements, so finitely generated subgroups suffice even when \(K\) is uncountable.

For either test the first coefficient stays nonzero and \(apb\ne0\) in the subgroup domain.
The translations and change of representative normalize all four supports without changing the positive minimum in (4).
They preserve the test because only a left translation acts on the witness, and the right factor \(b\) belongs solely to the minimization.
The specified supports and their conjugates generate, together with \(h\), a subgroup stable under \(\alpha\) in both directions since \(\alpha^2=\operatorname{Ad}_h\).
Also \(h\ne1\) by torsion-freeness.
The subgroup \(G\) has exactly the two indicated cosets.
In the algebraic branch, restriction to any nonzero component of \(Y\) on a right coset of \(G\), followed by translation, retains a nonzero annihilator.

For a nonzero eigencharacter normalized onto \(\mathbb Z\), the [cyclic coordinates](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) and their [independent review](Yin_R_A0172_v3.md#locally-indicable-quotients) apply with coefficient group \(\ker\chi\).
Common left multiples make differences of extremal degrees well defined and additive on fractions.
Reversal interchanges \(l,m\) with \(-m,-l\), so in either sign case (3) gives \(2w(d)=0\) and \(w(p)=w(q)\).
Width zero for \(apb\) forces all four normalized supports into degree zero.
Then (3) forces \(\chi(h)=0\), contradicting the generators of \(H\).
For a homogeneous eligible factor \(r\), the lowest part of \(apb\) retains \(r\) between two permissible outside factors and has strictly smaller support.
Thus positivity holds for every eligible factor and every such character, independently of any later choice of factor.

If \(\chi\) is invariant then \(2l(d)=-\chi(h)\), so assigning \(-l(d)\) to \(t\) respects both conjugation and the square relation.
The two lowest homogeneous parts \(p_{\min}\) and \(q_{\min}t\) align because \(l(q)=l(p)+l(d)\).
Their sum times the lowest part of \(Y\) vanishes in the algebraic branch.
In the analytic branch the leading monomial of the bounded-below formal expansion of \(d\) belongs to \(D_H\) and supplies both lowest row identities by multiplication in (3).
Either branch gives the forbidden smaller support.
The sum of any character with its conjugate is invariant, so all characters reverse.
A homomorphism from \(G\) to \(\mathbb Z\) restricts to an invariant character on \(H\), so it factors through the finite quotient and vanishes.
Finite generation gives finite abelianization.

Choose the least eligible width for just one epimorphism, available by local indicability.
In a putative column-row factorization, applying \(\alpha\) to \(\alpha(s)h=jc\) gives \(hs=\alpha(j)\alpha(c)\), verifying the order in (5).
Both new witnesses preserve rank because the subgroup factors are invertible over \(D_H\).
For a true zero product, left cancellation of \(k\) is valid on each \(H\)-coset, and \(cY\ne0\) for the same reason.
Both \(k,c\) are factors of the original \(p\), so their positive widths cannot add to the chosen minimum.
The new witness retains positivity for all characters and still realizes (4) by absorption into the outside factors.
No new normalization or change of subgroup is needed.

In the Klein bottle example \(yw=vy\) gives \(cb=vw(1-y^2)\).
The widths in \(a=AB,b=AS,c=VB\) force both \(A,B\) to have width one.
After shifting, the two end coefficients of \(A\) divide units in the Laurent coefficient ring.
Thus \(w\) would be associate to both \(S\) and \(\sigma(S)\), impossible by the distinct nonzero roots of \(w\) and \(\sigma(w)\).
This checks the unrestricted comparison without supplying a matrix of the prescribed extension type.

### Truncation and the free extension

Fix any epimorphism after the selection and any true nonzero annihilator.
The domain property aligns both endpoints in each row of (2) and gives equal coordinate widths.
If \(C\) were singular, its nonzero first column would span its column space over \(D_H\).
The row \((p_+,q_+)\) would then kill both columns, yielding a zero product with first coefficient \(p_+\) and contradicting (4).
This uses the positive width of \(apb\), still valid after the replacement.
Invertibility preserves rank one and forces both entries of the new first column to be nonzero by (1).
Equal zero widths would give \(Y=Y_+\), which is impossible.
In each row, before cancellation the two products with the highest parts occupy intervals with identical endpoints and width \(w(p)\).
Cancellation removes the common upper endpoint, giving strict decrease.
Reversal and \(\chi(h)=0\) transfer this bound to the second entry of the first row.

The heights of \(C\) are \(i,-j\) in the first row and \(j,-i\) in the second.
This verifies the two diagonal shifts and puts \(C_0\) over \(\mathbb CN\).
A nonzero kernel of \(C_0\) over \(D_N\) would persist over \(D_H\), so \(C_0^{-1}\) has entries in \(D_N\).
Consequently (6) has finite Laurent support.
Here \(N\) is countable and locally indicable, so its nonzero group-ring elements are exactly the group-ring affiliated units.
Under right Ore the [fraction implication](../../claims/Yin_C_A0161_v1.md#a-row-with-one-invertible-entry) with its [independent review](Yin_R_A0173_v1.md#ore-graph-kernels) clears the finitely many right coefficients by a common nonzero right multiple.
This yields a nonzero column in the group ring.
In general the required intersection of the right line with the group-ring lattice allows a multiplier anywhere in \(D_H^\times\).

I checked Diekert and Weiß, arXiv v3, [pp. 23–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) and [pp. 30–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=30), against the [normal-form use](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) and [tree presentation](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction).
Example 3.11 with trivial edge group and Remark 3.13(ii) give the reduced free-product test.
Theorem 3.19 and Corollary 3.20 apply to the free actions on Cayley trees without inversions.
Reduced products of the conjugates \(xgx^{-1}\) remain nontrivial by collecting adjacent equal labels \(x\) and retaining nonidentity separators between different labels.
The two \(H\)-orbits give the asserted free factors.
Retraction has free kernel, giving torsion-freeness upstairs and local indicability of the index-two subgroup by projection to \(H\).

The extension of the height reverses on both added generators.
Multiplication by \(1-g\) preserves every nonzero homogeneous coordinate and gives the second diagonal factor \(1-g'\).
In the [free-pair calculation](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) the sides are reversed here.
Left multiplication sends the fiber of \(r\) to that of \(gr\) or \(g'r\), with nonzero contributions at both endpoints by injectivity in the subgroup domain.
Each unoriented edge occurs at most once.
A leaf in a nonempty finite forest contradicts vanishing, independently of the augmentations of \(U,V\).
Restricting a competing annihilator to a nonzero \(Gk\) component keeps the two \(Hk\) parts and shifts both degree sets by the same amount on translation back.
Both survive by (2), establishing preservation of the minimum width.
The support of the annihilator doubles, and the argument for preserving the minimum in (4) requires minimization over the entire class.

In the torsion example multiplication gives \(2s(1+2s^{-1})-(1+2s)=3\) and its negative in the other coordinate before the free factors.
In the torsion-free example the even shift gives a free basis \(g_0,g_1,h\) alongside the central cyclic factor.
The pivot \(1-h^{-1}\) is nonzero.
A column subtraction gives entries generating right ideals with zero intersection for \(g_0-1,h^{-1}-1\), whereas the original second equation fails since \(1-\alpha(d)hd\) has distinct \(t\)-exponent components.
Neither example supplies a torsion-free zero product.

### Source completeness and Task limits

I found the source coverage adequate for these uses.
I checked the cited original passages and the indicated existing inspections without a new full source-proof audit or a priority search.
The [marked example](../../claims/Yin_C_A0333_v1.md#statement) assumes a particular quotient and pencil and supplies only a comparison.
The earlier central-root and reflection results supply no premise for the truncation.
The tensor calculation uses the defining quotient and flatness directly.

For [A0001](../../tasks/Yin_T_A0001_v1.md#contract) the scalar argument gives no single group-ring denominator for every prospective homogeneous involution and does not settle arbitrary matrix ranks.
For [A0002](../../tasks/Yin_T_A0002_v1.md#contract) the free extension is conditional on an actual zero product.
It excludes a universal recovery argument in the enlarged setting while leaving a more selective choice of annihilator open.
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked [finite-index transfer](../../claims/Yin_C_A0399_v4.md#the-two-operations) with its [independent review](Yin_R_A0341_v4.md#regular-graph-filtrations).
The locally indicable subgroup has equal regular and division closures, and (4) there transfers equality without integrality upstairs.
The [finite-rank criterion](../../claims/Yin_C_A0131_v1.md#statement), at the [independently checked equivalence](Yin_R_A0172_v2.md#whole-finding), therefore applies for each affiliated input on each finite marking in that class.
This finding covers no unrestricted Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two-coset tensors](#two-coset-tensors) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two-coset tensors](#two-coset-tensors) | [Statement](../../claims/Yin_C_A0036_v4.md#statement) | Both finite-index alternatives, every pair in (T), analytic equivalence, both witness selections, every epimorphism and annihilator, right Ore and the conditional enlargement. |
| [Two-coset tensors](#two-coset-tensors) | [Argument](../../claims/Yin_C_A0036_v4.md#argument) | Whole argument including (P), (A), (1)–(6), both minimizations, all endpoint and free-extension arguments and all four comparison examples. |
| [Two-coset tensors](#two-coset-tensors) | [Limits](../../claims/Yin_C_A0036_v4.md#comparison-and-limits) | Exact use of the sources and prior versions and the boundaries of the three original contracts. |
| [Two-coset tensors](#two-coset-tensors) | [Scalar idempotents](../literature/Ope26g/Yin_U001.md#scalar-idempotents-and-inspection-limits) | Corollary 1.2(ii) over the complex group algebra of every torsion-free discrete group, 24 September 2026 edition. |
| [Two-coset tensors](#two-coset-tensors) | [Support theorem](Yin_R_A0308_v1.md#support-theorem) | Reused independent coverage of Theorem 1.1 at the stated edition. |
| [Two-coset tensors](#two-coset-tensors) | [Corollary recheck](Yin_R_A0308_v1.md#torsion-free-consequences) | Self-reviewed Section 10 input and direct verification here of the complex scalar consequence. |
| [Two-coset tensors](#two-coset-tensors) | [Restriction](../../claims/Yin_C_A0036_v1.md#restriction-to-a-subgroup-and-the-actual-crossed-product) | Unnormalized trace multiplier at index two and the ordered norm convention. |
| [Two-coset tensors](#two-coset-tensors) | [Locally indicable case](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollaries 6.2–6.3 in arXiv v4 for complex coefficients and actual affiliated closures. |
| [Two-coset tensors](#two-coset-tensors) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Support, trace and reflection of units for arbitrary cardinalities. |
| [Two-coset tensors](#two-coset-tensors) | [Cyclic coordinates](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Skew Laurent fractions, degree differences and the lowest monomial. |
| [Two-coset tensors](#two-coset-tensors) | [Ore denominators](../../claims/Yin_C_A0161_v1.md#decision-ore-graph-kernels) | Right Ore implies a single right fraction over the countable character kernel. |
| [Two-coset tensors](#two-coset-tensors) | [Tree action](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Free-product normal form and the free action on a tree without inversions, arXiv v3. |
| [Two-coset tensors](#two-coset-tensors) | [Finite index](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Transfer of closure equality in the virtually locally indicable comparison. |
| [Two-coset tensors](#two-coset-tensors) | [Free pair](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) | Tree calculation with multiplication on the opposite side and coefficients retained in each fiber. |
| [Two-coset tensors](#two-coset-tensors) | [Marked character](../../claims/Yin_C_A0333_v1.md#statement) | Separate hypotheses of the inner-rank comparison. |
