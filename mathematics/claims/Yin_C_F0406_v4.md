---
author: Yin
---

# Brown limits in probability for matrix polynomials and everywhere defined Hermitian realizations under the off-diagonal Lindeberg condition

<a id="statement"></a>
## The probability and mean limits

Use the [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and
\[
             N^{-1}\sum_{i=1}^N\log(1+|W^{(N)}_{j,ii}|)
                                  \longrightarrow0
                           \quad\text{in probability for every color}. \tag{1}
\]
The strict upper entries are centered and have second absolute moment \(1/N\) after normalization.
There is no restriction on their pseudovariances, atoms, or the dependence between real and imaginary parts.
The diagonal entries are real and need not be centered.

Let \(R\) be any fixed square matrix polynomial or an [R1 realization](Yin_C_F0394_v4.md#statement)
\[
              R=D-CQ^{-1}B
\]
with affine ports and affine denominator invertible on every finite Hermitian tuple.
Let \(\mu_N\) be the empirical eigenvalue probability of \(R(W^{(N)})\) with algebraic multiplicities, and \(\mu\) the Brown probability of \(R(s)\) at free centered unit-variance semicirculars, with normalized traces.
Then
\[
 \begin{split}
       \mu_N&\Rightarrow\mu\quad\text{in probability},\qquad
                        \mathbb E\mu_N\Rightarrow\mu,\\
       \|U_{\mu_N}-U_\mu\|_{L^p(D_\rho)}&\longrightarrow0
                             \quad\text{in probability}
                           \qquad (1\le p<\infty,\ 0<\rho<\infty).
                                                                    \tag{2}
 \end{split}
\]
Here \(U_\nu(w)=\int\log|y-w|\,d\nu(y)\), \(D_\rho=\{w:|w|<\rho\}\).
All conclusions are independent of the cross-size coupling.

With bounded average **raw** diagonal second moments in each color, meaning
\(\sup_N N^{-1}\sum_i\mathbb E|\zeta^{(N)}_{j,ii}|^2<\infty\) where \(W^{(N)}_{j,ii}=\zeta^{(N)}_{j,ii}/\sqrt N\), (1) is automatic.
Every finite positive power of the norm difference in (2) then tends to zero in expectation.
For a finite-tuple growth bound \(\|R(X)\|\le C_0(1+\max_j\|X_j\|)^k\), \(k>0\), continuous tests of growth \(O(1+|y|^r)\), \(r>0,\ kr\le2\), converge in mean absolute error.
One can take the degree of a nonconstant matrix polynomial for \(k\).

For a general realization with \(Q(s)\) injective, under the same diagonal moment condition, the [slow regularization conclusions](Yin_C_F0406_v1.md#star) hold without any assumption on edge directions.
Namely at
\[
                 R_t=D-C(Q^*Q+tI)^{-1}Q^*B
\]
there exists a deterministic integer sequence \(J(N)\uparrow\infty\) so that for every deterministic integer sequence \(1\le j(N)\le J(N)\) with \(j(N)\to\infty\), \(t=1/j(N)\), the weak and local potential limits in (2) and the norm expectation conclusions hold with the affiliated Brown target for \(R(s)\).
All continuous tests of growth \(O((1+\log^+|y|)^r)\), \(0<r<\infty\), converge in mean absolute error.
This assertion is about regularized finite evaluations.
The proof below uses an independent area level and establishes neither prescribed-level logarithmic estimates nor summability of the probability errors.

<a id="axes"></a>
## Reducing a failure to a compatible signed tuple

For a normalized monic diagonal block at level \(w\) write
\[
                  M= I+\sum_j B_j(w)\otimes W_j^{(N)} .
\]
Use the [normalized linearization and compact patches](Yin_C_F0394_v4.md#compression).
Constant blocks are identities.
In a nonconstant block keep only the active colors, numbered \(1,\ldots,g\).
Its \(q\)-square coefficient tuple is irreducible.
We prove on every such positive-area Borel patch with fixed pattern and active set, for independent uniform \(w\) there and every \(b>0\),
\[
                      \mathbb P\{s_1(M)\le e^{-bN}\}\to0 .              \tag{3}
\]
By [the one remaining value criterion](Yin_C_F0406_v2.md#statement) this suffices.

Suppose a failure probability stays bounded below positively on a subsequence.
Pass further so all the finitely many deterministic [distances to signed axes](Yin_C_F0406_v3.md#statement) \(d_N(A,\sigma)\) have limits, using \(A\) there for the active set.
At most one sign pattern can have limit zero.
Indeed two vanishing distances with opposite signs in one color would give unit ratios \(\lambda_i\) of the two choices of site phases with \(\bar\lambda_i\lambda_l\) tending to \(-1\) in mean square on ordered pairs.
To see this, each gauged pseudovariance has modulus at most one and converges in mean square to its indicated unit sign, by the defining real-part loss.
Comparing the two expressions gives the ratio assertion.
It contradicts \(N^{-2}\sum_{i,l}\bar\lambda_i\lambda_l\ge0\).

By the [common phase criterion](Yin_C_F0406_v3.md#statement), applied on the Borel set where its condition (2) holds, the failure must persist for one sign pattern with zero limiting distance on a positive-area set of levels where the signed transpose tuples are equivalent.
Restrict to that set.
Use the deterministic common diagonal unitary supplied by the distance minimization.
Writing \(X_j\) for the zero-diagonal parts in these coordinates gives
\[
                     \sum_j\mathbb E\|X_j-\sigma_j X_j^{\mathsf T}\|_{\rm HS}^2
                                                              =o(N).   \tag{4}
\]
Choose the [signed intertwiner](Yin_C_F0406_v2.md#exact) \(S=S(w)\) with
\[
       S B_j=\sigma_j B_j^{\mathsf T}S,\qquad
       S^{\mathsf T}=\tau S,\qquad K_j=S B_j,\qquad
       K_j^{\mathsf T}=\tau\sigma_j K_j .                               \tag{5}
\]
Here \(\tau=\pm1\).
The equivalence with the orientation of the intertwiner in the distance test uses its inverse.
Exhaust further with fixed \(\tau\), uniform bounds on \(S,S^{-1}\), compact irreducible coefficient families and active norms bounded below.
All these restrictions can be made while retaining a positive lower bound on a subsequence, since the discarded area can be made arbitrarily small.

<a id="phase"></a>
## Deterministic normalization at one of two fresh sites

Choose two distinct deterministic good sites, denoted \(a,a'\), using [the row selection](Yin_C_F0406_v1.md#selection).
In addition require for site \(a\), outside \(o(N)\) other sites in each active color,
\[
                 N\mathbb E|(W_j)_{ai}-\sigma_j\overline{(W_j)_{ai}}|^2
                                                                  =o(1)
\]
uniformly, suppressing the superscript \(N\).
Both requirements hold at \(N-o(N)\) sites by (L-off) and (4).
Order these two sites last, leaving \(n=N-2\) old sites.
For the fresh sampling rule use row entries scaled by \(\sqrt{N/n}\), with the reciprocal on coefficients, and a common slowly vanishing cutoff as in [the two-site proof](Yin_C_F0406_v2.md#pair).
Use the original scaling for displayed block matrices unless explicitly changed.

For each permitted old position \(i\) and color \(j\) at \(a\) take the [weighted direction](Yin_C_F0407_v1.md#statement) \(\theta\) of an independent difference there.
Let \(p^0_{ij}\) be a nearest point of the unit circle to the coordinatewise real and imaginary medians of \(\sigma_j\bar\theta^2\), with fixed choices for ties.
Use one for excluded positions.
Then \(p^0_{ij}\to1\) uniformly off \(o(n)\) sites.
Indeed the weighted expectation of \(|\sigma_j\bar\theta^2-1|^2\) there tends uniformly to zero by the extra row requirement and the [normalizing mass](Yin_C_F0405_v1.md#signs) \((2+o(1))/n\).
Each coordinate median therefore tends to the corresponding coordinate of one.

Conjugate once more by the diagonal unitary with entries \(u_i\) satisfying \(u_i^2=p^0_{i1}\) on the old sites and entries one at the two new sites, with adjoint on the left.
This preserves (4), since changing the sign comparison on a pair introduces the phase ratio of the two squares, close to one off \(o(n^2)\) pairs, and every entry has second absolute moment \(1/N\).
Use these coordinates from now on, and put
\[
                         p_{ij}=\bar u_i^2 p^0_{ij}.
\]
Thus \(p_{i1}=1\), and all \(p_{ij}\) tend to one off \(o(n)\) sites.
The new weighted direction is \(\theta'=u_i\theta\) at \(a\), so \(\sigma_j\overline{\theta'}^2=\bar u_i^2\sigma_j\bar\theta^2\).
We use the rotated medians already chosen, without assuming that coordinatewise medians commute with rotation.

<a id="old"></a>
## Positive probability of old data and uniform probe estimates

Freeze the level, old principal data and the two-site internal block.
The cross entries are still independent.
Write \(M_0\) for the old principal block and \(Y,W\) for its right and left bottom unit singular vectors as in the [pair estimate](Yin_C_F0407_v1.md#statement).
The vector \(W\) is distinct from the input matrices \(W_j\).
Use measurable choices also at a zero value.
Set
\[
            y=Y,\qquad z=S^{-\mathsf T}\bar W,\qquad
             A=S M_0,\qquad U=\tau A^{\mathsf T}.
\]
From now on \(W_j\) in old equations means the principal restriction.
By (5),
\[
             A=S+\sum_j K_j\otimes W_j,\qquad
             U=S+\sum_j\sigma_j K_j\otimes W_j^{\mathsf T},             \tag{6}
\]
suppressing tensor identities on channel maps.

We retain **sets of frozen data of probability bounded below**, to apply the joint exclusion [by partial doubling](Yin_C_F0413_v1.md#statement) later.
Here are details of uniformity.
If the failure has probability at least \(p>0\), the set of frozen data with conditional failure probability at least \(p/2\) has probability at least \(p/2\).
On these sets impose the following old tests as in [the two-site selection](Yin_C_F0406_v2.md#pair).

* Impose subexponential norm bounds on the inputs and internal block and \(1/s_2(M_0)\le e^{o(n)}\), using the [prefix bounds](Yin_C_F0406_v1.md#prefix) and the second-index conclusion at fixed earlier prefixes.
* Impose the joint spread tests at every fixed positive rational exponent and tolerance as used in that selection, for every fixed frame width and number of sources.
* Impose the separate normalization estimates (8) of [the earlier selection](Yin_C_F0406_v3.md#selection) at arbitrarily small rational exponents, as implications when the two singular residuals satisfy the required upper bounds.
  In particular for each sufficiently small fixed \(\alpha>0\) in that list, when \(s_1(M_0)\le e^{-3\alpha n}\) there is a scalar \(r\in[e^{-\alpha n/3},1]\) and an old set \(E_0\) with
\[
        v=\bar W/r,\qquad
        \kappa I_q\preceq\sum_{i\in E_0}v_i v_i^*\preceq I_q,\qquad
                        \max_{i\in E_0}\|v_i\|\le L/\sqrt n .           \tag{7}
\]
  Only one choice of erasure fraction for each \(\alpha\) is needed, with fixed \(\kappa>0,L<\infty\) for that test.

The first group costs \(o(1)\) with sufficiently slow deterministic rates.
For the countably many remaining tests choose their constants with summable limsup failure budgets totaling less than \(p/8\), then impose a slowly increasing finite initial segment costing at most \(p/4\).
The [normalization proof](Yin_C_F0406_v3.md#selection) uses only old data and the two singular residuals for (7).
Thus there are sets \(\mathcal H_n\) of probability bounded below positively on which every sequence of choices of frozen data eventually fulfills each fixed test.

Uniformly on these sets \(s_1(M_0)\le e^{-a_0 n}\) for some fixed \(a_0>0\) at all sufficiently large sizes.
Otherwise choose a subsequence with \(1/s_1(M_0)\le e^{o(n)}\).
The [pair result](Yin_C_F0407_v1.md#statement) at \(k=0\) contradicts the conditional lower probability.
We therefore have its hypotheses with \(k=1\).
At site \(a\) use its independent probes, choosing an old index uniformly among permitted positions and a color uniformly, and write
\[
                      \binom{X}{Z}
                   =\binom{\theta' K_j y_i}
                           {\sigma_j\overline{\theta'}K_j z_i}.          \tag{8}
\]
These are the probes from that result up to a block exchange and uniformly bounded invertible transformations.
Indeed \(B_j^{\mathsf T}\bar W_i=B_j^{\mathsf T}S^{\mathsf T}z_i=\tau\sigma_j K_j z_i\).
The reciprocal noise scaling is common and bounded above and below.

There is a fixed \(c_0>0\) such that uniformly on \(\mathcal H_n\), the probability that \(q+1\) independent columns (8) have least singular value at least \(e^{-c_0 n}\) tends to zero.
For each deterministic sequence this follows at some exponent by (3) of the pair result.
If there were no uniform exponent, for every positive integer \(m\) there would be arbitrarily large sizes and choices with probability at threshold \(e^{-n/m}\) at least some \(\delta_m>0\).
Choose an increasing sequence of sizes testing successively \(m=1\), then \(1,2\), then \(1,2,3\), and so on, using one size per test.
The pair result on that sequence supplies a single positive exponent for convergence to zero there.
Choosing \(1/m\) smaller contradicts the infinitely many tests at that \(m\).
This proves uniformity.

<a id="graph"></a>
## Recovering site maps with exponential accuracy

For every fixed \(\epsilon>0\), the [first probe basis estimate](Yin_C_F0407_v1.md#witnesses) gives probability bounded below positively that \(q\) independent columns give a \(Z\)-basis with inverse norm at most \(e^{\epsilon n}\).
The analogous statement holds separately for \(X\).
The bounds are uniform on \(\mathcal H_n\) at large sizes by the fixed spread tests, or by selecting a violating deterministic sequence.
Choose a \(Z\)-basis on which the conditional probability of the preceding \(q+1\) column success for one further probe tends to zero.
This follows by averaging at fixed \(\epsilon\).
Let \(G\) send the basis \(Z\)-columns to their corresponding \(X\)-columns.
Its norm is at most \(C e^{\epsilon n}\).

When the enlarged least singular value is below \(e^{-c_0 n}\), its column volume is at most \(C e^{-c_0 n}\) by bounded column norms.
The first \(q\) columns have volume at least \(e^{-q\epsilon n}\) by projection onto the bottom coordinates.
The last column is thus within \(C e^{-(c_0-q\epsilon)n}\) of their span, which gives
\[
                  \|X-GZ\|\le C'e^{-(c_0-(q+1)\epsilon)n}.
\]
Take \(\epsilon<c_0/(4(q+1))\).
With a further \(q\) probes one can have all these bounds and an \(X\)-basis with inverse cost \(e^{\epsilon n}\), since the latter event has fixed positive lower probability.
Then \(G\) on the corresponding \(Z\)-columns gives an invertible matrix with inverse cost at most \(2e^{\epsilon n}\).
It follows that \(G\) is invertible with \(\|G^{-1}\|\le C''e^{\epsilon n}\).
Taking \(\epsilon\downarrow0\) sufficiently slowly gives uniform subexponential bounds for both norms and probe probability tending to one for \(\|X-GZ\|\le e^{-c_0 n/2}\).
All existence arguments here are uniform over the frozen data.
Later tests will hold simultaneously in the chosen matrices.

Outside \(o(n)\) sites this probe estimate holds in conditional direction probability at least \(3/4\) for every color by averaging and finiteness.
Dividing by \(\theta'\) and using the deterministic phases gives
\[
                  \|K_j y_i-p_{ij}G K_j z_i\|\le C e^{-c_0 n/2}          \tag{9}
\]
there.
Indeed for a target vector \(x\), vector \(z'\ne0\) and phases \(\omega\) satisfying \(\|x-\omega z'\|\le t\) with probability at least \(3/4\), the successful phases have diameter at most \(2t/\|z'\|\).
Undo the fixed rotation, take the two coordinate medians and project to a nearest unit number, then rotate back.
The resulting phase lies within \(4\sqrt2 t/\|z'\|\) of any one successful phase by the coordinate box and the triangle inequality.
For \(z'=0\) the test is independent of the phase.
This proves (9) using the actual weighted direction distribution.

Define for all sites
\[
              T_i(G)=\left(\sum_j K_j^* K_j\right)^{-1}
                                 \sum_j p_{ij} K_j^* G K_j,\qquad
              \mathcal T=\operatorname{diag}_i T_i(G) .
\]
These are uniformly bounded linear functions of \(G\) in operator norm as maps of the parameter.
The joint kernel margins follow from irreducibility and the bounds on \(S\).
For a set \(F\) of \(o(n)\) sites, the following estimates hold with some fixed \(v_0>0\):
\[
 \begin{split}
             \|Ay\|+\|Uz\|+\|\pi_{F^c}(y-\mathcal T z)\|&\le e^{-v_0 n},\\
           \|(K_j T_i(G)-p_{ij}G K_j)z_i\|&\le e^{-v_0 n}
                                   \qquad(i\notin F,\ 1\le j\le g).     \tag{10}
 \end{split}
\]
Indeed \(U z=\tau M_0^{\mathsf T}\bar W\), \(Ay=S M_0Y\), and (9) gives the site estimates by the common left inverse and substitution.
Use the uniform gap at \(a_0\) and absorb the polynomial cost of summing sites.
All little-oh bounds in these choices can be taken deterministic on \(\mathcal H_n\), by the uniform choices made above.

<a id="frozen"></a>
## Testing the two equations with the same old vector

Fix a rational \(\alpha>0\) in (7) less than \(\min(a_0/4,v_0/10)\).
Use \(v=\bar W/r\) from that test, so \(z/r=S^{-\mathsf T}v\).
Then
\[
                   \|v\|\le e^{\alpha n/3},\qquad
                 \|M_0^{\mathsf T}v\|\le e^{-a_0 n+\alpha n/3}.
\]
We use the [frozen-row exclusion](Yin_C_F0409_v1.md#statement) for \(M_0^{\mathsf T}\).
Its (D-trunc) hypothesis follows from (1) by the scalar bound for the truncated square and boundedness of the truncated average.
The normalized old inputs are obtained by the same scaling by \(\sqrt{N/n}\), and the compact coefficients by the reciprocal.
The singular vector \(v\) need not have bounded norm outside \(E_0\).
All prescribed tests below use the independent level as an independent specification.
Their probability conclusions apply in the original joint law, so they may be imposed inside \(\mathcal H_n\) at cost \(o(1)\), without conditioning on that set.

First, [the site consequence](Yin_C_F0409_v1.md#sites) implies, for some fixed \(v_1>0\), after increasing \(F\) by \(o(n)\) sites,
\[
                       \|K_j T_i(G)-p_{ij}G K_j\|\le e^{-v_1 n}
                         \quad(i\notin F,\ 1\le j\le g).               \tag{11}
\]
Use parameter \(G\) on a ball of radius \(e^{C_1 n}\) with \(C_1>1+\alpha\), and local matrices \((K_j T_i(G)-p_{ij}G K_j)S^{-\mathsf T}\) for each color in turn.
Allow the output coordinates on \(F\) to be erased by taking its coordinate space as the prescribed output subspace.
Use \(E_0\setminus F\) in the cap and covariance test, losing \(o(1)\) in the latter by the fixed cap.
Equation (10) divided by \(r\) and summed off \(F\) gives the required exponential output bound, for example at exponent \(v_0/2\).
The fixed cap and positive covariance margin allow every fixed exception fraction in that result.
Taking the fraction to zero sufficiently slowly and absorbing the norm of \(S\) proves (11).

Second, take a deterministic partition into a fixed number \(m\) of nearly equal cells, sufficiently large for [the stacked row estimate](Yin_C_F0414_v1.md#statement) and so \(2L^2/m<\kappa/2\).
For each cell \(I\), the set \(E_0\setminus I\) retains covariance at least \((\kappa/2) I_q\).
Writing \(\nu_t\) for the number of singular values strictly greater than \(t\), we claim that for some \(v_2>0\), simultaneously on the retained events,
\[
                \nu_{\exp(-v_2 n)}
                   \begin{pmatrix}
                       U_{I,:}\\ (G^{-1} A\mathcal T)_{I,:}
                   \end{pmatrix}
                                      \le q|I|+o(n).                    \tag{12}
\]
No uniform lower bound is assumed for the singular values of the whole old matrix.

Indeed for each candidate \(F\) and each center \(G_0\) of a mesh on the ball \(\|G\|\le e^n\), use the test matrix
\[
         \begin{pmatrix}
             U_{I,:}\\
             P_{I,F}(A\mathcal T(G_0))_{I,:}
         \end{pmatrix} S^{-\mathsf T},
        \qquad
      P_{I,F}=\text{projection perpendicular to }\operatorname{ran} A_{I,F}.
\]
This uses only diagonals, edges incident to \(I\), and the independent level and deterministic specifications.
Take mesh \(e^{-(2+2v_0+\alpha)n}\), costing \(e^{O(n)}\) in this fixed dimension, even after including all site sets \(F\).
For the actual \(F\) and nearest center, the image of \(v\) has norm at most \(e^{-v_0 n/2}\) for large \(n\).
In the first component use (10) divided by \(r\).
In the second, the change of parameter costs at most the mesh times \(C\|A\|\|v\|\), since \(\mathcal T\) is linear with a uniform bound.
At \(G\), subtract \(Ay/r\) and use that the contribution of \(\mathcal T z-y\) on \(F\) vanishes after the projection.
All remaining errors have the claimed bound by (10) and the choice of \(\alpha\).

Apply (3) of [the frozen-row exclusion](Yin_C_F0409_v1.md#statement) at threshold \(e^{-v_0 n/4}\).
The small residual hypothesis holds for \(M_0^{\mathsf T}v\) by the gap.
For each fixed \(\delta>0\) we obtain at most \(q|I|+\delta n\) singular values at or above the threshold.
Pass to a sufficiently slowly decreasing \(\delta\) as before.
Undo the right factor and the mesh at subexponential cost in the error bound.
Removing the projection costs at most \(q|F|\) in rank, and left multiplication on the second row group by \(G^{-1}\) costs a subexponential factor in norm.
The rank approximation interpretation of the singular counts proves (12), for instance with \(v_2=v_0/8\).

<a id="finish"></a>
## The row comparison and the doubled compression

Let \(V\) have the same diagonal site blocks as \(G^{-1} A\mathcal T\), and set
\[
                       V_{il}=\sum_j p_{lj}(W_j)_{il}K_j
                                                   \quad(i\ne l).
\]
By (11) the difference \(V-G^{-1} A\mathcal T\) has exponentially small norm after deleting the columns of \(F\).
Indeed in column \(l\) the coefficient difference is \(p_{lj}K_j-G^{-1} K_j T_l\), exponentially small uniformly there, while the inputs have subexponential norms.
The deleted columns have rank at most \(q|F|\).
Thus (12) holds also for \(U,V\), with a smaller fixed positive exponent and deterministic \(o(n)\) rank allowance.
Both norms have deterministic subexponential bounds on the retained events.

Apply [the stacked row estimate](Yin_C_F0414_v1.md#statement) using (4), the deterministic phases and the compact bounds on \(K_j\).
For the normalization of the old off-diagonals, multiply those inputs by \(\sqrt{N/n}\) and use \(K_j\sqrt{n/N}\) in the row estimate, so the matrices in its (2) are unchanged.
This preserves its uniform hypotheses and the resulting local inequalities up to bounded factors.
The test is simultaneous in the diagonal blocks, which can depend on the chosen \(G\).
It gives bounded site matrices \(D_i\), with \(\mathcal D=\operatorname{diag}_i D_i\), such that at a fixed \(v_3>0\)
\[
 \begin{split}
                 \max_j\|D_i K_j-p_{ij}K_j\|&\le e^{-v_3 n}
                                      \quad\text{off }o(n)\text{ sites},\\
             \nu_{\exp(-v_3 n)}(G^{-1} A\mathcal T-\mathcal D U)&=o(n).
 \end{split}
\]
For the second bound we passed from \(V\) back to the original product by the same column estimate, decreasing \(v_3\) as necessary.
The test costs probability \(o(1)\), with no dependence on whether the old singular value event holds.

Now (5), (6), (11) and \(p_{i1}=1\) allow [the common channel map implication](Yin_C_F0415_v1.md#statement).
Apply it at an exponent smaller than \(v_0,v_1,v_3\).
It produces \(T,G'\) with subexponential norms and inverse norms, on replacing the site maps by a common one outside \(o(n)\) sites to exponential precision.
In particular
\[
 \begin{split}
       \|Ay\|+\|A^{\mathsf T}z\|+\|\pi_{F'^c}(y-Tz)\|
                        +\max_j\|K_jT-G'K_j\|&\le e^{-v_4 n},\\
        \nu_{\exp(-v_4 n)}
        \left(((G')^{-1}ST-S)\otimes I_n+
                 \sum_j K_j\otimes(W_j-\sigma_j W_j^{\mathsf T})\right)
                                                     &=o(n)
 \end{split}
\]
for some fixed \(v_4>0\) and a set \(F'\) of \(o(n)\) sites, by (10).
The bounds have deterministic rates, \(\|y\|=1\), and \(\|z\|\) is bounded.
All assertions hold simultaneously on sets of frozen data of probability bounded below along our subsequence, since only \(o(1)\) additional costs have been incurred after selecting \(\mathcal H_n\).
Existence is enough here because the exclusion is uniform over witnesses.

These are exactly the simultaneous conditions (1)–(2) excluded by [the partial doubling argument](Yin_C_F0413_v1.md#statement) for the old restriction.
Its independent uniform level assumption concerns the ambient joint law.
We applied all high probability tests in that law, and the two deterministic unitary conjugations and site choices were made before sampling the level or inputs.
The excluded conditions involve only the old data and the level, so allowing the extra frozen two-site internal data does not increase their probability.
This contradiction proves (3).

<a id="limits"></a>
## Passing to the output

Together with [the sum from the second singular value](Yin_C_F0406_v2.md#statement), (3) gives the vanishing in joint probability of the normalized negative logarithmic loss on the full initial list of length \(\lceil H\log N\rceil\) for every fixed \(H>0\) on each block.
The [tight disk bounds](Yin_C_F0406_v1.md#prefix) give the integrated version on the compact patches by Markov in the level and Cauchy--Schwarz.
Use [the triangular comparison and transfer to the potential](Yin_C_F0406_v1.md#limits) with that full list estimate, discarding the complement of the patches by the disk bounds for the output.
This gives (2) and convergence of the means by boundedness of the weak tests.
The same transfer proves the stated expectation upgrades under the diagonal moment hypothesis, which implies (1) by [the diagonal estimates](Yin_C_F0394_v4.md#proof).
Finally the [slow regularization argument](Yin_C_F0406_v1.md#limits) only requires the R1 conclusions for each fixed \(t=1/j\), now available without any geometry test.
This proves the regularization assertion.

## Current assessment

[Selected decision](#decision-arbitrary-reviewed)

## Assessment history

### Decision arbitrary-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:22 |
| status | open |
| reason | The proposed argument deduces both conditions of the doubling exclusion from a single exceptional direction, using a fixed phase normalization and two tests of the old equations. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown limits](#statement) | R1 and matrix polynomials, arbitrary entry directions, expectation modes and slow regularization. |
| argument | [Signed patch](#axes) | Reduction of (3) to one compatible signed tuple. |
| support | [Normalization](#phase) | Weighted phases from one true row and the second common deterministic change of basis. |
| support | [Frozen sets](#old) | Positive measure, uniform subsequence argument, old gap and probe rank. |
| support | [Graph](#graph) | Bounded exponential costs for the two bases, median replacement and site maps. |
| support | [Row tests](#frozen) | Local maps, frozen-output projection, parameter mesh and all cells. |
| support | [Exclusion](#finish) | Control of the two stacked matrices, common channel map and the simultaneous doubling conditions. |
| support | [Limit transfer](#limits) | Integrated criterion, probability and expectation conclusions. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and (L-off). |
| dependency | [R1](Yin_C_F0394_v4.md#statement) | Operator model and output criterion. |
| dependency | [Tail bounds](Yin_C_F0394_v4.md#proof) | Diagonal moment implication and uniform positive tails. |
| dependency | [Disk comparison](Yin_C_F0394_v4.md#compression) | Borel blocks, compact exhaustion and uniform bounds for the output. |
| dependency | [Prefixes](Yin_C_F0406_v1.md#prefix) | Rescaling and high probability norm and integral estimates. |
| dependency | [Row selection](Yin_C_F0406_v1.md#selection) | Good rows and imposition of countably many tests. |
| dependency | [Transfer](Yin_C_F0406_v1.md#limits) | Full initial list through limits and the slow regularization argument. |
| dependency | [One value](Yin_C_F0406_v2.md#statement) | All singular losses starting at the second value. |
| dependency | [Two sites](Yin_C_F0406_v2.md#pair) | Selection and the second singular bound on the old restriction. |
| dependency | [Forms](Yin_C_F0406_v2.md#exact) | Signed transpose equivalence and measurable choices. |
| dependency | [Common phase](Yin_C_F0406_v3.md#statement) | The geometric reduction including the input distance identity. |
| dependency | [Normalization after erasure](Yin_C_F0406_v3.md#selection) | Cap and covariance test (8) under the old residual bounds. |
| dependency | [Probes](Yin_C_F0407_v1.md#statement) | The conditional implications for zero or one old direction at independent fresh sites. |
| dependency | [Probe bases](Yin_C_F0407_v1.md#witnesses) | Positive proportions for both linear projections. |
| dependency | [Direction weights](Yin_C_F0405_v1.md#signs) | Uniform second moment on the difference cutoff. |
| dependency | [Row exclusion](Yin_C_F0409_v1.md#statement) | Exponential lists with constraints using incident edges, including (3) and (7) there. |
| dependency | [Stacked systems](Yin_C_F0414_v1.md#statement) | One bounded diagonal map despite arbitrary diagonal completions. |
| dependency | [Channel map](Yin_C_F0415_v1.md#statement) | Reduction to a common map and small rank with a single drift shift. |
| dependency | [Doubling](Yin_C_F0413_v1.md#statement) | Joint exclusion at an independent level, including a deterministic restriction of codimension two. |

### Decision arbitrary-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:30 |
| status | proved |
| reason | Frozen row tests force the site equations and the small-rank relation required for the doubled compression. Independent review confirms the contradiction and the transfer to probability and mean limits for arbitrary edge directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown limits](#statement) | R1 and matrix polynomials, arbitrary entry directions, expectation modes and slow regularization. |
| argument | [Signed patch](#axes) | Reduction of (3) to one compatible signed tuple. |
| support | [Normalization](#phase) | Weighted phases from one true row and the second common deterministic change of basis. |
| support | [Frozen sets](#old) | Positive measure, uniform subsequence argument, old gap and probe rank. |
| support | [Graph](#graph) | Bounded exponential costs for the two bases, median replacement and site maps. |
| support | [Row tests](#frozen) | Local maps, frozen-output projection, parameter mesh and all cells. |
| support | [Exclusion](#finish) | Control of the two stacked matrices, common channel map and the simultaneous doubling conditions. |
| support | [Limit transfer](#limits) | Integrated criterion, probability and expectation conclusions. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and (L-off). |
| dependency | [R1](Yin_C_F0394_v4.md#statement) | Operator model and output criterion. |
| dependency | [Tail bounds](Yin_C_F0394_v4.md#proof) | Diagonal moment implication and uniform positive tails. |
| dependency | [Disk comparison](Yin_C_F0394_v4.md#compression) | Borel blocks, compact exhaustion and uniform bounds for the output. |
| dependency | [Prefixes](Yin_C_F0406_v1.md#prefix) | Rescaling and high probability norm and integral estimates. |
| dependency | [Row selection](Yin_C_F0406_v1.md#selection) | Good rows and imposition of countably many tests. |
| dependency | [Transfer](Yin_C_F0406_v1.md#limits) | Full initial list through limits and the slow regularization argument. |
| dependency | [One value](Yin_C_F0406_v2.md#statement) | All singular losses starting at the second value. |
| dependency | [Two sites](Yin_C_F0406_v2.md#pair) | Selection and the second singular bound on the old restriction. |
| dependency | [Forms](Yin_C_F0406_v2.md#exact) | Signed transpose equivalence and measurable choices. |
| dependency | [Common phase](Yin_C_F0406_v3.md#statement) | The geometric reduction including the input distance identity. |
| dependency | [Normalization after erasure](Yin_C_F0406_v3.md#selection) | Cap and covariance test (8) under the old residual bounds. |
| dependency | [Probes](Yin_C_F0407_v1.md#statement) | The conditional implications for zero or one old direction at independent fresh sites. |
| dependency | [Probe bases](Yin_C_F0407_v1.md#witnesses) | Positive proportions for both linear projections. |
| dependency | [Direction weights](Yin_C_F0405_v1.md#signs) | Uniform second moment on the difference cutoff. |
| dependency | [Row exclusion](Yin_C_F0409_v1.md#statement) | Exponential lists with constraints using incident edges, including (3) and (7) there. |
| dependency | [Stacked systems](Yin_C_F0414_v1.md#statement) | One bounded diagonal map despite arbitrary diagonal completions. |
| dependency | [Channel map](Yin_C_F0415_v1.md#statement) | Reduction to a common map and small rank with a single drift shift. |
| dependency | [Doubling](Yin_C_F0413_v1.md#statement) | Joint exclusion at an independent level, including a deterministic restriction of codimension two. |
| review | [Independent review](../audits/reviews/Yin_R_F0410_v4.md#finding) | Whole argument and all stated interfaces, including the diagonal hypotheses, endpoint in mean, and the integer sequences in the regularization assertion. |
