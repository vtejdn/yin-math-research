---
author: Yin
---

# Submodular and upper-triangularly superadditive matrix functionals as a coordinate-free core for noncommutative spectral theory

On 21 December 2026 UTC the main agent for Yin synthesized the definitions and structural reductions across [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract), [L110 v6](Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture), [C832](../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm)–[C844](../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model), and the classical test milestones [L113](Yin_L_A0113_v1.md)–[L162](Yin_L_A0162_v1.md) (`C845`–`C1058`), following Yin's direction to isolate a coordinate-free common foundation to which the algebraic, potential-theoretic, and differential spectral constructions reduce and to reorganize the resulting axioms, milestone theorems, and touchstone problems.

Earlier formulations parametrized spectral data over a chosen finite generating tuple \(X=(x_1,\dots,x_n)\) through the affine pencil tower \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\).
Passing directly to the coordinate-free collection of all finite rectangular matrices \(\operatorname{Mat}(\mathcal A):=\bigsqcup_{p,q\ge 0}M_{p,q}(\mathcal A)\) promotes generator equivariance from linear changes \(\mathrm{GL}_n(\mathbb C)\) to the full automorphism group of \(\mathcal A\), turning affine pencils on a chosen generating set into a finite computational chart generated through bordered conditional differences.

<a id="definition-submodular-matrix-functionals"></a>
## Definition of submodular and upper-triangularly superadditive matrix functionals

**Definition 1 (Submodular and upper-triangularly superadditive functionals on rectangular matrices).**
Let \(\mathcal A\) be a unital \(\mathbb C\)-algebra (or unital \(*\)-algebra), and let \(\operatorname{Mat}(\mathcal A):=\bigsqcup_{p,q\ge 0}M_{p,q}(\mathcal A)\) denote all finite rectangular matrices over \(\mathcal A\), with empty matrices (\(p=0\) or \(q=0\)) representing zero maps.
A functional \(\mathcal V:\operatorname{Mat}(\mathcal A)\rightarrow[0,\infty)\) is *submodular and upper-triangularly superadditive* if it satisfies the following four conditions across all dimensions \(p,q\ge 0\):

1. **`(S1)` Direct-sum additivity and involution symmetry.**
   \(\mathcal V(0)=0\) on every zero or empty matrix, \(\mathcal V(M\oplus N)=\mathcal V(M)+\mathcal V(N)\) for all \(M,N\in\operatorname{Mat}(\mathcal A)\), and \(\mathcal V(M^*)=\mathcal V(M)\) whenever \(\mathcal A\) is a \(*\)-algebra.
2. **`(S2)` Unitary scalar gauge invariance.**
   \(\mathcal V(UMV)=\mathcal V(M)\) for all \(M\in M_{p,q}(\mathcal A)\) and scalar unitary matrices \(U\in U(p)\) and \(V\in U(q)\).
3. **`(S3)` Upper-triangular superadditivity.**
   For all \(M\in M_{p_1,q_1}(\mathcal A)\), \(N\in M_{p_2,q_2}(\mathcal A)\), and \(B\in M_{p_1,q_2}(\mathcal A)\), the *upper-triangular defect*
   \[
    \Delta_{\mathcal V}(M,N;B):=\mathcal V\begin{pmatrix}M&B\\0&N\end{pmatrix}-\mathcal V(M)-\mathcal V(N)
   \]
   satisfies \(\Delta_{\mathcal V}(M,N;B)\ge 0\).
4. **`(S4)` Row-extension submodularity.**
   For matrices \(S\in M_{p_0,q}(\mathcal A)\) and \(C\in M_{p_1,q}(\mathcal A)\) with the same column width \(q\), define the *conditional increment*
   \[
    \mathcal V(C\mid S):=\mathcal V\binom{S}{C}-\mathcal V(S).
   \]
   For all \(S\in M_{p_0,q}(\mathcal A)\), \(C_1\in M_{p_1,q}(\mathcal A)\), and \(C_2\in M_{p_2,q}(\mathcal A)\), one has \(\mathcal V(C_1\mid S)\ge 0\) and the diminishing-returns inequality
   \[
    \mathcal V\bigl(C_2\;\big|\;\tbinom{S}{C_1}\bigr)\;\le\;\mathcal V(C_2\mid S),
    \qquad\text{equivalently}\qquad
    \mathcal V\begin{pmatrix}S\\C_1\\C_2\end{pmatrix}+\mathcal V(S)\;\le\;\mathcal V\binom{S}{C_1}+\mathcal V\binom{S}{C_2}.
   \]

