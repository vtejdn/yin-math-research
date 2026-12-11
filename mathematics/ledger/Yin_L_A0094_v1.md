---
author: Yin
---

# Semifir comparison, bounded diffuse-unitary layer linearization, and amenable C*-assembly spectral connectedness

This bounded synthesis and derivation record was developed for Yin on 11 December 2026 during user-directed discussion of [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract), while all local task execution runs remain stopped.
It records three self-checked mathematical analyses together with the associated literature search summary: a comparison between the abstract semifir localization of `FSP26` and the affiliated division closure of the scaling HNN extension, a bounded diffuse-unitary additive matrix linearization of the inverse-layer inductive step in `C347`, and $C^*$-assembly bounds and spectral connectedness on torsion-free amenable groups.
None of the newly derived arguments below have received independent review, and the nine newly registered external works in Section 4 are uninspected bibliographic leads rather than audited proof inputs.

<a id="abstract-semifir-versus-affiliated-closure"></a>
## Abstract HNN semifir localization versus the affiliated division closure of the scaling extension

Fix the scaling HNN group from [L88 v2](Yin_L_A0088_v2.md#scope) and [C382 v1](../claims/Yin_C_A0382_v1.md#statement):
\[
 V:=\Gamma(3)\le\mathrm{SL}_3(\mathbb Z),
 \qquad b:=I+3E_{12},
 \qquad G_{\mathrm{sc}}:=\langle V,t\mid t^{-1}bt=b^2\rangle.
\]
Write \(N_J:=\mathcal N(J)\), \(U_J:=L^0(N_J)\), and \(D_J:=\operatorname{Div}_{U_J}(\mathbb CJ)\) for a discrete group \(J\).
By [L01 v2](Yin_L_A0001_v2.md#consequences-in-the-actual-regular-representation), \(D_V\) is a division ring.
Put \(F:=\mathbb C(b)\subset D_V\), and let \(\theta:F\xrightarrow{\sim}\mathbb C(b^2)\subset D_V\) be the isomorphism \(f(b)\mapsto f(b^2)\).
As inspected in [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#normal-form-and-semifir-chain), `FSP26` embeds \(\mathbb C[G_{\mathrm{sc}}]\) into an abstract division ring \(E_{\mathrm{univ}}\) in two stages: first, Proposition 3.9 and Theorem 3.10 build the universal HNN ring \(\mathcal S:=D_V*_{F,\theta}t^{\pm 1}\), which is a semifir; second, universal localization of all \(\mathcal S\)-full matrices \(\Sigma_{\mathrm{full}}\) yields the epic division ring \(E_{\mathrm{univ}}:=\mathcal S_{\Sigma_{\mathrm{full}}}\).
Recall that a matrix \(A\in M_{m,n}(\mathcal S)\) has inner rank \(\rho_{\mathcal S}(A)=r\) if \(r\) is minimal such that \(A=PQ\) with \(P\in M_{m,r}(\mathcal S)\) and \(Q\in M_{r,n}(\mathcal S)\), and an \(n\)-square matrix \(A\) is \(\mathcal S\)-full when \(\rho_{\mathcal S}(A)=n\).

### Canonical bridge homomorphism and one-sided rank inequality

Because the canonical subgroup inclusion embeds \(N_V\subseteq N_{G_{\mathrm{sc}}}\) and \(U_V\subseteq U_{G_{\mathrm{sc}}}\) as trace-preserving \(*\)-subalgebras, the division closure \(D_V\) lies inside \(D_{G_{\mathrm{sc}}}\subseteq U_{G_{\mathrm{sc}}}\).
Conjugation by the regular unitary \(\lambda_{G_{\mathrm{sc}}}(t)\) implements a trace-preserving \(*\)-isomorphism \(N_{\langle b\rangle}\xrightarrow{\sim} N_{\langle b^2\rangle}\) sending \(b\) to \(b^2\).
Its continuous extension to \(L^0\) sends \(f(b)\in F\) to \(t^{-1}f(b)t=f(b^2)=\theta(f(b))\) inside \(U_{G_{\mathrm{sc}}}\).
By the universal property of the HNN ring \(\mathcal S\), there exists a unique unital ring homomorphism
\[
 \Phi:\mathcal S=D_V*_{F,\theta}t^{\pm 1}\longrightarrow D_{G_{\mathrm{sc}}}\subseteq U_{G_{\mathrm{sc}}}
\]
acting as the inclusion on \(D_V\) and sending \(t\) to \(\lambda_{G_{\mathrm{sc}}}(t)\).
Since \(D_V^*=D_V\) and \(\lambda_{G_{\mathrm{sc}}}(t)^*=\lambda_{G_{\mathrm{sc}}}(t)^{-1}\), the image \(\Phi(\mathcal S)\) is a unital \(*\)-subring of \(D_{G_{\mathrm{sc}}}\) containing \(\mathbb C[G_{\mathrm{sc}}]\) and \(D_V\), so
\[
 \operatorname{Div}_{U_{G_{\mathrm{sc}}}}(\Phi(\mathcal S))=D_{G_{\mathrm{sc}}}.
\]

By the positive Gram elimination identity \(A^{-1}=(A^*A)^{-1}A^*\) and iterative positive Schur elimination in any division-closed \(*\)-subring of \(U_{G_{\mathrm{sc}}}\) ([C132](../claims/Yin_C_A0132_v1.md#argument)), \(D_{G_{\mathrm{sc}}}\) coincides with the matrix rational closure of \(\Phi(\mathcal S)\) in \(U_{G_{\mathrm{sc}}}\).
Every element of \(D_{G_{\mathrm{sc}}}\) therefore appears as an entry of \(\Phi(A)^{-1}\) for some square matrix \(A\) over \(\mathcal S\) whose image \(\Phi(A)\) is invertible in \(M_n(U_{G_{\mathrm{sc}}})\).
Furthermore, let \(\operatorname{rk}_{G_{\mathrm{sc}}}\) be the unnormalized regular Sylvester matrix rank function on \(U_{G_{\mathrm{sc}}}\), as in [JZ19-U001](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
For any inner-rank factorization \(A=PQ\) with \(P\in M_{m,r}(\mathcal S)\), \(Q\in M_{r,n}(\mathcal S)\), and \(r=\rho_{\mathcal S}(A)\), applying \(\Phi\) gives \(\Phi(A)=\Phi(P)\Phi(Q)\).
Using \(\overline{\operatorname{im}\Phi(A)}\subseteq\overline{\operatorname{im}\Phi(P)}\) in \(\ell^2(G_{\mathrm{sc}})^m\) and \(\operatorname{rk}_{G_{\mathrm{sc}}}(\Phi(P))\le r\) yields the universal one-sided inequality
\[
 \operatorname{rk}_{G_{\mathrm{sc}}}(\Phi(A))\le\rho_{\mathcal S}(A)=\operatorname{rk}_{E_{\mathrm{univ}}}(A)
 \qquad\bigl(A\in M_{m,n}(\mathcal S)\bigr).
 \tag{1}
\]
The second equality \(\rho_{\mathcal S}(A)=\operatorname{rk}_{E_{\mathrm{univ}}}(A)\) comes from standard semifir localization theory (`Coh06`, Chapter 7, not independently audited in [Coh06-U001](../audits/literature/Coh06/Yin_U001.md)).

### Two analytical gaps and the localization threshold

Let \(\Sigma_{\mathrm{reg}}:=\bigcup_{n\ge 1}\{A\in M_n(\mathcal S):\Phi(A)\in\mathrm{GL}_n(U_{G_{\mathrm{sc}}})\}\).
By inequality (1), every \(A\in\Sigma_{\mathrm{reg}}\cap M_n(\mathcal S)\) satisfies \(n=\operatorname{rk}_{G_{\mathrm{sc}}}(\Phi(A))\le\rho_{\mathcal S}(A)\le n\), so \(\Sigma_{\mathrm{reg}}\subseteq\Sigma_{\mathrm{full}}\).
Two analytical gaps separate \(E_{\mathrm{univ}}\) from \(D_{G_{\mathrm{sc}}}\).

- First, injectivity \(\ker\Phi=0\) requires an analytic Britton-type independence in \(U_{G_{\mathrm{sc}}}\).
  At the shortest nonconstant length, [C382 v1](../claims/Yin_C_A0382_v1.md#statement) shows that two-term injectivity of \(\mu:D_V\otimes_F{}_\theta D_V\to U_{G_{\mathrm{sc}}}\) is already equivalent to \(D_V\cap U_{\langle b\rangle}=F\) inside \(U_{\langle b\rangle}\) when intersected with \(tD_Vt^{-1}\), namely \(\{f(b)\in U_{\langle b\rangle}:f(b),f(b^2)\in D_V\}=\mathbb C(b)\).
  Because of the Heisenberg commutator \([c,z]=b^3\) in \(V\) ([C382 v2](../claims/Yin_C_A0382_v2.md#statement)), first-order cyclic characters vanish on \(\langle b^3\rangle\), and [C382 v7](../claims/Yin_C_A0382_v7.md#statement) constructs three conjugates of \(u=I+3E_{21}\) generating \(b^{3^{15}}\), breaking simple subgroup-separation extraction.
- Second, equality \(E_{\mathrm{univ}}\cong D_{G_{\mathrm{sc}}}\) via \(\Phi\) holds if and only if \(\Sigma_{\mathrm{reg}}=\Sigma_{\mathrm{full}}\).
  Indeed, if every \(A\in\Sigma_{\mathrm{full}}\) satisfies \(\Phi(A)\in\mathrm{GL}_n(U_{G_{\mathrm{sc}}})\), the universal property of \(E_{\mathrm{univ}}=\mathcal S_{\Sigma_{\mathrm{full}}}\) extends \(\Phi\) to a unital ring homomorphism \(\widetilde\Phi:E_{\mathrm{univ}}\to D_{G_{\mathrm{sc}}}\); since \(E_{\mathrm{univ}}\) is a division ring and \(D_{G_{\mathrm{sc}}}\ne 0\), \(\widetilde\Phi\) is injective, and its image is a division subring containing \(\Phi(\mathcal S)\) and hence equal to \(D_{G_{\mathrm{sc}}}\).
  Conversely, if an isomorphism \(\widetilde\Phi:E_{\mathrm{univ}}\xrightarrow{\sim} D_{G_{\mathrm{sc}}}\) extends \(\Phi\), then every \(A\in\Sigma_{\mathrm{full}}\) becomes invertible in \(D_{G_{\mathrm{sc}}}\subseteq U_{G_{\mathrm{sc}}}\), forcing \(\Sigma_{\mathrm{reg}}=\Sigma_{\mathrm{full}}\) and equality throughout (1).

An analytic-algebraic fusion modeled on `A0003` and `F0001` meets these two gaps at complementary interfaces.
On the first gap \(D_V\cap U_{\langle b\rangle}\stackrel{?}{=}\mathbb C(b)\), any \(u\in D_V\) automatically satisfies the unrestricted right-commutator identity of [C131](../claims/Yin_C_A0131_v1.md#statement) on \(\ell^2(V)\) because \(D_V\) is already a division ring, while restriction to \(\langle b\rangle\) connects to the finite-rank Hardy defect test of [C120](../claims/Yin_C_A0120_v1.md#proof-of-the-cyclic-criterion) and [L69](Yin_L_A0069_v1.md#first-priority-for-all-matrix-sizes).
On the second gap, because \(D_V\) is a division ring inside \(U_V\), the Bass--Serre tree 1-cocycle derivation \(d_{\mathcal T}:\Phi(\mathcal S)\to U_{G_{\mathrm{sc}}}\otimes_{U_{\langle b\rangle}}U_{G_{\mathrm{sc}}}\) (with \(d_{\mathcal T}(D_V)=0\) and \(d_{\mathcal T}(t)=1\otimes t\), cf. `PT11`) is well-defined on \(\Phi(\mathcal S)\) modulo \(\ker\Phi\), separating infinite \(\ell^2\)-kernel supports across tree edges when paired with operator-valued free/relative dual tools over \(N_{\langle b\rangle}\).

<a id="bounded-additive-linearization-of-the-inverse-layer"></a>
## Bounded diffuse-unitary additive linearization of the scalar inverse-layer step

Recall the exact hypotheses of the layer criterion in [C347 v4](../claims/Yin_C_A0347_v4.md#statement), [C347 v6](../claims/Yin_C_A0347_v6.md#statement), and [C347 v7](../claims/Yin_C_A0347_v7.md#statement).
Let \(G\) be a torsion-free discrete group satisfying the integral determinant property: for every square matrix \(B\) over \(\mathbb ZG\), its unnormalized omitted-zero logarithmic determinant \(\mathcal P(B)\) is nonnegative (established for all sofic groups).
Set \(D_0:=\overline{\mathbb Q}G\subset U_G:=L^0(\mathcal N(G))\), and inductively let \(D_{j+1}\) be the unital \(\overline{\mathbb Q}\)-subalgebra of \(U_G\) generated by \(D_j\) together with \(\{s^{-1}:s\in D_j\cap U_G^\times\}\).
For a fixed layer \(j\ge 0\), assume the inductive hypothesis \((I_j)\): every nonzero scalar in \(D_j\) is an affiliated unit in \(U_G\).
By [C347 v4](../claims/Yin_C_A0347_v4.md#statement) and [C347 v7](../claims/Yin_C_A0347_v7.md#statement), every square matrix over \(D_{j+1}\) lies in the Haagerup--Schultz logarithmic class \(\mathcal M^\Delta\) with no transcendental Brown atoms, \((I_j)\) is equivalent to atomlessness of every nonconstant \(Y\in D_j\setminus\overline{\mathbb Q}\), and a single monomial \(a_0 s_1^{-1} a_1\cdots s_m^{-1} a_m\) with nonzero \(a_i,s_i\in D_j\) already lies in \(U_G^\times\).

At the scalar level, products \(s_1^{-1} a s_2^{-1}\) cannot in general be rewritten as sums of single \(D_j\)-inverses when \(G\) contains \(F_2\) and the right Ore condition fails ([Lin06-U001](../audits/literature/Lin06/Yin_U001.md#free-subgroup-obstruction)).
At the matrix level, however, passing from layer \(j\) to \(j+1\) linearizes completely into a bounded affine matrix sum of diffuse unitaries.

### Proposition (Bounded additive linearization of layer \(j+1\))

Assume \((I_j)\).
For every scalar \(Y\in D_{j+1}\), there exist integers \(N\ge 1\) and \(m\ge 0\), algebraic constant matrices \(A_0\in M_{N+1}(\overline{\mathbb Q})\) and \(C_1,\ldots,C_m\in M_{N+1}(\overline{\mathbb Q})\) of rank one, and elements \(x_1,\ldots,x_m\in D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q}\) such that the bounded Cayley unitaries
\[
 U_r:=(x_r-\mathrm i)(x_r+\mathrm i)^{-1}=1-2\mathrm i(x_r+\mathrm i)^{-1}\in D_{j+1}\cap\mathcal U(\mathcal N(G))
 \qquad(1\le r\le m)
\]
each have atomless spectral measure on \(\mathbb T\), and the bounded matrix
\[
 \widetilde M_Y:=A_0+\sum_{r=1}^m C_r\otimes U_r\in M_{N+1}(\mathcal N(G))
\]
satisfies
\[
 \dim_{\mathcal N(G)}\ker_{\ell^2}Y
 =\dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde M_Y
 =\tfrac{1}{2}\dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde H_Y,
 \qquad
 \widetilde H_Y:=\begin{pmatrix}0&\widetilde M_Y\\\widetilde M_Y^*&0\end{pmatrix}\in M_{2(N+1)}(\mathcal N(G))_{\mathrm{sa}}.
 \tag{2}
\]

*Proof.*
First, each \(D_j\) is stable under adjoints by induction on inverse gates ([C347 v4](../claims/Yin_C_A0347_v4.md#actual-eigenvectors-and-the-layer-criterion)).
For any \(0\ne s\in D_j\), \(s^{-1}=(s^*s)^{-1}s^*\), where \(s^*s\in D_j^{\mathrm{sa}}\setminus\{0\}\), and every \(z\in D_j\) splits as \(\tfrac{1}{2}(z+z^*)+\mathrm i\tfrac{1}{2\mathrm i}(z-z^*)\) over \(\overline{\mathbb Q}\).
Hence \(D_{j+1}\) is generated as a \(\overline{\mathbb Q}\)-algebra (using only addition and multiplication) by \(D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q}\) together with \(\{x^{-1}:x\in D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q}\}\).

Call a triple \((u,Q,v)\) with \(u\in\overline{\mathbb Q}^{1\times N}\), \(v\in\overline{\mathbb Q}^{N\times 1}\), and \(Q\in M_N(D_j)\) upper-triangular a layer-\(j\) descriptor of \(Y\) if \(Q\) has diagonal entries in \(\{1\}\cup(D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q})\), \(Y=uQ^{-1}v\) in \(U_G\), and every row of the bordered matrix \(M=\left(\begin{smallmatrix}Q&v\\ u&0\end{smallmatrix}\right)\in M_{N+1}(D_j)\) contains at most one entry outside \(\overline{\mathbb Q}\) while all remaining entries lie in \(\overline{\mathbb Q}\).
Each diagonal entry of \(Q\) is nonzero by definition and therefore invertible in \(U_G\) by \((I_j)\), so \(Q\in\mathrm{GL}_N(U_G)\).
Every generator admits a descriptor:
- for \(c\in\overline{\mathbb Q}\), take \(u=(c)\), \(Q=(1)\), \(v=(1)\);
- for \(x\in D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q}\), take \(u=(1,0)\), \(Q=\left(\begin{smallmatrix}1&-x\\0&1\end{smallmatrix}\right)\), \(v=(0,1)^{\mathsf T}\);
- for \(x^{-1}\) with \(x\in D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q}\), take \(u=(1)\), \(Q=(x)\), \(v=(1)\).

Given descriptors \((u_1,Q_1,v_1)\) for \(Y_1\) and \((u_2,Q_2,v_2)\) for \(Y_2\), the sum \(Y_1+Y_2\) has descriptor \(\bigl((u_1,u_2),\operatorname{diag}(Q_1,Q_2),(v_1^{\mathsf T},v_2^{\mathsf T})^{\mathsf T}\bigr)\), and the product \(Y_1Y_2\) has descriptor
\[
 u=\begin{pmatrix}u_1&0\end{pmatrix},
 \qquad Q=\begin{pmatrix}Q_1&-v_1 u_2\\ 0&Q_2\end{pmatrix},
 \qquad v=\begin{pmatrix}0\\ v_2\end{pmatrix},
\]
because \(Q\) remains upper-triangular and \(u Q^{-1}v=u_1 Q_1^{-1}v_1 u_2 Q_2^{-1}v_2=Y_1Y_2\).
Since \(v_1 u_2\) has entries in \(\overline{\mathbb Q}\), every row of the new bordered matrix \(M\) still contains at most one entry outside \(\overline{\mathbb Q}\).
By induction on the polynomial expression in the generators, every \(Y\in D_{j+1}\) admits a layer-\(j\) descriptor \((u,Q,v)\) with bordered matrix \(M_Y=\left(\begin{smallmatrix}Q&v\\ u&0\end{smallmatrix}\right)\in M_{N+1}(D_j)\).

Next, for every \(x_r\in D_j^{\mathrm{sa}}\setminus\overline{\mathbb Q}\) appearing in row \(i_r\) of \(M_Y\) (\(1\le r\le m\)), \(x_r\) is selfadjoint in \(U_G\), so \(\|(x_r+\mathrm i)^{-1}\|\le 1\) and the Cayley transform \(U_r=(x_r-\mathrm i)(x_r+\mathrm i)^{-1}\) is a bounded unitary in \(D_{j+1}\).
Because \(x_r\) has atomless spectral measure on \(\mathbb R\) by \((I_j)\) and [C347 v4](../claims/Yin_C_A0347_v4.md#statement), and the Cayley bijection \(t\mapsto(t-\mathrm i)(t+\mathrm i)^{-1}\) is a Borel homeomorphism \(\mathbb R\to\mathbb T\setminus\{1\}\), the spectral measure of \(U_r\) on \(\mathbb T\) is atomless.
Let \(L_Y=\operatorname{diag}(d_1,\ldots,d_{N+1})\in\mathrm{GL}_{N+1}(\mathcal N(G))\), where \(d_i=(x_r+\mathrm i)^{-1}\) on row \(i=i_r\) and \(d_i=1\) on rows with only \(\overline{\mathbb Q}\)-entries.
Since \((x_r+\mathrm i)^{-1}=\tfrac{1}{2\mathrm i}(1-U_r)\) and \((x_r+\mathrm i)^{-1}x_r=\tfrac{1}{2}(1+U_r)\), each entry of row \(i_r\) in \(\widetilde M_Y:=L_Y M_Y\) is an algebraic affine linear combination of \(1\) and \(U_r\) with \(\overline{\mathbb Q}\)-coefficients.
Collecting the constant terms into \(A_0\) and placing the \(U_r\)-coefficients of row \(i_r\) into the rank-one matrix \(C_r\) yields \(\widetilde M_Y=A_0+\sum_{r=1}^m C_r\otimes U_r\in M_{N+1}(\mathcal N(G))\).

Finally, in the regular matrix algebra \(M_{N+1}(U_G)\), bordered Schur elimination gives
\[
 \widetilde M_Y
 =L_Y
  \begin{pmatrix}I_N&0\\ uQ^{-1}&1\end{pmatrix}
  \begin{pmatrix}Q&0\\ 0&-Y\end{pmatrix}
  \begin{pmatrix}I_N&Q^{-1}v\\ 0&1\end{pmatrix},
\]
where \(L_Y\) and both triangular shears belong to \(\mathrm{GL}_{N+1}(U_G)\).
Because multiplication by invertible matrices in \(M_{N+1}(U_G)\) preserves the Sylvester rank \(\operatorname{rk}_G\) ([JZ19-U001](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions)) and \(\operatorname{rk}_G(Q)=N\), we obtain
\[
 \dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde M_Y
 =(N+1)-\operatorname{rk}_G(\widetilde M_Y)
 =(N+1)-(N+\operatorname{rk}_G(Y))
 =\dim_{\mathcal N(G)}\ker_{\ell^2}Y,
\]
and doubling with \(\widetilde H_Y\) gives \(\dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde H_Y=2\dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde M_Y\), completing (2).
\(\square\)

Thus $(I_j)\Rightarrow(I_{j+1})$ reduces completely to showing \(\mu_{\widetilde H_Y}(\{0\})=0\) for bounded selfadjoint matrix-valued affine sums of diffuse unitaries \(U_r\), provided \(Y\notin\overline{\mathbb Q}\).
Two caveats govern any operator-valued probabilistic attack on \(\widetilde H_Y\): first, every matrix summand \(C_r\otimes U_r\) is supported on a single row \(i_r\) and therefore has structural matrix kernel of trace \(N\); second, in non-free groups the unitaries \(U_1,\ldots,U_m\) are only diffuse marginally and share ambient group relations rather than being freely independent.

<a id="bounded-gate-collapse-and-amenable-spectral-connectedness"></a>
## Comparative boundary of the A0003 criteria and C*-assembly consequences on torsion-free amenable groups

The six principal Atiyah equivalences developed under [A0003](../tasks/Yin_T_A0003_v3.md#contract) fall into three structurally distinct classes.
1. **Single-group native commutator exclusion ([C157](../claims/Yin_C_A0157_v1.md#statement)):** for a finitely generated torsion-free group \(G\) with **one fixed** finite marking \(S\), complex strong Atiyah is equivalent to \(\operatorname{im}\partial_S\cap\mathcal R_1(\ell^2(G))=\varnothing\), where \(\partial_S T=\sum_{g\in S}[\rho_g,T_g]\) over finite-rank tuples \(T_g\in\mathcal F(\ell^2(G))\) and \(\mathcal R_1\) denotes complex rank one.
   This is the strongest intrinsic reformulation because it stays inside one fixed group and bounded operators without auxiliary wreath extensions, though \(\ker\partial_S\) is infinite-dimensional whenever \(G\) has relators and \(\sum_g\operatorname{rank}T_g\) is unbounded.
2. **Amenable Ore and group-ring kernel-exhaustion equivalence ([C161](../claims/Yin_C_A0161_v1.md#statement)):** across finitely generated torsion-free amenable groups, strong Atiyah is equivalent to the classical right Ore condition for \(\mathbb CG\cap U_G^\times\) in \(\mathbb CG\), and also to exhausting every rational-projection matrix kernel by finite \(\mathbb CG\)-columns.
   This pins down the exact gap between `A0003` (exhaustion by \(D_G\)-columns) and `A0001` (exhaustion by \(\mathbb CG\)-columns), though passing \(K\mapsto K\wr\mathbb Z\) already breaks the Ore condition whenever a nonunit \(a\in\mathbb CK\) has fractional rank \(\theta\in(0,1)\).
3. **Wreath-amplified class equivalences ([C136](../claims/Yin_C_A0136_v1.md#statement), [C192](../claims/Yin_C_A0192_v1.md#statement), [C146](../claims/Yin_C_A0146_v1.md#statement), [C164](../claims/Yin_C_A0164_v1.md#statement)):** cyclic interval stabilization, least-coset finite attainment on square units, surjectivity of formal Laurent evaluation \(\Phi_G:S_G\to D_{G\times\mathbb Z}\), and algebraic/integer maximal-rank parameter attainment for \(\mathbb ZG\)-pencils \(A+zB\).
   All four require wreath amplification \(K\mapsto K\wr\mathbb Z\) or \(K^3\wr\mathbb Z\) for the converse implication and therefore do not preserve individual groups; however, [C164](../claims/Yin_C_A0164_v1.md#statement) provides a sharp refutation/rigidity target because any amenable failure produces an integer pencil \(A+zB\) over \(\mathbb Z[(K^3)\wr\mathbb Z]\) whose rank drops at every \(z\in\overline{\mathbb Q}\) and attains its maximum exclusively on \(\mathbb C\setminus\overline{\mathbb Q}\).

### Proposition (Bounded-gate collapse, norm gap, and spectral connectedness on torsion-free amenable groups)

Let \(G\) be a torsion-free amenable discrete group with reduced group \(C^*\)-algebra \(C^*_r(G)\subset\mathcal N(G)\), and let \(\mathcal D_{\mathrm{bdd}}(G):=\operatorname{Div}_{C^*_r(G)}(\mathbb CG)\subseteq D_G\cap C^*_r(G)\) be the subalgebra obtained by closing \(\mathbb CG\) under bounded inverses in \(C^*_r(G)\).
Then the following hold.

1. Every idempotent \(E^2=E\in M_n(C^*_r(G))\) has integer matrix trace \((\operatorname{Tr}_n\otimes\tau)(E)\in\mathbb Z_{\ge 0}\); in particular, \(C^*_r(G)\) and \(\mathcal D_{\mathrm{bdd}}(G)\) contain no nontrivial idempotents.
   Every scalar \(y\in\mathcal D_{\mathrm{bdd}}(G)\) admits a finite realization \(y=uQ^{-1}v\) over \(\mathbb CG\) with \(Q\in\mathrm{GL}_N(C^*_r(G))\), and conversely if the kernel projection \(p_{\ker a}\) of \(0\ne a\in\mathbb CG\) lies in \(\mathcal D_{\mathrm{bdd}}(G)\) (or \(C^*_r(G)\)), then \(p_{\ker a}=0\).
2. For every nontrivial orthogonal projection \(p\in\mathcal N(G)\) with \(0<\tau(p)<1\),
   \[
    \operatorname{dist}_{\|\cdot\|}(p,C^*_r(G))=\tfrac{1}{2}.
    \tag{3}
   \]
3. For every nonzero square-zero element \(D\in\mathbb CG\) (\(D^2=0\)), setting \(B:=D^*D\) and \(C:=DD^*\), the spectra and spectral measures satisfy
   \[
    \sigma(B)=\sigma(C)=\bigl[0,\|D\|^2\bigr],
    \qquad
    \sigma([D,D^*])=\bigl[-\|D\|^2,\|D\|^2\bigr],
    \qquad
    \operatorname{supp}(\nu_B)=\operatorname{supp}(\mu_D)=\bigl[0,\|D\|^2\bigr],
    \tag{4}
   \]
   where \(\nu_B(A):=\tau(\mathbf 1_A(B))\) and \(d\mu_D(t)=t\,d\nu_B(t)\) as in [C378 v2](../claims/Yin_C_A0378_v2.md#statement).

*Proof.*
First, any finite matrix \(E\in M_n(C^*_r(G))\) is a norm limit of matrices over \(\mathbb CG\), so its entries lie in \(C^*_r(G_0)\) for a countable (even finitely generated) subgroup \(G_0\le G\), which is again torsion-free and amenable, with trace-preserving isometric inclusion \(C^*_r(G_0)\hookrightarrow C^*_r(G)\).
In \(M_n(C^*_r(G_0))\), let \(E^2=E\) and set \(Z:=I_n+(E-E^*)(E-E^*)^*=I_n-(E-E^*)^2\ge I_n\), which is invertible in \(M_n(C^*_r(G_0))\).
Expanding \((E-E^*)^2=E+E^*-EE^*-E^*E\) and using \(E^2=E\) gives \(EZ=EE^*E=ZE\), so \(Z^{-1}\) commutes with \(E\) and \(E^*\).
Defining \(Q:=EE^*Z^{-1}\in M_n(C^*_r(G_0))\), we have \(Q^*=Q\), \(EQ=Q\), \(QE=E\), and \(Q^2=EE^*EE^*Z^{-2}=ZEE^*Z^{-2}=Q\), so \(Q\) is an orthogonal projection with \((Q-E)^2=0\).
Hence \(S:=I_n+Q-E\) is invertible in \(M_n(C^*_r(G_0))\) with \(S^{-1}=I_n-(Q-E)\) and \(S^{-1}ES=Q\), giving \((\operatorname{Tr}_n\otimes\tau)(E)=(\operatorname{Tr}_n\otimes\tau)(Q)=\kappa([Q])\).
By [HK97-U001](../audits/literature/HK97/Yin_U001.md#amenable-assembly) and [BCM04-U001](../audits/literature/BCM04/Yin_U001.md#assembly-trace), \(\kappa(K_0(C^*_r(G_0)))\subseteq\mathbb Z\), so \((\operatorname{Tr}_n\otimes\tau)(E)\in\mathbb Z_{\ge 0}\).
For \(n=1\), \(0\le\tau(E)\le 1\) and faithfulness of \(\tau\) force \(E\in\{0,1\}\).
Because \(C^*_r(G)\) is a \(C^*\)-subalgebra of \(\mathcal N(G)\), it is closed under \(*\) and bounded inverses; positive Gram elimination ([C132](../claims/Yin_C_A0132_v1.md#argument)) identifies \(\mathcal D_{\mathrm{bdd}}(G)\) with the entries of inverses of matrices in \(\mathrm{GL}_N(\mathbb CG,C^*_r(G)):=M_N(\mathbb CG)\cap\mathrm{GL}_N(C^*_r(G))\), and any \(p_{\ker a}\in C^*_r(G)\) has trace in \([0,1)\cap\mathbb Z=\{0\}\).
Thus every hypothetical rational recovery in \(D_G\) of a nontrivial scalar kernel projection must invoke an unbounded zero-gap pivot (compare the final unbounded Gram gate in [C379 v2](../claims/Yin_C_A0379_v2.md#statement)).

For part 2, \(\|p-\tfrac{1}{2}I\|=\tfrac{1}{2}\) whenever \(0\ne p\ne I\), giving the upper bound.
Suppose toward contradiction that \(\|p-x\|<\tfrac{1}{2}\) for some \(x\in C^*_r(G)\).
Replacing \(x\) by \(\tfrac{1}{2}(x+x^*)\) and approximating in norm by a selfadjoint element of \(\mathbb CG\) yields a finitely generated torsion-free amenable subgroup \(G_0\le G\) and \(y=y^*\in C^*_r(G_0)\) with \(\delta:=\|p-y\|<\tfrac{1}{2}\).
Because \(\sigma(p)=\{0,1\}\), every real \(\lambda\) with \(\operatorname{dist}(\lambda,\{0,1\})>\delta\) has \(\|(p-\lambda)^{-1}(y-p)\|<1\), so \(y-\lambda\) is invertible in \(\mathcal N(G)\) and hence in \(C^*_r(G_0)\).
Thus \(\sigma(y)\subseteq[-\delta,\delta]\cup[1-\delta,1+\delta]\), so \(q:=\mathbf 1_{[1-\delta,\infty)}(y)\in C^*_r(G_0)\) is a continuous functional calculus projection satisfying \(\|y-q\|\le\delta\), whence \(\|p-q\|\le\|p-y\|+\|y-q\|\le 2\delta<1\).
Setting \(T:=qp+(1-q)(1-p)\in\mathcal N(G)\) gives \(T^*T=I-p(p-q)^2p-(1-p)(p-q)^2(1-p)\ge(1-\|p-q\|^2)I>0\) and symmetrically \(TT^*>0\), so \(T\) is invertible with \(Tp=qT\) and \(\tau(q)=\tau(p)\in(0,1)\), contradicting part 1.

For part 3, let \(0\ne D\in\mathbb CG\) satisfy \(D^2=0\), set \(p_+:=\mathbf 1_{(0,\infty)}(B)\) and \(q_+:=\mathbf 1_{(0,\infty)}(C)\), and let \(G_0\le G\) be the finitely generated subgroup generated by \(\operatorname{supp}(D)\).
Since \(D^2=0\), \(\overline{\operatorname{im}D}=q_+\ell^2(G)\subseteq\ker D=(1-p_+)\ell^2(G)\), so \(p_+q_+=0\), while polar decomposition of \(D\) gives \(p_+\sim q_+\) in \(\mathcal N(G)\) and hence \(0<\tau(p_+)=\tau(q_+)\le\tfrac{1}{2}\).
If there existed \(c\in(0,\|D\|^2)\setminus\sigma(B)\), then \(\sigma(B)=\sigma_{C^*_r(G_0)}(B)\) would place the nonzero continuous functional calculus projection \(P_c:=\mathbf 1_{(c,\infty)}(B)\) inside \(C^*_r(G_0)\), with \(0<\tau(P_c)\le\tau(p_+)\le\tfrac{1}{2}<1\), contradicting part 1.
Because \(\ker B\ne 0\) and \(\|B\|=\|D\|^2\), we obtain \(\sigma(B)=[0,\|D\|^2]\), and since nonzero spectra of \(D^*D\) and \(DD^*\) coincide, \(\sigma(C)=[0,\|D\|^2]\).
Moreover, \(B=p_+Bp_+\) and \(C=q_+Cq_+\) act on mutually orthogonal projections with \(BC=D^*D^2D^*=0=CB\), so \([D,D^*]=C-B\) is the orthogonal sum \(C\oplus(-B)\oplus 0\) on \(q_+\ell^2(G)\oplus p_+\ell^2(G)\oplus(1-p_+-q_+)\ell^2(G)\), giving \(\sigma([D,D^*])=[-\|D\|^2,\|D\|^2]\).
Finally, every open subinterval \((a,b)\subseteq(0,\|D\|^2)\) has \(\nu_B((a,b))>0\) by faithfulness of \(\tau\) and \(\sigma(B)=[0,\|D\|^2]\), so \(\operatorname{supp}(\nu_B)=[0,\|D\|^2]\) and \(d\mu_D(t)=t\,d\nu_B(t)\) gives \(\operatorname{supp}(\mu_D)=[0,\|D\|^2]\).
\(\square\)

Part 3 resolves the zero-accumulation question left open in Assertion 4 of [C378 v2](../claims/Yin_C_A0378_v2.md#statement) for all torsion-free amenable groups.
Together with [C001 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C095 v1](../claims/Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain), and [C164](../claims/Yin_C_A0164_v1.md#a-zero-divisor-with-algebraic-coefficients), any failure of complex strong Atiyah on a torsion-free amenable group yields a nonzero \(D\in\mathcal O_K[G]\) with \(D^2=0\), forcing \(\nu_B\) to be supported on the entire interval \([0,\|D\|^2]\) from the \(C^*\)-assembly side while obeying the uniform Mahler logarithmic bound of [C347 v7](../claims/Yin_C_A0347_v7.md#statement), in particular \(\nu_B((0,s))=O(1/|\log s|)\), near zero and near every algebraic point.
The same proof applies conditionally to countable torsion-free Haagerup groups using `HK01`, whose assembly proof is not separately audited in `mathematics/audits/literature/`.

<a id="external-operator-algebra-and-probability-leads"></a>
## Literature search scope and uninspected external tool leads

- **Question and trigger:** During the 11 December 2026 exploration of the `FSP26` versus \(D_{G_{\mathrm{sc}}}\) gap, the `C347` inductive atomlessness step in non-free settings, and external operator-algebra/probability frameworks complementing [A0003](../tasks/Yin_T_A0003_v3.md#contract), web searches were conducted on 11 December 2026 for external theorems, definitions, and verification metadata in free probability, operator-valued subordination, graph products, noncommutative function theory, and regular rings.
- **Confirmed non-duplicate external leads registered in [references.bib](../literature/references.bib):**
  1. `PT11` (Peterson--Thom, *Group cocycles and the ring of affiliated operators*, *Invent. Math.* 185 (2011), 561--592) for \(L^2\)-cocycles and derivations into \(U_G\otimes_{\mathbb CG} U_G\) connecting to [C131](../claims/Yin_C_A0131_v1.md#statement), [C157](../claims/Yin_C_A0157_v1.md#statement), and the Bass--Serre tree of \(G_{\mathrm{sc}}\).
  2. `Shl00` (Shlyakhtenko, *Free entropy with respect to a completely positive map*, *Amer. J. Math.* 122 (2000), 45--81) for operator-valued / CP-map conjugate variables and Fisher information modulo group relations.
  3. `BMS17` (Belinschi--Mai--Speicher, *Analytic subordination theory of operator-valued free additive convolution and the solution of a general random matrix problem*, *Crelle* 732 (2017), 21--53) for operator-valued Fréchet-analytic subordination and matrix linearization complementing [BBL21-U001](../audits/literature/BBL21/Yin_U001.md#bbl21-u001).
  4. `BV98` (Bercovici--Voiculescu, *Regularity questions for free convolution*, *OTAA* 104 (1998), 37--47) and `Bel08` (Belinschi, *The Lebesgue decomposition of the free additive convolution of two probability distributions*, *PTRF* 142 (2008), 125--150) for scalar free-convolution atom exclusion and Lebesgue regularity.
  5. `SW16` (Speicher--Wysoczański, *Mixtures of classical and free independence*, *Arch. Math.* 107 (2016), 445--453) and `CDH+25` (Charlesworth--de Santiago--Hayes--Jekel--Kunnawalkam Elayavalli--Nelson, *On the structure of graph product von Neumann algebras*, *PRIMS* 61 (2025), 713--762) for non-free mixture and graph-product atom behavior showing that atomic summands persist only along cliques of atomic vertex components.
  6. `KV14` (Kaliuzhnyi-Verbovetskyi--Vinnikov, *Foundations of Free Noncommutative Function Theory*, AMS *MSM* 199, 2014) for noncommutative rational power series and Schur--Herglotz realizations extending [C143](../claims/Yin_C_A0143_v1.md#statement) and [C174](../claims/Yin_C_A0174_v1.md#statement).
  7. `Goo91` (Goodearl, *Von Neumann Regular Rings*, 2nd ed., Krieger, 1991) for rank-metric completions and pseudo-rank functions interfacing with [C133](../claims/Yin_C_A0133_v1.md#statement) and [C158](../claims/Yin_C_A0158_v1.md#statement).
- **Existing repository references reused without re-registration:** [BBL21-U001](../audits/literature/BBL21/Yin_U001.md#bbl21-u001), `BM20`, `MSW17`, `CS16`, `CN21`, `CN25`, `Dab10`, `MSY23`, `KV12`, `Luc02`, `Con63`, `BCM04`, `HK97`, and `HK01`.
- **Inspection limit:** None of the nine newly registered works (`PT11`, `Shl00`, `BMS17`, `BV98`, `Bel08`, `SW16`, `CDH+25`, `KV14`, `Goo91`) have had their originals read or audited in `mathematics/audits/literature/`; they remain bibliographic leads until inspected before any formal proof adoption.
