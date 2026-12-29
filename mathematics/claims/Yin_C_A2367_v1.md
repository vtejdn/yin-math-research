---
author: Yin
---

# Recovering a spectral triple by one compact translation and a two by two order test

On 29 December 2026 UTC I tested the geometric scope of [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) on [S116](../strategies/Yin_S_A0116.md#route).
A resolvent is a bounded section even when the Dirac operator cannot be one.
The commutator need not belong to the algebra used for the test.
Its exact norm is read by positivity of a block of size two in that algebra.

## Statement

### Triples and bounded data

Use the following unital faithful version of a spectral triple, allowing the finite-dimensional case.
It consists of a unital complex involutive algebra \(A\), a faithful unital \(*\)-representation \(h\) by bounded operators on a nonzero complex Hilbert space \(\mathcal H\), and a densely defined selfadjoint operator \(D\) with compact resolvent.
Each \(h(a)\) preserves \(\operatorname{dom}D\) and \([D,h(a)]\) there extends to a bounded operator.
The completed algebra is \(\overline{h(A)}\).
An optional even structure is a selfadjoint unitary \(\gamma\) commuting with \(h(A)\), preserving the domain and anticommuting with \(D\).
Compare [Con94, Chapter IV, §2, Definition 11](../literature/pdf/Con94.pdf#page=316) for the operator conditions.

Take a spectral arrow as in [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) and [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests), for complex scalars and reversal conjugating those scalars.
Use the [unital \(C^*\) conditions of C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) on its source.
Denote by \(h:A\to B\) the resulting map of sections.
Require \(h\) injective, equivalently surjectivity of the compact group map.
Mark one translation \(T_r\) of the source, and in the even case also \(T_\gamma\).
In the following tests \(r=\epsilon T_r\), and likewise for \(\gamma\).
All products, adjoints, norms and orders are those of sections.

1. There exists a nonzero projection \(p\) of \(B\) with \(pBp=\mathbb C p\) and \(bBp=0\Rightarrow b=0\) for \(b\in B\).
   Set \(K=\overline{\operatorname{span}} BpB\).
   Require \(B=C^*(h(A),K)\), adding \(\gamma\) to the generators in the even case.
   The choice of \(p\) is immaterial.
2. Require
   \[
        r\in K,\qquad r^*r=rr^*,\qquad r-r^*=2\mathrm i r^*r,\qquad
                  rb=0\Longrightarrow b=0\quad(b\in B).
      \tag{1}
   \]
   In the even case also impose \(\gamma^*=\gamma,\gamma^2=1\), commutation with \(h(A)\) and \(\gamma r\gamma=-r^*\).
3. For each \(a\in A\), require the existence of \(c\ge0\) with
   \[
    \begin{pmatrix}
       c rr^* & h(a)r-rh(a)\\
       (h(a)r-rh(a))^* & c r^*r
    \end{pmatrix}\ge0 .
    \tag{2}
   \]
   Call the infimum of such \(c\) the value \(L(a)\).

### Recognition and measurements

These are intrinsic converse conditions.
One obtains exactly the triples above up to unitary equivalence by taking
\[
      \mathcal H=Bp,\qquad
      \operatorname{dom}D=r\mathcal H,\qquad D=\mathrm i I+r^{-1}
                  \quad\text{on } r\mathcal H
 \tag{3}
\]
with \(B\) acting on the left.
In return take the generated algebra in condition 1 with \(K=\mathcal K(\mathcal H)\), the compact operators, and \(r=(D-\mathrm i I)^{-1}\).
Isomorphisms of the spectral data correspond contravariantly to unitary equivalences of the triples modulo a common scalar phase on the implementing unitary.
Here an equivalence allows a unital \(*\)-isomorphism on \(A\), intertwines its represented action and carries the operator with its domain and any grading to the corresponding ones.

The infimum in (2) is attained and is exactly \(\|[D,h(a)]\|\).
These bounded tests therefore recover the extended distance on states of the completed algebra
\[
      d(\varphi,\psi)=\sup\{|\varphi(h(a))-\psi(h(a))|
                                  \mid a=a^*\in A,\ L(a)\le1\}.
 \tag{4}
\]
The bounded data with the marked resolvent also recover the represented differential graded algebra of [Con94, Chapter VI, §1, Proposition 4](../literature/pdf/Con94.pdf#page=562), including the quotient by differentials of homogeneous relations.

For \(\Lambda\ge0\), the number of eigenvalues of \(D\) in \([-\Lambda,\Lambda]\), with multiplicity, is the largest \(m\ge0\) for which there are \(m\) orthogonal minimal projections of \(B\) with sum \(q\) satisfying
\[
                    q r^*r q\ \ge\ (1+\Lambda^2)^{-1}q .
 \tag{5}
\]
By minimal we mean a nonzero projection with scalar corner.
This recovers summability of \((I+D^2)^{-s/2}\) in trace norm for each \(s>0\).
The full operator contains information that even all its commutators on \(A\) may miss.

## Argument

### Recovering the Hilbert space

The injectivity and surjectivity equivalence follows from extension and separation for discrete additive characters in C2346.
For \(x,y\in Bp\) set \(x^*y=\langle x,y\rangle p\), with linearity in the second variable.
The scalar exists by the corner hypothesis.
Positivity and the \(C^*\) identity make this an inner product with the given norm.
The range of right multiplication by \(p\) is closed since it is an idempotent, giving completeness.
Left multiplication is a unital \(*\)-representation.
It is faithful by the annihilator condition and hence isometric, including at matrix sizes, by [Con90](../audits/literature/Con90/readme.md#yin), Chapter VIII, Section 4.
Its image of \(xy^*\) is exactly \(z\mapsto x\langle y,z\rangle\).

Thus \(K\) is exactly the compact operators, using approximation by finite rank operators on Hilbert space, [Con90](../audits/literature/Con90/readme.md#yin), Chapter II, Section 4.
Every minimal projection has rank one because any larger range contains a proper rank-one subprojection and all such operators belong to \(B\).
Conversely every rank-one projection in the represented algebra has scalar corner.
For any such \(p'\) the ideal it generates contains all rank-one operators by multiplying by other rank-one operators, so has closure \(K\).
The action on \(Bp'\) is again faithful.
Indeed \(bp''=0\) for all rank-one \(p''\) forces \(b=0\), and \(bBp'=0\) gives this by the ideal description.
If \(\xi\) is a unit vector in the range of \(p'\), the map \(Bp'\to\mathcal H\) given by \(x\mapsto x\xi\) is unitary by the inner product formula and the presence of rank-one operators.
It intertwines the action.

This also gives the inverse on any concrete algebra generated as in condition 1 and proves independence of the projection.
A \(*\)-isomorphism \(B\to B'\) transports \(Bp\) unitarily to the left ideal of the image projection, implementing the isomorphism by conjugation.
Any two such unitaries differ by a scalar phase, since their relative unitary commutes with every rank-one operator and hence sends every vector to a multiple of itself.

### Recovering the domain

In this representation the cancellation condition on \(r\) is exactly injectivity, since any kernel vector would give a rank-one operator killed on the left.
Normality then gives injectivity of \(r^*\) and density of both ranges.
The compact normal spectral theorem, [Con90, Theorem II.7.6](../literature/pdf/Con90.pdf#page=70), gives an orthonormal basis of eigenvectors with nonzero eigenvalues \(z_j\), counted with multiplicity.
Only finitely many moduli can exceed any fixed positive threshold by compactness, including repeated eigenvalues.
The middle identity of (1) gives
\[
           \operatorname{Im} z_j=|z_j|^2,\qquad
           \lambda_j=\mathrm i+z_j^{-1}\in\mathbb R,\qquad
           |z_j|^{-2}=1+\lambda_j^2 .
\]
Thus \(r\mathcal H\) consists exactly of the vectors with \(\sum_j(1+\lambda_j^2)|\xi_j|^2<\infty\).
Formula (3) is the selfadjoint diagonal operator with entries \(\lambda_j\) on this domain.
Indeed testing against the basis vectors forces the same entries and the same square summability for any vector in the adjoint domain, and Cauchy–Schwarz gives the converse.
Its resolvent at \(\mathrm i\) is \(r\), and at \(-\mathrm i\) it is \(r^*\).
The grading condition on \(r\) is therefore exactly \(\gamma D\gamma=-D\), including domain equality, by taking inverses on the ranges.

Conversely for densely defined selfadjoint \(D\) the operators \(D\pm\mathrm i I\) have full range.
The squared norm on a vector is the sum of its squared norm and that of its image under \(D\), so closedness gives closed range.
The orthogonal complement is the kernel at the opposite sign by selfadjointness, which is zero.
The two inverses are adjoints by the same pairing, and subtracting them in either factorization gives \(r-r^*=2\mathrm i r^*r=2\mathrm i rr^*\).
This proves (1), with compactness by hypothesis.
We take compact resolvent to mean compactness at \(\mathrm i\), equivalently at any point in the resolvent set by the resolvent identity.
These are the conventions on adjoints and resolvents of [Con90](../audits/literature/Con90/readme.md#yin), Chapter X, Sections 1–2.

### A block test with no commutator variable

Put \(a'=h(a)\) and \(C=a'r-ra'\).
Matrix positivity can be tested in the faithful representation by the positive square root criterion.
The quadratic form of (2) on \((\eta,\xi)\) and on scalar rescalings of the two components yields exactly
\[
           |\langle\eta,C\xi\rangle|
                    \le c\|r^*\eta\|\|r\xi\|.
 \tag{6}
\]
Indeed the scalar two by two matrix on these vectors must be positive, which is the determinant test with nonnegative diagonal entries.
The converse follows by summing the diagonal bounds against the cross term.

The form \((r^*\eta,r\xi)\mapsto\langle\eta,C\xi\rangle\) therefore extends uniquely to a bounded sesquilinear form on the whole Hilbert space, by density of the two ranges.
By Hilbert space duality (6) holds exactly when there exists \(b\in\mathcal B(\mathcal H)\) with
\[
                      C=r b r,\qquad \|b\|\le c .
 \tag{7}
\]
This \(b\) is unique by density and injectivity.
The test did not require a separate representation of \(b\) in the sections of \(B\).

Now \(a'r=r(a'+br)\) proves domain invariance.
For \(v=r\xi\), applying \(D-\mathrm i I\) gives
\[
               (D-\mathrm i I)a'v=a'\xi+bv,
\]
hence \([D,a']v=bv\).
Conversely domain invariance and this commutator identity imply (7) by multiplication by \(r\).
This proves necessity and sufficiency of (2), as well as attainment and the exact norm statement.
Every unitary equivalence of triples now gives an isomorphism of the bounded data because of the generation condition.
Conversely an isomorphism of those data is implemented on \(B\) by the unitary already constructed.
It intertwines \(h,r\) and any grading, hence also the domain and \(D\).
Compositions agree up to the indicated phases, with reversal of the section arrows by C2346.

### Distances and differential forms

The states of the completed algebra are recovered by its first normalized probes in [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks).
Since \(b_a=[D,h(a)]\) is known, (2) tests (4) by setting \(c=1\).
This is an extended metric.
Symmetry and the triangle inequality follow from the supremum, and distinct states differ on a selfadjoint element of the dense subalgebra and hence on some positive rescaling with \(L\le1\).
Allowing all \(a\) leaves the supremum unchanged.
Indeed taking the adjoint of the commutator form on the dense domain gives \(b_{a^*}=-b_a^*\).
Multiply \(a\) by a phase making the difference of the two states real and take the selfadjoint part.
The difference is preserved and the seminorm cannot increase.
Compare the distance formula of [Con94, Chapter VI, §1, Formula 1](../literature/pdf/Con94.pdf#page=556).
No finiteness or topology agreement is imposed here.

For clarity take the unital universal graded differential algebra \(\Omega A\), generated by \(A\) in degree zero and formal \(da\) in degree one, linear in \(a\), with \(d1=0\) and \(d(ab)=(da)b+a\,db\).
The graded Leibniz extension with \(d(da)=0\) respects these relations, since differentiating the product relation cancels the two mixed terms.
Its square vanishes on the generators and therefore everywhere by the graded rule.
Send \(a\) to \(h(a)\) and \(da\) to \(b_a\).
This is an algebra representation \(\pi\) since the commutator obeys Leibniz on the invariant domain and the extensions are bounded.
With \((da)^*=-d(a^*)\) it also respects the involution.
For each degree take the kernel in that degree and put
\[
           J_0=\bigoplus_n\ker(\pi|_{\Omega^n A}),\qquad
           J=J_0+dJ_0 .
\]
Then \(J_0\) is a graded two-sided ideal, and \(J\) is a differential two-sided ideal.
For example \((d\omega)\eta=d(\omega\eta)-(-1)^{\deg\omega}\omega\,d\eta\) for homogeneous \(\omega\in J_0\), and the other side follows by applying the same rule to \(\eta\omega\).
The rule \((d\omega)^*=(-1)^{\deg\omega+1}d(\omega^*)\) on homogeneous forms follows on products from \((da)^*=-d(a^*)\), so the ideal is involution invariant as well.
Thus \(\Omega A/J\) is recovered with its differential.
This is the homogeneous quotient of [Con94, Proposition 4](../literature/pdf/Con94.pdf#page=562), where forming the kernel one degree at a time avoids cancellations between degrees.

### Counting and the need for the resolvent

The eigenbasis above diagonalizes \(r^*r\) with entries \((1+\lambda_j^2)^{-1}\).
The span of the eigenvectors with \(|\lambda_j|\le\Lambda\) is finite dimensional and its projection is a sum of the desired minimal projections satisfying (5).
Any larger finite-dimensional range intersects the orthogonal complement of this span nontrivially.
On a nonzero vector in that intersection the quadratic form of \(r^*r\) is strictly smaller than the threshold times the norm squared, contradicting (5).
This proves the formula.
The counts for every \(\Lambda\) determine all absolute values with multiplicity, so trace-norm summability is exactly convergence of the recovered sum
\(\sum_j(1+\lambda_j^2)^{-s/2}\).

For example let \(A\) be the complex span of the identity and the finite-support matrices on \(\ell^2(\mathbb N_{\ge1})\), and take \(D e_n=n e_n\) on the maximal diagonal domain.
All finite-support matrices preserve the domain and the commutator with \(E_{ij}\) is \((i-j)E_{ij}\).
The resolvent is compact by truncating its diagonal.
Replacing \(D\) by \(D+I\) leaves every commutator unchanged, hence preserves (4) and the entire represented differential quotient.
It changes (5) at \(\Lambda=1\) and gives an inequivalent triple.
Replacing the diagonal by \(n^2\) changes even \(L(E_{12})\) from one to three with the same represented algebra.
These examples distinguish the geometric choice from the algebraic and analytic data and from the derivation by itself.

## Current assessment

[Selected decision](#decision-reviewed-compact-resolvent-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:41 |
| status | open |
| reason | The bounded recognition, exact order test and geometric consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unital faithful triples, intrinsic bounded data, equivalences, metric, represented forms, counts and summability. |
| argument | [Argument](#argument) | Minimal projection, diagonal resolvent, form test, recovery of the domain, quotient and shift examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Recovery on each compact group and contravariance, including additive character extension. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central scalars and reversal for the algebra map. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital selfadjoint recognition, canonical matrix norms and order. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | First-level state identification on the completed algebra. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapter I on Hilbert space duality, II §§4 and 7 on compact operators, VIII §§3–4 on order and isometry and X §§1–2 on adjoints and resolvents. |
| support | [Con94](../audits/literature/Con94/readme.md#yin-edition) | The retained electronic text, pp. 316, 556–557 and 561–562 for operator conditions, distance convention and the represented quotient. |

### Decision reviewed-compact-resolvent-tests

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:46 |
| status | proved |
| reason | I accept the proof for faithful unital triples, including the optional grading. The compact translation fixes the domain, block positivity gives the exact commutator norm and the geometric data are recovered up to the stated equivalence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unital faithful triples, intrinsic bounded data, equivalences, metric, represented forms, counts and summability. |
| argument | [Argument](#argument) | Minimal projection, diagonal resolvent, form test, recovery of the domain, quotient and shift examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Recovery on each compact group and contravariance, including additive character extension. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central scalars and reversal for the algebra map. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital selfadjoint recognition, canonical matrix norms and order. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | First-level state identification on the completed algebra. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapter I on Hilbert space duality, II §§4 and 7 on compact operators, VIII §§3–4 on order and isometry and X §§1–2 on adjoints and resolvents. |
| support | [Con94](../audits/literature/Con94/readme.md#yin-edition) | The retained electronic text, pp. 316, 556–557 and 561–562 for operator conditions, distance convention and the represented quotient. |
| review | [R2336](../audits/reviews/Yin_R_A2336_v1.md#finding) | Full independent review, with a separate check that the commutator may lie outside the ambient algebra used for the test. |
