---
author: Yin
---

# Joint volumes on separate subspaces and the obstruction from individual column angles

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) on 1 January 2027 UTC, agent-S constructed the finite permutation actions for the auxiliary free group.
I checked the construction and tested whether one can also align the individual image columns with an orthonormal array.
There is an obstruction using only finitely many relative log volumes, without requiring any mixed moments in that test.

## Statement

### Separate input spaces

Use [C2919, its single matrix and finite selections](Yin_C_A2919_v1.md#a-single-integral-matrix) at any fixed even precision.
In its notation \(Z\) acts on \(k\) coordinates of the original group \(G\), with \(0\le Z\le(1-\delta)I\) for some \(\delta>0\).
On \(G\times F(a,b)\) take
\[
 q(t)=\frac12\begin{pmatrix}I&t^*\\t&I\end{pmatrix},\qquad
 C_e=I-q(a)Z,\qquad C_s=s^{-1} C_e s\quad(s\in F(a,b)).
\]
Here \(Z\) is repeated on both coordinates and \(C_{b^{-j}}\) gives the translate indexed by \(j\) in C2919.
Suppress direct copies throughout.
Use normalized traces for convergence of laws.

There are finite arrays \(W_s\) of identity columns of dyadic orthogonal words, with \(D\) columns for the repeated \(2k\) types, and ordinary permutation representations \(\rho\) of the free group on these \(D\) indices, such that
\[
           W_s=s^{-1}W_e\rho(s),\qquad W_{st}=t^{-1} W_s\rho(t).
                                                               \tag{1}
\]
Along a sequence of such choices, the ordinary Gram matrices \(W_s^* C_s W_s\) converge jointly in normalized moments to the \(C_s\).
Hence all nonempty finite sums of these Gram matrices have the required normalized log determinants in the limit.
This includes differences of two log volumes, with the same finite column index space for all summands.
Every \(W_s\) has all the right translation equations, since (1) uses shifts and permutations of an orthogonal word.
The selected input subspaces may differ with \(s\).
For each \(s\) write \(F_s=s^{-1}F_e s\) for the corresponding tall block of C2919 with \(F_s^*F_s=C_s\), acting on all direct copies.
Set \(A_s=W_s^* C_s W_s\).
There are also dyadic orthogonal words on the output types, using all identity columns as an ordinary array \(Z_s\).
If \(P_s\) projects onto the ordinary span of \(F_s W_s\) and \(\pi_s\) onto the full closed range of \(F_s\), then
\[
                        \|(\pi_s-P_s)Z_s\|_{\rm HS}^2=o(D).            \tag{2}
\]
Here \(\|\cdot\|_{\rm HS}\) is the ordinary Hilbert–Schmidt norm.
The input subspace can depend on the translate, unlike the common projection in C2919.

### Testing individual columns

Suppose \(T\ne0\) in the construction of C2919.
Fix an even \(n\ge16\) so large that
\[
                   n z_*/4>4\sqrt{n-1},\qquad
                   z_*=\frac{1}{k}\mathrm t\big((A-A^2)^2\big)>0,    \tag{3}
\]
where \(A=T^*T/L^2\) is as in that construction.
Take \(s_j=b^{-j}\) for \(1\le j\le n\).
In this part use \(C_j,F_j,A_j\) for the corresponding \(C_{s_j},F_{s_j},A_{s_j}\).
For the finite \(A_j=W_{s_j}^* C_j W_{s_j}\) allow arbitrary ordinary orthonormal input arrays of the same column count \(D\), with no requirement of (1) or of balance.
Allow any orthonormal output arrays \(V_j\) with the same column count.
Measure the mean squared sine by
\[
    \theta_j=\frac1D\sum_{l=1}^D
      \left(1-\frac{|\langle F_j W_{s_j}e_l,V_j e_l\rangle|^2}
                      {\|F_j W_{s_j}e_l\|^2}\right).                 \tag{4}
\]
All denominators are positive.

For any of the two lists \(B=(B_j)_{j=1}^n\) of positive invertibles, let \(\sigma\) be its normalized trace and use
\[
 \begin{split}
   \bar B&=n^{-1}\sum_{j=1}^n B_j,\qquad
     D_\omega(B)=\sum_{i=1}^{n/2}\omega_i(B_{2i}-B_{2i-1}),\\
   f(B;\omega,t)&=\tfrac12\sigma\log(\bar B+(t/n) D_\omega(B))
                                 -\tfrac12\sigma\log\bar B ,
 \end{split}                                                         \tag{5}
\]
where \(\omega\) ranges over all sign vectors of length \(n/2\) and all their individual coordinate unit vectors, and \(t\) is rational with \(|t|<1\).
Here \(B\) denotes either the \(C_j\) or the finite \(A_j\).
These relative volumes only compare positive combinations of the same matrices with the same sum of weights.
One can clear weights by repeating summands, with the same total multiplicity on the two sides.

At fixed precision there are a finite list of tests (5) and a constant \(\epsilon>0\) such that at least one of the following holds for every choice of finite arrays.

* Some \(\theta_j\ge\epsilon\).
* For some test,
  \[
                 |f((A_j);\omega,t)-f((C_j);\omega,t)|\ge\epsilon .
  \]

In fact the tests and \(\epsilon\) work simultaneously at **all** even precisions \(m\ge2\) if one requires
\[
                        -D^{-1}\log\det\bar A\le K_0                 \tag{6}
\]
for a fixed \(K_0<\infty\), where \(\bar A\) is the mean of the finite \(A_j\).
This only keeps the mean Gram volume bounded below.
The true mean has spectrum in \([1/4,1]\) uniformly at these precisions.
The assertion is about imposing the individual angles on the same columns that are used for the volume comparison.
It does not constrain a separate choice of bases for an angle-only test, or determine a lower bound for the original group matrix.

## Argument

### A finite action on the column indices

Indeed [the approximation in C2919](Yin_C_A2919_v1.md#recovering-two-costs-simultaneously) gives dyadic words \(Q\) on \(kd\) types over the free product extension there, for which \(Q^* ZQ\) approaches its constant coefficient \(D_d\) in normalized trace square norm as \(d\) grows.
The \(D_d\) have spectrum in \([0,1-\delta]\) and their ordinary laws converge to the law of \(Z\), by telescoping powers.
The word \(\operatorname{diag}(Q,a Q)\) conjugates \(q(a) Z\) to \(q(I)\operatorname{diag}(Q^*ZQ,Q^*ZQ)\), since \(aZ=Za\).

For each radius \(R\) take a finite quotient of \(F(a,b)\) killing no nonidentity reduced word of length at most \(R\).
For this, extend each generator's partial left permutation on the ball of radius \(R\) to a permutation of the ball, matching the unused domain and range.
Each such nonempty word moves the identity by following its suffixes.
Use the finite image group and its left regular permutation representation \(\lambda_R\).
Take as many copies of the previous word as the size of this group and multiply on the right on the lower block by \(\lambda_R(a)^{-1}\) on the copy index.
For \(W_e\) take all identity columns of this new word, and for \(\rho(s)\) use \(\lambda_R(s)\) on that index in both blocks.
The conjugated identity coefficient is now
\[
 W_e^* C_e W_e=I-q(\lambda_R(a)) D_d .
\]
The two factors after the minus sign act on separate sets of coordinates, with the two blocks assigned to the first factor.
Equation (1) replaces \(\lambda_R(a)\) by \(\lambda_R(s^{-1}as)\).
In any fixed product expand the entries in the two blocks.
The traces of the word factors agree with the free traces once \(R\) is sufficiently large, and the traces of powers of \(D_d\) converge as above.
The product trace on the original direct product gives precisely the same factorization.
This proves the claim on moments.
All nonempty sums for a fixed finite list stay in a compact interval away from zero, so polynomial approximation applies to their logarithms.

There is also a subspace comparison on the output side.
Let \(F_e\) be the tall block in C2919 with \(F_e^*F_e=C_e\), and set \(F_s=s^{-1}F_e s\).
Write \(M=W_e^* C_e W_e\).
The trace square approximation above implies
\[
   D^{-1/2}\|C_e^{1/2} W_e-W_e M^{1/2}\|_{\rm HS}\longrightarrow0.
\]
Indeed in the full conjugation by the word defining \(W_e\), the difference from the constant coefficient tends to zero in normalized trace square norm.
Taking square roots preserves this by polynomial approximation, and summing squared norms on the identity columns gives the displayed comparison.
Let \(V=F_e C_e^{-1/2}\), an isometry.
Thus \(F_e W_e M^{-1/2}\) and \(V W_e\) are ordinary orthonormal arrays at vanishing normalized Hilbert–Schmidt distance, since \(M\ge\delta I\).
By the [real comparison and word approximation of C2919](Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation), the isometry obtained by composing \(V\) with the full word for \(W_e\) extends to a real orthogonal in the doubled output size and can be approximated there by dyadic words.
For the extension, the two complementary real projections have equal trace in the free product factor, as in [C2933](Yin_C_A2933_v1.md#two-words-for-the-upper-singular-intervals).
The first \(D\) identity columns approximate \(V W_e\) at the same precision.
For \(s\) use the output shift \(s^{-1}\) and permute these first columns by \(\rho(s)\).
The error is unchanged.
Consequently the projection onto the span of all output columns misses \(o(D)\) in squared Hilbert–Schmidt norm on the normalized image array.
For the output array \(Z_s\) and the projection \(P_s\) onto the image of the selected inputs this says \(\|P_s Z_s\|_{\rm HS}^2=D-o(D)\).
After zero column padding of \(F_s\) to a square, the range projection \(\pi_s\) gives \(\|\pi_s Z_s\|_{\rm HS}^2=D\) by C2933 (7), so \(\|(\pi_s-P_s)Z_s\|_{\rm HS}^2=o(D)\).
It does not assert the separate column angles of C2933 (4) in these same bases.

This construction bypasses the common input projection in [C2919 (2)](Yin_C_A2919_v1.md#the-deficit).
Its finite permutations represent the auxiliary free group.
They need not implement the multiplication table of the actual coefficient group on the same indices.

### Directional spectra for the regular trace

First \(0\le A\le I/4\) and \(A\ne0\), so the constant \(z_*\) in (3) is positive by faithfulness.
We have \(A-A^2\le Z\le I\) since \(m\ge2\).
Use the involutions \(U_j\) in C2919, so \(C_j=I-(I+U_j)Z/2\).
Their signed sums satisfy
\[
                  \Big\|\sum_j\epsilon_j U_j\Big\|
                          \le 2\sqrt{n-1}\qquad(\epsilon_j=\pm1).
\]
Indeed the [individual tree action of C2919](Yin_C_A2919_v1.md#the-normalization-and-the-trees) bounds the unsigned sum, and taking absolute values of coordinates dominates each signed sum by that unsigned operator.
Thus
\(\bar C\ge(1/2-\sqrt{n-1}/n)I\ge I/4\), using commutation with \(Z\).

For each list in (5) define the selfadjoint matrix
\[
                R_\omega(B)=\bar B^{-1/2}D_\omega(B)\bar B^{-1/2}.
\]
It has norm at most \(n\), since \(-n\bar B\le D_\omega(B)\le n\bar B\).
By the signed sum estimate, when all coordinates of \(\omega\) are signs we have
\[
                    \|R_\omega((C_j))\|\le4\sqrt{n-1}.                \tag{7}
\]
For a single coordinate \(e_i\) use the normalized regular trace to get
\[
 \begin{split}
        \sigma |R_{e_i}((C_j))|
            &\ge \sigma|C_{2i}-C_{2i-1}|\\
            &\ge \sigma (C_{2i}-C_{2i-1})^2
               =\mathrm t(Z^2)/(2k)\ge z_*/2 .                       \tag{8}
 \end{split}
\]
The first bound uses multiplication by the contraction \(\bar C^{1/2}\) on both sides, the next uses the norm bound one for the difference of two positive contractions.
In the square calculation the two cross traces vanish by the nonidentity free words and the separate factor for \(Z\).
Throughout, \(\mathrm t(Z^2)\) is computed on its \(k\) original coordinates.

### Small angles would give scalar random variables

Suppose the finite assertion fails with a common \(K_0\) in (6).
Taking the first \(j\) tests of a countable enumeration with error less than \(1/j\), and all angles in (4) less than \(1/j\), gives a sequence with each error tending to zero.
Use a sequence index independent of the indices of the matrices below.
The precision can vary along this sequence.
At a fixed precision (6) holds automatically with \(K_0=\log m\) by the lower bound on each \(C_j\), so this argument covers that case too.

For each \(j\) let \(B_j^0\) be the diagonal of \(A_j\).
Then
\[
                        D^{-1/2}\|A_j-B_j^0\|_{\rm HS}\to0.          \tag{9}
\]
Indeed replace each column of \(F_j W_{s_j}\) by its projection onto the corresponding output vector.
The normalized squared Hilbert–Schmidt error is at most \(\theta_j\), since all image columns have norm at most one.
The new array has operator norm at most one and diagonal Gram matrix by orthonormality of the output vectors.
The old array is also a contraction.
The normalized distance between the two Gram matrices is therefore at most \(2\sqrt{\theta_j}\), and taking the diagonal is the closest diagonal approximation.

After a subsequence the lists of diagonal entries, one \(n\)-tuple per column with uniform weights, converge in law on \([0,1]^n\) to random variables \((b_j)_{j=1}^n\).
Their mean \(\bar b\) is strictly positive almost surely.
Indeed (6) passes to the mean of the diagonals by scalar Jensen in the coordinate vectors, and then to the limiting law using continuous truncations of the negative logarithm.

It follows for every \(\omega\) in (5) that the spectral law of \(R_\omega((A_j))\) tends to the law of
\[
                r_\omega=\sum_i\omega_i r_i,\qquad
                  r_i=(b_{2i}-b_{2i-1})/\bar b .                    \tag{10}
\]
Here is the detail near zero.
Replace \(\bar A^{-1/2}\) in the definition by \(\max(\bar A,\alpha I)^{-1/2}\) for fixed \(0<\alpha<1\).
The resulting matrix still has norm at most \(n\), since it is obtained by multiplication on both sides by the contraction \(\bar A^{1/2}\max(\bar A,\alpha I)^{-1/2}\).
Its difference from the original has rank fraction at most \(2K_0/\log(1/\alpha)\), by (6) on the spectral space below \(\alpha\).
This bounds changes of each fixed normalized moment by a constant depending on the moment and \(n\) times that fraction, by telescoping powers.
The same applies to the diagonal list.
At fixed \(\alpha\), continuous polynomial approximation of the capped inverse square root, (9) and trace Cauchy–Schwarz give identical limiting moments for the two capped lists.
The diagonal calculation now passes to the limiting random variables by continuity.
Let \(\alpha\downarrow0\), using \(\bar b>0\) and boundedness of the resulting ratios, to prove (10) by polynomial approximation on \([-n,n]\).

### Comparing only relative volumes

By bounded logarithmic multiplicativity in C513,
\[
           2f(B;\omega,t)=\sigma\log(I+(t/n)R_\omega(B)).
\]
Pass to a further subsequence on which the true spectral measures of all \(R_\omega((C_j))\) converge, using their common compact interval.
For each \(\omega\), equality of the limiting tests for rational \(t\) implies equality of the limiting measures with the law in (10).
Indeed the logarithmic series converges locally uniformly for \(|t|<1\) and all spectral values in the interval.
Continuity followed by comparison of the power series coefficients gives all positive moments, and the masses are one.
Now (7) for the finitely many sign vectors gives almost surely
\[
                  \sum_i |r_i|=\max_{\omega_i=\pm1}\sum_i\omega_i r_i
                                     \le 4\sqrt{n-1}.
\]
But (8) gives \(\mathbb E|r_i|\ge z_*/2\) for each \(i\).
Summing and using (3) is a contradiction, proving the finite assertion.

## Current assessment

[Selected decision](#decision-reviewed-separate-selections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint laws and output subspace test for the separate selections over a free auxiliary action, with a finite obstruction to adding small individual angles even for relative volumes alone. |
| argument | [Argument](#argument) | Permutation representations on the copy space, real approximation of the isometry, signed regular norm estimates, scalar diagonal limit under the angle condition and extraction of moments from log volume differences. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Single integral matrix and regularization, allowed words, tree norm, approximation by real orthogonals and identity coefficients. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-reviewed-output-volume) | Output arrays, the trace identity and the distinction between subspace and individual angle tests. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Bounded multiplicativity for the scalar perturbation tests. |

### Decision reviewed-separate-selections

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:27 |
| status | proved |
| reason | The separate selections recover joint moments and the output subspace estimate. The sign and coordinate tests contradict simultaneous diagonal approximation, with (6) controlling truncation uniformly in the precision. R2942 independently checks both proofs. Its attribution question is resolved by the finite ball construction already recorded in C1172. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint laws and output subspace test for the separate selections over a free auxiliary action, with a finite obstruction to adding small individual angles even for relative volumes alone. |
| argument | [Argument](#argument) | Permutation representations on the copy space, real approximation of the isometry, signed regular norm estimates, scalar diagonal limit under the angle condition and extraction of moments from log volume differences. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Single integral matrix and regularization, allowed words, tree norm, approximation by real orthogonals and identity coefficients. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-reviewed-output-volume) | Output arrays, the trace identity and the distinction between subspace and individual angle tests. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Bounded multiplicativity for the scalar perturbation tests. |
| support | [C1172](Yin_C_A1172_v1.md#rank-loss-on-the-circle) | The standard proof of residual finiteness of a free group by completing generator permutations on a finite ball. |
| review | [R2942](../audits/reviews/Yin_R_A2942_v1.md#finding) | Independent review of both assertions, including the order of the shifts, subspace comparison and extraction of a finite family of relative tests. |
