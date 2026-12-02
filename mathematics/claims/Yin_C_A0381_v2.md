---
author: Yin
---

# Finite free-word coefficients cannot normalize the two-coset cyclic inverse

## Statement

Let \(G=K*H\), where \(K\) is a nontrivial finitely generated torsion-free group and \(H=F(a,b)\).
Use the actual group von Neumann algebras \(N_J=\mathcal N(J)\) and affiliated rings \(U_J=U(N_J)\), with the canonical subgroup embeddings into \(U_G\).
Fix \(1\ne t\in K\), and put \(d=1-t\) and \(r=d^{-1}\in U_K\).
The inverse is actual, since \(t\) has infinite order.
This is the actual model of [C381 v1](Yin_C_A0381_v1.md#statement), within the [current rationality-criterion contract](../tasks/Yin_T_A0003_v3.md#contract).
Write
\[
       \mathcal K=N_K,\qquad \mathcal H=\mathbb CH,
\qquad \mathcal B=\operatorname{alg}(\mathcal K,\mathcal H)\subset N_G.
\]
All elements of \(\mathcal B\) are bounded and use finitely many factor coefficients and finitely many products.
Let \(E_K:N_G\to N_K\) denote the canonical trace-preserving conditional expectation.
Then
\[
 1\ne h\in H,\quad q\in\mathcal B,\quad
 q(1+h)r\in N_G\quad\Longrightarrow\quad q=0.             \tag{1}
\]
The same conclusion holds entrywise for a finite column with entries in \(\mathcal B\).
It concerns left normalization of the specified two-coset expression, not a counterexample to the general kernel-projection question and not an exclusion of rational matrix elimination.

More generally, bounded right multiplication by a factor affiliate satisfies
\[
       z\in\mathcal B,\quad v\in U_K,\quad zv\in N_G
                    \quad\Longrightarrow\quad zv\in\mathcal B.
                                                               \tag{2}
\]
No regularity or division assumption on \(D_K\) is used.
In particular, (2) gives the exact boundedness condition
\[
       z\in\mathcal B:\qquad zr\in N_G
                   \quad\Longleftrightarrow\quad z\in\mathcal Bd.
\]
For the forward implication use \(z=(zr)d\) and (2); for the reverse implication write \(z=wd\) with \(w\in\mathcal B\), so \(zr=w\).

For arbitrary proper left ideals \(I\subset\mathcal K\) and \(J\subset\mathcal H\), the actual algebra \(\mathcal B\) also satisfies
\[
                           \mathcal B I\cap\mathcal B J=\{0\}.
\]
All three assertions are proved below, including the actual algebraic free-product identification used for this ideal calculation.

## Inputs

[C381 v1](Yin_C_A0381_v1.md#decision-reviewed-single-coset-descent) supplies the fixed actual subgroup model, canonical affiliated embeddings and the freeness of its bounded factor algebras.
Its accepted single-coset kernel recovery remains at its original scope; no claim about arbitrary \(B\) is inherited.
The earlier \(N_K\)-only cutoff calculation remains at [its fixed proof](Yin_C_A0381_v1.md#a-minimal-two-coset-cutoff-test), and the other controls remain at [their fixed scope](Yin_C_A0381_v1.md#scope-and-limits).
The present argument establishes the larger \(\mathcal B\)-coefficient obstruction without copying that earlier norm calculation.

[The finite-tracial affiliated and common-cutoff construction](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) supplies the actual closed affiliated ring operations and spectral truncations.
Conditional expectations below act only on bounded operators.
The scalar and module-valued word orthogonality, algebraic injectivity and adapted-basis normal form are proved here; no unverified general free-product localization theorem is used.

## Argument

### Centered words and the actual algebraic free product

Let \(\mathcal K^\circ=\ker(\tau|_{\mathcal K})\) and \(\mathcal H^\circ=\ker(\tau|_{\mathcal H})\).
The scalar trace is faithful on both factor algebras.
Their freeness in the actual \(N_G\) follows from the reduced free-product group normal form and normality in each bounded factor, as in [C381 v1's finite-word calculation](Yin_C_A0381_v1.md#a-bounded-coefficient-lemma).

For two reduced centered words \(w=x_1\cdots x_m\) and \(w'=y_1\cdots y_n\), their scalar \(L^2\) inner product vanishes unless their lengths and factor patterns agree.
When they agree,
\[
                         \tau(w^*w')=\prod_{j=1}^m\tau(x_j^*y_j).
                                                               \tag{3}
\]
Indeed, if the first factors have different types, the full product \(w^*w'\) is an alternating centered word and has zero trace.
If they have the same type, split \(x_1^*y_1\) into its scalar trace and centered part.
The centered term again forms an alternating centered word of zero trace; the scalar term reduces to the words with their first factors removed.
Induction proves (3), including the case when one word is exhausted before the other.

Every finite expression in \(\mathcal B\) expands into a finite sum of scalar and alternating centered words.
For any proposed finite linear relation between these words, perform complex Gram--Schmidt in the finite-dimensional spans of the factor coefficients occurring in that relation.
The resulting products of orthonormal factor vectors are orthonormal by (3), separately for each length and factor pattern.
Consequently their coefficients vanish, giving the usual direct tensor normal form on \(\mathcal K^\circ\) and \(\mathcal H^\circ\).
This proves that the canonical map
\[
                         \mathcal K*_{\mathbb C}\mathcal H
                                     \longrightarrow N_G
\]
is injective and has image \(\mathcal B\).
No orthonormal Hamel basis of an infinite-dimensional factor is assumed: only the finitely many coefficients of the expression being tested are orthonormalized.

### A finite right K expansion with scalar orthogonality

For every \(z\in\mathcal B\), there are finitely many \(u_1,\ldots,u_m\in\mathcal B\) and \(a_1,\ldots,a_m\in\mathcal K\) such that
\[
 z=\sum_{j=1}^m u_j a_j,
\qquad E_K(u_i^*u_j)=\delta_{ij}1.                       \tag{4}
\]
Each \(u_j\) is either the empty prefix \(1\), or a reduced centered word whose final factor belongs to \(\mathcal H^\circ\).

To construct this expansion, first use the centered expansion above.
If a word ends in a \(K\)-factor, put its last factor into \(a_j\), leaving a prefix ending in \(H\), unless the prefix is empty.
If it ends in \(H\), take its terminal coefficient to be \(1\).
Orthonormalize the finite-dimensional spans of the centered factor coefficients in the prefixes, and expand all prefixes in the corresponding finite set of product words.
Combine identical prefixes by adding their right \(\mathcal K\)-coefficients.
This yields (4) with distinct normalized product prefixes and with the empty prefix included at most once.

To verify its conditional expectation identity, let \(a,b\in\mathcal K\).
Center their scalar parts and apply (3) to \(u_i a\) and \(u_j b\).
Since every nonempty prefix ends in \(H\), appending the centered part of \(a\) or \(b\) adds a final \(K\)-factor without merging a prefix factor.
The prefix-word orthogonality therefore gives
\[
            \tau((u_i a)^*u_j b)=\delta_{ij}\tau(a^*b).
                                                               \tag{5}
\]
The empty prefix satisfies the same formula: a word containing an \(H\)-factor is orthogonal to \(L^2(N_K)\).
By \(N_K\)-bimodularity of \(E_K\), the left side of (5) equals \(\tau(a^*E_K(u_i^*u_j)b)\).
Taking \(a=1\) and testing against all \(b\in N_K\) proves the second identity in (4), by faithfulness of the trace.

### Recovering bounded coefficients after multiplication by an affiliate

Let \(z\in\mathcal B\), \(v\in U_K\), and assume \(Y=zv\in N_G\).
Choose (4), and put
\[
 e_n=1_{[0,n]}(|v|)\in N_K,\qquad
 b_j=E_K(u_j^*Y)\in N_K.
\]
Then \(e_n\uparrow1\) strongly and \(ve_n\) is bounded.
The affiliated identity
\[
                         Y e_n=\sum_i u_i a_i v e_n
\]
is thus an equality of bounded operators.
Applying \(E_K\) after bounded left multiplication by \(u_j^*\) gives
\[
 \begin{split}
 b_j e_n
   &=E_K(u_j^*Y)e_n
     =E_K(u_j^*Y e_n)\\
   &=\sum_i E_K(u_j^*u_i)a_i v e_n
     =a_j v e_n.                                       \tag{6}
 \end{split}
\]
Every argument of every conditional expectation in (6) is bounded.
In particular,
\[
                   Y e_n=\left(\sum_j u_j b_j\right)e_n.
\]
Both operators outside the rightmost \(e_n\) are bounded, so strong convergence \(e_n\uparrow1\) gives
\[
                         Y=\sum_j u_j b_j\in\mathcal B.  \tag{7}
\]
This proves (2) without applying conditional expectation to any unbounded operator.
For completeness, (6) also gives the actual affiliated identity \(a_jv=b_j\): multiplication by \(e_n\) converges in measure to the original affiliate, so the two sides have the same measure limit.
Only this last optional coefficient identity uses measure convergence; the membership conclusion (7) follows from equality of bounded operators and a strong projection limit.

### Two proper factor left ideals have disjoint terminal normal forms

Let \(I\subset\mathcal K\) and \(J\subset\mathcal H\) be proper left ideals.
Then
\[
                         \mathcal B I\cap\mathcal B J=\{0\}.
                                                               \tag{8}
\]
To prove this, choose a complex vector-space basis of \(I\) and extend it, together with \(1\), to a Hamel basis of \(\mathcal K\).
The extension is possible because properness implies \(I\cap\mathbb C1=\{0\}\).
Do the same for \(J\) and \(\mathcal H\).
Write \(V_K,V_H\) for the spans of the nonunit basis vectors, so
\[
 \mathcal K=\mathbb C1\oplus V_K,\quad I\subset V_K,
\qquad
 \mathcal H=\mathbb C1\oplus V_H,\quad J\subset V_H.
\]
The scalar and alternating words in these nonunit bases form a basis of \(\mathcal B\).
One can obtain this from the centered normal form without assuming these bases are centered.
The map \(v\mapsto v-\tau(v)1\) identifies each complement \(V_K,V_H\) with its centered counterpart.
On a word of length \(n\), replacing each letter by its centered part changes only terms of smaller length.
Thus the leading length component of any finite relation is an injective tensor change of basis in the centered normal form.
Its coefficients vanish, and descending induction on the maximal length proves independence.
Spanning follows by splitting every factor into scalar and complement parts and merging adjacent equal-factor letters.

The subspace \(\mathcal B I\) is exactly the span of basis words whose final letter belongs to the chosen basis of \(I\).
For one inclusion, multiply an arbitrary normal word by an element of \(I\).
If the word ends in an \(H\)-letter, append that element's \(I\)-basis expansion.
If it ends in a \(K\)-letter, merge the last letter with the element of \(I\); left-ideal stability puts the product back in \(I\), with no scalar component in the adapted decomposition.
The empty word is immediate.
Conversely, every word ending in an \(I\)-basis letter belongs to \(\mathcal B I\).
The identical argument identifies \(\mathcal B J\) with words ending in a \(J\)-basis letter.
These are disjoint subsets of the normal-form basis, since their last factor types differ.
This proves (8).
The ideals need not be norm closed, self-adjoint or generated by projections.

### Application to the cyclic inverse

Fix \(1\ne h\in H\), and set \(c=1+h\).
Both \(d=1-t\) and \(c\) are actual affiliated units, since \(t,h\) have infinite order and hence Haar circle spectral measures.
Their inverses are unbounded: the circle functions \((1-z)^{-1}\) and \((1+z)^{-1}\) have unbounded essential supremum.
Consequently
\[
                      I=\mathcal Kd,\qquad J=\mathcal Hc
\]
are proper left ideals in their respective factor algebras.
Indeed, an equality \(ad=1\) with \(a\in N_K\) would give \(a=r\) in \(U_G\), contradicting boundedness of \(a\).
Similarly an equality \(bc=1\) with \(b\in\mathbb CH\subset N_H\) would make the actual \(c^{-1}\) bounded.

Suppose \(q\in\mathcal B\) and \(Y=qcr\in N_G\).
Since \(z=qc\in\mathcal B\), (2) gives \(Y\in\mathcal B\).
Multiplication by \(d\) in the actual affiliated algebra gives
\[
                     qc=Yd\in\mathcal Bc\cap\mathcal Bd.
\]
More explicitly, \(\mathcal Bd=\mathcal B I\) and \(\mathcal Bc=\mathcal B J\), since multiplying \(\mathcal B\) on the right by either factor algebra gives \(\mathcal B\) again.
Equation (8) gives \(qc=0\).
Multiplication by the actual inverse of \(c\) gives \(q=0\), proving (1).
Apply the scalar result to each entry of a finite column to obtain its stated consequence.

## Limits and direct inputs

The obstruction now covers every finite word in bounded \(K\)-coefficients and group-ring \(H\)-coefficients, not merely a cutoff from \(N_K\).
It does not cover entries obtained through genuine inverses of mixed \(K/H\)-matrices unless those entries are separately shown to belong to \(\mathcal B\).
It also does not refute the implication \(p_{\ker x}\in N_H\Rightarrow p_{\ker x}\in D_H\) for the original one-inverse test.
The calibration \(x=-(1+h)r\) remains an actual unit, with zero kernel.

The new proof uses only the actual subgroup embeddings, finite-tracial affiliated operations and bounded conditional expectations already specified in [C381 v1's inputs](Yin_C_A0381_v1.md#inputs-and-operator-conventions), together with the freeness of the canonical free factors.
It does not use \(D_H\) being a division ring, although that input remains necessary for the earlier positive descent statements retained in C381 v1.
The finite-prefix construction and the ideal normal form are proved above and require no additional external source theorem.
The original C381 v1 and its independent review retain their earlier scope.
The complete new chain was independently checked in [R315 v2](../audits/reviews/Yin_R_A0315_v2.md#whole-finding).

## Assessment history

### Decision finite-word-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T10:13 |
| status | open |
| reason | The finite orthogonal-prefix expansion, bounded coefficient recovery, actual algebraic free-product normal form and enlarged cutoff obstruction await independent whole-chain inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded right multiplication by every K-affiliate, exact cyclic boundedness ideal, zero intersection of extended proper factor left ideals, and no nonzero finite-word scalar or finite-column left normalization of the specified two-coset inverse. |
| argument | [Argument](#argument) | Complete finite Gram-Schmidt construction, actual scalar and conditional-expectation orthogonality, bounded-only extraction and strong-limit recovery, adapted-basis terminal-word independence, properness, ideal directions and final affiliated multiplication. |
| dependency | [Accepted actual model and free factors](Yin_C_A0381_v1.md#decision-reviewed-single-coset-descent) | Only the canonical actual subgroup embeddings, free-factor trace and bounded conditional-expectation setting; no general kernel descent or enlarged normalization obstruction is inherited. |
| dependency | [Affiliated and spectral foundations](../audits/literature/Lin00/Yin_U001.md#lin00-u001) | Actual finite-tracial affiliated ring operations and bounded spectral truncations; conditional expectation is never applied to an unbounded product. |

### Decision reviewed-finite-word-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-02T10:54 |
| status | proved |
| reason | Independent whole-chain inspection verifies finite orthogonal prefixes, bounded recovery for every factor affiliate, all proper factor left ideals and the entire finite-word scalar and finite-column obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantified bounded-product, exact ideal and no-normalization assertions, with the original kernel-projection problem left open. |
| argument | [Argument](#argument) | Whole actual free-product identification, finite prefix construction, bounded-only extraction, strong-limit argument, adapted terminal bases and affiliated application. |
| dependency | [Accepted actual model and free factors](Yin_C_A0381_v1.md#decision-reviewed-single-coset-descent) | Only actual subgroup inclusions, canonical free-factor trace and bounded conditional-expectation setting; no enlarged conclusion is inherited. |
| dependency | [Affiliated and spectral foundations](../audits/literature/Lin00/Yin_U001.md#lin00-u001) | Actual finite-tracial affiliated operations and bounded spectral truncations, at the selected review's precise source scope. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0315_v2.md#whole-finding) | Entire statement, new proof, actual input interfaces and all algebraic, operator and original-Task boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-finite-word-obstruction)
