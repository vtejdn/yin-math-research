---
author: Yin
---

# Short words and coefficient descent on abelian subgroups

The delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
Under the hypotheses below, for a torsion-free abelian subgroup an affiliated operator in the ambient complex rank closure is already supported on a finitely generated subgroup.
The bound below uses short words in the labels of one fixed approximation.
The Fourier series of the operator itself, even when bounded, need not have finite support.
We also reduce universal descent to actual regular expressions over the rationals on finitely generated free abelian subgroups.

## Statement

Let \(\mathcal G\) be one of the following classes.

* All discrete groups.
* All torsion-free discrete groups, under the additional assumption that [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails.

Assume individual determinant class throughout \(\mathcal G\) in the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract).
Use left convolution, the group von Neumann algebra \(M_G\), its trace summed on matrix diagonals as \(\operatorname{tr}\), and \(\operatorname{rk}\) for the trace of the range projection.
Write \(U_G\) for the affiliated algebra, \(R_K(G)\) for the actual regular closure over a conjugation-stable coefficient field \(K\), and \(E_K(G)\) for its rank closure as in [C699](Yin_C_A0699_v1.md#statement).
Put \(k=\overline{\mathbb Q}\).
Let \(A\le G\) be torsion-free abelian, with \(G\) in the selected class, and write \(C_A=\operatorname{Frac}(\mathbb C A)\).
We prove that
\[
  f\in E_{\mathbb C}(G)\cap U_A,\qquad f\notin C_A
\]
imply, for some \(r\ge0\), the existence of
\[
  w\in R_k(J\times\mathbb Z^r)\cap U_{A\times\mathbb Z^r},
              \qquad w\notin C_{A\times\mathbb Z^r},\qquad
                          J=G*_{A}G*_{A}G .                         \tag{1}
\]
Thus for every family of torsion-free abelian subgroups closed under products with finite-rank free abelian groups, the following universal assertions on the selected class are equivalent.
\[
 \begin{split}
               E_{\mathbb C}(G)\cap U_A&=C_A,\\
               R_k(G)\cap U_A&\subseteq C_A,\\
               E_k(G)\cap U_A&=\operatorname{Frac}(k A),\\
               R_{\mathbb Q}(G)\cap U_A&\subseteq C_A .
 \end{split}                                                         \tag{2}
\]
Here the family condition is on the abstract abelian groups, and the assertions range over all their inclusions in groups of the class.

Moreover the [uniform support bound below](#a-uniform-support-bound) shows that the first assertion of (2) for all torsion-free abelian subgroups is equivalent to the last assertion just for finitely generated free abelian subgroups.
We do not prove either universal assertion.
The same section gives exact recovery of the original graph over finitely many copies for any fixed approximation of rank error less than \(1/2\), with no estimate of the word radius required for that recovery.

## Argument

### Transport of a graph

By [C699, (3)](Yin_C_A0699_v1.md#statement) take \(f\) in the actual regular closure over \(\mathbb C\) of \(J\).
Represent its graph by a finite system \(D\) over \(\mathbb C J\) with distinguished input \(x\) and output \(y\) as in [C516, (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
On affiliated columns the projection of \(\ker D\) to \(x,y\) is the graph \(y=f x\).
Let \(L\) be generated over \(k\) by the finitely many scalar coefficients of \(D\).
We transport the equations themselves, including any conjugated coefficients already in them.
The field embeddings below need not preserve complex conjugation.

For any \(k\)-embedding \(\sigma:L\to\mathbb C\), all ranks of finite matrices over \(L\) and the group are unchanged, by [C489, parts 2 and 3](Yin_C_A0489_v1.md#statement) or [C491, part 3](Yin_C_A0491_v1.md#statement).
This holds for both \(J\) and \(J*_{A}J\), which belong to the same class by normal form.
In particular \(\sigma D\) still gives a graph.
Indeed the dimension of any coordinate image of a kernel is its nullity minus the nullity with those coordinates set to zero.
One uses the support of the image on affiliated columns, where the image is the full module of that support by relative inversion.
Both the image on \(x\) and that on the pair \(x,y\) thus retain dimension one.
The first image is all of \(U_J\), and the projection of the second onto the first has zero kernel.
The graph is that of an affiliated operator \(f_\sigma\), by right linearity and evaluation on the unit input.
Its graph projection is the left support of the coordinate selection applied to the kernel projection, and \(f_\sigma\) is recovered from the two left blocks of the graph projection as in [C699](Yin_C_A0699_v1.md#the-formula-with-three-copies).

Moreover \(f_\sigma\in U_A\).
In the double of \(J\) over \(A\), take the two systems with common input and take the difference of the outputs.
Its image has dimension zero before applying \(\sigma\), and the corresponding rank equality persists afterwards by the same coordinate formula with an extra output equation.
Thus the two copies of \(f_\sigma\) coincide.
Their common graph projection has Fourier support in the intersection of the two groups, which is \(A\).
This gives the assertion.

If any \(f_\sigma\) were in \(C_A\), write \(f_\sigma=P/Q\) with \(P,Q\in\mathbb C A,\ Q\ne0\).
Extend the inverse of \(\sigma\) to an embedding into \(\mathbb C\) on the field generated by \(\sigma L\) and the coefficients of \(P,Q\).
This is possible since the base field is countable, so a finite transcendence basis can be sent to independent complex numbers and the remaining algebraic extension embeds by [Hungerford, V, Theorem 3.8](../literature/pdf/Hun74.pdf#page=286), as used in [C590](Yin_C_A0590_v1.md#evaluation-at-every-prime).
The identity \(Q y-P x=0\) throughout the graph of \(\sigma D\) is a rank equality, by taking the image of this new output on its kernel.
Transporting it back gives \(f\in C_A\), a contradiction.
Here every nonzero group-ring denominator on \(A\) is a unit in \(U_A\) since a nonzero Laurent polynomial on the finite-dimensional torus for its support subgroup vanishes only on a null set.
Consequently
\[
                               f_\sigma\notin C_A
                     \quad\text{for every such }\sigma .             \tag{3}
\]

### Independent circle variables for the scalar coefficients

Take a transcendence basis \(t_1,\ldots,t_r\) of \(L/k\) and a primitive element \(z\) for the finite separable extension over \(k(t_1,\ldots,t_r)\).
Use its power basis of length \(s\) and the matrices of multiplication by elements of \(L\), as in [C489](Yin_C_A0489_v1.md#real-bases-and-algebraic-extensions).
If \(L=k\) we may immediately take \(r=0\) and \(w=f\) by graph recovery over \(k\).
In general replace every coefficient of \(D\) by its multiplication matrix, then clear the finitely many denominators with a common nonzero polynomial in \(t\).
Interpret the \(t_j\) as the commuting group generators of a new direct factor \(\mathbb Z^r\).
This gives a finite system \(\widetilde D\) over \(k[J\times\mathbb Z^r]\) with \(s\) input and \(s\) output coordinates.

At almost every point \(\theta\) of the parameter torus, the \(r\) coordinates are algebraically independent over \(k\).
Indeed \(k\) is countable and each nonzero polynomial has a null zero set.
Thus \(t\mapsto\theta\) extends to the \(s\) embeddings \(\sigma\) of \(L\) given by the distinct roots of the specialized primitive equation.
The Vandermonde matrix evaluating the power basis at these roots simultaneously conjugates all the multiplication matrices to the diagonal lists of their images.
The denominator cleared in \(\widetilde D\) is nonzero there.
Consequently its fiber system gives the graph of a matrix \(W(\theta)\), similar by this scalar change of basis to the direct sum of the \(f_\sigma\).
This conclusion concerns the graph as a space of pairs, so the scalar change of basis need not be unitary.

Fourier transformation in the direct factor gives the kernel projections and the supports of coordinate images fiberwise, by bounded Borel functional calculus and polar decomposition.
The coordinate dimensions used above integrate to \(s\) for the input and also \(s\) for the pair.
Thus \(\widetilde D\) gives the graph of a matrix \(W\) over \(R_k(J\times\mathbb Z^r)\), by the same graph recovery.
Each fiber graph projection is over the group von Neumann algebra of \(A\), since the individual \(f_\sigma\) are affiliated there.
So the full graph projection is over the group von Neumann algebra of \(A\times\mathbb Z^r\), for example by applying the subgroup expectation fiberwise.
It follows that \(W\) has entries in \(U_{A\times\mathbb Z^r}\).
All systems and their graph entries may be considered on the countable subgroup generated by the labels, enlarged by the countably many frequencies of the bounded graph projections on \(A\) when needed.
One can also check the fiber statements directly on the bounded projection entries by their Fourier coefficients.

If every entry of \(W\) were in \(C_{A\times\mathbb Z^r}\), specializing the rational functions at almost every \(\theta\) would give entries in \(C_A\).
Each nonzero group-ring denominator remains nonzero for almost every \(\theta\), as seen from any one nonzero coefficient polynomial on the direct factor.
The scalar change of basis would put all the \(f_\sigma\) in \(C_A\), contradicting (3).
This proves (1).

To verify the third assertion in (2), suppose the first holds and take \(f\in E_k(G)\cap U_A\).
Use [C699](Yin_C_A0699_v1.md#statement) to take a graph over \(kJ\).
Since \(f\in C_A\), write it as a reduced quotient of ordinary polynomials in a basis of a finitely generated subgroup of \(A\) supporting a numerator and denominator, normalizing a chosen leading coefficient of the denominator to one.
Every automorphism of \(\mathbb C\) fixing \(k\) preserves the graph and its rational identity by the rank test for \(Q y-P x\) above.
The reduced normalized pair is unique by [unique factorization in polynomial rings](../literature/pdf/Hun74.pdf#page=190), so all its coefficients are fixed and belong to \(k\).
Indeed any transcendental coefficient can be moved by translation in a transcendence basis followed by extension to the algebraic closure.
This gives the asserted inclusion in \(\operatorname{Frac}(k A)\), and the reverse inclusion holds by actual inversion.
The third assertion implies the second, the second implies the fourth, and (1) gives the first from the second.

### Rational equations for the expected support

It remains to deduce the second assertion of (2) from the fourth.
This step does not use rank invariance under embeddings that move algebraic constants.
For \(f\in R_k(G)\cap U_A\), take graph equations over a number field \(K\subseteq k\).
As before use multiplication matrices in a rational basis of \(K\) of size \(s\), obtaining a system \(D_0\) over \(\mathbb QG\).
Let \(P\) be the projection onto the closed coordinate image of \(\ker D_0\) in the \(s\) input and \(s\) output coordinates.
It is a matrix projection over \(R_{\mathbb Q}(G)\), as the left support of the corresponding coordinate selection on the kernel projection.
By [C699, part 3](Yin_C_A0699_v1.md#statement),
\[
                        V=s(\mathbb E_A P)
\]
is over \(R_{\mathbb Q}\) of a finite amalgam of copies of \(G\) over \(A\).
Here [the gap in C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) is one.
Under the fourth assertion of (2), all entries of \(V\) thus belong to \(C_A\).

Let \(L_0\) be the scalar map from the \(2s\) coordinates to the pair corresponding to the identity embedding of \(K\) after the change to the basis of embeddings.
This is the row evaluating the rational basis of \(K\) at that embedding, on each of input and output.
The simultaneous scalar change of basis is invertible by separability and splits the equations into the direct sum of all the conjugate systems.
The left support of \(L_0 P\) is therefore the original graph projection \(P_f\).
Indeed a solution in the identity component can always be extended by zero solutions in all other components, and projection of any solution gives one in the identity component.
This uses only coordinate images of affiliated kernels and does not require the other components to be graphs.

The left support of \(L_0 V\) is also \(P_f\).
One inclusion follows from \(P\le V\).
For the other use \((1-P_f)L_0 P=0\) and apply \(\mathbb E_A\) to the product with its adjoint.
Both \(1-P_f\) and \(L_0\) are over the subgroup von Neumann algebra, so \((1-P_f)L_0\) kills the support \(V\) as well.
The left support of a matrix over \(C_A\) is over that field by matrix relative inversion, so \(P_f\) and hence \(f\) are over \(C_A\).
This proves (2).
In the fourth assertion we do not require a quotient with coefficients in \(\mathbb Q\).

### A uniform support bound

Use the same two choices of class and determinant assumptions as for (1).
Let \(A\le G\) be torsion-free abelian and suppose \(f\in E_{\mathbb C}(G)\cap U_A\).
We claim that \(f\) belongs to \(U_{A_0}\) for some finitely generated \(A_0\le A\).
In fact there is the following uniform assertion.

Fix a finite scalar regular expression \(g\) over \(\mathbb C\) in \(l\) group labels and \(0\le\delta<1/2\).
There is an integer \(R\), depending only on the expression, the class and \(\delta\), such that whenever \(\operatorname{rk}(f-g)\le\delta\), for every \(B\le A\) one has
\[
           f\in U_B\quad\Longleftrightarrow\quad
                      f\in U_{\langle B\cap W_R\rangle},             \tag{4}
\]
where \(W_R\) consists of all group elements represented by words of length at most \(R\) in the \(l\) labels and their inverses.
In particular one approximation and \(B=A\) give the claim.

First, in \(\Omega_B=G*_{B}G\), write \(f_j\) for the copies and put \(\rho_B(f)=\operatorname{rk}(f_1-f_2)\).
Then
\[
                \rho_B(f)=
                 \begin{cases}
                    0 & f\in U_B,\\
                    1 & f\notin U_B.
                 \end{cases}                                        \tag{5}
\]
Indeed if \(\rho_B(f)<1\), the two graph projections \(D_1,D_2\) of trace one have meet \(P\) of trace \(1-\rho_B(f)>0\).
Take \(V=s(\mathbb E_B P)\).
By the [join of copies in C699](Yin_C_A0699_v1.md#a-dimension-bound-for-disjoint-lists), \(V\) lies over the complex rank closure of the countable amalgam of copies of \(\Omega_B\) over \(B\) and is supported on \(B\).
Here the starting graph projections lie over the complex rank closure by [C417](Yin_C_A0417_v1.md#operations-and-limits).
By [C417, (13)](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace),
\[
                        \operatorname{tr}P
                           =2\operatorname{tr}(D_1\wedge V)-\operatorname{tr}V.
\]
Consequently \(0<\operatorname{tr}V<2\).
Both \(D_1\) and \(V\) have entries in the same field on the first \(A\) in that countable amalgam, by [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup).
Thus \(V\) has integer trace, hence trace one.
Their meet is over the same field and contains the nonzero \(P\), so it too has positive integer trace and the projections agree.
This puts \(f\) in \(U_B\) by graph recovery, proving (5).

We now prove (4) for \(g=f\).
For this fixed expression the rank of the difference of its two evaluations on any marking with \(2l\) labels is continuous in the marked group topology of the chosen class.
Indeed it is a difference of nullities up to constants by [the graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails), so one can use [C489, part 3](Yin_C_A0489_v1.md#statement) or [C491, part 3](Yin_C_A0491_v1.md#statement).
Thus there is a uniform \(R\) such that two markings agreeing on all relations of length at most \(R\) have these ranks differing by less than one.
Otherwise take pairs agreeing on increasing balls and pass diagonally to a common limit of all finite word tests.
The limiting relations define a normal subgroup of the free group and the quotient remains torsion-free in that class, since every fixed power relation then forces its base relation.
Continuity gives a contradiction.

Set \(B_0=\langle B\cap W_R\rangle\).
The doubled labels in \(\Omega_B,\Omega_{B_0}\) agree on those relation tests.
Indeed in reducing a word of length at most \(R\) in the free product over \(B\), every syllable at every stage represents a product of at most \(R\) original labels in \(G\).
Whenever it lies in \(B\), it lies in \(B_0\) as well.
The normal form reductions and the final identity test therefore agree.
Pass to the subgroups generated by the doubled markings when applying continuity, which preserves the ranks by right coset decomposition.
It follows that
\[
                |\rho_B(f)-\rho_{B_0}(f)|<1 .
\]
Now (5) gives (4).

#### Recovering the graph at any error below one half

For general \(\delta<1/2\) take \(m=\lceil(1-2\delta)^{-1}\rceil\).
In the amalgam of \(2m\) copies of \(G\) over \(A\), let \(D\) denote the common graph projection of \(f\), and \(P_i\) the individual graph projections of \(g\).
Put \(L_j=P_{2j-1}\wedge P_{2j}\) for \(1\le j\le m\).
Then
\[
                 L_j\le D,\qquad \operatorname{tr}L_j\ge1-2\delta .
\]
In fact each left support of \((1-D)P_i\) has trace at most \(\delta\), by the graph intersection formula.
It is over the complex rank closure of its own copy, since \(f\) is common to the copies.
The [disjoint list bound of C699](Yin_C_A0699_v1.md#a-dimension-bound-for-disjoint-lists) makes any two such supports have zero meet.
Thus \(1-D\) annihilates each \(L_j\).
Its trace bound follows since the two copies of \(g\) differ by rank at most \(2\delta\).

The expected support of \(L_j\) over \(A\) is exactly \(D\).
Indeed it is a nonzero subprojection of \(D\) and has integer trace by the same countable join and field argument as for (5).
The [case of trace one in C699, (6)](Yin_C_A0699_v1.md#how-many-copies-recover-an-expected-support) applied to copies of \(L_1\) now gives
\[
                       D=\bigvee_{j=1}^m L_j.                        \tag{6}
\]
Here the group of the initial projection \(L_1\) is \(G*_{A}G\), and all further amalgams remain in the class.
Thus a single expression in the \(2m\) copies of the original labels gives \(f\) exactly by graph recovery.
If the initial expression for \(g\) is over any conjugation-stable field \(K\), this exact expression is over \(K\).

Apply the exact case of (4) to that expression.
The radius obtained depends only on the initial expression, \(\delta\) and the class.
Any element of \(B\) represented by a word of that length in the repeated labels has a representative of the same length in the original labels, by the homomorphism folding the copies to \(G\) and fixing \(A\).
Subgroup affiliation is unchanged on passing to the larger group by graph projections.
This proves (4) as stated.
The bound does not require the groups \(G\) or \(A\) to be finitely generated.
It gives no numerical radius from the formula.

At \(\delta=1/2\) the assertion fails in the unrestricted class.
Take \(G=\langle t\mid t^2=1\rangle *\langle h\rangle\) with \(h\) infinite, \(A=B=\langle h\rangle\), \(f=h\) and a single label \(g=t h\).
Then \(g-f=(t-1)h\) has rank \(1/2\), while \(\langle th\rangle\cap A=\{1\}\) by reduced words.

In particular the equivalence in (2) holds also between the first assertion for all torsion-free abelian subgroups and the last assertion just for finitely generated free abelian subgroups.
Indeed first use (4) to reduce any failure of the first assertion to a finitely generated subgroup, then use (1) and the expected support argument on the resulting finitely generated subgroups.
No bound on the subgroup ranks or on the number of additional circle variables is needed.

## Current assessment

[Selected decision](#decision-reviewed-short-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:16 |
| status | open |
| reason | The two-copy rank dichotomy allows a uniform bound using short words. The graph and restriction of scalars arguments concern whole families of abelian subgroups. The quantifiers and field changes await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transport of nonrational elements, equivalence over families closed under extra free abelian factors, finite generation and exact recovery. |
| argument | [Argument](#argument) | Transporting finite graphs with no preservation of the adjoint required from field embeddings, the independent torus and rational systems. |
| argument | [Support](#a-uniform-support-bound) | The dichotomy for a double, uniform bounded length, recovery below one half, endpoint example and the final implication. |
| dependency | [C699](Yin_C_A0699_v1.md#statement) | Field property, trace gap, three-copy recovery, disjoint lists and exact recovery of the expected support. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems for graphs over the group ring. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Rank invariance under coefficient embeddings, multiplication matrices and marked continuity in the unrestricted case. |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | Part 3 for the corresponding torsion-free assertions with the additional hypothesis. |
| dependency | [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Numerical identity (13) and [rank closure operations](Yin_C_A0417_v1.md#operations-and-limits). |
| dependency | [Hungerford on embeddings](../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8, for extending embeddings of algebraic fields into an algebraically closed field. |
| dependency | [Hungerford on factorization](../literature/pdf/Hun74.pdf#page=190) | III, Theorem 6.14, for uniqueness of a normalized coprime polynomial pair. |
| support | [C590](Yin_C_A0590_v1.md#evaluation-at-every-prime) | Earlier use of the extension of field embeddings. |

### Decision reviewed-short-words

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:32 |
| status | proved |
| reason | The field and marked continuity hypotheses give a uniform finite radius and graph recovery below one half. Restriction of scalars gives the rational test after passing through a larger abelian group. The failure at the endpoint in the presence of torsion does not assert such failure for the torsion-free class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transport of nonrational elements, equivalence over families closed under extra free abelian factors, finite generation and exact recovery. |
| argument | [Argument](#argument) | Transporting finite graphs with no preservation of the adjoint required from field embeddings, the independent torus and rational systems. |
| argument | [Support](#a-uniform-support-bound) | The dichotomy for a double, uniform bounded length, recovery below one half, endpoint example and the final implication. |
| dependency | [C699](Yin_C_A0699_v1.md#statement) | Field property, trace gap, three-copy recovery, disjoint lists and exact recovery of the expected support. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems for graphs over the group ring. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Rank invariance under coefficient embeddings, multiplication matrices and marked continuity in the unrestricted case. |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | Part 3 for the corresponding torsion-free assertions with the additional hypothesis. |
| dependency | [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Numerical identity (13) and [rank closure operations](Yin_C_A0417_v1.md#operations-and-limits). |
| dependency | [Hungerford on embeddings](../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8, applied to splitting fields and then restricted to the given extension. |
| dependency | [Hungerford on factorization](../literature/pdf/Hun74.pdf#page=190) | III, Theorem 6.14, for uniqueness of a normalized coprime polynomial pair. |
| support | [C590](Yin_C_A0590_v1.md#evaluation-at-every-prime) | Earlier use of the extension of field embeddings. |
| support | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | The two-row identity behind the numerical part of C417 (13), with no subgroup descent hypothesis. |
| support | [Hungerford on the primitive element](../literature/pdf/Hun74.pdf#page=313) | V, Theorem 6.15(i) for the finite separable scalar extension. |
| support | [Hungerford on transcendence bases](../literature/pdf/Hun74.pdf#page=338) | VI, §1, pp. 312–314, used with the extension of embeddings above. |
| review | [R656](../audits/reviews/Yin_R_A0656_v1.md#finding) | Independent check of (1)–(6), algebraic descent, the endpoint and the reduction to finitely generated free abelian subgroups. |
