---
author: Yin
---

# Three affine identities and an observable inverse Gram

## Statement

Keep the complete affine pencil and anchor input of [C_A0358](Yin_C_A0358_v1.md#statement), including fixed numerical multiplier pairs for all three traceless identities.
For the common heat order, positive weights, full coefficient window, combined map and open-coefficient map defined in the argument, its finite Gram \(G_{n,\omega}\) is positive definite and
\[
 \|\mathcal T_{n,\omega}(Z_n)\|_2^2\le D_\omega/(2n+1),\qquad
 p_n\le D_\omega\Gamma_{n,\omega}/(2n+1),\qquad
 \Gamma_{n,\omega}=\lambda_{\max}(\mathcal L_nG_{n,\omega}^{-1}\mathcal L_n^*).
\]
The constant \(\Gamma_{n,\omega}\) is optimal on that full finite coefficient space.
The exact combined Gram is right multiplication by (4) below; at equal weights it retains the off-diagonal entries \(-c_n,-c_n^*\) in (5).
For weights and a finite coefficient list fixed before the limit, \(p_\infty>0\) implies \(\liminf\Gamma_{n,\omega}/(2n+1)\ge p_\infty/D_\omega>0\).
A complete system has a common open label supplying such a coefficient.
The retained canonical-trace torsion-free projection example in the argument satisfies the three limiting compressed equations and the two analytic rank conditions with \(q_1+q_2\) bounded below, but its combined limiting Gram has a kernel and a nonzero open coefficient.
It has no required finite group-ring realization and is not an A0001 counterexample.
No sublinear growth bound or exclusion of a complete system is asserted.

## Argument

### Inputs and comparison with retained work

Use the pencils \(A\in M_{m,a}(\mathbb CG)\), \(B\in M_{b,r}(\mathbb CG)\) of [C_A0358](../claims/Yin_C_A0358_v1.md#statement).
Let \(E\in M_{m,2}(\mathbb C)\), \(F\in M_{r,2}(\mathbb C)\) be the two adapted coordinate inclusions, and put
\[
 H_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
 H_{21}=H_{12}^*,\qquad H_0=\operatorname{diag}(1,-1).
\]
Write \(E_i,F_i\) for their respective coordinate columns.
Choose fixed numerical multipliers satisfying the formal identities
\[
 EH_\ell F^*=A(X)U_\ell+V_\ell B(X),
 \qquad \ell\in\{12,21,0\}.                                  \tag{1}
\]
They are identities in the formal affine variables, not only identities after evaluation.
Both original regular rank increments remain part of the complete-system input.

Choose one fixed \(L>\max(\|AA^*\|,\|B^*B\|)\), large enough for the coefficient scale used in [C_A0369 v1](../claims/Yin_C_A0369_v1.md#a-finite-upper-bound-from-the-two-opposing-rows).
Set
\[
 P_n=(I-AA^*/L)^n,\qquad Q_n=(I-B^*B/L)^n,\qquad
 Z_n=E^*P_{2n}E,\qquad Y_n=F^*Q_n.
\]
Write \(Z_n=\left(\begin{smallmatrix}d_1&u_n\\u_n^*&d_2\end{smallmatrix}\right)\).
The earlier common-window test retains the two diagonal coefficient vectors separately.
The third identity in (1) instead couples those vectors with the two off-diagonal entries before norms are taken.
The [finite-heat result](../claims/Yin_C_A0369_v2.md#statement) explains why exact equality in the final finite scalar inequality is unavailable and why a positive right Gram alone is insufficient.

### Applying all three identities before discarding the off-diagonal entries

For each \(\ell\), multiply (1) first by \(P_n,Q_n\), then by \(E^*P_n\) on the left.
The result is
\[
 Z_nH_\ell Y_n
  =E^*P_n\big(P_nAU_\ell Q_n+P_nV_\ell BQ_n\big).
\]
Functional calculus gives
\[
 \|P_nA\|,\ \|BQ_n\|\le\sqrt{\frac{L}{2n+1}}.
\]
For example, the square of the first norm is at most
\(\sup_{0\le t\le L}t(1-t/L)^{2n}\le L/(2n+1)\).
Because \(P_n,Q_n,E^*P_n\) are contractions,
\[
 \|Z_nH_\ell Y_n\|_2\le
 \delta_{\ell,n}:=\sqrt{\frac{L}{2n+1}}\,
   (\|U_\ell\|_{\mathrm{HS}}+\|V_\ell\|_{\mathrm{HS}}).          \tag{2}
\]
All matrix \(L^2\) norms use the unnormalized coordinate trace and the normalized group trace.

For positive real weights \(\omega_{12},\omega_{21},\omega_0\), define
\[
 {\cal T}_{n,\omega}(Z)
   =\big(\sqrt{\omega_\ell}\,ZH_\ell Y_n\big)_{\ell=12,21,0},
 \qquad
 D_\omega=L\sum_\ell\omega_\ell
     (\|U_\ell\|_{\mathrm{HS}}+\|V_\ell\|_{\mathrm{HS}})^2.
\]
Then the actual left block satisfies
\[
             \|{\cal T}_{n,\omega}(Z_n)\|_2^2
                         \le\frac{D_\omega}{2n+1}.           \tag{3}
\]
No independent choice of a left or right witness has been made.

### The cross term supplied by the diagonal identity

Put
\[
 K_n=Y_nY_n^*
   =F^*Q_{2n}F
   =\begin{pmatrix}q_1&c_n\\c_n^*&q_2\end{pmatrix}.
\]
Cyclicity of the matrix trace gives, for every \(Z\),
\[
 \|{\cal T}_{n,\omega}(Z)\|_2^2
   =(\operatorname{Tr}_2\otimes\tau)(Z^*Z\,S_{n,\omega}),
\]
where
\[
 S_{n,\omega}=\sum_\ell\omega_\ell H_\ell K_nH_\ell^*
  =\begin{pmatrix}
    \omega_{12}q_2+\omega_0q_1&-\omega_0c_n\\
    -\omega_0c_n^*&\omega_{21}q_1+\omega_0q_2
   \end{pmatrix}.                                           \tag{4}
\]
Thus the diagonal identity supplies the negative off-diagonal entries, not merely another positive copy of the scalar \(q_1+q_2\).
For equal weights,
\[
       S_n=\begin{pmatrix}q_1+q_2&-c_n\\-c_n^*&q_1+q_2\end{pmatrix}.
                                                               \tag{5}
\]
The right multiplication by \(S_{n,\omega}\) is the Gram operator of the combined map.

At finite \(n\), let \(\rho_n=(1-\|B^*B\|/L)^{2n}>0\).
Since \(K_n\ge\rho_n I_2\),
\[
 S_{n,\omega}\ge
 \rho_n\operatorname{diag}(\omega_{12}+\omega_0,\omega_{21}+\omega_0).
                                                               \tag{6}
\]
This proves finite invertibility, but its exponential lower bound does not give the needed large-\(n\) estimate.

### An optimal finite test for specified open coefficients

Take one finite \(W_n\subset G\) containing the complete Fourier supports of all four entries of \(Z_n\).
This only enlarges the earlier common diagonal window.
Let \({\cal V}_{W_n}\) be the finite-dimensional complex Hilbert space of two-by-two group polynomials supported in \(W_n\), with its coefficient norm.
Restrict \({\cal T}_{n,\omega}\) to this space and use every product endpoint and every output coordinate for its finite coefficient matrix \(T_{n,\omega}\).
It is injective by (6).
Its Gram matrix \(G_{n,\omega}=T_{n,\omega}^*T_{n,\omega}\) is the compression of right multiplication by \(S_{n,\omega}\).

Let \(h\) and a finite orthonormal central group-coefficient list \(f_1,\ldots,f_k\) be chosen as in [C_A0369](../claims/Yin_C_A0369_v1.md#several-open-coefficients-against-the-same-negative-sum).
For a finite numerical implementation one can use central group elements or normalized finite conjugacy sums.
Define the coefficient map
\[
 {\cal L}_n(Z)=\big(\tau(f_j^*Z_{12}h^{-1})\big)_{j=1}^k.
\]
It is a finite linear functional on the selected coefficient space.
Put
\[
 \Gamma_{n,\omega}
   =\lambda_{\max}\big({\cal L}_nG_{n,\omega}^{-1}{\cal L}_n^*\big).
\]
Then
\[
 \boxed{\quad
 p_n:=\|{\cal L}_n(Z_n)\|^2
      \le \frac{D_\omega\,\Gamma_{n,\omega}}{2n+1}.
 \quad}                                                     \tag{7}
\]
Indeed \(Z=T_{n,\omega}^\dagger T_{n,\omega}Z\), and
\[
 T_{n,\omega}^\dagger
       (T_{n,\omega}^\dagger)^*=G_{n,\omega}^{-1}.
\]
The squared operator norm of \({\cal L}_nT_{n,\omega}^\dagger\) is therefore \(\Gamma_{n,\omega}\).
Applying this to (3) proves (7).

The constant \(\Gamma_{n,\omega}\) is the optimal one for the implication
\(\|{\cal L}_n(Z)\|^2\le\Gamma_{n,\omega}\|T_{n,\omega}Z\|^2\) on the full selected coefficient space.
For a unit output vector \(v\), the least-norm solution of
\(T_{n,\omega}^*z={\cal L}_n^*v\) has squared norm
\(\langle v,{\cal L}_nG_{n,\omega}^{-1}{\cal L}_n^*v\rangle\).
Maximizing gives the displayed constant.
Hermitian symmetry and positivity of the actual \(Z_n\) are not used in that optimization, so they could only strengthen a more restricted test.

This is a test of specified coefficients rather than of the smallest singular value on every direction.
It preserves the finite original-group multiplication table, all three multiplier pairs and the common order.
For data already known to satisfy (1), (7) is necessary and cannot contradict their actual finite coefficients by itself.
Its new unresolved use is a growth estimate as the full-support windows increase.

### What a complete system would force

Fix the pencils, multipliers, positive weights, \(h\), and coefficient list before letting \(n\) tend to infinity.
The \(L^2\) convergence \(P_{2n}\to P\) gives
\[
 p_n\longrightarrow
 p_\infty=\sum_j|\tau(f_j^*E_1^*PE_2h^{-1})|^2.
\]
If \(p_\infty>0\), (7) forces
\[
 \liminf_{n\to\infty}\frac{\Gamma_{n,\omega}}{2n+1}
                       \ge\frac{p_\infty}{D_\omega}>0.       \tag{8}
\]
Here \(D_\omega>0\), since a nonzero constant anchor identity cannot have both multipliers zero.

For a complete system, [C_A0359](../claims/Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) supplies a common open label \(h\) where the left and right limiting off-diagonal coefficients are both nonzero.
Using \(f_1=1\) then gives \(p_\infty>0\).
Thus sublinear growth \(\Gamma_{n,\omega}=o(n)\), even along one unbounded subsequence for such a label, would exclude that system.
The condition is not established here.
No assertion is made that one fixed window, a fixed finite collection of moments, or the right rank increment yields it.

### Why the scalar joint Gram loses a decisive null direction

Reuse the actual torsion-free, canonical-trace projection example of [C_A0367](../claims/Yin_C_A0367_v1.md#exact-compression-at-the-same-endpoints), with its choice \(v=1\).
Write \(p=\mathbf1_{\{\operatorname{Im}z>0\}}(t)\), \(q=1-p\), \(cpc^{-1}=q\), and \(s=1/3\).
Put \(v_0=pc\), so
\[
 v_0v_0^*=p,\qquad v_0^*v_0=q.
\]
The two anchor blocks of the identical bounded projections are
\[
 Z_\infty=K_\infty
     =s\begin{pmatrix}p&v_0\\v_0^*&q\end{pmatrix}.
\]
All three compressed traceless identities hold in that retained example.
Here \(q_1+q_2=sI\), so the two concatenated or stacked anchor maps both have rank one; the scalar joint Gram even has a strict spectral gap.
Nevertheless (5) gives
\[
 S_\infty=s\begin{pmatrix}I&-v_0\\-v_0^*&I\end{pmatrix},
 \qquad Z_\infty S_\infty=0.                                \tag{9}
\]
Direct multiplication proves (9), using \(pv_0=v_0=v_0q\), \(qv_0^*=v_0^*=v_0^*p\), and the two partial-isometry identities.
Also \(\tau((Z_\infty)_{12}c^{-1})=s/2\ne0\).

This is an actual canonical-trace example on a torsion-free group, not only an abstract matrix model.
Its limitation is essential: the retained proof shows that these projections cannot be finite group-ring kernel projections with the indicated anchors.
Its finite affine approximations retain the diagonal identity and both rank increments, but not the two exact off-diagonal formal identities.
Thus (9) rules out excluding the configuration using only bounded projection positivity, all three compressed equalities and the two analytic ranks.
It does not refute an estimate that uses the finite affine realization and its fixed multipliers before passing to the limit.
The example and its non-realizability are reused results, not a new group counterexample.

### First unsupported step and next use

The direct application of the third formal identity produces the off-diagonal term \(c_n\) in (4), and (7) retains its effect on the particular open coefficients.
Discarding it and seeking coercivity of \(q_1+q_2\) cannot address the surviving null direction (9), even when that scalar already has a gap.
Passing to the limiting projection identities alone also loses the finite-realization restriction that excludes the retained example.

The first unsupported step is a sublinear observable inverse-Gram estimate, or a stronger estimate restricted to the actual Hermitian positive blocks \(Z_n\), derived from group-ring realization and the common finite multiplier equations.
The weights may be optimized at each fixed \(n\), but (8) was stated only for weights fixed before the limit.
Any parameter-dependent optimization must retain the product \(D_{\omega(n)}\Gamma_{n,\omega(n)}\), rather than claim a gain from either factor separately.
No such bound or new structural group restriction is asserted here.


## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:02 |
| status | open |
| reason | This fixed candidate and its precise limitations await separate whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact claims and their stated scope boundaries. |
| argument | [Argument](#argument) | The complete candidate derivations and examples. |

### Decision reviewed-observable-gram

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:12 |
| status | proved |
| reason | Independent review verifies the complete finite coefficient certificate, its optimal constant, the fixed-parameter limiting implication and the precise analytic-model limitation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire precise statement and its explicit limits. |
| argument | [Argument](#argument) | All derivations and examples in this fixed version. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0254_v1.md#three-identities-and-the-observable-inverse-gram) | Exact statement, entire argument and necessary dependency interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-observable-gram)
