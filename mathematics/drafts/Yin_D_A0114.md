---
author: Yin
---

# Kernels concentrating on a short interval of character ratios

The [two-coordinate determinant argument](../claims/Yin_C_A0672_v1.md#statement) and [expansion bound](../claims/Yin_C_A0674_v1.md#statement) have separate assessments.
The present working estimates test auxiliary variables and the exact graphs on groups of prime power order.

A delegated researcher for Yin investigated the [interval in S39](../strategies/Yin_S_A0039.md#short-intervals-of-character-ratios) on 15 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The aim was to detect the interval even when the labels act by an expanding family on the plane and the acting group has an arbitrary kernel.
We show that a kernel with a bounded number of terms cannot do this in any semidirect product of the plane by a group of automorphisms, allowing a nonfaithful action.
Even the kernel of a system with auxiliary variables satisfies the same estimate when the internal labels admit small Følner sets in the linear action.
The labels on the variables being tested are unrestricted.
The key point is that on the interval, terms corresponding to different cosets of a triangular subgroup cannot cancel except on a part of negligible dimension.

## Statement

Take a sequence of discrete groups \(G\) containing \(A=\langle x,z\rangle\cong C_p^2\), with \(p\) prime tending to infinity.
Write \(\tau\) for the group trace on the left group von Neumann algebra \(\mathcal N(G)\), and \(\operatorname{tr}\) for its sum on matrix diagonals.
Rank means the trace of the range projection.
For \(1\le k<p\) set \(I=\{0,\ldots,k-1\}\), \(u=k/p\) and assume
\[
                        u\rightarrow0,\qquad u\log p\rightarrow\infty .
\]
Let \(Q\in\mathbb C A\) be the projection of the characters with \(z\ne1\) and \(x=z^i\) for some \(i\in I\), using the generator names also for their values.
Write \(q=\tau Q=u(1-1/p)\) and \(Q_n=\operatorname{diag}(Q,\ldots,Q)\) on \(n\) coordinates.
Let \(C=C_G(A)\) and suppose that for one fixed \(l\ge1\)
\[
                     A\not\subseteq C^{(l)},                            \tag{1}
\]
where \(C^{(0)}=C\) and \(C^{(j+1)}=[C^{(j)},C^{(j)}]\).

Let \(B,D\) be matrices over \(\mathbb C G\) of sizes \(m\)-by-\(n\) and \(m\)-by-\(h\), with the sizes and total numbers of terms bounded independently of the sequence index.
All the complex coefficients and group labels can vary.
Take \(U=L^0(\mathcal N(G))\), the ring of affiliated operators, and define the projection \(F\) by
\[
          F U^n=\{v\in U^n:\ Bv+Dw=0\text{ for some } w\in U^h\}.
                                                                      \tag{2}
\]
Equivalently, \(F=\pi_{\ker(EB)}\) with \(E=\pi_{\ker D^*}\), because \(D U^h=(1-E)U^m\) by inversion on the support.
This convention takes the appropriate closed range projection without assuming that a coordinate image of a Hilbert space kernel is closed.
By the [graph equations in C516](../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails), any projection given by a fixed rational regular expression has the form (2), imposing that its input and output agree.
The choice of this system matters for the hypothesis below.

Then
\[
             \limsup\left(\frac{\operatorname{tr}(F\wedge Q_n)}{q}
                                     -\operatorname{tr}F\right)\le0           \tag{3}
\]
in each of the following cases.

1. There are no auxiliary variables, so \(F=\pi_{\ker B}\).
   Here \(A\) need not be normal.
2. The subgroup \(A\) is normal and the auxiliary matrix \(D\) satisfies the following condition.
   One may permute its rows and columns, multiply rows on the left and columns on the right by group elements, and split the resulting matrix into rectangular diagonal blocks.
   In each block let \(S\) be the set of images of its group labels under conjugation on \(A\), in \(\mathrm{GL}_2(\mathbb F_p)\).
   For every \(\varepsilon>0\) there is a constant \(M_\varepsilon\) such that at every sufficiently large index each block admits a nonempty set \(V\subseteq\langle S\rangle\) with
   \[
        |V|\le M_\varepsilon,\qquad
                    |sV\triangle V|\le\varepsilon |V|\quad(s\in S).           \tag{4}
   \]
   No such condition is imposed on the union of the sets of different blocks.

Condition (4) includes blocks acting through groups of uniformly bounded derived length and tuples with an amenable marked limit, by the finite set argument below.
For example one may normalize the labels on a spanning forest of the bipartite graph of the rows and columns of \(D\), with one edge for each term.
Starting at a root and proceeding along the tree, choose the new row or column multiplier at each step to make that edge label the identity.
Thus (4) applies if each component has at most one edge outside the forest.
The unnormalized labels can generate a group with no small Følner sets.

For \(G=A\rtimes\Gamma\) the centralizer is the direct product of \(A\) with the kernel of the action of \(\Gamma\), so (1) holds with \(l=1\).
In particular, for all such actions, (3) excludes the [two trace inequalities of C672](../claims/Yin_C_A0672_v1.md#statement) for scalar projections of either kind above.
It already excludes positive relative mass on the interval whenever \(\tau F\rightarrow0\), regardless of the rate.
For direct kernels in arbitrary overgroups a successful sequence would require \(A\subseteq C^{(l)}\) eventually for every fixed \(l\), by applying the result on a subsequence.
The coefficient of \(\operatorname{tr}F\) in (3) is sharp, even for scalar projections of trace one half, by taking a direct product with \(C_2\) and the kernel of \(1\) minus its generator.

## Almost disjoint translates of the interval

Put
\[
                H=N_G(A)\cap N_G(\langle z\rangle).
\]
We claim that uniformly for \(g\notin H\),
\[
                         \tau(QgQg^{-1})=O(u^2).                       \tag{5}
\]
Use the Fourier coefficients from [C674, after (7)](../claims/Yin_C_A0674_v1.md#actions-on-sets).
The coefficient at the identity is \(q\) and every other coefficient is at most \(1/p\) in absolute value.
Indeed \(Q=\sum_{i\in I} E_{\langle xz^{-i}\rangle}-k E_A\), with \(E_L\) denoting the average over \(L\).
For \(g\notin N_G(A)\) the intersection of the supporting groups has at most \(p\) elements, so the trace is at most \(q^2+1/p\).

For \(g\in N_G(A)\setminus H\), the action on the ratios of character exponents is a fractional linear transformation not fixing infinity.
In fact the line at infinity consists of characters trivial on \(\langle z\rangle\).
Thus the transformation has the form \(i\mapsto a+b/(i-c)\) with \(b\ne0\).
The trace is \((p-1)/p^2\) times the number of \(i,j\in I\) satisfying \((i-c)(j-a)=b\).
For any two translates \(I_1,I_2\) of \(I\) the number of pairs \(v\in I_1,w\in I_2\) with \(vw=b\) is
\[
                     (p-1)k^2/p^2+O(p^{3/4}\log^2 p).
\]
This suffices since \(p^{-1/4}\log^2 p=o(u^2)\).

We give the fourth moment count directly.
For attribution compare [Heath-Brown, indexed pp. 381–382, (2)–(3)](../audits/literature/HB00/readme.md#yin), with the original retrieval limit recorded there.
Write \(\mathrm e_p(t)=\exp(2\pi\mathrm i t/p)\).
The sums \(S(r,s)=\sum_{v\ne0}\mathrm e_p(rv+s/v)\) on \(\mathbb F_p\) satisfy
\[
                     \sum_{r,s}|S(r,s)|^4\le 3p^2(p-1)^2 .
\]
By orthogonality the left side is \(p^2\) times the number of two ordered pairs of nonzero elements with equal sums and equal sums of reciprocals.
For a nonzero common sum the product is determined, leaving at most two choices of the second pair, and for sum zero there are \((p-1)^2\) possibilities in total.
Each nonzero frequency pair has \(p-1\) distinct rescalings \((tr,s/t)\) giving the same sum.
Therefore \(|S(r,s)|\le 3^{1/4}p^{3/4}\) away from \((0,0)\).
The normalized Fourier coefficients of each interval have sum of absolute values \(O(\log p)\), since the geometric sum at frequency \(1\le r<p\) divided by \(p\) has modulus at most \(1/(2\min(r,p-r))\).
Expand the two interval indicators in \(\sum_{v\ne0}\mathbf1_{I_1}(v)\mathbf1_{I_2}(b/v)\).
The zero frequencies give the displayed main term and the others give the error just claimed.

## Splitting a column of operators into cosets

First allow a bounded number of terms in a matrix \(T\) on \(n\) inputs.
For nonnormal \(A\) use scalar coefficients.
For normal \(A\) we also permit each term to be \(g b\) with \(g\in G\) and \(b\in\mathcal N(K)\), where \(K=C^{(l)}\).
In both cases \(K\) is normal in \(H\), and for normal \(A\) it is normal in \(G\).
Its elements commute with \(Q\).

Group the terms according to the distinct left cosets \(g_i H\), writing
\[
                         T=\sum_i g_i T_i .
\]
Every coefficient of \(T_i\) is a sum of products \(a b\) with \(a\in H\) and \(b\in\mathcal N(K)\).
Write \(F_T=\pi_{\ker T}\), and let \(F'\le F_T\) be the common kernel projection of the \(T_i\).
Then
\[
         \operatorname{tr}(F'\wedge Q_n)
             \ge \operatorname{tr}(F_T\wedge Q_n)-O(u^2).               \tag{6}
\]
The bound does not depend on the norms of the coefficients.

To prove this, in each output coordinate of \(g_iT_i\) take the join of \(gQg^{-1}\) over its terms and take the direct sum \(R_i\) of those joins over the output coordinates.
The projections within each join commute, since the conjugate subgroup \(gAg^{-1}=g_iAg_i^{-1}\) is the same for all terms of the block.
Thus each join is bounded by the sum of its projections, and (5) gives \(\operatorname{tr}(R_iR_j)=O(u^2)\) for \(i\ne j\) by tracial positivity.
Also \(g_iT_i Q_n\) has range under \(R_i\), using the commutation of \(b\) with \(Q\).
Let \(J\) be the addition map from the direct sum of the \(R_i\)-spaces to the output space.
On its domain the diagonal blocks of \(J^*J\) are the identities and the other blocks are the restrictions of \(R_iR_j\).
Hence
\[
          \operatorname{tr}\pi_{\ker J}
          \le\operatorname{tr}((J^*J-I)^2)
          =\sum_{i\ne j}\operatorname{tr}(R_iR_j)=O(u^2),
\]
where the kernel and identity are taken on the indicated domain.
On \(F_T\wedge Q_n\) the map with components \(g_i T_i\) takes values in \(\ker J\).
Its kernel there is \(F'\wedge Q_n\), proving (6) by rank and nullity.

## A compression with the leading coefficient retained

We use the [compression argument of C674](../claims/Yin_C_A0674_v1.md#testing-a-compression), keeping the identity Fourier coefficient separate.
We recall a finite set observation to make the uniformity clear.
For a list of bounded size in a solvable group of bounded derived length, (4) holds with a size bound depending only on those two bounds and \(\varepsilon\).
For an abelian group with \(d\) marked generators, the balls of radius \(a\) have size at most \((2a+1)^d\).
Some two successive sizes have ratio at most \(1+\varepsilon/2\) by a bounded radius, since otherwise exponential growth would exceed this polynomial.
The smaller ball works.

More generally, suppose that a list has a uniformly bounded set as in (4) at tolerance \(\varepsilon/2\) in a quotient and that the kernel is solvable of uniformly bounded derived length.
Pass to the group generated by the list, lift the elements \(b\) of the quotient set to representatives \(t_b\), and use the kernel elements \(t_{\bar s b}^{-1}s t_b\) for the internal steps of the generators \(s\) with images \(\bar s\).
Their number is uniformly bounded.
Given a set \(V_0\) satisfying (4) for those elements at tolerance \(\varepsilon/2\) in the kernel, take the disjoint union of the \(t_b V_0\).
The external steps contribute at most \(\varepsilon/2\) to each relative symmetric difference by the quotient bound, and the internal ones contribute at most \(\varepsilon/2\) by the kernel bound.
Applying this argument with the abelianization as quotient proves the solvable assertion by induction and hence the stated lifting property.
For a list converging to an amenable marked limit, choose a finite [Følner set](../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) there and represent its elements by words.
All equalities and inequalities between them and their generator translates persist eventually, as in [C674](../claims/Yin_C_A0674_v1.md#actions-on-sets).

The quotient \(H/K\) is solvable of uniformly bounded derived length.
Indeed \(H/C\) is a subgroup of the invertible triangular matrices on \(A\), whose diagonal and unitriangular parts are abelian, and \(C/K\) has derived length at most \(l\).
Moreover \(A\) has nontrivial image in \(H/K\) by (1).

Work over \(H\) for \(F'\) and \(Q_n\).
The ranks of these projections and their meet are unchanged in \(G\), by decomposition of the regular representation into right cosets of \(H\).
Represent \(a\in H\) by \(\lambda_{H/K}(\bar a)\otimes\lambda_H(a)\) as in C674.
This faithful normal representation of \(\mathcal N(H)\) preserves the kernel projections in the argument.
For a finite nonempty \(V\subset H/K\) let \(P\) be the projection to the coordinates in \(V\) in the first factor, using diagonal copies on matrix coordinates.
Use \(\operatorname{Tr}\) for the product of the usual trace there and \(\operatorname{tr}\) on the other factor.
Then \(\operatorname{Tr}(P L P)=|V|\operatorname{tr}L\) for every represented bounded square matrix \(L\).

Fix \(\varepsilon>0\) and use (4) for the images of all labels \(a\) in the displayed terms \(a b\) of the \(T_i\).
The size of \(V\) is bounded independently of the sequence index.
Coefficients from \(\mathcal N(K)\) commute with \(P\).
If \(N\) bounds the total number of terms, the product rule and rank subadditivity give a commutator rank at most \(N\varepsilon |V|\) for the stacked matrix with blocks \(T_i\).
By the kernel and compression bounds in [C674, proof of (6)](../claims/Yin_C_A0674_v1.md#testing-a-compression),
\[
                \operatorname{rk}(P F')
                   \le |V|(\operatorname{tr}F'+2N\varepsilon).
\]
Here and below rank in the representation uses \(\operatorname{Tr}\).

For the character projection one has
\[
           \operatorname{Tr}\big((P Q_n P-q P)^2\big)
                               \le n |V|^2/p .                       \tag{7}
\]
Indeed expand the square by Hilbert space orthogonality of group letters as in [C674, (7)](../claims/Yin_C_A0674_v1.md#actions-on-sets).
The identity term has been subtracted, and for each ordered pair of points of \(V\) at most \(p\) elements of \(A\) take the first point to the second, since the image of \(A\) has order at least \(p\).
Each nonidentity coefficient has squared modulus at most \(1/p^2\).

Let \(R\le P\) be the range projection of \(P F'\).
The positive operator \(P(F'\wedge Q_n)P\) is supported on \(R\) and is bounded above by \(P Q_n P\).
Taking traces after compression by \(R\), then using Cauchy–Schwarz and (7), gives
\[
 \begin{split}
 \operatorname{tr}(F'\wedge Q_n)
    &\le |V|^{-1}\operatorname{Tr}(R P Q_n P R)\\
    &\le q(\operatorname{tr}F'+2N\varepsilon)
                           + n\sqrt{|V|/p}.
 \end{split}
\]
For fixed \(\varepsilon\) the last term is \(o(q)\).
Combine this estimate with (6), use \(F'\le F_T\), and finally let \(\varepsilon\) decrease to zero.
This proves (3) for \(F_T\), including the first case of the statement.

## Auxiliary variables

Perform the row and column changes in the statement, making the same row changes on \(B\).
These operations preserve (2), and the number of terms stays bounded.
Write \(\rho:G\rightarrow G/K\) for the quotient, which is available since \(A\) is now normal.
The action map \(G/K\rightarrow\mathrm{GL}_2(\mathbb F_p)\) has kernel \(C/K\).
By the lifting property, the labels in each block of \(D\) also satisfy (4) in \(G/K\).

We claim that for every \(\eta>0\) there is a bounded matrix \(Y\) with
\[
             D^*Y=0,\qquad
             \operatorname{tr}(E-E_0)\le\eta,\qquad
             E_0=\pi_{\overline{\operatorname{ran}Y}} ,             \tag{8}
\]
whose sizes and numbers of terms \(g b\), \(b\in\mathcal N(K)\), are bounded independently of the sequence index at this fixed \(\eta\).
This is a finite section argument as in [C411](../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes).
It is essential that the approximation be from below.

It suffices to do this separately in each diagonal block, dividing the error among the bounded number of blocks and using their direct sum.
For one block keep the notation \(D,E,m,h\), and let \(S\) now denote the list of images in \(G/K\) of all labels of \(D^*\).
Inverting the labels preserves (4).
Choose \(V\) as in (4) with tolerance \(\varepsilon\), and put \(V^+=V\cup S V\).
Thus \(|V^+\setminus V|\le |S|\varepsilon |V|\).
In the decomposition into left cosets of \(K\), identify the summand at \(v\) with \(\ell^2(K)\) by left translation by a representative \(t_v\).
For a bounded matrix \(L\) over \(\mathcal N(G)\) and a finite set \(W\) of cosets, the compression to \(W\) is a matrix over \(\mathcal N(K)\) with trace \(|W|\operatorname{tr}L\) when \(L\) is square.
Indeed the entry from \(v\) to \(w\) is the restriction to \(K\) of the Fourier coefficients of \(t_w^{-1} L t_v\), and each diagonal entry retains its original identity coefficient.
Use the summed trace on these finite matrices over \(\mathcal N(K)\).

Restrict \(D^*\) to the \(m\) coordinates on \(V\), keeping all its outputs on \(V^+\).
The range projection of the restriction is bounded by the compression to \(V^+\) of the full range projection.
For this inequality, its range lies in the coordinate space on \(V^+\) and in the full closed range, so the compression acts identically on it.
Consequently the finite kernel projection \(Z\) of the restriction satisfies
\[
             \operatorname{tr}_K Z
               \ge m|V|-|V^+|\operatorname{rk}_G(D^*)
               \ge |V|\big(\operatorname{tr}E-m|S|\varepsilon\big).
\]
Form \(Y\) by replacing the \(m\)-row blocks \(Z_v\) of \(Z\) by the sum \(\sum_{v\in V}t_v Z_v\) over \(G\).
Its restriction to inputs over \(\ell^2(K)\) is precisely the inclusion of the image of \(Z\) with its original coordinate map.
Thus \(D^*Y=0\) on these inputs and hence on all inputs by right translation.
The compression of \(E_0\) to \(V\) acts identically on the range of \(Z\).
Therefore \(|V|\operatorname{tr}E_0\ge\operatorname{tr}_K Z\).
Taking \(\varepsilon\) sufficiently small proves (8), since \(|V|\) is bounded at this tolerance.

Now set \(T=Y^*B\).
It has the form used for the splitting argument, since \(K\) is normal and coefficients of \(\mathcal N(K)\) can be moved past a group label by conjugation.
Its kernel is the kernel of \(E_0B\).
By (2) and (8) we have
\[
            F\le F_T,\qquad
            \operatorname{tr} F_T\le\operatorname{tr}F+\eta ,
\]
using \(\operatorname{rk}((E-E_0)B)\le\eta\).
Thus (3) for \(F_T\) bounds the limsup in (3) for \(F\) by \(\eta\).
Letting \(\eta\) decrease to zero proves the second case.
No comparison of \(\eta\) with \(u\) is needed.

## A jump on centralizers or their central quotients

Return to (2) and the two cases of the statement.
Drop (1) but now take the coefficients of \(B,D\) from a fixed finite set of complex numbers.
If (3) fails, there is a nullity jump for one fixed word matrix on a sequence of finitely generated subgroups of \(C=C_G(A)\) or of \(C/L\), with \(L\) a line in \(A\).
Here \(L\) may vary and is central in \(C\).
The word matrix is integral if the original coefficients are rational, after clearing denominators.
A jump for either coefficient choice suffices for the [individual integral divergence in C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) in the class allowing torsion, possibly over a different group.

Indeed pass to a subsequence and fix \(\gamma>0\) with
\[
           \operatorname{tr}(F\wedge Q_n)/q\ge f+\gamma,\qquad
                                      f=\operatorname{tr}F .
\]
In the auxiliary case repeat (8) with \(K=C\) and \(\eta=\gamma/8\), using (4) directly in \(G/C\).
The resulting coefficients in \(\mathcal N(C)\) are given by fixed rational regular expressions with the original scalar coefficients and their conjugates allowed, after taking a subsequence.
In fact the finite restriction defining \(Z\) in (8) has entries made from the original terms by replacing \(g\) with \(t_w^{-1}g t_v\in C\) at the corresponding positions.
There are boundedly many entries and terms and the projection \(Z\) uses only a relative inverse.
Moving an operator coefficient past a label normalizing \(C\) simply conjugates its underlying group labels.
This leaves only finitely many syntactic choices, with no bound needed on word length in an earlier marking.
In the direct case take \(T=B\).

Apply (6), valid also for coefficients in \(\mathcal N(C)\) in the normal case.
We get a matrix \(M\) over \(H\), by stacking the \(T_i\), whose entries are sums of a bounded number of terms \(g b\) with \(g\in H\) and \(b\) a bounded operator given by such an expression over \(C\).
For \(F'=\pi_{\ker M}\) we have eventually
\[
             \operatorname{tr} F'\le f+\gamma/8,\qquad
             \operatorname{tr}(F'\wedge Q_n)/q\ge f+3\gamma/4 .
\]

Take a finite set \(V\subset H/C\) for the labels of \(M\) as in (4), possible with uniformly bounded size since \(H/C\) is triangular.
Use the decomposition into left cosets of \(C\), choosing representatives \(t_v\).
Restrict the inputs of \(M\) to \(V\) and retain only rows with coset index in \(V\) all of whose possible inputs lie in \(V\).
Write \(M^-\) for this finite matrix over \(\mathcal N(C)\), \(P=\pi_{\ker M^-}\).
For the restriction with all outputs retained the kernel is the intersection of \(\ker M\) with the input coordinate space on \(V\), of trace at most \(|V|\operatorname{tr}F'\) over \(C\).
The discarded rows number at most a constant times \(\sum_g|\bar g V\triangle V|\), because an output outside \(V\) receiving an input from \(V\) lies in some \(\bar g V\setminus V\), and a retained index can lose rows only in some \(V\setminus\bar g V\).
Take the tolerance small enough that the omitted rows number at most \(|V|\gamma/8\).
Hence
\[
                            \operatorname{tr}_C P\le |V|(f+\gamma/4).
\]
On the other hand \(P\) dominates the compression to \(V\) of \(F'\wedge Q_n\), since the restrictions to \(V\) of all vectors in that subspace solve the retained equations.
Choose an index \(v\in V\) with \(\operatorname{tr}_C P_{vv}\le f+\gamma/4\) on the \(n\) inputs there.
Every diagonal block of the compressed subspace projection has trace \(\operatorname{tr}(F'\wedge Q_n)\), and at \(v\) is supported under \(Q_v=t_v^{-1} Q t_v\) acting diagonally.
Thus
\[
               \operatorname{tr}_C(P_{vv} Q_v)\ge q(f+3\gamma/4).
\]

For \(i\in I\) put \(L_i=t_v^{-1}\langle x z^{-i}\rangle t_v\).
They are distinct central subgroups of order \(p\) in \(C\), with \(Q_v=\sum_{i\in I}(E_{L_i}-E_A)\) in the earlier averaging notation.
Compressing by \(E_{L_i}\) gives the regular representation of \(C/L_i\) with trace multiplied by \(1/p\).
Indeed the normalized indicators of its cosets are an orthonormal basis of the invariant subspace, and the coefficient at the original identity is \(1/p\) times the quotient identity coefficient.
As \(E_{L_i}\) is central, the compression agrees with evaluation of the same regular expression in the quotient, including relative inversions by restriction to direct summands.
It follows that the mean of the quotient traces of \(P_{vv}\) is at least \((1-1/p)(f+3\gamma/4)\).
Since each trace is at most \(n\), a positive fraction of the \(k\) indices give quotient trace at least \(f+\gamma/2\) eventually.

The matrix \(P\), including the choice of diagonal block, again has one fixed expression over \(C\) on a subsequence, by the coset calculation above.
Mark all its labels and also \(x,z\).
For each word which is nontrivial at the original marking, at most one \(L_i\) can kill it, since different lines meet trivially.
Among the good indices choose one for which all words up to a radius tending to infinity have the same identity tests as before the quotient.
This is possible since the number of good indices tends to infinity and at each fixed radius there are only finitely many words.
Pass to a further subsequence on which the original markings converge.
The quotient markings converge to the same limit, yet the selected diagonal traces differ by at least \(\gamma/4\).

Use [C570 v2, (1)–(3)](../claims/Yin_C_A0570_v2.md#systems-and-uniform-approximation) for the fixed graph of \(P\) over this combined family, with identity input and unique output \(P\).
If the word matrix called \(T\) there had no nullity jump, one word polynomial matrix would approximate \(P\) uniformly to any prescribed accuracy in the trace Hilbert space norm.
The selected block traces would then have difference tending to zero, since traces of word polynomials depend only on finitely many identity tests and the block size is bounded.
This proves the jump assertion.
Passing to the subgroups generated by the marked elements preserves all these regular traces.

For a direct kernel with a fixed word matrix \(B\) there is also a shorter jump test on the original groups, without the conclusion about centralizers.
Indeed take \(M_0>\|B\|^2\) uniformly and \(P_a=(I-B^*B/M_0)^a\).
For fixed \(a\),
\[
         \operatorname{tr}(F\wedge Q_n)/q
            \le \operatorname{tr}(P_a Q_n)/q
            =\operatorname{tr}P_a+O_a(1/k).
\]
The inequality follows by compressing \(F\le P_a\) to \(Q_n\), and the error follows from the uniform coefficient norm bound for fixed \(a\) and the off-identity coefficient estimate for \(Q\).
Along a marked limit, first take limits of the polynomial traces and then let \(a\) tend to infinity as in [C447, (3)](../claims/Yin_C_A0447_v1.md#word-tests-and-traces).
A positive gap in (3) here forces a jump for \(B\) itself.
The preceding argument treats auxiliary variables, where a difference of two nullities occurs in (2).

## The binary majority projection

The next test concerns [C682, (4) and (5)](../claims/Yin_C_A0682_v1.md#statement).
It applies to a whole fixed rational regular expression, including all its auxiliary variables.
We allow an arbitrary action on the binary coordinates and an arbitrary kernel of the quotient map below.

In this section put \(A=\langle z,Z_1,\ldots,Z_d\rangle\cong C_2^{d+1}\) and \(e=(1-z)/2\).
A character with \(z=-1\) has address \(x\in\mathbb F_2^d\) when its values on the \(Z_i\) are \((-1)^{x_i}\).
Write \(e_x\) for the corresponding minimal projection in \(\mathbb C A\) and
\[
                      Q=\sum_{|x|<d/2} e_x
\]
where \(|x|\) counts the ones.
Let \(G\) contain \(A\times L_0\) and let \(E\in M_n(\mathcal N(L_0))\) be a projection of trace \(\delta>0\), with \(n\) fixed.
All data can vary with \(d\rightarrow\infty\).

Take a fixed expression in \(r\) group labels \(g_1,\ldots,g_r\), complex scalars, addition, multiplication, adjoints and relative inverses in the affiliated algebra, with fixed matrix sizes and syntax.
Suppose there is a homomorphism \(\rho:G\rightarrow W\) with \(\rho(A)\) contained in an abelian normal subgroup \(N\) of \(W\) and
\[
                           \dim_{\mathbb F_2}\ker(\rho|_A)=o(d).
\]
Write \(\bar g\) for the image of \(g\) in \(W/N\).
Assume that for each fixed \(\alpha>0\) there are finite nonempty sets \(B\subset W/N\), depending on the sequence index, with
\[
            |B|=o(d),\qquad
            |\bar g_j B\triangle B|\le\alpha\delta |B|
                                  \quad(1\le j\le r).               \tag{9}
\]

* If the expression gives a projection \(F\in M_n(\mathcal N(G))\), then
  \[
                   \liminf \delta^{-1}\|F-Q E\|_2^2\ge 1/4,           \tag{10}
  \]
  where \(\|T\|_2^2=\operatorname{tr}(T^*T)\).
  The zero projection attains this limit.
  Rank distance dominates the squared norm in (10), since a difference of orthogonal projections has norm at most one.
* Suppose \(G\) contains \(A\times L_0\times F(c_x:x\in\mathbb F_2^d)\), with the last factor free on the indicated generators.
  For every contraction \(T\) given by the fixed expression,
  \[
          \liminf\delta^{-1}\left\|T-\sum_x e_x c_x E\right\|_2^2
                         \ge 1/2 .                                  \tag{11}
  \]
  Again zero attains the limit.

Thus (9) precludes the desired accuracy in (4) and the exact list in (5) of C682.
The hypothesis applies, for example, if the subgroup generated by the \(\bar g_j\) is abelian with at most two generators and the **marked** steps have uniformly bounded lengths in some two generators, provided \(\delta\sqrt d\rightarrow\infty\).
Indeed the uniform probability distribution on an integer square of side \(M\) pushes forward to a probability function on this subgroup supported on at most \(M^2\) points.
Its \(\ell^1\) distance from each translate is \(O(1/M)\) by bounded length.
Integrating the cardinalities and symmetric differences of the positive superlevel sets gives a nonempty one with the sum of its relative boundaries \(O(r/M)\).
Choosing \(M=\lceil C_\alpha/\delta\rceil\) with \(C_\alpha\) sufficiently large gives (9).
A bound on the abstract number of generators alone need not bound those marked lengths.

### The sets in the abelian normal subgroup

Use the representation by \(\lambda_W(\rho(g))\otimes\lambda_G(g)\) and the product trace of the compression argument.
Choose a representative \(t_b\in W\) for each \(b\in B\).
Let \(M\le N\) be generated by the at most \(r|B|\) elements
\[
       t_{\bar g_j b}^{-1}\rho(g_j)t_b,\qquad b,\bar g_j b\in B .
\]
Take a finite nonempty \(V\subset M\) with relative symmetric differences at most \(\alpha\delta\) for these generators, by the abelian ball argument.
No bound on \(|V|\) is needed.
Set \(X=\bigcup_{b\in B}t_b V\), \(m=|X|\), and let \(P\) project to \(X\) in the first factor, again using diagonal copies on matrix coordinates.
Then
\[
                        |\rho(g_j) X\triangle X|\le2\alpha\delta m .
\]
By the [graph commutator argument of C674](../claims/Yin_C_A0674_v1.md#testing-a-compression), for any contraction \(T\) given by the expression we have
\[
                  \operatorname{rk}[P,T]\le C_0\alpha\delta m        \tag{12}
\]
with \(C_0\) depending only on the expression.
Indeed the projection onto its graph has such a bound by the two kernel and range estimates there.
Its input block is \(J=(I+T^*T)^{-1}\) and its output-input block is \(TJ\).
The inverse \(J^{-1}\) is bounded and \([P,J^{-1}]=-J^{-1}[P,J]J^{-1}\), giving (12) by the product rule.

For each \(h\in G\) and \(b\in B\), consider the set of \(a\in A\) such that \(\rho(ah)t_b V\) meets \(X\).
If \(b'=\bar h b\) lies outside \(B\) this set is empty.
Otherwise it lies in the fiber of the homomorphism
\[
           A\longrightarrow N/M,\qquad
                 a\longmapsto t_{b'}^{-1}\rho(a)t_{b'} M
\]
at the inverse of \(t_{b'}^{-1}\rho(h)t_b M\).
The fiber, when nonempty, is an affine subspace of dimension at most
\[
                  s=\dim_{\mathbb F_2}\ker(\rho|_A)+r|B|=o(d).
\]
In fact the image under conjugation of the kernel of this homomorphism, after factoring out \(\ker(\rho|_A)\), is elementary abelian inside \(M\).
Every elementary abelian \(2\)-subgroup of an abelian group on \(a_0\) generators has rank at most \(a_0\).
Induct on \(a_0\) by dividing out the subgroup of the first \(a_0-1\) generators, since the cyclic quotient adds at most one to the rank.

### Fourier mass on affine subspaces

Write \(Q=\sum_{a\in A}q_a a\).
The coefficients at \(1,z\) are \(q,-q\), where \(q=\tau Q\rightarrow1/4\).
The sum of \(|q_a|^2\) on any affine subspace of dimension at most \(s\), excluding \(1,z\), is \(o(1)\) uniformly.
To see this write \(a=z^\epsilon \prod_{i\in J} Z_i\).
The absolute coefficient depends only on \(|J|\), by permutation symmetry and \(zQ=-Q\).
In either fixed \(\epsilon\) and each layer \(1\le j=|J|\le d/2\), an affine subspace of dimension at most \(s\) contains at most a fraction \((s+1)/(d-j+1)\) of the layer.
Choose a uniform \((j-1)\)-subset, then add a uniform missing point to obtain a uniform \(j\)-subset.
The possible completions are affinely independent, giving the bound.
Use complements for \(d/2<j<d\).
The total squared mass over these layers inside the subspace is therefore at most \(2(s+1)\tau Q/d\), by orthogonality of group letters.
At \(j=d\) the two coefficients have magnitude
\[
              2^{-d-1}\binom{d-1}{\lfloor(d-1)/2\rfloor}=o(1)
\]
by the alternating binomial sum.
For the estimates here and for \(q\), the largest binomial probability tends to zero since for any fixed \(h\) the \(2h+1\) probabilities within \(h\) of a central one are asymptotic to it by consecutive ratios.
Then let \(h\) tend to infinity.

On one matrix coordinate write \(P_1\) for \(P\), and use \(\operatorname{Tr}\) on this coordinate as well.
By expanding the square in the group basis,
\[
            \operatorname{Tr}\big((P_1 Q P_1-2q P_1 e P_1)^2\big)
                                    =o(m).                            \tag{13}
\]
Indeed each \(a\notin\{1,z\}\) contributes \(|q_a|^2 |X\cap \rho(a) X|\).
For fixed \(b\) a term can contribute from \(t_bV\) only in the affine subspace above with \(h=1\), and then on at most \(|V|\) points.
Summing gives (13).
Since \(2q\le1/2\), (13) gives
\[
             \operatorname{Tr}\big((P_1 Q P_1-P_1/2)_+\big)=o(m)
\]
by taking the positive spectral projection of the difference and applying Cauchy–Schwarz on the \(P_1\)-space.

### The two errors

Put \(R=QE\), \(H=P R P\), and \(Q'=P Q P\) with \(n\) diagonal copies.
Then \(0\le H\le Q'\).
For any positive contraction \(Y\) on the \(P_1\)-space in the matrix algebra over \(\mathcal N(A)\) with first indices in \(X\), we have
\[
           \operatorname{Tr}\big(H\,\operatorname{diag}(Y,\ldots,Y)\big)
                                      =\delta\operatorname{Tr}(P_1 Q P_1 Y).
\]
Indeed the second tensor factor retains only the identity coefficient from the diagonal entries of \(E\), since \(A\times L_0\) is a direct product.
Fourier expansion in \(L^2\) suffices for arbitrary bounded \(E\) as all first indices in this trace are compressed to \(X\).
In particular, with \(Y=(P_1 Q P_1-P_1/2)_+\), the right side is \(o(\delta m)\).
Writing \(J=\mathbf1_{(1/2,1]}(H)\), we obtain
\[
 \begin{split}
   \operatorname{Tr}((2H-P)_+)
       &\le 2\operatorname{Tr}\big(J(Q'-P/2)_+\big)\\
       &\le 4\operatorname{Tr}\big(H(Q'-P/2)_+\big)=o(\delta m),
 \end{split}
\]
because \(J\le2H\).
For \(F\) as in (10), expand the squared norm using the two projections and the trace identity for compression.
The off-diagonal term \(P F(1-P)R P\) has trace of absolute value at most \(C_0\alpha\delta m\), by (12) and contractivity.
Thus
\[
 \begin{split}
 m\|F-R\|_2^2
   &\ge m q\delta +\operatorname{Tr}\big(P F P(P-2H)\big)
                                    -2 C_0\alpha\delta m\\
   &\ge m q\delta-o(\delta m)-2 C_0\alpha\delta m .
 \end{split}
\]
First take a liminf at fixed \(\alpha\), then let \(\alpha\) decrease to zero.
This proves (10).

For (11) set \(L=\sum_x e_x c_x E\), so \(L^*L=e E\) and \(\|L\|_2^2=\delta/2\).
Each Fourier coefficient of \(e_x\) has absolute value \(2^{-d-1}\).
Write \(E_\ell\) for the coefficient matrices of \(E\) at \(\ell\in L_0\).
Since all products \(a c_x\ell\) for distinct triples are distinct, we have
\[
 \begin{split}
     \operatorname{Tr}((P L P)^*(P L P))
          &=2^{-2d-2}\sum_{x,\ell,a}
                \|E_\ell\|_{\mathrm{HS}}^2\,|X\cap\rho(a c_x\ell)X|\\
          &\le 2^{-2d-2}2^d\delta\,2^s m=o(\delta m) .
 \end{split}
\]
Here the affine subspace test for \(h=c_x\ell\) bounds the sum over \(a\) by \(2^s m\) and \(\sum_\ell\|E_\ell\|_{\mathrm{HS}}^2=\delta\).
The squared norm of \((1-P)L P\) for \(\operatorname{Tr}\) is consequently \((1/2-o(1))\delta m\).
For \(T\) the analogous squared norm is at most \(C_0\alpha\delta m\) by (12).
Apply the triangle inequality to these two off-diagonal blocks and use \(\operatorname{Tr}(P(T-L)^*(T-L)P)=m\|T-L\|_2^2\).
The same order of limits proves (11).

## Exact graphs on all the prime power groups

For an exact realization we can work with an arbitrary action and require small boundaries only for the auxiliary variables.
There is no normality assumption on the character subgroup.

Use the notation of [C682](../claims/Yin_C_A0682_v1.md#statement) for
\[
             q_i=p^{m_i},\quad q=\max q_i,\quad
             V=\prod_i\mathbb Z/q_i,\quad D=|V|=p^b,\quad b=\sum_i m_i .
\]
Thus \(A=\langle z\rangle\times\prod_i\langle Z_i\rangle\) with respective orders \(q,q_i\), and \(Z^v=\prod_i Z_i^{v_i}\).
Write \(e\) for the primitive characters of \(z\) and \(e_x\) for the part of \(e\) where \(Z_i=z^{x_iq/q_i}\).
Take
\[
 \begin{split}
  w_m(a)&=\frac{\sum_{j=1}^a p^{v_p(j)}}{p^{m-1}(p-1)},\qquad
  S=\left\{x\in V:\ \sum_i w_{m_i}(x_i)<b/2\right\},\\
  Q&=\sum_{x\in S}e_x .
 \end{split}
\]
Use representatives \(0,\ldots,q_i-1\).
Let \(E\in M_n(\mathcal N(L_0))\) be a projection of trace \(\delta>0\).
Consider either of the targets
\[
                 T=QE,\qquad T=\sum_{x\in V}e_x c_x E .              \tag{14}
\]
The ambient group \(G\) contains \(A\times L_0\) in the first case and \(A\times L_0\times L_1\) in the second, with \(c_x\) distinct elements of \(L_1\).
Freeness of these elements is unnecessary for the exclusion.

Suppose that matrices over \(\mathbb C G\) give the entire graph, on affiliated columns, by
\[
      y=T v\quad\Longleftrightarrow\quad
                    Bv+Ry+Jw=0\text{ for some } w.                    \tag{15}
\]
We write \(J\) for the auxiliary matrix here to reserve \(D\) for the number of addresses.
After row and column changes as in (4) split \(J\) into rectangular diagonal blocks.
Split \(B,R\) into the same row blocks, after the corresponding row changes.
Rows without any auxiliary labels are allowed, as are systems without auxiliary variables.
For a block \(j\) use the notation \(B_j,R_j,J_j\) and define
\[
                    U_j=\pi_{\ker J_j^*},\qquad
                    r_j=\operatorname{rk}(U_j B_j) .
\]
Then \(\sum_j r_j\ge\operatorname{rk}T\).
In fact if \(U_0=\operatorname{diag}(U_j)\), the equations after eliminating \(w\) give \(U_0 B=-U_0 R T\), and \(U_0 R\) is injective by uniqueness of the output at input zero.
Thus \(U_0B\) has the rank of \(T\), proving the inequality.
The two ranks of (14) are \(\delta(1-1/p)|S|/D\) and \(\delta(1-1/p)\), respectively.
The first is at least \(\delta/8\), since the weights are symmetric about \(b/2\) by [C682](../claims/Yin_C_A0682_v1.md#size-of-the-loss), and strict increase in the first coordinate bounds the middle atom by \(1/q_1\le1/2\).

Take any block and omit its index except in \(r_j\).
Let \(G\) act on any set \(X\) and take a finite nonempty \(\Omega\subset X\).
For a matrix \(M\) let \(\Sigma_M\) be the union of the supports of its entries.
Put
\[
 \begin{split}
    X_v&=\Sigma_B^{-1}\Omega,\qquad X_y=\Sigma_R^{-1}\Omega,\qquad
    \partial=\Sigma_J^{-1}\Omega\setminus\Omega,\\
    a(X_v)&=\max_{b_0\in X}
      \left|\{v\in V:Z^v b_0\in\langle z\rangle X_v\}\right|.
 \end{split}
\]
The sets of labels here include the row and column changes.
The following bounds hold for each action and set, which can differ between blocks.
\[
 \begin{array}{ll}
  r_j\le\operatorname{rk}(J)|\partial|/|\Omega|
    &\text{for the first target if }a(X_v)\le\sqrt D,\\[2mm]
  r_j\le\operatorname{rk}(J)|\partial|/|\Omega|
                      +\dfrac{n |X_y|a(X_v)}{D|\Omega|}
    &\text{for the second target.}
 \end{array}                                                        \tag{16}
\]

In particular let \(H_j\) be generated by the labels of \(J_j\) and use the coset \(H_j\) alone in the left action on \(G/H_j\).
The boundary vanishes, and
\[
                 a(X_v)\le\sum_{g\in\Sigma_{B_j}}
                                   |A\cap g^{-1}H_j g| .             \tag{17}
\]
Indeed for a prescribed destination \(g^{-1}H_j\) the elements of \(A\) taking a given starting point to it, if any, form a coset of its stabilizer in \(A\).
Counting only their \(V\)-coordinates can only decrease this number.
For graphs of bounded sizes and term counts, some block and some one of its input labels must therefore satisfy
\[
       |A\cap g^{-1}H_j g|
                \ \ge\ c\sqrt D\quad\text{or}\quad
       |A\cap g^{-1}H_j g|\ \ge\ c\delta D
\]
for the first or the second target respectively, with \(c>0\) depending only on those bounds.
In the first case choose any block with \(r_j>0\), and in the second take a block contributing at least \(\operatorname{rk}T\) divided by the number of blocks.

Alternatively take the left translation action on any quotient retaining \(A\) injectively.
Then \(a(X_v)\le |X_v|\) by the same count.
Consequently in a sequence with \(D\rightarrow\infty\), a bounded graph as above cannot realize the first target if each auxiliary block admits \(|\partial|/|\Omega|=o(\delta)\) with \(|\Omega|=o(\sqrt D)\).
For the second target use \(|\Omega|=o(\delta D)\) instead.
The quotient for this application may be the original group.
For instance if the internal labels in such a quotient are of bounded length in one generator per block, intervals of length at most \(\lceil C_\varepsilon/\delta\rceil\), or the whole cycle if shorter, give relative boundary at most \(\varepsilon\delta\).
The same proof by (16) thus excludes both targets when \(\delta\log D\rightarrow\infty\), by taking \(\varepsilon>0\) sufficiently small independently of \(D\).
Here \(\delta\log D\rightarrow\infty\) implies \(1/\delta=o(\log D)\), so the interval sizes satisfy either size restriction.
This includes the divergent scales \(\delta\sqrt{\sum_i m_i^2}\log p\rightarrow\infty\) of C682.
The external labels may act without any comparable finite sets.

### A bound from one block

As in the earlier compression argument use the permutation representation on \(\ell^2(X)\) tensored on group letters with the regular representation of \(G\).
Use \(P_B\) for the first-factor projection to any set \(B\subset X\), with suitable diagonal copies, and use \(\operatorname{Tr}\) for the product trace.
In this paragraph \(B,R,J\) without a subscript continue to denote the three matrices of the chosen block.
Put \(U'=P_\Omega\wedge U_j\) in the row space.
The image of \(J^* P_\Omega\) lies in the coordinate space on \(\Omega\cup\partial\) and in the range closure of \(J^*\).
Its rank is at most \((|\Omega|+|\partial|)\operatorname{rk}_G J\), by compression of the latter range projection.
Subtracting from the dimension of the domain on \(\Omega\) gives
\[
            \operatorname{Tr}U'\ge
                |\Omega|\operatorname{tr} U_j-|\partial|\operatorname{rk}_G J .
\]
The kernel of \(B^*\) on \(U'\) has trace at most \(|\Omega|\operatorname{tr}(U_j\wedge\pi_{\ker B^*})\) by the same compression argument.
Therefore for \(L=B^*U'\), \(Y=R^*U'\),
\[
 \begin{gathered}
   \operatorname{rk}L\ge|\Omega|r_j-|\partial|\operatorname{rk}_G J,\\
   L=-T^*Y,\qquad L=P_{X_v} L,\qquad Y=P_{X_y}Y .                   \tag{18}
 \end{gathered}
\]
The first identity on the second line follows by taking the adjoint of the eliminated equation for this block, then restricting to \(U'\).
All these operators are bounded.
We next give separate upper estimates for the rank in (18).

### The support needed for the weight condition

For \(0\le a<p^m\) we have
\[
                           p^m-a\ge p^{m-w_m(a)} .                  \tag{19}
\]
Indeed the symmetry of [C682, (7)](../claims/Yin_C_A0682_v1.md#divisibility-and-the-principal-submatrices) gives \(m-w_m(a)=w_m(p^m-1-a)\).
To prove \(w_m(t)\le\log_p(t+1)\), first take \(t+1\ge p^{m-1}\) and put \(a=p^m-1-t\).
For \(s=a/p^m\in[0,1-1/p]\) convexity and the chord through the endpoints give
\[
        -\log_p(1-s)\le ps/(p-1)\le w_m(a),
\]
where the second inequality uses \(p^{v_p(j)}\ge1\).
This gives the desired bound by symmetry.
For \(t+1<p^{m-1}\) use \(w_m(t)=w_{m-1}(t)/p\) and induction.
The first case covers \(m=1\).

Any nonzero vector in the \(Q\)-space of the regular representation of \(A\) needs more than \(\sqrt D\) distinct \(V\)-coordinates in its group support.
Take a nonzero Fourier component in the \(z\) coordinate, at a primitive character with exponent \(t\).
As a function of \(v\in V\) it is a linear combination of
\[
         \prod_i \exp(-2\pi\mathrm i t v_i x_i/q_i),
                         \qquad x\in S ,
\]
using eigenfunctions of left translations.
These are the values of the corresponding monomials on the product grid of roots of unity of orders \(q_i\), since \(t\) is a unit.
For the lexicographically largest exponent \(x\) of this polynomial there are at least \(\prod_i(q_i-x_i)\) nonzero values by [Rote, Lemma Q and (1), pp. 2–3](../literature/pdf/Rot23--arxiv-v1.pdf#page=2).
Indeed take the leading coefficient in the first variable, apply the same bound in the remaining variables and use the univariate root bound on each resulting fiber.
By (19) the product is at least \(p^{b-\sum_i w_{m_i}(x_i)}>\sqrt D\).
Nonzero values of this Fourier component require nonzero vectors on the corresponding fibers.

This support bound applies in (18) even when the action on \(X\) is not free.
For the first target the range of \(L\) is under \(Q\).
Take any vector in that range and restrict to one \(A\)-orbit in the first factor, which commutes as a coordinate projection with the represented \(Q\).
For a point \(b_0\) in the orbit, lift the vector to a function of \(a\in A\) by evaluating it at \(a b_0\), then multiply this value in the second factor by \(\lambda_G(a)^{-1}\).
This intertwines the diagonal action of \(A\) with left translation on the \(A\)-variable alone, since \(\lambda_G(a)^{-1}\lambda_G(s)=\lambda_G(s^{-1}a)^{-1}\).
The lifted function uses at most \(a(X_v)\) distinct \(V\)-coordinates by (18).
A nonzero scalar component would violate the support bound when \(a(X_v)\le\sqrt D\).
This proves \(L=0\) in the first case of (16).

### A rank bound for distinct labels

For the second target extend the family \(e_x\) to projections \(\widetilde e_x\) partitioning all characters.
At each nonprimitive character of \(z\), let \(x\) index the values \(\exp(2\pi\mathrm i x_i/q_i)\) of the \(Z_i\).
At the primitive characters keep the old indexing.
Then
\[
      W=\sum_x \widetilde e_x c_x,\qquad
      \widetilde e_x=D^{-1}\sum_{v\in V}Z^v w_{x,v}(z)
\]
where \(W\) is unitary and each \(w_{x,v}\) is a unitary in \(\mathbb C\langle z\rangle\).
Indeed for each fixed central character the selected \(Z_i\)-character is a single point with Fourier coefficients of modulus \(1/D\).
The unitarity of \(W\) follows from the partition and commutation with all \(c_x\).

Write \(P_0\) for the range projection of \(e E P_{X_y}\).
Its trace is at most \(n|X_y|\), and its entries in first-factor coordinates belong to the matrix algebra over \(\mathcal N(\langle z\rangle\times L_0)\), by taking the support in that von Neumann algebra.
Since \(T^*=W^* e E\), the range of \(L\) lies under both \(P_{X_v}\) and \(W^*P_0W\).
Thus
\[
                   \operatorname{rk}L\le
                        \operatorname{Tr}(P_0 W P_{X_v} W^*) .
\]
Put \(W_{x,v}=c_x Z^v w_{x,v}(z)\), using the represented operators.
In the trace on the right, terms \(W_{x,v}P_{X_v} W_{y,w}^*\) with \((x,v)\ne(y,w)\) contribute zero.
Indeed the second factor has either a nonidentity \(L_1\)-component or a nonidentity component in the subgroup on the \(Z_i\), and the coefficients of \(P_0\) have neither.
Each term requires only finitely many first-factor coordinates since \(X_v\) is finite and \(z\) has finite order.
For each fixed \(x\), the range of \(W_{x,v}P_{X_v}\) lies on \(c_x Z^v\langle z\rangle X_v\).
These sets have multiplicity at most \(a(X_v)\) as \(v\) varies, by using \(c_x^{-1}b_0\) in its definition and reversing the shifts.
Therefore
\[
 \begin{split}
   \operatorname{rk}L
     &\le D^{-2}\sum_{x,v}
           \operatorname{Tr}(P_0 W_{x,v} P_{X_v} W_{x,v}^*)\\
     &\le D^{-1}a(X_v)\operatorname{Tr}P_0
                       \le n |X_y| a(X_v)/D .
 \end{split}
\]
Together with (18) this proves (16).
