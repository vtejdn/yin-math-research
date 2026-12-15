---
author: Yin
---

# Which cyclic subgroups must collapse in an image of the incidence group

A delegated researcher and the main researcher for Yin developed this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract), [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S33](../strategies/Yin_S_A0033.md#route).
We apply the existing [two-projection comparison of C464](Yin_C_A0464_v1.md#statement) to the initial group, keeping track of every vertex image.
The main researcher pointed out the direct invertibility test at the prime.
The delegate obtained the weighted count, the common family of lines and the tests on relator values.
The group with a scalar one-sided inverse failure in [JZ26](../audits/literature/JZ26/Yin_U001.md#the-module-surjection-and-the-scalar-counterexample) comes later in that construction.

## Statement

Let \(p,\ell\) be distinct primes with \(\ell\) odd and let \(q=p^h\).
Take the [finite incidence presentation](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) of a group \(N\).
For a finite bipartite graph with parts \(V,F\), identify \(f\in F\) with its nonempty neighbor set.
The group \(N\) is the free product of the groups \(K_v=C_\ell^2\) indexed by \(V\), with the images of every element of \(L_f=C_\ell\) identified in all incident groups.
At every vertex \(v\), the injections from the incident \(L_f\) use the \(\ell+1\) different lines once each.
No extra relation is imposed.
Assume matrices \(W_v\in M_m(\mathbb F_q)\), \(m\ge1\), of ranks \(r_v\) satisfy
\[
           \sum_{v\in V} W_v=I_m,\qquad
           \sum_{v\in f} W_v=0\quad(f\in F),\qquad \sum_v r_v<m\ell^2.
\]
Write
\[
         w_f=\sum_{v\in f}r_v,\qquad
         \beta=\frac{m\ell^2-\sum_vr_v}{\ell-1}>0 .
\]
For \(\psi:N\to B\) put \(Z_\psi=\{f:\psi(L_f)=1\}\).
Use [the conventions of A0008](../tasks/Yin_T_A0008_v2.md#contract), including left convolution, regular trace summed on matrix diagonals, omitted-zero logarithm \(\mathcal P\), integral determinant bound \(D\) and evaluation faithfulness \(\mathrm{EF}_p\).

1. The condition \(\sum_{f\in Z_\psi}w_f<\beta\) is equivalent to \(\eta=m-\sum_v r_v/|\psi(K_v)|>0\).
   Under this condition \(D(B)\) and \(\mathrm{EF}_p(B)\) both fail, already on \(\psi(N)\).
   For every \(k\ge1\) with \(p^k\equiv1\bmod\ell^2\) there is an integral matrix of size \(h(m+\sum_v r_v)\) over \(\psi(N)\), invertible over its rational group ring, with logarithm \(-kh\eta\log p\).
   There is an integral matrix of size \(hm\) equal to the identity modulo \(p\) with regular nullity at least \(h\eta\).
   The identity map satisfies the strict condition for the [large-parameter examples of JZ26](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) and the [characteristic-two example in C464](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction).
2. Every map to a quotient of a group satisfying \(D\) by a normal subgroup contained in its upper central series, including transfinite levels, has collapsed weight at least \(\beta\).
   When the covering groups are sofic there is one common family of lines of weight at least \(\beta\) killed by **all** the maps.
   This common conclusion persists under subgroups, products, ordinary algebraic ultraproducts and marked limits of these targets.
3. For hyperlinear targets the minimum collapsed weight equals the weight killed by every map to such a target.
   It can be tested by approximate unitary tuples as in (13) below.
   A weight below \(\beta\) would refute the implication in A0007.
   No such weight can arise from tuples whose relator values lie in one bounded upper central term of their coordinate groups, including the models with the uniform projective gap specified below.
   These conclusions leave unrestricted unitary tuples and stable finiteness of the initial group undecided.

## Argument

### Reduction to a finite family of cyclic subgroups

For a discrete group \(B\), fix a prime \(p\), a field of size \(q=p^h\), a positive integer \(D\) prime to \(p\), and self-adjoint idempotents \(Q_v\in D^{-1}\mathbb Z[B]\) for \(v\) in a finite set \(V\).
Write \(\tau_B\) for the group trace and put a bar on entries reduced modulo \(p\).
Suppose \(W_v\in M_m(\mathbb F_q)\) have ranks \(r_v\) and satisfy
\[
 \sum_v W_v\overline Q_v=I_m,\qquad
 \eta=m-\sum_v r_v\tau_B(Q_v)>0 .
 \tag{1}
\]
Factor \(W_v=a_v b_v\) through its image with \(r_v\) columns in \(a_v\), omitting zero-rank summands.
Let \(U\) be the horizontal concatenation of the \(a_v\), \(V_0\) the vertical concatenation of the \(b_v\), and \(Q=\bigoplus_v Q_v I_{r_v}\).
Then \(U\overline Q V_0=I_m\) because the entries of the scalar matrices commute with each corresponding group-ring idempotent.
Applying [C464, (1)–(2)](Yin_C_A0464_v1.md#statement) with its \(P,Q\) equal to \(Q,I_m\) respectively gives integral matrices \(A\) of size \(h(m+\sum_v r_v)\), invertible over \(\mathbb Q[B]\), with
\[
 \mathcal P_B(A)=-kh\eta\log p
 \tag{2}
\]
for each \(k\ge1\) such that \(p^k\equiv1\pmod D\).
The trace is the sum of the regular traces on the matrix diagonal, with zero singular values omitted.
The logarithm in (2) is finite by bounded invertibility and unbounded below along multiples of any admissible \(k\).

There is also a direct violation of [evaluation faithfulness at \(p\)](../tasks/Yin_T_A0008_v2.md#original-question).
In an \(\mathbb F_p\)-basis of \(\mathbb F_q\), use the multiplication representation on the entries of \(U,V_0\) and lift the resulting matrices arbitrarily to integral scalar matrices \(U_1,V_1\).
Choose an integer \(c\) with \(cD\equiv1\pmod p\).
Then
\[
 S=cU_1((DQ)\otimes I_h)V_1
 \equiv I_{hm}\pmod p,\qquad
 \operatorname{rk}_B S\le h\sum_v r_v\tau_B(Q_v)<hm .
 \tag{3}
\]
Indeed the range of the middle factor has that trace, and the polar decomposition of its restriction under the left factor bounds the dimension of the resulting range.
The nonzero kernel projection of \(S\) precludes even a left inverse in the affiliated algebra.

### Application to incidence groups and their quotients

The [earlier application of C464](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) treats the incidence group in Ope26a.
Here use the colimit \(N\) on [JZ26, p. 8](../literature/pdf/JZ26.pdf#page=8).
For \(v\in V\) take \(K_v=(\mathbb Z/\ell\mathbb Z)^2\) and for \(f\in F\) take \(L_f=\mathbb Z/\ell\mathbb Z\).
Here \(\ell\ne p\) is an odd prime, and the images at \(v\) of the incident \(L_f\) run once over the \(\ell+1\) subgroups of order \(\ell\).
Let \(\psi:N\rightarrow B\) be any homomorphism and define
\[
 Q_v=\ell^{-2}\sum_{g\in K_v}\psi(g)
     =|\psi(K_v)|^{-1}\sum_{b\in\psi(K_v)}b .
\]
In this notation \(\psi\) on a local group denotes the composite of its map to \(N\) with \(\psi\).
The second equality follows by counting the fibres of \(K_v\rightarrow\psi(K_v)\), so \(Q_v^*=Q_v=Q_v^2\) and \(\tau_B(Q_v)=1/|\psi(K_v)|\).
All denominators divide \(\ell^2\).
Take the matrices \(W_v\) of Proposition 3.2, with \(\sum_vW_v=I_m\) and \(\sum_{v\in f}W_v=0\) for every \(f\).
Summing the latter equations gives \((\ell+1)I_m=0\) over \(\mathbb F_q\), hence \(\ell^2=1\) there.
For each \(v\), the disjoint partition of \(K_v\setminus\{1\}\) by nonidentity elements of the incident cyclic groups gives
\[
 \ell^2 Q_v=1+\sum_{f\ni v}\left(\sum_{z\in L_f}\psi(z)-1\right).
\]
This pushforward identity counts with multiplicity even if some cyclic groups collapse or coincide in \(B\).
Multiplying by the \(W_v\) and summing annihilates every parenthesized term, proving the matrix identity in (1).
Thus the sufficient condition for this construction is
\[
 \sum_v\frac{r_v}{|\psi(K_v)|}<m .
 \tag{4}
\]
For \(B=N\) and \(\psi=\mathrm{id}\), Proposition 3.1 supplies injectivity and Theorem 3.6 supplies \(r_v\le1\) and \(|V|<m\ell^2\).
One can also pad every rank factorization to one column and row and use \(\eta=m-|V|/\ell^2\) in (2).
Consequently (4) holds and (2) gives the determinant violation on \(N\) itself.
No group enlargement or character extension is needed.
The same proof supplies a counterexample to [A0007 v4](../tasks/Yin_T_A0007_v4.md#contract) if the image of any \(\psi\) satisfying (4) is hyperlinear.
For [A0008](../tasks/Yin_T_A0008_v2.md#contract), this proof alone gives no failure of stable finiteness on \(N\).
The obstruction to a Sylvester rank with specified values on all \(K_v\) is stronger in its normalization requirements than asking only whether each matrix ring is directly finite.

For each line \(f\) put \(w_f=\sum_{v\in f}r_v\).
At \(v\) the number \(c_v\) of incident lines killed by \(\psi\) counts the subgroups of order \(\ell\) in \(\ker(\psi|_{K_v})\).
Each contributes \(\ell-1\) distinct nonidentity elements.
Consequently
\[
 \frac{1}{|\psi(K_v)|}=\frac{1+(\ell-1)c_v}{\ell^2},\qquad
 \text{(4)}\quad\Longleftrightarrow\quad
 \sum_{f:\,\psi(L_f)=1} w_f < \frac{m\ell^2-\sum_vr_v}{\ell-1} .
 \tag{5}
\]
In particular the test need only count collapsed lines, without any condition on words between distant vertex groups.

### Factoring the map

By the [colimit argument of C643](Yin_C_A0643_v1.md#lifting-through-an-abelian-kernel), \(H^2(N,\mathbb Q)=0\), and the diagram gives a finite presentation.
Hence (7) of [C643](Yin_C_A0643_v1.md#a-kernel-in-the-upper-central-series) factors every homomorphism in part 2 through a group with \(D\).
The intermediate vertex images have orders at least those in the final image, so (4) in the final image would also hold in the intermediate group.
This would contradict (2).
This excludes [the central quotient in C467](Yin_C_A0467_v1.md#statement) and the [central quotients described in BJ26](../audits/literature/BJ26/Yin_U001.md#bj26-u001) as targets for this incidence construction.
For C467 the covering group is residually finite.
For the rational matrix covers in BJ26 this follows on each finitely generated subgroup by [Malcev's theorem](../audits/literature/Nic13/Yin_U001.md#nic13-u001).
Thus every finitely generated subgroup of each cover is residually finite.
Finite products of separating quotients yield sofic approximations by regular actions and [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) gives the needed determinant bounds.
This exclusion gives no determinant bound on the central quotients themselves.

### A common family of lines killed by approximable quotients

Use the incidence presentation of \(N\) and define
\[
 \mathcal L=\{f\in F:\text{every homomorphism }N\rightarrow E/M
       \text{ kills }L_f\text{ if } E\text{ is sofic and }M\triangleleft E
       \text{ is contained in the hypercenter}\}.
\]
Here \(F\) once again denotes the line set.
For every \(f\notin\mathcal L\) choose a homomorphism of the indicated kind on which \(L_f\) survives.
The product of these finitely many maps has target of the same kind.
Finite products of sofic groups are sofic by [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes), and a finite product of hypercentral elements belongs to the hypercenter of the product group.
For the latter claim embed each coordinate group as a direct factor and check by transfinite induction that its upper central terms embed in those of the product.
If all lines are in \(\mathcal L\), take the trivial target.
The product map kills precisely \(\mathcal L\).
As \(N\) is finitely presented with \(H^2(N,\mathbb Q)=0\), (7) of C643 and (5) imply
\[
 \sum_{f\in\mathcal L} w_f
      \ge\frac{m\ell^2-\sum_vr_v}{\ell-1},\qquad
 |\mathcal L|\ge\frac{m\ell^2-|V|}{q(\ell-1)}>0
 \tag{12}
\]
in the setting of JZ26, where \(|f|=q\) and \(r_v\le1\).
In particular every sofic quotient kills the same nonempty family of lines.
The [characteristic-two line sums](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) use \(W_v=x_vx_v^{\mathsf T}\), summing to \(-I_m=I_m\) off the deleted points and to zero along each retained line.
All these conclusions also hold for the [original Ope26a data in C464](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction).
The [Ope26a presentation](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) gives the same colimit of the finite groups, and (4) of C464 is precisely the strict incidence inequality needed for (12).
In that application the line length in the denominator of (12) is the order of the field of affine coordinates, independently of the size of a further coefficient field containing roots of unity.

The assertion that a specified line belongs to the kernel of every such map persists under subgroups, arbitrary products and marked limits of the targets.
For marked limits substitute representing words in the marks for the finitely many generators of \(N\).
The finite presentation ensures that all defining relations hold simultaneously at every sufficiently late stage.
The equation killing the line therefore holds at those stages and hence in the limit.
The same reasoning applies to ordinary algebraic ultraproducts with equality on a set in the ultrafilter.
It does not automatically apply to metric ultraproducts.
For any single quotient of any group satisfying \(D\) by a hypercentral subgroup, the strict inequality in (5) is impossible by (7) of C643.
Claiming the same fixed family in (12) simultaneously for all such covers would require more than the above product proof, since general product permanence for \(D\) is at issue in [A0008](../tasks/Yin_T_A0008_v2.md#contract).

### An exact condition on unrestricted unitary approximations

Give \(N\) one generator for each \(L_f\), with the finitely many relations expressing the multiplication tables of all \(K_v\) in these generators.
This is the colimit presentation since every nonidentity element of a vertex group belongs to an incident cyclic group.
Take a sequence of unitary tuples in dimensions \(d_j\) on which every defining relator tends to the identity in the normalized Hilbert–Schmidt norm.
Along a fixed free ultrafilter, write \(\mathcal C\) for the lines whose generator tends to the identity in that metric.
The induced map of \(N\) to the metric ultraproduct has hyperlinear image by the [metric characterization in A0007 v4](../tasks/Yin_T_A0007_v4.md#contract).
Explicitly, for a word of nontrivial image the ultralimit \(z\) of the normalized traces has \(\operatorname{Re} z<1\) by the squared distance to the identity.
On adding an identity block of the same size the trace becomes \((1+z)/2\) in the limit, of modulus strictly less than one.
For any finite list of nontrivial images a common tensor power therefore makes the limiting traces arbitrarily small.
For each fixed power, words representing the identity still have errors tending to zero along the ultrafilter by telescoping the products.
Choosing representatives for a finite set and its products and then one sufficiently good coordinate gives the finite tests for its image.
Consequently it is enough to find a tuple sequence with
\[
 \sum_{f\in\mathcal C}w_f<\frac{m\ell^2-\sum_v r_v}{\ell-1}.
 \tag{13}
\]
Conversely, any homomorphism into a hyperlinear group satisfying (4) supplies such tuples by restricting its regular microstates to the generating set.
Even distinct sequences can be used to keep different lines alive.
If each line in a finite set is detected by some homomorphism to a hyperlinear group, take the product of those maps.
Its image is hyperlinear by tensoring regular microstates of the finitely many factors on finite word sets.
The multiplicative error is bounded by the sum of the factor errors and nonidentity words have trace tending to zero from at least one factor.
Thus the exact obstruction for this particular incidence test is the weight of the lines killed in every hyperlinear quotient.
A strict inequality in (13) would suffice for the negative answer to A0007 without establishing hyperlinearity of the entire group \(N\).
Failure of this test would not settle A0007.

### Defects confined to the hypercenter

Suppose the tuple images of a presentation of \(N\) in \(U(d_j)\) have defects tending to the identity in normalized Hilbert–Schmidt norm.
Suppose that a common finite \(c\) works for all \(j\) and every relator, in the sense that all relator values at coordinate \(j\) belong to \(Z_c(E_j)\) for the group \(E_j\) generated by that tuple.
Then (13) fails.
Let \(E\) be the subgroup of \(\prod_j U(d_j)\) generated by the sequences corresponding to the generators.
It is residually finite since any nonidentity element survives in one finitely generated linear image and then in a finite quotient by [Malcev's theorem as stated by Nica, p. 1](../audits/literature/Nic13/Yin_U001.md#nic13-u001).
The normal subgroup \(M\) of \(E\) generated by the sequences of relators lies in \(Z_c(E)\), by the iterated commutator test in each coordinate.
Every element of \(M\) tends to the identity in normalized Hilbert–Schmidt norm since it is a fixed finite product of conjugates of relators and their inverses.
The map into the metric ultraproduct factors through \(N\rightarrow E/M\).
All lines of \(\mathcal L\) are therefore in \(\mathcal C\), ruling out (13).
The same proof works after passing to any subsequence on which the uniform bound holds and taking the ultralimit there.
For unbounded heights the argument with \(E/M\) does not give a common finite central term in \(E\).

A particularly rigid case is a family of tuple groups \(E_j\le U(d_j)\) with a uniform lower bound \(\delta>0\) on
\(\inf_{|\lambda|=1}\|u-\lambda I\|_2\) for nonscalar \(u\in E_j\).
All relators are then scalar at sufficiently late stages, so \(c=1\) works after dropping finitely many coordinates.
For the incidence presentation there is also a direct correction argument.
We use the line generators with power relations and all the local multiplication tables as above, including the resulting pairwise commutators.
Adding any fixed consequences of the defining relations preserves scalarity of their values eventually and convergence to the identity, by writing each consequence as a finite product of conjugates.
Multiply each generator by a scalar tending to one so that its \(\ell\)-th power is exactly one, possible because that power was scalar and tending to one.
The commutator of two generators in a vertex group is scalar and an \(\ell\)-th root of unity, by conjugating by the first generator \(\ell\) times.
It tends to one and is therefore eventually one.
The remaining local relations become products of commuting generators of exponent dividing \(\ell\).
Those products are scalar \(\ell\)-th roots of unity tending to one and hence also eventually one.
Thus in this case there are nearby exact unitary representations on the same spaces.
The obstruction is unchanged by perturbations tending to zero in normalized Hilbert–Schmidt norm on the fixed generating set, by telescoping each fixed word.

This gap holds uniformly for the normalizers of finite Weyl systems, including tensor products on arbitrarily many sites.
For precision let \(A\) be any finite abelian group, let \(\widehat A\) be its character group and let \(W_{a,\chi}\) on \(\ell^2(A)\) send \(\delta_x\) to \(\chi(x)\delta_{x+a}\).
These unitaries form an orthonormal basis for matrices in the normalized trace inner product by character orthogonality.
Multiplication adds the labels in \(A\times\widehat A\) up to scalars.
A normalizer \(u\) of their projective classes permutes this basis up to phases, by an automorphism of the label group.
The trace of conjugation by \(u\) on the space of matrices equals \(|\operatorname{Tr}u|^2\), as seen in a matrix unit basis.
For a nonidentity label automorphism the fixed labels form a proper subgroup of size at most \(|A|^2/2\), so \(|\operatorname{tr}u|^2\le1/2\) with normalized trace.
For the identity label action the phases form a character of the label group.
Unless the character is trivial they sum to zero, giving \(\operatorname{tr}u=0\).
If the character is trivial, \(u\) commutes with the whole matrix basis and is scalar.
Thus a nonscalar normalizer has squared distance from the scalar circle at least \(2-\sqrt2\).
This rules out a common Weyl or Clifford normalizer in each dimension for (13), without any denominator or field restriction.
It does not rule out different incompatible Weyl bases for different generators.

### Sources and limits

On 15 December 2026 UTC the search concerned hyperlinearity of the JZ26 incidence group, hyperbolic nonsofic groups, and the obstruction from positive-characteristic rank identities in unitary models.
Local comparison with C464 and the JZ26, BJ26, CF26 and Zen26 inspections, followed by the public ACME directory check and searches for hyperbolic hyperlinear groups, direct finiteness and the determinant conjecture, supplied no theorem settling (13).
The arXiv abstracts of [ST26 v1](https://arxiv.org/abs/2610.24836v1), [MD26 v1](https://arxiv.org/abs/2611.04599v1) and [Lee and Miasnikov](https://arxiv.org/abs/2612.02155) concern related torsion-free hyperbolic constructions.
These comparisons are not inputs to the proof.
We use the checked source hypotheses in [JZ26](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters), including the external existence statements at their recorded depth.
This proves no priority assertion and gives no conclusion about hyperlinearity of the initial group.

## Current assessment

[Selected decision](#decision-reviewed-common-lines)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:40 |
| status | open |
| reason | The line count uses the actual images of the finite groups. The argument and its use of the factorization of C643 await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–3, including the two input families, closure assertions and unitary tests. |
| argument | [Argument](#argument) | Projection comparison, exact collapsed weight, common family, unitary criterion, central defects and the normalizer calculation. |
| dependency | [C464](Yin_C_A0464_v1.md#statement) | Both projection corners and the first incidence example. |
| dependency | [JZ26](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | Proposition 3.1, Theorem 3.6, Proposition 4.1 and Lemma 4.8 for existence and the incidence hypotheses. |
| dependency | [C643](Yin_C_A0643_v1.md#statement) | Colimit vanishing and (7) for a finitely presented source, pending review. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Products of sofic groups and their determinant bound. |
| dependency | [C467](Yin_C_A0467_v1.md#statement) | Residually finite covering group of the indicated example. |
| dependency | [BJ26](../audits/literature/BJ26/Yin_U001.md#bj26-u001) | Matrix covers of the specified central quotients. |
| dependency | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | Colimit presentation in the earlier characteristic-two example. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Malcev's theorem applied to finitely generated linear images. |

### Decision reviewed-common-lines

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:01 |
| status | proved |
| reason | The line count is exact in every image. Factorization through a group satisfying the determinant bound and a finite product over the detected lines give the common obstruction for sofic covers. Regularization of the unitary tests preserves each surviving line. Arbitrary hyperlinear images are undecided. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–3, including the two input families, closure assertions and unitary tests. |
| argument | [Argument](#argument) | Projection comparison, exact collapsed weight, common family, unitary criterion, central defects and the normalizer calculation. |
| dependency | [C464](Yin_C_A0464_v1.md#statement) | Both projection corners and the first incidence example. |
| dependency | [JZ26](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | Proposition 3.1, Theorem 3.6, Proposition 4.1 and Lemma 4.8 for existence and the incidence hypotheses. |
| dependency | [C643](Yin_C_A0643_v1.md#statement) | Colimit vanishing and (7) for a finitely presented source. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Products of sofic groups and their determinant bound. |
| dependency | [C467](Yin_C_A0467_v1.md#statement) | Residually finite covering group of the indicated example. |
| dependency | [BJ26](../audits/literature/BJ26/Yin_U001.md#the-two-covers) | Sections 1 and 3 and Remark 2.3 on pp. 2, 6–7 for rational linearity and the central integer kernels. |
| dependency | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | Colimit presentation in the earlier characteristic-two example. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Malcev's theorem applied to finitely generated linear images. |
| support | [Prasad, equation (5.1), Proposition 6.1 and Theorem 6.2](../literature/pdf/Pra09--arxiv-v1.pdf#page=5) | Prior trace formula for the Weyl basis argument. Its trace is the ordinary trace, with squared absolute value divided by \(\lvert A\rvert^2\) for the normalized convention. |
| review | [R595](../audits/reviews/Yin_R_A0595_v1.md#finding) | Independent review of all three parts, the two sets of finite data, the corrected source description of the covers, and the projective comparison. |
