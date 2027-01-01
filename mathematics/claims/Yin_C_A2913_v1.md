---
author: Yin
---

# A characteristic-two criterion for the skew-adjoint gap over torsion-free groups

On 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S tested whether the alternating sum from the simultaneous twist calculation can vanish after changing the group.
Conjugating its embeddings reduces this to killing a single class and also explains a limitation of scalar twists.
I extended the conjugacy argument to arbitrary finite systems of embeddings and tested the unit equation of [C2909](Yin_C_A2909_v1.md#statement) modulo two and ordinary assembly.
This gives a criterion involving only linear equations over the two-element field.
There is an equivalent test with multiplicative maps if the field is allowed to vary.

## Statement

### Compatible maps on projection classes

Use all countable torsion-free discrete groups \(G\).
Write
\[
  K(G)=K_0(C_r^*(G)),\qquad \mathbf 1_G=[1],\qquad N(v)=v+\bar v .
\]
Use complex \(K\)-theory, coefficientwise conjugation as in C2909 and the canonical trace \(\tau_G\) summed over matrix diagonals.
An embedding always means an injective group homomorphism.
It induces a unital homomorphism of reduced algebras by the regular representation on cosets.
Write \(\boxtimes\) for the external product with values in \(K(G\times H)\).

The following are equivalent.

1. For **no** torsion-free discrete group \(L\) is there a scalar
   \[
        b\in\mathbb Z L,\qquad b^*=-b,\qquad b^*b\ge cI
                    \quad\text{for some }c>0                        \tag{1}
   \]
   in the regular representation.
2. There are homomorphisms of additive groups \(\lambda_G:K(G)\to\mathbb F_2\) satisfying simultaneously
   \[
     \lambda_G(\mathbf 1_G)=1,\qquad \lambda_G(\bar v)=\lambda_G(v),
      \qquad \lambda_H(j_*v)=\lambda_G(v)
                         \quad(j:G\hookrightarrow H).               \tag{2}
   \]
3. There are such additive maps to a single field of characteristic two, satisfying (2) and also
   \[
        \lambda_{G\times H}(v\boxtimes w)=\lambda_G(v)\lambda_H(w).
                                                                    \tag{3}
   \]
4. For every \(G\), the subgroup \(2K(G)+N(K(G))\) contains no class of **odd** trace from the ordinary degree-zero reduced complex Baum–Connes assembly image \(\mathcal I(G)\).
   Here the coefficients of assembly are trivial.

In 2 it suffices to solve every finite subsystem of (2) and additivity over \(\mathbb F_2\), allowing the values to depend on the subsystem.
This assertion makes no algorithmic assumption about recognizing equality of projection classes.
In 4 one may enlarge the subgroup by the images, under arbitrary embeddings \(G_1\times G_2\hookrightarrow G\), of
\[
                    u\boxtimes N(v),\qquad u\in K(G_1),\quad v\in K(G_2).
                                                                    \tag{4}
\]
Every family in 2 or 3 sends each assembly class to its integer trace reduced modulo two.
The quantified existence in (1) is unchanged by requiring finite generation.

### A finite change of group and the alternating sum

For a nonempty \(S\subseteq\{1,\ldots,m\}\) let \(\delta_S:G\to G^m\) place its argument on \(S\) and identity elements elsewhere.
Use
\[
                   T_m=\sum_{S\ne\varnothing}(-1)^{|S|-1}(\delta_S)_* .
                                                                    \tag{5}
\]
For \(x\in\mathcal I(G)\) represented on a finite simplicial base \(W\) as in [C2912](Yin_C_A2912_v1.md#bundles-for-the-changing-multiplier), the following **integral** equality holds.
\[
                 T_m x=\tau_G(x)\mathbf 1_{G^m}
                                  \qquad (m>\dim W).                \tag{6}
\]
There is even a torsion-free overgroup of \(G^m\), obtained by adjoining at most \(2^m-2\) stable letters, in which every diagonal embedding in (5) is conjugate to \(\delta_{\{1\}}\).
It sends \(x\) on this first copy to its integer trace times the unit, simultaneously for all the classes in (6).
When \(m\ge3\), every scalar two-cocycle on this overgroup restricts to a coboundary on the first copy, also for any abelian coefficient group with trivial action.

For **any** \(d\in K(G)\), \(T_md\) can be killed by embedding \(G^m\) into a torsion-free group if and only if \(d\) can be killed by embedding \(G\) into a torsion-free group.
This holds for each \(m\ge1\), also with finite generation imposed on the ambient groups.
On the original powers, \(T_m d=0\) implies \(T_{m+1}d=0\).

In particular, take a matrix projection \(p\) of trace \(1/D\) with \(D\) an even positive integer, \(a=(D/2)[p]\) and
\[
                              d=N(a)-\mathbf 1_G .                 \tag{7}
\]
The problem of achieving \(N(T_m a)=\mathbf 1\) after enlargement is independent of \(m\).
When (2) holds, \(T_md\) survives **every** torsion-free enlargement, even when the simultaneous trace test of [C2912](Yin_C_A2912_v1.md#the-spectral-band-and-its-products) gives the required constant.
The assertions about the band itself retain the construction hypotheses there.

## Argument

### Realizing finitely many embedding relations

Use a set of countable groups containing representatives of every isomorphism class in question, closed under finite direct products.
For example start with structures on subsets of the natural numbers and close under these products.
Maps involving other copies may be transported by isomorphisms, with isomorphism relations included below.
Take the direct sum of their \(K(G)\) and divide by the subgroup generated by
\[
                        [G,v]-[H,j_*v]\qquad(j:G\hookrightarrow H).
\]
Here \([G,v]\) denotes \(v\) in its summand or its image in this quotient \(R\).
The external product induces a commutative unital ring structure on \(R\), since products of embeddings are embeddings, and reassociation, switching coordinates and multiplication by a trivial factor use group isomorphisms.
Indeed the reduced algebra of a product is the spatial tensor product in the regular representations.
On projections use tensor products and the matrix permutation unitaries for the factor identifications.
The unit is the common class of the group units, and conjugation induces a ring involution \(\sigma\).
Each element has a single representative on some group, by putting any finite list of groups into their product and summing the included classes there.
The trace gives a ring homomorphism to \(\mathbb R\) since inclusion preserves the identity coefficient and external products have product traces.

We have
\[
      [G,v]=0\text{ in }R
          \quad\Longleftrightarrow\quad
      i_*v=0\text{ in }K(L)\text{ for some torsion-free }L
                                    \text{ and embedding }i:G\hookrightarrow L .
                                                                    \tag{8}
\]
To see the forward implication express the equality in the direct sum as a finite combination of the defining relations.
Take the direct product of the finitely many groups involved, with coordinate embeddings \(i_H\), and for each used arrow \(j:H\hookrightarrow H'\) adjoin a stable letter \(t_j\) with relations
\[
                    t_j i_H(g)t_j^{-1}=i_{H'}(j(g))\qquad(g\in H).
\]
This is a succession of HNN extensions along isomorphisms between subgroups, including when source and target are in the same coordinate.
By the [normal form in C377 v3](Yin_C_A0377_v3.md#normal-form-source), each previous group embeds.
Each step preserves torsion-freeness by the [cyclic reduction argument of C491](Yin_C_A0491_v1.md#argument).
Indeed a conjugate of shortest positive stable-letter length, when no conjugate lies in the base, is reduced also across the juncture of two copies, so its powers have increasing reduced length.
The result is countable and is finitely generated when all the groups in this finite construction are.
In it the two maps for each arrow are conjugate, so induce equal maps on \(K\)-theory by unitary conjugacy.
Adding the maps from the summands kills every used relation and gives the asserted vanishing.

Conversely, an embedding as on the right of (8) gives one of the defining relations if \(L\) is countable.
For arbitrary \(L\) an equality in \(K(L)\) between given classes on a countable subgroup already holds on a countable intermediate group.
One needs only the matrices of a common stabilizing projection and a partial isometry implementing equivalence after matrix stabilization.
Their entries lie in the reduced algebra of a countable subgroup, by taking the union of the supports of countably many approximating polynomials and generating a subgroup together with the original copy.
The inclusion is isometric, so all those identities persist.
This proves (8).

### The unit equation modulo two

By (8) and the existence equivalence of [C2909](Yin_C_A2909_v1.md#group-consequence), (1) is attainable if and only if \(1=N(v)\) in \(R\), using \(N(v)=v+\sigma v\) there.
Indeed choose a single representative for \(v\), then realize vanishing of the difference from the unit by (8).
Conversely (1) is supported on a finitely generated subgroup, where the regular lower bound persists by coset decomposition, and C2909 gives the conjugate sum there.
This also gives the finite generation assertion.

Modulo two the obstruction is linear.
Suppose
\[
                         1=2u+N(v)\quad\text{in }R .
\]
Then \(a=1-N(v)=2u\) is fixed by \(\sigma\), and \(2(u-\sigma u)=0\).
Thus \(a(u-\sigma u)=0\), giving
\[
                 a^2=N(ua),\qquad 1-a^2=N\big(v(1+a)\big).
\]
Addition gives \(1\in N(R)\).
In particular no division by two in the presence of torsion is needed.
If the congruence holds in \(K(G)\) itself then already in \(K(G^2)\)
\[
 \begin{split}
      a\boxtimes a&=N(u\boxtimes a),\\
      \mathbf 1_G\boxtimes\mathbf 1_G-a\boxtimes a
                    &=N(v\boxtimes\mathbf 1_G+a\boxtimes v),
 \end{split}
\]
with \(a=\mathbf 1_G-N(v)=2u\).
Here \((u-\bar u)\boxtimes a=2(u-\bar u)\boxtimes u=0\).

It follows that (1) is impossible precisely when the class of \(1\) is nonzero in the vector space \(R/(2R+N(R))\) over \(\mathbb F_2\).
A linear functional there taking value one on that class is equivalent to (2), and exists whenever the class is nonzero by extension of a basis.
For the finite subsystem assertion, this vector space can be presented on symbols for all \((G,v)\) with the linear relations for addition, conjugation and embeddings.
All unit symbols are identified by the arrows from the trivial group.
If the common unit is zero, one symbol for it is a finite linear combination of the relations, contradicting the corresponding finite system with that symbol set to one.
The converse is immediate by restriction.

For multiplicativity suppose again \(1\notin N(R)\).
The additive image \(N(R)\) is an ideal in the fixed subring \(R^\sigma\) since multiplying by a fixed element commutes with \(N\).
The nonzero quotient \(R^\sigma/N(R)\) has characteristic two.
Map it to a residue field at a maximal ideal, and define the maps on \(K(G)\) by first sending \(v\) to \(w=[G,v]\), then using
\[
                  w\longmapsto w\sigma w\bmod N(R)
\]
and the residue field map.
The displayed map preserves products and the unit, and is additive because the two cross terms for \(w,w'\) add up to \(N(w\sigma w')\).
It is invariant under \(\sigma\).
Thus 1 implies 3, and conversely (2) over any characteristic-two field precludes \(1=N(v)\).
This proves the equivalence of 1 through 3.

### The integral assembly calculation

Put \(A=C_r^*(G)\), and let \(V\) be the regular bundle of the principal cover of \(W\) giving the assembly pairing with \(z\in KK_0(C(W),\mathbb C)\).
Denote the trivial rank-one Hilbert \(A\)-module bundle by \(U\).
For \(S\subseteq\{1,\ldots,m\}\) form \(V_S\) by using \(V\) on \(S\) and \(U\) elsewhere and taking the tensor product of the fibers in the separate factors over the same base.
This gives a bundle with coefficients in \(A^{\otimes m}\).
For nonempty \(S\) its transition matrices are precisely the images of the regular transitions under \(\delta_S\).
Hence pairing \(V_S\) with \(z\), with the coefficient identity included as in C2912, gives \((\delta_S)_*x\) by functoriality.
For empty \(S\) it gives \(\langle [1_W],z\rangle\mathbf 1_{G^m}\).

We prove
\[
           \sum_{S\subseteq\{1,\ldots,m\}}(-1)^{|S|}[V_S]=0
                      \quad\text{in }K_0(C(W)\otimes A^{\otimes m}).   \tag{9}
\]
The barycentric subdivision has a coloring of its vertices by the dimensions of the original faces, so equal colors have disjoint open vertex stars.
Use the unions of open stars of each color as an open cover and allow additional empty sets so there are \(m\) sets.
On each such union the bundle \(V\) is trivial since the individual stars are contractible and disjoint.
Choose real continuous \(f_i\) supported inside these sets with \(\sum_i f_i^2=1\), by taking square roots of a partition of unity.

On factor \(i\) grade \(U\oplus V\) with the trivial summand even and denote its grading operator by \(\epsilon_i\).
Over the \(i\)-th open set let the odd selfadjoint operator \(s_i\) interchange the two summands by a unitary trivialization and its inverse, multiplied by \(f_i\).
Extend by zero, continuously since the unscaled interchange has norm one.
Thus \(s_i^2=f_i^2 I\).
Take the ordinary fiber tensor product of all these graded bundles, with total grading the product of the gradings.
The operator
\[
             \sum_{i=1}^m \epsilon_1\otimes\cdots\otimes\epsilon_{i-1}
                           \otimes s_i\otimes I\otimes\cdots\otimes I
\]
is odd and selfadjoint.
Two different summands anticommute since the earlier \(s_i\) anticommutes with the grading in its position.
Thus the square is the identity.
This exchanges the even and odd bundles by an isomorphism, and their difference is (9).

Pairing proves (6), since the signs in (5) sum to one and taking the trace identifies \(\langle [1_W],z\rangle\) with \(\tau_G(x)\).
This argument also gives integrality without any rational comparison.
As the maps \(\delta_S\) are embeddings, (6) gives
\[
                            [G,x]=\tau_G(x)\,1\quad\text{in }R .         \tag{10}
\]
Consequently all the maps in (2) carry \(x\) to its trace modulo two.
The maps in 3 kill (4) by multiplicativity and (2), and also kill doubles and conjugate sums.
So 3 implies 4 even with the indicated enlargement.
Conversely if (1) holds, the countable witness for the conjugate sum violates the original 4 since the unit itself is an assembly class of trace one, obtained on a point.
This proves all the stated equivalences.

### What changes in an overgroup

Given any embedding \(j:G^m\hookrightarrow H\) into a torsion-free group, adjoin to \(H\) one stable letter \(t_S\) for each nonempty \(S\ne\{1\}\) with
\[
           t_S j\delta_{\{1\}}(g)t_S^{-1}=j\delta_S(g)\qquad(g\in G).
\]
As in (8) the new group \(L\) is torsion-free and contains \(H\) by an embedding \(l\).
Write \(i=lj\delta_{\{1\}}\).
All the induced maps \((lj\delta_S)_*\) coincide with \(i_*\), so
\[
                              l_*j_* T_m d=i_*d .                    \tag{11}
\]
For \(H=G^m\) and \(j\) the identity, this and (6) give the asserted simultaneous conclusion.
If \(j_*T_m d=0\), (11) gives vanishing of the single class.
Conversely, from \(i:G\hookrightarrow L\) with \(i_*d=0\), use \(i^m:G^m\hookrightarrow L^m\).
The identity \(i^m\delta_S^G=\delta_S^L i\) kills each term.
Both constructions preserve finite generation of the given ambient group since only a finite power or finitely many stable letters are needed.

For the forward implication without an overgroup, let \(f_1,f_2,f_{12}:G^m\to G^{m+1}\) fix the first \(m-1\) entries and replace the last entry \(g\) by \((g,e),(e,g),(g,g)\), respectively.
Then
\[
                    T_{m+1}=\big((f_1)_*+(f_2)_*-(f_{12})_*\big)T_m.
\]
A subset omitting the last coordinate receives total factor \(1+1-1\).
Every subset containing it yields the three new choices with signs \(+,+,-\).
This gives no reverse implication on the original powers.

### Restricting two-cocycles

Let \(B\) be an abelian group with trivial action, written additively, and let \(\omega\) be a normalized \(B\)-valued two-cocycle on \(G^m\).
For \(m\ge3\),
\[
                \sum_{S\ne\varnothing}(-1)^{|S|-1}[\delta_S^*\omega]=0
                              \quad\text{in }H^2(G;B).                \tag{12}
\]
Indeed use the central extension \(B\times G^m\) with multiplication
\[
                (b,g)(b',h)=(b+b'+\omega(g,h),gh).
\]
Choose lifts \(v_i(g)\) of the \(i\)-th coordinate embeddings sending identity to identity, and take \(v_S(g)\) to be their product for \(i\in S\) in increasing order.
Its defect \(b_S(g,h)=v_S(g)v_S(h)v_S(gh)^{-1}\in B\) represents the restricted class since a change of lifts adds a coboundary.
Moving each \(v_i(h)\) past the factors \(v_j(g)\) with \(j>i\) gives
\[
       b_S(g,h)=\sum_{i\in S}b_{\{i\}}(g,h)
                +\sum_{i<j,\ i,j\in S}[v_j(g),v_i(h)],
                 \qquad [u,v]=uvu^{-1}v^{-1}.
\]
All indicated commutators are central since distinct coordinates commute in the quotient.
Each term requires at most two indices, so toggling an unused index in \(S\) gives exact cancellation in (12).

For a cocycle on \(L\) pull it back along \(lj\) and apply (12).
The restricted classes are all equal by the stable letters, since conjugating the lifts by any lift of a stable letter preserves their central defects.
As the signs sum to one, the common restriction class is zero.
An unnormalized cocycle differs from a normalized one by a constant coboundary.
For a real cocycle with restriction \(b(g)+b(h)-b(gh)\), twisting by its exponential gives on the subgroup the ordinary regular generators times the scalars \(\exp(isb(g))\), in suitable coordinates at real parameter \(s\).
In the normalized left regular convention conjugate by the diagonal unitary of entries \(\exp(isb(h))\).
This preserves the identity trace and needs no boundedness of \(b\).
In particular, applying the construction with \(m=3\) to any proposed ambient group preserves all equalities already achieved while making every scalar twist from the new group trivial in cohomology on the previous group.

### Application and scope

Since \(T_m\) sends the unit to the unit and respects conjugation,
\[
                         N(T_m a)-\mathbf 1_{G^m}=T_m d
\]
for (7), with trace zero.
Equation (11) gives the equivalence allowing enlargement.
Under (2) the value on \(d\) is one, so (8) precludes killing it in any torsion-free overgroup.
Conversely a vanishing as in (11) for this \(d\) would suffice for (1) after a possible further change of group by C2909.
Attainability of (1) alone makes no assertion about vanishing of this particular class.

For comparison with the conjugacy construction, [Berrick, Chatterji and Mislin, Definitions 4.1 and 4.3](../literature/pdf/BCM04--author.pdf#page=13) use commuting copies and HNN identifications involving a diagonal.
Their [Theorem 4.9](../literature/pdf/BCM04--author.pdf#page=16) gives a pervasively acyclic overgroup preserving countability and the prime powers occurring as element orders.
That result concerns a tower and also preserves conjugacy distinctions among the original elements.
Here we impose a finite list of conjugacies, allowing the loss of such distinctions, and prove the required vanishing on each finite base by (9).
The comparison is at the level of the stated definitions and theorem, with no reliance on acyclicity.
A search on acyclic and binate groups and reduced assembly, including the abstract of [Ber11](https://arxiv.org/abs/1006.4009v1), provided context for this comparison.
I found no resolution there of the compatible characteristic-two equations for reduced projection classes.

The criterion leaves open whether the maps exist.
In particular, producing small projection traces does not specify their values under (2).
No implication from existence of (1) to the specific real predecessor of [C2890](Yin_C_A2890_v1.md#the-two-pairs-used-at-the-top-scale) is used or established.

## Current assessment

[Selected decision](#decision-reviewed-characteristic-two)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:34 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The equivalent linear, multiplicative and odd assembly criteria for absence of the integral scalar gap, the integral alternating formula, enlargement, two-cocycles and the band test. |
| argument | [Argument](#argument) | Realization of finite systems by HNN extensions, elimination of doubles, the residue field construction, graded bundle isomorphism, propagation on powers and the central defect calculation. |
| dependency | [C2909](Yin_C_A2909_v1.md#decision-reviewed-conjugate-sum) | Equivalence of the conjugate sum and the integral scalar gap when allowing a change of torsion-free group. |
| dependency | [C2912](Yin_C_A2912_v1.md#decision-reviewed-assembly-twists) | The ordinary assembly pairing on finite bases and the scope of the conditional application to simultaneous twists. The integral identity (9) is proved here. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | The HNN normal form including vertex injection, as specified under the normal-form source. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Cyclic reduction and preservation of torsion-freeness in the HNN construction. |
| support | [C2890](Yin_C_A2890_v1.md#decision-reviewed-odd-reduction) | The distinct necessary condition for the proposed real predecessor. |
| support | [BCM04](../literature/pdf/BCM04--author.pdf#page=13) | Parallel with the HNN construction and acyclic embedding in Section 4, used for comparison only. |
| support | [Ber11 search context](#application-and-scope) | Abstract on binate embeddings and related isomorphism problems, for context only. |

### Decision reviewed-characteristic-two

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:40 |
| status | proved |
| reason | The independent review verifies the integral cancellation, the realizations by torsion-free extensions and all four equivalent conditions. The additive criterion retains two-torsion. Existence of the compatible maps and of the proposed real predecessor remain undecided. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The equivalent linear, multiplicative and odd assembly criteria for absence of the integral scalar gap, the integral alternating formula, enlargement, two-cocycles and the band test. |
| argument | [Argument](#argument) | Realization of finite systems by HNN extensions, elimination of doubles, the residue field construction, graded bundle isomorphism, propagation on powers and the central defect calculation. |
| dependency | [C2909](Yin_C_A2909_v1.md#decision-reviewed-conjugate-sum) | Equivalence of the conjugate sum and the integral scalar gap when allowing a change of torsion-free group. |
| dependency | [C2912](Yin_C_A2912_v1.md#decision-reviewed-assembly-twists) | The ordinary assembly pairing on finite bases and the scope of the conditional application to simultaneous twists. The integral identity (9) is proved here. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | The HNN normal form including vertex injection, as specified under the normal-form source. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Cyclic reduction and preservation of torsion-freeness in the HNN construction. |
| support | [C2890](Yin_C_A2890_v1.md#decision-reviewed-odd-reduction) | The distinct necessary condition for the proposed real predecessor. |
| support | [BCM04](../literature/pdf/BCM04--author.pdf#page=13) | Parallel with the HNN construction and acyclic embedding in Section 4, used for comparison only. |
| support | [Ber11 search context](#application-and-scope) | Abstract on binate embeddings and related isomorphism problems, for context only. |
| review | [R2903](../audits/reviews/Yin_R_A2903_v1.md#finding) | Independent review of the entire statement and argument, all source interfaces, the finite subsystem test and the limits under passage to overgroups. |
