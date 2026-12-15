---
author: Yin
---

# One remaining singular logarithm for a Schur complement with an unrestricted correction

<a id="statement"></a>
## The second index and two tests at the first

Use the [elimination setting](Yin_C_F0416_v1.md#statement) with \(N\) sites, \(I=O=T^c\), reserved set \(A\) and
\[
      L=1+D_{O,O}+\sum_j B_j\otimes (X_j)_{O,O}-K=:P-K.
\]
Here \(X_j\) are zero-diagonal independent Hermitian arrays with centered strict upper entries of second absolute moment \(1/N\) satisfying (L-off).
Keep both range conditions and the revelation rule for \(K\).
Its norm can be arbitrary.
The coefficients belong to a fixed compact family of irreducible \(q\)-square tuples excluding the zero tuple, independent of the off-diagonals.
In increasing singular-value order write \(x_i=\log^-s_i(L)\).
For every \(\epsilon>0\)
\[
          \lim_{H\to\infty}\limsup_N
              \mathbb P\left\{N^{-1}\sum_{i\ge2}(x_i-H)^+
                                                >\epsilon\right\}=0 .   \tag{1}
\]

The following two tests allow the sum to start at **one**.

* For the first test assume that, possibly after common deterministic diagonal unitary conjugation in the physical coordinates, there is an invertible channel matrix \(S\), included in the auxiliary data jointly independent of the strict uppers, with \(S,S^{-1}\) uniformly bounded.
  Require \(S^{\mathsf T}=\tau S\), \(\tau=\pm1\), and both \(SP\) and \(SK\) of transpose sign \(\tau\).
  Here and below multiplication by a channel matrix acts at every site.
  It suffices that the two signs hold on the event being tested, in which case the probability conclusion at the first index is on that event.
* For the second test take an [actual pencil](../tasks/Yin_T_F0013_v2.md#input-model)
\[
                 M=1+\sum_{j=1}^g B_j\otimes W_j,\qquad
                       X_j=W_j-\operatorname{diag}(W_j).
\]
  Require (D-trunc) for each color, and use \(T_*\) containing every site with at least one \(|W_{j,ii}|>1\).
  Take \(D_i=\sum_j W_{j,ii} B_j\) and \(K=M_{O,T}M_{T,T}^{-1}M_{T,O}\).
  The eliminated block must be invertible with probability tending to one.
  Use a fixed active set of colors, omitting inactive ones in the following test.
  Require the tuple independent of all the \(W_j\), all active norms bounded below positively and
\[
             \min_\sigma \big(d_N(\mathcal A,\sigma)+r(B,\sigma)\big)
                                                   \ge c>0             \tag{2}
\]
  with probability tending to one, using the active set \(\mathcal A\) and the [two signed distances](Yin_C_F0406_v3.md#statement), equation (1) there.
  Thus no common choice of physical phases can bring all active colors close to signed axes with a compatible transpose of the tuple.

Here the first test in particular covers exact signed input axes at a compatible tuple when the pencil and its correction are taken in those coordinates.
All conclusions are valid along subsequences.
As usual a probability estimate on an event means the probability of the intersection of its violation with that event tends to zero, without conditioning the entry laws.
One may discard events of probability tending to zero where the size of \(T\) exceeds \(N/2\).
Neither test is needed for (1).

<a id="border"></a>
## A bounded matrix with additional coordinates

For the basic estimate and the second test use the identity channel multiplier.
For the first test use \(S\), writing \(P',K'\) for the two multiplied matrices in the chosen coordinates.
Both ranges before physical conjugation remain in the [allowed spaces](Yin_C_F0416_v1.md#statement) because channel maps preserve these spaces.
In the conjugated coordinates use the conjugated input arrays, which have the same independence and magnitude bounds.
All estimates below can equally be pulled back through the diagonal unitary.
In particular it commutes with site restrictions, multiplies the site blocks by scalars of modulus one and leaves the exterior inequalities unchanged by conjugation.

Separate from \(K'\) the singular values strictly greater than one, writing
\[
         K'=K_0+U B V^*,\quad
         U^*U=V^*V=1_h,\quad \|K_0\|,\|B^{-1}\|\le1 .
\]
Use a singular decomposition in the general case.
The number \(h\) is at most \(qg|T|=o_{\mathbb P}(N)\).
When \(K'\) has transpose sign \(\tau\), we can take \(V^*=\tau U^{\mathsf T}\) and \(B^{\mathsf T}=\tau B\).
Indeed the selected right space is the conjugate of the selected left space by transposition of the two positive squares.
Choose a frame \(U\) of the latter, set \(B=\tau U^*K'\bar U\), and take the remainder.
This leaves \(K_0\) with the same sign.
For the first test make this choice whenever the frozen \(K'\) has the required sign, without testing \(P'\) to choose the decomposition.
All choices can be made measurably by spectral projections and the first available coordinate pivots.

Form the matrix with \(h\) additional coordinates
\[
                 F=\begin{pmatrix}
                        P'-K_0&U\\
                         V^*&B^{-1}
                     \end{pmatrix}.                                    \tag{3}
\]
Write \(L'=P'-K'\).
Every restriction keeping the additional coordinates is the same construction with ordinary rows and columns restricted, retaining \(B^{-1}\).
Its Schur complement is the corresponding restriction of \(L'\).
The norm of \(F\) is polynomial with probability tending to one by the Frobenius second moments, the diagonal bound and the displayed bounds.
In particular the unbounded part of \(K\) is never put in a restored row.
If the Schur complement has at least \(l\) singular values at most \(t\), then so does this matrix.
Indeed lift an input \(x\) from that singular space to \((x,-B V^*x)\) using the restricted \(V^*\).
The norm cannot decrease and the residual is unchanged in norm.

We will delete a fixed number of ordinary sites whose combined squared row norms in \(U,V\) are \(o(1)\) in probability.
Write \(J_0\) for this deletion, \(I=O\setminus J_0\), and abbreviate the restricted blocks in (3) by the same notation.
Then \(V^*\) has a right inverse of norm at most two, and \(U\) has a left inverse of that norm, outside probability tending to zero.
In addition, if any bounded number of further sites \(J_1\subset I\) are ignored at the output, the restricted \(U,V\) still have left inverses of norm at most two outside a fraction tending to zero of such lists in probability.
Indeed the sum of squared row norms over all sites is \(2h\), so the mean removed squared norm on a uniform list is \(o_{\mathbb P}(1)\).
These assertions include the empty extra space by convention.

<a id="adjust"></a>
## Singular counts and spread on the ordinary sites

Suppose \((x,y)\) has norm one and its image in (3) off \(J_1\), including the additional rows, has norm at most \(e^{-aN}\), \(a>0\).
Use any of the above admissible lists such that both inverse bounds hold, with \(J_1\) outside \(A\).
Correct \(x\) by subtracting from it a right inverse of \(V^*\) applied to \(V^*x+B^{-1}y\), writing \(x'\) for the result.
This is linear on the input space, changes \(x\) by at most \(2e^{-aN}\), and makes the last equation exact.
From the first equation before correction, using the left inverse of \(U\) off \(J_1\), we have
\[
         \|y\|\le2(e^{-aN}+\|P'-K_0\|\|x\|).
\]
Thus \(\|x'\|\ge N^{-C}\) on a common polynomial norm event for all large \(N\), and
\[
                  \|\pi_{I\setminus J_1} L'_{I,I} x'\|
                                            \le N^C e^{-aN}.            \tag{4}
\]
Use (3) at \((x',y)\) for the last inequality.
The adjoint proof exchanges \(U,V\).
Channel multipliers on the output of \(L\) are removed in (4) by bounded inversion.
For the adjoint the corrected input is further multiplied by the adjoint channel matrix, with both bounds still valid up to fixed multipliers.

With \(J_1\) empty, the dimension of each exponentially low singular space of \(F\) at a fixed positive exponent is thus bounded above by the corresponding count in \(L_{I,I}\) at half that exponent.
For every fixed prefix deletion as above, chosen from the permitted data, [the logarithmic estimate](Yin_C_F0416_v1.md#statement) bounds this latter count by the fixed \(l_q-1\) with probability tending to one.
Indeed the \(l_q\)-th negative log divided by \(N\) tends to zero in probability.
This proof does not require an upper bound for the logs at earlier indices.

For a fixed width \(d\) apply the correction to all columns of a frame in the [joint spread test](Yin_C_F0410_v1.md#statement), item 2.
The resulting ordinary matrix has least singular value at least \(N^{-C}\), by applying the same bounds to every unit combination.
Take its polar frame.
At original residual \(e^{-2aN}\), this frame has residual at most \(e^{-aN}\) off the sources for the original \(L_{I,I}\) or its adjoint, including the preceding changes of channel.
By [spread with sources](Yin_C_F0416_v1.md#joint), every unit functional is detected with modulus at least \(e^{-aN/2}\) on a positive fraction of ordinary sites.
Passing back through the polar factor and any channel change costs only polynomial factors, since multiplication on each side has the stated lower singular bound and induces the same bound on the transformed dual functional.
Changing back to the uncorrected ordinary blocks costs \(O_d(e^{-2aN})\) in absolute error.
This proves the required test for (3) at detection threshold \(e^{-aN}\).
Only a vanishing fraction of lists was lost, including lists meeting \(A\).

<a id="restore"></a>
## Restoring rows in the same enlarged matrix

Choose a deterministic ordered list of good physical sites, outside \(A\), of length tending to infinity sufficiently slowly.
Here good refers to the [joint cutoff for incident edges](Yin_C_F0406_v1.md#selection) on all colors.
One can take the list to miss \(T\) with probability tending to one and to have combined squared row norms in the original \(U,V\) tending to zero in probability.
In fact the sum over sites of the probabilities of membership in \(T\) plus the expected squared row norms, extended by zero, is \(o(N)\), by boundedness after normalization and the bounds on \(h,|T|\).
There are \(N-o(N)\) good sites.
Choose sites of smallest costs among them.
These choices precede any sample or level, and we may set the frames empty on unsuccessful constructions.
Place the list last in reverse order and delete its first \(u\) members for the prefix indexed by \(u\), for each fixed \(u\).
On a failure to miss \(T\) use only the success event for the argument.
The restriction choices for the [count estimate](#adjust) can always be extended by removing just the listed sites belonging to \(O\).

In a restoration of \(s=1,2,2q\) sites, condition on the auxiliary data and all edges meeting \(A\cup T\), including the data determining \(K_0,U,V,B\).
Freeze the old arrays, the new internal block and all other entries except edges from restored sites to old sites of \(I\setminus A\) satisfying the cutoff in every restored row and color.
These positions are determined before inspecting the remaining edges, since the choice of \(T\) used only the initial set and edges touching \(A\).
Their number is \(N-o(N)\) with probability tending to one, and the remaining variables have their independent original laws.
The entire enlarged border therefore has the form of [the restoration experiment](Yin_C_F0410_v1.md#statement), equation (3) there.
All excluded entries, the added coordinates and the blocks of \(-K_0\) appear only in frozen offsets.
The channel coefficients on the two orientations are the same, with both joint kernel margins by irreducibility and the bounded invertible multiplier.
The norms of offsets and internal blocks are polynomial outside probability tending to zero by the bounds on (3) and the off-diagonal Frobenius second moments.
One can use the frozen entries alone to test these bounds.
This argument does not condition on postulated small values or on transpose symmetry of \(P'\).

We specify precisely how to use that restoration proof with the modified count bound.

1. Use \(N\) as the size parameter in the experiments, even though the number of ordinary sites is \(N-o_{\mathbb P}(N)\).
   The [linear observations](Yin_C_F0410_v1.md#linear) and [pair experiment](Yin_C_F0410_v1.md#pair) use a positive fraction of lists in each fixed length, counts of extensions bounded by the corresponding powers of \(N\), and \(N-o(N)\) eligible positions after selection.
   These properties hold on deterministic bounds for the missing fraction tending sufficiently slowly to zero.
   The normalizations are already \(1/N\) for the second moments and \(1/N\) for the lower difference cutoff.
   No change to the probability proof or the field calculation is needed.
2. The [threshold proof](Yin_C_F0410_v1.md#threshold) uses its total log bound solely to bound the count above a fixed positive exponent at every one of finitely many prefixes.
   At a desired exponent \(b>0\) use the count bound \(l_q-1\) at \(b/4\) from (4), and any fixed number \(m>l_q/q+2\) of restorations of one site.
   This count holds with probability tending to one simultaneously at the \(m+1\) restrictions, allowing infinite logs.
   A uniform independent cut in \([b/2,3b/4]\) avoids all these normalized logs by some fixed distance \(\delta\in(0,b/8)\) at an arbitrarily small prescribed probability cost, by deleting at most \(2\delta(m+1)l_q\) length.
   The observation bounds at exponent \(\delta/10\) hold for each possible count.
   The deterministic argument there then bounds the next count by \(|k-q|\) at current count \(k\), since the two observations have full possible rank with the required lower singular bound.
   After \(m\) steps this is at most \(q\), proving the estimate at index \(q+1\) at any fixed prefix.
3. Now use [paired restorations with offsets](Yin_C_F0410_v1.md#pair) from \(2q\) sites with the old count at most \(q\) in the exponential gap selection.
   This proves that the second negative log divided by \(N\) for the enlarged matrix tends to zero in probability at every fixed prefix.
   For the first test on \(SP,SK\), (3) has transpose sign \(\tau\).
   In the skew case \(q\) and \(h\) are even by invertibility of \(S\) and of the skew \(B\), respectively.
   The [two symmetry conclusions](Yin_C_F0410_v1.md#symmetry) apply, including the symmetric test on just the event of interest, since both use only this second-index conclusion, the pair experiment and the verified hypotheses on the borders and spread.

By lifting from \(L'\) to (3), and boundedness of the multiplier, the second-index conclusion transfers to \(L\), and so does the first-index conclusion in the first test.
Combining with [the tail from index \(l_q\)](Yin_C_F0416_v1.md#statement) gives (1) and the stated improvement for this test, since there are only finitely many intervening indices.

<a id="signed"></a>
## Recovering the coefficient test from the original equations

We now assume the hypotheses of the second test.
Take the identity multiplier.
Suppose \(s_1(L)\le e^{-bN}\) with probability bounded below positively on a subsequence.
Then (3) has the same failure.
Take two new sites \(a,a'\) from the deterministic list as above.
Write \(n=N-2\) for the number of old sites **including** \(T\), on the success event.
Use \(M_0\) for the old principal matrix of the original \(M\) on these \(n\) sites, and \(F_0\) for the old restriction in (3).
Use the original scaling in all equations.
If an array test requires second moments \(1/n\), scale the entries by \(\sqrt{N/n}\) and the noise coefficients by its reciprocal.
This preserves compact bounds and both Lindeberg and diagonal conditions.
The cutoff can be enlarged by the bounded scaling factor.
Removing the two deterministic sites changes the first distance in (2) by \(O(1/N)\) by restricting and extending phases.
Rescaling changes the second distance by \(O(1/N)\), so the old lower bound is at least \(c/2\).

Use the [conditional selection and paired experiment](Yin_C_F0410_v1.md#pair), now from two sites, taking the old second-index estimate just proved.
Impose also the typical old tests described next, just as in [the coefficient test before elimination](Yin_C_F0406_v3.md#selection).
They include all the old zero-diagonal arrays and the already revealed diagonal blocks and coefficients as frozen data, with no conditioning on the remaining edges into the two new sites.
We obtain a deterministic sequence of frozen data with conditional failure probability bounded below positively.
A subexponentially bounded old inverse would contradict the zero-count pair result.
After passage to a subsequence the old first singular value of \(F_0\) is at most \(e^{-a_0 N}\) for some fixed \(a_0>0\) and the second at least \(e^{-o(N)}\).
For unit bottom right and left singular vectors \(Y,W\) of \(F_0\), the [necessary probe test](Yin_C_F0407_v1.md#statement), equation (3) there, applies also with offsets as in [the offset proof](Yin_C_F0410_v1.md#pair).
In fact a positive lower probability of the additional \(q+1\) column test at arbitrarily small exponents would put those witnesses into the field selection unchanged and contradict the graph in equation (11) of [the rank proof](Yin_C_F0407_v1.md#rank).
Thus for some fixed \(c_0>0\), \(q+1\) independent columns
\[
                 \binom{\theta B_jY_i}{\bar\theta B_j^{\mathsf T}\bar W_i}
                                                                          \tag{5}
\]
have least singular value at least \(e^{-c_0 N}\) with probability tending to zero.
The site \(i\) is uniform on the permitted ordinary sites, the color \(j\) uniform among active colors, and \(\theta\) has the weighted difference direction law at the corresponding position from site \(a\).

The key point for the old tests is that the adjusted vectors in (4) now lift into **actual** approximate kernels of \(M_0\) and \(M_0^*\).
Specifically use (4) without sources on \(Y\) and \(W\) for the two respective matrices and extend the two corrected ordinary vectors to \(T\) by solving their principal equations exactly, as in [the scalar extension](Yin_C_F0403_v2.md#gaps).
Call the resulting full old vectors \(Y',W'\).
On ordinary sites each differs from its original vector by at most \(2e^{-a_0 N}\) in norm and has norm at least \(N^{-C}\).
Both residuals are at most \(N^C e^{-a_0 N}\).
The extension coordinates themselves need no bounds.

Here are the promised old tests and the normalization.

* For every fixed sufficiently small fraction \(\theta_0\) in a countable sequence use [the tail recurrence](Yin_C_F0416_v1.md#visibility) on the ordinary coordinates of both restricted Schur complements, meaning the matrix and its adjoint.
  By (8) there for a single column, after deleting any \(\lfloor\theta_0 N\rfloor\) ordinary sites the norms of both corrected vectors on the remaining ordinary sites are at least \(e^{-o(N)}\).
  Indeed first normalize the corrected vectors by their ordinary norms, which are at least inverse polynomial, and use (4).
  Impose these tests as implications at each positive rational exponent below the residual decay rate, with the exponent list selected before the gap.
  The required exterior inequalities use only the frozen data when tested on arrays zero on the two new sites, with output avoiding those sites as in the recurrence.
* For \(l=\lfloor\theta_0 N/2\rfloor\), choose a set \(J\) of \(l\) ordinary sites minimizing \(r_1^2r_2^2\), where
\[
             r_1=\|Y'_{E^c}\|,\quad r_2=\|W'_{E^c}\|,\qquad
                         E=T\cup J
\]
  in the old sites.
  Put \(u=Y'/r_1,\ v=\bar W'/r_2\).
  By [the product minimization argument](Yin_C_F0406_v2.md#normalize) the site cap \(\|u_i\|+\|v_i\|\le L/\sqrt n\) holds off \(E\) at some fixed \(L\) for this fraction.
  Indeed stack the inputs for \(u,\bar v\) using the two Schur equations, representing the corrections by arbitrary inputs on \(T\) as in the recurrence.
  Test the [large-scale exterior estimate](Yin_C_F0416_v1.md#choice) at \(l\) with \(J\) enlarged by the two omitted sites.
  The squared input and output norms on the exterior are bounded by the two unit masses, the bounded ordinary diagonal and the exponentially small residuals.
  Thus some \(j\in J\) has \(\|u_j\|^2+\|v_j\|^2\le C/l\).
  Swapping it with any \(i\notin E\) gives the same bound there, since the product ratio is at least one and at most the exponential of the difference of the two summed squared norms.
* Apply the [rectangular test](Yin_C_F0411_v1.md#flat) at width one separately to the original old equations for \(u,\bar v\), with erasure \(E\), zero prescribed space and no additional input terms.
  Each retained diagonal contribution is \(o(1)\) by the cap and (D-trunc).
  We obtain
\[
          \sum_{i\notin E}u_i u_i^*\succeq\kappa I_q,\qquad
          \sum_{i\notin E}v_i v_i^*\succeq\kappa I_q                    \tag{6}
\]
  with \(\kappa>0\) independent of the fraction and cap.
  The test permits the unrestricted values on \(T\).
* Finally impose the [site relation estimate](Yin_C_F0408_v1.md#statement) for \(M_0\) and the deterministic functions at each level
\[
             T_i(H)=\left(\sum_j B_j^*B_j\right)^{-1}
                        \sum_j\bar\rho_{ai,j} B_j^*H B_j^{\mathsf T},
                     \qquad \rho_{ai,j}=N\mathbb E[(W_{j,ai})^2] .
\]
  In the last formula the expectation is of the square of the entry.
  The functions are unchanged by the real coefficient rescaling.
  Use all positive integer radius bounds for \(H\), positive integer caps and positive reciprocal integer accuracies.
  These are tests on the **full original old matrix** and its laws, with the coefficients independent of the original input arrays.
  Their probabilities are controlled before any conditioning on \(T\).
  All countable families above may be imposed by the [finite initial segment procedure](Yin_C_F0410_v1.md#linear), since each test has failure tending to zero.
  This justifies the selection used for (5).

We give the last step to make explicit why the large eliminated coordinates are harmless.
Use the [probe covariance calculation](Yin_C_F0406_v3.md#fit) on the probes
\[
                   \sqrt n\binom{\theta B_j u_i}
                          {\bar\theta B_j^{\mathsf T}v_i}
                                      \mathbf1_{\{i\notin E\}} .
\]
The diagonal blocks of the second moment matrix are bounded above and below by fixed positive multiples of the identity by (6), the two unit masses, the joint kernel margins and the cap for the \(o(n)\) missing sites.
The constants are independent of the cap, for large sizes at each fixed cap.
The \((q+1)\)-st largest eigenvalue tends to zero.
Otherwise successive independent choices would give a positive probability of \(q+1\) columns with minimum singular value bounded below, by the second moment on the orthogonal complement of earlier choices in the leading space and the fixed cap.
All the selected columns would be outside \(E\).
Passing back to (5) costs a factor at worst \(e^{-o(N)}\) from \(r_1,r_2\) and \(1/\sqrt n\), and additive errors \(O(e^{-a_0N})\) from the adjustment.
This contradicts (5).

Consequently taking the upper right covariance block times the inverse lower right block gives an \(H\) bounded independently of \(\theta_0\) with mean squared error tending to zero in predicting the upper probe from the lower.
Take the conditional mean after multiplication by \(\bar\theta\).
Using [the weighted second moments](Yin_C_F0405_v1.md#signs), the mean of \(\theta^2\) at an eligible position is \(\rho_{ai,j}+o(1)\) uniformly.
Thus, by the bounded left inverse of the stacked \(B_j\),
\[
                      \|\pi_{E^c}(u-\operatorname{diag}_i T_i(H)v)\|
                                                      \longrightarrow0.
\]
The original old residuals tend to zero and the omitted sites in the probe law outside \(E\) cost \(o(1)\) by the cap.
The site relation estimate now forces a fixed positive lower bound for \(n^{-1}\sum_i\|T_i(H)\|_{\rm HS}^2\) and arbitrarily small energy in (1) there.
More precisely the norm lower bound depends only on the uniform data and \(\kappa\).
The [simultaneous phase identification](Yin_C_F0406_v3.md#algebra) and the old bound in (2) therefore give a positive lower bound on the energy.
Take the test accuracy smaller, then take \(\theta_0\) below its permitted erasure fraction and use the resulting fixed cap.
This contradicts the upper energy bound.
The second test follows.

## Current assessment

[Selected decision](#decision-border-reviewed)

## Assessment history

### Decision border-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:01 |
| status | open |
| reason | A bounded border represents the large singular directions, and correcting its ordinary input exactly makes the original spread estimates applicable. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Schur complement](#statement) | From index two, exact transpose forms and the common phase test. |
| argument | [Enlargement](#border) | Entire argument including conditional restoration and the coefficient criterion. |
| support | [Correction](#adjust) | Uniform lower norm, transfer of spread and fixed-index count. |
| support | [Restoring rows](#restore) | Deterministic lists of low leverage, offsets, random cut and scopes of the two symmetry tests. |
| support | [Signed distances](#signed) | Full-size extensions and the simultaneous site estimate. |
| dependency | [Array law](../tasks/Yin_T_F0013_v2.md#input-model) | Centering, independence, second moments and diagonal truncation. |
| dependency | [Elimination](Yin_C_F0416_v1.md#statement) | Allowed ranges, revelation and tail from a fixed index. |
| dependency | [Exterior inequality](Yin_C_F0416_v1.md#choice) | Common estimates for the imposed prefixes and cap. |
| dependency | [Iteration](Yin_C_F0416_v1.md#visibility) | Ordinary mass outside any further small erasure. |
| dependency | [Sources](Yin_C_F0416_v1.md#joint) | Spread with a fixed number of equations omitted. |
| dependency | [Fresh rows](Yin_C_F0406_v1.md#selection) | Good-site cutoff for all colors. |
| dependency | [Restoration hypotheses](Yin_C_F0410_v1.md#statement) | Conditional law and offsets for the augmented matrix. |
| dependency | [Observations](Yin_C_F0410_v1.md#linear) | Selection and full possible rank for the two orientations. |
| dependency | [Threshold argument](Yin_C_F0410_v1.md#threshold) | Finite count in place of total loss. |
| dependency | [Paired argument](Yin_C_F0410_v1.md#pair) | Reduction to one exceptional direction and graph identities with offsets. |
| dependency | [Symmetry test](Yin_C_F0410_v1.md#symmetry) | Both signs on the actual event. |
| dependency | [Pair probes](Yin_C_F0407_v1.md#statement) | Weighted law and the necessary failure of the extra column at one direction. |
| dependency | [Pair graph](Yin_C_F0407_v1.md#rank) | Linear relations at one old exceptional singular value. |
| dependency | [Signed distances](Yin_C_F0406_v3.md#statement) | Definitions of the two tests. |
| dependency | [Old sequence](Yin_C_F0406_v3.md#selection) | Common tests and ordering of the parameters. |
| dependency | [Phase fit](Yin_C_F0406_v3.md#fit) | Probe covariance and simultaneous site implications. |
| dependency | [Algebraic identification](Yin_C_F0406_v3.md#algebra) | Nonzero limiting maps imply signed equivalence with common phases. |
| dependency | [Full extension](Yin_C_F0403_v2.md#gaps) | Lifting through an invertible principal block. |
| dependency | [Product minimum](Yin_C_F0406_v2.md#normalize) | Pair of separately normalized masses with a joint cap. |
| dependency | [Rectangular comparison](Yin_C_F0411_v1.md#flat) | Marginal covariance lower bound independent of the cap. |
| dependency | [Site relation](Yin_C_F0408_v1.md#statement) | Unrestricted erased sites and coefficient energy. |
| dependency | [Weighted signs](Yin_C_F0405_v1.md#signs) | Conditional second moment at a permitted edge. |

### Decision border-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:07 |
| status | proved |
| reason | Independent inspection verifies the bounded enlargement, the correction of ordinary coordinates and the conditional use of the paired tests. The first loss is controlled in the two stated classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Schur complement](#statement) | From index two, exact transpose forms and the common phase test. |
| argument | [Enlargement](#border) | Entire argument including conditional restoration and the coefficient criterion. |
| support | [Correction](#adjust) | Uniform lower norm, transfer of spread and fixed-index count. |
| support | [Restoring rows](#restore) | Deterministic lists of low leverage, offsets, random cut and scopes of the two symmetry tests. |
| support | [Signed distances](#signed) | Full-size extensions and the simultaneous site estimate. |
| dependency | [Array law](../tasks/Yin_T_F0013_v2.md#input-model) | Centering, independence, second moments and diagonal truncation. |
| dependency | [Elimination](Yin_C_F0416_v1.md#statement) | Allowed ranges, revelation and tail from a fixed index. |
| dependency | [Exterior inequality](Yin_C_F0416_v1.md#choice) | Common estimates for the imposed prefixes and cap. |
| dependency | [Iteration](Yin_C_F0416_v1.md#visibility) | Ordinary mass outside any further small erasure. |
| dependency | [Sources](Yin_C_F0416_v1.md#joint) | Spread with a fixed number of equations omitted. |
| dependency | [Fresh rows](Yin_C_F0406_v1.md#selection) | Good-site cutoff for all colors. |
| dependency | [Restoration hypotheses](Yin_C_F0410_v1.md#statement) | Conditional law and offsets for the augmented matrix. |
| dependency | [Observations](Yin_C_F0410_v1.md#linear) | Selection and full possible rank for the two orientations. |
| dependency | [Threshold argument](Yin_C_F0410_v1.md#threshold) | Finite count in place of total loss. |
| dependency | [Paired argument](Yin_C_F0410_v1.md#pair) | Reduction to one exceptional direction and graph identities with offsets. |
| dependency | [Symmetry test](Yin_C_F0410_v1.md#symmetry) | Both signs on the actual event. |
| dependency | [Pair probes](Yin_C_F0407_v1.md#statement) | Weighted law and the necessary failure of the extra column at one direction. |
| dependency | [Pair graph](Yin_C_F0407_v1.md#rank) | Linear relations at one old exceptional singular value. |
| dependency | [Signed distances](Yin_C_F0406_v3.md#statement) | Definitions of the two tests. |
| dependency | [Old sequence](Yin_C_F0406_v3.md#selection) | Common tests and ordering of the parameters. |
| dependency | [Phase fit](Yin_C_F0406_v3.md#fit) | Probe covariance and simultaneous site implications. |
| dependency | [Algebraic identification](Yin_C_F0406_v3.md#algebra) | Nonzero limiting maps imply signed equivalence with common phases. |
| dependency | [Full extension](Yin_C_F0403_v2.md#gaps) | Lifting through an invertible principal block. |
| dependency | [Product minimum](Yin_C_F0406_v2.md#normalize) | Pair of separately normalized masses with a joint cap. |
| dependency | [Rectangular comparison](Yin_C_F0411_v1.md#flat) | Marginal covariance lower bound independent of the cap. |
| dependency | [Site relation](Yin_C_F0408_v1.md#statement) | Unrestricted erased sites and coefficient energy. |
| dependency | [Weighted signs](Yin_C_F0405_v1.md#signs) | Conditional second moment at a permitted edge. |
| review | [Independent review](../audits/reviews/Yin_R_F0421_v1.md#finding) | Full argument including the count in place of total loss, product normalization and actual principal extensions. |
