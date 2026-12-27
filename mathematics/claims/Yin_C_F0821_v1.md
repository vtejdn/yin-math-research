---
author: Yin
---

# Almost sure Brown convergence outside a set of row weights of Hausdorff dimension zero

<a id="statement"></a>
## Positive weights in the last three equations

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [longer centered example](Yin_C_F0804_v1.md#statement) with \(X=W_1\) and \(Z=W_3-W_4\).
The argument allows any homogeneous \(p=p_n\) with
\[
           0<c_-\le np/\log n\le c_+<\infty
\]
eventually, including \(p=7\log n/(64n)\).
Keep the twenty-five mutually independent real symmetric letters with zero diagonal and independent strict upper entries \(a(M-p)\), where \(M\) is Bernoulli of probability \(p\) and \(a=(np(1-p))^{-1/2}\).
These arrays satisfy (L-off) and (D-trunc) since \(a\rightarrow0\).
Take any coupling across sizes.

In the notation of that example put
\[
\begin{split}
 \Gamma&=\operatorname{col}_{j=1}^4(W_{2j-1}-W_{2j}),\qquad
 A=\begin{pmatrix}0&\Gamma^*\\ \Gamma&I_4\end{pmatrix},\qquad
 Y=\sum_{j=1}^{24} W_j-24 W_{25},\\
 Q&=\begin{pmatrix}
 A&E_0X&0&0\\ 0&I&Y&0\\ 0&0&I&Z\\ 0&0&0&I
 \end{pmatrix},\qquad
 M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
\end{split}
\]
where \(E_0\) inserts the first channel of \(A\), \(D=W_9\), \(B=\operatorname{col}_{j=10}^{17} W_j\) and \(C=[W_{18}\ \cdots\ W_{25}]\).
For a fixed \(t>0\) use the affine realization
\[
        S_t=\operatorname{diag}(I_5,t^{-1/2}I_3),\qquad
        R_t=D-C(S_tQ)^\dagger S_t B .                                  \tag{1}
\]
At the free standard semicirculars the denominator is boundedly invertible by the [four-difference lower bound](Yin_C_F0740_v1.md#pencil).
All the realizations have the same free value, with Brown probability denoted by \(\mu\) and scalar trace on the output channel.
At finite sizes let \(\nu_t\) give weight \(1/n\) per algebraic multiplicity to the eigenvalues of \(R_t\).
Write \(U_\nu(z)=\int\log|z-y|\,d\nu(y)\).

There is a deterministic \(E\subset (0,\infty)\) of Hausdorff dimension zero, depending only on the one-size laws, such that for each fixed \(t\notin E\) in this range, under **every** coupling almost surely
\[
          \nu_t\Longrightarrow\mu,\qquad
          U_{\nu_t}\longrightarrow U_\mu\quad
                    \text{in every finite local }L^v,\ v\ge1 .           \tag{2}
\]
This includes all singular samples and the actual Moore–Penrose convention in (1).
For **every** fixed \(t>0\), including \(t\in E\), both convergences in (2) hold in probability.
The mean probabilities converge weakly, and for each bounded disk \(D_*\), \(1\le v<\infty\), \(0<r<\infty\),
\[
             \mathbb E\|U_{\nu_t}-U_\mu\|_{L^v(D_*)}^r\longrightarrow0 .
\]
This holds for the ordinary potentials and hence also after centering each by its unit disk mean.
At \(t=1\) one recovers exactly the specified unscaled realization.
Below we give the [remaining test](#resonance) at every fixed positive weight, without discarding parameters there.

We use the [kernel and volume estimates](Yin_C_F0820_v1.md#statement) for these same letters.
With \(k=\dim\ker\Gamma\), for some fixed \(\delta>0\), almost surely \(k\le2n^{1-\delta}\) eventually, the letter norms are bounded eventually, and
\[
           \frac1n\log\det_+(\Gamma^*\Gamma)
             \ \longrightarrow\ h=\tau\log(\Gamma(s)^*\Gamma(s)).        \tag{3}
\]
The product omits zeros and an empty product is one.
Here \(s\) denotes the free tuple and \(\tau\) its trace.
A development agent prepared the argument for the exceptional set and the weight test for Yin on 27 December 2026 UTC.

<a id="argument"></a>
<a id="reference"></a>
## A reference equation with the correct limiting probability

Let \(U\) have orthonormal columns spanning \(\ker\Gamma\), chosen by a fixed measurable rule.
Write \(P\) for the extraction of the eight denominator channels in the numerator and \(J=P^*\).
Let \(F\) insert the five channels of \(A\) in the denominator.
Put
\[
  K=F E_0 U,\qquad
  V=\operatorname{col}(0,-XU,YXU,-ZYXU),\qquad L_t=K+t V .
\]
In this part \(V\) denotes the kernel contribution in the last three channels.
The right kernel of \(Q\) has basis \(K\), and its left kernel has basis \(L_1\) by triangular substitution and \(\ker A=E_0\ker\Gamma\).
For \(t\ge0\) the matrix
\[
              L_1^* L_t=I_k+t V^*V
\]
is invertible.
For a source \(b\) on the denominator define \(T_t b=y\) by
\[
                y\perp\operatorname{ran} K,\qquad
                         Qy-b\in\operatorname{ran} L_t .
\]
Indeed the unique correction to \(b\) into \(\operatorname{ran}Q\) follows by applying \(L_1^*\), and then \(Q\) restricts to a bijection from the orthogonal complement of its kernel to its range.
For \(t>0\) this map is \((S_t Q)^\dagger S_t\), since the normal equation requires \(S_t^*S_t(Qy-b)\in\ker Q^*\).
Define \(R_0=D-C T_0 B\), and use \(\nu_0\) for its eigenvalue probability.

We show
\[
                            \nu_0\Longrightarrow\mu                    \tag{8}
\]
almost surely.
The reference is itself an actual Moore–Penrose realization on a larger affine denominator.
Use
\[
     N=\begin{pmatrix}
              A&0&0\\ -F&Q&0\\0&-F^*&A
        \end{pmatrix},\qquad
        B'=\operatorname{col}(0,B,0),\qquad C'=[0\ C\ 0].
\]
For source \((0,b,0)\), write the unknowns as \((r,y,u)\).
Then \(r=E_0 U c\) for a column \(c\), the middle equation is \(Qy=b+Kc\), and the last equation \(Au=F^*y\) has a solution precisely when \(K^*y=0\).
Thus the system is consistent, \(y=T_0 b\), and setting \(b=0\) shows \(\ker N\) consists of the last copies of \(\ker A\).
The first copies of \(\ker A\) lie in \(\ker N^*\) and exhaust it by dimension.
In particular \(R_0=D-C'N^\dagger B'\).
At the free tuple \(N\) is invertible and the middle inverse block is \(Q(s)^{-1}\).

Apply the [joint result with fixed kernel conditions](Yin_C_F0649_v1.md#stable).
Indeed the full numerator for \(N\) has a triangular flag with diagonal groups \(A,M_z,A\), after ordering the physical groups with the output in the middle.
The first and last groups have constant strict factors by refining their fixed complex tuples, which admit an invertible substitution by taking one difference nonzero and the others zero.
The middle \(M_z\) is strictly expanding and nonconstant by the [first row and first column argument](Yin_C_F0804_v1.md#statement).
For [separation](Yin_C_F0647_v1.md#statement), no simultaneous equivalence to the transpose with all signs positive is possible.
Such an equivalence on the noises would send each first row unit to the corresponding first column unit, impossible under invertible left and right changes since the former have the same image line and the latter have distinct image lines.
If a sign is negative, the real entry pseudovariances equal one and the corresponding contribution to the separation sum alone is
\[
             n^{-2}\sum_{i\ne l}(1+\operatorname{Re}(\bar\lambda_i\lambda_l))
                      =1-2/n+n^{-2}\big|\textstyle\sum_i\lambda_i\big|^2
\]
for unit phases.
Choose letter twenty-four.
It occurs on the enlarged numerator only on \(M_z\), with nonzero coefficient, so the entire rank equals its rank on the only nonconstant block of multiplicity one.
The coefficient of this letter in \(N\) and its adjoint kill the right and left kernels respectively at every site by the outer support just proved.
All conditions of the cited result hold, giving (8).
This argument for (8) needs neither (3) nor a coordinate description of \(\ker\Gamma\).

<a id="polynomial"></a>
## A polynomial of degree at most the kernel dimension

Use the square matrix and its determinant
\[
     \mathcal A_t(z)=\begin{pmatrix}M_z&J L_t\\ K^*P&0\end{pmatrix},
                    \qquad P_t(z)=\det\mathcal A_t(z).
\]
Here \(t\) can be complex in the polynomial, and its degree there is at most \(k\).
For \(t\ge0\),
\[
   |P_t(z)|=
       \det_+(\Gamma^*\Gamma)\det(I_k+tV^*V)\,
                                 |\det(R_t-z)| .                      \tag{9}
\]
Indeed the complementary square obtained by deleting the \(n\) original output rows and columns is invertible by the defining equations of \(T_t\).
The Schur complement is \(R_t-z\).
At \(t=0\) its complementary determinant has modulus \(\det_+(\Gamma^*\Gamma)\), since the last three identity slots can be eliminated, leaving \(A\) bordered by the isometry \(E_0U\) and its adjoint.
The border exchanges the kernel and the extra space.
On the orthogonal complement of that kernel one eliminates the four identities in \(A\), obtaining the negative of \(\Gamma^*\Gamma\) restricted to \((\ker\Gamma)^\perp\).
For arbitrary \(t\) the new border columns equal the old ones multiplied by \(I_k+tV^*V\) modulo columns \(\operatorname{col}(Qy,K^*y)\) with \(K^*y=0\).
This follows by applying \(L_1^*\) to the top difference and then solving in the orthogonal complement of \(\ker Q\).
It gives the stated multiplier.

The norm of \(V\) is bounded almost surely eventually.
By (3) and \(k=o(n)\), the first two factors in (9) have combined normalized log \(h+o(1)\), uniformly on bounded nonnegative \(t\).
Also for every finite \(T\), almost surely
\[
       \limsup_n\sup_{0\le t\le T} U_{\nu_t}(z)\le U_\mu(z)
                                   \quad\text{for almost every }z .   \tag{10}
\]
Indeed on bounded \(z,t\), \(\mathcal A_t(z)\) has bounded norm eventually, and differs from \(M_z\) padded by \(k\) zeros by rank at most \(2k\).
Apply the [weak singular limit](Yin_C_F0477_v1.md#arrays) for \(M_z\) and truncate the singular logarithm below at a fixed negative threshold.
The normalized trace of this truncation changes by \(o(1)\) uniformly in \(t\), by interlacing.
Removing the truncation bounds the limsup of \(n^{-1}\log|P_t|\) by the free log determinant with unnormalized channel trace.
The [free Schur identity](Yin_C_F0394_v1.md#proof) gives that value as \(h+U_\mu(z)\), eliminating first \(Q(s)\), whose log determinant in turn comes from \(-\Gamma(s)^*\Gamma(s)\) and the identity slots.
This proves (10) by (9).
The uniform norm bound and (9) also give a uniform upper bound for the potentials on each bounded disk, including the reference.

In particular (8) implies convergence of the **ordinary** potentials \(U_{\nu_0}\rightarrow U_\mu\) in every finite local \(L^v\).
More generally for any sequence of bounded nonnegative weights on a path with the preceding conclusions, weak convergence to \(\mu\) implies that same ordinary convergence.
To see this put \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\).
The [continuous centered kernel](Yin_C_F0510_v1.md#centering) gives convergence of \(U_\nu-\ell(\nu)\) in those norms under weak convergence.
The free positive log moment is finite since the free value is bounded.
Lower semicontinuity gives \(\liminf\ell(\nu)\ge\ell(\mu)\).
From any subsequence extract a further one with the centered convergence almost everywhere on the unit disk.
At a point there with finite limit and (10), the ordinary upper estimate gives \(\limsup\ell(\nu)\le\ell(\mu)\) on that further subsequence.
This proves ordinary convergence.
Even without weak convergence the upper bound on the unit disk and the uniform disk norm bound for the centered kernel bound \(\ell(\nu)\) uniformly, by integrating there.
Thus on every disk the ordinary potentials have bounded \(L^v\) norms for each finite \(v\), uniformly over these weights eventually on the path.

<a id="resonance"></a>
## The remaining test at a specified weight

Write \(\pi_b\) for the last \(k\) rows and on the complement of the finite reference spectrum form the \(k\)-square matrix
\[
        T(z)=\pi_b\mathcal A_0(z)^{-1}
                    \binom{JV}{0},\qquad
          \frac{P_t(z)}{P_0(z)}=\det(I_k+tT(z)).                        \tag{11}
\]
The ratio identity is the rectangular determinant identity applied to the changed border columns.
The following test uses the eigenvalues \(\eta_j(z)\) of \(T(z)\) with algebraic multiplicity, at the same sample and level.
For every bounded disk, almost surely
\[
       \frac1n\sum_{j=1}^k\log^+|\eta_j(z)|\longrightarrow0
                            \quad\text{in area measure}.              \tag{12}
\]
Consequently on these paths, for a specified \(t>0\) the weak limit in (2) is equivalent to
\[
        \frac1n\sum_{j=1}^k\log^-|1+t\eta_j(z)|\longrightarrow0
                           \quad\text{in area measure on every disk}. \tag{13}
\]
Use \(\log^+x=\max(\log x,0)\), \(\log^-x=\max(-\log x,0)\).
When \(k=0\) these sums vanish.

To verify (12), take complex \(|w|=1\) in the bordered matrix.
The same interlacing argument as in (10), before use of (9), gives
\[
         \limsup_n\sup_{|w|=1}\frac1n\log|P_w(z)|
                          \le h+U_\mu(z)
\]
almost everywhere.
The circle mean of \(\log|P_w(z)/P_0(z)|\) is \(\sum_j\log^+|\eta_j(z)|\) by (11) and the circle mean of the logarithm of a linear factor.
The reference term \(n^{-1}\log|P_0|\) tends to \(h+U_\mu\) in local area measure by (3), (9) and the ordinary convergence.
This proves (12), for example by extracting a further almost everywhere convergent subsequence for the reference on each disk.
Now
\[
      \log^+|1+t\eta_j|\le\log(1+t)+\log^+|\eta_j|.
\]
Thus (12) and (9)–(11) show that (13) is equivalent to ordinary potential convergence in local area measure.
The uniform bounds in higher disk norms upgrade this to all finite local powers.
Convergence in local \(L^1\) implies weak convergence by the distributional Laplacian and the unit mass of the limit, as in the [potential argument](Yin_C_F0510_v1.md#centering).
The converse follows from (10) as just shown.

In particular for the specified parameter \(t=1\), only eigenvalues within \(e^{-n^{\delta/2}}\) of \(-1\) need be retained in (13), since the cost of the others is at most \(k n^{\delta/2}/n\rightarrow0\).
For a conclusion under every coupling one needs exactly summability of the single-size probabilities that the area where the retained normalized sum exceeds \(\epsilon\) in the disk of radius \(m\) exceeds \(\epsilon\), for each positive rational \(\epsilon\) and positive integer \(m\).
Sufficiency follows by the first Borel–Cantelli lemma, necessity by the second on the independent coupling of sizes.
All quantities are measurable, using the finite input sample spaces, measurable isometries, and the eigenvalue multisets of rational matrices outside finitely many levels.

<a id="exceptional"></a>
## A deterministic exceptional set

For each positive integer \(m\), let \(D_m\) be the disk of radius \(m\).
For fixed \(\epsilon>0\) consider the single-size function
\[
        b_n(t)=\mathbb E\left[\mathbf1_{\{k\le2n^{1-\delta}\}}
          \operatorname{area}\{z\in D_m:
              |P_t(z)|< e^{-\epsilon n}|P_0(z)|\}\right] .
\]
When \(k=0\) the integrand vanishes.
For each fixed sample and level with \(P_0(z)\ne0\), the strict inequality implies that some factor in (11) has modulus below \(e^{-\epsilon n/k}\).
On \(0\le t\le m\), for large \(n\) and under the dimension bound inside the expectation, this is possible only for \(|\eta_j|>1/(2m)\), with
\[
                     |t+1/\eta_j|<2m e^{-\epsilon n^\delta/2}.
\]
It follows that in a partition of \([0,m]\) into intervals of length \(2m e^{-\epsilon n^\delta/2}\), shortening the last interval as necessary, at most \(4k\) intervals meet the bad set for these data.
At a reference zero the strict inequality has no solutions.

For each interval integrate over the levels and samples the event that **some** parameter in that interval satisfies the displayed strict inequality, imposing the same dimension restriction.
The event of strict violation may be tested on a countable dense subset by continuity.
Summing the integrated quantities over the intervals costs at most \(8n^{1-\delta}\operatorname{area}(D_m)\).
Each integrated quantity dominates \(\sup b_n(t)\) on that interval.
Consequently \(\{t\in[0,m]: b_n(t)>n^{-3}\}\) is covered by at most \(8n^{4-\delta}\operatorname{area}(D_m)\) such intervals.
For every positive exponent the sum over sizes of these counts times the corresponding powers of the lengths converges.
The limsup of the covered sets has Hausdorff dimension zero directly by these covers.

Take \(E\) to be the union of the limsup sets in \((0,\infty)\) for positive rational \(\epsilon\) and integer \(m\).
This construction uses only the one-size laws.
For each fixed \(t\notin E\), \(t>0\), and each \(m>t\), the series of the expectations defining \(b_n(t)\) converges for each of those tolerances.
Under any coupling the areas therefore tend to zero almost surely, and the dimension restriction eventually holds by the graph estimates.
Hence \(n^{-1}\log^-|P_t/P_0|\rightarrow0\) in local area measure almost surely.
Together with (12) this proves (13) and thus (2).
Weak convergence of the means and the centered norm moments follow by bounded convergence, using the uniform centered kernel bound again.

<a id="moments"></a>
## Ordinary potential moments even at exceptional weights

For fixed \(t>0\) the [unconditional convergence in probability](Yin_C_F0797_v1.md#statement) applies to \(D,C,S_t Q,S_t B\).
All hypotheses hold by the entry estimates and the bounded free inverse.
Given any subsequence, pass to a further subsequence with almost sure weak convergence, by metrizability of weak convergence of probabilities on the plane.
The pathwise implication following (10) gives ordinary convergence of potentials there.
It follows that each ordinary disk norm of the error tends to zero in probability.

We give the quantitative bound needed to take moments.
For each fixed \(T\), on an event of probability \(1-O(n^{-2})\) the letter norms are bounded by a fixed constant and
\[
                       n^{-1}\log\det_+(\Gamma^*\Gamma)\ge -C .         \tag{14}
\]
Indeed in the [norm and graph proof](Yin_C_F0820_v1.md#volume), choose the constants in the \(2\lceil\log n\rceil\)-th moment bound and the upper binomial degree bound large enough to give failure at most \(n^{-3}\) each after the stated unions.
The lower degree exception count fails with exponentially small probability in \(n^{1-\delta}\), and (4) there costs at most \(\sum_{s\ge1}n^s n^{-5s}\).
The two net or counting bounds giving (5) and the tail estimate there have failure at most \(e^{-c' n}\) for some \(c'>0\), by their strict choices of constants.
Now the [deterministic product estimate](Yin_C_F0820_v1.md#singular) gives (14) immediately from (7), since \(\sum_{j=1}^n\log(n/j)\le n\) and the exceptional cost is \(O(n^{1-\delta}\log\log n)\).
This bound needs no quantitative rate of weak convergence.

On this event (9), the norm bound on the bordered matrix and \(\det(I_k+tV^*V)\ge1\) give a constant upper bound on the ordinary potentials on any fixed disk for all \(0\le t\le T\).
On all samples the letter norms are at most \(na\), the bordered norm on such disks is at most polynomial in \(n\), and \(\det_+(\Gamma^*\Gamma)\ge a^{2\operatorname{rank}\Gamma}\) by the same integer minor calculation.
Hence the deterministic upper bound is \(O(\log n)\).
The uniform local bounds on the kernel centered by \(\ell(\nu)\), first on the unit disk to bound \(\ell(\nu)\) and then on the disk of interest, give those same two orders for the \(L^v\) norms.
Consequently every fixed power of the error norm has a uniformly bounded second moment, since \(n^{-2}(1+\log n)^{2r}\) is bounded.
Uniform integrability proves the assertion, including at the unscaled weight.

<a id="obstruction"></a>
## The unprojected matching still fails at the positive weights

For \(p=7\log n/(64n)\), take the [common isolation event (20)](Yin_C_F0804_v1.md#parity) and the [ordinary sites of the original obstruction](Yin_C_F0804_v1.md#homogeneous).
Write \(U\) for the coordinate basis of the isolated sites on that event.
Every ordinary site \(i\) is outside the isolated set and
\[
                           (XU)_i=-ap\,\mathbf1_k^* ,
\]
where \(\mathbf1_k\) is the all-ones vector in the kernel coordinates.
For every fixed \(t>0\) the original full first matching fails with the same probability and level qualifications as in that argument.
Here are the changes in the [force and matching calculation](Yin_C_F0803_v1.md#obstruction).

Use the unprojected Gaussian middle probe of that calculation, undoing the channel changes.
The first group \(r\) lies in the left kernel of \(S_t Q\), so
\[
                    r=D_t u,\qquad D_t=S_t^{-1}L_1 .
\]
The induced last source is perpendicular to the unchanged right kernel since it is supported on ordinary sites.
For an original middle force \((b_x,b_y)\) the equations give
\[
     x=(R_t-z)^{-1}\big(b_x-C(S_tQ)^\dagger b_y\big),\qquad
               u=(D_t^*D_t)^{-1}D_t^*(S_t Bx-b_y) .
\]
Choose \(b_x=0\) and for \(b_y\) a unit vector at an ordinary site in the sixth denominator channel.
As \(z\) tends to infinity, \(\mathbf1_k^*u\) tends to
\[
              -\sqrt t\,ap\,\mathbf1_k^*(D_t^*D_t)^{-1}\mathbf1_k\ne0 .
\]
The rational functional on all ordinary middle forces is therefore nonzero except at finitely many levels.
By the Gaussian argument in the cited proof, \(\mathbf1_k^*u\ne0\) almost surely at almost every regular level.

For the first group \(r'\) of the response to a primary direction satisfying the common equations, put \(v'=S_t r'\).
The first equation has coefficient \(Q^* S_t\) and force \(\dot Q^* S_t r\), using the variation on the ordinary edges.
The first five channels and the sixth channel of that force vanish since the variations of \(A\) and of \(X\) annihilate the corresponding isolated inputs.
In particular the force is orthogonal to the right kernel, so the border term vanishes by transversality.
Thus the first five channels of \(v'\) equal \(E_0 U u'\) and the sixth equals \(-XUu'\).
The common equations force \(r'\) to vanish at the primary centers, hence \(\mathbf1_k^*u'=0\) from any one center.
In the seventh channel the marked coefficient of \(Q^*S_t\) acts by the coefficient of \(Y\) on the sixth channel after multiplication by \(S_t\).
The full first matching therefore requires \(0=\xi_0 Y_* ap\,\mathbf1_k^*u\) at each ordinary comparison site.
Every \(Y_*\) is nonzero, forcing the homogenizing coordinate \(\xi_0=0\).
In particular the positive-weight conclusion (2) outside \(E\) includes examples with this obstruction and with the growing kernel of (20).

<a id="scope"></a>
## What remains at weight one

The interpolation used a family of fixed affine realizations with a common bounded free inverse up to row rescaling.
The operation in (1) can change the finite eigenvalues when \(Q\) is singular.
An exceptional set of dimension zero can still contain \(1\), even if (13) holds in probability there.
For instance, even for polynomials affine in a weight, \(z^n-(1-t)\) has just the root zero with multiplicity \(n\) at \(t=1\), while for any other fixed real \(t\) the roots become equidistributed on the unit circle by their radii and equal spacing.
The [original matching obstruction](Yin_C_F0804_v1.md#homogeneous) concerns the full physical equations, whereas (13) concerns cancellations in a much smaller determinant on the same samples.

## Current assessment

[Selected decision](#decision-row-weights-reviewed)

## Assessment history

### Decision row-weights-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:35 |
| status | open |
| reason | The exceptional set, obstruction and ordinary potential moments at every positive weight await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive weights](#statement) | Almost sure weak and ordinary potential convergence outside a deterministic set of dimension zero for each fixed weight, and the moment assertion at every fixed weight. |
| argument | [Reference and determinant](#argument) | Enlarged realization, oblique projection and absolute product. |
| argument | [Weight test](#resonance) | The necessary and sufficient area condition on the smaller determinant. |
| argument | [Exceptional set](#exceptional) | Covering based on the one-size laws under arbitrary couplings. |
| argument | [Moments](#moments) | Polynomial failure estimates and uniform integrability on all samples. |
| support | [Full matching](#obstruction) | The original method can fail even at a weight where the spectral conclusion holds. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations. |
| dependency | [first row and first column argument](Yin_C_F0804_v1.md#statement) | Homogeneous chain and strict expansion. |
| dependency | [four-difference lower bound](Yin_C_F0740_v1.md#pencil) | The bounded free inverse. |
| dependency | [kernel and volume estimates](Yin_C_F0820_v1.md#statement) | Kernel dimension, norm control and (3). |
| dependency | [joint result with fixed kernel conditions](Yin_C_F0649_v1.md#stable) | Limit of the enlarged reference realization. |
| dependency | [separation](Yin_C_F0647_v1.md#statement) | Separation condition on noisy factors. |
| dependency | [weak singular limit](Yin_C_F0477_v1.md#arrays) | Unregularized weak singular limit for the numerator. |
| dependency | [free Schur identity](Yin_C_F0394_v1.md#proof) | Free log of the Schur elimination. |
| dependency | [potential argument](Yin_C_F0510_v1.md#centering) | Continuity, uniform bounds after centering and passage to probabilities. |
| dependency | [unconditional convergence in probability](Yin_C_F0797_v1.md#statement) | Weak convergence for every fixed positive weight including the exceptional set. |
| dependency | [norm and graph proof](Yin_C_F0820_v1.md#volume) | Quantitative probabilities through the lower singular estimates. |
| dependency | [deterministic product estimate](Yin_C_F0820_v1.md#singular) | Absolute determinant bound from the order statistics. |
| dependency | [common isolation event (20)](Yin_C_F0804_v1.md#parity) | Simultaneous growing kernel event. |
| dependency | [original matching obstruction](Yin_C_F0804_v1.md#homogeneous) | The ordinary sites and original obstruction. |
| dependency | [force and matching calculation](Yin_C_F0803_v1.md#obstruction) | Physical probe and conditions in the first matching. |

### Decision row-weights-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:41 |
| status | proved |
| reason | The independent review verifies the enlarged reference, covering estimate and the uniform integrability needed for ordinary moments. For each fixed weight off the common exceptional set the almost sure conclusion holds under each coupling. This does not yet verify the almost sure test at weight one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive weights](#statement) | Almost sure weak and ordinary potential convergence outside a deterministic set of dimension zero for each fixed weight, and the moment assertion at every fixed weight. |
| argument | [Reference and determinant](#argument) | Enlarged realization, oblique projection and absolute product. |
| argument | [Weight test](#resonance) | The necessary and sufficient area condition on the smaller determinant. |
| argument | [Exceptional set](#exceptional) | Covering based on the one-size laws under arbitrary couplings. |
| argument | [Moments](#moments) | Polynomial failure estimates and uniform integrability on all samples. |
| support | [Full matching](#obstruction) | The original method can fail even at a weight where the spectral conclusion holds. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations. |
| dependency | [first row and first column argument](Yin_C_F0804_v1.md#statement) | Homogeneous chain and strict expansion. |
| dependency | [four-difference lower bound](Yin_C_F0740_v1.md#pencil) | The bounded free inverse. |
| dependency | [kernel and volume estimates](Yin_C_F0820_v1.md#statement) | Kernel dimension, norm control and (3). |
| dependency | [joint result with fixed kernel conditions](Yin_C_F0649_v1.md#stable) | Limit of the enlarged reference realization. |
| dependency | [separation](Yin_C_F0647_v1.md#statement) | Separation condition on noisy factors. |
| dependency | [weak singular limit](Yin_C_F0477_v1.md#arrays) | Unregularized weak singular limit for the numerator. |
| dependency | [free Schur identity](Yin_C_F0394_v1.md#proof) | Free log of the Schur elimination. |
| dependency | [potential argument](Yin_C_F0510_v1.md#centering) | Continuity, uniform bounds after centering and passage to probabilities. |
| dependency | [unconditional convergence in probability](Yin_C_F0797_v1.md#statement) | Weak convergence for every fixed positive weight including the exceptional set. |
| dependency | [norm and graph proof](Yin_C_F0820_v1.md#volume) | Quantitative probabilities through the lower singular estimates. |
| dependency | [deterministic product estimate](Yin_C_F0820_v1.md#singular) | Absolute determinant bound from the order statistics. |
| dependency | [common isolation event (20)](Yin_C_F0804_v1.md#parity) | Simultaneous growing kernel event. |
| dependency | [original matching obstruction](Yin_C_F0804_v1.md#homogeneous) | The ordinary sites and original obstruction. |
| dependency | [force and matching calculation](Yin_C_F0803_v1.md#obstruction) | Physical probe and conditions in the first matching. |
| review | [Independent review](../audits/reviews/Yin_R_F0825_v1.md#finding) | Independent review of the positive row weights, exceptional set, potential moments and obstruction on the longer chain. |
