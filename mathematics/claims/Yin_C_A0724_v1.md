---
author: Yin
---

# The abelian subgroup comparison for every group with the determinant bound

On 16 December 2026 UTC I combined the [invariant approximation of C717](Yin_C_A0717_v1.md#statement), the [finite component analysis of C718](Yin_C_A0718_v1.md#statement-at-one-level) and the [two approximation estimates](Yin_C_A0723_v1.md#statement).
This removes the remaining torsion conditions of [C715](Yin_C_A0715_v1.md#statement).
The two approximations may use different finitely generated groups of frequencies.
It suffices to put the **groups** in increasing order and prove algebraicity of the earlier coefficients over the later commutative algebra.
There is no need to identify the components at the two levels.

This is the [S45 comparison](../strategies/Yin_S_A0045.md#route) for [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).

## Statement

Let \(G\) be any discrete group satisfying \(D(G)\), meaning nonnegativity of the logarithmic Fuglede–Kadison determinant of every square integral matrix over \(G\), with zero omitted.
Use left convolution, canonical trace and its sum over the diagonal, the group von Neumann algebra \(M_G\) and its affiliated algebra \(U_G\).
Write \(R_K(G)\) and \(E_K(G)\) for the actual regular closure of \(KG\) in \(U_G\) and its rank closure for \(K=\mathbb Q,\ k=\overline{\mathbb Q}\) or \(\mathbb C\).
Omit the subscript \(K\) on the coefficient field by writing \(E_G=E_{\mathbb C}(G)\).
Take any abelian subgroup \(A\le G\).
Put
\[
             J=M_A'\cap M_G,\qquad Z=Z(J),\qquad
             L=\langle\operatorname{supp}z:z\in Z\rangle ,
\]
where support in this definition means the set of nonzero group Fourier coefficients.
Then \(A\le L\le G\), every finitely generated subgroup of \(L\) is virtually abelian, and
\[
                   E_G\cap U_Z=E_L\cap U_Z.                         \tag{1}
\]
The assertions about the subgroup \(L\) alone do not require \(D(G)\).

The [complex filtrations of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree for \(A\le G\).
In particular
\[
   \begin{split}
         E_G\cap U_A&=E_A,\\
         s(\mathbb E_A P)&\text{ is over }E_A
                       \quad(P\text{ any matrix projection over }E_G),\\
         E_G\otimes_{E_A}U_A&\longrightarrow U_G
                           \quad\text{is injective by multiplication}.
   \end{split}                                                       \tag{2}
\]
Use the entrywise trace-preserving subgroup expectation and support of the resulting positive matrix.
The tensor product is algebraic.
The determinant sign is needed on \(G\) alone.
There is no restriction on cardinality, orders of finite subgroups or denominators of ranks.
For torsion-free \(A\), even in a group with torsion, \(E_A=\operatorname{Frac}(\mathbb C A)\) by [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).
For arbitrary \(A\) one must allow idempotents and rank limits.

## Approximating the center inside virtually abelian groups

For \(D\le A\) of finite index put \(H_D=C_G(D)\) and \(C_D=\Delta(H_D)\), the subgroup of elements with finite conjugacy class in \(H_D\).
Put \(H=\bigcup_D H_D\), a directed union on passing to smaller \(D\).
These are the groups in [C713 (1)](Yin_C_A0713_v1.md#statement).
We do not impose (2) there.
For every \(z\in Z\) its coefficients are constant on the conjugacy orbits under \(A\), hence vanish on the infinite ones by square summability.
Thus \(z\in M_H\).
By the corner argument of [C713 (7)](Yin_C_A0713_v1.md#the-center-at-one-level),
\[
        \mathbb E_{H_D} z\in Z(M_A'\cap M_{H_D})
                               =M_A\vee Z(M_{H_D}).                \tag{3}
\]
Indeed subgroup expectation is bimodular, and the proof of that equality uses only commutativity of \(A\) and centrality of powers of representatives of the finite group \(A/D\) in \(H_D\).
Divide these representatives by central unitary roots of the corresponding powers.
The joint spectral projections of the resulting commuting finite-order unitaries split the commutant into corners, whose centers are compressions of the center by [Anantharaman and Popa, Proposition 4.2.1](../literature/pdf/AP18.pdf#page=67).

Products of elements of \(A\) with finite conjugacy sums of \(H_D\) have dense linear span in the right side of (3) for the tracial \(2\)-norm.
This follows from the same calculation in C713 preceding its use of a torsion-free group of labels.
In particular the Fourier support on \(H_D\) is contained in the subgroup \(C_D A\).
As \(D\) decreases, the expectations approximate \(z\) in tracial \(2\)-norm by Fourier restriction.

A finite list of labels in the definition of \(L\) lies in one \(H_D\), so it lies in \(C_D A\).
In detail \(D\) is central in \(H_D\), \(A/D\) is finite and \(C_D\) is normal there.
The group \(C_D\) need not itself have an abelian subgroup of finite index.
What we use is that every finite list in \(C_D A\) lies in a finitely generated virtually abelian subgroup.
Indeed take the subgroup of \(C_D\) generated by the \(H_D\)-orbits of the finitely many \(C_D\) factors.
These orbits are finite, so this subgroup is finitely generated and its center has finite index by intersecting the centralizers of its generators.
Adjoining the finitely many \(A\) factors preserves virtual abelianness, since a finite-index subgroup of their group is central in \(H_D\).
This proves the assertion for \(L\), which contains \(A\) because \(M_A\subseteq Z\).
In particular \(L\) is amenable by the [finite-set argument of C713](Yin_C_A0713_v1.md#the-optimizing-projection).

### Keeping earlier coefficients

We need the following more precise construction.
Given a bounded \(z\in Z\) and a positive accuracy, there are

* a finite-index \(D\le A\),
* a finitely generated virtually abelian \(K\le H_D\) normalized by \(A\),
* a finitely generated \(A_0\le A\cap K\) mapping onto \(A/D\),

for which \(z\) can be approximated to that accuracy in tracial \(2\)-norm by an element of
\[
      \mathcal B_K=\langle\mathbb C A_0,\ Z(\mathbb CK)\rangle
                         \ \subseteq J .                            \tag{4}
\]
Moreover any preceding choice \(D_1,K_1,A_1\) made by this procedure can be retained in the sense that \(D\le D_1,\ K\ge K_1,\ A_0\ge A_1\).
We require no inclusion between the two algebras in (4).

Choose \(D\le D_1\) if there is a preceding choice, sufficiently small for (3) and its finite sums to give an approximation at the required accuracy.
Let \(F\) be generated by the finite \(H_D\)-conjugacy classes used there.
Take \(A_0\) generated by the \(A\)-frequencies used, a list of representatives for \(A/D\) and generators of \(A_1\) when present.
Set \(K=\langle K_1,A_0,F\rangle\), omitting \(K_1\) on the first step.
All these groups lie in \(H_D\).
The finite class sums belong to \(Z(\mathbb CK)\), since they commute with the whole of \(H_D\).
Conjugation on \(K\) by every member of \(A\) agrees with conjugation by its representative in \(A_0\), since \(D\) centralizes \(H_D\).
This proves the normalization and the inclusion in (4).

To check virtual abelianness, \(\langle K_1,A_0\rangle\) is virtually abelian since \(A_0\) normalizes \(K_1\) and \(A_0\cap D\) is central of finite index in \(A_0\).
Its subgroup centralizing \(F\) has finite index by the finite conjugacy classes of the generators of \(F\).
Take a further abelian subgroup of finite index there.
Its product with \(Z(F)\) is abelian of finite index in \(K\), since \(F\) is normal and \([F:Z(F)]<\infty\).

The algebra (4) has exactly the form of C718.
Use there \(H=K\), \(F=\Delta(K)\) and abelian subgroup \(A_0\).
Here \(\Delta(K)\) contains an abelian normal subgroup of finite index, obtained as the core of an abelian subgroup of finite index.
It is finitely generated by the finite-index generator calculation (rewrite a word along coset representatives, taking the initial and final representatives to be the identity for a word in the subgroup), and
\[
                  Z(\mathbb CK)=(\mathbb C\Delta(K))^K
\]
since central coefficients have finite support and are constant on conjugacy classes.
Also \(A_0\cap D\le Z(K)\).

### Algebraicity over the later components

Every \(a\in kK\) satisfies a monic polynomial over \(Z(kK)\).
To see this take a normal abelian subgroup \(N\) of finite index as above.
The action of \(K\) on \(N\) factors through \(K/N\).
Every member of \(kN\) is integral over \((kN)^K\) by taking the product over this finite group of its linear factors.
The algebra \(kN\) has finitely many algebra generators, using a finite generating set and its inverses.
A spanning list of monomials with exponents below the corresponding monic degrees therefore makes it finite as a module over \((kN)^K\).
Coset decomposition gives the same finiteness for \(kK\).
For completeness, write left multiplication by \(a\) on a finite module generating list by a matrix over \((kN)^K\).
The adjugate identity for that matrix subtracted from the scalar \(a\) times the identity applies since the coefficients are central.
Its monic determinant polynomial in \(a\) annihilates each generator and hence the identity.
This gives the assertion.

On any component of (4), members of \(Z(kK)\) have invariant Laurent expressions with coefficients in \(k\) by [C718](Yin_C_A0718_v1.md#component-matrices-and-orbits), applied to size one.
Thus whenever \(a\in kK\) commutes with (4), the restriction to that component is algebraic over its field \(F_i\) in C723.
In particular the earlier coefficients from \(kK_1\cap\mathcal B_{K_1}\) meet this hypothesis.
They commute with \(A\) by (4) at the earlier step and with \(Z(\mathbb CK)\) by \(K_1\le K\).
Their spectral resolutions commute as well, since these are commuting elements of the two indicated commutative \(*\)-algebras, with the same commutation for their adjoints.

## Rational rank limits in the center

Suppose first \(f\in E_{\mathbb Q}(G)\cap Z\) with \(\|f\|\le1\).
We claim \(f\in E_L\).
Fix \(0<\delta<1\) and apply [C722](Yin_C_A0722_v1.md#statement) with the present \(A\).
Use (4) at the accuracy needed there, writing \(K_1\) for this step.
It gives a polynomial \(P\) with coefficients \(a_j\) in \(kK_1\cap\mathcal B_{K_1}\) and
\[
             p=1_{\{P(f)=0\}},\qquad \tau(1-p)<\delta.
\]
Indeed the coefficients given over \(kG\) already lie in \(kK_1\) by their group supports.
They do not vanish simultaneously on a set of positive trace, since on each component at least one of them is a nonzero Laurent polynomial.
Hence the separation \(\Delta_P\) in [C723](Yin_C_A0723_v1.md#statement) is positive almost everywhere.
Choose \(\eta>0\) with \(\tau(1_{\{\Delta_P\le2\eta\}})<\delta\).

Keep \(K_1\) and apply (4) again with accuracy \(\eta\sqrt{\delta}\), obtaining \(K\) and \(b\in\mathcal B_K\) with \(\tau(1_{\{|f-b|\ge\eta\}})<\delta\).
All hypotheses of C723 now hold.
In particular \(f\) commutes with the two algebras by centrality in \(J\), and the algebraicity and commutation of the old coefficients over the second algebra were just proved.
The estimate there yields
\[
                 g\in R_k(K),\qquad \operatorname{rk}(f-g)<5\delta .
                                                                    \tag{5}
\]
This choice of the separation used only the **first** polynomial.
It involves no lower bound for root separations as \(K\) changes.

Repeat with \(\delta\) tending to zero, retaining the preceding \(K\) at each step, including when obtaining the next polynomial.
The increasing union \(V\) of these finitely generated virtually abelian groups is amenable.
We have \(f\in E_V\) by (5) and the [subgroup inclusions of C417](Yin_C_A0417_v1.md#operations-and-limits).
On the other hand \(f\in M_L\) by the definition of \(L\).
Thus \(f\in M_{V\cap L}\) by Fourier restriction, since \(f\in E_V\) is bounded.
Apply [C417, parts 1 and 3](Yin_C_A0417_v1.md#conclusions) to \(V\cap L\le V\) in the amenable group \(V\).
We obtain \(f\in E_{V\cap L}\subseteq E_L\), even though the auxiliary groups \(K\) need not lie inside \(L\).

For an unbounded \(f\in E_{\mathbb Q}(G)\cap U_Z\) use the contractions
\((1+f^*f)^{-1}\) and \(f(1+f^*f)^{-1}\) in the same intersection.
The previous result applies to them.
Their quotient is \(f\), and the first contraction has full support, so \(f\in E_L\).
We have proved
\[
                      E_{\mathbb Q}(G)\cap U_Z\subseteq E_L.        \tag{6}
\]

## Complex coefficients

Take \(f\in E_G\cap U_Z\) and \(\epsilon>0\).
Use an actual regular approximation of rank error at most \(\epsilon\) and [C717 (1)–(3)](Yin_C_A0717_v1.md#statement) to get \(f_0\in E_G\cap U_Z\) within \(6\epsilon\) and a finite matrix \(F_0\) over
\[
   E_{\mathbb Q}(G\times\mathbb Z^r)
                \cap U_{Z\ \bar\otimes\ L^\infty(\mathbb T^r)}
\]
for a finite \(r\).
The product has the determinant bound by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
For the subgroup \(A\times\{0\}\) in this product the relative commutant is \(J\bar\otimes L^\infty(\mathbb T^r)\), its center is \(Z\bar\otimes L^\infty(\mathbb T^r)\), and the subgroup generated by the supports is \(L\times\mathbb Z^r\).
For the first two equalities, take Fourier coefficients in the extra variable and test commutation first with \(A\), then with \(J\).
Finite Fejér sums in that variable recover the original element in the tracial \(2\)-norm and the indicated von Neumann subalgebras are closed on bounded limits in that norm.
Conversely the simple tensors plainly have the required commutation.
The last equality follows by taking the coefficients and then using \(Z\) and the extra monomials separately.

Apply (6) entrywise on this product.
Thus \(F_0\) is over \(E_{L\times\mathbb Z^r}\).
For almost every torus parameter \(\theta\), \(F_0(\theta)\) is over \(E_L\).
Indeed approximate its graph projection in rank by projections over the actual regular closure on \(L\times\mathbb Z^r\) with summable errors.
Each comes from a finite system over the complex group ring, and its fiber projections come from the specialized systems over \(\mathbb CL\) almost everywhere by the [kernel and coordinate image calculation of C714](Yin_C_A0714_v1.md#discarding-extra-circle-variables).
The pointwise rank distances integrate to the rank distances on the product, by applying the trace to the support of the difference.
Hence almost everywhere the fiber projections converge in rank to the graph in question.
Graph recovery gives the assertion.
All these operations with graph projections may be made on a countable subgroup containing the group supports of the systems and the countably many Fourier supports of the bounded projections.

At one such parameter where C717 (3) also holds, scalar similarity shows that some transport \(\sigma(f_0)\) belongs to \(E_L\), with \(\sigma\) an automorphism of \(\mathbb C\).
Apply the inverse transport on \(G\).
Its action preserves \(E_L\) because it transports finite graph equations over \(\mathbb CL\) to equations over the same group ring and is rank isometric by [C717](Yin_C_A0717_v1.md#action-on-the-commutative-intersection).
Consequently \(f_0\in E_L\).
Taking \(\epsilon\downarrow0\) gives the forward inclusion of (1), and the reverse inclusion follows from the embedding of subgroup closures.

## Filtrations

Use the [optimizing projection argument of C713](Yin_C_A0713_v1.md#the-optimizing-projection), which does not use a torsion condition.
For any projection \(p\) over \(M_A\) let \(W\) be the largest maximizing subspace over \(E_G\) in its size at \(0<t<1\).
Every integral sum \(b\) over a finite \(A\)-conjugacy orbit in \(G\) commutes with the entries of \(p\).
For a positive integer \(c>\|b\|\), \(c+b\) and its inverse are over the regular closure, so their diagonal actions preserve the trials and dimensions of intersections with \(p\).
Thus \(c+b\) preserves the largest maximizer.
Using \(b^*\) as well, the projection onto \(W\) commutes with the diagonal \(b\).
All these orbit sums generate \(J\), by the same Fourier argument as for (3).
They include the elements of \(A\).
The entries of \(P_W\) therefore belong to \(J\) and commute with it, so (1) puts them in \(E_L\).

Hence for this input the largest maximizers over \(G\) and \(L\) coincide.
As \(L\) is amenable, the filtrations for \(A\le L\) agree by C417, part 3.
They thus agree for \(A\le G\), giving (2) by part 1 there.
The proof gives the subgroup comparison without proving integrality of all ranks in \(G\).
It also leaves open whether every hyperlinear group has the input determinant bound.

For [sofic groups C454](Yin_C_A0454_v1.md#statement) treats every amenable subgroup.
Here the determinant assumption imposes no approximation hypothesis, and the proof uses the commutativity of \(A\) in (3), (4) and the optimizing projection argument.
The result for \(Z\) does not identify a field on that center in the presence of arbitrary torsion.

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-torsion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:58 |
| status | open |
| reason | This comparison is intended to remove every torsion restriction from the result under the single-group determinant bound. Check the center, the change of levels, the field reduction and the optimization for every size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any discrete ambient group with the determinant bound, any abelian subgroup, the support group and center comparison (1) and the filtration conclusions (2). |
| argument | [Approximation](#approximating-the-center-inside-virtually-abelian-groups) | Construction of the support group, changing finite levels in (3) and (4), virtual abelianness and integral dependence of earlier coefficients. |
| argument | [Rational limits](#rational-rank-limits-in-the-center) | Retaining the polynomial, comparing with the second approximation, increasing union and intersection in (5) and (6). |
| argument | [Scalar field](#complex-coefficients) | Rational matrix on the product, supports, specialization in rank and inverse transport on a subgroup. |
| argument | [Filtrations](#filtrations) | Largest maximizing projection, amenable comparison and application of (1). |
| dependency | [C713](Yin_C_A0713_v1.md#the-center-at-one-level) | Corner equality only, and the [optimizer argument](Yin_C_A0713_v1.md#the-optimizing-projection) separately from the torsion-free construction. |
| dependency | [C718](Yin_C_A0718_v1.md#statement-at-one-level) | Components for the chosen finite data, algebraic group coefficients and symmetry. |
| dependency | [C722](Yin_C_A0722_v1.md#statement) | Equation of large kernel with a prescribed level of approximation. |
| dependency | [C723](Yin_C_A0723_v1.md#statement) | Rank estimate (1) after fixing the earlier equation, with the two sets of coefficients commuting. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Parts 1 and 3, rank closures, maxima, amenable passage and consequences. |
| dependency | [C717](Yin_C_A0717_v1.md#statement) | Fixed approximation, transport and rational product matrix without the field hypothesis. |
| dependency | [C714](Yin_C_A0714_v1.md#discarding-extra-circle-variables) | Passing to fibers of finite kernel equations and coordinate images. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preservation of the determinant bound by a finite-rank free abelian direct factor. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic field for a torsion-free abelian subgroup. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1 on the center of a corner. |
| support | [C715](Yin_C_A0715_v1.md#statement) | Earlier comparison under two conditions on centralizers. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Comparison for arbitrary amenable subgroups under soficity. |

### Decision reviewed-arbitrary-torsion

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:06 |
| status | proved |
| reason | The increasing groups of labels keep the earlier coefficients algebraic over each later component. The two estimates apply with the first separation fixed, and the passage to the amenable support group is valid without a torsion bound. The introduction now specifies finitely generated groups, which can be infinite. The statement and proof are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any discrete ambient group with the determinant bound, any abelian subgroup, the support group and center comparison (1) and the filtration conclusions (2). |
| argument | [Approximation](#approximating-the-center-inside-virtually-abelian-groups) | Construction of the support group, changing finite levels in (3) and (4), virtual abelianness and integral dependence of earlier coefficients. |
| argument | [Rational limits](#rational-rank-limits-in-the-center) | Retaining the polynomial, comparing with the second approximation, increasing union and intersection in (5) and (6). |
| argument | [Scalar field](#complex-coefficients) | Rational matrix on the product, supports, specialization in rank and inverse transport on a subgroup. |
| argument | [Filtrations](#filtrations) | Largest maximizing projection, amenable comparison and application of (1). |
| dependency | [C713](Yin_C_A0713_v1.md#the-center-at-one-level) | Corner equality only, and the [optimizer argument](Yin_C_A0713_v1.md#the-optimizing-projection) separately from the torsion-free construction. |
| dependency | [C718](Yin_C_A0718_v1.md#statement-at-one-level) | Components for the chosen finite data, algebraic group coefficients and symmetry. |
| dependency | [C722](Yin_C_A0722_v1.md#statement) | Equation of large kernel with a prescribed level of approximation. |
| dependency | [C723](Yin_C_A0723_v1.md#statement) | Rank estimate (1) after fixing the earlier equation, with the two sets of coefficients commuting. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Parts 1 and 3, rank closures, maxima, amenable passage and consequences. |
| dependency | [C717](Yin_C_A0717_v1.md#statement) | Fixed approximation, transport and rational product matrix without the field hypothesis. |
| dependency | [C714](Yin_C_A0714_v1.md#discarding-extra-circle-variables) | Passing to fibers of finite kernel equations and coordinate images. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preservation of the determinant bound by a finite-rank free abelian direct factor. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic field for a torsion-free abelian subgroup. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1 on the center of a corner. |
| support | [C715](Yin_C_A0715_v1.md#statement) | Earlier comparison under two conditions on centralizers. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Comparison for arbitrary amenable subgroups under soficity. |
| support | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=233) | The hint to Exercise 4.4.3 on generators of a finite-index subgroup. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=421) | VIII.5.3 and VIII.5.5 for the determinant argument and finite integral generation, with the module computation over the central subring given here. |
| support | [Anantharaman and Popa on expectations](../literature/pdf/AP18.pdf#page=145) | Theorem 9.1.2 and Remark 9.1.3 for Fourier restriction. |
| review | [R675](../audits/reviews/Yin_R_A0675_v1.md#finding) | The support group, both coefficient reductions, the comparison in every size and all assertions in (1) and (2). |
