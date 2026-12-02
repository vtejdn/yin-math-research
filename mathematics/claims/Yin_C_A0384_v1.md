---
author: Yin
---

# A regular mixed affiliated closure and measure-closed scalar-fraction families

## Statement

Let \(G=K*H\), where \(K\) is a nontrivial finitely generated torsion-free group and \(H=F(a,b)\).
Use the canonical actual subgroup inclusions into \(U_G=U(\mathcal N(G))\), and write \(D_H=\operatorname{Div}_{U_H}(\mathbb CH)\).
The first assertion is that
\[
 R=\operatorname{Div}_{U_G}(\operatorname{alg}(U_K,D_H))
\]
is a von Neumann regular ring.
In particular \(D_G\subset R\), and every \(x\in D_G\) has its actual kernel projection in \(R\).
No regularity of \(D_K\) is assumed.
The assertion does not identify \(R\cap U_H\) with \(D_H\).

Independently, let \(D\) be a complex division subring of the actual affiliated ring of a finite tracial von Neumann algebra, and let \(F_0,F_1\subset D\) be finite-dimensional complex vector spaces.
If
\[
 u_n=a_n b_n^{-1}\longrightarrow u\quad\text{in measure},
 \qquad a_n\in F_0,\quad 0\ne b_n\in F_1,
\]
then \(u=a b^{-1}\) for some \(a\in F_0\) and \(0\ne b\in F_1\).
The mirror conclusion holds for \(b_n^{-1}a_n\).
This second assertion applies to \(D_H\), but is not applied to the generally nondivision ring \(R\).
It does not establish measure closure of arbitrary fixed-size noncommutative matrix fractions.

## Inputs

