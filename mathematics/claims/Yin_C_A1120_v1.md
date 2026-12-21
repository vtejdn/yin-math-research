---
author: Yin
---

# Optimal projections for a unitary twist descend to the division ring

The [optimal projections of C1106](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) a priori lie in a von Neumann algebra.
For a finite dimensional unitary twist of a group division ring, both extreme projections at every price lie in the division ring whenever the original space of columns is defined over it.
In particular a single nonzero column cannot decrease rank under any row projection.
This excludes zero products of linear forms in every dimension.

I developed this argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
The argument uses many copies of one space of columns, putting each copy in its own tensor position.
If a projection violates the rank inequality, scaling makes the sum of the projected range projections small outside a spectral tail of arbitrarily high polynomial decay.
Scalar matrix substitutions then give relations over the division ring whose images under that projection are too small for the tensor dimension bound.

## Statement

Let \(Q\) be a discrete group with \(M=\mathcal N(Q)\), and suppose the division closure \(D\) of \(\mathbb C Q\) in \(L^0(M)\) is a division ring.
Let \(V\) be a unitary representation of dimension \(r\ge1\).
Use the [normal twist of C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) given on the group by \(\Phi(g)=\rho_V(g)\otimes g\), also applied entrywise to matrices.
Let \(\mathrm t\) be the group trace summed on matrix diagonals, and \(\operatorname{rk}\) the trace of the range projection.

Let \(H\) be a projection in \(M_a(D)\) and \(X\le\Phi(H)\) a projection over \(D\).
For projections \(p\le H\) in \(M_a(M)\) set
\[
           u(p)=\operatorname{rk}(\Phi(p)X),\qquad
           b(t)=\max_{p\le H}\{t\,\mathrm t(p)-u(p)\}
                       \qquad(t\in\mathbb R).
\]
Then the smallest and largest maximizing projections at each \(t\) are over \(D\).
In particular the maximum is unchanged if restricted to projections over \(D\).
The same holds in the finite iterated tracial ultrapowers of C1106 with the same original data.

