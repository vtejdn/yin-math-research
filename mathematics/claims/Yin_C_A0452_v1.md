---
author: Yin
---

# Haar spectral measure on a commuting projection in the rank closure of a sofic group

The [center-valued trace theorem](Yin_C_A0451_v1.md#statement) tests elements of finite conjugacy class.
Here neither the group element nor the projection has to be central.
The proof uses the integral determinant bound on a compression even if the group element does not commute with the approximating matrices.

## Statement

Let \(G\) be a discrete sofic group and \(h\in G\) have infinite order.
Write \(M_G=\mathcal N(G)\) in the left regular representation, \(U_G=L^0(M_G)\), \(R_G\) for the actual \(*\)-regular closure of \(\mathbb CG\) in \(U_G\), and \(E_G\) for its [closure in the rank metric](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
We use the group trace \(\tau_G\), with \(\operatorname{tr}_G\) its unnormalized matrix extension.
If \(P\) is a projection in \(M_n(E_G)\) commuting with \(h I_n\), then
\[
             \operatorname{tr}_G(h^kP)=0\qquad (0\ne k\in\mathbb Z).
                                                                      \tag{1}
\]
Thus the trace spectral measure of \(h\) on this subspace is \(\operatorname{tr}_G(P)\) times Haar probability measure on the circle.

In particular, for every torsion-free abelian subgroup \(H\le G\),
\[
             E_G\cap U_H\text{ is a field}.                           \tag{2}
\]
This field contains \(\mathbb C(H)=\operatorname{Frac}(\mathbb CH)\).
In the special case \(H=\langle h\rangle\) the field contains no \(x\) with \(x^r=h\) for an integer \(r>1\).
We do not prove that the field is \(\mathbb C(H)\).
Even on a torsion-free group (1) does not give an integer value for \(\operatorname{tr}_G(P)\).

## Argument

We first prove the scalar assertion for \(P\), treating all coefficient fields of definition of its approximants.
We can use a countable sofic group.
Indeed a projection in \(E_G\) is a rank limit of projections over \(R_G\), by [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits).
A countable subgroup contains \(h\) and the words in finite regular expressions for all these approximants.
Its von Neumann algebra contains the limit since rank convergence of projections gives \(2\)-norm convergence.
The ranks and regular operations agree by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The subgroup is sofic by restriction, as in [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).

### Coefficient changes on subspaces

For projections of the same matrix size use
\[
       d(P,Q)=\operatorname{rk}(P-Q)=
       \operatorname{tr}_G P+\operatorname{tr}_G Q-2\operatorname{tr}_G(P\wedge Q).
                                                                     \tag{3}
\]
Here the meet is the projection onto the intersection.
The identity follows from the kernel of \(P-Q\), as in [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace).
Every projection over \(R_G\) is given by the following construction for a finite group-ring system \(A\) and a coordinate map \(L\).
Take the orthogonal projection onto the closure of \(L\ker A\).
Equivalently take the affiliated image on the kernel module, by [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
Conversely all such projections lie over \(R_G\).
Their dimensions are differences of two nullities, by adjoining the extra equation \(Lx=0\).
Intersections have the same kind of description by equating outputs of two systems over the affiliated ring.
All the equalities about images use this ring, so the closed Hilbert images need not be attained.

For \(\sigma\in\operatorname{Aut}(\mathbb C)\), apply \(\sigma\) to the coefficients of the system, keeping the coordinate map.
We denote the new projection by \(P^\sigma\).
All the finite system ranks are unchanged by [Jaikin-Zapirain, Corollary 1.7, journal p. 471](../literature/pdf/JZ19.pdf#page=8), with the [same-model explanation in C7](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
Thus (3) shows that the change is well-defined and isometric, using a common representation of each of the two systems to compute the distance.
It preserves dimension, intersections, inclusion, joins by order, and translation of a subspace by any group element.
The changes compose according to composition of the coefficient maps.
In particular these are maps of subspaces and we do not presume preservation of orthogonal complements.

The isometries extend to projections over \(E_G\).
Indeed the projection space in \(M_G\) at each size is complete in (3).
A Cauchy sequence is Cauchy in the trace \(2\)-norm since each difference has norm at most one.
On the bounded unit ball the resulting limit is a projection, by strong convergence on a dense set of translates of the coordinate vectors and then on all vectors.
For fixed \(i\), rank of the difference from \(P_i\) is lower semicontinuous in this convergence by the increasing polynomial rank approximants in [C446, (3)](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) on a common norm ball.
The Cauchy estimates therefore give convergence in (3).
The rank closure and the approximation by projections give the asserted extension, with trace and distance preserved.
Inclusion is determined by the distance and the traces, so meets and joins are again preserved using the [projection lattice of C417](Yin_C_A0417_v1.md#operations-and-limits).
All this commutes with actual subgroup inclusions into other sofic groups, by using the same finite systems and then limits.

### The conditional trace on a cyclic subgroup

Let \(H=\langle h\rangle\) for this step.
Identify \(M_H\) with \(L^\infty(\mathbb T)\) using \(h(z)=z\) and Haar probability measure.
For a scalar projection \(P\) commuting with \(h\), set \(u_P=\mathbb E_H(P)\), where the expectation preserves the trace.
The projection \(P^\sigma\) also commutes with \(h\), since the subspace is invariant under translation by \(h\) and \(h^{-1}\).
We claim that for any two such projections in \(E_G\),
\[
               \|u_{P^\sigma}-u_{Q^\sigma}\|_1
                                  =\|u_P-u_Q\|_1 .                  \tag{4}
\]

To prove it use two copies of \(G\) free with amalgamation over \(H\).
Their group is sofic.
Indeed in the HNN extension centralizing \(H\), the base and its conjugate by the stable letter generate this amalgam by the [normal form of the extension](Yin_C_A0377_v3.md#normal-form-source).
The [cyclic HNN theorem of Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) applies to the sofic base and the infinite cyclic group.
For scalar projections \(P_1,P_2\) commuting with \(h\) in the two copies, their meet has trace
\[
                   \int_{\mathbb T}(u_{P_1}+u_{P_2}-1)_+ .
\]
In fact the [two-row formula of C7, (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) on the rows \(1-P_i\) maximizes over edge projections \(e\in M_H\).
These commute with each \(P_i\), and the row rank on \(e\) is the integral of \(e(1-u_{P_i})\).
The positive locus gives the maximum.

Use first the two copies of \(P\) and \(I-Q\), then the two copies of \(Q\) and \(I-P\), and add.
The resulting sum of meet dimensions equals the right side of (4).
After the coefficient change, \((I-Q)^\sigma\) still has meet zero and join the identity with \(Q^\sigma\).
Both commute with \(h\).
Their conditional traces add to one, since cutting by any \(e\in M_H\) preserves the complementary subspace relations on that cut and dimensions add.
The same is true for \(P\).
The transformed sum therefore gives the left side of (4), proving the claim.
We will also use \(\|u_P-u_Q\|_1\le d(P,Q)\) by the trace norm bound for the difference and contractivity of expectation.

### Finite algebraic data controlling one Fourier coefficient

We give details about the field changes needed here.
For each scalar \(P\) as above, \(u_{P^\sigma}=u_P\) whenever \(\sigma\) fixes \(\overline{\mathbb Q}\).
Take a countable algebraically closed field \(K\) containing all coefficients in a sequence of systems approximating \(P\) in rank and containing \(\overline{\mathbb Q}\).
The projection \(P^\sigma\) depends only on the action on \(K\).
Let \(T\) be a transcendence basis of \(K\) over \(\overline{\mathbb Q}\).
If empty there is nothing to prove.
Otherwise take uncountably many images of this field under automorphisms over \(\overline{\mathbb Q}\) whose bases are disjoint and jointly algebraically independent.
This is possible by extending transcendence bases in \(\mathbb C\), since the transcendence degree is uncountable.

Any two ordered pairs of such embeddings with independent bases are related by a common automorphism over \(\overline{\mathbb Q}\).
Indeed the two image fields multiply injectively from their tensor product over \(\overline{\mathbb Q}\).
The tensor product is a domain by [Rowen and Saltman, Lemma 1.1 and qualification, pp. 3–4](../audits/literature/JZ19/Yin_U001.md#external-foundations).
After inverting the nonzero polynomials in the two independent bases it is algebraic over the rational function field in their union, hence a field.
The multiplication map extends to this localization by independence, proving injectivity.
The prescribed isomorphism on the two fields therefore gives an isomorphism of their composita.
They are countable, so extending to transcendence bases and algebraic closures gives the common automorphism.

It follows from (4) that the conditional traces in this uncountable family have equal pairwise distances.
The space \(L^1(\mathbb T)\) is separable, so this distance is zero.
For an arbitrary \(\sigma\) fixing \(\overline{\mathbb Q}\), choose a third image with a basis independent over the compositum of \(K\) and \(\sigma K\).
Using the two independent pairs proves the assertion about \(\sigma\).

Consequently, for each \(\delta>0\) there is a number field \(K_0\) such that
\[
  \sigma|_{K_0}=\mathrm{id}
            \quad\Longrightarrow\quad
            \|u_{P^\sigma}-u_P\|_1<\delta .                         \tag{5}
\]
Choose one approximating projection \(P_0\) with \(d(P_0,P)<\delta/2\).
A finite transcendence basis \(t\) writes the finite list of coefficients in its system as rational expressions in \(t\) and one element \(\theta\) algebraic over \(\overline{\mathbb Q}(t)\), by separability.
Take \(K_0\) to contain the finitely many algebraic constants in these expressions and in the coefficients of the minimal polynomial of \(\theta\) over \(\overline{\mathbb Q}(t)\).
For \(\sigma\) as in (5), its restriction to \(\overline{\mathbb Q}\) extends to an automorphism \(\rho\) of \(\mathbb C\) fixing \(t,\theta\), by that minimal polynomial and extension of transcendence bases.
Thus \(P_0^\rho=P_0\).
The automorphism \(\sigma\rho^{-1}\) fixes \(\overline{\mathbb Q}\), so \(u_{P^\sigma}=u_{P^\rho}\).
Isometry and the two approximation errors give (5).

### An integral determinant bound on a coordinate image

Let \(J\) satisfy the integral determinant bound of [C451](Yin_C_A0451_v1.md#the-determinant-identity), write \(\mathcal L\) for its unnormalized logarithm with zero singular values omitted, and take a finite matrix \(A\) over \(\mathbb ZJ\).
Let \(L\) select some of its input coordinates and \(P_0\) project onto the closure of \(L\ker A\).
For \(v\in J\) of infinite order put \(W_l=(2-v-v^{-1})^l\) with \(l\) a positive integer.
This positive operator is injective by the Haar spectral measure of \(v\).
Then there is a finite constant \(C_A\) independent of \(l\) for which
\[
                        \mathcal L(P_0 W_l P_0)\ge -C_A.           \tag{6}
\]
Here and below \(v\) and its polynomials act diagonally on all selected coordinates.
No commutation with \(P_0\) is assumed.

Indeed write \(Y=A^*A,\ K=\pi_{\ker A},\ J_0=I-K\), and use the square integral matrix
\[
                   \begin{pmatrix}Y&L^*W_l L\\0&Y\end{pmatrix}.    \tag{7}
\]
Let \(K_0'\le K\) project onto \(\ker A\ominus(\ker A\cap\ker L)\).
In the domain of (7) retain the first copy of \(J_0\), then the second copies of \(K_0'\) and \(J_0\), in this order.
In the codomain retain the first copies of \(J_0,K_0'\), then the second copy of \(J_0\).
The omitted columns and rows are zero.
The resulting matrix after identifying corresponding subspaces is upper triangular, with diagonal \(Y|_{J_0}, K_0' L^*W_l L K_0'|_{K_0'}, Y|_{J_0}\).
These blocks are injective, the middle one by positivity and injectivity of \(W_l\) and injectivity of \(L\) on \(K_0'\).
Thus the corner is injective.
Its singular measure differs from the original one only by omitted zero mass.

By [bounded triangular factorization with inherited trace](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) the logarithm in (7) equals twice \(\mathcal L(Y)\) plus the logarithm of the middle block.
Zero-size blocks contribute zero.
The polar decomposition of \(LK_0'\) identifies \(K_0'\) with \(P_0\).
By [determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on this support the middle logarithm equals \(\mathcal L(P_0W_lP_0)\) plus twice the log determinant of the absolute value of this restriction of \(L\).
The latter correction is nonpositive since \(L\) is a contraction.
All these computations allow minus infinity, and the integral bound gives a nonnegative left side.
As \(Y\) is bounded and \(\mathcal L(Y)\ge0\), (6) follows with \(C_A=2\mathcal L(Y)\).

### Comparison near a commuting projection

Use \(v=(h,h^{-1})\) in \(G^2\), and write \(w(z)=2-z-z^{-1}\) on the circle.
For any scalar projection \(Q\in M_G\) commuting with \(h\) we have
\[
 \operatorname{tr}_{G^2}\big((Q\otimes Q)\log w(v)\big)
      =-2\sum_{j\ge1}\frac{|\tau_G(h^{-j}Q)|^2}{j}.                 \tag{8}
\]
This is the Fourier computation of [C451, (4)](Yin_C_A0451_v1.md#the-determinant-identity).
For the measure of \(v\) against \(Q\otimes Q\) one only needs domination by Haar probability measure and the tensor identity for its Fourier coefficients.
The measure has both properties, and \(\log w(z)=2\log|1-z|\) is Haar integrable.
In particular the formula uses no centrality of \(h\).

For \(s>0\) define the tail error
\[
             e(s)=\int_{\mathbb T}(-s-\log w(z))_+\,dz
                                     \ \longrightarrow\ 0 ,
\]
where \(dz\) denotes normalized Haar measure.
For projections \(P_1,Q_1\) of the same size \(b\) over \(M_{G^2}\), assume \(Q_1\) commutes with \(v I_b\).
Set \(\phi_l(t)=\max\{-sl,\log t\}\) on the nonnegative axis with value \(-sl\) at zero.
We have
\[
 \begin{split}
 \frac1l\mathcal L(P_1 W_l P_1)
    &\le \operatorname{tr}_{G^2}\big(Q_1\max\{-s,\log w(v)\}\big)\\
    &\qquad +(3s+2\log4)d(P_1,Q_1).
 \end{split}                                                       \tag{9}
\]
In fact the two positive compressions on the full space differ by rank at most \(2d(P_1,Q_1)\) by subtracting one factor at a time.
The traces of their spectral projections above any threshold differ by at most that rank.
Intersect the upper subspace for the first matrix with the kernel of the difference, at a dimension loss bounded by that rank.
Projection from this intersection onto the upper subspace for the second is injective, by the strict quadratic form bound, and the reverse comparison is identical.
Thus the traces of \(\phi_l\) on the two compressions differ by at most \(2l(s+\log4)d(P_1,Q_1)\), by integrating the upper spectral counts on \([e^{-sl},4^l]\) with weight \(dt/t\).
Each compression has kernel exactly off its projection.
Restoring the zero values there costs an additional difference of at most \(sl\,d(P_1,Q_1)\).
The truncation is an upper bound on the positive spectrum and the right compression commutes with \(v\).
This gives (9).

If \(Q_1\) projects onto an invertible scalar change of basis of the direct sum of \(Q_i\otimes Q_i\), \(1\le i\le b\), with each \(Q_i\) a scalar projection commuting with \(h\), then the first term on the right of (9) is at most
\[
                       b e(s)-2\sum_{i=1}^b|\tau_G(h^{-1}Q_i)|^2.   \tag{10}
\]
Indeed the projection onto the changed subspace commutes with \(v\).
The polar part of the change of basis on the original subspace commutes with \(v\) as well.
Hence the trace against a bounded function of \(v\) is unchanged.
Use (8) in each summand, with truncation cost at most \(e(s)\) by domination.
This comparison does not incur any norm cost from the change of basis.

### Applying the bound to a rank limit

Suppose now that \(P\in E_G\) is a scalar projection commuting with \(h\) and \(|\tau_G(h^{-1}P)|=2\delta>0\).
By (5) there is a number field \(K_0\) of degree \(d_0\) over \(\mathbb Q\) such that
\[
                    |\tau_G(h^{-1}P^\sigma)|\ge\delta
                      \quad\text{if }\sigma|_{K_0}=\mathrm{id}.     \tag{11}
\]
Here \(h^{-1}\) belongs to the subgroup algebra used for the conditional trace, so the pairing changes by at most the \(L^1\) distance.
Choose \(s\) with \(e(s)<\delta^2/(2d_0)\), and then \(\epsilon>0\) with \(2(3s+2\log4)\epsilon<\delta^2/(2d_0)\).
Take a projection \(P'\) over \(R_G\) with \(d(P',P)<\epsilon\).
Write it as the projection onto the closure of \(L\ker A\) for a finite system over a finitely generated coefficient field \(F\) containing \(K_0\), with \(L\) selecting a single coordinate.
If necessary adjoin an output variable to make the specified map a coordinate selection.

On \(G^2\) take the stacked system
\[
                    \binom{A\otimes I}{I\otimes A}
\]
with identity factors on the original inputs, and select the coordinate \(L\otimes L\).
The projection onto the resulting closed coordinate image is \(P'\otimes P'\).
Indeed the two coordinate kernels have commuting projections, and the joint kernel is the Hilbert tensor of the two kernels.
The selected image is dense in the stated tensor image by elementary tensors.
The same is true after each coefficient embedding, producing \((P')^\sigma\otimes(P')^\sigma\), using one common embedding in both positions.

Write \(F\) as a finite extension of degree \(b\) of \(\mathbb Q(t_1,\ldots,t_r)\) for a transcendence basis \(t\).
As in [the multiplication matrices of C451](Yin_C_A0451_v1.md#an-alternative-proof-by-finite-field-extensions), replace the scalar coefficients of the stacked system by multiplication matrices in a basis of \(F\).
Replace the variables by the \(r\) extra central group generators and clear common denominators to get one integral matrix \(\widetilde A\) over
\[
                             J=G^2\times\mathbb Z^r.
\]
Use the \(b\) selected coordinates over the original selected position.
In the Fourier representation of the extra abelian factor almost every tuple \(z\) is algebraically independent, by the countably many polynomial tests and the nullity of nonzero Laurent polynomial zero sets.
The denominators are then nonzero.
Use the empty tuple for \(r=0\).
The projection onto the closed coordinate image has fibers the corresponding projections for the evaluated systems.
Indeed kernel projections are decreasing limits of resolvents of Gram matrices, and for the selected image take the support of the compression of the kernel projection to the output coordinates.

At each such tuple, the multiplication representation is simultaneously diagonalizable by an invertible scalar matrix into the \(b\) embeddings of \(F\) sending \(t\) to \(z\), by separability.
All these embeddings extend to automorphisms of \(\mathbb C\), by extending transcendence bases.
Exactly \(b/d_0\) fix \(K_0\), by the degrees in \(F/K_0(t)/\mathbb Q(t)\), since \(z\) is also independent over \(K_0\).
Use one extension \(\sigma\) per embedding.
The selected fiber projection \(P_1\) is onto an invertible scalar change of the direct sum of the spaces for \((P')^\sigma\otimes(P')^\sigma\).
This follows because the same change acts at each input position and commutes with coordinate selection.
Let \(Q_1\) project onto the same change of the direct sum for \(P^\sigma\otimes P^\sigma\).

By isometry in (3),
\[
                             d(P_1,Q_1)\le 2b\epsilon .
\]
Indeed the rank difference between tensor squares is at most twice the original rank difference, by the product trace and the two-term expansion.
The invertible change preserves dimensions and intersection dimensions, hence preserves subspace distance.
Apply (9)–(11) to these two projections.
The bound at each such fiber, independent of all choices, is
\[
 \frac1l\mathcal L(P_1 W_l P_1)
    \le b\big(e(s)-2\delta^2/d_0+2(3s+2\log4)\epsilon\big)
    \le -b\delta^2/d_0 .
\]
Only the original fiber projection \(P_1\) needs to be measurable.
We use no measurable choice of the extensions of the embeddings or the comparison spaces.
The logarithmic integral on \(J\) is obtained by integration over the fibers, by bounded positive parts and monotone convergence of the truncated negative parts.
But \(J\) is sofic and satisfies the integral determinant bound by [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
Estimate (6) for the fixed integral matrix \(\widetilde A\) contradicts the preceding bound as \(l\to\infty\).

This proves vanishing at \(h^{-1}\).
Replacing \(h\) by any nonzero power proves (1) in scalar size.

### Matrix projections and abelian subgroups

For \(n>1\) take the finite Heisenberg group \(F_n\) of upper unitriangular three by three matrices over \(\mathbb Z/n\mathbb Z\).
Write \(x,y,z\) for the elementary matrices with the added entry one at \(12,23,13\), respectively.
Then \(xyx^{-1}=zy\), \(z\) is central, and the three generators have order \(n\).
For a primitive \(n\)-th root \(\zeta\) put
\[
           p=\frac1{n^2}\sum_{a,c=0}^{n-1}\zeta^{-c} y^a z^c,
           \qquad e_{ij}=x^i p x^{-j}\quad(0\le i,j<n).
\]
The commuting averages in \(p\) give an orthogonal projection with \(yp=p,\ zp=\zeta p\).
The projections \(x^i p x^{-i}\) are pairwise orthogonal since the eigenvalues of \(y\) on their ranges are \(\zeta^{-i}\).
Thus the \(e_{ij}\) are matrix units with diagonal trace \(1/n^2\) by the distinct coordinates in the displayed sum.
Place a matrix over \(E_G\) in the corresponding corner over \(G\times F_n\) by these matrix units.
The map takes group-algebra matrices into the product group algebra and respects relative inverses by the four relative inverse identities, using the zero extension off the corner.
It scales the unnormalized rank by \(1/n^2\) by the same trace formula on supports.
It therefore maps projections over \(E_G\) to projections over \(E_{G\times F_n}\).
This product is sofic and the image of the given projection commutes with \((h,1)\).
The coefficient at \((h^{-k},1)\) of the image is \(n^{-2}\operatorname{tr}_G(h^kP)\), proving (1).
The assertion about spectral measures follows by uniqueness from all Fourier coefficients.

For torsion-free abelian \(H\), any projection in \(E_G\cap U_H\) is a bounded projection supported on \(H\) and commutes with every member of \(H\).
All its nonidentity Fourier coefficients vanish by (1), so it is zero or the identity.
The intersection is commutative and closed under relative inversion by [C417](Yin_C_A0417_v1.md#operations-and-limits).
Hence every nonzero element has full support and its inverse belongs to the intersection.
This proves (2).
It contains the fraction field since the group ring of a torsion-free abelian group is a domain by restricting finite supports to free abelian groups of finite rank.
In any inclusion of \(G\) in a sofic overgroup the same element belongs to the analogous intersection for every larger torsion-free abelian subgroup containing \(H\), by the rank-preserving inclusions.
This preserves all actual polynomial identities, including ones over the original fraction field.

Suppose \(H=\langle h\rangle\) and \(x^r=h\) for \(x\) in the intersection, \(r>1\).
Over \(G\times\langle u\rangle\), where \(u\) generates a fresh infinite cyclic group, use an HNN extension identifying \(h\) with \(u^r\) by \(s^{-1}hs=u^r\).
This is again sofic by the same cyclic HNN theorem.
Put \(t=sus^{-1}\), so \(t^r=h\), and \(t\notin G\) since \(u\notin\langle u^r\rangle\) and the displayed word has no pinch.
In the field (2) for the enlarged cyclic subgroup \(\langle t\rangle\), \(x/t\) must be a scalar \(r\)-th root of unity by factorization over \(\mathbb C\).
This would put the group element \(t\) in \(U_H\), impossible since a bounded element of \(U_H\) lies in \(M_H\) and \(t\notin H\).

### Scope and provenance

This investigation for Yin on 13 December 2026 UTC extends the idea of the central determinant identity in [C451](Yin_C_A0451_v1.md#the-determinant-identity).
The coordinate image in (6) and a rank estimate uniform after division by \(l\) in (9) allow the limiting projection to commute with \(h\) while its approximants need not do so.
The isometry (4) retains enough control over the field changes for the determinant estimate on the integral system.
No assertion is made for arbitrary projections of the full group von Neumann algebra.
For instance a spectral projection of the cyclic generator on a semicircle commutes with that generator and has nonzero first coefficient.

For the [graph method in A0001 and A0003](Yin_C_A0417_v1.md#conclusions), (2) rules out characteristic functions of nontrivial spectral subsets in this intersection.
There is still a difference between the field property and equality with the subgroup rank closure.
Also the conclusion about roots need not apply to a solution \(x^r=h\) outside \(U_{\langle h\rangle}\), as in the [finite-extension problem](Yin_C_A0036_v2.md#statement).

## Assessment history

### Decision haar-on-commuting-projections

| Field | Value |
| --- | --- |
| date | 2026-12-13T07:23 |
| status | open |
| reason | The argument on the full rank closure, conditional traces after field changes, uniform compression estimates and the consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All commuting projection coefficients, arbitrary sofic groups, Haar distribution, the field assertion and the cyclic root obstruction. |
| argument | [Argument](#argument) | Whole proof including (3)–(11), coefficient changes by systems, cyclic doubling, the isometry, field extensions, compression and uniform estimates, matrix units and the two HNN applications. |
| dependency | [Rank closure](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, approximation of projections, projection lattice and rank distance. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and relative inverses on passage to overgroups. |
| dependency | [Coordinate systems](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Realizing projections over a regular closure as images of homogeneous systems. |
| dependency | [Rank approximation by moments](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) | Lower semicontinuity on a norm ball. |
| dependency | [Sofic coefficient invariance](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.7 at journal p. 471 and ranks on finite systems, as in C7 v10. |
| dependency | [Cyclic HNN extension](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the indicated infinite cyclic subgroups. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Both pinches and the copy of the cyclic amalgam. |
| dependency | [Two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and its maximum over edge projections in the cyclic amalgam. |
| dependency | [Tensoring fields](../audits/literature/JZ19/Yin_U001.md#external-foundations) | Rowen and Saltman, Lemma 1.1 over the algebraic numbers, for the pair of independent bases. |
| dependency | [Triangular determinant](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Restriction to supports of (7) and the logarithmic formula with inherited trace. |
| dependency | [Multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | The polar decomposition of the selected coordinate map in its support corner. |
| dependency | [Integral bound and Fourier identity](Yin_C_A0451_v1.md#argument) | The Fourier calculation of (4), field restriction by multiplication matrices and the integral determinant estimate on direct products of sofic groups. |

### Decision reviewed-haar-on-commuting-projections

| Field | Value |
| --- | --- |
| date | 2026-12-13T07:39 |
| status | proved |
| reason | The independent review verifies the subspace isometries, control of embeddings by a single number field, uniform compression estimates and the conclusions for scalar and matrix projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All commuting projection coefficients, arbitrary sofic groups, Haar distribution, the field assertion and the cyclic root obstruction. |
| argument | [Argument](#argument) | Whole proof including (3)–(11), coefficient changes by systems, cyclic doubling, the isometry, field extensions, compression and uniform estimates, matrix units and the two HNN applications. |
| dependency | [Rank closure](Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, approximation of projections, projection lattice and rank distance. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and relative inverses on passage to overgroups. |
| dependency | [Coordinate systems](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Realizing projections over a regular closure as images of homogeneous systems. |
| dependency | [Rank approximation by moments](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) | Lower semicontinuity on a norm ball. |
| dependency | [Sofic coefficient invariance](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.7 at journal p. 471 and ranks on finite systems, as in C7 v10. |
| dependency | [Cyclic HNN extension](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the indicated infinite cyclic subgroups. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Both pinches and the copy of the cyclic amalgam. |
| dependency | [Two-row formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and its maximum over edge projections in the cyclic amalgam. |
| dependency | [Tensoring fields](../audits/literature/JZ19/Yin_U001.md#external-foundations) | Rowen and Saltman, Lemma 1.1 over the algebraic numbers, for the pair of independent bases. |
| dependency | [Triangular determinant](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Restriction to supports of (7) and the logarithmic formula with inherited trace. |
| dependency | [Multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | The polar decomposition of the selected coordinate map in its support corner. |
| dependency | [Integral bound and Fourier identity](Yin_C_A0451_v1.md#argument) | The Fourier calculation of (4), field restriction by multiplication matrices and the integral determinant estimate on direct products of sofic groups. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0394_v1.md#haar-measure-on-commuting-projections) | The entire proof and all inputs, including the comparison of projections under nonunitary changes of basis and the limits in rank. |

## Current assessment

[Selected decision](#decision-reviewed-haar-on-commuting-projections)
