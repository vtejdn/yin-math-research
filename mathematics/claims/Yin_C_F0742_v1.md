---
author: Yin
---

# Recovery from a positive fraction on ordered arrays with growing channel dimensions

<a id="statement"></a>
## Full equations and the short products on the source sites

For the [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [ordered array hypotheses](Yin_C_F0741_v1.md#statement).
Thus \(\ell=\log n,\ v=\log\ell,\ 0<s\le\ell,\ a_n\ge0,\ (v+a_n)\ell/s^2\to0\).
The symmetric real site arrays \(X_j\), \(1\le j\le g\), have zero diagonal and independent strict upper vectors \(\xi_{il}/\sqrt n\) across pairs, with the indicated bounded second moments and centering.
Use the full size bound \(\|\xi_{il}\|\le\sqrt n\,\ell^{C_0}\) and the bounded fluctuation \(Z'\) there, of norm at most \(C\sqrt n e^{-s/2}\) and unconditional covariance at least \(c e^{-2a_n}I\).
Write
\[
      h=\lceil\ell/s\rceil,\qquad
     \rho\ge\sqrt{(v+a_n)/\ell},\qquad \rho\ell/s\to0 .
\]
The number of levels can be a fixed multiple of this \(h\) up to rounding.

Use [the padded spaces and norms](Yin_C_F0734_v1.md#statement) for the \(2g\) complex matrices \(N_j^\sigma\) and drift \(N_0\), with the fixed real auxiliary size \(r\) and real auxiliary matrices there.
Require \(p=\dim_{\mathbb C} V=\dim_{\mathbb C}H\le C h\).
Use \(T_{abj}^\sigma=F_{ab}N_j^\sigma\), denoting products by \(T_w\).
In particular both signs occur in the weighted norm.
The following assumptions are on these physical products.

* Use the [two orientations of each rotating component](Yin_C_F0731_v1.md#statement) with phase \(\zeta_j\), allowing a vanishing real amplitude.
  It suffices that all inverse blocks and generators preserve the two orientations and that switching one sign multiplies the product by a commuting block scalar with entries \(d_j,\bar d_j\), where \(d_j=\zeta_j^2\) or \(\bar\zeta_j^2\) according to the order of the switch.
  Use the same rule on every repetition of the two orientations.
  Nonempty products vanish on the scalar padding.
* The auxiliary substitution contains a diagonal summand with only minus noises and one with only plus noises, both invertible with the prescribed bounds.
  One may take their direct sum with a further reference substitution of fixed order.
* Apart from identical repetitions the products preserve a direct sum of \(O(h)\) blocks of bounded order at most \(d\).
  Use the [upper triangular flags](Yin_C_F0735_v1.md#statement) in each block, with either zero action of all generators on a diagonal factor or uniformly invertible action there of one common polynomial \(L\) in the generators, of positive lengths and bounded degree and coefficients.
  The padded scalar has zero action.

Let \(G\) have width at most \(C\rho n\) and independent circular complex Gaussian entries of variance \(1/n\), independent of the arrays.
For a set \(P\subseteq[n/4,3n/4]\) of bounded cardinality use all solutions of
\[
         D y_i+\sum_{j=1}^g\sum_{l\ne i}X_{j,il}B_j^{[i,l]}y_l
            =\psi_i,\qquad
         \psi_i=f_i+\sum_a G_{ia} z_a,\qquad f_i=0\quad(i\notin P),      \tag{1}
\]
with \(y_i\in V\) and \(\psi_i,f_i,z_a\in H\), using \([i,l]=+\) for \(i<l\) and minus otherwise.
Let \(e_0\) be evaluation on the added scalar block.
It is a unit vector orthogonal to \(V_0=\ker b_0\), where \(b_0y=y(I)\), and is killed by all \(B_j^\sigma\).
Put
\[
       x_i=y_i-(b_0y_i)e_0,\qquad S^2=\sum_i\|x_i\|_V^2 .
\]
For \(J\subseteq[n]\setminus P\) of size at least \(\eta n\) with any fixed \(\eta>0\), set
\[
  H_*=\left(\sum_{i\in J}|b_0y_i|^2\right)^{1/2}
      +\left(\sum_{i\in P}\sum_{1\le |w|<d}
                       \omega^{2|w|}|y_i(T_w)|^2\right)^{1/2}.
\]
Then simultaneously over all these choices almost surely eventually, with every coupling across sizes,
\[
 \begin{split}
        S&\le e^{s/5} H_*,\\
       \Big(\sum_a\|z_a\|_H^2\Big)^{1/2}
         +\left(\sum_i\sum_{|w|\ge1,b,c}
                     \omega^{2|w|}|\psi_i(T_w F_{bc})|^2\right)^{1/2}
         +\Big(\sum_{i\notin P}|y_i(I)|^2\Big)^{1/2}
           &\le \ell^{C'}e^{s/5}H_* .                                \tag{2}
 \end{split}
\]
The additional measurements at \(P\) cost only [a fixed dimension in the row count](#quotient), regardless of the growing order.
There is no bound required on the initial inputs or the forces.

<a id="argument"></a>
<a id="projected"></a>
## Projecting away the empty coordinate

A development agent prepared the ordered square estimates and the iteration for Yin on 2026-12-27.
We first verify the two real subspace inequalities (1) of the ordered array estimate on \(V_0\).
Use [the gain on real subspaces](Yin_C_F0734_v1.md#statement) for the first.
For the second use \(\pi\) projecting off \(\mathbb C D e_0\) in \(H\).
The auxiliary substitution \(\mathcal D\) on the dual system maps \((\mathbb C e_0)^r\) onto \((\mathbb C D e_0)^r\).
Thus \(\pi^{\oplus r}\mathcal D\) has least stretch bounded below on \(V_0^r\) by taking distance from these subspaces and using the inverse bound.
Project the columns of \(\pi M_E\) to \(k-1\) real dimensions with error \(s_k(\pi M_E)\) for any real \(k\)-plane \(E\subseteq V_0\).
The projected auxiliary map has a kernel on \(E^r\) by real dimension since the auxiliary matrices are real.
On a unit kernel vector the auxiliary map with output in \((\pi H)^r\) has norm at most a constant times \(s_k(\pi M_E)\).
This proves the second inequality.
Use dimension \(2p\) for the real spaces.

We will use \(\|X_{j,\pm}\|\le\ell^{C_0+2}\) on both strict triangles by [the ordered norm estimate](Yin_C_F0741_v1.md#fourier).
For any \(A\) of size at most \(5n/\ell^2\) and any \(J'\subseteq[n]\setminus A\) of size at least \(\eta' n\), \(\eta'>0\) fixed, project off the columns from \(A\) in both triangles on \(J'\).
The projected \(G\) there has least stretch at least \(c_{\eta'}>0\) when the list is nonempty, and \(\|G\|\) is bounded above.
Indeed for fixed sets condition on the arrays.
The projection has rank at least \(\eta'n/2\) eventually.
For a fixed complex unit vector of coefficients the squared norm after projection is the sum of that many independent exponentials of mean \(1/n\).
Use the Laplace transform for a lower tail at most \(e^{-3n}\) at a sufficiently small fixed threshold, then use the upper norm test and fixed fine net as in [the projected Gaussian estimate](Yin_C_F0735_v1.md#exterior).
The net has \(\exp(o(n))\) points, and the set choices cost at most \(4^n\) with the upper norm test made only once.
All these conclusions are simultaneous and almost surely eventual.

<a id="squares"></a>
## A lower estimate in squared norm

Write \(d_n=e^s\).
For \(A\) of size \(1\le a\le5n/\ell^2\) take a consecutive band of row indices and remove \(A\) from it, leaving a row set \(R\) of size at least \(n/\ell\).
Use one sign \(\tau\) and let \(A_*\subseteq A\) consist of all its columns strictly to the right of that band for plus or strictly to its left for minus.
For arbitrary complex scalars \(u_{jl}^\sigma\) put
\[
           V_i=\sum_{l\in A,\,j}X_{j,il} u_{jl}^{[i,l]},
                   \quad i\in R,\qquad
           U^2=\sum_{l\in A_*,\,j}|u_{jl}^\tau|^2 .
\]
Then simultaneously, almost surely eventually, there is \(B\subseteq A_*\) with
\[
  |B|<a/\sqrt{d_n},\qquad
  \left(\sum_{l\in A_*\setminus B,\,j}|u_{jl}^\tau|^2\right)^{1/2}
           \le C\sqrt{\ell}\,e^{a_n}\|V\|_2+e^{-s/10}U .               \tag{3}
\]
The rightmost term makes no use of coefficients in the opposite order, or of any column inside the receiving band.

Take \(b_*=\lceil a/\sqrt{d_n}\rceil\).
If there are fewer than \(b_*\) columns in \(A_*\), discard all of them.
Otherwise let \(B\) be the \(b_*-1\) columns in \(A_*\) with largest Euclidean norms over \(j\).
If the remaining norm \(H'\) is at most \(e^{-s/10}U\), the estimate holds.
Otherwise normalize the remaining coefficients by dividing by \(H'\).
Their sum of squared moduli is one and their largest column norm is at most
\[
                   e^{s/10}/\sqrt{b_*}.
\]
Fix all sets first and expose the columns from \(A\) outside these remaining columns to \(R\).
On \(R\), their two triangular parts lie in a known complex column space of dimension at most \(2ga\), independent of the still tested pairs.

For fixed normalized remaining coefficients write \(Z_i\) for the corresponding scalar row sum with the **full** entries.
Use a second copy \(Z_i^\circ\) with the same offset records and independent conditional fluctuations at each pair.
Do not condition on those records in estimating the difference.
Put
\[
           V_i'=\mathbb E|Z_i-Z_i^\circ|^2,\qquad
                  q=\min(1,b_* e^{4s/5-2a_n}/n).
\]
Then
\[
     V_i'\ge c e^{-2a_n}/n,\qquad
              \mathbb E|Z_i-Z_i^\circ|^4\le C'(V_i')^2/q .
\]
Indeed the difference is a sum of independent centered contributions grouped by column, with squared norm of each bounded by \(C'e^{-4s/5}/b_*\).
The offsets cancel within pairs, and the sum of variances uses twice the unconditioned fluctuation covariance on each normalized coefficient vector.
The fourth moments of individual contributions therefore sum to at most \(C'e^{-4s/5}V_i'/b_*\).
The remaining nonzero terms of the expansion use two pairs of occurrences and cost \(O((V_i')^2)\).
These give the bound.

For every fixed center \(t_i\in\mathbb C\), with a sufficiently large fixed \(C_1\),
\[
 \mathbb E\min\{|Z_i-t_i|^2,C_1 e^{-2a_n}/(q n)\}
                                               \ge c_1 e^{-2a_n}/n .
\]
Indeed truncate the squared difference first at \(C_2 V_i'/q\).
The fourth moment bound gives expectation at least \(V_i'/2\) after truncation for sufficiently large \(C_2\).
Reducing that threshold by a factor at most one preserves at least the same fraction of this lower bound, giving the desired order at \(C_1 e^{-2a_n}/(qn)\).
The truncated squared difference is at most twice the sum of the two squared distances to \(t_i\) truncated at the same threshold.
The two copies have the same marginals.
Using \(1-e^{-x}\ge(1-e^{-1})x\) on \([0,1]\) gives
\[
      \mathbb E\exp(-q n e^{2a_n}|Z_i-t_i|^2/C_1)\le e^{-c_2 q}.
\]
The tested rows are independent, so exponential Markov gives
\[
      \Pr\{\|Z-t\|_2\le c_3 e^{-a_n}\sqrt{|R|/n}\}
                                      \le e^{-c_4 q |R|} .            \tag{4}
\]

On the triangle norm test the normalized vector \(Z\) has norm at most \(C'\ell^{C_0+2}\).
A cancellation needs only centers in the exposed space of norm at most \(2C'\ell^{C_0+2}\), by taking the nearest point.
Use nets at mesh \(e^{-a_n}\ell^{-C_0-6}\) there and on the normalized coefficients satisfying the indicated cap, with representatives in that set.
The triangle norm bound controls changes by \(O(e^{-a_n}\ell^{-4})=o(e^{-a_n}\sqrt{|R|/n})\).
The logarithmic count including the sets is \(O(a\log(en/a)+a(v+a_n)+\ell)\).
If \(q<1\), then \(q|R|\ge a\exp(3s/10-2a_n)/\ell\).
Otherwise \(q|R|\ge n/\ell\), dominating this count for all \(a\le5n/\ell^2\) since \(a_n=o(\ell)\).
After summation, (4) therefore bounds the distance from the exposed space below by \((c_3/2)e^{-a_n}\sqrt{|R|/n}\), uniformly on the norm test.
Scaling back proves (3).
In particular no bounds or net for the coefficients of the exposed columns were required.

<a id="visible"></a>
## Detecting the signs seen from the observations

Argue by contradiction with \(S>e^{s/5}H_*\).
Then the empty observation has norm at most \(e^{-s/5} S\) on \(J\).
Use the ordered estimate also at \(s'=\theta s\) in place of \(s\) for any of the finitely many fixed \(0<\theta\le1\) needed below.
The fluctuation bound is stronger than needed at this scale, \(\rho\ell/s'\to0\) and \((v+a_n)\ell/(s')^2\to0\).
The channel order stays within the allowed range.

Let \(A_0\) consist of \(P\) and the first \(\lceil n/\ell^2\rceil\) sites in order of decreasing \(\|x_i\|_V\) on \(P^c\).
Write \(I=[n]\setminus A_0\).
On \(I\) the largest \(\|x_i\|_V\) is at most \(\ell S/\sqrt n\).

For a prefix \(u\) of any fixed bounded length, including the empty prefix, define
\[
       y_i^u(L')=\omega^{|u|}y_i(T_u L'),\qquad
       \psi_i^u(H')=\omega^{|u|}\psi_i(T_u H') .
\]
These functionals are well-defined since the product space is an algebra acting by left multiplication on the terminal space.
The equations and force constraints (1) persist, since every term is evaluated with that same left prefix.
The norm of \(x_i^u=y_i^u-(b_0 y_i^u)e_0\) is at most \(\|x_i\|_V\) by using the weighted coordinates with the specified prefix and a nonempty continuation.

Suppose \(J_*\subseteq I\) has at least \(c_* n\) rows for some fixed \(c_*>0\) and
\[
           \Big(\sum_{i\in J_*}|b_0 y_i^u|^2\Big)^{1/2}
                                       \le e^{-s'/5} S .
\]
For any \(I_*\subseteq I\) strictly to the right of \(J_*\) use \(\tau=+\), or strictly to its left use \(\tau=-\).
Then
\[
       \Big(\sum_{l\in I_*,j}\|B_j^\tau x_l^u\|_H^2\Big)^{1/2}
                                      \le e^{-s'/40} S .              \tag{5}
\]
To see this suppose the bound fails, and normalize \(x_i^u\) on \(I\) by its Frobenius norm \(\mathcal N\).
By the fixed upper bounds on the actions, \(c'e^{-s'/40}S\le\mathcal N\le S\).
The row cap in (2) of the ordered estimate holds at scale \(s'\), since the individual norms on \(I\) divided by \(\mathcal N\) are at most \(C'\ell e^{s'/40}/\sqrt n\).
At most \(\lceil n/m\rceil\) rows of \(J_*\) are in an interval meeting \(I_*\) by their strict order.
Every other row of \(J_*\) has trace at least \(e^{-s'/20}\) from these columns alone after normalization.
Use the realification and [projection away from the empty coordinate](#projected) outside \(J_*\), with full observations on \(J_*\).
For fixed \(I,J_*\) take as \(Z\) the real span of all triangular columns from \(I^c\) to \(I\) and the real and imaginary parts of the Gaussian columns on \(I\), each restricted separately to the two classes \(J_*,I\setminus J_*\) and extended by zero to the other class.
It is independent of the interior pairs at fixed sets, of dimension \(O(\rho n)\), with at most \(2^n\) choices for each \(I\).
The right side and the terms from \(I^c\) therefore disappear modulo these columns also after applying the projections.
The omitted \(D e_0\) terms vanish on \(I\setminus J_*\) after projection.
The residual is bounded by \(C'e^{-s'/5}S/\mathcal N<e^{-s'/10}\).
This violates [the ordered estimate (3)](Yin_C_F0741_v1.md#nets) and proves (5).

Fix a small \(0<\alpha<\min(\eta/16,1/32)\) and let the initial two end bands have length \(\lfloor\alpha n\rfloor\) each.
Call plus retained at a column off the left band, and minus retained off the right band.
For a set \(A\) define the weighted norm at lengths at least \(k\) by
\[
   M(k,A)^2=\sum_{i\notin A}
       \sum_{\substack{|w|\ge k\\\text{last sign retained at }i}}
                      \omega^{2|w|}|y_i(T_w)|^2 ,
\]
using the current bands when they enlarge in the next step.

Use (5) with \(s'=s\) for the empty prefix and observations from \(J\cap I\) outside both bands.
This gives on the left band in \(I\) the bound \(\omega e^{-s/40}S\) for the norm of all weighted products ending in minus, by the definition of the terminal norm.
On the right use plus.
In particular for each prefix of length at most \(g+1\) ending in minus we have that bound for its empty observation on the left band in \(I\).
Use (5) again with those observations, that prefix and \(s'=s/16\), to bound all weighted extensions with last sign plus to the right of the band in \(I\).
The required input bound holds since \(e^{-s/40}\le e^{-s/80}\).
The second test costs at most \(\omega e^{-s/640}S\).
Reverse both signs and the bands for the other end.

Here and below the [repeated phase identity](Yin_C_F0726_v1.md#most) uses the fact that a switch at either one of two equal components with the same sign gives the same commuting multiplier \(D_*\), so \(I=(d_j+\bar d_j)D_*-D_*^2\).
Every word of length at least \(k_*=g+2\) ending in plus either has a minus in its first \(g+1\) positions or has two equal component indices there, both with sign plus.
In the latter case the repeated phase identity replaces the word by a sum of two, with coefficients of modulus at most two, having a minus in those positions.
The suffix after these positions is unchanged.
The same reasoning works for the opposite sign.
There are only a fixed number of initial strings and the substitutions leave the weights unchanged, so the two tests give
\[
                         M(k_*,A_0)\le C'e^{-s/640}S.                \tag{6}
\]
This controls precisely the signs used at every interior receiving row, even if the original observations were concentrated near one end.

<a id="iteration"></a>
## Advancing the length as the exceptional set shrinks

For \(k\ge1\) collect terminal coordinates into the map
\[
          \Gamma_k z=
            \big(\omega^{|w|} z(T_w F_{bc})\big)_{|w|\ge k,b,c}
\]
with Hilbert space norm from the sum of squares.
Its range has dimension at most \(\dim_{\mathbb C}H\).
In particular
\[
       \omega^2\sum_{j}\|\Gamma_k B_j^\sigma y_i\|^2
               =\sum_{\substack{|w|\ge k+1\\\text{last sign }\sigma}}
                                  \omega^{2|w|}|y_i(T_w)|^2 .          \tag{7}
\]
On a site where both signs are retained, [the inverse block identity](Yin_C_F0734_v1.md#actions) bounds \(\|\Gamma_k D y_i\|\) by a fixed constant times the norm of the weighted input words of length at least \(k\) there.

Use (1) with \(\Gamma_{k_*}\) on all the rows in \(I\) outside the initial bands.
The output from \(A_0\) disappears on projecting off the corresponding triangular columns.
The drift and other noises have Frobenius norm at most \(C'\ell^{C_0+2} M(k_*,A_0)\), by (7) and the triangle norm bounds.
Indeed only retained signs enter on these rows.
The [Gaussian projection test](#projected), using any fixed positive lower fraction below the number of these rows divided by \(n\), now gives
\[
        \Big(\sum_a\|\Gamma_{k_*} z_a\|^2\Big)^{1/2}
                        \le C'\ell^{C_0+2} M(k_*,A_0).                     \tag{8}
\]
The bound also holds at any larger length cutoff by coordinate restriction.

Let \(r_0=\lceil 4\ell/s\rceil+2\).
Immediately after the initial left band and immediately before the initial right band prepare \(r_0\) consecutive bands on each side, proceeding inwards, each of width \(\lfloor n/(16r_0)\rfloor\).
All avoid \(P\), and their widths after deleting \(5n/\ell^2\) sites are at least \(n/\ell\) eventually since \(r_0=o(\ell)\).
Write \(M_t=M(k_*+t,A_t)\) with the end regions enlarged by the first \(t\) bands on each side.
The signs retained outside these enlarged regions are defined by the same rule as for the initial bands.

For \(0\le t<r_0\) with \(A_t\ne\varnothing\), apply (1) with \(\Gamma_{k_*+t}\) on the next left band off \(A_t\).
Every tested row has both signs retained before the enlargement.
The norm of the total contribution from \(A_t\) is at most \(C'\ell^{C_0+2}(M_t+M_0)\) by the same drift and triangle estimates and (8), since there is no primary source on the band.
Apply (3) on this band to the coefficients of
\[
                   \Gamma_{k_*+t} B_j^\sigma y_l \qquad(l\in A_t)
\]
in an orthonormal basis of \(\operatorname{ran}\Gamma_{k_*+t}\).
This gives a bound for the plus images to the right of that band except on at most \((\dim_{\mathbb C}H)|A_t|/\sqrt{d_n}\) sites, with no exceptions needed for a zero range.
All those plus images were retained at the preceding step, including the ones on \(A_t\) which were excluded from \(M_t\).
By (7) their full norm is at most \(S/\omega\).
After taking the union of exceptional sets, sum the scalar bounds in squared norm using the triangle inequality in the coordinate index.
Use the right band in the same way for minus images to its left.
The union \(A_{t+1}\subseteq A_t\) of the two new exceptional sets satisfies
\[
   |A_{t+1}|\le 2(\dim_{\mathbb C}H)|A_t|/\sqrt{d_n},\qquad
   M_{t+1}\le e^{a_n}\ell^{C_3}(M_t+M_0)+C_4 e^{-s/10} S .                    \tag{9}
\]
For columns outside \(A_t\) the new norm is bounded by the old one since the cutoff increases and the set of retained signs can only shrink.
For empty \(A_t\) use the empty set again.
All choices of bases are allowed since (3) is uniform.

The contraction for the sizes is at most \(e^{-s/3}\) for large \(n\).
Thus \(A_{r_0}\) is empty and, by (6),
\[
             M_{r_0}\le \exp\big(O(h(v+a_n))-s/640\big)S .                   \tag{10}
\]
The increase in the length cutoff by one at each step avoids paying for any change of generators or expression of a short word in terms of longer ones during this iteration.

<a id="ends"></a>
## Restoring both signs and the short products

Put \(k=k_*+r_0\).
On the final left end region use an auxiliary diagonal index \(a\) in the minus summand.
For every \(T_w\) with \(|w|\ge k\), (1) and the inverse block identity give
\[
 y_i(T_w)=\psi_i(T_w F_{aa})
   +\sum_{j,c}(U_j^-)_{ca} y_i(T_w F_{ac}N_j^-)
   -\sum_{j,l\ne i}X_{j,il} y_l(T_w F_{aa}N_j^{[i,l]}) .             \tag{11}
\]
Here \(U_j^-\) denotes the minus auxiliary matrix, extended by zeros off its summand in the displayed column.
The terminal term uses only the Gaussian list.
The same-site terms and all the lower triangle inputs have retained sign, and so do all upper triangle inputs from outside the left region.
Only upper triangle inputs from the left region itself remain to be estimated.
Repeat (11) on those inputs until the appended run has a repeated component index.
At the first repeat, switch the last occurrence in both terms of the repeated phase identity, switching also the earlier occurrence in one of them.
Both resulting terms have retained minus sign.
All inverse blocks in the run commute with the phase multipliers.
Thus at most \(g+1\) substitutions are used, as in [the elimination on the two ends](Yin_C_F0731_v1.md#shrink).

For each fixed appended run the map on word indices is injective, including with the indicated switches.
Multiplying (11) by \(\omega^{|w|}\) and taking the sum of squares over the starting words and rows therefore costs at most fixed weight factors, finitely many triangle norms and the norms in (8) and (10).
For the right end use the plus summand instead.
With the interior terms this gives
\[
         S_k:=\Big(\sum_i\sum_{|w|\ge k}
                          \omega^{2|w|}|y_i(T_w)|^2\Big)^{1/2}
             \le\ell^{C_5}(M_{r_0}+M_0)
             \le \exp\big(O(h(v+a_n))-s/640\big)S .                        \tag{12}
\]

<a id="flags"></a>
## Recovering the bounded number of short lengths

To recover the norm \(S_d\) of all weighted products of length at least \(d\), take \(q\) to be the product of characteristic polynomials on the noisy diagonal factors only.
Use \(q=1\) if there are none.
Write \(m_q=\deg q=O(h)\).
The uniform inverse bound gives \(|q(0)|^{-1}\le e^{C_6 h}\) and all roots have modulus at least a fixed \(c_0>0\).
For \(Q\) the truncation at zero of \(1/q\) to degree \(k-1\), in the case \(m_q>0\) the absolute coefficient of order \(j<k\) is bounded by
\[
                   |q(0)|^{-1}\binom{m_q+j-1}{j} c_0^{-j}.
\]
This follows by expanding the reciprocal of each linear factor.
As \(k=O(h)\), \(Q\) and \(q\) have coefficient sums at most \(e^{C_7 h}\).
Put \(e=I-q(L)Q(L)\).
Thus \(e\) is the identity on the noisy diagonal factors and zero on the others, with an expansion of lengths at least \(k\) and at most \(C'h\), and coefficient sum at most \(e^{C'h}\).
If \(q=1\), then \(e=0\).
For a word of length at least \(d\), insert \(e+(I-e)\) after each of its first \(d\) letters as in [the positive word construction](Yin_C_F0735_v1.md#length).
Every \(T_{abj}^\sigma(I-e)\) is strictly upper triangular in each flag, so the term with only \(I-e\) vanishes.
In every remaining term expand each occurrence of \(I-e\) and of \(e\).
Each resulting product has length at least \(k\), and the sum of absolute coefficients including changes of weight is at most \(e^{C''h}\), since \(d\) is fixed.
For each fixed original prefix of length \(d\) and fixed replacement the map on remaining suffixes is injective.
The triangle inequality in the square-summable coordinates over suffixes and sites, then the bounded number of original prefixes, give
\[
                S_d\le e^{C''' h} S_k
                            \le \exp\big(O(h(v+a_n))-s/640\big) S .         \tag{13}
\]

Each short word separately has a small observation on some positive fraction of sites, even when it uses a sign missing from (6).
In detail for a word \(w\) of length \(1\le t<d\), select \(t+1\) disjoint ordered groups in \(J\cap I\) of at least \(\eta n/(3d)\) sites each.
Assign them in a permutation \(J_0,\ldots,J_t\) such that the order from \(J_{j-1}\) to \(J_j\) is the sign of the \(j\)-th symbol of \(w\).
Such a permutation exists by ordering the vertices of a path respecting the prescribed orientation of every edge, since a path has no cycle.
Use (5) successively for the prefix of length \(j-1\), with \(s'=s/16^{j-1}\), observations on \(J_{j-1}\) and tested columns \(J_j\).
The estimate (5) is valid for these bounded prefixes as well, by exactly the same weighted prefix contraction, and for this finite list of fixed scale factors.
The next weighted observation has norm at most \(\omega e^{-s'/40} S\), which is at most \(e^{-(s'/16)/5} S\).
Therefore, with \(c_d>0\) fixed, for every such word we have
\[
           \Big(\sum_{i\in J_t}\omega^{2t}|y_i(T_w)|^2\Big)^{1/2}
                                            \le e^{-c_d s} S .        \tag{14}
\]
The groups may vary with the word.

Now descend from \(t=d-1\) to \(t=1\).
For \(|w|=t\), use (1) on \(P^c\) with any fixed diagonal inverse block \(F_{aa}\).
The inverse block identity gives
\[
    \omega^t y_i(T_w)
       =\sum_b G_{ib}\,\omega^t z_b(T_w F_{aa})+r_{w,i},
        \qquad
           \|(r_{w,i})_{i\notin P}\|_2\le C'\ell^{C_0+2} S_{t+1}.           \tag{15}
\]
Indeed all drift corrections and noise terms use one appended symbol, and the triangle norms are at most \(\ell^{C_0+2}\).
Use the Gaussian least stretch on \(J_t\) from (14), available simultaneously by [the Gaussian test](#projected).
Together (14) and (15) bound the norm of the Gaussian coefficient column by \(C''(e^{-c_d s} S+\ell^{C_0+2} S_{t+1})\).
The upper bound on \(\|G\|\) gives the same estimate, with an increased constant, for all rows of \(P^c\) in (15).
On \(P\) the norm for this short word is bounded by \(H_*\).
The number of words at each such length is fixed, so
\[
                  S_t\le C'''\big(H_*+e^{-c_d s} S+\ell^{C_0+2} S_{t+1}\big).
\]
Using (13) through the fixed number of steps gives \(S=S_1=o(S)\), a contradiction for \(S>0\) since \(h(v+a_n)=o(s)\).
This proves the first inequality of (2), including at \(H_*=0\).
For the rest apply (1) first on \(J\) to bound the Gaussian coefficients by \(C'(H_*+\ell^{C_0+2} S)\), using \(\|y_i\|_V^2=|b_0y_i|^2+\|x_i\|_V^2\) there.
Then use (1) with \(\Gamma_1\) and (7) on all sites, and the inverse block identity at the empty word on \(P^c\).
This proves (2).

The additional terms in \(H_*\) matter even for a single rotating component.
For example, take \(N_0=I\), \(A=E_{12}\) on two coordinates, \(\zeta=e^{\mathrm i\pi/4}\) and
\[
      N^+=\operatorname{diag}(\zeta A,\bar\zeta A^{\mathsf T}),
      \qquad
      N^-=\operatorname{diag}(\bar\zeta A,\zeta A^{\mathsf T})
\]
before padding, with zero auxiliary matrices on both summands.
Then \(I,N^+,N^-\) form a basis for both product spaces, since the nonempty products of length at least two vanish and the two phase vectors are independent.
All diagonal factors in the triangular flags are noiseless.
For \(P=\{l\}\) in the middle let \(y_l\) take the respective values \(0,M,0\) on this basis and put \(y_i=-X_{il}M e_0\) for \(i<l\), \(y_i=0\) for \(i>l\).
In (1) take the only force to be \(f_l=y_l\).
Indeed \(D\) is the identity, \(B^+y_l=M e_0\), \(B^-y_l=0\), and the noises kill \(e_0\).
All empty observations to the right of \(l\) vanish while \(M\) is arbitrary.
Thus control of all positive products by just those observations would fail.

<a id="quotient"></a>
## Paying once for the short products in the projected count

Here is the precise use of the additional measurements for [the growing level count](Yin_C_F0736_v1.md#columns).
Use the full response columns \(x_i^{\rm full}\) and let \(W_\lambda^\sigma\) be the stacked left actions of the ordered noises.
Write \(w_{i\lambda}^\sigma=W_\lambda^\sigma x_i^{\rm full}\).
Place in one complex subspace \(U\) of the stacked output space the span of
\[
          W_\lambda^\sigma T_w x_l^{\rm full},
         \qquad l\in P,\quad 0\le |w|<d,\quad \lambda,\sigma
                                      \text{ arbitrary}.              \tag{16}
\]
The products are the common stacked products evaluated on their physical coordinates.
There is just one vector per displayed combination, with all levels present together.
Thus
\(\dim U\le K=2g|P|\sum_{j=0}^{d-1}(2gr^2)^j\)
for auxiliary order \(r\), independently of \(h\).
One can use a fixed upper bound on the support size in this formula.
The inclusion of the empty word is for convenience at \(P\).

For every row \(f\) annihilating \(U\), test (2) on the functionals
\[
        y_i(L')=f W_\lambda^\sigma L' x_i^{\rm full},\qquad
        \psi_i(H')=f W_\lambda^\sigma H' F_i^{\rm full}
\]
from the full equations, as in [the scalar test for the signed count](Yin_C_F0737_v1.md#scalar).
The additional observations in \(H_*\) are zero by (16).
If \(|f w_{i\lambda}^\sigma|\le1\) on a set off \(P\) of size at least \(\eta n\), we have \(H_*\le\sqrt n\).
Consequently \(|f w_{i\lambda}^\sigma|\le n^2\) everywhere, using (16) also at \(P\).
The bound in (2) on all positive terminal words is available on \(P\) itself.
The same reasoning applies separately to every component and order observed on its own positive fraction.
Thus, conditional on the [single-level terminal representations](Yin_C_F0737_v1.md#separate) with the corresponding ordered conversion and on the source least stretch, the target bound in [the scalar test](Yin_C_F0737_v1.md#scalar) follows for these rows by the identical subtraction of the Gaussian term.
For this use each representation must have no empty term before the final inverse block.
For length \(O(h)\) and coefficient sum \(\exp(O(h^2\ell))\), (2) costs only an extra factor \(\omega^{-O(h)}\ell^{C'}e^{s/5}\sqrt n\) before the polynomial cost of recovering the individual sources.

To see why it suffices to have the row bounds for \(f|_U=0\), let \(Q_U\) be the quotient by \(U\).
Take the span deletions and the maximum determinant row normalization **in the quotient**, on the columns \(Q_U w_{i\lambda}^{\sigma(i)}\) of the chosen pool, with the appropriate order \(\sigma(i)\).
Here it is necessary that after the allowed deletions and the quantile exceptions each required sign still has at least \(\eta n\) observing sites, as for a pool with two end intervals.
Let \(\bar B\) be the surviving span in the quotient.
By the target estimate applied to every multiple of any row annihilating \(\bar B\), the quotients of all the tested targets belong to \(\bar B\).
If the original target span has dimension at least \(h_{\rm lev} b_0\) for \(h_{\rm lev}=O(h)\) actual levels, the new lower bound is \(h_{\rm lev} b_0-K\).
The determinant rows on \(\bar B\), extended to the quotient and composed with \(Q_U\), annihilate \(U\) and satisfy the same observation conditions.
They give the upper bounds just proved and the usual lower Gram estimate from the quantile.
There is no further projection needed for the unbounded site coefficients.

Lift \(\bar B\) to \(B=Q_U^{-1}(\bar B)\).
If \(\bar\Lambda\) is the normalized isomorphism on \(\bar B\), use \(\Lambda=\bar\Lambda Q_U|_B\).
Then \(B\) contains the actual surviving columns and the tested targets.
The kernel of \(\Lambda\) on \(B\) is precisely \(U\).
Thus in [the old equations with arbitrary variables in the kernel](Yin_C_F0736_v1.md#equations) one may use any basis of \(U\) for \(P_1\), with at most \(K\) variables per row and at most \(D K\) common matrix entries for stacked order \(D\).
No independence of \(U\) and the selected columns is needed for this linear algebra.
It is enough to allow those common matrix entries as free variables in the count.
The constants \(K\) and the auxiliary order must be fixed before the lower bound on the number of levels is chosen.
This argument gives the scalar estimates and the dimension allowance for that count.
The ordered sampling table, the target representations and the spectral comparison are separate inputs.

## Current assessment

[Selected decision](#decision-rotated-observations-reviewed)

## Assessment history

### Decision rotated-observations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:49 |
| status | open |
| reason | The proposed estimate uses successive bands and a growing cutoff on product length to recover from one observed interval. Short products at the primary supports require additional measurements or a fixed-dimensional quotient. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both signs from a positive fraction](#statement) | Uniform weighted recovery for a rotating ordered array with a growing number of levels, subject to the additional short products on the bounded support. |
| argument | [Subspace projection and estimates](#argument) | Unobserved sites, squared exterior norm, visibility and advancing the length through successive intervals. |
| support | [Short products](#flags) | Noiseless layers and the need for the stated extra measurements on the support. |
| support | [Quotient before normalization](#quotient) | A single space of bounded dimension for the missing measurements on the support. |
| support | [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [ordered array hypotheses](Yin_C_F0741_v1.md#statement) | Independent reflected arrays, conditional fluctuations, rates and directional operators. |
| dependency | [the gain on real subspaces](Yin_C_F0734_v1.md#statement) | Padded product and terminal norms, the inverse substitution and real dimension gain. |
| dependency | [two orientations of each rotating component](Yin_C_F0731_v1.md#statement) | Phases and diagonal blocks in the two physical orientations. |
| dependency | [upper triangular flags](Yin_C_F0735_v1.md#statement) | Fixed triangular flags and controlled diagonal action. |
| dependency | [the ordered norm estimate](Yin_C_F0741_v1.md#fourier) | Individual bounds on the strict triangles. |
| dependency | [the projected Gaussian estimate](Yin_C_F0735_v1.md#exterior) | Projection of independent Gaussian lists off triangular columns. |
| dependency | [the ordered estimate (3)](Yin_C_F0741_v1.md#nets) | Ordered contradiction with a positive fraction of observing rows at each of the required precisions. |
| dependency | [repeated phase identity](Yin_C_F0726_v1.md#most) | Preserving a word after a repeated letter by switching signs. |
| dependency | [the inverse block identity](Yin_C_F0734_v1.md#actions) | Drift identity and noise images in the weighted spaces. |
| dependency | [the elimination on the two ends](Yin_C_F0731_v1.md#shrink) | End recursion using one substitution per direction. |
| dependency | [the positive word construction](Yin_C_F0735_v1.md#length) | Inserting a polynomial identity on the noisy factors before shortening the words. |
| dependency | [the growing level count](Yin_C_F0736_v1.md#columns) | Quotient form of the quantile construction. |
| dependency | [the scalar test](Yin_C_F0737_v1.md#scalar) | Placement of one drive and one axis at a given level. |
| dependency | [single-level terminal representations](Yin_C_F0737_v1.md#separate) | Conditional target hypothesis in the quotient application, with the corresponding ordered conversion required. |
| dependency | [the old equations with arbitrary variables in the kernel](Yin_C_F0736_v1.md#equations) | Free variables for the missing directions after taking a quotient. |

### Decision rotated-observations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:55 |
| status | proved |
| reason | The independent review verifies the conditional exterior test, both signs through successive length cutoffs, and restoration from arbitrary flags after including the short measurements. The quotient uses one common subspace of bounded dimension for the level stack, and the loss in logarithmic precision is smaller than the available margin. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both signs from a positive fraction](#statement) | Uniform weighted recovery for a rotating ordered array with a growing number of levels, subject to the additional short products on the bounded support. |
| argument | [Subspace projection and estimates](#argument) | Unobserved sites, squared exterior norm, visibility and advancing the length through successive intervals. |
| support | [Short products](#flags) | Noiseless layers and the need for the stated extra measurements on the support. |
| support | [Quotient before normalization](#quotient) | A single space of bounded dimension for the missing measurements on the support. |
| support | [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [ordered array hypotheses](Yin_C_F0741_v1.md#statement) | Independent reflected arrays, conditional fluctuations, rates and directional operators. |
| dependency | [the gain on real subspaces](Yin_C_F0734_v1.md#statement) | Padded product and terminal norms, the inverse substitution and real dimension gain. |
| dependency | [two orientations of each rotating component](Yin_C_F0731_v1.md#statement) | Phases and diagonal blocks in the two physical orientations. |
| dependency | [upper triangular flags](Yin_C_F0735_v1.md#statement) | Fixed triangular flags and controlled diagonal action. |
| dependency | [the ordered norm estimate](Yin_C_F0741_v1.md#fourier) | Individual bounds on the strict triangles. |
| dependency | [the projected Gaussian estimate](Yin_C_F0735_v1.md#exterior) | Projection of independent Gaussian lists off triangular columns. |
| dependency | [the ordered estimate (3)](Yin_C_F0741_v1.md#nets) | Ordered contradiction with a positive fraction of observing rows at each of the required precisions. |
| dependency | [repeated phase identity](Yin_C_F0726_v1.md#most) | Preserving a word after a repeated letter by switching signs. |
| dependency | [the inverse block identity](Yin_C_F0734_v1.md#actions) | Drift identity and noise images in the weighted spaces. |
| dependency | [the elimination on the two ends](Yin_C_F0731_v1.md#shrink) | End recursion using one substitution per direction. |
| dependency | [the positive word construction](Yin_C_F0735_v1.md#length) | Inserting a polynomial identity on the noisy factors before shortening the words. |
| dependency | [the growing level count](Yin_C_F0736_v1.md#columns) | Quotient form of the quantile construction. |
| dependency | [the scalar test](Yin_C_F0737_v1.md#scalar) | Placement of one drive and one axis at a given level. |
| dependency | [single-level terminal representations](Yin_C_F0737_v1.md#separate) | Conditional target hypothesis in the quotient application, with the corresponding ordered conversion required. |
| dependency | [the old equations with arbitrary variables in the kernel](Yin_C_F0736_v1.md#equations) | Free variables for the missing directions after taking a quotient. |
| review | [Independent review](../audits/reviews/Yin_R_F0746_v1.md#finding) | Independent review of growing-dimensional recovery from a positive fraction on ordered arrays and the short-product quotient. |