When \(\mathcal A\) is a \(*\)-algebra, `(S1)` and `(S4)` imply the dual column-extension submodularity \(\mathcal V((S\;\;D_1\;\;D_2))+\mathcal V(S)\le\mathcal V((S\;\;D_1))+\mathcal V((S\;\;D_2))\) by taking adjoints.
At \(S=0\), `(S4)` specializes to row-stacking subadditivity \(\mathcal V\binom{C_1}{C_2}\le\mathcal V(C_1)+\mathcal V(C_2)\).
Every unital algebra automorphism \(\alpha\in\mathrm{Aut}(\mathcal A)\) (or unital \(*\)-automorphism \(\alpha\in\mathrm{Aut}_*(\mathcal A)\)) acts entrywise on \(\operatorname{Mat}(\mathcal A)\) and pulls any functional satisfying `(S1)`–`(S4)` back to another functional satisfying `(S1)`–`(S4)` without reference to any chosen generating tuple.

<a id="definition-scaled-tracial-logarithmic-functionals"></a>
**Definition 2 (Scaled tracial logarithmic functionals on rectangular matrices).**
Let \((\mathcal M,\tau)\) be a finite von Neumann algebra equipped with a faithful normal tracial state \(\tau\), let \(\mathcal A\subseteq\mathcal M\) be a unital \(*\)-subalgebra, and write \(\mathrm t_q:=\operatorname{Tr}_q\otimes\tau\) on \(M_q(\mathcal M)\), where \(\operatorname{Tr}_q\) is the usual trace on \(M_q(\mathbb C)\) (\(\operatorname{Tr}_q(I_q)=q\)).
For each positive scale parameter \(\beta\in(0,\infty)\) (corresponding to regularization threshold \(\varepsilon=e^{-\beta}>0\)) and each rectangular matrix \(M\in M_{p,q}(\mathcal A)\), define
\[
 \mathcal V_\beta(M):=\frac{1}{2\beta}\,\mathrm t_q\log\bigl(I_q+e^{2\beta}M^*M\bigr)=\frac{1}{2\beta}\,\mathrm t_p\log\bigl(I_p+e^{2\beta}MM^*\bigr)\in[0,\infty),
\]
with \(\mathcal V_\beta(M)=0\) when \(p=0\) or \(q=0\).
Write \(\mathcal V_\infty(M):=\operatorname{rk}_\tau(M)=\mathrm t_p(\pi_{\overline{\operatorname{im}M}})=\mathrm t_q(\pi_{\overline{\operatorname{im}M^*}})\) for the tracial Sylvester matrix rank on \(\operatorname{Mat}(\mathcal A)\).

<a id="proposition-exact-finite-scale-identities"></a>
## Exact finite-scale identities and reductions of existing spectral formulations

**Proposition 1 (Exact conditional and upper-triangular identities at every positive scale).**
Let \(\mathcal A\subseteq\mathcal M\) be a unital \(*\)-subalgebra of a finite tracial von Neumann algebra \((\mathcal M,\tau)\), and let \(\beta\in(0,\infty)\).
1. *Exact conditional identity:* For every \(S\in M_{p_0,q}(\mathcal M)\) and \(C\in M_{p_1,q}(\mathcal M)\),
   \[
    \mathcal V_\beta(C\mid S)=\mathcal V_\beta\Bigl(C\bigl(I_q+e^{2\beta}S^*S\bigr)^{-1/2}\Bigr)\;\ge\;0.
   \]
2. *Exact upper-triangular defect identity:* For every \(M\in M_{p_1,q_1}(\mathcal M)\), \(N\in M_{p_2,q_2}(\mathcal M)\), and \(B\in M_{p_1,q_2}(\mathcal M)\),
   \[
    \Delta_{\mathcal V_\beta}(M,N;B)=\mathcal V_\beta\Bigl(\bigl(I_{p_1}+e^{2\beta}MM^*\bigr)^{-1/2}B\bigl(I_{q_2}+e^{2\beta}N^*N\bigr)^{-1/2}\Bigr)\;\ge\;0.
   \]
3. *Projection-compression monotonicity and full axiom satisfaction:* For every \(Z\in M_{p,q}(\mathcal M)\) and orthogonal projections \(Q\in M_p(\mathcal M)\) and \(P\in M_q(\mathcal M)\), \(\mathcal V_\beta(QZP)\le\mathcal V_\beta(Z)\).
   Moreover, \(\mathcal V_\beta\) satisfies `(S1)`–`(S4)` at every finite scale \(\beta\in(0,\infty)\), as does \(\mathcal V_\infty=\operatorname{rk}_\tau\).

