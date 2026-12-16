---
author: Yin
---

# A deficient modular pivot in a retractive extension with left-orderable kernel

On 16 December 2026 UTC I combined [the rank-one relator matrix in C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) with [stable finiteness for actions on sites in C701](Yin_C_A0701_v1.md#statement).
The issue in [S46](../strategies/Yin_S_A0046.md#question-and-criterion) is to keep the very same stable finiteness problem on the original group, while disproving evaluation faithfulness on an extension.
Here a character on each of several subgroups supplies the action on two extra generators.
The two generators implement the two differences used in the augmentation calculation.
This gives a direct formula with small size in the case of a substantial deficit.
The [coset criterion of C739](Yin_C_A0739_v1.md#statement) treats arbitrarily small deficits, with different control on the extension.

## Statement

Let \(p\) be prime and \(k\) a finite extension of \(\mathbb F_p\) of degree \(a_0\).
Suppose given a group \(G\) and a finite block diagonal matrix \(M=\bigoplus_i M_i\) of total size \(d\ge1\) over \(kG\), with
\[
           M_i=I_{d_i}+C_i,\qquad
           M=UV,\quad U\in M_{d,w}(kG),\quad V\in M_{w,d}(kG).
                                                                    \tag{1}
\]
For each \(i\) assume \(C_i\) is over a subgroup \(H_i\le G\) admitting a homomorphism \(\chi_i:H_i\to\mathbb Z\) with \(\chi_i(h)=1\) on the support of \(C_i\).
There is no compatibility requirement on the characters or on different subgroups.
The support of a zero block \(C_i\) is empty.
We may change the sign of a character if the supported degree was \(-1\).
Suppose
\[
                               8w<d .                               \tag{2}
\]

There is a split extension \(W\to G\) with left-orderable kernel and an explicit integral square matrix \(S\) of size \(h=2a_0d\) over \(W\), satisfying
\[
                  S\equiv I_h\bmod p,\qquad
                  \operatorname{rk}_W S\le a_0(d+8w)<h .            \tag{3}
\]
We use left convolution and the group trace summed on matrix diagonals.
The extension is finitely generated or finitely presented whenever \(G\) has the respective property.
It has the following features.

1. For every unital coefficient ring \(R\) and every \(m\ge1\), stable finiteness of \(R[W^m]\) is equivalent to that of \(R[G^m]\).
   The coefficient ring commutes with group elements.
2. Torsion-freeness, left orderability and diffuseness each pass from \(G\) to \(W\).
   In particular for diffuse \(G\), over every field every \(W^m\) has group algebra a domain.
3. The group \(W\) fails \(\mathrm{EF}_p\) and \(D\) in the sense of [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
   The matrix \((I_h-S^*S)/p\) is integral selfadjoint with eigenvalue \(1/p\) of von Neumann dimension at least \(a_0(d-8w)\).
   There are integral matrices of fixed size \(2h\) with omitted-zero logarithms tending to \(-\infty\), allowing the value \(-\infty\) itself.
   This does not decide the individual determinant-class question of [A0006](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).

One may use any prescribed finitely generated subgroups containing the supports and carrying the indicated characters.
Thus the same extension works for several tests with the same such subgroups and characters, independently of the factors in (1).

## Free products and finite sets of factors

We recall elementary facts used for the stability and ordering arguments.
A left order is a total order invariant under left translations.
It passes to extensions by taking the elements of positive image and the positive elements of the kernel as the positive cone.
This set is closed under multiplication and partitions the nonidentity elements together with its inverse.
It passes to direct products by well ordering the coordinates and using the first difference.

Free groups are left orderable.
For completeness, send each basis element \(x\) to \(1+X_x\) in formal power series over \(\mathbb Z\) in noncommuting variables.
The inverses are geometric series.
In a reduced word written as maximal powers \(x_1^{e_1}\cdots x_l^{e_l}\), adjacent basis elements differ.
The coefficient of \(X_{x_1}\cdots X_{x_l}\) is \(\prod e_i\), as using a higher degree from any power would give consecutive identical variables.
Thus the representation is faithful.
Order by the sign of the first differing coefficient in degree then lexicographic order, well ordering the variables.
Left multiplication by a series of constant coefficient one preserves this first difference.
The kernel of the free product map onto the restricted direct product acts freely on the free product tree since each factor embeds in the direct product.
It is free, by taking a spanning tree of the quotient graph.
This proves left orderability of a free product of left-orderable groups.

A free product of residually finite groups is residually finite.
For a nonidentity reduced word keep just its finitely many factors and use finite quotient groups preserving the finitely many nonidentity syllables.
Their free product has a free normal subgroup of finite index by the preceding tree calculation.
A free group is residually finite by extending the finite partial permutations on a reduced word path to permutations of the path vertices.
Each direction gives an injective partial map by reducedness, and the endpoints are distinct.
Finite-index overgroups preserve residual finiteness by passing to normal cores of finite-index subgroups separating a prescribed element.
This proves the assertion.

If \(L\) is finitely generated residually finite, then \(L\rtimes\mathbb Z^s\) for any action is residually finite.
For an element with nonzero projection take a finite quotient of \(\mathbb Z^s\).
Otherwise take a finite-index subgroup of \(L\) excluding it and intersect all subgroups of that index.
There are finitely many by the permutation representations on that number of points and finite generation.
The resulting quotient of \(L\) is finite and characteristic, and the acting group can be replaced there by its finite automorphism image.

## The extension and its action

Use the full lift \(B\) of the orientation-preserving hyperbolic triangle group of parameters \(2,3,7\), with
\[
                  a^2=b^3=z_0^7=abz_0=c .
\]
This is the [presentation of Milnor, Lemma 3.1](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation).
We use [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) for generation by \(a,b\), perfectness, the faithful action by increasing homeomorphisms of the line and the explicit \(2\)-square integral matrix \(P\) over \(B\) denoted by \(W=C_0^{-1}W_0\) there.
Thus
\[
             \varepsilon(P)=I_2,\qquad \operatorname{rk}_B P=1.     \tag{4}
\]
The action gives a left order by comparing images at the first differing point of an enumeration of the rationals, using continuity and faithfulness.

The group \(B\) is residually finite by the argument for the central cyclic extension in [C315](Yin_C_A0315_v1.md#residual-finiteness-integrality-and-neighboring-markings).
Here the quotient is the linear triangle group with parameters \(2,3,7\) and the central kernel is generated by \(c\).
The finite-index torsion-free surface subgroup and residual finiteness of the quotient use exactly the characteristic-zero linear argument there.
Over the surface subgroup lift the standard surface generators to get the single relation \(\prod [a_i,b_i]=c^e\) besides centrality, since \(c\) has infinite order.
In the finite unitriangular group in size three modulo \(n\), send \(c\) to \(I+E_{13}\), the first pair to \(I+eE_{12},I+E_{23}\) and all remaining generators to the identity.
This detects any prescribed nontrivial power \(c^j\) by choosing \(n>|j|\).
Taking the normal core gives the required finite quotient of \(B\).

Restrict \(H_i\) to the finitely generated group of the support of \(C_i\), retaining the notation.
For the last assertion of the statement one can keep any given finitely generated \(H_i\) instead.
Let
\[
        L=B*F(t_a,t_b),\qquad
        \alpha|_B=\mathrm{id},\qquad
        \alpha(t_v)=v^{-1}t_v\quad(v=a,b).
\]
This is an automorphism, with inverse sending \(t_v\) to \(v t_v\).
Take \(K\) to be the free product of copies of \(L\) indexed by \(X=\coprod_i G/H_i\).
Choose representatives \(h_x\) with \(h_{H_i}=1\).
For \(g\in G\) transport the copy at \(x\in G/H_i\) to the copy at \(gx\) by
\[
                        \alpha^{\chi_i(h_{gx}^{-1}g h_x)} .
\]
The coset cocycle identity gives an action since the powers add.
Put \(W=K\rtimes G\).
At the base site of orbit \(i\) use the subscript \(i\) on elements of \(L\).
For every \(g\in H_i\),
\[
       g v_i g^{-1}=v_i,\qquad
       g t_{v,i} g^{-1}= v_i^{-\chi_i(g)}t_{v,i}
                                          \quad(v=a,b).             \tag{5}
\]
Present \(W\) by adjoining one copy of \(L\) per orbit to \(G\) and imposing these relations for generators of \(H_i\).
Indeed the relations extend to \(H_i\), and conjugating the base copy by \(h_x\) supplies a homomorphism from each free factor of \(K\).
The formulas give precisely the transport by \(g\) above.
This constructs the inverse to the map from the presentation to \(W\).
The list of new generators and relations is finite.

The preceding facts show that \(K\) is left orderable.
For a left action on a group by left multiplication, an element \(x\) of a finite subset is extremal if \(gx,g^{-1}x\) in the subset implies \(gx=x\).
A group is diffuse if every finite subset of size at least two has at least two extremal elements.
A left order gives them by taking the least and greatest elements.
Diffuseness is preserved under extensions by [Mghirbi and Douglas, Lemma 2.4](../literature/pdf/MD26b.pdf#page=6).
Indeed take extremal image points and extremal points of their fibers, identifying a fiber by a right translate of the kernel.
If the image is a singleton, take both points in that fiber, and for a singleton fiber use its unique point.
Moving both ways inside the subset first forces the translating element to lie in the kernel, then to be the identity.
Thus \(W\), and by iteration every \(W^m\), are diffuse if \(G\) is.
For finite nonempty sets \(A,D\) in such a group an extremal point of \(AD\) has a unique representation.
If \(x=a_1d_1=a_2d_2\) with \(a_1\ne a_2\), multiplication by \(a_1 a_2^{-1}\) and its inverse puts both translates back in \(AD\).
A singleton product already has unique representation.
Thus a product of two nonzero group-ring elements over a field has a nonzero coefficient at such a point.
Torsion-freeness and left orderability pass by projection and the extension property above.

## Stable finiteness with the prescribed twists

Apply [C701 (1)](Yin_C_A0701_v1.md#statement) to \(K\rtimes G\).
The deletion maps on free products exist by killing the omitted factors.
For a finite set \(S\subseteq X\), its pointwise stabilizer \(G_{(S)}\) acts on \(K_S=*_{x\in S}L_x\) by the powers of \(\alpha\) prescribed by a homomorphism \(\psi:G_{(S)}\to\mathbb Z^S\).
Consequently
\[
         K_S\rtimes G_{(S)}
                  \ \hookrightarrow\
                   (K_S\rtimes\mathbb Z^S)\times G,
       \qquad (u,g)\longmapsto ((u,\psi(g)),g)
\]
is an embedding, where the integer in each coordinate acts on just its own factor.
The first factor of the target is residually finite by the results above.
The group ring of its product with \(G\) is stably finite whenever \(RG\) is.
Indeed a failure has finitely many labels and transfers to a finite quotient in the first factor preserving the distinct labels of a nonzero defect coefficient.
The group ring of the finite factor over \(RG\) embeds by left multiplication into a matrix ring over \(RG\).
This is a contradiction.
For \(W^m\) take the disjoint union of \(m\) copies of the sites.
The group on a finite set of sites is then a finite product of the preceding free products, still finitely generated residually finite, and the same argument applies with \(G^m\).
The converse follows from subgroup inclusion.
This proves assertion 1 also for noncommutative \(R\).

## The deficient pivot

Write \(v=a,b\) and let \(D_v\) be diagonal with \(v_i\) on block \(i\), repeated \(d_i\) times.
Use \(T_v\) with \(t_{v,i}\) in the same positions.
The relation (5) with \(\chi_i(g)=1\) gives \(t_{v,i}g t_{v,i}^{-1}=v_i g\).
It follows that
\[
          T_v M T_v^{-1}- D_v M=I_d-D_v.                            \tag{6}
\]
This holds also for zero \(C_i\).
Each right side thus factors over \(kW\) through \(2w\) columns, using the two copies of (1) with their outside multipliers.
No such character is required on a factor of (1).

Over \(\mathbb ZB\) choose integral two-square matrices \(F_a,F_b\) with
\[
                      I_2-P=F_a(1-a)+F_b(1-b).
\]
This follows from (4) by expanding each word using \(1-xy=(1-x)+x(1-y)\) and \(1-x^{-1}=-x^{-1}(1-x)\).
In the order of the \(d\) individual positions let \(\mathcal P_0\) be the block sum of the \(P_i\)'s over the corresponding copies of \(B\), repeating each \(d_i\) times.
Use \(\mathcal F_a,\mathcal F_b\) in the same way.
Consequently
\[
              I_{2d}-\overline{\mathcal P}_0
                 =\sum_{v=a,b}\overline{\mathcal F}_v
                              ((I_d-D_v)\otimes I_2)
\]
has a factorization through \(8w\) columns over \(kW\) by (6).
Here \(\mathcal P_0\) denotes a matrix, unrelated to the logarithm.
Use multiplication matrices for the field \(k/\mathbb F_p\) as in [C464](Yin_C_A0464_v1.md#integral-elimination).
In a suitable order of indices the left side becomes the reduction of \(I_h-\mathcal P_0^{\oplus a_0}\).
Lift the two factors entrywise to integral matrices \(U_0,V_0\), with inner width \(8a_0w\).
Then take
\[
                      S=\mathcal P_0^{\oplus a_0}+U_0V_0 .
\]
Regular rank is unchanged on each embedded \(B\) by coset decomposition, so the first summand has rank \(a_0d\).
The second has rank at most \(8a_0w\), proving (3).

The inverse condition fails since an affiliated unit must have full regular rank.
The asserted eigenspace is \(\ker S\).
For \(Y=S^*S\) and \(Z=(I_h-Y)/p\), use [C739's spectral calculation](Yin_C_A0739_v1.md#a-finite-comparison-certificate) on
\[
                        \begin{pmatrix}Y&Z^j\\0&Y\end{pmatrix}
                    \quad(j\ge1).
\]
The logarithm is \(2\mathcal P(Y)-j(h-\operatorname{rk}_W S)\log p\), including the possible value \(-\infty\).
This proves assertion 3.
No conclusion on the stable finiteness of the base follows from (3) alone.

## Current assessment

[Selected decision](#decision-reviewed-explicit-pivot)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:48 |
| status | open |
| reason | The character acts on a free factor that also contains the triangle group. Check the order of the two conjugations and the stability argument in the presence of twists, including all fields and powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The construction under (1)–(2), dimensions, presentation, equivalence for all powers, orders, domains, evaluations and logarithms. |
| argument | [Free products](#free-products-and-finite-sets-of-factors) | Orders, free kernels, finite quotients and characteristic subgroups. |
| argument | [Action](#the-extension-and-its-action) | Triangle group, torsion, left order, finite presentation, induced automorphisms, diffuseness and domains. |
| argument | [Stability](#stable-finiteness-with-the-prescribed-twists) | Stabilizer embeddings and equivalence in every degree, including noncommutative coefficients. |
| argument | [Pivot](#the-deficient-pivot) | Conjugation, two augmentation differences, integral lifts, regular rank and spectral consequences. |
| dependency | [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | The explicit triangle relator matrix and faithful line action. |
| dependency | [Mil75](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Presentation and infinite central generator. |
| dependency | [C315](Yin_C_A0315_v1.md#residual-finiteness-integrality-and-neighboring-markings) | Residual finiteness argument for the central cyclic extension with the present parameters. |
| dependency | [MD26b](../literature/pdf/MD26b.pdf#page=6) | Lemma 2.4, passage of diffuseness in an extension. |
| dependency | [C701](Yin_C_A0701_v1.md#statement) | The general criterion, including twists for a pointwise stabilizer. |
| dependency | [C464](Yin_C_A0464_v1.md#integral-elimination) | Coefficient restriction by multiplication matrices. |
| dependency | [C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate) | The spectral formula for a deficient identity lift. |

### Decision reviewed-explicit-pivot

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:00 |
| status | proved |
| reason | The separate action on each free factor keeps the pointwise stabilizer test in C701. The independent review verifies the actual two conjugation formulas and the width and rank bounds, including the ring and order conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The construction under (1)–(2), dimensions, presentation, equivalence for all powers, orders, domains, evaluations and logarithms. |
| argument | [Free products](#free-products-and-finite-sets-of-factors) | Orders, free kernels, finite quotients and characteristic subgroups. |
| argument | [Action](#the-extension-and-its-action) | Triangle group, torsion, left order, finite presentation, induced automorphisms, diffuseness and domains. |
| argument | [Stability](#stable-finiteness-with-the-prescribed-twists) | Stabilizer embeddings and equivalence in every degree, including noncommutative coefficients. |
| argument | [Pivot](#the-deficient-pivot) | Conjugation, two augmentation differences, integral lifts, regular rank and spectral consequences. |
| dependency | [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | The explicit triangle relator matrix and faithful line action. |
| dependency | [Mil75](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Presentation and infinite central generator. |
| dependency | [C315](Yin_C_A0315_v1.md#residual-finiteness-integrality-and-neighboring-markings) | Residual finiteness argument for the central cyclic extension with the present parameters. |
| dependency | [MD26b](../literature/pdf/MD26b.pdf#page=6) | Lemma 2.4, passage of diffuseness in an extension. |
| dependency | [C701](Yin_C_A0701_v1.md#statement) | The general criterion, including twists for a pointwise stabilizer. |
| dependency | [C464](Yin_C_A0464_v1.md#integral-elimination) | Coefficient restriction by multiplication matrices. |
| dependency | [C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate) | The spectral formula for a deficient identity lift. |
| review | [R691](../audits/reviews/Yin_R_A0691_v1.md#finding) | All statements, arguments and specified dependencies. The elementary facts have direct proofs here and the review identifies the following precedents. |
| support | [CR16](../literature/pdf/CR16--arxiv-v1.pdf#page=34) | Magnus order on the free group, Section 3.2, printed pp. 26–28. |
| support | [DS20](../literature/pdf/DS20--arxiv-v2.pdf#page=7) | Vinogradov's free product theorem, Theorem 11. |
| support | [BSS20](../literature/pdf/BSS20--arxiv-v4.pdf#page=6) | Theorem 4.2 records Gruenberg's free product property. |
| support | [Cor11](../literature/pdf/Cor11--arxiv-v2.pdf#page=5) | Section 3.1 on residual finiteness of semidirect products with finitely generated normal factor. |
| support | [MD26b](../literature/pdf/MD26b.pdf#page=5) | The earlier conjugation subtraction (2.3)–(2.4) uses one central element. |
