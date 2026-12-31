---
author: Yin
---

# Trace preserving integral realizations of the invariant ring

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), test whether every invariant ring from C2669 with all site functions rational can be represented over a torsion-free group, preserving the regular trace on all words.
An affirmative answer would transfer every singular law and every omitted logarithm.
Use the notation of [C2669](../claims/Yin_C_A2669_v1.md#statement).
Start with common relabelings as in the final part of D255 before its example on a single matrix.
A finite test also works for finitely generated \(J\).
Take the standard finite symmetric generators \(E\) of \(G\) including the torus coordinates.
Keep the orbit sums for \(x,x z_1^{-5}\) for all words \(x\) of length at most two and for \(z_1^5\).
For a permutation \(f\) preserving the indicated adjacency matrices, the relative position \(f(z_1^5 y)f(y)^{-1}\) picks one \(\alpha_y\in A\).
The color of the difference from \(x y\) forces \(f(x y)f(y)^{-1}=\alpha_y(x)\) for these short words.
Indeed only the selected coordinate can have exponent below \(-2\).
Comparison at \(z_1 x y\) for \(x\in E\) yields \(\alpha_{xy}=\alpha_y\).
This gives a single \(\alpha\) everywhere.

## Signed images at order two

Require only that \(\Phi:\mathcal R\to\mathbb ZH\) be a unital star homomorphism preserving the regular trace.
No a priori agreement with the orbit sums or their positive coefficients is assumed.
For \(L=2\) it gives an isometric injection on the integral trace lattice.
Each orbit sum goes to one or two distinct signed monomials by its squared norm.
Orthogonality forces the supports disjoint unless two double supports coincide.
Coincidence would make the sum and the difference of the two images each a single monomial of weight two up to sign.
Their adjoint squares give a contradiction after adding and pulling back, since the nonidentity coefficients in the sum of the two original adjoint squares are nonnegative and some are positive.
Thus the images have disjoint support.
For products of any two orbit sums the sum of the absolute values of the coefficients is preserved by disjointness.
This norm is the product of those of the two factors, so no cancellation of signs occurs in any such product.
The union of the supports is therefore a subgroup \(H'\) and replacing every coefficient by its absolute value on this basis gives a new algebra map.
The original signs on the labels form a single sign character on \(H'\).

The remaining question is reconstruction of every color from the intersection numbers of the original orbit sums.
A search of the local Claims, Ledgers, Strategies, source notes and the public ACME directory did not give an infinite two-element orbit reconstruction for the prescribed product.
Search terms included orbit sums, quasi-thin association schemes, Schur rings and integral convolution.
The finite scheme result of Muzychuk and Ponomarenko on non-Kleinian quasi-thin schemes is a comparison to inspect, with no deduction from the finite case.

For any basepoint the allowed relative colors between points of colors \([x]\) and \([y]\) are exactly \([xy^{-1}]\) and \([x\sigma(y)^{-1}]\) with \(\sigma\) the swap.
This holds also in \(H'\) by the multiplication table and closure under inversion.
Use a point of color \([z]\) for \(z=z_1\) and orient every pair relative to that point.
The two colors to that point differ unless the pair has size one.
For each fixed point of color \([z]\) the counts agree by convolution, so this gives a bijection of underlying sets \(G\to H'\).
To check all colors between \(x,y\), use a further point \(z^n\) with \(n\) large.
Relative to \(z\) the other possibility for \(x,z^n\) has a factor \((\sigma(z)/z)^{\pm 1}\), which separates it from the wrong color at the identity once \(n\) is large and \(x\) is fixed.
Thus the colors to \(z^n\) are the prescribed ones, also for \(y\).
Now relative to \(z^n\) the wrong color of \(x,y\) has a factor \((\sigma(z)/z)^n\), precluded by the finite list of possibilities at the identity.
This determines all colors and gives the common relabeling.

## Arbitrary finite regular permutations

There is a way around the size-two limitation.
For a pure coordinate orbit sum the operator norm equals the orbit size by the abelian spectrum.
Trace and involution preserve this norm by the moments of the Gram operator.
In a scalar integral group ring the coefficient norm is bounded by the squared trace norm, hence by the same orbit size, so all nonzero coefficients have modulus one.
For any two different orbit sums on the coordinates their sum still has operator norm the sum of the sizes.
No cancellation is possible in the image sum, and orthogonality forces disjoint supports.
Thus the positive and signed argument above applies to the torus for any \(A\).

Reconstruct the torus on every finite set \(X\) first.
Use the anchor \(u=n e_1\) with \(n\) much larger than all the coordinate norms on \(X\).
Fix a target point of color \([u]\).
For every \(x\) there is exactly one target point of color \([x]\) with color \([x-u]\) relative to that point, by the original counts and the large coordinate.
For \(x,y\in X\) their target relative color comes both from differences of \(\alpha x,\beta y\) and from differences of \(\gamma(x-u),\delta(y-u)\).
The latter require \(\gamma=\delta\) by size, hence the correct color.
Exhaust the lattice and take a diagonal subsequence, since each color is finite.
The resulting bijection onto the union \(T\) of torus supports identifies its right translations with affine maps with linear parts in \(A\).
This follows from the color test in D255 for the lattice alone.
The translation subgroup has finite index in the lattice: the affine group acts with point stabilizer \(A\), and the right translations act regularly, hence have index \(L\) in the affine group.
For a common multiple \(N\), killing also the sign character, the points \(t_a\in T\) at \(N e_a\) therefore generate a free abelian group with all multiples represented by ordinary products.
Pure invariant coordinate polynomials on this sublattice map to the same polynomials in the \(t_a\).

For \(g\in\Delta\) put \(F_g(n)=\Phi(\sum_a z_a^{Nn}a(g))\).
This integer sequence in \(\mathbb ZH\) satisfies the left recurrence with roots the \(t_a\).
The \(L\)-by-\(L\) Vandermonde determinant \(d\) is regular on \(\mathbb ZH\) by the left coset modules over a free abelian group.
It clears the expansion \(d F_g(n)=\sum_a t_a^n Q_a\).
The supports of \(F_g(n)\) have bounded sizes by the trace norm.
At large \(n\) the supports of \(t_a^n Q_a\) separate into different clusters in each orbit of the lattice, with distances growing to infinity.
In a component of the support of \(F_g(n)\) joined by the differences in the support of \(d\), multiplication by \(d\) has bounded diameter and cannot give zero.
No two components can cancel each other.
They can therefore be separated by the output cluster, yielding integral coefficients \(P_{g,a}\) with \(Q_a=dP_{g,a}\).
Thus \(F_g(n)=\sum_a t_a^nP_{g,a}\), even at zero.

Each element \(h\) occurring in \(P_{g,a}\) has a permutation \(\pi_h\) satisfying \(h t_b^q h^{-1}=t_{\pi_h(b)}^q\) for some \(q\ge1\).
First use commutation of \(F_g(n)\) with the pure sums of all powers.
For each fixed finite support, the products on the right with distinct \(t_b^m\) separate for all large \(m\), so comparison along an infinite subsequence gives the conjugation identity for a difference of two exponents.
A common multiple suffices for finitely many labels.
Then separate the summands in the expansion for one large \(n\) to reach every coefficient in the \(P_{g,a}\).
The permutation is unique and multiplicative, with no unique-root assumption on the target.

Make a matrix \(V_g\) by putting the part of \(P_{g,a}\) carrying \(b\) to \(a\) in position \((a,b)\).
The product \(F_g(n)F_l(n)-F_{gl}(2n)\) has a recurrence with roots \(t_a t_b\), \(a\ne b\), from the corresponding source expressions.
Take a subsequence \(n=q r\) on which all required conjugation identities hold.
The left exponential expansion has no square frequencies, by uniqueness of the expansion over the lattice for distinct roots.
But its coefficient at \(t_a^{2n}\) is \(\sum_b(V_g)_{ab}P_{l,b}-P_{gl,a}\).
Splitting once more by the inverse image of \(a\) proves \(V_gV_l=V_{gl}\).
Adjoints similarly give \(V_{g^{-1}}=V_g^*\).
Here \(V_1=I\) and every entry is integral, forcing signed monomial permutation matrices.

The normalized trace of \(V_g\) is the original trace of \(g\), by the identity coefficient in \(F_g(0)\).
The stabilizer of any row acts by signed group elements in that row.
The kernel of the signed label map is finite because the normalized trace representation is regular.
For any \(m\) distinct kernel elements the squared summed trace norm of their sum is \(Lm\) and it is at least \(m^2\) by that row.
The unsigned kernel is therefore finite too.
It is normal in a finite-index subgroup of \(\Delta\), so all its elements have finite conjugacy class.
A nontrivial torsion element in a free product of at least two nontrivial factors has infinitely many conjugates.
Thus for torsion-free \(H\) every row stabilizer in \(\Delta\) is torsion-free.
Restrict to the identity copy of \(J\).
This proves necessity of the degree \(L\) permutation action even for signed trace-preserving homomorphisms.

## Arbitrary matrix sizes in the target

For general \(s\) use the normalized matrix trace for a homomorphism
\(\Phi:(\mathbb ZG)^A\to M_s(\mathbb ZH)\) preserving trace and adjoint.
Take \(A\) finite of order \(L\) acting on *any* group \(G\).
A search of the local results and literature (including C1894, C2043, C2198, C2443 and the scope of Rud59), the ACME directory and searches on integral lattice actions, positive definite functions, idempotents and finite bimodules did not supply the desired finite-index subgroup conclusion.
The weak compactness argument here needs no description of coset rings.

Define a Hilbert space with generating vectors \(v(g,i,h)\) through the Gram kernel
\[
  \langle v(g,i,h),v(g',j,h')\rangle
       =[\Phi(\sum_{\alpha\in A}\alpha(g^{-1}g'))]_{(i,h),(j,h')}.
\]
It is positive by equality of all moments on any finite list of \(g\)'s.
The source matrix is the Gram of the \(L\) rows indexed by \(\alpha\), so its summed rank is at most \(L\).
The corresponding finite spans of \(H\)-orbits therefore have dimension at most \(sL\) over \(H\).
The left action of \(G\) and right translations by \(H\) commute and their coefficients separately vanish at infinity.
For \(G\) this uses orthogonality of different finite label orbits and the trace norm bound.
For \(H\) it follows from the actual scalar coefficients.

In the weak closure of any nonzero orbit with integral pairings choose a nonzero vector \(w\) of smallest squared norm.
All pairings are integral by two successive limits.
Only finitely many distinct orbit vectors can have nonzero pairing with \(w\), since a weak cluster point would have nonzero pairing and smaller norm.
This gives a uniform Bessel bound by transitivity.
There are only finitely many \(H\)-orbits of these vectors, by the dimension bound applied to the synthesis map from copies of \(\ell^2(H)\) for any finite list of representatives.
For torsion-free \(H\) each such orbit is free since stabilizers are finite.
A finite-index subgroup \(G_0\) carries \(w\) into its \(H\)-orbit and maps homomorphically to \(H\) with finite kernel \(K\).

To remove \(K\), each nonidentity \(k\in K\) has finite conjugacy class, so its centralizer has finite index in \(G\).
The representation is faithful by the diagonal trace test in the kernel.
Apply the same construction within the orthogonal complement of the \(k\)-fixed space, starting with a nonzero difference \(v-kv\) and using the centralizer and \(H\).
This complement is weakly closed.
The new finite-index subgroup cannot contain \(k\), for its image has finite order in \(H\) and would be trivial.
Intersect finitely many such subgroups with \(G_0\).
This proves that \(G\) virtually embeds in \(H\).
The converse for some matrix size is immediate by choosing a coset basis and restricting from the whole group ring.

## Keeping just finitely many input sums

For the group with the permuted free factors and the independent torus suppose \(J\) is finitely generated.
Take the orbit sums with multiplicity
\[
        S(g,b)=\sum_{a\in A}a(g)\,z_a^b
\]
for generators of \(\Delta\) and \(0\le b<L\).
Keep the elementary symmetric polynomials in the torus coordinates and their adjoints.
They generate a recurrence giving these sums for all integer \(b\).
For a mixed trace preserving integral realization of the finite list the induced map on the generated star algebra extends isometrically on its trace norm completion.
The products \(S(g,n+r)S(l,-n)\) tend weakly to \(S(gl,r)\) as \(n\) increases.
All crossed torus coordinates leave every finite set.
A bounded weak limit of integral group matrices has integral coefficients, and only finitely many by square summability.
Thus the moments on finite generators already force the integral images of all \(S(g,r)\).
To pass to general torus labels, one can retain finite generators of the torus fixed ring and enough module generators of the lattice group ring over the elementary symmetric functions (all exponents between zero and \(L-1\) suffice).
Alternatively choose the whole finite symmetric generating set of \(G\) at the outset and include \(S(g,b)\) on that list.
Then the same product gives \(S(g,0)\) for all \(g\in G\).
For a fixed label \(g\) the orbit sum with multiplicity may be a multiple of the orbit basis element.
For the matrix argument only the sums with multiplicity are needed.
For a true integer ring extension in this last case, include generators of the torus fixed ring, since every label with nontrivial free part has trivial stabilizer.

## Direct extraction of a coordinate vector

The recurrence proof for scalar targets simplifies using the Hilbert space of C2672.
Take a multiple \(N\) on the torus as above, and \(t_a\) the resulting group elements.
For the coordinate \(z_1\) at the identity of \(A\) one has the isometry
\[
            v(z_1^{Nn},1,h)\longmapsto
                       \sum_a e_a\otimes\delta_{t_a^n h}
\]
by pairings.
Its closed image is all \(L\) copies of \(\ell^2(H)\), since replacing \(h\) by \(t_b^{-n}h\) gives the individual unit vector at \((b,h)\) in the weak limit.
The closed domain span already has the full right dimension \(L\).
The finite-list bounds on the ambient space force it to be the whole space, by projecting these \(L\) copies and any nonzero orthogonal translate span to the finite lists.
Every basis vector is a weak limit of original generators.
All pairings of its \(G\)-translates with other basis vectors are integral by two successive limits.
Thus each group element acts by a matrix of signed monomials with one nonzero entry per row and column.
Stabilizers of the \(L\) right orbits have finite kernels over \(H\).
In the product of the permuted free factors and the torus there is no nontrivial torsion with a finite conjugacy class for \(L\ge2\).
Consequently the action on \(L\) points is free on every nonidentity torsion element.
This gives the exact degree criterion without comparing roots of recurrences in the group ring of the target.

## Exact degree also with matrix targets

The scalar torus reconstruction can itself be dispensed with.
Work in the Hilbert space of C2672 with \(D=1\).
Suppose \(u_n\in G\) satisfy \(|A\cdot(u_m^{-1}u_n)|=L\) whenever \(m\ne n\), as for \(u_n=z_1^n\).
Put \(v_{n,i}=v(u_n,i,1)\).
For each \(n\) the \(v_{n,i}h\) are mutually orthogonal of squared norm \(L\).
For \(m\ne n\),
\[
            \sum_{i,j,h}|\langle v_{m,j}h,v_{n,i}\rangle|^2=sL .
\]
This follows from the trace norm of one orbit sum with \(L\) distinct labels.

On a common subsequence for the finitely many \(i\), extract finitely many nonzero weak limits \(w_{i,k}\) of \(v_{n,i}y_{n,i,k}^{-1}\), with the corresponding right shifts diverging in pairs within each column \(i\).
The norm squares \(d_{i,k}\) of the limits are positive integers by two successive limits.
Each extraction lowers the limiting squared norm of the remainder
\(v_{n,i}-\sum_k w_{i,k}y_{n,i,k}\) by \(d_{i,k}\), since the right representation is mixing at infinity and each shifted remainder tends weakly to zero at the previous shifts.
If some generator has nonzero pairing with a shifted remainder infinitely often, the integer values give a further nonzero limit on a subsequence.
The new shifts separate from all the previous shifts.
Hence after at most \(sL\) extractions, for each fixed finite input list the remainders are eventually orthogonal to the entire span of its \(H\)-translates.

There is no loss of norm.
Let \(d_*\le sL\) be the supremum of the right dimensions of the finite spans in C2672.
Take a finite span of dimension \(d\) arbitrarily close.
Adjoin the \(n\)-th span and project the \(s\) generators at \(n\) to the complement of the original span in the combined one.
Their summed squared norms are at most \(L(d_*-d)\), since divided by \(\sqrt L\) they give an orthonormal right family.
The projection to the original span eventually uses only the extracted sums, of limiting squared norm \(\sum_{i,k}d_{i,k}\).
This forces \(\sum d_{i,k}=sL\).

For every fixed \(m\) the same orthogonality of remainders and separation of the shifts give
\[
           sL=\sum_{i,k,j,h}|\langle v_{m,j}h,w_{i,k}\rangle|^2 .
\]
For \(m\) far enough along the extracted subsequence, each \(w_{i,k}\) has pairing \(d_{i,k}\) with \(v_{m,i}y_{m,i,k}^{-1}\), by the defining limit and discreteness.
Thus \(sL\ge\sum d_{i,k}^2\), forcing every \(d_{i,k}=1\).

The \(G,H\) translates of these unit vectors are orthogonal up to equality and sign by integrality.
They span since the remainders tend to zero in norm and one can pull back by \(u_n^{-1}\).
The right action has no stabilizers even on the lines, by vanishing at infinity and torsion-freeness.
The number of right orbits of lines is the right dimension \(sL\).
Indeed the finite lists of \(N\) of the \(u_n\) have rank at least \(sNL/(N+L-1)\) by the Gram trace and trace square, giving the matching lower bound.
This forces an action of \(G\) on \(sL\) points with a finite kernel on each stabilizer when mapping its labels into signed copies of \(H\).
For \(\Delta\times\mathbb Z^A\) the finite kernels are trivial when \(L\ge2\) by the lack of torsion of finite conjugacy class.

Conversely, an action of \(J\) on \(sL\) points with torsion-free stabilizers extends to \(J*A\) by a free action of \(A\).
Treat every transitive component of this larger action separately.
The preimage of a stabilizer in \(G\rtimes A\) is torsion-free and has \(s_i\) free orbits on \(G=(G\rtimes A)/A\) if the component has size \(Ls_i\).
This gives convolution matrices of order \(s_i\) and normalized trace equal to the original trace.
Use block sums over the direct product of the finitely many resulting groups.
Thus the exact degree criterion is also sufficient.
