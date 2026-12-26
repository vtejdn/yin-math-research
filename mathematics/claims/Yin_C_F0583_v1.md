---
author: Yin
---

# From one scalar relation on many packets to maps on all sites

For the [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), a possible obstruction to prescribing two independent observations is a relation on many simultaneous columns.
Here the relation may use different rows on different sites and mix a fixed number of copies of each equation.
We show that this still forces a comparison by site-diagonal multipliers at nearly the original precision, in the sense below.
The multipliers are allowed to be singular.
The proof extends the [frozen test with many parameters](Yin_C_F0552_v1.md#statement) by counting the two systems from randomness in just one of them.

<a id="statement"></a>
## A test at one regular evaluation

Use the [ordinary sites and array assumptions](Yin_C_F0502_v1.md#statement) with (L-off), (D-trunc) and arbitrary coupling across sizes.
At a fixed regular evaluation take a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of order \(q\) with all \(g\ge1\) noises active and
\[
 K_0^{\mathsf T}=\tau K_0,\qquad K_j^{\mathsf T}=\tau\sigma_j K_j,\qquad
 \sigma_j,\tau\in\{1,-1\}.
\]
Suppose in the present deterministic site coordinates
\[
      \sum_{j=1}^g\mathbb E\|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n),
      \qquad
      M=I_n\otimes K_0+\sum_{j=1}^g W_j\otimes K_j,\qquad V=\tau M^{\mathsf T}.       \tag{1}
\]
The circle suppresses the diagonal.

Fix an integer \(b\ge1\), constants \(a>0,\ 0<\eta,\delta<1\), and deterministic \(B_n\ge1,\ \log B_n=o(n)\).
Use a sufficiently large fixed width \(h\) and any fixed bound on the number of sources.
Let \(X,Y\) be two lists of \(bh\) ordinary columns, each list of norm at most \(B_n\) and minimum stretch at least \(B_n^{-1}\).
Require their outputs by \(M_{O,O},V_{O,O}\), respectively, to lie in the usual output spaces
\[
  \mathcal J\otimes\mathbb C^q,\quad
  \overline{\mathcal J}\otimes\mathbb C^q,\qquad
             \mathcal J=\sum_j\operatorname{ran}W_{j,O,T},
\]
modulo the axes of those sources in \(O\setminus A\).
Each list may have its own sources.
In particular arbitrary corrections with the respective column ranges are allowed.
Write \(\mathcal X_i,\mathcal Y_i\) for the \(qb\)-by-\(h\) matrices obtained by grouping the columns in \(h\) packets, stacking the \(b\) site columns within each packet.
All site and copy matrix products below use this order with the canonical permutations understood.

The following implication holds almost surely eventually, simultaneously for these lists and \(0<\theta\le e^{-a n}\).
Suppose at least \(\eta n\) sites admit unit rows \((s_i,-t_i)\) of length \(2qb\) with
\[
                        \|s_i\mathcal X_i-t_i\mathcal Y_i\|\le\theta.                \tag{2}
\]
Then there are two site-diagonal matrices with \(q\)-square blocks \(P_i,Q_i\) satisfying
\[
 \begin{split}
   \max_i\{\|P_i\|,\|Q_i\|\}&\le e^{\delta n},\\
   \#\{i:\|Q_i\|\ge e^{-\delta n}\}&\ge \frac{\eta n}{64qb^3},\\
   \nu_{e^{\delta n}\theta}
      \left(V\operatorname{diag}_l(P_l)-\operatorname{diag}_i(Q_i)M\right)
                                &\le\delta n .                           \tag{3}
 \end{split}
\]
Here \(\nu_u\) counts singular values strictly above \(u\).
One can include \(\theta=0\) by compactness at each size.
The width threshold can depend on the fixed data and tolerances and precedes the choice of the fixed bound on the sources.
There is no assertion of a common width for different evaluations.
In particular, this is a pointwise test as input to a possible further comparison with deterministic site phases.
It does not settle planar convergence.

<a id="argument"></a>
<a id="convention"></a>
## Precision and probability in the argument

Use the [rank and probability conventions](Yin_C_F0558_v1.md#argument).
Write \(P\simeq Q\) if their difference has rank \(o(n)\) up to an error of norm \(\theta e^{o(n)}\).
All uses are at the same member's \(\theta\), including when it is arbitrarily far below exponential.
In a comparison of several members we divide matrices by their own positive thresholds and use rank \(o(n)\) up to norm \(e^{o(n)}\) for the resulting differences.
Multiplication by a matrix of norm \(e^{o(n)}\) preserves the indicated comparison.
Whenever a fixed positive fraction of singular values or coordinates is at issue, an \(e^{o(n)}\) bound means a bound by \(e^{\xi n}\) eventually for every \(\xi>0\).
Use the analogous convention for lower bounds.

Here are details of the limiting argument.
If no sufficiently large fixed width suffices, take increasing fixed widths \(h\) with infinitely many failures of (3) with positive probability for each such width, allowing the fixed source bound to depend on the width.
A larger width can always be restricted to a smaller one, preserving (2).
For each width first take sizes sufficiently large to impose any needed finite list of almost-sure eventual tests at that width.
After intersecting with these tests, some arbitrarily large individual sizes have failure probability at least \(n^{-4}\), by the first Borel–Cantelli lemma.
Take one such size per width, increasing fast enough that all fixed costs at that stage have logarithm \(o(n)\).
Use a growing finite list of fixed tolerances, so the common tests with vanishing errors used below hold on these events.
The only width-dependent error in the dimension count below, apart from costs made small by the choice of size, is \(O_{q,b}(1/h)\) in the rank fraction.

For the other tests we can discard events exponentially small at each fixed tolerance, also in arguments by conditional repetition.
More explicitly, a failure persisting at some fixed tolerance with probability at least \(n^{-B}\), \(B\) fixed, gives simultaneous failures of \(m\) conditionally independent members with probability at least \(n^{-Bm}\) by Jensen, for fixed \(m\).
The old data are common and the new entries in each member have their original product law before imposing any successes or failures.
We use this with the earlier common tests included in every member.
A contradiction to such failures permits imposing the conclusion except at probability below \(n^{-B}\) for any fixed \(B\).
Taking the tolerances down sufficiently slowly gives deterministic vanishing error bounds for the next step on the remaining events.
One can equivalently do this successively along the selected sequence with probability losses smaller than \(n^{-5}\) per step.
All uses need only finitely many steps.
Finite fixed tests and selections are measurable by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field), with the inequality bounds treated as numerical parameters and with Borel selections on the finite rank strata.
Selections of a failure witness use only its own sample.

In computations with the full pencils cut diagonal entries above one in modulus to zero.
This changes ranks by \(o(n)\) almost surely, by the diagonal condition and independent concentration.
The zero-diagonal arrays have norm at most \(n^2\) eventually almost surely by their second moments.
The cut matrices will still be called \(M,V\).
Use inverses \(A,B\) of invertible repairs of \(M,V\) obtained by raising \(o(n)\) singular values, with the two signs respected.
Both the repaired matrices and their inverses have norm \(e^{o(n)}\).
This follows from [free finiteness in the absence of a shrunk subspace](Yin_C_F0385_v17.md#statement) and [the weak singular laws](Yin_C_F0397_v1.md#weak) by using a sufficiently slowly vanishing cutoff.
The same is true on each of finitely many deterministic restrictions with positive limiting proportions, since renormalizing their entries changes the noise coefficients by a common factor tending to a positive constant.
Only such restrictions will need inverses.
The letter \(A\) for the inverse here is separate from the initial interval in the ordinary construction.

<a id="weights"></a>
## Which copies of the second equation are needed

For each list separately the least row stretch of its \(qb\)-by-\(h\) observation is at least \(e^{-o(n)}\) off an arbitrarily small fixed fraction.
Indeed use the determinant of its first \(qb\) packets and the [single-frame polynomial test](Yin_C_F0539_v1.md#statement) on the orthonormalization of the \(q b^2\) ordinary columns involved.
As a polynomial before the change of basis this is a determinant in distinct variables.
The inverse substitution and the upper bounds on the list norms cost \(e^{o(n)}\).
Consequently on at least \(\eta n/2\) sites in (2) both rows have norm at least \(e^{-o(n)}\).
Use those sites for now and put the rows equal to zero elsewhere.

We want the coefficients of the copies of the second list to have a uniform lower covariance, even if some coefficients are superexponentially small.
Write a row \(t_i\) as a \(q\)-by-\(b\) matrix \(T_i\) by using its entries on copy \(j\) in column \(j\).
There is a subset \(J\) of at least \(\eta n/4\) sites such that the span of all these matrix rows has dimension \(d\ge1\) and deleting at most \(\eta n/(8b)\) sites does not change it.
Indeed start with the preceding set, and make any such deletion decreasing the dimension until impossible, at most \(b\) times.
Fix orthonormal rows for this span and let \(P\) be the matrix with these \(d\) rows.
Replace \(T_i\) by \(T_iP^*\) and the copies of \(Y\) by \(P Y\) in the copy coordinate.
These preserve the pairings since the original rows equal their products with \(P^*P\).
Keep only \(J\).

Choose \(c>0\) with \(2bc<\eta/(16b)\).
There is a positive definite \(d\)-square matrix \(C\) such that, for
\[
  \lambda_i=(1+\|T_i C\|_{\rm HS}^2)^{-1/2},\qquad
                  T_i'=\lambda_i T_i C ,
\]
we have
\[
                 \sum_{i\in J}(T_i')^*T_i'=c n I_d,\qquad
                      \|C^{-1}\|\le c^{-1/2}.                         \tag{4}
\]
To see this minimize over positive definite \(Q\)
\[
      \sum_{i\in J}\log(1+\operatorname{Tr}(T_i Q T_i^*))-c n\log\det Q .
\]
For each fixed size every unit column \(v\) has \(\|T_i v\|\) above a common positive number on more than \(\eta n/(8b)\) sites, by the deletion condition and compactness.
Testing a top eigenvector proves divergence when \(\|Q\|\) tends to infinity, since \(cd<\eta/(8b)\).
The determinant term treats the remaining approaches to singularity.
At a minimum differentiation in all Hermitian directions gives (4) with \(C=Q^{1/2}\).
The inverse bound follows from \(cn Q^{-1}\preceq\sum_i T_i^*T_i\preceq nI_d\).
At most \(2dcn\) sites have \(\lambda_i<1/\sqrt2\) by the trace in (4).

Use \(s_i'=\lambda_i s_i\), the row associated to \(T_i'\) for the other coefficient, and \((C^{-1}P)Y\) in the copy coordinate of the second list.
This multiplies the error at each site by at most one.
Write \(S,T\) for the two resulting site diagonal observation maps to one scalar per site, padded by zeros.
In particular \(\|S\|,\|T\|\le1\), rows of \(S\) have norm at least \(e^{-o(n)}\) on at least \(\eta n/8\) sites, and the copy covariance of \(T\) is exactly (4).
We need no lower bound for the transformed second list.
In formulas with both copies and sites, \(M_b,V_d,A_b,B_d\) mean repeated action in the indicated number of copies.

<a id="frozen"></a>
## A rank bound for the two systems from randomness in just the first

For every \(H\subseteq[n]\) of size at least \(\lambda n\), \(\lambda>0\) fixed, put \(I=H^c\).
The following simultaneous bound is the reason for requiring many packets.
For some error \(u=\theta e^{o(n)}\),
\[
 \nu_u\begin{pmatrix}
       (M_b)_{I,:}&0\\ 0&(V_d)_{I,:}\\ S&-T
             \end{pmatrix}
                   \le q(b+d)n-qb|H|+o(n).                            \tag{5}
\]
Site restrictions always include all their channels and copies.
The cut matrices are used in (5), without the repairs.
We give details of the extension of the [many-parameter frozen test](Yin_C_F0552_v1.md#statement), because the second list can have nearly the same covariance as the first.

Pad the original columns by zero on the omitted sites \(Q_0\) of the ordinary construction.
The two outputs, with the original \(X\) and now the changed \(Y\), belong to repetitions of a common space \(W\) of dimension \(o(n)\) specified by the diagonals and edges meeting \(Q_0\).
Use the axes of \(Q_0\) and the bounded source sets, and the spans of the columns on \(Q_0\) of the noises and their conjugates in all channels.
The small dimension is at each fixed width.
We use the letter \(T\) in (5) for the observation map, distinct from the original omitted set now written \(Q_0\).
For each prescribed \(Q_0\) and source sets the specification is made before exposing the edges inside \(H\setminus Q_0\).
Enumerate these sets, as well as \(H\), at exponential cost.
Project each of the first two row groups of (5) off its copies of \(W\) restricted to \(I\).
The lost rank is \(o(n)\).
Call this projected stack \(L(S,T)\).

Whiten the \(bh\) physical columns of \(X\) as in the [Gram minimization](Yin_C_F0539_v1.md#whitening).
First use its ordinary isometry, then the minimizing erasure with a small fixed fraction and the inverse Gram square root.
Denote by \(Z\) the resulting full matrix, retaining also the values on the erasure.
Thus \(X=ZP_1\) with \(\|P_1^{\pm1}\|\le e^{o(n)}\) at each stage.
The inverse cost uses the [ordinary recurrence](Yin_C_F0502_v1.md#spread) and \(B_n\).
On the retained set the squared column Gram is identity and the site norms are at most \(L_0/\sqrt n\) for fixed \(L_0\).

We can require that on its intersection with **every** \(H\) as above, the covariance of \(\operatorname{vec} Z_i\) is bounded below by \(\kappa I_{qbh}\), for fixed \(\kappa>0\) at this stage.
Indeed use the [polynomial zero proof](Yin_C_F0539_v1.md#cross) on the whitened blocks \(\sqrt n Z_i\), for degree one and exceptional fraction below \(\lambda/4\).
The erasure fraction is small enough for that proof and below \(\lambda/8\).
The proof there excludes a sufficiently small **fixed** sublevel on these capped blocks.
In its displacement to zeros choose the sublevel below half the needed displacement, then a sufficiently fine fixed net in the coefficient sphere, using the fixed cap.
The cross group, leakage tolerance, covariance estimate and Gaussian tube radius there are all fixed before this choice.
This supplies the lower bound by summing squared linear observations on \(H\).
This use of the polynomial argument is on the full array, before imposing any conditioning for (5).

Suppose the singular count of \(L\) at \(u\) exceeds the right side of (5) by a fixed fraction \(\epsilon n\).
For this test choose \(u\) to be \(\theta\) times a sufficiently large polynomial in \(n\) and the deterministic bound for \(\|P_1^{-1}\|\).
In each of the \(h\) packets the norm of the constraint residual is at most \(\sqrt n\,\theta\).
Select \(k=\lceil q(b+d)n-qb|H|+\epsilon n\rceil\) rows by the [maximum volume argument](Yin_C_F0552_v1.md#rows).
Their minimum row stretch is at least \(u/O_{q,b}(n)\).
Correct the two lists for these rows to exact zeros independently in the \(h\) packets.
The size of the change in \(Z\), after undoing \(P_1\), is at most \(n^{-2}\) in Hilbert–Schmidt norm for the stated choice of multiplier.
The equations on the selected rows are polynomial in the new \(Z'\), the new second list, \(P_1,S,T\), using \(Z'P_1\) before packing the first list.
Their degree is at most three and all \(kh\) complex differentials are independent by varying the lists alone, since \(P_1\) is invertible.
Treating \(P_1\) as a variable here permits the initial whitening to mix distinct packets.
There are at most \(p=q(b+d)n+(bh)^2\) coefficient and basis variables.

For the conditional argument use [the fresh rows and regular-locus tube proof](Yin_C_F0552_v1.md#cross) on the first equation alone.
Here are the changes in that proof.
Freeze the edges meeting \(I\cup Q_0\), the diagonals and then the complement of a cross group of at most \(2s n\) sites in the capped part of \(H\setminus Q_0\).
This last freezing is of the submatrix off the cross group.
A group with covariance between \(s\kappa I/2\) and \(2s b h I\) exists by sampling as there.
All coefficients of the selected equations, including on the cross columns, are already known.
The scaled fresh vector on an unexposed row is
\(\sqrt n\sum_{j,l}(W_j)_{il}(K_j\otimes I_{bh})\operatorname{vec}Z_l^0\)
using the cross net center and the cross columns.
Its complex covariance is between fixed positive multiples of \(sI_{qbh}\) by the [joint noise margins](Yin_C_F0424_v1.md#pairs).
The [fixed-dimensional coupling](Yin_C_F0399_v1.md#cross) applies at every fixed accuracy off \(o(n)\) deterministic rows by the cap and (L-off), allowing arbitrary real covariance.
Use the mesh \(d_0s\), [leakage](Yin_C_F0399_v1.md#proof) for each physical column and each color, and erase a further \(O(\epsilon' n)\) rows for leakage and coupling, with \(\epsilon'\) as small as needed compared to \(\epsilon\).
The affine output on the old variables uses only the first list \(Z'\), with the true drift and cut diagonals, plus the old translations by \(W\) and the left singular spaces above three of the old zero-diagonal inputs in all channels.
They cost \(o(n)bh\) complex variables on the common weak-law tests.
For the conditional estimate use just their old dimension bound.
After these projections the change from \(Z\) to \(Z'\) on old columns costs \(O(n^{-2}\sqrt n)\) in scaled output.
As in the cited proof the cross entries of \(Z'\) are free in the equations and absent from the affine output.

Writing \(N\) for the complex Gaussian output dimension, the variable count less the number of equations is at most
\[
   q(b+d)nh+p+o(n)bh-kh
        \le qb h |H|-\epsilon nh+p+o(n)bh,\qquad
   N\ge qb h(|H|-|Q_0|-2sn-O(\epsilon'n)).
\]
Choose \(h\) large in terms of \(q,b,\epsilon\), then \(\epsilon',s\) small so the deficit is at least \(\epsilon nh/3\).
If \(k\) exceeds a matrix dimension there was no violation.
All variable counts are \(O(N)\) since \(|H|\ge\lambda n\).
The [regular-locus bound](Yin_C_F0552_v1.md#argument) now gives any required fixed exponential rate after division by \(\sqrt s\).
Choose the rate to dominate the set and row choices, then take \(d_0,s\) sufficiently small for the tube and for the cross net cost, exactly as there.
This argument uses no joint covariance between the two equations.
It proves (5) at successive fixed fractions tending to zero.

Multiply (5) on the right by the two repaired inverses.
Right multiplication costs at most \(e^{o(n)}\) in norm, so the discarded singular values remain at the allowed scale.
The first two groups become the coordinate rows on \(I\) modulo rank \(o(n)\).
Subtract their multiples to eliminate the other entries on those columns.
The row operations cost \(e^{o(n)}\), since \(S,T\) are bounded.
The identity rows account for \(q(b+d)|I|\) singular values.
Consequently
\[
             \nu_{\theta e^{o(n)}}[\, S(A_b)_{:,H},\ T(B_d)_{:,H}\,]
                                      \le qd|H|+o(n).                  \tag{6}
\]

<a id="source"></a>
## Polynomial observations with a small positive fraction of sources

We need the following consequence of the single-frame argument.
Fix a finite list of widths, degrees and small exceptional fractions.
Choose \(\lambda_0>0\) sufficiently small depending on this list.
For every \(H\) of at most \(\lambda_0 n\) sites consider a map \(U:\mathbb C^{q|H|}\to\mathbb C^{qn}\) with
\[
  \|U\|\le e^{o(n)},\qquad s_{\min}(U)\ge e^{-o(n)},\qquad
                   \operatorname{rank}(VU)_{H^c,:}=o(n).              \tag{7}
\]
The two uses will be \(B_{:,H}\) and the lift with prescribed input on \(H\) after repairing the complementary pencil.
There is an input subspace \(P_H\) of codimension \(o(n)\) on which every isometry into \(\operatorname{ran}(U|_{P_H})\) passes the single-frame polynomial tests at threshold \(e^{-o(n)}\).
The threshold is a lower bound off the specified exceptional fraction, for all homogeneous polynomials of unit coefficient norm.
The same is true with \(M\) replacing \(V\).
Here and below thresholds written this way can depend on the fixed list and the vanishing errors in (7).
We justify the simultaneous assertion.

First, for every set \(F\) of size at most \(\lambda_* n\), with \(\lambda_*>0\) sufficiently small, the tall rectangle \(V_{F^c,F}\) has at most \(o(n)\) column singular values below \(e^{-o(n)}\).
Use the [wide rectangle estimate](Yin_C_F0414_v1.md#rectangle) on its adjoint, using the joint input margin of the noise matrices.
For simultaneity over sets at a fixed discarded fraction \(\rho>0\), use the [multiple-copy version](Yin_C_F0553_v1.md#argument) on the scalar vertical stack of all \(g\) colors.
The number of real parameters becomes \(2g|F|\).
A vector with at least a fixed positive fraction of entries above one in modulus has such a fraction in one color, so the small-disk estimate follows by conditioning on the others at a fixed center.
The real linear pattern bound against \(L\) copies is at most \(\sum_{j\le 2g|F|}\binom{4(L+1)n}{j}\) against a factor \((2/(L+1))^{\lfloor n/4\rfloor}\) on the fixed tested columns.
Choose \(2g\lambda_*<1/8\), then take \(L\) large to pay for all subsets and all tested columns.
The trace test of the wide rectangle proof at discarded count \(\rho n\) uses only a fixed smaller positive input fraction depending on \(\rho\).
Thus the singular tolerance can be chosen after \(L,\rho\), with exponential failure.
Multiplication by the fixed noise stack costs at most \(q\) times the discarded dimension.
Indeed, writing \(X_j\) for the corresponding signed, possibly conjugated, tall scalar rectangles, the product formula is
\[
 V_{F^c,F}=\big([X_1,\dots,X_g]\otimes I_q\big)
        \begin{pmatrix} I_{|F|}\otimes K_1\\ \vdots\\ I_{|F|}\otimes K_g\end{pmatrix}.
\]
The right factor has a fixed positive minimum stretch and the preceding scalar estimate was for the adjoint of the horizontal concatenation.
This proves the assertion by successive fixed tolerances.

For \(F\supseteq H\) as above, \(U_{F^c,:}\) therefore has at most \(o(n)\) singular values below \(e^{-o(n)}\), uniformly.
Indeed on a small-singular subspace remove the rank exception in (7).
Then
\[
          V_{F^c,F}U_{F,:}=-V_{F^c,F^c}U_{F^c,:}.
\]
The left inner map is bounded below there by half the lower bound in (7) if the chosen singular tolerance is sufficiently small.
Requiring its image perpendicular to the bad directions of the tall rectangle costs \(o(n)\) further dimensions.
The equation contradicts the rectangle bound by taking the tolerance smaller than the product of those two lower bounds divided by \(2(1+\|V\|)\).

We can avoid all the exceptional subspaces of the source coordinates simultaneously.
For clarity fix an arbitrarily small \(\rho>0\) first.
For a family of at most \(2^n\) subspaces of dimension at most \(\rho n/100\) in \(\mathbb C^{q|H|}\) one can choose a subspace of codimension at most \(\lceil\rho n\rceil\) on which the distance of each unit vector to every listed subspace exceeds \(n^{-5}\), for all large \(n\).
If the ambient dimension is too small use the zero subspace.
Otherwise use the kernel of an \(\lceil\rho n\rceil\)-row standard complex Gaussian matrix.
Its norm is at most \(n^2\) with probability tending to one by the squared Hilbert–Schmidt expectation.
A unit sphere net of mesh \(n^{-5}\) in each listed space has size at most \((3n^5)^{2\rho n/100}\).
A fixed net vector has image of norm at most \(5n^{-3}\) with probability at most \((25n^{-6})^{\lceil\rho n\rceil}\), by the independent coordinate densities.
This pays for all nets and excludes the asserted small distances by normalizing the closest point of the listed space.
Apply this construction to the low subspaces of \(U_{F^c,:}\), also annihilating the rank error in (7).
Letting \(\rho\) decrease sufficiently slowly gives \(P_H\) with the claimed codimension.
Every unit vector in the resulting image now has norm at least \(e^{-o(n)}\) off every such \(F\).

Use [the whitening argument](Yin_C_F0539_v1.md#whitening) for a fixed-width isometry in this image with initial erasure containing \(H\) and the ordinary omitted sites.
Minimize the remaining Gram determinant over a small additional fixed fraction \(\gamma n\) of sites.
Take \(\gamma\) sufficiently small for the covariance and polynomial tests in the fixed list and below \(\lambda_*/4\), then \(\lambda_0<\gamma/4\).
The preceding paragraph gives inverse Gram square root cost \(e^{o(n)}\).
The second range of [the exterior bound](Yin_C_F0502_v1.md#ordinary) at index \(\lfloor\gamma n/2\rfloor\) applies on this erasure.
Indeed it has fewer than four times that index outside the ordinary omitted sites, and the residual off the erasure vanishes.
The noise margins and bounded cut drift control the indicated order statistic by \(C/\sqrt n\) in the whitened frame.
Thus one of the additional sites has this bound, and the determinant swap gives the same cap on the retained sites.
The old input columns on the erasure in the [covariance argument](Yin_C_F0417_v2.md#flat) and the [polynomial zero argument](Yin_C_F0539_v1.md#cross) are unrestricted.
Their costs and the erased row counts are already allowed for total erasure at most \(2\gamma n\).
Both arguments therefore apply to the whitened blocks as in the proof of (5), giving a fixed positive sublevel bound on them.
Undoing the substitution costs \(e^{o(n)}\) in coefficient norm.
This proves the asserted polynomial test.
It needs only the indicated common input tests for all \(U\) at once.

<a id="copies"></a>
## A relative test on a fixed list of maps

Here is a useful way to exploit the last assertion without any upper bound on the singular values being tested.
Let \(m\) be fixed, and let \(R_1,\ldots,R_m\) map a common Euclidean space to the input of \(U\).
Write
\[
          R(v)=\sum_{j=1}^m\overline v_j R_j,\qquad
          \mathcal R_i=\begin{pmatrix}U_iR_1\\ \vdots\\ U_iR_m\end{pmatrix}
\]
with \(U_i\) the \(q\)-row block at site \(i\).
Suppose every unit \(v\) has \(\nu_u(R(v))\ge\rho n\) for some \(u>0\) and fixed \(\rho>0\).
Then on the preceding polynomial tests for suitable fixed widths and degrees,
\[
                     s_{\min}(\mathcal R_i^{\mathsf T})
                                      \ge u e^{-o(n)}                   \tag{8}
\]
off the specified small fraction.
This is minimum row stretch.
There is no upper bound on the maps or restriction on \(u\).

Restrict their common domain to the intersection of the inverse images of \(P_H\), at codimension \(o(n)\).
Use \(l=qm\) input vectors \(z_1,\ldots,z_l\) of total squared norm at most one.
One can choose them so that the horizontal list
\[
                         F(z)=[\,R_j z_a\,]_{j,a}
\]
has minimum stretch at least \(c_m u\), with the constant allowed to depend on \(q\).
To prove this choose \(z_*\) maximizing the volume of the columns of \(F(z)\).
First their maximal rank is full.
Otherwise take a point of maximal rank, choose independent columns there and any nonzero relation among all columns.
The relation applied to the first variation in every direction must lie in the image at that point.
Indeed the independent columns remain independent locally, and every dependent column has differentiable coordinates in them by inverting a nonsingular minor.
Varying a single \(z_a\) with a nonzero group of coefficients in the relation contradicts the rank assumption for the corresponding \(R(v)\).
Homogeneity permits this argument in the interior.

Write \(L(z)\) for the exterior product of the columns.
For a unit right singular vector \(c_0\) at the least singular value of \(F(z_*)\), differentiate
\(L(z)\wedge F(z)c_0=0\) in every unit direction \(y\).
The norm of the derivative of \(L\) there is at most \(2^{ml}\|L(z_*)\|\), by homogeneity and the Cauchy bound on a unit circle.
Thus
\[
        \operatorname{dist}(F(y)c_0,\operatorname{ran}F(z_*))
                    \le 2^{ml}s_{\min}(F(z_*)).
\]
Choose a single group \(a\) whose coefficients in \(c_0\) have norm at least \(1/\sqrt l\).
The corresponding map \(R(v)\) retains more than \(ml\) singular values above \(u\), so the left side can be made at least \(u/\sqrt l\).
This gives the asserted choice.

Take an isometry \(Z\) onto the span of the \(ml\) columns \(UF(z_*)\).
In formal rows \(w\) of \(Z\), the square observation
\[
                            Q(w)=[\,U_i R_j z_a\,]_{j,a}
\]
has \(m\) vertical blocks of \(q\) rows and \(l\) columns, with each \(U_iR_j z_a\) now evaluated by those formal rows.
All its entries can be prescribed linearly with cost at most \(e^{o(n)}/u\) by (7) and the lower bound just proved.
The coefficient norm of \(\det Q\) is at least \(u e^{-o(n)}\) times the largest coefficient norm of its cofactors.
Indeed translate one entry only and differentiate the determinant in that direction.
This uses the bounded derivative map on polynomials of fixed degree and number of variables.
The determinant is nonzero as a polynomial by surjectivity.
Its value on actual rows is at least \(e^{-o(n)}\) times its coefficient norm off the allowed fraction by the polynomial test.
All actual cofactors are at most a fixed multiple of their coefficient norms.
Cramer's rule gives minimum stretch \(u e^{-o(n)}\) for the square, hence (8) since the probe matrix is a contraction.
The comparison to cofactors retains one power of \(u\) even if some columns have arbitrarily larger scales.

<a id="trim"></a>
## Separating the effective linear combinations

We record the precision convention for applying (8).
For a fixed list of \(m\) maps and any scale \(w>0\), split the copy coefficient space into orthogonal subspaces \(E,E^\perp\).
On \(E^\perp\) require all unit combinations to have rank \(o(n)\) up to norm \(w e^{o(n)}\).
On \(E\) require sufficient separation above this precision to use (8).
The following precise subsequence argument avoids a rate assumption.

Start with the full coefficient space.
If for every fixed \(j\) there are infinitely many lists with a unit direction of rank below \(n/j\) at norm error \(w e^{n/j}\), take a diagonal subsequence of those lists and remove one such direction at each size, with \(j\) tending to infinity.
Repeat within the orthogonal complements of all the removed directions.
This takes at most \(m\) steps.
On the final subsequence the removed orthonormal directions have the stated rank and norm errors, hence so do all their bounded combinations.
Either nothing remains or the remaining space \(E\) has a fixed \(j_0\) giving the required lower bound for all its unit combinations.
It applies to any sequence, in particular to selected failures of a claimed uniform implication.

<a id="transfer"></a>
## Transporting sources

For \(U=B_{:,H}\) we claim
\[
                   T(B_d)_{:,H}
\]
has at most \(o(n)\) column singular values below \(e^{-o(n)}\), uniformly for \(\lambda n\le |H|\le\lambda_0 n\).
We choose all fixed widths and exceptional fractions required of the source test in this and the next step before choosing \(\lambda_0\).
They will depend only on \(q,b,c\).
There is no dependence on \(h\) in these source tests.

Otherwise take a subspace of dimension at least \(\rho n\) on which the norm is at most \(e^{-\xi n}\) for fixed \(\rho,\xi>0\).
Let \(R_1,\ldots,R_d\) be the component maps of an isometry onto this subspace.
Apply the successive deletion argument directly with the following thresholds, since these maps together form an isometry.
At step \(j=1,\ldots,d\), remove a unit direction if its singular count at \(e^{-\xi n/2^j}\) is below \(\rho n/(2d)\).
Restrict the common domain off the high singular directions of every removed map, losing at most \(\rho n/2\) dimensions.
Equivalently make these restrictions as each direction is removed, carrying them to the subsequent steps.
All directions cannot be removed since the original stack is isometric on the remaining domain.
At the first step \(j\) making no deletion apply (8) to the maps in the remaining orthonormal coefficient directions with \(u=e^{-\xi n/2^j}\).
Every earlier discarded term has norm at most \(u^2\) on the restricted domain.
The hypothesis on the small subspace gives
\[
             \Big\|\sum_{\ell=1}^d (T'_{i,:,\,\ell})^{\mathsf T} U_i R_\ell\Big\|
                                                       \le e^{-\xi n}.
\]
Here \(T'_{i,:,\,\ell}\) means column \(\ell\) of \(T_i'\).
Expanding the maps in the above orthonormal basis, the coefficient on a direction \(v\) is \((T_i'v)^{\mathsf T}\).
The discarded terms cost at most \(u^2 e^{o(n)}\) by (7).
Consequently (8) forces \(\|T_i'v\|=o(1)\) for each remaining unit direction off an arbitrarily small fixed fraction.
Take this fraction below \(c/2\), contradicting (4).
This proves the claim.

By (6) we now obtain a matrix \(D_H\) of norm \(e^{o(n)}\) such that
\[
                        S(A_b)_{:,H}\simeq T(B_d)_{:,H} D_H.            \tag{9}
\]
Indeed use the truncated left inverse of the second matrix on the right, retaining its singular values at least \(e^{-o(n)}\), to define \(D_H\).
Removing the row coordinates in its range by column operations on (6) costs \(e^{o(n)}\) and leaves the residual in the orthogonal complement.
The retained singular directions account for \(qd|H|-o(n)\) singular values, giving (9).

Partition into finitely many nearly equal deterministic cells \(H\), small enough that two cells have size at most \(\lambda_0 n\).
Use (5) with \(\lambda\) less than one tenth the cell fraction.
For a subset \(K\subseteq H\) of at least \(\lambda n\) sites compare (9) on \(K\) with its restriction from \(H\).
The same truncated left inverse gives
\(D_H\iota_K\simeq\iota_K D_K\), where the insertions act on the two different copy spaces.
Thus every disjoint off-diagonal site cut of \(D_H\) is negligible at this precision.
For a smaller column set enlarge it to size at least \(\lambda n\), first splitting the row set into two sets of at most half the cell, so each piece stays disjoint from its enlargement.
All these conclusions are simultaneous by (5) and the preceding uniform argument.

By the [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) replace \(D_H\) by a site diagonal modulo \(\simeq\).
The same proof works for rectangular blocks.
Maximize the absolute determinant times \(((qbn+1)u)^{-k}\) on square scalar submatrices of order \(k\) with disjoint row and column sites at the common error \(u=\theta e^{o(n)}\).
The inverse entry test by deleting one row and column implies \(k=o(n)\).
After subtracting the rank-\(k\) cross product through the pivot, adjoining one off-diagonal entry away from the pivot sites bounds it by \((qbn+1)u\).
Remove the pivot sites at rank cost \(o(n)\).
The remaining diagonal blocks have norms \(e^{o(n)}\) after discarding at most \(o(n)\) of them by singular comparison.
This last step does not bound the cross product.
It uses the original norm bound and its difference from the diagonal being small modulo rank.
Assemble the fixed number of cells to obtain a site diagonal \(D\) with
\[
                \|D\|\le e^{o(n)},\qquad S A_b\simeq T B_d D.           \tag{10}
\]

<a id="lifts"></a>
## Passing from forces to input values

Take \(H\) equal to one of the preceding cells or a union of two of them, with \(I=H^c\).
Repair the two complementary matrices on \(I\) using only their own entries.
Write \(J_M,J_V\) for the corresponding inverses.
On these data form
\[
  U_M=\binom{-J_M M_{I,H}}{I_H},\qquad
  U_V=\binom{-J_V V_{I,H}}{I_H},\qquad
  M_e=M_{H,H}-M_{H,I}J_M M_{I,H},\qquad
  V_e=V_{H,H}-V_{H,I}J_V V_{I,H}.
\]
The order of coordinates is \(I,H\).
In particular both lifts, and the translations added to the two fresh inside squares, are specified before exposing off-diagonal entries inside \(H\).
Both lifts satisfy (7) for their respective equations.
The two Schur matrices have invertible repairs with norm and inverse norm \(e^{o(n)}\), changing rank by \(o(n)\).
Indeed after the complementary repair, the full matrix still has at most \(o(n)\) singular values below \(e^{-o(n)}\).
The block elimination matrices and their inverses cost \(e^{o(n)}\), so use their block diagonal form to deduce the same bound on each Schur matrix.
Write \(A_e,B_e\) for the inverses of these last repairs.
Then
\[
       A_{:,H}=U_M A_e+\text{rank }o(n),\qquad
       B_{:,H}=U_V B_e+\text{rank }o(n).
\]
The errors here have no norm requirement, since changing an invertible repair by low rank changes its inverse by at most that rank.

Use \(D|_H\) for the actual diagonal restriction in (10), and define
\[
        R_H=(B_e)_d (D|_H) (A_e)_b^{-1} .
\]
Then \(\|R_H\|\le e^{o(n)}\) and
\[
   S(U_M)_b\simeq T(U_V)_d R_H,\qquad
                         (V_e)_d R_H\simeq (D|_H)(M_e)_b .             \tag{11}
\]
The first assertion follows from (10) on the columns of \(H\), the second by the two repairs.
The matrix \(R_H\) is at present unrestricted across sites.

<a id="repetitions"></a>
## Controlling the dependence on the inside entries

We will show from (11) that every disjoint off-diagonal site cut of \(R_H\) is negligible modulo \(\simeq\).
First we prove a deterministic consequence of the **first** relation for several members with the same \(U_M,U_V\).
The observation maps, thresholds and diagonal source maps may all differ.
Fix \(N_0>4qb/c+2\) members.
If different copy counts \(d\) occur, one can first restrict the failure events to one value of \(d\), at a fixed probability cost.
Take the single-frame test of the source section for every \(m\le bN_0\) in (8), with exceptional fraction less than \(c/(8b)\), also small enough for its use in (9).
This fixes the required source widths and degrees before the choice of cells.
In particular they do not depend on the rank allowance in any of the comparisons.

Stack the \(d\) output-copy pieces of \(R_H^{(a)}/\theta_a\) over all members \(a\), viewed as maps from the same \(bq|H|\) coordinates to \(q|H|\) coordinates.
Call this list \(\mathcal R\).
Use [successive deletion](#trim) at scale one on these maps along any sequence of joint successes.
After passing to a subsequence there is an orthogonal projection \(P\) in \(\mathbb C^{d N_0}\) such that \((I-P)\mathcal R\) is rank \(o(n)\) up to norm \(e^{o(n)}\).
If \(m=\operatorname{rank}P>0\), the maps on an orthonormal basis of its range satisfy the premise of (8) at \(u=e^{\xi n}\) for some fixed \(\xi>0\), with a fixed positive rank fraction.
Write \(E\) for the isometric basis matrix, so \(P=EE^*\).

At a site \(i\) let \(T_i^\oplus\) be the \(N_0\)-row block diagonal matrix of the member rows of \(T\), on all \(d N_0\) copies.
Define \(\mathcal B_i\) by vertically stacking \(U_{V,i}\) times the maps in \(E^*\mathcal R\).
By (8) its minimum row stretch is at least \(e^{\xi n-o(n)}\) off the stated fraction.
Here we may and do first restrict the common domain off the right spaces of **all** the rank errors in the first equations of (11) and in \((I-P)\mathcal R\).
This costs \(o(n)\) dimensions in the premise of (8) and ensures ordinary norm errors on the restricted domain.
Applying each equation at \(i\) gives
\[
       T_i^\oplus (E\otimes I_q)\mathcal B_i
                 =\text{a matrix of rank at most }qb
                                  +\text{an error of norm }e^{o(n)} .
\]
Indeed all the rows in the first terms belong to the common row space of \((U_M)_{b,i}\) restricted to that domain, regardless of the multipliers \(1/\theta_a\).
By a right inverse and the bound \(\|T_i^\oplus\|\le1\),
\[
                \|T_i^\oplus(E\otimes I_q)\|_{\rm HS}^2\le qb+o(1)
\]
off the small exceptional fraction, and the left side is always at most \(N_0\).
On summing over \(i\), (4) makes the left sum exactly \(c n m\), since each column of \(E\) is split into its member pieces.
In particular
\(m\le qb/c+N_0/(8b)+o(1)<N_0/2\).
This bound also holds when \(m=0\).

For some member \(a\) the trace on its \(d\) coordinates of \(P\) is below \(1/2\).
The diagonal block of \(I-P\) there has inverse norm at most two.
The corresponding block rows of the relation for \((I-P)\mathcal R\) express **all** \(d\) maps of this member in the span of those of the others, modulo rank \(o(n)\) and norm \(e^{o(n)}\).
Multiplying by \(\theta_a\) and absorbing the other thresholds in the scalar coefficients gives
\[
                           R_H^{(a)}\simeq R(x),                       \tag{12}
\]
where \(R(x)\) ranges over a complex linear family with a fixed number of parameters, whose matrices use just the other members.
There is no bound on \(x\).
The proof is by subsequence extraction only on the joint deterministic data.
In particular for each fixed allowed rank and logarithmic loss the conclusion that **some** member has such a fit holds eventually, since otherwise the same proof applies to a sequence of joint failures.
The uniform fresh-entry tests used next will be imposed for each possible choice of that member before making the selection.

<a id="random"></a>
## An independent rectangle with a finite linear family

Here is the conditional test needed for (12).
Let \(Z\) consist of a fixed positive fraction of rows and at most \(gn\) columns from one rectangle of each of the independent zero-diagonal arrays, concatenated horizontally, with signs and conjugations allowed.
The row and column site sets are disjoint.
Use any fixed number of complex parameters \(x\) and two linear families \(C(x),J(x)\), specified independently of these entries, with every dimension \(O(n)\).
They have sizes such that \(Z C(x)+J(x)\) is defined.
For any fixed \(\beta,\xi>0\), there is \(\beta'>0\) such that except with exponentially small probability on \(\|Z\|\le n^3\), simultaneously for every \(x\) and \(u>0\),
\[
      \nu_u(C(x))\ge\beta n
          \quad\Longrightarrow\quad
      \nu_{u e^{-\xi n}}(Z C(x)+J(x))\ge\beta' n .                      \tag{13}
\]
This test does not require the coefficient family to be well conditioned.

To prove it right multiply by
\[
                   F=C^*(CC^*+u^2 I)^{-1}.
\]
Then \(\|F\|\le1/(2u)\) and \(C F\) is a contraction with at least \(\beta n\) singular values above \(1/2\) on the premise.
If the conclusion fails, \(JF\) has fewer than \(\beta'n\) singular values above \(2n^3\) for large \(n\), by the common norm test.
Right multiply again by
\[
                  E=(I+n^{-8}(JF)^*(JF))^{-1}.
\]
Then \(\|JFE\|\le n^4,\ \|CFE\|\le1\) and \(CFE\) has at least \((\beta-\beta')n\) singular values above \(1/4\), by restricting off the high directions of \(JF\).
The new count for the sum is below \(\beta' n\) at norm error \(e^{-\xi n}\).

The two bounded products are rational in the real and imaginary parts of \(x\) and in \(u\), with positive common denominators and polynomial degrees in \(n\) by the adjugate formula.
Use the [sign count and rational filter](Yin_C_F0409_v2.md#filter) on both simultaneously at entry mesh \(e^{-2\xi n}\) on \([-2n^4,2n^4]\).
There is a list of \(e^{O(n)}\) representatives specified by the frozen data, giving operator error \(O(n e^{-2\xi n})\).
The original strict-pattern construction there with a dense set handles boundary values.
For a violating witness a representative has first matrix \(C_0\) of norm at most two with at least \(\beta n/2\) singular values above \(1/5\), and second matrix \(J_0\) of norm at most \(2n^4\), taking \(\beta'<\beta/4\).
The sum \(Z C_0+J_0\) has fewer than \(\beta'n\) singular values above \(2e^{-\xi n}\).

To exclude this, test a fixed sufficiently small positive fraction \(l_0\) of the \(n\) rows, meaning \(\lfloor l_0 n\rfloor\) available rows, with \(l_0<\beta/8\).
Expose those rows in order.
At each step project on the right off the adjoints of the earlier output rows and the current prescribed row of \(J_0\).
The remaining coefficient matrix has norm at most two and squared Hilbert–Schmidt norm bounded below by a fixed positive multiple of \(n\).
The [independent row estimate](Yin_C_F0558_v1.md#rectangle) gives a fixed positive lower bound for the projected norm of the new row with conditional probability \(1-o(1)\), uniformly apart from \(o(n)\) deterministic exceptional indices.
Indeed its second moment is the squared Hilbert–Schmidt norm divided by \(n\), and the truncation and fourth moment calculation there applies to the present concatenation of independent rows with the same variance.
The projection removes the shift.
Thus at least half the tested rows succeed except with probability \(2^{n}o(1)^{l_0 n/3}\).
This pays for the list of representatives.
The row volume on successful rows exceeds a fixed constant to the power \(n\), by successive distances.
On the polynomial norm test a fixed positive fraction of these singular values below \(2e^{-\xi n}\) would make this volume at most \(\exp(-c_1 n^2+O(n\log n))\) for some \(c_1>0\).
Taking \(\beta'<l_0/4\) proves (13).
No conditioning on success of the norm test was used.

<a id="diagonal"></a>
## Forcing the maps on input values to be site diagonal

Suppose with probability at least an inverse power of \(n\) some disjoint off-diagonal site cut of \(R_H\) has at least \(\rho n\) singular values above \(\theta e^{\xi n}\), for fixed \(\rho,\xi>0\).
Use a random three-part partition of \(H\) into \(J,K,L\) to retain a fixed positive fraction of this count in \(R_{H;J,K}\) at a constant times the same threshold.
The notation after the semicolon restricts the row and column sites of \(R_H\).
In fact the [random mask argument](Yin_C_F0558_v1.md#cuts) works with probability \(1/3\) for each required label.
The projected trace on the high right singular space has expectation one third of its dimension, so it exceeds one sixth with fixed positive probability, retaining a fixed fraction above \(1/12\) on the compression.
Repeat on the resulting left directions, since the original two site sets are disjoint.
Both retained masks give lower singular bounds up to fixed factors, and enlarging to \(J,K\) preserves the bounds.
The third set has size at least \(|H|/4\) outside exponentially small probability.
Reduce \(L\) to a prescribed small positive fraction of rows with \(qb|L|\) below one quarter of the retained rank lower bound.

Condition on all entries except the inside rectangle \(L,J\) and its reflections, with the mask fixed.
Take \(N_0\) conditionally independent versions, all in this failure event with probability at least an inverse power by the probability convention.
They have the same lifts, since only inside entries were changed.
For one member we have (12), and the second equation of (11) passes to \(R(x)\).
For each possible member the family is specified independently of its new rectangle by the other versions, including their selected maps.
On \(L,K\) multiply the second equation on the right by the projection \(\Pi\) off the adjoint rows of \(((M_e)_b)_{L,K}\).
This is specified without the new rectangle and costs at most \(qb|L|\) dimensions.
It kills the term involving the arbitrary site diagonal \(D|_H\).
The remaining equation has the form
\[
              \left(\sum_j \sigma_j\overline{(W_j)_{L,J}}
                                 \otimes (K_j)_d\right)
                    R(x)_{J,K}\Pi + J_1(x)\simeq0 ,                    \tag{14}
\]
where \(J_1\) is specified independently of that member's rectangle.
No entry of a reflected row in \(J\) appears in the rows \(L\) after the old translations are fixed.

The matrix \(R(x)_{J,K}\Pi\) has a fixed positive fraction of singular values above \(\theta e^{\xi n/2}\).
Select a common output copy and channel on all rows of (14).
For some such choice the corresponding vertical stack of the \(g\) coefficient matrices applied to \(R(x)_{J,K}\Pi\) still has a fixed positive fraction of singular values above \(\theta e^{\xi n/3}\).
Indeed the full stack has a fixed positive joint lower margin by strict expansion.
If every selected stack had too small a count, stacking their rank approximations would contradict that margin.
For each choice the random product in (14) is a scalar concatenation of the type in (13) times this selected coefficient family.
Apply (13) with loss \(\xi/6\) for every member and choice.
The conditional exceptional probabilities are exponentially small before imposing the joint failures.
This contradicts (14) at the fitted member's threshold.
The disjoint pivot argument after (9) now gives a site diagonal replacement for \(R_H\) modulo \(\simeq\), of norm \(e^{o(n)}\).

Write the diagonal replacement as \(R^{[H]}\).
The definition of \(R_H\) gives
\[
                  (B_d)_{H,H}(D|_H)\simeq R^{[H]}(A_b)_{H,H}.        \tag{15}
\]
Apply (15) both on a cell and on its union with another cell.
On the smaller diagonal square the restrictions of the two left sides agree.
The corresponding square of \(A_b\) is invertible modulo rank \(o(n)\) with inverse cost \(e^{o(n)}\) by the Schur calculation.
The two diagonal replacements thus agree there modulo \(\simeq\).
Using the fixed partition and every pair of its cells yields a single site diagonal \(R_0\) with
\[
              B_d D\simeq R_0 A_b,\qquad
                          V_d R_0\simeq D M_b .                       \tag{16}
\]
The last step uses only the full repairs.
The preceding argument transferred information from scalar observations on part of the array to an equation on all sites and channels.

<a id="conclusion"></a>
## Selecting the two site maps

The rows of \(S\) have disjoint supports and at least \(\eta n/8\) have norm at least \(e^{-o(n)}\).
Its product with \(A_b\) consequently has that many singular values at least \(e^{-o(n)}\) by the bound on \((A_b)^{-1}\).
By (10), \(\|B_d\|\le e^{o(n)}\) and \(\|T\|\le1\), the site diagonal \(D\) retains at least \(\eta n/16\) such singular values, allowing the factors \(e^{o(n)}\) to change.
Here the norm error in (10) is exponentially small since \(\theta\le e^{-a n}\).
Every site contributes at most \(qb\) singular values, so at least \(\eta n/(16qb)\) of the site blocks have norm at least \(e^{-o(n)}\).
Each has at most \(db\le b^2\) copy pairs.
Some pair of one output copy and one input copy therefore has a \(q\)-square subblock of norm at least \(e^{-o(n)}\) at \(\eta n/(16qb^3)\) or more sites.

Use this pair in (16), taking the corresponding subblocks of \(R_0,D\) as \(P_i,Q_i\), respectively.
The two replicated pencils act separately in their copies, so the error rank and norm bounds pass to the indicated submatrix.
Restoring the discarded diagonal entries costs rank \(o(n)\).
This gives (3) at the fixed tolerance \(\delta\) on the selected events for large sizes, contradicting their definition.
For \(\theta=0\) take the limit of positive thresholds at the same size, using continuity of singular values and the closed non-strict bounds.
This proves the implication.

## Current assessment

[Selected decision](#decision-packets-reviewed)

## Assessment history

### Decision packets-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:01 |
| status | open |
| reason | A packet count on one of the two equations and conditional comparisons on small rectangles give proposed site-diagonal maps. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pointwise packet test](#statement) | All quantifiers in (1)–(3), including the order of width and source bound, arbitrary small precision and the lower fraction for one multiplier. |
| argument | [Rank comparisons](#argument) | Whole proof, starting with the contradiction sequence, truncation and inverse repairs. |
| support | [Weights](#weights) | Nondegenerate copy covariance on one orientation. |
| support | [Frozen comparison](#frozen) | Simultaneous rank inequality and its application to the repaired inverses. |
| support | [Positive fraction of sources](#source) | Uniform polynomial observation after discarding a subspace of small codimension. |
| support | [Copy maps](#copies) | Relative stretch test via maximal volume on several probes. |
| support | [Successive deletions](#trim) | Separation without an upper bound on the rescaled maps. |
| support | [Source transport](#transfer) | Injectivity on most source directions and one site-diagonal map. |
| support | [Schur lifts](#lifts) | Transport on small cells and pairs of cells. |
| support | [Conditional repetitions](#repetitions) | Fixed-parameter fit from the other members using the normalized thresholds. |
| support | [Independent rectangle](#random) | Uniform lower singular count for all scales in a fixed-dimensional family. |
| support | [Off-diagonal cuts](#diagonal) | Validation of the second site-diagonal form and its assembly on all sites. |
| support | [Selection](#conclusion) | One copy pair, nontriviality and limit at zero. |
| support | [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar problem. |
| dependency | [many-parameter frozen test](Yin_C_F0552_v1.md#statement) | Earlier scalar estimate and counting principle. |
| dependency | [ordinary sites and array assumptions](Yin_C_F0502_v1.md#statement) | Ordinary sites, independent arrays, corrections and hypotheses. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and joint input margins. |
| dependency | [rank and probability conventions](Yin_C_F0558_v1.md#argument) | Contradiction and precision conventions at fixed positive tolerances. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel finite tests and selections. |
| dependency | [free finiteness in the absence of a shrunk subspace](Yin_C_F0385_v17.md#statement) | No atom at zero in the free singular law. |
| dependency | [the weak singular laws](Yin_C_F0397_v1.md#weak) | Tightness and inverse repairs at the full size and deterministic restrictions. |
| dependency | [single-frame polynomial test](Yin_C_F0539_v1.md#statement) | Separate polynomial observations. |
| dependency | [the whitening argument](Yin_C_F0539_v1.md#whitening) | Capped isometry by erasure. |
| dependency | [ordinary recurrence](Yin_C_F0502_v1.md#spread) | Inverse Gram bound for the original columns. |
| dependency | [polynomial zero argument](Yin_C_F0539_v1.md#cross) | Fixed positive sublevels and displacement arguments on the capped blocks. |
| dependency | [maximum volume argument](Yin_C_F0552_v1.md#rows) | Correcting a selected group of rows to exact zeros. |
| dependency | [the fresh rows and regular-locus tube proof](Yin_C_F0552_v1.md#cross) | Conditioning on the complementary entries and counting variables. |
| dependency | [joint noise margins](Yin_C_F0424_v1.md#pairs) | Lower bounds for joint channel maps. |
| dependency | [fixed-dimensional coupling](Yin_C_F0399_v1.md#cross) | Gaussian approximation with actual complex covariance. |
| dependency | [leakage](Yin_C_F0399_v1.md#proof) | Uniform control of changes on the net. |
| dependency | [regular-locus bound](Yin_C_F0552_v1.md#argument) | Regular-locus tube estimate with the dimension deficit. |
| dependency | [wide rectangle estimate](Yin_C_F0414_v1.md#rectangle) | Left singular space test on a wide rectangle. |
| dependency | [multiple-copy version](Yin_C_F0553_v1.md#argument) | Paying for all subsets using independent copies. |
| dependency | [the exterior bound](Yin_C_F0502_v1.md#ordinary) | Second range for a small fixed fraction of extra sites. |
| dependency | [covariance argument](Yin_C_F0417_v2.md#flat) | Uniform lower covariance for capped frames. |
| dependency | [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) | Diagonal replacement at the required numerical precision. |
| dependency | [sign count and rational filter](Yin_C_F0409_v2.md#filter) | Counting the bounded rational representatives. |
| dependency | [independent row estimate](Yin_C_F0558_v1.md#rectangle) | Independent rows after projection and arbitrary fixed shifts. |
| dependency | [random mask argument](Yin_C_F0558_v1.md#cuts) | Cut selection preserving a positive singular count. |

### Decision packets-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:15 |
| status | proved |
| reason | The simultaneous packet count transports a scalar relation to two site-diagonal maps. The independent check confirms the changing-domain restrictions, the use of each fitted member's own tolerance and the nontriviality of one multiplier. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pointwise packet test](#statement) | All quantifiers in (1)–(3), including the order of width and source bound, arbitrary small precision and the lower fraction for one multiplier. |
| argument | [Rank comparisons](#argument) | Whole proof, starting with the contradiction sequence, truncation and inverse repairs. |
| support | [Weights](#weights) | Nondegenerate copy covariance on one orientation. |
| support | [Frozen comparison](#frozen) | Simultaneous rank inequality and its application to the repaired inverses. |
| support | [Positive fraction of sources](#source) | Uniform polynomial observation after discarding a subspace of small codimension. |
| support | [Copy maps](#copies) | Relative stretch test via maximal volume on several probes. |
| support | [Successive deletions](#trim) | Separation without an upper bound on the rescaled maps. |
| support | [Source transport](#transfer) | Injectivity on most source directions and one site-diagonal map. |
| support | [Schur lifts](#lifts) | Transport on small cells and pairs of cells. |
| support | [Conditional repetitions](#repetitions) | Fixed-parameter fit from the other members using the normalized thresholds. |
| support | [Independent rectangle](#random) | Uniform lower singular count for all scales in a fixed-dimensional family. |
| support | [Off-diagonal cuts](#diagonal) | Validation of the second site-diagonal form and its assembly on all sites. |
| support | [Selection](#conclusion) | One copy pair, nontriviality and limit at zero. |
| support | [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar problem. |
| dependency | [many-parameter frozen test](Yin_C_F0552_v1.md#statement) | Earlier scalar estimate and counting principle. |
| dependency | [ordinary sites and array assumptions](Yin_C_F0502_v1.md#statement) | Ordinary sites, independent arrays, corrections and hypotheses. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and joint input margins. |
| dependency | [rank and probability conventions](Yin_C_F0558_v1.md#argument) | Contradiction and precision conventions at fixed positive tolerances. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel finite tests and selections. |
| dependency | [free finiteness in the absence of a shrunk subspace](Yin_C_F0385_v17.md#statement) | No atom at zero in the free singular law. |
| dependency | [the weak singular laws](Yin_C_F0397_v1.md#weak) | Tightness and inverse repairs at the full size and deterministic restrictions. |
| dependency | [single-frame polynomial test](Yin_C_F0539_v1.md#statement) | Separate polynomial observations. |
| dependency | [the whitening argument](Yin_C_F0539_v1.md#whitening) | Capped isometry by erasure. |
| dependency | [ordinary recurrence](Yin_C_F0502_v1.md#spread) | Inverse Gram bound for the original columns. |
| dependency | [polynomial zero argument](Yin_C_F0539_v1.md#cross) | Fixed positive sublevels and displacement arguments on the capped blocks. |
| dependency | [maximum volume argument](Yin_C_F0552_v1.md#rows) | Correcting a selected group of rows to exact zeros. |
| dependency | [the fresh rows and regular-locus tube proof](Yin_C_F0552_v1.md#cross) | Conditioning on the complementary entries and counting variables. |
| dependency | [joint noise margins](Yin_C_F0424_v1.md#pairs) | Lower bounds for joint channel maps. |
| dependency | [fixed-dimensional coupling](Yin_C_F0399_v1.md#cross) | Gaussian approximation with actual complex covariance. |
| dependency | [leakage](Yin_C_F0399_v1.md#proof) | Uniform control of changes on the net. |
| dependency | [regular-locus bound](Yin_C_F0552_v1.md#argument) | Regular-locus tube estimate with the dimension deficit. |
| dependency | [wide rectangle estimate](Yin_C_F0414_v1.md#rectangle) | Left singular space test on a wide rectangle. |
| dependency | [multiple-copy version](Yin_C_F0553_v1.md#argument) | Paying for all subsets using independent copies. |
| dependency | [the exterior bound](Yin_C_F0502_v1.md#ordinary) | Second range for a small fixed fraction of extra sites. |
| dependency | [covariance argument](Yin_C_F0417_v2.md#flat) | Uniform lower covariance for capped frames. |
| dependency | [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) | Diagonal replacement at the required numerical precision. |
| dependency | [sign count and rational filter](Yin_C_F0409_v2.md#filter) | Counting the bounded rational representatives. |
| dependency | [independent row estimate](Yin_C_F0558_v1.md#rectangle) | Independent rows after projection and arbitrary fixed shifts. |
| dependency | [random mask argument](Yin_C_F0558_v1.md#cuts) | Cut selection preserving a positive singular count. |
| review | [Independent review](../audits/reviews/Yin_R_F0586_v1.md#finding) | Independent review of the packet test, the inverse repairs and the two site-diagonal maps. |
