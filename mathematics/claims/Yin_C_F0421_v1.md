---
author: Yin
---

# Alignment after eliminating the sites with large diagonals

<a id="statement"></a>
## A common choice before fixing the rate of alignment

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W_j\) with (L-off), (D-trunc) and centered off-diagonal entries of second absolute moment \(1/n\).
Write \(X_j\) for their zero-diagonal parts.
Use the [reserved row construction](Yin_C_F0419_v1.md#statement) on **all** colors with initial sites including every site with a diagonal entry of absolute value greater than one.
The initial data may already include other permitted lists independent of any planar level used below.

Allow countably many specifications.
Each uses a fixed nonempty set of active colors, denoted by \(1\le j\le g\) within the specification, a compact family of irreducible \(q\)-square noise tuples \(B\) with active norms bounded below, and signs \(\sigma_j,\tau\in\{1,-1\}\).
Take \(B,S\) drawn independently of the input arrays with \(S,S^{-1}\) uniformly bounded and
\[
         S^{\mathsf T}=\tau S,\qquad K_j=S B_j=\sigma_j B_j^{\mathsf T}S .
\]
For example these can be the coefficients at an independent uniform planar level on a fixed Borel patch.
The laws may vary with \(n\).
We suppress the site identities on channel matrices and use
\[
                  M=1+\sum_j B_j\otimes W_j .
\]
For a common deterministic diagonal unitary \(U\), primes denote conjugation on sites by \(U^*(\cdot)U\).

From any size subsequence we can extract a further one and enlarge the lists and the initial sites of the construction so that one choice \(A,T\) works for every fixed specification in the following assertion.
The choice of \(T\) does not use the draws of \(B,S\).
Keep the compatibility with the [original elimination and two-level tests](Yin_C_F0419_v1.md#compatibility).
Use joint independence of the added coefficient draws and auxiliary data from the off-diagonal entries.

Work along any further subsequence.
Allow any deterministic sequence of gauges \(U\) with
\[
       \sum_j\mathbb E\|X'_j-\sigma_j X_j'{}^{\mathsf T}\|_{\rm HS}^2=o(n).
                                                                         \tag{1}
\]
Let \(I=T^c\) with any bounded number of deterministic sites removed, requiring on the event tested that these sites lie outside \(A\cup T\).
Use the Schur complement
\[
      L=M_{I,I}-M_{I,T}M_{T,T}^{-1}M_{T,I},\qquad A'=S L',
        \qquad E'_j=W'_j-\sigma_j W_j'{}^{\mathsf T}.
\]
The event includes invertibility of \(M_{T,T}\).
Fix \(b>0\), integers \(r_n=o(n)\) and \(p_n\ge1\) with \(\log p_n=o(n)\).
Test for a set \(F\subset I\) of size at most \(r_n\), invertible channel matrices \(R,G\) and vectors \(y,z\) on \(I\) satisfying
\[
 \begin{split}
       \|y\|=1,\qquad \|z\|,\|R^{\pm1}\|,\|G^{\pm1}\|&\le p_n,\\
       \|A'y\|+\|A'{}^{\mathsf T}z\|+\|\pi_{I\setminus F}(y-Rz)\|
                      +\max_j\|K_jR-GK_j\|&\le e^{-bn},                \tag{2}\\
       \nu_{\exp(-bn)}
         \left((G^{-1}SR-S)\otimes 1_n+\sum_j K_j\otimes E'_j\right)
                                                       &\le r_n.        \tag{3}
 \end{split}
\]
Here \(\nu_t\) counts singular values strictly greater than \(t\).
The last test uses the **full** inputs.
No joint bound on their diagonal norms is needed.

For \(\tau=1\) the probability of this event tends to zero.
For \(\tau=-1\) there is a deterministic diagonal unitary \(\widehat U\) and a channel matrix \(C\) with \(C,C^{-1}\) uniformly bounded, chosen from \(B,S\), the diagonals and deterministic data, with the following property.
Up to probability tending to zero on the event, the graph of \(C\widehat L\), using hats for \(\widehat U\) conjugation, has distance at most \(e^{-c n}\) for a fixed \(c>0\) from a maximal isotropic space of **odd** vertical dimension for
\[
                    (x,v), (y,u)\ \mapsto\ x^{\mathsf T}u+v^{\mathsf T}y .
\]
Distance is the norm of the difference of orthogonal projections.
Vertical dimension means dimension of the intersection with the subspace of zero first coordinate.
In particular \(q\) is even in this case since \(S\) is invertible skew.
We give a choice of \(\widehat U\) depending only on the signs, active colors, entry laws and an integer \(l\) with \(1/l<b/4\).
All inverse and existential tests are measurable, using compact bounds on the finite-dimensional witnesses as in [the channel argument](Yin_C_F0413_v1.md#canonical).

<a id="gauge"></a>
## Deterministic gauges from the edge laws

Use the cutoff \(\eta_n\) and [weighted differences](Yin_C_F0419_v1.md#direction) on ordered edges \((i,h)\).
Write \(\Delta\) for the entry minus its independent copy in the indicated color and \(\theta=\Delta/|\Delta|\) when nonzero.
For each positive integer \(l\) choose \(\widehat U_l\) minimizing over diagonal unitaries \(V\) the deterministic expression
\[
 \frac1{n^2}\sum_{i\ne h,j}
       n\mathbb E\left[|\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}}
         \min\{1,e^{2n/l}|\bar\lambda_i\lambda_h\theta^2-\sigma_j|^2\}
                  \right],\qquad  \lambda_i=V_{ii}^2 .                 \tag{4}
\]
A minimizer exists by continuity on a compact set.

Suppose (1) holds and (3) has probability bounded below positively on a subsequence.
For this paragraph even an arbitrary \(q\)-square constant term in place of \(G^{-1}SR-S\) suffices.
The [matching switch](Yin_C_F0412_v1.md#matching) in the primed gauge gives deterministic exceptional sets of \(o(n)\) sites off which the sum over edges of the probabilities of
\[
                  |\Delta'-\sigma_j\overline{\Delta'}|>e^{-bn/2}
\]
is \(o(n)\) in each color, with \(\Delta'=\bar U_{ii}U_{hh}\Delta\).
The exceptional rows and columns contribute \(o(1)\) to (4) for \(V=U\) by the second moments.
On the remaining edges the displayed large differences contribute at most \(4\eta_n^2/n\) times the sum of probabilities.
On the cutoff with smaller differences the phase error is at most \(ne^{-bn/2}\).
Consequently (4) tends to zero for \(U\) and for the minimizer at each fixed \(1/l<b/4\).

Take one active color.
At all but \(o(n^2)\) ordered pairs the two costs inside the average, including the factor \(n\), are each less than \(1/4\) and the mass of the weighted difference law is at least one.
There is then an edge direction satisfying both phase tests to accuracy \(e^{-n/l}\).
It follows for \(\Gamma=\widehat U_l^*U\) that
\[
                   |\bar\Gamma_{ii}^2\Gamma_{hh}^2-1|\le2e^{-n/l}
\]
off \(o(n^2)\) pairs.
Choose one row with \(o(n)\) failures.
For some unit scalar \(\lambda\) we have \(|\Gamma_{ii}^2-\lambda|\le2e^{-n/l}\) off \(o(n)\) sites.

Now \(\widehat W_j=\Gamma W'_j\Gamma^*\).
The difference between \(\widehat E_j\) and \(\Gamma E'_j\Gamma^*\) vanishes on the diagonal, even at the exceptional sites.
On the remaining square off the exceptional sites the coefficient error multiplying an off-diagonal entry is \(O(e^{-n/l})\).
The second moments give (1) for the hats as well.
With probability tending to one all off-diagonal Frobenius norms are polynomially bounded.
Hence these differences have rank \(o(n)\) up to error \(e^{-n/l+o(n)}\), regardless of diagonal sizes.
For (2) use \(\widehat y=\Gamma y,\ \widehat z=\lambda\bar\Gamma z\) restricted to \(I\).
The two residuals are transformed exactly by unitaries, since Schur complementation commutes with these conjugations.
The alignment off the enlarged \(F\) costs at most \(2p_n^2 e^{-n/l}\) additionally.
Thus (2)–(3) transfer to the hats with the **same** \(R,G\), exponent \(1/(2l)\) and a possibly larger deterministic rank and set allowance still \(o(n)\).

<a id="preparation"></a>
## Choosing the extra output spaces before the sites

For each specification and \(l\), use the hats for \(\widehat U_l\), put \(a_l=1/(2l)\), and consider
\[
 v_n=\min\left(1,\frac1n\min_{H\in M_q(\mathbb C)}
         \nu_{\exp(-a_l n)}
               \left(H\otimes 1_n+\sum_j K_j\otimes\widehat E_j\right)\right).
\]
The inner minimum exists by discreteness and the tests are measurable by a countable union of compact balls for \(H\).
There is no \(T\) in this definition.
Extract one common subsequence so that the mean defects in (1) for the hats divided by \(n\), and the probabilities \(\mathbb P(v_n\le1/k)\) for positive integers \(k\), converge for every pair of specification and \(l\).
All deterministic quantities considered are bounded.
For each pair let
\[
              p=\inf_k\lim_n\mathbb P(v_n\le1/k).
\]
Choose integers \(m_n=o(n)\) with \(\mathbb P(v_n\le m_n/n)\to p\) by taking floors of \(n/k\) with \(k\) tending to infinity sufficiently slowly.
For **any** deterministic \(s_n=o(n)\), even on a further subsequence,
\[
                     \mathbb P(m_n/n<v_n\le s_n/n)\to0,                \tag{5}
\]
by comparison first with fixed \(1/k\), then taking the infimum.

If \(p>0\) and the normalized mean defect tends to zero, apply the [common space and shift theorem](Yin_C_F0412_v1.md#statement) at exponent \(a_l\) and rank \(m_n\) on the full hatted inputs.
Write \(I_0\) for its deterministic exceptional set, \(A_j\) for its medians, \(P\) for its marked endpoints, \(\mathcal L\) for its space extended by zero at \(I_0\), and \(d_j\) for its shifts.
Include \(I_0\) in the initial eliminated sites.
Include in the lists of the reserved row construction
\[
                  \widehat U_l\mathcal L,\qquad P,\qquad \widehat U_l^2
\]
respectively as extra physical space, additional sites for arbitrary output and diagonal factor for the cross columns.
The first uses only diagonals and deterministic data.
The second uses individual edge tests to determine membership on the reserved rows.
Use sums and unions up to each fixed list index and include the deterministic initial exceptional sets by a sufficiently slowly increasing union of size \(o(n)\).
Every pair is thus eventually included.
All choices are independent of the actual planar level, using its prescribed law only.
Apply the reserved row construction to these lists.
For each fixed specification its spread and compatibility conclusions apply, since the lists use all colors and any inactive coefficients may be set to zero.
If needed take a slower diagonal choice over the first finitely many specifications at each stage, as in [the two ranges of the spread estimate](Yin_C_F0419_v1.md#exterior).

Fix now the actual gauges in (1), the rate in (2)–(3) and the integer \(l\).
If there is a positive lower bound on event probabilities along a further subsequence, the gauge argument and (5) force this pair to have been included.
In applying the common space theorem to the actual \(H=G^{-1}SR-S\), we must keep its rank bound for **this** constant, not just for a minimizer.
If the minimum test succeeds at rank \(m_n\) and the actual test at \(s_n=o(n)\), subtraction gives
\[
              \nu_{2\exp(-a_l n)}((H-H_{\min})\otimes 1_n)
                                                \le m_n+s_n<n .
\]
Thus \(\|H-H_{\min}\|\le2e^{-a_l n}\).
Use the theorem for the minimizer and then transfer its constant estimate to \(H\).
The range estimate involves no \(H\).
This proves both estimates there for the needed coefficients with exponentially small errors, allowing a fixed reduction in exponent.
The conclusion holds on the event up to probability tending to zero.
Indeed any positive lower bound on violations would give just such a further subsequence.
The case of a pair not included needs only the vacuous choice \(C=S\).

<a id="channel"></a>
## Using the channel change only on bounded ordinary blocks

We henceforth write exponentially small for \(O(e^{-c n})\) with a fixed positive \(c\) which may decrease finitely many times.
Work on the event under discussion, omitting events of vanishing probability.
Write
\[
                    D=S+\sum_j d_jK_j,\qquad
                     \widetilde D=S+\sum_j\sigma_j d_jK_j.
\]
The shift estimate and (2) give exponentially small residuals in
\[
                      K_jR=GK_j,\qquad DR=G\widetilde D .
\]
The [canonical choice of channels](Yin_C_F0413_v1.md#canonical) therefore applies.
Indeed the kernel at \(d=0\) is the scalar line by irreducibility, the next singular value is uniformly positive by compactness, and \(d\to0\) in probability.
The minimizing unit pair, averaged with its transposed interchange, gives
\(R_*,G_*=R_*^{\mathsf T}\) with both matrices and their inverses uniformly bounded and with exponentially small residuals.
This choice uses just \(B,S\) and the shifts, with default identities off the bounds.
The original pair differs from a scalar multiple of this pair by exponentially little, the scalar and its reciprocal being subexponentially bounded.
Absorb that scalar into \(\widehat z\).
Set
\[
                         C=G_*^{-1}S,\qquad z_0=G_*^{\mathsf T}\widehat z .
\]
By exact multiplication,
\[
       \|C\widehat L\widehat y\|+
         \|(C\widehat L)^{\mathsf T}z_0\|+
            \|\pi_{I\setminus F}(\widehat y-z_0)\|
                    \quad\text{is exponentially small}.              \tag{6}
\]
Here \(F\) includes the exceptional sites of the gauge comparison.
This uses the new \(R_*\) in the alignment, without applying a large matrix to a replacement error in a vector.

Write \(P_1=C\widehat M_{I,I}\) and \(P_0=(P_1+\tau P_1^{\mathsf T})/2\).
On \(I\) the inputs have polynomial norm with probability tending to one.
The [transpose identity for the shifted copy](Yin_C_F0413_v1.md#copies) on this square gives
\[
         P_1-P_0=\frac12 G_*^{-1}
             \sum_j K_j\otimes(\widehat E_j-(1-\sigma_j)d_j 1_n)_{I,I}
                       +\text{exponentially small error}.             \tag{7}
\]
In this application the only products of residuals with entries in that identity are on the ordinary square.
Let
\[
 \mathcal D=\mathbb C^q\otimes
       \left(\pi_I\mathcal L+\mathbb C^{P\cap I}
           +\sum_j\left(\operatorname{ran}\widehat X_{j,I,T}
                    +\operatorname{ran}\overline{\widehat X}_{j,I,T}\right)\right),
\]
where \(\pi_I\) here restricts coordinates.
This space is closed under conjugation.
After returning to the original gauge by \(\widehat U_l\), it lies in the allowed output space of the reserved row test, since the second cross term uses \(\widehat U_l^2\bar X_j\) up to a right diagonal factor.
The same spread tests thus hold in the hatted gauge, also for adjoints.
The independent laws in this gauge retain the same second moments and cutoff bounds.

In (7) use the medians plus actual diagonals and restore the true values on marked edges by sparse records.
Since \(I\) misses \(I_0\), the resulting expression differs by exponentially little.
The [common space estimate](Yin_C_F0412_v1.md#space) with [the shifts subtracted](Yin_C_F0412_v1.md#shift) shows that the left projection outside \(\mathcal D\) costs only exponentially small error in this expression.
Indeed the records add outputs supported on \(P\).
The same holds for projection on the right by the exact transpose sign of \(P_1-P_0\) and conjugation invariance of \(\mathcal D\).
Compress the recorded expression by \(\pi_{\mathcal D}\) on both sides, obtaining \(R_0\).
Then
\[
 \begin{split}
      P_1-P_0&=R_0+E,\\
      H&=R_0-C\widehat M_{I,T}\widehat M_{T,T}^{-1}\widehat M_{T,I},\\
      C\widehat L&=P_0+H+E ,
 \end{split}
\]
where \(E\) is exponentially small, \(R_0\) has polynomial norm, and both ranges of \(H,H^*\) as well as of \(R_0,R_0^*\) lie in \(\mathcal D\).
The cross columns on the second side use Hermitian symmetry.
There is no bound on the eliminated inverse.

<a id="extension"></a>
## Applying the two graph tests

By (6), \(P_1\widehat y\) and \(P_1 z_0\) lie within exponentially small errors of \(\mathcal D\).
For the second assertion use \(P_0^{\mathsf T}=\tau P_0\), the bound on \(E\) and the range of \(H^{\mathsf T}\).
Thus \(\widehat M_{I,I}(\widehat y-z_0)\) has the same property.
If \(\|\widehat y-z_0\|\) were greater than the square root of a common exponential error bound in these tests and (6), division by that norm would give a unit vector with exponentially small residual modulo \(\mathcal D\) and exponentially small norm off \(o(n)\) sites.
This contradicts [the width-one spread test](Yin_C_F0419_v1.md#statement) with detection exponent strictly below the resulting exponent.
Indeed the site diagonal blocks here are bounded with average squared norm tending to zero by (D-trunc) and elimination of all sites above one.
We obtain \(\|\widehat y-z_0\|\) exponentially small.

Now
\(P_0=C\widehat M_{I,I}-R_0-E\)
has exact sign and the [permitted data](Yin_C_F0420_v1.md#data).
The marked records are individual edge tests with \(o(n)\) endpoints in probability.
All coefficients, the correction and its space, except the allowed error, are determined by the independent data, edges touching \(A\cup T\) and these records.
For the possible bounded list of deleted sites freeze also all edges touching that list.
In [the spread proof](Yin_C_F0420_v1.md#spread) include these sites among the bounded deletions, drawing the random order on the remaining sites.
The [trial experiments](Yin_C_F0420_v1.md#restore) retain the same independent laws, since no trial uses edges to a deleted site as fresh edges, and the event that the list was outside \(A\cup T\) is known from the initial exposure.
All ordinary sizes are still \(n-o(n)\).
These observations justify applying the [common pair conclusion](Yin_C_F0420_v1.md#statement) on \(I\).
Equation (6), subexponential vector bounds and the full alignment just proved give its hypothesis (4).

This excludes the symmetric case.
For the skew case its [polar extension](Yin_C_F0420_v1.md#extension) of the full graph gives a maximal isotropic subspace within exponentially small distance of the graph of \(H|_{\mathcal D}\), with odd vertical dimension since \(q\) is even.
Extend by the zero operator on \(\mathcal D^\perp\), preserving distance and vertical dimension.
Apply the shear \((x,v)\mapsto(x,v+P_0x)\), which preserves the bilinear form and fixes vertical vectors.
It costs at most a polynomial factor in distance, by bounding the distances of unit vectors in each transformed space to the other using the norms of the shear and its inverse.
Finally addition of \(E\) to an operator moves its graph by at most \(\|E\|\), testing unit pairs on each graph.
This proves the stated necessary condition for \(C\widehat L\).

## Current assessment

[Selected decision](#decision-alignment-reviewed)

## Assessment history

### Decision alignment-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:31 |
| status | open |
| reason | The entry laws select gauges and spaces before the elimination. The constant comparison then permits testing actual witnesses even when only the minimum rank was used in preparation. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Alignment](#statement) | Common selection, symmetric exclusion and necessary odd isotropic approximation. |
| argument | [Gauges](#gauge) | Full proof starting with phase comparison from matching. |
| support | [Spaces](#preparation) | Subsequences, rank quantiles and actual constant witnesses. |
| support | [Channel change](#channel) | Unbounded correction, bounded square and sparse records. |
| support | [Graph tests](#extension) | Deletions, full alignment and parity. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and truncated diagonal condition. |
| dependency | [Reserved rows](Yin_C_F0419_v1.md#statement) | Lists, spread and additional outputs. |
| dependency | [Compatibility](Yin_C_F0419_v1.md#compatibility) | Original uses of the same choice. |
| dependency | [Differences](Yin_C_F0419_v1.md#direction) | Weighted laws and cutoff. |
| dependency | [Choice](Yin_C_F0419_v1.md#exterior) | Common selection with extra lists. |
| dependency | [Matching](Yin_C_F0412_v1.md#matching) | Deterministic exceptional vertices and probability sum. |
| dependency | [Common defect space](Yin_C_F0412_v1.md#statement) | Full inputs with truncated diagonals. |
| dependency | [Projection](Yin_C_F0412_v1.md#space) | All low rank combinations at the prepared threshold. |
| dependency | [Real shift](Yin_C_F0412_v1.md#shift) | Common scalar evaluation and range after subtraction. |
| dependency | [Canonical pair](Yin_C_F0413_v1.md#canonical) | Finite-dimensional spectral gap and transpose averaging only. |
| dependency | [Second copy](Yin_C_F0413_v1.md#copies) | Equation (5) on ordinary sites only. |
| dependency | [Records](Yin_C_F0420_v1.md#data) | Data allowed before the trial experiments. |
| dependency | [Augmented spread](Yin_C_F0420_v1.md#spread) | Including bounded deletions. |
| dependency | [Sparse experiments](Yin_C_F0420_v1.md#restore) | Independence with recorded edges. |
| dependency | [Common pair](Yin_C_F0420_v1.md#statement) | Both signs and parity. |
| dependency | [Polar extension](Yin_C_F0420_v1.md#extension) | Distance of the full graph from an isotropic space. |

### Decision alignment-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:35 |
| status | proved |
| reason | The gauge comparison uses only edge laws. Independent inspection verifies the simultaneous choice, the correction of the channel pair without bounding the eliminated inverse and the application on the smaller ordinary square. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Alignment](#statement) | Common selection, symmetric exclusion and necessary odd isotropic approximation. |
| argument | [Gauges](#gauge) | Full proof starting with phase comparison from matching. |
| support | [Spaces](#preparation) | Subsequences, rank quantiles and actual constant witnesses. |
| support | [Channel change](#channel) | Unbounded correction, bounded square and sparse records. |
| support | [Graph tests](#extension) | Deletions, full alignment and parity. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and truncated diagonal condition. |
| dependency | [Reserved rows](Yin_C_F0419_v1.md#statement) | Lists, spread and additional outputs. |
| dependency | [Compatibility](Yin_C_F0419_v1.md#compatibility) | Original uses of the same choice. |
| dependency | [Differences](Yin_C_F0419_v1.md#direction) | Weighted laws and cutoff. |
| dependency | [Choice](Yin_C_F0419_v1.md#exterior) | Common selection with extra lists. |
| dependency | [Matching](Yin_C_F0412_v1.md#matching) | Deterministic exceptional vertices and probability sum. |
| dependency | [Common defect space](Yin_C_F0412_v1.md#statement) | Full inputs with truncated diagonals. |
| dependency | [Projection](Yin_C_F0412_v1.md#space) | All low rank combinations at the prepared threshold. |
| dependency | [Real shift](Yin_C_F0412_v1.md#shift) | Common scalar evaluation and range after subtraction. |
| dependency | [Canonical pair](Yin_C_F0413_v1.md#canonical) | Finite-dimensional spectral gap and transpose averaging only. |
| dependency | [Second copy](Yin_C_F0413_v1.md#copies) | Equation (5) on ordinary sites only. |
| dependency | [Records](Yin_C_F0420_v1.md#data) | Data allowed before the trial experiments. |
| dependency | [Augmented spread](Yin_C_F0420_v1.md#spread) | Including bounded deletions. |
| dependency | [Sparse experiments](Yin_C_F0420_v1.md#restore) | Independence with recorded edges. |
| dependency | [Common pair](Yin_C_F0420_v1.md#statement) | Both signs and parity. |
| dependency | [Polar extension](Yin_C_F0420_v1.md#extension) | Distance of the full graph from an isotropic space. |
| review | [Independent review](../audits/reviews/Yin_R_F0425_v1.md#finding) | All quantifiers of the prepared selection, both signs and the odd vertical dimension condition. |
