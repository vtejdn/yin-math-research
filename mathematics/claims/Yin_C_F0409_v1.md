---
author: Yin
---

# A small residual excludes linear constraints determined by a group of rows

<a id="statement"></a>
## Freezing incident edges and testing the remaining equations

Use the [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc).
Take
\[
                 M=I+\sum_{j=1}^g B_j\otimes W_j
\]
on \(n\) sites in site order, with a deterministic tuple from a compact family of irreducible \(q\)-square tuples excluding the zero tuple.
The tuple can vary with \(n\).
Use \(\pi_E\) for restriction to the sites of \(E\), retaining all channels.

Fix \(A<\infty\), \(\delta,\kappa>0\).
Take a list of at most \(e^{An}\) deterministic site sets \(I\) with repetitions allowed.
For each list entry prescribe a random complex linear subspace \(V\subset\mathbb C^{qn}\) measurable in all diagonals and all edges meeting \(I\), with
\[
                      \dim V\le q(n-|I|)-\delta n .                    \tag{1}
\]
One may also use extra randomness independent of all inputs in specifying the list, coefficients and spaces, subject to the same bounds.
There is \(\gamma>0\) such that for every fixed \(L<\infty\), with probability tending to one, **no** entry admits \(u\in\mathbb C^{qn}\) and \(E\subset I^c\) with
\[
 \begin{split}
        \kappa I_q\preceq\sum_{l\in E} u_l u_l^*&\preceq I_q,\qquad
                       \max_{l\in E}\|u_l\|\le L/\sqrt n ,\\
                    \|Mu\|+\operatorname{dist}(u,V)&\le\gamma .
                                                                    \tag{2}
 \end{split}
\]
There is no bound on \(u\) off \(E\).
The result holds also for \(M^{\mathsf T}\) or \(M^*\), with the same notion of frozen data.
All probability errors are uniform in the prescribed list and spaces, and in the tuple within the compact set.
It suffices to impose (1) for entries retained by a test using their respective frozen data.

Here is a singular value formulation.
For each entry one can prescribe by the same rule a matrix \(D\) on the full input with any finite output dimension.
If the first line of (2) and \(\|Mu\|\le\gamma/2\) hold, then
\[
            \|Du\|\le\gamma r/2
       \quad\Longrightarrow\quad
           \#\{s_i(D)\ge r\}< q|I|+\delta n,\qquad r>0 ,               \tag{3}
\]
where one may prescribe \(r\) from the same data, or test **all** \(r\) at once.
Indeed when \(h=\lceil q|I|+\delta n\rceil\le qn\), take \(V\) perpendicular to \(h\) leading right directions, breaking ties measurably.
The contrary count gives \(\operatorname{dist}(u,V)\le\|Du\|/r\).
For \(h>qn\) the bound already holds.

<a id="test"></a>
## Selecting a small independent cross block

