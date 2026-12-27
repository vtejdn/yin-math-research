---
author: Yin
---

# Integer ranks and the division closure in large groups with a conjugation gap

For a countable group with a finite-index subgroup mapping onto a nonabelian free group, a conjugation gap on the whole group suffices for the integer-rank assertion of [C2079](Yin_C_A2079_v1.md#statement).
In particular no choice of free lifts with a gap is needed.
The word *large* here refers to this finite-index quotient condition.

I obtained the extension for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
With independent unitary letters it may be difficult to impose all the required conjugations by group elements projecting to the identity.
We use two different quotient letters for a pair of matrices, one a unitary and one multiplied by a positive matrix.
The change in a trace tests a commutator on the finite-dimensional coordinates.
After that, different diagonal entries of a single coefficient can impose two conjugation tests at once.

## Statement

Let \(\Gamma\) be countable and let \(G\le\Gamma\) have finite index with a surjection \(\theta:G\to F_r\) for \(2\le r<\infty\).
Put \(N=\ker\theta\).
Use the actual division and star-regular closures \(D_J,R_J\) of \(\mathbb CJ\) in \(U_J=L^0(M_J)\), where \(M_J=\mathcal N(J)\) for left convolution, regular trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), rank given by the range projection, and nullity \(\nu\).
Write \(\mathcal S_J\) for the additive monoid of residues modulo \(\mathbb Z\) of ranks of finite matrices over \(\mathbb CJ\).
Rationality in \(J\) means membership in \(D_J\), entrywise for matrices.

Suppose that some finite \(S\subset G\) and \(\gamma>0\) satisfy
\[
          \max_{g\in S}\|g\xi g^{-1}-\xi\|_2\ge\gamma\|\xi\|_2
                        \qquad(\xi\in\ell^2(N\setminus\{1\})).       \tag{1}
\]
The labels of \(S\) may have arbitrary relations, including membership in \(N\).
It suffices that \(\Gamma\) have a conjugation gap on \(\ell^2(\Gamma\setminus\{1\})\), meaning the corresponding inequality with some finite set in \(\Gamma\).
For \(G=\Gamma\), the two gap conditions are equivalent.

For every finite matrix \(A\) rational in \(\Gamma\),
\[
 \boxed{\quad\pi_{\ker A}\ \text{rational in }\Gamma
          \quad\Longleftrightarrow\quad
                 [-\operatorname{rk} A]\in\mathcal S_\Gamma .\quad} \tag{2}
\]
Every rational numerical rank therefore gives a rational projection, including every integer rank.
Moreover \(D_\Gamma=R_\Gamma\) exactly when \(\mathcal S_\Gamma\) is a group.
For a finitely generated torsion-free \(\Gamma\) in this class the same condition is equivalent to complete deletion.
Existence of all the opposites is a separate question.

