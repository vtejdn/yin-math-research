---
author: Yin
---

# Principal singular-value trims for the sign Wigner commutator cubic

This version of the [principal-trim problem](Yin_C_F0367_v1.md#statement) treats the commutator cubic in [F0012](../tasks/Yin_T_F0012_v3.md#contract).
The earlier assessment for unequal-length words keeps its original scope.

<a id="statement"></a>
## Two principal trims and the adjacent loss

Let \(X_N,Y_N\) be independent real symmetric Wigner matrices with independent fair strict upper signs divided by \(\sqrt N\) and zero diagonals.
Across different \(N\) allow any coupling.
Choose a deterministic principal set of size \(n=n(N)=N-o(N)\), retaining the original normalization, and denote the two restricted inputs by \(X,Y\).
Set \(P=(XY-YX)X,\ p=(s_1s_2-s_2s_1)s_1\) for two free standard semicirculars, and \(u(w)=\tau\log|p-w|\).
Let \(s_1(w)\le\cdots\le s_n(w)\) be the singular values of \(P-wI\) and set
\[
 h_n=\lceil\log(n+3)\log\log(n+3)\rceil,\qquad
 b_j(w)=N^{-1}\sum_{a=j+1}^{n}\log s_a(w).
\]
For \(j=h_n\) and \(2h_n\), \(b_j\to u\) almost surely in local planar \(L^1\).
For each deterministic \(w_N\to w\) with \({\rm Re}\,w\ne0\), \(b_j(w_N)\to u(w)\) almost surely.
Also \((h_n/N)\log^-s_{2h_n+1}\to0\) in local planar \(L^1\) almost surely.
This version leaves the ordinary determinant and the full empirical Brown limit open.

Use the [four-channel linearization](../ledger/Yin_L_F0070_v4.md#cyclic) with \(A=E_{12}+E_{34}+E_{41},\ B=-E_{13}+E_{24}\), and \(T=A\otimes X+B\otimes Y\).
Its characteristic determinant is \(z^n\det(z^3I-P)\).
If \(a,b\) are the two independent normalized fresh columns, the physical borders are \(F=A\otimes a+B\otimes b\) and \(G=A\otimes a^{\mathsf T}+B\otimes b^{\mathsf T}\), up to signs from \(zI-T\).
In particular projected incoming columns \(1,2,3\) at a vector \(u\) give \((u_4^*a,u_1^*a,-u_1^*b)\).
Projected outgoing rows \(2,3,4\) at \(v\) give \((b^{\mathsf T}v_4,a^{\mathsf T}v_4,a^{\mathsf T}v_1)\).

<a id="argument"></a>
## Three directions on each side of the commutator cubic

Take real symmetric old blocks \(X,Y\), put \(C=XY-YX\), and let \(L=zI-T(X,Y)\) be the four-channel pencil in the statement.
Fix a compact set of nodes with \({\rm Re}(z^3)\ne0\), and put \(K=\max(2,\|X\|,\|Y\|)\).
All constants in this section may depend on that compact set.
For a unit right vector \(v\) with \(\|Lv\|\le\eta\), set \(h=v_1,\ k=zv_4,\ D=C,\ t=z^3\).
For a unit left vector \(u\) with \(\|L^*u\|\le\eta\), set \(h=u_4,\ k=\bar z u_1,\ D=-C,\ t=\bar z^3\).
In both cases
\[
 \|k-Xh\|\le\eta,\qquad \|Dk-th\|\le cK\eta,\qquad
 1\le \|h\|+cK\|k\|+c\eta.                                      \tag{5}
\]
Indeed, writing \(e=Lv\) on the right, one has \(zv_2=Yv_4+e_2,\ zv_3=Xv_4+e_3\) and \(Cv_4=z^2v_1-ze_1-Xe_2+Ye_3\).
On the left, with \(e=L^*u\), the corresponding equations are \(\bar z u_2=Xu_1+e_2,\ \bar z u_3=-Yu_1+e_3\) and \(-Cu_1=\bar z^2u_4-\bar z e_4-Ye_2-Xe_3\).
Since \(\|D\|\le2K^2\) and \(|t|\) is bounded away from zero, (5) gives \(\min(\|h\|,\|k\|)\ge c_0K^{-2}\) whenever \(K\eta\) is sufficiently small.

Self-adjointness of \(X\) gives \(|{\rm Im}\langle h,k\rangle|\le c\eta\), and skew-adjointness of \(D\) gives \(|{\rm Re}\langle k,th\rangle|\le cK\eta\).
As \(|{\rm Re}\,t|\) is bounded below, \(|\langle h,k\rangle|\le cK\eta\).
On a whole left or right singular space of values at most \(\eta\), let \(H,J\) extract \(h,k\) from its frame.
The numerical radius bound just proved, followed by complex polarization, gives \(\|H^*J\|\le 2cK\eta\).
Both diagonal Gram matrices dominate \(c_0^2K^{-4}I\) by (5), so for \(\eta\le c_1K^{-5}\)
\[
                 [H,J]^*[H,J]\succeq c_2K^{-4}I .               \tag{6}
\]
This estimate is uniform over dimensions and does not compare the left singular space with the right one.

Keep incoming columns \(1,2,3\) and outgoing rows \(2,3,4\) of the actual border.
For any unit direction \((\alpha,\beta,\gamma)\) in the former three channels, the two raw coefficient vectors at \(u\) are \((\alpha u_4+\beta u_1,-\gamma u_1)\), up to a common conjugation convention on the coefficients.
For the latter three rows they are \((\beta v_4+\gamma v_1,\alpha v_4)\).
Equation (6) gives a joint norm lower bound \(cK^{-2}\) in each case for every unit vector in the relevant low singular space.
The same signs may be used on both sides because the [paired-volume bound](../claims/Yin_C_F0366_v1.md#statement) only requires the separate projected volumes on its two sides.

Use the sign input laws in the statement.
The deterministic guard \(K\le2\sqrt N+2\) holds for every principal restriction, so the preceding estimates apply at \(\eta=N^{-10}\) for all sufficiently large \(N\).
Write \(p_r\) for the product of the \(r\) largest singular values and \(d=4l-r\) on the old \(l\) sites.
When \(d\ge24\) and fewer than \(d/2\) old singular values are at most \(\eta\), compression already gives \(p_{r+6}(L')\ge\eta^6p_r(L)\) on extending by a site.
Otherwise the tails after the first \(r+3\) left and \(r\) right singular vectors both contain at least \(\lfloor d/4\rfloor\) low directions.
For each fixed auxiliary direction the preceding lower bound on that subspace gives the raw coefficient map at least \(\lfloor d/4\rfloor\) singular values of size \(cK^{-2}\) by min--max.
The [independent-coordinate projection estimate](../claims/Yin_C_F0186_v41.md#flattening) then bounds the projected normalized column norm below by \(c'K^{-2}\sqrt{d/N}\) outside conditional probability \(c'e^{-c''d}\).
It applies to the actual old-measurable complex map on the two stacked independent sign columns using its realification as in the cited estimate.
The raw sign norm is deterministic, so polynomial meshes in the two fixed three-dimensional unit spheres yield both projected volume bounds with conditional failure at most \(N^{O(1)}e^{-c''d}\).
Applying the paired-volume bound to the selected square border and using compression into the full new pencil gives
\[
                        p_{r+6}(L')\ge N^{-c_3}p_r(L).
                                                                    \tag{7}
\]
Each physical site adds four coordinates, so the deficit decreases by two.
This step does not use a least common denominator.

For a prescribed principal block of size \(n=N-o(N)\), take \(h_n=\lceil\log(n+3)\log\log(n+3)\rceil,\ j=h_n\) or \(2h_n\), and \(m=\lfloor n/\log^3(n+3)\rfloor\).
Start (7) at \(l=n-m\) with deficit \(2m+j\).
The union of conditional failures is summable since every \(d\ge h_n\), and the accumulated log cost is \(O(m\log N)=o(N)\).
For a prescribed converging sequence of \(z\) in the indicated compact set, the [initial clipped logarithm and count argument](Yin_C_F0367_v1.md#trim) applies to \(zI-T(sx,sy)\) with canonical \(l\)-dimensional inputs and deterministic scale \(s=\sqrt{l/N}\to1\).
Its pivot has diagonal \(z\) and scalar Schur complement \(z^{-2}(z^3-s^3[X,Y]X)\), a nonzero free polynomial for \(1/2\le s\le2\).
The compact-family count at a small inverse-polynomial cutoff and row-rank concentration therefore leave \(o(l/\log^3 N)\) values below that cutoff outside summable failures, fewer than the initial deficit.
Removing the other \(O(m)\) values costs at most \(O(m)\) times the positive log of the norm in the lower bound, and the clipped logarithm supplies the matching final upper bound as in the cited argument.
Eliminating channels two through four reduces \(L\) by polynomially bounded triangular factors of determinant one to the scalar block \(z^{-2}(z^3-P)\) and three blocks \(zI\).
Here \(P=[X,Y]X\) on the retained physical sites.
Omitting \(j\) singular factors changes the comparison with the full determinant scaling by \(O(j\log N)\), by the [omitted-factor argument](../claims/Yin_C_F0186_v41.md#assembly).
The normalized full scaling term is \((n/N)\log|z|\) on both the finite and free sides, with \(n/N\to1\).
Thus the two scalar retained logarithms converge almost surely to the free potential at each prescribed \(w=z^3\) with \({\rm Re}\,w\ne0\), also for deterministic \(w_N\to w\) by a local choice of cube root.
The deterministic compact-node estimates above exclude the imaginary \(w\)-axis, a planar null set.
For scalar disk integrals, Fubini gives planar almost-everywhere convergence in each coupling.
The negative part of the normalized ordinary scalar log determinant has uniformly bounded disk \(L^2\) norm by Jensen applied to the individual eigenvalue logs.
In the sign model the input norms, including all principal restrictions, are eventually bounded almost surely in each coupling.
Indeed, for each fixed real unit vector \(v\), the sign sum \(v^{\mathsf T}X_Nv\) has weights \(2v_iv_j/\sqrt N\) of total squared weight at most \(2/N\).
The exponential sign bound and a \(1/4\)-net of at most \(9^N\) real unit vectors bound the probability of norm exceeding a sufficiently large constant by \(Ce^{-cN}\); the same argument applies to \(Y_N\).
Thus the normalized sum of positive log singular values is bounded uniformly on each disk.
These bounds give uniform integrability of the retained logarithms, hence local planar \(L^1\) convergence and the adjacent loss estimate \((h_n/N)\log^-s_{2h_n+1}\to0\) in local planar \(L^1\), by subtracting the two trims.
The bottom \(h_n\) values still enter the ordinary determinant.

## Current assessment
[Selected decision](#decision-commutator-trims-reviewed)

## Assessment history

### Decision commutator-trims-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:41 |
| status | open |
| reason | The selected six border directions give a candidate proof of the two principal trims for this commutator cubic. Independent examination of this proof is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal trims](#statement) | Independent zero-diagonal fair sign Wigner inputs, arbitrary cross-dimensional coupling, local planar convergence and the stated deterministic parameters. |
| argument | [Near-kernel directions and trimmed products](#argument) | Neutrality, two selected three-dimensional borders, one-site gain and iteration. |
| support | [Complex projections on independent real input coordinates](Yin_C_F0186_v41.md#flattening) | Conditional norm concentration in the actual fresh sign columns. |
| support | [Rectangular border inequality](Yin_C_F0366_v1.md#statement) | Product of the two projected volumes for the retained three columns and three rows. |
| support | [Initialization for principal trims](Yin_C_F0367_v1.md#trim) | Full compact affine family, polynomial window, planar passage and omitted factors, with the current cubic and scaling substituted in the argument. |

### Decision commutator-trims-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:46 |
| status | proved |
| reason | Three retained directions on each side of the four-channel addition give both principal trims and the adjacent loss for the commutator cubic. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal trims](#statement) | Independent zero-diagonal fair sign matrices, prescribed principal restrictions, and arbitrary couplings across sizes. |
| argument | [Near-kernel directions and trimmed products](#argument) | Near-kernel Gram bounds, paired projected volumes, iteration and local planar limits. |
| dependency | [Independent-column projection bound](Yin_C_F0186_v41.md#flattening) | Concentration for old-measurable complex projections of real input signs. |
| dependency | [Rectangular volumes](Yin_C_F0366_v1.md#statement) | Singular product bounds for the three chosen directions on each side. |
| review | [Independent whole-proof finding](../audits/reviews/Yin_R_F0375_v2.md#commutator-trims-whole-proof) | The two trims, adjacent loss, parameter exclusions and real sign model. |
