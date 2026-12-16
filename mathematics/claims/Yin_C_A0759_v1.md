---
author: Yin
---

# One omitted triangle in hyperlinear images and an obstruction for projective models

On 16 December 2026 UTC a delegated researcher for Yin investigated [A0007](../tasks/Yin_T_A0007_v4.md#contract) along [S33](../strategies/Yin_S_A0033.md#route) and [S48](../strategies/Yin_S_A0048.md#the-free-kernel-and-the-labels), starting from [C753](Yin_C_A0753_v1.md#statement).
I suggested identifying all omitted boundaries with powers of one central element.
The delegate obtained the exact weight criterion, the restriction to one defect and the obstruction for scalar defects proved here.
We distinguish scalar agreement on a full block from small Hilbert–Schmidt error inside a block.

## Statement

1. Given the diagonal factorization below, the strict inequality (1) gives a negative integral logarithm on a hyperlinear overgroup whenever the original group is hyperlinear.
   It is impossible for a sofic group.
   Finite orders divisible by the characteristic are included.
2. On the [three-coordinate system](#triangle-relations-and-restriction-of-the-indices) over a field with at least \(4096\) elements, one nonidentity defect on a single matching at one point in a hyperlinear image would refute A0007.
   All other triangles outside the allowed matching are required to be trivial.
   One specified omission can survive in an actual group, with no assertion of hyperlinearity.
   The same test applies to the [two specified grids](#semidirect-products-central-quotients-and-transitivity) in characteristic two and in degree four over a subfield.
3. For the cubic fields and degree-four extensions in [the projective test](#a-restriction-on-projective-approximations), the three assertions there rule out the stated scalar approximations, even with no common denominator on the phases.
   The conclusions include the indicated block, normalizer and [central quotient tests](#central-quotients-of-groups-locally-embeddable-in-finite-groups).
   They leave open general unitary approximations to the unmarked relations with a separated marked value.

Use left convolution, the canonical group trace summed on matrix diagonals, and zero omitted in the logarithm, as in [A0007](../tasks/Yin_T_A0007_v4.md#upgraded-question).
In unitary approximations the matrix trace is normalized.
Here a group locally embeddable in finite groups is one in which each finite subset admits an injective map to a finite group preserving every product within that subset.

## The exact weight for the diagonal test

Write \(k=\mathbb F_q\), \(q=p^a\), for the field of the test.
Suppose \(H\) is a countable hyperlinear group with elements \(h_1,\ldots,h_n\) and a factorization over \(kH\)
\[
                 \operatorname{diag}(1-h_i)=UV,\qquad
                   U\in M_{n,m},\quad V\in M_{m,n}.
\]
Put \(d_i=\operatorname{ord}(h_i)\) and \(1/\infty=0\).
If
\[
                        \sum_{i=1}^n (1-1/d_i)>m,                    \tag{1}
\]
a countable hyperlinear overgroup of \(H\) has an integral matrix with rational group-ring inverse and strictly negative logarithm.
This includes the case \(p\mid d_i\) for any of the finite orders.
If all the surviving elements have infinite order, deleting the trivial positions gives the [direct test on \(H\) in C753](Yin_C_A0753_v1.md#the-integral-logarithm), with logarithm \(a(m-r)\log p\) for \(r\) survivors.
For arbitrary orders, \(r>2m\) suffices for (1).

Here is a construction giving the entire weight in (1) as a limit.
For \(d_i<\infty\) use \(b_i=d_i\), and for \(d_i=\infty\) choose a large positive integer \(b_i\).
Take a prime \(l\ne p\) and an integer \(s\ge1\).
Over \(\langle h_i\rangle\) amalgamate with
\[
                   (C_l^s)^{b_i}\rtimes\langle h_i\rangle
\]
where \(h_i\) cyclically shifts the \(b_i\) sites.
The second factor in each amalgamation is hyperlinear.
For finite \(d_i\) it is finite, and for infinite \(d_i\) the reductions of the cyclic action group modulo arbitrarily large multiples of \(b_i\) separate elements in finite groups.
The [amalgamation result of C647](Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) applies successively, including at a trivial subgroup.
Denote by \(J\) the resulting countable hyperlinear group.

In the algebra of the lamps attached at \(i\), take at each cyclic coordinate the two projections given by its group average and the complement of the average.
They lie over \(\mathbb Z[1/l]\).
The joint projections obtained by choosing one of the two in each coordinate are pairwise orthogonal and sum to the identity.
Their traces are the probabilities of the corresponding choices under independent sampling with probabilities \(1/l,1-1/l\), by taking identity coefficients.
The shift permutes these projections.
The total weight of orbits shorter than \(b_i\) tends to zero as \(s\rightarrow\infty\).
Indeed a nonidentity cyclic shift fixing the string of choices forces two distinct sites to agree in all \(s\) choices.
For that shift the probability is at most \((l^{-2}+(1-1/l)^2)^s\), and there are at most \(b_i-1\) such shifts.

In each orbit of length \(b_i\) omit one of its projections and sum the remaining projections over these orbits to obtain \(Q_i\).
The trace tends to \(1-1/b_i\), since all members of an orbit have the same weight.
For \(b_i=1\) take \(Q_i=0\).
The element \(Q_i h_i Q_i\) has \(b_i\)-th power zero, since an uninterrupted path of that length encounters an omitted projection.
Thus \(Q_i(1-h_i)Q_i\) is invertible in the corner with identity \(Q_i\), by the finite geometric series, with the factorization trivial when \(Q_i=0\).
The conclusion holds also after reduction modulo \(p\).
Consequently \(Q=\operatorname{diag}(Q_i)\) factors modulo \(p\) through \(I_m\) over \(kJ\).
Choose the \(b_i\) first and then \(s\) such that \(\operatorname{tr}Q>m\), using the unnormalized matrix extension of the canonical group trace.
For a common denominator of these projections take a sufficiently large power of \(l\).
By [C464, (1)–(2)](Yin_C_A0464_v1.md#statement), for any \(P>1\) a power of \(p\) congruent to one modulo this denominator there is an integral matrix of size \(a(m+n)\) over \(J\), invertible over \(\mathbb QJ\), with logarithm
\[
                          a(m-\operatorname{tr}Q)\log P<0 .
\]
This is the omitted-zero convention in A0007, and here the matrix has zero kernel.

For comparison, in a sofic \(H\) the opposite inequality to (1) is necessary.
In permutation models of the regular trace apply the given matrix identity using words for all its labels, over \(k\).
Each of the finitely many group equalities used in a matrix entry fails on a fraction of columns tending to zero.
Thus the error of the identity has ordinary rank divided by the permutation degree tending to zero, by summing the errors over the entries.
The normalized rank of \(1-\sigma\) is one minus the number of cycles divided by the degree over every field, since the kernel consists of functions constant on cycles.
For finite \(d_i\) almost every point lies on a cycle of exactly \(d_i\), by the fixed fractions of powers through \(d_i\).
For \(d_i=\infty\) the fraction on cycles of any fixed bounded lengths tends to zero.
It follows that the left side of (1) is at most \(m\).
We use the [permutation trace characterization in BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001).
This explains the weight and the strict threshold of this comparison without asserting a converse for a group below the threshold.

## Triangle relations and restriction of the indices

Use \(Z=k^3\), \(d_t=(1,t,t^2)\), the line \(i(z,t)=z+k d_t\), and arbitrary group labels \(\lambda_{z,u},\rho_{z,v},\xi_{i,u}\), where \(u,v\in k\) and \(i\) ranges over the lines of these directions.
Write
\[
          r(z,u,v)=\lambda_{z,u}\xi_{i(z,v-u),u}\rho_{z,v}^{-1}.
\]
An unmarked relation requires \(r(z,u,v)=1\).
The order of \(r(z,u,v)\) equals that of \(\lambda_{z,u}^{-1}\rho_{z,v}\xi_{i(z,v-u),u}^{-1}\), since this is a conjugate of its inverse.

For any rectangular grid \(\mathcal D=C_0\times C_1\times C_2\) in \(Z\) satisfying
\[
                        2\sum_{\nu=0}^2(|C_\nu|-1)<q-1,              \tag{2}
\]
use the coordinatewise Lagrange polynomials \(f_b\) of [C753, (4)](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks).
They equal the point indicators on the grid, and the sum of \(f_b f_{b'}\) on each whole line is zero by (2).
Suppose all defects are confined to points of \(\mathcal D\).
Multiplying the arrays \(f_b(z)\lambda_{z,u}^{-1}\) and \(f_{b'}(z)\rho_{z,v}\) through \(m=q^3\) positions gives the direct sum over \(b\in\mathcal D\) of
\[
           \big(\lambda_{b,u}^{-1}(1-r(b,u,v))\rho_{b,v}\big)_{u,v\in k}. \tag{3}
\]
Indeed subtracting \(\xi_{i,u}\) inside the sum on each line costs zero and leaves precisely this correction at the grid point.
Thus after multiplying rows and columns by units we have a width \(m\) factorization for the blocks \((1-r(b,u,v))_{u,v}\).
When the possible defects at each point lie on a matching \(v=\sigma_b(u)\), with \(\sigma_b\) a permutation, this gives the diagonal test after reordering the columns.
No restriction on reuse of lines at different points is needed for (3).

For a subfield \(k_0\subseteq k\) one may pull back a tuple over \(k\) to \(k_0\).
The allowed maps here are
\[
 \begin{split}
   z&\longmapsto z_*+\beta A_{\tau,\gamma}z,\qquad
   A_{\tau,\gamma}z=(z_0,\ \tau z_0+\gamma z_1,\
             \tau^2z_0+2\tau\gamma z_1+\gamma^2 z_2),\\
   u&\longmapsto u_*+\gamma u,\qquad
   v\longmapsto v_*+\gamma v,\qquad
   \tau=v_*-u_*,\qquad \beta,\gamma\in k^\times .
 \end{split}                                                           \tag{4}
\]
Here \(z_*\in k^3\) and \(u_*,v_*\in k\).
The image of \(d_t\) under \(A_{\tau,\gamma}\) is \(d_{\tau+\gamma t}\).
Use as the image of each \(k_0\)-line its containing \(k\)-line of the image direction.
This gives a well-defined pullback on each of the three label sets separately and carries the defect to its value at the transformed indices.

Suppose \(q\ge4096\) and a tuple has all possible defects at a **single point** and on the matching \(v=u+t_*\) there.
If one such defect is nonidentity, take the grid of [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks), with \(|C_\nu|=\lfloor q/6\rfloor\) and \(n=q|\mathcal D|>8m\).
For each \(b\in\mathcal D\) and each \(u\) pull the tuple back by a bijection (4) sending the point \(b\) and the pair \(u,u+b_0\) to the detected indices.
Take \(\gamma=\beta=1\), fix the two label translations by the designated pair and then choose \(z_*\) to send \(b\) to the designated point.
The defects of that copy are confined to \(b\) and to its matching \(v=u+b_0\).
In the direct product of these finitely many tuples all \(n\) marked positions survive, since at each one the designated copy has nonidentity value.
For hyperlinear targets the generated subgroup of this product is hyperlinear, by tensoring the normalized unitary models of the finitely generated subgroups in the factors.
The trace is the product of the traces and multiplication error is at most the sum of the errors, by telescoping in the normalized Hilbert–Schmidt norm.
For sofic targets the Cartesian products of the permutation models give the same conclusion for soficity.
Now (1) holds since \(n/2>m\).
Thus any such detection in a hyperlinear group would disprove the implication in A0007, and a sofic group cannot detect even one position.

## Semidirect products, central quotients and transitivity

Take \(B,E,F,\partial\) as in [C753, (5)–(8)](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels), including all the lines and formal edge symbols.
For any chosen set of omissions let \(F_0\) be freely spanned by the remaining basis symbols and put
\[
                        M=E/\partial F_0,\qquad G=M\rtimes B .
\]
The proof of injectivity of \(\partial\) there uses all triangles before any choice of omissions.
It gives an embedded copy \(N\) of the free \(\mathbb Z B\)-module on the omitted boundaries inside \(M\).
The [specific lifted labels of C753](Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) have the indicated \(r\)'s as these boundaries.
One can therefore take just the omissions at one point with \(v=u+t_*\), or even one omitted triangle.

To prescribe central values take \(A=\mathbb Z\) or \(\mathbb Z/l\mathbb Z\) with trivial \(B\)-action and a chosen generator \(z_A\).
For arbitrary integers \(c_i\) there is a module map \(\varphi:N\rightarrow A\) taking the \(i\)-th omitted boundary to \(c_i z_A\), by applying augmentation on its coefficient.
In
\[
         M'=(M\oplus A)/\{(w,-\varphi(w)):w\in N\}
\]
the subgroup \(A\) still embeds, by looking at the first component.
In \(M'\rtimes B\) it is central.
If all \(c_i=1\) and there is at least one omission, the natural map from \(G\) onto \(M'\rtimes B\) is surjective because the image already contains \(A\).
The conjugated inverses used for \(h_i\) then have common value \(-z_A\) in additive notation.
For the original grid, any hyperlinear image of this quotient with \(z_A\) nontrivial would suffice by (1).

Here are two further choices giving detection from a single position of a grid.
The finite fields and subfields can be obtained by the [finite field description used in C753](../literature/pdf/Hun74.pdf#page=307).
For the subfield of cardinality \(Q\) in a field of cardinality \(Q^r\), the roots of \(X^Q-X\) form a subfield and are distinct, and they belong to the larger field since they satisfy \(X^{Q^r}=X\).

* In characteristic two take \(k=\mathbb F_{2^{30}}\), \(C_0=\mathbb F_{2^{10}}\), and \(C_1,C_2\) additive subspaces of codimension three over \(\mathbb F_2\) containing \(C_0\).
  The grid satisfies (2) since \(2(2^{10}+q/4)<q-1\), and \(q|\mathcal D|/m=16\).
  Omit the triangles at \(b\in\mathcal D\) with \(v=u+b_0\).
  In (4) take \(\beta=\gamma=1\), \(z_*=(a,b',c)\in\mathcal D\), \(u_*=d\) and \(v_*=d+a\).
  The mapping of \(Z\) is
  \[
                   (x,y,w)\longmapsto(x+a,y+ax+b',w+a^2 x+c).
  \]
  It sends the grid into itself because \(ax,a^2x\in C_0\) there.
  Its restriction is a bijection by injectivity and finiteness.
  It preserves the rule \(v-u=x\) and acts transitively on omitted triangles, since the four parameters can send the omitted triangle at \(z=0,u=v=0\) to any other one.
  Consequently any one surviving defect gives simultaneous detection by the finite product argument above.

  These permutations even act by automorphisms of \(G\).
  Let \(P_e=\left(\begin{smallmatrix}1&0\\ e&1\end{smallmatrix}\right)\), so \(P_eN_sP_e^{-1}=N_{s+e}\) for the matrices of C753.
  Conjugation by \(P_d\otimes P_{d+a}\) gives the map \(\theta\) of \(B\) sending \(L_{z,u}\) to \(L_{A_{a,1}z,u+d}\) and \(R_{z,v}\) to \(R_{A_{a,1}z,v+d+a}\).
  Indeed this is true on all \(d_t\) by (6) of C753 and hence on all \(z\) by linearity of the nonconstant terms, since three distinct \(d_t\) span \(k^3\).
  The inverse conjugation permutes these labels back.
  Denote the full index change by primes.
  Send \(e^L_{z,u},e^R_{z,v}\) to the corresponding primed symbols and \(e^X_{i,u}\) to \(L_{z_*,u'}e^X_{i',u'}\), extending by \(\theta\) on coefficients.
  This is bijective on \(E\) by the permutation of bases and multiplication of individual symbols by group units.
  The identity \(\theta(L_{z,u})L_{z_*,u'}=L_{z',u'}\) follows since the row labels add in \(z\) under multiplication.
  Hence each boundary maps to the primed boundary, and the map induces an automorphism of \(M\) intertwining the action with \(\theta\).
  Together these maps give the stated automorphism of \(G\).

* For any field \(K\) of size \(Q\ge4096\) let \(k\) be the extension of degree four and let \(C\subset k\) be a hyperplane over \(K\).
  Set \(C_\nu=C\) and use again \(v=u+b_0\) at \(b\in C^3\).
  Here \(q=Q^4\), \(|C|=Q^3\), (2) holds and \(q|C|^3/m=Q\).
  At a chosen omission \((b,u_*,v_*)\), use (4) from \(K\) with \(z_*=b\), \(\gamma=1\), \(\beta\notin C\).
  A point mapping into \(C^3\) must first have \(z_0=0\) by the first coordinate, then \(z_1=0\) by the second and then \(z_2=0\) by the third.
  The only omissions of the restricted tuple are therefore at zero on \(v=u\).
  The specified defect survives at \(u=v=0\) whenever it survived originally.
  The one-point argument over \(K\) applies.

These implications use only the triangle identities after the initial construction of \(G\).
In particular they also apply when no commutativity among the translated module generators is imposed in the image.

## A restriction on projective approximations

Give a complex matrix algebra its normalized trace and use the norm \(\|X\|_2^2=\operatorname{tr}(X^*X)\) with this trace in the approximation statements.
Here the matrix sizes can be unbounded.
A basic case of the restriction will have arbitrary unitary tuples in which every unmarked triangle word is exactly scalar, with the scalars tending to one.
The marked words need satisfy no such condition in the one-point result.

For a more general statement suppose the unitary tuple at coordinate \(j\) permutes an orthogonal decomposition into nonzero blocks, possibly of different sizes.
Use block weights equal to their dimensions divided by the total dimension.
Say that a word agrees with a given scalar off exceptional blocks if it acts there by that **same** scalar on each entire block and the exceptional blocks have total weight tending to zero.
Both the scalar and the exceptional set may depend on the word and on \(j\).

Fix a prime \(p\ge4096\) and put \(K=\mathbb F_{p^3}\).

1. Over \(K\) omit any part of one matching \(v=u+t_*\) at a single point.
   Suppose each unmarked triangle agrees off exceptional blocks with a scalar tending to one.
   If each marked triangle agrees off exceptional blocks with some scalar, all those scalars tend to one as well.
   This also holds for the hyperplane grid over the extension of \(K\) above.
2. With no exceptional blocks, the assumption on the marked triangles in part 1 is automatic.
   This includes arbitrary choices of a single orthogonal block at each coordinate.
   Thus the exact scalar condition on unmarked relations alone forces every marked word to tend to the identity.
3. For the original grid \(C^3\) over \(K\), \(|C|=\lfloor |K|/6\rfloor\), suppose again that each triangle agrees off exceptional blocks with some scalar.
   Assume that the unmarked scalars tend to one and that the marked scalars differ by quantities tending to zero from one common scalar at each coordinate.
   Then the common scalar tends to one.
   The set \(C\) may be arbitrary of this size.

In each case agreement off exceptional blocks with scalars tending to one implies convergence to the identity in normalized Hilbert–Schmidt norm, since the norm of the difference on the remaining blocks is at most two.
The same proofs allow a direct sum of tuples satisfying the hypotheses with different scalars on the summands, when the requisite limits of the errors hold in weighted mean square.
Otherwise pass to a subsequence and choose one summand each time on which the sum of the finitely many squared errors tends to zero and one marked error stays positive.
This is possible since the latter errors are bounded and summands with large input error have vanishing total weight.
In the assertion with exceptional blocks count their weights among the nonnegative input errors.

### The discrete comparison

Use a free ultrafilter on the coordinates and the bi-invariant distance counting the total weight of blocks on which two maps differ, including blocks sent to different targets.
The distance is bi-invariant since the maps permute blocks of equal dimension.
The group generated by finitely many tuples in this metric ultraproduct is sofic.
For clarity, fix a coordinate and finitely many word tests.
Choose identifications of the blocks of each size with one model space.
For that size the finitely many internal block maps of the generators generate a linear group.
By [Malcev's theorem](../audits/literature/Nic13/Yin_U001.md#nic13-u001), use a finite quotient separating every nonidentity internal map of a tested word fixing a block.
Let the maps act by left translations in the finite quotient over each block, with copies chosen so the total fibre size is proportional to the block dimension.
The copies can be chosen by taking a common multiple of the finite quotient sizes.
This realizes the exact counts of the tested words as moved fractions.
Trivial words in the metric ultraproduct have vanishing moved fraction along the ultrafilter.
For a finite set of nontrivial words their moved fractions are simultaneously bounded below by a positive constant on a set in the ultrafilter.
Taking a sufficiently large fixed Cartesian power and then choosing the coordinate with the trivial-word errors sufficiently small realizes the permutation tests.
This is the [block argument of C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) with equality of maps in place of projective equality.

For a tuple whose triangle words agree with scalars off exceptional blocks, the triangle values in this ultraproduct lie in the central subgroup
\[
                        A=\prod_{j\rightarrow\omega}(\mathbb R/\mathbb Z)_{\rm disc}
\]
of scalar sequences, written additively via \(x\mapsto e^{2\pi\mathrm i x}\).
The subscript means equality along the ultrafilter, without replacing phases by their usual limits.
We may include any finite number of specified scalar sequences among the generators.
Taking tensor products of tuples with the tensor product block decompositions adds their scalar arrays in \(A\), since the exceptional weight is at most the sum of the original exceptional weights.
Taking complex conjugates negates the arrays.
We can thus form any fixed integer linear combination of arrays, including after any index changes (4).
We can also add arbitrary scalar functions on any of the three types of edge labels, with the appropriate sign, by multiplying those label matrices by scalar sequences.
Every resulting tuple has a sofic group for the discrete comparison.
Only finitely many tensor factors at a time are used.

### Scalar defects at one point over the prime field

Suppose such a scalar array over \(\mathbb F_p\) vanishes in \(A\) except possibly at one point.
Its matrix \(W(u,v)\) there must have the form \(a(u)+b(v)\) in \(A\).
We prove this assertion without a bound on the scalar orders.

The allowed matrices form an additive group containing all row and column terms.
It is invariant under independent translations of \(u,v\) and simultaneous multiplication by nonzero field elements, by (4) choosing the point to stay fixed.
Subtract row and column terms to arrange \(W(u,0)=W(0,v)=0\).
Suppose the resulting matrix is nonzero.
For a one-dimensional direction \(L\) in the affine plane \(\mathbb F_p^2\), sum the translates of \(W\) by its \(p\) elements to get a function \(W_L\) constant on cosets.
The sum of these functions over the \(p+1\) directions is \(pW+\sum_{u,v}W(u,v)\), since zero is counted \(p+1\) times and each nonzero displacement once.
The two axis directions contribute a row or column term.
If some entry has infinite order, \(pW\) still has a nonzero mixed difference, so a nonaxis \(W_L\) is nonconstant.

More generally if a nonaxis \(W_L\) takes two values with difference \(b\) satisfying \(pb\ne0\), these functions give a nonzero matrix supported on a perfect matching.
Indeed write \(W_L=f(\alpha u+\beta v)\), \(\alpha\beta\ne0\).
For \(s\in\mathbb F_p\) sum \(f(c(\alpha u+\beta v)+s)\) over \(c\ne0\).
The result is \((p-1)f(s)\) on the zero line and \(\sum_x f(x)-f(s)\) elsewhere.
Subtract the result for a second \(s\) and remove the constant off the line.
The remaining value on the line is \(pb\).
Use the same argument in the infinite order case, where a nonaxis \(W_L\) must have two values with difference of infinite order.
Indeed if all such differences were torsion, the finite sum giving the mixed differences of \(pW\) would be torsion.
A nonzero matching with affine permutation of the columns can be copied to all points of the interpolation grid by point translations and tensor products.
Formula (3) and the sofic inequality following (1) preclude this, since every one of the \(p\lfloor p/6\rfloor^3\) positions contributes at least \(1/2\).

It remains to consider the case where every entry of the normalized matrix is torsion.
The subgroup they generate is finite cyclic, since the elements killed by a fixed positive integer \(d\) in \(A\) are the constant \(d\)-torsion sequences.
Indeed each such sequence takes its values among finitely many possibilities on a set in the ultrafilter.
By multiplying the matrix by a suitable integer, we may suppose its entries generate a group of prime order \(l\).
If \(l\ne p\), a nonaxis \(W_L\) must again be nonconstant by the sum over directions, and its nonzero differences survive multiplication by \(p\).
This gives the same contradiction.

For \(l=p\), write \(W\) in units of a generator of this cyclic group and interpolate its matrix as a polynomial over \(\mathbb F_p\) of degrees at most \(p-1\) in each variable.
There is a mixed monomial.
Choose among these a term \(c u^i v^j\) with largest \(i\), and then largest \(j\).
Apply the unit forward differences \(i-1\) times in \(u\) and \(j-1\) times in \(v\).
All other terms have become row or column terms, and the remaining mixed term is \(c i!j!uv\).
Both factorials are nonzero.
Removing row and column terms and multiplying by an integer gives the array \(uv\).
In multiplicative notation let \(g\) be the order \(p\) element used in this array.
By point translations and tensor products we obtain the same defect \(g^{uv}\) at every grid point and trivial defects elsewhere.

In \(\mathbb F_p[C_p]=\mathbb F_p[T]/(T^p)\), \(T=g-1\), the regular matrix rank of \((g^{uv})_{u,v=0}^{p-1}\), divided by \(p\), is \((p+1)/2\).
Change the monomial columns of this evaluation matrix to the monic polynomials
\[
                       P_j(X)=\prod_{a=0}^{j-1}(X-g^a).
\]
The column change is invertible and triangular.
Column \(j\) now vanishes in rows \(u<j\), and for \(u\ge j\) its value is \(T^j\) times a unit since each difference has first coefficient \(u-a\ne0\).
Factoring \(T^j\) from each column therefore leaves a triangular matrix whose diagonal entries are units.
Multiplication by \(T^j\) has ordinary rank \(p-j\) in the regular module.
This proves the formula by summation.
Subtracting the all-ones matrix loses at most one unit of normalized rank.
Hence each block of (3) after removing the outer units has normalized rank at least \((p-1)/2\).
This lower bound applies in the permutation models of the sofic group in the discrete comparison.
Represent \(g\) by one fixed word and use its powers for the entries.
Almost every point is on a \(p\)-cycle, and each cycle gives exactly the regular module calculation.
All identities in (3) have vanishing normalized rank error as before.
Thus
\[
                  \lfloor p/6\rfloor^3 (p-1)/2\ \le\ p^3 ,
\]
contrary to \(p\lfloor p/6\rfloor^3>8p^3\).
This proves the one-point assertion for all orders.

### Projection onto a coordinate over the cubic extension

Write \(Q=|K|=p^3\) and for \(c\in K\) put \(L_c(z)=z_2-2cz_1+c^2z_0\).
For a scalar array \(\eta(z,u,v)\) in \(A\) form
\[
           F_c(x,u,v)=\sum_{L_c(z)=x}\eta(z,u,v).
\]
The array \(F_c(L_c(z),u,v)\) is available by summing the translates of \(\eta\) over the kernel of \(L_c\).
For any \(x,y,w\in K\), so is
\[
          Q\,\mathbf 1_{\{L_c(z)=w\}}\bigl(F_c(x,u,v)-F_c(y,u,v)\bigr). \tag{5}
\]
Indeed for \(a\in K^\times\) replace \(L_c(z)\) by \(a(L_c(z)-w)+x\) by a dilation and translation of \(z\), and subtract the corresponding sum with \(y\).
The off-level value is the constant in \(z\) equal to \(F_c(y,u,v)-F_c(x,u,v)\).
Remove it by changing \(\xi_{i,u}\), since \(i\) specifies \(t=v-u\).

Fix \(u_*,v_*,\gamma\in K\) with \(\gamma\ne0\) and
\[
                     (\tau-c)/\gamma\notin\mathbb F_p,
                     \qquad \tau=v_*-u_* .
\]
On substituting \(A_{\tau,\gamma}z\) for \(z\) with \(z\in\mathbb F_p^3\), the coordinate \(L_c\) becomes
\[
                       (\tau-c)^2z_0+2\gamma(\tau-c)z_1+\gamma^2z_2.
\]
It is a bijection onto \(K\), since the ratio has degree three over \(\mathbb F_p\) and \(p\) is odd.
Consequently (5) restricts under (4) to a one-point matrix on the prime field.
The preceding assertion gives
\[
   Q\,\Delta_{u}\Delta_{v}\big(F_c(x,u,v)-F_c(y,u,v)\big)=0
                   \quad\text{in } A                              \tag{6}
\]
on the rectangle \(u\in u_*+\gamma\mathbb F_p,\ v\in v_*+\gamma\mathbb F_p\).
Here \(\Delta_u,\Delta_v\) denote any two-point differences in their specified variables within this rectangle.

Now pass to the ordinary circle limits of the scalar sequences along the ultrafilter.
These limits exist by compactness, and taking limits is an additive homomorphism from \(A\) to \(\mathbb R/\mathbb Z\).
Every mixed difference in (6) **before** multiplication by \(Q\) is a constant sequence in \(A\), since it is killed by \(Q\).
Thus its value in \(A\) is exactly its circle limit regarded as a constant sequence.
This distinction is needed for orders divisible by \(p\).

In fact on the above rectangle the entire limiting array \(F_c(L_c(A_{\tau,\gamma}z),u,v)\) can be realized exactly as a scalar array in the discrete comparison over the prime field, using \(u=u_*+\gamma u'\), \(v=v_*+\gamma v'\).
To see this take the difference between the original restricted array in \(A\) and the desired constant sequence of arrays.
By (6) and the preceding observation, all its mixed differences in \(z,u',v'\) vanish.
Subtract its value at a fixed point of \(z\), using \(\xi\).
At each \(z\) the resulting matrix has zero mixed differences in \(u',v'\), so equals the sum of its first column and first row minus its corner, and is removable by changes of \(\lambda,\rho\).
All these corrections are scalar sequences and preserve the block conditions in the discrete comparison.
This proves the realization assertion.

### The matching at one point

For part 1 take a surviving circle limit of a marked defect, passing to a subsequence first if necessary.
Let its indices be \(b,u_*,v_*\).
Take \(c\ne t_*\) and choose \(\gamma\) with \((t_*-c)/\gamma\notin\mathbb F_p\).
In the limiting array all unmarked positions vanish.
Hence the restriction just realized on the prime field is concentrated at the one point with coordinate \(L_c(b)\).
There its matrix is supported on \(u'=v'\) and has a nonzero entry at \(u'=v'=0\).
A matrix of this kind cannot be a sum of row and column terms, since a two by two rectangle can include the nonzero position and have its other three entries off the diagonal.
This contradicts the prime field assertion.
Part 1 for the larger hyperplane grid follows by the restriction already proved in (4).

For part 2, at each coordinate take the image of the tuple in the projective unitary group.
It is a finitely generated linear group by the conjugation action on the full matrix algebra, so is residually finite by Malcev's theorem.
All unmarked relations hold there.
The one-point matching test, after the hyperplane restriction when needed, forces every marked value to be trivial there as well.
Indeed a surviving value would already survive in a finite group.
Every marked triangle word is therefore scalar in the original tuple and part 1 applies.

### The original grid with a common central value

Suppose in part 3 that the common scalar has a nonzero circle limit \(a\) in additive notation, after passing to a subsequence.
The limiting array is
\[
                    a\,\mathbf 1_{C^3}(z)\mathbf 1_{\{v-u=z_0\}} .
\]
Put \(s=|C|\), so \(p\nmid s\) since \(6s=Q-r\) with \(1\le r\le5\).
For \(c=0\) the limit of \(F_0\) is
\[
                  s a\,\mathbf 1_C(x)\mathbf 1_C(v-u).             \tag{7}
\]
There is an affine \(\mathbb F_p\)-line in \(K\) avoiding zero and meeting both \(C\) and its complement.
Indeed choose nonzero elements in the two sets, the second outside the \(\mathbb F_p\)-span of the first, which is possible by their sizes.
On the line \(t=\tau+\gamma j\) the function \(j\mapsto\mathbf 1_C(t)\) takes both values.
If a matrix \(f(v'-u')\) on the prime field has vanishing mixed differences, \(f-f(0)\) is additive, by writing its entries using the first column and row.
An additive map on \(\mathbb F_p\) has image size one or \(p\), so it cannot take exactly two values.
Taking the \(x\)-difference across \(C\) in (7) and applying (6) now gives \(Qsa=0\).
In particular \(a\) has finite order.
By taking tensor powers we can assume it has prime order \(l\).

If \(l=p\), the realization assertion gives a scalar array (7) on the prime field with \(x=L_0(A_{\tau,\gamma}z)\).
The translates of \(\mathbf 1_C\) span all \(\mathbb F_p\)-valued functions on the additive group of \(K\).
In fact the augmentation ideal of \(\mathbb F_p[K^+]\) is generated by three commuting differences of basis generators from the identity, each with \(p\)-th power zero.
The ideal is nilpotent, so an element with augmentation \(s\ne0\) is a unit.
Translation of the coordinate \(x\) is possible by translating \(z\), by the bijection above.
Taking integer combinations of these translates therefore gives an array at one point with matrix \(sa\,\mathbf 1_C(\tau+\gamma(v'-u'))\), contrary to the two-value test and the one-point assertion.

If \(l\ne p\), use \(c=-1/2\).
In units of \(a\) the limit of \(F_c\), for \(t=v-u\), is
\[
       \mathbf 1_C(t)\, f(x-c^2t),
       \qquad f(w)=\sum_{y\in K}\mathbf 1_C(y)\mathbf 1_C(w-y)
                                \quad\text{in }\mathbb F_l.           \tag{8}
\]
The function \(f\) is nonconstant.
Indeed over a splitting field of \(X^p-1\) in characteristic \(l\) the additive characters give a basis of functions on \(K\), by the geometric series on its three prime-field coordinates and invertibility of \(Q\).
The nonconstant \(\mathbf 1_C\) has a nonzero coefficient at some nontrivial character, and the unnormalized Fourier transform of its convolution square there is the square of that nonzero transform.
Choose \(t\in C\setminus\{c\}\), and then a line over \(\mathbb F_p\) through \(t\) avoiding \(c\) and containing a point outside \(C\), again by the size of the complement.
Take an \(x\)-difference in (8) which is nonzero at \(t\).
Equation (6), since \(l\nmid Q\), implies that this difference on the chosen line is a constant plus an additive map \(\mathbb F_p\rightarrow\mathbb F_l\).
Its additive part is zero.
The difference cannot be constant since it vanishes outside \(C\).
This contradiction finishes part 3.

### Consequences for concrete models

Suppose the generated groups in the matrix coordinates have a common positive lower bound on distance to the scalar circle for every nonscalar element.
An unmarked relation with Hilbert–Schmidt error tending to zero must be exactly scalar eventually.
This covers the [finite Weyl normalizers of C644](Yin_C_A0644_v1.md#defects-confined-to-the-hypercenter) even when the orders, number of tensor factors and total dimensions grow.
For a matching at a single point and for the hyperplane grid, part 2 rules out every surviving omitted triangle.
For the common central quotient in part 3 the relations identifying the \(r\)'s likewise force their equality in the projective group eventually.
The common projective value must be trivial, since the finite image argument for (3) would otherwise preserve all \(n>8m\) nontrivial values in a finite quotient.
So part 3 applies.
In particular a half-phase sign in the product formula for Weyl operators cannot give the required marked defects in these models.
No bound on distance from one for a nontrivial scalar was used.

## Central quotients of groups locally embeddable in finite groups

For the single-point matching over \(K=\mathbb F_{p^3}\) and for the hyperplane grid over the extension of \(K\), no marked word survives in a group \(E/A\) with \(A\) central and \(E\) locally embeddable in finite groups.
This also holds for a common nontrivial value of the marked words on the original grid over \(K\), without imposing a tree normalization in this assertion.
It includes the case of a residually finite covering group, with no bound on the rational rank of \(A\).

Indeed lift the finitely many labels individually to \(E\).
In the matching and hyperplane cases take arbitrarily large finite portions of their generated subgroup, embedded with the tested products into finite groups.
In each resulting finite subgroup generated by the lifted labels the unmarked words are central, once the finite list of commutators with the generators is tested.
After passing to the quotient by its center, the one-point argument forces the marked words to vanish as well.
So in \(E\) itself each marked word commutes with the finite list of lifted generators, since a nontrivial commutator would persist in a sufficiently large tested portion.
For the common-value case also test the centrality of the ratios of marked words.
Modulo the center of the generated finite subgroup, all marked words then have the same value.
If it were nontrivial this would contradict (1) with (3), so the conclusion on centrality in the lifted subgroup holds here too.

Write \(r_1,\dots,r_b\) for all lifted triangle words, now central in that subgroup.
If the proposed detection holds, there is a character \(\chi\) on their finitely generated abelian group trivial on unmarked words and nontrivial on a detected one, taking equal values on the marks in the common-value case.
Indeed take a character of their image in \(E/A\) separating the specified nonidentity element, by the elementary structure of finitely generated abelian groups as used in [C753](Yin_C_A0753_v1.md#omitting-the-marked-relations), and compose with the quotient map.

For clarity we give the approximation of these character values, related to the [selection in C467](Yin_C_A0467_v1.md#selected-characters).
In the regular representation of each generated finite subgroup take the joint eigenspaces of the central words.
Each such space is invariant under the entire tuple.
Let \((t_i)\) be the joint eigenvalue list sampled with probability proportional to the dimension of that space.
For a fixed \(N\ge1\) consider the expectation of
\[
             \prod_{i=1}^b
                \left|\frac{1+\overline{\chi(r_i)}\,t_i}{2}\right|^{2N}.
\]
In each variable the polynomial in \(z=\overline{\chi(r_i)}\,t_i\) has nonnegative Laurent coefficients summing to one, with central coefficient at least \(1/(2N+1)\) since that is the largest coefficient.
For every monomial in the product the expectation of its \(t_i\) factors is the regular trace of the corresponding word.
For sufficiently large finite portions this is one if the word was trivial in \(E\) and zero otherwise.
In the first case its character multiplier is one.
Thus the expectation is at least \((2N+1)^{-b}\).
Outside any fixed neighborhood of the required eigenvalues the product is at most \(\theta^N\) for some \(\theta<1\).
Choosing \(N\) large and then the tested portion gives a nonzero invariant space with all the prescribed values approximated.
A sequence of such spaces contradicts the projective restriction, with all triangle values exactly scalar on each space.
This proves the assertion.

## Remaining unitary question

For a tuple \(S\) of same-size unitary labels let \(e(S)^2\) be the sum of \(\|r-I\|_2^2\) over all unmarked triangles.
For the single-point matching over \(q\ge4096\) it would suffice to find, for one **fixed** \(q\) and a designated omitted position, a sequence of arbitrary unitary edge tuples with \(e(S_j)\rightarrow0\) and
\[
                        \liminf_j\|r_{S_j}-I\|_2>0
\]
at that position.
This is equivalent to detection in a hyperlinear image of the edge presentation with only its unmarked relations.
In one direction take the countable generated subgroup of a metric unitary ultraproduct.
The unmarked words are exactly trivial there by definition and the indicated word survives.
For clarity one can obtain the regular trace models of that subgroup directly.
Choose word representatives, so any fixed multiplication has error tending to zero along the ultrafilter by bi-invariance.
On a finite test the nonidentity elements have distances from the identity bounded below by some \(\delta>0\) on a common set of indices in the ultrafilter.
First replace the matrices \(U\) of the words by \(U\oplus I\).
The resulting traces satisfy
\[
          |(1+\operatorname{tr}U)/2|^2
             \le (1+\operatorname{Re}\operatorname{tr}U)/2
             \le 1-\delta^2/4
\]
on the nonidentity tests.
Take a fixed tensor power large enough for the trace error desired and then a coordinate with the original multiplication errors sufficiently small, using the telescoping bound for that power.
This verifies the [contract's normalized condition](../tasks/Yin_T_A0007_v4.md#upgraded-question).
In the other direction the contract gives such tuples for any detecting hyperlinear image by testing the finitely many prefixes of the words and their inverses, and taking errors tending to zero.
Approximate multiplicativity at the identity forces its representative to tend to the identity, and the same test with inverses makes taking matrix adjoints valid.
The marked distance then tends to \(\sqrt2\) by the regular trace.

## Sources and scope

The initial matrix input and its degree argument are in [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels), with [R704](../audits/reviews/Yin_R_A0704_v1.md#finding) and [R705](../audits/reviews/Yin_R_A0705_v1.md#finding).
The argument uses the earlier amalgamation, projection, block and character tests at the indicated scopes.
The field and finite quotient inputs are used at statement level, with the source checks cited in the proof.
No finite presentation of the hyperlinear overgroup in the first assertion is required.
No unrestricted hyperlinear detection or non-detection statement follows from the scalar model obstruction.

## Current assessment

[Selected decision](#decision-reviewed-single-triangle)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T06:51 |
| status | open |
| reason | Check the full weight at finite orders, detection from just one unfilled position, and the difference between equality off exceptional blocks and arbitrary small errors. The use of the discrete scalar group and of the ordinary limit circle requires separate checks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three assertions including all fields and models in the indicated ranges and the remaining unitary question. |
| statement | [Hypotheses for projective tests](#a-restriction-on-projective-approximations) | All three numbered cases including the block weights, varying phases and the weighted direct sums. |
| argument | [Weight](#the-exact-weight-for-the-diagonal-test) | Cyclic amalgams including modular orders, lamp orbits, integral and rational matrices, and the sofic inequality. |
| argument | [Incidence](#triangle-relations-and-restriction-of-the-indices) | The grid, pullbacks and simultaneous detection from one matching. |
| argument | [Other grids](#semidirect-products-central-quotients-and-transitivity) | Actual nonidentity examples, central values, the automorphisms in characteristic two and the hyperplane grid. |
| argument | [Discrete comparison](#the-discrete-comparison) | Internal maps, permutation tests, central sequences, tensor and scalar operations. |
| argument | [One point](#scalar-defects-at-one-point-over-the-prime-field) | Arbitrary scalar orders, affine directions and the modular Vandermonde calculation. |
| argument | [One coordinate](#projection-onto-a-coordinate-over-the-cubic-extension) | Tangent linear forms, the cubic degree, torsion sequences and exact recovery of the limiting array. |
| argument | [One matching](#the-matching-at-one-point) | The forced mixed difference, the hyperplane case and the projective image. |
| argument | [Common scalar](#the-original-grid-with-a-common-central-value) | The two different characteristic cases of the convolution calculation. |
| argument | [Models](#consequences-for-concrete-models) | Lower distance, finite Weyl normalizers and the finite image argument. |
| argument | [Central quotients](#central-quotients-of-groups-locally-embeddable-in-finite-groups) | Commutators in finite portions, joint characters and their selection. |
| argument | [Remaining test](#remaining-unitary-question) | Equivalence of unitary separation and detection, including trace amplification. |
| dependency | [C647](Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) | Hyperlinear amalgamation over cyclic groups. |
| dependency | [C464](Yin_C_A0464_v1.md#statement) | Projection comparison and the rational inverse at the stated size. |
| dependency | [C753 integral](Yin_C_A0753_v1.md#the-integral-logarithm) | Negative logarithm directly in the infinite-order case. |
| dependency | [C753 grid](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Size estimate, interpolation and line sums. |
| dependency | [C753 labels](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Matrix labels for the permutation of indices. |
| dependency | [C753 degree](Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Independence of arbitrary omitted boundaries. |
| dependency | [C753 lifts](Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Realizing the words in the semidirect product. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=307) | Finite fields and subfields. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of finitely generated linear groups. |
| dependency | [C644](Yin_C_A0644_v1.md#defects-confined-to-the-hypercenter) | Uniform distance from scalars for the common finite Weyl normalizer. |
| support | [C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Discrete block argument adapted to actual maps. |
| support | [C467](Yin_C_A0467_v1.md#selected-characters) | Selection of central phases. |
| support | [Sources](#sources-and-scope) | Attribution and limits of these conditional tests. |

### Decision reviewed-single-triangle

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:00 |
| status | proved |
| reason | The full weight is reached in the limit by cyclic amalgams. One detected word on a subset of a translation matching gives simultaneous detection. The discrete scalar comparison and the limit on the circle exclude the stated restricted models without imposing a denominator bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three assertions. The single matching is any subset of \(v=u+t_*\) at one point as defined in the argument. |
| statement | [Hypotheses for projective tests](#a-restriction-on-projective-approximations) | All three numbered cases including the block weights, varying phases and the weighted direct sums. |
| argument | [Weight](#the-exact-weight-for-the-diagonal-test) | Cyclic amalgams including modular orders, lamp orbits, integral and rational matrices, and the sofic inequality. |
| argument | [Incidence](#triangle-relations-and-restriction-of-the-indices) | The grid, pullbacks and simultaneous detection from one matching. |
| argument | [Other grids](#semidirect-products-central-quotients-and-transitivity) | Actual nonidentity examples, central values, the automorphisms in characteristic two and the hyperplane grid. |
| argument | [Discrete comparison](#the-discrete-comparison) | Internal maps, permutation tests, central sequences, tensor and scalar operations. |
| argument | [One point](#scalar-defects-at-one-point-over-the-prime-field) | Arbitrary scalar orders, affine directions and the modular Vandermonde calculation. |
| argument | [One coordinate](#projection-onto-a-coordinate-over-the-cubic-extension) | Tangent linear forms, the cubic degree, torsion sequences and exact recovery of the limiting array. |
| argument | [One matching](#the-matching-at-one-point) | The forced mixed difference, the hyperplane case and the projective image. |
| argument | [Common scalar](#the-original-grid-with-a-common-central-value) | The two different characteristic cases of the convolution calculation. |
| argument | [Models](#consequences-for-concrete-models) | Lower distance, finite Weyl normalizers and the finite image argument. |
| argument | [Central quotients](#central-quotients-of-groups-locally-embeddable-in-finite-groups) | Commutators in finite portions, joint characters and their selection. |
| argument | [Remaining test](#remaining-unitary-question) | Equivalence of unitary separation and detection, including trace amplification. |
| dependency | [C647](Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) | Hyperlinear amalgamation over cyclic groups. |
| dependency | [C464](Yin_C_A0464_v1.md#statement) | Projection comparison and the rational inverse at the stated size. |
| dependency | [C753 integral](Yin_C_A0753_v1.md#the-integral-logarithm) | Negative logarithm directly in the infinite-order case. |
| dependency | [C753 grid](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Size estimate, interpolation and line sums. |
| dependency | [C753 labels](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Matrix labels for the permutation of indices. |
| dependency | [C753 degree](Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Independence of arbitrary omitted boundaries. |
| dependency | [C753 lifts](Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Realizing the words in the semidirect product. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=307) | Finite fields and subfields. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of finitely generated linear groups. |
| dependency | [C644](Yin_C_A0644_v1.md#defects-confined-to-the-hypercenter) | Uniform distance from scalars for the common finite Weyl normalizer. |
| support | [C645](Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Discrete block argument adapted to actual maps. |
| support | [C467](Yin_C_A0467_v1.md#selected-characters) | Selection of central phases. |
| support | [Sources](#sources-and-scope) | Attribution and limits of these conditional tests. |
| dependency | [Hun74 groups](../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian groups and separation by characters in the central quotient argument. |
| support | [Ozawa](../literature/pdf/Oza04--arxiv-v2.pdf#page=23) | The countable group equivalence, Proposition 7.1. |
| support | [Pestov](../literature/pdf/Pes08.pdf#page=20) | Theorem 8.5 for the general countable case. |
| review | [R711](../audits/reviews/Yin_R_A0711_v1.md#finding) | All three parts with the matching convention specified in the body, the character selection and the scope of the general unitary test. |
