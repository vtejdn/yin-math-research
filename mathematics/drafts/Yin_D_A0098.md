---
author: Yin
---

# Rational kernels in finite unitary models and an obstruction to central quotients

This draft retains the question about centralizing the kernel and the weaker tests by individual character averages.
The [finite representation result in C658](../claims/Yin_C_A0658_v1.md#statement) concerns the joint metric comparison.
It does not constitute a review of the proposed rational kernel argument here.

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S38](../strategies/Yin_S_A0038.md#exact-tests-with-joint-finite-image).
The main researcher asked whether a finite conjugacy class in the common kernel of the sofic images permits centralizing the kernel of a sofic cover while retaining that class.
The distinction between two metrics on the same monomial groups gives a rational module.
The action on this module matters even when the element to be detected is central.

## The two monomial metrics

Let \(S(P)\) be the intersection of the kernels of all homomorphisms from \(P\) to sofic groups.
Say that \(P\) has finite unitary models if it embeds into a metric ultraproduct of finite subgroups of unitary groups with the normalized Hilbert–Schmidt distances.
We use ordinary unitary groups throughout.
By [C658, (12)](../claims/Yin_C_A0658_v1.md#a-representation-preserving-both-distances) we may take monomial groups with roots of unity as their nonzero entries.
For finite nonempty sets \(X_i\), enlarge these coordinate groups to
\[
  M_i=(\mathbb Q/\mathbb Z)^{X_i}\rtimes\operatorname{Sym}(X_i),
\]
using \(a\mapsto e^{2\pi i a}\) for the diagonal entries.
The enlargement allows unbounded orders at each coordinate.

Let \(M_0,M_2\) be the metric ultraproducts with the same ultrafilter \(\omega\).
For \(M_0\) the distance between two matrices is the fraction of columns on which they differ.
For \(M_2\) use the normalized Hilbert–Schmidt distance.
The first distance is bi-invariant because multiplying on either side by a monomial matrix preserves the number of differing columns.
The square of the second distance is at most four times the first.
Thus the identity on representatives gives a surjection \(M_0\to M_2\).

The group \(M_0\) is sofic.
For finitely many elements choose representatives and at each coordinate take a common finite cyclic group of phases containing all their labels.
The monomial group with these phases acts on the product of \(X_i\) and this cyclic group by moving columns and multiplying the phase at each column by its nonzero entry.
Two such actions disagree on the whole fiber of each differing column and agree elsewhere.
Consequently all products prescribed by a finite table are respected up to errors tending to zero in Hamming distance, and each required nonidentity element moves a fraction bounded below on an ultrafilter set.
Cartesian powers make all these moved fractions arbitrarily close to one, with errors bounded by the power times the original errors, as in [C658](../claims/Yin_C_A0658_v1.md#sofic-images-and-the-common-involution).

Write \(V=\ker(M_0\to M_2)\).
A moved column of the permutation part contributes two to the unnormalized squared distance from the identity.
An element of \(V\) can therefore be represented by diagonal matrices, since the moved columns have proportion tending to zero.
Use the representatives of their phases in \((-1/2,1/2]\cap\mathbb Q\).
These tend to zero in probability, meaning that for every \(\varepsilon>0\) the fraction of entries of absolute value greater than \(\varepsilon\) tends to zero along \(\omega\).
Two such families represent the same element precisely when the fraction of unequal entries tends to zero.
For sums there is no reduction modulo one outside a set of proportion tending to zero.
Conversely rational-valued functions on \(X_i\) tending to zero in probability give exactly these families after reducing to the chosen interval.
This identifies \(V\) with the additive group of a rational vector space, using pointwise rational operations modulo equality on sets of proportion tending to one.
Conjugation on it factors through the permutation ultraproduct by permutation of the arguments.

## A sofic group over the given group

For \(P\le M_2\) let \(E\) be its inverse image in \(M_0\).
Then
\[
                     1\longrightarrow V\longrightarrow E
                       \xrightarrow{\pi} P\longrightarrow 1
                     \tag{1}
\]
has sofic total group.
The permutation ultraproduct is sofic by the same Cartesian power argument, so the permutation projection on \(P\) kills \(S(P)\).
It follows that \(\pi^{-1}S(P)\) is abelian, since its elements have diagonal representatives in \(M_0\).
The action of \(P\) on \(V\) factors through \(P/S(P)\).
For countable \(P\) one can make (1) countable by taking a normalized section \(s\) and adjoining to its image the rational span of all translates of the elements \(s(g)s(h)s(gh)^{-1}\).
This span is precisely the resulting kernel, by the multiplication rule and its version for inverses.

Each torsion element \(u\in S(P)\) of order \(n\) has a unique lift of order \(n\) in (1).
In the abelian preimage subtract \(n^{-1}(n\tilde u)\in V\) from any lift \(\tilde u\).
Uniqueness follows from torsion-freeness of \(V\), so the construction commutes with conjugation.
In particular the conjugacy classes of \(u\) and its torsion lift are in bijection.
This assertion concerns a lift in the sofic group.
A homomorphism in the other direction requires a splitting or some other construction.

For the conjugation action on \(V\) the cocycle \(c(g,h)=s(g)s(h)s(gh)^{-1}\) splits exactly when
\[
                        c(g,h)=b(g)+g b(h)-b(gh)
                        \tag{2}
\]
for a function \(b:P\to V\).
Indeed \((-b(g))s(g)\) is then a homomorphic section, and any such section is of this form.
In particular if \(P\) is nonsofic, (2) fails.
Thus \(H^2(P,V)\ne0\) for the indicated rational module, even with the countable choice for countable \(P\).
The criterion for an abelian kernel in [C643](../claims/Yin_C_A0643_v1.md#an-abelian-kernel) uses precisely this equation for a rational vector kernel, with the appropriate pullback if the source differs from \(P\).
Here \(V\) already equals its rationalization and there is no additional condition concerning denominators.
Vanishing for trivial rational coefficients alone does not give (2) for this action.

## A finitely presented example

Put \(R=\mathbb Z[1/2]\) and \(A=R/\mathbb Z\).
Use the group \(K=K_0(R)/z(\mathbb Z)\) from [Burton and Juschenko](../literature/pdf/BJ26.pdf#page=2).
The diagonal blocks of \(K_0(R)\) are \(1,B',B'',1\) of sizes \(1,3,3,1\), with independent special linear middle blocks.
All blocks strictly above them are arbitrary and those below are zero.
Here \(z(a)=I+aE_{18}\).
Write
\[
             K=U\rtimes L,\qquad U=A\oplus R^6 ,
\]
where \(U\) is the last column above the diagonal, with entries numbered from 1 to 7, and \(L\) is the upper left seven by seven group acting by left multiplication.
The first coordinate is taken modulo the integers.
For \(1\le i\le7\) write \(u_i(a)\) for the corresponding single entry of \(U\).

Let \(C\) be the companion matrix of \(X^3-X-1\) and put \(B=C^7\).
Define
\[
  N=U^3\rtimes L,\qquad G=U^3\rtimes (L\times\langle t\rangle),
  \qquad t u t^{-1}=Bu,\qquad \langle t\rangle\cong\mathbb Z .
  \tag{3}
\]
The three copies of \(U\) form a column on which \(B\) acts by integer combinations.
This commutes with the diagonal \(L\)-action.
The polynomial is irreducible modulo two, and its residue class of \(X\) is a unit of order seven in the field of eight elements.
Thus \(B\in\operatorname{SL}_3(\mathbb Z)\) and \(B\equiv I\bmod 2\).
The three elements \(j_r\) given by \(u_1(1/2)\) in copy \(r\) are central involutions in \(G\).

We will prove the following assertions.

1. \(G\) is finitely presented, has finite unitary models and satisfies \(H^2(G,\mathbb Q)=0\) for the trivial action.
2. For every finite-index \(H\le G\), the common kernel of all homomorphisms from \(H\) to quotients of sofic groups by normal subgroups contained in their hypercenters equals \(A^3\).
   In particular \(S(H)=A^3\).
3. For the [integral determinant bound](../tasks/Yin_T_A0007_v4.md#contract) one has \(D(G)\) if and only if \(D(K)\).
   These conditions are also equivalent to the existence of a homomorphism from \(G\) to a quotient of some group satisfying \(D\) by a normal subgroup in its hypercenter, with nontrivial value at \(j_1\).

Thus the rational kernel in (1) can be essential even for a central involution.
Any attempt to quotient the covering group so that the kernel becomes central and the quotient remains sofic must fail for this example, even after restriction to a finite-index subgroup and even if only the image of \(j_1\) in the target needs to survive.
The conclusions concern the class of possible targets and leave the sign of the determinant for \(K\) open.

## Finite unitary models and the presentation

### A finite model of the dyadic group

Here is a version of the selected-character construction of [C467](../claims/Yin_C_A0467_v1.md#selected-characters) for \(K\).
Let \(q_n=2^{2n}+1\) and reduce \(K_0(R)\) to the finite group \(K_0(\mathbb Z/q_n\mathbb Z)\).
For \(0\le k<2^n\) take the character \(z(b)\mapsto \exp(2\pi i k b/q_n)\) of the cyclic corner subgroup.
Induce each character to the finite group and take their direct sum.
Explicitly, on a basis indexed by coset representatives \(v\) of the corner, \(g\) sends the basis vector of \(v\) to that of \(v'\) times the character of \(z(b)\) when \(gv=v'z(b)\).
Multiplication of these factors gives the representation law.
The normalized trace on each summand is zero off the corner, since no coset is fixed there.
On the corner it is the chosen character.

A fixed element of \(K_0(R)\) outside the corner stays outside it for all large \(n\), by a nonzero dyadic entry of its difference from the identity away from position \(18\).
For \(b=a/2^\ell\) and \(2n\ge\ell\), its residue is \(-a2^{2n-\ell}\).
The corresponding phase differs from \(\exp(-2\pi i k a/2^\ell)\) by at most \(2\pi k |a|/(2^\ell q_n)\), uniformly tending to zero in the specified range of \(k\).
The average of the latter phases is exactly \(\mathbf 1_{b\in\mathbb Z}\) for \(n\ge\ell\).
Thus the traces on \(K_0(R)\) approach the indicator of \(z(\mathbb Z)\).
Choosing a section of \(K\) taking the identity to the identity gives models in finite monomial groups.
Indeed the multiplicative defects belong before evaluation to \(z(\mathbb Z)\), so their squared distances to the identity tend to zero by \(2-2\operatorname{Re}\operatorname{tr}\).
Traces at all other required nonidentity elements tend to zero.

The group \(N\) embeds in \(K^3\) by recording each last column with the same \(L\)-coordinate.
Tensor products of the three models work on \(N\), by multiplication of normalized traces and the triangle inequality for the three errors.
To pass from \(N\) to \(G=N\rtimes_\alpha\mathbb Z\) with \(\alpha\) induced by \(t\), take equal blocks indexed by \(-n,\ldots,n\).
Model \(h\in N\) on block \(s\) by the same finite model evaluated at \(\alpha^{-s}h\).
Model \(t\) by the forward cyclic block shift and use these products for \(ht^a\).
For any finite test choose the common model of \(N\) after \(n\), making all the finitely many required errors and nonidentity trace bounds at most \(1/n\).
Away from wraparound, multiplying the models of \(ht^a\) and \(h't^b\) tests the product \(\alpha^{-s}h\cdot\alpha^{a-s}h'\) on output block \(s\), as required.
Only a bounded number of blocks wrap for fixed exponents, and each contributes at most four to the mean squared error before averaging over the blocks.
For fixed \(a\ne0\) the trace vanishes for large \(n\).
The matrices lie in a finite group of block permutations with entries in a common finite group.
This proves the finite model assertion by increasing the finite tests.

### Finite presentation

Use [the corrected finite presentation argument for \(K\)](../audits/literature/Cor07/Yin_U001.md#checking-the-needed-weight-directly).
Its quotient \(L\) is finitely presented since \(U\) is normally generated by the \(u_i(1)\), \(2\le i\le7\).
Indeed determinant-one diagonal matrices in the two triples scale these entries by arbitrary powers of two, and commutation with \(I+aE_{1i}\) gives all \(u_1(a)\).
Start with three copies of \(K\), identifying their \(L\)'s on finite generating sets.
This has a finite presentation.
To obtain \(N\), require that the six displayed generators of \(U\) in one copy commute with those in each other copy.
This suffices for all cross commutations, as we now verify.

For two entries indexed by \(i,j\ge2\), conjugate their relation by a diagonal element of \(L\) scaling both by \(2^{-k}\).
Such a choice is possible even in the same triple since at most two coordinates are prescribed there.
Integer powers give arbitrary dyadic arguments.
To commute \(u_1(a)\) with \(u_j(b)\) in another copy for \(j\ge2\), write \(u_1(a)=[I+aE_{1i},u_i(1)]\) with \(i\ge2\), \(i\ne j\), using \([x,y]=xyx^{-1}y^{-1}\).
Both factors commute with \(u_j(b)\).
The same formula now commutes \(u_1(a)\) with \(u_1(b)\) in the other copy, since \(L\) fixes \(u_1(b)\).
The three homomorphisms on the columns and the common map on \(L\) therefore give the inverse to the natural map onto \(N\).
Adjoining \(t\) and specifying its conjugations on a finite generating set presents \(G\), since the indicated endomorphism is invertible.

## Splitting central extensions by the rationals

We show \(H^2(G,\mathbb Q)=0\) by splitting every central extension by \(\mathbb Q\).
A normalized cocycle gives such an extension by the multiplication law in [C643](../claims/Yin_C_A0643_v1.md#lifting-through-an-abelian-kernel), and a splitting gives a coboundary by (2).

### Elementary matrices over the integers

We use a normalization of lifts that will also apply over \(R\).
In a central extension by \(\mathbb Q\), consider the subgroup \(x(a)=I+aE_{ij}\), with parameters in \(\mathbb Z\) or \(R\).
Its preimage is abelian, since any two parameters belong to a cyclic subgroup and the kernel is central.
There is an additive lift of all parameters.
Start with a lift for 1, and over \(R\) take successive halves by correcting any lift of a half by a rational central element.
Suppose a finite group of diagonal signs acts on this subgroup by a nontrivial character \(\chi\) with values in \(\{1,-1\}\).
Use any lifts of these signs for conjugation, which gives a well-defined action by centrality.
There is a unique additive lift \(X\) satisfying \(d X(a)d^{-1}=X(\chi(d)a)\).
Indeed the space of lifts is an affine space over the rational vector space of homomorphisms from the parameter group to \(\mathbb Q\).
Average the lifts \(a\mapsto d X(\chi(d)a)d^{-1}\) starting from any additive lift.
For uniqueness the difference of two equivariant lifts must be both invariant and negated by a sign with \(\chi(d)=-1\).

For two commuting elementary subgroups with distinct sign characters, their normalized lifts commute.
Their commutator is central and biadditive in the parameters, and a sign negating just one parameter forces it to vanish.
For \(x_{ij},x_{jk},x_{ik}\) with distinct indices and pairwise distinct nontrivial characters, the normalized lifts satisfy
\[
                    [X_{ij}(a),X_{jk}(b)]=X_{ik}(ab).
                    \tag{4}
\]
Indeed the discrepancy lies in \(\mathbb Q\).
The right side commutes with both factors on the left by the preceding observation.
Thus the discrepancy is biadditive, and the product character of the two input roots is the nontrivial character of the output.
Conjugation by a sign negating that output again forces the discrepancy to vanish.

In \(\operatorname{SL}_3(\mathbb Z)\) take all determinant-one diagonal signs.
The root characters for distinct unordered pairs are distinct and nontrivial.
The commutations and (4) give the first two families of relations in [Young, (1), p. 975](../literature/pdf/You13.pdf#page=7).
The only coincident root in a required commutation gives a tautology.
For the third family, a sign negating both \(ij\) and \(ji\) takes
\(w=X_{ij}(1)X_{ji}(-1)X_{ij}(1)\) to its inverse.
Its fourth power lies in the central rational kernel and equals its own inverse, so is trivial.
The presentation thus supplies a splitting.

### Lattice flags for the dyadic group

For \(J=\operatorname{SL}_3(R)\), we give the gluing argument on the triangular complex of lattices.
Use lattices \(M\) between \(2^k\mathbb Z^3\) and \(2^{-k}\mathbb Z^3\) for some \(k\ge0\), modulo scaling by powers of two.
Edges are represented by \(M>M'>2M\), and triangles by \(M>M'>M''>2M\), with strict inclusions.
Each lattice has a basis as a free abelian group, whose determinant in absolute value is a power of two by the index formula.
Its exponent modulo three is the vertex type, invariant under \(J\).
The three vertices of a triangle have distinct types.
The group acts transitively on vertices of any one type, by scaling representatives to equal determinants and then using oriented bases.
The stabilizer of a vertex fixes its lattice exactly, by determinants, and is a conjugate of \(\operatorname{SL}_3(\mathbb Z)\) in \(\operatorname{GL}_3(R)\).
It acts transitively on complete flags in \(M/2M\), since elementary operations over the field of two elements lift to that stabilizer.
The triangles therefore form one orbit, as do the edges of each given pair of types.
Edge stabilizers have finite index in both vertex stabilizers by finiteness of the neighbor sets.

The complex is connected since, after rescaling, two lattices can be joined by a chain of inclusions of index two.
Every loop contracts by triangle moves and backtracking.
In fact represent successive edges by descending inclusions, and replace any step of index four by two index-two steps using a triangle.
The resulting chain starts at \(M\) and ends at \(2^s M\) for some \(s\ge0\).
Any two chains of index-two steps between these endpoints are related by replacing one intermediate vertex at a time.
For the induction on the chain length, two distinct first choices \(P,Q\) have intersection of index four containing \(2M\).
Join the two choices to that intersection, continue to the endpoint and use the induction on the tails starting at \(P\) and \(Q\).
Such a replacement uses the two triangles with common edge from the upper lattice to the intersection.
One can therefore use a chain made of complete flags from \(2^h M\) to \(2^{h+1}M\).
Each of these flags projects to a triangle boundary.

For clarity, let a central extension of \(J\) by \(\mathbb Q\) be given.
Choose a triangle with vertices \(v_i\) indexed by type and take the splittings \(s_i\) on their stabilizers just proved.
Two splittings agree on the intersection since their difference is a homomorphism to \(\mathbb Q\).
Indeed \(\operatorname{SL}_3(\mathbb Z)\) has property (T) as a quotient in [Cor07, Proposition 1.1](../literature/pdf/Cor07--corrected-2010.pdf#page=2) with \(n=3,m=1\), and every finite-index subgroup has finite abelianization by [BHV08, Corollary 1.7.2](../literature/pdf/BHV08--draft-2007.pdf#page=73).

For each vertex \(w\) of type \(i\) choose \(r_w\) carrying \(v_i\) to \(w\), taking \(r_{v_i}=1\).
For an oriented edge from \(w\) to \(w'\) of types \(i,j\), choose \(r_e\) carrying \((v_i,v_j)\) to this edge.
Label it in the extension by
\[
         a(w,w')=s_i(r_w^{-1}r_e)\,s_j(r_e^{-1}r_{w'}).
\]
Agreement on the intersection makes this independent of \(r_e\).
Reversing the edge inverts the label and the product around any triangle is one, by taking a single representative of the triangle for its edges.
The product \(d(w)\) along a path from \(v_0\) to \(w\) is therefore well defined and projects to \(r_w\).
For \(g\in J\) put \(c(g,w)=s_i(r_{gw}^{-1}g r_w)\).
Taking \(g r_e\) for the translated edge gives
\[
          a(gw,gw')=c(g,w)a(w,w')c(g,w')^{-1}.
\]
It follows that \(d(gw)c(g,w)d(w)^{-1}\) is independent of \(w\).
It projects to \(g\), and the identity \(c(gh,w)=c(g,hw)c(h,w)\) makes it a homomorphic section.
This proves the required splitting over \(J\).

### The group acting on the last column

Write \(L=W\rtimes(J\times J)\), with \(W\) the strictly upper block unitriangular subgroup on the seven coordinates.
The group \(J\) is generated by elementary matrices.
Indeed the vertex stabilizers of the chosen triangle generate it by the path formula above.
Choose the triangle of a coordinate flag, so the stabilizers are obtained by diagonal changes of basis from \(\operatorname{SL}_3(\mathbb Z)\).
Their generators are elementary matrices over \(R\).
Every such root is a commutator by the three-index identity, so \(J\) is perfect.
In a central extension by \(\mathbb Q\) the two lifted copies of \(J\) therefore commute, since the commutator on the two factors gives homomorphisms into the central kernel.
This splits the extension over \(J\times J\).

Take independent determinant-one signs in the two triples \(I=\{2,3,4\}\) and \(I'=\{5,6,7\}\).
The roots of \(W\) have indices \(1i,1j,ij\) for \(i\in I,\ j\in I'\).
Their sign characters are all nontrivial and pairwise distinct, being respectively a coordinate character of the first triple, one of the second, and products of one of each.
Thus the normalized lifts give a section on \(W\) by (4) and the commuting relations.
In detail, one collects the three blocks in a fixed order, introducing only entries of type \(1j\) in the central block of \(W\) when interchanging the other two.
Each block has commuting entries with additive parameters, and the collected product has unique parameters by inspection of its three upper blocks.
This proves the section is a homomorphism.

For a Levi elementary matrix \(h\) the two lifts of \(n\mapsto hnh^{-1}\) on \(W\), obtained by conjugating the section or evaluating it after conjugation, differ by a homomorphism \(W\to\mathbb Q\).
It vanishes on the roots of type \(1j\) since they are commutators.
It is invariant under the signs commuting with \(h\), by equivariance of the section on \(W\) and centrality of any commutator of lifts of commuting elements.
For a root \(ij\), use signs in the triple opposite to \(h\) to negate its parameter.
For \(1i\) use the first triple when \(h\) is in the second, or negate both indices of \(h\) in the first triple if \(i\) is one of them.
In each case invariance gives zero.

The only remaining case is \(h=x_{kl}(a)\) in the first triple with \(i\notin\{k,l\}\).
This entire root subgroup commutes with \(x_{1i}(b)\).
So does the diagonal matrix with entries \(2,1/2\) at \(k,l\) and all others one.
For fixed \(b\) the commutator of the lifts of \(x_{kl}(a)\) and \(x_{1i}(b)\) gives a homomorphism in \(a\) to the central copy of \(\mathbb Q\).
Conjugation by the diagonal matrix shows that its values at \(a\) and \(4a\) agree, so the function vanishes.
This proves full equivariance, hence \(H^2(L,\mathbb Q)=0\).
The same elementary commutators show \(L\) is perfect, since each \(1i,1j,ij\) has an intermediate index in one of the triples giving that entry as a commutator.

### The three columns

The following argument also works with \(L\) replaced by a group \(L_*\) acting through \(L\) and satisfying \(H^2(L_*,\mathbb Q)=0\) and \(\operatorname{Hom}(L_*,\mathbb Q)=0\).
One may replace \(t\) by \(t^k\) for any \(k\ge1\) and \(U\) by \(mU\) for any positive odd integer \(m\).

No eigenvalue of \(B^k\) or \(B^k\otimes B^k\) is one.
Indeed \(X^3-X-1\) has one real root greater than one and a nonreal conjugate pair, as seen at its two critical points.
The pair has common modulus less than one by the product of the roots.
Products of distinct roots are reciprocals of the third, and squares also have modulus different from one.

In a central extension by \(\mathbb Q\) of the group in (3) with the indicated replacements, let \(P\) be the preimage of \((mU)^3\).
Its commutator pairing is biadditive with values in \(\mathbb Q\).
It is invariant under \(B^k\) acting in both arguments.
After tensoring the arguments with \(\mathbb Q\) this action on their tensor product is a direct sum of copies of \(B^k\otimes B^k\).
The absence of eigenvalue one makes the pairing zero, so \(P\) is abelian.
Let \(T\) act on \(P\) by conjugation by a lift of \(t^k\), and let \(p\) be the characteristic polynomial of \(B^k\).
Then \(p(T)\) lands in the central kernel, since \(p(B^k)=0\) over the integers and hence also on the torsion coordinates.
On the kernel \(p(T)\) acts by \(p(1)\ne0\).
Thus
\[
                        P\longrightarrow\mathbb Q,\qquad
                        v\longmapsto p(T)v/p(1)
                        \tag{5}
\]
is a retraction.
Division takes place only in \(\mathbb Q\).
Its kernel maps isomorphically to the columns and is stable under every lift of \(L_*\times\langle t^k\rangle\), since conjugations by lifts of \(L_*\) commute with \(T\).
The extension splits on \(L_*\) by hypothesis.
An arbitrary lift of \(t^k\) commutes with this section since the commutator defines a homomorphism \(L_*\to\mathbb Q\).
Combining the sections proves the vanishing, in particular \(H^2(G,\mathbb Q)=0\).

## Factoring through a sofic group

Let \(\Lambda\) be finitely presented with \(H^2(\Lambda,\mathbb Q)=0\) for the trivial action.
Every map \(\Lambda\to E/M\) with \(E\) sofic and \(M\triangleleft E\) in its hypercenter factors through a sofic group.
Here the hypercenter is the union of the upper central terms, starting from the trivial group, taking the preimage of the center of the quotient at a successor and the union at a limit.

Use [C643, (11) and the descent from the lower central subgroup](../claims/Yin_C_A0643_v1.md#descent-from-the-lower-central-subgroup).
For a free presentation \(F/R_0\) on finitely many generators and relators, lift the generators into \(E\) to get \(\phi:F\to E\).
The finitely many relator values have bounded finite central height in \(\phi(F)\), say at most \(c\ge1\), by the transfinite induction there.
Put \(F_{c+1}=\gamma_{c+1}F\), the \((c+1)\)-st lower central term.
By (11) of that argument,
\[
                 \phi(R_0\cap F_{c+1})\ \text{is finite and central in}\
                 \phi(F_{c+1}).
\]
Indeed the iterated commutators of length \(c\) with \(R_0\) die under \(\phi\), so the finite multiplier there surjects onto this subgroup.
The factor constructed in C643 has normal subgroup
\(\phi(F_{c+1})/\phi(R_0\cap F_{c+1})\) and quotient \(\Lambda/\gamma_{c+1}\Lambda\).
Only the cohomology of the source \(\Lambda\) was used.
For soficity we justify the two permanence steps explicitly.

A quotient of a sofic group by a finite normal subgroup \(F_1\) is sofic.
For each finite test use lifts and include all elements of \(F_1\) and all products needed below in the test upstairs.
In a sequence of permutation models \(\sigma\) with errors tending to zero, on a proportion tending to one the points \(\sigma(f)x\), \(f\in F_1\), are distinct and \(\sigma(g)\sigma(f)x=\sigma(gf)x\) for every \(f,g\in F_1\).
Distinctness follows by applying the approximate inverses and testing the finitely many nonidentities.
Take \(\sigma(1)\) to be the identity.
This good set is invariant under the \(\sigma(f)\), since replacing \(x\) by \(\sigma(h)x\) just reindexes all these identities by right multiplication by \(h\).
It is a disjoint union of free \(F_1\)-orbits.
Each tested lift \(a\) sends almost all such orbits bijectively to good orbits, using
\(\sigma(a)\sigma(f)x=\sigma(afa^{-1})\sigma(a)x\) on almost all points and normality.
Complete this partial injection of the orbit set to a permutation.
A product of lifts differs from the prescribed product lift by an element of \(F_1\).
Thus the product laws hold on almost all orbits, since finitely many further point equations discard only a vanishing fraction of these equal-sized orbits.
A lift outside \(F_1\) fixes a vanishing fraction of orbits because \(\sigma(a)x=\sigma(f)x\) is negligible for each \(f\in F_1\).
These are the quotient tests.

A group with a sofic subgroup of finite index is sofic.
Use left coset representatives \(v_i\) and the transporters \(v_j^{-1}g v_i\) when \(gv_i\) belongs to coset \(j\).
Use the same permutation model of the subgroup on all fibers and send fiber \(i\) to \(j\) by the transporter.
The product rule follows from cancellation of representatives, and on a fixed fiber of a nonidentity \(g\) the transporter is nonidentity.
An extension of a sofic normal subgroup by \(\mathbb Z\) is sofic by the block shift argument above with permutations, using Hamming error and fixed fractions.
A finitely generated nilpotent quotient is handled by its lower central series.
Each factor is finitely generated abelian since the commutators of each given weight in a fixed finite set of generators generate the respective factor, by bilinearity modulo the next term.
Adjoining one generator at a time gives cyclic quotients.
This proves the factorization.

In particular the kernel killed by all maps to these quotients of sofic groups is exactly \(S(\Lambda)\).
For the [incidence presentation of C644](../claims/Yin_C_A0644_v1.md#a-common-family-of-lines-killed-by-approximable-quotients) this identifies the entire kernel, in addition to the lower bound on the weight of the collapsed lines there.
The factorization also explains why the hypothesis that \(E\) is sofic is important.
For general \(D(E)\), [C643, (7)](../claims/Yin_C_A0643_v1.md#a-kernel-in-the-upper-central-series) supplies a factor satisfying \(D\).

We record also that \(S(H)=H\cap S(P)\) for any finite-index \(H\le P\), without a cohomology assumption.
Restriction gives one inclusion.
For the other, given \(H\to Q\) with \(Q\) sofic, use the same transporters for \(P/H\), evaluated in \(Q\).
This gives a homomorphism to a finite permutation extension of \(Q^{P/H}\), which is sofic by finite-index permanence and [finite product permanence](../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
On \(H\) the coordinate at the identity coset, with representative one, gives the original map.

## The common kernel on the three columns

Each of the three copies of \(U\) with \(L\) gives a subgroup \(K\) of \(G\).
Recall [BJ26, Theorem B and (1.2)](../audits/literature/BJ26/Yin_U001.md#the-action-and-the-proof-of-nonsoficity).
In \(K\) the Kazhdan subgroup \(\Gamma\) acts on the indices \((1,2,3\mid5,6,7\mid8)\) by the classes of matrices
\[
           \begin{pmatrix} I_3&X&\zeta\\0&H&\xi\\0&0&1\end{pmatrix},
           \qquad X\in M_3(R),\quad H\in\operatorname{SL}_3(R),\quad
           \xi,\zeta\in R^3,
\]
fixing the remaining coordinate with no mixed entries.
The central elements are taken from the last column,
\[
       a=u_2(1),\quad b=u_3(1),\quad
       j=u_1(1/2),\quad c=j-a-b .
\]
The two normalizers \(Y,D_0\in L\) of [BJ26, p. 3](../literature/pdf/BJ26.pdf#page=3) cycle \(a,b,c\) and send \(2a,b\) to \(a,b\), respectively.
Every map to a sofic group kills \(j\).
Otherwise the image of \(\Gamma\) is still finitely generated and Kazhdan and must be infinite.
Indeed in a finite image its three indicated elements have equal orders and the order of \(a\) is odd by conjugacy with its double.
Their sum would have odd order, contradicting the surviving involution.
The countable image of \(K\) would then be nonsofic by Theorem B.

It follows that all three \(j_r\) belong to \(S(G)\).
Every map into a sofic group thus factors through the surjective endomorphism multiplying all columns by two and fixing \(L\times\langle t\rangle\), whose kernel is generated by the \(j_r\).
Repeating for the factored map shows it kills \(A^3\).
Conversely \(G/A^3\) is residually finite.
Detect a nonzero exponent of \(t\) by a finite cyclic quotient.
For exponent zero reduce the torsion-free column entries and the entries of \(L\) modulo a sufficiently large odd integer, retaining any chosen nonidentity.
The column action of \(L\) modulo the first coordinate uses its lower six by six block, so also descends.
Use the finite cyclic action generated by the reduction of \(B\) for \(t\).
Consequently \(S(G)=A^3\), and every finite-index \(H\) has \(S(H)=A^3\) since the divisible group \(A^3\) has trivial image in the finite permutation action on \(G/H\).
For \(G\) itself, the factorization above proves assertion 2 immediately.

## Passing to finite-index subgroups

We give the extra argument because \(H^2(G,\mathbb Q)=0\) alone does not establish the corresponding hypothesis for finite-index subgroups.

### A central extension compatible with the ambient group

Take a finite-index subgroup of \(G\) and its normal core.
Inside that core take
\[
        H_1=(mU)^3\rtimes(L_0\times\langle t^k\rangle),
\]
where \(L_0\triangleleft L\) is the intersection with the core, \(k>0\) is the index of the core in \(G\), and \(m\) is the odd part of \(k\).
Indeed \(kU=mU\) since doubling is surjective, and \(U/mU\) is finite.
The group \(L\) is a quotient of the Kazhdan group \(K\) of [Cor07, Proposition 2.7](../literature/pdf/Cor07--corrected-2010.pdf#page=4), so \(L_0\) has finite abelianization.

Choose a finite presentation \(F/R_1=L\) with \(F\) free and put \(F_0\) equal to the inverse image of \(L_0\).
It is free of finite rank by [Diekert and Weiß, Corollaries 3.20–3.21](../literature/pdf/DW13--arxiv-v3.pdf#page=31), using a finite bouquet with trivial groups.
The subgroup \(R_1\) is normally generated in \(F_0\) by the conjugates of the defining relators under a finite set of coset representatives.
Thus
\[
                  Z=R_1/[F_0,R_1],\qquad T=F_0/[F_0,F_0]
\]
are finitely generated abelian groups, with \(T\) free abelian.
The inclusion induces a map \(\partial:Z\to T\) with finite cokernel \((L_0)_{\rm ab}\).
The conjugation actions on both groups factor through \(F/F_0\), a finite group.
There is an invariant subgroup \(Z_0\le Z\) on which \(\partial\) is injective with image of finite index in \(T\).
In fact choose a basis of \(T\) and lift a common positive multiple of its vectors to \(Z\), giving a homomorphism \(a:T\to Z\).
The sum of the conjugates of \(a\) by \(F/F_0\) is equivariant and its composite with \(\partial\) is a positive integer times the identity.
Take \(Z_0\) to be its image.

Now put
\[
  \widehat L=(F/[F_0,R_1])/Z_0,\qquad
  L_*=(F_0/[F_0,R_1])/Z_0 .
\]
Then \(\widehat L\to L\) has kernel \(Z/Z_0\), central in the normal finite-index subgroup \(L_*\) above \(L_0\).
The abelianization of \(L_*\) is \(T/\partial Z_0\), hence finite.
Moreover \(H^2(L_*,\mathbb Q)=0\).
To see this, lift the map from the free group \(F_0\) to an arbitrary central extension of \(L_*\) by \(\mathbb Q\).
Each image of \(r\in R_1\) projects to a central element.
Commuting its lift with lifts from \(L_*\) therefore defines a homomorphism \(L_*\to\mathbb Q\), which is zero.
Thus the free lift kills \([F_0,R_1]\).
On \(Z_0\) it gives a rational homomorphism, which extends via \(\partial\) to \(T\) by injectivity and finite index.
Subtract that homomorphism on \(F_0\) to obtain the desired section over \(L_*\).

Define
\[
 \widehat G=U^3\rtimes(\widehat L\times\langle t\rangle),\qquad
 \Lambda=(mU)^3\rtimes(L_*\times\langle t^k\rangle)
 \le\widehat G
\]
using the original column action via \(L\).
The second group has finite index in the first, maps onto \(H_1\) identically on \((mU)^3\), and has vanishing rational second cohomology by [the three-column argument](#the-three-columns).
It is finitely presented.
Indeed \(H_1\) has finite index in the finitely presented \(G\), so use the same free subgroup and finite relator conjugation argument as for \(F_0\).
The central kernel \(Z/Z_0\) above \(H_1\) is finitely generated abelian.
Present it by finitely many generators and relations, require centrality with the lifted generators of \(H_1\), and set each lifted relator equal to its actual kernel word.
The resulting group maps onto \(\Lambda\) with any kernel contained in the prescribed central subgroup, where the map is injective.

### The derived group of a central extension

We use that the derived group \(D_1=[P,P]\) of a central extension \(P\) of a discrete Kazhdan group \(J_1\) is itself Kazhdan.
Write \(Z_1\) for the kernel and \(P_0=D_1 Z_1\).
The index \(q=[P:P_0]\) is finite since \((J_1)_{\rm ab}\) is finite.
The subgroup \([J_1,J_1]\) has property (T) and finite abelianization by [BHV08, Theorem 1.7.1 and Corollary 1.7.2](../literature/pdf/BHV08--draft-2007.pdf#page=71).
The group \(D_1/[D_1,D_1]\) is finitely generated.
Indeed \(P\) is generated by \(Z_1\) and finitely many lifts of generators of \(J_1\), so \(D_1\) is normally generated by their finitely many pairwise commutators.
Conjugation on its abelianization factors through \(P/P_0\).

For each \(z\in D_1\cap Z_1\) one has \(z^q\in [D_1,D_1]\).
To check this, choose representatives \(v_i\) of the left cosets of \(P_0\) and multiply the classes of all transporters \(v_j^{-1}g v_i\) in
\(P_0/[P_0,P_0]=P_0/[D_1,D_1]\).
This defines a homomorphism on \(P\) by cancellation after reindexing.
It equals the class of \(z^q\) on \(z\) by centrality, and is trivial on \(D_1\).
Consequently the kernel of the map from \((D_1)_{\rm ab}\) onto the abelianization of \([J_1,J_1]\) is killed by \(q\), since that kernel is the image of \(D_1\cap Z_1\).
The finitely generated abelian group \((D_1)_{\rm ab}\) is therefore finite.
Apply [BHV08, Theorem 1.7.11](../literature/pdf/BHV08--draft-2007.pdf#page=78) with \(D_1\) and its central subgroup \(D_1\cap Z_1\).
The quotient is the Kazhdan group \([J_1,J_1]\) and the abelianization is finite, as required.

### The normalizers on the lifted columns

In any chosen copy of \(K\) in \(G\), take
\(\Gamma_0=\Gamma\cap(U^3\rtimes L_0)\).
This finite-index subgroup of \(\Gamma\) is Kazhdan and is normalized by \(Y,D_0\), since \(L_0\) is normal in \(L\).
Its full inverse image \(P\) in \(\widehat G\) is a central extension by \(Z/Z_0\), since this kernel acts trivially on the columns and is central in \(L_*\).
Thus \([P,P]\) is Kazhdan by the preceding argument and is finitely generated by [BHV08, Theorem 1.3.1](../literature/pdf/BHV08--draft-2007.pdf#page=47).
Lifts of \(Y,D_0\) to \(\widehat L\) normalize it and act exactly as before on the columns.

Write \(e=[L:L_0]=2^v d\) with \(d\) odd.
For \(i=1,2,3\) the matrix \(I+eE_{i5}\) belongs to \(L_0\) as an \(e\)-th power and belongs to \(\Gamma_0\).
Its lift in \(L_*\) has commutator with \(u_5(s)\in P\) exactly \(u_i(es)\), by the defining semidirect product.
Using \(s=2^{-v}\) and \(2^{-v-1}\) places \(da,db,dc,j\) in \([P,P]\).
Indeed \(dj=j\).
These elements are central in \(P\) since they are central in \(\Gamma_0\) and conjugation on the columns factors through \(G\).
The normalizers give exactly the same cycle and dilation relations on the scaled elements.
The [Theorem B argument](#the-common-kernel-on-the-three-columns) applies to any sofic image of the countable \(\widehat G\), so it kills \(j\).

This proves \(j_r\in S(\widehat G)\) for all three coordinates.
By finite index they belong to \(S(\Lambda)\).
For any homomorphism from the original finite-index subgroup to a hypercentral quotient of a sofic group, compose with \(\Lambda\to H_1\).
The factorization through a sofic group kills each \(j_r\), and the column map preserves these exact elements.
The restriction to \(H_1\) therefore factors through doubling the columns as before, since doubling on \(mU\) is surjective with the same order-two kernel.
The same reasoning applies to every map on \(H_1\) itself, using this same \(\Lambda\), so iteration kills \(A^3\).
Residual finiteness after dividing by \(A^3\) proves assertion 2.

## Comparing determinants by a central involution

For a tracial state \(\tau\) on a group ring, use the sum of the diagonal copies on matrices and put
\[
  \mathcal P_\tau(X)=\tfrac12\tau(f(X^*X)),\qquad
  f(0)=0,\quad f(s)=\log s\quad(s>0),
\]
where the notation denotes the spectral integral in the corresponding unitary representation.
Write \(D_\tau\) for nonnegativity on every integral square group matrix.
For the regular trace given by the identity coefficient and left convolution this is \(D\).
We use the polynomials of [C466, (2)–(3)](../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
With a common integer bound \(M\ge1\) at least the squared sum of the absolute coefficients before any substitutions, they decrease pointwise to \(f\) on \([0,M]\).
Every test \(\tau(p_l(X^*X))\ge0\), \(l\ge M\), is therefore necessary and together they suffice, for any of the traces below.
The spectral bound holds in each unitary representation by the triangle inequality.

### Central projections and the omitted zero

Suppose \(D_\tau\) holds and \(e\) is a central self-adjoint projection in the rational group ring with \(\tau(e)>0\).
Then \(D_{\tau_e}\) holds for the normalized trace \(\tau_e(x)=\tau(ex)/\tau(e)\).
Choose a positive integer \(d\) making \(de\) integral.
For every integral \(X\) and \(s\ge1\), apply the bound to the integral matrix \(de(X^*X)^s\).
The complementary corner is zero and contributes zero.
In the range of \(e\) the positive spectral values are \(d\lambda^s\) for positive Gram values \(\lambda\).
Thus, as in [C643](../claims/Yin_C_A0643_v1.md#the-permanence-facts-needed-here),
\[
  0\le \mathcal P_\tau\big(de(X^*X)^s\big)
  =\tau(e)\left(
     \tau_e(\mathbf 1_{(0,\infty)}(X^*X))\log d
                 +2s\,\mathcal P_{\tau_e}(X)\right).
  \tag{6}
\]
Here \(\tau(e)\) uses the scalar state and \(\tau_e\) on the spectral projection sums over the matrix diagonal.
The term involving \(\log d\) is independent of \(s\).
A negative value, including \(-\infty\), is therefore impossible, also for singular \(X\).

### Arbitrarily many last columns

For \(r\ge1\) put \(N_r=U^r\rtimes L\), with the diagonal action.
Then \(N_1=K\) and \(N_3=N\).
For \(K\) let \(e=(1-j)/2\) and write \(\tau_-\) for its normalized corner trace from the regular trace.
As a function on \(K\) it is
\[
                         \tau_-(g)=\mathbf 1_{g=1}-\mathbf 1_{g=j}.
\]
In particular it vanishes outside \(A\).
We claim
\[
    D(K)\quad\Longleftrightarrow\quad D_{\tau_-}
        \quad\Longleftrightarrow\quad D(N_r)\quad(r\ge1).
    \tag{7}
\]
The first implication uses (6) with \(d=2\), exactly as for [C470](../claims/Yin_C_A0470_v1.md#the-endomorphism-and-the-trace-identity).
The inclusion \(K\le N_r\) gives the last implication back to \(D(K)\) by restriction of regular trace.
To prove the remaining direction, fix one polynomial test on \(N_r\) and list all group elements in its trace.
For \(c\in\mathbb Z^r\) there is a homomorphism
\[
          \phi_c:N_r\longrightarrow K,\qquad
             (u,\ell)\longmapsto\left(\sum_i c_i u_i,\ell\right),
\]
where \(u_i\) here denotes a whole column.
Choose \(n\ge1\) so all listed elements in \(A^r\) belong to \(A[2^n]^r\), with \(A[2^n]\) the subgroup killed by \(2^n\).
For every residue vector modulo \(2^n\), choose a representative \(c\) sending every listed element outside \(A^r\) outside \(A\).
Indeed a nonidentity \(\ell\) needs no test and each nonzero tuple of free parts excludes a proper rational subspace of coefficient vectors.
No finite union of these covers a residue class, as follows by substituting the residue plus \(2^n(s,s^2,\ldots,s^r)\) and avoiding finitely many integer roots.

Take the uniform average over these representatives.
A listed nonzero \(x\in A[2^n]^r\) maps to a uniformly distributed element of the subgroup of \(A\) generated by its entries.
This follows by counting fibers of the homomorphism on residue vectors.
The subgroup is nontrivial cyclic of order a power of two and contains \(j\), so the average of \(\tau_-(\phi_c(x))\) is zero.
The average on the whole finite list equals the regular trace of \(N_r\).
Applying \(D_{\tau_-}\) to the substituted matrices proves the given polynomial test, with the original coefficient bound.
All tests hold, proving (7).
This argument also gives \(D\) on the semidirect product with any direct sum of copies of \(U\), since a matrix uses finitely many columns.

For \(G\) use the cyclic extension step of [C643](../claims/Yin_C_A0643_v1.md#descent-from-the-lower-central-subgroup) on \(N\triangleleft G\).
Since \(G\) contains \(K\), this proves \(D(G)\iff D(K)\).
If a map \(G\to E/M\) preserves \(j_1\) with \(D(E)\) and hypercentral \(M\triangleleft E\), [C643, (7)](../claims/Yin_C_A0643_v1.md#a-kernel-in-the-upper-central-series) factors it through a group \(B_0\) satisfying \(D\), by the finite presentation and rational vanishing proved above.
The resulting map of the first \(K\) into \(B_0\) is injective on \(A\), since every nonzero subgroup of \(A\) contains \(j_1\).
Together with \(K\to K/A\) it gives an embedding into \(B_0\times(K/A)\).
Here \(K/A\) is residually finite by the same reductions as for \(G/A^3\), hence sofic.
The [product argument of C559](../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) gives \(D(K)\).
The converse uses the identity of \(G\) and \(M=1\).
This completes assertion 3.

## Which central character averages can satisfy the bound

For the single column the negative summand in (7) is the same reduction as [C470, (1)–(2)](../claims/Yin_C_A0470_v1.md#the-endomorphism-and-the-trace-identity), applied with column doubling.
The other columns allow joint character averages, where a single valuation need not describe the distribution.
The [full Galois averages of C467](../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) concern finite-image models of a free group or a cover.
Here the measure is on the characters of the actual central subgroup \(A^r\) of \(N_r\).

Let \(\mu\) be a probability on \(\mathbb Z_2^r\), viewed as the compatible residue vectors modulo \(2^n\) for all \(n\ge1\).
A vector \(c\) defines the character \(\chi_c(x)=\exp(2\pi i c\cdot x)\) of \(A^r\), evaluated using residues at any level containing \(x\).
Set
\[
  \tau_\mu(g)=
    \begin{cases}
       \displaystyle\int\chi_c(g)\,d\mu(c),&g\in A^r,\\
       0,&g\notin A^r .
    \end{cases}
    \tag{8}
\]
This is a tracial state.
Conjugacy invariance follows from centrality, and positivity of each character extended by zero follows by grouping the quadratic form by cosets of \(A^r\), giving squared absolute values in each coset.
Equivalently one can use left translation on cosets with character factors as in the finite models and then average.
Let \(\mu^+\) be the mean of \(\mu\) and its image under \(c\mapsto-c\).
All the polynomial tests have the same value for \(\mu\) and \(\mu^+\).
Indeed the diagonal sum being evaluated is self-adjoint with real coefficients, so inversion on the center leaves its value unchanged.

The exact criterion is
\[
 D_{\tau_\mu}\quad\Longleftrightarrow\quad
 \begin{cases}
 \mu^+_n\ \text{is invariant under odd units for every }n,\\
 \mu=\delta_0\ \text{or}\ D(K).
 \end{cases}
 \tag{9}
\]
Here \(\mu^+_n\) denotes the marginal at level \(n\), and a unit multiplies all coordinates simultaneously.
The condition \(\mu=\delta_0\) denotes concentration on the trivial character.

### Why the orbit weights are necessary

We prove necessity of the first condition already for scalar tests on the finite central groups \(C_n=A[2^n]^r\).
Fix an orbit \(\mathcal O\) of characters of \(C_n\) under multiplication by odd units.
For a character \(\chi\) in the orbit, write \(2^d\) for its order.
The projection
\[
       e_{\mathcal O}
       =\frac1{|C_n|}\sum_{x\in C_n}
                     \left(\sum_{\eta\in\mathcal O}\overline{\eta(x)}\right)x
\]
is the indicator of the orbit under character evaluation, by the finite geometric sum.
It is rational with denominator dividing \(|C_n|\), since the inner sum for \(d>0\) is the sum of all powers of \(\overline{\chi(x)}\) with exponents modulo \(2^d\) minus the sum over even exponents, both integers.
For \(d=0\) it is one.
If the orbit has positive mass, (6) thus gives the normalized determinant bound conditional on this orbit.
Here conditioning means restricting the measure to that set of residues and dividing by its mass.
For central elements of \(\mathbb Z C_n\) the resulting logarithm is just the weighted sum of the logarithms of the nonzero absolute character values.

The symmetrized weights are constant on each conjugate pair.
The cases \(d\le2\) are immediate since the orbit is a singleton or one conjugate pair.
For \(d\ge3\) take \(\zeta=\exp(2\pi i/2^d)\) and \(x_0\in C_n\) with \(\chi(x_0)=\zeta\).
Choose one odd residue \(a_i\) from each pair \(\{a,-a\}\) modulo \(2^d\) and denote by \(w_i\) the conditional mass of that pair in the orbit.
Suppose the \(w_i\) are not all equal.
Choose real \(b_i\) with \(\sum_i b_i=0\) and \(\sum_i w_i b_i<0\), for instance \(b_i=\overline w-w_i\) with \(\overline w\) the mean of the \(w_i\).

Apply the [lattice argument of C475](../claims/Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) to the vectors
\((P(\zeta^{a_i}))_i\) with integral \(P\) of degree less than \(2^{d-1}\).
They form a full lattice in the product of the complex planes, using both real coordinates in each plane.
Indeed evaluation on real polynomials of that degree bound is injective by also using the conjugate roots, and the real dimensions agree.
For every \(s\ge1\) a nonzero such lattice vector exists with
\[
                     |P(\zeta^{a_i})|\le C e^{s b_i}\quad\text{for all }i
\]
with \(C\) independent of \(s\).
Take a product of squares of side \(C'e^{s b_i}\), whose volume is independent of \(s\), and choose \(C'\) so the volume exceeds the lattice covolume.
Two points then differ by a nonzero lattice vector by [Blichfeldt's principle](../literature/pdf/VauND.pdf#page=4), giving \(C=\sqrt2 C'\).
No coordinate can vanish since \(X^{2^{d-1}}+1\) is irreducible over the rationals, by the Eisenstein argument at two after translation by one.
In fact the translated polynomial is a pure power modulo two and its constant coefficient is two, ruling out a monic integral factorization of positive degrees.
The conditional logarithm for \(P(x_0)\) is at most \(\log C+s\sum_i w_i b_i\), negative for large \(s\).
This contradicts (6).
It proves the required invariance, including exclusion of a missing pair in an orbit of positive mass.

### Sufficiency and recovery of the single column

Assume the invariance.
If \(\mu=\delta_0\), (8) is the regular trace pulled back from \(N_r/A^r\), residually finite by the earlier reductions.
Its determinant bound follows from [C451](../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
Now assume \(D(K)\).
At level \(n\) the marginal of \(\mu^+\) is a convex combination of uniform odd-unit orbits.
For each orbit choose an integral representative \(c\) as in the proof of (7), avoiding the finitely many forbidden subspaces for the polynomial test in question.
On \(C_n\) the uniform character average on that orbit is exactly \(\tau_-\circ\phi_c\).
Indeed the uniform average over odd residues applied to \(y=\sum_i c_i x_i\) is one at zero, minus one at \(j\), and zero at elements of higher order by the geometric sum.
This includes the trivial orbit.
Off \(A^r\) the required values vanish by the choice of representatives.
Hence every test for \(\tau_\mu\) is a convex combination of tests in the negative summand of \(K\), and (7) proves sufficiency.

Conversely, if \(D_{\tau_\mu}\) holds and \(\mu\ne\delta_0\), some coordinate \(i\) has strictly positive probability of an exact finite two-adic valuation \(v\).
Under \(\mu^+\) the probability is the same.
The corresponding projection is the difference of the averaging projections on \(A[2^v]\) and \(A[2^{v+1}]\) in that coordinate, exactly as in [C470](../claims/Yin_C_A0470_v1.md#the-endomorphism-and-the-trace-identity).
It is rational with denominator dividing \(2^{v+1}\).
Condition on it by (6) for the symmetrized trace.
The \(i\)-th coordinate now has at every level the distribution of \(2^v\) times a uniform odd residue, by invariance.
On the \(i\)-th copy of \(K\) the conditional trace is therefore \(\tau_-\circ\theta^v\), where \(\theta\) doubles the column.
This also holds away from the center since \(\theta^v\) preserves the complement of \(A\).
Every integral matrix over \(K\) lifts through \(\theta^v\) by surjectivity.
Thus \(D_{\tau_-}\) holds, yielding \(D(K)\).
This proves (9).

In particular, adding any finite number of columns realizes every odd-unit invariant average on each prescribed finite list by convex combinations of the same single-column tests.
No such average of positive mass off the trivial character makes the determinant question weaker.
Failure of the symmetrized invariance already gives a negative central scalar without any test of the noncentral action.

## Scope of the arguments and sources

For comparison, both \(K\) and [the group \(P\) of C467](../claims/Yin_C_A0467_v1.md#two-central-quotients) have residually finite central covers with infinite cyclic kernel.
For \(K\) use the ordinary odd reductions of \(K_0(R)\).
For \(P\) use the two separating projections in C467.
If desired, for either cover \(E_0\) the pushout
\[
             (E_0\times\mathbb Q)/\{(z(n),-n):n\in\mathbb Z\}
\]
over its central kernel \(z(\mathbb Z)\) has rational central kernel and is sofic.
Indeed any finite subset lies in the extension obtained using \(d^{-1}\mathbb Z\) instead of \(\mathbb Q\) for some \(d\), where \(E_0\) has finite index.
Testing on finite subsets proves soficity.
This extension cannot split, since either quotient is nonsofic by [BJ26](../audits/literature/BJ26/Yin_U001.md#the-action-and-the-proof-of-nonsoficity) or [C467](../claims/Yin_C_A0467_v1.md#statement), respectively.
Thus the trivial-coefficient vanishing used for \(G\) fails for both of these original groups.
In (3) the extra action on the three copies changes that conclusion.
The ordered central extensions of [C633 v3](../claims/Yin_C_A0633_v3.md#application-to-the-determinant) require a bi-ordered base, central convex subgroup and the specified tests on ordered jumps with torsion-free abelian kernel.
Those hypotheses are absent from our examples with central involutions.
The criterion in that claim does not imply the needed centralization.

The search on 15 December 2026 UTC covered hyperlinear nonsofic groups, central quotients of sofic groups, rational second cohomology of arithmetic groups and presentations by elementary matrices.
We used the following sources at statement level and did not audit the cited proofs in full.

* I checked the block indices, the action on the three central columns and the hypotheses of Theorem B in [BJ26, arXiv:2612.02968v1, pp. 2–3](../literature/pdf/BJ26.pdf#page=2) against [the existing inspection](../audits/literature/BJ26/Yin_U001.md#the-action-and-the-proof-of-nonsoficity).
  For finite presentation I use [the corrected weight calculation for Cor07](../audits/literature/Cor07/Yin_U001.md#checking-the-needed-weight-directly), independently of the stronger equality questioned there.
  For property (T) I checked [Propositions 1.1 and 2.7 in the corrected manuscript of 12 May 2010, pp. 2–4](../literature/pdf/Cor07--corrected-2010.pdf#page=2), with the quotient parameters indicated above.
* In [BHV08, draft dated 23 February 2007](../literature/pdf/BHV08--draft-2007.pdf#page=47) I checked the discrete finite generation and finite abelianization statements of Theorem 1.3.1 and Corollary 1.3.6 on pp. 41 and 44, the finite-index application of Theorem 1.7.1 and Corollary 1.7.2 on pp. 65–67 and [Theorem 1.7.11, p. 72](../literature/pdf/BHV08--draft-2007.pdf#page=78) on central extensions.
  The subgroup in this application of Theorem 1.7.11 is closed since the topology is discrete.
* I checked all three families of relations in [You13, journal edition, (1), p. 975](../literature/pdf/You13.pdf#page=7), following [the inspection at \(p=3\)](../audits/literature/You13/Yin_U001.md#you13-u001).
  The flag and path argument for passing to \(R\) is included here.
  I checked [DW13, arXiv v3, Corollaries 3.20–3.21, p. 31](../literature/pdf/DW13--arxiv-v3.pdf#page=31) for freeness and finite rank and [VauND, Theorem 3.8, p. 4](../literature/pdf/VauND.pdf#page=4) for the lattice volume comparison used in (9).

These arguments give no nontrivial homomorphism of \(G\) detecting \(j_1\) in a group known to satisfy \(D\).
In particular they do not establish or refute the implication in [A0007](../tasks/Yin_T_A0007_v4.md#contract).