As in [C2079 (3)](Yin_C_A2079_v1.md#exact-comparison-after-restriction-to-finite-index), take finite matrices \(C,B\) rational in \(\Gamma\) and use the coset matrices at subgroups \(J\le G\) of finite index.
At arbitrarily large indices \(e=[\Gamma:J]\), a matrix rational in \(J\) gives a map
\[
  \ker C^{[J]}\longrightarrow
           U_J^{\,e\,\operatorname{rows}(B)}/\operatorname{im} B^{[J]}
       \quad\text{of rank}\quad e\min(\nu C,\nu B^*) .               \tag{3}
\]
Here the kernel and quotient are on right affiliated columns and the map includes projection to the quotient.
Any prescribed finite list of pairs can use the same subgroup.

We give a finitely generated torsion-free example satisfying (1) in which **no** free quotient of any finite-index subgroup satisfies the free-lift gap hypothesis of C2079.

## Argument

### Passing to subgroups and arranging the letters

We record two elementary facts for permutation representations on a countable set.
First, a gap passes to a finite-index subgroup.
If the restriction has almost invariant unit vectors \(\xi\), take a list \(T\) of left coset representatives and the pointwise square root of the average of \(|t\xi|^2\), \(t\in T\).
This gives unit vectors almost invariant in the larger group.
Indeed each element of a fixed finite set permutes the cosets and contributes just one subgroup element per coset, and the reverse triangle inequality on the list at each point bounds the resulting displacement by the largest of the corresponding subgroup errors.
Apply this to conjugation by \(\Gamma\), then restrict the inequality to vectors on \(N\setminus\{1\}\).
Conversely, for conjugation by \(G\) on \(G\setminus N\) two lifts of distinct quotient basis letters already have a gap.
Their free group projects injectively, and every stabilizer projects into the cyclic centralizer of the nonidentity quotient image.
Thus the [cyclic stabilizer inequality in C2078 (6)](Yin_C_A2078_v1.md#wreath-products) applies, including the centralizer calculation there.
Combine the two invariant summands by summing squared displacements to get a gap for \(G\) from (1).

Second, a gap passes to the kernel of a surjection to \(\mathbb Z\).
Indeed if that kernel had almost invariant unit vectors, take the same square root of the average, now over the powers from \(-D\) to \(D\) of a lift \(g\) of the positive generator.
The squared displacement for \(g\) is at most \(2/(2D+1)\) by \((\sqrt x-\sqrt y)^2\le |x-y|\).
For any finite list of kernel elements choose the original vector almost fixed by their conjugates by these powers, giving the same error bound for the average as above.
This contradicts the gap by writing each element of the original test set as a kernel element times a fixed power of \(g\).

Use the second fact on \(G\) with the height of one quotient basis letter, to obtain a finite test set in the height kernel.
The subgroup generated by its images in \(F_r\) is finitely generated and has infinite index.
By the [finite graph completion in C2079](Yin_C_A2079_v1.md#obtaining-many-generators-with-a-uniform-average-bound) it is a free factor of a finite-index subgroup of \(F_r\) with arbitrarily many additional basis letters available.
For that argument just use a longer path and one distinct new loop at each new vertex, also when starting from the trivial subgroup.
Choose lifts \(b_1,\ldots,b_v\) of a basis of this free factor.
Write each test element as a word in the \(b_i\) times an element of \(N\).
Let \(v_1,\ldots,v_w\) be the resulting list in \(N\).
By the triangle inequality there is a gap for the combined list of the \(b_i\) and the \(v_j\).
On the zero representation the argument can use any list, including a redundant identity test.

Take distinct extra basis lifts \(z,y\), two more for a pair of matrices below, and one more per \(v_j\).
Replace each \(b_i\) by \(b_i z\), retaining \(z\) and the remaining lifts.
As in C2079 take the further cyclic cover of order \(s\) on the \(y\) coordinate, with \(s\to\infty\), and let \(J\) be its preimage in \(G\).
Its quotient by \(N\) has a free basis with \(s\) disjoint lists of selected letters.
The list at \(0\le i<s\) consists of the conjugates by \(y^i\) of the following lifts.

* Use \(z\) and the \(b_j z\) as ordinary letters.
* Use the two designated extra letters as a pair.
* For each \(v_j\) use the extra letter assigned to it, with the similarly conjugated \(v_j\) as a coefficient.

Each list thus uses the data
\[
        z_i,\quad b_{ij}z_i,\quad\text{a pair},\quad
                    \text{a letter for each }v_{ij},                \tag{4}
\]
where the conjugates \(b_{ij},v_{ij}\) together satisfy (1) with a fixed positive constant independent of \(i,s\).
This follows by unitary conjugation of the earlier gap.
The index of \(J\) in \(\Gamma\) grows linearly in \(s\).
Fixed matrices over \(\mathbb C\Gamma\) first give fixed coset matrices over \(\mathbb CG\).
Thus the polynomial bounds on the sizes of their linear pencils over \(J\) hold as in C2079.

### Paired matrices detect the nonscalar coordinates

We need an estimate for a finite sequence of invertible \(d\)-square matrices, of the form \(L g\) with \(L\) invertible over \(M_d(\mathbb CN)\) and \(g\) a chosen lift.
In this section \(\operatorname{lp}\) denotes the range projection.
For a projection \(p\in M_d(M_N)\), the image
\[
           P(L,g)=\operatorname{lp}(L g p)
\]
is again over \(M_N\), since \(gpg^{-1}\) is over that algebra.
Write \(t=\mathrm t(p)\) and use the Hilbert space norm from the summed trace.

Here is the effect of using two different lifts in a pair.
Take a constant unitary \(W\) and a constant selfadjoint involution \(X\).
Compare
\[
           P_1=P(W,g),\qquad P_2=P((I+X/2)W,h) .                   \tag{5}
\]
With \(p'=W h p h^{-1} W^*\) we have \(\mathrm t(XP_1)=\mathrm t(Xp')\) because the coefficients \(X,W\) are constant.
In the corner of \(p'\) put \(a=p' X p'\).
For \(0<c<1\), the map \(Y=(I+cX)p'\) has
\[
       Y^*Y=(1+c^2)p'+2c a,\qquad
       Y^*XY=(1+c^2)a+2c p'.
\]
Thus the range projection formula in this corner gives
\[
 \mathrm t(X\operatorname{lp}Y)-\mathrm t(Xp')
     = 2c\,\mathrm t\left((p'-a^2)((1+c^2)p'+2c a)^{-1}\right)
     \ge \frac{c}{(1+c)^2}\|[X,p']\|_2^2 .
\]
Indeed \(p'-a^2=p'X(I-p')Xp'\) and the two off-diagonal blocks of the commutator have equal square norms.
For \(c=1/2\) it follows that
\[
       \mathrm t(X(P_2-P_1))\ge (2/9)\|[W^* X W,p]\|_2^2 .          \tag{6}
\]
For the adjoints, the two operators are \(W^*g^{-1}\) and \((I+W^*XW/2)W^*h^{-1}\).
The corresponding bound detects \([X,p]\).
This argument uses two independent positions in a pencil and no relation at all between the actions of \(g\) and \(h\) on \(N\).

### A matrix choice in both directions

Use \(s\) lists of letters as above, with a fixed number per list.
Let \(n\ge1\) be bounded by a fixed polynomial in \(s\), and choose a power of two
\[
                  s^3 n\le d<2s^3 n .
\]
Identify the \(d\) coordinates with \(\mathbb F_2^l\) where \(d=2^l\).
Take the first \(n\) coordinates in a subspace \(F\) of cardinality less than \(2n\), using a subspace of the least sufficient dimension.
Let \(D_0\) project onto these \(n\) coordinates.
On the coordinate vectors define
\[
         U_{a,b} e_j=\mathrm i^{a\cdot b}(-1)^{b\cdot j} e_{j+a},
                   \qquad a,b\in\mathbb F_2^l ,
\]
where the exponent \(a\cdot b\) in the phase is zero or one.
These are selfadjoint unitaries, as one sees by squaring.
They are an orthogonal basis of the ordinary matrices by the distinct translations and the character basis on each translated diagonal.
Conjugation by one of them multiplies \(U_{a',b'}\) by \((-1)^{a\cdot b'+a'\cdot b}\).

In each list use (5) for its dedicated pair with \(X_i\) and \(W\) independent uniform members of this basis, \(1\le i\le s\).
Use \(Wg\) for each other ordinary letter, with a separate independent \(W\) of the same kind for each occurrence.
For a letter \(g\) assigned the element \(v\in N\), use instead
\[
          Lg=D(v)Wg,\qquad
                  D(v)=\operatorname{diag}(I_{d/2}, v I_{d/2}).       \tag{7}
\]
Again take independent choices across these letters and lists.
Refer to all the operators in this construction as \(Y_i\), using the index \(i\) over all letters when summing over them.
All norms and inverse norms are at most two.

We can make the choices so that the following two properties hold.

1. For the \(s\) involutions \(X_i\) of the pairs and every \(p\),
   \[
        \sum_{i=1}^{s}\|[X_i,p]\|_2^2
             \ge s\|p-I_d\otimes e\|_2^2,\qquad
             e=d^{-1}\sum_{a=1}^d p_{aa}.                           \tag{8}
   \]
   In (6) the conjugated involution is just \(\pm X_i\), so this estimate applies in either direction.
2. With \(P_i=\operatorname{lp}(Y_i p)\) one has
   \[
                      \sum_i\mathrm t(D_0P_i)\le C t                 \tag{9}
   \]
   with an absolute constant, both for the list and for the list of adjoints.

For (8), every basis term other than the identity has independent fair conjugation signs over the list of \(X_i\).
With probability tending to one all these average signs have absolute value at most \(1/2\).
Indeed the \(2h\)-th moment of any such average is \(O_h(s^{-h})\), since a term with an index occurring just once has zero expectation, leaving at most \(h\) distinct indices in a surviving term.
Take \(h\) fixed with \(d^2 s^{-h}\to0\) and use the union bound.
Expanding the matrix coordinates of \(p\) in the orthogonal basis with coefficients in the trace Hilbert space of \(N\) proves (8), as the identity coordinate is exactly \(I_d\otimes e\).

To verify (9) view the pair as one choice of \(W\) and each single letter as one choice.
If \(W\) translates by \(a\), then the rows of \(D_0 Y_i\) use only input coordinates in \(F+a\), with at most the additional set \(F+a+b\) in a pair when \(X_i\) translates by \(b\).
The same sets suffice for the adjoints, since translations have order two, the two translations commute on coordinates, and the factors \(D(v)\) do not change positions.
Conditional on the translations for the \(X_i\), the shifts \(a\) are independent and uniform.
The probability that the sets for distinct choices intersect is \(O(s^2 |F|/d)=O(1/s)\) by a union bound, using that \(F\) is a subspace.
We can thus also require disjointness between choices.
Let \(D_i\) project onto the permitted union for the choice at letter \(i\).
We have \(\sum_i D_i\le2I\).
The lower bound on \(Y_i^*Y_i\) gives \(P_i\le 4Y_i p Y_i^*\), by the range projection formula.
Since \(Y_i^*D_0Y_i\le4D_i\), summing gives (9) with \(C=32\), also for the adjoints.

### Consequences of a loss of dimension

We claim that for sufficiently large \(s\) in either direction
\[
  q=\bigvee_i\operatorname{lp}((I-D_0)Y_i p),\qquad
                   \mathrm t(q)<t\quad\Longrightarrow\quad t>3d/4 .
                                                                         \tag{10}
\]
Suppose otherwise along an unbounded sequence, using \(0<t\le3d/4\).
The letters may all be replaced by their adjoints for the reverse test.
With \(P_i\) as in (9), we have \(\mathrm t(P_i)=t\) by invertibility and \((I-q)P_i=D_0P_i\).
Hence
\[
                    \sum_i\|P_i-q\|_2^2\le2Ct.                    \tag{11}
\]
For each pair the difference on the left of (6) is bounded by the sum of the two trace norms of \(P_i-q\).
Each trace norm is bounded by \(\sqrt{2t}\|P_i-q\|_2\), by the support bound.
Combining (6), (8), (11) and Cauchy–Schwarz gives
\[
               \|p-I_d\otimes e\|_2^2=O(t/\sqrt s)=o(t) .           \tag{12}
\]
This holds for the reverse test by the adjoint calculation after (6).
Here and below little-oh estimates relative to \(t\) hold even along sequences with \(t\to0\).

The unitary term of a pair takes a repeated diagonal coefficient over \(N\) to another such coefficient.
Taking one of these terms with error in (11) at most \(2Ct/s\), (12) proves
\[
           \|q-I_d\otimes f\|_2^2=o(t),\qquad f=d^{-1}\sum_a q_{aa},
                                                                         \tag{13}
\]
by orthogonal projection onto that subspace.
Choose one whole list with total error in (11) at most \(2Ct/s\).
We now use only its unitary terms.
For the forward test write \(E=e,\ F'=f\), and for the reverse test write \(E=f,\ F'=e\).
For a unitary \(Y\) in the original direction, the estimates imply
\[
         \|Y(I_d\otimes E)Y^*-I_d\otimes F'\|_2^2=o(t) .           \tag{14}
\]
In the reverse case this follows by conjugating the reverse comparison by \(Y\).
For every ordinary term \(Wg\) in the selected list this says
\[
                 \|g E g^{-1}-F'\|_2^2=o(t/d).
\]
Here the norm on \(M_N\) uses the single group trace.
Apply this to \(z_i\) and to every \(b z_i\) in that list.
By the triangle inequality, \(F'\) is fixed by conjugation by each such \(b\) up to squared error \(o(t/d)\).
For a term (7), the two diagonal halves in (14) give both
\[
     \|g E g^{-1}-F'\|_2^2=o(t/d),\qquad
     \|v g E g^{-1} v^{-1}-F'\|_2^2=o(t/d).
\]
Thus \(F'\) is also fixed by every assigned \(v\) up to the same order of error.

The gap in the selected list applied to \(F'-\tau(F')\) gives
\[
                   d\|F'-\tau(F')\|_2^2=o(t).
\]
It then follows for the other coefficient \(E\) as well by any one ordinary term in (14) and orthogonal projection off constants.
But (12) now implies \(\|p-(t/d)I\|_2^2=o(t)\), contradicting \(t(1-t/d)\ge t/4\).
This proves (10).

### Application to the two kernels

Apply [the pencil construction of C2079](Yin_C_A2079_v1.md#pencils-over-the-finite-index-subgroup) over the subgroup \(J\) here.
Use the same stabilization of the two matrices to sizes \(a\times n,n\times b\) with \(a,b\le2n\) and \(n\) polynomially bounded in \(s\).
Take the present \(d\), use \(d-n\) added coordinates, and replace the lower left block \(V\) in C2079 (7) by \(\sum_i Y_i\) from the present lists.
The extra coefficients belong to \(M_d(\mathbb CN)\), so the whole matrix is still a linear pencil, including when a lift occurs in both original matrices.
Its adjoint is a linear pencil on the inverse basis with the adjoint coefficients transported to the left.

To spell out why unitarity is unnecessary for this application, let \(p_0\) be the least vertex projection over \(\mathcal N(N)\) containing the kernel of the pencil.
Let \(f\) be the projection of its image to the first \(d\) input coordinates, meaning the range projection of this coordinate map.
The [formula of C1003 (1)–(3)](Yin_C_A1003_v1.md#several-transport-relations) gives the vertex range \(W\) in C2079 (8).
Its projection to the last \(d-n\) output coordinates contains every range of \((I-D_0)Y_i f\), by the coefficient formula and the zero rows in the lower right block.
If the nullity exceeds that of the lower diagonal pencil, the dimension of this projection is less than \(\mathrm t(f)\) by C2079 (11).
Thus (10) here gives \(\mathrm t(p_0)\ge\mathrm t(f)>3d/4\).
One such range already has dimension at least \(\mathrm t(f)-n\) by invertibility, so \(\mathrm t(W)>3d/4-n\).
The same reasoning applies to the adjoint after exchanging blocks.
The two strict excesses contradict orthogonality in C2079 (9), since \(a\le2n\) and \(n/d\to0\).
The [Schur elimination and removal of the extra coordinates](Yin_C_A2079_v1.md#removal-of-the-added-coordinates) therefore prove (3).
Using products of representatives along \(J\le G\le\Gamma\) gives the single coset matrix over \(J\), up to a permutation.
The [recovery argument of C2079](Yin_C_A2079_v1.md#recovering-the-projection) now applies directly to \(J\le\Gamma\), giving (2) and the assertions about the closures and deletion.

### An example without any choice of free lifts giving a gap

Take a nontrivial finitely generated torsion-free group \(W\) with no nontrivial finite quotients.
For instance use the group with no nontrivial finite-dimensional linear representations of [C1222](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace).
A nontrivial finite quotient would give its permutation representation.
Put
\[
                    K=W*W,\qquad F=F_2,\qquad P=K\times F .
\]
Then \(K\) has no nontrivial finite quotient by restriction to the two factors, and is torsion-free by cyclic reduction.

Consider all graphs
\[
          L=\{(\phi(x),x):x\in H\}\le P
          \qquad (H\le F\text{ finitely generated},\ \phi:H\to K
                                      \text{ a homomorphism}).
\]
There are only countably many since \(K,F\) are countable and the data use finitely many generators.
Assign to each \(L\) a distinct element \(h_L\in P\), avoiding the identity and repetitions up to inversion, for example distinct positive powers of one element of infinite order.
Let \(A\) be free abelian on \(e_g\) indexed by \(g\in P\).
Let \(Z\) be free abelian on \(z_{L,gL}\) indexed by the disjoint union of \(P/L\) over all these graphs.
Use the bilinear map \(\beta:A\times A\to Z\) given by
\[
              \beta(e_g,e_{g h_L})=z_{L,gL}
\]
and zero on all other pairs of basis elements.
Left translation on both bases preserves this prescription.
Define
\[
       D=A\times Z,\qquad
       (a,z)(a',z')=(a+a',z+z'+\beta(a,a')),\qquad
       \Gamma=G=D\rtimes P .
\]
Bilinearity gives associativity, the identity is the zero pair, and the inverse is \((-a,-z+\beta(a,a))\).
The subgroup \(Z\) is central in \(D\) and its quotient is \(A\), so \(D\) is nilpotent of class at most two and torsion-free.
The commutator of the lifts of \(e_g,e_{g h_L}\) gives the specified generator \(z_{L,gL}\), since the reversed term vanishes.
Thus \(G\) is generated by \(P\) and the lift of \(e_1\) and is finitely generated.
It is torsion-free by projection to \(P\).
Use the quotient onto \(F\) with kernel \(N=D\rtimes K\).

Take nonidentity \(a,b\) from the respective factors of \(K\).
Inside the kernel of \(K\to W\times W\) the elements \(a b a^{-1}b^{-1},a^2 b a^{-2}b^{-1}\) freely generate a free group of rank two.
Indeed \(b,a b a^{-1},a^2 b a^{-2}\) freely generate by the free product normal form, and multiplying the last two on the right by \(b^{-1}\) is an invertible basis change.
Stabilizers for conjugation by this rank-two group on \(N\setminus\{1\}\) are cyclic or trivial.

To verify this for an element projecting nontrivially to \(K\), consider its image in \(K\) acting on the free product tree with vertices the cosets of the two factors, and one edge per group element joining its two cosets.
This is a tree by the free product normal form and the edge stabilizers are trivial.
An element conjugate into a factor has just one fixed vertex, so its centralizer stabilizes that vertex and meets the indicated kernel trivially.
Every remaining nonidentity element translates the line of repetitions of its cyclic reduction, conjugated back.
As in the [free group argument of C2078](Yin_C_A2078_v1.md#free-quotient), the displacement away from the line is the translation length plus twice the distance to the line.
The centralizer acts by translations on that line with trivial kernel by the edge stabilizers.
For a nonidentity element in \(D\), the action of \(K\) permutes the bases of \(A,Z\) freely because \(K\cap g L g^{-1}=\{1\}\) for each graph, by projection to \(F\).
No nonidentity element of \(K\) can preserve the finite nonempty support of the pair.
This proves the assertion on stabilizers.
The [energy estimate of C2078 (6)](Yin_C_A2078_v1.md#wreath-products) gives (1).

Finally let \(G'\le G\) be any subgroup of finite index and \(\psi:G'\to F'\) any surjection onto a nonabelian free group.
We have \(K\le G'\) by the permutation action on the finite coset space and the absence of nontrivial finite quotients of \(K\).
The image \(\psi(K)\) is trivial since free groups separate nonidentity elements by finite quotients.
For the latter fact spell any nonempty reduced word on a path of distinct vertices and complete the partial permutations of all the labels to permutations on those vertices, so the two endpoints remain distinct.
Also \(\psi(D\cap G')\) is trivial, being a nilpotent normal subgroup of \(F'\).
If nontrivial it would have a nontrivial characteristic center, a normal abelian subgroup.
Such a subgroup would be cyclic by the axis argument for centralizers.
Its normalizer preserves the axis and acts on it faithfully by translations since a reflection would have square fixing a vertex and free groups are torsion-free.
Thus this normalizer cannot contain \(F'\).

It follows that \(\psi\) factors through the image of \(G'\) in the original \(F\), since \(N\cap G'=(D\cap G')\rtimes K\).
Any finite family in \(G'\) with freely independent images under \(\psi\) therefore projects to a freely independent family in \(F\).
Its projections into \(P\) belong to one of the graphs \(L\), by prescribing the \(K\) component on this free basis.
The corresponding \(z_{L,L}\) is fixed under conjugation by all these lifts, since \(D\) centralizes it.
A positive power belongs to \(D\cap G'\le\ker\psi\) and remains nontrivial.
The point mass there contradicts a conjugation gap for these lifts on the nonidentity elements of \(\ker\psi\).
This verifies the claimed distinction even after passage to finite index.
It does not disprove the existence of opposite rank residues.

## Current assessment

[Selected decision](#decision-reviewed-whole-conjugation-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:11 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact residue criterion (2), finite-index comparison (3), scope under the two gap formulations and the finitely generated torsion-free example excluding all free-lift gap tests even up to finite index. |
| argument | [Argument](#argument) | The permutation estimates and finite covers, independent paired letters and nonunitary trace inequality, simultaneous two-sided test (10), assembly and descent, and the nilpotent extension with all the prescribed stabilizers. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Finite graph and cyclic covers, polynomial bounds, two-sided comparison using the extra rows, elimination with rational entries and recovery of the original projection. |
| dependency | [C2078](Yin_C_A2078_v1.md#decision-reviewed-free-lifts) | Gap under cyclic or trivial stabilizers in (6) and the centralizer calculation. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Single-projection formula and range equality for the pencil and its adjoint. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Availability of a nontrivial finitely generated torsion-free group without nontrivial finite-dimensional linear representations. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with full deletion in the stated Task scope. |

### Decision reviewed-whole-conjugation-gap

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:18 |
| status | proved |
| reason | I accept (2) and (3) at the whole-group gap and under (1), and the example excluding every free-lift gap test after passage to finite index. The residue monoid need not be known and the general deletion question remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact residue criterion (2), finite-index comparison (3), scope under the two gap formulations and the finitely generated torsion-free example excluding all free-lift gap tests even up to finite index. |
| argument | [Argument](#argument) | The permutation estimates and finite covers, independent paired letters and nonunitary trace inequality, simultaneous two-sided test (10), assembly and descent, and the nilpotent extension with all the prescribed stabilizers. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Finite graph and cyclic covers, polynomial bounds, two-sided comparison using the extra rows, elimination with rational entries and recovery of the original projection. |
| dependency | [C2078](Yin_C_A2078_v1.md#decision-reviewed-free-lifts) | Gap under cyclic or trivial stabilizers in (6) and the centralizer calculation. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Single-projection formula and range equality for the pencil and its adjoint. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Availability of a nontrivial finitely generated torsion-free group without nontrivial finite-dimensional linear representations. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with full deletion in the stated Task scope. |
| review | [R2047](../audits/reviews/Yin_R_A2047_v1.md#finding) | Independent verification of the full statement and proof, including both paired tests, the dimension bounds, finite-index comparison and the example. I also checked the earlier coverage of the cover and comparison arguments in R2046 and of the cyclic stabilizer estimate in R2045. |