*Proof.*
Equality of \(\mathrm t_q\log(I_q+e^{2\beta}M^*M)\) and \(\mathrm t_p\log(I_p+e^{2\beta}MM^*)\) follows on small norms from \(\mathrm t_q((M^*M)^l)=\mathrm t_p((MM^*)^l)\) and extends to all \(M\) by real-analytic continuation of \(\lambda\mapsto\mathrm t_q\log(I_q+\lambda M^*M)\) along \(\lambda\in[0,e^{2\beta}]\).
This verifies `(S1)` and `(S2)`.

For (1), put \(H_0:=I_q+e^{2\beta}S^*S\ge I_q\).
Factoring \(I_q+e^{2\beta}S^*S+e^{2\beta}C^*C=H_0^{1/2}(I_q+e^{2\beta}H_0^{-1/2}C^*CH_0^{-1/2})H_0^{1/2}\) and using Fuglede–Kadison determinant multiplicativity on boundedly invertible elements of \(M_q(\mathcal M)\) gives
\[
 \mathcal V_\beta\binom{S}{C}-\mathcal V_\beta(S)
 =\frac{1}{2\beta}\,\mathrm t_q\log\bigl(I_q+e^{2\beta}H_0^{-1/2}C^*CH_0^{-1/2}\bigr)
 =\mathcal V_\beta\bigl(CH_0^{-1/2}\bigr)\ge 0.
\]
For `(S4)`, given \(C_1\in M_{p_1,q}(\mathcal M)\) and \(C_2\in M_{p_2,q}(\mathcal M)\), put \(H_1:=I_q+e^{2\beta}S^*S+e^{2\beta}C_1^*C_1\ge H_0\ge I_q\).
Operator antitonicity of inversion on positive invertible operators yields \(H_1^{-1}\le H_0^{-1}\), whence \(0\le C_2 H_1^{-1}C_2^*\le C_2 H_0^{-1}C_2^*\) in \(M_{p_2}(\mathcal M)\).
For any \(0<A\le B\) in \(M_{p_2}(\mathcal M)\), differentiating \(s\mapsto\mathrm t_{p_2}\log(A+s(B-A))\) gives \(\mathrm t_{p_2}((B-A)^{1/2}(A+s(B-A))^{-1}(B-A)^{1/2})\ge 0\) for all \(s\in[0,1]\), so \(\mathrm t_{p_2}\log A\le\mathrm t_{p_2}\log B\).
Applying this to \(A=I_{p_2}+e^{2\beta}C_2 H_1^{-1}C_2^*\) and \(B=I_{p_2}+e^{2\beta}C_2 H_0^{-1}C_2^*\) proves \(\mathcal V_\beta\bigl(C_2\mid\tbinom{S}{C_1}\bigr)\le\mathcal V_\beta(C_2\mid S)\).

For (2), set \(T:=\bigl(\begin{smallmatrix}M&B\\0&N\end{smallmatrix}\bigr)\) and \(K_2:=I_{p_2}+e^{2\beta}NN^*\ge I_{p_2}\).
Using \(I_{q_2}-e^{2\beta}N^*K_2^{-1}N=(I_{q_2}+e^{2\beta}N^*N)^{-1}\), block-unitriangular congruence in \(M_{p_1+p_2}(\mathcal M)\) yields
\[
 \begin{pmatrix}I_{p_1}&-e^{2\beta}BN^*K_2^{-1}\\0&I_{p_2}\end{pmatrix}
 \bigl(I_{p_1+p_2}+e^{2\beta}TT^*\bigr)
 \begin{pmatrix}I_{p_1}&0\\-e^{2\beta}K_2^{-1}NB^*&I_{p_2}\end{pmatrix}
 =
 \begin{pmatrix}I_{p_1}+e^{2\beta}MM^*+e^{2\beta}B(I_{q_2}+e^{2\beta}N^*N)^{-1}B^*&0\\0&K_2\end{pmatrix}.
\]
Because \(\frac{\mathrm d}{\mathrm ds}\mathrm t\log(I+sU)=\mathrm t((I+sU)^{-1}U)=0\) for any strictly block-triangular matrix \(U\), block-unitriangular factors have unit Fuglede–Kadison determinant.
Taking \(\frac{1}{2\beta}\mathrm t\log\) and factoring \(K_1:=I_{p_1}+e^{2\beta}MM^*\) out of the \((1,1)\) block exactly as in (1) yields (2) and verifies `(S3)`.

