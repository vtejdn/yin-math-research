---
author: Yin
---

# One scalar cancellation at the unscaled weight in the longer centered chain

<a id="statement"></a>
<a id="scalar"></a>
## Reduction at the original weight to a single scalar

Use the [positive weights and the long homogeneous model](Yin_C_F0821_v1.md#statement) for [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Keep \(X=W_1\), \(Z=W_3-W_4\), \(Y=\sum_{j=1}^{24}W_j-24 W_{25}\), the twenty-five independent letters with common \(p\asymp(\log n)/n\) and any coupling across sizes.
In the notation of (1)–(3) there, take the actual unscaled value \(R_1=D-CQ^\dagger B\).
We reduce its almost sure weak Brown limit to [one scalar condition](#single), retaining just one scalar even for a growing kernel.
The [example on deterministic tuples](#deterministic) tests how a vanishingly small change in the border can affect a positive fraction of the root measure.
A development agent for Yin obtained this argument on 27 December 2026 UTC.

We recall the [border notation](Yin_C_F0821_v1.md#reference) and the [identities (9)–(10)](Yin_C_F0821_v1.md#polynomial).
Write \(k=\dim\ker\Gamma\), choose a measurable orthonormal basis \(U\) of this kernel and put
\[
 K=\operatorname{col}(E_0U,0,0,0),\qquad
 V=\operatorname{col}(0,-XU,YXU,-ZYXU),\qquad L_t=K+tV .
\]
Here \(E_0\) inserts the first of five channels, and \(P=J^*\) extracts all eight denominator channels from the numerator.
Use
\[
  \mathcal A_t(z)=\begin{pmatrix}M_z&JL_t\\K^*P&0\end{pmatrix},
  \qquad P_t(z)=\det\mathcal A_t(z).
\]
The free lower bound for the four differences gives \(h=\tau\log(\Gamma(s)^*\Gamma(s))\) finite.
Use \(\mu\) for the Brown probability of the common free output.
The [previous condition (13)](Yin_C_F0821_v1.md#resonance) tests \(k\) eigenvalues.
The numbers (1)–(3) and (8)–(13) refer to those formulas in the positive weight argument.
The equations numbered (14)–(15) here have local numbering.

<a id="argument"></a>
### Removing the common mean from the left border

We give the additional argument since it uses the support of the terms after removing the common mean.
The scalar reduction does not use a conclusion for any exceptional positive weight.

Write \(\mathbf1\) for the all-ones vector, \(c_n=ap\), and set
\[
 \begin{split}
       \widehat X&=X+c_n\mathbf1\mathbf1^*,&
       \widehat V&=\operatorname{col}(0,-\widehat XU,
                                    Y\widehat XU,-ZY\widehat XU),\\
       b&=\mathbf1^*U,&
       f&=\operatorname{col}(0,\mathbf1,-Y\mathbf1,ZY\mathbf1).
 \end{split}
\]
Use the empty lists for zero kernel dimension.
Then \(V=\widehat V+c_n f b\).
The [graph argument](Yin_C_F0820_v1.md#columns) gave a common support of size at most \(2n^{1-\delta}\) for the columns of \(U\).
Thus the norm of the difference is
\[
          O\big(c_n\sqrt{n}\,n^{(1-\delta)/2}\big)
                                =O(n^{-\delta/2}\sqrt{\log n})=o(1).
\]
In particular \(L_1^*(K+\widehat V)=I_k+V^*\widehat V\) has least singular value at least \(1/2\) eventually for \(k>0\), and uniformly bounded norm.
With the old right border put
\[
          \widehat{\mathcal A}(z)=
          \begin{pmatrix}M_z&J(K+\widehat V)\\ K^*P&0\end{pmatrix},
              \qquad \widehat P(z)=\det\widehat{\mathcal A}(z).
\]
The same complementary determinant proof as in (9) gives degree \(n\) and leading coefficient of modulus \(\det_+(\Gamma^*\Gamma)|\det(I_k+V^*\widehat V)|\) eventually.
Its normalized log therefore tends to \(h\).
Let \(\widehat\nu\) be the root probability on those sizes.
We prove that
\[
          \widehat\nu\Longrightarrow\mu,\qquad
          \frac1n\log|\widehat P|\longrightarrow h+U_\mu
                  \quad\text{in every finite local }L^v,\ v\ge1,      \tag{14}
\]
almost surely.
It would not suffice to discard the small norm difference in the border when taking logarithms.

<a id="exposure"></a>
### Exposing the supports before the ordinary product

Use the [ordinary site construction](Yin_C_F0502_v1.md#ordinary) on all twenty-five colors, with its notation \(A_{\rm res}\) here for the reserved interval and \(m_n\) for the small size cutoff.
We detail a permitted enlargement of the initial omissions.
At each fixed stage use the same \(A_{\rm res}\) twice, first with a smaller cutoff \(m'_n\le m_n/16\) also a fixed positive fraction of \(n\) at that stage.
Take both fractions admissible in [the two ranges of the exterior test](Yin_C_F0416_v1.md#choice).
Start the stages late enough that
\[
            n^{1-\delta}(1+\log n)^4=o(m'_n)
\]
along the schedule and that both exterior estimates and their size and constant requirements hold with the summable schedule of the ordinary construction.
One may do this since the inequalities at each fixed stage hold for all sufficiently large sizes with the required failure bounds.

Choose the preliminary set \(T_0\) with size at most \(2m'_n\) as there, using the edges meeting \(A_{\rm res}\).
Almost surely eventually \(\ker\Gamma\) is supported on \(T_0\).
Indeed if \(x\in\ker\Gamma\) has \(l>0\) nonzero entries outside \(T_0\), then \(l\le2n^{1-\delta}\le m'_n\).
Use those \(l\) sites for \(E\) in [the exterior inequality (4)](Yin_C_F0502_v1.md#ordinary), with the first two stacked vectors \(x,-x\) and all others zero.
The exterior input vanishes and the tested output \((W_1-W_2)x\) vanishes everywhere.
The right side is strictly positive, a contradiction.

Reveal all edges touching \(T_0\) and compute the kernel of \(\Gamma\) on inputs supported there by solving the corresponding column equations on all rows.
Take its fixed measurable orthonormal basis, extended by zeros.
This agrees with \(U\) eventually if the same basis rule is used on the extended subspace.
Let \(S\) be the joint support of this basis.
In the union of the twenty-five success graphs reveal the edges meeting \(S\), then its closed neighborhood, then the closed neighborhood of that set.
The union graph has maximum degree \(O(\log n)\) eventually by the binomial upper bound, so the third closed neighborhood has size \(O(n^{1-\delta}(1+\log n)^3)\) eventually.
Here \(\widehat X\) is \(a\) times the first success adjacency matrix plus \(c_n I\).
The means cancel in \(Y\) and \(Z\).
Thus the revealed edges determine \(K,\widehat V\), supported on the third closed neighborhood.
Take the initial omissions \(T_*\) for the second construction to contain \(T_0\) and this neighborhood, of total size at most \(m_n/2\) eventually.

The initial enlargement in this second use is adaptive.
The following details justify both the exterior probability estimate and the subsequent conditional law.
In the [first-range proof](Yin_C_F0416_v1.md#choice) the estimates involving the actual sample hold simultaneously over all supports of size at most \(6m_n\).
The Gaussian combination contradiction on crossing \(m_n\) added sites uses only the initial bound \(m_n/2\), so the conclusion that an enlargement exists holds simultaneously over all such initial omissions.
The second range already holds for every final \(T\) of size at most \(2m_n\).
Use the first admissible enlargement for the first range, computed from \(T_*\) and the entries touching \(A_{\rm res}\), then expose all edges touching \(T\).
The adaptive stages preceding that choice inspect only edges incident to \(A_{\rm res}\) or to sites kept in \(T_*\).
At each step the next exposed set depends only on the past, so the unrevealed independent entries retain their original product law, by conditioning successively on the record.
For a completely specified procedure stop without further tests on oversize preliminary sets, an oversize revealed support or neighborhood, or a failed enlargement.
These stops occur only finitely often almost surely.
Compute the border from the restricted kernel even when its equality to the true kernel has not been tested.
This ensures that no conditioning on a kernel identity for the unseen entries is used.
The chosen border equals the desired one eventually on the original samples.
All eventual assertions here use the graph estimates, the two scheduled exterior tests and the deterministic choices just described.

For the probability \(p=7\log n/(64n)\), the [full first matching obstruction](Yin_C_F0821_v1.md#obstruction) holds almost surely eventually through all sizes with these enlarged omissions and the same Gaussian qualification.
The [isolation count](Yin_C_F0820_v1.md#isolation) guarantees a nonzero row \(b=\mathbf1^*U\) for any orthonormal kernel basis, since the kernel contains an isolated coordinate.
Every site in the support of \(U\) and every first-letter success neighbor of that support is omitted by this rule.
Hence \((XU)_i=-ap\,b\) on every remaining site.
With \(b,b^*\) replacing \(\mathbf1_k^*,\mathbf1_k\) respectively, the force limit is still strictly negative and the matching calculation is unchanged.
This last assertion concerns the modified choice of axes and does not require the absence of all first-letter successes on the isolated sites.

<a id="principal"></a>
### Ordinary comparison with an extra principal border

We spell out the changes to the [strict rank-one comparison](Yin_C_F0526_v1.md#strict), since its unmodified statement concerns a full affine pencil.
Use letter twenty-four, with coefficient of rank one, the column having entries one at the output and at the sixth denominator equation, and the row selecting the seventh denominator variable.
Its [phase energy](Yin_C_F0526_v1.md#statement) for unit phases \(\lambda_i\) is
\[
         n^{-2}\sum_{i\ne l}|\lambda_i+\lambda_l|^2
                      \ge 2-4/n .
\]
Use constant invertible channel changes normalizing this coefficient to the first coordinate unit and extend them by identity on the extra \(k\) coordinates.
These changes add the same scalar per site to the finite normalized log determinant and to the free log determinant with unnormalized channel trace.
In the argument below write \(\mathcal M\) for the changed full bordered matrix and \(M\) for the changed strict pencil.

Order the \(T\) coordinates and the \(k\) border coordinates together, calling their principal block \(H_0\).
On \(O=T^c\) the ordinary block is still \(M_{O,O}\).
The two cross blocks are \([M_{O,T}\ 0]\) and its opposite \(\operatorname{col}(M_{T,O},0)\), since both new border lists are supported on \(T\).
For \(H=H_0+\epsilon_n I\) make the [auxiliary principal change](Yin_C_F0509_v1.md#ordinary) and take the ordinary Schur complement \(L\) with this \(H\).
Choose deterministic \(0<\epsilon_n<1/n\) such that \(H\) is invertible over \(\mathbb C(z)\), the changed matrix is invertible there whenever \(\mathcal M\) is, and
\[
        \|L^{-1}-(\mathcal M^{-1})_{O,O}\|\le1
\]
off area \(1/n\) on \(|z|\le n\) on those sizes.
Indeed for each finite input the first determinant is monic in the change and the second has nonzero constant term when used.
The inverse convergence holds pointwise off the finite spectrum as the change tends to zero, hence in area on that disk.
At fixed \(n\) there are only finitely many input configurations, so a single choice works.

The following checks give the ordinary inverse estimates with this principal block.

* The Schur correction has both ranges in the sum of the \(W_{j,O,T}\) ranges tensored with channel space, using the adjoint range on the second side.
  It is determined by the revealed data.
  Thus the [visibility argument](Yin_C_F0502_v1.md#spread) applies by the two exterior estimates and [recovery uniform in the omissions](Yin_C_F0495_v1.md#statement).
  The [ordinary tail proof](Yin_C_F0502_v1.md#tail) uses those estimates for visibility with the same constants and the law of the independent entries off \(A_{\rm res}\cup T\) for reverse restoration.
  The latter law was verified above, and the uniform erasure tests in that proof impose no independence on the omissions.
  In particular for \(h_n=\lceil400\cdot9^2\log n\rceil\) the positive singular logarithms of \(L^{-1}\) beyond \(h_n\) have vanishing normalized excess as the threshold increases, off shrinking area, and the next logarithm is \(O((\log n)^2)\).
* For the [projection from the second index](Yin_C_F0524_v1.md#statement) and [isolated first index](Yin_C_F0525_v1.md#statement), use the same ordinary size \(9|O|\) and the changed \(H\) for their determinant scales.
  Every scaled minor \((\det H)\det L_{I',J'}\) is still a determinant bordered by the entire \(H\), of order at most \(9n+k\) and degree \(O(n)\) since all entries are affine in \(z\).
  The consecutive exterior norm estimates cancel the common \(|\det H|\), and the column and deleted-coordinate identities are identities for the ordinary matrix \(L\).
  Thus the [heights](Yin_C_F0524_v1.md#heights) and the scales in the [isolated comparison](Yin_C_F0525_v1.md#failure) retain their degree and norm bounds.
  The [source and recovery tests](Yin_C_F0523_v1.md#statement) involve only the ordinary residual and the correction ranges above.
  The available sites are selected after the exposure by the same small coordinate projections onto those ranges.
  In the [product comparison](Yin_C_F0524_v1.md#columns), use the independent candidate representation with the other colors and the candidates revealed, inspecting the necessary marks in the order of the adaptive procedure.
  Equivalently one may reveal these additional records after that procedure, since records on distinct edges are independent and the procedure used only actual entries on the exposed edges.
  The marks remaining on the available sites are independent and neither the block \(H\) nor either cross block changes.
  Thus the row and reflected column increments, their ordered comparisons and the subsequent recovery on the ordinary coordinates are unchanged.
  These are the uses of the principal block in both proofs.
  In particular the labels and scores can use the new determinants without assuming any estimate on \(H^{-1}\).

Consequently, as in [the projection step](Yin_C_F0526_v1.md#strict), there are level-independent ordinary spaces of total dimension \(o(n)\) such that the inverse \(L^{-1}\) compressed off those spaces has normalized positive log norm tending to zero in local area measure.
Indeed for each fixed \(\alpha>0\) the second-index bound gives \(2\alpha+o(1)\) when the first loss is below twice the second plus \(2\alpha n\).
Otherwise the energy rules out the phase exception and the isolated bound with tolerance \(\alpha/20\) gives \(\alpha/10\) for the leading term after the two projections.
The next \(h_n-1\) terms cost \(o(n)\) in positive log norm by the one-sided estimates, and the rest use the ordinary tail.
Take decreasing tolerances and dimension fractions on a countable compact exhaustion as in that proof.
Enlarge the two spaces by the omitted and border coordinates, with the transpose space conjugated on the input side.
For the resulting compression \(C_*\) of \(\mathcal M^{-1}\) the same normalized norm estimate holds by the inverse transfer above.
Also
\[
          \frac1n\sum_{j\le h_n}\log^+s_j^\downarrow(C_*)\rightarrow0
                       \quad\text{in local area measure}.
\]
Indeed, subtracting just the first projected singular term leaves norm at most \(h_n e^{n/(\log n)^2}+e^{O((\log n)^2)}+1\) by the one-sided estimate at each index \(2,\ldots,h_n\), the ordinary tail and inverse transfer.
This controls every singular value after the first by rank one and gives the displayed sum.

Apply the [prescribed minor estimate](Yin_C_F0508_v1.md#statement) with both matrices there equal to \(\mathcal M\) and these two spaces, whose dimensions sum to \(o(n)\).
Its normalized right side tends to zero for fixed regularization \(u\in(0,1]\) since the full matrix has bounded norm on compact sets eventually.
The regularized log determinant of \(\mathcal M\), normalized by \(n\), has the same limit as that for \(M\), by interlacing after zero padding, the fixed regularization and weak singular convergence.
These free regularized values tend to the free log determinant of \(M(s)\) with unnormalized channel trace as \(u\downarrow0\).
For \(g_u(C_*)/n=(2n)^{-1}\sum_j\log(1+u^2s_j(C_*)^2)\), the first \(h_n\) terms tend to zero in measure by the preceding estimate.
Beyond them use the ordinary vanishing excess and the fact that inverse transfer increases each singular value by at most one.
On the bounded part the summands tend uniformly to zero as \(u\downarrow0\), and the excess beyond any threshold \(A>0\) in the positive logarithms bounds the remaining error, by
\[
            \tfrac12\log(1+u^2x^2)
                 \le \tfrac12\log(1+u^2 e^{2A})+(\log^+x-A)^+ .
\]
Thus taking \(A\) large first, then \(u\) small, proves convergence in local area measure of the normalized log determinant of \(\mathcal M\) minus the normalized prescribed minor logarithm to the unregularized free value.
The algebraic part of the same estimate replaces that minor term by a scalar with error tending to zero in local \(L^1\), since the excluded spaces are level independent.
Undo the constant changes on both sides to obtain
\[
        n^{-1}\log|\widehat P|-a_n\longrightarrow h+U_\mu
                   \quad\text{in local area measure}
\]
for real scalars \(a_n\).
This suffices for weak convergence.
Indeed \(\widehat P\) has degree \(n\) and its normalized log equals the ordinary potential of \(\widehat\nu\) plus the normalized log of its leading coefficient.
Taking differences at two points of each disk cancels both scalars.
The [two-level potential test](Yin_C_F0510_v1.md#centering) gives weak convergence by the uniform centered disk norm bound and the distributional Laplacian.
The bounded border and leading coefficient limit give the ordinary upper estimate (10) for \(\widehat\nu\) by the same rank argument.
This yields ordinary convergence and proves (14).

<a id="single"></a>
### Exact cancellation needed for the unscaled spectrum

At almost every \(z\) put
\[
        \psi_n(z)=c_n b\,\pi_b\widehat{\mathcal A}(z)^{-1}
                             \binom{Jf}{0}.
\]
Here \(\pi_b\) still means the last \(k\) rows and \(b\) is the one row \(\mathbf1^*U\).
Use zero for this scalar at zero kernel dimension.
The only changed columns are the last \(k\), with update \(c_n\operatorname{col}(Jf,0)b\) there.
Therefore
\[
                  P_1(z)=\widehat P(z)(1+\psi_n(z)).
\]
By (14), the upper estimate (10) and the leading coefficient convergence in (9), \(n^{-1}\log^+|1+\psi_n|\rightarrow0\) in local area measure almost surely.
Hence (2) at the **original weight one** is equivalent, under each coupling on the preceding almost sure event, to
\[
       \operatorname{area}\{z\in D_m:|1+\psi_n(z)|<e^{-\epsilon n}\}
                               \longrightarrow0                        \tag{15}
\]
for every positive integer \(m\) and rational \(\epsilon>0\).
Indeed the logarithmic identity, the positive-part bound and (15) give ordinary potential convergence in local area measure, which suffices by the same centered kernel test.
Conversely weak convergence implies ordinary convergence by (10), and then (14) gives (15).
For an every-coupling criterion apply the two Borel–Cantelli implications as in (13), using arbitrary extensions on sizes where the auxiliary determinant vanishes identically.
Those sizes occur only finitely often almost surely under every coupling.
No estimate on the probability of the scalar cancellation in (15) is obtained here.

<a id="deterministic"></a>
## Exact scalar cancellation in the same pencil on deterministic tuples

We test the last inference at the specified scale \(c_n=ap\) for \(p=7\log n/(64n)\).
On a sequence of deterministic real symmetric zero-diagonal inputs of bounded norm, use exactly the pencils \(Q,M_z\) above and the actual Moore–Penrose operation (1).
We will have \(\|\Gamma^\dagger\|+\|Q^\dagger\|=O(1)\), \(k=4\), \(\widehat V=0\) and \(\|V\|=o(1)\).
For every fixed \(t\ge0\), \(t\ne1\), the eigenvalue probabilities tend to uniform probability on the unit circle.
At \(t=1\) a quarter of the mass goes instead to zero, with the exponential cancellation in (15) throughout any fixed smaller disk centered at zero.
This tests the deterministic comparison alone.
The input laws here are outside the independent centered Bernoulli model, so this gives no counterexample to its Brown limit.

Take \(n=4m\), \(m\ge3\), and use \(\mathbb R^m\otimes\mathbb R^4\).
In the first factor let \(f_1,f_2\) be the first two standard basis vectors and put \(u=(f_1+f_2)/\sqrt2\), \(P_\perp=I-uu^*\).
Choose an orthonormal basis \(e_1=u,e_2,\ldots,e_m\).
Use \(J_m e_1=0,\ J_m e_j=e_{j-1}\) for \(j>1\), and \(F_m e_j=e_{m+1-j}\).
In the second factor let \(T,H\) be the permutation matrices for translations by the two coordinate units of \((\mathbb Z/2)^2\).
They commute, and \(T,H,TH\) are symmetric involutions with zero diagonal fixing the unit vector \(v=\mathbf1_4/2\).

Define a symmetric zero-diagonal matrix \(X_0\) in the standard first-factor basis by
\[
        (X_0)_{12}=-2c_n,\qquad
           (X_0)_{1j}=(X_0)_{2j}=-c_n\quad (j>2)
\]
above the diagonal, with other upper entries zero.
Thus \(X_0 u=-\sqrt2 c_n\mathbf1_m\) and \(\|X_0\|=O(c_n\sqrt m)\).
Put
\[
  X=X_0\otimes\mathbf1_4\mathbf1_4^*,\qquad
  Y=I_m\otimes T,\qquad Z=P_\perp\otimes T .
\]
Set \(W_1=W_2=X,\ W_3=Z,\ W_4=W_5=W_6=0\), and take \(W_7=W_8\) as specified below.
Then \(\Gamma\) has just the block \(Z\), and \(U=u\otimes I_4\) is a kernel isometry.
In particular \(XU=-c_n\mathbf1_n\mathbf1_n^*U\), so \(\widehat V=0\) and the sparse reference determinant \(\widehat P\) is \(P_0\).
The bounds on the two Moore–Penrose inverses follow from the positive singular values of \(\Gamma\) all being one and the triangular range calculation in [the individual inverse bounds](Yin_C_F0820_v1.md#local).

For the remaining matrices put
\[
\begin{split}
     y&=4X_0 u,\qquad w=P_\perp y,\qquad
        \lambda=\|w\|,\qquad \rho=2\|y\|^2+\|w\|^2,\qquad
                  \theta=\lambda/(1+\rho),\\
     G&=J_m+\theta e_m u^*,\qquad
                       C_7^0=-G F_m .
\end{split}
\]
Here \(\lambda=4\sqrt2 c_n\sqrt{m-2}>0\), so \(\lambda\rightarrow0\), \(\log\lambda=o(m)\) and \(\rho\rightarrow0\).
The matrix \(C_7^0\) is symmetric since \(J_m F_m\) is symmetric in the \(e_j\) basis and \(e_m u^*F_m=e_m e_m^*\).
Choose a bounded real symmetric matrix \(C_8^0\) satisfying
\[
                    C_8^0 w=\lambda e_m+C_7^0(I+P_\perp)y .
\]
Indeed for \(a_0=w/\lambda\) and \(d_0\) the right side divided by \(\lambda\), take \(d_0a_0^*+a_0d_0^*-(a_0^*d_0)a_0a_0^*\).
The vector \(d_0\) is bounded since \(\|y\|/\lambda=\sqrt{m/(m-2)}\).

Set all letters from nine through twenty-five to zero except
\[
 \begin{split}
      W_{10}&=uu^*\otimes T,\qquad
      W_{15}=F_m\otimes TH,\qquad W_{16}=F_m\otimes H,\\
      W_{24}&=C_7^0\otimes H,\qquad W_{25}=C_8^0\otimes T .
 \end{split}
\]
Finally set
\[
           W_7=W_8=\tfrac12\left(
              Y+24W_{25}-\sum_{\substack{1\le j\le24\\ j\ne7,8}}W_j\right).
\]
This realizes the stated \(Y\) exactly and respects the zero diagonal and norm bounds.
On the three-dimensional orthogonal complement of \(v\) in the second factor the operator \(X\) vanishes.
All the letters preserve this decomposition.
In this complement the last three components of \(T_t B\), in order, are \(0,W_{16},0\) for every \(t\ge0\), since \(W_{15}=YW_{16}\) and \(W_{17}=0\).
The first five components make no contribution to \(C T_t B\).
Thus \(R_t\) on this complement consists of three copies of \(G\).

On the component with second factor \(v\), the three actions \(T,H,TH\) are the identity.
The last three components of \(V\) on the corresponding kernel coordinate are \(-y,y,-w\).
The left pairing \(L_1^*B\) on that coordinate is \(u^*\), since the contributions \(-y^*F_m\) and \(y^*F_m\) cancel.
The corrected source for \(Q\) is \(B-L_t(I_k+tV^*V)^{-1}L_1^* B\), and \(V^*V\) is \(\rho\) on this kernel coordinate.
Thus the eighth and seventh components of \(T_tB\), respectively, are
\[
              \frac{t w u^*}{1+t\rho},\qquad
                    F_m-\frac{t(I+P_\perp)y u^*}{1+t\rho}.
\]
Using the chosen \(C_8^0\) therefore gives
\[
       R_t\big|_{\mathbb C^m\otimes v}
            =J_m+\left(\theta-\frac{t\lambda}{1+t\rho}\right)e_m u^*
            =J_m+\frac{(1-t)\lambda}{(1+\rho)(1+t\rho)}e_m u^*
\]
under identification with the first factor.
For \(J_m+\alpha e_m u^*\) the monic characteristic polynomial is \(z^m-\alpha\) by a single cyclic traversal.
The nonzero coefficients here have logarithmic modulus \(o(m)\) for fixed \(t\), giving the asserted circle limits by equally spaced arguments.
At \(t=1\) the last component is nilpotent.

Finally \(\det(I_k+V^*V)=1+\rho\), since \(X\) kills the other three kernel coordinates.
The complementary determinant comparison in (9) yields, with its sign fixed by the same row and column order,
\[
                 1+\psi_n(z)=\frac{P_1(z)}{\widehat P(z)}
                              =(1+\rho)\frac{z^m}{z^m-\theta}.
\]
For each fixed \(0<r<1\), the right side has modulus at most \(2(1+\rho)r^m/\theta\) on \(|z|\le r\) eventually.
This is below \(e^{-\epsilon n}\) for every fixed \(0<\epsilon<-\frac14\log r\) eventually.
Thus (15) can fail at weight one even with the small norm of the common-mean correction, a reference border supported on eight sites and a uniformly bounded Moore–Penrose inverse.

## Current assessment

[Selected decision](#decision-scalar-cancellation-reviewed)

## Assessment history

### Decision scalar-cancellation-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:41 |
| status | open |
| reason | The adaptation of the strict comparison, single scalar criterion and deterministic obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scalar test](#statement) | Sparse auxiliary determinant limit and equivalence to absence of a common mean cancellation. |
| argument | [Mean term](#argument) | Exact factorization and scale of the low rank term. |
| argument | [Adaptive exposure](#exposure) | Enlarged omissions, product law and matching obstruction. |
| argument | [Principal border](#principal) | Unmodified ordinary equations with the augmented principal block, projections and absolute logarithmic limit. |
| argument | [Exact criterion](#single) | Fixed-coupling equivalence and the summability version. |
| support | [Deterministic example](#deterministic) | Cancellation at weight one can change one quarter of the mass in the same pencil outside the random model. |
| dependency | [positive weights and the long homogeneous model](Yin_C_F0821_v1.md#statement) | The chain, hypotheses, normalization and (1)–(3). |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations of a fixed realization. |
| dependency | [border notation](Yin_C_F0821_v1.md#reference) | Complementary space, kernel and leading coefficient notation. |
| dependency | [identities (9)–(10)](Yin_C_F0821_v1.md#polynomial) | Determinant factorization, ordinary upper bound and implications for the limits. |
| dependency | [previous condition (13)](Yin_C_F0821_v1.md#resonance) | Comparison with the previous test and every-coupling criterion. |
| dependency | [graph argument](Yin_C_F0820_v1.md#columns) | Small support, norm and degree bounds. |
| dependency | [the exterior inequality (4)](Yin_C_F0502_v1.md#ordinary) | Omissions, schedule and exterior inequalities for tested columns. |
| dependency | [first-range proof](Yin_C_F0416_v1.md#choice) | Simultaneous first-range choice from the initial omissions. |
| dependency | [full first matching obstruction](Yin_C_F0821_v1.md#obstruction) | Repetition of the Gaussian calculation with a nonzero row of the kernel basis. |
| dependency | [isolation count](Yin_C_F0820_v1.md#isolation) | Presence of at least one isolated coordinate eventually. |
| dependency | [the projection step](Yin_C_F0526_v1.md#strict) | Structure of the strict comparison and final compression. |
| dependency | [phase energy](Yin_C_F0526_v1.md#statement) | Energy hypothesis in the isolated comparison. |
| dependency | [auxiliary principal change](Yin_C_F0509_v1.md#ordinary) | Small change on principal coordinates. |
| dependency | [visibility argument](Yin_C_F0502_v1.md#spread) | Visibility for all corrections in the crossing range. |
| dependency | [recovery uniform in the omissions](Yin_C_F0495_v1.md#statement) | Partial recovery uniformly over omissions. |
| dependency | [ordinary tail proof](Yin_C_F0502_v1.md#tail) | Inverse tail beyond the logarithmic cutoff. |
| dependency | [projection from the second index](Yin_C_F0524_v1.md#statement) | One-sided projections from index two. |
| dependency | [isolated first index](Yin_C_F0525_v1.md#statement) | Projection on both sides at a first gap. |
| dependency | [heights](Yin_C_F0524_v1.md#heights) | Degree and height requirements for the enlarged determinants. |
| dependency | [isolated comparison](Yin_C_F0525_v1.md#failure) | Area and ordered comparison on the remaining disks. |
| dependency | [source and recovery tests](Yin_C_F0523_v1.md#statement) | Observation of ordinary responses at available sites. |
| dependency | [product comparison](Yin_C_F0524_v1.md#columns) | Comparison of the fixed channel increments. |
| dependency | [prescribed minor estimate](Yin_C_F0508_v1.md#statement) | Regularization with prescribed excluded spaces. |
| dependency | [two-level potential test](Yin_C_F0510_v1.md#centering) | Convergence after subtraction of a scalar. |
| dependency | [the individual inverse bounds](Yin_C_F0820_v1.md#local) | Range calculation on the deterministic tuple. |

### Decision scalar-cancellation-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:48 |
| status | proved |
| reason | Independent review verifies the exposure order, the strict comparison with both new lists on the omitted sites, and the leading coefficient limit. The resulting equivalence at weight one is pathwise on a full probability event. The deterministic example concerns the last inference only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scalar test](#statement) | Sparse auxiliary determinant limit and equivalence to absence of a common mean cancellation. |
| argument | [Mean term](#argument) | Exact factorization and scale of the low rank term. |
| argument | [Adaptive exposure](#exposure) | Enlarged omissions, product law and matching obstruction. |
| argument | [Principal border](#principal) | Unmodified ordinary equations with the augmented principal block, projections and absolute logarithmic limit. |
| argument | [Exact criterion](#single) | Fixed-coupling equivalence and the summability version. |
| support | [Deterministic example](#deterministic) | Cancellation at weight one can change one quarter of the mass in the same pencil outside the random model. |
| dependency | [positive weights and the long homogeneous model](Yin_C_F0821_v1.md#statement) | The chain, hypotheses, normalization and (1)–(3). |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations of a fixed realization. |
| dependency | [border notation](Yin_C_F0821_v1.md#reference) | Complementary space, kernel and leading coefficient notation. |
| dependency | [identities (9)–(10)](Yin_C_F0821_v1.md#polynomial) | Determinant factorization, ordinary upper bound and implications for the limits. |
| dependency | [previous condition (13)](Yin_C_F0821_v1.md#resonance) | Comparison with the previous test and every-coupling criterion. |
| dependency | [graph argument](Yin_C_F0820_v1.md#columns) | Small support, norm and degree bounds. |
| dependency | [Injectivity on the remaining columns](Yin_C_F0820_v1.md#singular) | Kernel support from (7) and the limiting product. |
| dependency | [Norm control](Yin_C_F0820_v1.md#volume) | Bounded norms for the input letters and the common mean correction. |
| dependency | [the exterior inequality (4)](Yin_C_F0502_v1.md#ordinary) | Omissions, schedule and exterior inequalities for tested columns. |
| dependency | [first-range proof](Yin_C_F0416_v1.md#choice) | Simultaneous first-range choice from the initial omissions. |
| dependency | [full first matching obstruction](Yin_C_F0821_v1.md#obstruction) | Repetition of the Gaussian calculation with a nonzero row of the kernel basis. |
| dependency | [isolation count](Yin_C_F0820_v1.md#isolation) | Presence of at least one isolated coordinate eventually. |
| dependency | [the projection step](Yin_C_F0526_v1.md#strict) | Structure of the strict comparison and final compression. |
| dependency | [phase energy](Yin_C_F0526_v1.md#statement) | Energy hypothesis in the isolated comparison. |
| dependency | [auxiliary principal change](Yin_C_F0509_v1.md#ordinary) | Small change on principal coordinates. |
| dependency | [visibility argument](Yin_C_F0502_v1.md#spread) | Visibility for all corrections in the crossing range. |
| dependency | [recovery uniform in the omissions](Yin_C_F0495_v1.md#statement) | Partial recovery uniformly over omissions. |
| dependency | [ordinary tail proof](Yin_C_F0502_v1.md#tail) | Inverse tail beyond the logarithmic cutoff. |
| dependency | [projection from the second index](Yin_C_F0524_v1.md#statement) | One-sided projections from index two. |
| dependency | [isolated first index](Yin_C_F0525_v1.md#statement) | Projection on both sides at a first gap. |
| dependency | [heights](Yin_C_F0524_v1.md#heights) | Degree and height requirements for the enlarged determinants. |
| dependency | [isolated comparison](Yin_C_F0525_v1.md#failure) | Area and ordered comparison on the remaining disks. |
| dependency | [source and recovery tests](Yin_C_F0523_v1.md#statement) | Observation of ordinary responses at available sites. |
| dependency | [product comparison](Yin_C_F0524_v1.md#columns) | Comparison of the fixed channel increments. |
| dependency | [prescribed minor estimate](Yin_C_F0508_v1.md#statement) | Regularization with prescribed excluded spaces. |
| dependency | [two-level potential test](Yin_C_F0510_v1.md#centering) | Convergence after subtraction of a scalar. |
| dependency | [the individual inverse bounds](Yin_C_F0820_v1.md#local) | Range calculation on the deterministic tuple. |
| review | [Independent review](../audits/reviews/Yin_R_F0826_v1.md#finding) | Independent review of the sparse border, one scalar condition at weight one and deterministic cancellation. |
