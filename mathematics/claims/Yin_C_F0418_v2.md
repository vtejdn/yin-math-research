---
author: Yin
---

# Brown limits with truncated diagonals in the absence of a compatible skew form

<a id="statement"></a>
## A test on the irreducible factors

Use the [matrix polynomial or R1 setting](Yin_C_F0418_v1.md#statement) with (L-off), (D-trunc) and centered off-diagonal entries of second absolute moment \(1/N\).
In particular \(Q\) in an R1 realization is invertible on every finite Hermitian tuple.
Write \(R\) for the output expression, \(\mu_N\) for the empirical eigenvalue probability of \(R(W)\), \(\mu\) for the Brown probability of \(R(s)\) and \(U_\nu\) for the logarithmic potential with kernel \(\log|w-y|\).
Put \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\).

Take the monic irreducible diagonal blocks
\[
                 M=1+\sum_{j\in\mathcal A} B_j(w)\otimes W_j
\]
of the normalized linearization at a planar level, using the active set \(\mathcal A\) of each nonconstant block.
Use the [distance to signed axes](Yin_C_F0406_v3.md#statement)
\[
        d_N(\mathcal A,\sigma)=\min_{|\lambda_i|=1}
          \frac1{N^2}\sum_{i\ne h,\ j\in\mathcal A}
                 (1-\Re(\sigma_j\bar\lambda_i\lambda_h
                                          N\mathbb E[(W_{j,ih})^2])).
\]
Call an invertible channel matrix \(S\) a compatible skew form for \(\sigma\) if
\[
               S^{\mathsf T}=-S,\qquad S B_j=\sigma_j B_j^{\mathsf T} S
                                  \qquad(j\in\mathcal A).                \tag{1}
\]

It suffices for the limits below that at almost every level, for every nonconstant block and every pattern \(\sigma\) with \(\liminf_N d_N(\mathcal A,\sigma)=0\), (1) has no solution.
One may also allow blocks with [exact signed input axes](Yin_C_F0418_v1.md#classes), including the diagonal requirement there.
The tests can be combined on subsequences.
For example the no-skew test covers arbitrary directions when all nonconstant blocks have odd size.
It also covers all blocks of size two whose active colors jointly approach the real axis after one common deterministic diagonal unitary conjugation, with arbitrary real diagonals subject to (D-trunc).
Indeed here the only possible limiting pattern is all plus, and in size two each \(S B_j\) in (1) would be skew, hence proportional to \(S\), contradicting irreducibility.

Under the sufficient conditions,
\[
 \begin{split}
       \mu_N&\Rightarrow\mu\quad\text{in probability},\qquad
                    \mathbb E\mu_N\Rightarrow\mu,\\
       U_{\mu_N}-\ell(\mu_N)&\longrightarrow U_\mu-\ell(\mu)
               \quad\text{in probability in every finite }L^p_{\rm loc}
                                                  \quad(1\le p<\infty).
 \end{split}
\]
The norm errors on fixed disks tend to zero in every finite positive moment.
Ordinary potential convergence in these norms in probability holds exactly when \(\ell(\mu_N)\to\ell(\mu)\) in probability.
All conclusions hold for arbitrary cross-size couplings.
There is no assertion here that the presence of (1) prevents convergence.

<a id="obstruction"></a>
## A consequence even for a skew form

From every subsequence one can extract another and choose the common level-independent eliminated set \(T\) by the [alignment construction](Yin_C_F0421_v1.md#statement).
For \(O=T^c\) write
\[
                  L=M_{O,O}-M_{O,T}M_{T,T}^{-1}M_{T,O}.
\]
The [two-level formula](Yin_C_F0418_v1.md#statement) holds there with these Schur complements.
Under the sufficient conditions every block has \(N^{-1}\log^-s_1(L)\to0\) in joint probability at an independent uniform level on a fixed disk, where \(s_1\) is the least singular value.
Thus \(\ell(\mu_N)-\ell(\mu)=b_N+o_{\mathbb P}(1)\) there with [the coefficient computed from that set](Yin_C_F0418_v1.md#coefficient).

More generally, take any events of probability bounded below positively on which \(s_1(L)\le e^{-bN}\) for some fixed \(b>0\) in a given nonconstant block.
The level is uniform on a fixed bounded positive-area patch of fixed block pattern, independently of the entries.
Along a further subsequence one can retain subevents still of probability bounded below positively with all the following properties.

* For the active colors there is a fixed sign pattern with \(d_N(\mathcal A,\sigma)\to0\) and a form (1), bounded with bounded inverse.
* In a deterministic gauge \(\widehat U\) from [the entry laws](Yin_C_F0421_v1.md#gauge), and with a uniformly bounded and boundedly invertible channel matrix \(C\) chosen using the coefficients and diagonals alone, the graph of
\[
                         C\widehat U_O^* L\widehat U_O
\]
  is within \(e^{-cN}\), for a fixed \(c>0\), of a maximal isotropic space of odd vertical dimension for \(x^{\mathsf T}u+v^{\mathsf T}y\) on pairs \((x,v),(y,u)\).
  Use the projection distance and the definition of vertical dimension in the alignment statement.
  This assertion is on **all** ordinary sites \(O\).
  The graph is that of the actual Schur complement, with no truncation of the eliminated inverse.

<a id="preparation"></a>
## Choosing two sites after preparing the common gauges

Start on an arbitrary subsequence, passing further so that all the finitely many distances \(d_N\) have limits.
At most one pattern per active set has zero limit by the [nonnegative phase sum](Yin_C_F0406_v4.md#axes).
Where the tuple is equivalent to its signed transpose take a [measurable intertwiner](Yin_C_F0406_v2.md#exact)
\[
          S B_j=\sigma_j B_j^{\mathsf T}S,\quad S^{\mathsf T}=\tau S,
              \quad K_j=S B_j,\quad K_j^{\mathsf T}=\tau\sigma_j K_j .
\]
Use countably many [compact patches](Yin_C_F0394_v4.md#compression) covering the plane up to a null set, refining by block pattern, active colors, equivalences, transpose signs, bounds on \(S,S^{-1}\) and lower bounds on active norms.
For the equivalent cases prescribe every such block with a uniform independent level on its patch in the [common construction](Yin_C_F0421_v1.md#preparation).
Take all colors for the construction and the required initial sites above diagonal size one.
This supplies the asserted extraction and \(T\).
The [compatibility of the reserved rows](Yin_C_F0419_v1.md#compatibility) gives the two-level formula.

Suppose the events in the obstruction assertion have probability at least \(p>0\).
Pass to a patch of the exhaustion retaining a positive lower bound on a subsequence.
Indeed the complement of a finite subfamily can have arbitrarily small area within the given bounded set.
Use the ambient law uniform on the chosen patch, keeping the original level restriction within the events if necessary.
If no pattern has zero limit, or the zero-limit pattern has inequivalent tuple, use the [second coefficient test](Yin_C_F0417_v1.md#statement).
One can exhaust further by fixed positive lower bounds on the distance in its (2), since inequivalence means positive coefficient distance.
The eliminated inverse exists almost surely by the [principal characteristic determinant](Yin_C_F0418_v1.md#statement).
The second test contradicts the lower bound.
We are left with one compatible pattern and the preceding \(S\), possibly symmetric.
Reindex the active colors by \(1,\ldots,g\).

Use [the bounded enlargement](Yin_C_F0417_v1.md#border) \(F_{\rm aug}\) with identity multiplier and its low-cost [ordered deletion list](Yin_C_F0417_v1.md#restore).
Choose the first two sites \(a,a'\) deterministically outside the reserved set \(A\), with the following additional requirements.
In coordinates minimizing the distance to the pattern, require the good mean defect rows of [the phase normalization](Yin_C_F0406_v4.md#phase).
Also require that deletion erases \(o(1)\) squared Hilbert--Schmidt norm in probability from orthonormal frames of every fixed one of the following physical spaces on **all** ordinary sites.
Use each of the spaces \(\mathcal D\) from [the channel change](Yin_C_F0421_v1.md#channel) taken with \(I=O\), for every included \(l\) of this specification.
They have dimension \(o(N)\) in probability, including the channel factor.
No witness or later gauge choice is needed to define them.
The trace bound for the deletion list, with the frames extended by zero, works for any fixed finite subfamily and therefore for a sufficiently slowly increasing subfamily.
All the extra mean defect requirements hold at \(N-o(N)\) sites by the minimizing property.
The choices precede sampling of any edges or levels.
In particular the two sites miss \(T\) with probability tending to one.

Use the second diagonal conjugation of the phase normalization, with phases on old sites from the coordinate medians for color one at \(a\), leaving the two new sites unchanged.
The old sites include \(T\), and have number \(n=N-2\).
Use the weighted differences at the fresh sampling cutoff of the enlargement, with second moment \(1/N\), defining the phases for every deterministic old position before any random omissions.
The mass is \((2+o(1))/N\) uniformly at the good positions by [the difference estimates](Yin_C_F0405_v1.md#signs).
Use phases one at omitted bad positions.
Write \(W_j\) in these final coordinates for the moment, and \(p_{ij}\) for the rotated median phases in that proof.
Then \(p_{i1}=1\), \(\sum_{i,j}|p_{ij}-1|^2=o(n)\), and
\[
                     \sum_j\mathbb E\|X_j-\sigma_j X_j^{\mathsf T}\|_{\rm HS}^2
                                                          =o(N)         \tag{2}
\]
for the full zero-diagonal parts.
Conjugate the enlargement in its ordinary sites only, carrying along the same two frames on those sites.
The squared row costs are unchanged.
In particular the initial choice of sites did not depend on the second conjugation.

<a id="conditional"></a>
## From a pair of fresh sites to the old equations

Let \(I=O\setminus\{a,a'\}\).
Freeze as in [the signed test after elimination](Yin_C_F0417_v1.md#signed), leaving fresh only edges from the pair to the permitted old ordinary sites.
Use \(M_0\) for the original old pencil on \(n\) sites and \(F_0\) for the corresponding principal matrix of \(F_{\rm aug}\), keeping the additional coordinates.
We use subexponential for a bound \(e^{o(n)}\) with deterministic rates and exponential smallness for an upper bound \(e^{-cn}\) with fixed \(c>0\), allowing reductions in the exponent.

Retain frozen data with conditional probability of the given events bounded below by half the ambient positive lower bound.
These sets have probability bounded below positively, and the intersections with the given events retain positive probability.
On the events the enlarged matrix has the indicated exponentially small value by lifting.
Impose on the frozen data the bounds on sizes, revealed norms in the enlargement, frame erasures, old second singular value, spread tests, ordinary norm retention and capped covariance tests in the signed proof.
These bounds concern only the frozen data, with the last tests imposed as implications at each fixed rational residual exponent.
Use a sufficiently slowly increasing finite list, with failure budgets below any fixed fraction of the positive lower bound, as in [the uniform old data argument](Yin_C_F0406_v4.md#old).
The tests on the additional physical spaces involving all sites can wait until after undoing the conditioning.
No bound is imposed on the input diagonals at \(T\) or on the eliminated inverse.

By [the pair experiment with offsets](Yin_C_F0410_v1.md#pair) and its [application to the enlargement](Yin_C_F0417_v1.md#signed), uniformly on the retained frozen data,
\[
                  s_1(F_0)\le e^{-a_0 n},\qquad s_2(F_0)\ge e^{-o(n)}
\]
for some fixed \(a_0>0\).
Indeed a sequence violating all fixed first exponents would give old count zero, contrary to the positive conditional probability.
For bottom unit right and left vectors \(Y,W\) of \(F_0\), at a fixed \(c_0>0\) the probability for \(q+1\) independent columns
\[
                      \binom{\theta B_j Y_i}
                                {\bar\theta B_j^{\mathsf T}\bar W_i}
\]
to have least singular value at least \(e^{-c_0 n}\) tends to zero uniformly.
Here the site is uniform among the permitted old ordinary sites, the color uniform among active colors and \(\theta\) has the weighted direction law in the final gauge at site \(a\).
This follows from the same pair experiment at old count one.
Uniformity follows by the [repeated exponent selection](Yin_C_F0406_v4.md#old), since any sequence of these frozen data satisfies its fixed hypotheses.
Each projection separately gives a basis from \(q\) columns with inverse cost at most \(e^{\epsilon n}\) with probability bounded below for each fixed \(\epsilon>0\), by [the basis argument](Yin_C_F0407_v1.md#witnesses) using the ordinary spread of the enlargement.

Use [the correction](Yin_C_F0417_v1.md#adjust) and extend through \(T\) as in the signed proof.
Call the resulting vectors \(Y',W'\) on all old sites.
They have exponentially small residuals for \(M_0,M_0^*\), change the ordinary parts of \(Y,W\) by at most \(2e^{-a_0 n}\) each, and have ordinary norms between \(N^{-C_0}\) and two.
Set
\[
    y=Y',\quad z=S^{-\mathsf T}\bar W',\quad
                  A_1=S M_0,\quad U_1=\tau A_1^{\mathsf T}.
\]
On \(I\), \(y_I,z_I\) have exponentially small residuals respectively for \(S L_{I,I}\) and \((S L_{I,I})^{\mathsf T}\), where \(L\) is in the final gauge.
This uses exact solution of the eliminated equations.

Multiplying the probe projections by \(S,\tau\), respectively, and changing the ordinary vectors by the correction gives
\[
                         \binom{\theta K_j y_i}
                                   {\sigma_j\bar\theta K_j z_i}
\]
since \(B_j^{\mathsf T}S^{\mathsf T}=\tau\sigma_j K_j\).
All the probe bounds persist, decreasing \(c_0\) below \(a_0\) and the original exponent.
Use [the graph recovery from the probes](Yin_C_F0406_v4.md#graph).
It gives \(G\) with \(G,G^{-1}\) subexponentially bounded and site maps
\[
       T_i(G)=\left(\sum_j K_j^*K_j\right)^{-1}
                            \sum_j p_{ij} K_j^*G K_j,\qquad
                        \mathcal T=\operatorname{diag}_i T_i(G).
\]
Indeed the basis and volume comparisons there use only the ordinary columns, and the weighted median comparison costs the excluded \(o(n)\) sites.
For a set \(F\supset T\) of \(o(n)\) old sites and a fixed \(v_0>0\) we have
\[
 \begin{split}
       \|A_1 y\|+\|U_1 z\|+\|\pi_{F^c}(y-\mathcal Tz)\|&\le e^{-v_0 n},\\
               \|(K_j T_i(G)-p_{ij}G K_j)z_i\|&\le e^{-v_0 n}
                                             \qquad(i\notin F).        \tag{3}
 \end{split}
\]
Only the restrictions of \(y,z\) off \(T\) have any norm bound.

<a id="constraints"></a>
## Testing the old equations without controlling the extended vector on the eliminated sites

Use [the erasure and product minimization in the signed test](Yin_C_F0417_v1.md#signed) at one sufficiently small fixed fraction, giving \(r\ge e^{-o(n)}\) and \(E_0\subset I\) with
\[
        v=\bar W'/r,\quad \kappa I_q\preceq\sum_{i\in E_0}v_i v_i^*
                     \preceq I_q,\quad \max_{i\in E_0}\|v_i\|\le L_0/\sqrt n.
\]
Thus \(M_0^{\mathsf T}v\) is exponentially small and \(\|v_I\|\le e^{o(n)}\).
Throughout this step use [the frozen constraint theorem](Yin_C_F0409_v1.md#statement), equation (3) there, **on the original old equations**, for which there is no restriction on \(\|v\|\) outside the cap.
For its normalization scale the \(n\)-site inputs by \(\sqrt{N/n}\) and the coefficients by \(\sqrt{n/N}\), preserving the product, compact margins, (L-off) and (D-trunc).
The old sites are a deterministic principal restriction and the coefficients use only the independent level.
Apply all its probability conclusions in the ambient law, retaining the original events and the good frozen data afterwards.
We count all possible exceptional sets in the lists, with no conditioning on membership in the eliminated set.

First one has, for fixed \(v_1>0\), after enlarging \(F\) by \(o(n)\) sites,
\[
              \|K_j T_i(G)-p_{ij}G K_j\|\le e^{-v_1 n}
                                                  \qquad (i\notin F).  \tag{4}
\]
For each color take frozen row set empty and use the site diagonal test with blocks
\[
                    (K_j T_i(G_0)-p_{ij}G_0K_j) S^{-\mathsf T}
\]
off each candidate \(F\), zero on \(F\).
Take a parameter mesh for \(\|G\|\le e^n\) of width \(e^{-(3+2v_0)n}\), with \(e^{O(n)}\) total choices including sets.
By (3) and \(S^{-\mathsf T}v=z/r\), the image of \(v\) at the nearest center has norm at most \(e^{-v_0 n/2}\) for large sizes.
The mesh error uses only \(v_I\).
Hence at most \(\delta n\) singular values can reach \(e^{-v_0 n/4}\) for each fixed \(\delta>0\), with probability tending to one on the events.
Use a slowly decreasing \(\delta\), return to \(G\), and use the separate site blocks and boundedness of \(S\).
This proves (4).

Set all diagonal entries larger than one in absolute value to zero for the next **comparison matrices** only.
Call the old inputs so changed \(W_j^c\), and write
\[
       A_c=S+\sum_j K_j\otimes W_j^c,\qquad U_c=\tau A_c^{\mathsf T}.
\]
Their norms are polynomial with probability tending to one.
Take a deterministic partition into a fixed sufficiently large number \(m_0\) of nearly equal cells as in [the stacked row theorem](Yin_C_F0414_v1.md#statement), with \(2L_0^2/m_0<\kappa/2\).
For each cell \(J\),
\[
             \nu_{\exp(-v_2 n)}
                \begin{pmatrix}
                        (U_c)_{J,:}\\
                        (G^{-1} A_c\mathcal T)_{J,:}
                \end{pmatrix}\le q|J|+o(n)                             \tag{5}
\]
for some fixed \(v_2>0\), where \(\nu_t\) counts singular values above \(t\).

Indeed prescribe, for each \(J,F,G_0\), the matrix
\[
          \begin{pmatrix}
                 P_U (U_c)_{J,:}\\
                 P_A (A_c\mathcal T(G_0))_{J,:}
          \end{pmatrix} S^{-\mathsf T}
\]
where \(P_U\) projects perpendicular to the sum of the ranges of \((U_c)_{J,F},(U_1)_{J,F}\), and \(P_A\) uses \((A_c)_{J,F},(A_1)_{J,F}\) in the same way.
Use frozen row set \(J\).
These tests use only incident edges, diagonals and independent specifications.
Both maps vanish on the columns of \(F\) for **every** center.
The remaining columns of the two comparison pencils agree with the originals for actual \(F\).
Using both ranges accounts for the changed columns at \(J\cap T\) and costs at most \(2q|F|\) rows on each side.

For the actual \(F\) and nearest center the first component on \(v\) is \(P_U(U_1z)_J/r\).
The second at \(G\) is
\[
         P_A(A_1 y)_J/r+
                   P_A(A_1)_{J,F^c}(\mathcal T z-y)_{F^c}/r .
\]
Both norms are exponentially small by (3).
The mesh costs at most its width times a polynomial times \(\|v_I\|\), and the off-\(F\) columns have polynomial norm.
This gives total error at most \(e^{-v_0 n/2}\) for large sizes.
The cap set \(E_0\setminus J\) retains covariance at least \((\kappa/2) I_q\).
Apply the same singular count implication at threshold \(e^{-v_0 n/4}\), then let the excess fraction tend to zero sufficiently slowly.
Remove the right factor, return to \(G\) in the cut matrices, undo both projections at rank cost \(O(|F|)\) and multiply the second row group by \(G^{-1}\).
All norm costs are subexponential.
This proves (5).

<a id="channel"></a>
## Passing from the two row systems to a common channel map

In (5) keep the diagonal blocks of \(G^{-1}A_c\mathcal T\) and replace each off-diagonal block at \((i,h)\) by
\(\sum_j p_{hj}(W_j)_{ih}K_j\).
By (4) this costs rank \(o(n)\) from columns of \(F\) and exponentially small norm elsewhere.
As in [the stacked comparison before elimination](Yin_C_F0406_v4.md#finish), apply the stacked row theorem.
Its mean hypothesis is (2), its kernel margin follows from irreducibility and the bounds on \(S\), and its simultaneous diagonal tests allow the diagonal blocks to depend on \(G\).
Use real reciprocal rescaling of the noise blocks for the normalization, as above.
We obtain uniformly bounded \(D_i\) with \(\mathcal D_1=\operatorname{diag}_i D_i\) satisfying at some fixed \(v_3>0\)
\[
 \max_j\|D_i K_j-p_{ij}K_j\|\le e^{-v_3 n}\quad\text{off }o(n)\text{ sites},
 \qquad
       \nu_{\exp(-v_3 n)}(G^{-1}A_c\mathcal T-\mathcal D_1 U_c)=o(n).
\]
Here we returned to the original cut product at the same rank and norm costs.

Now (4) and \(p_{i1}=1\) allow the [common channel map implication](Yin_C_F0415_v1.md#statement) on the cut inputs.
It gives invertible \(R_0,G_0'\) with subexponential norms and inverse norms, \(T_i(G)-R_0\) exponentially small off \(o(n)\) sites, and for some \(v_4>0\)
\[
 \begin{split}
         \max_j\|K_j R_0-G_0' K_j\|&\le e^{-v_4 n},\\
 \nu_{\exp(-v_4 n)}
        \left(((G_0')^{-1} S R_0-S)\otimes 1_n+
             \sum_j K_j\otimes(W_j^c-\sigma_j(W_j^c)^{\mathsf T})\right)
                                                      &=o(n).
 \end{split}
\]
Restore the omitted diagonals and the two fresh sites in the second test at rank cost \(O(q|T|+q)\).
No size estimate on any restored value is needed.
By (3), \(y_I-R_0z_I\) is exponentially small off \(o(n)\) sites, since \(z_I\) has bounded norm.
Divide both restricted vectors by \(\|y_I\|\ge N^{-C_0}\).
Together with their corrected residuals this establishes all the [alignment hypotheses](Yin_C_F0421_v1.md#statement) at some fixed exponent in \(N\) with deterministic bounds.
The probability estimates used after the original selection were ambient high probability estimates.
Thus we still have subevents of the original events with positive lower probability.
The alignment theorem applies with the two deterministic sites deleted and excludes \(\tau=1\).

<a id="return"></a>
## Returning from the restriction to the whole ordinary graph

Suppose \(\tau=-1\).
Return to the original coordinates and now put hats for the deterministic gauge supplied by the alignment theorem at one fixed admissible \(l\).
Use its \(C\) and the skew part \(P_0\) of \(C\widehat M_{O,O}\) on **all** ordinary sites.
Its restriction to \(I\) is exactly the corresponding skew part there.
The [channel estimate](Yin_C_F0421_v1.md#channel) applies also on \(O\), since the rank bound was for the full inputs and the construction of the channel used no deletion.
In particular
\[
                 C\widehat L=P_0+H+E
\]
on \(O\), with \(P_0\) of polynomial norm, \(E\) exponentially small and \(H,H^*\) ranging in the prepared conjugation-invariant space \(\mathcal D\) for this \(l\).
No bound on \(H\) follows or is needed.
If the pair of specification and \(l\) had not been included the positive probability would contradict [the preparation argument](Yin_C_F0421_v1.md#preparation).

The graph on \(I\) is exponentially close to a maximal isotropic space of odd vertical dimension.
Subtract \(P_0|_{I,I}\) by a shear preserving the form, then remove \(E_{I,I}\) at exponentially small cost in graph distance, as in [the graph transfer](Yin_C_F0421_v1.md#extension).
Thus the same statement holds for \(H_{I,I}\), even though the full and restricted projections used in forming the correction may differ.

Let \(D_I=\pi_I\mathcal D\) and \(J:\mathcal D\rightarrow D_I\) be restriction.
It has least singular value at least \(1/2\) with probability tending to one by the earlier trace choice, and commutes with conjugation.
The compression \(H_{I,I}\) is supported on \(D_I\) on both sides, where it equals \(J(H|_{\mathcal D})J^*\).
Extend \(J\) to a real invertible map from the full ordinary space to the space on \(I\) plus \(2q\) extra coordinates.
On \(\mathcal D^\perp\) take a real isometry onto \(D_I^\perp\) in the target including the extra coordinates, using real orthonormal bases.
Write \(J_e\) for this extension, with norm and inverse norm at most two.
Extend the graph on \(I\) and its approximating space by the graph of zero on the extra coordinates.
Apply
\[
                    (x,v)\mapsto(J_e^*x,J_e^{-1}v).
\]
This preserves the bilinear form and the vertical dimension, and sends the extended graph exactly to that of \(H\).
The distance cost is bounded by the product of the operator and inverse norms.
Adding \(P_0\) and \(E\) back gives the claimed exponential approximation to the full graph with the same parity.

Under the no-skew test this obstruction is excluded.
The other allowed blocks with exact input signs have the first-index estimate by [the exact sign test](Yin_C_F0418_v1.md#last).
Consequently the sum of the remaining negative logarithms divided by \(mN\) in the two-level formula tends to zero in joint probability on every disk, by exhaustion and finiteness of the block count, with \(m\) the output size in channels.
The [two-level equivalences](Yin_C_F0418_v1.md#two) now prove all the limits and the scalar offset assertion along the extracted subsequence.
Since every subsequence permits this extraction, the limits independent of the eliminated set hold on the original sequence.

## Current assessment

[Selected decision](#decision-skew-reviewed)

## Assessment history

### Decision skew-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:36 |
| status | open |
| reason | The tests on the old vector retain its full equations and project away all exceptional inputs before using any mesh. A real change of coordinates restores the deleted sites in the necessary graph condition. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown limits](#statement) | Sufficient block tests and centered limits. |
| statement | [Obstruction](#obstruction) | Extraction and odd vertical dimension on all ordinary sites. |
| argument | [Preparation](#preparation) | Full proof from the choice of gauges and sites. |
| support | [Old equations](#conditional) | Probability of frozen data, probe estimates and extended singular vectors. |
| support | [Constraints](#constraints) | Site and grouped tests, projection of both original and cut columns. |
| support | [Channel](#channel) | Common channel test for full rank comparisons. |
| support | [Return](#return) | Undoing restriction and deduction of the output limits. |
| dependency | [Two-level formula](Yin_C_F0418_v1.md#statement) | Setting, principal invertibility, scalar correction and two-level test. |
| dependency | [Exact input axes](Yin_C_F0418_v1.md#classes) | Additional sufficient case. |
| dependency | [Coefficient](Yin_C_F0418_v1.md#coefficient) | Scalar offset using the actual eliminated set. |
| dependency | [Centered limits](Yin_C_F0418_v1.md#two) | Probability, mean and moment conclusions. |
| dependency | [Exact signs](Yin_C_F0418_v1.md#last) | Vanishing first loss for exact signed inputs. |
| dependency | [Distances](Yin_C_F0406_v3.md#statement) | Mean identity and equivalence criterion. |
| dependency | [Signs](Yin_C_F0406_v4.md#axes) | Uniqueness of pattern along a subsequence. |
| dependency | [Intertwiners](Yin_C_F0406_v2.md#exact) | Choice of form at compatible coefficients. |
| dependency | [Patches](Yin_C_F0394_v4.md#compression) | Fixed patterns and compact exhaustion. |
| dependency | [Common alignment](Yin_C_F0421_v1.md#statement) | Selection and exclusion on the old sites. |
| dependency | [Deterministic gauges](Yin_C_F0421_v1.md#gauge) | Definition at a fixed rate. |
| dependency | [Selection](Yin_C_F0421_v1.md#preparation) | Common space lists, prescribed before site selection. |
| dependency | [Ordinary decomposition](Yin_C_F0421_v1.md#channel) | Shift, records and full correction space. |
| dependency | [Graph transfer](Yin_C_F0421_v1.md#extension) | Addition of a skew part or an exponentially small error. |
| dependency | [Compatibility](Yin_C_F0419_v1.md#compatibility) | Same elimination tests for the extended construction. |
| dependency | [Coefficient test](Yin_C_F0417_v1.md#statement) | Separated triples and second singular value. |
| dependency | [Enlargement](Yin_C_F0417_v1.md#border) | Bounded border, lifting and small row costs. |
| dependency | [Restoration](Yin_C_F0417_v1.md#restore) | Choice of sites, frozen data and old second singular value. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Pair experiment, normalization after erasure and covariance on old sites. |
| dependency | [Correction](Yin_C_F0417_v1.md#adjust) | Exact additional equations and ordinary norms. |
| dependency | [Phases](Yin_C_F0406_v4.md#phase) | Extra rotation and prescribed phases. |
| dependency | [Difference weights](Yin_C_F0405_v1.md#signs) | Uniform normalization for permitted positions. |
| dependency | [Old data](Yin_C_F0406_v4.md#old) | Positive conditional failures and uniform exponent selection. |
| dependency | [Offsets](Yin_C_F0410_v1.md#pair) | Two-site experiment on a bounded enlargement. |
| dependency | [Probe bases](Yin_C_F0407_v1.md#witnesses) | Separate spanning bounds. |
| dependency | [Graph recovery](Yin_C_F0406_v4.md#graph) | Volume comparison and rotated median conversion. |
| dependency | [Row tests](Yin_C_F0409_v1.md#statement) | Singular count with arbitrary vector outside the cap. |
| dependency | [Stacked rows](Yin_C_F0414_v1.md#statement) | Simultaneous diagonal choices on the cut pencils. |
| dependency | [Comparison](Yin_C_F0406_v4.md#finish) | Replacing the off-diagonal coefficients. |
| dependency | [Common map](Yin_C_F0415_v1.md#statement) | One invertible channel matrix and low rank at exponential accuracy. |

### Decision skew-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:43 |
| status | proved |
| reason | The enlarged pair test and the projected original equations give a common channel map despite the unbounded extension coordinates. Independent inspection confirms the sufficient limits and the transfer of the necessary skew approximation back to all ordinary sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown limits](#statement) | Sufficient block tests and centered limits. |
| statement | [Obstruction](#obstruction) | Extraction and odd vertical dimension on all ordinary sites. |
| argument | [Preparation](#preparation) | Full proof from the choice of gauges and sites. |
| support | [Old equations](#conditional) | Probability of frozen data, probe estimates and extended singular vectors. |
| support | [Constraints](#constraints) | Site and grouped tests, projection of both original and cut columns. |
| support | [Channel](#channel) | Common channel test for full rank comparisons. |
| support | [Return](#return) | Undoing restriction and deduction of the output limits. |
| dependency | [Two-level formula](Yin_C_F0418_v1.md#statement) | Setting, principal invertibility, scalar correction and two-level test. |
| dependency | [Exact input axes](Yin_C_F0418_v1.md#classes) | Additional sufficient case. |
| dependency | [Coefficient](Yin_C_F0418_v1.md#coefficient) | Scalar offset using the actual eliminated set. |
| dependency | [Centered limits](Yin_C_F0418_v1.md#two) | Probability, mean and moment conclusions. |
| dependency | [Exact signs](Yin_C_F0418_v1.md#last) | Vanishing first loss for exact signed inputs. |
| dependency | [Distances](Yin_C_F0406_v3.md#statement) | Mean identity and equivalence criterion. |
| dependency | [Signs](Yin_C_F0406_v4.md#axes) | Uniqueness of pattern along a subsequence. |
| dependency | [Intertwiners](Yin_C_F0406_v2.md#exact) | Choice of form at compatible coefficients. |
| dependency | [Patches](Yin_C_F0394_v4.md#compression) | Fixed patterns and compact exhaustion. |
| dependency | [Common alignment](Yin_C_F0421_v1.md#statement) | Selection and exclusion on the old sites. |
| dependency | [Deterministic gauges](Yin_C_F0421_v1.md#gauge) | Definition at a fixed rate. |
| dependency | [Selection](Yin_C_F0421_v1.md#preparation) | Common space lists, prescribed before site selection. |
| dependency | [Ordinary decomposition](Yin_C_F0421_v1.md#channel) | Shift, records and full correction space. |
| dependency | [Graph transfer](Yin_C_F0421_v1.md#extension) | Addition of a skew part or an exponentially small error. |
| dependency | [Compatibility](Yin_C_F0419_v1.md#compatibility) | Same elimination tests for the extended construction. |
| dependency | [Coefficient test](Yin_C_F0417_v1.md#statement) | Separated triples and second singular value. |
| dependency | [Enlargement](Yin_C_F0417_v1.md#border) | Bounded border, lifting and small row costs. |
| dependency | [Restoration](Yin_C_F0417_v1.md#restore) | Choice of sites, frozen data and old second singular value. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Pair experiment, normalization after erasure and covariance on old sites. |
| dependency | [Correction](Yin_C_F0417_v1.md#adjust) | Exact additional equations and ordinary norms. |
| dependency | [Phases](Yin_C_F0406_v4.md#phase) | Extra rotation and prescribed phases. |
| dependency | [Difference weights](Yin_C_F0405_v1.md#signs) | Uniform normalization for permitted positions. |
| dependency | [Old data](Yin_C_F0406_v4.md#old) | Positive conditional failures and uniform exponent selection. |
| dependency | [Offsets](Yin_C_F0410_v1.md#pair) | Two-site experiment on a bounded enlargement. |
| dependency | [Probe bases](Yin_C_F0407_v1.md#witnesses) | Separate spanning bounds. |
| dependency | [Graph recovery](Yin_C_F0406_v4.md#graph) | Volume comparison and rotated median conversion. |
| dependency | [Row tests](Yin_C_F0409_v1.md#statement) | Singular count with arbitrary vector outside the cap. |
| dependency | [Stacked rows](Yin_C_F0414_v1.md#statement) | Simultaneous diagonal choices on the cut pencils. |
| dependency | [Comparison](Yin_C_F0406_v4.md#finish) | Replacing the off-diagonal coefficients. |
| dependency | [Common map](Yin_C_F0415_v1.md#statement) | One invertible channel matrix and low rank at exponential accuracy. |
| review | [Independent review](../audits/reviews/Yin_R_F0422_v2.md#finding) | Truncated diagonals, sufficient coefficient classes, centered moments and necessary odd vertical dimension along an extraction. |