For (3), let \(X:=e^{2\beta}Z^*Z\ge 0\) and decompose \(H^q=\operatorname{im}P\oplus\operatorname{im}(I_q-P)\) so \(I_q+X=\bigl(\begin{smallmatrix}I_P+X_{11}&X_{12}\\X_{21}&I_{P^\perp}+X_{22}\end{smallmatrix}\bigr)\).
Factoring out the invertible \((1,1)\) block \(I_P+X_{11}\ge I_P\) by block-unitriangular congruence gives \(\mathrm t_q\log(I_q+X)=\mathrm t_P\log(I_P+X_{11})+\mathrm t_{P^\perp}\log(I_{P^\perp}+S_2)\), where \(S_2=X_{22}-X_{21}(I_P+X_{11})^{-1}X_{12}\ge 0\) because \(\bigl(\begin{smallmatrix}I_P+X_{11}&X_{12}\\X_{21}&X_{22}\end{smallmatrix}\bigr)\ge X\ge 0\).
Hence \(\mathrm t_q\log(I_q+X)\ge\mathrm t_P\log(I_P+X_{11})=\mathrm t_q\log(I_q+PXP)\), proving \(\mathcal V_\beta(ZP)\le\mathcal V_\beta(Z)\); taking adjoints gives \(\mathcal V_\beta(QZP)\le\mathcal V_\beta(ZP)\le\mathcal V_\beta(Z)\).
Finally, `(S1)`–`(S4)` hold for \(\mathcal V_\infty=\operatorname{rk}_\tau\) by taking \(\beta\rightarrow\infty\) via Proposition 2(2) below. \(\square\)

<a id="proposition-unification-and-defect-limits"></a>
**Proposition 2 (Asymptotic defect limits and reduction of the five spectral formulations).**
In the setting of Proposition 1, let \(Q_M:=\pi_{\ker M^*}\in M_{p_1}(\mathcal M)\) and \(P_N:=\pi_{\ker N}\in M_{q_2}(\mathcal M)\).
1. *Unconditional unscaled and regularization-scaled upper-triangular defect limits:* Without any spectral-gap or determinant-class hypothesis on \(M\) or \(N\),
   \[
    \lim_{\beta\rightarrow\infty}\beta\,\Delta_{\mathcal V_\beta}\bigl(M,N;e^{-\beta}B\bigr)
    =\frac{1}{2}\,\mathrm t_{q_2}\log\bigl(I_{q_2}+|Q_M B P_N|^2\bigr),
    \qquad
    \lim_{\beta\rightarrow\infty}\Delta_{\mathcal V_\beta}(M,N;B)
    =\Delta_{\operatorname{rk}_\tau}(M,N;B)
    =\operatorname{rk}_\tau(Q_M B P_N).
   \]
