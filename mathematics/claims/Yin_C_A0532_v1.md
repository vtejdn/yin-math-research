---
author: Yin
---

# Rational corners for actions mixing finitely many sites of a direct sum of finite groups

This project deduction was developed for Yin by the delegated researcher on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
In [C529](Yin_C_A0529_v1.md#statement) the acting group permutes sites without changing the entries.
Here we allow isomorphisms between finite site groups, and each acting element may also mix finitely many sites.
The isomorphisms may affect infinitely many entries.
We construct the required rational projections using binary words with trivial stabilizer and correct the action on the mixed sites by a finite sum of partial isometries.
There are finitely generated examples outside the [permutation cocycle condition of C531](Yin_C_A0531_v1.md#statement).

## Statement

Take countable groups and a countable set \(I\) with finite groups \(H_i\) and inclusions \(\iota_i:H_i\to B=\bigoplus_{i\in I}H_i\).
Let \(\Gamma\) act on \(B\) by two actions \(P,A\).
For \(P\) we require a permutation action on \(I\) and isomorphisms \(\pi_{\gamma,i}:H_i\to H_{\gamma i}\) such that
\[
             P_\gamma\iota_i=\iota_{\gamma i}\pi_{\gamma,i}.
\]
Assume that for every \(\gamma\in\Gamma\),
\[
             A_\gamma\iota_i=P_\gamma\iota_i
                     \quad\text{for all but finitely many }i .       \tag{1}
\]
For linear actions on a vector space with one-dimensional sites and \(P\) permuting a basis, (1) requires only finitely many changed columns at each \(\gamma\).
Finite rank of the difference alone need not imply (1).

Use left convolution, the group trace summed on matrix diagonals, and the [rational division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}\) inside the affiliated operators.
For a group \(G\) consider the following data with trace \(t>0\).
There is a surjection \(\rho:J\to G\) from a torsion-free group, a projection \(e\in D_{\mathbb Q}(\ker\rho)\) of trace \(t\), and a representation by unitaries \(U_g\) of \(e\mathcal N(J)e\) with
\[
                 U_1=e,\qquad U_g j^{-1}\in D_{\mathbb Q}(\ker\rho)
                                    \quad(\rho(j)=g).               \tag{2}
\]

Assume failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).

1. If \(\Gamma\) has data (2) with trace \(s\), then \(G=B\rtimes_A\Gamma\) has data (2) with trace \(s/4\).
   In particular one can take \(s=1\) for any torsion-free \(\Gamma\).
2. Allow arbitrary \(\Gamma\) and a cocycle \(c:\Gamma\to B\), so \(c(\gamma\delta)=c(\gamma)A_\gamma c(\delta)\).
   Denote its image in \(B_{\rm ab}=B/[B,B]\) by \(\bar c\), and the induced action there by \(\bar A\).
   Suppose that for each element \(\gamma\) of prime order there is no \(a\in B_{\rm ab}\) with
   \[
                         \bar c(\gamma)=a-\bar A_\gamma a .          \tag{3}
   \]
   Then \(G=\Gamma\) has data (2) with trace \(1/4\).
