---
author: Yin
---

# Joint spread of several solutions of a strict monic Wigner pencil with finitely supported forcing

<a id="statement"></a>
## Visibility of the matrix of solutions

Use (L-off) and (D-trunc) in the [independent array model](../tasks/Yin_T_F0013_v2.md#input-model).
Let
\[
              M=I_q\otimes I_n+\sum_{j=1}^g B_j\otimes W_j^{(n)}
\]
with the coefficients in a fixed compact family of irreducible tuples of complex \(q\)-square matrices, excluding the all-zero tuple.
Irreducibility means there is no proper nonzero common invariant subspace.
We work in site order, with \(q\) entries per site.
Take fixed integers \(d\ge1\) and \(r\ge0\).
For an isometry \(Z:\mathbb C^d\to\mathbb C^{qn}\), write \(Z_i\) for its \(q\)-by-\(d\) matrix at site \(i\).
Use \(s_{\min}\) for the least singular value, interpreted as infinity on the empty compression.
Write \(\pi_A\) for the site projection on \(A\), keeping all channels.

For every \(a,\tau>0\) and every sufficiently small fixed \(\theta>0\) there is \(\beta>0\) with the following property.
Use the same physical compression \(U=U_n(\theta)\) as in the [intermediate singular estimate](Yin_C_F0399_v1.md#statement), of dimension at most \(4\theta n\).
For each deterministic coefficient tuple, outside probability \(O(e^{-c n})\) uniformly in the tuple, the following implication holds simultaneously for \(M,M^*\).
Assume
\[
               \|M\|\le e^{a n/100},\qquad
                          s_{\min}(M_U)\ge e^{-a n/4}.                  \tag{1}
\]
For all but at most \(\tau n^r\) ordered lists of \(r\) distinct sites with underlying set \(J\), every isometry as above satisfying
\[
                         \|\pi_{J^c}MZ\|\le e^{-2a n}                   \tag{2}
\]
has the following property.
For **every** \(C\in M_{q,d}(\mathbb C)\) of Hilbert--Schmidt norm one,
\[
              \#\{i\notin J:|\operatorname{Tr}(C^*Z_i)|
                                     \ge e^{-a n}\}\ge\beta n .        \tag{3}
\]
For the adjoint replace \(M\) by \(M^*\) throughout.
For \(r=0\) the single empty list works on the same events.
No estimate is required on the forcing \(\pi_J M Z\) beyond the full norm assumption.
This statement uses the original independent edges, including when the entries are purely atomic.

<a id="flat"></a>
## A rectangular estimate for repeated copies

We first prove a modification of the [rectangular estimate](Yin_C_F0399_v1.md#flat).
Regard \(q\)-by-\(d\) matrices as vectors of dimension \(p=qd\) with the Hilbert--Schmidt inner product.
The amplified coefficient \(\mathcal B_j\) is left multiplication by \(B_j\).
For some \(\delta,c_0>0\) independent of fixed \(L<\infty\), except for probability \(O_L(e^{-c_L n})\) there is no matrix of site blocks \(Y_i\in M_{q,d}\) and set \(F\) of at most \(\delta n\) sites with
\[
 \begin{split}
      \sum_{i\notin F}Y_i^*Y_i&=I_d,\qquad
                  \max_{i\notin F}\|Y_i\|_{\rm HS}\le L/\sqrt n,\\
      \|\pi_{F^c}MY\|_{\rm HS}&\le c_0,\qquad
        \lambda_{\min}\left(\sum_{i\notin F}
               \operatorname{vec}(Y_i)\operatorname{vec}(Y_i)^*\right)\le c_0 .
                                                                         \tag{4}
 \end{split}
\]
The same holds for the adjoint.
When \(p=1\) this follows from the first equality with \(c_0<1\).

Here are the two changes to the proof for a single tuple.
First the amplification can have invariant subspaces.
Divide all site vectors by \(\sqrt d\) in that proof, giving a covariance \(Q\) of trace one outside \(F\).
For any unit \(v\in\mathbb C^d\) the mass under \(A\mapsto Av\) is exactly \(1/d\), meaning \(\sum_{i\notin F}\|Y_i v/\sqrt d\|^2=1/d\).
If a leading \(h\)-plane \(E\) has \(\lambda_{h+1}^\downarrow(Q)\le 1/(4pd)\), then \(Q\preceq\pi_E+\lambda_{h+1}^\downarrow(Q) I_p\) gives
\[
                    \sum_{A\in\mathcal B_E}\|A v\|^2\ge 1/(2d)
\]
for any orthonormal basis \(\mathcal B_E\) of \(E\).
Such a proper \(E\) cannot be invariant.
Indeed the unital algebra of the \(B_j\) is the full matrix algebra by [Burnside's theorem](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces), Lemma 5.3 there.
Invariance under left matrix units makes \(E\) the matrices with arbitrary rows in a fixed row subspace.
If proper, they annihilate a common unit vector.
Thus by compactness of the indicated planes and tuples,
\[
                   \pi_E+\sum_j\mathcal B_j\pi_E\mathcal B_j^*
\]
has its \((h+1)\)-st largest eigenvalue uniformly bounded below.
This is the precise expansion margin needed at the covariance tier in the rectangular argument.
Use its tier choice with dimension \(p\), taking the second and subsequent thresholds below \(1/(4pd)\).
Take nets inside the indicated compact sets of planes.

Second, erase the output rows \(F\) as well as allowing arbitrary input coordinates on \(F\).
In the previous estimate the small cross group lies outside \(F\).
The old projection already kills the images of the old columns on \(F\).
Require it also to kill the rows on \(F\), at further rank cost at most \(p\delta n\).
For clarity, at tier \(h\) the rank removed is now bounded by
\[
             h|I|+p(2\delta+4\tau_0)n+n/100,
\]
where \(I\) denotes the old sites and \(\tau_0\) the row tolerance in the cross estimate.
The \(n/100\) term uses the high input singular counts with \(p\) channels.
For small enough \(\delta,\tau_0\) and cross group fraction this leaves the linear trace margin in (5) of the cited proof by the expansion bound above.
The drift term is still bounded by a fixed multiple of the noise trace because the projection kills the **entire** old image of \(E\) and removes all old high singular directions as there.
The additional rows concern only the fixed choice of \(F\), already included in the union bound.

Apply the [cross-row argument](Yin_C_F0399_v1.md#cross) with these replacements.
The independent scaled row sums now have complex covariance \(\sum_j\mathcal B_j Q_v\mathcal B_j^*\) for the covariance \(Q_v\) of the cross center.
Their real covariances are matched in dimension \(2p\) using the true original entries once.
The trace and upper norm estimates give the same linear rank of the real Gaussian comparison by adding the conjugate covariance under multiplication by \(i\).
The Lindeberg comparison is unchanged, since each summand has norm bounded by a fixed multiple of \(L |W_{j,il}|\).
The net cost, group selection and small erasure bounds there apply with \(p\) fixed.
In particular the exponential Gaussian bound is independent of the site cap \(L\), and the threshold for the Gaussian approximation may be imposed at any fixed positive accuracy after fixing \(L\).
This proves (4) by the same parameter order with a sufficiently small \(c_0\).
It works also for \(M^*\) by irreducibility of the adjoint tuple.

<a id="forcing"></a>
## Generic source sites and mass after erasure

We use the [common exceptional-set estimate](Yin_C_F0399_v1.md#proof), equation (2) there.
For a fixed sufficiently small fraction \(\gamma\) write \(S_\gamma\) for its set of at most \(2\lfloor\gamma n\rfloor\) sites.
We can insist that \(S_\gamma\) contain any prescribed bounded set \(K\) of sites.
Indeed adjoin \(K\) to the initial set of sites with large diagonals.
The initial size still stays below \(\lfloor\gamma n\rfloor/2\) with exponentially small failure by the same concentration estimate.
The exterior tests hold for all supports in the required size range, so the proof applies unchanged.
Take a union for all \(K\) of size at most \(r\), at polynomial cost.
Write \(S_\gamma(K)\) for a fixed choice given the input data and \(K\).
Use the original \(S_\theta=S_\theta(\varnothing)\) in the construction of \(U\).

Here is the form of the estimate used below.
For unit \(y\), suppose the residual \(My\) has norm at most \(\epsilon\) off \(T\cup\{i\}\), where \(T=S_\gamma(K)\) and \(i\notin T\).
Order the norms \(u_1\ge u_2\ge\cdots\) of the blocks of \(y\) outside \(T\cup\{i\}\).
For \(f(l)=\sum_{j>l}u_j^2+\epsilon^2\) we have
\[
    l u_l^2\le C f(l),\qquad
    f(l-1)\le(1+C/l) f(l),\qquad 1\le l\le\lfloor\gamma n\rfloor.        \tag{5}
\]
Use in the cited inequality the stacked blocks \(B_j y_b\) at site \(b\), flattening the channels as columns.
Their joint norms are uniformly comparable with \(\|y_b\|\) because the tuple has trivial joint kernel.
The sum of their images by the inputs is \(My-y\) in the same coordinates.
As test sites take the top \(l\) and \(i\), of total size \(l+1\le4l\).
Testing just \(i\) at \(l=1\) gives also \(\|y_i\|^2\le C f(0)\).
When there is no extra site use the same recurrence outside \(T\) alone.
Thus if outside any \(\lfloor\gamma n\rfloor\) additional sites the remaining norm off \(T\cup\{i\}\) is at most \(\lambda\), then
\[
                        \|\pi_{T^c}y\|\le n^{C'}(\lambda+\epsilon),    \tag{6}
\]
by multiplying (5).
This also applies with no extra site and with the adjoint coefficients.

Take a small fixed \(\gamma\) depending on \(r,q,\tau\), then \(\theta<\gamma/10\) sufficiently small also for the estimates above.
For each list \(J\) and \(i\in J\) put \(K=J\setminus\{i\}\), \(T=S_\gamma(K)\).
Require \(i\notin T\), and require the orthogonal projection onto
\[
                   M(\operatorname{ran}\pi_T)+\operatorname{ran}\pi_K
\]
to have norm at most \(1/2\) on the \(q\)-dimensional coordinate space of \(i\).
Require the same for \(M^*\).
Given \(K\), each projection has trace at most \(q(2\gamma n+r)\).
Thus at most \(4q(2\gamma n+r)\) sites can violate each projection test by summing their diagonal traces.
Together the exclusions over the \(r\) choices remove at most \(O_{r,q}(\gamma n^r+n^{r-1})\) lists, at most \(\tau n^r\) for small enough \(\gamma\) and large \(n\).
There are no exclusions for \(r=0\).

Set \(m=\lfloor\theta n\rfloor\) and consider any
\[
      F=S_\theta\cup J\cup H,\qquad H\subset(S_\theta\cup J)^c,
                                    \quad |H|=\lfloor m/2\rfloor .
\]
For a retained list and \(Z\) as in (2) we claim
\[
                       s_{\min}(\pi_{F^c}Z)\ge e^{-a n/3}.              \tag{7}
\]
Otherwise some unit \(y=Z v\) has norm \(<e^{-an/3}\) off \(F\).
For \(i\in J\), (6) with \(T=S_\gamma(J\setminus\{i\})\) and \(|F|\le\lfloor\gamma n\rfloor\) gives
\(\|\pi_{T^c}y\|\le e^{-an/3+O(\log n)}\).
Project \(My\) off the indicated space for \(T,K\).
The projected norm is bounded by \(\|M\|\|\pi_{T^c}y\|\), and it is at least
\(\tfrac12\|(My)_i\|-e^{-2an}\) by the projection test and (2).
Consequently
\[
                     \|My\|\le e^{-an(1/3-1/100)+O(\log n)}
\]
by the finitely many tests, also true for \(J=\varnothing\).
Apply (6) once more at \(T=S_\theta\) with no extra site, using \(|F\setminus S_\theta|\le m\).
This gives the same exponential bound, up to a polynomial factor, for \(\|\pi_{S_\theta^c}y\|\).
The physical compression contains all sites of \(S_\theta\).
Thus projecting \(y\) to the \(q\) copies of \(U\) leaves a vector of norm \(1-o(1)\) whose compressed residual is at most
\(\exp(-an(1/3-2/100)+O(\log n))\), by (1).
This contradicts its least singular bound and proves (7).

<a id="choice"></a>
## Choosing the additional sites for all directions at once

For \(F\) as above minimize
\[
                           \det R_F,\qquad R_F=Z^*\pi_{F^c}Z
\]
over \(H\), and put \(Y=Z R_F^{-1/2}\) for this minimizer.
Equation (7) gives \(\|R_F^{-1/2}\|\le e^{an/3}\).
Now \(\sum_{i\notin F}Y_i^*Y_i=I_d\), and (2) implies a residual off \(F\) of Hilbert--Schmidt norm at most \(\sqrt d e^{-5an/3}\).

Apply the exceptional-set inequality at \(S_\theta\) with test set \(F\setminus S_\theta\) and \(l=|H|\).
This set has size between \(l\) and \(4l\) for large \(n\).
Use as inputs the flattened blocks \(B_jY_i\) over all channels and columns.
The exterior squared input and output norms are bounded by a constant times \(d\), using the two estimates for \(Y\) just obtained.
Since all sites in \(H\) belong to the test set, its \(l\)-th largest stacked norm is at least the smallest stacked norm on \(H\).
Thus at least one site \(j\in H\) satisfies \(\|Y_j\|_{\rm HS}^2\le C d/l\).

For each \(i\notin F\) swap \(j\) with \(i\) in \(H\).
By minimality,
\[
             1\le\det(I_d-Y_i^*Y_i+Y_j^*Y_j)
                   \le\exp(\|Y_j\|_{\rm HS}^2-\|Y_i\|_{\rm HS}^2).
\]
The determinant ratio is positive by (7), so the upper bound follows from \(\log x\le x-1\) on its positive eigenvalues.
This gives the site cap in (4) with fixed \(L=C_{\theta,d}\).
Take \(\theta\) small enough that \(|F|\le\delta n\).
The exclusion in (4) gives
\[
                \sum_{i\notin F}|\operatorname{Tr}(C^*Y_i)|^2
                       \ge c_0\|C\|_{\rm HS}^2
                                      \qquad(C\in M_{q,d}).
\]
By the site cap, for each unit \(C\) a fixed positive fraction of sites has the displayed absolute value at least \(c_2/\sqrt n\).
Since \(Z_i=Y_i R_F^{1/2}\), testing \(Z_i\) against a unit \(C\) amounts to testing \(Y_i\) against \(C R_F^{1/2}\), of norm at least \(e^{-an/3}\) by (7).
This proves (3) and its adjoint version.

All exceptional-set tests at each fraction depend on the data and a finite choice of site sets.
The subspace assertions use only finite-dimensional norm inequalities, with quantification over unit spheres, isometries and finite sets, hence are measurable.
The only additional failures are those of the two rectangular estimates at fixed site cap.
Together they have the claimed exponential bound.

## Current assessment

[Selected decision](#decision-forcing-reviewed)

## Assessment history

### Decision forcing-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:47 |
| status | open |
| reason | The candidate treats one forcing site at a time by projecting off the images of the remaining exceptional sites. A determinant minimum then controls the retained site norms for the entire solution matrix. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint spread](#statement) | Generic bounded lists of source sites, arbitrary solution frames and all channel functionals. |
| argument | [Amplification](#flat) | Full proof including the expansion margin after whitening and the extra output erasure. |
| support | [Source sites](#forcing) | Trace-cost selection, recurrence and quantitative lower bound for every retained Gram matrix. |
| support | [Gram determinant](#choice) | Minimization over sites, whitening, flatness and transfer to the original frame. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input normalization, independence and truncation conditions. |
| dependency | [Compression](Yin_C_F0399_v1.md#statement) | Common physical space and compact families. |
| dependency | [Common exceptional set](Yin_C_F0399_v1.md#proof) | Matrix-input tests and initialization with mandatory sites. |
| dependency | [Rectangular estimate](Yin_C_F0399_v1.md#flat) | Covariance tiers, projection off exceptional columns and conversion of the drift margin. |
| dependency | [Cross comparison](Yin_C_F0399_v1.md#cross) | True real covariance, rank of the Gaussian test, net cost and order of constants. |
| dependency | [Burnside's theorem](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3, arXiv v2 p. 43, applied over the complex field to each irreducible tuple. |

### Decision forcing-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:54 |
| status | proved |
| reason | The projection at a typical source controls its residual even with arbitrary values on the other source sites. Independent review confirms the simultaneous Gram estimate and the amplified rectangular argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint spread](#statement) | Generic bounded lists of source sites, arbitrary solution frames and all channel functionals. |
| argument | [Amplification](#flat) | Full proof including the expansion margin after whitening and the extra output erasure. |
| support | [Source sites](#forcing) | Trace-cost selection, recurrence and quantitative lower bound for every retained Gram matrix. |
| support | [Gram determinant](#choice) | Minimization over sites, whitening, flatness and transfer to the original frame. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input normalization, independence and truncation conditions. |
| dependency | [Compression](Yin_C_F0399_v1.md#statement) | Common physical space and compact families. |
| dependency | [Common exceptional set](Yin_C_F0399_v1.md#proof) | Matrix-input tests and initialization with mandatory sites. |
| dependency | [Rectangular estimate](Yin_C_F0399_v1.md#flat) | Covariance tiers, projection off exceptional columns and conversion of the drift margin. |
| dependency | [Cross comparison](Yin_C_F0399_v1.md#cross) | True real covariance, rank of the Gaussian test, net cost and order of constants. |
| dependency | [Burnside's theorem](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3, arXiv v2 p. 43, applied over the complex field to each irreducible tuple. |
| review | [Independent review](../audits/reviews/Yin_R_F0408_v1.md#finding) | All hypotheses and implications including the cap after erasure, adjoints, probabilities and external Burnside input. |