2. *Reduction of existing noncommutative spectral constructions:*
   - **Algebraic Sylvester and Cohn–Zariski spectra:** Imposing scalar scale invariance \(\mathcal V(\lambda M)=\mathcal V(M)\) (\(\lambda\in\mathbb C^\times\)), \(\mathcal V(1)=1\), and product contraction \(\mathcal V(MN)\le\min(\mathcal V(M),\mathcal V(N))\) on Definition 1 recovers the compact convex space \(\mathcal P(\mathcal A)\) of normalized Sylvester matrix rank functions, whose \(\mathbb Z_{\ge 0}\)-valued subset is \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\operatorname{epi\text{-}Spec}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\) ([C844](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts)).
   - **Omitted-zero potentials and covariance variational duality:** For each \(M\in M_{p,q}(\mathcal A)\), \(\beta\,\mathcal V_\beta(M)=\operatorname{rk}_\tau(M)\,\beta+\mathcal P_\tau(M)+o(1)\) as \(\beta\rightarrow\infty\), recovering \(\mathcal V_\infty=\operatorname{rk}_\tau\) as leading slope and the omitted-zero logarithmic potential \(\mathcal P_\tau(M)\in[-\infty,\infty)\) as constant residue ([C844](../claims/Yin_C_A0844_v1.md#residues-and-normal-variations)), while the Legendre–Fenchel representation of \(\log\) over \(G\in M_q(\mathcal M)_+^\times\) recovers operator-covariance variational duality ([C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures)).
   - **Rational stalks, \(*\)-regular projections, and relative volumes at \(-\infty\):** Evaluating \(\mathcal V_\infty((-B\;\;A)\mid(D\;\;C))=\rho\bigl(\begin{smallmatrix}D&C\\-B&A\end{smallmatrix}\bigr)-\rho(D)\) on \(\rho\)-full pivots \(D\) constructs the universal rational stalk \(\mathcal U_\rho(\mathcal A)\) as a sheaf in the topology where all integer rank levels \(\{\rho(M)=i\}\) are open ([C814](../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units), [C844](../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts)); two-scale conditional differences \(\lim_{\beta_2\rightarrow\infty,\,\beta_1-\beta_2\rightarrow\infty}\beta_1[\mathcal V_{\beta_1}(e^{\beta_2-\beta_1}G^{1/2}C\mid S)-\mathcal V_{\beta_1}(e^{\beta_2-\beta_1}C\mid S)]=V_{E_{S,C}}(G)\) recover all projected solution-space volumes over \(R_{\mathcal A}\) including finite graph potentials \(\widehat F_\varepsilon(Y)\) of unbounded operators ([C837](../claims/Yin_C_A0837_v1.md#projecting-a-solution-space)), while \(\beta[\mathcal V_\beta(AB)-\mathcal V_\beta(B)]\rightarrow\mathrm t\log|A|\) yields the projective-line product formula even when \(\mathrm t\log|B|\equiv-\infty\) ([C1058](../claims/Yin_C_A1058_v1.md#decision-reviewed-relative-product)).
   - **Cotangent bimodules, finite-rank commutator cycles, and first-order scalar differentials:** Upper-triangular defects \(\Delta_{\mathcal V}\) unify the singular normal compression \(QBP\) via (1) ([C832](../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm)), the Fox–Kähler cotangent bimodule \(\Omega^1(\mathcal A)\) and finite-rank right-commutator cycles via zero-locus homomorphisms into \(2\times 2\) upper-triangular blocks over \(\mathcal B(\ell^2(G))/\mathcal F(\ell^2(G))\) ([L110 v6 Proposition 2](Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification), [C841](../claims/Yin_C_A0841_v1.md#decision-reviewed-conormal), [L162](Yin_L_A0162_v1.md)), and the first-order scalar-field maximality criterion \(\Delta_\rho(X,X;\partial X)=2(J\rho(X)-\rho(X))=0\) whose kernel pairings span \(\mathbb C\cdot\mathrm dF(G)\subseteq\Omega_{\mathbb C/\mathbb Q}\) ([C1047](../claims/Yin_C_A1047_v1.md#decision-reviewed-first-order), [C1048](../claims/Yin_C_A1048_v1.md#decision-reviewed-scalar-differentials)).
   - **Commutative Gelfand measures, primary decompositions, and affiliated spectral integration:** Choquet decomposition over \(\mathcal P_{\mathbb Z}(\mathcal A)\) and central power limits \(\mu_\rho(D(a))=\lim_{j\rightarrow\infty}\rho(a^j)\) recover Gelfand joint spectral measures and primary/elementary-divisor decompositions ([C844](../claims/Yin_C_A0844_v1.md#symmetries-and-the-commutative-case), [C1034](../claims/Yin_C_A1034_v1.md#decision-reviewed-central-measure)–[C1036](../claims/Yin_C_A1036_v1.md#decision-reviewed-primary), [C1050](../claims/Yin_C_A1050_v1.md#decision-reviewed-curve-orders)), while background-metric matching characterizes affiliated-similarity spectral integration ([C881](../claims/Yin_C_A0881_v1.md#decision-reviewed-polynomial-continuity)).

*Proof of (1).*
Write \(A_\beta:=(I_{p_1}+e^{2\beta}MM^*)^{-1/2}\) and \(C_\beta:=(I_{q_2}+e^{2\beta}N^*N)^{-1/2}\).
By Borel functional calculus, \(0\le A_\beta\le I_{p_1}\), \(0\le C_\beta\le I_{q_2}\), \(A_\beta\rightarrow Q_M\) strongly, and \(C_\beta\rightarrow P_N\) strongly as \(\beta\rightarrow\infty\).
By Proposition 1(2), \(\beta\,\Delta_{\mathcal V_\beta}(M,N;e^{-\beta}B)=\frac{1}{2}\mathrm t_{q_2}\log(I_{q_2}+|A_\beta B C_\beta|^2)\).
Because multiplication is jointly strongly continuous on bounded balls and \(A_\beta,C_\beta\) are selfadjoint, \(|A_\beta B C_\beta|^2=C_\beta B^*A_\beta^2 BC_\beta\rightarrow P_N B^*Q_M B P_N=|Q_M B P_N|^2\) strongly inside the ball of radius \(\|B\|^2\); uniform polynomial approximation of \(\log(1+x)\) on \([0,\|B\|^2]\) and normality of \(\mathrm t_{q_2}\) give the first limit.

For the unscaled limit, \(A_\beta Q_M=Q_M\) and \(P_N C_\beta=P_N\), so Proposition 1(3) gives \(\Delta_{\mathcal V_\beta}(M,N;B)=\mathcal V_\beta(A_\beta B C_\beta)\ge\mathcal V_\beta(Q_M A_\beta B C_\beta P_N)=\mathcal V_\beta(Q_M B P_N)\rightarrow\operatorname{rk}_\tau(Q_M B P_N)\) as \(\beta\rightarrow\infty\).
Conversely, for any \(\delta>0\), put \(E_\delta:=\mathbf 1_{[0,\delta^2]}(MM^*)\ge Q_M\) and \(F_\delta:=\mathbf 1_{[0,\delta^2]}(N^*N)\ge P_N\), and split
\[
 A_\beta B C_\beta
 =Q_M B P_N+(E_\delta-Q_M)A_\beta B F_\delta C_\beta+Q_M B(F_\delta-P_N)C_\beta+\bigl(A_\beta E_\delta^\perp B C_\beta+A_\beta E_\delta B F_\delta^\perp C_\beta\bigr)
 =:Y_0+Y_1+Y_2+X_2.
\]
Using \(\bigl(\sum_{i=1}^4 U_i\bigr)\bigl(\sum_{i=1}^4 U_i\bigr)^*\le 4\sum_{i=1}^4 U_i U_i^*\) and column subadditivity from `(S4)` at \(S=0\) gives \(\mathcal V_\beta(A_\beta B C_\beta)\le\frac{p_1\log 4}{2\beta}+\mathcal V_\beta(Y_0)+\mathcal V_\beta(Y_1)+\mathcal V_\beta(Y_2)+\mathcal V_\beta(X_2)\).
Here \(Y_1 Y_1^*\le\|B\|^2(E_\delta-Q_M)\) and \(Y_2^*Y_2\le\|B\|^2(F_\delta-P_N)\), so \(\limsup_{\beta\rightarrow\infty}\mathcal V_\beta(Y_1)\le\mathrm t_{p_1}(E_\delta-Q_M)\) and \(\limsup_{\beta\rightarrow\infty}\mathcal V_\beta(Y_2)\le\mathrm t_{q_2}(F_\delta-P_N)\).
Meanwhile \(\|e^\beta A_\beta E_\delta^\perp\|_{\mathrm{op}}\le e^\beta(1+e^{2\beta}\delta^2)^{-1/2}\le\delta^{-1}\) and \(\|e^\beta F_\delta^\perp C_\beta\|_{\mathrm{op}}\le\delta^{-1}\), so \(\|e^\beta X_2\|_{\mathrm{op}}\le 2\delta^{-1}\|B\|\) and \(\mathcal V_\beta(X_2)\le\frac{q_2}{2\beta}\log(1+4\delta^{-2}\|B\|^2)\rightarrow 0\) as \(\beta\rightarrow\infty\).
Sending \(\beta\rightarrow\infty\) and then \(\delta\downarrow 0\) yields \(\lim_{\beta\rightarrow\infty}\Delta_{\mathcal V_\beta}(M,N;B)=\operatorname{rk}_\tau(Q_M B P_N)\).
Finally, in \(L^0(\mathcal M)\) polar decomposition identifies \(M\) and \(N\) up to invertible affiliated transformations with \(\operatorname{diag}(I_{r_M},0)\) and \(\operatorname{diag}(I_{r_N},0)\), after which affiliated row and column eliminations clear the three blocks of \(B\) outside \(Q_M B P_N\) and give \(\Delta_{\operatorname{rk}_\tau}(M,N;B)=\operatorname{rk}_\tau(Q_M B P_N)\). \(\square\)

<a id="refined-axioms-milestones-and-touchstones"></a>
## Coordinate-free axiom summary, milestone theorems, and graded touchstone problems

Without altering the fixed historical contract of [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract), Definitions 1–2 and Propositions 1–2 compress the foundational axioms into five coordinate-free principles `(C1)`–`(C5)`:

1. **`(C1)` Coordinate-free matrix domain and full automorphism symmetry:** Spectral invariants live on \(\operatorname{Mat}(\mathcal A)\) under `(S1)`–`(S4)` with automatic \(\mathrm{Aut}_*(\mathcal A)\)-equivariance and Grassmannian metric cocycle transport \(V_E(L^*GL)=V_E(L^*L)+V_{E'}(G)\) ([C837](../claims/Yin_C_A0837_v1.md#projecting-a-solution-space)).
2. **`(C2)` Refined integer-level rational stalk sheaf and zero-face cutout:** Scale-invariant functionals form the compact convex space \(\mathcal P(\mathcal A)\) with \(\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\), presentation cutout \(\mathcal P(\mathcal A/\mathcal I)=\{\rho:\rho(\mathcal I)=0\}\), rational-fraction sheaf \(\mathcal U_\rho(\mathcal A)\) in the open-integer-rank topology (\(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong D_{\mathcal A}=\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\)), and conditional projection lattice \(E_{S,C}\) generating \(R_{\mathcal A}\).
3. **`(C3)` Positive-scale-to-rank asymptotic bridge and relative volume finiteness:** The positive-scale family \(\{\mathcal V_\beta\}_{\beta>0}\) (characterized by a single real germ satisfying the three cyclic positivity and boundedness conditions of [C844](../claims/Yin_C_A0844_v1.md#which-germs-occur)) expands as \(\beta\,\mathcal V_\beta(M)=\operatorname{rk}_\tau(M)\,\beta+\mathcal P_\tau(M)+o(1)\) while keeping two-scale relative volumes \(V_{E_{S,C}}(G)\) finite throughout \(R_{\mathcal A}\).
4. **`(C4)` Threefold specialization of the upper-triangular defect:** Evaluating \(\Delta_{\mathcal V}(M,N;B)\) on square-zero block extensions simultaneously governs singular normal compressions \(Q_M B P_N\), the right-exact Fox–Kähler cotangent sequence for \(\Omega^1(\mathcal A)\) (across \(L^0(\mathcal M)\), \(L^0(\mathcal M\bar\otimes\mathcal M^{\mathrm{op}})\), and \(\mathcal B(H)/\mathcal F(H)\)), and the first-order scalar-derivation maximality test \(\Delta_\rho(X,X;\partial X)=0\) detecting \(\mathrm dF(G)\).
5. **`(C5)` Choquet commutative recovery and algebra-change functoriality:** Commutative and central subalgebras recover Gelfand spectral measures, primary decompositions, and curve elementary divisors; trace-preserving inclusions restrict faithfully, injective-endomorphism ascending extensions satisfy two-window monotonicity ([C836](../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows)), and graphs of tracial algebras satisfy reduced path laws under the algebraic image qualification ([C839](../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law)) and compatible Sylvester comparisons ([L144](Yin_L_A0144_v1.md)–[L145](Yin_L_A0145_v1.md)).

### Established milestone clusters versus next-stage open milestones

The completed arguments in `C832`–`C1058` establish five durable theorem clusters: (I) single-germ reconstruction, \(R_{\mathcal A}\) relative volumes, and symmetric scaling-HNN resolution (`C832`, `C836`–`C839`, `C844`); (II) commutative/factorial localization, unstarred-polynomial measure continuity for affiliated spectral integration, scale-zero eigenvalue potential order \(U_\lambda\le U_\mu\), and pointwise-to-uniform moving-coefficient upgrades (`C847`–`C851`, `C859`–`C881`, `C947`–`C961`, `C972`–`C974`); (III) quiver splitting, central primary decomposition, regular-curve elementary divisors, and divergent-logarithm projective-line product formulas (`C998`, `C1015`, `C1034`–`C1039`, `C1050`–`C1053`, `C1058`); (IV) first-order scalar-derivation maximality \(J\rho=\rho\) and equality of the kernel bilinear pairing and finite-rank commutator-cycle lifting obstruction with \(\mathbb C\cdot\mathrm dF(G)\) (`C1046`–`C1049`, `C1054`–`C1057`); and (V) fixed-alphabet covariance non-identifiability, bounded-observation fractional extreme amalgam separation, and two-tensor positive-scale canonical-trace recognition (`C834`–`C835`, `C840`, `C846`).

Three open structural milestones guide subsequent theory and strategy allocation:
- **`(N1)` Comultiplication-balanced rank rigidity ([Yin_S_A0099](../strategies/Yin_S_A0099.md#route)):** Couple the coarse-versus-diagonal comultiplication identity \(\mathcal V_\beta^{\mathrm{coarse}}=\mathcal V_\beta^{\mathrm{diag}}\) of [C840](../claims/Yin_C_A0840_v1.md#decision-reviewed-trace-test) and integer operator-rank quantization in \(\mathcal F(\ell^2(G))\) ([C1057](../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation)) with the first-order scalar-derivation equation \(\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)=0\).
- **`(N2)` Two-sided Fox–Sylvester unit-circle elimination and regular-closure kernel transport ([Yin_S_A0069](../strategies/Yin_S_A0069.md#route), [Yin_S_A0052](../strategies/Yin_S_A0052.md#route), [Yin_S_A0014](../strategies/Yin_S_A0014.md#route)):** Extend the \(\mathrm{BS}(1,2)\) finite-rank versus affiliated Fox comparison (`C842`–`C843`) and singular-inverse kernel transport (`L127`) to general finite presentations and benign HNN towers over nonamenable free edges.
- **`(N3)` Conditional submodular height inequalities on group relations and free extensions ([Yin_S_A0042](../strategies/Yin_S_A0042.md#route), [Yin_S_A0049](../strategies/Yin_S_A0049.md#route), [Yin_S_A0053](../strategies/Yin_S_A0053.md#route)):** Apply Proposition 1(1)'s exact conditional submodularity \(\mathcal V_\beta(C\mid S)=\mathcal V_\beta(C(I+e^{2\beta}S^*S)^{-1/2})\) and operator-coefficient free-mixture minima (`C874 v2`) to bounded-row-sum (\(\le 3\)) group-ring pencils and free extensions \(G*\mathbb Z\).

### Four graded real-problem touchstones (`T1`–`T4`)

1. **Touchstone `T1` (Algebraicity of the minimal group rank field without \(D(G)\)):** Decide whether \(\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)=0\) (equivalently \(F(G)\subseteq\overline{\mathbb Q}\), or nearby algebraic-parameter Hilbert-vector approximation in `C1055`) holds across finitely generated or finitely presented torsion-free groups ([Yin_S_A0024](../strategies/Yin_S_A0024.md#route), [Yin_S_A0099](../strategies/Yin_S_A0099.md#route)).
2. **Touchstone `T2` (First critical benign edge of Chiodo's universal finitely presented tower \(U\)):** Since \(U\hookrightarrow V_*\) is already filtration-preserving ([C561](../claims/Yin_C_A0561_v1.md#the-subgroup-filtrations)), locate the first stage \((G_{j_*},C_{j_*})\) of the finite Higman–Chiodo HNN/amalgam tower for \(U\) ([C413](../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words)) escaping sofic and locally indicable edge descent and test \(D_{G_{j_*}}\cap U_{C_{j_*}}\stackrel{?}{=}D_{C_{j_*}}\) via \(\mathcal V_\beta(C\mid S)\) and \(\Delta_{\mathcal V}\) ([Yin_S_A0014](../strategies/Yin_S_A0014.md#route), [Yin_S_A0069](../strategies/Yin_S_A0069.md#route)).
3. **Touchstone `T3` (Free-extension determinant permanence \(D(G)\stackrel{?}{\Longrightarrow}D(G*\mathbb Z)\) and row-sum-\(\le 3\) linear lower bounds):** Test whether `(S4)` conditional submodularity supplies the missing \(\frac{n}{2}H(\rho)\) binary-entropy term of `C692` on \(G*\mathbb Z\) ([Yin_S_A0042](../strategies/Yin_S_A0042.md#route)) and a uniform \(-C\|T\|_{\ell^1}\) subleading bound on row-sum-\(\le 3\) invertible pencils of `C773` ([Yin_S_A0049](../strategies/Yin_S_A0049.md#route)).
4. **Touchstone `T4` (Rank-one right-commutator boundary exclusion on \(\mathcal S_{\mathrm{fa}}(G)\) and \(V_*\)):** Combine `C1057`'s ordinary-rank-preserving bounded \(*\)-regular approximation of \(\sum_{s\in S}[\rho_s,T_s]=F\) over \(\overline{F(G)}\) with comultiplication diagonal symmetry (`C840`, `L131`) and the amenable \(C^*_r(G)\)-assembly pinch to test exclusion of rank-one outputs \(F=\xi\otimes\bar\eta\) on non-elementary amenable torsion-free \(\mathcal S_{\mathrm{fa}}(G)\) groups and \(V_*\) ([Yin_S_A0010](../strategies/Yin_S_A0010.md#route), [Yin_S_A0013](../strategies/Yin_S_A0013.md#route), [Yin_S_A0072](../strategies/Yin_S_A0072.md#route), [Yin_S_A0099](../strategies/Yin_S_A0099.md#route)).
