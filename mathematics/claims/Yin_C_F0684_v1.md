---
author: Yin
---

# Simultaneous recovery of a signed sum and two weighted terms at the actual sample

<a id="statement"></a>
## The site and operator estimates

Use [the nearly signed strict numerator](Yin_C_F0671_v1.md#statement) for the [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators), with each strict factor of \(Q\) carrying noise.
Use independent Hermitian arrays under (L-off), (D-trunc) with any coupling across sizes, allowing deterministic subsequences.
Use [the reduced equations and notation (1)–(3)](Yin_C_F0682_v1.md#statement), including the bounded selector hypothesis, with
\[
             Z_j=\sigma_j W_j^{\mathsf T},\qquad
             \delta_j=(1-\sigma_j)d_j,\qquad
             \zeta=\min(1,e_*+h_*).
\]
Here \(W_j\) are the letters after the deterministic gauges and we use [the drift fit (7)–(8)](Yin_C_F0586_v1.md#field) with its estimates on the regular compact sets.
In particular the real shifts are independent of the level, determined by the diagonal data and deterministic specifications, and tend to zero.
Use \(h=C h_*\) in the reduced equations.

Use the second ordinary sites and translations of [the all-site estimate (1)–(2)](Yin_C_F0680_v1.md#statement), containing the fitted output translations in (7) of the drift fit, closed under conjugation.
Take a common construction for both orientations.
Write \(A,T,O,m_n,\mathcal E\) as in that estimate, \(O_1=O\setminus A\), and \(\mathcal E^b\) for the copies of \(\mathcal E\) in \(b\) channels.
The unbordered channel order is \(D\).
Consider two columns on \(O\), in the respective current coordinates, with
\[
  \widetilde A^+(W)x^+=f_+\pmod{\mathcal E^D},\qquad
  \widetilde A^-(Z)x^-=f_-\pmod{\mathcal E^D},                          \tag{1}
\]
where the arrays in all these equations have been restricted to the ordinary square.
Use the middle input components \(v_\pm\) and a fixed allowed marked row \(s_\pm=e_i^{\mathsf T}\pi_{\rm mid}\widetilde A_*^\pm x^\pm\) from the reduced equations.
Observations and targets, in three groups each, are
\[
 \begin{split}
      \mathcal L&=(s_++s_-,\ \zeta s_+,\ \zeta s_-),\\
      \mathcal Y&=(v_++\tau v_-,\ \zeta v_+,\ \zeta v_-).              \tag{2}
 \end{split}
\]
Take \(0<\eta<1\).
Almost surely eventually on the corresponding regular compact sets the following bounds hold simultaneously, with constants allowed to depend on the fixed data.
Use \(I\subset O,\ |I|\ge\eta n\).

1. If \(f_\pm\) are both supported on \(S\subset O_1\) of size at most \(m_n\), then
   \[
                         \|\mathcal Y\|
                     \le e^{C(\log n)^2}\|\mathcal L|_I\| .            \tag{3}
   \]
   No bound on \(f_\pm\) or either column is required.
2. Let \(u\) range over \((\mathbb C^b)^{O_1}\) with a fixed number of input channels.
   Use arbitrary linear \(x^\pm(u)\) satisfying (1) with \(f_\pm=C_\pm u\), where \(C_\pm\) are arbitrary sitewise channel maps identical at all sites, extending the input by zero.
   Write \(\mathcal L u,\mathcal Y u\) for (2).
   For \(P\subset\mathbb C^I\) a subspace write
   \[
                 \mathcal L_P u=\pi_{(P^3)^\perp}((\mathcal L u)|_I).
   \]
   Let \(r\) be a nonnegative integer, and \(M\ge0\), with
   \[
       s_{r+1}^{\downarrow}(\mathcal L_P)\le M,\qquad
                          k=r+3\dim P+1\le m_n ,
   \]
   where singular values decrease and are continued by zero.
   There is a scalar site space \(V_{I,P}\subset\mathbb C^O\), common to every choice of level, linear maps, \(r,M\) and input, satisfying
   \[
    \begin{split}
         \dim V_{I,P}&\le C(1+\log n)^2\dim P,\\
      \operatorname{dist}\big(\mathcal Y u,V_{I,P}^{3p}\big)
         &\le \exp\!\left(C((\log n)^2+k\log(e n/k))\right)
                         \big(M\|u\|+\|\mathcal L_P u\|\big).         \tag{4}
    \end{split}
   \]
   The space can use the sample, the auxiliary preparation, \(I,P\) and the fixed data.
   It can be specified before any independent probes if the preparation in this application uses no such probes.
   In particular the channel maps can vary with the level and the probes in the resulting simultaneous bounds.

A repeated probe in the two roles in (1) is permitted.
The right sides only have to factor through the one common input as specified.
In (3) one may include in \(\mathcal E\) any of the allowed independent columns masked to vanish on the deterministic reserved interval \(A\), keeping the original \(T\), while using (4) without them.
In particular this treats a full list of Gaussian source columns masked to \(O_1\) in the site estimate.
Use the corresponding two spaces in the hypotheses on (1).
The same conclusions hold for any fixed finite list of marked rows, on common events.
These bounds include the case \(\zeta=0\) and have no inverse power of the weight.

<a id="argument"></a>
<a id="residual"></a>
## Changing the letters after reducing the equations

The all-site estimate can be used on each \(B^\bullet\) of the reduced equations.
In fact the first strict tuple is the original rational \(K_j\), and the subsequent strict tuples are constant or changed by the predetermined small drift shifts.
Thus the second finite maps use only the allowed auxiliary information.
The joint noise kernels of the first systems vanish.
The same ordinary construction works for the fitted equations by taking the sum of the independent spaces and their conjugates and the union of the endpoint sets as in (1) of the all-site estimate.
The estimate of a projected error persists on a further ordinary restriction when one takes the restriction of its allowed space and includes the extra omitted columns.
The first system and its noise left inverse have the uniform bounds there.
We use all these facts with fixed \(\rho<\min(\eta/3,1/4)\) as in that proof.

Use the reduced columns \(y_\pm\) from the respective surjections.
Denote by \(g_\pm\) the images of \(f_\pm\) under the output surjections, so modulo the appropriate channel copies of \(\mathcal E\)
\[
                     H^+(W)y_+=g_+,\qquad
                     H^-(Z)y_-=g_- .
\]
Let \(R\) be the minus drift correction in (3) of the reduced equations, and put
\[
  \Delta_j=W_j-Z_j-\delta_j I_O,\qquad
  \mathcal D=I_O\otimes R+\sum_{j>0}\Delta_j\otimes H^-_j .
\]
The common equation on \((y_+,y_-)\) has coefficients \(H^c(W)\) and right side
\[
                              (g_+,g_-+\mathcal D y_-)
\]
modulo the indicated translations.
We claim that
\[
                  \|\pi_{\mathcal E^\perp}\mathcal D\|
                                     \le C n^3\zeta ,                 \tag{5}
\]
repeating the projection in all channels.
The assertion at \(\zeta=1\) uses only the ordinary norm bound of the all-site argument and bounded coefficients.

For \(\zeta<1\), first use (7) of the fit.
Writing \(K_j=\sum_\nu b_\nu k_{\nu j}\) in the fixed complex basis of its entries, it gives the projected bound \(C n e_*\) for every \(\sum_j\Delta_j\otimes k_{\nu j}\).
Consequently it gives this bound, up to fixed factors, for \(K_j\) itself and for the original numerator coefficients \(M_j\), by their bounded input and output changes.
It gives it also for \(\sigma_j M_j^{\mathsf T}\), since \(\sigma_j K_j^{\mathsf T}=\tau K_j\), and for the entries of the denominator corner \(Q_j\).
For \(j>0\) the two outside diagonal blocks of the original minus orientation have coefficients \(\sigma_j\bar Q_j\).
Indeed the original plus blocks are \(Q_j^*\).
The shifts are real, vanish on positive letters, and \(\overline{\Delta_j}=-\sigma_j\Delta_j\) by Hermitian symmetry.
Thus conjugation of the projected bound on the \(Q_j\) proves the required one for these minus blocks, since \(\mathcal E\) is closed under conjugation.
The original links of the three groups are drift terms.
Consequently the whole minus physical noise list satisfies the projected estimate, including after any of the bounded channel changes.
To pass to \(H^-_j\) use the output surjection on the left and a bounded right inverse of the input surjection on the right, the same maps for all \(j\).
Finally \(\|R\|\le C h_*\).
This proves (5), including exact vanishing of the projected map at zero weight.

<a id="three"></a>
## The three unknowns

Write
\[
      w_+=\zeta F_+ y_+,\qquad
      w_-=\zeta F_- y_-,\qquad w_c=F_c(y_+,y_-).
\]
Their equations modulo copies of \(\mathcal E\) are
\[
 \begin{split}
        B^+(W) w_+&=\zeta E_+g_+,\qquad
        B^-(Z) w_-=\zeta E_-g_-,\\
        B^c(W) w_c&= E_c(g_+,g_-)+E_c(0,\mathcal D y_-) .             \tag{6}
 \end{split}
\]
The observations are the three entries of \(\mathcal L\) in the corresponding order.
By (2) of the reduced calculation, \(\zeta y_\pm=L_\pm w_\pm\) exactly.
Hence the last term of (6), modulo the translations, has norm bounded by \(C n^3\|w_-\|\), also when \(\zeta=0\).

For (3) apply [the all-site estimate (2)](Yin_C_F0680_v1.md#statement) with both extra spaces zero to each of the first two equations, using \(S\) as sparse sources.
Thus \(\|w_+\|+\|w_-\|\le e^{C(\log n)^2}\|\mathcal L|_I\|\).
With the preceding bound on the additional residual the same estimate applies to \(w_c\).
Finally (3) of the reduced equations expresses the first target by a bounded channel map of \(w_c\) with an error at most \(C\zeta\|(y_+,y_-)\|\), since \(h\le C\zeta\) for the stated fit at large sizes.
The other two targets are bounded channel maps of the individual \(w_\pm\).
This proves (3) and, in the same setting, the stronger bound
\[
             \|w_+\|+\|w_-\|+\|w_c\|
                         \le e^{C(\log n)^2}\|\mathcal L|_I\| .        \tag{7}
\]

<a id="sparse"></a>
## Bounding the force on a small subspace of test inputs

Use the [sparse argument for the sitewise force](Yin_C_F0647_v1.md#forcing) with these three equations.
For clarity we include the simultaneous choice needed here.
Assume the singular bound in part 2.
In the input space there is a subspace of codimension at most \(k-1\) on which
\(\|(\mathcal L u)|_I\|\le M\|u\|\).
Indeed restrict to the small singular subspace and also kill the component in \(P^3\).
For \(u\) there supported on at most \(k\) sites, (7) bounds all three \(w\)'s by \(e^{C(\log n)^2}M\|u\|\).
Apply (6), project off \(\mathcal E\) and use (5).
It follows that each of
\[
                  \zeta E_+g_+,\qquad
                  \zeta E_-g_-,\qquad E_c(g_+,g_-)                    \tag{8}
\]
after that projection has norm at most \(e^{C(\log n)^2}M\|u\|\).
This does not require separate bounds on the unweighted forces \(g_\pm\).

Each term of (8) is a sitewise channel map of \(u\).
The projection off \(\mathcal E\) on \(O\), following extension by zero from \(O_1\), has at least \(|O_1|-\dim\mathcal E=n-o(n)\) singular values one.
Choose \(k\) corresponding orthonormal right vectors and use Cauchy–Binet on their matrix.
Some restriction to \(k\) sites has determinant modulus at least \(\binom{|O_1|}{k}^{-1/2}\).
Its norm is at most one, so its least stretch has this same lower bound.
On those \(k\) coordinates the projection following extension has at least this stretch by retaining these \(k\) right components.
For each one of the \(b\) input channels there is a unit column on these sites, in that channel alone, belonging to the subspace just tested.
The estimates on these columns bound every channel map in (8) in norm by
\[
               B_*=\exp\!\left(C((\log n)^2+k\log(e n/k))\right) M    \tag{9}
\]
using \(\binom nk\le(e n/k)^k\).
This bound now applies on all inputs and before projection.

<a id="spaces"></a>
## The simultaneous spaces

For arbitrary \(u\), put \(b(u)=B_*\|u\|+\|\mathcal L_P u\|\).
Use the all-site estimate on each individual equation of (6), with \(P\) as the extra observation space, no sparse sites and no extra equation space.
By (9) we obtain scalar site spaces \(V_\pm\), each of dimension at most \(C(1+\log n)\dim P\), with
\[
     \operatorname{dist}(w_\pm,V_\pm^{\dim B^\pm})
                            \le e^{C(\log n)^2} b(u).
\]
Here \(\dim B^\pm\) denotes the channel order.
We have taken the sum of the individual scalar coordinate images of the recovered space, which costs only a fixed factor.
In particular the bound transfers to \(\zeta y_\pm\) using \(L_\pm\).
These choices are independent of \(C_\pm\), the actual columns and the level.

Set
\[
            U_*=V_-+\sum_{j>0}(W_{j,O,O} V_-+Z_{j,O,O} V_-).
\]
The term \(E_c(0,\mathcal D y_-)\) in (6) is within \(e^{C(\log n)^2} b(u)\) of the channel copies of \(\mathcal E+U_*\).
For positive \(\zeta\) approximate \(\zeta y_-\) by the channel copies of \(V_-\).
The image of this approximant under \(\mathcal D/\zeta\) lies in the channel copies of \(U_*\) by the explicit linear form of \(\mathcal D\).
Its size is immaterial.
The error is estimated after projection off \(\mathcal E\) by (5), which cancels the division by the weight.
For zero weight (5) puts the entire term in the translations.

Use the all-site estimate on the common equation with the same \(P\) and the copies of \(U_*\) as additional equation space.
The first term on the right is covered by (9).
We obtain a scalar space \(V_c\) of dimension at most \(C(1+\log n)^2\dim P\) with the same error estimate for \(w_c\), increasing \(C\).
Take \(V_{I,P}=V_++V_-+V_c\).
Use the last identity of (3) of the reduced equations.
For positive \(\zeta\) its error is a uniformly bounded sitewise channel map of \((\zeta y_+,\zeta y_-)\), and for zero \(\zeta\) it vanishes.
The distances of the three targets therefore give (4).

Every application of the all-site estimate used spaces determined by the ordinary data, \(I,P\) and the fixed systems, including the shifted constant diagonal lists.
No choice of the subspace used to get (9) enters them.
The inverses, row selections in a fixed order, and spans in [the exterior construction](Yin_C_F0680_v1.md#exterior) and [the final coefficient count](Yin_C_F0680_v1.md#dimension) can be taken measurably by finite rank tests.
For instance to select inverse rows first discard all nonzero kernel rows and then the remaining rows above the specified inverse norm threshold.
Use zero spaces as fallback if the tests fail.
The extra masked columns for (3) are allowed by the same preparation and can be omitted from this construction for (4).
This proves all the simultaneity assertions.

## Current assessment

[Selected decision](#decision-three-observations-reviewed)

## Assessment history

### Decision three-observations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:15 |
| status | open |
| reason | The proposed estimate uses the two separate measurements to control the common residual modulo the fixed output space. The sitewise force and dimension bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous recovery](#statement) | Both the sparse assertion (3) and the uniform operator estimate (4), with weights that may vanish. |
| argument | [Changing letters](#argument) | Projected discrepancy, three equations, sparse bounds and the common output spaces. |
| support | [Force](#sparse) | Recovering all sitewise force coefficients after the projection. |
| support | [Spaces](#spaces) | Two uses of the all-site estimate and independence of the probes. |
| dependency | [the nearly signed strict numerator](Yin_C_F0671_v1.md#statement) | Numerator, compatible sign and deterministic choices of gauges. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context on singular sizes. |
| dependency | [the reduced equations and notation (1)–(3)](Yin_C_F0682_v1.md#statement) | Two individual row systems, common equation and the error on the reduced inputs. |
| dependency | [the drift fit (7)–(8)](Yin_C_F0586_v1.md#field) | Projected matrix error, real shifts and exact noise identities. |
| dependency | [the all-site estimate (2)](Yin_C_F0680_v1.md#statement) | Construction, finite maps, common space for all levels and permission for extra masked probes. |
| dependency | [sparse argument for the sitewise force](Yin_C_F0647_v1.md#forcing) | Coordinate minor argument and the context for the operator estimate. |
| dependency | [the exterior construction](Yin_C_F0680_v1.md#exterior) | Selection of the exterior inverse and its support. |
| dependency | [the final coefficient count](Yin_C_F0680_v1.md#dimension) | Coefficient spans common to all levels. |

### Decision three-observations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:22 |
| status | proved |
| reason | The independent review verifies the projected discrepancy of the actual minus list, the sparse test on the common input, and the two successive choices of spaces. The whole family can be fixed before the probes, while the actual selection of its indices may use the probes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous recovery](#statement) | Both the sparse assertion (3) and the uniform operator estimate (4), with weights that may vanish. |
| argument | [Changing letters](#argument) | Projected discrepancy, three equations, sparse bounds and the common output spaces. |
| support | [Force](#sparse) | Recovering all sitewise force coefficients after the projection. |
| support | [Spaces](#spaces) | Two uses of the all-site estimate and independence of the probes. |
| dependency | [the nearly signed strict numerator](Yin_C_F0671_v1.md#statement) | Numerator, compatible sign and deterministic choices of gauges. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context on singular sizes. |
| dependency | [the reduced equations and notation (1)–(3)](Yin_C_F0682_v1.md#statement) | Two individual row systems, common equation and the error on the reduced inputs. |
| dependency | [the drift fit (7)–(8)](Yin_C_F0586_v1.md#field) | Projected matrix error, real shifts and exact noise identities. |
| dependency | [the all-site estimate (2)](Yin_C_F0680_v1.md#statement) | Construction, finite maps, common space for all levels and permission for extra masked probes. |
| dependency | [sparse argument for the sitewise force](Yin_C_F0647_v1.md#forcing) | Coordinate minor argument and the context for the operator estimate. |
| dependency | [the exterior construction](Yin_C_F0680_v1.md#exterior) | Selection of the exterior inverse and its support. |
| dependency | [the final coefficient count](Yin_C_F0680_v1.md#dimension) | Coefficient spans common to all levels. |
| review | [Independent review](../audits/reviews/Yin_R_F0688_v1.md#finding) | Independent review of all-site and operator recovery of the signed sum and both weighted terms. |
