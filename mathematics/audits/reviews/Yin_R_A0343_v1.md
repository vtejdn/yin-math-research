---
author: Yin
---

# Independent review of principal ideals over finite Laurent extensions

## Whole finding

At 2026-12-12T22:56 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-12T22:49](../../claims/Yin_C_A0401_v1.md#decision-laurent-ideals).
I received the fixed claim, the research objective and the review assignment without development dialogue, drafts, author defenses or a prior verdict.
I had no part in proof development.
I reconstructed the implications and reported initial findings before reading the earlier independent findings on the inputs.
I also checked the final wording of the Fourier orthogonality argument and the precise reference to Reich added during this inspection.
They clarify the original calculation and its attribution.

The [argument](../../claims/Yin_C_A0401_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0401_v1.md#statement) with the indicated fixed-group, conjunctive and universal quantifiers.
I found no unresolved mathematical dependency.

### The multiplication map and positive generators

For the right ideal \(K=\ker(c\mapsto Pc)\), tensoring the presentation of \(PS\) identifies the source of multiplication with \(SQ/K(SQ)\).
Under this map \(P\otimes dQ\) corresponds to the class of \(dQ\).
Each sum \(\sum_i c_i s_iQ\) with \(c_i\in K\) equals \(cQ\) for \(c=\sum_i c_i s_i\in K\).
This gives (7) by right exactness alone.
Tensoring the inclusion of either ideal into \(S\) with a flat ideal on the other side gives an injection followed by the inclusion of the resulting ideal in \(S\).
Their composition is multiplication.

I checked the [common multiplier](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) and its [independent verification](Yin_R_A0172_v3.md#locally-indicable-quotients).
For the finite set of distinct Laurent positions take \(h=(1+\sum_i d_i^*d_i)^{-1/2}\) in the coefficient von Neumann algebra, with matrices allowed.
It has an affiliated inverse and \((d_i h)^*d_i h\le 1\).
After right multiplication by \(h\) the terms on \(v\otimes\delta_e\) have separate coordinates \(d_i h v\), so vanishing for all \(v\) implies \(d_i=0\) for every \(i\).
The multiplier is used only in the ambient algebra.
This also works without choosing a faithful normal scalar trace on the coefficient algebra.

Properness applied to \(Pc\) and to \(((c-d)Q)^*\) proves the two equivalences for \(c\) in (7).
It also equates \(PdQ=0\) and \(P^*PdQQ^*=0\) by applying the two tests successively.
For \(d=xy+yx\) the second tensor factor after the change is \(dQQ^*=QBQ^*\).
The same test for \(fd\) works for every \(f\in T\), including nonsymmetric Laurent polynomials.
This compares annihilators in the two different tensor products without assuming a map between them.

### One variable

The entries of \(PQ\) vanish by centrality.
Reduction modulo \(a^2\) sends \(z^{-1}\) to \(1-a\), so extracting the linear coefficient of \(xc_{12}+ac_{22}\) gives \(xc'_{12}(1)+c_{22}(1)=0\) in every characteristic.
The constant coefficient of \(ac_{21}-c_{22}x=-x\) then gives \(x(-c'_{12}(1))x=x\).
In reverse, \(xdx=x\) kills both entries of the upper row of \(Pc\) for the displayed \(c\).
On a kernel column the first coordinate stays fixed and \(a(1-xd)r=0\).
The highest Laurent coefficient shows that multiplication by \(a\) is injective even over a ring with zero divisors.
Thus \(c\) fixes each kernel column, giving a right-module retraction onto \(K\).
The resulting projectivity implies flatness, and injectivity of multiplication kills the tensor in (1).
This includes \(x=0\).

For a regular coefficient ring the image of any finite generator matrix splits.
In the coordinate proof each new residual generator generates a summand of the complement, since a retraction onto that principal ideal restricts to the complement.
The first-coordinate image is therefore projective, and the kernel of projection onto it is a summand of the finitely generated submodule, hence finitely generated.
Extending the graph map by zero on the complementary first coordinates justifies the shear and induction.
A projection onto the image of a matrix followed by a section of its range map gives a rectangular inner inverse, including for every square size.
The opposite ring gives the other side.
A tensor with finitely many entries in a submodule of a free module factors through their span inside a finite free summand.
For an inclusion of arbitrary modules, lift to the inverse image under a free cover.
If a lifted tensor maps to zero downstairs, its image in the free cover comes from the common kernel by right exactness.
Subtract this lift and use injectivity into the free module.
This verifies flatness over \(C=M_n(A)\).

Centrality makes \(\Delta\) balanced over \(C\) and right \(S\)-linear.
In \(M\otimes_C S=\bigoplus_{j\in\mathbb Z}(M\otimes_C Cz^j)\) the highest nonzero entry contributes unchanged one position higher.
The cokernel identifies \(m\otimes z^j\) with \(mz^j\otimes 1\) for all integers \(j\), using invertibility of the action of \(z\).
The two induced modules are flat since tensoring either with a left \(S\)-module is tensoring over \(C\) after restriction.
In the pullback for \(M=S/I\) the projection to \(S\) splits with flat kernel, making the pullback flat.
The projection to the second induced module has kernel \(I\) and flat quotient.
Thus the inclusion of \(I\) in the pullback remains injective after any tensor product, and flatness of the pullback implies flatness of \(I\).
The opposite ring gives left ideals as well.
There is no finite generation hypothesis on \(I\).

### Two variables

Expanding the product leaves canceling mixed terms \(abxyx\) and \(-abxyx\), with the others zero.
Using \(x^2=y^2=0\) gives
\[
  (xy+yx)Q=QB=a xyx-b yxyx,\qquad
  QyQ=aQB,\qquad -Q^2=bQB .
\]
Thus \(Qy\) and \(-Q\) realize the two equations in (7) for the multiples by \(a,b\).
The image of \(\xi\) is \(PQB=0\).
Conversely, for \(f\xi=0\), (7) yields both equalities in (8) with the same \(c\).
Coprimality in the Laurent unique factorization domain gives \(xc\in bS\) and \(cB-fB^2\in aS\) coordinate by coordinate.
Hence \(fxB^2=0\) modulo \((a,b)S\).
A \(k\)-linear functional taking \(xB^2\) to \(1\) induces a left inverse of \(\bar g\mapsto \bar g xB^2\) from \(T/(a,b)\) to \(S/(a,b)S\).
Thus \(f\in(a,b)\) even for a nonreduced quotient.
Properness of the ideal makes \(\xi\) nonzero and rules out flatness on either side.
For \(P\otimes Q=0\) the second congruence would instead give \(cB=B\) modulo \((a,b)S\), contradicting \(xB\ne0\).
For \(x=e_{12}, y=e_{21}\), \(B=e_{22}\) and \(QB=Q\), so the annihilator computation applies verbatim.

The two linear differences give precisely the allowed three positions.
For positive \(m,n\) the quotient is the truncated polynomial algebra in \(z-1,w-1\) since adding \(1\) to either nilpotent gives a unit.
It has dimension \(mn\), which is the dimension of \(T\xi\).
The purely algebraic argument allows characteristic two.
For affiliated \(x\ne0\) with \(x^2=0\), \(y=x^*\) has square zero and \((xB^2)^*xB^2=(x^*x)^5\ne0\) by spectral calculus.

### The group tests

For \(x,d\in D_H\) with \(xdx=x\), \(e=1-dx\) satisfies \(xe=0\) and \(ep=p\) for \(p=\pi_{\ker x}\).
Thus the left support of \(e\) equals \(p\).
The positive terms \(ee^*,x^*x\) have complementary supports, so their sum has an affiliated inverse and left multiplication of that sum by \(p\) gives \(ee^*\).
The resulting formula puts \(p\) in \(D_H\).
Conversely \((x^*x+p)^{-1}x^*x=1-p\) gives an inner inverse there.
Adjoints preserve \(D_H\) since they preserve the group algebra and commute with inversion.
These operations also apply to zero, units and unbounded elements with nonclosed range, consistently with the [independent scalar check](Yin_R_A0166_v1.md#scalar-annihilators).

I checked the [unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and reused the [independent verification of its equivalence](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The original C131 v1 finding was a self-review.
The [epimorphism and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) identify the tensor equalizer with \(R_H\).
Balancing for a word telescopes into the generator relations, including inverses.
Clearing both outer legs together with \(u\) and negating the resulting finite-rank tuple gives the sign \(sP_e b-aP_e t\).
Conversely the algebraic tensors of the finite-rank operators give equality after balancing and canceling those outer units for that same \(u\).
Consequently deletion for every affiliated input on a finite marking means \(D_H=R_H\), equivalent by the relative-inverse formula to membership of every \(p\) above.
This proves the first test for every finitely generated group, including those with torsion.

In a domain the largest Laurent position of a product has nonzero coefficient, and a nonzero principal right ideal is free of rank one.
The zero ideal is flat.
Conversely I checked [Connell, Theorem 8 and the definition of a prime group, p. 675](../../literature/pdf/Con63.pdf#page=26) and the [fixed-group argument](Yin_R_A0131_v1.md#whole-finding).
The field is prime and a torsion-free group has no nontrivial finite normal subgroup.
For \(\alpha\beta=0\) with both factors nonzero, primeness gives a \(g\) with \(\beta g\alpha\ne0\).
Its square is zero, so (2)–(5) give failure for that same coefficient group.

For the signed conclusion, restriction to the subgroup generated by both finite supports preserves the complex zero product.
In the [alternation argument](../../claims/Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power) the distinct left labels give disjoint permutation terms.
The second alternation uses disjoint multiplicity classes whose images under multiplication are dependent.
This produces the two nonzero signed factors on a finite direct power, as in the [independent finding](Yin_R_A0132_v1.md#whole-finding).
In \(svr\) a group label determines the two original labels on either side of \(v\), even if one is the identity.
The element \(x=svr\) has square zero by \(rs=0\).
Alternating products with the conjugated copy have unique nonidentity syllables in the free product of the two indicated subgroups.
In particular \(xyxyx\ne0\), and the word patterns for \(x,xy,yx\) are disjoint, preventing addition of two coefficients at the constant Laurent position.
Finite direct powers, free products and the final direct product with \(\mathbb Z^2\) preserve torsion-freeness.
The same integral supports therefore work over both fields with a possible change of group.

I checked [Lück and Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), Definition 2.2 and Theorem 2.3(3), for the [division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
The theorem explicitly identifies \(D\) as division closure, resolving the reversed order of names in the prose on p. 9.
Taking adjoints converts the row kernel of right multiplication into the column kernel of the adjoint, represented by the same projection dimension.
Inversion of the group basis exchanges the regular representations and preserves the trace at the identity.
This covers every rectangular size with the unnormalized matrix trace, over \(\mathbb C\) for the application here.

For \(F=H*\langle u\rangle\) the [independent graph review](Yin_R_A0341_v1.md#whole-finding) covers the general incidence criterion of C399 v1.
When \(H\) satisfies complex strong Atiyah, take the actual vertex division rings and the edge field \(\mathbb C\).
The cyclic vertex has its Laurent fraction field since every nonzero scalar Laurent polynomial vanishes only on a null subset of the circle.
For any projection \(p\) over the edge field the gap between its objective and that of \(W\) is
\[
  (1-t)\operatorname{tr}(p-(p\wedge W))+t\operatorname{tr}(W-(p\wedge W)).
\]
For \(0<t<1\) this vanishes only for \(W=p\), giving agreement at both incidences without a local indicability hypothesis.
Hence \(D_F=R_F\) is a division ring, as is \(D_H=R_H\), giving both positive implications.

If integrality fails, inverse closure forces a nonzero \(x\in D_H\) with nonzero kernel projection \(p\).
Faithfulness gives \(0<\tau_H(p)<1\).
The [subgroup inclusion](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) acts by copies on right cosets, preserving supports and relative inverses as well as ordinary inverses.
Thus \(R_H\subseteq R_F\) and \(D_H\subseteq D_F\).
The element \(v=p u(1-p)\) squares to zero and
\[
 \tau_F(v^*v)=\tau_F(u^{-1}pu(1-p))=\tau_H(p)(1-\tau_H(p))>0.
\]
Only the identity coefficient contributes to the trace pairing since \(u^{-1}Hu\cap H=\{e\}\).
This works for central \(p\) in \(\mathcal N(H)\) as well.
Thus every such failure gives a two-variable obstruction over \(R_F\).
For (6), if \(p\notin D_H\), (1) already fails the tensor test, and if \(p\in D_H\), \(v\in D_F\) gives the three-position obstruction.
This proves the equivalence for the conjunction.

Finally the support reduction in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) preserves matrix nullity on the identity coset.
Under universal complex strong Atiyah, \(D_{\mathbb Q}(H)\) is a domain as a subring of the division ring \(D_H\).
For a failure I checked the [matrix-unit construction](../../claims/Yin_C_A0248_v2.md#exact-projections-and-matrix-units) and reused its [whole independent review](Yin_R_A0201_v2.md#all-real-nullities).
It applies to the unrestricted torsion-free class even for an initial irrational nullity.
At \(n=2\) the construction gives \(R_2 C_2=1\) and \(C_2R_2=\operatorname{diag}(p,p)\) with \(\tau(p)=1/2\), so the compression embeds \(M_2(\mathbb Q)\) unitally in the actual rational division closure of a possibly different finitely generated torsion-free group.
Its opposite off-diagonal units give (2) and \(QB=Q\).
No matrix units are required in the original group.

In each stated test the positive direction gives flatness and the negative direction supplies a nonzero kernel tensor also for positive generators.
This justifies both injectivity formulations with the same quantifiers.
It gives no general converse from testing principal pairs over arbitrary rings.
All tests retain finite Laurent polynomials, since in the larger affiliated division closure \(z-1\) is invertible by the circle calculation.

### Source coverage and limits

I checked [Reich, 1998 dissertation, p. 95](../../literature/pdf/Rei98.pdf#page=99), Definition 12.1(i), (iii)–(v) and Proposition 12.2(i), for regularity, splitting, flatness and matrix rings.
The unused clause (vi) there writes \(\operatorname{Tor}^R_p(M,R)\), which vanishes for all rings in positive degrees since the second argument is free.
It supplies no regularity criterion and plays no role here.
I also checked [Jaikin-Zapirain, GAFA, Proposition 3.1(1)–(2), p. 476](../../literature/pdf/JZ19.pdf#page=13).
Its statements concern left modules over an arbitrary regular ring, so applying them to the opposite ring gives the right-module version without assumptions on an involution.
These references identify the standard facts also verified by the coordinate argument.
For relative inverses and epicity I used the [JZ19 source unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions) at the cited propositions.
I accept the external inputs at the stated scopes without re-auditing their full original proofs.
The [finite-extension calculation](../../claims/Yin_C_A0036_v4.md#scalar-idempotents-and-a-tensor-calculation) and [affiliated principal-ideal calculation](../../ledger/Yin_L_A0077_v1.md#the-obstruction-for-one-principal-right-ideal) provide motivation only.
The source evidence suffices for the uses above.
This finding makes no priority claim and decides none of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) or [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0401_v1.md#statement) | All one-variable equivalences, both sides of the flatness bound, both tensors, exact annihilators as stated, positivity, support counts and all four group tests. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0401_v1.md#argument) | Whole proof of (1)–(8), all branches, the unrestricted finite-rank criterion, both free products and the universal rational and signed constructions. |
| [Whole finding](#whole-finding) | [Affiliated coefficients](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Common right multiplier and independence extended to the finite Laurent sum and to matrices. |
| [Whole finding](#whole-finding) | [Kernel projection](../../claims/Yin_C_A0133_v1.md#decision-scalar-annihilators) | Support calculation and inner inverse in the actual division closure for a single element. |
| [Whole finding](#whole-finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs on a finite marking and equivalence to membership of all scalar kernel projections. |
| [Whole finding](#whole-finding) | [Primeness](../../claims/Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Square-zero element in the original group algebra, with Connell's hypothesis. |
| [Whole finding](#whole-finding) | [Alternation](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for two signed integral factors on a finite direct power. |
| [Whole finding](#whole-finding) | [Free-product integrality](../../claims/Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) | General incidence condition (4) on one trivial edge with the actual division rings of the two vertices. |
| [Whole finding](#whole-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Both directions for complex coefficients and torsion-free groups with actual affiliated closure. |
| [Whole finding](#whole-finding) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, supports and inverses on passing from a vertex to its free product. |
| [Whole finding](#whole-finding) | [Matrix units](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The universal failure implication at size two in a possibly different finitely generated torsion-free group. |
| [Whole finding](#whole-finding) | [Reich](../../literature/pdf/Rei98.pdf#page=99) | Definition 12.1(i), (iii)–(v) and Proposition 12.2(i) only. |
| [Whole finding](#whole-finding) | [Jaikin-Zapirain](../../literature/pdf/JZ19.pdf#page=13) | Proposition 3.1(1)–(2), including its application to the opposite ring. |
