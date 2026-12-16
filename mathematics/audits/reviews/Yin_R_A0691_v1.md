---
author: Yin
---

# Independent review of the deficient pivot with a left-orderable kernel

## Finding

At 2026-12-16T03:53 UTC I independently reviewed for Yin the entire [C740 v1 proposal](../../claims/Yin_C_A0740_v1.md#decision-initial) at Git blob `b5566a88aba3f0fbfb9e22b65f3a3034b23ad1dd`.
I had no part in developing the argument and worked in a separate context without proposer dialogue, defenses or prior verdicts.
I formed the initial findings from the fixed proposal, the relevant questions in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions), the applicable rules and the necessary mathematical inputs before consulting the earlier independent findings.

The proof establishes all three assertions under (1) and \(8w<d\), including the use of prescribed finitely generated subgroups and the same extension for repeated tests.
It gives no example of a base satisfying both the factorization hypothesis and stable finiteness on every power.
The determinant conclusion allows a sequence whose individual values are all finite and whose coefficients grow.
Neither Task is reviewed for completion here.

### Orders and finite quotients

The positive cone for an extension is closed because the product of two nonnegative images is positive if either image is positive, and two positive kernel elements have positive product.
This needs no invariance of the kernel order under conjugation by the quotient.
For arbitrary index sets, well-ordering the coordinates makes the first difference available and left multiplication preserves it.
In the Magnus expansion, a nonzero exponent \(e\), including a negative one, gives linear term \(eX\).
In a word of \(l\) maximal powers, the desired length-\(l\) monomial has no identical neighbors, so each power must contribute precisely its linear term.
Multiplication by a series with constant coefficient one changes the difference of two expansions only in higher degrees than its first nonzero homogeneous part.
Each word uses finitely many variables.

In the free product tree the vertices have stabilizers either trivial or conjugate to a factor, and the action preserves vertex types.
The kernel of the map to the restricted direct product therefore acts freely without inversion, since it is normal and meets each factor trivially.
The quotient graph gives a free basis from the edges outside a spanning tree.
This proves the needed left order by the extension argument.
For residual finiteness, sending unused factors to the identity and retaining all the syllables in finite images leaves a nonempty reduced word.
In this finite family the map to the product has finite image and free kernel.
On the path of a reduced free word, orient edges of each generator according to the signs of its letters.
Conflicting sources or targets for the same generator would require adjacent cancellation.
Completing the resulting partial bijections to permutations detects the word by its distinct endpoints, using a right action to read letters in order.
The normal core of a separating finite-index subgroup of the kernel still has finite index in the whole group and still omits the element.
Elements outside the kernel are detected in the product itself.

For \(L\rtimes\mathbb Z^s\), a nonzero projection survives reduction modulo a suitable integer.
If \(1\ne u\in L\), intersect all subgroups of the same index as a finite-index subgroup omitting \(u\).
Finite generation bounds their number by counting finite permutation actions and choices of a point.
The intersection is characteristic and still omits \(u\), so the finite quotient of \(L\) together with the finite image of the action on it detects \(u\).

### The triangle group and the action

The angle condition is \(1/2+1/3+1/7=41/42\).
The lifted relations give \(z_0=b^{-1}a\) and \(z=ab^{-1}\) conjugate to \(z_0\).
In [C560](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) the identity \(z-1=(a-1)-z(b-1)\) gives the second relator row with the stated signs.
The two exponent rows have determinant \(20-21=-1\), proving perfectness and the integral invertibility of \(C_0\).
Since \(a^2=c\) has infinite order, \(a-1\) and \(1+a\) are injective on each right coset of the cyclic subgroup.
Thus the annihilated difference column has rank one and the first entry of \(W_0\) gives the opposite rank bound.
The matrix used here is \(P=C_0^{-1}W_0\), of rank one and identity augmentation.
The lifted line action is faithful because the projected boundary action is faithful and a full turn acts by nonzero translation.
Distinct continuous maps differ on a rational point and increasing postcomposition preserves the comparison.