We condition first on any independent specifications.
It is enough to work with \(M\), since the adjoint has the adjoint tuple, and the transpose has the transposed tuple on conjugated inputs with unchanged assumptions.
Use the [input bounds and clipped images](Yin_C_F0408_v1.md#input) simultaneously on all sets.
The numbers of sites with a diagonal bigger than one in modulus and of singular values above three of the zero-diagonal inputs are \(o(n)\) with probability tending to one, with deterministic bounds tending to zero on dividing by \(n\).
These singular counts still hold on principal submatrices by restriction and projection.
For any disjoint row and column sets, after erasing at most \(\tau n\) rows, a cross image of any given vector has norm at most \(C_\tau\) times its norm, with all channels.
This follows by applying the scalar bound separately at smaller fractions and taking the union of erasures.
These events will be used for deterministic implications only.

Fix a small \(s>0\).
Given a witness, some \(J\subset E\) of size at most \(2sn\) has
\[
                \tfrac12 s\kappa I_q
           \preceq\sum_{l\in J}u_l u_l^*\preceq 2s I_q .               \tag{4}
\]
Indeed sample each site independently with probability \(s\).
The expected squared Hilbert--Schmidt error from \(s\sum_{l\in E}u_l u_l^*\) is at most \(qL^2/n\) and the size bound holds with probability tending to one.
In counting choices only \(J\) is needed.

Write \(H=(I\cup J)^c\).
For fixed \(I,J\), freeze the diagonals, all edges meeting \(I\) and all edges within \(H\).
In particular \(M_{H,J^c}\) and \(V\) are fixed, while the cross between \(H,J\) has its original independent entries.
In the output on \(H\) project off the following spaces.

* The image \(M_{H,J^c}\pi_{J^c}V\).
* All high left singular spaces above three of the zero-diagonal inputs restricted to \(J^c\), projected onto \(H\) and taken in all channels, and all channels at sites with any diagonal above one in modulus.
* All channels on any further set of at most \(3\tau n\) sites in \(H\).

For the resulting projection \(P\), (1) and the preceding bounds give
\[
              \operatorname{rank}P\ge\delta n-q|J|-3q\tau n-o(n)
                       \ge\delta n/2,\qquad \|P M_{H,J^c}\|\le C
                                                                         \tag{5}
\]
for \(\tau,s\) small enough.
In particular the projected old term has norm at most \(C\gamma\).
The norm bound follows by removing the high part in each input before multiplying by the channel matrix.
Neither estimate requires a norm bound on the frozen columns before projection.

<a id="comparison"></a>
## Paying for a list of exponential size

Take a Euclidean \(\eta\)-net of the vectors on \(J\) satisfying (4) and the cap, with centers \(z\) there.
Its cardinality is at most \((C/\eta)^{2q|J|}\) by packing.
For fixed \(z\), the scaled rows \(\sqrt n(M_{H,J}z)_i\) are independent and centered with common complex covariance
\[
               \sum_j B_j\left(\sum_{l\in J} z_l z_l^*\right)B_j^*
                          \quad\text{between }c s I_q,\ C s I_q .
\]
The lower bound uses trivial joint kernel of the adjoints, uniform by compactness.
The real covariances can differ and can be singular.
Use independent real Gaussians \(g_i\) with these full real covariances and write \(g=(g_i)_{i\in H}\).
For each projection fixed by the frozen data and an erasure choice satisfying (5), the real covariance of \(P g\) has trace at least \(cs\delta n/2\) by the complex trace formula and norm at most \(C s\) by testing real parts.
Consequently at least \(c_\delta n\) eigenvalues are at least \(c_\delta s\), uniformly in \(s,L\), since the real dimension is at most \(2qn\).

Fix \(K>A+10\).
For some \(d>0\) independent of \(s,L\),
\[
                   \mathbb P\{\|P g\|\le d\sqrt{sn}\}
                                                    \le e^{-Kn}.       \tag{6}
\]
Indeed for any \(t>0\) an upper bound is
\(\exp(td^2 n)(1+2t c_\delta)^{-c_\delta n/2}\).
Choose \(t\) large, then \(d\) small.
Only projections satisfying the rank bound need be tested.

Use the [cross-row comparison](Yin_C_F0399_v1.md#cross) at accuracy \(d\sqrt s/4\).
For clarity, the scaled row summands are bounded by \(CL|W_{j,il}|\), with independent unordered entries in these rows.
By (L-off), outside \(o(n)\) deterministic rows, the summed second moments above any fixed positive cutoff tend uniformly to zero.
This follows by choosing a sufficiently slowly vanishing cutoff in (L-off) and discarding rows with more than the square root of the resulting average tail.
Thus the fixed-dimensional row comparison applies uniformly over the centers and choices of \(I,J\), with the actual real covariances and any fixed \(L\).
Use independent couplings at each row for a fixed center.
For large \(n\) the per-row error probability can be taken so small that the chance of more than \(\tau n\) failed or discarded rows is at most \(e^{-Kn}\), by the binomial bound.
This is a comparison for each fixed cross sum, under its unconditioned cross law given the frozen data.

If (2) holds, take the center within \(\eta\) and erase these failed rows and the clipped rows of the net error, allowing rounding within \(3\tau n\).
Then (5) and the projected equation give
\[
               \|P g\|/\sqrt n\le (1+C)\gamma+C_\tau\eta+d\sqrt s/4 .
\]
Take \(\gamma,\eta\) equal to a sufficiently small constant times \(s\), with the constant depending on \(\tau,d\), so that (6) applies.
For each fixed choice we have used the coupling to bound an event of the actual entries in which the projected cross sum for that center is small after some erasure.
The Gaussian estimate is unioned over all erasures, without conditioning on any of them.
The common input event is charged once outside the union.

Take first \(\tau\) small for (5), then \(K,d\) as above.
Take \(s\) sufficiently small for (5) and for the cost of the net to be below \(e^n\), possible since \(s\log(1/s)\to0\).
The list costs at most \(e^{An}\), and the choices of \(J\) and of the erased set cost at most \(4^n\) together.
This proves (2) with the claimed uniformity.
All tests are measurable by finite-dimensional subspace selection and norm inequalities, using a countable union of compact bounds for unrestricted vectors.

<a id="sites"></a>
## A consequence for relations with exceptional columns

The following precise instance will be useful.
Let \(P_i(t)\) be \(q\)-square matrices depending on a parameter of fixed real dimension in a ball of radius \(e^{C_1 n}\), with Lipschitz constant at most \(e^{C_1 n}\), where \(C_1>0\) is fixed.
They may depend on all diagonals.
For each \(I\) prescribe, using data frozen at \(I\), a subspace \(U_I\subset\mathbb C^{qn}\) of dimension at most \(C_2 |I|\), for a fixed \(C_2\).
Fix \(b>0\), \(\epsilon>0\), and use fixed \(\kappa,L\) as above.
For some \(\delta_0>0\), with probability tending to one the following holds simultaneously for all \(t\), sets \(I\) of at most \(\delta_0 n\) sites and vectors \(u\) satisfying the first line of (2) for some \(E\subset I^c\).
If
\[
          \|u\|\le e^{C_1 n},\qquad \|Mu\|\le e^{-bn},\qquad
          \operatorname{dist}\big((P_i(t)u_i)_{i=1}^n,U_I\big)
                                                      \le e^{-bn},
\]
then
\[
                    \#\{i:\|P_i(t)\|\ge e^{-bn/2}\}<\epsilon n .       \tag{7}
\]
Output erasure of the sites in \(I\) is allowed by adding the corresponding coordinates to \(U_I\) and increasing \(C_2\) by \(q\).
The same proof permits one prescribed family per \(I\) using that entry's frozen data.

Take a parameter mesh of size \(e^{-(2C_1+2b)n}\), costing \(e^{O(n)}\), and use every such \(I\).
For the nearest center \(t'\), the output distance is at most \(2e^{-bn}\) and the blocks change by at most \(e^{-2bn}\).
Set \(D=\pi_{U_I^\perp}\operatorname{diag}_i P_i(t')\) with orthogonal projection in the output.
If (7) fails, on the span of one top right vector per indicated site the unprojected map is bounded below by \(e^{-bn/2}/2\).
Imposing that its image be perpendicular to \(U_I\) costs at most \(C_2|I|\) dimensions.
Thus (3) fails at \(r=e^{-bn/2}/2\), \(\delta=\epsilon/2\) when \((C_2+q)\delta_0<\epsilon/2\) and \(n\) is large.
The residual and output tests in (3) hold for the fixed \(\gamma>0\) supplied after counting the list.
This proves (7).

## Current assessment

[Selected decision](#decision-constraints-reviewed)

## Assessment history

### Decision constraints-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:46 |
| status | open |
| reason | The proposed estimate tests the remaining cross rows after the entire image of a prescribed subspace is removed. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Frozen data](#statement) | Linear constraints at a linear dimension deficit, including the singular count formulation. |
| argument | [Test](#test) | Projection with unrestricted input on the frozen sites and selection of a disjoint cross group. |
| support | [Real covariance](#comparison) | Arbitrarily large fixed Gaussian exponent, errors, net size and conditioning. |
| support | [Exceptional columns](#sites) | Consequence for parameter-dependent local equations with a common output subspace. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization and truncation. |
| dependency | [Input estimates](Yin_C_F0408_v1.md#input) | Uniform high singular counts and clipped images on disjoint sets. |
| dependency | [Row comparison](Yin_C_F0399_v1.md#cross) | Independent coupling with the actual full real covariance, allowing degeneracy. |

### Decision constraints-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:52 |
| status | proved |
| reason | The independent cross block retains linear rank after projecting off the frozen image. Independent review confirms the probability estimate for exponential lists and the singular and site formulations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Frozen data](#statement) | Linear constraints at a linear dimension deficit, including the singular count formulation. |
| argument | [Test](#test) | Projection with unrestricted input on the frozen sites and selection of a disjoint cross group. |
| support | [Real covariance](#comparison) | Arbitrarily large fixed Gaussian exponent, errors, net size and conditioning. |
| support | [Exceptional columns](#sites) | Consequence for parameter-dependent local equations with a common output subspace. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization and truncation. |
| dependency | [Input estimates](Yin_C_F0408_v1.md#input) | Uniform high singular counts and clipped images on disjoint sets. |
| dependency | [Row comparison](Yin_C_F0399_v1.md#cross) | Independent coupling with the actual full real covariance, allowing degeneracy. |
| review | [Independent review](../audits/reviews/Yin_R_F0413_v1.md#finding) | Full argument through (7), including the real comparison, conditioning, the order of choices and the two variants. |
