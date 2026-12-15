---
author: Yin
---

# Weighted image sizes on finite covers and rational evaluation through successive free quotients

On 15 December 2026 UTC I tested whether the [double cover estimate of C681](Yin_C_A0681_v1.md#a-double-cover) required either two sheets or a central kernel.
The field comparison in [Bergeron, Linnell, Lück and Sauer, Lemma 4.1 and proof](../literature/pdf/BLLS14--arxiv-v3.pdf#page=9) gives the familiar inequality at the first precision.
Here higher precisions can be compared by counting the columns lost at the first one.
I use the result to handle a whole family of automorphisms of a group at one prime.
The resulting comparison for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question) requires no real determinant hypothesis on the groups after adjoining the automorphisms.

## Statement

Fix a prime \(p\).
For an integral rectangular matrix \(M\) put \(u_a(M)=\log_p|\operatorname{im}(M\bmod p^a)|\), using column vectors, and \(u_0(M)=0\).
Use the weights
\[
        \lambda=1/(4p),\qquad
        R_h(M)=\sum_{a=1}^h\lambda^{a-1}u_a(M)\quad(h\ge1).
\]
For a surjection of finite groups \(\pi:H\to B\) with kernel of \(p\)-power order, and any rectangular \(D\) over \(\mathbb Z H\),
\[
                 \frac{R_h(D_H)}{|H|}\ge
                 \frac{R_h((\pi D)_B)}{|B|}.                         \tag{1}
\]
The subscripts mean the integral matrices of left convolution.
This includes the case of arbitrary integral matrix blocks on the entries by expanding the blocks before the comparison.

Here is a local hypothesis on a countable discrete group \(\Gamma\) and a countable family \(\mathcal A\) of automorphisms.
For every finite subset \(T\subseteq\Gamma\) containing \(1\) and finite \(\mathcal A_0\subseteq\mathcal A\), require the following data.

* There is a surjection \(\pi:H\to B\) as in (1), and an injective map \(\eta:T\to H\) preserving the identity and all products for which the inputs and output belong to \(T\).
* For each \(\alpha\in\mathcal A_0\) there is an automorphism \(\beta_\alpha\) of \(B\) such that
  \[
                   \pi\eta(\alpha x)=\beta_\alpha\pi\eta(x)
                        \qquad(x,\alpha x\in T).                    \tag{2}
  \]

In particular there is no equivariance requirement on the local embedding before projecting by \(\pi\).
The finite quotient maps and the automorphisms of \(B\) may vary with the two finite tests.

Under this hypothesis there is an \(\mathcal A\)-invariant family of faithful adjoint-invariant Sylvester matrix ranks \(r_a\) on \((\mathbb Z/p^a)\Gamma\) at all \(a\ge1\).
It satisfies
\[
      b r_b(p^{b-a}X)=a r_a(X)\quad(b\ge a),\qquad
      r_a(X)\uparrow\operatorname{rk}_\Gamma(X),                     \tag{3}
\]
on integral group-ring matrices, using reductions for the ranks on the left.
As usual \(\operatorname{rk}\) means trace of the range projection in the left regular representation, with canonical trace summed on matrix diagonals.
The increments \(a r_a-(a-1)r_{a-1}\), with zero term at zero, also increase to that regular rank.
One can replace \(\Gamma\) here by \(\Gamma\times J\) for any countable sofic group \(J\), extending the automorphisms trivially on \(J\).

Let \(G\) be any countable group with normal subgroup \(\Gamma\), with (2) and the other local requirements for the family of conjugations by \(G\) on \(\Gamma\).
Assume a finite series
\[
       \Gamma=G_0\le G_1\le\cdots\le G_l=G,
       \qquad G_i\triangleleft G,\qquad
                 G_i/G_{i-1}\text{ free for }1\le i\le l .         \tag{4}
\]
Then each \(G^r\times J\), \(r\ge1\), has a faithful family with (3), convergence of increments and adjoint invariance, and
\[
             \mathrm{EF}_p(G^r\times J)\quad\text{holds},\qquad
             \mathbb F_p[G^r\times J]\text{ is stably finite}.       \tag{5}
\]
The evaluation in (5) is precisely the completed and affiliated test of A0008, including analytic invertibility of its pivots.

The hypothesis on \(\Gamma\) is automatic, regardless of the conjugations, if every finite \(T\) has such a local embedding into a finite \(p\)-group.
A different application uses the kernel of [C467](Yin_C_A0467_v1.md#the-group) at two, or its version at any prime with evaluation \(t\mapsto p\) described below.
For each of those groups the family can be taken invariant under **every** action on the three coordinates arising from \(\operatorname{GL}_3(\mathbb Z[t,t^{-1}])\) preserving the specified subgroup of central relations.
Thus (5) applies to any such action of a free group, including the dyadic example.
Only the specified prime is used.

## Argument

### A cover with one cyclic group of order p

First suppose a matrix is given over the ring \(\mathbb Z[C_p]\).
Use \(M\) for its ordinary integral matrix of left multiplication in the regular basis and \(U\) for the matrix obtained by applying augmentation.
We prove
\[
                             R_h(M)\ge p R_h(U)                       \tag{6}
\]
by induction on \(h\), with \(R_0=0\).
Work over \(A=(\mathbb Z/p^h)C_p\) during this step, since all the terms use at most that precision.
The kernel of augmentation followed by reduction modulo \(p\) is nilpotent.
Indeed modulo \(p\) its image is generated by \(g-1\) with \((g-1)^p=0\) for a generator \(g\), and \(p^h=0\) in \(A\).
Every element mapping to a nonzero scalar is a unit by lifting a scalar inverse and using the finite geometric sum.
These facts also show that all the following row and column eliminations are valid in the regular representation and after augmentation at every lower precision.

Whenever an entry maps to a nonzero scalar, pivot it to one and clear its row and column.
Each identity coordinate contributes exactly \(p\) times the corresponding augmented contribution at all levels.
It therefore suffices to treat the remaining matrix \(D\) over \(A\) whose augmentation vanishes modulo \(p\).
Use \(M,U\) now for this remaining pair and put \(e=u_1(M)\).

The reduction of \(D\) over \(\mathbb F_p C_p\) factors through \(e\) free coordinates with left factor of augmentation zero.
Indeed the image of its regular matrix has dimension \(e\) over \(\mathbb F_p\).
Take a vector space basis of that image made of columns, hence of translates of the original group-algebra columns.
Every such column has zero augmentation, and each original column is already an \(\mathbb F_p\)-linear combination of the selected columns.
Writing these combinations over the group algebra gives the asserted factorization.
Lift both factors to \(A\), keeping the augmentation of the left factor exactly zero by adjusting the identity coefficient in each entry.
Write
\[
                               D=L+pD'
\]
with \(L\) the product of those lifts.
Here \(D'\) is any choice of division of the difference by \(p\).
For the corresponding regular matrices use \(L_*,M'\), and for the augmentation of \(D'\) use \(U'\).
In particular \(U=pU'\).
When \(h=1\) one may take \(D'=0\).

For \(2\le a\le h\),
\[
          u_a(M)\ge u_{a-1}(M')-ap e,\qquad u_a(U)=u_{a-1}(U').
\]
Indeed \(L_*\) factors through \(pe\) ordinary columns, so its image has size at most \(p^{ape}\) at precision \(a\).
The image of a sum lies in the sum of the two images, and multiplying by \(p\) shifts the precision by one.
At precision one the difference \(u_1(M)-p u_1(U)\) equals \(e\).
Consequently
\[
 R_h(M)-pR_h(U)\ge
     e\left(1-p\sum_{a=2}^h a\lambda^{a-1}\right)
                 +\lambda\big(R_{h-1}(M')-pR_{h-1}(U')\big).
\]
The coefficient of \(e\) is positive since
\(p((1-\lambda)^{-2}-1)\le 1/(2(1-\lambda)^2)<1\).
The induction proves (6).
This compares a positive triangular combination of the sizes at different precisions.
It does not prove monotonicity of the top image size by itself.

For (1), choose a chain
\[
          1=P_0\triangleleft P_1\triangleleft\cdots\triangleleft P_s
                             =\ker\pi
\]
with successive orders of the quotients equal to \(p\).
Such a chain exists by induction, taking a central subgroup of order \(p\) by the class equation and taking preimages from the quotient.
On the left \(H\)-set \(H/P_i\) the group \(P_{i+1}/P_i\) acts freely on the right, with orbit set \(H/P_{i+1}\).
The right action commutes with the left action of \(H\).
Choosing representatives of the orbits writes every entry of the convolution matrix on this set as blocks acting by left multiplication over the order \(p\) group.
Augmentation gives exactly the matrix on the next set, since each translation carries a chosen representative to a representative times one group element.
Apply (6) and divide by the cardinality of the set at each step.
This proves (1), without requiring the \(P_i\) to be normal in \(H\).

### Joining finitely many local embeddings

Fix a countable sofic group \(J\), allowing the trivial group.
By the [permutation approximation criterion](../audits/literature/BS15/Yin_U001.md#bs15-u001), take maps \(\theta_n\) into permutations of \(N_n\) points fixing the group identity, with the fraction of failures of every fixed multiplication tending to zero and the fixed point fraction of every nonidentity element tending to zero.
Use the permutation matrices of those maps.
For the product of \(\Gamma\) and \(J\), use the regular matrices of finite group models for \(\Gamma\) tensored with \(\theta_n\) on the other factor.

Here are the local data to be used at one step.
Fix a finite set \(S\) of automorphisms in \(\mathcal A\), a finite list of integral matrices \(D\) over \(\Gamma\times J\) and precisions \(h\), a finite subset of \(\Gamma\) on which a local embedding is wanted, and an integer \(m\ge1\).
Let \(W_i\) be the set of words of length at most \(i\) in the letters of \(S\) and their inverses, and use \(\alpha_w\) for the corresponding composition.
Write compositions in the order \(\alpha_{w s}=\alpha_w\alpha_s\).
Use formal words with cancellation, so no relation among the automorphisms needs to hold on the finite quotient.
Take a finite set \(T_0\) containing the identity, the requested subset, all \(\Gamma\)-labels in the matrices and their images by elements of \(S\).
Apply (2) to \(S\) and
\[
                        T=\bigcup_{w\in W_{m+1}}\alpha_w T_0 .
\]
Then \(\pi\eta(\alpha_w x)=\beta_w\pi\eta(x)\) for \(x\in T_0,\ w\in W_{m+1}\) by following all suffixes of the word and using inverse maps in (2) when necessary.

For nonempty \(E\subseteq W_{m+1}\), form the tuple of labels
\[
                         \eta_E(x)=(\eta(\alpha_w x))_{w\in E}
                           \qquad(x\in T_0)
\]
in \(H^E\).
It is a local embedding on \(T_0\).
Use the finite subgroup \(H_E\) generated by these tuples for the regular representation.
For \(\varnothing\ne E'\subseteq E\) deletion of coordinates gives a surjection \(H_E\to H_{E'}\).
Its kernel is a \(p\)-group.
Indeed for every product of tuple generators and inverses the projections of the coordinates by \(\pi\) are images of one element of \(B\) by the automorphisms \(\beta_w\).
Triviality in a single coordinate forces that element to be the identity.
Thus the kernel lies in a product of copies of \(\ker\pi\).

For every listed \(D,h\) let \(F_{D,h}(E)\) be \(R_h\) of the matrix evaluated by \(\eta_E\) and the given \(\theta_n\), divided by \(|H_E|N_n\).
For this comparison the permutations need not approximate anything.
They are just the same finite integral blocks at each \(E\).
By (1) these functions increase under inclusion of \(E\).
If \(D\) has \(l\) columns, they lie between zero and \(l\sum_{a=1}^h a\lambda^{a-1}\), uniformly in \(m,n\) and the finite groups.
When using regular matrices one may compute in any subgroup containing the particular labels involved.
The left action decomposes over its right cosets, and the normalization cancels the multiplicity.

For \(1\le i\le m\), the value on the transformed matrix \(\alpha_s D\) in the model \(W_i\) equals \(F_{D,h}(W_i s)\).
Indeed the tuple on the transformed labels equals the tuple on the original labels reindexed by \(w\mapsto w s\).
One uses the preceding subgroup observation if the ambient generated subgroups differ.
Since
\[
                   W_{i-1}\subseteq W_i s\subseteq W_{i+1},
\]
the absolute change is at most \(F_{D,h}(W_{i+1})-F_{D,h}(W_{i-1})\).
The average over \(1\le i\le m\) is bounded by twice the uniform upper bound divided by \(m\).
Summing over finitely many tests and generators and choosing \(m\) sufficiently large gives an \(i\) with all differences as small as prescribed.
This selection uses an increasing family of finite groups at the current step, with no amenability or residual finiteness required of the acting group.

### Passing to ranks

At step \(n\), exhaust the countable sets of labels, automorphisms, matrices and heights by increasing finite lists, using the given \(\theta_n\).
Make the errors just obtained less than \(1/n\).
Extend the local assignments arbitrarily to the rest of \(\Gamma\).
Pass to a common subsequence along which all the normalized \(R_h\) converge.
The limits are invariant under \(\mathcal A\), and so are the limits of the individual normalized \(u_a\) by subtraction of consecutive sums with nonzero coefficient at each new precision.
Divide the latter by \(a\) to define \(r_a\).

These are adjoint-invariant Sylvester ranks.
For each fixed product, multiplication agrees off a fraction tending to zero of the model columns.
To see this, the group equalities on the \(\Gamma\)-labels are eventually exact and only finitely many products on \(J\) occur.
The same reasoning applies to transposes and inverses.
A matrix supported on \(k\) individual columns has \(u_a\le ak\), so the changes are negligible after normalization, by the image sum bound used in (6).
Block sums, the triangular bound, the product bounds, and the two normalizations now follow by the finite image-size argument of [C681](Yin_C_A0681_v1.md#ranks-on-the-kernel).
Transpose preserves each image size by integer diagonalization.

For any fixed nonzero group-ring element modulo \(p^a\) with \(t\) nonzero terms, all but a proportion tending to zero of the columns have those \(t\) entries in distinct positions.
For terms with the same \(\Gamma\)-label this follows by testing the fixed point fraction and multiplication for the difference of the two \(J\)-labels.
Each row meets at most \(t\) columns.
The [disjoint column argument](Yin_C_A0681_v1.md#ranks-on-the-kernel) gives limiting rank at least \(1/(at^2)\).
This proves faithfulness.

For an integral matrix the singular measures converge weakly on a common compact interval to its regular singular measure.
The norm bound is the sum of absolute coefficients, and convergence on powers of the Gram matrix follows from the tested multiplications, inverses and traces.
Apply the diagonalization and product of minors in [C681 (6)](Yin_C_A0681_v1.md#ranks-on-the-kernel) with \(p\) replacing two.
A nonzero diagonal entry \(d\) contributes \((a-v_p(d))_+\) to \(u_a\).
This gives compatibility and increasing increments bounded at a finite stage by the normalized real rank.
The sum of their deficits from that real rank, multiplied by \(\log p\), is at most the normalized real logarithm with zero omitted.
Thus [C641 (a)](Yin_C_A0641_v1.md#singular-limits) gives convergence of real ranks and an upper bound on the limit superior of these logarithms by the corresponding group logarithm.
Every finite subsum passes to the limit.
The nonnegative deficits therefore have finite sum in the limit, giving the asserted convergence of increments and their averages in (3).

### Successive free quotients

The local hypothesis passes to any finite power of the kernel for the coordinate actions by taking products of the finite groups, maps and automorphisms, testing the finite set of all required entries.
Take the initial ranks on \(\Gamma^r\times J\).
Use the series from (4) in each of the \(r\) copies, enlarging one coordinate by one step at a time.
Every group encountered is normal in \(G^r\times J\), and the quotient at each enlargement is free.
The initial ranks are invariant under all the ambient conjugations, since inner automorphisms in the \(J\) coordinate preserve rank by invertible matrix operations.

Each new extension by a free group splits by lifting the free generators.
Use [C679](Yin_C_A0679_v1.md#statement) at every precision, with the new action by those lifts.
The extended ranks are invariant under all conjugations from the ambient group.
Indeed conjugation bijects the set of extensions of the current rank with itself by the induction hypothesis and normality of both groups.
It must preserve the greatest element.
This argument allows changes of lifts and of the free basis.
C679 gives faithfulness, (3), adjoint invariance and convergence of increments at every step.
Finally the [bordered comparison of C681](Yin_C_A0681_v1.md#evaluation-at-two) uses only these rank properties and inversion at every precision by a geometric series starting at the prime.
It works identically with \(p\) replacing two, proving (5).

### Coordinate actions and the case of local embeddings in finite p-groups

When \(\Gamma\) has local embeddings into finite \(p\)-groups one can take \(B=1\), so any action is permitted.
For a different family use \(R=\mathbb Z[t,t^{-1}]\) and the ring \(S_R\), group \(E_R\) and central map \(z_R\) of [C467](Yin_C_A0467_v1.md#the-group).
Let \(\epsilon_p:R\to\mathbb Z[1/p]\) be evaluation at \(p\), used also on columns, and put
\[
        L_p=\{x\in R^3:\epsilon_p(x)\in\mathbb Z e_1\},\qquad
                   \Gamma_p=E_R/z_R(L_p).
\]
Here \(e_1\) is the first coordinate vector.
All \(M\in\operatorname{GL}_3(R)\) with \(M L_p=L_p\) induce automorphisms by their actions on the \(X,Z\) coordinates.
We verify (2) for the full countable family.

For large integers \(n\), reduce the coefficient ring to
\[
                  A_n=(\mathbb Z/p^n)[t]/(t^{6n+1}-1)
\]
and take the additive map \(\beta:A_n\to\mathbb Z/p^n\) sending \(t^j\) to \(p^{n+j}\) for \(-n\le j<0\), and the other powers in the cyclic basis to zero.
Set \(b_n=\lfloor n/2\rfloor\) and
\[
          V_n=\bigcap_{|l|\le b_n}\ker\big(x\mapsto\beta(t^l x)\big),
              \qquad W_n=\ker\beta\oplus V_n\oplus V_n .
\]
Use the finite groups
\[
               H=E_{A_n}/z_{A_n}(W_n),\qquad
               B=E_{A_n}/z_{A_n}(A_n^3).
\]
The natural map has abelian kernel of \(p\)-power order.
Choose lifts to \(E_R\) of the tested elements, with the identity lifting to itself.
Reduce them and project to \(H\).
This gives a local embedding on every fixed finite test for large \(n\).

Indeed if a fixed matrix in \(E_R\) does not belong to \(z_R(R^3)\), some coefficient equality for this membership fails, which is still so for large \(n\) by bounded support and growing modulus.
For a fixed \(x\in R\) and all \(|l|\le b_n\), the exponents in \(t^l x\) lie in \([-n,n]\) for large \(n\).
Then \(\beta\) on the reduction of \(t^l x\) gives \(p^n\epsilon_p(t^l x)\bmod p^n\).
For \(l=0\) the vanishing criterion is integrality of \(\epsilon_p(x)\).
Requiring vanishing at every such \(l\) gives eventually \(\epsilon_p(x)=0\), using \(l=-b_n\) for any fixed nonzero value.
Thus membership of a fixed central element in the finite kernel agrees eventually with membership in \(z_R(L_p)\).
Apply this to the finitely many differences of lifts and multiplication errors, as in [C681](Yin_C_A0681_v1.md#a-family-of-central-quotients).

Every coordinate matrix \(M\) reduces to an invertible matrix over \(A_n\).
It acts on \(E_{A_n}\) preserving the entire central subgroup \(z_{A_n}(A_n^3)\) and thus acts on \(B\).
The action sends any chosen lift to another lift of the required transformed element before reduction.
The two lifts differ by an element of \(z_R(L_p)\), whose reduction is trivial in \(B\).
This is (2).
No preservation of \(W_n\) by \(M\) was used.

For comparison, the proof of [C681](Yin_C_A0681_v1.md#one-choice-for-all-levels) selects a single width of a central quotient and also treats the negative summand at the involution.
Here one can use an arbitrary finite collection of coordinate actions, and the argument proves the statement on the full ring without an assertion for every central summand.
The first-precision comparison in (6) also follows from [Bergeron, Linnell, Lück and Sauer, arXiv v3, Lemma 4.1](../literature/pdf/BLLS14--arxiv-v3.pdf#page=9) by the image calculation on p. 10.
The use of weighted image sizes at higher precisions is separate from the [augmentation filtration comparison in C660](Yin_C_A0660_v1.md#filtered-regular-matrices), which is over a field.
A search on 15 December 2026 UTC covered rank and homology approximation in towers of covers of prime power degree and stable finiteness for extensions by sofic groups.
No assertion of priority is needed.
The argument controls the rank limit after the free extensions without estimating the sum of the deficits there.

## Current assessment

[Selected decision](#decision-reviewed-weighted-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:39 |
| status | open |
| reason | The proposed weights allow comparison through arbitrary finite coverings with kernel a group of prime power order. The action after the quotient, the limit with a sofic factor and all successive free extensions require assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All precisions on covers with normal kernel of prime power order, simultaneous invariant ranks under (2), successive free quotients, finite powers, the sofic factor, the specified prime and the coordinate examples. |
| argument | [Argument](#argument) | Loss on the remaining columns, the tower of sets, products of local models, convergence, iteration and the whole coordinate action. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion for soficity. |
| dependency | [C681](Yin_C_A0681_v1.md#ranks-on-the-kernel) | Integral image bounds, real ranks and singular limits, and the bordered comparison at one prime. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Real ranks and the upper bound for logarithmic integrals under weak convergence and a uniform lower bound. |
| dependency | [C679](Yin_C_A0679_v1.md#statement) | Greatest rank extension with faithfulness, regular limit, adjoints and coherence at all heights. |
| dependency | [C467](Yin_C_A0467_v1.md#the-group) | The ring, elementary group, central embedding and coordinate action. |
| support | [Bergeron, Linnell, Lück and Sauer](../literature/pdf/BLLS14--arxiv-v3.pdf#page=9) | Lemma 4.1 and the proof on p. 10 for the field case. |
| support | [C660](Yin_C_A0660_v1.md#filtered-regular-matrices) | Comparison with filtered ranks of finite groups over a field of the given characteristic. |

### Decision reviewed-weighted-covers

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:55 |
| status | proved |
| reason | I accept the comparison on arbitrary covers of the specified type, the joint selection for all finite tests, the free quotient iteration and the coordinate applications. The independent proof check includes arbitrary finite powers and a countable sofic factor. The conclusions are at the specified prime and leave the real determinant bound after extension open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All precisions on covers with normal kernel of prime power order, simultaneous invariant ranks under (2), successive free quotients, finite powers, the sofic factor, the specified prime and the coordinate examples. |
| argument | [Argument](#argument) | Loss on the remaining columns, the tower of sets, products of local models, convergence, iteration and the whole coordinate action. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion for soficity. |
| dependency | [C681](Yin_C_A0681_v1.md#ranks-on-the-kernel) | Integral image bounds, real ranks and singular limits, and the bordered comparison at one prime. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Real ranks and the upper bound for logarithmic integrals under weak convergence and a uniform lower bound. |
| dependency | [C679](Yin_C_A0679_v1.md#statement) | Greatest rank extension with faithfulness, regular limit, adjoints and coherence at all heights. |
| dependency | [C467](Yin_C_A0467_v1.md#the-group) | The ring, elementary group, central embedding and coordinate action. |
| support | [Bergeron, Linnell, Lück and Sauer](../literature/pdf/BLLS14--arxiv-v3.pdf#page=9) | Lemma 4.1 and the proof on p. 10 for the field case. |
| support | [C660](Yin_C_A0660_v1.md#filtered-regular-matrices) | Comparison with filtered ranks of finite groups over a field of the given characteristic. |
| review | [R636](../audits/reviews/Yin_R_A0636_v1.md#finding) | Full inspection, including the first field comparison, the lower precisions, the normal series and the contribution of the sofic factor. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=119) | II.5.2–4 for the center of the finite group of prime power order and the subgroup used to start the chain. |
