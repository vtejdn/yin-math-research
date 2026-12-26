---
author: Yin
---

# DoS: Nonnormal Moore–Penrose spectra on singular sizes

For the [rational Brown measure question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) I would test the inverse of the augmented pencil **only between the original numerator channels**.
The [determinant comparison](#criterion) leaves a sum of projected inverse logarithms on these channels even when the ordinary numerator is identically singular.
For a strictly expanding numerator the proposed cutoff is the nullity of the denominator plus \(O(\log n)\).
The [observation estimate](#recovery) explains why a scalar in these channels can suffice for recovery despite the two auxiliary pencils.
In the [odd alternating example](Yin_D_F0062.md#example), prescribing a full auxiliary matrix in the derivative argument is impossible, whereas prescribing its middle square and setting the rest to zero passes an exact rank test.
The [extra vanishing conditions](#vanishing) below also bypass a common affine factor that obstructs the original direction argument.
There is a quantitative argument for these two continuous colors using a fixed number of fresh columns.
The resulting [derivative test](#direct) compares a middle inverse column against a determinant ratio and tests its second exterior power by a ratio involving just one middle entry.
The quantitative estimate for the stated arrays and the selection of minors for this restricted prescription remain open.
These are exploratory arguments without independent verification.
This strategy test was developed for Yin on 2026-12-26.

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict uppers of second absolute moment \(1/n\), (L-off), (D-trunc) and any coupling across sizes.
Take fixed compatible affine pencils in the selfadjoint letters, with \(D,Q\) of orders \(m,q\), and put \(p=m+q\).
Write
\[
       M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
       R=D-CQ^\dagger B,\qquad J=\binom{0}{I},\qquad P=(0\ \ I).
\]
Here \(J\) inserts denominator **outputs** and \(P\) extracts denominator **inputs** in \(M_z\).
Write \(\mu_n\) for the eigenvalue probability of \(R(W)\) with mass \(1/(mn)\) per algebraic multiplicity.
At the free standard semicirculars \(s\) in a finite von Neumann algebra with faithful normal tracial state \(\tau\), assume \(Q(s)\) injective and write \(\mu\) for the Brown measure of the affiliated evaluation with \(\operatorname{tr}_m\otimes\tau\).
Use the [unrestricted strict comparison and assembly](../claims/Yin_C_F0592_v1.md#strict) on field-invertible sizes.
Its exact-domain conclusion leaves the singular sizes here.
The [singular and selfadjoint limits](../claims/Yin_C_F0477_v1.md#arrays) and the [independent additive case](../claims/Yin_C_F0478_v1.md#statement) do not require that input.

<a id="border"></a>
## Two inverses with the same middle block

At a finite sample let \(K=\ker Q,\ L=\ker Q^*\), with common dimension \(k=o(n)\) almost surely by the singular and rank limits.
Choose \(qn\)-by-\(k\) matrices \(U,V\) such that \(\pi_K U\) and \(V^*|_L\) are isomorphisms, with orthogonal projections throughout.
For \(E=UV^*\) the identity is
\[
                 Q^\dagger=Q^*(Q^* Q Q^*+E)^{-1}Q^*.                 \tag{1}
\]
The middle product \(Q Q^* Q\) would give the wrong orientation, already for \(Q=\mathrm i\).
Indeed \(Q^* Q Q^*\) maps \(L^\perp\) bijectively to \(K^\perp\), with its positive singular values the cubes of those of \(Q\).
For a right side in \(K^\perp\), applying \(\pi_K\) forces \(V^*u=0\) on the solution \(u\).
This proves injectivity for zero right side and fixes the \(L^\perp\) component for any right side in \(K^\perp\).
The outer \(Q^*\) ignores the \(L\) component, giving (1) by singular value decomposition.
For fixed \(k\) the axes may be chosen before the stars by independent Gaussian draws, simultaneously for all the finitely many corners of that nullity by conditioning on the arrays and candidate data.
This uses [selection of a common nullity](Yin_D_F0062.md#coefficient) only where the product argument is needed.

The affine matrix acting on \((r,c,u)\), with \(c=(x,y)\), is
\[
             H_E(z)=\begin{pmatrix}
                 Q^*&0&E\\
                 -J&M_z&0\\
                 0&-P&Q^*
             \end{pmatrix}.
\]
For zero auxiliary and denominator sources the equations give \(y=Q^*u,\ r=Bx+Qy\) and \((Q^* Q Q^*+E)u=-Q^* Bx\).
Thus \(\det H_E\) is a nonzero constant times \(\det(R-z)\), with the constant independent of \(z\).
In particular all ordinary complementary minor identities apply to \(H_E\).

For a second matrix choose a partial isometry \(F\) from \(K\) onto \(L\), zero on \(K^\perp\), and put
\[
         N_z=\begin{pmatrix} D-z&C\pi_{K^\perp}\\
                          \pi_{L^\perp}B&Q+F\end{pmatrix}.
\]
It satisfies \(\det N_z=\det(Q+F)\det(R-z)\) by orthogonal direct sums in the denominator.
For almost every \(z\),
\[
    G_z:=(H_E(z)^{-1})_{cc}=N_z^{-1}-P^*F^*J^*.                       \tag{2}
\]
Indeed a source \(b\) only in the middle rows of \(H_E\) gives \(r\in L,\ Pc\in K^\perp\) and \(\pi_{(JL)^\perp}M_z c=\pi_{(JL)^\perp}b\).
Every such \(c\) lifts uniquely, since \(Q^*u=Pc\) and \(V^*u=0\) determine \(u\), and \(Jr=M_zc-b\).
For \(N_z\) the same equation on \((P^*K)^\perp\) is supplemented by the inverse of \(F\) between the missing spaces, proving (2).
The middle inverse is independent of the border even at a singular denominator.
In particular \(\det H_E\) times each minor of \(G_z\) is a signed complementary minor of the affine lift with deletions **only in the middle**.

For singular value estimates there is a smaller bordered matrix.
Take isometries \(U_K,U_L\) onto \(K,L\) and write
\[
               A_z=\begin{pmatrix}M_z&J U_L\\ U_K^* P&0\end{pmatrix}.
\]
The two middle equations just used show that \(A_z\) is invertible for almost every \(z\) and its leading inverse block is \(G_z\).
These isometries can depend on the exterior sample, so this smaller representation is for the estimates only.

<a id="criterion"></a>
## A comparison using only these minors

Take the [ordinary sites](../claims/Yin_C_F0502_v1.md#ordinary) \(O=T^c\) for every block of a [strict flag](../claims/Yin_C_F0418_v6.md#generic) of \(M_z\).
The sites there are chosen independently of the coefficients.
Put
\[
  h=\sum_{\alpha\ {\rm noisy}}\lceil400 q_\alpha^2\log n\rceil,\qquad
  d_n=h+p|T|+k,\qquad
  J_d(A)=\sum_{j=1}^d\log^+s_j^\downarrow(A),
\]
with \(q_\alpha\) the block orders and zero padding in decreasing singular order.
Allow level-independent spaces \(X,Y\) in the middle channels, depending on the sample and of total dimension \(o(n)\), containing all axes on \(T\) and respectively \(P^*K,JL\).
For suitable real scalars \(a_n\) the proposed comparison is
\[
   \frac{\log|\det(R-z)|+J_{d_n}(\pi_{X^\perp}G_z|_{Y^\perp})}{n}
                     -a_n\longrightarrow m U_\mu(z),                 \tag{3}
\]
almost surely in every finite local \(L^v,\ v\ge1\), where \(U_\mu\) is the ordinary logarithmic potential.
No invertibility of any evaluated diagonal block of \(M_z\) is required.
When \(M_z\) itself is strictly expanding, one can take \(d_n=h+k\).

To see this, first work on regular compact sets of the flag.
In each noisy diagonal block on \(O\) lift its first \(\lceil400 q_\alpha^2\log n\rceil\) increasing singular values below one to one, choosing singular bases also at zero.
This gives an invertible block whose inverse has uniformly integrable positive singular logarithms with weight \(1/n\), off a base set of area tending to zero, by [the ordinary tail (2)–(3)](../claims/Yin_C_F0502_v1.md#statement) with zero correction.
Blocks without noise are scalar and bounded away from zero there.
The strictly upper blocks have uniformly integrable positive singular logarithms by [the sample estimate](../claims/Yin_C_F0393_v1.md#paths) at exponent \(1/2\) on the zero-diagonal inputs and the bounded diagonals on \(O\).
The inverse of the changed triangular matrix is a finite sum of fixed-length products of these factors.
Uniform integrability persists by
\[
  s^\downarrow_{i+j-1}(AB)\le s_i^\downarrow(A)s_j^\downarrow(B),
  \qquad
  s^\downarrow_{i+j-1}(A+B)\le s_i^\downarrow(A)+s_j^\downarrow(B).
\]
For the product restrict the input to the low subspace of \(B\) whose image lies in the low subspace of \(A\), at codimension at most \(i+j-2\).
For the sum intersect the low subspaces.
Taking \(i=j\) therefore bounds paired log tails by sums of the two log tails with fixed constants.
The channel changes and their inverses are uniformly bounded on the compact set.

Undoing the rank-\(\le h\) change costs at most \(h\) indices in the increasing singular list.
Going from \((M_z)_{O,O}\) to \(M_z\) costs at most \(p|T|\), since retaining the input subspace costs that codimension and dropping output rows can only decrease lengths.
Going from \(M_z\) to \(A_z\) by the same reasoning costs at most \(k\) further indices.
It follows that the positive singular logarithms of \(A_z^{-1}\) after \(d_n\) are uniformly integrable with the same qualifications, hence so are those of the compression in (3).

For a strictly expanding \(M_z\) first add \(\epsilon_n I\) on the \(T\) coordinates of \(M_z\) in \(A_z\).
As in [the principal approximation](../claims/Yin_C_F0509_v1.md#ordinary), choose deterministic positive \(\epsilon_n\) so the inverse of the changed \(A_z\) is within one of \(A_z^{-1}\) off vanishing area, eventually almost surely, and the changed principal block on \(T\) is invertible over the field.
Indeed the latter determinant is monic in the change and the changed full determinant is nonzero at change zero over the field.
Use measurable bases of the kernels, almost-everywhere continuity of the inverse at zero and bounded convergence at each size, taking the probability of area above \(1/n\) on the disk of radius \(n\) below \(n^{-3}\).
Eliminate the changed \(T\) block.
The \(O,O\) part of the resulting matrix is exactly the ordinary Schur complement of the changed \(M_z\), with a correction depending only on the allowed data and with both required ranges.
The additional \(k\) rows and columns may depend on all entries.
Apply the ordinary tail to the \(O,O\) part alone and then the \(k\)-index comparison to the full Schur complement.
Its inverse is the restriction of the changed full inverse to \(O\) and the additional coordinates.
Restricting further to \(O\) and adding an error of norm at most one preserves the tail bound for \(G_z|_{O,O}\), since \(\log^+(1+t)\le\log 2+\log^+t\).
This gives the cutoff \(h+k\) for the compression in (3).

Apply the [prescribed minor estimate](../claims/Yin_C_F0508_v1.md#statement) to \(N_z\) with reference matrix \((M_z)_{O,O}\) padded by zeros.
The required complementary block of the difference vanishes because the changes off \(T\) occur only on columns \(P^*K\) or rows \(JL\).
The positive log tails of the reference matrix are controlled as for the strictly upper blocks, and its weak singular limit is the free law of \(M_z(s)\) almost everywhere by [weak convergence](../claims/Yin_C_F0397_v1.md#weak), Fubini and the rank of the padding change.
Thus at fixed clip \(t>0\) the reference term divided by \(n\) tends to \(p\) times the free integral of \(\frac12\log(x^2+t^2)\).
On the compression the first \(d_n=o(n)\) terms of the inverse regularization differ from the indicated positive logs by at most \(d_n(1+|\log t|)\) in total.
The remaining normalized sum vanishes as \(t\downarrow0\) after the upper size limit by the tail just proved, as in [removing the regularization](../claims/Yin_C_F0509_v1.md#ordinary-limit).
The free limit is \(m U_\mu+q\,l(Q(s))\) by [the affiliated Schur identity](../claims/Yin_C_F0418_v6.md#generic), with normalized free log determinant \(l\).
The prescribed minor logarithm divided by \(n\) differs from a scalar by a vanishing local norm error since the spaces are constant in \(z\) and \(N_z\) is affine in \(z\).
Absorb also the free denominator term and \(\log|\det(Q+F)|/n\) into the scalar.
Exhaustion gives (3) in area measure and the [centered exponential bounds](../claims/Yin_C_F0508_v1.md#algebraic) give the asserted powers by the [fixed exponent criterion](../claims/Yin_C_F0506_v1.md#limit).

Consequently weak convergence is equivalent on these paths to vanishing local \(L^1\) oscillation of \(J_{d_n}/n\) in (3), for instance after subtracting its mean on the unit disk.
Indeed \(\log|\det(R-z)|/n=mU_{\mu_n}\), and the [centered kernel and Laplacian argument](../claims/Yin_C_F0510_v1.md#centering) gives both implications.
This isolates the needed estimates on the middle inverse without charging logarithms of \(Q^\dagger\) in the two outer channels.
The count \(d_n\) can be much larger than \(\log n\).
Even a subexponential bound on the norm of the compressed inverse need not control this sum.

<a id="recovery"></a>
## Recovery in the presence of the two outer pencils

Here is a proposed extension of [partial observation](../claims/Yin_C_F0495_v1.md#statement).
It addresses the recovery step of the [descending proof](../claims/Yin_C_F0571_v1.md#recovery).
Suppose first that \(M_z\) itself is strictly expanding away from finitely many levels.
Keep the ordinary restriction on \(O\) and put \(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T}\).
Write \(\mathcal J^a\) for \(a\) channel copies.
Use any fixed middle coordinate \(i\), observation fraction \(\eta>0\), exponent \(\alpha>0\) and arbitrarily small fixed dimension allowance \(\delta n\).
On regular compact sets off finitely many levels, almost surely eventually there is a level-independent space \(\mathcal S\) of dimension at most \(\delta n\).
For any \(A\subseteq O\) of at least \(\eta n\) sites and any space \(Z\subseteq\mathbb C^A\) there is a further level-independent space \(\mathcal V\) of dimension at most \(C n^\alpha\dim Z\) with
\[
 \operatorname{dist}\big((r,c,u),\mathcal S+\mathcal V\big)
 \le e^{C(\log n)^2}
 \left(
   \operatorname{dist}\big((H_0)_{O,O}(r,c,u),\mathcal J^{p+2q}\big)
          +\operatorname{dist}\big((c_{li})_{l\in A},Z\big)
 \right).                                                            \tag{4}
\]
All vectors here are on \(O\).
The same estimate applies to the transpose with the conjugated site space and exchanged ends.
The common space may use the whole sample.
In particular there is no assumption that a kernel is fixed before the exterior randomness.

One can arrange the border in (1) to lie in the allowed spaces, including after restriction to \(O\).
Choose a deterministic \(s_n=o(n)\) dominating \(k\) eventually almost surely, by the almost sure convergence \(k/n\to0\) and a slow choice of thresholds for its tail suprema.
Require \(T\) to include the first \(s_n\) sites in the [ordinary construction](../claims/Yin_C_F0502_v1.md#ordinary), starting each fixed-fraction stage late enough for this interval to fit its initial budget.
Use \(2q\) additional independent normalized GUE arrays with zero channel coefficients in that construction.
For each channel of \(U,V\), on rows after \(s_n\) take the first \(k\) columns of its own additional array and on the first \(s_n\) rows take independent complex Gaussian entries.
One may prepare all \(s_n\) columns at once before specifying \(k\).
The resulting axes have a joint density independently of the original arrays for each prescribed count.
Their restrictions to \(O\) are in \(\mathcal J^q\) by construction, and they use only additional data and entries touching the initial omission.
Thus restrictions of the border and images through omitted sites are allowed errors in (4).
This argument concerns the specified ranges, without any bound on the sizes of the corrections.

<a id="rows"></a>
### The part of a pencil determined by one scalar

For the proof use a general square tuple \(A_0,\ldots,A_g\) over \(F_0=\mathbb C(z)\) admitting one fixed finite matrix substitution invertible over \(F_0\).
Let \(a\) be a nonzero row over \(F_0\).
Take row spaces \(W,V\) over \(F_0\) of equal and smallest possible dimension with
\[
                 W A_j\subset V\quad(0\le j\le g),\qquad a\in V.
\]
Such pairs exist by taking the full spaces.
For any pair satisfying just the inclusions, \(\dim W\le\dim V\) by tensoring with the substitution.
With row bases \(W_*,V_*\) define \(L_j,b\) by
\[
                    W_* A_j=L_j V_*,\qquad a=b V_* .
\]
The tuple \(L_j\) is invertible at the same substitution by injectivity and equal dimensions.
It has no proper pair of equal dimensions containing \(b\) on the target side, by lifting such a pair in the two row bases.
The general assertion used here is the estimate (4) for \(V_* x\) on the left, with the original pencil on \(x\) and observation \(a x\) on the right, adjusting channel counts.

Use the finite row spaces in [the minimum construction](../claims/Yin_C_F0493_v1.md#minimum) and [saturation argument](../claims/Yin_C_F0493_v1.md#saturation) with the tuple \(L_j\) and the row \(b\).
For finite complex row spaces \(Q'\) over this function field write \(R(Q')=\{w:w L_j\in Q'\ \forall j\}\) and \(\partial Q'=\dim_{\mathbb C} Q'-\dim_{\mathbb C}R(Q')\).
Those arguments through [equation (6)](../claims/Yin_C_F0493_v1.md#noise) use only the finite invertible substitution, the scalar row and the rational field.
In their notation \(Q_m,R(Q_m)\) are increasing, \(\partial Q_m=b_*\), and their limiting \(F_0\)-spans have equal dimension, with \(b\) in the first.
Here \(m\) denotes their translate index only.
Both spans are full by minimality.
Recall that \(b_*\) is the minimum boundary among finite spaces containing \(U_* b\) for their fixed finite scalar space \(U_*\).
The same minimum holds for \(f U_* b\) with any nonzero \(f\in F_0\) by scaling.

There is a point to check when the noises have a common kernel.
Put
\[
  N_m=\sum_{j>0} R(Q_m)L_j,\qquad
  N_\infty=\sum_{j>0}F_0^{1\times l}L_j,\qquad
  K_\infty=\bigcap_{j>0}\ker L_j ,
\]
where \(l\) is the order of the \(L_j\).
The \(F_0\)-span of \(N_m\) is \(N_\infty\) for all large \(m\).
The functional \(b\) is injective on \(K_\infty\).
Indeed a nonzero \(v\in K_\infty\cap\ker b\) would give the proper equal pair of rows annihilating \(L_0v\) and \(v\), since \(L_0v\ne0\) by the substitution.
Thus \(\dim_{F_0}K_\infty\le1\).

For any fixed \(t\), and all sufficiently large \(m\), I obtain
\[
          W'\subset N_m,\quad \dim_{\mathbb C}(N_m/W')\le t
                     \quad\Longrightarrow\quad \partial W'\ge b_* .   \tag{5}
\]
If \(K_\infty=0\), one can fit a nonzero common multiple of \(U_* b\) inside \(W'\).
Indeed for any fixed finite list of rows in \(N_\infty\), clear denominators in a basis from some \(N_{m_0}\).
The resulting list and its successive translates by \(z\) through \(m-m_0\) all lie in \(N_m\), enlarging \(m_0\) initially to accommodate the cleared list.
This follows from \(zR(Q_j)\subset R(Q_{j+1})\).
Multiplying the list by one polynomial of degree at most \(m-m_0\) to land in \(W'\) costs at most \(t\) linear conditions per row, so a nonzero choice exists.

If \(\dim_{F_0} K_\infty=1\), choose a row \(\lambda\) with \(\lambda L_0-b\in N_\infty\) by matching on \(K_\infty\).
Apply the same list argument to a basis of \(U_*\) times each of \(\lambda L_0-b\) and \(\lambda L_j\) for \(j>0\).
Let \(f\ne0\) be the resulting common multiplier.
Then \(W''=W'+f U_* b\) gains \(\dim_{\mathbb C} U_*\) dimensions since \(b\notin N_\infty\).
The space \(R(W'')\) contains both \(R(W')\) and \(f U_*\lambda\), with zero intersection since \(\lambda L_0\notin N_\infty\).
Hence \(b_*\le\partial W''\le\partial W'\), proving (5).

In the [dual construction](../claims/Yin_C_F0493_v1.md#dual), \(K_m=\operatorname{ann}(N_m)\) is the common kernel of the finite noise maps.
Use (5) with \(W'=N_m\) to get injectivity of the finite drift on \(K_m\), since the dimension gain there is \(\partial N_m-b_*\ge0\).
For the weighted inequality there, the annihilator of \(E_0+K_m\) has codimension \(\dim E_0\) in \(N_m\).
Thus \(d_0\ge0\) whenever \(\dim E_0\le t\).
For larger \(\dim E_0\) use \(d_0\ge-b_*\) and \(d_1\ge\dim E_0/(g(h_*+1))\), with \(h_*\) the fixed dimension in the saturation argument.
Take \(t>g(h_*+1)b_*/\rho\) before \(m\), with \(0<\rho<\min(\eta/3,1/4)\).
The same positive bound for \(d_1\) when \(E_1\ne0\) follows from \(d_1\ge\dim E_1/h_*\).
This proves the weighted inequality without assuming a bounded dimension for \(K_m\).

<a id="reconstruct"></a>
### Reconstructing the coordinates omitted by the noise

Apply the [two-type estimate](../claims/Yin_C_F0494_v1.md#statement) with the [free omitted columns](../claims/Yin_C_F0495_v1.md#omissions) to the finite maps just obtained.
The [evaluation argument](../claims/Yin_C_F0495_v1.md#lift) up to its last left inverse recovers the evaluation on \(N_m\) off a set of at most \(\theta n\) sites depending on the observation sites, with error at most \(C n^2\) times the two discrepancies and an additional space of dimension \(C\dim Z\).
Indeed multiplication by \(W_*\) sends the original residual modulo \(\mathcal J\) to the \(L_j\) residual on \(x'=V_*x\), and the observed scalar is \(b x'\).
In the finite dual, projecting off \(K_m\) is restriction of evaluation to \(N_m\) up to a fixed linear isomorphism.
Since \(N_m\) spans \(N_\infty\) over \(F_0\), this recovers any fixed rational quotient of \(x'\) killing \(K_\infty\), with bounded channel maps away from a finite set on regular compacts.
For level independence take all constant channel matrix units applied to the error space, as in the evaluation argument.

Remove \(K_\infty\) from the domain and \(L_0 K_\infty\) from the target by passing to the two quotient spaces.
The substitution remains invertible on the quotient because the removed part is an isomorphism there.
Continue until the noise maps have zero common kernel or no channels remain.
At each step choose rational bases, giving a system of the form
\[
                 \begin{pmatrix} I & B(z,W)\\0&C(z,W)\end{pmatrix}
\]
after domain and target changes, with the first column group corresponding to the removed kernel and \(B,C\) affine in the letters.
If the initial kernel is zero keep the original system.
The final quotient is among those just recovered off the observation-dependent exceptional sites.
Its residual modulo the omitted ranges is bounded by the original one times a fixed constant.
For this quotient use [the common set](../claims/Yin_C_F0495_v1.md#exterior) and [iteration](../claims/Yin_C_F0495_v1.md#iteration).
They require only bounded coefficients and a bounded left inverse of the stacked noise maps, available after deleting finitely many levels.
This gives a common coordinate space on at most \(2\theta n\) sites, cost \(C n^\alpha\dim Z\) in other dimensions and precision \(e^{C(\log n)^2}\).
For the empty final quotient this step is vacuous.

Recover the removed groups in reverse order from their equations with identity coefficient.
For each such group add the corresponding copies of \(\mathcal J\) to the common space.
Apply to each existing space the finitely many channel matrix units tensored with \(I\) or an ordinary \(W_j\), retaining the original spaces as well.
This suffices for all levels, since the drift and noise coefficients and the basis changes are bounded on the regular compact set.
Each step costs a fixed dimension factor and \(O(1+n^3)\) in precision by the [ordinary norm bound](../claims/Yin_C_F0495_v1.md#exterior).
The number of steps is fixed.
Taking \(\theta\) sufficiently small yields the general assertion for \(V_*x\) since \(\dim\mathcal J=o(n)\).

<a id="middle"></a>
### Application to the middle coordinates

Use the general assertion on the first two equations of \(H_0\), ordered as
\[
                   \begin{pmatrix}M_z&-J\\0&Q^*\end{pmatrix}
                          \binom c r .
\]
There is an invertible substitution by [generic invertibility](../claims/Yin_C_F0418_v6.md#generic), using the same Hermitian tuple for \(Q^*\).
One may use \(p\) copies with the scalar observation \(\sum_{i=1}^p c^{(i)}_i\), setting all but one copy to zero for (4).
Project the two row spaces of the minimal pair onto the middle channels of all copies.
Their projected dimensions are equal, since the projected pair for \(M_z\) and the pair on the kernels of projection for \(Q^*\) each satisfy the dimension inequality by the substitution.
The target projection contains the trace row, so it is full by [strict expansion on copies](../claims/Yin_C_F0424_v1.md#amplification) applied to transposed coefficients.
Hence a rational combination of the recovered rows gives every middle channel up to rational combinations of \(r\).

On \(O\) the matrix \(Q_{O,O}^*\) has \(o(n)\) singular values below \(1/n\) almost surely by [weak singular convergence](../claims/Yin_C_F0477_v1.md#arrays), injectivity and the \(o(n)\) cost of deleting \(T\).
Use its inverse on singular directions of size at least \(1/n\), zero elsewhere.
The first equation puts \(r\) within \(n\) times the residual of a fixed space of dimension \(o(n)\), the sum of the discarded right singular space and the image of \(\mathcal J^q\) under this clipped inverse.
Include all its channel images in the common space to recover \(c\).
The last equation recovers \(u\) by the same clipped inverse applied to \(Pc\), with the same two exceptional spaces.
This proves the proposed (4) after reducing the initial dimension allowance by a fixed factor.
In particular the costs from the two outer equations are paid once regardless of how slowly \(k/n\) tends to zero.
This avoids multiplying an unknown \(o(n)\) by the factor \(n^\alpha\) for **each** set of observation sites.
For example, for \(c_O=(G_z)_{O,O}b\) take the full inverse of \(H_E\) on a middle source \(b\) extended by zero.
Its ordinary restriction satisfies (4) with first discrepancy at most \(\|b\|\), because the omitted columns and the restricted border both have the required ranges.
For a reducible \(M_z\) the minimal row argument still gives its specified quotient, but the trace projection need not be full.

<a id="trial"></a>
## Which derivatives can be prescribed in the odd example

Take the [two continuous alternating colors](Yin_D_F0062.md#example) at odd \(n\), with \(Q=W_1+W_2,\ D=W_1+\mathrm i W_2,\ B=C=I\).
Thus \(Q^*=Q\) and \(k=1\) almost surely.
Use the full matrix \(H_E\) in order \((r,x,y,u)\) and delete one physical site \(j\) in all four channels, without an additional ordinary Schur correction in this test.
Write \(A_E\) for the resulting matrix and \(A_0\) for the deletion without the border.
Here \(A_0\) is invertible for generic \(z\), since the remaining \(Q'\) is invertible almost surely and the remaining \(M'_z\) has nonzero leading determinant coefficient.
For independent Gaussian axes \(A_E\) is also invertible there, by the nonzero constant term in the axes.
Use all such levels.

The marked coefficient for \(W_1\) is \(I_4\).
On \(b\) disjoint nonempty changes of the star let \(v(y)\) be the column increment linear in \(y\in\mathbb C^b\), with row increment \(-v(y)^{\mathsf T}\).
At a second exterior site \(i\) the two linear maps of the [cofactor derivative test](../claims/Yin_C_F0570_v1.md#response) are
\[
        F_i^+(y)=-\pi_i A_E^{-1}(v(y)\otimes I_4),\qquad
        G_i^+(y)=(v(y)^{\mathsf T}\otimes I_4)A_E^{-1}\pi_i^{\mathsf T}
\]
with \(\pi_i\) extracting the four channels.
Since \(A_E^{-1}=A_0^{-1}+a d^{\mathsf T}\) by rank one and \(A_0^{-1}\) is lower block triangular, the first three coordinates of \(F_i^+(y)e_u\) lie in the line spanned by the first three coordinates of \(\pi_i a\).
This rules out even the single full surjection onto \(M_4(\mathbb C)\) at every \(i\), regardless of the number of directions.

The alternative is to prescribe **only the \(x,y\) square** and require zero in all other slots.
In [the derivative identity (5)](../claims/Yin_C_F0570_v1.md#response), prescribing a matrix unit \(e_a e_b^{\mathsf T}\) there for \(G_t^+\) and zero for \(F_t^+\) bounds the \((b,a)\) entry of \(U_s^0 A\) modulo the indicated space, with the same loss as in (4) there.
Here \(A\) denotes the cofactor gradient of that calculation.
Indeed the first trace becomes precisely this entry, the fourth vanishes and the two middle terms still have the original factors \(F_s^0,G_s^0\).
The other prescription gives the corresponding entries of \(A V_s^0\).
This requires a right inverse on the specified target subspace and leaves the full list of original factors in the quotient.

<a id="rank"></a>
### An exact test with arbitrary additional linear constraints

Fix \(s_0,M_0\ge0\), put \(l=s_0+9\), and take \(b\ge M_0+19l\) fixed.
Use boundedly many leaves per axis.
For all sufficiently large odd sizes, almost surely for generic \(z\), after deleting any \(M_0\) or fewer axes and imposing **any** \(s_0\) or fewer further linear conditions common to all second sites, the two middle squares can be prescribed independently with the other entries zero at all but at most \(s_0+8\) second sites outside the changed leaves.
This tests the order of choices in [the auxiliary prescription](../claims/Yin_C_F0571_v1.md#surjection).
It is a rank statement with no numerical cost bound.

Indeed kill the rank-one change in both maps by imposing
\[
       d^{\mathsf T}(v(y)\otimes I_4)=0,\qquad
                        (v(y)^{\mathsf T}\otimes I_4)a=0 .
\]
These are at most eight more conditions independent of \(i\).
Put \(S=(Q')^{-1},\ T=D'-S,\ R_\zeta=(T-\zeta I)^{-1}\), using primes on the exterior restrictions.
Both \(S,T\) are alternating.
The middle inverse of \(A_0\) is
\[
           (M'_z)^{-1}=\begin{pmatrix} R_z&-R_zS\\
                                 -SR_z&S+SR_z S\end{pmatrix}.
\]
The two diagonal end entries of \(A_0^{-1}\) are \(S\).
Its remaining potentially nonzero entries are the square on rows \(x,y,u\) and columns \(x,y,r\).
Multiplying both the rows and columns of this square by the signs \(1,-1,-1\) gives the nine matrices
\[
     Z_{ab}(z)=S^a R_z S^b+
                 \mathbf1_{\{a,b\ge1\}}S^{a+b-1},\qquad 0\le a,b\le2 ,
\]
where the second term is omitted when its indicator vanishes.
This follows by applying \(S P\) to the middle inverse on the left and \(J S\) on the right.
Transposition gives \(Z_{ab}(z)^{\mathsf T}=(-1)^{a+b+1}Z_{ba}(-z)\).
Consequently the two response maps are read from nineteen scalar forms per site,
\[
               e_i^{\mathsf T}B\,v(y),\qquad
               B\in\{S\}\cup\{Z_{ab}(z),Z_{ab}(-z):0\le a,b\le2\}.   \tag{6}
\]
Setting the \(S\) entry and all entries with \(a=2\) or \(b=2\) to zero leaves both middle squares free.

For any \(l\) second sites and any \(19l\) retained axes, the corresponding square of (6) is almost surely invertible for generic \(z\).
To test the determinant, complexify the alternating entries of the two exterior colors.
Then \(Q',D'\) are arbitrary alternating matrices by the invertible linear change from the colors, so \(S,T\) range over invertible alternating \(S\) and arbitrary alternating \(T\).
Fix \(z\ne0\).
The entries in (6) extend as analytic functions of \(S,T\) near zero, allowing singular \(S\) for the nonvanishing test since the invertible ones are dense in even order.

Assign nineteen axes to each of the \(l\) roots \(i\), selecting one leaf per assigned axis with nonzero weight.
Join the root to these leaves by paths with separate internal vertices, outside all roots and changed leaves.
Label the paths by the nineteen words
\[
                 S,\qquad S^a T^j S^b\quad
                         (0\le a,b\le2,\ j=1,2).
\]
On each edge put an independent formal variable in the indicated alternating matrix in the outward direction and its negative in reverse, setting every other entry to zero.
There is room since all counts are fixed.
In the expansion of the determinant take the coefficient using every edge exactly once.
The selected leaves are the only contributing leaves and a column can only be reached from its own root.
Every walk must have at least its path length, so the total degree forces every walk to use exactly that simple path.
The coefficient therefore factors, up to sign and the product of the nonzero leaf weights, into the determinants of the word coefficient tables at the roots.
The \(S\) row uses just its single-edge column.
Each other pair of rows with the same \(a,b\) uses the two columns with \(j=1,2\), after deleting that single-edge column.
From \(R_\zeta=-\sum_{j\ge0}T^j/\zeta^{j+1}\) these two rows are \((-z^{-2},-z^{-3})\) and \((-z^{-2},z^{-3})\).
The coefficient is nonzero.
Clearing denominators gives the test on the real parameters of the imaginary upper entries, since a polynomial vanishing there identically would vanish on the complexification.
The [joint densities for candidate choices](Yin_D_F0062.md#example) suffice before any restriction to success, with finitely many choices per size.

After imposing the extra conditions, the image on any \(l\) sites has codimension at most \(s_0+8<l\).
If the individual images at all those sites were proper, their product would have codimension at least \(l\).
This proves the assertion, allowing the exceptional sites to depend on the deletion and the constraints.
Quantitatively, if the least singular value of the joint map on \(l\) sites is \(\sigma>0\), at least one of the individual maps on the constrained domain has least row stretch at least \(\sigma/\sqrt l\).
Otherwise choose one unit row at each site violating that bound.
Their unconstrained pullbacks have minimum stretch at least \(\sigma\) by disjoint output supports.
Some unit combination annihilates the at most \(l-1\) removed domain directions, but its pullback then has norm strictly below \(\sigma\) by Cauchy–Schwarz.
This tests the conditioning needed if one uses the joint map on \(l\) sites.

<a id="continuous"></a>
### A quantitative alternative for the continuous example

For the same example a different argument gives a proposed bound on the prescription cost outside any fixed fraction of sites, with no bound assumed on the norm of the deleted inverse.
Use the [candidate weight lower bound](../claims/Yin_C_F0441_v1.md#statement), or take arbitrary disjoint sources \(v_1,\ldots,v_b\) of bounded support size and norms at least \(1/(3n)\), writing \(v(y)=\sum v_a y_a\).
In this test \(b\ge M_0+s_0+8+19\) suffices.
For each fixed \(\epsilon,\eta>0\), on compact sets off finitely many levels, almost surely eventually the pure middle prescription at the given sites has right inverse cost at most \(e^{\epsilon n}\) except at fewer than \(\eta n\) second sites.
Here the sites of failure may depend on the level, the sources and the common constraints.
Require the inverses in the formulas to exist.
The assertion is for the original arrays simultaneously in the data of the test, with no claim of such a bound after conditioning the exterior law on an arbitrary event.

To see this, organize the nineteen responses on a single source \(v\) as
\[
        r=S v,\qquad
        x_{\zeta a}=Z_{0a}(\zeta)v,\quad
        y_{\zeta a}=-Z_{1a}(\zeta)v,\quad
        u_{\zeta a}=-Z_{2a}(\zeta)v
        \qquad(\zeta=\pm z,\ 0\le a\le2).
\]
They satisfy
\[
 \begin{split}
       Q' r &=v,\\
       (D'-\zeta)x_{\zeta a}+y_{\zeta a}&=\mathbf1_{\{a=0\}}v,\\
       Q' y_{\zeta a}+x_{\zeta a}+\mathbf1_{\{a=2\}}r&=-\mathbf1_{\{a=1\}}v,\\
       Q' u_{\zeta a}-y_{\zeta a}&=0 .
 \end{split}                                                         \tag{7}
\]
These equations follow by multiplying (6) by \(Q'\) or \(T-\zeta\).
Write the operator as \(W'_1\otimes I_{19}+W'_2\otimes B_*+I\otimes A_*(z)\), with \(B_*\) diagonal, and the source as \(v\otimes f\).
The vector \(f\) is cyclic under \(A_*(z),B_*\) over \(\mathbb C(z)\).
Indeed a proper common invariant subspace containing \(f\) would also contain all site responses whenever the operator is invertible, by invariance and equality of dimensions on restriction.
This contradicts the preceding path test at one site with nineteen sources, since (7) is invertible for invertible \(Q',M'_z,M'_{-z}\) by successive elimination.
Thus finitely many words applied to \(f\) give a basis, with bounded inverse on the indicated compact sets after excluding finitely many zeros of a minor.

<a id="global"></a>
#### A lower bound before restricting to a single site

Let \(Y\) have \(n-1\) rows and \(d=19b\) columns, its row at \(i\) listing the nineteen responses to all \(b\) sources as a \(19\)-by-\(b\) matrix \(Y_i\) in a fixed order.
I first obtain
\[
                         s_{\min}(Y)\ge e^{-C(\log n)^2}.               \tag{8}
\]
Take any \(19\)-by-\(b\) matrix \(\beta\) of Hilbert–Schmidt norm one.
In copy \(t\) take the combination of the \(b\) solutions with coefficients from row \(t\) of \(\beta\).
The trace observation of the nineteen copies is \(Y\operatorname{vec}(\beta)\), with bilinear pairing.
Apply [the row argument](#rows) to these copies with this trace row.
The tuple admits an invertible substitution by taking the second letter zero and the first a sufficiently large scalar at one level.
The first noise is identity, so the two row spaces of the minimal pair coincide and are invariant under the remaining coefficient actions.
In particular they contain the trace row multiplied on the right by every repeated word in \(A_*,B_*\).
The recovered row basis \(V_*\) therefore satisfies
\[
            \|V_*(\beta_{\cdot a}\otimes f)\|\ge c\|\beta_{\cdot a}\|
\]
for every source index \(a\), by the basis of word images of \(f\) and boundedness of the rational row combinations on regular compact sets.

Omit the primary site and the union of the bounded source supports in the row argument.
This uses [the simultaneous omission and observation estimates](../claims/Yin_C_F0495_v1.md#omissions) on the original size \(n\), keeping the normalization \(1/\sqrt n\).
The residual outside the omissions is zero modulo their column ranges.
Use the observation on the entire remainder, or on any subset of at least \(n/2\) of those sites, with observation space zero.
Because the first noise is identity even after passing to the row pair, no noise kernel is removed in [reconstruction](#reconstruct).
Thus the recovered solution is bounded off a set of at most \(2\theta n\) further sites by \(e^{C(\log n)^2}\|Y\operatorname{vec}(\beta)\|\), with no other exceptional space.

Here the continuous bounded laws also give, simultaneously for every set \(F_1\) of at most \(3\theta n\) sites, a fixed positive lower bound on the minimum stretch of
\[
             [\,W_{1,F_1^c,F_1}\ \ W_{2,F_1^c,F_1}\,] .
\]
For detail, the norms of the two full matrices are bounded by a fixed constant except with exponentially small probability.
For a fixed complex unit vector the Hermitian quadratic form is a sum of independent symmetric real variables with sum of squared bounds \(O(1/n)\).
Use \(\cosh t\le e^{t^2/2}\) and exponential Markov, then a \(1/4\)-net of size at most \(9^{2n}\), choosing the constant sufficiently large and using the norm error at most half the operator norm.
For a unit column input to the displayed rectangle, each output coordinate multiplied by \(\sqrt n\) has second absolute moment one and bounded fourth absolute moment, by independence and the uniform fourth moments of the raw entries.
Cauchy–Schwarz gives a fixed positive probability of modulus above \(1/2\).
The rows are independent, so a fixed fraction exceed \(1/2\) except with exponentially small probability by the binomial bound.
On the norm event extend from a sufficiently fine fixed net in real dimension \(4|F_1|\).
The net and set counts cost \(\exp(O(\theta\log(1/\theta))n)\) by packing and the binomial estimate, allowing \(\theta\) sufficiently small.

Include the omitted sites and the further exceptions in \(F_1\), padding the recovered vector by zero at the primary site only.
Its equation outside \(F_1\) has zero source.
The displayed lower bound applied channel by channel controls the recovered vector on \(F_1\) by a constant times its norm outside \(F_1\), since the first coefficient is identity and the remaining ordinary operator has bounded norm.
On the exterior of the primary site its full equation has source of norm at least \(c/(3n)\) by disjointness and the bound on \(V_*(\beta_{\cdot a}\otimes f)\).
This proves (8) after increasing \(C\), even on any restriction retaining at least \(n/2\) sites off the omitted set.

<a id="density"></a>
#### Solving for fresh entries with an unrestricted polynomial image

For any isometry \(H:\mathbb C^{19}\to\mathbb C^b\) I claim that
\[
               s_{\min}(Y_i H)>e^{-\epsilon n/2}
                        \quad\text{off fewer than }\eta n\text{ sites}. \tag{9}
\]
The isometry may depend on all entries.
Choose \(d\) exterior sites \(J_1\) such that the square \(Y_{J_1}\) of rows has inverse norm at most \(n^{d/2} e^{C(\log n)^2}\).
Indeed apply Cauchy–Binet to an orthonormalization of the \(d\) columns and use (8), since the restriction of the orthonormalized matrix has norm at most one.
Let \(I_1\) be the remaining exterior sites.
For each possible choice expose all entries except the first-color rectangle \(W_{1,I_1,J_1}\).
The choice will be union bounded, without conditioning on (8) or the selection of the rows.

Denote the source in (7) over the \(b\) packets of columns by \(D_1\) and the repeated channel matrices by \(A_d,B_d\).
The exact row equations give
\[
 W_{1,I_1,J_1}=
 \left((D_1)_{I_1}- W_{1,I_1,I_1}Y_{I_1}
    - W_{2,I_1,I_1}Y_{I_1}B_d^{\mathsf T}
    - W_{2,I_1,J_1}Y_{J_1} B_d^{\mathsf T}
    - Y_{I_1}A_d^{\mathsf T}\right)Y_{J_1}^{-1}.                     \tag{10}
\]
If (9) fails, choose \(\lfloor\eta n/2\rfloor\) bad sites in \(I_1\).
Extend \(H\) to a unitary \(U_1\) on \(\mathbb C^b\) with these first nineteen columns.
In each \(Y_i U_1\) on the selected sites change the first nineteen columns by Hilbert–Schmidt norm at most \(e^{-\epsilon n/2}\) to make their determinant zero, by singular value decomposition.
Use the resulting matrices multiplied back by \(U_1^*\) in place of \(Y_{I_1}\).
The error in (10), even after scaling by \(-\mathrm i\sqrt n\), is \(o(1)\) in Hilbert–Schmidt norm by the bound on \(Y_{J_1}^{-1}\), bounded channel coefficients and the polynomial norm bounds of the inputs.
No upper bound on the unmodified \(Y\) is used.

The changed right side with this scaling belongs to the image of a polynomial map of fixed degree.
As variables allow the \(d|I_1|=N\) entries of the matrices before multiplying back, and independently allow the entries of the multiplying matrix, \(Y_{J_1}\), its inverse, the boundedly many source values and \(z\).
This costs \(N+O(1)\) complex variables with one homogeneous degree-nineteen determinant equation on each of \(\lfloor\eta n/2\rfloor\) disjoint coordinate blocks.
The map uses only exposed coefficients.
The scaled left side has \(N\) independent standard-variance uniform real coordinates.

The [complex volume estimate (3)](../claims/Yin_C_F0539_v1.md#volume) still holds for a polynomial image of bounded degree with the adjusted degree constant.
In its proof the graph embedding and lower volume need no linearity.
For a regular preimage of a coordinate projection use all the projected polynomial equations and the perturbed block equations together in the original \(s\) variables, a square system with nonsingular derivative.
If \(D\) bounds all degrees, add \(\lambda z_i^{D+1}\) to equation \(i\) in these variables.
Any finite set of regular preimages persists for small \(\lambda\), and reducing by total degree as there bounds the number by \((D+1)^s\).
Since \(s=O(N)\), this still costs only a constant to the power \(N\).
The uniform law on \([-\sqrt3,\sqrt3]^N\) has density bounded by another constant to the power \(N\) times the standard Gaussian density.
The dimension deficit is a fixed positive fraction of \(N\).
Thus (10) with the indicated approximation has probability at most \(e^{-A N}\) for any prescribed fixed \(A\) eventually, since the permissible tube radius is a fixed multiple of \(\sqrt N\).
Sum over the bad sets, source supports, primary site and \(J_1\), at cost \(\exp(O(n))\), choosing \(A\) sufficiently large.
This proves (9) on the common events used in (8).

Finally choose the columns of \(H\) in the surviving subspace after all deletions, common conditions and the eight border conditions.
Use (9) to prescribe the nineteen responses, with their fixed signs undone and the unwanted entries set to zero.
The loss is at most \(e^{\epsilon n}\) for large \(n\).
One can take a union over all allowed deletions at a correspondingly smaller site fraction since the number of axes is fixed.
The independent continuous rectangle in (10) is essential to this argument as written.
For atomic inputs even an exact polynomial dimension deficit need not give a comparably small probability.

<a id="vanishing"></a>
### Killing the unwanted terms before the derivative

There is a second obstruction to using the unchanged argument of [the direction test](../claims/Yin_C_F0522_v1.md#statement).
Write \(U',V'\) for the exterior restrictions of the two border columns.
With \(q(x)\) the actual exterior column of \(Q\) from the primary site, depending on the retained observation axes \(x\), the rank-one inverse formula gives
\[
        (F_i^0(x))_{r,u}
           =-\frac{(S U')_i}{c_*}\left(\overline{V_j}-(V')^* S q(x)\right),
    \qquad
        c_*=1+(V')^*(A_0^{-1})_{u,r}U' .
\]
Indeed the column being inverted has entries \(U'\overline{V_j}\) in slot \(r\) and \(q(x)\) in slot \(u\), and the \(r,u\) block of \(A_0^{-1}\) is zero.
The parenthesis is the pairing of \(V\) with the kernel vector having central coordinate one, hence is nonzero at every corner almost surely.
The multipliers are nonzero for every \(i\) at generic levels almost surely.
Thus every direction annihilating the [full original response space](../claims/Yin_C_F0570_v1.md#response) kills the **same nonzero affine form** in the Boolean coefficient space.
The hypothesis testing every unit functional of the directions fails, and the zero-coefficient functional does not kill that form.

Instead prescribe the two pure middle squares on the alternative member \(t\), and simultaneously require
\[
                  U_t^+(y)=u_0 f_t^+(y)=0,\qquad
                  V_t^+(y)=g_t^+(y)v_0=0                             \tag{11}
\]
in the notation of [the two resolvent identities](../claims/Yin_C_F0570_v1.md#response).
Then the second and third terms of (5) there vanish exactly.
One can take no observation axes \(x\), apply the derivative bound on \(y\) directly and obtain the specified middle entries of \(U_s^0 A\) and \(A V_s^0\) with **no quotient**.
The derivative lemma permits its further coordinate deletions, and the forms \(\Gamma_t\) which must vanish are common to all second sites.
The conditions (11) can depend on the second site and the chosen alternative.

For the continuous example the cost bound above still works for (11) with \(b\ge M_0+s_0+8+38\) for the following changes.
Use changes of the first letter supported on a bounded number \(k_0\) of edges of a second star, with increments from its [two-candidate data](../claims/Yin_C_F0441_v1.md#statement).
The bound on \(k_0\) can be fixed **after** \(b\).
On the subspace killing the rank-one change it suffices to add the nineteen conditions
\[
                 \left(\sum_{l\in L_i} w_{il}Y_l\right)y=0,            \tag{12}
\]
where \(L_i\) is the leaf set of this change, \(i\notin L_i\), and the \(w_{il}\) are the scalar increments.
Indeed both orientations in (6) use these same weights up to the reflection sign.

Here are the changes to the proof of (9).
Collect the common homogeneous constraints, including the eight border forms and the deletions, as the rows of a matrix \(C_0\) with \(s=s_0+8+M_0\) rows, padding by zero.
If at least \(\eta n\) sites have some choice of (12) for which \(Y_i\) on the constrained domain has least row stretch at most \(e^{-\epsilon n/2}\), select one such change per bad site.
Choose \(I_0\) of size \(\lfloor c n\rfloor\) among them disjoint from the union of their own selected leaf sets.
Indeed the undirected graph induced by the choices on the bad sites has average degree at most \(2k_0\) on every induced subgraph, so repeatedly removing a vertex of at most this degree and its neighbors gives such a set for sufficiently small \(c>0\).
Take \(c\) small enough also that \(I_0\) and its leaves use less than \(n/4\) sites.
Use the restricted form of (8) to choose \(J_1\) outside these sites and then the same exposure as in (10), keeping also the candidate data on the selected changed edges.
The latter entries are entirely outside the fresh rectangle.
The possible sets and choices of signed candidate differences will be union bounded, without conditioning on a failure.

For \(i\in I_0\) some unit row combination of \(Y_i\) is within \(e^{-\epsilon n/2}\) of the row span of \(C_0\) and the matrix in (12).
This is the orthogonal projection formula for restriction to the common kernel of the rows.
Choose a pivot coefficient of modulus at least \(1/\sqrt{19}\).
Up to changing the pivot row by at most \(\sqrt{19}e^{-\epsilon n/2}\), it is a linear combination of the other eighteen rows, the nineteen rows in (12) and the \(s\) common rows.
Substitute this formula directly in the polynomial image of (10), with the entries of \(C_0\) free.
The entries in (12) use only unmodified rows, so no coefficients multiplying the other rows need bounds.
For each pivot row this removes \(b\) complex variables at cost \(18+19+s<b\).
The other extra parameters cost \(O(1)\) altogether, and the map still has bounded degree.

The approximation in the scaled equation is now within \(e^{-\epsilon n/3}\) for large \(n\) by (8).
For this bounded real box the same volume argument gives a bound \(C^N\delta^{N-l}\) for distance below \(\delta\sqrt N\) to a polynomial image of \(l\) unrestricted complex variables, uniformly for \(0<\delta<1\).
Indeed its packing estimate is \(C_1^N\delta^{-l}\) and each real ball costs at most \((C_2\delta)^N\) by bounded density and the real ball volume.
Here \(N-l\ge\lfloor c n\rfloor-O(1)\), so taking \(\delta=e^{-\epsilon n/4}\) gives \(\exp(-c' n^2)\).
This pays for even the \(n^{O(n)}\) choices of the sets, signed differences and pivots, and gives the asserted cost after absorbing fixed coordinate factors.
The argument allows \(C_0\) to depend on the entire sample.
It gives good sites simultaneously for all the allowed comparison changes at such a site, on each member meeting the resulting test.

<a id="direct"></a>
### The determinant itself tests a middle column

There is a direct consequence with no estimate of the full deleted inverse.
Write \(s,t\) for the two members differing by a permitted second star, now using \(s\) only as a member label.
Keep the first site \(j\) and use the same primary borders at both members, with \(y=0\) a designated primary corner.
Write \(S_s(y)\) for the Schur complement of order four at \(j\) on member \(s\), and use \(P(S)=\det S\) in the derivative argument.
Assume the deleted matrices are invertible, \(H_E(s,0)\) is invertible, and (11) together with the pure middle prescription holds on \(t\) at the site of this change with cost \(K_0\) after the exclusions of [the derivative lemma](../claims/Yin_C_F0570_v1.md#response).
Then with \(G_s\) the middle inverse at corner zero one has
\[
   \max\left(
       \left\|\sum_{\ell\in L_i}w_{i\ell}(G_s)_{\ell,j}\right\|,
       \left\|\sum_{\ell\in L_i}w_{i\ell}(G_s)_{j,\ell}\right\|
        \right)
     \le C_b K_0
         \frac{\max_{y\in\{0,1\}^b}|\det H_E(s,y)|}
              {|\det H_E(s,0)|}.                                    \tag{13}
\]
Indeed the derivative bound with (11) controls the middle entries of \(u_0 f_s(0)\operatorname{adj}S_s(0)\) and \(\operatorname{adj}S_s(0)g_s(0)v_0\) by \(C_b K_0\max_y|\det S_s(y)|\).
Divide by \(|\det S_s(0)|\).
The off-diagonal inverse blocks at the primary site are exactly \(f_s(0)S_s(0)^{-1}\) and \(S_s(0)^{-1}g_s(0)\).
The marked coefficient is identity and the two changes have opposite scalar weights, giving the left side.
The common deleted determinant cancels in the ratio.
At one level it suffices to orient the primary cube toward a corner maximizing the determinant modulus, giving ratio one if the prescribed comparisons are available in that orientation.
Across levels one still needs controlled ratios on the retained sets and sufficiently many such columns on the same member to control the exterior powers in (3).

The same prescription can test the second exterior power without deleting any auxiliary slot.
For two middle indices \(a,b\) at \(j\) use the signed minor \(P(S)=\det S\,(S^{-1})_{ab}\).
At \(Z=S^{-1}\) its trace gradient is
\[
             \det S\big(Z_{ab}Z-Z e_b e_a^{\mathsf T}Z\big),
\]
by differentiating the determinant and inverse.
Thus (13) also holds for the first row sum there with each \((G_s)_{\ell,j}\) replaced by
\[
          g_{ab}(0)(G_s)_{\ell,j}
               -(G_s)_{\ell,j} e_b e_a^{\mathsf T}(G_s)_{j,j},
          \qquad  g_{ab}(y)=\big((G_{s,y})_{j,j}\big)_{ab},
\]
and with \(|g_{ab}(y)|\) inserted inside the maximum in the numerator on the right.
Here \(G_{s,y}\) uses the indicated primary corner, with the product at singular corners interpreted by its minor.
Indeed multiply the gradient on the left by \(f_s(0)\) and divide by \(\det S_s(0)\) as before.
For the other sum multiply on the right by \(g_s(0)\), the row response from the derivative lemma.
These are actual middle minors of order two and the numerator involves only middle minors of order one.
One still needs the site selections giving the appropriate lower bounds on the projected exterior coordinates.

<a id="cap"></a>
### A sufficient condition for replacing the density argument

For two alternating triangular arrays under the original assumptions the same implication (9) would follow on invertible exterior evaluations if the following condition were available for the response matrices.
Allow it only on the samples and levels of interest.
For arbitrarily small fixed \(\lambda>0\) require a set \(J_1\) of at most \(\lambda n\) exterior sites with
\[
        R=(Y_{J_1}^*Y_{J_1})^{1/2},\qquad
        \|R^{-1}\|\le e^{\epsilon n/4},\qquad
        \max_{i\in J_1}\|(Y_{J_1}R^{-1})_{i,:}\|\le C_\lambda/\sqrt n .
                                                                         \tag{14}
\]
The row norm here uses all \(19b\) coordinates.
Column normalization of just the \(b\) original solutions as vectors of \(19(n-1)\) entries does not give (14).

Indeed take the row equations before (10), multiply on the right by \(R^{-1}\) and scale by \(\sqrt n\).
The fresh term is \(\sqrt n W_{1,I_1,J_1}Y_{J_1}R^{-1}\).
In the old polynomial image allow \(R^{-1}\) and \(Y_{J_1}B_d^{\mathsf T}R^{-1}\) as free variables, at cost \(O(1)+d|J_1|\).
The change to singular site matrices still costs \(o(1)\), since the input norms grow at most polynomially almost surely for zero diagonals.
Approximate the isometry in (14) in Hilbert–Schmidt norm by a fixed mesh of radius \(\gamma\) within that class, costing at most \((1+2\sqrt d/\gamma)^{2d|J_1|}\) choices.
The [uniform leakage estimate](../claims/Yin_C_F0399_v1.md#proof) bounds the scaled error by \(C_\tau\gamma\sqrt n\) after deleting \(\tau n\) rows.
For each fixed mesh point the fresh rows are conditionally independent and have complex covariance \(I_d\).
The cap gives the [row coupling](../claims/Yin_C_F0399_v1.md#cross) at any fixed accuracy, deleting at most another \(\tau n\) rows except with failure at any fixed exponential rate by the binomial bound.
On the remaining rows the complex dimension deficit is at least \(\lfloor\eta n/2\rfloor-d(|J_1|+2\tau n)-O(1)\), since one can keep all the old variables and equations even when dropping rows of the image.
Use [the real covariance reduction](../claims/Yin_C_F0539_v1.md#gaussian) in the polynomial volume bound above.
First take \(\tau\) and an upper bound on \(\lambda\) sufficiently small for deficit at least \(\eta n/4\).
Take the exponential rate large enough for all set choices and an extra factor \(e^{2n}\), then \(\gamma\) and the coupling error small enough to fit the resulting tube radius.
Finally take \(\lambda\) small enough for log mesh cost below \(n\).
The constant \(C_\lambda\) enters only the eventual coupling accuracy.
The union includes all row deletions, without conditioning on a successful coupling or a chosen set \(J_1\).
This argument leaves (14) unproved for the actual nineteen coordinates.

<a id="limits"></a>
## What this leaves to test

I would first test how to pass from (13) to the required number of columns or to minors of the middle inverse on the same member.
The continuous test above gives a reason to consider this restriction even when the full test fails identically.
It uses an even invertible exterior denominator.
For discrete arrays a focused test is (14), including growth near a pole of one of the repeated \(Q'\) inverses.
It serves (9) alone and does not pay for the growing family of choices in (12).
For many defects a useful replacement must also work with the actual deleted pencil when its unbordered version is singular.
For orders higher than the single-column test, the [ordinary derivative argument](../claims/Yin_C_F0571_v1.md#comparison) requires comparisons of complementary minors at the relevant heights.
A low rank of the auxiliary response by itself supplies no such comparison.
In particular (4) starts only once the leaf observation is available and does not give the polynomial visibility of arbitrary full frames needed in the original prescription proof.
For a reducible numerator one must also identify enough observed quotients to control all moving blocks.
Finally the losses must be summed at the actual cutoff of (3) or that cutoff reduced, with summable failure at fixed tolerance to permit every coupling.
These limitations leave the general weak convergence question open and give no counterexample to it.

<a id="coordinates"></a>
## Comparing coordinate borders with moving kernels

The [positive product identity](../claims/Yin_C_F0614_v1.md#argument) permits a further test of these deletions.
Here we compare two coordinate minors on the same sample.
This is an exploratory alternative, including the last-site calculation from the fixed-law investigation of 2026-12-26.
The [reviewed fixed-law proof](../claims/Yin_C_F0614_v1.md#comparison) uses the singular products directly.

In (1) choose \(U,V\) to be coordinate isometries on lists \(I,J\) of \(k\) coordinates each.
Use \(A_E,H_E\) in the order of the [two affine matrices](../claims/Yin_C_F0599_v1.md#border).
Write \(U_K,U_L\) for isometries onto \(K,L\).
For \(P=A_0,H_0(z)\), at levels with \(R-z\) invertible, write \(P_E\) for the corresponding bordered matrix.
Then
\[
           |\det P_E|= d_+(P)\,
             |\det(U_K^*U)|\,|\det(V^*U_L)| ,                         \tag{15}
\]
where \(d_+(P)\) is the product over positive singular values.
Indeed the left and right kernels of \(P\) are exactly \(K,L\) in the first and last groups.
Use singular bases of \(P\).
A determinant term using fewer than \(k\) border columns vanishes by rank, and one using more vanishes by the rank of the border.
In the term using \(k\), all the other columns must come from the positive singular values.
The remaining determinant is that of \(U_K^*U V^*U_L\).
In the coordinate bases the same expansion shows that the bordered determinant equals up to sign the full minor deleting the specified rows and columns.
Thus the **same** coordinate lists optimize both moduli at every such level.
They also work at all other levels in the polynomial identity (8) of the cited calculation when transverse.
By Cauchy–Binet the squares of the first factor after \(d_+(P)\) sum to one over row lists, and likewise for the second over column lists, each in increasing order.
Consequently the optimal loss in the logarithm is at most \(\log\binom{qn}{k}=o(n)\) when \(k=o(n)\).

In the fixed-law case, consider the odd sizes and one nonshrunk level with a witness in the [odd test](../claims/Yin_C_F0614_v1.md#exceptional).
Use \(N\) for full size and \(W\) for the even prefix at its ambient normalization.
The [last-site lower bound](../claims/Yin_C_F0610_v1.md#statement) for each unbordered pencil gives an order-\((p'-k)\) minor of its last Schur complement of modulus at least \(N^{-C}\), where \(p'\) is its order in channels.
It extends to a full minor retaining all old rows and columns of modulus at least \(N^{-C}|\det P(W)|\).
The \(k\) deleted rows and columns must lie in the two kernel groups, since deletion restricts injectively on the two kernels and these have dimension \(k\).
By (15) one can use the best lists restricted to those groups at the last site for both comparisons.
Every such bordered determinant is bounded above by \(N^C|\det P(W)|\) eventually, since the prefix inverse and hence the final Schur complement have polynomial norms.
Alternatively one can use the numerator's own lower bound with the denominator's upper bound at that choice of border, and exchange the roles for the other inequality.
Triangularity cancels both copies of the adjoint determinant, giving the logarithmic error in (2) of the fixed-law theorem.

For triangular arrays the full coordinate choice in (15) can depend on all entries.
A maximizer at one sample need not be transverse after a change of stars.
The calculation alone does not give a predetermined coordinate set or a rate uniform over the needed product of alternatives.
