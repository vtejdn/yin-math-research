---
author: Yin
---

# A common centering for all finite disk norms under independent additive noise

<a id="statement"></a>
## No growth condition on the exceptional singular values

Take the [unrestricted additive model](Yin_C_F0472_v1.md#statement), with
\[
    X=Z+B_n,\qquad Z=\sum_{j=1}^g c_j W_j^\circ,\qquad
                      \sum_j|c_j|^2=1 .
\]
The noise colors are independent zero-diagonal Hermitian matrices with independent centered strict uppers of second absolute moment \(1/n\) and (L-off).
The matrix \(B_n\) is independent of those entries at each size, and its singular probabilities converge weakly almost surely to a deterministic \(\nu\) with \(\ell_\nu=\int\log^+s\,d\nu(s)<\infty\).
Use any coupling across sizes satisfying these assumptions.
There is no bound on \(J^+(B_n)=\sum_j\log^+s_j(B_n)\).
Put
\[
  \begin{split}
     &d_n=(J^+(B_n)/n-\ell_\nu)^+,\qquad M=X-zI,\quad
                   U_n(z)=n^{-1}\log|\det M|,\\
     &T_{n,b_0}(z)=n^{-1}\sum_j\max(-b_0,\min(b_0,\log s_j(M))) .
  \end{split}
\]
Clip \(\log 0\) at the lower endpoint.
There exist scalars \(c_n\in[0,d_n]\) such that, almost surely on every fixed disk \(D_R=\{|z|<R\}\), \(0<R<\infty\), for every \(1\le p<\infty\),
\[
       \lim_{b_0\to\infty}\limsup_n
               \|U_n-c_n-T_{n,b_0}\|_{L^p(D_R)}=0 .                    \tag{1}
\]
The same scalars work for all these disks and exponents.
No singular limit of the shifted matrices is needed in (1).

<a id="transfer"></a>
## Brown probability and the exact scalar criterion

Assume also the [singular comparison](Yin_C_F0460_v1.md#transfer) at almost every level.
Thus almost surely for almost every \(z\), the singular probabilities of \(M\) converge weakly to the spectral probability \(\sigma_z\) of \(|x-z|\) for a fixed affiliated operator with finite positive logarithm in a finite tracial algebra.
Use its Brown probability \(\mu\) with finite positive logarithmic moment and potential \(U(z)=\tau\log|x-z|\) almost everywhere.
Writing \(\mu_n\) for the eigenvalue probability of \(X\) with algebraic multiplicities, put
\[
                r_n=\int\log^+|y|\,d(\mu_n-\mu)(y).
\]
Almost surely
\[
 \mu_n\Rightarrow\mu,\qquad
      r_n-c_n\to0,\qquad U_n-r_n\longrightarrow U
                         \quad\text{in every }L^p_{\rm loc},\quad 1\le p<\infty .
                                                                         \tag{2}
\]
Moreover the mean measures tend weakly to \(\mu\) and each centered norm error on a fixed disk tends to zero in all positive finite moments.
Ordinary potential convergence on any one fixed positive disk in any such norm is equivalent to \(r_n\to0\) in the same mode, for almost sure convergence, convergence in probability or convergence in any specified positive finite moment.
These statements answer the [growth question](../ledger/Yin_L_F0080_v11.md#result) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="proof"></a>
## Comparing off the small exceptional set

Work almost surely on fixed integer disks and their enlargements.
Use the splitting \(B_n=A+L\), the sites and notation \(O,N,T,H,P,K,S\) from the model in the statement.
Write \(k=|T|+\operatorname{rank}L=o(n)\), \(h=\lceil200\log n\rceil\), and \(L_h=\sum_{j=1}^h\ell_j\), where \(\ell_j=\log^-s_j(S)\) in increasing singular order.
Let \(J^-\) denote the full sum of negative singular logarithms.
The [bulk cutoff](Yin_C_F0460_v1.md#proof) gives
\[
       J^+(L)/n=d_n+o(1),\qquad \|A\|\le n,\qquad
       \{\log(1+s_j(A))\}_j\ \text{asymptotically uniformly integrable}
\]
with respect to normalized counting measure, by the convergence of the bulk logarithmic mean.
The same uniform integrability holds after adding \(Z\), bounded shifts and taking restrictions with zero padding, by the [half-power estimate](Yin_C_F0393_v1.md#paths) for each noise color and the [sum inequality](Yin_C_F0460_v1.md#logs).
Here all bounds can depend on the path.

Form
\[
          G_n^0=(J^+(S)-J^+(K)-J^-(S)+L_h)/n
\]
and use zero on the two finite spectra.
On the complement of a set of area at most \(n^{-10}\) in the fixed disk, [ordinary site tail control](Yin_C_F0457_v1.md#statement) with the [bulk adaptation](Yin_C_F0460_v1.md#sites) bounds \(\ell_j,\ j>h\), by lists whose normalized sums above a cutoff, counting the excess, tend to zero in the iterated limit.
No integration of the actual logs over that exceptional set is required.
Denote by \(G_n\) the modification of \(G_n^0\) to zero on it for this disk.

For the positive logs, the top \(k\) terms in decreasing order for \(S\) sum to \(J^+(K)+o(n)\) uniformly off the spectra, by the [positive log perturbation bound (7)](Yin_C_F0398_v2.md#proof) using \(S=P-K\) and \(\operatorname{rank}K\le k\).
Indeed the sum of the largest \(k\) logarithms \(\log(1+s_j(P))\) is \(o(n)\).
The remaining positive logs have uniformly negligible normalized excess by interlacing with \(P\).
For a fixed clip, removing these \(k\) top positive terms and the first \(h\) negative terms costs \(o(1)\) after normalization.
Comparing the clipped sums for \(S\) and \(M\) also costs \(o(1)\) by zero padding and rank at most \(k+2|T|\), using normalization \(1/n\) throughout.
Thus off the exceptional set, the uniform distance of \(G_n^0\) from \(T_{n,b_0}\) tends to zero in the iterated limit of (1).
In particular
\[
             \|G_n\|_\infty=O_R(1),\qquad
             \lim_{b_0\to\infty}\limsup_n
                      \|G_n-T_{n,b_0}\|_{L^p(D_R)}=0                  \tag{3}
\]
for every finite \(p\ge1\), since for fixed \(b_0\) the exceptional set costs at most \(b_0 n^{-10/p}\).

Use the [bordered coefficient](Yin_C_F0459_v1.md#proof)
\[
    a_n=\frac1n\log\max_{I,J,q}
      \left|[z^q]\det\begin{pmatrix}H&X_{T,J}\\X_{I,T}&L_{I,J}\end{pmatrix}\right|,
       \qquad I,J\subset O,\quad |I|=|J|\le k .
\]
Then \(0\le a_n\le d_n+o(1)\).
Indeed the empty border includes the monic term up to sign, and on the unit circle each matrix is a restriction of \(L\) plus an error of size at most \(2k\) with sum of \(\log(1+s_i)\) at most \(o(n)\) by the same bulk bounds.
Use the perturbation inequality and Cauchy's coefficient bound.
As in the bordered comparison,
\[
           n^{-1}(\log|\det H|+J^+(K))-a_n\longrightarrow0
                                                  \quad\text{in }L^1(D_R).
\]
In detail the bordered determinants are \(\det H\) times minors of \(-K\).
Their log maximum differs by at most \(\log\max_{j\le k}\binom Nj=o(n)\) from the displayed unnormalized sum by exterior powers.
The log maximum differs from \(na_n\) in disk \(L^1\) by \(O_R(1+|T|)\), using the coefficient upper bounds and factoring the maximizing polynomial of degree at most \(|T|\) for the lower bound.
The argument involves no bound on \(a_n\) itself beyond finiteness.
Since \(\det M=\det H\det S\), after modifying on the small set we obtain
\[
                    U_n-a_n+L_h/n-G_n\longrightarrow0
                                                 \quad\text{in area}. \tag{4}
\]

<a id="variation"></a>
## Variation of the removed losses

Put \(b=\log n\) and fix small \(\eta,\omega,a>0\).
Use both the spaces in the unrestricted model result and the [isolated direction result](Yin_C_F0474_v1.md#statement) with \(\tau=a/20\).
Take the sum \(V\) of the two right spaces for \(S\), enlarging to at least \(h\) dimensions if needed.
In \(W\) take the conjugates of the two spaces for \(S^{\mathsf T}\) and the ranges of \(X_{O,T}\) and \(L_{O,O}\).
Both dimensions are at most \(50\eta n+o(n)\).
Apply the [two projected measurements](Yin_C_F0448_v1.md#statement) with this \(K\).
The [extension to a direct term](Yin_C_F0459_v1.md#variation) applies.
Indeed \(\|P\|\le n^3\) eventually by \(\|Z\|\le n^2,\ \|A\|\le n\).
The inverse comparison uses \(S=P-K\) and the range condition alone.
The [rational presentations](Yin_C_F0448_v1.md#degrees) use \(H\) and an extra identity block to factor the direct term through at most \(\operatorname{rank} L\) coordinates.
Thus the size term in the variation bound uses \(k\), and all dimension and logarithmic factors keep the same bounds since \(N\sim n,\ k=o(n)\).

Use errors \(u=an+C_\eta n/b^2\) and \(u_j=C_\eta n/b^2\) for \(2\le j\le h\).
In the isolated case the first test has half precision from (2) of that result.
Otherwise at good points (1) of the grid result gives
\[
                     \ell_1\le 2\ell_2+an+6w ,
                       \qquad w=n/b^{40},
\]
so the precision at \(\ell_2\) on both sides suffices.
Use the first \(j\) right singular spaces for all other tests.
Whenever a test needs the residual bound, its logarithm is positive, so the singular value gives that bound directly.
The upper comparison costs \(\ell_{h+1}=o(n)\) on these same sets.
The errors satisfy \(2u+\sum_{j=2}^h u_j=2an+o(n)\).
The remaining logarithmic costs are \(O((h+1)\log n)=o(n)\).
Consequently
\[
       \limsup_n\inf_{d\in\mathbb R}
           \int_{D_R}\min(1,|L_h/n-d|)\,d^2z
                                   \le C_R'(\eta+\omega+a).
\]
Indeed use the constant of the projected measurements divided by \(n\).
The integrated deviation of the projected function from that constant after normalization costs \(O_R(\eta)+o(1)\).
The omitted disks and points cost \(O(\omega)+o(1)\) by bounded overlap.
Here \(C_R'\) is independent of the three small parameters.

Let all three tend to zero on fixed sequences and intersect the probability-one events.
It follows that \(L_h/n\) is within \(o(1)\) in area of a scalar on each integer disk.
Use the lower median \(q_n\ge0\) of \(L_h/n\) in normalized area of \(D_1\), defining the data arbitrarily with \(q_n=0\) before there are enough ordinary sites.
This median is measurable by integration and is within \(o(1)\) of any such scalar, by restriction to \(D_1\).
Thus (4) gives
\[
           U_n-c'_n-G_n\to0\quad\text{in area},\qquad
                      c'_n=a_n-q_n\le d_n+o(1) .                      \tag{5}
\]

<a id="constant"></a>
## Recovering the norm and bounding the scalar below

Let \(e_n=\int\log^+|y|\,d\mu_n(y)\).
The [centered kernel bound](Yin_C_F0393_v1.md#kernel) gives deterministic boundedness of \(U_n-e_n\) in every finite disk \(L^q\).
Together with (3) and (5) on the unit disk this first gives boundedness of \(c'_n-e_n\), since the differences of the other terms are bounded in measure.
Thus \(U_n-c'_n-G_n\) is bounded in each disk \(L^{2p}\) and converges to zero there in \(L^p\) by convergence in measure.

As in the [annulus lower bound](Yin_C_F0459_v1.md#interval), on \(r\le |z|\le2r\), \(r\ge1\) fixed,
\[
               G_n(z)\le\log|z|+n^{-1}\sum_i\log(1+s_i(Z+A)/r)+o(1).
\]
Indeed it holds on the modified set by nonnegativity of the displayed main terms, and elsewhere by positive log interlacing with \(P\) and the singular inequality for addition of the shift.
The normalized sum has iterated upper limit zero as \(n\to\infty\) then \(r\to\infty\) by the bulk uniform integrability.
The mean of \(U_n\) on any circle centered at zero is at least the log radius by monicity and the circular average of a log distance.
Taking annular averages in (5) using the \(L^1\) conclusion, then sending integer \(r\) to infinity, shows \(\liminf c'_n\ge0\).
Projecting \(c'_n\) onto \([0,d_n]\) therefore costs \(o(1)\).
Use this projection for \(c_n\), with (3) and (5), to prove (1).
One can take all integer radii and exponents first, then restrict and apply Hölder.

<a id="brown"></a>
## Passing to the limit after centering

Under the extra comparison the [Brown transfer argument](Yin_C_F0460_v1.md#brown) applies.
Indeed at fixed cutoff we have \(L^1\) convergence by bounded convergence.
The limiting positive singular logs have bounded means on the disk almost everywhere by removing \(L\) in rank and using the bulk estimates with upper clips.
The limiting negative logs are integrable over the disk by subtraction, using the Brown potential identity and local integrability from the finite positive log moment.
Thus the limits of the clipped integrals tend to \(U\) in disk \(L^1\) as \(b_0\to\infty\).
By (1), \(U_n-c_n\to U\) in that norm.
Distributional Laplacians give vague convergence on the plane and hence weak convergence since the limit has mass one.
Now apply the centered kernel bound and continuity to obtain (2), comparing on the unit disk for \(r_n-c_n\).
Deterministic bounds on centered errors imply the positive moment assertion by dominated convergence.
Weak convergence of the means follows by bounded convergence against each bounded continuous test.
Both triangle inequalities against a constant function give the stated equivalences, using \((x+y)^r\le 2^{\max(r-1,0)}(x^r+y^r)\) for \(x,y\ge0,\ r>0\).

## Current assessment

[Selected decision](#decision-center-reviewed)

## Assessment history

### Decision center-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:12 |
| status | open |
| reason | A single median on the unit disk centers the removed losses in area on every disk. The eigenvalue kernel and the clipped comparison then give all finite norms. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | A common bounded-interval centering and every finite local norm. |
| argument | [Tail comparison](#proof) | Modified ordinary logarithm, positive perturbation and the coefficient. |
| support | [Brown consequence](#transfer) | Singular comparison and exact centering criterion. |
| support | [Variation in area](#variation) | Two measurements and removal of the first losses up to a common median. |
| support | [Norm and endpoints](#constant) | Boundedness after centering and annular averages. |
| support | [Brown transfer](#brown) | Laplacians, centered norms, moment consequences and equivalences. |
| dependency | [Unrestricted additive model](Yin_C_F0472_v1.md#statement) | Model, grid, tail and common spaces starting at the second negative log. |
| dependency | [Singular comparison](Yin_C_F0460_v1.md#transfer) | Additional comparison and potential identity. |
| dependency | [Growth question](../ledger/Yin_L_F0080_v11.md#result) | Earlier formulation of the problem. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated operator limits. |
| dependency | [Bulk cutoff](Yin_C_F0460_v1.md#proof) | Jointly frozen split and asymptotic integrability of the logarithms. |
| dependency | [Half-power estimate](Yin_C_F0393_v1.md#paths) | Pathwise bound on half powers of the noise. |
| dependency | [Sum inequality](Yin_C_F0460_v1.md#logs) | Singular values of a sum and the adapted positive log estimates. |
| dependency | [Ordinary site tail control](Yin_C_F0457_v1.md#statement) | Tail off an exceptional set and norm tests. |
| dependency | [Bulk adaptation](Yin_C_F0460_v1.md#sites) | Use of ordinary estimates with the growing bulk cutoff. |
| dependency | [Positive log perturbation bound (7)](Yin_C_F0398_v2.md#proof) | Cost for the largest positive logarithms. |
| dependency | [Bordered coefficient](Yin_C_F0459_v1.md#proof) | Bordered determinants of small degree and coefficient comparison. |
| dependency | [Isolated direction result](Yin_C_F0474_v1.md#statement) | First singular directions at half precision. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Upper and lower estimates for the same function and its integrated variation. |
| dependency | [Extension to a direct term](Yin_C_F0459_v1.md#variation) | Direct term of small rank and range conditions. |
| dependency | [Rational presentations](Yin_C_F0448_v1.md#degrees) | Size convention in rational degree bounds. |
| dependency | [Centered kernel bound](Yin_C_F0393_v1.md#kernel) | Deterministic bounds and continuity into every finite disk norm. |
| dependency | [Annulus lower bound](Yin_C_F0459_v1.md#interval) | Circular average and the lower endpoint. |
| dependency | [Brown transfer argument](Yin_C_F0460_v1.md#brown) | Passage to a Brown probability with singular comparison. |

### Decision center-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:15 |
| status | proved |
| reason | The projected estimates control area variation without integrating exceptional logarithms. The independent inspection confirms the common measurable centering and the transfer in all stated modes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | A common bounded-interval centering and every finite local norm. |
| argument | [Tail comparison](#proof) | Modified ordinary logarithm, positive perturbation and the coefficient. |
| support | [Brown consequence](#transfer) | Singular comparison and exact centering criterion. |
| support | [Variation in area](#variation) | Two measurements and removal of the first losses up to a common median. |
| support | [Norm and endpoints](#constant) | Boundedness after centering and annular averages. |
| support | [Brown transfer](#brown) | Laplacians, centered norms, moment consequences and equivalences. |
| dependency | [Unrestricted additive model](Yin_C_F0472_v1.md#statement) | Model, grid, tail and common spaces starting at the second negative log. |
| dependency | [Singular comparison](Yin_C_F0460_v1.md#transfer) | Additional comparison and potential identity. |
| dependency | [Growth question](../ledger/Yin_L_F0080_v11.md#result) | Earlier formulation of the problem. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated operator limits. |
| dependency | [Bulk cutoff](Yin_C_F0460_v1.md#proof) | Jointly frozen split and asymptotic integrability of the logarithms. |
| dependency | [Half-power estimate](Yin_C_F0393_v1.md#paths) | Pathwise bound on half powers of the noise. |
| dependency | [Sum inequality](Yin_C_F0460_v1.md#logs) | Singular values of a sum and the adapted positive log estimates. |
| dependency | [Ordinary site tail control](Yin_C_F0457_v1.md#statement) | Tail off an exceptional set and norm tests. |
| dependency | [Bulk adaptation](Yin_C_F0460_v1.md#sites) | Use of ordinary estimates with the growing bulk cutoff. |
| dependency | [Positive log perturbation bound (7)](Yin_C_F0398_v2.md#proof) | Cost for the largest positive logarithms. |
| dependency | [Bordered coefficient](Yin_C_F0459_v1.md#proof) | Bordered determinants of small degree and coefficient comparison. |
| dependency | [Isolated direction result](Yin_C_F0474_v1.md#statement) | First singular directions at half precision. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Upper and lower estimates for the same function and its integrated variation. |
| dependency | [Extension to a direct term](Yin_C_F0459_v1.md#variation) | Direct term of small rank and range conditions. |
| dependency | [Rational presentations](Yin_C_F0448_v1.md#degrees) | Size convention in rational degree bounds. |
| dependency | [Centered kernel bound](Yin_C_F0393_v1.md#kernel) | Deterministic bounds and continuity into every finite disk norm. |
| dependency | [Annulus lower bound](Yin_C_F0459_v1.md#interval) | Circular average and the lower endpoint. |
| dependency | [Brown transfer argument](Yin_C_F0460_v1.md#brown) | Passage to a Brown probability with singular comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0479_v1.md#finding) | All disk comparisons, the scalar interval and the Brown limit under the added singular comparison, with no moment claim for the scalar approximation. |