The [actual free-factor model](Yin_C_A0381_v1.md#statement) and [Lin93 free-group theorem](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) supply the actual subgroup embeddings, free-factor trace and division ring \(D_H\).
[C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) supplies the bounded two-vertex rank identity over the scalar matrix algebra.
[C142](Yin_C_A0142_v1.md#argument) supplies the explicit range-projection recovery mechanism whose proof is adapted below; its group-division-closure statement is not invoked with an unverified hypothesis on \(D_K\).
The [finite matrix Gram inverse](Yin_C_A0132_v1.md#argument) and [rational-expression Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) are used at their actual affiliated interfaces.
The [FK86 measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) supplies the Hausdorff topological star-algebra operations for the independent scalar-fraction assertion.
Source limitations and the unresolved conditional-expectation route are stated separately below.

## Actual scope and earlier boundaries

Keep the actual model of [C381 v1](Yin_C_A0381_v1.md#statement): \(G=K*H\), where \(K\) is nontrivial, finitely generated and torsion-free, \(H=F(a,b)\), \(1\ne t\in K\), \(r=(1-t)^{-1}\in U_K\), and
\[
 x=A-BrC,\qquad A,B,C\in\mathbb CG,\qquad p_{\ker x}\in N_H.
\]
All affiliated rings and inclusions are those of the canonical group representations.
The objective for this test is \(p_{\ker x}\in\{0,1\}\); the original [Task](../tasks/Yin_T_A0003_v3.md#contract) still quantifies over every finitely generated torsion-free group and every affiliated element.

[C381 v2](Yin_C_A0381_v2.md#decision-reviewed-finite-word-obstruction) excludes all scalar and finite-column left normalizations from \(\mathcal B=\operatorname{alg}(N_K,\mathbb CH)\) on its specified two-coset calibration.
The new argument uses actual matrix kernel projections rather than such normalizers.
[C142](Yin_C_A0142_v1.md#statement), as stated for group division closures, requires both vertex division closures to be regular.
Its proof, rather than its statement alone, is adapted below.
[C373 v3](Yin_C_A0373_v3.md#statement) concerns particular finite-coset expressions and does not provide the general free-product or intersection assertion needed here.
[C169](Yin_C_A0169_v1.md#statement) proves subgroup descent within a free ambient group, which is not the present arbitrary \(K*H\).
Its proof uses exact tree defects and recognizable Fourier series, not a general closure theorem for limits of fixed-size rational realizations.

## An actual regular intermediate ring

Put
\[
 R_1=U_K,\qquad R_2=D_H,\qquad
 S=\operatorname{alg}(R_1,R_2)\subset U_G,
 \qquad R=\operatorname{Div}_{U_G}(S).
\]
Here \(S\) is the image algebra inside \(U_G\); no injectivity assertion for an abstract algebraic free product is included in this notation.
The ring \(R\) is stable under adjoint, since \(S\) is and taking adjoints preserves actual invertibility.
Both \(R_i\) are regular, division-closed \(*\)-subrings of their actual affiliated factors: this is intrinsic for \(U_K\), and [Lin93](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) makes the actual \(D_H\) a division ring.
No property of \(D_K\) is used.

### Bounded vertex rows without square-root closure

If \(L_i\in M_{m_i,N}(R_i)\), set
\[
 q_i=(I_{m_i}+L_iL_i^*)^{-1},\qquad M_i=q_iL_i.
\]
The matrix \(I+L_iL_i^*\) is an actual affiliated unit.
Finite matrix inversion stays in \(M_{m_i}(R_i)\), by the [scalar Gram elimination argument](Yin_C_A0132_v1.md#argument), so \(q_i\) has entries in \(R_i\).
Functional calculus and polar decomposition show that \(q_i\) and \(M_i\) are bounded: the relevant scalar bounds are \((1+s^2)^{-1}\le1\) and \(s/(1+s^2)\le1/2\).
The matrix \(q_i\) is an actual affiliated unit, so multiplication by it preserves the affiliated kernel of \(L_i\).
Thus arbitrary affiliated vertex rows reduce to bounded rows in their respective von Neumann factors without requiring square roots to belong to \(D_H\).

### The common kernel of two vertex rows

Let \(P\) be the actual common kernel projection of \(M_1,M_2\), and let
\[
 Q=s(E_{M_N(\mathbb C)}(P))\in M_N(\mathbb C).
\]
The scalar expectation is the canonical trace applied entrywise.
The two amplified factor algebras are free over \(M_N(\mathbb C)\).
The [two-row argument of C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applies to these bounded rows, giving \(P\le Q\) and, for
\[
 b_i=s((M_iQ)^*(M_iQ)),
\]
\[
 b_1\wedge b_2=0,\qquad b_1\vee b_2=Q-P.
\]
Indeed its rank identity gives the sum of the two support traces equal to \(\operatorname{Tr}(Q-P)\); both supports lie in \(Q-P\), and the projection dimension identity and faithful trace yield the stated zero intersection and full join.

Regularity of \(R_i\), matrix regularity, and the inherited positive definite involution put \(b_i\) in \(M_N(R_i)\), as in [C142's vertex-projection step](Yin_C_A0142_v1.md#rationality-of-the-edge-and-vertex-projections).
With \(W=[b_1,b_2]\) and \(P_d=\operatorname{diag}(b_1,b_2)\), one obtains
\[
 P=Q-W(W^*W+I_{2N}-P_d)^{-1}W^*.                 \tag{1}
\]
The denominator is an actual affiliated unit: \(W\) is injective on the range module of \(P_d\) by the zero intersection, and the added complement is the identity on the orthogonal complement of that module.
The inverse in (1) has entries in \(R\) by scalar Gram elimination in the inverse-closed \(*\)-ring \(R\).
Consequently \(P\in M_N(R)\).
This conclusion concerns the concrete image algebra; it makes no use of abstract free-product injectivity.

### Finite words and graph coordinates

Every finite matrix over \(S\) can be linearized by adjoining coordinates for its finitely many intermediate products.
For a product acting on a column, introduce its suffix values in order, and impose an equation \(v-a w=0\) for each factor multiplication, with \(a\) in one of the two vertex rings.
Sums are retained as linear equations.
All intermediate coordinates are uniquely determined by the original column through actual affiliated products.
Thus projection onto the original coordinates is an isomorphism of affiliated kernel modules, with inverse given by the finitely many recorded product expressions.

The resulting matrix is an additive sum \(Y_1+Y_2\) of two vertex matrices.
Introduce one further column of graph coordinates and use the two rows \([Y_1,-I]\) and \([Y_2,I]\).
Their common kernel maps isomorphically to the kernel of \(Y_1+Y_2\).
The bounded-row construction and (1) therefore put the projection onto this common kernel in a matrix ring over \(R\).

For every such coordinate deletion, write \(P_0\) for the projection onto the larger kernel and \(\pi\) for the constant coordinate projection.
Its restriction to the larger affiliated kernel module is injective.
Therefore
\[
 Z=P_0\pi^*\pi P_0+I-P_0
\]
is an actual affiliated unit: its kernel on \(P_0\) is the kernel of \(\pi P_0\), and on the complementary module it is the identity.
The range projection after deletion is
\[
             \pi P_0 Z^{-1}P_0\pi^*.                  \tag{2}
\]
Its range is exactly the original affiliated kernel module, by the graph isomorphism.
All entries in (2) belong to \(R\).
A bounded inverse for the graph map is not assumed or needed; this is an identity of projection modules over the actual affiliated ring.
It follows that every finite matrix over \(S\) has its actual kernel projection over \(R\).

### Passing through mixed inverses

Every scalar defined rational expression over \(S\) has a finite Schur representation
\[
 x=a-bL^{-1}c,\qquad a,b,c,L\text{ over }S,
 \qquad L\in M_n(U_G)^\times.
\]
This is the usual finite block construction through sums, products and each actually defined inverse, as in [the retained rational-expression linearization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations).
The block matrix
\[
                    \begin{pmatrix}L&c\\b&a\end{pmatrix}
\]
has kernel consisting exactly of \((-L^{-1}cv,v)^{\mathsf T}\) for \(xv=0\).
It is a matrix over \(S\), so its kernel projection has entries in \(R\).
Applying (2) to its last coordinate gives \(p_{\ker x}\in R\).
Finally
\[
                 x^{[-1]}=(x^*x+p_{\ker x})^{-1}x^*\in R
\]
is an inner inverse of \(x\).
This proves that \(R\) is regular.
The same finite construction handles matrix expressions, although scalar inner inverses already establish regularity.

## What the enlargement does and does not recover

The actual inclusion \(\mathbb CG\subset S\) gives \(D_G\subset R\).
For the original test, the calculation supplies
\[
                     p_{\ker x}\in R\cap N_H.
\]
It would suffice to prove the additional assertion
\[
                         R\cap U_H=D_H.                \tag{3}
\]
If (3) held, the same reasoning would treat every \(x\in D_G\) whose kernel projection lies in \(N_H\), not only the one-inverse expression used in C381.
Neither regularity of \(R\) nor its embedding in \(U_G\) proves (3).
In particular, no regularity or division assertion about the original \(D_K\) or \(D_G\) has been obtained.

A retraction that kills the \(K\)-generators cannot provide (3): it would send the unit \(1-t\in U_K\) to zero.
Thus the group retraction \(K*H\to H\) has no unital ring extension on this specified \(R\).
This is a direct obstruction to that proposed specialization, not a counterexample to (3).

The maps \(U_K*_{\mathbb C}\mathbb CH\to U_G\) and \(U_K*_{\mathbb C}N_H\to U_G\) were not proved injective in this investigation.
In the latter abstract free product, a finite right-normal-form expansion would separate terminal \(\mathbb CH\)-coefficients against a nonzero \(e\in N_H\), since nonzero elements of \(\mathbb CH\) are actual units.
Transferring that formal argument to \(U_G\) still needs injectivity, and it would control only finite affiliated words before arbitrary mixed inverses are introduced.
The regular intermediate-ring argument does not supply that injection.

## A finite-window measure-closure test that does work

Let \(D\) be any complex division subring of the actual affiliated ring \(U(M)\) of a finite tracial von Neumann algebra.
Let \(F_0,F_1\subset D\) be fixed finite-dimensional complex vector spaces.
Suppose
\[
 u_n=a_n b_n^{-1}\longrightarrow u\quad\text{in measure},
 \qquad a_n\in F_0,\quad 0\ne b_n\in F_1.
\]
Then \(u\) is again such a fraction, with numerator in \(F_0\) and nonzero denominator in \(F_1\).

Choose bases of the two spaces and give their coefficient direct sum an ordinary Euclidean norm.
Simultaneously multiply \(a_n,b_n\) by a nonzero complex scalar so that the combined coefficient vector has norm one; the fraction is unchanged because that scalar is central.
Pass to a subsequence on which the coefficient vectors converge to a unit vector \((a,b)\in F_0\oplus F_1\).
Finite linear combinations of fixed affiliated elements vary continuously in measure, so the normalized \(a_n,b_n\) converge in measure to \(a,b\).
The [FK86 measure-topology interface](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) makes the actual finite-tracial affiliated ring a Hausdorff topological star-algebra, so multiplication is jointly continuous.
Consequently the exact equations \(u_n b_n=a_n\) give
\[
                               u b=a.
\]
If \(b=0\), this forces \(a=0\), contradicting the unit norm of the limiting coefficient vector.
Thus \(b\ne0\), and its actual inverse in \(D\) gives \(u=a b^{-1}\).
The proof does not invoke continuity of inversion and makes no Ore assumption on an underlying group algebra.
The mirror argument handles \(b_n^{-1}a_n\).

For \(D=D_H\) this proves closure of each specified finite-window family of scalar fractions.
It does not assert that every noncommutative rational expression over \(\mathbb CH\) has a scalar group-ring denominator.
In particular, Gaussian elimination of a fixed two-by-two matrix over \(\mathbb CH\) generally introduces nested expressions; their numerators and denominators have not been placed in fixed finite-dimensional spaces over \(\mathbb C\).

## Conditional expectation as a possible route to descent

[LS23-U001](../audits/literature/LS23/Yin_U001.md#ls23-u001) retains Theorems 1.3 and 6.12 of the exact arXiv v4 edition.
They compute a fixed finite linearization for the conditional expectation of a polynomial resolvent, for bounded freely independent variables and parameter near zero.
The source's PDF pp.6 and 35--36 were directly reread here; Theorem 6.12 explicitly assumes that all listed variables are free.
Arbitrary coefficient tuples inside \(N_K\) need not be internally free, so its displayed individual-variable fixed-point system cannot simply be substituted for an arbitrary \(K\)-tuple.
A corresponding two-free-algebra or operator-valued subordination interface would have to be established at the actual pencil being used.

Even with that grouped interface, two separate steps remain.
First, the near-zero resolvent formula must be continued to the particular singular affiliated evaluation, with the required bounded compression or projection coefficient identified.
Second, a measure limit of the resulting fixed-size rational \(H\)-expressions must be shown to remain in \(D_H\).
Finite dimensionality of the coefficient parameter space alone proves neither statement.
C169's exact tree and recognizable-series argument supplies no general limit lemma of this form.
The scalar-fraction result above gives a first positive test, but leaves genuinely noncommutative matrix degeneration open.

The next small discriminating question is the following.
Fix a finite-dimensional subspace \(F\subset\mathbb CH\), fixed \(u\in\mathbb C^{1\times2}\) and \(v\in\mathbb C^{2\times1}\), and allow \(L_n\in M_2(F)\) to be actual units.
If
\[
                        uL_n^{-1}v\longrightarrow y
                              \quad\text{in measure},
\]
must \(y\) belong to \(D_H\)?
After a coefficient subsequence, nonsingular limiting pencils are straightforward; the discriminating case is a singular limiting pencil with compensating coefficient scales.
An affirmative proof must handle those scales, for example by an explicit finite elimination or valuation argument, rather than a compactness assertion alone.
A counterexample would rule out this proposed fixed-size limit bridge.
This question is a bounded test for (3), not an equivalence with (3) or with the original Task.


## Assessment history

### Decision mixed-closure-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:27 |
| status | open |
| reason | The two independent completed derivations await whole-argument independent inspection; the intersection descent and fixed-size matrix-limit problems remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual regularity of the specified mixed closure, and the separate finite-dimensional scalar-fraction measure-closure assertion, with all stated nonconclusions. |
| argument | [Regular intermediate ring](#an-actual-regular-intermediate-ring) | Rational bounded row normalization, actual two-row kernel formula, finite affiliated graph deletion, Schur realization and scalar inner inverse. |
| argument | [Scalar-fraction limits](#a-finite-window-measure-closure-test-that-does-work) | Simultaneous coefficient normalization, finite-dimensional compactness, multiplication continuity and nonzero limiting denominator; both fraction orders. |
| dependency | [Bounded free-projection identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Only the actual scalar-base two-row rank identity and its expectation-support hypotheses. |
| dependency | [Projection recovery and vertex regularity](Yin_C_A0142_v1.md#argument) | Exact Gram formula and matrix support projections over the two verified regular vertex rings, with their concrete adaptation supplied here. |
| dependency | [Finite matrix inverses](Yin_C_A0132_v1.md#argument) | Scalar Gram elimination in inverse-closed star-subrings of the actual affiliated ring. |
| dependency | [Actual rational Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Finite realization of an actually defined rational expression and its invertible leading block. |
| dependency | [Free-group division input](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Actual division closure of the specified free group, without extending it to the unknown vertex. |
| dependency | [Measure topological algebra](../audits/literature/FK86/Yin_U001.md#fk86-u001) | Joint continuity of multiplication and linear operations in the finite-tracial affiliated measure topology only. |

### Decision reviewed-mixed-closure

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:40 |
| status | proved |
| reason | Independent whole-chain inspection verifies the regular intermediate ring and the separate scalar-fraction limit theorem, including all actual affiliated graph, inverse and measure interfaces; the intersection descent is not inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conclusions with their original actual-ring and finite-dimensional hypotheses and all explicit nonconclusions. |
| argument | [Regular intermediate ring](#an-actual-regular-intermediate-ring) | Complete rational bounded-row reduction, scalar expected support, Gram recovery, finite affiliated graph deletion, Schur realization and inner inverse. |
| argument | [Scalar-fraction limits](#a-finite-window-measure-closure-test-that-does-work) | Both fraction orders, simultaneous coefficient normalization, compactness, joint multiplication continuity and nonzero limiting denominator. |
| dependency | [Bounded free-projection identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Only the actual scalar-base two-row rank identity, with the finite-dimensional bounded-inverse premise verified here. |
| dependency | [Projection recovery and vertex regularity](Yin_C_A0142_v1.md#argument) | Exact Gram formula and matrix support projections over the two verified regular vertex rings, with their concrete adaptation supplied here. |
| dependency | [Finite matrix inverses](Yin_C_A0132_v1.md#argument) | Scalar Gram elimination in inverse-closed star-subrings of the actual affiliated ring. |
| dependency | [Actual rational Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Algebraic finite block recursion and certification of each actual unit block; no bounded graph inverse is assumed. |
| dependency | [Free-group division input](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Actual division closure of the specified free group, without extending it to the unknown vertex. |
| dependency | [Measure topological algebra](../audits/literature/FK86/Yin_U001.md#fk86-u001) | Joint continuity of multiplication and linear operations in the finite-tracial affiliated measure topology only. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0318_v1.md#mixed-closure-finding) | Both entire proofs, exact inputs and source interfaces, earlier comparison boundaries and unresolved descent. |

## Current assessment

[Selected decision](#decision-reviewed-mixed-closure)
