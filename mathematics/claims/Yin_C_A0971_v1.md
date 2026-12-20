---
author: Yin
---

# Exactly which block dimensions guarantee identification by uniform spectral comparison?

Consider a prescribed partition of each ambient dimension into the dimensions of the irreducible summands for a tuple and its adjoints.
If the mass of the large summands does not vanish as their size threshold increases, a fixed Kazhdan group furnishes a gap in the possible intertwiners.
A change of small rank within each large summand imposes the exact prescribed partition.
This gives a converse to the identification theorem even for a single matrix and its adjoint.

## Statement

### A criterion for arbitrary prescribed partitions

For each \(j\) prescribe positive integers \(d_{j,l}\), \(1\le l\le b_j\), with sum \(n_j\).
A tuple realizes the partition when it is an orthogonal direct sum of tuples of these sizes, each generating its full matrix algebra as a unital star algebra.
Repetitions count separately.
The following are equivalent.

1. The dimension distributions are tight in the sense that
   \[
             \lim_{H\to\infty}\limsup_j
                n_j^{-1}\sum_{l:d_{j,l}>H} d_{j,l}=0 .              \tag{1}
   \]
2. For every fixed tuple length and every two sequences of tuples realizing the prescribed partitions, the uniform affine comparison with adjoints [C970, (2)](Yin_C_A0970_v1.md#uniform-comparison-and-one-similarity) implies the simultaneous identification [C970, (3)](Yin_C_A0970_v1.md#uniform-comparison-and-one-similarity) by invertibles approaching unitaries, with errors of vanishing relative rank.
3. The implication in 2 holds for two unitaries per tuple.
4. The implication in 2 holds for one contraction per tuple, with the adjoint included in the comparison and in the rank defects.

If (1) fails, the counterexamples to 3 and 4 can exclude **every** sequence of invertibles with uniformly bounded condition numbers and vanishing relative defect ranks.
The contractions in the counterexample to 4 can even tend to zero in norm.
The theorem gives a guarantee over all realizations of the partitions.
Failure of (1) does not say that any particular pair with those partitions is separated.

## Argument

By [C970](Yin_C_A0970_v1.md#statement), condition 1 implies 2, which implies 3 and 4.
Suppose (1) fails.

### A pair of generators with disjoint representations

Put \(\Gamma=\operatorname{SL}_3(\mathbb Z)\).
Take \(a=I+E_{12}\) and let \(b\) permute the coordinate vectors in the cycle \((123)\).
They generate \(\Gamma\).
Indeed conjugation by powers of \(b\) gives the transvections in positions \(23,31\) as well.
Commuting two consecutive transvections gives the other three by
\([I+E_{il},I+E_{lk}]=I+E_{ik}\) for distinct indices, using the group commutator \(uvu^{-1}v^{-1}\).
These generate by [integer row reduction](Yin_C_A0121_v1.md#the-regular-rank-computation).
The group \(\Gamma\) has [Kazhdan's property (T)](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action).

Use the action on \(\mathbb F_p^3\setminus\{0\}\) from [C962](Yin_C_A0962_v1.md#scalar-multiplication-on-a-finite-vector-space) for primes \(p\ge5\).
That calculation applies to \(\Gamma\), since even the subgroup of level three has the full reduction.
For a nontrivial multiplicative character the corresponding space has dimension \(m=p^2+p+1\), has no invariant vector, and is irreducible.
Indeed the orbits of ordered pairs show that the full permutation commutant is spanned by scalar multiplication matrices and the all-ones matrix.
The latter vanishes on the nontrivial character spaces, and each former acts by a scalar on each such space.
Since a projection onto an invariant subspace of a character space extends by zero to the full commutant, irreducibility follows.
The distinct character spaces have no intertwiners by the same calculation.
Transitivity gives only the constants as invariant vectors.

Discard the trivial character and one other character.
Partition the \(p-3\) remaining characters into pairs.
Apply [the balancing argument of C962](Yin_C_A0962_v1.md#balancing-all-pencils) with \(q=(p-3)/2\) and alphabet \(a,b,a^{-1},b^{-1}\).
The number of coefficient parameters and the character dimensions obey the same bounds, and the negative exponent there is still at least a constant times \(p^{1/2}\).
Thus for all sufficiently large \(p\) there is a split into two representations \(U_p,W_p\), of dimension \(N_p=qm\) each, satisfying the uniform comparison up to size \(p^{1/8}\) with discrepancy at most \(p^{-1/8}\).
They have no intertwiners and neither contains a trivial representation.

By the [direct sum argument of C962](Yin_C_A0962_v1.md#fixed-ranks-and-separation) there is \(c>0\) independent of the prime, multiplicities and any added trivial representation such that
\[
       \max_{s\in\{a,b\}}
           \|U_p^{\oplus h}(s)T-
                        T(W_p^{\oplus h}\oplus I_r)(s)\|_{\rm HS}
                                      \ge c\|T\|_{\rm HS}            \tag{2}
\]
for every rectangular \(T\) from the second space to the first.
Here \(h\) is any positive integer, \(I_r\) denotes the trivial representation of any dimension \(r\ge0\), and \(\mathrm{HS}\) is the ordinary Hilbert–Schmidt norm.
The disjointness rules out invariant vectors on these matrix spaces.
Almost invariance on \(a,b\) would also give it on their inverses by unitarity, hence on every fixed finite set.

### Joining irreducible copies

Suppose a unitary pair \(A,B\) is an orthogonal sum of \(r\ge1\) irreducible unitary pairs.
There is an irreducible pair \(A',B'\) of the same total dimension with
\[
                  \operatorname{rank}(A'-A)\le r,\qquad
                  \operatorname{rank}(B'-B)\le r+1.                 \tag{3}
\]
The perturbations may be arbitrarily small in norm.

Choose a unit eigenvector \(v_i\) of \(A\) in each summand.
First change the second unitary inside each summand by rank at most one so that the new block diagonal unitary \(B_0\) has \(\langle B_0v_i,v_i\rangle\ne0\) for each \(i\), keeping each pair with \(A\) irreducible.
If the old coefficient is zero, \(v_i\) and \(Bv_i\) are orthogonal.
Left multiply \(B\) there by \(I+(\zeta-1)P\) with \(P\) the line projection onto their sum and \(\zeta\ne1\) a unit scalar near one.
The coefficient becomes nonzero since the new vector has component \((\zeta-1)/2\) along \(v_i\).
Irreducibility is open here because spanning of the full matrix algebra by a finite list of words and adjoints persists by a nonzero minor.
For the original irreducible pairs this spanning is [Burnside's theorem](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces).

Change the eigenvalue at each \(v_i\) to a nearby distinct unit scalar off the remaining spectrum, leaving the orthogonal complement of those lines unchanged.
This gives \(A'\) and makes each line projection a polynomial in \(A'\).
Now put \(v=r^{-1/2}\sum_i v_i\) and \(B'=(I+(\xi-1)P_v)B_0\) with \(\xi\ne1\) on the unit circle near one.
For every \(i\ne l\), compressing \(B'\) from the line of \(v_i\) to that of \(v_l\) gives a nonzero matrix unit multiple by the nonzero diagonal coefficient of \(B_0\) at \(v_i\).
Thus the generated star algebra contains all matrix units on the span of the \(v_i\), hence \(P_v\), and recovers \(A,B_0\).
On each summand the images of \(v_i\) under words of \(A,B_0\) and their adjoints span the whole summand by irreducibility.
Multiplying the line matrix units on both sides by linear combinations of those words gives all matrix units between arbitrary summands.
This proves (3), including \(r=1\).

### Filling the prescribed partitions

Take a subsequence and thresholds \(H_j\to\infty\) such that the blocks of size \(d_{j,l}>H_j\) have combined dimension at least \(\delta n_j\) for some \(\delta>0\).
Along this subsequence take primes \(p=p_j\to\infty\) slowly enough that \(N_p/H_j\to0\).
In each of these large blocks of size \(D\) place \(\lfloor D/N_p\rfloor\) copies of \(U_p\) on the first side, and the same number of \(W_p\) on the second.
Fill the remaining dimensions with trivial representations.
For \(s=a,b\), use the corresponding unitary matrices.
Let \(h_j\) be the total number of copies on either side.
Then \(h_j N_p/n_j\ge\delta-o(1)\), since the total loss in the large blocks is at most \(n_j N_p/H_j\).

In every other prescribed block put the **same** irreducible pair on the two sides, of distance at most \(1/j\) from the identities, by applying the joining construction to trivial summands.
Before modifying the large blocks the two full tuples already have uniform comparison.
Indeed the tests add by dimension on direct sums, the matching parts cancel, and all the copies together contribute at most \(p^{-1/8}\) at each fixed test size for large \(j\).

Join the summands inside each large block separately by (3) on each side.
The total relative rank cost for each coordinate is at most
\[
                       \frac1m+\frac{N_p+1}{H_j}=o(1).
\]
Here each nontrivial constituent has size \(m\), the number of trivial summands per large block is less than \(N_p\), and the number of large blocks is at most \(n_j/H_j\).
This gives the exact prescribed partitions.
The uniform comparisons persist by [C958](Yin_C_A0958_v1.md#an-almost-unitary-comparison) using the identity as the similarity for the changes on each side, since taking adjoints preserves ranks.
Off the chosen subsequence take identical irreducible pairs in corresponding blocks.

Suppose along the chosen subsequence there are invertibles \(S_j\) of uniformly bounded condition numbers with vanishing relative defect ranks.
Normalize them to norm one, so \(S_jS_j^*\ge c_0^2 I\) for a fixed \(c_0>0\).
Undo the changes (3) on the large blocks.
The relative defect ranks for \(a,b\) still tend to zero.
Both tuples are unitary and \(\|S_j\|=1\), so the defects divided in Hilbert–Schmidt norm by \(\sqrt{n_j}\) tend to zero.
Replace the two common pairs on the small blocks by identities, now using their norm error \(1/j\), which preserves this last convergence.
In the range space let \(P_j\) be the coordinate projection onto the \(h_j\) copies of \(U_p\).
Compressing the range of the two equations to these coordinates and using (2) gives
\[
       o(1)\ \ge\ c\|P_j S_j\|_{\rm HS}/\sqrt{n_j}
                      \ \ge\ c c_0\sqrt{h_j N_p/n_j}.
\]
This is impossible, proving the counterexample for two unitaries.

### One contraction

At each index choose a unit scalar \(\lambda\) with \(-1\) off the spectra of the four unitaries after multiplication by \(\lambda\).
For a unitary \(A\) among them put
\[
               H(A)=i(I-\lambda A)(I+\lambda A)^{-1}.
\]
This is Hermitian by scalar functional calculus and
\[
                   A=\bar\lambda(iI+H(A))^{-1}(iI-H(A)).
\]
Encode each pair \(A,B\) by
\[
                            Z=t_j(H(A)+iH(B))
\]
with a common \(t_j>0\) small enough to have \(\|Z\|\le1/j\) on both sides.
The generated star algebra is unchanged, since the two Hermitian matrices are recovered by real and imaginary parts and inverses of invertible finite matrices belong to their unital polynomial algebras.
Thus the block sizes remain as prescribed.
The affine slope comparisons with adjoints pass to \(Z\) by the [relative inverse comparison of C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) at fixed templates, which allows the two varying scalar parameters.

Conversely, an intertwiner with vanishing relative defect ranks for \(Z,Z^*\) has such defects for both Hermitian matrices by linearity and rank subadditivity.
For two corresponding invertible matrices \(C,D\) the identity
\[
            C^{-1}S-SD^{-1}=-C^{-1}(CS-SD)D^{-1}
\]
preserves the defect rank.
The product rule for defects is \(AC S-SBD=A(CS-SD)+(AS-SB)D\).
Thus the two original unitaries have vanishing relative defect ranks for the same \(S\), irrespective of the coefficient sizes.
The contradiction for bounded condition numbers persists.
This proves all assertions.

## Current assessment

[Selected decision](#decision-reviewed-partition-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:05 |
| status | open |
| reason | Determine whether tight dimension distributions are exactly the partitions guaranteeing identification in relative rank. Keep the prescribed irreducible summands, including for a single matrix with adjoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four equivalent conditions on arbitrary partitions. Sharp failure for two unitaries and one contraction with adjoint, even for invertibles with bounded condition numbers. |
| argument | [Argument](#argument) | Character splitting for two generators with all trivial constituents removed, a rank bound for joining copies, filling any prescribed large blocks and transfer through scalar Cayley transformations. |
| dependency | [C970](Yin_C_A0970_v1.md#uniform-comparison-and-one-similarity) | Positive result in the tight case. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Property (T) for the ambient integral group, with generation in [the same argument](Yin_C_A0121_v1.md#the-regular-rank-computation). |
| dependency | [C962](Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) | Ordered pair orbits, balancing estimate with the stated changes of alphabet and pair count, and the direct sum argument for a uniform displacement bound. |
| dependency | [CKMYZ26](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3, p. 43, arXiv v2 for the full algebra of each original irreducible pair over the complex numbers. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Rank-small changes with adjoints and uniform relative inverse comparison for the encoding. |

### Decision reviewed-partition-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:10 |
| status | proved |
| reason | The character-space gap survives small rank changes in the prescribed large blocks and small norm changes on their complement. A pair of unitary matrices admits the required irreducible joining, and two rational changes of coordinates retain the gap for one contraction and its adjoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four equivalent conditions on arbitrary partitions. Sharp failure for two unitaries and one contraction with adjoint, even for invertibles with bounded condition numbers. |
| argument | [Argument](#argument) | Character splitting for two generators with all trivial constituents removed, a rank bound for joining copies, filling any prescribed large blocks and transfer through scalar Cayley transformations. |
| dependency | [C970](Yin_C_A0970_v1.md#uniform-comparison-and-one-similarity) | Positive result in the tight case. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Property (T) for the ambient integral group, with generation in [the same argument](Yin_C_A0121_v1.md#the-regular-rank-computation). |
| dependency | [C962](Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) | Ordered pair orbits, balancing estimate with the stated changes of alphabet and pair count, and the direct sum argument for a uniform displacement bound. |
| dependency | [CKMYZ26](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3, p. 43, arXiv v2 for the full algebra of each original irreducible pair over the complex numbers. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Rank-small changes with adjoints and uniform relative inverse comparison for the encoding. |
| review | [R929](../audits/reviews/Yin_R_A0929_v1.md#finding) | All four equivalent conditions, prescribed multiplicities, the rectangular representation gap, two unitary generators, joining and single-contraction encoding. |
