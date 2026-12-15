---
author: Yin
---

# Sharp denominators in finite extensions and sections in homogeneous units

For [A0005](../tasks/Yin_T_A0005_v1.md#contract) the denominator bound from finite index can exceed the least common multiple of the orders of the finite subgroups.
The prime-power calculation below detects failure of the smaller bound by a section of a prescribed matrix size.
In a two-tree example every line in \(C_2\times C_2\) lifts, yet simultaneous lifting fails in the group.

## Statement

### Finite extensions

Let \(G\) be a discrete group with a torsion-free normal subgroup \(K\) satisfying complex strong Atiyah and \(Q=G/K\) finite of order \(m\).
Use \(U_J=L^0(\mathcal N(J))\) for the actual affiliated algebra and \(D_J\) for the division closure of \(\mathbb CJ\) in \(U_J\).
Write \(\ell(J)\) for the least common multiple of the orders of finite subgroups and \(d(J)\) for the least common denominator of kernel dimensions of finite rectangular matrices over \(\mathbb CJ\) with the group trace and the unnormalized matrix trace, when finite.
For a matrix idempotent over \(D_J\) we use the trace of the range projection in the affiliated algebra.
Thus \(d(K)=1\) and failure for a group \(J\) with finite \(d(J)\) means \(d(J)\ne\ell(J)\), since averaging over each finite subgroup gives \(\ell(J)\mid d(J)\).
Put \(D=D_K\) and \(T=D_G\), and choose lifts \(t_q\in G\) for \(q\in Q\) with \(t_1=1\).
Write \(G_P\) for the inverse image of \(P\le Q\).
A lift of \(P\) means a subgroup of \(G_P\) projecting isomorphically to \(P\).

The ring \(D\) is a division ring, \(T=\bigoplus_{q\in Q}Dt_q\) is semisimple Artinian and \(\ell(G)\mid d(G)\mid m\).
Every finitely generated right \(T\)-module \(V\) has affiliated dimension \(\dim_D V/m\) upon extension to \(U_G\).
The greatest common divisor of the \(D\)-dimensions of the simple modules is \(m/d(G)\) on either side.
For every Sylow \(p\)-subgroup \(P\) the \(p\)-parts of \(d(G)\) and \(\ell(G)\) are those of \(d(G_P)\) and \(\ell(G_P)\), respectively.
If \(N\trianglelefteq G\) is contained in \(K\), \(G/N\) is elementary amenable and \(K/N\) is torsion-free, then \(d(G)\mid\ell(G/N)\).

### Homogeneous units

For an integer \(r\ge1\) call the following a section in homogeneous units of size \(r\), with \(t_q\) acting diagonally.
\[
 U_q\in\operatorname{GL}_r(D)t_q,\qquad
 U_1=I_r,\qquad U_qU_s=U_{qs}\quad(q,s\in Q).
 \tag{4}
\]
It exists exactly when some left \(T\)-module has \(D\)-dimension \(r\).
Whenever it exists, a square matrix over \(\mathbb CG\) has kernel dimension exactly \(r/m\).

Now suppose \(Q\) is a \(p\)-group.
Every simple \(T\)-module has \(D\)-dimension a power of \(p\).
The minimum dimension equals \(m/d(G)\), and the possible sizes in (4) are precisely its positive multiples.
If \(\ell(G)<m\), the following are equivalent.

* The group \(G\) fails the assertion of A0005.
* There is a section (4) of size \(m/(p\ell(G))\).
* A square matrix over \(\mathbb CG\) has kernel dimension \(1/(p\ell(G))\).

In particular for \(\ell(G)=m/p\) this tests simultaneous lifting by scalar homogeneous units in \(T\).
For \(Q=C_p\times C_p\) this includes exactly the cases with some line lifting but no lift of \(Q\).

If \(G\) fails and \(G_P\) satisfies the assertion for every proper \(P<Q\), then \(d(G)=p\ell(G)\) and every maximal subgroup supports a finite lift of order \(\ell(G)\).
Thus when \(Q=C_p\times C_p\) and \(\ell(G)=p\), failure either produces a torsion-free failure above a line or requires lifts of every line.

### Geometric test

For \(Q=C_p\times C_p\) with every line lifting and no lift of \(Q\), the [geometric cases of C640, (12)](Yin_C_A0640_v1.md#finite-subgroup-induction) give \(d(G)=p\) and exclude (4) of size one.
There is an example for \(p=2\) with these group lifting properties, a cocompact action on a pair of infinite locally finite trees and exchange of the factors.
Only these geometric conclusions use C640.

## Argument

### Finite index and the exact obstruction

By [C399 v4, finite index](Yin_C_A0399_v4.md#coset-matrices-and-finite-index), [the dimension group calculation](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) and the [torsion-free division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface),
\[
 D=D_K\text{ is a division ring},\qquad
 T=D_G=R_G=\bigoplus_{q\in Q}Dt_q,\qquad
 \ell(G)\mid d(G)\mid m,
 \tag{1}
\]
where \(R_G\) is the \(*\)-regular closure and \(t_q\in G\) are representatives with \(t_1=1\).
Indeed every nonzero scalar projection of the regular closure \(R_K\) has integral trace at most one by the dimension group calculation, hence equals the unit.
Thus \(R_K\) is a division ring by regularity, and the division closure inside it is a division ring closed under the involution.
It is itself \(*\)-regular, giving \(D_K=R_K\).
The coset matrices give \(d(G)\mid m\), and the finite averages give the other divisibility.
In particular \(T\) is semisimple Artinian, possibly with several simple blocks.
As a right \(D\)-space it has dimension \(m\).
For a finitely generated right \(T\)-module \(V\), restriction of scalars gives
\[
  \dim_{U_G}(V\otimes_T U_G)=m^{-1}\dim_D V .
  \tag{2}
\]
Represent \(V\) by an idempotent over \(T\) and apply the coset calculation to its range.
Gaussian elimination over \(D\) computes the dimension of that same range after extension to \(U_K\).
Therefore the subgroup of \(\mathbb Z\) generated by the right \(D\)-dimensions of the simple \(T\)-modules is \((m/d(G))\mathbb Z\), since the projection traces over \(R_G\) generate exactly the group of nullities by C399 v4.
The analogous left-module statement follows using the involution.
This calculation needs no simplicity assumption on \(T\).

Finite subgroups of \(G\) project injectively, and a subgroup \(P\) occurs as such an image exactly when \(G_P\rightarrow P\) splits.
The prime-by-prime reduction in [LS07, Lemma 2.4, arXiv v5, pp. 6–7](../literature/pdf/LS07--arxiv-v5.pdf#page=6) is particularly transparent here.
For a Sylow \(p\)-subgroup \(P\) the \(p\)-parts of \(d(G)\) and \(d(G_P)\) agree by the two inclusions in [C399 v4, (4)](Yin_C_A0399_v4.md#the-two-operations), since \([G:G_P]\) is prime to \(p\).
The \(p\)-parts of \(\ell(G)\) and \(\ell(G_P)\) also agree by conjugating the image of a Sylow subgroup of a maximal \(p\)-part finite group into \(P\) and lifting the conjugator.

For comparison, if \(N\trianglelefteq G\) lies in \(K\), \(G/N\) is elementary amenable and \(K/N\) is torsion-free, then
\[
                           d(G)\mid\ell(G/N).
 \tag{3}
\]
In fact \(N\le K\) has integer ranks by subgroup restriction, and each finite \(F\le G/N\) injects into \(Q\).
Its inverse image has \(N\) as a subgroup of index \(|F|\), so (1) gives a denominator dividing \(|F|\).
In particular \(D_N\) is a division ring and the inverse image division closures are semisimple Artinian by (1).
By (2) their projection traces have denominators dividing \(|F|\).
Use [LS07, Proposition 2.6(i) and Proposition 2.2, pp. 6–8](../literature/pdf/LS07--arxiv-v5.pdf#page=7) with field \(\mathbb C\), kernel \(N\), and common multiplier \(L=\ell(G/N)\).
Proposition 2.6(i) gives the common multiplier on projections in \(D_G\) and Proposition 2.2 gives it for square matrix kernels.
Rectangular matrices can be padded with zero rows or columns, changing nullity by an integer.
This is a direct use of an established result.
The statements and the proof of Lemma 2.4 were checked in that edition, and the induction arguments invoked by Proposition 2.6 were not re-audited.
In particular when \(Q=C_p\times C_p\) and \(\ell(G)=p\), it suffices to find such an \(N\) with \(K/N\) torsion-free abelian and \(G/N\rightarrow Q\) still nonsplit.
Then \(G/N\) is elementary amenable and its finite subgroups inject into \(Q\) with proper image, so (3) gives \(d(G)\mid p\).
Thus the unresolved part of this test concerns groups where all such elementary amenable quotients lose the obstruction.

### Sections and actual kernels

We prove the equivalence for (4) for arbitrary finite \(Q\).
Let \(v\) be the column of a left \(D\)-basis of a left \(T\)-module of \(D\)-dimension \(r\).
The images of the basis under \(t_q\) give another basis since \(t_q\) acts by an invertible map semilinear for conjugation by \(t_q\) on \(D\).
Write \(t_qv=B_qv\) with \(B_q\in\operatorname{GL}_r(D)\) and put \(U_q=B_q^{-1}t_q\).
This is the unique matrix in \(\operatorname{GL}_r(D)t_q\) fixing the column \(v\), by independence of the basis.
The product \(U_qU_s\) has degree \(qs\) and fixes \(v\), proving (4).

Conversely (4) gives the idempotent
\[
                        e=m^{-1}\sum_{q\in Q}U_q\in M_r(T).
\]
Since \(eU_q=e\) and \(T^r=\bigoplus_q U_qD^r\) on columns, we have \(eT^r=eD^r\).
Its \(D\)-dimension is \(r\) because the identity component of \(ew\) for \(w\in D^r\) is \(m^{-1}w\).
The involution turns this right \(T\)-module into a left one of the same \(D\)-dimension.
Equivalently, on rows \(T^{1\times r}e=D^{1\times r}e\) by \(U_qe=e\), with the same identity component test.
For \(r=1\) this is the nonzero idempotent belonging to the simultaneous section \(u_q\in D^\times t_q\).

By (2) the projection on the range of \(e\) has trace \(r/m\).
Since \(T\) is the actual division closure, every entry of \(I_r-e\) is a finite rational expression over \(\mathbb CG\) with all required inverses defined in \(U_G\).
Apply the [Schur realization of C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations), using constant coefficient matrices and its algebraic recursion only, to write
\[
 I_r-e=A-BL^{-1}C
\]
with \(L\) square invertible in \(U_G\) and all displayed blocks over \(\mathbb CG\).
Eliminating \(L\) in \(\left(\begin{smallmatrix} A&B\\ C&L\end{smallmatrix}\right)\) gives nullity \(r/m\), since the affiliated kernel module of \(I_r-e\) is the image of \(e\).
Indeed the elimination uses only invertible row and column operations over the affiliated ring and leaves a second diagonal block with zero kernel.
No assumption that the units in (4) are bounded or unitary is required.

### The prime-power obstruction without a simple-ring hypothesis

Suppose \(Q\) is a \(p\)-group.
Here is a direct proof extending the [character argument of C36 v1](Yin_C_A0036_v1.md#a-one-dimensional-module-at-a-prime-index-failure).
Induct on \(|Q|\), starting with \(T=D\).
For \(Q\ne 1\) take a normal subgroup \(P\) of index \(p\) and put \(T'=D_{G_P}\).
For example, the class equation gives a central subgroup of order \(p\), so the existence of \(P\) follows by induction in the quotient by that subgroup when \(|Q|>p\).
Given a simple left \(T\)-module \(V\), choose a simple \(T'\)-submodule \(W\) of \(V\).
It splits on restriction by semisimplicity of \(T'\).
The induced module \(T\otimes_{T'}W\) is thus a summand of \(T\otimes_{T'}V\).
The latter is isomorphic to \(\bigoplus_\chi V^\chi\), with \(\chi\) running through all \(p\) characters of \(Q/P\).
In \(V^\chi\) the action of a homogeneous \(x\) of degree \(a\in Q/P\) is multiplied by \(\chi(a)\).
The map on \(x\otimes v\) has components \(\chi(a)xv\), so it respects the tensor relations and the left \(T\)-action.
Using one homogeneous unit over each \(a\) to expand \(T\) on the right over \(T'\), it becomes the invertible character matrix following a bijection on each copy of \(V\).
Every \(V^\chi\) is simple and has the same \(D\)-dimension as \(V\).
Each of the \(p\) homogeneous summands in \(T\otimes_{T'}W\) is a conjugate of the \(D\)-space \(W\) by a lift of the coset, so has \(D\)-dimension \(\dim_D W\).
Hence \(\dim_D V\) divides \(p\dim_D W\), the \(D\)-dimension of the nonzero summand \(T\otimes_{T'}W\).
The induction hypothesis makes \(p\dim_D W\) a power of \(p\), so its divisor \(\dim_D V\) is also a power of \(p\).
These dimensions are totally ordered by divisibility, hence their minimum is their greatest common divisor from (2).

Every \(T\)-module of finite \(D\)-dimension is a finite sum of simples.
Thus all such dimensions are multiples of \(m/d(G)\), and every positive multiple occurs by taking sums of a smallest simple module.
If \(\ell(G)<m\), then \(m/(p\ell(G))\) is an integer.
This size is a multiple of \(m/d(G)\) precisely when \(p\ell(G)\mid d(G)\), equivalently when \(d(G)>\ell(G)\) by (1) and the prime-power hypothesis.
In this event the preceding construction gives nullity \(1/(p\ell(G))\), itself a witness to failure.
If \(\ell(G)=m/p\) the only failing denominator is \(m\), and (4) has the scalar form claimed.

There is also a reduction when \(\ell(G)\) is smaller.
In a failure choose \(P\le Q\) of smallest order for which \(G_P\) fails and replace \(Q,G\) by \(P,G_P\).
For every maximal \(P'<Q\) there is a normal inclusion of index \(p\).
Indeed if a central subgroup of order \(p\) is not contained in \(P'\), its product with \(P'\) is all of \(Q\), and otherwise one argues in the quotient.
By (1) and finite-index comparison,
\[
  \ell(G)<d(G)\mid p\,d(G_{P'})=p\,\ell(G_{P'})\mid p\,\ell(G).
\]
Thus \(d(G)=p\ell(G)\) and \(\ell(G_{P'})=\ell(G)\).
Every finite subgroup order is a power of \(p\), so the latter least common multiple is attained by a finite subgroup, giving a lift of that order inside \(G_{P'}\).
In particular \(Q=C_p\times C_p\) with \(\ell(G)=p\) can be minimal only when all cyclic subgroups lift.
Indeed when \(\ell(G)=p\), if a line fails to lift then its inverse image is torsion-free, and failure for \(G\) requires a torsion-free failure there by the index \(p\) bound.
For a larger \(p\)-group the matrix size in (4) can exceed one.

### Exclusion under the geometric hypotheses

Suppose \(Q=C_p\times C_p\), all lines lift and there is no section in \(G\).
Finite subgroups inject into \(Q\), with some of order \(p\) and none of order \(p^2\).
Whenever the [geometric hypotheses giving C640, (12)](Yin_C_A0640_v1.md#finite-subgroup-induction) apply, \(d(G)=\ell(G)=p\) even though \(m=p^2\).
The equivalence just proved excludes (4) of size one even when the group-ring support of a proposed expression is unrestricted.
The result gives no such exclusion merely from \(d(K)=1\) for an arbitrary torsion-free kernel.

### A two-tree test with all three lines lifting

The following example makes the distinction in (4) nonvacuous for an actual exchange of two infinite trees.
Let \(L=C_2*C_2*\mathbb Z\) with generators \(a,b,z\) in the indicated factors.
Map \(L\) onto \(A=\mathbb F_2^3\) by sending them to the independent vectors \(x,y,w\).
Write this map as \(\pi\).
The finite-order elements have images in \(\{0,x,y\}\), and only the identity among them has zero image.
Indeed a finite subgroup fixes a vertex in the [free product tree](Yin_C_A0399_v2.md#inputs-and-the-induction) and is conjugate into one of the factors.

In \(A\times A\) take the span \(B\) of
\[
                   u=(x,y),\qquad v=(y,x),\qquad s=(w,w).
\]
These vectors are independent, and the factor exchange interchanges \(u,v\) and fixes \(s\).
Write \(\chi:B\rightarrow\mathbb F_2\) for the invariant linear form taking value \(1\) on each of them.
Let \(L_1=(\pi\times\pi)^{-1}(B)\) and let \(t\) be the factor exchange.
Set
\[
 G=L_1\rtimes\langle t\rangle,\qquad
 q\big((c,d)t^i\big)=\big(\chi(\pi(c),\pi(d)),\, i\bmod 2\big),
              \qquad K=\ker q .
\]
Then \(q\) is a homomorphism onto \(C_2\times C_2\).
The only member of \(\ker\chi\) having both coordinates in \(\{0,x,y\}\) is zero.
Indeed the three nonzero possibilities are \(u+v=(x+y,x+y)\), \(u+s=(x+w,y+w)\) and \(v+s=(y+w,x+w)\).
Thus \(K\) is torsion-free.

The three nonzero elements of the quotient lift to involutions
\[
                     (a,b),\qquad t,\qquad (z,z^{-1})t.
\]
No section exists.
If an involution \((c,d)\) over \((1,0)\) commutes with an involution over \((0,1)\), the latter must be \((f,f^{-1})t\) and commutation forces \(c=fdf^{-1}\).
This would give \(\pi(c)=\pi(d)\).
But among the four vectors in \(\chi^{-1}(1)\) only \(u,v\) have both coordinates in \(\{0,x,y\}\), and each has distinct coordinates.
Consequently \(\ell(G)=2\).

The Cayley graph of \(L\) for \(\{a,b,z,z^{-1}\}\) is a locally finite tree by the reduced free product normal form.
Left translation is free on vertices and cocompact.
As \(K\) has finite index in \(L\times L\), its componentwise action on the product of two such trees is cocompact with trivial pair stabilizers, and \(G\) acts with exchange.
The [two-tree result of C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) gives \(d(K)=1\).
The [geometric conclusion of C640, (12)](Yin_C_A0640_v1.md#two-tree-assembly) gives \(d(G)=2\), improving the index bound \(4\) and ruling out (4) of size one.
The subgroup \(\ker\pi\) acts freely on this tree since it is torsion-free and vertex stabilizers are trivial, so no edge inversion is possible.
Hence \(\ker\pi\) is free and \(G\) contains \(\ker\pi\times\ker\pi\) with finite index.
This example tests simultaneous lifting, and no claim of previously unknown coverage for the example is made.

### Provenance and remaining question

The delegated investigation for Yin on 15 December 2026 UTC extended the prime-index character calculation to arbitrary \(p\)-groups and expressed all attainable module dimensions by sections (4).
The comparison on this date included the existing results on elementary amenable quotients, finite-subgroup projective induction and strong Atiyah for products of trees.
The [elementary amenable multiplier](../literature/pdf/LS07--arxiv-v5.pdf#page=7) already covers (3).
This bounded comparison gives no priority conclusion.

Even in the minimal \(C_p\times C_p\) case, an actual section in the homogeneous units of the division closure need not visibly preserve any group stabilizer.
The remaining question is whether such a section can exist when there is no section in the group and the smaller finite-subgroup denominator is invisible in all quotients of (3).
These arguments do not resolve A0005 for arbitrary bounded-torsion groups.

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:33 |
| status | open |
| reason | The finite-extension calculation, sections, prime-power test and example await independent review, with the geometric denominator depending on the open C640. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite-index dimensions, Sylow reduction, the elementary amenable quotient bound, sections of every size and the prime-power and geometric tests. |
| argument | [Argument](#argument) | All steps in (1)–(4), the exact realization of the nullity, the minimal failure and the two-tree example. |
| dependency | [Rank groups and finite index](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups of the actual regular closures, finite-index expansions and the two-tree calculation for the example kernel. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3) for the actual torsion-free closure, with the direction used here also deduced from the regular dimension group. |
| dependency | [Elementary amenable multiplier](../literature/pdf/LS07--arxiv-v5.pdf#page=7) | ArXiv v5, Propositions 2.2 and 2.6(i) on pp. 6–8 with kernel \(N\), finite-preimage projection multipliers and complex coefficients in (3). |
| dependency | [Prime-index argument](Yin_C_A0036_v1.md#a-one-dimensional-module-at-a-prime-index-failure) | The character decomposition adapted here to a possibly nonsimple crossed product for each index-\(p\) step. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | The algebraic block recursion for the constant rational matrix \(I_r-e\) at its actual affiliated inverses. |
| dependency | [Tree descriptions](Yin_C_A0399_v2.md#inputs-and-the-induction) | The free product tree and a free action without inversions in the example. |
| dependency | [Geometric induction](Yin_C_A0640_v1.md#finite-subgroup-induction) | C640 v1, (12), open at registration, only for the geometric exclusion of scalar sections and the example denominator two. |
| support | [Sylow reduction](../literature/pdf/LS07--arxiv-v5.pdf#page=6) | ArXiv v5, Lemma 2.4 on pp. 6–7, for attribution of the prime-by-prime reduction proved directly here. |

### Decision reviewed-homogeneous-sections

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:52 |
| status | proved |
| reason | The character argument orders the simple dimensions by divisibility for a prime-power quotient. Averaging a section gives a projection class of the stated dimension and elimination realizes the exact nullity. In the minimal failure test each maximal subgroup contains a liftable subgroup of order equal to the finite-subgroup denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite-index dimensions, Sylow reduction, the elementary amenable quotient bound, sections of every size and the prime-power and geometric tests. |
| argument | [Argument](#argument) | All steps in (1)–(4), the exact realization of the nullity, the minimal failure and the two-tree example. |
| dependency | [Rank groups and finite index](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups of the actual regular closures, finite-index expansions and the two-tree calculation for the example kernel. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3) for the actual torsion-free closure, with the direction used here also deduced from the regular dimension group. |
| dependency | [Elementary amenable multiplier](../literature/pdf/LS07--arxiv-v5.pdf#page=7) | ArXiv v5, Propositions 2.2 and 2.6(i) on pp. 6–8 with kernel \(N\), finite-preimage projection multipliers and complex coefficients in (3). |
| dependency | [Prime-index argument](Yin_C_A0036_v1.md#a-one-dimensional-module-at-a-prime-index-failure) | The character decomposition adapted here to a possibly nonsimple crossed product for each index-\(p\) step. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | The algebraic block recursion for the constant rational matrix \(I_r-e\) at its actual affiliated inverses. |
| dependency | [Tree descriptions](Yin_C_A0399_v2.md#inputs-and-the-induction) | The free product tree and a free action without inversions in the example. |
| dependency | [Geometric induction](Yin_C_A0640_v1.md#decision-reviewed-tree-induction) | C640 v1, (12), only for the geometric exclusion of scalar sections and the example denominator two. |
| support | [Sylow reduction](../literature/pdf/LS07--arxiv-v5.pdf#page=6) | ArXiv v5, Lemma 2.4 on pp. 6–7, for attribution of the prime-by-prime reduction proved directly here. |
| review | [R591](../audits/reviews/Yin_R_A0591_v1.md#finding) | Independent review of every size, the prime-power and minimal failure tests and the geometric calibration, using the [review of C640](../audits/reviews/Yin_R_A0590_v1.md#finding). |

## Current assessment

[Selected decision](#decision-reviewed-homogeneous-sections)
