---
author: Yin
---

# An entropy bound on heights from a free letter and its extension to every scalar metric

On 15 December 2026 UTC a delegated researcher for Yin used a scalar metric to study the height of [C676](Yin_C_A0676_v1.md#statement) for [A0007](../tasks/Yin_T_A0007_v4.md#contract).
The researcher obtained the diagonal and flag estimates, the minimum argument for stable lattices and a test in dimension two using an integral alternating form.
I proposed exchanging two coordinate indices after making copies of the given space with the inverse metric on the new index.
The researcher worked out the general argument.
Here I also isolate the hypothesis on the original group that can replace the use of a free letter in the metric estimates.
In particular the test involves no heights on a direct power.

## Statement

Let \(\Gamma\) be any discrete group.
Use left convolution, canonical trace \(\tau\), its sum \(\operatorname{tr}\) on matrix diagonals, and the [omitted-zero logarithmic determinant](../tasks/Yin_T_A0007_v4.md#upgraded-question) \(\mathcal P\).
Write \(D(\Gamma)\) for its nonnegativity on every integral square group matrix.
Let \(h\) be a height over \(\Gamma\) as in [C676, condition 2](Yin_C_A0676_v1.md#statement).
In particular its domain consists of subspaces with projection over the actual \(*\)-regular closure of \(\mathbb Q\Gamma\) in the affiliated algebra, with all finite numbers of coordinates allowed.
These projections are real under coefficient conjugation by construction.
We use \(P\) for such a projection or its range and \(d(P)=\operatorname{tr}P\).
Take closed images and sums.
The height is nonnegative, additive on coordinate direct sums, unchanged by coordinate permutations and orthogonal complements and zero on zero and full subspaces.
For every rectangular integral group matrix \(T\) on the ambient space it satisfies
\[
      h(\ker(T|_P))+h(TP)-h(P)\le\mathcal P(TP).                      \tag{1}
\]
Here the term \(h(TP)\) uses the closed image, and the logarithm uses the operator.
An ordinary subspace of scalar coordinates is amplified by the identity on the group Hilbert space.

For \(P\) on \(n\ge1\) coordinates put \(\rho=d(P)/n\).
Consider the following condition on \(P\).
\[
      d(P\cap V)\le\rho\dim V\qquad
                   \text{for every complex subspace } V\le\mathbb C^n.       \tag{2}
\]
In particular every \(P\) in one coordinate satisfies (2).
Put \(H(t)=-t\log t-(1-t)\log(1-t)\) for \(0\le t\le1\), with \(0\log0=0\).
Use \(E\) for the entrywise trace and \(B\) for a positive definite real symmetric \(n\)-by-\(n\) matrix.
Use [C691](Yin_C_A0691_v1.md#restriction-to-input-coordinates) for the notation
\[
 \begin{split}
 \ell_P(B)&=\operatorname{tr}_P\log(PBP|_P),\qquad
 P[B]=\text{projection onto }B^{1/2}\operatorname{im}P,\\
 a(R)&=\sup_{G>0}\left\{\ell_R(G)-\tfrac12\log\det(I+G^2)\right\},\\
 a_P(B)&=\ell_P(B)+a(P[B]),\qquad F_P(B)=2h(P)+a_P(B).
 \end{split}
\]
The trial \(G\) here ranges over positive definite matrices in \(M_n(\mathbb C)\) and may be restricted to real matrices for real data.
No height on the transformed space is needed.

1. If \(h\) is the restriction of any height over \(\Gamma*\mathbb Z\), then for every \(P\) satisfying (2) and every \(B\),
   \[
             2h(P)+\ell_P(B)
                 \ \ge\ \rho\log\det B+\tfrac n2 H(\rho).             \tag{3}
   \]
   In particular such a height exists on \(\Gamma\) under \(D(\Gamma*\mathbb Z)\).

2. Conversely for the estimates below take **any** height on \(\Gamma\) with (3) whenever (2) holds.
   No free extension of this height is assumed.
   Then for every \(P\),
   \[
               4h(P)\ \ge\ \sum_{j=1}^n H(\tau(P_{jj})).              \tag{4}
   \]
   Thus for every integral rectangular \(X\) over \(\Gamma\), with \(P\) the kernel projection and \(Q\) the range projection,
   \[
      4\mathcal P(X)\ge\sum_j H(\tau(P_{jj}))+\sum_i H(\tau(Q_{ii}))
                         \ \ge\ 2H(\{d(P)\}),                         \tag{5}
   \]
   where \(\{x\}=x-\lfloor x\rfloor\).
   In particular a matrix of logarithm zero becomes injective with dense image after deletion of its zero columns and zero rows.

3. Under the same hypothesis on \(h\), fix \(B\) and choose a rational flag of the integer lattice with its \(B\)-metric as [constructed below](#the-rational-flag-of-a-real-metric).
   Its successive blocks of ranks \(k_j\) have logarithmic Gram determinants \(k_j\lambda_j\) in their quotient metrics, where \(\lambda_1<\cdots<\lambda_m\).
   Write \(V_j\) for the successive spans starting with \(V_0=0\).
   Then for every \(P\), independently of (2),
   \[
            F_P(B)\ge\sum_{j=1}^m r_j\lambda_j,\qquad
            r_j=d(P\cap V_j)-d(P\cap V_{j-1}).                         \tag{6}
   \]
   In particular \(F_P(B)\ge0\) whenever every nonzero sublattice of \(\mathbb Z^n\) has covolume at least one in this metric.

## Argument

### Changing the inner product

For an allowed \(W\) put \(J_C(W)=2h(W)+\ell_W(C)\), with \(P_W\) denoting the orthogonal projection onto \(W\).
Then \(\tfrac12\ell_W(C)\) is the logarithm of the isomorphism \(C^{1/2}:W\to C^{1/2}W\).
This use of the image is in the ambient von Neumann algebra.
No height on the transformed space is required.
For positive definite real scalar metrics \(C\) on the source and \(D\) on the target of an integral \(T\), write \(K=\ker(T|_W)\), \(V=TW\).
Then
\[
        J_C(K)+J_D(V)-J_C(W)
             \le 2\mathcal P\left(D^{1/2} T C^{-1/2} P_{C^{1/2}W}\right).
                                                                         \tag{7}
\]
Indeed \(C^{1/2}\) takes \(K\) onto \(C^{1/2}K\) and induces an isomorphism between their orthogonal complements inside the respective domain subspaces.
For this latter map first apply \(C^{1/2}\) and then project off \(C^{1/2}K\).
Its logarithm is the difference of the logarithms for \(C^{1/2}\) on \(W\) and \(K\) by block triangular additivity.
It and its inverse are bounded since the scalar metric is bounded above and below.
On these complements the transformed restriction composed with the induced isomorphism equals the original restriction followed by \(D^{1/2}\) on \(V\).
The original restricted logarithm is finite by (1) and boundedness of \(T\).
The logarithms add on composition by the [isomorphism argument on the supports](Yin_C_A0675_v1.md#maps-between-subspaces), also for the bounded metric changes with bounded inverses.
The projection and metrics for those changes need only lie in the ambient finite algebra.
Substitution in (1) gives (7).

### The interchange of two coordinate indices

Assume \(h\) is the restriction from \(\Gamma*\langle u\rangle\) with a new free letter \(u\).
Use [C676](Yin_C_A0676_v1.md#invariance-and-restrictions) for the restriction and the preservation of the subspace operations and dimensions.
For \(P\) satisfying (2) we first prove
\[
                         F_P(B)\ge\rho\log\det B.                      \tag{8}
\]
Indeed on \(n^2\) coordinates let
\[
             W=P\otimes I_n,\qquad
             D=B\otimes B^{-1},\qquad
             J(e_i\otimes e_j)=e_j\otimes e_i
\]
where the tensor denotes an enlargement by ordinary scalar indices.
All entries of \(W\) remain over the original group.
The integral permutation \(J\) is a selfadjoint involution and \(D^{1/2} J D^{1/2}=J\).
Also
\[
             h(W)=n h(P),\qquad
             W[D]=P[B]\otimes I_n,\qquad
             \ell_W(D)=n\ell_P(B)-d(P)\log\det B .
\]
For the last equality one may diagonalize \(B^{-1}\) on the copy index and add the resulting scalar shifts in the logarithms.

The subspace \(W\) satisfies (2) with the same \(\rho\) on the enlarged coordinates.
Indeed it is a direct sum of \(n\) copies of \(P\).
For a scalar subspace \(V\) in these copies, project to the last copy.
The dimension of the image of \(W\cap V\) is bounded by the dimension of \(P\) intersected with the projection of \(V\), so by \(\rho\) times the dimension of that projection.
The kernel is the intersection of the other copies of \(P\) with the kernel of this projection on \(V\).
Induction using the dimension formula proves the assertion.
Also
\[
 d(W^\perp\cap V)=\dim V-d(W)+d(W\cap V^\perp)
                       \le (1-\rho)\dim V .
\]
In particular
\(d(W^\perp\cap V)+d(W\cap J^*V)\le \dim V\).
Apply [C515, (2)](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) to the positive free pair \(W,\ I-JuWu^*J^*\) over the enlarged matrix base.
The defects just computed show that their sum is injective, which means \(W^\perp\cap JuW=0\).
Here \(u\) is still one new free letter, used identically on every scalar coordinate.

Use the original height on the larger group and the integral map
\[
      W\oplus W^\perp\longrightarrow\ell^2(\Gamma*\mathbb Z)^{n^2},
                              \qquad (x,y)\mapsto Ju x+y .
\]
The preceding calculation gives zero kernel, hence full closed image by the dimension formula.
Its logarithm is finite by (1) and boundedness.
With the two target blocks \(W,W^\perp\) it has triangular form with diagonal blocks \(WJuW\) and the identity on \(W^\perp\).
As in [C691 (2)](Yin_C_A0691_v1.md#the-projection-formula), its logarithm is that of the compression.
Thus (1) and complement symmetry give
\[
                  2n h(P)=2h(W)\ge-\mathcal P(W J u W).
\]
Applying [C691 (7)](Yin_C_A0691_v1.md#a-mixed-compression) to the compression after the metric change yields
\[
 \begin{split}
        \mathcal P(W J u W)
              &=\ell_W(D)+\mathcal P(W[D] J u W[D])\\
              &\le n\ell_P(B)-d(P)\log\det B+a(W[D])\\
              &=n a_P(B)-d(P)\log\det B.
 \end{split}
\]
To check the first equality, take the isomorphism \(L=D^{1/2}|_W:W\to W[D]\).
Since \(u\) commutes with the base and \(D^{1/2}JD^{1/2}=J\), the compression on \(W\) equals \(L^*(W[D]JuW[D])L\) on this corner.
The two changes of metric contribute \(\ell_W(D)\) in total.
For the comparison the algebras over \(\Gamma\) and over \(u\Gamma u^*\) are free over the enlarged matrix base as in [C691](Yin_C_A0691_v1.md#one-new-group-letter).
For \(a(W[D])=n a(P[B])\), apply C691 (2) to \(W[D]uW[D]\), a direct sum of \(n\) identical compressions after a coordinate permutation.
This proves (8).

### The scalar value at equal expectations

We need the following consequence of [C691 (12)–(13)](Yin_C_A0691_v1.md#inversion-and-uniform-bounds).
If \(R_i\) are projections on \(n\) coordinates with \(E(R_i)\to\rho I\), then
\[
                         a(R_i)\to-\tfrac n2 H(\rho).                 \tag{9}
\]
For \(0<\rho<1\), first suppose \(E(R)=\rho I\) exactly.
Mix \(R\) with weights \(\varepsilon/2\) each on zero and the identity and weight \(1-\varepsilon\) on \(R\), using the direct sum with a common matrix base and the weighted trace.
Call the mixed projection \(Q\).
Its expectation is \(\sigma I\) with \(\sigma=(1-\varepsilon)\rho+\varepsilon/2\).
By the [uniqueness calculation below](#a-necessary-balance-condition), the trial function for \(a(Q)\) has a unique positive critical point, giving its maximum.
The equation \(E[Q(QGQ|_Q)^{-1}Q]=G(I+G^2)^{-1}\) is solved by \(G=\sqrt{\sigma/(1-\sigma)}I\).
Thus \(a(Q)=-nH(\sigma)/2\).
Let \(\varepsilon\downarrow0\) using C691 (13).

To pass to an approximate expectation take \(\theta_i>0\) tending to zero slowly enough that
\[
                  C_i=\rho I+\frac{1-\theta_i}{\theta_i}(\rho I-E(R_i))
\]
is a positive contraction for all sufficiently large \(i\).
For instance take \(\theta_i=\sqrt{\|E(R_i)-\rho I\|}+1/i\).
There is a projection with expectation \(C_i\) in ordinary matrices over \(L^\infty[0,1]\), by diagonalizing the matrix and using indicators of intervals of the prescribed lengths.
Mix it with \(R_i\) using weight \(\theta_i\) on this new projection.
The resulting expectation is \(\rho I\).
Apply the exact calculation and C691 (13) once more.
At the endpoints (9) follows from \(a(R_i)\le0\) and the scalar trial lower bound \(-nH(d(R_i)/n)/2\).

Now minimize \(\ell_P(B)\) over the positive real metrics of determinant one for \(P\) satisfying (2).
Its infimum is finite by (8) and \(a(P[B])\le0\).
Take \(B_i\) minimizing \(\ell_P(B)+i^{-1}\log\operatorname{Tr}B\) on this locus.
Such a minimum exists by compactness of the trace sublevels with fixed determinant and the established lower bound.
The numbers \(\ell_P(B_i)\) tend to the infimum by testing every fixed metric and using \(\operatorname{Tr}B\ge n\).
In a direction \(B^{1/2}e^{tL}B^{1/2}\) with \(L\) real symmetric and traceless, the derivative of \(\ell_P\) is \(\operatorname{Tr}(E(P[B])L)\) by the traced derivative on the compression.
The derivative of the added term is bounded by \(i^{-1}\|L\|\) in absolute value.
Thus \(E(P[B_i])\to\rho I\) by testing the difference of two extreme spectral projections of rank one, since the trace is \(d(P)\) and the expectation is real.
Apply (8) on this sequence and take the limit using (9).
This gives (3) for determinant one.
Scaling the metric proves (3) in general.
From now on only (3) for subspaces satisfying (2) and the height axioms are required.
In particular (3) implies (8) by the scalar trial lower bound on \(a(P[B])\).

### A bound from all diagonal traces

In any number of coordinates write \(p_j=\tau(P_{jj})\), where \(\tau\) is the group trace.
We prove (4) by successive projections.
Use any ordering of the \(n\) coordinates.
Let \(S\) denote the previously tested coordinates and set
\(W_S=P\cap\ker\pi_S\), with \(\pi_S\) projection onto the coordinates of \(S\).
For a new coordinate \(j\) put \(r_j=d(\pi_j W_S)\), with \(d\) denoting trace dimension.
The integral map \(\pi_j|_{W_S}\) has kernel \(W_{S\cup\{j\}}\).
The trace of its output Gram matrix is at most \(p_j\), since \(W_S\subseteq P\).
By concavity on the positive spectrum and (3) in one coordinate with unit metric,
\[
             2h(P)\ge\sum_j\big(\tfrac12 H(r_j)+r_j\log(r_j/p_j)\big).
\]
Indeed use the height inequality at each projection, double it, then telescope the kernel heights.
A zero rank contributes zero even if \(p_j=0\).
For \(P^\perp\) in the reversed order the corresponding numbers are \(1-r_j\), since
\[
                 d(\pi_{S^c}P^\perp)=|S^c|-d(P)+d(\pi_S P).
\]
This follows from the dimension formula on the complementary coordinates.
Subtract consecutive such expressions.
Averaging the two inequalities and using \(h(P)=h(P^\perp)\) gives
\[
              2h(P)\ge-\tfrac12\sum_j
                            \big(r_j\log p_j+(1-r_j)\log(1-p_j)\big).
                                                                         \tag{10}
\]
At \(p_j=0,1\) the rank increment equals \(p_j\) and the contribution is zero.

The vector \((p_j)_j\) belongs to the convex hull of these rank vectors as the order varies.
For every subset \(S\), the trace \(\sum_{j\in S}p_j\) is at most \(d(\pi_S P)\) by the positive contraction bound on the compressed projection.
The totals over all coordinates agree.
For arbitrary real coefficients put them in decreasing order.
In that order the prefix sums of the \(r_j\)'s equal the successive values of \(d(\pi_S P)\), while the prefix sums of the \(p_j\)'s are at most those values.
Thus the weighted sum for this rank vector is at least the one for the trace vector by summation by parts.
This implies membership by finite-dimensional separation, or by testing the difference from a closest point of the compact convex hull.
Averaging (10) with such convex weights proves (4).

The least possible value of \(\sum_j H(t_j)\) over \(0\le t_j\le1\) at fixed total \(d\) is \(H(\{d\})\).
Indeed if two entries are in the open interval, transfer from one to the other with their sum fixed until one is an endpoint, choosing the direction that does not increase the sum of entropies by concavity.
Now apply (1) on the full domain of \(X\) and use (4) on the kernel and image.
Their dimensions sum to an integer, so the two entropy minima agree by symmetry.
This proves (5).
For a zero logarithm the two projections have all diagonal traces zero or one.
A diagonal entry of a projection is a positive contraction, hence is zero or one respectively by faithfulness, and the off-diagonal entries in its row and column vanish by idempotence.
Thus the kernel and image are coordinate subspaces.
The columns on the kernel are precisely the zero columns, and the rows outside the image are precisely the zero rows.

### A subspace and its quotient

Here and below the notation for a projection also denotes its range.
Let \(U\) be an integral unimodular basis matrix, and replace \(P,B\) by \(U^{-1}P,U^*BU\), interpreting the first as the orthogonal projection onto that image.
This leaves \(F_P(B)\) unchanged.
Indeed (7) for the integral isometry between the two indicated metrics and its integral inverse gives
\[
  2h(U^{-1}P)+\ell_{U^{-1}P}(U^*BU)=2h(P)+\ell_P(B)
\]
by the two opposite inequalities.
The isometry between the two spaces after the metric changes is induced by the scalar orthogonal matrix \(B^{1/2} U(U^*BU)^{-1/2}\), so the terms \(a\) agree.

Choose the first \(k\) members of an integer basis spanning a prescribed rational scalar subspace and work in these basis coordinates.
Write \(B_0\) for the leading block of \(B\) and \(B_1\) for the Schur complement on the remaining coordinates.
Use \(\pi\) for projection onto the last coordinates and put \(P_0=P\cap\ker\pi,\ P_1=\pi P\), as subspaces of the two coordinate blocks.
Closed images are understood.
We claim
\[
                         F_P(B)\ge F_{P_0}(B_0)+F_{P_1}(B_1).       \tag{11}
\]
Factor \(B=L^*L\) with \(L\) block upper triangular, having diagonal \(B_0^{1/2},B_1^{1/2}\), by the Schur complement.
In the formula
\[
    a_P(B)=\sup_{G>0}
       \left\{\ell_P(L^*GL)-\tfrac12\log\det(I+G^2)\right\}
\]
the orthogonal polar factor of \(L\) has merely changed variables.
Use \(G=\operatorname{diag}(G_0,G_1)\) with independent positive definite trials.
Then \(\pi\) is contractive from the metric \(L^*GL\) to \(B_1^{1/2}G_1 B_1^{1/2}\), and the source metric restricts on the first block to \(B_0^{1/2}G_0 B_0^{1/2}\).
Apply (7) to this map on \(P\).
The doubled logarithm of the transformed map is nonpositive by contractivity on the positive spectrum.
The two penalties split exactly.
Taking the two suprema gives (11).

A subgroup of the integer lattice is called primitive if it is the intersection of its real span with the integer lattice.
A primitive subgroup admits a basis extending to an integral basis of the entire lattice, since the quotient is finitely generated torsion-free abelian by [Hungerford, II §2, Theorem 2.1](../literature/pdf/Hun74.pdf#page=102), hence free.
For any integer basis \(b_1,\ldots,b_n\), write \(V_j\) for the amplified span of the first \(j\) members and \(c_j\) for the squared lengths of their Gram–Schmidt remainders in the \(B\)-metric.
Then
\[
 F_P(B)\ge \sum_{j=1}^n
       \big(d(P\cap V_j)-d(P\cap V_{j-1})\big)\log c_j .            \tag{12}
\]
Indeed use (11) splitting off the last coordinate, then continue on the previous coordinates with the restricted metric.
The quotient metric at each such step is \(c_j\) and (8) applies in a single coordinate.

### A necessary balance condition

Call a real symmetric positive definite \(n\)-by-\(n\) matrix \(B\) stable here if every nonzero primitive sublattice of \(\mathbb Z^n\) has covolume at least one in its induced inner product, including the full lattice.
Equivalently \(\det(D^*BD)\ge1\) for the matrix of any linearly independent list of integer columns, since enlarging to the saturated lattice divides covolume by the finite index.
We work first at determinant one.
We give the interior argument in every dimension \(n\ge2\).
Assume \(F_P\) is bounded below on stable determinant-one metrics and is nonnegative wherever some nonzero proper primitive sublattice has covolume one.
If \(F_P\) is negative somewhere among stable determinant-one metrics, then there exists a sequence \(B_j\) of stable determinant-one metrics with
\[
                  E(P[B_j])\longrightarrow \rho I,\qquad
                  \rho=d(P)/n.                                      \tag{13}
\]
Consequently \(d(P\cap V)\le \rho\dim V\) for every complex scalar subspace \(V\), without a rationality restriction.

To prove this choose \(0<\varepsilon<1/2\) and let \(P_\varepsilon\) denote the mixture with weight \(1-\varepsilon\) on \(P\) and weight \(\varepsilon/2\) on each of \(0,I\), as in [C691 (13)](Yin_C_A0691_v1.md#inversion-and-uniform-bounds).
Set
\[
              F_\varepsilon(B)=2h(P)+
                      a_{P_\varepsilon}(B)/(1-\varepsilon).
\]
Since \(\log\det B=0\), the term involving \(\ell_P(B)\) is unchanged.
The mixture commutes with the change of range by \(B^{1/2}\).
Thus \(F_\varepsilon\to F_P\) uniformly on this whole set of metrics by that estimate and boundedness of \(a\).

For every \(B>0\), the optimizer in
\[
  a_{P_\varepsilon}(B)=
       \sup_{G>0}\big\{\ell_{P_\varepsilon}(B^{1/2}G B^{1/2})
                                      -\tfrac12\ell(I+G^2)\big\}
\]
is attained and unique.
For existence, after the coordinate change the contributions from \(0\) and \(I\) to \(a(P_\varepsilon[B])\) are respectively
\(-\tfrac12\ell(I+G^2)\) and \(-\tfrac12\ell(I+G^{-2})\), before weighting.
Together they tend to \(-\infty\) when any eigenvalue of \(G\) goes to zero or infinity.
The contribution from \(P[B]\) is nonpositive as shown in C691 after (12).
Thus a maximum is attained in the interior.
For uniqueness, put \(Q=P_\varepsilon[B]\) and define
\[
                     J(K)=E[Q(QKQ|_Q)^{-1}Q].
\]
The optimizer satisfies \(J(G)=G(I+G^2)^{-1}\), by differentiating the traced logarithms on the corner and the base in every selfadjoint direction.
Equivalently it solves \(G^{-1}=J(G)^{-1}-G\).
To justify uniqueness we spell out the appropriate strict comparison below.

For \(K>0\), \(J(K)\) is invertible by the summand \(Q=I\).
For \(U(K)=J(K)^{-1}-K\) we have
\[
           U(K)=\min_{QY=Y,\ E(Y)=I} E((Y-I)^*K(Y-I)).
\]
Indeed \(Y_0=Q(QKQ|_Q)^{-1}Q J(K)^{-1}\) satisfies the constraints and \(Q K Y_0=Q J(K)^{-1}\).
The cross terms of a variation vanish as in [C691 (9)](Yin_C_A0691_v1.md#subordination-and-a-positive-minimum), using also \(QY=Y\).
The value at \(Y_0\) is the displayed left side.
Thus \(U\) is homogeneous of degree one, and for \(L\ge0\),
\[
                       U(K+L)\ge U(K)+(\varepsilon/2)L .
\]
This follows from the contribution of the summand \(Q=0\), on which every admissible \(Y\) is zero.

For two positive solutions \(G,K\) of the critical equation, take the least \(\lambda\ge1\) such that \(G\le\lambda K\) and \(K\le\lambda G\).
If \(\lambda>1\), after interchanging the two solutions if necessary there is a nonzero \(v\) with \(K v=\lambda G v\).
Then \(w=K v\) satisfies \(G^{-1}w=\lambda K^{-1}w\).
But
\[
             \lambda K^{-1}-G^{-1}
                  =U(\lambda K)-U(G)\ge(\varepsilon/2)(\lambda K-G).
\]
The left side annihilates \(w\), so positivity gives \(G w=\lambda K w\).
Pairing with \(v\) and using \(Gv=\lambda^{-1}K v\) gives \(\lambda\|w\|^2=\lambda^{-1}\|w\|^2\), a contradiction.
This proves uniqueness.
This uniqueness argument uses only the two stated summands with positive weights at zero and the identity.
It applies in particular to the mixture used for (9), in any dimension.
For the real data here the optimizer is real and continuous in the real metric, by conjugation symmetry and the compactness proved above.
Use \(M(G)=G^2(I+G^2)^{-1}\) as in [C691 (14)–(15)](Yin_C_A0691_v1.md#the-metric-of-a-free-sum).
The derivative of \(F_\varepsilon\) along \(B^{1/2} e^{tL} B^{1/2}\), for real symmetric traceless \(L\), is \(\operatorname{Tr}(M(G)L)/(1-\varepsilon)\), since the trial with \(H=B^{1/2}G B^{1/2}\) held fixed has the same penalty as there.

Assume \(F_P\) is negative at a fixed stable determinant-one metric.
For all small \(\varepsilon\), minimize
\[
                       F_\varepsilon(B)+\varepsilon\log\operatorname{Tr}B
\]
on the stable determinant-one metrics.
There is a minimum, by the assumed uniform lower bound for \(F_P\), uniform comparison and compactness of the trace sublevels with determinant one.
The value there is bounded above by a fixed strictly negative number, using the given metric.
It is an interior point relative to determinant one, since on the locus of a proper primitive sublattice of covolume one the objective is at least \(-o(1)\).
Here the strict inequalities for the sublattices give an open set.
Indeed on a small compact neighborhood of any given positive metric the lower bounds for the Gram determinants dominate uniform positive multiples of the squared Euclidean norms of the exterior products of the integer bases, rank by rank.
Only finitely many such nonzero integral exterior products have bounded norm, and each determines the rational subspace and hence its primitive lattice.

At the minimum the derivative of \(\log\operatorname{Tr}B\) in the stated variation has absolute value at most \(\|L\|\).
Consequently
\(\left|\operatorname{Tr}(M(G)L)\right|\le\varepsilon\|L\|\)
for every real symmetric traceless \(L\).
The critical equation gives
\[
           M(G)=E[G^{1/2}Q(QGQ|_Q)^{-1}QG^{1/2}]
               =E(Q[G]).
\]
In particular its trace is \((1-\varepsilon)d(P)+\varepsilon n/2\).
Testing the difference of projections onto a largest and a smallest eigenvector shows that \(M(G)\to\rho I\) as \(\varepsilon\downarrow0\).
If \(\rho\in\{0,1\}\) then \(P=0\) or \(I\) and the original supposition of negativity is impossible.
Otherwise \(G\to\sqrt{\rho/(1-\rho)}I\).
It follows that \(Q[G]-Q\) tends to zero in norm uniformly in these projections by the formula for the extended inverse in the last display.
Since \(E(Q)=(1-\varepsilon)E(P[B])+\varepsilon I/2\), this proves (13) along the minimizing metrics.
For any complex scalar subspace \(V\), the subspace \(B^{1/2}(P\cap V)\) lies in both \(P[B]\) and the base subspace \(B^{1/2}V\).
Its dimension is at most \(\operatorname{Tr}(E(P[B])\pi_{B^{1/2}V})\).
Taking the limit in this bound proves the assertion.

### Stable metrics of determinant one

We now prove \(F_P(B)\ge0\) for every stable \(B\) with \(\det B=1\) by induction on \(n\), starting with (8) for \(n=1\).
First \(F_P\) is bounded below on this locus.
Construct a basis by taking a shortest nonzero integer vector and continuing in the quotient with the quotient metric, until all coordinates have been chosen.
At each step a shortest vector is primitive, so the resulting vectors lift to an integer basis.
The pivots in (12) satisfy \(c_1\ge1\) and \(c_{j+1}\ge3c_j/4\).
In fact in the quotient by the first \(j-1\) vectors, add an integer multiple of vector \(j\) to the lift of vector \(j+1\) to make its projection coefficient along vector \(j\) of absolute value at most \(1/2\).
The squared norm of the resulting nonzero vector is at most \(c_j/4+c_{j+1}\), hence is at least \(c_j\) by minimality.
Now (12) gives the finite uniform lower bound
\(\sum_{j=1}^n(j-1)\log(3/4)\), since \(0\le r_j\le1\).

If some nonzero proper primitive sublattice has covolume one, choose the integer basis for (11) starting with a basis of that sublattice.
Both \(B_0,B_1\) are stable of determinant one.
For the quotient, lift each list of independent integer columns and adjoin the basis of the first block.
The Gram determinant of the resulting list equals that of the quotient list by the Schur complement and \(\det B_0=1\).
The induction hypothesis and (11) give nonnegativity on the prescribed boundary.
If a negative value were possible elsewhere, the necessary balance condition would give (13), hence (2) and then (8), a contradiction.
This proves the assertion in all dimensions.

### The rational flag of a real metric

For any positive definite real \(B\) choose a nonzero primitive sublattice minimizing
\[
                \lambda=\frac{1}{k}\log\det(D^*BD)
\]
over all ranks \(k\ge1\), where \(D\) consists of the columns of a lattice basis.
The minimum exists by finiteness of the integral exterior products of bounded norm as in the balance argument.
In case of equality choose a minimizing lattice of largest possible rank.
After multiplying its metric by \(e^{-\lambda}\), the metric is stable of determinant one.
All nonzero primitive sublattices of the quotient lattice with its quotient metric have strictly larger analogous slopes.
Indeed lifting their bases and adjoining the chosen primitive basis gives an integral basis of the full inverse image of the new sublattice, which is primitive.
Its logarithmic Gram determinant is the sum of the two logarithmic determinants by the Schur complement.
Any quotient slope at most \(\lambda\) would contradict either minimality or the choice of rank.
Continuing on the quotient produces a rational flag and increasing slopes
\[
     0=V_0\subset V_1\subset\cdots\subset V_m=\mathbb R^n,\qquad
                        \lambda_1<\cdots<\lambda_m.
\]
Write \(k_j=\dim V_j-\dim V_{j-1}\), so \(\sum_j k_j\lambda_j=\log\det B\).
All scalar subspaces are amplified on the group Hilbert space when intersected with a group subspace.
With \(r_j=d(P\cap V_j)-d(P\cap V_{j-1})\) we obtain
\[
                       F_P(B)\ge \sum_j r_j\lambda_j.
\]
In fact choose an integer basis adapted to the flag, by lifting successive primitive bases.
Use (11) successively and the stable determinant-one result on each block after scaling.
The scaling rule \(a_Q(e^\lambda C)=a_Q(C)+d(Q)\lambda\) follows from the definition.
At step \(j\) the relevant dimension is \(r_j\).
For clarity, under the projection off \(V_{j-1}\) the closed image of \(P\cap V_j\) equals the intersection of the closed image of \(P\) with the corresponding next block.
One inclusion holds by construction.
The two dimensions agree by subtracting the dimension of the image in the quotient by \(V_j\) from that in the quotient by \(V_{j-1}\), since continuous maps have the same closed image on a dense subset.
This proves (6).
When \(B\) is stable, the slopes are nonnegative, so the lower bound is nonnegative without any determinant restriction.

## Current assessment

[Selected decision](#decision-reviewed-entropy-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:44 |
| status | open |
| reason | The test uses the same group projection on several scalar copies and pairs a real metric with its inverse by an integral permutation. The comparison for all complex subspaces, the probabilistic mixtures and the boundary of the stable lattice locus require verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entropy bound for subspaces satisfying (2), its diagonal consequences, the zero logarithm case and the rational flag estimate for every metric. |
| argument | [Argument](#argument) | Weighted restriction, exchange of scalar indices, sharp entropy, compression and the induction on the dimension of a lattice. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Existence of heights, their axioms and [subgroup restriction](Yin_C_A0676_v1.md#invariance-and-restrictions). |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and logarithms on supports under an isomorphism. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | The dimension formula over the full scalar matrix base for the sum of two free projections. |
| dependency | [C691](Yin_C_A0691_v1.md#statement) | Compression by one free unitary, comparison with an inserted base unitary and [the uniform bounds](Yin_C_A0691_v1.md#inversion-and-uniform-bounds). |
| dependency | [C691, metric derivative](Yin_C_A0691_v1.md#the-metric-of-a-free-sum) | Differentiation with the first argument held fixed in the trial, with the optimizer justification for mixtures supplied here. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for free abelian quotients by primitive subgroups. |

### Decision reviewed-entropy-bound

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:53 |
| status | proved |
| reason | Independent review establishes (3) for restrictions of heights from a free extension and (4)–(6) under the stated test on the original group. It verifies the complex scalar subspace condition, the entropy coefficient, the zero logarithm case and the metric induction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entropy bound for subspaces satisfying (2), its diagonal consequences, the zero logarithm case and the rational flag estimate for every metric. |
| argument | [Argument](#argument) | Weighted restriction, exchange of scalar indices, sharp entropy, compression and the induction on the dimension of a lattice. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Existence of heights, their axioms and [subgroup restriction](Yin_C_A0676_v1.md#invariance-and-restrictions). |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and logarithms on supports under an isomorphism. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | The dimension formula over the full scalar matrix base for the sum of two free projections. |
| dependency | [C691](Yin_C_A0691_v1.md#statement) | Compression by one free unitary, comparison with an inserted base unitary and [the uniform bounds](Yin_C_A0691_v1.md#inversion-and-uniform-bounds). |
| dependency | [C691, metric derivative](Yin_C_A0691_v1.md#the-metric-of-a-free-sum) | Differentiation with the first argument held fixed in the trial, with the optimizer justification for mixtures supplied here. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for free abelian quotients by primitive subgroups. |
| support | [Bach](../audits/literature/Bac13/Yin_U001.md#bac13-u001) | Edmonds' greedy rule for the prefix comparison in (10), as explained in [R643](../audits/reviews/Yin_R_A0643_v1.md#inputs-and-attribution). |
| support | [Shapira and Weiss](../audits/literature/SW16b/readme.md#yin) | The first Korkine–Zolotarev inequality in (5.2) for the successive shortest vectors in the proof. |
| support | [Regev and Stephens-Davidowitz](../audits/literature/RS24/readme.md#yin) | Proposition 2.5(1)–(3) and (iv) for the normalized lattice boundary and filtration. |
| review | [R643](../audits/reviews/Yin_R_A0643_v1.md#finding) | All assertions, the exact constants, local proofs and comparison with greedy optimization and lattice reduction. |
