---
author: Yin
---

# A simultaneous stack test with different changes on different site classes

## Scope

The [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) leads to triangular changes of the physical tuple that may differ between finitely many classes of sites.
The estimate below uses the physical array throughout, with the site classes entering the source and observation maps.

<a id="statement"></a>
## The simultaneous estimate

Use the [array, realization and completion hypotheses](Yin_C_F0628_v1.md#statement) of the common perturbation comparison.
In particular the independent Hermitian arrays \(W_j\), \(1\le j\le g\), have centered strict upper entries of second absolute moment \(1/n\), satisfy (L-off) and (D-trunc), and may have arbitrary coupling across sizes.
The denominator \(Q\) of order \(q\) is injective at the free standard semicirculars.
Use the [three groups in upper triangular order](Yin_C_F0628_v1.md#actions), with the fixed algebraic changes giving the pure active selectors in the individual input and output noise ideals as in [the fixed coordinates](Yin_C_F0694_v1.md#selectors).
Write \(H^f\) for the resulting pencil with coefficients \(A_j\), including the drift \(A_0\).
The letters in \(H^f\) are the original \(W_j\).
No transpose symmetry of the sample is needed.
Write \(J\) for the numerical injection of the \(m>0\) active channels into these three groups and \(J_M\) for its middle component.
Here \(m\) counts all copies and coordinates of the nonconstant types.

Fix a deterministic partition of the \(n\) sites into \(k\) classes of sizes at least \(\delta n\), with \(k,\delta>0\) fixed, and denote their coordinate projections by \(\pi_t\).
The partition may vary with size.
For class \(t\), take further changes \(S_t^+,(B'_t)^+\) on input and output respectively in the [individual algebras](Yin_C_F0694_v1.md#fixed) of \(H^f\).
They preserve the upper triangular flags and the three groups in their given order, with identity diagonal layers.
Require a common fixed bound on the changes and their inverses.
Use the [insertion and extraction maps](Yin_C_F0694_v1.md#sources)
\[
 C_t:=((B'_t)^+)^{-1}J,\qquad
 R_t:=J^*(S_t^+)^{-1},\qquad L_t:=J^*(B'_t)^+,\qquad L_t C_t=I_m .
\]
Fix a length \(L\) and a norm bound, and take any list \(D_1,\ldots,D_L\) within this bound with \(JD_\nu J^*\) in the fixed active corner of the normalized maps from input to output.
The products used below satisfy, for all \(s,t,\nu\),
\[
 C_sD_\nu R_t\in\sum_{j>0} A_j\mathscr I_f,\qquad
 C_tL_s\in\mathscr I_f^{\rm out},                                      \tag{1}
\]
where the two ideals are the stable powers of the input and output noise ideals.
Indeed the first space is a bimodule containing the fixed active corner by [the stable power calculation](Yin_C_F0691_v1.md#corner).
The second contains \(JJ^*\) on output and is a two-sided ideal.
Multiplication on the two sides can use different classes.

Choose the [ordinary sites and stages](Yin_C_F0632_v1.md#sources) with the [reserved interval specified below](#exterior).
Let \(T\) be the omitted set, \(O:=T^c\), and \(\mathcal K,\mathcal L\) the sums of physical channel images of \(K:=\ker Q,\ L_Q:=\ker Q^*\), respectively.
The initial site exclusion will be
\[
 E_*:=\mathbb C^T+\mathcal M_*,\qquad
 \mathcal M_*:=\sum_{t=1}^k\pi_t(\mathcal K+\mathcal L).
\]
This is the smallest space containing the original \(E_0\) and invariant under all \(\pi_t\).
Let \(E\supseteq E_*\) be invariant under all \(\pi_t\) and \(U_E\) an isometry onto \(E^\perp\).
Use one such isometry on every channel.
Let \(U_M,V_M\) be the middle diagonal blocks of the total output and input changes, including the fixed ones, acting sitewise in the specified classes.
At the nonsingular levels of the completion \(N_z\), set
\[
 Z_E:=(J_M\otimes U_E)^*(U_M N_z V_M)^{-1}(J_M\otimes U_E),\qquad
 b_d(X):=\inf_{P\in{\rm GL}_m(\mathbb C)}
 s_d^\downarrow\left(\operatorname{col}_{\nu=1}^L
       (P D_\nu\otimes I) X(P^{-1}\otimes I)\right)
\]
with zero padding of the singular values.

Almost surely eventually on each compact set of regular evaluations, outside sets of planar area tending to zero, simultaneously on all sheets,
\[
 \log^+ b_d(Z_E)\le C\log(e n/d)+C_n\log^+(C m_n/d)+C,
 \qquad C_0\log n\le d\le n,\qquad
 C_n=O(\log n),\quad C_n m_n=o(n).                                     \tag{2}
\]
Here \(m_n\) is the threshold of the ordinary construction, and the constants may depend on the regular compact set, the fixed systems, dimensions, norm bounds and \(\delta\).
Exclude the finitely many singularities for the fixed bases, minors, substitutions and observation maps.
The estimate is simultaneous over the allowed changes, lists and further common compressions, even if selected using the sample and level.
The ordinary construction is for the prescribed deterministic partition.
For \(k=1\) this gives the [single change estimate](Yin_C_F0694_v1.md#stack) on the indicated slots.
For lists of the two slots per perturbation in the [coupled rank comparison](Yin_C_F0690_v1.md#statement), this supplies its singular value condition (7), leaving the derivative condition separate.

<a id="argument"></a>
<a id="sources"></a>
## The projected source equations

First take \(E=E_*\) and abbreviate \(Z:=Z_{E_*}\).
Write \(\mathcal C,\mathcal R\) for the sitewise maps with blocks \(C_t,R_t\) on class \(t\).
On data in \((E_*^\perp)^m\), solve \(H^f x=\mathcal C f\), extract \(\mathcal R x\) and project to \((E_*^\perp)^m\).
The resulting map in the chosen coordinates is \(Z\).

Indeed both \(E_*\) and its orthogonal complement are invariant under the class projections, so all sitewise changes and their inverses preserve the corresponding channel spaces.
On undoing the fixed changes the source in the last equation vanishes, the first lies in \(K^\perp\) and the middle source is \(U_M^{-1}J_M f\), writing \(J_M\) also for its ampliation on sites.
The original last unknown lies in \(L_Q\), so its contribution to the extraction belongs to \(E_*^m\).
The first source leaves the constraint that the denominator input of the middle unknown be perpendicular to \(K\).
Hence [the middle solution formula](Yin_C_F0628_v1.md#middle) applies with zero perturbation.
The partial isometry term there has range in the denominator copy of \(K\) and vanishes on the projected extraction.
This proves the assertion and solvability.
The adjoint equations interchange the outer groups and \(K,L_Q\), giving \(Z^*\) with insertion \(\mathcal R^*\) and extraction \(\mathcal C^*\).

Take two independent \(n\)-by-\(s\) circular Gaussian matrices \(S_0,T_0\) of entry variance \(1/n\), independent of the arrays before masking their rows on \(T\) to zero.
Use the same scalar matrix on every active channel.
Let \(\Pi_S,\Pi_T\) project onto the domain vectors whose images under \(S_0,T_0\) lie in \(E_*^\perp\), respectively.
Write \(S:=S_0\Pi_S,\ T_1:=T_0\Pi_T\) in the coordinates of \(E_*^\perp\) and put \(B:=T_1^* Z S\).
We keep the zero directions on the source spaces.

For each triple \((t,i,b)\) of site class, active channel and denominator coordinate take a copy of \(Q\oplus Q^*\), and call the direct sum \(Q_\sharp\).
Define
\[
 (\mathcal E w)_i:=\sum_{t,b}\pi_t
     \left((w_{tib}^+)_b+(w_{tib}^-)_b\right).
\]
Allowing the unknowns in these summands to vary separately gives
\(\mathcal E\ker Q_\sharp=\mathcal E\ker Q_\sharp^*=\mathcal M_*^m\).
Use the fixed pencil \(\mathcal H:=H^f\oplus Q_\sharp\oplus Q_\sharp\) of channel order \(D\), with coefficients \(\mathcal H_j\), and the equations
\[
 \begin{aligned}
 \mathcal H\mathbf x&=(\mathcal C S_0 a,0,\mathcal E^* S_0 a),
 &\mathbf x&=(x,w,\xi),&
 X(\mathbf x)&:=\mathcal R x+\mathcal E w,\\
 \mathcal H^*\mathbf y&=(\mathcal R^*T_0 b',\mathcal E^* T_0 b',0),
 &\mathbf y&=(y,\zeta,\widetilde w),&
 Y(\mathbf y)&:=\mathcal C^* y+\mathcal E\widetilde w .
 \end{aligned}                                                        \tag{3}
\]
The inhomogeneous auxiliary equations require exactly \(a=\Pi_S a,\ b'=\Pi_T b'\) by orthogonality to the corresponding adjoint kernels and the masks.
Under these constraints choose linear solutions with
\[
                  T_0^*X(\mathbf x)=Ba,\qquad
                  S_0^*Y(\mathbf y)=B^*b'.                            \tag{4}
\]
In fact \(T_0^*\mathcal M_*=\ker\Pi_T\), so one can realize the projection of \(T_0^*\mathcal R x\) onto \(\operatorname{ran}\Pi_T\) by choosing \(w\) in the kernel.
The analogous assertion with \(S_0^*,\widetilde w\) gives the other identity.
This is the [source construction (7)–(8)](Yin_C_F0632_v1.md#sources) with a fixed number of additional copies.
All the class projections in (3) act sitewise, including those in \(\mathcal E\).

<a id="pairing"></a>
## One pair of channel vectors for every class

For \(d\le s\), set \(h:=e^{t_d}\), where \(t_d\) will be chosen below.
Suppose \(b_d(B)>2h\).
By [rectangular balancing](Yin_C_F0691_v1.md#balance), for some \(P\) the matrix
\(B':=\operatorname{col}_\nu P D_\nu B P^{-1}\)
has weighted frames \(U=\operatorname{col}_\nu U_\nu,V\) with
\[
 B'V=U\Sigma,\qquad (B')^*U=V\Sigma,\qquad
 \max(\|U\|,\|V\|)\le1,\qquad \|\Sigma^{-1}\|\le h^{-1}
\]
and vectors \(v_0,w_0\in\mathbb C^m\) with \(|w_0^*v_0|\ge1/2\).
In particular, for every row \(\ell\) and every isometric restriction \(R\) of the columns of codimension at most \(\delta_0 d\),
\[
 \sum_\nu\|\ell U_\nu R\|_{\rm HS}^2\ge c d|\ell v_0|^2,\qquad
 \|\ell V R\|_{\rm HS}^2\ge c d|\ell w_0|^2 .
\]
Here and below we suppress identity factors on sites and source coordinates.
Set \(a:=P^{-1}V\Sigma^{-1},\ b':=\sum_\nu D_\nu^*P^*U_\nu\Sigma^{-1}\).
The frames are supported on the positive singular spaces, so \(a,b'\) satisfy the source constraints since \(B=\Pi_T B\Pi_S\).
By (4),
\[
 \|P a\|\le h^{-1},\qquad
 P D_\nu T_0^*X(\mathbf x)=U_\nu,\qquad
 P^{-*} S_0^*Y(\mathbf y)=V .                                        \tag{5}
\]

Extend the products in (1) by zero to the two extra summands of \(\mathcal H\).
The [pure selector argument](Yin_C_F0632_v1.md#observations) applies with the additional constant copies.
In fact lifts of the algebra words act separately on each summand, and the zero extensions of the two active selectors belong to every power of the corresponding noise ideals.
Sandwich a lift of the fixed active corner between these selectors and multiply by lifts of the changes on both sides.
For the output product use \(((B'_t)^+)^{-1}JJ^*(B'_s)^+\) with the extended output selector.
Thus (1) holds in the enlarged spaces, with \(\mathcal H_j\) replacing \(A_j\).
Fix a single class \(a_0\).
On regular compacts write
\[
 C_{a_0} D_\nu R_t=\sum_{j>0}\mathcal H_j F_{\nu tj},
 \qquad F_{\nu tj}\in\mathscr I ,
\]
where \(\mathscr I\) is the enlarged stable input ideal.
The coefficients in a fixed basis are bounded by inversion of a fixed nonsingular minor on the image space.
This also gives bounded coordinates for \(C_tL_{a_0}\) in the enlarged stable output ideal.

Use the [trace row on \(D\) copies and successive quotients](Yin_C_F0623_v1.md#active).
For a channel row \(\rho\) let \(Y_\rho\) be the final input coordinates on \(O\) from the copies \(\rho_b\mathbf x\), \(1\le b\le D\).
Write \(\widetilde Y_\rho\) for the corresponding coordinates of \(\overline{\mathbf y}\) in the transposed system.
Both depend linearly on \(\rho\).
For a bounded stable input action \(F\), the observation \(\rho F\mathbf x_i\) is a bounded linear image of \((Y_\rho)_i\), uniformly in \(\rho\).
Indeed the trace row multiplied by each fixed basis action lies in the final row space because that action admits word expressions with arbitrarily many noise letters.
The same is true for transposed stable output actions on the conjugated left solution.
These are sitewise facts, so the action may differ between classes while the quotient is fixed.

Let \(D_{\rm q}\ge1\) bound the number of quotient coordinates per site on either side.
Choose \(\gamma>0\) with \(D\gamma\le\delta_0/2\).
The [common column restriction (6)](Yin_C_F0691_v1.md#pairing) gives a projection \(Q_1\) of codimension at most \(D\lfloor\gamma d\rfloor\) such that
\[
 \|Y_\rho Q_1\|_{\rm HS}\le 2D
     \min_{\operatorname{codim} R\le\gamma d}\|Y_\rho R\|_{\rm HS}
                      \quad\text{for all }\rho .
\]
Put \(w_*:=L_{a_0}^*P^*w_0\), extended by zeros, and \(\rho_j:=w_*^*\mathcal H_j\).
Write \(t(i)\) for the class of \(i\).
By (5), \(L_{a_0}C_{a_0}=I_m\) and the annihilation of \(\mathcal E w\) by \(T_1^*\),
\[
 w_0^*U_\nu Q_1
    = T_1^*\left(\sum_{j>0}\rho_j F_{\nu,t(i),j}\mathbf x_i
                                                   \right)_{i\in O} Q_1 .
\]
We extend the projected Gaussian adjoints by zero on the excluded directions.
The [Gaussian norm estimate](Yin_C_F0623_v1.md#certificates) gives \(\|S_0\|+\|T_0\|\le C\) outside summable failures.
On this event the right side is bounded in Hilbert–Schmidt norm by \(C\sum_j\|Y_{\rho_j} Q_1\|_{\rm HS}\).
The sum of squared norms on the left over the slots is at least \(c d/4\).
Thus for some \(j_*>0\) a norm-one complex linear functional attaining the norm at \(Y_{\rho_{j_*}}Q_1\), applied to \(d^{-1/2}Y_\rho Q_1\), gives \(\rho v\) with
\[
 |w_*^*\mathcal H_{j_*}v|\ge c_0,\qquad
 \|Y_\rho R\|_{\rm HS}\ge c\sqrt d\,|\rho v|
                 \quad(\operatorname{codim}R\le\gamma d).             \tag{6}
\]

On the other side the action at site \(i\) is \((C_{t(i)}L_{a_0})^{\mathsf T}\).
It gives
\[
 \overline S^*
    \left(\rho(C_{t(i)}L_{a_0})^{\mathsf T}\overline{\mathbf y}_i
                                                   \right)_{i\in O} R
       =(\rho L_{a_0}^{\mathsf T}\overline{P^*})\overline V R ,
\]
using zero extensions on the extra summands and conjugating (5) after projection.
In particular the class-dependent factor next to \(\overline y_i\) is \(C_{t(i)}^{\mathsf T}\), the conjugate of the extraction at that site.
The lower bound for \(V\) with the conjugated restriction and the bounded observation maps give
\[
 \|\widetilde Y_\rho R\|_{\rm HS}\ge c\sqrt d\,|\rho\overline{w_*}|
                    \quad(\operatorname{codim}R\le\gamma d).          \tag{7}
\]
The two witnesses in (6)–(7) are common to all sites and need no norm bounds.

<a id="exterior"></a>
## Projected Gaussian columns on the reserved interval and on the whole complement

Use the [ordinary estimate (4)](Yin_C_F0502_v1.md#ordinary) for \(X_j^0:=W_j-\operatorname{diag}W_j\).
Choose the deterministic order before making the ordinary construction.
One may order the \(r\)-th site of a class of size \(n_t\) by the key \(r/n_t\), breaking ties deterministically.
The first \(b\) sites then contain \(b n_t/n+O(k)\) of each class, since up to any key \(u\) the total count is \(un+O(k)\).
Simultaneous deterministic permutation preserves all array assumptions, conjugating some strict upper entries, and permutes the actual equations and kernel images along with the sites.

At each fixed stage use the first \(\lfloor\sigma n\rfloor\) sites as \(A_{\rm res}\) and \(m_n:=\lfloor\theta n\rfloor\), with \(\theta\) sufficiently small compared with \(\sigma\).
As in [the source schedule](Yin_C_F0632_v1.md#sources), include the first \(\lfloor m_n/8\rfloor\) sites and the large diagonal sites in the initial omissions, so that \(|T|\le 2m_n\) eventually.
Use stages late enough that \((\dim K+\log n)/m_n\rightarrow0\) almost surely by [denominator rank convergence](Yin_C_F0477_v1.md#arrays) and the [tail supremum argument](Yin_C_F0623_v1.md#certificates).
In particular \(\dim E_*\le |T|+2kq\dim K\).
The choice of \(T\) uses only the diagonals and edges touching \(A_{\rm res}\), before the Gaussian draws.
Keep \(1+c_\sigma^{-1}=O(\log n)\) and \((1+c_\sigma^{-1})m_n=o(n)\) for the first exterior constant \(c_\sigma\).

Use \(s=\lfloor m_n/8\rfloor\) in the first test and fresh sources of width \(s=\lfloor\kappa n\rfloor\) in the second.
For the first test use both exterior ranges \(1\le l\le m_n\) and \(m_n<l\le\lfloor\xi_* n\rfloor\).
For the second test use only the latter range.
Here \(\xi_*>0\) is sufficiently small and then \(\kappa>0\) sufficiently small.
In the exterior estimate put \(F:=T\cup J'\), with \(J'\subset O,\ l\le |J'|\le4l\).
Take \(I:=A_{\rm res}\setminus F\) in the first range and \(I:=F^c\) in the second.
Write \(I_t\) for the rows of class \(t\) in \(I\) and \(G:=[S_0\ T_0]\).

We claim that the estimate still holds, up to a fixed factor, with the output
\[
 Z_I:=\sum_j (X_j^0)_{I,[n]}Y_j+
                     \sum_t(\pi_t G)_I H_t                             \tag{8}
\]
for arbitrary \(n\)-row inputs \(Y_j\) and unrestricted \(2s\)-row coefficient matrices \(H_t\) of the same column width.
Specifically, with \(r_l\) the \(l\)-th largest stacked site Hilbert–Schmidt norm of the \(Y_j\) on \(J'\),
\[
 \sum_j\|(Y_j)_{F^c}\|_{\rm HS}^2+\|Z_I\|_{\rm HS}^2
                         \ \ge\ c\,c_l l r_l^2,                       \tag{9}
\]
where \(c_l=c_\sigma\) in the first range and is an absolute positive constant for the given colors in the second.

Put \(b:=\lfloor\sigma n\rfloor\) or \(n\) in the respective ranges.
Each \(I_t\) has at least \(\delta b/2\) rows for large \(n\), since \(|F|\le6m_n\) in the first range and \(|F|\le 2m_n+4\xi_* n\) in the second.
Shrink the fractions so that \(g|F|\le\delta b/8\).
By [the singular value count above three](Yin_C_F0399_v1.md#proof) applied to each zero-diagonal array, the combined dimension of the left singular spaces above three is at most \(\delta b/8\) except with exponentially small failure at each fixed stage.
In \(\mathbb C^{I_t}\), embedded by zero, take the subspace \(\mathcal V_t\) perpendicular to those spaces and to the columns of \(X_j^0\) on \(F\) for every \(j\).
Then \(\dim\mathcal V_t\ge\delta b/4\), and its orthogonal projection \(\Pi_t'\) satisfies
\[
              \Pi_t' X_j^0|_{\mathbb C^F}=0,\qquad
              \|\Pi_t' X_j^0\|\le3 .
\]

Condition on the arrays.
For each fixed choice of the rows under consideration, \(G_{I_t}\) consists of independent circular entries of variance \(1/n\), and in orthonormal coordinates on \(\mathcal V_t\) the same holds for \(\Pi_t' G\).
The [Gaussian net argument](Yin_C_F0623_v1.md#certificates) gives
\[
        \|G_{I_t}\|\le C\sqrt{b/n},\qquad
        s_{\min}(\Pi_t'G)\ge c\sqrt{b/n}
\]
with failure \(C e^{-c' b}\) if \(s/b\) is sufficiently small in terms of \(\delta\).
Indeed test unit vectors in \(\mathbb C^{2s}\) on a fixed sufficiently fine net of logarithmic size \(O_\delta(s)\), using sums of at least \(\delta b/4\) independent exponentials for the projected lower bound and at most \(b\) for the upper bound.
Both constants are independent of \(\sigma,\theta\).
For the first range the log count of the possible \(J'\) is \(O(\theta\log(e/\theta)n)\), absorbed by taking \(\theta\) small relative to \(\sigma\).
For the second it is \(O(\xi_*\log(e/\xi_*)n)\), absorbed by first decreasing \(\xi_*\) and then taking \(\kappa\) small.
There is no union over \(T\) in the Gaussian tests.
Start the stages sufficiently late for summability of these and the ordinary failures.

Now \(\|G_{I_t} H_t\|_{\rm HS}\le C\|\Pi_t'G H_t\|_{\rm HS}\).
Projecting (8) onto \(\mathcal V_t\) removes the other classes and the inputs on \(F\), so
\[
 \|G_{I_t} H_t\|_{\rm HS}
       \le C\left(\|Z_I\|_{\rm HS}+\sum_j\|(Y_j)_{F^c}\|_{\rm HS}\right).
\]
Subtract the \(k\) source terms in (8) and apply the original ordinary estimate to obtain (9).
This proves the claim without changing \(T\).
Conjugation proves the estimate for the transposed system as well.

<a id="visibility"></a>
## Passing from quotient norms to observations at many sites

Let \(R\) have codimension at most \(\gamma d/2\), and let \(f(l)\) be the total squared Hilbert–Schmidt norm of \(Y_\rho R\) on \(O\) after deleting the \(l\) largest site norms.
For \(l_0:=\lfloor\gamma d/(4D_{\rm q})\rfloor\) impose vanishing of the quotient coordinates at the \(l_0\) largest sites.
This costs at most \(D_{\rm q}l_0\) more columns.
By (6) on the further restriction we have \(f(l_0)\ge c d|\rho v|^2\).
Use \(d\ge C_0\log n\), so \(l_0\) is at least a fixed positive multiple of \(d\) eventually.

The [final quotient](Yin_C_F0622_v1.md#reconstruct) has jointly injective noise maps with bounded joint left inverse on regular compacts.
Its equations on \(O\) have right sides in channel copies of
\[
 \mathcal G:=\sum_t\operatorname{ran}(\pi_t G)_O+
                            \sum_j\operatorname{ran}W_{j,O,T} .        \tag{10}
\]
Indeed (3) gives the class projections of the scalar sources and restricting to \(O\) adds the omitted columns.
The fixed quotient maps preserve this form, also on arbitrary column restrictions.
For (9) take \(J'\) to be the \(l\) largest sites and the \(Y_j\) on \(O\) to be the noise images of \(Y_\rho R\), flattening the channels and columns.
Choose their omitted inputs and the \(H_t\) to cancel (10).
The output is then the negative of the drift and diagonal action on the tested sites, bounded in squared norm by \(C f(l)\) since the retained diagonals are bounded.
The squared exterior input norms have the same bound, and \(r_l^2\ge c(f(l-1)-f(l))\) by joint injectivity.
Consequently
\[
 f(l-1)\le \left(1+C(1+c_l^{-1})/l\right) f(l).
\]
For the second width take only \(d>R_* m_n\) with \(R_*>8D_{\rm q}/\gamma\), so \(l_0\ge m_n\).
Iteration from \(l_0\), or monotonicity if \(l_0\) is already larger, gives
\[
 f(\lfloor\xi_* n\rfloor)\ge c d|\rho v|^2
    \exp\{-C_1\log(e n/d)-C_{1,n}\log^+(C_1m_n/d)\},                  \tag{11}
\]
where \(C_{1,n}\le C_1(1+c_\sigma^{-1})\) for the first width and \(C_{1,n}=0\) for the second.
This is the [exterior recurrence (15)](Yin_C_F0623_v1.md#spread) with (8) as its output.

For the converse estimate take any \(J_0\subset O\) of size \(\lfloor n/3\rfloor\).
We show, for any column combination \(u\) and \(b_0>0\), that
\[
 \#\{i\in O:\|(Y_\rho R u)_i\|\ge b_0\}\ge \xi_* n/16
   \quad\Longrightarrow\quad
 \|(\rho\mathbf x R u)_{J_0}\|\ge c b_0\sqrt n .                       \tag{12}
\]
Use the [finite dual maps for the minimal row pair](Yin_C_F0622_v1.md#noise) before successive removal of the noise kernels.
Denote these fixed complex maps by \(D'_j:V'\to H'\) including the drift and \(T':V'\to L'\) for the observation.
Put \(K':=\bigcap_{j>0}\ker D'_j\), let \(P_0'\) project off \(D'_0K'\) and set \(P_1':=I_{H'}\).
Take the finite order there sufficiently large for weights \(2/3,1/3\).
For (12) the two classes in [the rectangular vector estimate (4)](Yin_C_F0700_v1.md#statement) are \(O\setminus J_0,J_0\), regardless of the original site labels.
On these two classes use input spaces \(V'_0:=(K')^\perp,\ V'_1:=V'\), output spaces \(P_a'H'\) and observations \(0,T'\), respectively.
Use drift \(P_a'D'_0|_{V'_a}\) on type \(a\) and noises \(P_a'D'_j|_{V'_b}\) from type \(b\) to type \(a\).
Joint injectivity and the strict weighted inequality follow by [the two-class specialization](Yin_C_F0700_v1.md#scope-check) and the finite dual inequalities just cited.
The weights differ from the actual proportions by \(o(1)\).

Use \(T\) as omitted set and allow channel copies of (10) as free translations, restricted to each of the two output classes and projected by \(P_a'\).
For every candidate omitted set and observation set this is one prescribed space.
It depends only on the unmasked independent Gaussian draws, the deterministic classes, the candidate sets and edges incident to the candidate omissions.
Its dimension is at most \(C(2ks+g|T|)\).
For the vector test at fraction \(\xi_*/16\), this lies within the allowed fraction for both widths by decreasing \(\kappa\) after fixing \(\xi_*\).
Thus the estimate holds simultaneously with exponentially small failure, including when the actual \(T\) used edges on the reserved interval.
There is no selection of the finite maps by the moving changes or by the level.

In detail, evaluate the finite rows on the minimal input from the copies \(\rho_b\mathbf x R u\), \(1\le b\le D\).
At unobserved sites project this evaluation off \(K'\).
The noise images are unchanged, the difference of the drifts is killed by \(P_0'\), and the free terms cancel the first outputs.
The second output has norm at most \(C\|(\rho\mathbf x R u)_{J_0}\|\) by evaluation on the finite observation rows.
At every site the finite input still determines the final quotient by a bounded map.
Indeed its component off \(K'\) is restriction of evaluation to the finite noise row span, which spans the rational noise row space over the coefficient field.
This recovers the first quotient and hence the final one by [the evaluation and quotient maps](Yin_C_F0622_v1.md#reconstruct).
The vector estimate after rescaling gives (12).
For the conjugated left equations use the transposed channel maps, conjugated Gaussian columns and \(\overline W_j\), allowed by the same vector estimate.

Choose
\[
 t_d:=C\log(e n/d)+C'_n\log^+(C m_n/d)+C,\qquad
 \alpha_d:=e^{-t_d/4},
\]
with \(C'_n=C(1+c_\sigma^{-1})\) for the first width and zero for the second.
We obtain
\[
 \#\{i\in O\setminus A_{\rm res}:
            \|\rho\mathbf x_i R\|\ge\alpha_d|\rho v|\}\ge n/4 .       \tag{13}
\]
Indeed failure at a positive threshold gives \(J_0\) consisting of smaller observations.
If at least \(\lfloor\xi_* n\rfloor\) quotient site norms exceed \(C_2\alpha_d|\rho v|\), apply a standard complex Gaussian column \(u\).
At each such site the resulting norm exceeds half that threshold with probability at least \(9/32\), by the second moment bound for the squared norm.
The expected count and its upper bound \(n\) give fixed positive probability of at least \(\xi_* n/16\) successes.
On some such realization the squared observation on \(J_0\) is at most a fixed multiple of \(n\alpha_d^2|\rho v|^2\) by Markov's inequality.
This violates (12) for sufficiently large \(C_2\).
Thus \(f(\lfloor\xi_* n\rfloor)\le n C_2^2\alpha_d^2|\rho v|^2\), contradicting (11) for sufficiently large \(C\).
At zero threshold (13) is immediate.
The same reasoning starting with (7) gives (13) for \(\overline{\mathbf y},\overline{w_*}\).
All bounds hold simultaneously for the rows, restrictions and admissible parameters on the indicated sample events.

<a id="deletion"></a>
## Testing the deleted rows

At a fixed regular level use [simultaneous deletion](Yin_C_F0632_v1.md#rows) with \(\gamma\) in place of its column loss fraction.
Reveal the diagonals, the edges touching \(A_{\rm res}\) and then \(T\), and the independent source draws.
Take a uniform subset \(\Lambda\) of \(\lfloor\gamma d/(8D)\rfloor\) good sites of \(O\setminus A_{\rm res}\) in that argument, independently of the remaining entries.
Only \(o(n)\) sites are lost to the goodness requirement.
Write \(I:=[n]\setminus\Lambda\).

For every sample with the frames and (13), a fixed positive fraction of subsets have a fixed positive fraction of sites \(i\in\Lambda\) with a unit combination \(\mathbf y'=\mathbf y u\) vanishing on \(\Lambda\setminus\{i\}\) and satisfying
\[
             |(\mathbf y'_i)^*\mathcal H_{j_*}v|\ge c_0\alpha_d .
\]
Indeed fix all other positions in a uniform ordering of the subset.
Their vanishing constraints cost at most \(D(|\Lambda|-1)\) columns.
Use the left version of (13) with row \((\mathcal H_{j_*}v)^{\mathsf T}\), and then (6).
Taking expectations of the count gives the two fractions.

For fixed \(\Lambda\), reveal everything except its edges to \(I\cap(O\setminus A_{\rm res})\).
Use the domain of pairs \((\mathbf z,a')\) satisfying the right equations (3) on \(I,I\), with sources restricted to \(I\), without imposing any source projections.
For \(\varepsilon>0\) give this domain the squared norm
\[
 e^{2t_d}\|P a'\|^2+
 \sum_\nu\|P D_\nu T_{0,I}^* X(\mathbf z)\|^2+
                        \varepsilon^2\|\mathbf z\|^2 .                 \tag{14}
\]
Every map in \(X,Y\) is sitewise, so restriction to \(I\) commutes with these maps when their site sets are adjusted.
Define \(Y_i^\flat\) by \(Y_i^\flat(\mathbf y_i^*)=Y(\mathbf y)_i^*\).
For a row \(\rho\) use the functional
\[
 (\mathcal A_i\rho)(\mathbf z,a')
    :=\rho\,\mathcal H_{i,I}\mathbf z-Y_i^\flat(\rho)S_{0,i}a' .
\]
Here \(\mathcal H_{i,I}\) denotes a site block row.
For a successful \(i\) take \(\rho=(\mathbf y'_i)^*\).
Testing the adjoint equations on the zero extension of \(\mathbf z\) and subtracting the restricted right equations gives
\[
 (\mathcal A_i\rho)(\mathbf z,a')
    =\sum_\nu (U_\nu\Sigma^{-1}u)^*P D_\nu T_{0,I}^* X(\mathbf z)
                                     -Y(\mathbf y')^* S_0 a' .
\]
In this identity \(\mathcal E^*\) in the source gives precisely \(\mathcal E\) in the opposite extraction, with the same class projection.
The term involving \(Y_i^\flat\) supplies the sole missing nonzero summand in the last product.
By (5) and Cauchy–Schwarz on the stack, the dual norm is at most \(2e^{-t_d}\).
Consequently for \(\lambda(\rho):=\rho\mathcal H_{j_*}v\) the row passes the strict test
\[
   \exists\rho\qquad \lambda(\rho)=1,\qquad
       \|\mathcal A_i\rho\|_{(14)^*}<3e^{-t_d}/(c_0\alpha_d).           \tag{15}
\]

Initially impose \(\varepsilon\|\mathbf x\|\le1\).
For any \(\lambda(\rho)=1\) and any subspace of the dual of dimension at most \(D\), restrict the right columns to vanish on \(\Lambda\) and to annihilate this subspace when paired with their source coefficients.
The cost is at most \(D|\Lambda|+D\le\gamma d/2\) for large \(n\).
The restricted pairs lie in the domain and have norm at most \(\sqrt3\) for each unit combination by (5).
Thus (13) for \(\rho\mathcal H_{j_*}\) shows that the coefficient of the fresh entry of color \(j_*\) has distance at least \(\alpha_d/\sqrt3\) from the subspace on at least \(n/8\) fresh sites.
Indeed it acts by \(\rho\mathcal H_{j_*}\mathbf z_l\) at site \(l\), which attains modulus at least \(\alpha_d\) on a unit combination there.
The vanishing on \(\Lambda\) ensures those sites remain in \(I\).
This is the revealed coefficient condition for [the restored row estimate](Yin_C_F0623_v1.md#row), with threshold to distance ratio \(O(e^{-t_d/2})\).

For fixed parameters the domain and norm are revealed, since (3) involves the actual fixed pencil and the classwise insertions on the specified sites.
Use the entries of all \(C_t,R_t\) along with \(D_\nu,P,v\) and the finite color choice as parameters.
The [varying domain argument](Yin_C_F0694_v1.md#stack) applies on the ambient variables of (14).
Indeed the constraint matrix \(H_1\) and the positive definite ambient Gram matrix \(G_1\) have size \(O(n)\) and entries of bounded real polynomial degree in a fixed number of parameters.
For a column \(a''\) of coefficients of a complex linear functional its squared dual norm on the constrained domain is
\[
     \lim_{r\rightarrow+\infty}
       (a'')^*\left((G_1+r H_1^*H_1)^{-1}\right)^{\mathsf T}a'' .
\]
Indeed the inverse inside the transpose converges to
\(G_1^{-1/2}\pi_{\ker(H_1G_1^{-1/2})}G_1^{-1/2}\)
by the singular decomposition in coordinates changed by \(G_1^{1/2}\).
For each possible denominator degree in \(r\), take the coefficients of that power in the adjugate and determinant.
The leading denominator coefficient is positive, and the inverse has a finite limit.
Subtract the squared threshold times \(\lambda^*\lambda\) from the resulting Hermitian form in \(\rho\).
A negative value forces \(\lambda(\rho)\ne0\), so after rescaling, (15) is equivalent to negativity of some principal minor.
Clearing the positive denominators uses polynomially many signs of polynomials of degree \(O(n)\), also across changes of rank.

By [the sign count and independent row swaps](Yin_C_F0632_v1.md#uniform), the conditional probability of the required fraction of successes for any parameters meeting the revealed condition is at most \(2n^{C_3}\exp(-c_3|\Lambda|)\).
Here the fresh rows are independent, the parameters in their tests have fixed dimension, and the fixed-parameter success probability can be made smaller than one eighth of the required fraction by increasing \(t_d\).
Neither the kernel projections nor the full-sample visibility event is conditioned on in this estimate.
Average over the subset and let \(\varepsilon\downarrow0\).
Increasing \(C_0\) gives \(b_d(B)\le2e^{t_d}\) simultaneously on both tested ranges and for all allowed parameters, with failure \(O(n^{-12})\) at the given level after summing over \(d\), apart from the simultaneous sample exceptions.

<a id="transfer"></a>
## Returning to the original inverse

Condition on the arrays and the two Gaussian domain projections.
Each loses at most \(2kq\dim K=o(s)\) directions on the eventual dimension event.
In orthonormal coordinates on their retained domains the matrices \(S,T_1\) are independent circular Gaussian matrices with entry variance \(1/n\) on \(E_*^\perp\), since the excluded Gaussian directions determining the projections are independent of these coordinates.
They are repeated across channels.

For the simultaneous [Gaussian transfer (21)–(23)](Yin_C_F0632_v1.md#transfer) use the family
\[
            A:=\operatorname{col}_{\nu}P D_\nu Z P^{-1}.
\]
Conditionally on the arrays this is contained in a bounded-degree polynomial family in a fixed number of real variables.
Indeed \(Z\) uses \(V_M^{-1}N_z^{-1}U_M^{-1}\), with \(N_z^{-1}\) fixed, and the other two factors are sitewise linear in the entries of their class blocks.
Include these blocks, \(P,P^{-1}\) and the \(D_\nu\) as independent parameters.
Apply the transfer first to \(AS\), then condition also on \(S\) and apply it to \((AS)^*\) with \(I_L\otimes T_1\).
The repeated scalar maps allow [the same stretch estimate on the \(m\) and \(Lm\) components](Yin_C_F0691_v1.md#transfer).
Since they intertwine all channel maps, taking the infimum over \(P\) gives
\[
                 b_d(B)\ge c(s/n)b_d(Z),\qquad 1\le d\le c_1s
\]
simultaneously for all changes and lists except with probability \(n^{C_4}e^{-c_4s}\).

Absorb the transfer loss \(\log(n/s)\) into \(C\log(e n/d)\).
For the first width extend from \(\lfloor c_1s\rfloor\) through \(R_*m_n\) by monotonicity, taking the constant inside \(\log^+(C m_n/d)\) greater than \(2R_*\).
For the second width use the bound above \(R_*m_n\) through \(\lfloor c_1s\rfloor\), then monotonicity through \(n\).
This yields (2) for the initial exclusion.
For any further compression the same site isometries on the channels intertwine the similarities and slots.
Each singular value for fixed \(P\) can only decrease.

The simultaneous sample exclusions are eventually absent almost surely.
At each size only finitely many levels are singular for \(N_z\), by the Schur complement with the completed denominator.
For the remaining failures use [the area argument](Yin_C_F0632_v1.md#large) on each regular compact, summing over the finitely many sheets.
The parameter tests are measurable by real quantifiers at each finite size, including the infimum test and membership in the evaluated fixed channel spaces.
The pointwise failure bounds above give summable probabilities of exceptional area exceeding \(n^{-2}\), since \(s/\log n\rightarrow\infty\) for both widths.
Countable exhaustion yields the result, and it descends to the original arrays because (2) uses no auxiliary Gaussian draws.

## Current assessment

[Selected decision](#decision-class-stack-reviewed)

## Assessment history

### Decision class-stack-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:41 |
| status | open |
| reason | The class projections in the simultaneous sources require both a common pairing and a Gaussian estimate on each part of the reserved rows. The proof and both parameter tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Classwise changes](#statement) | The simultaneous estimate on the stack of a fixed number of compressed inverse images with different changes on the classes. |
| argument | [Proof](#argument) | Whole proof for both Gaussian widths, all levels and the stated common compressions. |
| support | [One witness pair](#pairing) | Same left output witness on every class through the cross products. |
| support | [Projected Gaussian columns](#exterior) | Lower stretches in every fixed class after omissions in both ranges. |
| support | [Visibility](#visibility) | Common row visibility in the larger fixed system. |
| support | [Conditional row test](#deletion) | Independent rows and polynomial signs over the class-dependent maps. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different changes in the singular evaluation problem. |
| dependency | [array, realization and completion hypotheses](Yin_C_F0628_v1.md#statement) | Affine realization, completion and input conditions. |
| dependency | [three groups in upper triangular order](Yin_C_F0628_v1.md#actions) | Upper triangular physical equations and normalization. |
| dependency | [the fixed coordinates](Yin_C_F0694_v1.md#selectors) | Fixed active coordinates. |
| dependency | [individual algebras](Yin_C_F0694_v1.md#fixed) | Individual algebras and corner support. |
| dependency | [insertion and extraction maps](Yin_C_F0694_v1.md#sources) | Moving source and extraction convention. |
| dependency | [the stable power calculation](Yin_C_F0691_v1.md#corner) | Both fixed algebra inclusions and lifting of the corner. |
| dependency | [the source schedule](Yin_C_F0632_v1.md#sources) | Schedules for the two tests and the kernel images. |
| dependency | [varying domain argument](Yin_C_F0694_v1.md#stack) | Changing domain with boundedly many parameters, also for the single change. |
| dependency | [coupled rank comparison](Yin_C_F0690_v1.md#statement) | Placement of the matrices and target logarithmic estimate. |
| dependency | [the middle solution formula](Yin_C_F0628_v1.md#middle) | Projected solution, both kernel constraints and filling. |
| dependency | [rectangular balancing](Yin_C_F0691_v1.md#balance) | Rectangular balance and the weighted frame estimates. |
| dependency | [pure selector argument](Yin_C_F0632_v1.md#observations) | Extended pure selectors. |
| dependency | [trace row on \(D\) copies and successive quotients](Yin_C_F0623_v1.md#active) | Final quotient action of long products. |
| dependency | [common column restriction (6)](Yin_C_F0691_v1.md#pairing) | Choice of a common column restriction and the noise pairing. |
| dependency | [Gaussian net argument](Yin_C_F0623_v1.md#certificates) | Norm and stretch estimates and deterministic schedules. |
| dependency | [ordinary estimate (4)](Yin_C_F0502_v1.md#ordinary) | Two exterior ranges and the initial deletion. |
| dependency | [denominator rank convergence](Yin_C_F0477_v1.md#arrays) | Deterministic sublinear bound on the kernel dimensions. |
| dependency | [the singular value count above three](Yin_C_F0399_v1.md#proof) | High singular count on the letters. |
| dependency | [the evaluation and quotient maps](Yin_C_F0622_v1.md#reconstruct) | Recovered input coordinates at the finite system. |
| dependency | [exterior recurrence (15)](Yin_C_F0623_v1.md#spread) | Propagation of squared tails after deleting large observations. |
| dependency | [finite dual maps for the minimal row pair](Yin_C_F0622_v1.md#noise) | Finite tests and projections at the original observation. |
| dependency | [the rectangular vector estimate (4)](Yin_C_F0700_v1.md#statement) | Uniform vector estimate and prescribed translations. |
| dependency | [the two-class specialization](Yin_C_F0700_v1.md#scope-check) | Two-type application with extra projected columns. |
| dependency | [simultaneous deletion](Yin_C_F0632_v1.md#rows) | Common principal restriction and random subset. |
| dependency | [the restored row estimate](Yin_C_F0623_v1.md#row) | Linear concentration of the dual tests. |
| dependency | [the sign count and independent row swaps](Yin_C_F0632_v1.md#uniform) | Symmetrization and fixed parameter sign counting. |
| dependency | [Gaussian transfer (21)–(23)](Yin_C_F0632_v1.md#transfer) | Simultaneous transfer through repeated Gaussian matrices. |
| dependency | [the same stretch estimate on the \(m\) and \(Lm\) components](Yin_C_F0691_v1.md#transfer) | Both repetition counts and uniform filters. |
| dependency | [the area argument](Yin_C_F0632_v1.md#large) | Larger indices and summable area estimates. |

### Decision class-stack-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:50 |
| status | proved |
| reason | The independent review verifies the fixed partition, joint estimate on the two Gaussian restrictions, variable subspace counts and uniformity for all permitted lists, changes and further compressions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Classwise changes](#statement) | The simultaneous estimate on the stack of a fixed number of compressed inverse images with different changes on the classes. |
| argument | [Proof](#argument) | Whole proof for both Gaussian widths, all levels and the stated common compressions. |
| support | [One witness pair](#pairing) | Same left output witness on every class through the cross products. |
| support | [Projected Gaussian columns](#exterior) | Lower stretches in every fixed class after omissions in both ranges. |
| support | [Visibility](#visibility) | Common row visibility in the larger fixed system. |
| support | [Conditional row test](#deletion) | Independent rows and polynomial signs over the class-dependent maps. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different changes in the singular evaluation problem. |
| dependency | [array, realization and completion hypotheses](Yin_C_F0628_v1.md#statement) | Affine realization, completion and input conditions. |
| dependency | [three groups in upper triangular order](Yin_C_F0628_v1.md#actions) | Upper triangular physical equations and normalization. |
| dependency | [the fixed coordinates](Yin_C_F0694_v1.md#selectors) | Fixed active coordinates. |
| dependency | [individual algebras](Yin_C_F0694_v1.md#fixed) | Individual algebras and corner support. |
| dependency | [insertion and extraction maps](Yin_C_F0694_v1.md#sources) | Moving source and extraction convention. |
| dependency | [the stable power calculation](Yin_C_F0691_v1.md#corner) | Both fixed algebra inclusions and lifting of the corner. |
| dependency | [the source schedule](Yin_C_F0632_v1.md#sources) | Schedules for the two tests and the kernel images. |
| dependency | [varying domain argument](Yin_C_F0694_v1.md#stack) | Changing domain with boundedly many parameters, also for the single change. |
| dependency | [coupled rank comparison](Yin_C_F0690_v1.md#statement) | Placement of the matrices and target logarithmic estimate. |
| dependency | [the middle solution formula](Yin_C_F0628_v1.md#middle) | Projected solution, both kernel constraints and filling. |
| dependency | [rectangular balancing](Yin_C_F0691_v1.md#balance) | Rectangular balance and the weighted frame estimates. |
| dependency | [pure selector argument](Yin_C_F0632_v1.md#observations) | Extended pure selectors. |
| dependency | [trace row on \(D\) copies and successive quotients](Yin_C_F0623_v1.md#active) | Final quotient action of long products. |
| dependency | [common column restriction (6)](Yin_C_F0691_v1.md#pairing) | Choice of a common column restriction and the noise pairing. |
| dependency | [Gaussian net argument](Yin_C_F0623_v1.md#certificates) | Norm and stretch estimates and deterministic schedules. |
| dependency | [ordinary estimate (4)](Yin_C_F0502_v1.md#ordinary) | Two exterior ranges and the initial deletion. |
| dependency | [denominator rank convergence](Yin_C_F0477_v1.md#arrays) | Deterministic sublinear bound on the kernel dimensions. |
| dependency | [the singular value count above three](Yin_C_F0399_v1.md#proof) | High singular count on the letters. |
| dependency | [the evaluation and quotient maps](Yin_C_F0622_v1.md#reconstruct) | Recovered input coordinates at the finite system. |
| dependency | [exterior recurrence (15)](Yin_C_F0623_v1.md#spread) | Propagation of squared tails after deleting large observations. |
| dependency | [finite dual maps for the minimal row pair](Yin_C_F0622_v1.md#noise) | Finite tests and projections at the original observation. |
| dependency | [the rectangular vector estimate (4)](Yin_C_F0700_v1.md#statement) | Uniform vector estimate and prescribed translations. |
| dependency | [the two-class specialization](Yin_C_F0700_v1.md#scope-check) | Two-type application with extra projected columns. |
| dependency | [simultaneous deletion](Yin_C_F0632_v1.md#rows) | Common principal restriction and random subset. |
| dependency | [the restored row estimate](Yin_C_F0623_v1.md#row) | Linear concentration of the dual tests. |
| dependency | [the sign count and independent row swaps](Yin_C_F0632_v1.md#uniform) | Symmetrization and fixed parameter sign counting. |
| dependency | [Gaussian transfer (21)–(23)](Yin_C_F0632_v1.md#transfer) | Simultaneous transfer through repeated Gaussian matrices. |
| dependency | [the same stretch estimate on the \(m\) and \(Lm\) components](Yin_C_F0691_v1.md#transfer) | Both repetition counts and uniform filters. |
| dependency | [the area argument](Yin_C_F0632_v1.md#large) | Larger indices and summable area estimates. |
| review | [Independent review](../audits/reviews/Yin_R_F0709_v1.md#finding) | Independent review of the simultaneous stack estimate for changes of channels on finitely many site classes. |
