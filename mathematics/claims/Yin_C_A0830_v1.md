---
author: Yin
---

# Rank approximation in the division closure over an ordered amenable quotient

For [A0003](../tasks/Yin_T_A0003_v3.md#contract), density of kernel columns in [C134](Yin_C_A0134_v1.md#statement) concerns the closed span of their images.
Approximating a kernel **projection in rank** asks for more.
Over an ordered amenable quotient we take a leading coordinate of a finite image and complete it to a square unit.
The other coordinates of this unit lie in strictly positive degrees.
This makes the inverse available even if the coefficient ring itself only permits rank approximation.

## Statement

For a discrete group \(G\) let \(U_G\) be the affiliated algebra of its group von Neumann algebra \(M_G\) with left convolution and canonical trace.
Use the actual division and \(*\)-regular closures \(D_G,R_G\) of \(\mathbb CG\) in \(U_G\) and their rank closures
\[
                        L_G=\overline{D_G}^{\,\mathrm{rk}},\qquad
                        E_G=\overline{R_G}^{\,\mathrm{rk}} .
\]
For finite matrices use the sum of the traces on the diagonal, rank equal to the trace of the range projection, and distance \(\operatorname{rk}(X-Y)\).
Let \(X^\dagger\) denote the relative inverse, the inverse between the supports extended by zero.

Let \(N\triangleleft G\), \(Q=G/N\).
Then
\[
            L_N=E_N\quad\Longrightarrow\quad L_G=E_G                             \tag{1}
\]
whenever \(Q\) is amenable with a right-invariant total order, or \(Q\) is elementary amenable.
Here we use amenability in the sense of the left Følner property on finite sets.
A left order also suffices in the ordered case by inversion.
The assertion with a finite-index subgroup in place of \(N\) holds even without normality.
In particular every elementary amenable group has \(L_G=E_G\).
There is no nilpotence, denominator or torsion hypothesis.

Here is a quantitative form for the ordered amenable quotient.
Assume \(L_N=E_N\).
Fix an \(m\)-by-\(n\) matrix \(X\) over \(\mathbb CG\), a finite subset \(S\subset Q\) containing the identity and the images of all its group labels, and a nonempty finite \(F\subset Q\).
Put \(r=\operatorname{rk}_G X\).
There are a projection \(p\) in \(M_m(R_N)\) and an \(n\)-by-\(m\) matrix \(V\) over \(L_G\) such that, for \(Y=XVX\),
\[
 \begin{gathered}
          VXV=V,\qquad
          \frac{|F|}{|SF|}r\le \operatorname{tr}_N p
               =\operatorname{rk}_G V=\operatorname{rk}_G Y\le r,\\
     \operatorname{rk}_G(X-Y)=r-\operatorname{tr}_N p,\qquad
     Y^\dagger\in M_{n,m}(L_G),\qquad
     \operatorname{rk}_G(X^\dagger-Y^\dagger)
                      \le 3r\frac{|SF|-|F|}{|SF|}.                               \tag{2}
 \end{gathered}
\]
If \(D_N=R_N\) then \(V,Y^\dagger\) can both be taken over \(D_G\).
In this case, if the leading projection in the proof can be chosen with trace \(r\) for every \(X\), then \(D_G=R_G\).
This extra sufficient condition uses actual attainment.

Whenever \(L_G=E_G\), the Jacobson radical of \(D_G\) is zero.
For finitely generated \(G\), (1) of [A0003](../tasks/Yin_T_A0003_v3.md#contract) then implies that for every \(\epsilon>0\) there are \(v\in D_G\) and a projection \(e\in M_G\) with
\[
                       \tau_G(e)>1-\epsilon,\qquad ue=ve .                        \tag{3}
\]
Conversely, this approximation for every solution implies \(L_G=E_G\).
If \(D_G\) is rank closed the conclusion gives actual membership.
At a finite common rank denominator this closedness is automatic.
In general the equality of the two rank closures does not imply equality of the actual rings, as seen on the binary lamplighter in [C788, (4)](Yin_C_A0788_v1.md#statement).
That example has torsion.

## Argument

### Inverses in the rank closure

Use [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits) for the subgroup inclusions, continuity of the ring operations and adjoints and the inequality
\[
                  \operatorname{rk}(B^\dagger-C^\dagger)
                              \le 3\operatorname{rk}(B-C).                       \tag{4}
\]
In particular \(L_G\) is a \(*\)-ring, with no regularity assumed at this stage.
A square matrix over \(D_G\) invertible over \(U_G\) has inverse over \(D_G\), by [Gram elimination](Yin_C_A0132_v1.md#argument).
For \(Z\) over \(L_G\) the inverse of \(I+Z^*Z\) belongs to the corresponding matrix ring over \(L_G\).
Indeed approximate \(Z\) by matrices over \(D_G\), use Gram elimination on each and apply (4).

Consequently if \(B\) over \(L_G\) has an inner inverse \(C\) over \(L_G\), meaning \(BCB=B\), then \(B^\dagger\) is over \(L_G\).
To see this, for an idempotent \(j\) there use
\[
       o(j)=jj^*\big(jj^*+(1-j)^*(1-j)\big)^{-1},\qquad
       jj^*+(1-j)^*(1-j)=1+(j-j^*)^*(j-j^*).
\]
The two summands on the left have complementary supports since the image of \(j\) equals the kernel of \(1-j\) on affiliated columns.
Thus \(o(j)\) is the range projection of \(j\) and belongs to the matrix ring.
The idempotents \(BC,(CB)^*\) have the ranges of \(B,B^*\), respectively.
Hence \(B^\dagger=o((CB)^*)C o(BC)\), by the inverse equations.
This argument works also with \(D_G\) throughout.
Only the displayed positive inverses are needed for this step, as compared with [C788](Yin_C_A0788_v1.md#rank-closure).

### Matrices supported in positive degrees

Now take \(Q\) amenable with a right-invariant total order and choose lifts \(g_q\in G\) with \(g_1=1\).
We claim that a square matrix
\[
                 A=I+\sum_{q>1}g_q A_q,\qquad A_q\text{ over }U_N,               \tag{5}
\]
with finite sum is invertible over \(U_G\).
If the coefficients are over \(L_N\), the inverse is over \(L_G\).

First multiply on the right by the affiliated unit \(B=(I+\sum_q A_q^*A_q)^{-1/2}\) over \(U_N\).
Then \(B\) and the \(A_q B\) are bounded by the positive operator inequality after conjugation by \(B\).
On inputs supported on any finite set of cosets the bounded operator \(AB\) is injective.
Indeed at the least coset \(h\) in a nonzero input only the constant term \(B\) contributes, since \(q h'>h'\) for \(q>1\).
On each coset \(B\) acts injectively by normality and translation.

For a bounded matrix of finite quotient support contained in \(T\subset Q\), the compression from inputs on \(F'\) to all their outputs on \(TF'\) has \(N\)-rank at least \(|F'|\) times and at most \(|TF'|\) times the global rank.
This is the [coset computation of C775, (8)](Yin_C_A0775_v1.md#lifting-compressed-kernels-from-a-coamenable-subgroup).
It uses only the inclusions of restricted kernels and ranges and the trace of a compressed projection, so applies also to bounded subgroup coefficients.
In detail each diagonal coset block of a compressed group projection has the same trace as the identity block by right translation of the trace vector.
The projection onto the restricted kernel is dominated by the compression of the global kernel projection, giving the lower bound by subtraction from the input dimension.
The same domination for the restricted range gives the upper bound.
The blocks over \(M_N\) are obtained by using \(g_h\ell^2(N)\) for each coset.

Applying the upper bound to \(AB\) and using finite sets \(F'\) with \(|TF'|/|F'|\) approaching one shows full rank, hence invertibility over \(U_G\) as asserted.
Here and below we use the left Følner property of the discrete quotient, taking \(1\in T\).
If \(A_q\) is over \(L_N\), approximate each coefficient in rank by matrices over \(D_N\), keeping the constant term \(I\).
Each resulting matrix is invertible by the same argument and its inverse is over \(D_G\).
By (4) these inverses converge in rank to \(A^{-1}\), proving the claim.

### A leading coordinate of the finite image

For \(X,S,F\) as in (2) use the finite coset matrix
\[
             X_F:(U_N^n)^F\ \longrightarrow\ (U_N^m)^{SF}.
\]
Its entries are in \(\mathbb CN\).
They give the actual multiplication formula on finite sums \(\sum_{h\in F} g_h v_h\) of affiliated columns, since the block taking the term of a group label \(s\) from \(h\) to \(\bar s h\) uses \(g_{\bar s h}^{-1}s g_h\in N\).
Let \(W\) be its image over \(U_N\).
By the coset estimate,
\[
                         \dim_N W\ge |F|r .
\]

Order \(SF\) increasingly.
Filter \(W\) by setting its first coordinates successively to zero.
Just before setting coordinate \(u\) to zero, let \(p_u\) project onto the image at \(u\) of the submodule remaining.
Then
\[
                       \sum_{u\in SF}\operatorname{tr}_N p_u=\dim_N W            \tag{6}
\]
by the successive kernel and image decompositions on affiliated columns.
More explicitly, project the input onto the kernel of the block rows of \(X_F\) preceding \(u\), with projection \(K_u\).
Let \(C_u\) be block row \(u\) times \(K_u\).
Then
\[
              p_u=C_u C_u^\dagger,\qquad H_u=K_u C_u^\dagger
\]
are over \(R_N\), by [matrix relative inversion](Yin_C_A0417_v1.md#operations-and-limits).
The loss of dimension at this step is the rank of \(C_u\), either on the input before quotienting out \(\ker X_F\) or on its image \(W\).
We have \(H_u p_u=H_u\), and \(X_F H_u\) has all earlier rows zero and row \(u\) equal to \(p_u\).

Take \(u\) maximizing \(\operatorname{tr}_N p_u\).
Write \((H_u)_h\) for its input blocks and put
\[
                 P=\sum_{h\in F} g_h (H_u)_h g_u^{-1},\qquad
                        p=g_u p_u g_u^{-1}.
\]
Here conjugation preserves \(R_N\) by normality, so \(p\) is over \(R_N\) with the same trace as \(p_u\).
Also \(Pp=P\).
By the actual multiplication formula \(XP\) has constant term \(p\), and every other degree is \(w u^{-1}>1\) since \(w>u\).
Thus
\[
                  A=XP+I-p,\qquad V=P A^{-1}                                    \tag{7}
\]
use exactly the unit of (5), since all higher coefficients are over \(R_N\subseteq L_N\).
Both matrices in (7) are over \(L_G\), and are over \(D_G\) when \(R_N=D_N\).
Crucially the right translation of the leading coordinate to the identity and the injectivity in (5) use the same right order.

Since \(XP=Ap\), we have \(XV=ApA^{-1}\) and \(VXV=V\).
It follows that \(Y=XVX\) has inner inverse \(V\), and \(XV\) has the same image as \(Y\).
This image has dimension \(\operatorname{tr}_N p\), also equal to the rank of \(V\).
The image of \(X\) is the direct sum of those of \(Y\) and \(X-Y\), by the idempotent \(XV\) on that image.
Now (6) gives the lower bound in (2), and (4) and the inner inverse calculation give the remaining conclusions of (2).
In particular the projection onto the image of \(Y\) is below the range projection of \(X\), with trace difference \(r-\operatorname{tr}_N p\).

### From group matrices to the regular closure

Let \(F\) run through left Følner sets for \(S\).
By (2) every \(X^\dagger\) for \(X\) over \(\mathbb CG\) is over \(L_G\).
If \(D_N=R_N\) and the maximum leading trace reaches \(r\) on some such finite window for every \(X\), no limit is needed and every such \(X^\dagger\) is over \(D_G\).

For either conclusion, denote the target ring by \(B\), respectively \(L_G\) or \(D_G\).
Every rectangular matrix \(Z\) over \(D_G\) is a Schur complement
\[
              Z=A_0-B_0 C_0^{-1}D_0,\qquad
              X=\begin{pmatrix}A_0&B_0\\D_0&C_0\end{pmatrix}
\]
with \(X\) over \(\mathbb CG\) and \(C_0\) a square affiliated unit.
See [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) and [C134](Yin_C_A0134_v1.md#statement), or combine scalar expressions by block sums for addition, upper triangular products for multiplication and bordering for scalar inversion.
No finite generation of \(G\) is needed for these finite expressions.
The triangular operations taking \(X\) to \(\operatorname{diag}(Z,C_0)\) and their inverses are over \(D_G\).
Transforming \(X^\dagger\) by the inverse operations in reverse order gives an inner inverse of this diagonal matrix over \(B\).
Its first diagonal block is an inner inverse of \(Z\).
The positive inverse argument gives \(Z^\dagger\) over \(B\).

For \(B=L_G\), (4) now gives relative inverses for all matrices over \(L_G\), by approximating each entry from \(D_G\).
Hence \(R_G\subseteq L_G\) and \(L_G=E_G\).
For \(B=D_G\) the conclusion gives \(D_G=R_G\) directly.

### Finite extensions and elementary amenable quotients

Let \(H\le G\) have finite index \(l\).
Using left cosets as before gives a unital \(*\)-embedding of \(M_G\) in \(M_l(M_H)\), with trace multiplied by \(l\).
It extends to affiliated operators by fractions, preserving the relative inverse by its four equations.
Indeed a bounded denominator of full rank goes to one of full rank by the trace formula, and the formula likewise applies to the support projections of affiliated matrices.
The embedding sends \(R_G\) into \(M_l(R_H)\) by minimality of the regular closure, since the group-ring matrices have entries over \(\mathbb CH\).

If \(L_H=E_H\), take any \(a\in R_G\).
With the identity representative of \(H\), the first column of its image has all entries \(v_u\) in \(R_H\subseteq L_H\).
Then \(a=\sum_{u\in G/H}g_u v_u\).
Indeed the two sides have equal first column, and a zero first column forces zero for an affiliated group operator.
Its right support also has zero first column by multiplying by the relative inverse on the left, and a bounded group projection vanishing on \(\delta_1\) has trace zero.
Since \(L_H\subseteq L_G\), this proves \(L_G=E_G\).

The property \(L_J=E_J\) passes to directed unions, since every expression in \(R_J\) uses only finitely many labels and relative inverses commute with subgroup inclusion.
For (1) over an elementary amenable quotient use the hierarchy in [LS07, proof of Lemma 2.5, p. 7](../literature/pdf/LS07--arxiv-v5.pdf#page=7), as in [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient).
Finite quotients have just been handled.
At a successor stage the quotient has a normal subgroup locally in the preceding stage and finitely generated abelian-by-finite quotient.
Its normal subgroup lifts to a directed union of preimages of finitely generated subgroups, so the induction hypothesis applies there.
For the remaining finitely generated abelian-by-finite quotient, pass first to the preimage of an abelian subgroup of finite index.
An abelian group is a directed union of finitely generated subgroups, each of which can be built by adding one generator at a time with finite or infinite cyclic quotient.
For an infinite cyclic quotient use the ordered argument with the ordinary order and intervals as Følner sets.
Apply the finite-index result for the final step.
Limit stages of the hierarchy are unions of earlier classes.
This proves (1), in particular for \(N=1\) and elementary amenable \(G\).

### The approximation of solutions

With \(L_G=E_G\) a nonzero \(a\) in the Jacobson radical would have some \(v\in D_G\) with \(\operatorname{rk}(v-a^\dagger)<\operatorname{rk}(a)\).
Then \(1-va\) has rank strictly less than one by comparison with \(1-a^\dagger a\), contradicting the radical unit test as in [C788](Yin_C_A0788_v1.md#rank-closure).
For finitely generated \(G\), the solutions in question are exactly \(u\in R_G\) by [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion).
Taking \(e\) to be the kernel projection of \(u-v\) makes (3) equivalent to rank approximation by \(D_G\), so its validity for all solutions is exactly \(L_G=E_G\).
Actual membership follows if \(D_G\) is rank closed, in particular by the rank gap at a finite common denominator as in [C417](Yin_C_A0417_v1.md#operations-and-limits).

## Current assessment

[Selected decision](#decision-reviewed-ordered-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:54 |
| status | open |
| reason | The ordered finite image, the inverse in the rank closure and the transfer without a rank gap await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The transfers (1), estimates (2), the sufficient condition for exactness, the radical and the equivalence in (3). |
| argument | [Argument](#argument) | All steps from positive inverses through the finite filtration, Schur complements, the finite-index computation and the hierarchy. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Actual subgroup inclusions, matrix regularity, rank continuity and the rank gap. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram elimination over the actual division closure. |
| dependency | [C775](Yin_C_A0775_v1.md#lifting-compressed-kernels-from-a-coamenable-subgroup) | The trace argument in (8) for full finite coset compressions. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Invertible group-ring realizations for rational operations. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank equation on finitely generated groups. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | The radical argument and the lamplighter example. |
| dependency | [LS07](../literature/pdf/LS07--arxiv-v5.pdf#page=7) | The elementary amenable hierarchy used in the proof of Lemma 2.5. |
| support | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset matrices, kernel column density and Schur realization. |
| support | [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | The earlier application of the hierarchy. |

### Decision reviewed-ordered-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-16T20:01 |
| status | proved |
| reason | The leading coordinate gives a square unit with constant term one, and the positive inverses recover the relative inverse on its image. The reviewed estimates pass to the rank closure and the separate finite-index and union arguments give the elementary amenable case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The transfers (1), estimates (2), the sufficient condition for exactness, the radical and the equivalence in (3). |
| argument | [Argument](#argument) | All steps from positive inverses through the finite filtration, Schur complements, the finite-index computation and the hierarchy. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Actual subgroup inclusions, matrix regularity, rank continuity and the rank gap. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram elimination over the actual division closure. |
| dependency | [C775](Yin_C_A0775_v1.md#lifting-compressed-kernels-from-a-coamenable-subgroup) | The trace argument in (8) for full finite coset compressions. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Invertible group-ring realizations for rational operations. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank equation on finitely generated groups. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | The radical argument and the lamplighter example. |
| dependency | [LS07](../literature/pdf/LS07--arxiv-v5.pdf#page=7) | The elementary amenable hierarchy used in the proof of Lemma 2.5. |
| support | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset matrices, kernel column density and Schur realization. |
| support | [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | The earlier application of the hierarchy. |
| review | [R784](../audits/reviews/Yin_R_A0784_v1.md#finding) | All transfers and estimates, attainment, radical, the comparison with the actual division closure and the cited sources. |
