---
author: Yin
---

# Operator-closure determinant boundaries and cross-domain arithmetic, circuit, and liberation mechanisms

The main agent for Yin prepared this synthesis and exploratory mechanism record on 15 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), with structural interfaces to [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract), and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The exact canonical-trace Baire-versus-Haar complex determinant dichotomy on \((C_2^3)\wr\mathbb Z\) and the left-multiplicative free unitary liberation Duhamel reduction to \(\mathcal N(F_r)\) are proved separately in [C635](../claims/Yin_C_A0635_v1.md#statement) (independently reviewed in [R584](../audits/reviews/Yin_R_A0584_v1.md#finding)) and are not duplicated here.
The present ledger material organizes the five-closure determinant boundary across existing project Claims and formulates candidate arithmetic, circuit-rigidity, and operator-evolution equations together with their applicability gates and unresolved bridges.
It is an exploratory synthesis without independent review of its candidate mechanisms, and cross-domain inspirations from external Lehmer-mahler and free-probability investigations carry no audited external-premise status unless separately inspected in `mathematics/audits/literature/`.

## The five-closure hierarchy and exact failure boundaries for determinant class

Let \(G\) be a discrete group, let \(\mathcal N(G)\) be its group von Neumann algebra with canonical group trace \(\tau_G\), and let \(U_G=L^0(\mathcal N(G))\) be its \(*\)-regular ring of affiliated operators equipped with the regular rank metric \(d_{\mathrm{rk}}(X,Y)=\operatorname{rk}_G(X-Y)\).
For a conjugation-stable subfield \(K\subseteq\mathbb C\), five nested operator rings separate purely algebraic group-ring fractions from metric and topological completions inside \(U_G\):
\[
 KG\ \subseteq\ D_K(G)\ \subseteq\ R_K(G)\ \subseteq\ E_K(G)\ \subseteq\ U_G,\qquad
 KG\ \subseteq\ \mathcal N(G)\ \subseteq\ U_G.
\]
Here \(D_K(G)\) is the division closure of \(KG\) in \(U_G\), \(R_K(G)\) is the finite \(*\)-regular closure obtained by adjoining finitely many relative inverses without metric completion, and \(E_K(G)=\overline{R_K(G)}^{\,d_{\mathrm{rk}}}\) is the rank-metric completion inside \(U_G\).

1. **Finite algebraic relative-inverse closure preserves determinant class and algebraic scalars.**
   By [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), every rectangular matrix \(X\) over \(R_K(G)\) has its graph realized as a coordinate projection of the kernel of a single finite matrix over \(KG\), bounding both singular-value tails \(L_-(X)\) and \(L_+(X)\) by \(L_-\) of finite \(KG\)-matrices and equating \(\mathrm{DC}_{\mathbb Z}(G)\), \(\mathrm{DC}_{\mathbb Q}(G)\), two-sided logarithmic integrability on \(R_{\mathbb Q}(G)\), and \(\mathrm{DC}_{\overline{F_{\mathbb Q}(G)}^{\,\mathrm{alg}}}(G)\).
   On torsion-free locally indicable groups, where \(D_{\mathbb C}(G)=R_{\mathbb C}(G)\) is already a division ring, [C513](../claims/Yin_C_A0513_v1.md#statement) establishes \(\mathrm{DC}_{\mathbb C}(G)\), while [C551](../claims/Yin_C_A0551_v1.md#statement) upgrades integral matrices on bi-orderable groups to the nonnegative lower bound \(\mathcal P_G(T)\ge\sum_p(r-r_p(T))\log p\ge 0\).
2. **Transcendental complex coefficients break determinant class on the canonical group trace once zero divisors or rank jumps appear at algebraic parameters.**
   Passing from \(\overline{\mathbb Q}G\) to \(\mathbb CG\) leaves the finite rational graph control of [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
   While [C511](../claims/Yin_C_A0511_v1.md#statement) exhibited divergence at all transcendental parameters only by deforming away from the canonical group trace, [C635](../claims/Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) shows that on the finitely generated residually finite elementary amenable group \(H=(C_2^3)\wr\mathbb Z\) with its canonical group trace, the two-by-two pencil \(A+\lambda B\in M_2(\mathbb CH)\) of [C162](../claims/Yin_C_A0162_v1.md#statement) is injective with \(\mathcal P_H(A+\lambda B)=-\infty\) on comeager dense \(G_\delta\) subsets of \(\mathbb R\), \(\mathbb T\), and \(\mathbb C\), yet satisfies \(\mathcal P_H(A+\zeta B)>-\infty\) for Haar-almost every \(\zeta\in\mathbb T\) with \(\int_{\mathbb T}\mathcal P_H(A+\zeta B)\,dm(\zeta)=\mathcal P_{H\times\mathbb Z}(A+tB)\ge 0\).
   Thus for [A0006](../tasks/Yin_T_A0006_v2.md#contract), arithmetic integrality of coefficients is not merely decorative: on groups with torsion, \(\mathrm{DC}_{\overline{\mathbb Q}}(H)\) holds whereas \(\mathrm{DC}_{\mathbb R}(H)\) fails on a Baire-generic set of parameters.
3. **Crossing from \(R_K(G)\) into the rank completion \(E_K(G)\) or the weak closure \(\mathcal N(G)\) immediately destroys determinant class.**
   In the rank completion, [C534](../claims/Yin_C_A0534_v1.md#statement) constructs on \(G=\bigoplus_{n\ge 1}C_2\) a Cauchy series \(I+\sum_{j\ge 1}(e^{-4^j}-1)p_j\in E_{\mathbb Q}(G)\cap\mathcal N(G)\) of disjoint dyadic projections \(p_j\in\mathbb QG\) of trace \(2^{-j}\) whose omitted-zero logarithm diverges to \(-\infty\), [C546](../claims/Yin_C_A0546_v1.md#statement) shows that \(E_{\mathbb Q}(F_2)\cap\mathcal N(F_2)\) already absorbs continuous functions of single selfadjoint group-ring elements, and [C505](../claims/Yin_C_A0505_v1.md#statement) shows that rank completion over an infinite cyclic generator absorbs all of \(\mathcal N(\mathbb Z)\).
   In the weak closure \(\mathcal N(\mathbb Z)\cong L^\infty(\mathbb T,m)\), [C543](../claims/Yin_C_A0543_v1.md#statement) realizes \(\mathcal P_{\mathbb Z}(f)=-\infty\) through an essential zero \(|f(\zeta)|=\exp(-c/|\zeta-1|)\), which no Laurent polynomial \(p\in\mathbb C[\mathbb Z]\setminus\{0\}\) can mimic because \(\int_{\mathbb T}\log|p(\zeta)|\,dm(\zeta)\ge\log|c_{\min}(p)|>-\infty\) by Jensen's formula.
4. **Inside \(\mathbb ZG\) itself, negative logarithmic mass trades directly against \(\ell^1\)-bit complexity and group-algebraic compression.**
   The [C462](../claims/Yin_C_A0462_v1.md#statement) witnesses \(A_m\in M_{2d+1}(\mathbb Z[G_D])\) stay inside \(M_{2d+1}(\mathbb Q[G_D])^\times\subseteq M_{2d+1}(D_{\mathbb Q}(G_D))\), so each individual \(\mathcal P_{G_D}(A_m)=-m k_0\theta\log 2\) is finite and scales linearly with \(-\log(\|A_m\|_{\ell^1}+1)\).
   Reaching \(\mathcal P_G(B)=-\infty\) on a single integral matrix \(B\in M_k(\mathbb ZG)\) would require packing infinitely many prime or dyadic scales into finite \(\ell^1\)-support without passing to \(E_{\mathbb Q}(G)\) or \(\mathcal N(G)\), directly confronting the support-compression and circuit barriers of [C482](../claims/Yin_C_A0482_v1.md#statement), [C596](../claims/Yin_C_A0596_v1.md#statement), and [C598](../claims/Yin_C_A0598_v1.md#statement).

## Arithmetic, circuit-rigidity, and \(p\)-adic carry candidate equations

Four quantitative structures from arithmetic height and linear-circuit analysis isolate sharp bottlenecks along [S25](../strategies/Yin_S_A0025.md#route) and [S31](../strategies/Yin_S_A0031.md#route).

### Four-corner rectangle tensor prices for nonabelian Fourier intertwiners

Along [S25](../strategies/Yin_S_A0025.md#route), [C616](../claims/Yin_C_A0616_v1.md#statement) connects bounded-support compression of simultaneous modular rank losses to Valiant-type linear-circuit size bounds \(O(n\log^2 n/\log\log n)\), while [C617](../claims/Yin_C_A0617_v1.md#statement) proves lower bounds only for restricted three-permutation direct layers.
For any finite quotient or finite-dimensional unitary representation block \(U_Q:\mathbb C[Q]\xrightarrow{\sim}\bigoplus_\rho M_{d_\rho}(\mathbb C)\) of total dimension \(N=|Q|\), partition row and column indices into rectangles \(L\sqcup L^c\) and \(W\sqcup W^c\) and define the four-corner rank-imbalance functional
\[
 P_{U_Q}(L,W)
  :=\operatorname{rank}(U_Q|_{L\times W})+\operatorname{rank}(U_Q|_{L^c\times W^c})
   -\operatorname{rank}(U_Q|_{L\times W^c})-\operatorname{rank}(U_Q|_{L^c\times W}).
 \tag{1}
\]
Any decomposition \(U_Q=R+S\) into a global matrix \(R\) of rank at most \(r\) and a row/column \(s\)-sparse matrix \(S\) forces \(|P_{U_Q}(L,W)|\le 2r+s\min(|L|+|W^c|,|L^c|+|W|)\) simultaneously across all balanced partitions \((L,W)\).
Testing (1) on nonabelian finite quotients \(Q\) of candidate modular-defect groups gives a bidirectional gate for [S25](../strategies/Yin_S_A0025.md#route): a superlinear family of balanced partitions with large \(|P_{U_Q}(L,W)|\) rules out low-depth Valiant decompositions of the prime-packing circuit in the positive lower-bound direction, whereas an explicit low-rank-plus-sparse factorization of \(U_Q\) identifies fast nonabelian convolution blocks for compressing multi-prime witnesses in the counterexample direction.

### Fixed-base placewise splittings and dyadic Hadamard-butterfly cross terms

In [C598](../claims/Yin_C_A0598_v1.md#statement), combining \(m\) distinct prime rank-excess blocks \(X_{p_1},\ldots,X_{p_m}\) at fixed matrix size encounters cross-prime coefficient growth when scalar interpolation is carried out over growing cyclotomic extensions.
Working over the fixed Gaussian base \(K=\mathbb Q(\mathrm i)\) (realized integrally in \(M_2(\mathbb Z)\) via \(\mathrm i\mapsto\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) as in [C511](../claims/Yin_C_A0511_v1.md#an-integral-matrix-for-two-arbitrary-complex-matrices)), represent a candidate coupled operator \(X\in M_k(\mathbb Z[\mathrm i]G)\) at each chosen prime place \(v\mid p_j\) as a local perturbation
\[
 X=E_v+Y_v,\qquad
 E_v\in p_j M_k\bigl(\mathbb Z[\mathrm i]_{(v)}G\bigr),\qquad
 \operatorname{rk}_{\mathbb F_{p_j}G}(\overline{Y_v})<\operatorname{rk}_G(X).
 \tag{2}
\]
Passing \(m=2^\ell\) prime channels through an \(\ell\)-layer dyadic Hadamard butterfly \(H_{2^\ell}=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)^{\otimes\ell}\) keeps the additive gate count at \(\ell 2^\ell=m\log_2 m\) and coefficient height \(2^{\ell/2}=\sqrt{m}\) rather than \(\prod_{j=1}^m p_j\), but generates off-diagonal products \(E_v^* Y_w\) (\(v\ne w\)) unless the channels are separated by group elements with vanishing mixed trace or quasi-orthogonal right ideals.
Consequently, the exact obstruction to sub-exponential \(\ell^1\)-cost multi-prime compression in [S25](../strategies/Yin_S_A0025.md#route) is finding bounded-length group shifts \(g_1,\ldots,g_m\in G\) that decouple the butterfly cross terms \(g_a^{-1}Y_{v_a}^* Y_{v_b}g_b\) simultaneously mod \(p_1,\ldots,p_m\).

### Dual-weight Witt-vector carry filtration for \(p\)-adic modular inverses

Along the \(p\)-adic completion thread of [S25](../strategies/Yin_S_A0025.md#relations-over-the-completion-at-a-prime) ([C584](../claims/Yin_C_A0584_v1.md#statement), [C591 v2](../claims/Yin_C_A0591_v2.md#statement), and [C602](../claims/Yin_C_A0602_v1.md#statement)), lift a characteristic-\(p\) left-invertible failure \(A U_0\equiv I_k\pmod p\) (\(A,U_0\in M_k(\mathbb ZG)\)) by Hensel-Newton steps \(R_1:=p^{-1}(I_k-A U_0)\in M_k(\mathbb ZG)\) and
\[
 U^{(m)}:=U_0\bigl(I_k+p R_1+p^2 R_1^2+\cdots+p^{m-1}R_1^{m-1}\bigr)\in M_k(\mathbb ZG),\qquad
 A U^{(m)}=I_k-p^m R_1^m.
 \tag{3}
\]
Assigning to each \(p\)-adic digit layer \(p^j V_j\) (\(V_j\in M_k(\{0,1,\ldots,p-1\}G)\)) of \(U^{(m)}=\sum_{j=0}^{m-1}p^j V_j+p^m W_m\) the arithmetic weight \(\operatorname{wt}(j)=p^j\) and carry-propagation energy \(\operatorname{en}(j)=(j+1)p^j\) tracks how additive carries across overlapping group-word supports feed higher digits.
In (3), \(\|R_1^m\|_{\ell^1}\le\|R_1\|_{\ell^1}^m\) forces the naive lift \(A_m\) to incur exponential \(\ell^1\)-norm \(\|U^{(m)}\|_{\ell^1}\le C(p\|R_1\|_{\ell^1})^m\), which matches the linear ratio \(-\mathcal P_G/\log(\|\cdot\|_{\ell^1}+1)\) in [C462](../claims/Yin_C_A0462_v1.md#statement).
Beating the logarithmic \(\ell^1\) lower-bound threshold \(-C_k\log(\|B\|_{\ell^1}+1)\) along single-prime lifts therefore requires either spectral radius \(\rho_{\ell^1(\mathbb ZG)}(R_1)=0\) modulo \(p\)-carries—which collapses \(I_k-p^m R_1^m\) at finite \(m\)—or compression of the geometric sum \(I_k+\cdots+(pR_1)^{m-1}=\prod_{q=0}^{s-1}(I_k+(pR_1)^{2^q})\) into a linear pencil of size \(O(s)=O(\log m)\) whose Schur complement preserves small singular values without inflating matrix dimension linearly in \(s\).
Note that doubling a bordered pencil \(s\) times multiplies the ambient matrix size by \(O(s)\), which leaves the size-normalized ratio \(\mathcal P_G/(k\log\|B\|_{\ell^1})\) bounded unless \(s\) is absorbed into group-word recursion at fixed \(k\) as in [C162](../claims/Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals).

### Glued-lattice slope gates versus dyadic torsion periods in extensions

In [S26](../strategies/Yin_S_A0026.md#mechanism) ([C551](../claims/Yin_C_A0551_v1.md#statement)) and [S31](../strategies/Yin_S_A0031.md#route) ([C566](../claims/Yin_C_A0566_v1.md#statement), [C630](../claims/Yin_C_A0630_v1.md#statement), [C632](../claims/Yin_C_A0632_v1.md#statement)), nonnegativity \(\mathcal P_G(X)\ge\sum_p(r-r_p(X))\log p\ge 0\) holds whenever every prime-residue rank loss \(r-r_p(X)\) is paid by at least an equal \(p\)-adic valuation drop in a well-defined leading Dieudonné determinant coefficient \(c(D)\).
Geometrically, this is an unnormalized Harder–Narasimhan slope positivity condition across the places \(p\): each prime \(p\) acts as an independent nonnegative summand \((r-r_p(X))\log p\) because a single ordered leading term \(c(D)\in\mathbb Z\setminus\{0\}\) (or \(c(D)\in\mathbb Z K\setminus\{0\}\) over a torsion-free abelian kernel \(K\)) simultaneously dominates all prime reductions \(\log|c(D)|\ge\sum_p v_p(c(D))\log p\).
The exact mechanism breaking this slope gate in [C462](../claims/Yin_C_A0462_v1.md#statement) is torsion: averaging projections \(e_F=|F|^{-1}\sum_{h\in F}h\in\mathbb QG\) over finite subgroups introduce rational denominators \(|F|^{-1}\) at primes \(p\mid |F|\) without any ordered leading term, while in torsion-free extensions \(1\to K\to G\to B\to 1\) the obstruction in [C630](../claims/Yin_C_A0630_v1.md#statement) and [C632](../claims/Yin_C_A0632_v1.md#statement) is unbounded dyadic orbit periods \(2^i\) preventing reduction of all convex jumps to integer-character degrees.

## Operator-evolution, cross-corner resolvent, and two-mesh equations

Three operator-analytic formulations provide microstate-free tools for groups that are neither sofic nor orderable.

### Score cancellation along the left-multiplicative free unitary liberation path

By [C635](../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit), for any \(r\)-marked group \((G;g_1,\ldots,g_r)\) and any \(B\in M_k(\mathbb ZF_r)\) with \(\nu_G(B(G))=\nu_{F_r}(B)\) (in particular whenever both \(\lambda_G(B(G))\) and \(\lambda_{F_r}(B)\) are injective), \(\mathcal P_G(B(G))>-\infty\) is equivalent to uniform boundedness as \(\varepsilon\downarrow 0^+\) of the Duhamel integral
\[
 \Phi_\varepsilon(1)-\Phi_\varepsilon(0)
  =\int_0^1\operatorname{Re}(\operatorname{Tr}_k\otimes\tau)\Bigl(\bigl(B(\theta)^*B(\theta)+\varepsilon I_k\bigr)^{-1}B(\theta)^*B'(\theta)\Bigr)\,d\theta.
 \tag{4}
\]
Writing \(B(\theta)=\sum_{w\in F_r}B_w\otimes\pi_\theta(w)\) and expanding \(\pi_\theta(w)'\) at each letter occurrence \(x_i^{\pm 1}\) expresses \(B'(\theta)\) as a finite sum of directional derivatives \(\mathrm i\sum_{i=1}^r\sum_{\alpha}(L_{i,\alpha}(\theta)H_i R_{i,\alpha}(\theta))\), so the integrand in (4) becomes a finite sum of tracial terms
\[
 -\operatorname{Im}(\operatorname{Tr}_k\otimes\tau)\Bigl(R_{i,\alpha}(\theta)\bigl(B(\theta)^*B(\theta)+\varepsilon I_k\bigr)^{-1}B(\theta)^*L_{i,\alpha}(\theta)H_i\Bigr).
 \tag{5}
\]
For \(\theta\in(0,1)\), the spectral measure of \(U_i(\theta)=\exp(\mathrm i\theta H_i)\) on \(\mathbb T\) has constant density \((2\pi\theta)^{-1}\) on the arc \(\{\mathrm e^{\mathrm i\varphi}:|\varphi|\le\pi\theta\}\) and vanishes on the complementary arc, giving bounded free Fisher score inside the arc together with endpoint boundary jumps at \(\varphi=\pm\pi\theta\).
Replacing \(U_i(\theta)\) by a smooth density unitary interpolation on \(\mathbb T\) (for instance the free unitary Brownian bridge or wrapped semicircular phase whose density on \(\mathbb T\) is strictly positive and smooth for every \(\theta>0\)) eliminates the arc-boundary jumps for all \(\theta>0\) and allows free integration by parts of the score multiplier against the resolvent derivative, localizing any divergence as \(\varepsilon\downarrow 0^+\) to a narrow initial layer \(\theta\in(0,\theta(\varepsilon))\) near \(\theta=0\).

### Cross-corner two-sided linear-pencil resolvents and group comultiplication

To eliminate products of unbounded inverses when probing near-zero singular values of \(B\in M_k(\mathbb CG)\), form the selfadjoint block pencil
\[
 \mathcal H(B):=\begin{pmatrix}0&\lambda_G(B)\\\lambda_G(B)^*&0\end{pmatrix}\in M_{2k}\bigl(\mathcal N(G)\bigr),\qquad
 \Bigl[\bigl(\varepsilon I_{2k}+\mathcal H(B)^2\bigr)^{-1}\Bigr]_{11}
  =\bigl(\lambda_G(B)\lambda_G(B)^*+\varepsilon I_k\bigr)^{-1}.
 \tag{6}
\]
Notice that \(\int_{\varepsilon}^{1}\operatorname{tr}_G\bigl(\varepsilon'(\lambda_G(B)^*\lambda_G(B)+\varepsilon' I_k)^{-1}\bigr)\,\frac{d\varepsilon'}{\varepsilon'}\) recovers the regularized logarithmic deficit \(\Phi_1(0)-\Phi_\varepsilon(0)\) directly from the trace of the corner resolvent \(\varepsilon'(\varepsilon' I_{2k}+\mathcal H(B)^2)^{-1}\).
Moreover, the diagonal group comultiplication \(\Delta_G:\mathcal N(G)\to\mathcal N(G)\overline{\otimes}\mathcal N(G)\) sending \(\lambda_G(g)\) to \(\lambda_G(g)\otimes\lambda_G(g)\) (compare [C157 v2](../claims/Yin_C_A0157_v2.md#statement) and [L97](Yin_L_A0097_v1.md)) intertwines every group element multiplicative-unitarily while tensoring spectral distributions with themselves.
Testing the resolvent difference between \((I_2\otimes\Delta_G)(\mathcal H(B))\) and its conditional expectations or testing the Sylvester–Lyapunov commutator equation \(\mathcal H(B)X+X\mathcal H(B)=[\mathcal H(B),D]\) against the rank-one right-commutator defect \(\partial_S K=cqP_e pc\) of [S13](../strategies/Yin_S_A0013.md#route) ([C574](../claims/Yin_C_A0574_v1.md#statement)) provides a purely bounded-operator variational probe of small singular-value accumulation without assuming an ordering or finite-dimensional microstates on \(G\).

### Two-mesh dyadic projection-product diagnostics for small singular-value cascades

Along [S23](../strategies/Yin_S_A0023.md#route) ([C534](../claims/Yin_C_A0534_v1.md#statement) and [C593](../claims/Yin_C_A0593_v1.md#statement)), a single matrix \(B\in M_k(\mathbb ZG)\) fails determinant class (\(\mathcal P_G(B)=-\infty\)) if and only if its dyadic spectral projections \(P_j:=\mathbf 1_{(2^{-j-1},2^{-j}]}(|\lambda_G(B)|)\in M_k(\mathcal N(G))\) (\(j\ge 0\)) satisfy \(\sum_{j=0}^\infty j\operatorname{tr}_G(P_j)=+\infty\) while \(\sum_{j=0}^\infty\operatorname{tr}_G(P_j)\le k\).
Unlike the rank-completion witness of [C534](../claims/Yin_C_A0534_v1.md#statement), where the projections \(p_j\) commute with all higher-index perturbations, a finite-support operator \(A=\lambda_G(B^*B)=\sum_{g\in S}A_g\lambda_G(g)\) (\(S\subseteq G\) finite) satisfies \(P_j A P_\ell=0\) for all \(j\ne\ell\), hence
\[
 \sum_{g\in S}P_j(A_g\otimes\lambda_G(g))P_\ell=0\qquad(j\ne\ell),\qquad
 \|A P_j\|\le 4^{-j}.
 \tag{7}
\]
Comparing two separated dyadic meshes \(Q_m:=\sum_{j=m}^{3m}P_j\) at scales \((m,3m)\) through the tracial parallelogram identity \(\operatorname{tr}_G\bigl((Q_m\cdot(I_k\otimes\lambda_G(g))\cdot Q_{3m'})^*(Q_m\cdot(I_k\otimes\lambda_G(g))\cdot Q_{3m'})\bigr)\) tests whether finite support \(|S|<\infty\) forces summable cross-scale leakage across \(m'\ge m\), or conversely specifies the exact multi-scale interference pattern that a finitely supported divergence witness in [S23](../strategies/Yin_S_A0023.md#route) must sustain.