For \(a=1,\ H=1\) this gives
\[
                       \operatorname{rk}(\Phi(p)X)\ge
                                   \mathrm t(X)\,\mathrm t(p).       \tag{1}
\]
In particular for a nonzero column \(F\in D^r\) one has \(c_F=1,\ \delta_F=0\) in [C1102](Yin_C_A1102_v1.md#statement).
In \(S_D(V)\), with variables in \(V\), coefficients on the right and relation \(gv=\rho_V(g)(v)g\), two nonzero linear forms always have nonzero product.
For any nonzero linear form the right dimension of its quadratic right annihilators is zero for \(r\le5\) and at most one for \(r=6\).
The left statements hold with left dimensions.
These conclusions require no soficity.
They leave arbitrary-degree products open in the general five-variable case.

We also prove the [matrix substitution formula](#matrix-substitutions) below for a finite list of maps over any finite tracial von Neumann algebra.

## Argument

We use right modules of affiliated columns, identifying a projection with its image.
The [module operations of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) compute images and kernels with relative inverses.
Write \(\operatorname{lp}\) for the range projection.
By [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column), the twists preserve the division ring in matrix coordinates, preserve operations on subspaces and multiply dimensions by the representation dimension.
All subspaces over \(D\) have projections over \(D\) and their dimensions are unchanged on passing to affiliated columns, by [C1109](Yin_C_A1109_v1.md#cuts-of-a-space-of-columns).
These remarks apply also in matrix corners.

### Matrix substitutions

Let \(B_1,\ldots,B_s\) be affiliated matrices acting from the image \(E\) of one projection to the image \(G\) of another, over a von Neumann algebra with a faithful normal finite trace.
Use summed traces for all dimensions, including the matrices of size \(l\) below.
Put \(BW=\sum_i B_i W\) for the sum of the images of a subspace \(W\le E\).
We claim
\[
    \inf_{l\ge1,\ C_i\in M_l(\mathbb C)}
          \frac1l\dim\ker\left(\sum_i C_i\otimes B_i:E^l\rightarrow G^l\right)
                  =\sup_{W\le E}\{\dim W-\dim BW\}=:d.                \tag{2}
\]
Here the scalar matrices act on the \(l\) copies.
Compare the scalar full rank criterion in [GGOW20, Theorem 1.4](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) and the [second Wong sequence of IKQS13, Definition 4](../literature/pdf/IKQS13--arxiv-v2.pdf#page=6), also used for two coefficients in [C993](Yin_C_A0993_v1.md#the-increasing-sequence).
We give the argument in the present trace and approximation setting.

Restricting to \(W^l\) gives the lower bound.
For the reverse, let \(A:E^l\rightarrow G^l\) be a substitution with rank divided by \(l\) within \(\epsilon>0\) of the supremum of these normalized ranks.
Write \(P\) for its kernel, \(Q_0\) for its cokernel projection in \(G^l\), \(A^\dagger\) for its relative inverse, and \(L_i=I_l\otimes B_i\).
For every word of length \(j\ge1\),
\[
   \operatorname{rk}\big(Q_0L_{i_j}A^\dagger L_{i_{j-1}}\cdots
                           A^\dagger L_{i_1}P\big)
                        \le (j+1)l\epsilon .                         \tag{3}
\]
Use \(j+1\) copies of \(A\) down the diagonal and \(L_{i_1},\ldots,L_{i_j}\) immediately below, with zero elsewhere.
This too is a substitution.
Split each input into the complement of \(P\) and \(P\), and each output into the image of \(A\) and \(Q_0\).
The block from all complements into all images is invertible lower triangular.
After eliminating it, the block from the first \(P\) to the last \(Q_0\) is the displayed product up to sign, by successive substitution with \(A^\dagger\).
Thus the new rank is at least \((j+1)\operatorname{rk}A\) plus the left hand side of (3).
The supremum bound proves (3).

For every \(U\le E^l\) one has
\[
                         \dim\sum_i L_i U\ge\dim U-ld .
\]
Indeed filter \(U\) by setting the first coordinates successively equal to zero.
Its dimensions on the successive quotients are the dimensions of the corresponding coordinate images \(W_j\) with all earlier coordinates zero.
The analogous images for \(\sum_i L_i U\) contain \(BW_j\), giving the bound by summation.

Set \(U_0=P\), \(R_j=\sum_i L_i U_j\) and \(U_{j+1}=P+A^\dagger R_j\).
The sum defining \(U_{j+1}\) is direct, and the image \(A^\dagger R_j\) has dimension \(\dim R_j-\dim(R_j\wedge Q_0)\).
The latter loss is at most \(\dim Q_0 R_j\), bounded by \(C_{s,j}l\epsilon\) by expanding the recursion into words of lengths \(1,\ldots,j+1\) and using (3).
Consequently
\[
      \dim U_{j+1}\ge\dim U_j+\dim P-ld-C_{s,j}l\epsilon .
\]
For any fixed \(J\ge1\), sum \(J\) times and use \(\dim U_J\le l\dim E\).
Letting \(\epsilon\downarrow0\) bounds the infimum in (2) by \(d+\dim E/J\).
Let \(J\rightarrow\infty\) to obtain the formula.

We need the following case.
For subspaces \(Z_1,\ldots,Z_k\) of a common space \(G_0\), take input \(\bigoplus_i Z_i\), output \(G_0^m\) and all the maps which copy input coordinate \(i\) into output coordinate \(j\) and vanish elsewhere.
For an input subspace \(W\) put \(L\le G_0\) equal to the sum of its coordinate images.
Then \(BW=L^m\) and
\[
       \dim W-\dim BW\le
          \sum_i\dim(Z_i\wedge L)-m\dim L
              \le \mathrm t\left(L\left(\sum_i Z_i-m I\right)\right).
                                                                    \tag{4}
\]
The last step uses \(L Z_i L\ge Z_i\wedge L\).
Here and in this application \(\mathrm t\) can be any common normalization of the finite trace.
In particular a uniform upper bound for the right side is an upper bound on the infimum in (2), where a substitution is a block matrix of scalar \(l\)-by-\(l\) maps mixing the coordinates.

### A polynomial lower bound for tensor powers

Let \(0\ne p\le H\), with \(H\) now the smallest projection over \(D\) containing \(p\).
Such a projection exists by intersections and integrality of dimensions over \(D\).
There is a constant \(\lambda_0>0\) such that
\[
                \operatorname{rk}(p v)\ge\lambda_0
                          \quad(0\ne v\in H D^a).
\]
No such \(v\) is killed since its line could be removed from \(H\).
If a sequence of these ranks tended to zero, the right \(D\)-spans of the tails would stabilize at a nonzero space.
Each tail contains a basis of that space with at most \(a\) members.
Subadditivity would force the rank on the space to vanish.

Put \(U=V^{\otimes k}\), \(M_k=\binom{k+r^2-1}{r^2-1}\) and \(\lambda=\lambda_0/a\).
For every subspace \(W\) over \(D\) inside any finite number of copies of \(\Phi_U(H)\) we have, with the corresponding diagonal copies,
\[
              \operatorname{rk}\big(\Phi_U(p) W\big)
                           \ge\lambda M_k^{-2}\dim W.                \tag{5}
\]
Indeed \(U\) is an orthogonal direct sum of invariant spaces of dimensions at most \(M_k\).
As in [C1116](Yin_C_A1116_v1.md#left-and-right-dimensions), the orbit span of each scalar tensor basis vector has at most that dimension by counting degree \(k\) monomials in \(r^2\) entries.
Add these spans successively, taking the orthogonal increments by unitarity.

For one summand \(U_0\) of dimension \(b\le M_k\), a nonzero \(D\)-column \(x\) in \(\Phi_{U_0}(H)\) satisfies
\[
                  b\operatorname{rk}(\Phi_{U_0}(p)x)\ge\lambda_0 .
\]
Twist by \(U_0^*\) and contract the representation positions by the equivariant evaluation.
The result on \(x\) is a row of columns over \(D\) in \(H\), at least one of which is nonzero.
Indeed these are the left coordinates in the scalar basis of \(U_0\otimes_{\mathbb C}D\), by the [two bases in C1116](Yin_C_A1116_v1.md#left-and-right-dimensions).
The same operation on \(\Phi_{U_0}(p)x\) gives \(p\) times that row, by intertwining.
Its rank is at least \(\lambda_0\), proving the estimate.
Each nonzero subspace of this summand has dimension at most \(ab\), so the column estimate gives the factor \(\lambda_0/(aM_k^2)=\lambda M_k^{-2}\).
Filter by successive summands and copies as in the coordinate argument for (2).
The images on the successive coordinates contain the projected images of the corresponding input spaces since the action is block diagonal.
This proves (5), uniformly in the number of copies.

### Concentration in different tensor positions

For a bounded matrix \(Z\) on the \(a\) outer coordinates and \(V\), write \(T\) for the trace adjoint of the entrywise twist and put \(z=T(Z)/r\).
Write \(\mathrm t_k=r^{-k}\mathrm t\) on the outer coordinates with the added space \(U=V^{\otimes k}\).
For each \(1\le i\le k\) append the twist by \(V^{\otimes(k-1)}\) to \(Z\) and permute the original \(V\) position to \(i\).
Denote the result by \(Z_i\).
For \(0\le Z\le1\) and any fixed integer \(s\ge1\),
\[
            \mathrm t_k\left(\left(\frac1k\sum_i Z_i
                      -\Phi_U(z)\right)^{2s}\right)\le C_{a,s}k^{-s}.
                                                                    \tag{6}
\]
The bound is uniform over these \(Z\).

Indeed \(Z-\Phi(z)\) is centered for \(T\).
At group coefficient \(g\), each of its \(r\)-by-\(r\) outer blocks \(B_g\) satisfies \(\operatorname{Tr}(B_g\rho_V(g)^*)=0\) by the [Fourier formula of C1102](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions).
In the expansion of the trace in (6), a word with an index appearing only once contributes zero.
For finite Fourier sums take the group terms in order, whose product must be the identity for a trace contribution.
At the singleton position all but the one matrix \(B_g\) are the representation matrices of the other group terms.
By cyclicity their product after \(B_g\) is \(\rho_V(g^{-1})\), proving vanishing on each outer coordinate path.
The assertion extends by separate continuity in the trace Hilbert norm in each factor when all others are fixed and bounded.
Finite Fourier sums are dense in that norm and one may center them by subtracting \(\Phi(T(\cdot)/r)\), which preserves finite sums and is continuous in this norm.
There are at most \(C_s k^s\) remaining words, each bounded in absolute trace by \(a\), since the centered factors have norm at most one.
Division by \(k^{2s}\) gives (6).

### Transfer of a lower rank inequality

Return to arbitrary \(H\) over \(D\) as in the statement.
Suppose for some \(t\) that
\[
                u(e)\ge t\,\mathrm t(e)
                        \quad\text{for all }e\le H\text{ over }D.   \tag{7}
\]
We show this for all projections \(e\le H\) over \(M\).
Otherwise there is \(0<c<t\) with a strict violation still at price \(c\).
By [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) choose \(p\le H\) maximizing \(c\,\mathrm t(p)-u(p)\).
It is nonzero.
For the use of C1106 on any nonzero corner, divide the trace on both algebras by the trace of the source corner identity.
The scaling factor of the twist stays \(r\).

Write \(H_0\le H\) for the smallest projection over \(D\) containing \(p\), \(h=\mathrm t(H_0)\) and
\[
          Y=\operatorname{lp}(\Phi(H_0)X),\qquad
          Z^0=\operatorname{lp}(\Phi(p)X).
\]
Then \(Y\) is over \(D\), \(\mathrm t(Y)\ge th\) by (7), and \(Z^0=\operatorname{lp}(\Phi(p)Y)\).
For all \(e\le p\),
\[
             \mathrm t(Z^0\wedge\Phi(e))
                     =u(p)-u(p-e)\le c\,\mathrm t(e).
\]
Indeed projection off \(\Phi(e)\) within \(\Phi(p)\) gives the equality and maximality gives the inequality.
Thus the upper end of the optimal law for \(Z^0\) over the corner \(p\) is at most \(c\), by the [intersection formula of C1109](Yin_C_A1109_v1.md#cuts-of-a-space-of-columns).
By [C1106 (2)](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) applied to \(x\mapsto(x-c)_+\), for any \(\epsilon>0\) we can take a bounded invertible \(b\) in that corner with
\[
          Z=\operatorname{lp}(\Phi(b) Z^0),\qquad
          z=T(Z)/r,\qquad
                      \mathrm t((z-c/r)_+)<\epsilon .               \tag{8}
\]
The trace adjoint in the corner is the restriction of \(T\) since it takes \(\Phi(p)\)-supported matrices to \(p\)-supported matrices by the trace pairing.

Choose \(\eta>0\) and integers \(m=m(k)\) for all sufficiently large \(k\) with
\[
                       c/r+2\eta<m/k<t/r-\eta .
\]
Fix an integer \(s>2(r^2-1)\) and take (8) with \(\epsilon=k^{-s}\) separately at each \(k\).
Put \(D_k=k^{-1}\sum_i Z_i-\Phi_U(z)\).
For every projection \(L\) in this matrix space,
\[
     \mathrm t_k\left(L\left(\sum_i Z_i-m I\right)\right)
                             \le C_{a,s,\eta} k^{1-s}.              \tag{9}
\]
Indeed \(\mathrm t_k(L\Phi_U(z))\le(c/r)\mathrm t_k(L)+k^{-s}\) by (8).
By (6) the integral of \((D_k-\eta)_+\) is at most \(C_{a,s}k^{-s}\eta^{1-2s}\), since \((x-\eta)_+\le \eta^{1-2s}x^{2s}\).
Adding the bounds proves (9).

Apply (2) and (4) with the trace \(\mathrm t_k\).
There is a size \(l\) and an \(m\)-by-\(k\) block matrix \(C\) with scalar \(l\)-by-\(l\) entries whose kernel on \(\bigoplus_i Z_i^l\) has dimension at most
\[
                       l(C_{a,s,\eta}+1)k^{1-s}.                    \tag{10}
\]
The same \(C\) acts on \(\bigoplus_i Y_i^l\), where \(Y_i\) is the copy of \(Y\) at position \(i\).
Each \(Y_i\) is over \(D\), has \(\mathrm t_k(Y_i)=\mathrm t(Y)/r\) and lies in \(\Phi_U(H_0)\).
The kernel \(W\) on this second domain is over \(D\) and has dimension for \(\mathrm t_k\) at least
\[
                  l(k\,\mathrm t(Y)/r-mh)\ \ge\ l k\eta h ,
\]
since every output coordinate is in \(\Phi_U(H_0)\).

The diagonal application of \(\Phi_U(b)\), with \(b=pbp\), sends \(W\) into the kernel in (10).
Indeed its range on \(Y_i\) is \(Z_i\), since the appended twist is normal, commutes with the position permutations on a full twist, and preserves range projections.
It commutes with the mixing by the scalar blocks.
Its rank on \(W\) equals that of \(\Phi_U(p)\) by invertibility on the corner.
By (5) with \(H_0\) in place of \(H\), this rank is at least
\[
                           \lambda M_k^{-2}l k\eta h .
\]
The normalization by \(r^{-k}\) applies equally to both sides of (5).
This contradicts (10) for large \(k\), since \(M_k=O_r(k^{r^2-1})\).
The contradiction proves the transfer of (7).

### Both extreme projections

For a fixed price \(t\), let \(e\le H\) maximize \(f(p)=t\,\mathrm t(p)-u(p)\) over projections over \(D\).
Such a projection exists since both dimensions take only finitely many integer values there.
For \(q\le H-e\) one has
\[
        u(e+q)-u(e)=\operatorname{rk}(\Phi(q)(X\wedge\Phi(H-e))).
\]
This follows by first projecting the image onto \(\Phi(e)\) and then taking the remaining image on its kernel in \(X\).
Thus the inequality \(f(e+q)\le f(e)\) transfers to all such \(q\) by (7).
For \(q\le e\), the difference \(u(e)-u(e-q)\) is the dimension of \(\operatorname{lp}(\Phi(e)X)\wedge\Phi(q)\).
Subtracting this from \(r\,\mathrm t(q)\) gives the rank of \(\Phi(q)\) on the complement of \(\operatorname{lp}(\Phi(e)X)\) in \(\Phi(e)\).
Hence \(f(e-q)\le f(e)\) transfers as well, now by (7) for this complement at price \(r-t\).

The function \(f\) is supermodular, by the intersection formula \(u(p)=\mathrm t(X)-\mathrm t(X\wedge\Phi(H-p))\) and the dimension formula for joins and meets.
Consequently \(f(p)+f(e)\le f(p\wedge e)+f(p\vee e)\le2f(e)\) for every \(p\le H\).
This gives equality of the maxima.
The maximum as a function of \(t\) is the upper envelope of finitely many lines from the division ring.
Away from their crossings the rank of a maximizing projection is unique, since any other maximizing line must be tangent there.
The smallest and largest maximizers of C1106 therefore agree and are over \(D\).
At any price the left and right limits of these unique cuts are the smallest and largest cuts, respectively, by the spectral formula of C1106.
Those projections are constant on the adjacent intervals by monotonicity and equality of their traces.
This proves the claim at crossings as well.
The ultrapower assertion follows from [C1106](Yin_C_A1106_v1.md#passing-to-a-larger-algebra).

### Products of forms

In the scalar source corner the only projections over \(D\) are zero and one.
Taking \(t=\mathrm t(X)\) in (7) gives (1).
For the projection of a nonzero column this yields the claimed \(c_F,\delta_F\), since \(p=1\) has rank one.
If \(r\ge2\), the [necessary exchange inequality of C1102 (1)](Yin_C_A1102_v1.md#statement) for a pair of nonzero linear forms now fails.
For \(r=1\) multiplication is injective by the one-dimensional twist.

For the quadratic conclusion take \(r=5,6\), the smaller cases following from [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables).
Use the spaces \(B_j=S_j\ominus F S_{j-1}\) from [C1109](Yin_C_A1109_v1.md#successive-symmetric-spaces), with their symmetric tensor metrics, and put \(b_j=\mathrm t(B_j)\).
We have \(b_1=r-1,\ b_2=r(r-1)/2\) by injectivity on linear forms.
For \(U_1\le B_1\), the intersection \(B_2\wedge\Phi(U_1)\) is the symmetric extension \(Y(U_1)\) of C1109.
For \(U_1\) over \(D\) of dimension \(j>0\), (1) makes its optimal law over the scalar corner constant at \(j\).
Thus by [C1109 (6)](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block)
\[
      \mathrm t(Y(U_1))\le j f_0(j),\qquad
                            f_0(x)=\frac{rx-1}{x+r-2}.
\]
For \(j\le r-2\), \(f_0(j)\le f_0(r-2)<r/2\), and for \(j=r-1\) the intersection has dimension \(b_2\).
Hence \(\mathrm t(B_2\wedge\Phi(U_1))\le (r/2)\mathrm t(U_1)\) for all \(D\)-projections in \(B_1\).
By taking complements in \(B_1\) this is (7) for \(B_2\) at price \(r/2\), since \(b_2=(r/2)b_1\).
It transfers to all projections, so the optimal law of \(B_2\) over \(B_1\) is constant at \(r/2\).
The same exchange bound gives \(b_3\le b_2 f_0(r/2)\).
The quadratic kernel consequently has dimension at most
\[
                 b_2 f_0(r/2)-\binom{r+1}{3}
                        =\frac{r(r-1)(r-2)}{6(3r-4)} .
\]
This is below one for \(r=5\) and below two for \(r=6\).
Reversal to the conjugate representation as in C1102 gives the left versions.

### Sources and limits

The search on 21 December 2026 UTC concerned shrunk subspaces, matrix blow-ups and Wong sequences over finite von Neumann algebras, and projection ranks under unitary group twists.
The inspected search results for matrix substitutions concerned primarily scalar coefficients.
The [existing scalar source check](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) and the [recursion used in C993](Yin_C_A0993_v1.md#the-increasing-sequence) suffice for comparison.
The approximation formula (2), the concentration estimate and their use in transferring optimal projections are proved here.
We use neither a bound on the substitution size nor an assertion of attainment in (2).

## Current assessment

[Selected decision](#decision-reviewed-twist-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:00 |
| status | open |
| reason | The substitution argument, tensor estimates, rank comparison, extremizers and product consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both extreme maximizing projections, the scalar inequality, linear and quadratic products, and the matrix substitution formula (2). |
| argument | [Argument](#argument) | Formula (2), inequalities (3)–(10), transfer, the two extremes and products. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Images, kernels, sums and relative inverses on affiliated columns. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, trace adjoints, tensor products, reversal and the obstruction for two linear forms. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Spectral cuts, convex rescaling infima on corners and passage to ultrapowers. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Division ring projections, the intersection description of the upper end of the law, symmetric extensions and the exchange bound. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Tensor orbit bound, scalar bases on both sides, and the domain property through four variables. |
| support | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Scalar comparison for the substitution formula. |
| support | [C993](Yin_C_A0993_v1.md#the-increasing-sequence) | Second Wong sequence and its scalar attribution to IKQS13. |

### Decision reviewed-twist-descent

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:10 |
| status | proved |
| reason | The scalar substitutions and tensor estimates transfer every lower rank inequality on a division ring corner. Taking the two complements gives the optimal projections and the exchange estimates give the product bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both extreme maximizing projections, the scalar inequality, linear and quadratic products, and the matrix substitution formula (2). |
| argument | [Argument](#argument) | Formula (2), inequalities (3)–(10), transfer, the two extremes and products. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Images, kernels, sums and relative inverses on affiliated columns. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, trace adjoints, tensor products, reversal and the obstruction for two linear forms. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Spectral cuts, convex rescaling infima on corners and passage to ultrapowers. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Division ring projections, the intersection description of the upper end of the law, symmetric extensions and the exchange bound. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Tensor orbit bound, scalar bases on both sides, and the domain property through four variables. |
| support | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Scalar comparison for the substitution formula. |
| support | [C993](Yin_C_A0993_v1.md#the-increasing-sequence) | Second Wong sequence and its scalar attribution to IKQS13. |
| review | [R1074](../audits/reviews/Yin_R_A1074_v1.md#finding) | All prices, matrix corners, matrix substitutions, finite iterated ultrapowers and the two product bounds. |
