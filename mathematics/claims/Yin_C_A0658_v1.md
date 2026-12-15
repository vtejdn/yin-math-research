---
author: Yin
---

# Finite unitary models, monomial representations and permutation distances

The question from [S38](../strategies/Yin_S_A0038.md#next-step-and-decision-conditions) is whether the relators of [C647](Yin_C_A0647_v1.md#a-test-with-exact-finite-group-representations) can tend to the identity when the coordinate groups are finite.
The main researcher for Yin suggested using the action on blocks and the structure of finite primitive linear groups.
A delegated researcher for Yin developed the argument below on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract).
It combines the [permutation argument of C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) and the [transport on blocks of C619](Yin_C_A0619_v1.md#an-irreducible-action-with-a-system-of-imprimitivity) with a uniform two-sided estimate on finite primitive groups.
The [finitary setting of C619](Yin_C_A0619_v1.md#statement) allows a bound depending on the unnormalized rank of each fixed element.
Here the estimates must survive unbounded rank and dimension.
The main researcher combined the two metrics and the approximation consequences in this statement.
The first proof of the abelian kernel does not require the classification of automorphisms of alternating groups.

## Statement

### A homomorphism to a sofic group

Let \(G_i\le U(d_i)\) be finite groups with the distances induced by the normalized Hilbert–Schmidt norm \(\|a\|_2^2=\operatorname{tr}(a^*a)\), where \(\operatorname{tr}(I)=1\).
Let \(\omega\) be an ultrafilter on the index set.
There is a homomorphism
\[
        \prod_\omega G_i\longrightarrow
        \prod_\omega \operatorname{Sym}(\Omega_i)
        \tag{1}
\]
with abelian kernel, induced by homomorphisms at the individual coordinates.
The sets \(\Omega_i\) are nonempty and finite.
Both products are metric ultraproducts, the latter with normalized Hamming distance.
The assertion also holds for finite subgroups of the projective unitary groups with distance \(\inf_{|\lambda|=1}\|u-\lambda v\|_2\).

Consequently, if \(S\) is the intersection of kernels of all homomorphisms from a group \(\Gamma\) to sofic groups, every homomorphism from \(\Gamma\) to the source of (1) maps \(S\) to an abelian subgroup.
In particular every subgroup of the source of (1) has an abelian normal subgroup with sofic quotient.
For each presentation in [C647](Yin_C_A0647_v1.md#a-computable-list-of-presentations), the exact tests generating a finite group have a positive lower bound on their maximum relator error, independent of dimension.
The hypothesis of finiteness is imposed jointly on all tables at each coordinate.
The conclusion does not establish a lower bound for arbitrary unitary conjugations in that test.

### A representation preserving both distances

All spaces in the following comparisons are complex and finite-dimensional with positive dimension.
A monomial unitary matrix has exactly one nonzero entry in each row and column.
For a unitary \(g\) on \(V\) put \(r_V(g)=\operatorname{rank}(g-I)/\dim V\), using ordinary complex matrix rank.
Use \(\asymp\) for two-sided inequalities with absolute positive factors, independent of all groups, dimensions and arguments.
Every finite \(G\le U(V)\) has a finite-image unitary representation \(M:G\to U(W)\) by monomial matrices with roots of unity as their nonzero entries, such that simultaneously for all \(g\in G\) and \(|z|=1\)
\[
   \|zM(g)-I\|_2^2\asymp \|zg-I\|_2^2,\qquad
   r_W(zM(g))\asymp r_V(zg).
   \tag{12}
\]
In particular \(M\) preserves the action of scalar elements.
Every finite subgroup of \(PU(V)\) thus embeds into a projective monomial group with both projective distances comparable, where a projective distance to the identity is the infimum over scalar multiples.

Every such finite linear group has a permutation action with moved fraction comparable to \(r_V\).
Every such finite projective group has one with moved fraction comparable to the projective rank distance.
Consequently every subgroup of a metric ultraproduct of finite complex linear groups with normalized rank distance is sofic.
The same holds for the projective rank distance.

The groups admitting finite-image unitary models in normalized Hilbert–Schmidt distance are precisely those admitting finite-image monomial models, with the corresponding assertion also for embeddings in the projective metric ultraproducts.
Here admitting models means admitting an embedding in the respective metric ultraproduct for some family and ultrafilter.
For ordinary unitary models of a finitely generated group we may equivalently use finite-image representations of the free group on a marking with normalized traces converging pointwise to the lifted regular trace.
A finite-image model of the free group need not factor through the marked quotient.

### A criterion for soficity

Let \(\pi:F_d\to\Gamma\) be a surjection from a free group of finite rank.
Then \(\Gamma\) is sofic if and only if \(\mathbf 1_{\ker\pi}\) is the pointwise limit of full Galois averages of normalized traces of finite-image unitary representations of \(F_d\).
There is no monomiality restriction in this criterion.
One can even replace the full averages by averages over sets of embeddings of uniformly positive relative size.
In each representation the embeddings are all complex embeddings of the cyclotomic field for the order of its image, or the indicated subsets of them.
Use the same subset for all words at each index.

## Argument

For a finite set \(X\ne\varnothing\) on which a group acts, put \(q_X(g)=|\{x:gx\ne x\}|/|X|\).
On a finite-dimensional complex Hilbert space \(V\) of positive dimension write
\[
                    L_V(g)=1-|\operatorname{tr}(u)|^2
\]
for \(g\in PU(V)\), taking any unitary lift \(u\).
We use the same notation on \(U(V)\).
The following two identities will be useful.
\[
 \inf_{|\lambda|=1}\|u-\lambda I\|_2^2=2(1-|\operatorname{tr}(u)|),
 \qquad
 \|\operatorname{Ad}_u-I\|_2^2=2L_V(g).
 \tag{2}
\]
The second norm uses the normalized trace on operators on \(\operatorname{End}(V)\).
Indeed, on matrix units in an eigenbasis of \(u\) the eigenvalues of conjugation are all pairwise quotients of the eigenvalues of \(u\).
In particular \(L_V([g,h])\le4L_V(g)\) by the triangle inequality for the norm of the difference from the identity in this conjugation representation.
We write \([g,h]=ghg^{-1}h^{-1}\).

Write \(a\asymp b\) for two nonnegative quantities bounded above and below by absolute positive multiples of one another.
We will prove that for every finite irreducible primitive \(H\le PU(V)\) there is a finite \(H\)-set \(X\) such that
\[
                   q_X(g)\asymp L_V(g)\qquad(g\in H).
                   \tag{3}
\]
Primitivity means that no orthogonal decomposition into two or more nonzero subspaces is permuted by the group.
Subspaces and invariant decompositions are defined using any lifts.
The constants are independent of \(H,V,g\), and the same set \(X\) works for all \(g\).
The deleted permutation modules of the alternating groups explain why a uniform gap for nonscalar elements would be too strong.
On the degree \(n-1\) module a three-cycle has trace \(n-4\), so its value of \(L_V\) tends to zero.

### Characters of alternating groups

Let \(S=A_n\) with \(n\ge13\), let \(u\) be a double transposition and let \(\rho\) be a nontrivial ordinary irreducible complex unitary representation of \(S\).
Set
\[
  d(s)=1-\Re\operatorname{tr}(\rho(s)),\qquad t=d(u),\qquad
  m(s)=|\operatorname{supp}(s)|.
\]
We claim that
\[
                   d(s)\asymp\min\{1,m(s)t\}.
                   \tag{4}
\]
All double transpositions are conjugate in \(S\), since a transposition in the pair centralizes the product and can correct the parity of a conjugator.
An even permutation of support \(m\) is a product of an even number of at most \(m\) transpositions by its cycle decomposition.
Pair them.
Each pair is the identity, a double transposition or a three-cycle, and a three-cycle is a product of two double transpositions by inserting a common disjoint transposition.
Thus at most \(m\) conjugates of \(u\) suffice.
For a unitary \(a\) of size \(D\) we have
\[
  1-\Re\operatorname{tr}(a)\le 2\operatorname{rank}(I-a)/D
\]
by diagonalization, with equality for involutions.
The rank is subadditive under multiplication since \(I-ab=(I-a)+a(I-b)\).
It follows that \(d(s)\le m(s)t\), and also \(d(s)\le2\).
The average of \(\rho(s)\) is zero, being the projection onto the invariant vectors.
In particular \(nt\ge1\).

For the reverse bound fix \(s\ne 1\) and put \(m=m(s)\).
We give a finite support calculation for the products of conjugates needed here.
If \(m\ge12\), set \(b=\lfloor m/12\rfloor\).
Choose \(4b\) moved letters forming a set \(E\) disjoint from \(sE\).
Indeed in each nontrivial cycle of length \(l\) one can choose \(\lfloor l/2\rfloor\ge l/3\) letters with no two consecutive cyclically.
Pair the letters of \(E\) in \(2b\) transpositions and take their product \(v\in S\).
Then \(w=[s,v]\) is a product of \(4b\) disjoint transpositions.
Every even involution comprising \(2a\le4b\) disjoint transpositions is a product of two conjugates of \(w\).
Split its transpositions into two lists of size \(a\) and add the same \(4b-a\) disjoint transpositions on unused letters to both lists.
This needs \(8b+2a\le12b\le n\) letters.
As for \(u\), conjugacy under the full symmetric group here implies conjugacy under \(S\).

Every even permutation \(z\) supported on at most \(4b\) letters is a product of at most four such even involutions, allowing the identity.
On each nontrivial cycle labelled by \(\mathbb Z/l\), factor the shift as the two reflections \(j\mapsto-j\) followed by \(j\mapsto1-j\).
Doing this on all cycles gives \(z=AB\) for two involutions on its support.
If both are odd, remove one transposition from each, placing the removed pair between the remaining factors.
That pair is a product of at most two double transpositions as above.
Thus \(z\) is a product of at most eight conjugates of \(w\), hence at most sixteen conjugates of \(s^{\pm1}\).

Choose the largest odd \(k\le b\).
Then \(k\ge m/48\), and every product of \(k\) conjugates of \(u\) has support at most \(4b\).
If \(m<12\), use \(k=1\).
In that case take a moved letter \(a\) and distinct fixed letters \(b',c'\).
The commutator \([s,(a\,b'\,c')]\) is a three-cycle.
All three-cycles are conjugate in \(S\), by parity correction on two unused letters.
Since \((12)(34)=(132)(134)\), every conjugate of \(u\) is then a product of at most four conjugates of \(s^{\pm1}\).
Thus in either case, for \(z\) a product of \(k\) independently uniform conjugates of \(u\), the Hilbert–Schmidt triangle inequality gives
\[
                  d(z)\le16^2 d(s),
\]
because \(2d(s)=\|\rho(s)-I\|_2^2\).
The conjugacy average of \(\rho(u)\) is the scalar \(\operatorname{tr}(\rho(u))=1-t\) by irreducibility.
Independence gives \(\mathbb E d(z)=1-(1-t)^k\).
For \(0\le t\le1\) this is at least \((1-e^{-1})\min\{1,kt\}\), while for \(1\le t\le2\) it is at least one since \(k\) is odd.
This proves (4).

Taking \(a_\rho=\lceil nt\rceil\) gives \(nt\le a_\rho\le2nt\).
The diagonal action on \(\{1,\ldots,n\}^{a_\rho}\) has moved fraction
\[
                1-(1-m(s)/n)^{a_\rho}\asymp d(s)
                \tag{5}
\]
by (4) and the elementary bounds for \(1-(1-x)^a\) on \(0\le x\le1\).
For the trivial representation take a single fixed point and exponent zero.

### A simple normal subgroup acting irreducibly

Suppose that \(H\le PU(V)\) is finite and \(S\triangleleft H\) is nonabelian simple and acts irreducibly on \(V\).
In this step primitivity is unnecessary.
The action of \(S\) on \(\operatorname{End}(V)\) by conjugation is ordinary even when its action on \(V\) is only projective.
The invariant subspace consists of scalars by irreducibility.
Thus, decomposing the conjugation representation and weighting its ordinary irreducible constituents \(\rho\), with repetitions, by \(\dim(\rho)/(\dim V)^2\), we have
\[
        L_V(s)=\sum_\rho\frac{\dim(\rho)}{(\dim V)^2}
                        \bigl(1-\Re\operatorname{tr}(\rho(s))\bigr).
        \tag{6}
\]
The weight of nontrivial constituents is at least \(3/4\).

First suppose \(S\) is not alternating.
By [Duyan, Halasi and Podoski, Theorem 3.1 and the estimate in the proof of Corollary 3.3](../literature/pdf/DHP20--arxiv-v1.pdf#page=5), the absolute normalized character values in (6) for nontrivial \(\rho\) and \(s\ne 1\) are at most \(19/20\).
Here \(S\) is itself quasisimple, every such \(\rho\) has degree greater than one by perfectness, and its subgroup of scalar elements is trivial by simplicity.
For the finitely many \(A_n\), \(5\le n\le12\), the same strict separation from one holds with another absolute constant, since there are finitely many irreducibles and equality in the triangle inequality for the trace requires a scalar.
It follows that in all these cases \(L_V(s)\) is bounded away from zero for nonidentity elements.
Each \(g\ne1\) in \(H\) has \([g,s]\ne1\) for some \(s\in S\).
Indeed a lift commuting projectively with \(S\) conjugates each lift of \(s\) to a scalar multiple of itself, and these scalars define a homomorphism on \(S\).
By perfectness they are one, and by irreducibility the original lift is scalar.
Now \([g,s]\in S\) and (2) gives the same kind of gap for \(L_V(g)\).
The regular action of \(H\) satisfies (3).

It remains to consider \(S=A_n\), \(n\ge13\).
We transfer (5) to \(H\) and give the details to handle elements acting on \(S\) by outer automorphisms.
Let \(K\le S\) be a point stabilizer in the natural action.
Let \(X_0\) be the \(H\)-orbit of \(K\) under conjugation.
Every \(S\)-orbit in \(X_0\) has size \(n\) and is equivalent to the natural action twisted by an automorphism of \(S\) induced by some \(h\in H\).
Indeed \(K\) fixes just its designated letter and hence equals its normalizer in \(S\).
The same normalizer equality holds for all its \(H\)-conjugates.
Writing \(q=q_{X_0}\), we have, for \(s\in S\), that \(q(s)\) is the average over these orbits of \(m(h^{-1}sh)/n\).

Use the weights of (6) to form a disjoint union \(X\) of copies of the diagonal \(H\)-sets \(X_0^{a_\rho}\), with exactly those proportions of points.
This is possible since all weights are rational, by taking a sufficiently divisible total size.
Write \(f_a(x)=1-(1-x)^a\) for integers \(a\ge1\) and \(f_0=0\).
Then
\[
                 q_X(g)=\sum_\rho\frac{\dim(\rho)}{(\dim V)^2}
                                    f_{a_\rho}(q(g)).
                 \tag{7}
\]
For \(s\in S\), this expression is comparable to \(L_V(s)\).
To see this, put \(F(x)=\sum_\rho \dim(\rho) f_{a_\rho}(x)/(\dim V)^2\).
For every orbit parameter \(x=m(h^{-1}sh)/n\), (5) and (6) give \(F(x)\asymp L_V(h^{-1}sh)=L_V(s)\).
Since \(F\) is increasing, its value at the average of these parameters lies between the extreme values.

We compare each side on \(H\) to its average on commutators with uniform \(s\in S\).
For every \(g\in H\),
\[
        \tfrac12 q(g)\le\mathbb E_s q([g,s])\le2q(g).
\]
For the lower bound fix \(x\in X_0\) with \(gx\ne x\).
The stabilizers in \(S\) of \(x\) and \(gx\) are the distinct subgroups \(x\) and \(gx\) of equal order.
Conditional on \(sx\), the point \(s(gx)\) is therefore uniform on a set of size at least two.
Thus \(g(sx)\ne s(gx)\) with probability at least \(1/2\).
Averaging over \(x\) gives the claim, as the fraction of these inequalities for each \(s\) is \(q([g,s])\).
The upper bound follows from the Hamming triangle inequality and holds before averaging.
By concavity and monotonicity of \(f_a\), for \(q(g)>0\) and \(0\le z\le\min(1,2q(g))\) we have
\[
        f_a(z)\ge\frac{z}{2q(g)}f_a(q(g)),
        \qquad f_a(z)\le2f_a(q(g)).
\]
The first inequality follows by concavity up to \(q(g)\) and monotonicity thereafter.
Consequently (7) gives
\[
       \tfrac14 q_X(g)\le\mathbb E_s q_X([g,s])\le2q_X(g),
       \tag{8}
\]
also when \(q(g)=0\).

On the other side,
\[
       \tfrac12 L_V(g)\le\mathbb E_s L_V([g,s])\le4L_V(g).
       \tag{9}
\]
Only the lower bound needs proof.
Use \(\operatorname{End}(V)\) with inner product \(\langle a,b\rangle=\operatorname{tr}(a^*b)\).
For a unitary lift \(u\) of \(g\), average the orthogonal projections onto the lines spanned by \(\operatorname{Ad}_s u\), obtaining a positive operator \(T\) of usual trace one commuting with \(S\).
The invariant line \(\mathbb C I\) has eigenvalue \(b=|\operatorname{tr}(u)|^2\).
On its orthogonal complement every eigenvalue has multiplicity at least two, since perfectness excludes nontrivial one-dimensional representations and there are no further invariant vectors.
The operator norm there is thus at most \((1-b)/2\).
This yields
\[
 \begin{aligned}
  1-\mathbb E_s L_V([g,s])
     &=\mathbb E_s|\operatorname{tr}(u^*\operatorname{Ad}_s u)|^2
       =\langle u,Tu\rangle\\
     &\le b^2+(1-b)^2/2\le 1-(1-b)/2.
 \end{aligned}
\]
The first equality uses cyclicity and invariance of the absolute trace under inversion.
Thus (9) holds.
Since \([g,s]\in S\), comparison on \(S\) together with (8) and (9) establishes (3) on \(H\).

### Finite primitive groups

We record a useful feature of the constants in (3).
If \(0<c\le1\le C\) and \(cL_j\le q_j\le C L_j\) with \(0\le L_j,q_j\le1\), then
\[
   c\Big(1-\prod_j(1-L_j)\Big)
    \le 1-\prod_j(1-q_j)
    \le C\Big(1-\prod_j(1-L_j)\Big).
    \tag{10}
\]
For the lower bound use monotonicity and the concavity on \([0,1]\) of \(z\mapsto1-\prod_j(1-z L_j)\), seen by differentiating twice.
For the upper bound apply the lower one with the two families exchanged and constant \(1/C\).
The left type of expression is the projective length on a tensor product and the middle one is the moved fraction on a Cartesian product.

Let \(H\le PU(V)\) be finite, irreducible and primitive.
For dimension one take the trivial action on a point.
If \(V=U\otimes W\) with both dimensions greater than one and every group element acting by a product of two unitaries, the two factor actions are well-defined projectively.
Indeed two invertible simple tensors agreeing up to a scalar have proportional respective factors.
Hence both projective images are finite.
They are irreducible and primitive because an invariant subspace or a permuted decomposition of either factor would induce one on \(V\).
Split repeatedly until no such tensor decomposition remains.
It is enough to prove (3) on the final factors, by (10).

Assume now \(\dim V>1\) and no such decomposition exists.
Lift \(H\) to its full inverse image in \(SU(V)\), a finite group \(\widetilde H\) since the kernel has order \(\dim V\).
Choose a minimal nontrivial normal subgroup \(N\) of \(H\) and let \(\widetilde N\) be its preimage.
Restriction to \(\widetilde N\) is isotypic, since its orthogonal isotypic components are permuted by \(\widetilde H\) and \(H\) is primitive.
Write \(V=U\otimes W\) unitarily with \(\widetilde N\) acting irreducibly on \(U\) and trivially on the multiplicity space \(W\).
We have \(\dim U>1\) because \(N\) acts nontrivially in \(PU(V)\).
For any \(g\in\widetilde H\), the matrix entries of \(g\) with respect to the \(W\)-coordinates are intertwiners on \(U\) from the representation of \(\widetilde N\) to its twist by \(a\mapsto gag^{-1}\).
A nonzero entry is proportional to a unitary, and all entries are multiples of it by Schur's lemma.
Thus \(g\) is a product of unitaries on the two factors, so \(\dim W=1\).
We have proved that \(\widetilde N\) acts irreducibly.

If \(N\) is abelian, every lift of a nonidentity element of \(N\) has trace zero.
Indeed it is nonscalar, so by irreducibility some element of \(\widetilde N\) conjugates it to a different scalar multiple of itself.
For \(g\in H\) with \([g,s]\ne1\) for some \(s\in N\), (2) gives \(L_V(g)\ge1/4\).
If \(g\ne1\) centralizes \(N\), the same conjugation argument gives trace zero for its lift, since a lift commuting with all of \(\widetilde N\) would be scalar.
Hence the regular \(H\)-action suffices.

Otherwise \(N=S_1\times\cdots\times S_r\) is a product of isomorphic nonabelian simple groups, permuted transitively by \(H\).
Indeed a finite minimal normal subgroup is characteristically simple, and the factors in the nonabelian case are exactly its minimal normal subgroups.
A product over a proper nonempty orbit would contradict minimality.
Write \(\widetilde S_j\) for the preimages in \(\widetilde H\).
Distinct preimages commute elementwise.
For fixed \(a\in\widetilde S_i\) and \(j\ne i\), the commutator with \(a\) is scalar on \(\widetilde S_j\), giving a homomorphism \(S_j\to\mathbb T\) since scalar changes of the lift have no effect.
It is trivial by perfectness.

Pull the representation of \(\widetilde N\) back along the multiplication map \(\prod_j\widetilde S_j\to\widetilde N\).
This map is surjective since the images generate \(N\) and the preimages contain the scalar kernel.
On this external direct product \(V\) is unitarily a tensor product \(\bigotimes_{j=1}^r V_j\), with the \(j\)-th group acting irreducibly on \(V_j\) and trivially on the other factors.
Indeed the isotypic components for \(\widetilde S_1\) are invariant under the other preimages, so there is just one by irreducibility for \(\widetilde N\).
Writing the corresponding multiplicity space as above, all other preimages act on it alone by Schur's lemma.
Together they act irreducibly there since the preimages generate \(\widetilde N\).
Iterating gives the assertion.
Each dimension is at least two since \(S_j\) acts nontrivially projectively.

Denote the index permutation induced by \(g\in H\) by \(j\mapsto gj\).
Conjugation by a lift of \(g\) identifies \(\widetilde S_j\) with \(\widetilde S_{gj}\), and the corresponding irreducible actions on \(V_j,V_{gj}\) are unitarily intertwined after this identification.
Indeed any nonzero matrix entry between multiplicity coordinates of the lift gives such an intertwiner up to scale.
The intertwining unitary is unique up to a scalar, so these projective maps compose, independently of the lifts.
Their tensor product followed by rearranging factors implements the same conjugation as the lift on each \(\widetilde S_j\).
The two operators therefore differ by a scalar by irreducibility for \(\widetilde N\).

Choose elements transporting the first factor to the others and use their projective maps to identify all factors with \(V_1\).
All factor maps now belong to the finite projective image \(H_1\le PU(V_1)\) of the first factor stabilizer, by inserting the inverse transporter at the target and the transporter at the source.
In \(H_1\), the image of \(S_1\) is a nontrivial simple normal subgroup acting irreducibly.
Apply the preceding step to obtain an \(H_1\)-set \(Y\) satisfying (3).
In particular \(|Y|\ge2\).
On \(Y^r\) apply the same factor maps through this permutation representation, with the same rearrangement of coordinates.
The composition property gives an \(H\)-action.
If \(g\) fixes the factors, (10) proves (3).
If \(g\) permutes them with \(l<r\) cycles including singletons, there are at most \(|Y|^l\) fixed tuples, since one entry on each cycle determines all others.
The absolute normalized trace of a lift is at most \((\dim V_1)^{l-r}\).
Indeed the usual trace factors over cycles into the traces of the products of the unitary maps along each cycle, by summing diagonal entries in tensor product bases.
Each such trace has absolute value at most \(\dim V_1\).
Thus the moved fraction is at least \(1/2\) and \(L_V(g)\ge3/4\).
This establishes (3) with absolute constants in all cases.

### Arbitrary finite unitary groups

Take a finite group \(G\le U(V)\).
Choose an orthogonal decomposition into the maximum possible number of nonzero blocks permuted by \(G\).
The image of the stabilizer on each block is irreducible and primitive.
Otherwise a finer orthogonal decomposition there, transported to the entire orbit of the block, contradicts maximality.
The unordered refinement is independent of the chosen transporter because the stabilizer permutes its pieces.
Let \(w_B=\dim B/\dim V\) for a block \(B\), and define
\[
 p(g)=\sum_{gB\ne B} w_B+\sum_{gB=B}w_B L_B(g|_B).
\]
There exists a finite \(G\)-set \(\Omega\) such that \(q_\Omega(g)\asymp p(g)\) for every \(g\).
For each orbit choose a base block \(B_0\) and transporters \(t_B B_0=B\).
Place over every block in the orbit the same set \(X\) from (3) for the projective image of the stabilizer on \(B_0\).
Define
\[
      g(B,x)=\bigl(gB,\,(t_{gB}^{-1}g t_B)|_{B_0}\, x\bigr)
\]
using the action on \(X\) through that projective image.
The transporters cancel in products, giving an action.
Take enough copies of each orbit construction that the total number of points over \(B\) equals \(M\dim B\) with \(M\) common to all orbits, for instance a common multiple of the sizes \(|X|\).
The moved fractions over fixed blocks satisfy (3), and over moved blocks they equal one.
This proves the comparison.
The action kills global scalars.

Let \(\mathcal A\) be the abelian group of unitaries scalar on each block.
The squared distance to \(\mathcal A\) is the sum of the optimized block costs in (2) over fixed blocks with weights \(w_B\), plus twice the weight of moved blocks by orthogonality.
Thus
\[
       p(g)\le\inf_{a\in\mathcal A}\|g-a\|_2^2\le2p(g)
       \qquad(g\in G).
       \tag{11}
\]
In particular \(q_\Omega(g)\le C\|g-I\|_2^2\) for an absolute \(C\).
For a finite subgroup of \(PU(V)\), apply this construction to the finite determinant-one lift.
The action descends and (11) gives the same upper estimate with distance to the scalar circle.

Apply the construction at every coordinate.
The upper estimate gives a well-defined homomorphism (1).
Every element of its kernel has representatives at distance tending to zero along \(\omega\) from the respective groups \(\mathcal A_i\), by the other direction of the comparison and (11).
For any two such elements their representatives have commutators tending to the identity, by choosing the commuting block scalars at each coordinate and using the triangle inequality and unitary invariance.
This proves that the kernel is abelian, also for the projective variant.

### Sofic images and the common involution

The target of (1) is sofic.
Indeed, in any finitely generated subgroup lift the marked generators to sequences of permutations.
For each finite list of word tests the nonidentity words have positive limiting moved fractions along \(\omega\), and the trivial words have zero limiting moved fractions.
Take a fixed Cartesian power large enough that the limiting fixed fractions of the nonidentity words in that power are arbitrarily small.
Those of the trivial words remain one.
Choosing one coordinate after this choice of power gives the [finite tests for soficity](../audits/literature/BS15/Yin_U001.md#bs15-u001).
This argument works regardless of the index set, with soficity of an arbitrary group tested on its finitely generated subgroups.
Composing a homomorphism out of \(\Gamma\) with (1) therefore kills \(S\).
Its image before composition is abelian on \(S\).

For the [presentations of C647](Yin_C_A0647_v1.md#a-computable-list-of-presentations) every homomorphism to a group satisfying \(D\) is trivial.
In particular all sofic images are trivial by the [sofic determinant theorem](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
Each presentation defines a perfect group since it is generated by images of copies of \(A_7\).
Thus every homomorphism to the source of (1) has abelian image and is trivial.
If the exact finite-image tests had infimum zero, a sequence with relator errors tending to zero would give precisely such a homomorphism along any free ultrafilter on the positive integers.
The common involution has trace zero in these tests and squared distance two from the identity, a contradiction.
In fact, for arbitrary tuples generating finite coordinate groups and satisfying the relators with errors tending to zero, each generator must tend to the identity.
Otherwise restrict to a subsequence on which the distance for that generator stays bounded below.
No exactness of individual tables is needed for this last implication.

### Lifting the small projective elements

We use (2), the alternating group estimate (4) and the primitive case analysis proving (3).
In addition to the permutation action of (3), a finite irreducible primitive \(H\le PU(V)\) admits a finite subgroup \(P\le U(V)\) with the following properties for absolute constants \(\delta>0\) and \(C\ge1\).

* \(P\) is normalized by all unitary lifts of \(H\) and has trivial intersection with the scalar circle.
* Every lift of every \(h\in H\) with \(L_V(h)<\delta\) belongs to \(\mathbb T P\).
* For every \(a\in P\), \(r_V(a)\le C L_V(a)\).

The group \(P\) need not lie in the original finite linear group.
We first treat the case of a simple normal subgroup acting irreducibly.
The cases with a uniform lower bound for \(L_V(h)\) on nonidentity elements allow \(P=\{I\}\).
It remains to consider \(S=A_n\triangleleft H\), \(n\ge13\).
The centralizer of \(S\) in \(H\) is trivial by the scalar commutator argument following (6).
By [Wilson, Theorem 2.3, p. 18](../literature/pdf/Wil09--chapter-2.pdf#page=8) conjugation therefore identifies \(H\) with \(A_n\) or \(\mathfrak S_n\), with \(S\) acting by inner automorphisms.

Let \(u\) again be a double transposition.
For every nonidentity \(s\in H\),
\[
                            L_V(u)\le16 L_V(s).
                            \tag{13}
\]
In fact, the construction for (4) applies also when \(s\) is odd.
If \(m(s)\ge12\), the involution \(w=[s,v]\) constructed there lies in \(S\), and \(u\) is a product of two \(S\)-conjugates of \(w\).
If \(m(s)<12\), the same holds with the three-cycle commutator used there in place of \(w\).
Now \(\sqrt{L_V}\) is subadditive under multiplication by (2), proving (13).

If \(L_V(u)\ge1/100\), (13) gives the requisite gap.
Otherwise each product of two adjacent-generator transpositions, meaning any \(s_i s_j\) with \(s_i=(i,i+1)\), is the identity, a double transposition or a three-cycle.
It has \(L_V<4/100\) since every three-cycle is a product of two double transpositions.
Any lift of one of these elements has eigenvalues in a scalar translate of the second or third roots of unity.
For eigenvalues \(\lambda_i\) with relative multiplicities \(p_i\),
\[
  2L_V=\sum_{i,j}p_i p_j|\lambda_i-\lambda_j|^2
        \ge3\Big(1-\sum_i p_i^2\Big)
        \ge3(1-\max_i p_i).
\]
There is thus a unique lift \(T(s_i s_j)\) with fixed space of relative dimension greater than \(9/10\).
We include \(T(1)=I\).

Read any even word in the \(s_i\) from left to right in consecutive pairs and multiply these lifts.
The result depends only on the represented permutation.
Indeed the [Coxeter presentation of \(\mathfrak S_n\), Wilson (2.16), p. 31](../literature/pdf/Wil09--chapter-2.pdf#page=21) has the relations
\[
             s_i^2=1,\qquad (s_i s_j)^2=1\ (|i-j|>1),\qquad
             (s_i s_{i+1})^3=1.
\]
Inserting or deleting a relator or its reverse suffices to pass between words representing the same permutation, since the generators are involutions.
Every such relator has even length at most six.
An insertion at a pair boundary adds at most three pairs.
An insertion inside a pair replaces that pair by at most four pairs.
The old and new local products represent identical projective matrices and fix a common nonzero vector, since at most five fixed spaces of relative codimension below \(1/10\) are involved.
They agree exactly.
Concatenation of even words respects pairing, so this gives an ordinary unitary lift \(\rho\) of the \(S\)-action.

If \(H=\mathfrak S_n\), choose a lift \(U\) of a transposition \(\tau\) with \(U^2=I\).
For \(s\in S\) the two matrices \(U\rho(s)U^{-1}\) and \(\rho(\tau s\tau^{-1})\) differ by a scalar.
These scalars give a character of \(S\), hence are all one.
Thus \(\rho\) extends to \(H\) by setting \(\rho(\tau)=U\).
Choose its sign so that \(\operatorname{tr}(U)\ge0\).
In both cases set \(P=\rho(H)\).
This is finite, is normalized by all lifts, and projects bijectively to \(H\).

We check the required rank comparison.
Put \(t=1-\operatorname{tr}(\rho(u))\) as in (4), applied to the irreducible restriction of \(\rho\) to \(S\).
For any involution \(w\in S\) that is a product of a positive even number of disjoint transpositions,
\[
 \operatorname{tr}(\rho(w))\ge-1/3,\qquad
 L_V(w)\ge\tfrac23\bigl(1-\operatorname{tr}(\rho(w))\bigr).
\]
Indeed, grouping the transpositions in pairs, on each four letters take the three double transpositions.
Their simultaneous products over the groups of four give the three conjugate nonidentity elements of a Klein four-group containing \(w\).
The group average is a projection of nonnegative trace.
For \(s\in H\) moving \(m\ge12\) letters, the commutator \(w\) in (13) moves \(8\lfloor m/12\rfloor\ge m/3\) letters.
Using (4) on \(w\) and \(L_V(w)\le4L_V(s)\) gives
\[
                         L_V(s)\ \ge\ c\min(1,mt)
                         \tag{14}
\]
for an absolute \(c>0\).
For \(0<m<12\), (13) and the same Klein four-group estimate on \(u\) prove (14), reducing \(c\) if necessary.

For \(s\in A_n\), the decomposition into at most \(m\) double transpositions gives \(r_V(\rho(s))\le mt/2\).
For the symmetric group let \(\alpha\ge0\) be the normalized trace of a transposition in \(\rho\).
The expected normalized trace of the product of two independently uniform transpositions is \(\alpha^2\) by irreducibility.
The probability that they meet is at most \(4/n\), and when disjoint the normalized trace is \(1-t\).
Therefore
\[
              1-\alpha\le1-\alpha^2\le t+8/n\le9t,
\]
using \(nt\ge1\) from the proof of (4).
A product of at most \(m\) transpositions thus has normalized rank distance at most \(9mt/2\).
Together with the trivial upper bound one, (14) gives \(r_V(a)\le C L_V(a)\) on \(P\).

### Combining the lifts

Use the tensor factor construction proving (3).
At dimension one and in the abelian minimal normal subgroup case take \(P=\{I\}\), using the gap there.
For a tensor product without permuted factors take the image of the product of the chosen \(P_j\) by tensor multiplication.
It is normalized by all lifts and meets the scalar circle trivially since a scalar tensor of unitaries has only scalar factors.
A product with small \(L\) has every factor small because \(L=1-\prod_j(1-L_j)\).
For products \(a=\bigotimes_j a_j\) with \(a_j\in P_j\), their tensor product of fixed spaces is fixed so
\[
       r_V(a)\le 1-\prod_j(1-r_{V_j}(a_j))\le C L_V(a)
\]
by (10).
When the simple factors are permuted, use the same subgroup on each copy after the identifications with \(V_1\) used in (3).
This gives normalization under all lifts, because all factor maps then act through \(H_1\).
An element moving factors has \(L\ge3/4\), so small \(L\) need only be tested on the subgroup fixing the factors.
These constructions use a common \(\delta\) chosen below all the absolute gaps above and preserve the constant \(C\).

### Both metrics on a single monomial representation

Let \(G\le U(V)\) be finite irreducible primitive and apply the preceding construction to its projective image.
The group \(J=PG\) is finite and \(P\triangleleft J\).
Write \(Q=J/P\) and let \(Z\le Q\) be the image of the scalars in \(J\).
It is central and its elements lift uniquely to scalars in \(J\) since \(P\) contains no nonidentity scalar.
Write \(\chi:Z\to\mathbb T\) for this scalar character.
On the basis indexed by \(Q/Z\) choose representatives \(t_x\in Q\) and put
\[
             R(h)e_x=\chi(t_{hx}^{-1}h t_x)e_{hx},\qquad h\in Q.
\]
This defines a monomial representation by cancellation of the transporters.
Its trace is zero outside \(Z\), and on \(Z\) it acts by \(\chi\).

Pull \(R\) back to \(G\) and tensor it with the permutation representation of (3) pulled back to \(G\), adding to the permutation set as many fixed points as it originally had points before taking the tensor product.
Call the resulting representation \(M\).
The enlarged permutation set has moved fraction \(q(g)\asymp L_V(g)\) and \(q(g)\le1/2\).
The monomial entries different from zero are roots of unity.
If \(g\notin\mathbb T P\), its class in \(Q\) is outside \(Z\), so \(M(g)\) has trace zero.
Also \(L_V(g)\ge\delta\).
For any unitary \(b\),
\[
            L(b)\le\|b-I\|_2^2\le4r(b)\le4 .
            \tag{15}
\]
Thus (12) holds in this case for every phase \(z\).

If \(g=\lambda a\), \(|\lambda|=1\), \(a\in P\), then \(\lambda I\in J\) and \(M(g)\) is \(\lambda\) times a permutation matrix with moved fraction \(q(g)\).
Write \(\beta=z\lambda\).
Then
\[
        \|zM(g)-I\|_2^2=2q(g)+(1-q(g))|\beta-1|^2
                          \asymp L_V(g)+|\beta-1|^2 .
\]
This is comparable to \(\|\beta a-I\|_2^2\), by the triangle inequality in both directions, since
\[
       \|a-I\|_2^2\le4r_V(a)\le4C L_V(g),\qquad
       L_V(g)\le\|\beta a-I\|_2^2 .
\]
For \(\beta=1\) the permutation rank is between \(q(g)/2\) and \(q(g)\), by counting cycles, whereas \(L_V(a)/4\le r_V(a)\le C L_V(a)\).
For \(\beta\ne1\) the monomial rank distance is at least \(1-q(g)\ge1/2\), by the fixed letters.
Also
\[
       1=r_V(\beta I)\le r_V(\beta a)+r_V(a)
                           \le (1+4C)r_V(\beta a).
\]
This proves (12) for primitive groups.

For an arbitrary finite \(G\le U(V)\), choose the maximal block decomposition used for (11).
In each orbit transport the monomial representation of the base block stabilizer as in the construction of \(\Omega\), with direct sums of spaces over blocks in place of disjoint unions.
Use sufficiently many copies so that each new block has dimension \(M_0\dim B\) with \(M_0\) independent of the block.
The homomorphism property again follows by transporter cancellation.
For every \(z\) the contributions of fixed blocks to both sides of (12) compare by the result for primitive groups.
On moved blocks both squared Hilbert–Schmidt costs are twice their total relative dimension.
The rank costs there are between half and all of that relative dimension, since on any cycle of length \(l\ge2\) a fixed vector is determined by one block coordinate.
Summing with the block weights proves (12) in general.

### Consequences for approximations

For \(g\) scalar (12) with \(z=g^{-1}\) interpreted as a phase gives \(M(g)=gI_W\) with the same phase.
Applying (12) to the finite determinant-one lift of a projective group and taking the infima over \(z\) proves the projective assertions for \(M\).
For the rank distance on \(G\le U(V)\), use the [phase action in C467](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) on the monomial basis vectors multiplied by all roots of unity of a common order containing every phase.
The moved fraction counts moved coordinate lines and fixed lines with nonidentity phase.
It is between \(r_W(M(g))\) and \(2r_W(M(g))\) by the same cycle count.
For a projective group use its ordinary action on \(\operatorname{End}(V)\) by conjugation.
If the relative eigenvalue multiplicities of a lift are \(p_i\), the rank distance of its conjugation is
\[
          1-\sum_i p_i^2\asymp 1-\max_i p_i ,
\]
since \((\max_i p_i)^2\le\sum_i p_i^2\le\max_i p_i\).
The latter is the projective rank distance.
Finite complex linear groups can be made unitary by averaging an inner product without changing ranks, also after a finite determinant-one lift in the projective case.
This proves the permutation assertions, hence the soficity assertion by embedding in the target of (1).

The two-sided Hilbert–Schmidt estimates induce embeddings on metric ultraproducts.
If normalized traces converging to the regular trace are wanted for ordinary unitary models, take the direct sum of each new monomial action with an identity action of the same size, then tensor powers.
Indeed for any unitary with normalized trace \(b\),
\[
         |(1+b)/2|^2\le(1+\Re b)/2.
\]
On each fixed finite word test, positive lower distance from the identity on the nonidentity words therefore suffices to make the absolute traces arbitrarily small by choosing a fixed power.
The identity words still converge to the identity with this power.
Taking increasingly accurate tests gives the required monomial models.
The reverse implication holds by inclusion.
Conversely, from trace convergence on a marking the square distance to the identity tends to zero on every word in the kernel and to two on the other words, giving the required ultraproduct embedding along any free ultrafilter.

Finally let \(\rho_j\) be finite-image unitary representations of \(F_d\).
All eigenvalues belong to \(K_j=\mathbb Q(\zeta_{|\operatorname{im}\rho_j|})\), regardless of the matrix entries.
For a set \(E_j\) of embeddings of relative size at least \(c>0\), let \(b_j(w)\) be the mean over \(E_j\) of the images of the normalized trace of \(\rho_j(w)\).
For any eigenvalue \(\xi\ne1\), the product over all embeddings of \(|1-\sigma(\xi)|^2\) is at least one by the [integral norm argument in C467](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace), and each factor is at most four.
Hence the geometric mean over \(E_j\) is at least \(4^{-(1-c)/c}\).
By the arithmetic mean inequality and summation over the eigenvalues,
\[
      \tfrac12\,4^{-(1-c)/c}\,r(\rho_j(w))
          \le 1-\Re b_j(w) \le 2r(\rho_j(w)).
          \tag{16}
\]
This uses only the eigenvalues, without a common field of definition of the representing matrices.
If \(b_j\to\mathbf 1_{\ker\pi}\), then ranks tend to zero on the kernel and are bounded away from zero at each fixed nonkernel word.
The rank comparison with permutations and the Cartesian power argument after (11) give soficity.
Conversely the permutation models of a sofic group have rational normalized traces, unchanged by any averaging.
This proves the Galois criterion.
More generally, (16) needs a positive lower density only for identity words, separately for each such word, if nonidentity words already stay separated in the given unitary models.

### Sources and limits

The search on 15 December 2026 UTC covered [C619](Yin_C_A0619_v1.md#statement), [C645](Yin_C_A0645_v1.md#statement), [C647](Yin_C_A0647_v1.md#statement), related local literature and public searches for finite-image hyperlinear approximations, primitive linear groups of small deviation, character ratios, and products of conjugates with prescribed support in alternating groups.
The search supplied the inputs below, without establishing priority or a conclusion about arbitrary unitary groups.

For [Robinson, second edition, 3.3.15–16, pp. 87–88](../literature/pdf/Rob96.pdf#page=104), the statements and the proof of 3.3.15(ii) were checked.
The minimal normal subgroup is finite, so the existence condition in 3.3.15(ii) holds.
The [representation results 8.1.2–5, pp. 216–219](../literature/pdf/Rob96.pdf#page=233) apply to the indicated finite groups and their ordinary complex representations, including the lifts.
I checked the statements and the arguments for decomposition, permutation of isotypic components and scalar intertwiners.
Passing between right and left actions by inversion preserves the invariant subspaces.
These results are accepted here without a separate audit of their preceding lemmas.

For Duyan, Halasi and Podoski I checked [Definition 2.3, p. 3](../literature/pdf/DHP20--arxiv-v1.pdf#page=3), [Theorem 3.1 and the proof of Corollary 3.3, p. 5](../literature/pdf/DHP20--arxiv-v1.pdf#page=5) in arXiv:1903.00692v1.
I accept their bound \(\operatorname{mr}(S)\le19/20\) for nonalternating finite nonabelian simple groups at the level of their character statement.
They give a bound below \(0.54\) for the sporadic groups, and for groups of Lie type the stated maximum for field size \(r>9\) is at most \(9/10\), with \(19/20\) for \(r\le9\).
The application uses ordinary complex characters of the simple group in (6), without a coprime linear realization over a finite field.
I did not recheck the character-table computations, Gluck's estimates or the classification used in their combination.
[Guralnick and Tiep, published edition, Proposition 2.22, p. 621](../literature/pdf/GT12b--published.pdf#page=17) also record the bound, citing Gluck and Magaard.
This is a secondary comparison.
I checked the statement and the use on [p. 638](../literature/pdf/GT12b--published.pdf#page=34), without reviewing the proof of their main theorem or consulting the full paper of Gluck and Magaard.
The [tensor argument in Lemmas 2.24–25, pp. 622–623](../literature/pdf/GT12b--published.pdf#page=18) gives the factor and trace mechanism used explicitly above.

[Ellis, Hachtman, Schneider and Thomas, author version, Proposition 2.4, pp. 3–4](../literature/pdf/EHST08--author.pdf#page=3) relate bounded ratios of supports to normal generation in an algebraic ultraproduct of alternating groups.
I checked their formulation, the reduction in Lemma 2.7 and the attribution on p. 2 to Allsup and Kaye.
The finite calculation for (4) is given directly and does not rely on their covering inputs.
See [EHST08 U001](../audits/literature/EHST08/Yin_U001.md#ehst08-u001) on the distinction between the two ultraproducts.

The result gives an abelian kernel over a sofic quotient.
It does not prove permanence of \(D\) for such extensions.
For example, the [nonsofic group of C467](Yin_C_A0467_v1.md#statement) has finite-image monomial models converging to the pulled-back regular trace.
These give an embedding in a source of (1), since identity words have squared distance tending to zero and nonidentity words have squared distance tending to two.
Thus one cannot generally replace the conclusion by soficity of every subgroup of the source of (1).

### Additional inputs and scope

I checked the statement and point stabilizer argument of [Wilson, 2009, §2.4.1, Theorem 2.3](../literature/pdf/Wil09--chapter-2.pdf#page=8), and the [Coxeter presentation (2.16) and its proof, pp. 31–32](../literature/pdf/Wil09--chapter-2.pdf#page=21).
I accept both results for \(n\ge13\).
The argument uses only the automorphism group and the bounded even lengths of those defining relations.
No classification of central covers is needed.
The comparison on 15 December 2026 UTC used [C467](Yin_C_A0467_v1.md#statement), [C641](Yin_C_A0641_v1.md#a-criterion-involving-only-relators-at-the-other-embeddings) and searches for rank approximations by finite complex linear groups, finite-image monomial approximations, and presentations and automorphisms of alternating groups.
The resulting criterion imposes a finite-image condition at each coordinate.
It leaves open the sign of the omitted-zero logarithm under a single chosen family of characters in unbounded degree, including the example of C467.

## Current assessment

[Selected decision](#decision-reviewed-finite-unitary)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:05 |
| status | open |
| reason | The model comparison uses a finite permutation action on primitive factors and compatible scalar lifts on small projective elements. Both metrics, all uniformity assertions and the consequences for finite-image tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Abelian kernel, the finite table gap, one monomial representation for all phases, normalized rank and Hilbert–Schmidt distances, and both averaged trace tests. |
| argument | [Argument](#argument) | Equations (1)–(16), including the alternating character bounds, primitive factor reductions, the two lift constructions, transport to blocks, and the approximation consequences. |
| dependency | [Duyan, Halasi and Podoski, Theorem 3.1](../literature/pdf/DHP20--arxiv-v1.pdf#page=5) | Ordinary maximal character ratios outside alternating type for nonabelian simple groups, with the estimate from the proof of Corollary 3.3. |
| dependency | [Robinson, 3.3.15–16](../literature/pdf/Rob96.pdf#page=104) | Structure of finite characteristically simple groups. |
| dependency | [Robinson, 8.1.2–5](../literature/pdf/Rob96.pdf#page=233) | Decomposition of representations of finite groups, isotypic components, scalar intertwiners. |
| dependency | [Wilson, Theorem 2.3](../literature/pdf/Wil09--chapter-2.pdf#page=8) | Automorphisms of alternating groups of degrees at least thirteen. |
| dependency | [Wilson, (2.16)](../literature/pdf/Wil09--chapter-2.pdf#page=21) | Coxeter relations with even length at most six. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Finite permutation word tests for soficity. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic groups satisfy the determinant bound. |
| dependency | [C647](Yin_C_A0647_v1.md#a-test-with-exact-finite-group-representations) | Common involution test and absence of nontrivial homomorphisms to groups satisfying the bound. |
| dependency | [C467](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) | Cyclotomic norm and permutation action on phases. |
| dependency | [C467, example](Yin_C_A0467_v1.md#statement) | Nonsofic group and monomial models for the limitation of the conclusion. |
| support | [C619](Yin_C_A0619_v1.md#an-irreducible-action-with-a-system-of-imprimitivity) | Transport on an orbit of blocks. |
| support | [C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Earlier permutation and projective count obstruction. |
| support | [Guralnick and Tiep, pp. 621–623](../literature/pdf/GT12b--published.pdf#page=17) | Tensor structure and trace along cycles, and the secondary comparison to Gluck and Magaard's bounds. |
| support | [Ellis, Hachtman, Schneider and Thomas](../audits/literature/EHST08/Yin_U001.md#ehst08-u001) | Comparison with the support order in the algebraic ultraproduct. |

### Decision reviewed-finite-unitary

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:12 |
| status | proved |
| reason | The review checks the uniform comparison of both metrics, the abelian kernel, the exact finite-image gap and the Galois criterion. For the last variant after (16) positive density is needed for each kernel word, while nonkernel words must already be separated. No conclusion assumes approximation by finite images for arbitrary hyperlinear groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Abelian kernel, the finite table gap, one monomial representation for all phases, normalized rank and Hilbert–Schmidt distances, and both averaged trace tests. |
| argument | [Argument](#argument) | Equations (1)–(16), including the alternating character bounds, primitive factor reductions, the two lift constructions, transport to blocks, and the approximation consequences. |
| dependency | [Duyan, Halasi and Podoski, Theorem 3.1](../literature/pdf/DHP20--arxiv-v1.pdf#page=5) | Ordinary maximal character ratios outside alternating type for nonabelian simple groups, with the estimate from the proof of Corollary 3.3. |
| dependency | [Robinson, 3.3.15–16](../literature/pdf/Rob96.pdf#page=104) | Structure of finite characteristically simple groups. |
| dependency | [Robinson, 8.1.2–5](../literature/pdf/Rob96.pdf#page=233) | Decomposition of representations of finite groups, isotypic components, scalar intertwiners. |
| dependency | [Wilson, Theorem 2.3](../literature/pdf/Wil09--chapter-2.pdf#page=8) | Automorphisms of alternating groups of degrees at least thirteen. |
| dependency | [Wilson, (2.16)](../literature/pdf/Wil09--chapter-2.pdf#page=21) | Coxeter relations with even length at most six. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Finite permutation word tests for soficity. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic groups satisfy the determinant bound. |
| dependency | [C647](Yin_C_A0647_v1.md#a-test-with-exact-finite-group-representations) | Common involution test and absence of nontrivial homomorphisms to groups satisfying the bound. |
| dependency | [C467](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) | Cyclotomic norm and permutation action on phases. |
| dependency | [C467, example](Yin_C_A0467_v1.md#statement) | Nonsofic group and monomial models for the limitation of the conclusion. |
| support | [C619](Yin_C_A0619_v1.md#an-irreducible-action-with-a-system-of-imprimitivity) | Transport on an orbit of blocks. |
| support | [C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Earlier permutation and projective count obstruction. |
| support | [Guralnick and Tiep, pp. 621–623](../literature/pdf/GT12b--published.pdf#page=17) | Tensor structure and trace along cycles, and the secondary comparison to Gluck and Magaard's bounds. |
| support | [Ellis, Hachtman, Schneider and Thomas](../audits/literature/EHST08/Yin_U001.md#ehst08-u001) | Comparison with the support order in the algebraic ultraproduct. |
| dependency | [C647, presentations](Yin_C_A0647_v1.md#a-computable-list-of-presentations) | Persistence of a negative certificate in every nontrivial image. |
| support | [Robinson, 3.2.1](../literature/pdf/Rob96.pdf#page=88) | Simplicity of alternating groups in the degrees used. |
| support | [C467, central characters](Yin_C_A0467_v1.md#selected-characters) | Induced central character formula. |
| support | [Burton, Section 3](../literature/pdf/Bur26.pdf#page=3) | Monomial action on representatives of cosets of a central subgroup. |
| support | [Pestov, Theorem 3.5](../literature/pdf/Pes08.pdf#page=8) | Amplification of permutation separation. |
| support | [Ozawa, Proposition 7.1](../literature/pdf/Oza04--arxiv-v2.pdf#page=23) | Trace amplification by a direct sum followed by tensor powers. |
| review | [R609](../audits/reviews/Yin_R_A0609_v1.md#finding) | Independent assessment of the whole statement and argument, uniform constants, projective versions and the two metrics. |