The parameters here differ from the family in [C315](../../claims/Yin_C_A0315_v1.md#residual-finiteness-integrality-and-neighboring-markings).
Its argument applies because the quotient is a finitely generated subgroup of \(\mathrm{PSL}_2(\mathbb R)\), linear via the faithful adjoint representation, with a closed orientable surface subgroup of finite index and genus at least two.
Each nonidentity projected element survives in a finite quotient.
For the preimage of the surface subgroup, imposing the lifted surface relator and centrality gives a surjection whose kernel must lie in \(\langle c\rangle\) by quotienting by \(c\).
Infinite order of the image of \(c\) makes that kernel trivial.
In the upper unitriangular quotient the first commutator is \(I+eE_{13}=(I+E_{13})^e\), also for \(e=0\) or \(e\) divisible by \(n\).
The image of \(c^j\) is nontrivial for \(n>|j|>0\), so the normal core argument works for every nonzero \(j\).

The two substitutions \(t_v\mapsto v^{-1}t_v\) and \(t_v\mapsto vt_v\) are inverse automorphisms fixing \(B\).
The identity
\[
 h_{g g' x}^{-1}g g' h_x
 =(h_{g g' x}^{-1}g h_{g'x})(h_{g'x}^{-1}g'h_x)
\]
holds in the appropriate \(H_i\), giving the action even for overlapping subgroups with unrelated characters.
In the proposed presentation the relations for subgroup generators extend to their inverses and products because the powers of \(\alpha\) add.
Conjugating the base copy by \(h_x\) then respects the transport formula by writing \(g h_x=h_{gx}(h_{gx}^{-1}g h_x)\).
The resulting map from the semidirect product inverts the presentation map on every generator, since transport from the base by \(h_x\) has exponent zero.
There are finitely many orbits and only the selected finitely many subgroup generators contribute relations.
The support subgroup can be trivial, and keeping a larger prescribed finitely generated \(H_i\) changes none of the identities.
Once the orbit data are fixed, the extension uses neither factor of \(M\).

The kernel is left orderable, hence torsion-free, and if \(G\) is torsion-free then every finite-order element of \(W\) lies in this kernel.
In a left order \(gx>x\) implies \(g^{-1}x<x\), and the reverse inequalities hold as well.
This gives both extremal points of a nontrivial finite set.
If \(gx\) and \(g^{-1}x\) lie in the set and the image of \(x\) is extremal, \(g\) must lie in the kernel.
Right translation identifying the fiber with the kernel intertwines left multiplication, so extremality in the fiber forces \(g=1\).
Choosing two extremal points in the sole fiber when necessary proves the extension assertion and its iteration on powers.
Two distinct decompositions \(x=a_1d_1=a_2d_2\) give the two translates \(a_1d_2,a_2d_1\) by \(a_1a_2^{-1}\) and its inverse.
Thus a product of nonempty supports has a uniquely represented point, also when the product is a singleton by cancellation.
Its coefficient is nonzero over every field.

### Stable finiteness

The deletions of free factors satisfy [C701 (1)](../../claims/Yin_C_A0701_v1.md#statement), including deletion of all factors.
For each fixed site the cocycle becomes a homomorphism on the pointwise stabilizer.
The resulting coordinates of \(\psi\) act on different factors and commute.
Consequently the first component of the displayed embedding respects the semidirect product law and the last component retains \(g\), proving injectivity even if \(\psi\) has kernel.
The subgroup on finitely many sites is finitely generated and residually finite by the preceding arguments.
The same holds after adjoining the indicated \(\mathbb Z^S\).

If a one-sided matrix inverse fails in the reverse order over the direct product with \(G\), take a finite quotient separating the distinct first-coordinate labels of a nonzero entry of the defect, using a product of quotients for the finitely many differences.
The relation survives and the defect remains nonzero.
The finite group algebra with coefficients in \(R[G]\) embeds by left multiplication on the free right \(R[G]\)-module with that finite basis.
This converts the failure to one in a finite matrix ring over \(R[G]\), with no commutation needed within \(R\).
Unital subgroup inclusions now give stable finiteness for every stabilizer ring, with the empty set giving \(R[G]\).
For \(m\) copies the acting group is \(G^m\) and deletion is coordinatewise on \(K^m\).
Each finite set yields a finite direct product of the preceding free products, with the same coordinate action of the integer powers.
The argument therefore compares each fixed \(m\) to the same \(m\) on the base, and the embedded copy of \(G^m\) proves the converse.

### The integral matrix and the logarithm

For a supported label \(g\), (5) gives \(g t_{v,i}=v_i^{-1}t_{v,i}g\) and hence \(t_{v,i}g t_{v,i}^{-1}=v_i g\).
The conjugation sends \(C_i\) to \(v_i C_i\) and fixes the identity, so (6) also holds when \(C_i=0\).
A supported degree \(-1\) is handled by negating the character.
The exact ordered factorization is
\[
 I_d-D_v=
 \begin{pmatrix}T_vU&-D_vU\end{pmatrix}
 \begin{pmatrix}VT_v^{-1}\\ V\end{pmatrix}.
\]
It works also in characteristic two without imposing a degree on any label of \(U,V\).
Width zero cannot occur for \(d>0\), since the identity label of \(M\) has coefficient \(I_d\).

In every entry of \(I_2-P\) the coefficient sum vanishes.
Expanding words and their inverses as in the proposal keeps the factors \(1-a,1-b\) on the right, exactly where the block multiplication requires them.
Tensoring each displayed factorization with \(I_2\) doubles its width from \(2w\) to \(4w\).
Left multiplication by \(\overline{\mathcal F}_v\) and concatenating the two products thus give width \(8w\).
Restriction of scalars as in [C464](../../claims/Yin_C_A0464_v1.md#integral-elimination) respects matrix products because group labels commute with the scalar multiplication matrices.
Prime-field entries become scalar blocks, so a permutation of the outside indices gives the specified \(a_0\) copies.
No adjoint is taken before lifting the factors.
Their integral lifts have product of rank at most \(8a_0w\), and right-coset decomposition preserves the rank of each embedded copy of \(P\).
Rank subadditivity now gives (3), with nullity at least \(a_0(d-8w)>0\).
At equality \(8w=d\) the estimate alone would give no strict deficiency.

The reduction of \(S\) is the identity, whereas a nonzero projection onto its kernel precludes a left inverse in the affiliated ring.
This already violates the first requirement of \(\mathrm{EF}_p\).
The integral selfadjoint \(Z\) has eigenspace at \(1/p\) exactly \(\ker(S^*S)=\ker S\).
In the [spectral calculation of C739](../../claims/Yin_C_A0739_v1.md#a-finite-comparison-certificate), at \(t>0\) the product of the two singular values is \(t^2\), and at zero the only positive singular value is \(p^{-j}\).
The zero atom has the unnormalized mass \(h-\operatorname{rk}_W S\) by polar decomposition.
For each \(j\) the positive logarithmic parts are bounded on the compact spectrum.
The resulting integral \(2\mathcal P(Y)-j(h-\operatorname{rk}_W S)\log p\) therefore holds also for \(\mathcal P(Y)=-\infty\).
Its strictly negative slope in the finite case suffices to violate \(D\) in size \(2h\).

For the introductory [comparison with C739](../../claims/Yin_C_A0739_v1.md#statement), restrict scalars first and use its case (i) with \(L_i=\ker\chi_i\) for the nonzero \(C_i\).
On \(H_i/L_i\cong\mathbb Z\), \(n\) consecutive input sites require at most \(n+1\) output sites.
Restricting to the same \(n\) output sites gives a triangular matrix with identity diagonal since all additional terms shift by one.
Thus (3) there forces \(n a_0d_i\le(n+1)r(M_i)\) for the restricted matrix.
Each block has full rank on letting \(n\) grow, with zero \(C_i\) automatic.
This contradicts width \(a_0w<a_0d\) even for an arbitrarily small relative deficit, on the different extension specified there.

### Independent coverage and source checks

I checked the bindings and independent relationships of [R406](Yin_R_A0406_v1.md#finding), [R505](Yin_R_A0505_v1.md#finding), [R652](Yin_R_A0652_v1.md#finding) and [R690](Yin_R_A0690_v1.md#finding).
Restoring each initial selector and omitting subsequent assessments in memory reproduced the recorded proposal blobs of C464, C560, C701 and C739 respectively.
I reuse their coverage only for the unchanged inputs identified above.
[R222](Yin_R_A0222_v1.md#perfect-markings-with-long-windows) explicitly covers the central separation argument of C315 at its own parameters.
I checked the change of parameters and all applications here separately.

The specified source identifications are accurate.
I checked the [Milnor source unit](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) against [Corollary 2.5](../../literature/pdf/Mil75.pdf#page=8) and [Lemma 3.1](../../literature/pdf/Mil75.pdf#page=12), including the hyperbolic argument for the central generator.
I also checked the surface subgroup conclusion in [Theorem 2.7 and the discussion on pp. 183–184](../../literature/pdf/Mil75.pdf#page=9).
I accept Malcev's theorem and Selberg's lemma for the projected group from [Nica, pp. 1 and 7](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1), with the characteristic-zero and finite generation hypotheses verified above.
[Mghirbi and Douglas, Lemma 2.4](../../literature/pdf/MD26b.pdf#page=6) explicitly gives Bowditch's extension argument, including a single fiber.
I checked its proof, the domain observation on p. 2 and the order argument on p. 7.
Their [equations (2.3)–(2.4)](../../literature/pdf/MD26b.pdf#page=5) also give a related conjugation and subtraction with a central multiplier, while the two differences and integral lift in C740 were checked directly.

For the known results proved locally I also checked [Clay and Rolfsen, Lemmas 3.2–3.3 and Theorem 3.4](https://arxiv.org/pdf/1511.05088v1#page=34) for the Magnus order and [Dicks and Šunić, pp. 1 and 6–7, Theorem 11](https://arxiv.org/pdf/1405.1676v2#page=6) for free products of arbitrary families of left-orderable groups and the free kernel precedent.
I accept the free action criterion in [Diekert and Weiß, Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) with the vertex and inversion conditions checked above.
[Robinson, 6.1.9](../../literature/pdf/Rob96.pdf#page=181) gives the stronger residual finite \(p\)-group conclusion for free groups.
[Bardakov, Singh and Singh, Theorem 4.2](https://arxiv.org/pdf/1902.03082v4#page=6) records Gruenberg's result for free products of residually finite groups.
[Cornulier, Section 3.1, p. 5](https://arxiv.org/pdf/0906.3374v2#page=5) states the semidirect product property with finitely generated normal factor.
These last three references identify the results whose elementary proofs were checked here.
I use ordinary [choice](../../literature/pdf/Hun74.pdf#page=39) for representatives and orders and the [affiliated rank convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) checked against [Jaikin-Zapirain, p. 477](../../literature/pdf/JZ19.pdf#page=14).
The source uses right multiplication on rows, which corresponds to left multiplication on columns by taking adjoints of rows and matrices, preserving rank by polar decomposition.
The checks of established inputs are at statement and applicability level except for the arguments specified above.
I found no unresolved mathematical reliance or unidentified substantive result at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C740 v1 proposal](../../claims/Yin_C_A0740_v1.md#decision-initial) | Fixed input, declared dependencies and comparison with C739. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0740_v1.md#statement) | All quantifiers, dimensions, strict threshold, permanence, inverse test, determinant and reuse of orbit data. |
| [Finding](#finding) | [Free products](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Orders, tree action, residual finiteness and finite characteristic quotients. |
| [Finding](#finding) | [Action](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Triangle lift, finite presentation, induced automorphisms, order, diffuseness, torsion and domains. |
| [Finding](#finding) | [Stability](../../claims/Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists) | All stabilizers, finite powers, embeddings and arbitrary unital coefficient rings. |
| [Finding](#finding) | [Pivot](../../claims/Yin_C_A0740_v1.md#the-deficient-pivot) | Conjugation, ordered factors, width, scalar restriction, integral lifting, regular rank and spectral consequences. |
| [Finding](#finding) | [C560 v1](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Line action, generation, perfectness and the unsquared rank-one matrix. |
| [Finding](#finding) | [Mil75](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Ordered lifted relations and infinite central generator. |
| [Finding](#finding) | [C315 v1](../../claims/Yin_C_A0315_v1.md#residual-finiteness-integrality-and-neighboring-markings) | Adaptation of the central cyclic extension argument to the full lift at \(2,3,7\). |
| [Finding](#finding) | [MD26b](../../literature/pdf/MD26b.pdf#page=6) | Lemma 2.4 on extensions of diffuse groups. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#statement) | Criterion (1) with twists, pointwise stabilizers and deletions. |
| [Finding](#finding) | [C464 v1](../../claims/Yin_C_A0464_v1.md#integral-elimination) | Matrix products under scalar restriction and the degree multiplier. |
| [Finding](#finding) | [C739 v1](../../claims/Yin_C_A0739_v1.md#a-finite-comparison-certificate) | Omitted-zero calculation on a deficient lift. |
| [Finding](#finding) | [C739 comparison](../../claims/Yin_C_A0739_v1.md#statement) | Part 1(i) and the scope of the introductory comparison. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Evaluation faithfulness, sign, stable finiteness and normalization only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Omitted-zero convention, individual divergence and complexity distinction only. |