3. In both cases the representation has the regular trace multiplied by \(t\), also on subgroups.
   The [determinant, scalar and fixed-formula conclusions of C529](Yin_C_A0529_v1.md#statement) apply under their respective hypotheses with this trace factor.
   For every field \(k\subseteq\mathbb C\), all eigenvalues of square rational expressions over \(kG\), including unbounded outputs with nonzero affiliated kernel after subtracting the eigenvalue, are algebraic over \(kF_{\rm tf}\) with \(F_{\rm tf}\) as in [C497, (1)](Yin_C_A0497_v1.md#statement).
   In particular a transcendental eigenvalue over algebraic coefficients forces a finitely generated torsion-free example of an injective positive integral Gram matrix of determinant zero.

For part 1 with torsion-free \(\Gamma\), mark the group by a fixed number of elements \((b,\gamma)\).
For part 2 mark by a fixed number of elements \(\gamma\).
For each marked element choose a finite set \(Z\) containing the exceptional sites in (1) with \(A_\gamma B_Z=B_{\gamma Z}\), where \(B_Z=\bigoplus_{i\in Z}H_i\).
The fixed-formula conclusions apply if we bound the size of \(Z\), the support size of \(b\) or \(c(\gamma)\), and the orders of the site groups in \(Z\) and on those supports.
These are uniform bounds across the family.
Thus under individual integral determinant class on torsion-free groups, each fixed integral word matrix has a uniform lower bound for its omitted-zero logarithmic determinant, and ranks of each fixed complex word matrix converge along convergent markings.

Unconditionally, the finitely generated group in [the example below](#an-action-transitive-on-nonzero-vectors) satisfies the group hypotheses in part 1 with torsion-free \(\Gamma\) and admits no detecting permutation cocycle as in C531.
Neither the failure hypothesis nor the existence of a divergent determinant is concluded here.

## Argument

### Digits equivariant under all permutations

Use the [independent bits and common projection of C529](Yin_C_A0529_v1.md#a-common-corner-and-first-returns).
Thus each position carries a copy of the torsion-free group there with its fixed rational projection of trace \(1/2\), and \(q\) prescribes the bits \(10\) on two reserved positions.
For each site choose a line of blocks indexed by \(\mathbb Z\), with the first two positions of the block at zero the reserved pair.
All remaining positions are separate.
We describe the additional group letters acting on these bits below.

Fix a site and put \(H=H_i\), \(D=\operatorname{Sym}(H)\), \(m=|D|\), \(r=2m\), \(N=mr\).
Each block has \(N\) positions indexed by \(D\times\{1,\ldots,r\}\).
The group \(D\) acts by left translation on the first factor.
Let \(E\) be the event that the block word has trivial stabilizer.
The words in \(E\) admit an equivariant map to \(H\), by choosing the label of one member of each free orbit.
Write \(b_a\) for the part of \(E\) with label \(a\in H\).
All have equal trace.

On words with exactly \(k\) ones, \(1\le k<N\), the proportion belonging to \(E\) is at least \(1/2\).
Indeed an element of order \(d>1\) permutes the positions in \(N/d\) cycles of size \(d\).
It fixes no such words unless \(d\) divides \(k\), and otherwise fixes a proportion
\[
       \binom{N/d}{k/d}\bigg/\binom Nk
          \le \binom{N/d}{k/d}^{\,1-d}\le d/N\le 1/r .
\]
For the first inequality partition the positions into \(d\) equal parts and count the words with \(k/d\) ones in each part.
The second uses \(0<k/d<N/d\).
The union bound over the nonidentity elements gives the assertion.
The proportion prescribing \(10\) at the reserved pair is \(k(N-k)/(N(N-1))\le1/2\).
Hence at the zero block there is an injection from the words in \(q\) to those in \(E\) preserving the number of ones.

For each word \(\omega\) in \(q\) take a letter \(s_\omega\) permuting the zero block positions to carry \(\omega\) to its chosen image, fixing all other positions.
With \(p_\omega\) the word projection, let \(Y=\sum_\omega s_\omega p_\omega\).
The initial and final projections of the summands are separately orthogonal, so \(Y^*Y=q\), \(YY^*\le E\) at zero.
Take a shift \(S\) of the line, with \(S^{-j}E S^j=E_j\) reading block \(j\), and let
\[
             V=E S(1-(1-E)S)^{-1} E,\qquad
             Q_{i,a}=Y^*V^*b_a VY .                                \tag{4}
\]
The inverse and return expansion are justified by [C529, (4)–(5)](Yin_C_A0529_v1.md#a-common-corner-and-first-returns).
That argument for the return uses only the infinite order of \(S\), identical independent block events of positive probability and the partition of \(E\).
Before compression, \(V^*b_a V\) is \(E\) times the indicator that the next strictly positive block in \(E\) has label \(a\).
The letters of \(Y\) fix those positive blocks.
Consequently
\[
           Q_{i,a}=q\sum_{n\ge1}
                     \left(\prod_{0<j<n}(1-E_j)\right)S^{-n} b_a S^n .
                                                                         \tag{5}
\]
In each line these projections partition \(q\).
They have uniform labels independent between sites under the normalized trace on \(q\).
Formula (5) depends only on the reserved pair and the positive blocks.
It is equivariant under the full permutation group of the labels acting on all positive blocks, regardless of the choice of injection at zero.

### Group letters for the two actions

Use identical block models and label maps for groups of the same order, after fixing bijections of their underlying sets with one model set.
Thus \(\pi_{\gamma,i}\) gives a permutation of this model set.
Act on the bits by sending site \(i\) to \(\gamma i\) and on each positive block by the left translation belonging to that permutation.
At zero and on the negative blocks use the chosen identifications only, keeping the reserved pair fixed.
The composition rule for the \(\pi_{\gamma,i}\) gives an action of \(\Gamma\).
It carries \(Q_{i,a}\) to \(Q_{\gamma i,\pi_{\gamma,i}a}\) by (5).

For \(v\in B\), \(i\in I\) and \(1\ne a\in H_i\) take a generator \(t_{v,i,a}\).
Impose only commutations of generators at distinct sites whose first labels commute in \(B\).
Let \(L\) be the group so presented.
It is torsion-free as a graph product of infinite cyclic groups.
Indeed the [vertex-removal argument of C531](Yin_C_A0531_v1.md#group-constructions) applies to any graph of torsion-free groups, since a finite-order element in the resulting amalgam is conjugate into one of the two factors, which are torsion-free by induction.
The other generators retract to the identity when restricting to a finite induced graph containing a given word.

The generator \(t_{v,i,a}\) acts on the positive blocks at \(i\) by the permutation of \(H_i\) given by left multiplication by \(a\).
It fixes all other positions.
These actions respect the defining commutations by disjointness.
There is an action of \(\Gamma\) on \(L\) by
\[
             \alpha_\gamma(t_{v,i,a})
                  =t_{A_\gamma v,\gamma i,\pi_{\gamma,i}a} .
\]
This respects the relations and is compatible with the action on the bits, since conjugation by an isomorphism sends left multiplication to left multiplication by the image.

For the shifts and the letters \(s_\omega\) take an auxiliary free group \(F\) on symbols indexed by all the required bit permutations and their conjugates under \(\Gamma\).
It acts by those permutations and admits the compatible action on its generators.
Let
\[
             K=(\bigoplus_{\rm positions} P_*)\rtimes(L*F),
\]
where \(P_*\) is the torsion-free bit group used in (4).
The actions on the positions permute its copies.
This is torsion-free by the free product normal form and projection to \(L*F\).
The resulting action of \(\Gamma\) on \(K\) is again denoted by \(\alpha\).
There is an equivariant surjection \(\sigma:K\to B\) taking \(t_{v,i,a}\) to \(v\) and killing the other groups, with action \(A\) on \(B\).
Indeed the defining commutations hold for these images and they include the site generators.
The projections in (4) lie in \(D_{\mathbb Q}(\ker\sigma)\).

### Correcting the action by a finite sum

For finite \(Z\subseteq I\) put \(B_Z=\bigoplus_{i\in Z}H_i\) and \(q_Z=\prod_{i\in Z}Q_{i,1}\) with \(q_\varnothing=q\).
For \(x\in B\) put
\[
                  T_x=\prod_{i:x_i\ne1} t_{\iota_i(x_i),i,x_i}.
\]
The factors commute and \(\sigma(T_x)=x\).
For \(x,y\in B_Z\) the operators \(T_x q_Z T_y^*\) are matrix units in the corner, since the partial isometries \(T_x q_Z\) have initial projection \(q_Z\) and their ranges partition \(q\) by (5).
For \(b\in B_Z\) write
\[
                    V_b=\sum_{x\in B_Z} T_{bx} q_Z T_x^* .          \tag{6}
\]
On enlarging \(Z\) the new coordinates sum out by the partition just proved, since \(T_{xz}=T_xT_z\) for disjoint supports.
Thus \(V_b\) gives a representation of \(B\) by unitaries of the corner.

Call \(Z\) admissible for \(\gamma\) if it contains the exceptional sites in (1) and \(A_\gamma B_Z=B_{\gamma Z}\).
Such a finite \(Z\) exists.
Include the inverse translates of the supports of the images of every element at the exceptional sites.
Then \(A_\gamma B_Z\subseteq B_{\gamma Z}\) and equality follows from equal finite orders.
Every finite enlargement is still admissible.
For such \(Z\) put
\[
               R_\gamma=\sum_{x\in B_Z}
                   T_{A_\gamma x}\, q_{\gamma Z}\,
                        \alpha_\gamma(T_x)^* .                      \tag{7}
\]
The two families of columns \(T_{A_\gamma x}q_{\gamma Z}\) and \(\alpha_\gamma(T_x)q_{\gamma Z}\) have the same initial projection and each family has ranges partitioning \(q\).
Thus \(R_\gamma\) is unitary in the corner.
For \(z\) in the added coordinates of an enlargement,
\(\alpha_\gamma(T_z)=T_{P_\gamma z}=T_{A_\gamma z}\).
Factoring \(T_{xz}=T_xT_z\) and \(T_{A_\gamma(xz)}=T_{A_\gamma x}T_{A_\gamma z}\) makes the sum over \(z\) collapse to \(q_{\gamma Z}\).
This proves independence of the enlargement and hence of \(Z\) by taking unions.

Matching the two families of columns in (7) gives
\[
     R_\gamma\alpha_\gamma(V_b)R_\gamma^*=V_{A_\gamma b},
       \qquad R_\gamma\alpha_\gamma(R_\delta)=R_{\gamma\delta}.    \tag{8}
\]
For the first identity enlarge \(Z\) to include the support of \(b\) in (6).
For the second take \(Z\) admissible for \(\delta\) and large enough that \(\delta Z\) is admissible for \(\gamma\).
Then \(Z\) is admissible for \(\gamma\delta\), by composing the actions both on these finite subgroups and outside them.
The two sides agree on each column \(\alpha_{\gamma\delta}(T_x)q_{\gamma\delta Z}\) for \(x\in B_Z\), sending it to \(T_{A_{\gamma\delta}x}q_{\gamma\delta Z}\).
Their range projections on the input side sum to \(q\).

Conjugation by a group letter of \(K\) preserves the division closure of \(\ker\sigma\), by normality and invariance of actual affiliated inverses.
The two letters in each summand of (7) have equal image before the adjoint, and those in (6) have quotient \(b\) after taking their product with the indicated adjoint.
As in [C529, (8)](Yin_C_A0529_v1.md#matrix-units-and-the-degrees-of-the-lamps) we obtain
\[
            R_\gamma\in D_{\mathbb Q}(\ker\sigma),\qquad
            V_b k^{-1}\in D_{\mathbb Q}(\ker\sigma)
                                        \quad(\sigma(k)=b).         \tag{9}
\]

### The semidirect product and the cocycle graph

For part 1 use data \(\rho_0:J_0\to\Gamma,\ e_0,\ U_\gamma^0\) as in (2).
Take \(K\rtimes_{\alpha\circ\rho_0}J_0\) mapping to \(G\) by \((\sigma,\rho_0)\), and put
\[
                  e=q e_0,\qquad
                  U_{(b,\gamma)}=V_b R_\gamma U_\gamma^0 .
\]
The ambient group is torsion-free.
As in [C529, iteration](Yin_C_A0529_v1.md#permutation-actions-and-iteration), \(\ker\rho_0\) commutes with \(K\), so the trace of \(e\) is \(s/4\).
For \(j\in J_0\) over \(\gamma\), the coefficient \(d=U_\gamma^0 j^{-1}\) belongs to \(D_{\mathbb Q}(\ker\rho_0)\) and commutes with the algebra of \(K\).
Hence (8) gives the representation law, and for \(\sigma(k)=b\) the coefficient \(V_b R_\gamma d k^{-1}\) belongs to the division closure of the new kernel by (9) and normality.
Here the inclusions on affiliated operators and the reflection of units use the [subgroup calculation of C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

For part 2 form \(J=\{(k,\gamma)\in K\rtimes_\alpha\Gamma:\sigma(k)=c(\gamma)\}\).
It is a subgroup mapping onto \(\Gamma\) with kernel \(\ker\sigma\).
The composite \(K\to B_{\rm ab}\) factors equivariantly through the free abelian group \(\Lambda\) on the symbols \(t_{v,i,a}\) by killing the bits and \(F\) and abelianizing \(L\).
The action permutes this basis.
If \(J\) has torsion, it has an element of prime order \(p\).
Its image \(\gamma\) has order \(p\) by torsion-freeness of \(K\).
The image \(u\in\Lambda\) of its first coordinate satisfies \(\sum_{j=0}^{p-1}\gamma^j u=0\).
On each permutation cycle the integer entries then sum to zero.
Successive partial sums around each cycle give \(u=w-\gamma w\) with \(w\in\Lambda\), taking zero on all cycles disjoint from the support.
Projecting to \(B_{\rm ab}\) contradicts the hypothesis excluding (3).
Thus \(J\) is torsion-free.

In the algebra of \(K\rtimes_\alpha\Gamma\) take \(U_\gamma=V_{c(\gamma)}R_\gamma\gamma\).
These form a representation on \(q\) by (8) and the cocycle identity.
For \((k,\gamma)\in J\) we have \(U_\gamma(k,\gamma)^{-1}=V_{c(\gamma)}R_\gamma k^{-1}\in D_{\mathbb Q}(\ker\sigma)\) by (9).
This proves (2) inside the algebra of \(J\).

### Transfers and uniformity

Apply [C529, regular decomposition and transfers](Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers) to (2).
In particular the negative logarithmic integral of an integral matrix multiplied by \(t\) is bounded above by that of a finite integral matrix on a finitely generated torsion-free group.
The regular decomposition preserves affiliated kernels with trace multiplied by \(t\).
For a square rational expression over \(kG\), take its image in the corner and extend by zero.
Each corner inverse of a square matrix \(a\) of size \(l\) is \((a+I_l(1-e))^{-1}I_l e\), so this is a rational expression over \(kJ\).
Every original eigenvalue remains an eigenvalue, since the original kernel at that parameter gives a nonzero kernel inside the corner.
Now use [C497, parts 2 and 3](Yin_C_A0497_v1.md#statement).
A transcendental eigenvalue with algebraic coefficients forces \(F_{\rm tf}\) to contain a transcendental scalar, giving the asserted divergence under the failure hypothesis.

For the bounded families use the specified sets \(Z\) in (7).
Their images \(\gamma Z\) have the same size and site orders.
The sums in (4), (6) and (7) use bounded numbers of group letters and rational operations since the block size depends only on the site order and the bit expression is fixed.
All conjugated letters can be treated as single new group letters.
In part 2 one first expresses \(V_{c(\gamma)}R_\gamma k^{-1}\) using letters of \(\ker\sigma\).
Move group letters to the right in each product, conjugating the intervening kernel expressions, as in [C531, uniformity](Yin_C_A0531_v1.md#pullback-and-uniformity).
The final group product in each term has trivial image, so it too is a single kernel letter.
Multiplying by the one letter \((k,\gamma)\) now gives the required formula inside \(J\).
There are only finitely many formula patterns, allowing coincidences of group letters, so the [fixed-formula argument in C529](Yin_C_A0529_v1.md#fixed-formulas-and-marked-convergence) applies by taking a constant pattern on a further subsequence of every subsequence.

### An action transitive on nonzero vectors

Let \(B=\mathbb F_2^{(\mathbb Z)}\).
Take the free group \(\Gamma\) on three generators acting by the shift, the swap of \(0,1\), and the transvection adding the coordinate at \(0\) to that at \(1\).
For \(P\) keep the shift and let the other two generators act trivially.
Condition (1) holds since it is preserved by composition and inversion.
Conjugating the swap by shifts gives all adjacent swaps, hence all permutations of finite support.
Conjugating the transvection gives addition of any coordinate to any other distinct coordinate.
These operations reduce every nonzero vector to a single fixed basis vector.
Thus the action is transitive on \(B\setminus\{0\}\), and \(G=B\rtimes_A\Gamma\) is generated by the three acting generators and one basis vector.

More generally, suppose \(B=\mathbb F_p^{(I)}\) with \(I\) infinite, \(G=B\rtimes\Gamma\) finitely generated, and \(\Gamma\) transitive on \(B\setminus\{0\}\).
Suppose \(d\) were a detecting cocycle of [C531, (1)](Yin_C_A0531_v1.md#statement) for \(G\) on any site set with locally finite lamps.
On a fixed \(G\)-orbit of those sites all values of \(d\) belong to one finite group.
Indeed only finitely many entries occur on a finite symmetric generating set, and the cocycle law uses products and permutations of entries.

For a \(B\)-orbit \(O\) of sites write \(K_O\) for the common stabilizer in \(B\), using commutativity.
For \(b\in K_O\) the entries \(d(b)_i\), \(i\in O\), are conjugate to each other.
In fact comparing \(d(hb)\) and \(d(bh)\) at \(hi\) for \(h\in B\) gives
\[
                        d(b)_{hi}=d(h)_{hi}\,d(b)_i\,d(h)_{hi}^{-1}.
\]
Thus a nonidentity entry forces \(O\) to be finite by finite support.
Let \(E_O\) be the kernel on \(K_O\) of evaluation \(b\mapsto d(b)_i\), a homomorphism there.
This kernel is independent of \(i\) and has finite index in \(K_O\).
For \(\gamma\in\Gamma\) conjugating \(b\in K_O\) gives
\[
        d(\gamma b\gamma^{-1})_{\gamma i}
                  =d(\gamma)_{\gamma i}\,d(b)_i\,d(\gamma)_{\gamma i}^{-1}.
\]
Thus \(\Gamma\) carries the pair of subspaces \((K_O,E_O)\) to the pair for the translated orbit.

For \(0\ne b\in B\), a cycle of length \(p\) has trivial cycle product by \(d(b^p)=1\).
Detection therefore requires a fixed site with nonidentity entry, or equivalently \(b\in K_O\setminus E_O\) for some \(O\).
The number of such orbits is finite by finite support and is constant, say \(a\), on nonzero vectors by transitivity.
Fix a detecting orbit \(O\).
It is finite, so \(K_O\) has finite codimension \(l\) in \(B\).
For any \(n\) distinct translates of \(O\) take a finite-dimensional subspace of \(B\) surjecting onto each of the corresponding quotients \(B/E_{\gamma O}\), by taking the span of finitely many representatives.
A uniform vector in that subspace belongs to each \(K_{\gamma O}\setminus E_{\gamma O}\) with probability at least \(p^{-l}(1-1/p)\).
The expected count gives \(n p^{-l}(1-1/p)\le a\).
Consequently there are only finitely many translates.
Intersecting their \(E_{\gamma O}\) now gives a proper invariant subspace of finite codimension, nonzero since \(B\) is infinite-dimensional.
This contradicts transitivity.

A bounded search on 14 December 2026 UTC covered finitary linear groups, permutation actions, finite-rank changes, regular closures of lamplighter groups and torsion-free lifts.
It supplied no external step for the graded construction or the separation above.
The [finite-rank argument in C522](Yin_C_A0522_v1.md#statement) instead concerns rank distance in a central summand, with no assertion of a torsion-free cover.

## Current assessment

[Selected decision](#decision-reviewed-finite-site-lift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:09 |
| status | open |
| reason | The equivariant digits, the correction on finite sets, the two covers, their transfers and the separation example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both covers, all consequences under their stated hypotheses, bounded families and unconditional separation from the permutation cocycle criterion. |
| argument | [Argument](#argument) | Whole argument including the weight comparison, actual inverses, action identities, quotient supports, torsion test and the counting obstruction. |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | Half projection, return expansion, subgroup and regular representation comparisons, determinant, scalar and fixed-formula consequences. |
| dependency | [C531](Yin_C_A0531_v1.md#argument) | Graph product torsion argument, kernel formulas and the precise permutation cocycle test used for comparison. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflection of units and affiliated inverses. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | Algebraicity over the torsion-free common field and the conditional determinant obstruction. |

### Decision reviewed-finite-site-lift

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:23 |
| status | proved |
| reason | Equivariant digits allow isomorphisms on the finite sites. The finite sum of intertwiners corrects the exceptional coordinates and has degree zero. The abelianized obstruction to torsion gives the second lift, and the counting argument separates the example from the previous permutation criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both covers, all consequences under their stated hypotheses, bounded families and unconditional separation from the permutation cocycle criterion. |
| argument | [Argument](#argument) | Whole argument including the weight comparison, actual inverses, action identities, quotient supports, torsion test and the counting obstruction. |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | Half projection, return expansion, subgroup and regular representation comparisons, determinant, scalar and fixed-formula consequences. |
| dependency | [C531](Yin_C_A0531_v1.md#argument) | Graph product torsion argument, kernel formulas and the precise permutation cocycle test used for comparison. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflection of units and affiliated inverses. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | Algebraicity over the torsion-free common field and the conditional determinant obstruction. |
| review | [Independent finding R475](../audits/reviews/Yin_R_A0475_v1.md#finding) | All parts, including both covers, first returns and corrections, fixed formulas, eigenvalues and separation. |
