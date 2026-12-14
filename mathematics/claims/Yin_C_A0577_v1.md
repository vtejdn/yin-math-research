---
author: Yin
---

# Soficity of the whole graph of groups from an exact coloring

The research delegate investigating recursive presentations for Yin developed this argument on 14 December 2026 UTC along [S32](../strategies/Yin_S_A0032.md#mechanism) for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The [exact model of C557](Yin_C_A0557_v1.md#the-group-for-an-exact-finite-coloring) takes its additive group from the coloring and can lose coordinates of unused patterns.
To approximate the entire [group of C576](Yin_C_A0576_v1.md#the-group-and-its-marking), we retain independent coordinates modulo large odd integers.
The coloring supplies a second finite quotient that detects the missing distinction between \(j\) and \(2\mathbb Zj\).
The two quotients together preserve the reductions of any given finite list of words.

## Statement

Let \(P_e\) be the group constructed in [C576](Yin_C_A0576_v1.md#statement) when the pruned list is nonempty.
Suppose the pruned rules admit an [exact finite coloring with action through \(\Lambda\)](Yin_C_A0576_v1.md#the-coloring-data), in particular when \(M_e\) halts.
Then \(P_e\) is sofic.

More precisely, there are finite quotients \(\Lambda_n\) of \(\Lambda\) through which this action factors and which separate every fixed finite set eventually.
Use \(R=\mathbb Z[1/2]\) and define
\[
           D_n=Rj\ \oplus\ \bigoplus_{\alpha\in\mathcal A}
                                  R[\Lambda_n]a_\alpha,\qquad
           V_n=B(D_n)\rtimes\Lambda .                              \tag{1}
\]
The action on \(D_n\) factors through \(\Lambda_n\).
Let \(J_n\) be the multiple HNN extension with vertex \(V_n\), keeping the loop letters of \(P_e\) and using the images \(E_{h,n}\) of their additive subgroups in \(D_n\) with the same formulas for the automorphisms.
Each \(J_n\) is sofic.
The natural epimorphisms \(P_e\to J_n\) are eventually injective on each finite set and are compatible with the fixed quotient \(E\) of [C576, (4)](Yin_C_A0576_v1.md#the-word-problem-and-the-finite-quotient).
Thus they induce epimorphisms of its kernels \(P_e'\to J_n'\) with the same convergence.
This includes marked convergence on any fixed finite tuple in any finite power of these groups with an arbitrary fixed direct factor.

For \(B'(D_1)=N(D_1)\rtimes L'\), the group \(J_n'\) has vertex \(B'(D_n)\rtimes\Lambda'\).
With \(c\) ranging over a transversal of \(\Lambda/\Lambda'\) it has loops \(chc^{-1}\) with incident groups \(B'(cE_{h,n})\) and the corresponding translated automorphisms.
The analogous description holds for \(P_e'\).
These statements leave the rank comparison on the graph to a separate argument.

## Argument

### The finite actions

Let the exact model be a nonempty finite set \(X\) with the indicated \(\Lambda\)-action and write \(\Pi\) for the permutation image.
For \(\Lambda_n\) take the joint image in \(\Pi\) and a finite quotient separating the ball of radius \(n+1\) in \(\Lambda\).
Such finite quotients exist by [the free group argument of C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) and [the polynomial reduction of C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients).
In particular no generator maps to the identity.
The basis replacements after [C576, (3)](Yin_C_A0576_v1.md#the-group-and-its-marking) work on \(D_n\) as well.
Hence the edge automorphisms descend and every \(E_{h,n}\) except \(E_{x,n}=2\mathbb Zj\) is an \(R\)-direct summand.
The additive quotient map \(D\to D_n\) and the identity on the other generators give the stated epimorphism.

For a fixed reduced word in \(P_e\), use all \(\Lambda\)-positions in the intervening vertex coefficients together with \(1\) and all the \(s\) in (3) of C576.
When these finitely many positions are separated, a vertex element with nonzero additive entries retains those nonzero entries.
Membership of each entry in every indicated edge subgroup is unchanged by the same basis test, including the test on \(2\mathbb Zj\).
All \(\Lambda\)-coordinates in the vertex group itself are unchanged.
Thus a reduced word with stable letters remains reduced and a nontrivial vertex element remains nontrivial.
The [normal form of C576](Yin_C_A0576_v1.md#the-group-and-its-marking) gives eventual separation, applying this to pairwise differences for finite sets.
The quotient to \(E\) only uses the \(L,\Lambda\) entries, so a preimage of a kernel element is already in the kernel.
Convergence for the indicated direct products follows by checking words coordinate by coordinate.

### The kernel of the permutation action

Fix \(n\), put \(\Lambda_0=\ker(\Lambda\to\Lambda_n)\), and let \(K_n\) be the kernel of \(J_n\to\Lambda_n\) sending every loop to the identity.
It has vertex
\[
                        V_0=B(D_n)\times\Lambda_0                 \tag{2}
\]
since \(\Lambda_0\) acts trivially on \(D_n\).
Take representatives \(c\in\Lambda\) of \(\Lambda_n\).
For each \(c,h\) take a separate loop \(t=chc^{-1}\) on \(B(E_t)\), where here
\[
              E_t=cE_{h,n},\qquad \theta_t=c\theta_h c^{-1}.       \tag{3}
\]
For \(x\) this subgroup still uses \(2\mathbb Zj\).
Formula (3) refers to the action of \(\Lambda\) on the additive coordinates, with the induced action on \(B\).

To verify this graph description, move representatives to the right in a word using \(ch=(chc^{-1})c\) and its inverse-letter version.
Absorb the correction in \(V_0\) whenever a product of representatives and vertex elements is rewritten.
The last representative is trivial for a kernel word, taking the identity as representative of its coset.
Conversely a pinch between expanded letters \(ch^{\pm1}c^{-1}\) and \(c'h^{\mp1}(c')^{-1}\) with \(v\in V_0\) between them requires \(c^{-1}vc'\in B(E_{h,n})\).
Projection to \(\Lambda_n\) forces \(c=c'\).
The remaining condition is exactly \(v\in B(cE_{h,n})\).
Thus the abstract graph embeds by normal form.

For \(J_n'\) use representatives of \(E\) of the form \(\ell c\) for \(\ell\) in a transversal of \(L/L'\) and \(c\) in a transversal of \(\Lambda/\Lambda'\).
The \(\ell\)'s commute with every stable letter and with \(c\), so the conjugated letters only require the index \(c\).
Now the pinch test forces \(c=c'\) by projection to \(\Lambda/\Lambda'\) and then requires \(v\in B'(cE_{h,n})\), since the vertex kernel has \(L\)-entry in \(L'\).
This gives the claimed description by the same argument, which also works before quotienting \(D\).
In particular no invariance of \(E_{h,n}\) under the whole of \(\Lambda\) is needed.

### The action on the coloring coordinates

Let \(p_\alpha\in R^X\) be the indicator of the set of points of pattern \(\alpha\).
Write \(\mathbf 1\) for the constant function of value one.
There is an equivariant \(R\)-linear map
\[
   P:D_n\longrightarrow \mathcal T=(R^X)^2,\qquad
   j\longmapsto(0,\mathbf 1),\qquad
   g a_\alpha\longmapsto(g p_\alpha,0),                            \tag{4}
\]
where \(g\in\Lambda_n\) acts by pullback by \(g^{-1}\).
We have \(P(a)=(\mathbf 1,0)\).
The exact color identity \(\alpha_{s\xi}(w)=\alpha_\xi(ws)\) gives \(P(su_{s,w,i})=P(v_{s,w,i})\), so \(P(r_{s,w,i})=0\) for every test.

For each \(t\) in (3) there is an automorphism \(M_t\) of \(\mathcal T\) with
\[
                  P\theta_t(y)=M_tP(y)\qquad(y\in E_t).           \tag{5}
\]
Before translating by \(c\), for \(d_{z,\alpha}\) double the first entry precisely on the support of \(p_\alpha\), keeping the second entry fixed.
The supports of the indicators are disjoint, and the prescribed fixed \(z\) has image zero or \(P(j)\).
For \(b_j\) take the shear \((f,g)\mapsto(f,g+f)\).
For \(b_r\) with \(r\ne j\) and for \(x\) use the identity.
Conjugate these maps by the permutation action of \(c\) to obtain (5).

The group \(M\) generated by the \(M_t\)'s fixes \(P(j)\) and lies in the product of the dyadic triangular groups in [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter).
It is amenable by the Følner calculation there.
Use finite nonempty right Følner sets \(\Omega\subset M\), obtained by inversion from left Følner sets.
A letter \(t\) takes the state \(m\) to \(m'=mM_t^{-1}\), whenever both are in \(\Omega\).
Then
\[
                    m'P(\theta_t y)=mP(y)\quad(y\in E_t).        \tag{6}
\]
For any fixed finite list of paths, the proportion of starting states where some path leaves \(\Omega\) tends to zero, by summing the boundary losses for the finitely many successive right multipliers.

### Finite quotients at the vertices

Take any finite list of words in \(K_n\), written using vertex elements and stable letters with signs.
Fix normal form reductions in advance and include all intermediate vertex elements and vertex multiplications.
Choose a nonnegative integer \(q\) so that all additive coordinates required, including both sides of each pinch, lie in
\[
              D^{(q)}=2^{-q}\mathbb Z^d\subset D_n=R^d,
                    \qquad d=1+|\Lambda_n|\,|\mathcal A|,
\]
in the basis in (1).
All required vertex elements lie in \(V^{(q)}=B(D^{(q)})\times\Lambda_0\).
For a positive odd integer \(b\) and each \(m\in\Omega\) use the additive homomorphism
\[
 \rho_m:D^{(q)}\longrightarrow
     (D_n/bD_n)\oplus(\mathcal T/2\mathbb Z^{2|X|}),\qquad
 y\longmapsto\big(y\bmod bD_n,\ mP(y)\bmod 2\mathbb Z^{2|X|}\big).  \tag{7}
\]
Its image is finite.
The first factor is finite since two is invertible modulo \(b\).
For the second, the images of a finite integral basis of \(D^{(q)}\) have dyadic entries with a common bounded denominator.
Only the additive quotient is used in this factor.

Send the row and center entries of \(B(D^{(q)})\) through \(\rho_m\).
Reduce \(v\) and the matrix in \(L\) modulo one common positive multiple of \(b\) and the exponents of all the finite images of (7).
Take this multiple large enough to retain every required nontrivial \(v\) or \(L\) entry relative to the identity.
These formulas are homomorphisms since all the products of coordinates and the \(L\)-action in [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) use integer multiplication on the additive group, and the common modulus annihilates its images.
On \(\Lambda_0\) take a single finite quotient separating all the required nonidentity elements by residual finiteness of \(\Lambda\).
Write \(\pi_m:V^{(q)}\to Q_m\) for the combined map onto its finite image.

There are two properties needed for the word reductions.

1. For a state transition \(m\to m'=mM_t^{-1}\) within \(\Omega\), take
   \[
        E_t^- = E_t\cap D^{(q)}\cap\theta_t^{-1}(D^{(q)}),
                        \qquad E_t^+=\theta_t E_t^- .              \tag{8}
   \]
   Here the preimage is taken on \(E_t\).
   The correspondence
   \[
        \pi_m(g)\longmapsto\pi_{m'}(\theta_t g)
                     \qquad(g\in B(E_t^-))                          \tag{9}
   \]
   is an isomorphism between the indicated subgroup images, with target \(\pi_{m'}(B(E_t^+))\).
   Indeed for an \(R\)-direct summand \(E_t\) one has \(E_t\cap bD_n=bE_t\), preserved by \(\theta_t\) in both directions.
   For a translate of \(x\) the automorphism is the identity.
   This proves equivalence of vanishing of the first component of (7) on both sides.
   The second components are equal by (6), and the \(v,L\) reductions are identical.
   Thus the two kernel tests agree, proving (9).
   Every specified pinch is covered by (8), using the image in (8) for an inverse pinch.

2. For all sufficiently large odd \(b\), every tested nonidentity vertex element stays nontrivial in every \(Q_m\).
   Moreover every specified vertex element outside a tested edge group stays outside the image of that edge group on its relevant side of (9).
   For the first assertion the only remaining case is a nonzero dyadic entry, detected by reduction modulo all sufficiently large odd \(b\) after clearing powers of two.
   For the second, an excluded nontrivial \(\Lambda_0\)-component is detected by its own quotient.
   For \(y\notin E_t\) with \(E_t\) a dyadic direct summand, detect a nonzero component of \(y\) on a free complement in the basis used to split \(E_t\).
   It remains nonzero modulo all sufficiently large odd \(b\), excluding membership even in the image of the entire summand.
   For \(E_t=2\mathbb Z j\) the same test works first with the summand \(Rj\).
   The remaining case \(y=\lambda j\), \(\lambda\in R\setminus2\mathbb Z\), has second component in (7) equal to the class of \((0,\lambda\mathbf 1)\) since \(m\) fixes \(P(j)\).
   This is nonzero as \(X\ne\varnothing\), whereas the entire subgroup \(2\mathbb Zj\) has zero second component.
   This proves the assertion for both row and center entries with one choice of \(b\) for the finite list.

### The permutation model

Form the single finite group \(F=\prod_{m\in\Omega}Q_m\), writing \(\iota_m\) for the embedding of its \(m\)-th factor.
Use an auxiliary multiple HNN extension \(U\) of \(F\) with one stable letter \(t_m\) for each pair \((m,t)\) for which \(m'=mM_t^{-1}\) is in \(\Omega\).
Its edge isomorphism is (9) in the two embedded factors, so that
\[
        t_m\iota_m(\pi_m(g))t_m^{-1}
                  =\iota_{m'}(\pi_{m'}(\theta_t g))
                              \qquad(g\in B(E_t^-)).                \tag{10}
\]
This construction also allows \(m=m'\).

Starting at a state where all steps remain in \(\Omega\), read a tested word from right to left.
A vertex element \(g\) at state \(m\) contributes \(\iota_m(\pi_m(g))\) to a word in \(U\) and keeps the state fixed.
The forward step \(t\) from \(m\) contributes \(t_m\), and its reverse step contributes \(t_m^{-1}\).
Multiply the contributions on the left in the order read.
Each prescribed vertex multiplication and pinch has the same effect before and after the reduction, by the homomorphism property and (10).
In particular both readings end at the same state and define the same element of \(U\).
A reduced word with stable letters remains reduced in \(U\).
An inverse pair of the same indexed letter would require an inverse pair in the original word, and the intervening vertex element remains outside the relevant edge image by property 2.
Consequently a tested identity returns to its starting state with value the identity.
A tested nonidentity has nontrivial value in \(U\), by normal form and the preservation of nonidentity vertex values.

We can detect all these finitely many nontrivial values in one finite image of \(U\).
Here is a direct finite permutation argument, related to the [finite path argument of C377 v9](Yin_C_A0377_v9.md#separating-the-vertices).
In the left regular action of \(U\) take the union of the \(F\)-orbits of all vertices visited reading the required words from the identity, including their starting point.
This is a finite set on which \(F\) acts.
For each stable letter of \(U\) restrict its left translation to the pairs staying in this set.
The domain is a union of orbits of its source subgroup in \(F\) and the range a union of orbits of its target subgroup.
The partial bijection intertwines the two actions by (10).
The remaining orbits on both sides are free, of the same finite size and equal in number.
Match them by any bijection of orbit representatives and extend equivariantly using the same edge isomorphism.
Each resulting permutation satisfies the prescribed conjugations on the entire finite set.
Together they give a homomorphism of \(U\) to a finite group \(Q\), preserving the indicated paths from the identity and hence their nonidentity endpoints.
Use \(\overline u\) for the image of \(u\in U\).

On \(\Omega\times Q\) take the permutations
\[
 \begin{aligned}
   g:\ (m,f)&\longmapsto
      \big(m,\overline{\iota_m(\pi_m(g))}\,f\big)
                                   &&(g\in V^{(q)}),\\
   t:\ (m,f)&\longmapsto
      \big(mM_t^{-1},\overline{t_m}\,f\big)
                                   &&(mM_t^{-1}\in\Omega).
 \end{aligned}
\]
For each \(t\) complete the partial bijection arbitrarily between the remaining fibers and use its inverse for the inverse letter.
On the prescribed paths that stay inside \(\Omega\) a tested identity fixes every point of the starting fiber.
A tested nonidentity fixes none, since its second component multiplies on the left by a nonidentity element of \(Q\).
The fraction of excluded states is arbitrarily small by the right Følner property for these finitely many paths.
This proves soficity of \(K_n\).
Indeed, for any finite multiplication table one can choose word representatives and test the words expressing the products and the distinctions between its elements.
The displayed permutations for their representatives have the required product and fixed-point estimates.

By [the finite-extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups), \(J_n\) is sofic since \(K_n\) is normal with finite quotient \(\Lambda_n\).
For any finite multiplication table of \(P_e\) the epimorphism to \(J_n\) is eventually injective on the table.
A sofic approximation on its image gives the required approximation of the original table.
Thus \(P_e\) is sofic, as claimed.

## Current assessment

[Selected decision](#decision-reviewed-whole-graph-soficity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:55 |
| status | open |
| reason | The preservation of reduced words with independent odd reductions and coloring coordinates, and the resulting sofic approximations, await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Soficity in the exact case, the approximants, graph descriptions, epimorphisms and marked convergence. |
| argument | [Argument](#argument) | Whole argument including (1)–(10), the finite permutation image and the Følner limit. |
| dependency | [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) | The group and marking, dyadic basis changes, edge maps, normal form and the fixed congruence quotient in (4). |
| dependency | [C576 on the coloring](Yin_C_A0576_v1.md#the-coloring-data) | The exact finite action survives pruning when the machine halts. |
| dependency | [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Separating finite quotients of the elementary group on the free ring. |
| dependency | [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | Amenability and Følner sets in the group of triangular transformations. |
| dependency | [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Finite quotients of free groups separating any prescribed finite set. |
| dependency | [C555 on finite extensions](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding and soficity with finite quotient. |
| dependency | [HNN normal form](Yin_C_A0377_v3.md#normal-form-source) | Reduced words in the graph groups and the auxiliary extension with finite vertex. |
| support | [C377 v9](Yin_C_A0377_v9.md#separating-the-vertices) | Comparison with the finite permutation proof of residual finiteness. |

### Decision reviewed-whole-graph-soficity

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:07 |
| status | proved |
| reason | The dyadic truncation and odd reduction keep nonmembership in each direct summand, and the extra coloring coordinates detect odd multiples and roots outside the exceptional edge. The finite permutation construction therefore detects every prescribed reduced word off the boundary of the state set. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Soficity in the exact case, the approximants, graph descriptions, epimorphisms and marked convergence. |
| argument | [Argument](#argument) | Whole argument including (1)–(10), the finite permutation image and the Følner limit. |
| dependency | [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) | The group and marking, dyadic basis changes, edge maps, normal form and the fixed congruence quotient in (4). |
| dependency | [C576 on the coloring](Yin_C_A0576_v1.md#the-coloring-data) | The exact finite action survives pruning when the machine halts. |
| dependency | [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Separating finite quotients of the elementary group on the free ring. |
| dependency | [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | Amenability and Følner sets in the group of triangular transformations. |
| dependency | [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Finite quotients of free groups separating any prescribed finite set. |
| dependency | [C555 on finite extensions](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding and soficity with finite quotient. |
| dependency | [HNN normal form](Yin_C_A0377_v3.md#normal-form-source) | Reduced words in the graph groups and the auxiliary extension with finite vertex. |
| support | [C377 v9](Yin_C_A0377_v9.md#separating-the-vertices) | Comparison with the finite permutation proof of residual finiteness. |
| review | [Independent finding R522](../audits/reviews/Yin_R_A0522_v1.md#finding) | Both kernel graphs, finite quotients, the state transitions and finite permutation construction, the whole group and the marked convergence on products. |
