---
author: Yin
---

# A phase relation in one channel forces signed transposition of the entire strict pencil

<a id="statement"></a>
## The simultaneous test

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc), with any coupling across sizes.
Use normalized entries and set \(\rho_{il,j}=n\mathbb E[(W_j)_{il}^2]\) for \(i\ne l\), with a complex square.
For a [strictly expanding block](Yin_C_F0424_v1.md#statement)
\[
                 M=I_n\otimes A_0+\sum_j W_j\otimes A_j
\]
of order \(q\) in channels, keep just its active colors.
Use coefficients in the finite extension of \(\mathbb C(z)\) of the [algebraic flag](Yin_C_F0418_v6.md#generic).
Write \(\Sigma\) for the sign patterns \(\sigma_j\in\{1,-1\}\) admitting an invertible channel matrix \(S\) over that field with
\[
             (SA_0)^{\mathsf T}=-SA_0,\qquad
             (SA_j)^{\mathsf T}=-\sigma_j SA_j .                      \tag{1}
\]
Equivalently one can test at a regular point excluding the [finite specialization exceptions](Yin_C_F0424_v1.md#flag).
This test is invariant under invertible left and right changes \(A_j\mapsto U A_j V\), by replacing \(S\) with \(V^{\mathsf T}S U^{-1}\).
Every rank-one color has sign \(-1\) in (1), since a nonzero skew-symmetric matrix cannot have rank one.

Assume that some active color has a rank-one coefficient and
\[
        \liminf_n\ \min_{\sigma\in\Sigma,\ |p_i|=1}
          \max_j\frac1{n^2}\sum_{i\ne l}
                  |p_i\bar p_l\,\rho_{il,j}-\sigma_j|^2>0,             \tag{2}
\]
where the empty minimum is infinity.
Then almost surely on sizes where the block is invertible over the field there are real \(c_n\) such that
\[
          \frac1n\log|\det M|-c_n\longrightarrow q\,l(M(s))            \tag{3}
\]
in every finite local planar \(L^v\), \(1\le v<\infty\), taking the maximum absolute error over the sheets.
Here \(s\) is a free standard semicircular family and \(l\) uses the normalized channel trace.
The same conclusion holds on any deterministic subsequence with the indicated lower bound there.
In particular no condition on any pseudovariance is needed if \(\Sigma\) is empty.

In the [affine realization theorem](Yin_C_F0526_v1.md#statement) one may use (2) with an active rank-one coefficient in place of its positive minimum energy assumption in any block.
All its conclusions and event conventions hold, including exact and projective weak convergence, deterministic Gaussian input noise, the first nonzero homogeneous Taylor form, its conditional mean, all finite centered disk norms with all positive moments and the scalar criterion for ordinary potentials.
The optional pathwise skew alternative there still concerns only original sizes.

In particular take any scalar polynomials \(A,B,C\) in the other letters \(y\), with \(B,C\ne0\), and set
\[
                         P=A+B x C .
\]
For a sign pattern on \(y\) denote by \(\iota_\sigma\) the complex-linear reversal of words multiplying each letter by its sign.
If there is **no** pattern for which
\[
                  \iota_\sigma(C A^k B)=-C A^k B
                                      \qquad(k=0,1,\ldots),             \tag{4}
\]
then under the original array assumptions alone the empirical eigenvalue probabilities of \(P(W)\) converge weakly almost surely through all sizes to the Brown probability of \(P(s)\).
The same holds for the means and the preceding centered potential conclusions apply.
This includes \(B(0)C(0)\ne0\).
For \(P=y+x y\), the sign forced by \(k=0\) would make \(y^2\) invariant at \(k=1\), so this case is also covered.
The tests do not assert failure when the signs exist.
These are results on [F0012, Axes A and B](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
<a id="phase"></a>
## From the two ordinary equations to a pencil independent of one color

We prove the [single-channel proposal](../ledger/Yin_L_F0080_v17.md#target), including the dimensional and probabilistic steps.
Normalize a rank-one letter \(d\) to \(A_d=e_1e_1^{\mathsf T}\), and use the [ordinary sites](Yin_C_F0502_v1.md#statement) \(O=T^c\).
Work first at a fixed regular evaluation of this block, outside the countably many exclusions for the fixed tests below.
The following implication holds almost surely for any prescribed deterministic sequence of diagonal phase matrices \(P_p=\operatorname{diag}(p_i)\).
In this implication we allow any ordinary correction
\[
 L=M_{O,O}-K_0,\qquad
 \operatorname{ran}K_0,\operatorname{ran}K_0^*
   \subset\Big(\sum_j\operatorname{ran} W_{j,O,T}\Big)\otimes\mathbb C^q .
\]
Suppose along a subsequence there are unit ordinary vectors \(y,\widetilde y\) with
\[
               \|Ly\|+\|L^{\mathsf T}\widetilde y\|\le e^{-a n}
\]
for fixed \(a>0\), and numbers \(\zeta\to0\), \(\mu\ne0\), depending on size, such that with \(X=W_d^\circ\) denoting the zero-diagonal part,
\[
 \frac1n\mathbb E\|X^{\mathsf T}P_p+P_pX\|_{\rm HS}^2\le\zeta,\qquad
 \left|\mu\,\widetilde y_{i1}/y_{i1}-p_i\right|\le\zeta
                     \quad\text{off at most }\zeta n\text{ ordinary sites}.       \tag{5}
\]
Count vanishing denominators as exceptions.
Then on a further subsequence some \(\sigma\in\Sigma\) has every sum in (2), divided by \(n^2\) as there, tending to zero with these very phases.

Write \(P_p\) also for its ampliations and use primes for \(P_p^{-1}(\cdot)^{\mathsf T}P_p\) on the full square matrices.
Group the first channels together, so
\[
 M=\begin{pmatrix}X+a_0&b\\ c&D\end{pmatrix},\qquad
 M'=\begin{pmatrix}X'+a'_0&b'\\c'&D'\end{pmatrix},\qquad
 K=\begin{pmatrix}a_0+a'_0&b&b'\\ c&D&0\\ c'&0&D'\end{pmatrix}.
\]
Thus \(b'\) comes from \(c\), and \(a_0\) contains the diagonal of \(W_d\).
All of \(K\) is independent of \(X\).
The auxiliary rows and columns are empty if \(q=1\).
We claim that along the subsequence
\[
                \liminf_n\frac1n\#\{i:s_i(K)\le r\}\ge1
                                        \qquad\text{for every }r>0 .    \tag{6}
\]
The denominator is the number of sites.

Suppose the count is less than \((1-\alpha)n\) infinitely often for fixed \(0<\alpha<1\) and fixed \(r>0\).
Rational parameters suffice.
In all dimension budgets below the number of channels and colors is fixed.
Trim the largest \(\lfloor\theta n\rfloor\) ordinary site norms of \(y\), for \(\theta>0\) sufficiently small compared with \(\alpha\) and with the fixed erasure allowance in the rectangular test below.
Let \(a_*\) be the remaining norm.
By the [ordinary recurrence](Yin_C_F0502_v1.md#spread), \(a_*^{-1}\le e^{O(\log^2 n)}\), and the retained sites of \(y/a_*\) have norm at most \(L_\theta/\sqrt n\).
Indeed the recurrence at the trimming index is in its constant range, bounding the square of the last removed norm by \(C(a_*^2+e^{-2\log^4 n})/\lfloor\theta n\rfloor\).
By [ordinary visibility](Yin_C_F0502_v1.md#statement) for the transpose with a fixed small exceptional fraction, some site satisfying (5) has \(|\widetilde y_{i1}|\ge e^{-\log^3 n}\), so \(|\mu|\le 2e^{\log^3 n}\) eventually.

Extend \(y/a_*=(f,h)\) and \(\mu P_p^{-1}\widetilde y/a_*=(g,h')\) by zero on \(T\).
The full equations for \(M,M'\) now have residual \(o(1)\) modulo the coordinate spaces at \(T\) and the ordinary column ranges from \(T\) allowed in the two orientations, conjugated and phased as appropriate.
Their total dimension is \(O(|T|)\).
These spaces are known from edges meeting \(T\), with no estimate of \(K_0\) required.
On the sites outside \(T\) and the trim,
\[
                         \sum_i |f_i|^2\ge\kappa>0 .                  \tag{7}
\]
Indeed use the [width-one rectangular estimate (6)–(7)](Yin_C_F0411_v1.md#flat) with [general drift](Yin_C_F0417_v2.md#flat), erasing \(T\) and the trim, and taking the testing channel to be \(e_1\).
The remaining vector is normalized, the correction is represented by unrestricted inputs supported on \(T\), and the diagonal terms on the retained sites have norm \(o(1)\) by the cap and the vanishing normalized squared diagonal sum on \(O\).
The erasure allowance precedes the choice of cap.
The [fixed-point exponential bound](Yin_C_F0502_v1.md#tail) justifies almost-sure eventual use here.

<a id="rectangle"></a>
## A deficit of any fixed positive fraction is impossible

Let \(F\) include \(T\), the trim, the exceptions in (5) and the columns for which the variance sum of \(X^{\mathsf T}P_p+P_pX\) exceeds \(\sqrt{\xi}\), for a small fixed energy tolerance \(\xi>0\).
The last set has size at most \(\sqrt{\xi}\,n\) eventually.
Use just this union.
Choose the two additional fractions small after the cap, so that \(\|f_{F^c}\|^2\ge\kappa/2\) by (7).
We have \(\|(g-f)_{F^c}\|\le\zeta\).

Summing the first rows of the two equations and keeping the remaining rows gives \(K w\), for \(w=\operatorname{col}(f,h,h')\), plus
\[
 \operatorname{col}((X+X')f,0,0)
             +\operatorname{col}(X'+a'_0,0,c')(g-f).
\]
Absorb the terms of these two maps on \(F\) in their column ranges.
On \(F^c\) the first term has arbitrarily small norm after erasing an arbitrarily small fixed fraction of output sites, by the [small skew estimate](Yin_C_F0443_v1.md#clipping) applied before left multiplication by \(P_p^{-1}\), choosing \(\xi\) sufficiently small.
The second term there tends to zero after another such erasure by [leakage](Yin_C_F0399_v1.md#proof) for every off-diagonal input and transpose, with the remaining diagonal and drift bounded.
These bounds are simultaneous over the vectors and require no norm bound on \(h'\).

Project away the indicated column ranges, the full residual spaces after row addition and the erased output axes, by an orthogonal projection \(Q_*\) onto their joint orthogonal complement.
Take the initial trim and erasure fractions sufficiently small that the total dimension removed is less than \(\alpha n/4\).
For any desired fixed accuracy this gives \(\|Q_* K w\|\) below that accuracy eventually by choosing the clipping tolerance and then \(\xi\).
For each prescribed choice of sets the projection uses only the other colors, all diagonals and edges of \(X\) meeting \(F\).
In particular its definition need not test whether these are the actual sets.
If \(V\) is the right singular space of \(Q_* K\) for singular values at most \(r\), rank comparison under the alleged deficit gives
\[
                  \dim V\le(1-3\alpha/4)n,\qquad
                  \operatorname{dist}(w,V)\le\|Q_*K w\|/r .           \tag{8}
\]

Here is the [sampled cross test](Yin_C_F0409_v1.md#test) in the required dimensions.
Choose \(s>0\) small and fixed.
Sampling each site of \(F^c\) independently with probability \(s\) gives a choice \(J\subset F^c\) with
\[
             |J|\le 2sn,\qquad s\kappa/4\le\|f_J\|^2\le2s
\]
since the squared mass has variance at most \(L_\theta^2/n\).
Write \(H=(F\cup J)^c\).
For fixed sets also freeze the edges of \(X\) within \(H\).
In the first row of the first equation on \(H\) the only fresh term is \(X_{H,J} f_J\).
The old map is
\[
          B_*(u,v,v')=X_{H,J^c}u_{J^c}+(a_0 u+bv)_H .
\]
It is fixed under this exposure, as is \(V\).
Project in \(\mathbb C^H\) away from \(B_*V\), the first residual space on \(H\), and up to \(3\tau n\) additional axes, allowing rounding.
For small fixed \(\tau,s\) any such projection \(\Pi\) has rank at least \(\alpha n/3\).
For a nearest \(w_0\in V\) the norm of \(B_*(w-w_0)\) off at most \(\tau n\) rows is at most \(C_\tau\operatorname{dist}(w,V)\), by leakage, since \(H\) has bounded diagonals.
This use of leakage avoids bounding \(B_*w_0\).

For detail on the uniformity, the fixed set labels before row erasures, including \(T,F,J\) and the earlier erasures, have at most \(e^{A n}\) possibilities for fixed \(A\).
For each take a Euclidean \(\eta\)-net of the admissible \(f_J\) with the cap and displayed mass bounds, using centers in this set and at most \((C/\eta)^{2|J|}\) points.
Apply the [row comparison with erasures](Yin_C_F0409_v1.md#comparison) to each center \(u\).
The scaled fresh rows \(\sqrt n(X_{H,J}u)_i\) are independent under the frozen data, with complex variance \(\|u\|^2\).
Their summands are bounded in modulus by \(L_\theta |X_{il}|\).
Thus (L-off) gives the required uniform small second-moment tails after discarding \(o(n)\) deterministic rows as in that comparison.
Use independent row couplings to the centered real Gaussian rows of the actual two-dimensional covariances.
For every fixed \(d_0>0\) and any prescribed \(K_1>A+10\) the scaled errors are at most \(d_0\sqrt s/4\) except on \(\tau n\) rows, with failure at most \(e^{-K_1 n}\) eventually, including the discarded rows.
For the Gaussian vector \(G\), the real covariance of \(\Pi G\) has norm at most \(2s\) and trace at least \(s\kappa\alpha n/12\), by the complex variance and rank.
Consequently at least \(c n\) eigenvalues are at least \(c s\) for \(c>0\) depending only on \(\kappa,\alpha\).
The Gaussian negative exponential moment as in (6) of that comparison gives
\[
                   \mathbb P\{\|\Pi G\|\le d_0\sqrt{sn}\}
                                                 \le e^{-K_1 n}
\]
for sufficiently small \(d_0\), uniformly in \(s\).
Union over all further axis erasures, at most \(2^n\), without conditioning on their choice.

If a witness exists, take the indicated center and erase additionally the leakage rows of \(X_{H,J}(f_J-u)\), costing at most \(\tau n\) more.
Together with the old error and Gaussian errors this fits the three erasure allowances.
The first equation forces
\[
          \|\Pi G\|/\sqrt n\le C_\tau(\operatorname{dist}(w,V)+\eta)
                                    +d_0\sqrt s/4+o(1).
\]
Take \(\eta=c_0s\) with \(c_0\) sufficiently small, and \(s\) small enough that the net costs at most \(e^n\).
Require the distance in (8) at most \(c_0s\) by fixing the earlier accuracy below \(r c_0s\).
These choices precede the small clipping energy tolerance, and all set counts were independent of that tolerance.
The resulting uniform failure is summable.
The common input estimates for trimming, leakage, clipping and width one are charged once outside this union.
In particular no law conditional on the actual trim, \(T\), the witness or its exceptions has been used.
Intersecting the resulting events over rational deficits and thresholds proves (6).

<a id="mixed"></a>
## Mixed moments and the common part of two semicircular families

For each remaining letter \(j\ne d\) set
\[
             (R_j)_{il}=p_i\bar p_l\,\rho_{il,j}/n\quad(i\ne l),
            \qquad (R_j)_{ii}=0,\qquad e=n^{-1/2}(1,\ldots,1)^{\mathsf T}.
\]
Each \(R_j\) is Hermitian, of Hilbert–Schmidt norm at most one.
On any subsequence extract further so that all mixed tree sums below and all distances \(\|R_j\mp ee^*\|_{\rm HS}\) converge.
We describe an almost-sure singular law for \(K\) along every such extraction, even when sizes are selected on the path.

Use the [truncation, tree and rank proof](Yin_C_F0397_v1.md#weak) simultaneously for \(W_j\) and \(P_p^{-1}W_j^{\mathsf T}P_p\).
Transposition and the deterministic phases preserve the rank and norm bounds for the differences.
Removing the diagonals also removes the \(d\)-diagonal from \(K\).
In expected normalized traces of fixed words of the centered truncated tuple, singleton colored edges vanish and only trees with each edge used twice contribute in the limit.
Indeed the absolute moment bound for an edge of multiplicity \(h\ge2\) is \((2\eta_n)^{h-2}/n\) at the common normalized truncation \(\eta_n\downarrow0\).
Pairing on a tree uses opposite traversals.
In the same family their untruncated expectation is \(1/n\), and from \(i\) to \(l\) in the first family and back in the second it is \((R_j)_{il}\), with the conjugate for the other order.
The changes in these weights total \(o(n)\) in absolute value per color by Cauchy–Schwarz and the \(o(n)\) sum of squared truncation errors.
All weights are bounded by \(1/n\), so replacing one at a time costs \(o(1)\) after normalization by \(n\) on each fixed tree.
Dropping label distinctness costs \(O(1/n)\).
There are countably many such bounded tree sums.

The limiting moments give a positive tracial state, obtained from the truncated expectations.
Each marginal family is free standard semicircular by the same tree proof.
In the tracial GNS construction every individual letter \(a\) acts with norm at most two.
For a polynomial \(u\), the quantities \(\tau(u^*a^{2k}u)\) are log convex by Cauchy–Schwarz and at most \(2^{2k}\|uu^*\|_2\) by the marginal moments.
Interpolation between zero and \(k\) and then \(k\to\infty\) gives \(\|au\|_2\le2\|u\|_2\), also for null \(u\) by Cauchy–Schwarz.
Right multiplication is bounded in the same way, so the cyclic vector is separating for the left von Neumann algebra, with faithful normal trace.
Denote the two families by \(s,t\) in this model.
The expected singular laws for the truncated \(K\) converge to those of the corresponding \(K(s,t)\), by moments of its Hermitian dilation and boundedness of the limit.
The rank and norm comparison gives weak convergence of the original expected singular laws to the same limit.
For each fixed compactly supported piecewise linear test, changing one upper row group affects both families by bounded rank.
Thus the [row concentration argument](Yin_C_F0397_v1.md#weak) gives summable deviations at fixed tolerances from the original expectation.
Impose this last event for a countable determining class **before** extraction.
Along a path with this property any chosen sequence of indices with converging deterministic tree data has the claimed weak limit.
In particular (6), the closed intervals \([0,r]\) and \(r\downarrow0\) give kernel trace at least one for \(K(s,t)\) with unnormalized channel trace.

Use the [orthonormal word polynomials](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) of a standard semicircular family, equivalently
\[
 U_\varnothing=1,\qquad U_{jv}=x_j U_v-\mathbf1_{\{v_1=j\}}U_{\operatorname{tail}(v)}
\]
with zero subtraction for empty \(v\).
They form a complete orthonormal system in each marginal \(L^2\), by the Fock vacuum realization or the pairing cancellation below with identical families, and triangularity in the monomials.
For \(v=j_1\cdots j_k\) we have
\[
      \tau(U_u(s)^* U_v(t))
         =\mathbf1_{\{u=v\}}\lim_n e^*R_{j_k}\cdots R_{j_1} e .         \tag{9}
\]
Indeed expanding the recursion marks all choices of disjoint adjacent equal pairs in each word with alternating signs.
The tree double traversals correspond to noncrossing pairings of like colors, with the indicated weights.
An internal pair forces some adjacent internal pair.
Summing out the leaf of each marked adjacent pair contributes one in the limit, because its two traversals are in the same family.
For a fixed pairing, marking any subset of its adjacent internal pairs thus cancels its contribution if there are any.
Only the nested cross pairing remains, forcing identical words.
Starting with the reversed first word gives the path sum in (9).

If the right side for a nonempty common word has modulus one, then \(\|R_{j_1}e\|\to1\), by the norm bounds.
Hence \(\|R_{j_1}(I-ee^*)\|_{\rm HS}\to0\) by the squared Hilbert–Schmidt bound, and likewise on the other side by selfadjointness.
Thus \(R_{j_1}\) approaches \(\sigma_{j_1}ee^*\) for a sign, using the extracted distances and the reality of \(e^*R_{j_1}e\).
Replacing that factor on \(e\) and iterating gives this property for every letter in the word.
Call such letters shared.
For a bounded element common to the von Neumann algebras generated by \(s\) and \(t\), projection between their two closed word spans preserves its norm.
By (9) its expansions therefore use only shared letters, and the respective coefficients differ by the products of their signs.

<a id="graph"></a>
## Recovering the signs on all active letters

The deleted pencils \(D(s)\) and \(D'(t)\) are injective.
For a nonzero subspace of the last \(q-1\) input channels, strict expansion gains at least one dimension, deleting the first output loses at most one, and the deleted letter \(d\) was already zero on these inputs.
The same reasoning holds for the transpose by [duality](Yin_C_F0424_v1.md#pairs).
Apply the [nonshrunk criterion](Yin_C_F0385_v17.md#statement), which gives finite free log and hence injectivity.
Here and below empty auxiliary blocks contribute nothing.
In the affiliated algebra eliminate these two blocks in \(K(s,t)\).
The remaining scalar Schur complement is
\[
        Z(s)+Z'(t)=(a_0-bD^{-1}c)(s)
                          +(a'_0-b'(D')^{-1}c')(t).
\]
In this formula the \(d\)-diagonal is zero and the primes mean the corresponding transposed coefficients on the second family.
The kernel trace bound forces \(Z(s)=-Z'(t)\).
Indeed projection to the first component is injective on the kernel of \(K(s,t)\), and hence its range is dense by polar decomposition and the trace bound.
On that range the two auxiliary equations determine the other components by the inverses of \(D,D'\) on their ranges, so the closed affiliated sum vanishes on a dense set.
This proves the equality.

For the common affiliated element \(Z\) apply (9) to the bounded elements \((1+Z^*Z)^{-1}\) and \(Z(1+Z^*Z)^{-1}\).
They reconstruct \(Z\) by affiliated division.
Replace \(t_j\) on shared letters by \(\sigma_j s_j\) and on the remaining letters by new standard semicirculars freely independent among themselves and of \(s\).
The equality persists in this new model.
Indeed each marginal has the same faithful law, identifying its von Neumann algebra by the \(L^2\) realization, including the affiliated inverses.
The two pairs of bounded transforms have matching word expansions after the substitution since \(U_v\) acquires the product of signs on a signed word.
Thus the scalar complement still vanishes.

Include \(d\) as shared with sign \(-1\).
In fact the first expression in (5) equals
\[
              \frac{2}{n^2}\sum_{i\ne l}
                      (1+\operatorname{Re}(p_i\bar p_l\,\rho_{il,d})),
\]
which bounds the corresponding squared error in (2) since \(|\rho_{il,d}|\le1\).
Form the direct sum of the coefficient tuple and its transpose, with signs on shared letters in the second summand, each unshared letter represented by two separate letters acting in their respective summands.
The drift is paired without a sign.
Restrict the inputs to \(\mathcal E=\{(u,v):u_1=v_1\}\) and quotient the outputs by \(\mathbb C(e_1,-e_1)\), using
\[
     ((a_1,a_\perp),(b_1,b_\perp))
                          \longmapsto(a_1+b_1,a_\perp,b_\perp).
\]
The term in \(d\) vanishes.
The resulting square pencil is the new \(K\), singular over the affiliated algebra by the scalar complement identity and elementary triangular elimination.
By the nonshrunk criterion it has a nonzero shrunk subspace \(U\subset\mathcal E\).
Write \(V_0\) for the span of its coefficient images **before** quotient.
Then \(\dim V_0\le\dim U\).

Project \(U,V_0\) onto the first summand.
The first projected output contains all original coefficient images of the first projected input.
The kernel of that output projection inside \(V_0\) contains all second coefficient images of the corresponding kernel inside \(U\).
Both dimension comparisons are nondecreasing by strict expansion, with equality only at zero or full input.
Hence both are equalities.
The input kernel cannot be full since \(u_1=v_1\), so is zero, and the first projection is surjective.
Interchanging the summands yields the same conclusion for the second projection.
Consequently \(U,V_0\) are graphs of invertible maps \(T_0,H_0\), respectively.
No active letter can be unshared, because its separate action would give a nonzero element of \(V_0\) in a single summand.
Writing \(\sigma_0=1\) gives
\[
          \sigma_j A_j^{\mathsf T}T_0=H_0 A_j\quad(j\ge0),\qquad
                   e_1^{\mathsf T}T_0=e_1^{\mathsf T}.
\]
Transposition gives the second pair \((H_0^{\mathsf T},T_0^{\mathsf T})\), proportional to the first by [uniqueness of pairs](Yin_C_F0424_v1.md#pairs).
The \(d\)-equation gives \(H_0 e_1=-e_1\), so \(H_0=-T_0^{\mathsf T}\).
Thus \(S=T_0^{\mathsf T}\) gives (1).
For every other active letter the squared error in (2) tends to zero by the shared property, the diagonal contributing only \(1/n\) to the squared Hilbert–Schmidt comparison.
This proves the implication following (5).

<a id="plane"></a>
## Passage from fixed tests to disk limits

Use the [changed ordinary Schur complement](Yin_C_F0509_v1.md#ordinary) for the normalized block and take deterministic minimizing phases for the [isolated first loss estimate](Yin_C_F0525_v1.md#statement).
Fix rational \(a>0\).
On any bounded disk let \(B_n(\zeta)\) be the base levels where some sheet of this complement admits (5) and the two unit residual bounds, omitting singular evaluations and the fixed exceptional points.
These sets can be taken measurable jointly in the data and the point.
For instance use the Borel tests on the finitely many local sheets, countable bounds on \(\mu,\mu^{-1}\) and the inverse moduli of the nonexceptional coordinates, and compact projections in the unit vectors and bounded scalar.
Singular evaluations need no test on the sizes used for (3).

Under (2), almost surely
\[
                    \lim_{k\to\infty}\limsup_n
                          \operatorname{area} B_n(1/k)=0 .             \tag{10}
\]
Indeed the fixed-point implication holds for almost every level on almost every path by Fubini, on all the finitely many sheets.
One can apply Fubini to the countable input estimates and their eventual inequalities, taking the regular sheet charts countably.
The finite specialization exclusions ensure the same \(\Sigma\) throughout.
If (10) failed, choose increasing sizes and \(k\to\infty\) with the areas bounded below.
The limsup of the sets has positive area on this bounded disk.
At a point there satisfying the fixed-point implication, one sheet recurs infinitely often, contradicting (2).

Now repeat the [strict inverse comparison](Yin_C_F0526_v1.md#strict).
Explicitly, on its isolated range \(\ell_1\ge2\ell_2+2an\) both residuals of the leading paired singular directions sum to at most \(2e^{-2an}\le e^{-an}\) eventually.
For each fixed dimension and area budget first choose \(1/k<1/10\) by (10), and then use the isolated estimate with \(\zeta=1/k,\ \tau=a/20\).
Its phase alternative is contained in the exceptional area just budgeted.
The other alternative gives the projected leading term norm at most \(e^{2\tau n}\).
For the remaining terms, or without this gap, the [two-sided estimates](Yin_C_F0524_v1.md#statement) and [ordinary tail](Yin_C_F0502_v1.md#statement) give the bound \(2a+o(1)\) for the normalized positive log of the projected inverse norm exactly as in the strict comparison.
Only countably many fixed choices of \(k\), budgets, charts and \(a\) are needed, so the choice from (10) may be path dependent.
The excluded finite sets at each fixed stage can be surrounded by neighborhoods of arbitrarily small area.
Letting \(a\), the dimension fractions and the area budgets decrease to zero by stages gives the same level-independent \(o(n)\)-dimensional spaces and convergence in area as there.
The transfer through the auxiliary change, the centered norm comparison there and cancellation of the two normalization determinants prove (3).
No estimate on the absolute constants \(c_n\) is asserted.

For normalized Gaussian input noise at deterministic amplitude \(t_n>0\), all the \(\rho_{il,j}\) are divided by \(1+t_n^2\).
A subsequence violating (2) for the new inputs would have \(t_n\to0\) there, since the error against a sign is at least \(1-1/(1+t_n^2)\) in modulus.
The original inputs would then violate (2) on the same subsequence by the uniform bound on the difference.
Thus (3) also holds for every such sequence using preservation of the array conditions in the [block assembly and noise argument](Yin_C_F0526_v1.md#assembly).
That argument now applies with the new blocks, since it uses just (3) on invertible sizes and its validity for the deterministic noise sequences.
This proves the stated affine conclusions including the Taylor and potential assertions.

<a id="letter"></a>
## An algebraic test on the other letters

Use the [rank-one realization (6)](Yin_C_F0527_v1.md#realization) of \(A+B x C-z\), taking unit triangular word-chain denominators.
Write \(l=-e_3,\ r=e_2\) in its displayed block coordinates, so the \(x\)-coefficient is \(l r^{\mathsf T}\).
Its determinant has the nonzero \(z\)-independent coefficient at degree \(n\) in a dilation of \(x\) on generic \(n\)-square inputs for every sufficiently large \(n\), by the weighted shift test there.
Every diagonal block missing \(x\) therefore obeys (3) by the [fixed-divisor argument](Yin_C_F0527_v1.md#proof), which uses no energy hypothesis for such a block.
At least one diagonal block sees \(x\) by dependence of the determinant, and at most one does by rank one and block triangularity.

Solving the full pencil with right side \(l\) gives the second component
\[
                    r^{\mathsf T} L_z^{-1}l=C(A+B x C-z)^{-1}B
\]
with site identities understood.
Indeed the third component is \(x\) times the second minus the right-hand input, while the second is \(C\) times the first, so the first solves with right side \(B\).
Under the two basis changes \(L_z\mapsto U L_z V\), the column becomes \(Ul\) and the row \(r^{\mathsf T}V\).
The transformed coefficient is upper triangular in blocks, so the column vanishes below the marked block and the row vanishes to its left.
Consequently the contraction uses that diagonal block alone.

If this block admits (1), let \(l_*,r_*^{\mathsf T}\) be the two restrictions.
Then \(S l_*\) is a nonzero multiple of \(r_*\), since \(\sigma_x=-1\) and \(S l_*r_*^{\mathsf T}\) is symmetric.
For the marked block \(M\), the matrix \(SM\) on the signed transposed inputs is the negative full transpose of \(SM\) on the original inputs, by (1).
The contraction \(r_*^{\mathsf T}(SM)^{-1}S l_*\) therefore changes into its negative transpose.
Extend signs arbitrarily on absent letters.
These are identities over the extension at generic matrix inputs of all sufficiently large orders, hence also for the full rational contraction, whose entries lie in the base rational function field in \(z\) and the generic entries.
Set \(x=0\), legitimate since \(A-z\) is generically invertible.
Expanding the contraction at infinity now gives the coefficients \(-C A^k B\) of \(z^{-k-1}\).
The negative transpose relation for these coefficients gives (4) at generic matrices, hence as polynomial identities by the same weighted shift test.
Thus failure of (4) for every sign pattern excludes (1) on the only marked block.
Applying (3) and the preceding assembly proves the polynomial assertion.

## Current assessment

[Selected decision](#decision-signed-reviewed)

## Assessment history

### Decision signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:28 |
| status | open |
| reason | The mixed moment calculation and graph argument would force all active letters to share the signs seen in the first channel. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous signs](#statement) | Strict limit, affine extension, marked polynomials and modes. |
| argument | [Ordinary equations](#argument) | One aligned channel and a frozen pencil. |
| support | [Deficit test](#rectangle) | Almost-sure exclusion for each fixed positive dimension deficit. |
| support | [Mixed limit](#mixed) | Weighted trees, path quantifiers and marginal word spaces. |
| support | [Graph](#graph) | Common affiliated complement and signed transpose on all active letters. |
| support | [Planar transfer](#plane) | Countable tolerances, fixed spaces, all disk norms, input noises and assembly. |
| support | [Marked polynomials](#letter) | Generic contraction, signs, all powers of the drift and examples. |
| support | [Single-channel proposal](../ledger/Yin_L_F0080_v17.md#target) | Origin of the compression, moment and graph argument. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency. |
| support | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization. |
| dependency | [Pairs](Yin_C_F0424_v1.md#pairs) | Dual expansion and uniqueness of intertwiners. |
| dependency | [Flag](Yin_C_F0424_v1.md#flag) | Finite exceptions and signs after specialization. |
| dependency | [Affine flag](Yin_C_F0418_v6.md#generic) | Algebraic decomposition of the numerator. |
| dependency | [Ordinary estimates](Yin_C_F0502_v1.md#statement) | Omitted sites, visibility, tail and transpose. |
| dependency | [Recurrence](Yin_C_F0502_v1.md#spread) | Trim norm and cap. |
| dependency | [Fixed tests](Yin_C_F0502_v1.md#tail) | Exponential failure for the width-one rectangle. |
| dependency | [Width one](Yin_C_F0411_v1.md#flat) | Equations with unrestricted erased inputs. |
| dependency | [Arbitrary drift](Yin_C_F0417_v2.md#flat) | Expansion with drift in the preceding test. |
| dependency | [Clipping](Yin_C_F0443_v1.md#clipping) | Small phase energy. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform clipped bounds on adaptive vectors. |
| dependency | [Sampling](Yin_C_F0409_v1.md#test) | Cross group and old image. |
| dependency | [Comparison](Yin_C_F0409_v1.md#comparison) | Net, real covariance and exponential small-ball bound. |
| dependency | [Tree proof](Yin_C_F0397_v1.md#weak) | Truncation, rank comparison, row concentration. |
| dependency | [Fock model](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) | Word basis of each marginal family. |
| dependency | [Nonshrunk criterion](Yin_C_F0385_v17.md#statement) | Injectivity of a free pencil without a shrunk subspace. |
| dependency | [Auxiliary change](Yin_C_F0509_v1.md#ordinary) | Ordinary Schur comparison. |
| dependency | [Phase alternative](Yin_C_F0525_v1.md#statement) | Isolated first singular directions. |
| dependency | [Two-sided estimates](Yin_C_F0524_v1.md#statement) | Remaining singular directions and gapless case. |
| dependency | [Affine theorem](Yin_C_F0526_v1.md#statement) | Conventions, optional other tests and modes. |
| dependency | [Strict comparison](Yin_C_F0526_v1.md#strict) | Projections, passage to all local norms and scalar centering. |
| dependency | [Assembly](Yin_C_F0526_v1.md#assembly) | Root probabilities, noise, Taylor forms and potentials. |
| dependency | [Unmarked divisors](Yin_C_F0527_v1.md#proof) | Scalar centering of all other blocks. |
| dependency | [Realization](Yin_C_F0527_v1.md#realization) | Word chains, signs, highest coefficient and generic shifts. |

### Decision signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:34 |
| status | proved |
| reason | The cross comparison forces the full limiting kernel trace and the mixed word test confines the common complement to shared letters. The graph argument and disk transfer then give the claimed sufficiency test. The rank assumption explicitly concerns an active random letter as checked in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous signs](#statement) | Strict limit, affine extension, marked polynomials and modes. |
| argument | [Ordinary equations](#argument) | One aligned channel and a frozen pencil. |
| support | [Deficit test](#rectangle) | Almost-sure exclusion for each fixed positive dimension deficit. |
| support | [Mixed limit](#mixed) | Weighted trees, path quantifiers and marginal word spaces. |
| support | [Graph](#graph) | Common affiliated complement and signed transpose on all active letters. |
| support | [Planar transfer](#plane) | Countable tolerances, fixed spaces, all disk norms, input noises and assembly. |
| support | [Marked polynomials](#letter) | Generic contraction, signs, all powers of the drift and examples. |
| support | [Single-channel proposal](../ledger/Yin_L_F0080_v17.md#target) | Origin of the compression, moment and graph argument. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency. |
| support | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization. |
| dependency | [Pairs](Yin_C_F0424_v1.md#pairs) | Dual expansion and uniqueness of intertwiners. |
| dependency | [Flag](Yin_C_F0424_v1.md#flag) | Finite exceptions and signs after specialization. |
| dependency | [Affine flag](Yin_C_F0418_v6.md#generic) | Algebraic decomposition of the numerator. |
| dependency | [Ordinary estimates](Yin_C_F0502_v1.md#statement) | Omitted sites, visibility, tail and transpose. |
| dependency | [Recurrence](Yin_C_F0502_v1.md#spread) | Trim norm and cap. |
| dependency | [Fixed tests](Yin_C_F0502_v1.md#tail) | Exponential failure for the width-one rectangle. |
| dependency | [Width one](Yin_C_F0411_v1.md#flat) | Equations with unrestricted erased inputs. |
| dependency | [Arbitrary drift](Yin_C_F0417_v2.md#flat) | Expansion with drift in the preceding test. |
| dependency | [Clipping](Yin_C_F0443_v1.md#clipping) | Small phase energy. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform clipped bounds on adaptive vectors. |
| dependency | [Sampling](Yin_C_F0409_v1.md#test) | Cross group and old image. |
| dependency | [Comparison](Yin_C_F0409_v1.md#comparison) | Net, real covariance and exponential small-ball bound. |
| dependency | [Tree proof](Yin_C_F0397_v1.md#weak) | Truncation, rank comparison, row concentration. |
| dependency | [Fock model](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) | Word basis of each marginal family. |
| dependency | [Nonshrunk criterion](Yin_C_F0385_v17.md#statement) | Injectivity of a free pencil without a shrunk subspace. |
| dependency | [Auxiliary change](Yin_C_F0509_v1.md#ordinary) | Ordinary Schur comparison. |
| dependency | [Phase alternative](Yin_C_F0525_v1.md#statement) | Isolated first singular directions. |
| dependency | [Two-sided estimates](Yin_C_F0524_v1.md#statement) | Remaining singular directions and gapless case. |
| dependency | [Affine theorem](Yin_C_F0526_v1.md#statement) | Conventions, optional other tests and modes. |
| dependency | [Strict comparison](Yin_C_F0526_v1.md#strict) | Projections, passage to all local norms and scalar centering. |
| dependency | [Assembly](Yin_C_F0526_v1.md#assembly) | Root probabilities, noise, Taylor forms and potentials. |
| dependency | [Unmarked divisors](Yin_C_F0527_v1.md#proof) | Scalar centering of all other blocks. |
| dependency | [Realization](Yin_C_F0527_v1.md#realization) | Word chains, signs, highest coefficient and generic shifts. |
| review | [Independent review](../audits/reviews/Yin_R_F0539_v1.md#finding) | Independent review of the simultaneous sign criterion, fixed-level exclusion, planar passage and marked polynomial tests. |
