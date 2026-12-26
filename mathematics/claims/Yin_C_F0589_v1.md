---
author: Yin
---

# The last singular direction and centered comparison for the negative transpose sign

<a id="statement"></a>
## Centered comparison from the first projections

Use the [signed field preparation](Yin_C_F0586_v1.md#statement) for the [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) with \(\tau=-1\).
Thus the independent Hermitian triangular arrays satisfy (L-off) and (D-trunc), with any coupling across sizes.
Retain only active noises.
In the given channel coordinates the tuple \(K_0,\ldots,K_g\) of order \(q\) over a fixed finite extension of \(\mathbb C(z)\) is [strictly expanding](Yin_C_F0424_v1.md#statement) and
\[
 K_0^{\mathsf T}=-K_0,\quad K_j^{\mathsf T}=-\sigma_j K_j,\qquad
 \sum_{j=1}^g\mathbb E
     \|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n)
\]
for signs \(\sigma_j\), where the circle removes the diagonal.
Mark a color of least active rank \(r\ge2\) with coefficient invertible in its first \(r\) slots and zero elsewhere.
Write \(\sigma\) for its input sign.
Use the [deterministic site gauge](Yin_C_F0584_v1.md#phase) of that color and let
\[
                  M=I_n\otimes K_0+\sum_j W_j\otimes K_j
\]
use the transformed arrays.
This conjugation leaves the determinant unchanged.

Take the [prescriptions](Yin_C_F0586_v1.md#test) and [site construction](Yin_C_F0586_v1.md#sites) with the fixed choices specified [below](#choices).
Their inputs include the [many-column implication](Yin_C_F0583_v1.md#statement) and [channel and site comparison](Yin_C_F0584_v1.md#statement).
Use also (1) and (4) of the [projection estimates](Yin_C_F0587_v1.md#statement), detailed as [explicit inputs below](#inputs).
We prove that almost surely on sizes where \(M\) is invertible over the field,
\[
           n^{-1}\log|\det M|-c_n\longrightarrow q\,l(M(s))
\]
for real \(c_n\) common to the disks and sheets, in every finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
Here \(s\) is a free standard semicircular tuple and \(l\) is the free log determinant with normalized channel trace.
More precisely, for the original ordinary sites \(O\) and channel change \(G\) below, there are level-independent ordinary removed spaces of dimension \(o(n)\) whose orthogonal complementary projections \(P\) satisfy
\[
        n^{-1}\log K_*\big(P(M^{-1})_{O,O}G P^{\mathsf T}\big)
                           \longrightarrow0
\]
in area on compact regular regions on all sheets, for the [rank-two test](Yin_C_F0544_v1.md#statement).
The argument makes no assertion of eventual field invertibility.

In the last singular direction the common variation of a principal cofactor can vanish when the two normalized inverse columns coincide.
We test the difference of these columns against extra sources.
The derivative detects a symmetric combination of two deleted inverses, each of which can still be large.
We first estimate the coefficients of this combination where both the desired scalar and the central observations vanish.
The independent prescription controls the cost of transferring the equations on that subspace.
Then a second differentiation and interpolation of a few rows recover the estimate for one specified combination of sources.

<a id="argument"></a>
<a id="inputs"></a>
## Ordinary equations and initial projections

Take the [original ordinary sites](Yin_C_F0502_v1.md#ordinary) with initial interval \(A_0\), omitted set \(T_0\), ordinary set \(O=T_0^c\) and correction range \(\mathcal J_0=\sum_j\operatorname{ran}W_{j,O,T_0}\) in site coordinates.
Use the [principal change](Yin_C_F0509_v1.md#ordinary) and the [channel fit](Yin_C_F0586_v1.md#field), writing
\[
 \begin{split}
 H&=M_{T_0,T_0}+\delta_n I,\qquad
 L=M_{O,O}-M_{O,T_0}H^{-1}M_{T_0,O},\\
 N&=G^{-1}M,\qquad L'=G^{-1}L,\qquad C=(L')^{-1}=L^{-1}G .
 \end{split}
\]
Use any prescribed deterministic \(\delta_n\) where \(H,L\) are invertible over the field, with the empty block convention.
We will choose the approximation also for the second exterior power.
Use \(G\) for the channel matrix and its repetitions over sites.
On each compact regular patch it and its inverse are uniformly bounded and have expressions of bounded degree with common denominators bounded above and away from zero.
It preserves the active coordinate space.
After left multiplication by \(G^{-1}\) the marked block \(B\) and its inverse are bounded and \(B^{\mathsf T}=-\sigma B\).
All statements on patches use the finite exclusions of the indicated results.

Write \(A\supseteq A_0,\ T\supseteq T_0,\ O'=T^c,\ \Omega=O'\setminus A\) for the second preparation.
Sets of sites include all their channels unless a coordinate is specified.
Use its level-independent error \(\varepsilon\), \(\zeta=\min(1,\varepsilon)\) and enlarged output space \(\mathcal E=\mathcal D\otimes\mathbb C^q\) on \(O'\).
The sizes \(|A|,|T|,\dim\mathcal D\) are \(o(n)\) almost surely.
The available sites below are those of the [second erasure](Yin_C_F0586_v1.md#sites), contained in \(\Omega\) and in the original available set.
In particular, modulo \(\mathcal E\),
\[
 N_{O',O'} v|_{O'}=
 \begin{cases}
 f|_{O'} &\text{if }L'v=f,\\
 -f|_{O'}+O(n^4\varepsilon\|v|_{O'}\|)&\text{if }(L')^{\mathsf T}v=f .
 \end{cases}                                                          \tag{1}
\]
Indeed the two original correction ranges are contained in \(\mathcal J_0\otimes\mathbb C^q,\overline{\mathcal J_0}\otimes\mathbb C^q\), respectively.
Both vanish on restriction followed by passage to the quotient, as do the columns from \(O\setminus O'\), since \(\mathcal D\) contains all the new omitted ranges and their conjugates.
The second identity then uses (2) of the signed preparation.
Multiplication by \(G\) preserves the output space and restores the original coefficients for the [enlarged polynomial test](Yin_C_F0545_v1.md#visibility).
The ordinary force and recovery estimates continue to use the original ranges.

Use the [grid heights](Yin_C_F0524_v1.md#heights) with \(b_n\) reserved for the mark intensity, \(b_*=\log n,\ g_0=n/b_*^6,\ w=n^{1-1/1000},\ \gamma=1/2500\).
The disks \(D\) have radius \(n^{-1/200}\), bounded overlap and \(D^+=n^{2\gamma}D\).
For \(0\le j\le H_0=\lceil400q^2 b_*\rceil\) let \(v_j\) be the log supremum on \(D^+\) of the largest absolute minor of order \(q|O|-j\) in \(L\) times \(|\det H|\).
A good point of \(D\) is a regular invertible evaluation with all these logarithms within \(w\) of the respective suprema.
Write
\[
 \begin{split}
  t&=v_1-v_0,\qquad u=(v_2-v_1)^+,\qquad
                Z=e^{-v_1}\det H\,\operatorname{adj}(L)G,\\
 \chi&=\|(Z-Z^{\mathsf T})_{\Omega,\Omega}\|_{D^+},\qquad
 d_*=\log^+(e^t\chi),\qquad a_*=\log^+(e^t\zeta),\\
 m&=\max(u,d_*,a_*),\qquad m_-=\min(t/2,m),\qquad
 e_0=e^{-t+\max(d_*,a_*)}.
 \end{split}
\]
Use \(\log0=-\infty,\ \log^+0=0\).
For increasing singular values of \(L\) write \(\ell_j=\log^-s_j(L)\), with paired right singular bases \(y_j,\widetilde y_j\) for \(L,L^{\mathsf T}\) so that \(L^{-1}=\sum_j s_j(L)^{-1}y_j\widetilde y_j^{\mathsf T}\).
Thus \(|\ell_1-t^+|,|\ell_2-u|\le3w\) at good points.

Here are the two [projection estimates](Yin_C_F0587_v1.md#statement) in the form needed, including the [original higher-index inputs](Yin_C_F0587_v1.md#argument).
Fix a log allowance \(\alpha>0\) and put \(B_\alpha=e^{\alpha n}\).
On each fixed compact regular region take the level-independent ordinary removed spaces given by these estimates, with arbitrarily small fixed dimension fractions.
The following bounds hold at good points off vanishing base area almost surely on the sizes in use.
The allowances can be taken independently of the fixed widths used below.
Take their sum, the images under all channel matrix units and the axes in \(O\setminus\Omega\), with complementary orthogonal projection \(P_0\).

* For \(2\le j\le H_0\) we use
\[
 e^{\ell_j}\|P_0|_{\operatorname{span}(y_1,\ldots,y_j)}\|,\qquad
 e^{\ell_j}\|P_0|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_j)}\|
                                         \le B_\alpha .
\]
  For \(j>r\) one may use the [higher-index projections](Yin_C_F0540_v1.md#ordinary), with the [ordinary tail](Yin_C_F0502_v1.md#statement) \(\ell_{H_0+1}=O(b_*^2)\).
* For \(t>2u+100\alpha n\) we use projected norms at most \(B_\alpha e^{-m_-}\) on \(y_1,\widetilde y_1\).
  The same form up to bounded factors holds on \(y_1,G^{\mathsf T}\widetilde y_1\) since the removed space is invariant under channel maps.
  It suffices to have the estimates on \(\Omega\), or directly for the transformed lines, with arbitrarily small slack in the exponents.

We may use smaller preliminary tolerances to allow Borel choices and enlargement.
A qualified point satisfies the original good point tests, the first premise and the tail.
The second premise is needed only for the final comparison.
Only the dimensions, original qualified point estimates and support of \(P_0\) are used during the new trial.
In particular \(P_0\) need not be frozen before any mark.
For a single-size Borel choice use the [grid selection](Yin_C_F0546_v1.md#argument).
At the given dimension budgets minimize the joint area of failure of the projection bounds to within \(1/n\) over rational complex spans, using the first qualifying tuple in an enumeration.
The stronger estimates with \(\alpha/2\) give the needed comparison by continuity at each fixed rank and bounded convergence of the upper failure indicators.
Take the channel images and the additional axes after this choice, which can only decrease the projected norms.

Use \(X\lesssim Y\) for an upper bound up to deterministic factors \(e^{o(n)}\) uniform on the tested configurations on the patch.
We display the losses in \(B_\alpha\) separately.
The original test constants and powers of \(e^{g_0}\) at each fixed stage, together with the subexponential prescription costs, can be taken \(e^{o(m_n)}\) for some deterministic \(m_n=o(n)\) with \(g_0=o(m_n)\), as specified in the [order of choices](#choices).
We will also use factors \(e^{O(m_n)}\) with bounded exponents independent of the increasing widths.

<a id="reduction"></a>
## Reduction to one pivot with a large symmetric column

Write \(C=s_1(L)^{-1}y_1(G^{\mathsf T}\widetilde y_1)^{\mathsf T}+C_2\).
At qualified points
\[
  \|C_2\|\lesssim e^u,\quad
  \|P_0 C_2\|+\|P_0 C_2^{\mathsf T}\|\lesssim B_\alpha,\quad
  \|P_0 y_1\|+\|P_0G^{\mathsf T}\widetilde y_1\|\lesssim B_\alpha e^{-u}.
\]
Indeed apply the first premise separately to each singular summand through \(H_0\), use the tail in operator norm and commute the projection with the channel matrices.
For \(t\le2u+100\alpha n\) this gives \(\log^+\|P_0 C P_0^{\mathsf T}\|\le102\alpha n+o(n)\).
In what follows take \(t>2u+100\alpha n\).

A pivot \(j\) is the first coordinate of an available site of \(\Omega\).
Use the same letter for a coordinate index and use \(e_j\) for its insertion.
At a specified qualified point \(z_*\in D\), require regularity
\[
              |(y_1)_j|,\quad |(G^{\mathsf T}\widetilde y_1)_j|
                                                  \ge e^{-b_*^4}.
\]
The two [ordinary polynomial tests](Yin_C_F0539_v1.md#statement) give this off an arbitrarily small fixed fraction of sites, since both original residuals are exponentially small and the changed row has norm bounded below.
Put
\[
 \begin{split}
 \beta_j&=Z_{jj},\qquad x_j=C e_j/C_{jj},\qquad y'_j=C^{\mathsf T}e_j/C_{jj},\\
 R_j&=C-C_{jj}x_j(y'_j)^{\mathsf T},\qquad D_j=R_j+R_j^{\mathsf T},\\
 \Gamma_j&=\|\beta_j(D_j)_{\Omega,\cdot}P_0^{\mathsf T}\|_{D^+},\qquad
 s_j^*=\min(t,t+\log\Gamma_j).
 \end{split}
\]
Here \(R_j\) is the inverse with the scalar pivot deleted, padded by zeros.
The prime distinguishes the normalized transpose column from the original singular basis.

We record the [weighted cofactor bounds](Yin_C_F0546_v1.md#pivots) in these coordinates.
Any complementary order-\(k\) minor of \(L'\) multiplied by \(\det H(\det G)^{|O|}\), with \(\det G\) for one site, is up to sign \(\det H\det L\) times a \(k\)-minor of \(C\).
Expand that minor in the minors of \(L^{-1}\) and \(G\).
By [Jacobi's identity](Yin_C_F0506_v1.md#inverse) and the [bordered determinant formula](Yin_C_F0504_v1.md#heights), after clearing a fixed common denominator to power \(k\), these are polynomial expressions of degree \(O_k(n)\) in the fixed field generators with arbitrary numerical coefficients.
Their suprema on \(D^+\) are at most \(e^{v_k+O_k(\log n)}\) for fixed \(k\).
This gives polynomial representations after bounded clearing of \(\beta_j x_j,\beta_j y'_j,\beta_j R_j\), the last by order two.
All lower and upper tests below allow such clearings since the factors and their reciprocals are bounded on the patch.
We keep the unmodified definitions of the heights.

At \(z_*\) a regular pivot has \(|\beta_j|\ge e^{-O(w)}\).
Indeed \(\log|C_{jj}|=t+O(w)\) by the leading term and gap, and \(\log|e^{-v_1}\det H\det L|=-t+O(w)\).
Require at a passing pivot in addition that the three norms defining
\[
        \Gamma_j,\quad \|\beta_jR_jP_0^{\mathsf T}\|_{D^+},\quad
                      \|\beta_j R_j^{\mathsf T}P_0^{\mathsf T}\|_{D^+}
\]
are attained within a factor \(e^w\) at \(z_*\), ignoring zero tests.
These tests cost a small fraction of sites off vanishing area by the [integrated oscillation estimate](Yin_C_F0500_v1.md#oscillation), averaged over pivots as for the grid.
Use unscaled polynomial families because the scalar \(e^{-v_1}\) cancels and \(P_0\) is fixed over the levels.
By submean from \(z_*\) and the cofactor upper bound, \(|\beta_j|\ge e^{-g_0}\) on \(D\) off relative area \(O(w/g_0)\) for any selected regular pivot.
For example integrate the nonnegative deficit from the log upper bound on a disk centered at \(z_*\) of twice the radius of \(D\), then use Markov.
We use this argument also for the other weighted lower bounds below.

Where this cofactor lower bound holds, at good points,
\[
 |C_{jj}|\asymp e^t,\quad
 \|x_j\|+\|y'_j\|\lesssim1,\quad \|R_j\|\lesssim e^u,\quad
                 \|(x_j-y'_j)_\Omega\|\lesssim e^{-t+d_*}.
\]
Here and below \(\asymp\) means both subexponential inequalities.
The lower bound forces the two leading entries to have modulus at least \(e^{-O(g_0+w)}\) by the gap.
The normalized columns differ from the two leading columns normalized at \(j\) by at most \(e^{-t+u+O(g_0+w)}\).
For \(R_j\) use \(C(I-e_j(y'_j)^{\mathsf T})\), whose leading row is reduced by the latter factor.
The last bound uses just the \(j\)-th column of \(Z-Z^{\mathsf T}\) on \(\Omega\).
All these unprojected costs are at most \(e^{O(g_0+w)}\).
At qualified points the projected leading term and \(C_2\) bounds above give \(\|P_0R_j\|+\|P_0R_j^{\mathsf T}\|\lesssim B_\alpha\).
Consequently at a passing pivot the three displayed suprema are \(\lesssim B_\alpha\), in particular \(\Gamma_j\lesssim B_\alpha e^{s_j^*-t}\) including the zero convention.

For an orthogonal projection \(P\) off an enlargement of the initial spaces suppose \(\|Px_j\|+\|P y'_j\|\lesssim B_\alpha e^{-m'}\) for \(0\le m'\le t/2\).
Then
\[
 K_*(P C P^{\mathsf T})\lesssim
             B_\alpha^3(1+e^{d_*-m'}+e^{s_j^*-2m'}).
\]
In fact the compressed \(R_j\) has norm \(\lesssim B_\alpha\) and symmetric part of norm \(\lesssim B_\alpha e^{s_j^*-t}\).
The skew contribution of the leading term uses \(P(y'_j-x_j)\), costing at most \(B_\alpha e^{d_*-m'}\) up to the stated losses.
In each directional determinant of order two the leading term alone has determinant zero.
In the mixed term, replacing \(P y'_j\) by \(P x_j\) costs at most \(B_\alpha^2 e^{d_*-m'}\) up to the same losses.
The quadratic form left over sees only the symmetric part of the order-two adjugate, which is the adjugate of the symmetric part by linearity in order two.
This proves the bound, using \(\operatorname{ran}P\) supported on \(\Omega\).
For \(m'=t/2\) use the compressed norm directly.

The second premise gives \(m'=m_-\), since \(t-u>t/2+50\alpha n\).
Thus the only remaining case is
\[
              s_j^*>2m+60\alpha n\qquad
                          \text{at every passing pivot }j.              \tag{2}
\]
If one pivot fails this inequality, its bound suffices at log cost \(O(\alpha n)+o(n)\).
In (2) we have \(\varepsilon=\zeta<1\) since otherwise \(a_*=t\).
In particular \(e_0=\max(e^{-t+d_*},\varepsilon)\) there.
Choose one passing pivot \(j\) and abbreviate \(s=s_j^*,\ \Gamma=\Gamma_j\) in the local argument.
We will obtain the rate \(s/2\) up to \(2\alpha n\) on both leading lines for some such pivot.
The useful inequalities are
\[
 \Gamma\ge e^{-t+s},\quad e_0/\Gamma\le e^{-s+\max(d_*,a_*)},\qquad
 \varepsilon e^u/\Gamma\le e^{a_*+u-s}\le e^{-60\alpha n}.              \tag{3}
\]
Also \(\varepsilon e^u\le e^{-t+a_*+u}\le e^{-60\alpha n}\).
It need not be bounded by \(e_0\) up to subexponential factors.

<a id="pivot"></a>
## Designating a primary site and changing the pivot

Work on a member satisfying (2) at \(z_*\).
Take \(A_1=P_0^{\mathsf T}e\) for a coordinate vector \(e\) with
\[
       \|(\beta_jD_j A_1)_\Omega\|(z_*)\ge e^{-w}\Gamma/\sqrt{q|O|}.
\]
Test \(x_j,D_j A_1\) restricted to \(O'\).
In (1) the two forces of \(R_j A_1,R_j^{\mathsf T}A_1\) cancel off \(j\), since they are both \(A_1\) there in their own equations.
Thus off \(j\) the first column has zero residual modulo \(\mathcal E\) and the second has residual \(\lesssim \varepsilon B_\alpha\).
The \(j\)-th entries are one and zero, so the two-column volume is at least \(\|(D_j A_1)_{O'}\|\gtrsim\Gamma\).
Here \(\gtrsim\) reverses \(\lesssim\).
Orthonormalization costs \(\lesssim B_\alpha/\Gamma\), using the full projected bounds at \(j\).
By (3) the residual of the resulting isometry is below \(e^{-b_*^4}\).
The enlarged degree-two polynomial test on the first two active rows therefore gives, off an arbitrarily small fixed fraction of available sites, a determinant of modulus \(\gtrsim\Gamma\) for the original pair.
The lower bound here uses only the volume lower bound with \(e^{O(w)}\) loss and the site test, so it costs \(e^{O(w)}\) without \(B_\alpha\).

Designate such a primary site with first and second active coordinates \(i,l\), distinct from the site of \(j\).
Require it also regular, with the additional row tests below.
For each such choice the determinant lower bound persists up to \(e^{O(g_0)}\) off vanishing relative area of \(D\).
Indeed weight the determinant by \(\beta_j^2\).
Both observed rows belong to \(\Omega\), so its supremum on \(D^+\) is at most \(e^{O(w)}\Gamma\) by the definition of \(\Gamma\).
Apply submean from \(z_*\).
The same argument gives lower bounds \(e^{-O(g_0)}\) for \(\beta_i,\beta_j\) and for the \(i\)-th entries of \(\beta_j x_j,\beta_j y'_j\), by regularity and the leading gap at \(z_*\).

At the resulting good points put
\[
 A'=A_1-e_j x_j^{\mathsf T}A_1,\qquad
 X=I-x_j e_i^{\mathsf T}/(x_j)_i,\qquad
 Y=I-y'_j e_i^{\mathsf T}/(y'_j)_i .
\]
Then
\[
 \begin{split}
 \|A'\|&\lesssim1,\qquad
 \|R_i A'\|+\|R_i^{\mathsf T}A'\|\lesssim B_\alpha,\\
 \|(D_i A')_\Omega\|&\lesssim\Gamma,\qquad |(D_i A')_l|\gtrsim\Gamma .
 \end{split}                                                          \tag{4}
\]
To see this use the [pivot transfer](Yin_C_F0546_v1.md#second)
\[
 R_i=X R_j Y^{\mathsf T}
            -(X R_j e_i)(e_i^{\mathsf T}R_jY^{\mathsf T})/C_{ii}.
\]
Indeed \(XR_iY^{\mathsf T}=R_i\) by the zero row and column, and \(Xx_j=Yy'_j=0\) removes the leading term at \(j\) from each factor containing \(C\).
Now \(X^{\mathsf T}A'=A'\) and \(Y^{\mathsf T}A'-A'\) is a multiple of \(e_i\) of size \(\lesssim e^{-t+d_*}\), since \(A'\) is supported on \(\Omega\).
Also \(R_j A'=R_j A_1,\ R_j^{\mathsf T}A'=R_j^{\mathsf T}A_1\), bounded by the two full-row suprema divided by \(|\beta_j|\).
In each product correction one factor thus costs \(\lesssim B_\alpha+e^{-t+d_*+u}\), the other \(\lesssim e^u\), before division by \(C_{ii}\).
On the output rows in \(\Omega\) the difference between \(X,Y\) costs \(\lesssim e^{-t+d_*}\).
Consequently
\[
    \|(D_i A'-X D_j A_1)_\Omega\|
              \lesssim B_\alpha(e^{-t+d_*+u}+e^{-t+u}) .
\]
This is exponentially smaller than \(\Gamma\) by (2)–(3).
The \(l\)-th entry of \(XD_j A_1\) is the tested determinant divided by \((x_j)_i\), giving (4).
We have used the full rows on \(O'\) for the initial site test and only \(\Omega\) for the skew differences.

<a id="rows"></a>
## A fixed list of rows on a disk

Let \(h_0\ge r\) be the width for the prescriptions at the current stage.
Use \(k_0=4r+6h_0+2\).
With \(R_0=R_i\) at the member under consideration, set
\[
    K(\lambda,\mu)=\lambda R_0+\mu R_0^{\mathsf T},\qquad
    K_\Omega=K(\lambda,\mu)_{\Omega,\Omega}\qquad(\lambda,\mu\in\mathbb C).
\]
There is one list \(J\subseteq\Omega\) of at most \(J_{\max}=r+\sum_{k\le k_0}k(k+1)\) coordinates containing the active primary coordinates \(I\) of size \(r\), with the following property.
Outside vanishing relative area of \(D\), for every scalar pair and \(1\le k\le k_0\), the largest absolute \(k\)-minor of \(K_\Omega\) is bounded up to subexponential factors by the largest such minor using rows in \(J\).

For each \(k\) form a matrix with \(k+1\) columns, its rows the coefficients in \(\lambda,\mu\) of all \(k\)-minors of \(\beta_i K_\Omega\).
For each order through \(k+1\) require the maximum modulus of the minors of this coefficient matrix at \(z_*\) to be within \(e^w\) of its supremum on \(D^+\), ignoring identically zero families.
These are the additional primary designations.
Use the integrated oscillation estimate averaged over \(i\), since after clearing they are polynomial families of degree \(O_{k_0}(n)\) and the disk scalars cancel.
There are only fixed counts at the stage and we allow an arbitrarily small total fixed loss of sites.
For each nonzero matrix choose a largest absolute minor of its rank at \(z_*\).
This rank is maximal on the disk by the tests.
The chosen minor stays within \(e^{O(g_0)}\) of the supremum of its family off vanishing relative area by submean.
Row replacement in this minor expresses every coefficient row in the selected rows with subexponential coefficients.
Collect the spatial row indices of their \(k\)-minors, for all \(k\), and include \(I\).
This gives \(J\) and proves the property after dividing out \(\beta_i^k\).

Here are two consequences used below, also valid with rows and columns interchanged.
Write \(K_J=(K_\Omega)_{J,\cdot}\).
If \(s_{k_0}^\downarrow(K_J)\lesssim\delta\), then
\[
     s_{k_0}^\downarrow(K_\Omega)\lesssim\delta,\qquad
       \|K_\Omega v\|\lesssim\|K_J v\|+\delta\|v\|
\]
with decreasing singular order and zero padding.
Indeed the order-\(k_0\) exterior norm on \(\Omega\) is at most a polynomial in \(n\) at this stage times the largest absolute minor, hence controlled by the norm on \(J\).
Divide by the preceding exterior norm on \(\Omega\), which dominates that on \(J\), treating deficient rank directly.
For the second bound take \(k=\min(k_0-1,\operatorname{rank}K_\Omega)\).
Choose a largest \(k\)-minor using rows in \(J\).
Every row can be matched on these \(k\) columns by a combination of the selected rows at subexponential cost by replacement.
The error at another column is an appended minor divided by that pivot.
It vanishes at rank \(k\), and otherwise it is \(\lesssim\delta\) by the order-\((k+1)\) exterior norm divided by the order-\(k\) norm.
The zero matrix needs no interpolation.
This uses the small singular value bound just once.

<a id="cube"></a>
## One changing star and the positive differences

Use the [nonprincipal deletion](Yin_C_F0579_v1.md#different) and [subsequent trial](Yin_C_F0579_v1.md#trial) at \(z_*\), with the [joint source choice](Yin_C_F0586_v1.md#sites).
We detail the probability argument [at the end](#selection).
The common active block \(I\) at the designated primary site occurs on both sides.
Include the active block of a second site in the rows and of a third site in the columns.
Move these two lists of \(R=2r\) coordinates first, in their respective orders.
The auxiliary stars are fixed.
Only the primary star varies on a Boolean cube.
All corners of each retained exterior member pass the original tests including the primary designation.
The reference pivot \(j\), the choice \(A_1\) and the spatial list \(J\) need only be used for one corner of each member and need not agree across members.

In these orders write
\[
 L'=\begin{pmatrix}A_*&b_1\\c_1&D_*\end{pmatrix},\qquad
 f=-D_*^{-1}c_1,\quad g=-b_1D_*^{-1},\qquad S=A_*+b_1 f .
\]
Thus \(A_*\) is constant, \(b_1,c_1\) are affine in the primary variables and all three are common to the exterior members.
The lower right block \(D_*\) is independent of the primary variables.
It is invertible at \(z_*\) by the full deletion height.
Indeed the original complementary minor transfers with the weight \((\det G)^{|O|}\) by the cofactor identity above.
The selected columns of \(C=L^{-1}G\) for this minor comprise two entire active blocks.
On these columns \(G\) acts by invertible matrices of bounded norm and inverse norm.

Use [grouping by all heights](Yin_C_F0572_v1.md#heights) so that, within each exterior member, the corner heights \(v_k\) for \(0\le k\le R\) agree up to \(O_r(w)\).
For \(0\le j'\le R\) write \(M_{j'}(S)\) for the largest absolute minor of order \(j'\), with \(M_0=1\).
Before grouping the logarithm at \(z_*\) of
\[
                      |\det H(\det G)^{|O|}\det D_*|\,M_{j'}(S)
\]
is within \(O_r(w)\) of the corner height \(v_{R-j'}\).
The upper bound follows from bordering.
For the lower bound \(S^{-1}\) is a restriction of \(C\) to the two lists with the orders interchanged.
Its singular values in decreasing order are bounded above by a bounded multiple of the corresponding inverse singular values of \(L\).
The full deletion bound and then the singular value comparison give
\[
 \begin{split}
 |\det H(\det G)^{|O|}\det D_*|\,M_{j'}(S)
 &\ge e^{-O_r(b_*^4)}|\det H\det L|
       \prod_{i'=1}^{R}\max(1,s_{i'}(L)^{-1})
                        \prod_{i'=R-j'+1}^{R}s_{i'}(L)\\
 &\ge e^{-O_r(b_*^4)}|\det H\det L|
                 \prod_{i'=1}^{R-j'}s_{i'}(L)^{-1}.
 \end{split}
\]
Indeed the order-\(j'\) exterior norm of \(S\) is the product of its largest \(j'\) singular values.
This product dominates \(\prod_{i'=R-j'+1}^{R}s_{i'}(L)\) up to bounded factors, and comparison to the largest minor costs at most \(\binom R{j'}\).
The final expression gives the required lower bound at the good point by the exterior norm identity.
This is the [height calculation after the channel change](Yin_C_F0587_v1.md#heights) with the two ordered lists.
The successive groupings use minors of Boolean degree at most \(2j'\), so they retain a prescribed final number of axes and preserve disjoint nonempty changes.
Choose the unforced corner after grouping to maximize \(e_0\) among the corners and reverse axes as needed.
Fix the grouping and the corner across a subevent by finite selection.
Use the heights, \(j,A_1,J,\Gamma,s\) of this unforced corner in the rest of the proof.
Split the remaining axes into observed \(\xi\) and auxiliary \(\eta\).

For every corner now use the same height \(v_1\) in the cofactor weights of that member.
With the order sign chosen consistently put
\[
   d_D=e^{-v_R}\det H(\det G)^{|O|}\det D_*,\quad
   \omega=\pm e^{-v_1}\det H(\det G)^{|O|}\det D_*,\quad
   p_0(S)=\det S_{\widehat i,\widehat i},\qquad \omega p_0(S)=\beta_i .
\]
Here \(\widehat i\) deletes just \(i\) from the respective list.
By Cramer's rule each response entry times \(d_D\) uses another order-\(R\) complementary minor with the same weighting.
In particular on \(D^+\) the moduli of \(d_D\), the affine coefficients of \(d_D f,d_D g\) and the corner values of \(\beta_i,\beta_i x_i,\beta_i y'_i\) are at most \(e^{O_r(w)}\).
Also \(|d_D(z_*)|\ge e^{-O_r(w)}\).
At every corner the difference \(\beta_i(x_i-y'_i)\) has norm at most \(e^{O_r(w)}e_0\) on \(\Omega\) throughout \(D^+\), by the choice of the unforced corner.
The formula uses the weighted cofactor columns directly at exceptional evaluations.
The regular lower bounds on \(\beta_i\) off vanishing relative area follow from the corner designations and submean.

Use the right and transposed lifts \(\mathcal X=\binom{I_R}{f},\ \mathcal Y=\binom{I_R}{g^{\mathsf T}}\), restoring their respective spatial orders.
For either set of axes their positive differences, meaning their affine linear parts, have only \(r\) changing columns, indexed by \(I\).
At a point with \(|d_D|\ge e^{-g_0}\) these two lists, one \(r\)-column group per axis, meet the [common prescription hypotheses](Yin_C_F0586_v1.md#test).
Here is the verification.

Pad the positive differences with zero central rows and use \(L'\) and \((L')^{\mathsf T}\) at the unforced corner.
The outputs off the three central sites are the negatives of the changes of \(c_1,b_1^{\mathsf T}\), respectively.
They are supported on the changed leaves.
If the central site is \(i_0\) and the changed leaf is \(v\), in the first equation and the **negative** of the second the forces there are \(-d_{v i_0} B,\ d_{i_0 v} B^{\mathsf T}=-\sigma d_{i_0 v}B\), with a common possible reversal of sign.
The \(d\)'s here are the original [directed scalar increments](Yin_C_F0441_v1.md#statement) of the retained marks.
They have modulus between \(1/(3n)\) and \(2n^2\), with opposite increments conjugate.
Their sign discrepancy is at most \(C u_n\), where \(u_n\le\varepsilon\) is the threshold of the signed preparation on the tested member.
After grouping, changes on different axes have disjoint nonempty leaf supports.
Each force list therefore has minimum stretch at least \(c/n\), and their difference has norm at most \(\varepsilon e^{o(g_0)}\).
In the common force condition use the first list on the leaves, with the three central sites allowed arbitrary outputs.
Use the [ordinary force bound](Yin_C_F0523_v1.md#statement) for \(L\) after multiplying the first output by \(G\), and for \(L^{\mathsf T}\) on \(G^{-\mathsf T}\) times the second input.
This gives minimum stretches at least \(n^{-6}\) on the original lists for large sizes.
The response upper bounds give norms at most \(e^{2g_0}\).
Passing to \(N,-N^{\mathsf T}\) on \(O'\) modulo \(\mathcal E\) preserves the two forces in their respective orientations.
The projection norm onto \(\mathcal E\) of the joint source axes is at most \(1/2\) by the trial construction.
Thus we may prescribe the two active observations on any common subspace of the axes of dimension at least \(h_0\), with cost
\[
       e^{o(m_n)}\big(\|H_1\|+\|H_2\|+\|H_1-H_2\|/\zeta\big)
\]
for targets \(H_1,H_2\), with equality of targets and omission of the quotient at zero.
The permitted exceptional sites can depend on that subspace.
This is the [positive lift test](Yin_C_F0587_v1.md#derivative) using just the changing slots.
The same verification applies to each exterior alternative using its own corner, lists and \(\varepsilon\).

<a id="interpolation"></a>
## Approximating the selected rows by extra sources

Take \(m_0\) greater than \(4J_{\max}+2k_0+6h_0+10r\), tending to infinity with the stages.
Choose distinct first coordinates \(b_1^\circ,\ldots,b_{m_0}^\circ\) on available sites away from the three central sites and all primary leaves, with insertion matrix \(B_0\).
Use the joint projection bound also on this enlarged set.
For the row matrix
\[
       N_J=\binom{(R_0)_{J,\Omega}}{(R_0^{\mathsf T})_{J,\Omega}},
                 \qquad \rho_0=e^{2m_n}(\varepsilon e^u+e_0),
\]
we can require
\[
 \|v^{\mathsf T}N_J\|\lesssim
             \|v^{\mathsf T}N_J B_0\|+\rho_0\|v\|
                                    \qquad\text{for all }v.            \tag{5}
\]
Identify \(B_0\) with its restriction where necessary.
This estimate uses no initial projection allowance.

Indeed first replace \(\Omega\) by \(O'\) in the columns of \(N_J\).
Take an isometry onto the left singular space of the transposed matrix for singular values above \(\rho_0\).
By (1) its residual off the pivot and \(J\) modulo \(\mathcal E\) is at most \(e^{-m_n}\), since \(\|R_0\|\le e^{u+O(g_0+w)}\) and the dimension factors are \(e^{o(m_n)}\).
The sources \(J\) need only lie in \(\Omega\) for this use of visibility.
The retained width may grow with the stage, but the enlarged test uses only **one** vector at a time.
Draw the \(m_0\) sites successively, avoiding occupied positions and neighbors as in the [site choice](Yin_C_F0586_v1.md#sites), excluding only \(o(n)\) further positions.
Until the retained space is observed injectively, take a unit vector in the kernel of the previously accepted observations.
The next first coordinate has modulus at least \(e^{-b_*^3}\) except with conditional probability at most \(2\theta_0\) for a sufficiently small fixed visibility fraction \(\theta_0\).
Accept the row when this lower bound holds and count a failure only before injectivity.
Since the dimension is at most \(2|J|\le m_0/2\), failure to obtain full rank with the indicated row distances has probability at most \(2^{m_0}(2\theta_0)^{m_0/2}\).
Indeed one can sum over the subsets of at least \(m_0/2\) failures using the successive conditional bounds.
On success the determinant on these rows gives a restriction inverse of norm at most \(e^{O(m_0 b_*^3)}\).
The discarded part has norm at most \(\rho_0\).
This gives (5) after restriction to \(\Omega\).
Average in area and fix a list for each member with vanishing additional relative area loss.
Finite selection costs at most \(n^{m_0}\) in the exterior probability, giving **one** list for all retained exterior members.

Interpolate using the full-row-rank matrix \([N_J B_0,\rho_0 I]\).
There exists \(b=B_0 c_b\) with
\[
                   \|c_b\|\lesssim1,\qquad
                   \|N_J(b-A')\|\lesssim\rho_0 .                      \tag{6}
\]
Indeed (5) bounds the row quadratic form of \(N_J\) by that of this augmented matrix up to the stated factors.
Lift \(N_J A'\) by a minimum norm solution and then use just the columns of a largest full-row minor.
Replacement in that minor costs at most one per coefficient on the other columns.
The appended columns give only the error in (6).
The resulting \(c_b\) can be taken from a fixed finite list per stage of polynomial columns divided by scalar polynomials of degree \(O_{m_0}(n)\) on the disk.
Use Cramer's rule with \(\beta_i N_J,\beta_j A'\) and the bounded field clearings.
The sites and \(P_0\) are fixed on the disk.
Now \(\rho_0/\Gamma\) is exponentially small by (2)–(3), and \(I\subseteq J\).
For \(k=(R_0 b)_I,\ k'=(R_0^{\mathsf T}b)_I\) we obtain
\[
                \|k\|+\|k'\|\lesssim B_\alpha,\qquad
                                      |(k+k')_l|\gtrsim\Gamma .         \tag{7}
\]

<a id="observation"></a>
## Differentiating the difference of the two pivot columns

At each observed corner \((\xi,0)\) write
\[
 x=x_i,\quad y=y'_i,\quad h=x_I,\quad h'=y_I,\quad
                       R_\xi=R_i,\quad\beta=\beta_i .
\]
For \(b_j^\circ\) a column of \(B_0\) put \(z=R_\xi b_j^\circ,\ z'=R_\xi^{\mathsf T}b_j^\circ,\ k=z_I,\ k'=z'_I\).
These formulas are linear in the source wherever it occurs, and we also use them with the combination \(b\) from (6).
Define
\[
       U=\beta^2(z h'^{\mathsf T}-x k'^{\mathsf T}),\qquad
       V=\beta^2(z' h^{\mathsf T}-y k^{\mathsf T}).
\]
Their entries are polynomial after bounded clearing, by the weighted cofactor identities.
Let \(E\) be the Euclidean space of scalar arrays indexed by \((b_j^\circ,\xi)\).
For an available site \(p\) off the three central sites let \(\pi_p\) select its active rows and put
\[
 T_p c=\sum_{\nu=1}^r(\pi_p)_{\nu,:}
             (U v_\nu+V v'_\nu)\in E,\qquad
            c=(v_\nu,v'_\nu)_{\nu=1}^r\in\mathbb C^{2r^2}.              \tag{8}
\]
The term on the right is read at every source and corner.
Our target is the functional \(\ell(P)=\sum_j(c_b)_j P(b_j^\circ,0)\) on \(E\).

Take a pair of exterior alternatives at a supplied mark of center \(p\) and distinguished leaf \(v\), as in the [ordered packet selection](Yin_C_F0523_v1.md#selection).
Let \(d_1,d_2\) be the scalar differences between these alternatives on that edge in row and column order.
Set \(\vartheta=\sigma d_2/d_1\).
Then \(|\vartheta|=1,\ |\vartheta-1|\le C n u_n\), and \(|d_1|^{-1}\le3n\).
The threshold is at most the error of **each** passing alternative.
In particular \(\vartheta=1\) if either error is zero.

Write \(a\) for the base exterior member and \(a'\) for either alternative.
In the spatial orders of the deleted block, write
\[
            D_{*,a'}-D_{*,a}=\pi_p^{\mathsf T}u_0+v_0\pi_p ,
\]
using the appropriate insertion or restriction on the two sides.
Extend these operators by zero on the central slots.
At a passing parameter require \(|d_D|\ge e^{-g_0}\) at both members and the alternative's positive difference prescription on the auxiliary groups described [below](#choices).
We claim that, entry by entry,
\[
       [\,\vartheta u_0 U-v_0^{\mathsf T}V\,]_{cd}
                          =T_p c_0+e,\qquad
                   \|c_0\|\lesssim1,\qquad \|e\|\lesssim e_0 .         \tag{9}
\]
The norms use all sources and observed corners together.
The coefficients can depend on the comparison, entry and parameter.
In particular there is no additive error \(\varepsilon\|R_\xi\|\).

Append the entire matrix \(B_0\) and its transpose as extra columns and rows, with zeros among the new slots, **before** eliminating \(D_*\).
The added borders are fixed.
Use \(\widehat S\) for the enlarged Schur matrix and the corresponding enlarged lifts, with the old central rows and columns in their respective orders.
Eliminate all original central coordinates except \(i\), keeping the new slots.
The pivot determinant in this second elimination is \(p_0(S)\) defined above, also denoted by \(p_0(\widehat S)\).
For each new slot \(j\) let \(q_j\) be the difference of the minors adjoining row \(j\), column \(i\) and adjoining row \(i\), column \(j\), respectively, to that pivot.
Put the appended row and column last in each minor.
The final two Schur entries are the extra row applied to the right lift of \(i\) and the extra column paired with its transposed lift.
Thus
\[
                        q_j/p_0=(b_j^\circ)^{\mathsf T}(x-y).
\]
For \(\widehat S_\xi=\widehat S_a(\xi,0)\) take the polynomials
\[
  P_{j,\xi}(W)=\omega^2
       \big(p_0(\widehat S_\xi)q_j(W)-q_j(\widehat S_\xi)p_0(W)\big).
\]
At every auxiliary corner of the base member with the indicated \(\xi\), their moduli are \(\lesssim e_0\).
Indeed \(\omega p_0=\beta_i\), the extra sources are in \(\Omega\), and \(\omega q_j\) uses the weighted difference bounded on the full cube.
These identities extend polynomially over exceptional pivot zeros.

At \(\widehat S_\xi\) the differential is \(\beta^2\) times that of \(q_j/p_0\).
For a Schur entry the differential pairs the variation with the left and right remaining lifts, by differentiating the inverse as in the [rank-one cofactor formula](Yin_C_F0576_v1.md#columns).
After both eliminations the ordinary parts of the lifts of \(i\) are \(x,y\), and those of the new slot are \(-z,-z'\) in the two orientations.
Indeed the latter solve the scalar-deleted equations with negatives of the inserted sources and zero pivot.
For a variation \(W_0\) on the ordinary rows and columns the resulting expression is
\[
                 \beta^2(-z'^{\mathsf T}W_0 x+y^{\mathsf T}W_0 z).
\]
For a variation of \(\widehat S\) itself use the corresponding central coordinates of the lifts and their new slots.
The formulas with the factor \(\beta^2\) extend across singular second pivots by the polynomial differential identity.

Here are the linear forms and the derivative calculation.
Use the [Boolean first derivative](Yin_C_F0570_v1.md#statement) with the [two resolvent orders](Yin_C_F0570_v1.md#response).
In the auxiliary variables take the square-free homogeneous quadratic part of \(\widehat S_{a'}\) and the coefficient maps of its square-free linear part, affine in \(\xi\).
The common restrictions are the excluded forms from the quadratic part and the kernels of all those coefficient maps.
In the linear list include also the auxiliary linear parts of \(\pi_p\mathcal X,\pi_p\mathcal Y,u_0\mathcal X,v_0^{\mathsf T}\mathcal Y\) for both members, using their enlarged lifts.
These eight lists are independent of \(\xi\), and their only changing slots are \(I\).
Before Boolean reduction write the Schur difference using the two factorizations
\[
 \widehat S_{a'}-\widehat S_a
    =\mathcal Y_{a'}^{\mathsf T}\Delta\mathcal X_a
    =\mathcal Y_a^{\mathsf T}\Delta\mathcal X_{a'},\qquad
           \Delta=\pi_p^{\mathsf T}u_0+v_0\pi_p .
\]
These are the resolvent identities also with unequal row and column arguments in the two borders.
For the linear term in the row argument use the first, for that in the column argument the second.
Use the unreduced quadratic expression for this difference when subtracting it from the square-free expansion of \(\widehat S_{a'}\) inside \(P_{j,\xi}\).
The result agrees with the base polynomial at every auxiliary corner and has weighted degree at most \(2R\).
On the common restrictions the first derivative therefore bounds the pairing with
\[
      (\mathcal Y_{a'}^+)^{\mathsf T}\Delta\mathcal X_a^0
                 +(\mathcal Y_a^0)^{\mathsf T}\Delta\mathcal X_{a'}^+
\]
by \(\lesssim e_0\) times the norm of the direction, after the allowed coordinate deletions.
Here superscript \(0\) sets the auxiliary axes to zero and \(+\) denotes their linear part on the chosen direction.
The further deletions are common to all sources and all observed corners since the same quadratic and linear lists work for every polynomial.
The restrictions before these deletions depend only on the alternative, including the fixed inserted sources.

At a passing center use an auxiliary direction attaining, on the changing slots,
\[
         \pi_p\mathcal X_{a'}^+=W_1,\qquad
         \pi_p\mathcal Y_{a'}^+=\vartheta W_1
\]
for a matrix unit \(W_1\), on a surviving common subspace.
The prescription costs \(e^{o(m_n)}\) up to polynomial factors by the estimate on \(\vartheta-1\) and the bound \(|\vartheta-1|\le2\) when the alternative has error above one.
Use \(H_1=u_0\mathcal X_{a'}^+,\ H_2=v_0^{\mathsf T}\mathcal Y_{a'}^+\) on the same slots.
They are subexponentially bounded by the positive response bounds at the alternative and the increment bounds.
No new inverse entry is needed, since the extra columns have zero positive differences.

For clarity the two lift pairings without \(\beta^2\) are
\[
 \begin{split}
 &-\vartheta(W_1k')^{\mathsf T}u_0x-(H_2k')^{\mathsf T}\pi_p x
       -(\pi_p z')^{\mathsf T}H_1 h-(v_0^{\mathsf T}z')^{\mathsf T}W_1h,\\
 &\phantom{-}\vartheta(W_1h')^{\mathsf T}u_0z+(H_2h')^{\mathsf T}\pi_p z
       +(\pi_p y)^{\mathsf T}H_1 k+(v_0^{\mathsf T}y)^{\mathsf T}W_1k .
 \end{split}
\]
Adding and restoring \(\beta^2\) gives the entry of \(\vartheta u_0 U-v_0^{\mathsf T}V\) selected by \(W_1\), plus the bilinear pairing of \(H_2\) with \(\pi_p U\) minus that of \(H_1\) with \(\pi_p V\).
This gives (9), with the same coefficients for all entries of the source and corner array.
Only the alternative's common prescription is used in this calculation.

<a id="source"></a>
## Estimates from a common subspace of the source slots

Work at the unforced corner at a passing parameter of the base member.
Let \(\mathcal A\subseteq\mathbb C^{m_0}\) be any subspace of codimension at most \(2r+1\), common to the tested sites.
Write \(Q\) for an isometric insertion of orthonormal coordinates on \(\mathcal A\), and put
\[
                  X=R_0 B_0 Q,\qquad Y=R_0^{\mathsf T}B_0 Q .
\]
In particular these matrices use the original full ordinary rows.
Assume the fixed source sites meet the projection bound together with the scalar pivot \(i\).
We claim that outside a sufficiently small fraction of exterior sites fixed before the width, for all \(\lambda,\mu\in\mathbb C^r\) satisfying
\[
       \|\lambda^{\mathsf T}\pi_p X+\mu^{\mathsf T}\pi_p Y\|\le\delta,
                    \qquad e_0(\|\lambda\|+\|\mu\|)\le\delta,           \tag{10}
\]
one has
\[
 \begin{split}
       \|\lambda-\mu\|&\le e^{o(n)}\delta,\\
       s_{k_0}^{\downarrow}
       \big((\lambda_\nu R_0+\mu_\nu R_0^{\mathsf T})_{\Omega,\cdot} B_0\big)
           &\le e^{o(n)}\delta\qquad(1\le\nu\le r).
 \end{split}                                                          \tag{11}
\]
These exceptional sites may depend on \(\mathcal A\).
All costs in (10) can also be increased by a common subexponential factor.
We prove the claim in three steps.

### A first estimate by differentiating a volume at the actual site

Let \(Q_1\) be an isometry onto a subspace of the column coordinates of \(X,Y\), of dimension greater than \(2r\) and at most \(\sum_{k\le2r+1}k(k+1)\).
Write \(X_1=X Q_1,\ Y_1=Y Q_1\).
For a scalar \(\rho>0\) assume
\[
        \rho\ge e^{m_n}\varepsilon(\|X_1\|+\|Y_1\|).
\]
The assertion of this step, off a small fixed fraction of sites, is
\[
 \begin{split}
   \|\lambda-\mu\|,\quad
   s_{2r+1}^{\downarrow}
       ((\lambda_\nu X_1+\mu_\nu Y_1)|_{O'})
               &\le e^{o(n)}(\delta+\rho(\|\lambda\|+\|\mu\|))
                                            \qquad(1\le\nu\le r).      \tag{12}
 \end{split}
\]
The notation for restriction here selects rows.

Indeed form an isometry \(Z_1\) onto the left singular space of \([X_1,Y_1]|_{O'}\) above \(\rho\).
Its residual modulo \(\mathcal E\) off the sources and pivot is below \(e^{-(\log n)^4}\) by (1), since \(e^{-m_n}\) absorbs all polynomial losses.
Use a formal list \(w\) of \(r\) linear rows on the restricted site space, and define
\[
   T(w)(\lambda,\mu)
       =(\lambda^{\mathsf T}w X_1+\mu^{\mathsf T}w Y_1)^{\mathsf T},
      \qquad
   \widehat T(w)c=(T(w)c,\rho c),
      \qquad F(w)=\bigwedge_{\nu=1}^{2r}\widehat T(w)e_\nu ,
\]
using just the restricted rows for these expressions.
Use the maximum row norm for the unit ball.
With primes denoting the replacements \(X_1,Y_1\) by their orthogonal projections onto \(\operatorname{ran} Z_1\), the two augmented matrices differ by a left triangular factor with identity diagonal and upper right block \((T-T')/\rho\) of bounded norm on the unit ball.
The inverse has the same bound, so their exterior suprema are comparable by fixed factors, even if \(\|X_1\|+\|Y_1\|\) is large.

For the projected product choose a coordinate polynomial of largest coefficient norm in the isometry variables.
Each coordinate is homogeneous of fixed degree because the selected bottom rows fix the number of constant factors.
The variables in these polynomials are the entries of \(wZ_1\), which have modulus at most one on the unit ball.
Each coordinate supremum is bounded by a constant depending only on \(r\) times the largest coefficient norm, and the number of coordinates is also bounded in terms of \(r\).
The [enlarged site test](Yin_C_F0545_v1.md#visibility) gives its modulus at least \(e^{-o(n)}\sup_{\|w\|\le1}\|F'(w)\|\) off the required fraction.
A constant coordinate, including the case of zero retained width, needs no test.
The triangular comparison then gives
\[
                  \|F(\pi_p)\|\ge e^{-o(n)}\sup_{\|w\|\le1}\|F(w)\| .
\]
This particular use of a volume needs no small relative error in the inverse triangular factor.

At such a site differentiate \(F(w)\wedge\widehat T(w)(\lambda,\mu)=0\) at \(w=\pi_p\).
For every unit direction \(v\),
\[
 \operatorname{dist}\big((T(v)(\lambda,\mu),0),
                        \operatorname{ran}\widehat T(\pi_p)\big)
       \le e^{o(n)}\big(\delta+\rho(\|\lambda\|+\|\mu\|)\big) .
\]
The derivative of the first factor is bounded by a fixed multiple of its supremum on the unit ball by polynomial interpolation as in [the exterior differentiation proof](Yin_C_F0576_v1.md#volume).
The second factor at the site uses (10).
In the other differentiated term the wedge norm is exactly \(\|F(\pi_p)\|\) times the distance on the left, so division gives the assertion.

Taking just row \(\nu\) free proves the singular value assertion of (12).
Indeed all row evaluations of the combination on unit inputs are within the displayed bound of the projection of the augmented range onto the first coordinates, of dimension at most \(2r\).
For the first assertion use (1) to extract the coordinates of \(B_0 Q Q_1\).
On \(O'\) take \(\iota=[B_0,e_i]\), let \(R_b\) drop the last coordinate of this list and put \(\Pi=\pi_{\mathcal E^\perp}\).
The joint projection bound gives \(\|\Pi\iota v\|\ge\|v\|/2\).
Take the inverse \(J_b\) of \(\Pi\iota\) on its range, extended by zero on the orthogonal complement.
The map
\[
                 V_b=(Q Q_1)^*R_b J_b\Pi N_{O',O'}
\]
has polynomial norm and satisfies
\[
 V_b X_1|_{O'}=I,\qquad
 V_b Y_1|_{O'}=-I+O(n^4\varepsilon\|Y_1\|).
\]
Indeed the two original forces on the source slots are \(B_0 Q Q_1\) with opposite signs in (1), and \(R_b\) drops the pivot force.
In row \(\nu\) of the derivative direction take successively each row of \(V_b\), setting the other rows to zero.
By homogeneity this costs at most a polynomial factor.
The distance bound thus places every coordinate vector times \(\lambda_\nu-\mu_\nu\) within the right side of (12) of a common space of dimension at most \(2r\).
The additional error \(O(n^4\varepsilon\|Y_1\|\|\mu\|)\) is absorbed by the term in \(\rho\).
Since there are more than \(2r\) coordinates, a unit combination orthogonal to that space gives (12).

Use this step first on any \(2r+1\) coordinates with \(\rho=\rho_0\) from (5).
It follows from (2)–(3) that
\[
 \|\lambda-\mu\|\le e^{o(n)}\delta+
                     o(1)(\|\lambda\|+\|\mu\|).
\]
Either both norms are at most \(e^{o(n)}\delta\), or they are within a fixed factor of one another.

### Removing a bounded number of large singular directions

We claim
\[
    \varepsilon(\|\lambda\|+\|\mu\|)
      \max(s_{3h_0}^{\downarrow}(X),s_{3h_0}^{\downarrow}(Y))
                                            \le e^{o(n)}\delta .       \tag{13}
\]
It is automatic if \(\varepsilon=0\) or if both coefficients are bounded by \(e^{o(n)}\delta\), because \(\varepsilon e^u\) is exponentially small.
Consider comparable coefficient norms and \(r_X=s_{3h_0}^{\downarrow}(X)>0\).
Choose a map \(U_0\) onto the first \(3h_0\) right singular columns of \(X\) scaled so that \(XU_0\) is an isometry, with \(\|U_0\|=1/r_X\).
The right side of the first inequality in (10) after multiplication by \(U_0\) is at most \(\delta/r_X\).

At least \(h_0\) singular values of \(YU_0\) lie in one of the three ranges
\[
   [0,e^{-(\log n)^4}),\qquad
   [e^{-(\log n)^4},e^{(\log n)^4}],\qquad
   (e^{(\log n)^4},\infty).
\]
Restrict on the right to \(h_0\) orthonormal singular columns in that range.
In the middle range use the [one-column version of (4)](Yin_C_F0586_v1.md#test) on the original sites, with one column on each of these \(h_0\) directions.
Both full lists have the stipulated norms and inverse stretches and satisfy their original equations off the pivot and source sites, since they are combinations of \(R_0 B_0,R_0^{\mathsf T}B_0\).
It gives \(\varepsilon e^{-o(m_n)}(\|\lambda\|+\|\mu\|)\le C\delta/r_X\).
In the lower range use the ordinary polynomial test on \(r\) columns of the first isometry.
The observation matrix there has minimum row stretch at least \(e^{-O_r((\log n)^3)}\) off a small fixed fraction of sites, by the determinant test.
The second observation has norm at most \(e^{-(\log n)^4}\).
Comparability gives (13) for \(r_X\).
In the upper range divide by the selected singular values to make the second list isometric and the first small, decreasing the error.
Apply the transpose version of the same [single-orientation test](Yin_C_F0539_v1.md#statement).
One may first undo the bounded change by \(G^{-\mathsf T}\), orthonormalize at a bounded cost and then use the \(r\) active observed rows, on which the induced channel matrix is invertible.
This proves the assertion for \(X\), and interchanging the two orientations proves it for \(Y\).
Only a fixed number of exceptional fractions is spent, independently of \(h_0\).

### Recovering the rank estimate for all source columns

Restrict the source coordinate domain further by orthogonal complement to the first \(3h_0\) right singular vectors of each of \(X,Y\).
Denote the two restricted lists by \(X_2,Y_2\).
Use (12) with
\[
                   \rho=e^{2m_n}\big(e_0+
                             \varepsilon(\|X_2\|+\|Y_2\|)\big).
\]
By (10) and (13) the right side of (12) is now \(e^{o(n)}\delta\).

Only a bounded number of columns depending on \(r\) is needed in this use of (12).
Use the [coefficient matrix of minors](#rows) at this single point for \((\lambda X_2+\mu Y_2)|_{O'}\), selecting **columns** instead of rows.
For each \(k\le2r+1\) use the coefficient rows of all \(k\)-minors in the two scalar variables and take a maximal minor of their rank.
Keep every spatial column used in the chosen rows of coefficients.
This costs at most \(\sum_{k\le2r+1}k(k+1)\) columns and controls the largest \(k\)-minor for every scalar pair by fixed factors.
Add columns as necessary to reach \(2r+1\).
The source count ensures sufficient dimension.
Apply (12) on this common subspace.
The ratio of consecutive exterior norms, as in the row selection proof, yields the same singular value bound at index \(2r+1\) on the full restricted lists.
The first assertion of (11) also follows.
Restoring at most \(6h_0+2r+1\) deleted domain dimensions and restricting the rows to \(\Omega\) now proves the second assertion of (11) with the stated \(k_0\).
All choices of subspaces in these three steps are common before testing the site \(p\).
In particular the two truncation steps use the enlarged tests only at widths bounded in terms of \(r\), and (13) costs a single use of the independent prescription on either side.

<a id="distance"></a>
## Distance to the observed columns at two sites

Take a good point of the unforced corner with \(|d_D|\ge e^{-g_0}\) where (4)–(7), the row comparisons, the positive difference prescription and the original and enlarged polynomial tests apply.
Form the augmented map
\[
                        \widehat T_p c=(T_p c,e_0 c).
\]
In this section \(P\in E\) denotes an array.
Write \(\delta_p(P)=\operatorname{dist}((P,0),\operatorname{ran}\widehat T_p)\).
We show, for each \(P\), outside a small fixed fraction of sites allowed to depend on \(P\),
\[
                            |\ell(P)|\lesssim B_\alpha\delta_p(P).              \tag{14}
\]
In particular the bound has no term involving \(\|P\|\).

At the point choose a site \(o\) minimizing \(\delta_o(P)\) among available exterior sites.
For a second site \(p\) put \(\delta=\delta_p(P)\) and take minimizing coefficients \(c_o,c_p\).
Then
\[
    \|T_p c_p-T_o c_o\|\le2\delta,\qquad
                   e_0(\|c_o\|+\|c_p\|)\le2\delta .                   \tag{15}
\]
At the unforced corner define, using the coefficients of \(c_p\),
\[
    \lambda_\nu=h'^{\mathsf T}v_\nu,\quad
    \mu_\nu=h^{\mathsf T}v'_\nu,\qquad
    c_\nu^{(1)}=k'^{\mathsf T}v_\nu,\quad
    c_\nu^{(2)}=k^{\mathsf T}v'_\nu .
\]
The first two numbers per row are independent of the source.
The latter two are linear in the source via \(k,k'\).
The column giving row \(\nu\)'s summand in (8) is
\[
   \beta^2\big(
       K(\lambda_\nu,\mu_\nu)b_j^\circ
             -c_\nu^{(1)}x-c_\nu^{(2)}y\big).                        \tag{16}
\]
Use the common source subspace \(\mathcal A\) given by the kernel of the two \(r\)-row maps to \(k,k'\) and of the row \(P(\cdot,0)\), all in the \(m_0\) source slots.
This costs at most \(2r+1\) dimensions.
On this subspace \(P(\cdot,0)\) and both final terms in (16) vanish.
Hence \(\|P-T_p c_p\|\le\delta\) implies (10) at cost \(e^{o(n)}\), since \(\beta(0)\) and its inverse have that cost.
The coefficient bound in (10) follows from (15).
Thus (11) applies simultaneously to all these second sites except the stated fraction.

We next show, on the linear combination of sources \(b\) from (6), that
\[
            \|\lambda_\nu k+\mu_\nu k'
                   -c_\nu^{(1)} h-c_\nu^{(2)} h'\|\lesssim\delta
                                 \qquad(1\le\nu\le r).                 \tag{17}
\]
This time use the [first derivative](Yin_C_F0570_v1.md#statement) on the observed axes, as in the [single-corner comparison](Yin_C_F0585_v1.md#argument), at zero.
Take (15), summed with the fixed \(c_b\), as a scalar function on the observed Boolean cube.
For every corner it has modulus \(\lesssim\delta\).
The resulting \(z,z'\) use just the one source \(b\).
For this derivative the enlarged Schur matrix may keep just that extra source, since the maps to \(z,z'\) and their required central entries are linear in it.
The two lifts before the final scalar elimination are affine in the axes.
At the first elimination their extra column is constant.
Each of \(\beta x,\beta y,\beta z,\beta z'\) is one of these affine lifts times a column polynomial in the first Schur matrix.
For example, the right remaining column for \(b\) starts with one in the extra slot, zero at \(i\) and correction \(-S_{\widehat i,\widehat i}^{-1}\widehat S_{\widehat i,b}\) on the other original slots.
After multiplication by \(\beta=\omega\det S_{\widehat i,\widehat i}\) this is polynomial, and the ordinary part after lifting is \(-\beta z\).
The corresponding pivot formula uses \(i\) instead of \(b\).
The transposed formulas use the other order.
In particular \(\beta h,\beta h',\beta k,\beta k'\) are polynomials in this same Schur matrix alone.
Use these products to write (16) and the whole difference in (15) without dividing by the varying pivot.

For the Boolean derivative estimate use the square-free homogeneous quadratic part of the enlarged Schur matrix in the observed variables.
As each weighted lift has a polynomial central factor of degree at most \(R-1\) and only one affine observation enters each product, the weighted degree is at most \(4(R-1)+1\).
Include the linear part of this Schur matrix and the linear parts of both sites' affine observations in the linear list.
In addition to the excluded forms given by that estimate, annihilate the linear part of the Schur matrix and both linear observations at site \(o\).
All these linear constraints are common to the second sites \(p\).
On the surviving kernel the derivative only changes the two affine observations at \(p\).
The derivative of the positive lift in each orientation is supported in its changing input slots, so in row \(\nu\) it pairs, respectively, with
\[
         \beta(0)^2(\lambda_\nu k-c_\nu^{(1)} h),\qquad
         \beta(0)^2(\mu_\nu k'-c_\nu^{(2)} h') .
\]
Use an exact common matrix unit on those two observations at cost \(e^{o(m_n)}\), by the [positive difference prescription](#cube) on the observed axes with the surviving subspaces specified [below](#choices).
The derivative inequality gives (17).
This application uses only fixed degree polynomials and the comparison of the actual site lists.
There is no division by a singular value of the joint span of the two deleted inverses.

For the source \(b\), the coordinate \(i\) of (17) gives \(|c_\nu^{(1)}+c_\nu^{(2)}|\lesssim\delta\).
Also \(|c_\nu^{(1)}|+|c_\nu^{(2)}|\lesssim B_\alpha\delta/e_0\) by (7) and (15).
As \(\|(x-y)_\Omega\|\lesssim e_0\), this proves
\[
 \|(c_\nu^{(1)}x+c_\nu^{(2)}y)_\Omega\|\lesssim B_\alpha\delta,\qquad
             \|\lambda_\nu k+\mu_\nu k'\|\lesssim B_\alpha\delta .
\]
Consequently \(|\lambda_\nu|\Gamma\lesssim B_\alpha\delta\) by (7) and (11).
For the rest of the paragraph abbreviate \(K=K(\lambda_\nu,\mu_\nu)\).
Equation (4) now gives
\[
          \|(K A')_\Omega\|\le
           |\lambda_\nu|\,\|(D_i A')_\Omega\|
             +|\mu_\nu-\lambda_\nu|\,\|R_0^{\mathsf T} A'\|
                                              \lesssim B_\alpha\delta .
\]
In particular \(\|(K b)_J\|\lesssim B_\alpha\delta\) by (6), since
\[
       (|\lambda_\nu|+|\mu_\nu|)\rho_0
                          \lesssim B_\alpha\delta(1+\Gamma^{-1})\rho_0
                          \lesssim\delta .                             \tag{18}
\]
Notice that (18) follows **after** the direction estimates.
Using the initial bound \(\delta/e_0\) here would in general lose an exponential factor.

For each row combination (5) now gives the row comparison for \((K_\Omega)_{J,\cdot}\) with \((K B_0)_{J,\cdot}\) up to an additive error \(\lesssim\delta\) times the norm of the coefficients, by (18).
In particular its singular value at index \(k_0\) is \(\lesssim\delta\) by (11) and the minimum-maximum principle on row vectors.
The [two interpolation consequences](#rows) of the maximal minors on \(J\) give
\[
       \|K_\Omega v\|\lesssim\|(K_\Omega)_{J,\cdot}v\|+\delta\|v\| .
\]
Indeed use the consecutive exterior norms to transfer the singular value bound at \(k_0\), then the maximal minor of order \(\min(k_0-1,\operatorname{rank}K_\Omega)\) to interpolate the rows with this error.
Using \(v=b\) shows that the first term of (16) is small on \(\Omega\), which contains every tested exterior site.
At \(b\) the full observed sum at \(p\) and the zero corner thus has modulus \(\lesssim B_\alpha\delta\).
Use \(\|P-T_p c_p\|\le\delta\) and (6) to prove (14).

Only the site counts in the common source subspace and in (17) are needed for (14).
They are uniform for every \(P\) even though \(o,\mathcal A\) depend on \(P\).
The subspace in the derivative argument can depend on \(o\) and on the chosen \(b\), but is fixed before the second site varies.
All pairings are in the ordinary order, with the two sets of deleted slots consistently restored.

<a id="marked"></a>
## A marked test for one prescribed functional

We need the following variant of the [marked observation theorem](Yin_C_F0522_v1.md#statement).
Keep its graph, menu, disk, leaf functions and observation exponent \(t'\), using \(g_0\) in its thresholds.
Use a list \(a_{pu}\) of polynomial directions at each center \(p\), of length bounded at a fixed stage.
Require the marked inequality there for **every** direction on each supplied pair, with the same coefficient vector.
Given a common meromorphic column \(v_*\), a polynomial column divided by a scalar polynomial under the same degree convention, let \(\ell(P)=v_*^{\mathsf T}P\).
Replace the direction hypothesis by
\[
  \#\{p:\ \max_u|a_{pu}^{\mathsf T}P|\le e^{-g_0/2}\}<\kappa n
                 \qquad\text{for each }P\text{ with }|\ell(P)|=1 .     \tag{19}
\]
Restrict to points where the denominator is nonzero.
The recovery conclusion holds for the one list \((\ell(Y_v))_{v\in J_0}\) on the recovered leaves \(J_0\), with the original error \(e^{-t'+10g_0}\) and dimensions.
There is no bound on \(\|P\|\) in (19).

To prove this repeat the [count of failure pairs](Yin_C_F0522_v1.md#count) with arbitrary columns \(P_v\) satisfying \(|\ell(P_v)|=1\).
In the polynomial test use the sum of \(|a_{pu}^{\mathsf T}P_v|^2\) over the list in place of its single square, with comparison to \(e^{-2g_0}\).
The weak test implies the modulus bound in (19).
The strong test is met whenever every modulus is at most \(e^{-3g_0}\), since the list length is fixed.
The [constant-fraction word estimate](Yin_C_F0498_v1.md#words) imposes no bound on the real variables, so the count applies unchanged.
In particular \(\kappa\) can be fixed from the marked fraction alone by the [order of fractions](Yin_C_F0585_v1.md#fractions).
The positive fraction of recovered leaves also follows solely from that fraction by the incidence bound.

For each fixed list length the [sampling theorem](Yin_C_F0499_v1.md#statement) meets its total count condition for large sizes since \(b_n\to\infty\).
It controls every tested direction at a retained pair since its exceptional count tests failure of any one.
Write \(H_v\) for the maximizing sampled basis at a leaf, including the scaled coordinate columns.
If \(\|H_v^{-1}v_*\|> e^{5g_0}\), there is a row of \(H_v^{-1}\) whose pairing with \(v_*\) exceeds \(e^{5g_0}/\sqrt{\dim E}\) in modulus.
Divide the row by this pairing to get \(P_v^{\mathsf T}\).
The sampling bound \(\|H_v^{-1}a_{pu}\|<\sqrt{\dim E}\,e^{g_0}\) gives the strong test at each such pair.
Complete the other leaves with any normalized functionals for \(\ell\).
Thus the [basis argument](Yin_C_F0522_v1.md#bases) gives a fixed positive fraction of leaves with \(\|H_v^{-1}v_*\|\le e^{5g_0}\).
The zero functional needs no recovery argument at that point.

For the step of [fixing leaves and bases](Yin_C_F0522_v1.md#fixed) use the numerator and denominator of \(H_v^{-1}v_*\), namely the adjugate times the numerator column and the determinant times the denominator of \(v_*\).
Both have the original degree bound with an adjusted fixed constant and there are two functions per ordered basis.
An identically zero numerator requires no lower test.
The local oscillation comparison fixes the bases with \(\|H_v^{-1}v_*\|\le e^{7g_0}\) on the retained points of a small disk.
If all retained points there have zero functional, any sufficient set of leaves and the zero space suffice.
Otherwise choose the reference point with nonzero functional.
Multiply the sampled equations by the coefficients \(H_v^{-1}v_*\).
For the same ordered tuple these coefficients agree on all leaves using it, so the space spanned by the menu columns indexed by ordered tuples, positions and pool slots is unchanged.
The error is at most \(\sqrt{n\dim E}\,e^{-t'+8g_0}\le e^{-t'+10g_0}\).
This proves the variant, including the simultaneous choices allowed by the cited theorem.

<a id="analytic"></a>
## Analytic rows, the two weights and the pool

Use a grid of fine disks \(D'\) with bounded overlap at radius \(n^{-1/100}\) times that of \(D\).
Write \(D'_{\rm in}=n^\gamma D',\ D_{\rm out}=n^\gamma D'_{\rm in}\), keeping only disks with \(D_{\rm out}\subset D\).
They cover \(D\) up to a boundary strip of vanishing relative area.
Use the [individual site normalization](Yin_C_F0585_v1.md#analytic) with all the exterior coordinates.
Form \(F_p\) by wedging the \(2r^2\) columns of \(\widehat T_p\).
For a fine disk take all the coordinate rows of
\[
      P\longmapsto
          \frac{F_p\wedge(P,0)}{\sup_{D_{\rm out}}\|F_p\|}.             \tag{20}
\]
Multiply \(F_p\) first by a common clearing polynomial with bounded modulus and bounded reciprocal on the patch, so (20) has polynomial entries.
The denominator is positive by the regularizing block and is constant on the fine disk.
The unnormalized numerator has norm exactly \(\|F_p\|\delta_p(P)\) with this same cleared \(F_p\).

Use the [oscillation estimate](Yin_C_F0500_v1.md#oscillation) on \(D\) at relative radius \(3n^{-1/100+2\gamma}\).
It bounds the denominator in (20) by \(e^{g_0}\|F_p\|\) outside vanishing relative area for each center, simultaneously for all fine disks containing that point.
Average over the centers and use Markov.
Off vanishing area the exceptional center fraction is arbitrarily small, with no simultaneous maximum over centers.
For each fixed Cramer choice in (6) use its \(\ell\) on the points where that choice gives the proved bounds.
The functional is common to the centers.
By (14), scaling the rows in (20) by a common \(B_\alpha e^{o(n)}\) gives (19), since the list length is fixed at the stage.
All growth in this factor can be bounded deterministically before taking suprema in the parameter.
At any passing comparison parameter in \(D_{\rm out}\), applying (20) to (9) before this scaling costs \(\lesssim e_0\).
Indeed subtract the augmented combination with bottom component \(e_0 c_0\) before wedging.
This upper bound uses no hypothesis on the value of the functional there.

Use the column
\[
                          c_*=\beta(0)(e_l-h_l(0)e_i)
\]
in the active slots, constant across all sources and observed corners.
Its entries are weighted cofactors and it has norm at most \(e^{O_r(w)}\) on \(D^+\).
Write \(Y_v^U,Y_v^V\) for the arrays of first channels at the leaf \(v\) of \(Uc_*,Vc_*\).
Use a common polynomial clearing of bounded modulus and bounded reciprocal on these arrays if necessary.
Apply (9) entrywise, contract with \(c_*\) and remove \(B\) by its bounded inverse on the left before taking the first channel.
For each alternative this gives, after applying each scaled row in (20), a bound \(\lesssim B_\alpha e_0\) for the corresponding weighted sum.
In detail, if \(d_{pv}^{(a')},d_{vp}^{(a')}\) are the changes from the base to the alternative, its terms have arrays
\[
        \vartheta d_{pv}^{(a')}Y_v^U+
                               \sigma d_{vp}^{(a')}Y_v^V .
\]
This uses \(-B^{\mathsf T}=\sigma B\) on the second term.
All scalar increments are independent of the evaluation.

Assume each alternative passes with the base on mass at least \(1/2\) of the [annulus law](Yin_C_F0492_v1.md#statement) between \(D'_{\rm in}\) and \(D_{\rm out}\), possibly at different parameters.
Apply the annulus estimate separately to transfer each polynomial inequality to \(D'_{\rm in}\), at subexponential cost.
Now subtract the two alternatives and divide by \(\vartheta d_1\).
The distinguished leaf has array \(Y_v^U+Y_v^V\), since \(\vartheta d_1=\sigma d_2\).
Use this sum as its leaf value.
On the other changed leaves keep the two values in separate slots.
Use the [ordered packet construction](Yin_C_F0585_v1.md#fractions) with pool exponent \(1/200\).
Assign two positions per pool leaf among unused leaf-function positions on the center side of the partition, with a total at most \(n^{1/100}\).
There are enough such positions by the incidence bound for the fixed positive marked fraction, also on the center side.
Give the assigned positions their respective \(Y_v^U,Y_v^V\) and use zeros on remaining unused positions.
The distinguished positions on the leaf side are unaffected even if the corresponding sites belong to the pool.

Before drawing the exterior marks prescribe for each permitted pair all assignments of the at most \(2k\) other changed leaves and their two kinds of values to such positions, where \(k\) is the exterior packet length.
Use both actual signed row and column weights from the candidate data with the indicated multipliers, divided by \(\vartheta d_1\), moving these terms to the prediction side.
Allow the possible signs and assignments in the menus, whose size is \(n^{O(k)}\).
The actual injection of the pool can then be made consistently after the selection.
This gives the marked inequality simultaneously for every direction with the same menu vector per pair.
No relation between the two weighted sums on the pool is required.

If the leaf functions are large, multiply the entire list by one constant \(0<c\le1\) making its norm at most one on \(D'\).
The pairing bound gains the factor \(c\), so use the observation exponent for the upper bound \(c B_\alpha e_0 e^{o(n)}\) and divide the final distance by \(c\).
The marked test has no upper restriction on the exponent.
The recovered distance on its sets of leaves is therefore \(\lesssim B_\alpha e_0\) for \(\ell(Y_v^U+Y_v^V)\), also after undoing the common field clearing.
This last division is by a scalar common to all leaves at that parameter and preserves the linear subspace.

<a id="recovery"></a>
## Recovering the leading column after the scalar test

Use the recovered leaf sets on the leaf side of the partition, as given by the incidence count on the passing pairs.
Every such position uses the distinguished sum, and all are in \(\Omega\).
At the unforced corner divide the result by \(\beta(0)^3\).
The resulting leaf values are the first channels of
\[
           W+k_l(x-y),\qquad
           W=(h'_l-h_l)R_0 b-(k_l+k'_l)x .                            \tag{21}
\]
Indeed \(k_i=k'_i=0\), and the contraction kills the term in \(R_0^{\mathsf T}b\) while giving coefficient \(h'_l-h_l\) on \(R_0 b\).
The last term \(k_l(x-y)\) costs \(\lesssim B_\alpha e_0\) on the recovered leaves.
Keep the entire first term of \(W\) in the next step.
On the original full ordinary rows,
\[
                 L'R_0 b=b-e_i y^{\mathsf T}b,\qquad
                 L'x=e_i/C_{ii}.
\]
It follows from (6)–(7) and the bounded pivot columns that \(\|L W\|\lesssim B_\alpha e_0\), after multiplying back by \(G\).
In particular the distance of \(M_{O,O}W\) to \(\mathcal J_0\otimes\mathbb C^q\) has this bound.
Apply (2) of the [original recovery inequality](Yin_C_F0523_v1.md#statement) for \(W\), adding its common axes and the space for each recovered family to the removed spaces.
With \(P\) the resulting complementary projection this gives \(\|P W\|\lesssim B_\alpha e_0\).

Only now use \(\|P_0R_0\|\lesssim B_\alpha\) at qualified points and \(|h'_l-h_l|\lesssim e_0\).
By (7) and (21),
\[
          \|P x\|\lesssim B_\alpha e_0/\Gamma,\qquad
          \|P y\|\lesssim B_\alpha e_0/\Gamma+e_0 .                   \tag{22}
\]
The second inequality uses the difference only on \(\Omega\), since the projection is supported there.
In particular no factor \(e^u\) multiplies the error in (22).
By (2)–(3) both \(e_0/\Gamma\) and \(e_0\) are at most \(e^{-s/2-30\alpha n}\).
As \(u-t<-t/2-50\alpha n\), the pivot approximation now gives the claimed rate on the two leading columns \(y_1,G^{\mathsf T}\widetilde y_1\).
We may add the images under all channel matrix units to recover the original transpose line as well.

<a id="choices"></a>
## Site fractions, widths and numerical losses

Use the same [prescription schedule](Yin_C_F0586_v1.md#schedule) as in the [projection estimates](Yin_C_F0587_v1.md#choices).
The following additional choices at each stage precede its start and the second preparation.

1. For the exterior selection take center fraction \(1/2\) and pool exponent \(1/200\).
   The [fraction independent of the widths](Yin_C_F0585_v1.md#fractions) permits marked fraction \(1/2000\) or any smaller fixed positive fraction.
   Thus the missing fraction \(\kappa\) in (19) and the recovered leaf fraction can be fixed before all widths, by the marked count above.
   Choose the site losses for the original, enlarged and prescription tests sufficiently small compared with \(\kappa,10^{-3}\) and \(1/100\).
   The auxiliary tests will use total loss below \(1/100\), the tests for (14) below \(\kappa/2\), and the primary designations below \(10^{-3}\) in the triple count, including the full deletion loss.
   In (10)–(13) we use two bounded-width augmented exterior tests and at most two single-orientation or independent tests in each order.
   The enlarged isometries in (12) have widths at most \(2\sum_{k\le2r+1}k(k+1)\), and degrees at most \(2r\).
   The primary pair uses width and degree two, and (5) uses width and degree one.
   Take \(\theta_0<1/32\) there.
   These choices require no loss decreasing with the stage width.

2. Given the prescription width \(h_0\) at a stage, take \(k_0,m_0\) as above.
   For (17) put \(a_1=(R+1)^2,\ D_1=4(R-1)+1\).
   In the [derivative theorem](Yin_C_F0570_v1.md#statement) use its parameters
\[
              (h,l,k,d)=(a_1,a_1+4r^2,0,D_1).
\]
   The first \(a_1\) linear entries are the linear part of the one-source square and the next four lists are the two sites' two positive observations.
   There are at most \(D_1a_1+2r^2\) common restrictions including the excluded forms, the linear part of the square and the two observations at the minimizing site.
   Write \(M_1\) for the further deletion bound.
   Use \(2(M_1+1)\) disjoint groups of observed axes each of length at least \(h_0+D_1a_1+2r^2\), with total \(p_1\).

   For (9) put \(a_2=(R+m_0)^2,\ D_2=2R\).
   Use
\[
             (h,l,k,d)=(a_2,(p_1+1)a_2+8r^2,0,D_2).
\]
   The linear entries are the \(p_1+1\) maps and the eight lists specified in the calculation.
   The common restrictions number at most \((D_2+p_1)a_2\).
   With further deletion bound \(M_2\) use \(2(M_2+1)\) disjoint groups of auxiliary axes each of length at least \(h_0+(D_2+p_1)a_2\).

   In each experiment restrict to the common kernel in each group separately.
   All these subspaces have dimension at least \(h_0\) and are fixed before the varying site is tested.
   By summing the group failures, fewer than twice the input fraction of sites fail on at least half the groups.
   At every other site one passing group remains wholly untouched by any allowed further deletions, even if those deletions depend on the comparison.
   This is the [disjoint-group argument](Yin_C_F0586_v1.md#sites).
   It uses only one prescription per desired matrix unit and no product of the costs over the groups.

3. Choose the initial primary dimension \(m_1\) backwards from these two widths by the \(R\) height groupings.
   Use \(B_1=10\) and primary packet length \(k'>4\cdot 2^{m_1}(B_1+6)\).
   Use the exterior exponent
\[
                   B_2>(B_1+6)2^{m_1}+m_0+12
\]
   in the ordered selection.
   Choose the fixed counts for the original force and site tests and for the prescriptions to allow both axis lists, the three central sites, at most \(2m_1 k'\) primary leaves, all \(m_0\) additional sources and \(J_{\max}\) further sites.
   Include the original tests of the nonprincipal deletion.
   Use total source bound \(k_n\le\log n\) by late starts.
   For the marked test use exponents \(1/100\) for the pool size and last sampling grid, enlargement \(\gamma\), threshold \(g_0\), dimension \(\dim E\) and the resulting list length and menu exponent.
   Its direction count condition holds eventually at each fixed stage, allowing also the union over all bipartitions.

4. At a fixed stage all powers of \(n\), constants in polynomial degrees, Cramer counts, graph exponents, submean sums and marked-test constants have been specified.
   Take the starts late enough that the deterministic errors tending to zero at these fixed choices tend to zero along the stages.
   This includes the integrated oscillation and relative area estimates, all fixed powers of \(\log n\) in the logarithmic costs, and the probability margins used below.
   In particular the fixed-stage multiples of \(g_0\) that occur as losses are \(o(n)\).
   All original almost-sure and vanishing-area tests at these choices can be included as in the prescribed schedule.
   After the second preparation the enlarged tests use only the fixed widths, degrees and site fractions above and those in the common prescription.
   Their vanishing-area conclusions are used only a bounded number of times on the actual member, with simultaneous tests on all allowed lists.
   A separate area loss is unnecessary for each possible subspace, deleted group or additional source set.

   Take \(m_n=o(n)\) sufficiently large that all of the preceding deterministic sublinear log losses, including both prescription bounds after removing the explicit factor \(1/\zeta\), are \(o(m_n)\).
   For example take the geometric mean of \(n\) and a deterministic \(o(n)\) majorant at least \(g_0\) of their fixed-stage sums, counting the two final prescription losses only a bounded number of times.
   The explicit factors \(e^{2m_n}\) occur just in the definition of \(\rho_0\) for (5) and the second truncation in (12).
   The first is used as an additive error in (6), the first application of (12) and (18).
   The second multiplies the cost in (13) once.
   The triangular volume comparison in (12) has bounded ratios independent of the truncation height, and its exterior order is fixed by \(r\).
   No determinant of growing order is bounded by taking powers of either truncation loss.
   In (6) replacement uses a full-row minor with coefficients bounded by one, irrespective of \(\rho_0\).
   Subsequent polynomial tests on its numerator and denominator have arbitrary coefficient size.
   The rank restorations use consecutive exterior norms and a single appended minor, and the site normalization (20) uses a distance after division by the volume.
   Thus the downstream logarithmic losses are \(O(m_n)+o(n)\) with the coefficient of \(m_n\) bounded independently of the stage width.
   The factors \(B_\alpha\) have also been displayed before applying the rank or interpolation bounds in which they occur.

<a id="selection"></a>
## The specified point and the selection of one exterior member

Fix the chart, the log and dimension tolerances and a relative area allowance \(0<\omega_0<1/10\).
At a deterministic \(z_*\in D\) use the [disk convention](Yin_C_F0571_v1.md#disk).
On the large gap require that **some** passing pivot either fails the strict inequality in (2), or permits both leading columns to be projected to norm at most \(e^{-s_j^*/2+2\alpha n}\) on qualified good points of \(D\) outside relative area \(\omega_0\).
Allow one space of at most \(n^{1/4}\) additional dimensions per disk beyond the initial spaces and the common recovery axes.
Use rational complex spans, Borel paired bases in ties and fixed orders for all finite selections.
These are measurable tests by the rank and subspace constructions in the cited results, countable choices, polynomial suprema and area integrals.
Approximating a finite-dimensional witness at each size retains the bounds with the available exponent slack.

We claim that failure **together with** the hypotheses and tests below has probability at most \(n^{-6}\) at \(z_*\).
Take the following tests of a single member.

* Require the original size, force and recovery tests on the prescribed counts, the second preparation including \(u_n\le\varepsilon\), and at least \(0.99n\) available sites.
  Require \(z_*\) qualified and good, the passing count for pivots and the original nonprincipal deletion and primary designation tests there.
  Require the large gap, and in case of failure choose the reference \(j\) in (2) by fixed order.
  Test the enlarged degree-two visibility at this point for the pair in the pivot change.
* Require original good points on relative area at least \(1-b_*^{-60}\) of \(D\).
  Require the two prescription tests and the indicated original and enlarged polynomial tests on all but a sufficiently small fixed relative area of \(D\), chosen in terms of \(\omega_0\) below.
  These tests concern all allowed inputs at the passing parameters of this member.
  Require also the fixed recovery axes at the stated dimension allowance.

If the claimed bound failed, intersect with the eligible and marked cuts and upper counts for the retained graph at the indicated fixed fractions.
Use the [retained exposure](Yin_C_F0586_v1.md#sites) as in the [three-site trial](Yin_C_F0587_v1.md#trial).
The graph losses at the necessary fixed choices leave probability at least \(n^{-7}\).
After revealing the diagonals, candidates, other colors and the entries meeting the initial intervals and omitted sets in the prescribed order, expose the marks outside the retained product on available sites.
Choose exposed data retaining event probability at least \(n^{-B_1}\) on that product.
The original correction, the second erasure, \(\mathcal E,G\), the graph, available sites and scalar increments are now fixed.
Neither \(\varepsilon\) nor the projection choices need be known on this exposure.
The conditions on their realized values restrict only the event of interest.

Use the designated primary site and the two auxiliary sites with the full deletion height.
Take the fixed losses small enough that fewer than \(10^{-3}n^3\) available triples fail the designations.
The [primary construction](Yin_C_F0586_v1.md#sites) gives a cube of \(m_1\) axes passing the event and the designations at every corner, on a common exterior event of probability at least \(n^{-(B_1+6)2^{m_1}}\).
This step includes choosing the changed leaves in one color class of the graph of large projection entries and avoiding neighbors of the three sites.
It gives the required source projection bound even on the union of the leaves.
The constants used here are all fixed before the original stage starts.
Apply the [height grouping and corner choice](#cube) on each exterior member.
In the resulting zero corner take the designated \(i,l\) and its own \(j,A_1,J\) from the pivot and row tests.
The height and cofactor submean bounds used there, and the lower bound \(|d_D|\ge e^{-g_0}\), fail on vanishing relative area by the fixed-stage estimates.
For each such member choose the further source list in (5), omitting the neighbors of all previously chosen sites and the chosen sites themselves.
This removes \(O(k_n^3)=o(n)\) further positions and preserves the joint source bound.
Fix the grouping and base by finite selection, and this one source list at cost at most \(n^{m_0}\).
This leaves exterior probability at least \(n^{-(B_1+6)2^{m_1}-m_0-1}\).
We still use the original product law off the three fixed stars.
No test on a member was used to infer fresh independence.

Use the [fine-disk selection](Yin_C_F0582_v1.md#fine) for each exterior member with the extra sources now fixed.
For the auxiliary axis groups use the alternative's linear restrictions from (9).
They are determined by that member and the fixed borders alone.
Availability of a fine disk requires the prescription and parameter tests including \(|d_D|\ge e^{-g_0}\) on annulus mass at least \(0.99\).
The weighted overlap bound there loses only a constant factor when averaging these annulus failures over the fine disks with their areas as weights.
Indeed for each allowed radius the overlap grows at most as the squared ratio to the fine radius, canceled by the area density.
The original relative area threshold can thus be chosen small enough that unavailable fine disks have total area below \(\omega_0 |D|/20\).
Call a center regular on a member when the fine disk is available there and the auxiliary prescription tests including the parameter bounds pass at that center on annulus mass at least \(3/4\).
The group failure count below \(n/100\) at passing parameters leaves at least \(n/2\) regular exterior centers on each available fine disk by averaging.

Use [ordered alternatives](Yin_C_F0523_v1.md#selection) with constant scores and equality of these two labels, separately for each fine disk.
The remaining site set has size at least \(0.9n\) and inherits the required cuts.
Use also the marked test with the prescribed menus, including all bipartitions by a union bound.
The total exceptional probability is bounded by
\[
           O(n^{2/100-B_2})+\exp(O(n)-c n b_n)
\]
with a positive constant at each fixed stage, smaller than the retained exterior probability.
Thus a **single** base member has the required selections on all its available fine disks.
At every supplied mark the two alternatives have the regular label at that center, so each passes jointly with the base on mass at least \(1/2\).
They share the same primary borders, grouping, zero corner designation in the cube and additional source list.
They need no common choice of other measured quantities such as \(J\), the coefficients \(c_b\), or the direction realizing an auxiliary matrix unit.
The analytic directions in (20) are those of the base only.

Apply (9)–(22) to that member.
At the variable point the only new site tests needed are on its unforced corner.
At all other corners upper bounds and submean use the fixed-stage cofactor expressions.
In particular no area loss of unspecified decay rate is summed over the growing cube.
At each Cramer choice and fine disk the marked test gives \(O(n^{2/100})\) families, each with a fixed positive fraction of leaves and a space of dimension at most \(n^{2/100}\).
The original recovery inequality adds \(O(n^{12/100})\) dimensions per family.
With \(O(n^{2/100})\) fine disks the total is \(O(n^{16/100})\) per coarse disk at the fixed choices, within \(n^{1/4}\) even with the Cramer counts and channel images by late starts.
The marked exceptional areas sum with area weights to \(o(|D|)\), and the oscillation, source selection, submean and boundary losses are also vanishing.
The fixed area thresholds for the member tests and unavailable disks leave total loss below \(\omega_0/2\) among qualified good points.
Equation (22) and the exponent slack now contradict failure on that corner, proving the claimed joint probability bound.

<a id="area"></a>
## The projected inverse on the original sites

Integrate the bound \(n^{-6}\) over the specified point as in the [disk summation proof](Yin_C_F0546_v1.md#finish).
Markov's inequality at half the area and summation over \(O(n^{1/100})\) disks and all sizes imply that almost surely eventually no disk has tested failure on more than half of its area.
The original and second site and size tests hold eventually, including \(u_n\le\varepsilon\) by the summable exception.
The remaining tests at \(z_*\), including nonprincipal deletion, coefficient-family designations and the point qualifications, leave more than half of each retained disk available after discarding disks of vanishing total area.
Here use the [original height rate](Yin_C_F0524_v1.md#heights) for the good-point fraction, and bounded overlap and fixed relative thresholds for the other vanishing-area tests.
If using a fixed preliminary area allowance, take it sufficiently small compared with these thresholds and carry the resulting arbitrarily small extra loss.
These arguments use only the single-size laws.

Choose a successful \(z_*\) and pivot on each disk needing them.
Take the sum of all the extra spaces, of dimension \(O(n^{1/100+1/4})\) per chart, counting the common recovery axes and initial spaces just once.
Use the cofactor lower bounds for the chosen pivots at the comparison points, as well as both preliminary projection estimates.
The [rank-two expansion](#reduction) now gives a log bound \(O(\alpha n)+o(n)\).
Indeed for \(m\ge t/2\) use the compressed norm, and for \(m<t/2\) a pivot failing (2) gives \(d_*-m\le0,\ s_j^*-2m\le60\alpha n\).
When the second test was needed, the rate \(s_j^*/2\) with exponent loss \(2\alpha n\) permits \(m'=s_j^*/2-\alpha n\) in that expansion.
Then \(d_*-m'<0\) and \(s_j^*-2m'=2\alpha n\).
The area loss is \(O(\omega_0)+o(1)\) apart from the preliminary allowances.
Sending the log, dimension and area tolerances to zero over a countable exhaustion and advancing sufficiently slowly on each path gives level-independent removed spaces of dimension \(o(n)\) with complementary projections \(P\) such that
\[
                 \log K_*(P C P^{\mathsf T})=o(n)
\]
in area on all compact regular regions on all sheets.
Here \(o(n)\) in area means convergence to zero in area after division by \(n\).
The two tests of \(K_*\) decrease under any further such compression, by restriction of the unit vectors to contractions.

Choose the [strengthened principal approximation](Yin_C_F0546_v1.md#finish) on \(T_0\).
At each fixed size both \(L^{-1}\) and its exterior square converge to \((M^{-1})_{O,O}\) and its exterior square at almost every evaluation on the field-invertible event as the change tends to zero.
Use bounded convergence on the failing area in \(|z|\le n\) to choose deterministic changes with both errors at most one except on area at most \(1/n\), with failure probability at most \(n^{-3}\).
Use also the full-measure choice for field invertibility of the auxiliary matrices.
Thus these estimates apply almost surely eventually along the required sizes.
Multiplication by \(G\) and compression cost bounded factors on compact patches for both errors.
The skew norm uses the first error and each directional determinant uses the second.
Consequently the same log estimate holds with \(C\) replaced by \((M^{-1})_{O,O}G\).

<a id="comparison"></a>
## Removing the last logarithm

Include in the removed space the omitted axes, the initial inclusions of the [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) and the conjugate of its second inclusion.
Include all channel matrix-unit images of these and the previous spaces, also allowing a different initial erasure in the comparison.
Call the enlarged space \(E_0\), of dimension \(k=o(n)\).
It and its conjugate and their orthogonal complements are invariant under all channel matrices applied identically at each site.
For \(C_0=\pi_{E_0^\perp}M^{-1}|_{\bar E_0^\perp}\), the original projected tail from index two gives \(\log^+s_2^\downarrow(C_0)=o(n)\) in area.
Indeed the first unprojected singular term has rank at most one, the terms from index two have the one-sided bounds used in the reduction and the ordinary approximation costs at most one.
Hence \(0\le J_r(C_0)-J_1(C_0)\le(r-1)\log^+s_2^\downarrow(C_0)=o(n)\) there.
The [cutoff-one conclusion](Yin_C_F0587_v1.md#comparison) also gives this reduction.
For real \(b_n'\) common to the disks and sheets we obtain
\[
     \frac{\log|\det M|+\log^+s_1^\downarrow(C_0)}n-b_n'
                                        \longrightarrow q\,l(M(s))
\]
in area.

Take a level-independent unitary \(U_0\) with first \(k\) columns spanning \(E_0\), and use the [numerical signed comparison](Yin_C_F0544_v1.md#statement) at \(p=1\) on
\[
                        M'=U_0^{\mathsf T}G^{-1}M U_0 .
\]
Its ordinary inverse corner \(B'\) represents the projected inverse with right multiplier \(G\) in orthonormal coordinates on the two sides.
Indeed the remaining columns of \(U_0\) and their conjugates identify the two complements.
The zero-padded and coordinate versions of the directional tests agree by the isometry and its transpose.
Thus \(\log K_*(B')=o(n)\) in area.
The singular values of \(B'\) agree up to bounded factors with those of \(C_0\) on the compact patches because \(G\) maps \(\bar E_0^\perp\) bijectively to itself with bounded norm and inverse norm.
The ordinary block of \(M'\) has polynomial norm there by the ordinary diagonal bound, the almost-sure polynomial bound on all normalized strict upper entries from second moments, and the bounded field matrices.
The numerical comparison therefore gives for its signed ratio \(\rho'\)
\[
                     \log^+s_1^\downarrow(C_0)+\log\rho'=o(n)
\]
in area.

As in the [minor calculation with a variable channel change](Yin_C_F0560_v1.md#minors), both families defining \(\rho'\) are nonzero and have minor orders at most \(2k+1\).
Clear a common denominator of \(G^{-1}\) to power \(2k+1\) in **both** families, including fixed generator denominators if needed.
This changes neither the ratio nor the signed pairing in each minor order.
The cleared families have degree \(O(k+1)=o(n)\) in fixed generators, even with sample-dependent coefficients.
The [algebraic norm bound](Yin_C_F0506_v1.md#statement) on the maximum norms gives \(\log\rho'=a_n+o(n)\) with real \(a_n\) common to all disks and sheets.
Substitution gives the stated convergence in area with \(c_n=b_n'+a_n/n\).
Exhaustion outside the finite base exclusions gives convergence in area on every disk.
The determinant of \(M\) has degree \(O(n)\) in the generators, so the [fixed exponent criterion](Yin_C_F0506_v1.md#limit) upgrades this to every stated local norm with sheet maximum.
This proves the negative-sign comparison from the stated projection and prescription estimates.

## Current assessment

[Selected decision](#decision-negative-reviewed)

## Assessment history

### Decision negative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:54 |
| status | open |
| reason | The second estimate uses the two pivot columns, a common source subspace and a marked functional. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Negative comparison](#statement) | Both the projected signed estimate and the centered limit, arbitrary input directions satisfying the indicated signed approximation, all qualifying sizes, sheets and modes. |
| argument | [Ordinary equations](#argument) | Whole proof, starting with the signed preparation, the two original projections and the allowed changes. |
| support | [Reduction](#reduction) | Rank-two determinant and the scale of the outstanding symmetric test. |
| support | [Pivot](#pivot) | Transfer to a second site and a visible active entry. |
| support | [Row interpolation](#rows) | Coefficient arrays of minors and a fixed set of spatial rows. |
| support | [Trial](#cube) | Unequal auxiliary slots, grouping, paired forces and prescriptions. |
| support | [Extra sources](#interpolation) | Sampling the enlarged isometry and the bounded-coefficient lift of the desired direction. |
| support | [Observation](#observation) | Derivatives at all sources with the two leaf weights at the same mark. |
| support | [Rank estimates](#source) | Two differentiations of augmented volumes, removal and restoration of large singular directions. |
| support | [Distance](#distance) | Single-corner derivative, the common source kernel and the relative bound for the functional. |
| support | [Marked functional](#marked) | Several directions and one meromorphic coefficient column. |
| support | [Analytic rows](#analytic) | Exterior volumes, transfer, leaf slots, arbitrary upper scales and menus. |
| support | [Recovery](#recovery) | Full residual of the actual column before its projection and the second improvement. |
| support | [Choices](#choices) | Widths, thresholds, order of the stages and losses with bounded exponents. |
| support | [Member selection](#selection) | Probabilities, conditioning, overlapping disks, dimension and area budgets. |
| support | [Limit](#area) | Countable stages, joint signed bound and exterior-square approximation. |
| support | [Last logarithm](#comparison) | Two-sided inclusions, changing channels, scalar normalization and norm upgrade. |
| dependency | [signed field preparation](Yin_C_F0586_v1.md#statement) | Signed coordinates, output range and level-independent error. |
| support | [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope in Axis A. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion and the channel margins. |
| dependency | [deterministic site gauge](Yin_C_F0584_v1.md#phase) | Site gauge with a fixed input law. |
| dependency | [one-column version of (4)](Yin_C_F0586_v1.md#test) | One-column independent values and exact common values at every scale. |
| dependency | [primary construction](Yin_C_F0586_v1.md#sites) | Bounded projection on all actual sources, deletion groups and exposure. |
| dependency | [many-column implication](Yin_C_F0583_v1.md#statement) | Packet input to the common numerical scale. |
| dependency | [channel and site comparison](Yin_C_F0584_v1.md#statement) | Pointwise transfer and site phases. |
| dependency | [projection estimates](Yin_C_F0587_v1.md#statement) | Full one-sided removal from index two and first improvement at index one. |
| dependency | [numerical signed comparison](Yin_C_F0544_v1.md#statement) | Rank-two comparison of the signed determinant and its two tests. |
| dependency | [original ordinary sites](Yin_C_F0502_v1.md#ordinary) | Original sets and first exposure. |
| dependency | [principal change](Yin_C_F0509_v1.md#ordinary) | Changed omitted block and original inverse. |
| dependency | [channel fit](Yin_C_F0586_v1.md#field) | Channel preservation of the active subspace. |
| dependency | [enlarged site test](Yin_C_F0545_v1.md#visibility) | Joint span modulo the enlarged space. |
| dependency | [original height rate](Yin_C_F0524_v1.md#heights) | Uniform rates for the original good points. |
| dependency | [original higher-index inputs](Yin_C_F0587_v1.md#argument) | Grid estimates above the marked rank. |
| dependency | [higher-index projections](Yin_C_F0540_v1.md#ordinary) | Single-side bounds above the least rank. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Unprojected remainder past logarithmic order. |
| dependency | [grid selection](Yin_C_F0546_v1.md#argument) | Choice with slack at each size. |
| dependency | [single-orientation test](Yin_C_F0539_v1.md#statement) | Pivot regularity and observations on a single isometry. |
| dependency | [weighted cofactor bounds](Yin_C_F0546_v1.md#pivots) | Two-resolution decomposition of one inverse after deletion of its pivot. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Expansion in complementary minors. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Polynomial numerators for unequal spatial orders. |
| dependency | [oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Averaging relative logarithms at the required spatial sites. |
| dependency | [pivot transfer](Yin_C_F0546_v1.md#second) | Changing the reference pivot and the transferred source. |
| dependency | [nonprincipal deletion](Yin_C_F0579_v1.md#different) | Triple height on the original sites. |
| dependency | [subsequent trial](Yin_C_F0579_v1.md#trial) | One varying star in the different row and column orders. |
| dependency | [grouping by all heights](Yin_C_F0572_v1.md#heights) | Grouping preserving all required orders. |
| dependency | [height calculation after the channel change](Yin_C_F0587_v1.md#heights) | Jacobi weights under the sitewise channel change. |
| dependency | [directed scalar increments](Yin_C_F0441_v1.md#statement) | Force increments in conjugate directions. |
| dependency | [original recovery inequality](Yin_C_F0523_v1.md#statement) | Original force, ranges and column recovery. |
| dependency | [positive lift test](Yin_C_F0587_v1.md#derivative) | Positive differences and original equation bounds at the changing slots. |
| dependency | [ordered alternatives](Yin_C_F0523_v1.md#selection) | Two alternatives with a common pool. |
| dependency | [rank-one cofactor formula](Yin_C_F0576_v1.md#columns) | Lift formulas for the differential of each Schur entry. |
| dependency | [derivative theorem](Yin_C_F0570_v1.md#statement) | Boolean derivatives uniform over the polynomial with common exclusions. |
| dependency | [two resolvent orders](Yin_C_F0570_v1.md#response) | Linearizations using both orders and no Boolean reduction of the difference. |
| dependency | [the exterior differentiation proof](Yin_C_F0576_v1.md#volume) | Volume differentiation on fixed-width columns. |
| dependency | [single-corner comparison](Yin_C_F0585_v1.md#argument) | Reference-site subtraction before the other sites vary. |
| dependency | [marked observation theorem](Yin_C_F0522_v1.md#statement) | Original graph and polynomial test to be extended. |
| dependency | [count of failure pairs](Yin_C_F0522_v1.md#count) | Counting sites against arbitrary functionals. |
| dependency | [constant-fraction word estimate](Yin_C_F0498_v1.md#words) | Word bound for unbounded variables. |
| dependency | [fraction independent of the widths](Yin_C_F0585_v1.md#fractions) | Threshold chosen before width and enlarged menus. |
| dependency | [sampling theorem](Yin_C_F0499_v1.md#statement) | Lists of several directions per center with a common coefficient vector. |
| dependency | [basis argument](Yin_C_F0522_v1.md#bases) | Recovery with the selected bases. |
| dependency | [fixing leaves and bases](Yin_C_F0522_v1.md#fixed) | Families on small disks and their dimensions. |
| dependency | [individual site normalization](Yin_C_F0585_v1.md#analytic) | Normalization by the actual exterior minor volume. |
| dependency | [annulus law](Yin_C_F0492_v1.md#statement) | Transfer for the two polynomial inequalities. |
| dependency | [prescription schedule](Yin_C_F0586_v1.md#schedule) | Area passage and order of choices. |
| dependency | [projection estimates](Yin_C_F0587_v1.md#choices) | Compatibility with the initial projection stages. |
| dependency | [disk convention](Yin_C_F0571_v1.md#disk) | Measurable failure tests with rational spans. |
| dependency | [three-site trial](Yin_C_F0587_v1.md#trial) | Qualifying triples and the actual product law. |
| dependency | [fine-disk selection](Yin_C_F0582_v1.md#fine) | Ordered selections on finer disks. |
| dependency | [strengthened principal approximation](Yin_C_F0546_v1.md#finish) | Approximation through order two before the field change. |
| dependency | [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) | Two enlarged inclusions and minor logarithm. |
| dependency | [cutoff-one conclusion](Yin_C_F0587_v1.md#comparison) | Initial projected comparison at cutoff one. |
| dependency | [minor calculation with a variable channel change](Yin_C_F0560_v1.md#minors) | Common denominator in both signed families. |
| dependency | [algebraic norm bound](Yin_C_F0506_v1.md#statement) | Low-degree scalar replacement. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade to all finite local norms with sheet maximum. |

### Decision negative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:16 |
| status | proved |
| reason | The common source estimate bounds the coefficient at the scale of the selected symmetric column before interpolation. Full residual recovery then gives the missing rate without the deleted inverse norm. Independent inspection confirms the area, determinant and norm arguments on the stated sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Negative comparison](#statement) | Both the projected signed estimate and the centered limit, arbitrary input directions satisfying the indicated signed approximation, all qualifying sizes, sheets and modes. |
| argument | [Ordinary equations](#argument) | Whole proof, starting with the signed preparation, the two original projections and the allowed changes. |
| support | [Reduction](#reduction) | Rank-two determinant and the scale of the outstanding symmetric test. |
| support | [Pivot](#pivot) | Transfer to a second site and a visible active entry. |
| support | [Row interpolation](#rows) | Coefficient arrays of minors and a fixed set of spatial rows. |
| support | [Trial](#cube) | Unequal auxiliary slots, grouping, paired forces and prescriptions. |
| support | [Extra sources](#interpolation) | Sampling the enlarged isometry and the bounded-coefficient lift of the desired direction. |
| support | [Observation](#observation) | Derivatives at all sources with the two leaf weights at the same mark. |
| support | [Rank estimates](#source) | Two differentiations of augmented volumes, removal and restoration of large singular directions. |
| support | [Distance](#distance) | Single-corner derivative, the common source kernel and the relative bound for the functional. |
| support | [Marked functional](#marked) | Several directions and one meromorphic coefficient column. |
| support | [Analytic rows](#analytic) | Exterior volumes, transfer, leaf slots, arbitrary upper scales and menus. |
| support | [Recovery](#recovery) | Full residual of the actual column before its projection and the second improvement. |
| support | [Choices](#choices) | Widths, thresholds, order of the stages and losses with bounded exponents. |
| support | [Member selection](#selection) | Probabilities, conditioning, overlapping disks, dimension and area budgets. |
| support | [Limit](#area) | Countable stages, joint signed bound and exterior-square approximation. |
| support | [Last logarithm](#comparison) | Two-sided inclusions, changing channels, scalar normalization and norm upgrade. |
| dependency | [signed field preparation](Yin_C_F0586_v1.md#statement) | Signed coordinates, output range and level-independent error. |
| support | [planar array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope in Axis A. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion and the channel margins. |
| dependency | [deterministic site gauge](Yin_C_F0584_v1.md#phase) | Site gauge with a fixed input law. |
| dependency | [one-column version of (4)](Yin_C_F0586_v1.md#test) | One-column independent values and exact common values at every scale. |
| dependency | [primary construction](Yin_C_F0586_v1.md#sites) | Bounded projection on all actual sources, deletion groups and exposure. |
| dependency | [many-column implication](Yin_C_F0583_v1.md#statement) | Packet input to the common numerical scale. |
| dependency | [channel and site comparison](Yin_C_F0584_v1.md#statement) | Pointwise transfer and site phases. |
| dependency | [projection estimates](Yin_C_F0587_v1.md#statement) | Full one-sided removal from index two and first improvement at index one. |
| dependency | [numerical signed comparison](Yin_C_F0544_v1.md#statement) | Rank-two comparison of the signed determinant and its two tests. |
| dependency | [original ordinary sites](Yin_C_F0502_v1.md#ordinary) | Original sets and first exposure. |
| dependency | [principal change](Yin_C_F0509_v1.md#ordinary) | Changed omitted block and original inverse. |
| dependency | [channel fit](Yin_C_F0586_v1.md#field) | Channel preservation of the active subspace. |
| dependency | [enlarged site test](Yin_C_F0545_v1.md#visibility) | Joint span modulo the enlarged space. |
| dependency | [original height rate](Yin_C_F0524_v1.md#heights) | Uniform rates for the original good points. |
| dependency | [original higher-index inputs](Yin_C_F0587_v1.md#argument) | Grid estimates above the marked rank. |
| dependency | [higher-index projections](Yin_C_F0540_v1.md#ordinary) | Single-side bounds above the least rank. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Unprojected remainder past logarithmic order. |
| dependency | [grid selection](Yin_C_F0546_v1.md#argument) | Choice with slack at each size. |
| dependency | [single-orientation test](Yin_C_F0539_v1.md#statement) | Pivot regularity and observations on a single isometry. |
| dependency | [weighted cofactor bounds](Yin_C_F0546_v1.md#pivots) | Two-resolution decomposition of one inverse after deletion of its pivot. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Expansion in complementary minors. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Polynomial numerators for unequal spatial orders. |
| dependency | [oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Averaging relative logarithms at the required spatial sites. |
| dependency | [pivot transfer](Yin_C_F0546_v1.md#second) | Changing the reference pivot and the transferred source. |
| dependency | [nonprincipal deletion](Yin_C_F0579_v1.md#different) | Triple height on the original sites. |
| dependency | [subsequent trial](Yin_C_F0579_v1.md#trial) | One varying star in the different row and column orders. |
| dependency | [grouping by all heights](Yin_C_F0572_v1.md#heights) | Grouping preserving all required orders. |
| dependency | [height calculation after the channel change](Yin_C_F0587_v1.md#heights) | Jacobi weights under the sitewise channel change. |
| dependency | [directed scalar increments](Yin_C_F0441_v1.md#statement) | Force increments in conjugate directions. |
| dependency | [original recovery inequality](Yin_C_F0523_v1.md#statement) | Original force, ranges and column recovery. |
| dependency | [positive lift test](Yin_C_F0587_v1.md#derivative) | Positive differences and original equation bounds at the changing slots. |
| dependency | [ordered alternatives](Yin_C_F0523_v1.md#selection) | Two alternatives with a common pool. |
| dependency | [rank-one cofactor formula](Yin_C_F0576_v1.md#columns) | Lift formulas for the differential of each Schur entry. |
| dependency | [derivative theorem](Yin_C_F0570_v1.md#statement) | Boolean derivatives uniform over the polynomial with common exclusions. |
| dependency | [two resolvent orders](Yin_C_F0570_v1.md#response) | Linearizations using both orders and no Boolean reduction of the difference. |
| dependency | [the exterior differentiation proof](Yin_C_F0576_v1.md#volume) | Volume differentiation on fixed-width columns. |
| dependency | [single-corner comparison](Yin_C_F0585_v1.md#argument) | Reference-site subtraction before the other sites vary. |
| dependency | [marked observation theorem](Yin_C_F0522_v1.md#statement) | Original graph and polynomial test to be extended. |
| dependency | [count of failure pairs](Yin_C_F0522_v1.md#count) | Counting sites against arbitrary functionals. |
| dependency | [constant-fraction word estimate](Yin_C_F0498_v1.md#words) | Word bound for unbounded variables. |
| dependency | [fraction independent of the widths](Yin_C_F0585_v1.md#fractions) | Threshold chosen before width and enlarged menus. |
| dependency | [sampling theorem](Yin_C_F0499_v1.md#statement) | Lists of several directions per center with a common coefficient vector. |
| dependency | [basis argument](Yin_C_F0522_v1.md#bases) | Recovery with the selected bases. |
| dependency | [fixing leaves and bases](Yin_C_F0522_v1.md#fixed) | Families on small disks and their dimensions. |
| dependency | [individual site normalization](Yin_C_F0585_v1.md#analytic) | Normalization by the actual exterior minor volume. |
| dependency | [annulus law](Yin_C_F0492_v1.md#statement) | Transfer for the two polynomial inequalities. |
| dependency | [prescription schedule](Yin_C_F0586_v1.md#schedule) | Area passage and order of choices. |
| dependency | [projection estimates](Yin_C_F0587_v1.md#choices) | Compatibility with the initial projection stages. |
| dependency | [disk convention](Yin_C_F0571_v1.md#disk) | Measurable failure tests with rational spans. |
| dependency | [three-site trial](Yin_C_F0587_v1.md#trial) | Qualifying triples and the actual product law. |
| dependency | [fine-disk selection](Yin_C_F0582_v1.md#fine) | Ordered selections on finer disks. |
| dependency | [strengthened principal approximation](Yin_C_F0546_v1.md#finish) | Approximation through order two before the field change. |
| dependency | [comparison at cutoff \(r\)](Yin_C_F0540_v1.md#statement) | Two enlarged inclusions and minor logarithm. |
| dependency | [cutoff-one conclusion](Yin_C_F0587_v1.md#comparison) | Initial projected comparison at cutoff one. |
| dependency | [minor calculation with a variable channel change](Yin_C_F0560_v1.md#minors) | Common denominator in both signed families. |
| dependency | [algebraic norm bound](Yin_C_F0506_v1.md#statement) | Low-degree scalar replacement. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade to all finite local norms with sheet maximum. |
| review | [Independent review](../audits/reviews/Yin_R_F0592_v1.md#finding) | Negative signed projection, two pivot tests and centered determinant comparison at every qualifying size. |
