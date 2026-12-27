---
author: Yin
---

# Row sampling and prescriptions for a growing number of levels

<a id="statement"></a>
<a id="scope"></a>
## A conditional prescription for disks in a compact chart

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the count of failed site and level pairs](Yin_C_F0725_v1.md#incidences) when the effective degree can grow more slowly than every positive power of the matrix size.
A development agent prepared the argument for Yin on 2026-12-27.
Write
\[
 L=\log n,\qquad d_n=e^{s_n},\qquad 0<s_n\le L,\qquad
 \frac{s_n^2}{L\log L}\longrightarrow\infty,\qquad h=\left\lceil A L/s_n\right\rceil .
\]
Here \(A\) is a sufficiently large fixed constant chosen below.
The counting argument itself uses only \(s_n/\log L\rightarrow\infty\), \(s_n\le L\).
In particular \(h=o(L)\), \(A L\le h s_n\le(A+1)L\) and \(d_n\) dominates every fixed power of \(L\).
The count also applies when \(s_n=L^\alpha\) for any fixed \(0<\alpha<1\) if the same inputs are available.

Use the fixed realization, zero diagonals, all strict flags, full equations and [signed components](Yin_C_F0727_v1.md#statement), replacing the fluctuation assumption there by the following direct condition.
On each unordered pair use a centered real vector \(Z\) of \(g\) raw components with
\[
      cI\preceq\mathbb E ZZ^{\mathsf T}\preceq CI,\qquad
                       \|Z\|\le C\sqrt{n/d_n}.
\]
The records are independent on different pairs, with arbitrary coupling across sizes.
The array hypotheses of the signed component model are imposed on the physical letters, and each retained real component has unit raw second moment.
This includes independent signed letters with centered unit second moment raw entries on the strict upper triangle, with a fixed factor in the displayed bound.
Component coordinates on a pair may be dependent.
Write \(\theta_j=1\) or \({\rm i}\) for the phase of component \(j\), and use \(Z_{il}\) in row \(i\) with the reflection signs already incorporated when \(i>l\).
These deterministic signs preserve the two covariance bounds.
There are no offsets.

Use [the disks, assignments, targets and homogeneous constraints](Yin_C_F0727_v1.md#prescription) on a fixed compact regular chart.
In particular the number \(b_0\) of axes, the response dimension \(d_*\) on each axis at one level, the primary support bound, the maximum \(k_0\) of leaves per site, and the menu sizes are fixed.
The common \(s_0\) rows on the parameters can vary with the level.
At each site allow \(m_0\) coordinate deletions and \(s_1\) additional rows of the [prescribed leaf form](Yin_C_F0681_v1.md#width), with
\[
                s'=s_0+m_0+s_1,\qquad c_*=b_0-d_*+1-s'>0 .
\]
Use one parameter per axis for the joint response of its one or two drives.
Let \(B_*=b_0d_*\) and \(D=B_* h\).
Stack the sites as in [the full equations](Yin_C_F0727_v1.md#full), with \(x_i\in\mathbb C^D\), so that
\[
  \mathbb H_0x_i+\frac1{\sqrt n}\sum_{l\ne i,\,j} Z_{il,j}w_{lj}=F_i,\qquad
  w_{lj}=\theta_j\mathbb H_jx_l,\qquad i\in[n].
\]
The forces consist of sources on one common support \(P\) of bounded size and arbitrary corrections in the independent unmasked Gaussian lists of total deterministic prefix width \(q_n=o(n)\).
All physical weights and the transpose signs of the doubled channel actions occur in the \(\mathbb H_j\).
Let \(\mathcal U\) list the [individual drift and noise images](Yin_C_F0727_v1.md#images) of the targets in their separate level and axis slots.
Use the finite lists before forming bounded multiples and bounded sums.

Assume that outside a deterministic measurable set of product area \(o(n^{-h})\) in the \(h\)-fold chart the following inputs hold simultaneously almost surely eventually.
Use every admissible full solution and all choices in the prescription.

* The unbordered square has nullity \(o(n)\) uniformly per level, hence \(o(hn)\) on the stack.
  The span of \(\mathcal U\) has dimension at least \(h b_0\) whenever a nonzero target occurs.
* For fixed \(C_0,C_1>0\) put \(\beta_n=L^{-C_0}\) and \(E_n=\exp(L^{C_1})\).
  Whenever a complex row \(f\) has \(\max_j |f w_{lj}|\le1\) off at most \(\beta_n n\) sites, assume
  \[
       \max_{v\in\mathcal U}|fv|\le E_n,\qquad
       f w_{lj}=t_{fj}Y_l^\circ+e_{flj},\qquad |e_{flj}|\le E_n
                         \quad(l\in[n],\ 1\le j\le g).                \tag{1}
  \]
  The site columns \(Y_l^\circ\) are common for the tested solution over all rows \(f\) and have length at most a fixed \(K'\) independent of the number of levels.
  The coefficients \(t_{fj}\) are unrestricted.

Under these hypotheses the prescription holds almost surely eventually, simultaneously on every disk of radius at least \(n^{-1/4}\) contained in the compact chart, with cost
\[
                              M_0=\exp(n/L^7).
\]
Precisely, fix positive tolerances \(\eta_0,\epsilon_0<1\).
For every admissible primary list fixed over the disk and measurable choices of full solutions and common equations, fewer than \(\eta_0 n\) sites have a fixed assignment failing on relative area greater than \(\epsilon_0\).
At failure some target cannot be attained under the constraints and an allowed deletion with parameter norm at most \(M_0\).
The deletion, target and level set may depend on the site and assignment.
This is conditional on (1), the rank bounds, the target image dimension and the product area hypothesis for the indicated growing tuple.

<a id="argument"></a>
<a id="choices"></a>
## Choices before sampling

Put \(\theta=\eta_0\epsilon_0/2\), \(a=1/20\), \(K=gK'\) and fix \(0<\tau<\theta/(16(2k_0+1))\).
Write \(\gamma=c_*\theta\tau/4\).
Take fixed positive \(\delta_1,\lambda_0\) small enough that
\[
    \lambda_0<\theta/(32(k_0+1)),\qquad
    B_*[\delta_1+(1+2g)\lambda_0]<\gamma/8 .
\]
Take \(A\) so large that
\[
          A b_0>K,\qquad K/A<\gamma/8,\qquad
                         a A\gamma/4>k_0+2.                         \tag{2}
\]
In particular these choices require no rates for \(q_n/n\) or the nullity and can be made before the constants in (1).
The lower bound \(h\ge A\) pays for \(K\) even along subsequences with bounded \(h\).

At a tuple of levels test for at least \(\theta n/2\) centers each failing on at least \(\theta h/2\) levels for one assignment.
The assignments can be chosen after all entries are seen.
A disk violating the conclusion gives this event with probability at least \(\theta\) at independent uniform levels from that disk.
Indeed choose one offending assignment per bad site.
The number of failed pairs has expectation at least \(2\theta hn\) and maximum \(hn\), so with probability at least \(\theta\) it reaches \(\theta hn\).
If fewer than \(\theta n/2\) sites reached \(\theta h/2\) failures each, their contribution and that from the remaining sites would sum to less than \(\theta hn\).
This use of incidences avoids a loss exponential in \(h\) in the number of centers.

<a id="columns"></a>
## Quantiles and selection of the columns

Work on a tuple with the stated inputs and such a failure, hence with nonzero target.
Use [the determinant maximization for a quantile](Yin_C_F0719_v1.md#gram) with
\[
                      m=\left\lfloor\frac{\beta_n n}{4(D+1)}\right\rfloor .
\]
Starting outside \(P\), delete at most \(m\) sites whenever this decreases the span of the remaining \(w_{lj}\), stopping when no such deletion exists.
There are at most \(D\) steps.
Write \(B\) for the final span, of dimension \(r_0\).
Every row annihilating \(B\) annihilates \(\mathcal U\), by applying (1) to arbitrary multiples of that row since \(|P|+(D+1)m\le\beta_n n\).
Thus \(\mathcal U\subset B\).

For rows on \(B\) write \(Q(f)\) for the \((m+1)\)-st largest value of \(\max_j |f w_{lj}|\) among the survivors.
By the stopping rule it is positive off zero.
It is continuous and homogeneous in modulus, so the set \(Q\le1\) is compact with zero in its interior.
Choose \(r_0\) rows there maximizing the absolute determinant in a basis of \(B\), and write \(A_0\) for their matrix.
For any nonzero row \(z\) replacing each row in turn by \(z A_0/Q(z A_0)\) shows \(Q(z A_0)\ge\|z\|_\infty\).
In particular, after any further deletion of at most \(m/2\) sites the sum of the outer products of the columns \(A_0w_{lj}\) dominates \(m I_{r_0}/(2r_0)\).
Indeed a unit row detects modulus at least \(1/\sqrt{r_0}\) on at least \(m+1\) sites before this further deletion.

Extend the rows of \(A_0\) arbitrarily off \(B\).
Equation (1) applies to each of them, including the support and all deletions before the quantile as exceptions.
Consequently
\[
 \max_{v\in\mathcal U}\|A_0v\|\le\sqrt{r_0}E_n,\qquad
 A_0 w_{lj}=T_jY_l^\circ+e_{lj},\qquad \|e_{lj}\|\le\sqrt{r_0}E_n .
\]
Project orthogonally off \(\sum_j\operatorname{ran}T_j\) in orthonormal coordinates by \(\Pi\), as in [the projection before sampling](Yin_C_F0725_v1.md#columns).
This loses \(k\le K\) complex dimensions, leaving \(r=r_0-k\ge h b_0-K>0\).
The projected columns \(v'_{lj}=\Pi A_0 w_{lj}\) satisfy the same norm bound as \(e_{lj}\) and retain the lower Gram bound in dimension \(r\).

For the current Gram sum \(G=\sum v'_{lj}(v'_{lj})^*\), remove a site whenever one of its columns \(v'\) satisfies
\[
                 (v')^*(I_r+G)^{-1}v'>d_n^{1/2}/n.
\]
The rank-one determinant formula shows that removing this column lowers \(\log\det(I_r+G)\) by at least \(d_n^{1/2}/n\), and removing its companions only decreases the determinant.
The initial logarithm is at most \(r\log(1+gnr_0E_n^2)\).
Hence the number of removed sites is at most
\[
             \frac{n}{d_n^{1/2}}\,O\big(h(L+L^{C_1})\big)=o(m).
\]
In particular \(G\succeq m I_r/(2r_0)\) at termination and every \(G^{-1/2}v'_{lj}\) has squared norm at most \(2d_n^{1/2}/n\), since \(m/r_0\rightarrow\infty\).

Take a uniform sample \(J\) of \(\lfloor\lambda_0 n\rfloor\) survivors without replacement from the remaining pool of size at least \(n/2\).
With probability tending to one its Gram sum \(G_J\) dominates \((\lambda_0/4)G\).
In fact after normalization by \(G^{-1/2}\) the total sum is \(I_r\).
For a unit row the sample sum has expectation at least \(\lambda_0/2\) and variance at most \(2g d_n^{1/2}/n\) by negative correlations of inclusion indicators and the maximum contribution of one site.
A sphere net of mesh \(\lambda_0/32\) has at most \((1+64/\lambda_0)^{2r}\) points by packing, so the union of Chebyshev bounds at deviation \(\lambda_0/8\) tends to zero since \(r=O(h)=o(L)\) and \(d_n\le n\).
The normalized subsum has norm at most one, so passing from this net costs at most \(\lambda_0/16\).

The expected number of failing centers touched directly or through an assigned leaf by \(J\) is at most \(2(k_0+1)\lambda_0 n\).
Markov's inequality permits the preceding Gram bound together with at least \(\theta n/4\) untouched failing centers.
Among these, omitting \(P\), choose \(S\) of size \(\lfloor\tau n\rfloor\) disjoint from all its assigned leaves.
Indeed, joining each center to its leaves in the candidate set gives average degree at most \(2k_0\) in every induced subgraph, so one can greedily choose a vertex of degree at most \(2k_0\) and discard its neighbors at each step.
Only \(J\) has been removed from the full equations on \(I=[n]\setminus J\).
The other deletions restricted the choice of columns alone.

Put \(\Lambda=\sqrt n\,G_J^{-1/2}\Pi A_0\) on \(B\) and \(v_{lj}=\Lambda w_{lj}\) for \(l\in J\).
Then \(\Lambda\) is onto \(\mathbb C^r\) with kernel dimension \(k\), and
\[
  \frac1n\sum_{l\in J,j}v_{lj}v_{lj}^*=I_r,\qquad
  \max_{l,j}\frac{\|v_{lj}\|}{\sqrt n}
       \le C_{\lambda_0} d_n^{1/4}/\sqrt n,\qquad
  \max_{v\in\mathcal U}\|\Lambda v\|
       \le C_{\lambda_0}r_0\sqrt{n/m}\, E_n.                          \tag{3}
\]
The last estimate is on the listed images individually, so no conditioning of their span enters.

<a id="table"></a>
## Independent row samples in growing real dimension

For fixed \(I,J,S,P\) and fixed leaf assignments expose the Gaussian lists, the auxiliary independent data and all pair records outside \(I\times J\) and its reflection.
All chosen leaf edges are exposed, as are the coefficients of the old square \(\mathbb H_{I,I}\), the restriction of the unbordered square to these sites on all levels and copies.
No event selecting the sets, solutions, ranks or bounds is imposed on the exposed or fresh laws.
In the counting argument any supported source values can be free variables.

Use [the nominal real decomposition](Yin_C_F0719_v1.md#table) of the columns \(v_{lj}/\sqrt n\) in (3).
Diagonalize their real Gram sum in \(\mathbb R^{2r}\) and keep the \(R\) eigenvectors with eigenvalues at least \(d_n^{-4a}\).
Write \(U\) for the complex matrix of these vectors, interpreted in \(\mathbb C^r\) and multiplied by the corresponding square roots.
Write \(A_l\) for their real projection coordinates on the \(g\) columns, divided by those square roots, and \(C_l\) for the discarded projections in complex coordinates.
Thus
\[
  [v_{lj}/\sqrt n]_j=U A_l+C_l,\quad
  \sum_l A_l A_l^{\mathsf T}=I_R,\quad
  \sum_l \widetilde C_l\widetilde C_l^{\mathsf T}\preceq d_n^{-4a} I_{2r},
  \qquad
  \max_l(\|A_l\|+d_n^{2a}\|C_l\|)\le C_2 d_n^{1/4+2a}/\sqrt n,        \tag{4}
\]
where \(\widetilde C_l\) stacks the real and imaginary parts.
The norm estimate uses (3) and fixed \(g\).
Using all eigenvectors would give \(UU^*=I_r\) by (3), since the real-to-complex coordinate map sends the full real Gram sum to this complex sum by congruence.
The discarded trace is at most \(2r d_n^{-4a}=o(1)\).
Hence \(UU^*\succeq (1-2r d_n^{-4a})I_r\), \(r\le R\le2r\), and \(U\) has a complex right inverse of norm at most two.

Let \(p\) be the largest odd positive integer at most \(d_n^a\) and \(M=p^R\).
For each row \(i\in I\) take \(M\) independent copies of its fresh pair vectors, independently between rows.
Here
\[
       \log p=a s_n+o(1),\qquad \log M\le 2 B_* a h s_n=O_A(L).
\]
For a single copy and a fixed admissible list \(A_l,C_l\) satisfying the last three conditions of (4), set
\[
                   z_i=\sum_l A_l Z_{il},\qquad e_i=\sum_l C_l Z_{il}.
\]
The covariance of \(z_i\) lies between \(c I_R\) and \(C I_R\), and each real coordinate of \(d_n^{2a}e_i\) in the realification has variance at most \(C\).
This last coordinate bound avoids a factor of \(r\) in the tail exponent.
Every independent summand in either scaled list has norm at most
\[
             C_3 d_n^{-1/4+2a}=C_3 d_n^{-3a}.
\]
The independence here is across the \(l\)'s.
All components on each pair are sampled together as in [the whole-vector calculation](Yin_C_F0727_v1.md#table).

For each real coordinate and \(|t|\le L\), Taylor's inequality on \([-1,1]\) gives \(\mathbb E e^{tX}\le\exp(C_4t^2\mathbb E X^2)\) for any centered summand \(X\) there, since \(L d_n^{-3a}=o(1)\).
Multiplication and exponential Markov bounds at \(t=\pm L\) give, outside probability \(\exp(-c_4 L^2)\) per row for all its copies,
\[
              \|z_i\|_\infty\le C_5 L,\qquad
              \|e_i\|\le C_5 \sqrt{2r}\,L d_n^{-2a}.                  \tag{5}
\]
The union costs only \((2R+4r)M\) in probability.

For one copy the probability of any cube of sup radius \(4/p\) in the \(z_i\) coordinates is at most
\[
                              (C_6/p)^R.                             \tag{6}
\]
Indeed, for \(\|t\|\le c_5 d_n^{3a}\), apply \(1-\cos x\ge c_6 x^2\) for \(|x|\le1\) to \(t\) paired with the difference of two independent copies of each summand.
The expectation of that cosine is the squared modulus of the characteristic function of the summand.
Multiplying the estimates and using the covariance lower bound gives \(|\mathbb E\exp({\rm i}t^{\mathsf T}z_i)|\le\exp(-c_7\|t\|^2)\).
For a real scalar \(x\), \((\sin(px/8)/(px/8))^2\), continued by one at zero, is the characteristic function of the sum of two independent uniform variables on \([-p/8,p/8]\).
It is nonnegative and at least \(1/2\) on \(|x|\le4/p\).
Take the product over coordinates after subtracting the cube center and multiply by \(2^R\) to majorize the indicator.
The frequency density in each coordinate is at most \(4/p\), supported in \([-p/4,p/4]\).
The resulting box lies in the preceding ball since \(p\sqrt R=o(d_n^{3a})\).
Integrating the Gaussian bound for the modulus proves (6) with a fixed base \(C_6\).

For every grid cube of sup radius \(4/p\), the mean number of copies it contains is at most \(C_6^R\).
Take \(C_6\ge1\).
The probability of occupancy at least \(u=\lceil C_6^R L^2\rceil\) is at most \((e C_6^R/u)^u\) by choosing \(u\) copies.
A grid of mesh \(1/p\) covering the range in (5) with a unit margin has at most \((C_7 L p)^R\) points, whose logarithm is \(O(h\log L+h s_n)=O_A(L)\).
Thus for fixed lists, outside probability \(\exp(-c_8 L^2)\) per row, (5) holds and all these occupancies are bounded by \(u\).

The lists \(A_l,d_n^{2a}C_l\) have joint Euclidean norm \(O(\sqrt h)\) by (4), in at most \((R+2r)g |J|\) real coordinates.
A net within this set of mesh \(n^{-4}\) has size at most
\[
                  (1+C_8\sqrt h\,n^4)^{(R+2r)g |J|}.
\]
On each copy the change of either sum in scaled coordinates is at most \(C n^{-4}\sqrt{n|J|/d_n}=O(n^{-3})=o(1/p)\).
Thus the bounds of (5) hold with enlarged constants, and every cube of side \(1/p\) has occupancy at most \(u\), using the grid with slack above.
For any net point the probability that more than \(\delta_1 n\) rows fail is bounded by \(2^n\exp(-c_8\delta_1 nL^2)\).
The logarithm of the net size is \(O(hnL)=o(nL^2)\).
Consequently except with probability at most \(\exp(-c_9 n L^2)\) given the old data, for every admissible list there is \(I_0\subseteq I\) with \(|I\setminus I_0|\le\delta_1 n\) on which all its copies satisfy (5) and the side \(1/p\) occupancy bound.
This uniformity allows the lists and \(I_0\) to depend on the sampled entries.
The factor \(C_6^R\) in occupancy is retained in the evaluation estimate below.

<a id="equations"></a>
## Corrections and the complex variable count

Write \(\mathcal F\) for the chosen failures on \(S\), each indexed by a site and a level, with
\[
                        c_*|\mathcal F|\ge c_*\theta h|S|/2
                                                    \ge \gamma hn .   \tag{7}
\]
For each failure use the same common equations, coordinate deletions and leaf conditions throughout the correction.
A failure for a bounded sum forces failure on a single listed target \(v\) at budget \(M_0/C_9\), taking \(C_9\ge1\) at least the bound on the sum of absolute coefficients.
This follows by adding parameter vectors in the same constrained space.
Suppress the level index and write \(X_i\) for the \(d_*\)-by-\(b_0\) responses there, with \(B_i^{\rm fix}\) collecting common equations and deletions.
Write \(L_i\subseteq I\setminus S\) for the assigned leaves and \(D_{il}\) for the maps selected from the menus on these edges.
The [normalized failure equations](Yin_C_F0715_v1.md#levels) give rows \(\rho,t\) of lengths \(d_*,s'\) respectively for this pair with
\[
   \rho v=1,\qquad
   \Psi=\rho X_i-t
      \begin{pmatrix} B_i^{\rm fix}\\ \sum_{l\in L_i}D_{il}X_l\end{pmatrix},
      \qquad \|\Psi\|\le C_9/M_0.                                   \tag{8}
\]
Indeed, separating \(v\) from the balanced compact image of the constrained ball gives a complex row normalized on \(v\) whose norm after composition with \(X_i\) on the constraint kernel is at most \(C_9/M_0\).
Subtract its component in the row span of the constraints.
At the failed pair replace \(X_i\) by \(X_i-v\Psi\).
All equations \(\Psi=0\) now hold exactly since no leaf moves and the pairs have separate slots.
Write \(x'_I\) for these corrected vectors.

For a word \(\omega\in[M]^I\) choose copy \(\omega_i\) at row \(i\).
To test a single word independently of the other copies, use the exact equations on **all** rows
\[
 F_i-(\mathbb H_{I,I}x'_I)_i=P_0u_i+P_1t_i,\qquad
  u_i\in\mathbb C^R,\quad t_i\in\mathbb C^k,\qquad i\in I .             \tag{9}
\]
Here \(\mathbb H_{I,I}\) includes the drift and normalization of the old entries.
Take \(P_0=S_0 U\) with \(S_0\) a right inverse of \(\Lambda\) into \(B\), and take the columns of \(P_1\) to be any basis of \(\ker\Lambda\) on \(B\).
Before correction the left side belongs to \(B\) and has image \(U z_{i,\omega_i}+e_{i,\omega_i}\) under \(\Lambda\).
Its change lies in the span of \(\mathcal U\subset B\).
By (3) and (8) the image of this change is bounded by
\[
    C_{10}nh\,r_0\sqrt{n/m}\,E_n/M_0=o(n^{-N})
                       \qquad\text{for every fixed }N.
\]
Indeed there are \(O(nh)\) changed slots with fixed axis and component counts, the scalars \(Z_{il,j}/\sqrt n\) are bounded, and both the drift and noise images appear in (3).
Thus the right inverse of \(U\) absorbs this change and the discarded term in a choice of \(u_i\) satisfying
\[
              \|u_i-z_{i,\omega_i}\|\le 2\|e_{i,\omega_i}\|+n^{-1}
                       \qquad (i\in I).                              \tag{10}
\]
The remaining difference is in \(\ker\Lambda\) and is exactly \(P_1t_i\).
The \(t_i\) here are separate from the multipliers \(t\) of (8).

Regard (9) and the corrected zero residuals of (8) as complex polynomials.
Use affine coordinates on \(\rho v=1\) at each pair.
All degrees are at most two, since the maps \(D_{il}\) use exposed records and fixed choices.
Allow \(P_0,P_1\) to be free common matrices and the \(A_l\) to have free complex entries for the evaluation polynomials, with real values at witnesses.
The discarded lists \(C_l\) enter only the tests (4) and (10), so neither the equations nor the evaluation polynomials require those variables.
Pad the common and individual constraints to their indicated counts with zeros.
For any \(I_0\subseteq I\) keep all corrected residuals of (8) and restrict (9) to \(I_0\), dropping the \(u_i,t_i\) outside it.
The number of variables in this system is at most
\[
\begin{aligned}
 m'={}&D|I|+(R+k)|I_0|+(d_*-1+s')|\mathcal F|+R g|J|\\
      &+D(R+k+|P|+q_n)+h b_0 s_0 .
\end{aligned}                                                        \tag{11}
\]
The last line includes all common matrices, arbitrary supported forces, Gaussian coefficients and the common constraints at the levels.
It is \(O(h^2+h q_n)=o(hn)\).
No variables for \(x_J\) are needed, since the direct centered model leaves no offset in (9).

Let \(\ell_n=\lfloor\gamma hn/16\rfloor\), an eventual upper bound on the stacked nullity.
The rank of (9) on \(I_0\) in \(x'_I\) is at least \(D|I_0|-D|J|-\ell_n\) by deleting output and input coordinates from the full square.
Within the kernel of the differential of (9), all \(b_0|\mathcal F|\) residual coordinates of (8) can be varied freely.
Indeed vary each corrected matrix by \(v y\) with arbitrary row \(y\) on the axes, keeping the multipliers, common equations and leaf matrices fixed.
The old sides vary in \(B\), and the ranges of \(P_0,P_1\) span \(B\) since \(U\) is onto.
Variations of \(u_i,t_i\) therefore cancel the old changes, and \(\rho v=1\) gives precisely \(y\) in the intended residual.
This proves the [differential rank bound](Yin_C_F0715_v1.md#equations) here with
\[
                      q'=D|I_0|-D|J|-\ell_n+b_0|\mathcal F| .         \tag{12}
\]
It uses no size restriction on the inverse \(S_0\) or any kernel coefficients.
In particular the \(k|I_0|\) unknowns in (11) are paid on every good row.

Define the relaxed event for a single word by requiring the last three bounds and identities of (4), the corrected equations (8) with zero residuals, (9), (10) and the differential rank bound (12) **at \(I_0=I\)**, with the size and failure count conditions above.
All sums \(z_i,e_i\) in this event use just the selected copy.
The preceding argument puts the original failure on the simultaneous inputs inside this event, before testing any table.
For any witness of this relaxed event, (12) persists with its stated right side for every subset \(I_0\), since deleting equations loses at most \(D|I\setminus I_0|\) in rank and the variables then discarded have zero columns in the remaining differential.
On a passing table choose the good rows \(I_0\) for the witness lists.
By (5) and (10) these rows satisfy
\[
        \|u_i-z_{i,\omega_i}\|\le C_{11}\sqrt h\,L d_n^{-2a}
                        \qquad (i\in I_0).                           \tag{10a}
\]
Thus the choice of good rows may depend on the full table without affecting the law of the event for a single word.

<a id="rank"></a>
## Polynomial evaluation with dimension dependence

Fix the good row set, dimensions, discrete data of (8) and a choice of \(q'\) equations with independent differentials at the witnesses.
There are at most \(D |I_0|+b_0|\mathcal F|=O(hn)\) equations to choose from, costing at most \(\exp(O(hn))\) possibilities.
At these choices the polynomials of the equations are common to all words because they use only old records and common variables.
Keep one witness for each distinct successful restriction to \(I_0\) in this group, and let \(N\) count these restrictions.
Assume \(N>0\).

Use [the evaluation polynomials](Yin_C_F0715_v1.md#rank)
\[
 \begin{split}
 K_p(t)&=\frac{\sin(p\arcsin t)}{p t},\qquad K_p(0)=1,\\
 P_\omega&=\prod_{i\in I_0}\prod_{b=1}^R
      K_p\left(\frac{u_{i,b}-\sum_{l\in J}(A_l Z_{il}^{(\omega_i)})_b}{H}\right),
          \qquad H=8(C_5+1)L ,
 \end{split}
\]
with \(C_5\) enlarged as in (5) after passage from the net.
Oddness of \(p\) gives a polynomial of degree at most \(p-1\) by the multiple angle expansion.
At any witness the list \(A_l\) of that witness produces the centers for **every** column of the evaluation matrix.
By (5) and (10a), all arguments have \(|\Re t|\le1/2\) and \(p|\Im t|=O(\sqrt h\,d_n^{-a})=o(1)\).
On the diagonal \(p|t|=o(1)\).
The derivative of the branch of \(\arcsin\) at zero stays bounded on this strip for large \(n\), so \(\sin(p\arcsin t)\) is bounded there and is \(O(p|t|)\) when \(p|t|\le1\).
Consequently \(|K_p(t)|\le C_{12}/(1+p|\Re t|)\), and on the diagonal \(|K_p(t)|\ge1/2\) by expansion at zero.
These bounds have absolute constants.

For one fixed witness and one \(i\in I_0\), sum the squared moduli of the product of its \(R\) factors over all \(M\) possible labels at \(i\).
Place cubes of side \(1/p\) on a grid translated by \(\Re u_i\).
The occupancy bound and summation of the kernel estimate give at most
\[
  \lceil C_6^R L^2\rceil
       \left(C_{13}\sum_{j\in\mathbb Z}(1+|j|/H)^{-2}\right)^R
                           \le 2 C_6^R L^2(C_{14} H)^R .             \tag{13}
\]
The constant accounts for distance to a cube edge.
Summing over all words on \(I_0\) multiplies the one-row bounds.
Divide each matrix row by its diagonal value, at squared cost at most \(4^{R|I_0|}\).
The resulting evaluation matrix has trace \(N\) and squared Frobenius norm at most
\[
                         N\exp(O(hn\log L)).
\]
Since the modulus of the trace is at most the sum of the singular values, Cauchy–Schwarz gives at least \(N\exp(-O(hn\log L))\) independent columns.

Multiply their polynomials by all monomials of total degree at most \(hnp\) in the \(q'\) chosen equations.
These products are independent by [the argument with independent differentials](Yin_C_F0681_v1.md#grid).
Indeed at the least total exponent in a putative relation, the corresponding homogeneous Taylor part at each witness is a polynomial in the \(q'\) independent linear forms.
Its coefficients vanish, giving zero evaluations of each corresponding combination of the selected columns at every witness.
This contradicts independence.
The total degrees are bounded by \(R |I_0|(p-1)+2hnp\le (2B_*+2)hnp\).
Thus
\[
 N\exp(-O(hn\log L))\binom{hnp+q'}{q'}
               \le\binom{(2B_*+2)hnp+m'}{m'}.
\]
We have \(c_{15}hn\le m'\le C_{15}hn\) and \(0<q'\le C_{15}hn\) for large \(n\).
The upper binomial is at most \((C_{16}p)^{m'}\) by the factorial bound and the lower one is at least \((p/C_{15})^{q'}\) by its product formula.
In particular
\[
                    \log N\le (m'-q')\log p+O(hn\log L).              \tag{14}
\]
This choice of the degree allowance \(hnp\) pays for growing \(R\) without a dimension-dependent base in the binomial estimates.

<a id="probability"></a>
## Probability and area

For fixed sets and assignments average over all \(M^{|I|}\) words.
Each restriction to \(I_0\) has at most \(M^{|I|-|I_0|}\) extensions, so division by \(M^{|I_0|}=p^{R|I_0|}\) cancels the \(R|I_0|\) variables of (11).
The dimensions range through \(O(h)\) values each, \(I_0\) through at most \(2^n\) choices and the sets of failed levels through at most \(2^{h|S|}\) choices.
The individual targets, deletions and menus have boundedly many labels per pair.
Together with the equation subsets this costs \(\exp(O(hn))\).
One can sample a separate table for each dimension choice and sum the resulting probability bounds.
By (11), (12) and (14), on passing tables the logarithmic bound for the fraction, including these unions, is at most the maximum of
\[
  \Big[-c_*|\mathcal F|+Kn+D\delta_1n+(D+Rg)|J|+\ell_n
               +O(h^2+h q_n)\Big]\log p+O(hn\log L).                  \tag{15}
\]
All implicit constants in the variable, degree and evaluation costs are independent of \(h,n\).
By (2), (7) and the choices of \(\lambda_0,\delta_1\), the bracket is at most \(-\gamma hn/2\) eventually.
Since \(s_n/\log L\rightarrow\infty\), (15) is then at most \(-a\gamma hn s_n/4\) for large \(n\).

Each fixed word realizes the original independent rectangle law given the old data.
Average the fraction and charge the failed tables at probability \(\exp(-c_9 n L^2)\) each.
This bounds the probability for fixed sets and assignments by the sum of the preceding exponential bounds, uniformly in the exposed data.
Only the existence of the corrected equations with the ranks, list conditions and approximation bound needs to be imposed on the sampled words.
The preceding simultaneous inputs ensure that on the original samples every relevant failure supplies such a witness.
Site sets and the primary support cost at most \(\exp(O(n))\).
Choosing leaves costs at most \(n^{k_0|S|}\exp(O(n))\) since the assignments are fixed across all levels.
Hence (2) and \(h s_n\ge A L\) give a bound \(\exp(-c_{17}nL)\) at each tuple for the union of the relaxed witness events, with a fixed positive \(c_{17}\).
No conditioning on any successful preliminary test has been used.

The relaxed event on all rows has real and complex variables of finite dimension for each \(n\).
As in [the measurable product area argument](Yin_C_F0681_v1.md#area), express these tests by real polynomial equalities and inequalities with the chart values and records as numerical coefficients and project out the witnesses.
Equivalently, on each bounded closed box of witnesses, use closed bounds and require the modulus of a selected nonzero minor to be at least \(1/b\) for some positive integer \(b\).
Projection over that compact box is closed in the space of coefficients.
Taking the countable union over boxes and \(b\), then pulling back by the measurable coefficient maps, gives measurability without choosing solutions as functions of the tuple.

If the compact chart has area \(V\), Markov's inequality at product area \(n^{-h}\) gives failure probability at most
\[
                            (n V)^h e^{-c_{17}nL},
\]
which is summable.
By Borel–Cantelli and the simultaneous inputs, eventually almost surely the tuples admitting the original failures have outer area at most \(n^{-h}+o(n^{-h})\), adding the deterministic exceptional area.
Every tested disk has product area at least \(\pi^h n^{-h/2}\).
The resulting relative upper bound tends to zero uniformly and contradicts the fraction \(\theta\) from a violating disk.
This proves the conditional prescription.
The probability bounds use only the individual size laws, so the almost sure conclusion permits arbitrary cross-size coupling.

## Current assessment

[Selected decision](#decision-growing-tables-reviewed)

## Assessment history

### Decision growing-tables-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:59 |
| status | open |
| reason | The proposed conditional proof tracks the row dimensions and occupancy constants through the differential and polynomial evaluation bounds and counts leaf assignments once. It requires the stated simultaneous input estimates. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional prescription](#statement) | Growing level count under the scalar recovery, rank and area assumptions for full equations, including arbitrary supports and noiseless factors. |
| argument | [Simultaneous failures](#argument) | Selection of a fixed fraction of centers, quantiles and projection, conditional tables and the evaluation rank count. |
| support | [Complex equations](#equations) | Correction and rank required on all rows before choosing the rows passing the table test. |
| support | [Evaluation rank](#rank) | Explicit bounds on occupancy losses and dimensions in multiplying by the equations. |
| support | [Area conclusion](#probability) | Uniform probability after assignments and relative product area on shrinking disks. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the count of failed site and level pairs](Yin_C_F0725_v1.md#incidences) | Counting a positive fraction of the site and level pairs. |
| dependency | [signed components](Yin_C_F0727_v1.md#statement) | Array model and identity drives with the displayed change to the entry bound. |
| dependency | [the disks, assignments, targets and homogeneous constraints](Yin_C_F0727_v1.md#prescription) | Widths, allowed solutions, common conditions and relative area on disks. |
| dependency | [prescribed leaf form](Yin_C_F0681_v1.md#width) | Edge coefficients fixed in the old data and postselection of assignments. |
| dependency | [the full equations](Yin_C_F0727_v1.md#full) | Full unmasked Gaussian lists and original equations including all site variables. |
| dependency | [individual drift and noise images](Yin_C_F0727_v1.md#images) | Targets in individual slots and their finite list of images. |
| dependency | [the determinant maximization for a quantile](Yin_C_F0719_v1.md#gram) | Maximizing rows for a quantile and the lower Gram bound. |
| dependency | [the projection before sampling](Yin_C_F0725_v1.md#columns) | Projection off the coefficient ranges of the common site vectors. |
| dependency | [the nominal real decomposition](Yin_C_F0719_v1.md#table) | Real and complex columns in the normalization of the fresh sums. |
| dependency | [the whole-vector calculation](Yin_C_F0727_v1.md#table) | Joint fluctuations on the same pair. |
| dependency | [normalized failure equations](Yin_C_F0715_v1.md#levels) | Normalized residuals and corrections at the failed pairs. |
| dependency | [differential rank bound](Yin_C_F0715_v1.md#equations) | Independent directions along the targets in the kernel of the old equations. |
| dependency | [the evaluation polynomials](Yin_C_F0715_v1.md#rank) | Polynomial at the realized lists and approximate real points. |
| dependency | [the argument with independent differentials](Yin_C_F0681_v1.md#grid) | Counting products by taking the homogeneous part of least order. |
| dependency | [the measurable product area argument](Yin_C_F0681_v1.md#area) | Measurable relaxed events and integration on the product. |

### Decision growing-tables-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:05 |
| status | proved |
| reason | The independent review verifies the growing-dimensional normalization, occupancy and perturbation estimates, the differential and evaluation rank counts, and the relative product area. The simultaneous scalar and rank hypotheses are required for the number of levels fixed after the tolerances and the size of the common word list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional prescription](#statement) | Growing level count under the scalar recovery, rank and area assumptions for full equations, including arbitrary supports and noiseless factors. |
| argument | [Simultaneous failures](#argument) | Selection of a fixed fraction of centers, quantiles and projection, conditional tables and the evaluation rank count. |
| support | [Complex equations](#equations) | Correction and rank required on all rows before choosing the rows passing the table test. |
| support | [Evaluation rank](#rank) | Explicit bounds on occupancy losses and dimensions in multiplying by the equations. |
| support | [Area conclusion](#probability) | Uniform probability after assignments and relative product area on shrinking disks. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the count of failed site and level pairs](Yin_C_F0725_v1.md#incidences) | Counting a positive fraction of the site and level pairs. |
| dependency | [signed components](Yin_C_F0727_v1.md#statement) | Array model and identity drives with the displayed change to the entry bound. |
| dependency | [the disks, assignments, targets and homogeneous constraints](Yin_C_F0727_v1.md#prescription) | Widths, allowed solutions, common conditions and relative area on disks. |
| dependency | [prescribed leaf form](Yin_C_F0681_v1.md#width) | Edge coefficients fixed in the old data and postselection of assignments. |
| dependency | [the full equations](Yin_C_F0727_v1.md#full) | Full unmasked Gaussian lists and original equations including all site variables. |
| dependency | [individual drift and noise images](Yin_C_F0727_v1.md#images) | Targets in individual slots and their finite list of images. |
| dependency | [the determinant maximization for a quantile](Yin_C_F0719_v1.md#gram) | Maximizing rows for a quantile and the lower Gram bound. |
| dependency | [the projection before sampling](Yin_C_F0725_v1.md#columns) | Projection off the coefficient ranges of the common site vectors. |
| dependency | [the nominal real decomposition](Yin_C_F0719_v1.md#table) | Real and complex columns in the normalization of the fresh sums. |
| dependency | [the whole-vector calculation](Yin_C_F0727_v1.md#table) | Joint fluctuations on the same pair. |
| dependency | [normalized failure equations](Yin_C_F0715_v1.md#levels) | Normalized residuals and corrections at the failed pairs. |
| dependency | [differential rank bound](Yin_C_F0715_v1.md#equations) | Independent directions along the targets in the kernel of the old equations. |
| dependency | [the evaluation polynomials](Yin_C_F0715_v1.md#rank) | Polynomial at the realized lists and approximate real points. |
| dependency | [the argument with independent differentials](Yin_C_F0681_v1.md#grid) | Counting products by taking the homogeneous part of least order. |
| dependency | [the measurable product area argument](Yin_C_F0681_v1.md#area) | Measurable relaxed events and integration on the product. |
| review | [Independent review](../audits/reviews/Yin_R_F0740_v1.md#finding) | Independent review of the conditional prescription and row sampling with a growing number of levels. |
