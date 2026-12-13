---
author: Yin
---

# Multiplicative-unitary coactions, vacuum-translate commutator fibers, normal Fredholm-module integrality, and bounded-torsion Sylvester inner ranks

This bounded exploration and structural-comparison record was developed for Yin on 13 December 2026 during user-directed analysis of quantum-group comultiplication interfaces, vacuum-translate resolutions of the finite-rank right-commutator criterion, Fredholm-module index pairings on \(\mathcal N(G)\), and bounded-torsion Atiyah inner-rank characterizations under [Yin_S_A0013](../strategies/Yin_S_A0013.md#current-allocation), [Yin_S_A0002](../strategies/Yin_S_A0002.md#current-allocation), and [Yin_S_A0010](../strategies/Yin_S_A0010.md#current-allocation) for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
All local task execution boundaries remain stopped and unchanged.
The propositions, explicit countermodels, and structural equivalences below are self-checked exploratory arguments and literature syntheses fixing the new operator-algebraic interfaces and their exact analytic obstructions; they have not received independent review.

<a id="coset-multiplicative-unitaries-and-unbounded-affiliation"></a>
## Coset multiplicative unitaries and unbounded subgroup affiliation

Let \(G\) be a discrete group, \(H:=\ell^2(G)\) with canonical orthonormal basis \((\delta_x)_{x\in G}\), \(\lambda(g)\delta_x:=\delta_{gx}\) and \(\rho_g\delta_x:=\delta_{xg}\) (\(g,x\in G\)), \(P_e\) the rank-one orthogonal projection onto \(\mathbb C\delta_e\), \(\mathcal M:=\lambda(G)''=\mathcal N(G)\) with its group trace \(\tau_G(x):=\langle\delta_e,x\delta_e\rangle\) (inner products being linear in the second argument), and \(U_G:=L^0(\mathcal N(G))\) the \(*\)-algebra of closed densely defined affiliated operators.
For \(x,y\in G\), the rank-one matrix unit \(E_{x,y}:H\to H\), \(E_{x,y}\delta_z:=\mathbf 1_{z=y}\delta_x\), admits the simultaneous left- and right-translation representations
\[
 E_{x,y}=\lambda(x)P_e\lambda(y)^*=\rho_x P_e\rho_y^*,
 \qquad
 P_{\delta_x}:=E_{x,x}=\lambda(x)P_e\lambda(x)^*=\rho_x P_e\rho_x^*,
 \qquad
 \sum_{x\in G}P_{\delta_x}=I_H\quad(\text{SOT}).
 \tag{1}
\]
In the Hilbert space tensor product \(H\bar\otimes H\), the diagonal operator
\[
 V:=\sum_{x\in G}P_{\delta_x}\otimes\lambda(x)\in\ell^\infty(G)\bar\otimes\mathcal N(G),
 \qquad
 V(\delta_x\otimes\delta_y)=\delta_x\otimes\delta_{xy},
 \tag{2}
\]
is a pentagonal multiplicative unitary (\(V_{12}V_{13}V_{23}=V_{23}V_{12}\) on \(H\bar\otimes H\bar\otimes H\)) implementing the trace-preserving diagonal comultiplication \(\Delta_G:\mathcal N(G)\to\mathcal N(G)\bar\otimes\mathcal N(G)\) of [L27](Yin_L_A0027_v1.md#the-diagonal-map-and-the-exact-tensor-identity) and [L66](Yin_L_A0066_v1.md#the-coproduct-as-a-hilbert-tensor) by \(\Delta_G(x)=V(x\otimes I_H)V^*\) (\(\Delta_G(\lambda(g))=\lambda(g)\otimes\lambda(g)\)).
Together with the tensor-flip invariance \(\Sigma\circ\Delta_G=\Delta_G\), the anti-\(*\)-automorphism antipode \(R(\lambda(g)):=\lambda(g^{-1})\), and the bi-invariant group trace \(\tau_G\), \((\mathcal N(G),\Delta_G,R,\tau_G)\) is the compact-type co-commutative Kac algebra dual to \(\ell^\infty(G)\).
Whereas single-leg normal positive slices \((\mathrm{id}\otimes\omega_h)\circ\Delta_G\) fail to preserve the division closure \(D_G:=\operatorname{Div}_{U_G}(\mathbb CG)\) even for positive rational densities on \(\mathbb Z^2\) ([L80](Yin_L_A0080_v1.md#a-positive-rational-density-on-the-two-torus)), the full unitary conjugation extends multiplicatively to arbitrary unbounded affiliated operators and arbitrary nonnormal subgroups as follows.

### Proposition 1 (Coset coaction Stinespring dilation and graph-reduction criterion for \(U_H\subseteq U_G\))

Let \(H_0\le G\) be any subgroup (not assumed normal), let \(\ell^2(G/H_0)\) have orthonormal coset basis \((\delta_{yH_0})_{yH_0\in G/H_0}\) with quasi-regular left action \(\lambda_{G/H_0}(g)\delta_{yH_0}:=\delta_{gyH_0}\) and trivial-coset projection \(P_{eH_0}\), and define the unitary \(V_{G/H_0}\in\ell^\infty(G)\bar\otimes\mathcal B(\ell^2(G/H_0))\) on \(H\bar\otimes\ell^2(G/H_0)\) by
\[
 V_{G/H_0}(\delta_x\otimes\delta_{yH_0}):=\delta_x\otimes\delta_{xyH_0},
 \qquad
 \alpha_{G/H_0}(T):=V_{G/H_0}(T\otimes I_{\ell^2(G/H_0)})V_{G/H_0}^*.
 \tag{3}
\]
Write \(U_{H_0}:=L^0(\mathcal N(H_0))\subseteq U_G\) under the trace-preserving inclusion \(\mathcal N(H_0)=\lambda(H_0)''\subseteq\mathcal N(G)\), and let \(\mathbb E_{H_0}:\mathcal N(G)\to\mathcal N(H_0)\) be the group-trace-preserving conditional expectation.

1. For every \(g\in G\), \(\alpha_{G/H_0}(\lambda(g))=\lambda(g)\otimes\lambda_{G/H_0}(g)\), and for every bounded \(x\in\mathcal N(G)\),
   \[
    (I_H\otimes P_{eH_0})\,\alpha_{G/H_0}(x)\,(I_H\otimes P_{eH_0})
    =\mathbb E_{H_0}(x)\otimes P_{eH_0}.
    \tag{4}
   \]
2. Extending \(\alpha_{G/H_0}\) to closed densely defined operators \(u\in U_G\) by the unitary graph conjugation \(\alpha_{G/H_0}(u):=V_{G/H_0}(u\otimes I_{\ell^2(G/H_0)})V_{G/H_0}^*\) defines an injective \(*\)-ring homomorphism from \(U_G\) into the closed densely defined operators affiliated with \(\alpha_{G/H_0}(\mathcal N(G))\subseteq\mathcal N(G)\bar\otimes\mathcal B(\ell^2(G/H_0))\).
   When \(H_0\triangleleft G\) is normal, \(\alpha_{G/H_0}\) maps \(\mathcal N(G)\) trace-preservingly into the finite von Neumann tensor product \(\mathcal N(G)\bar\otimes\mathcal N(G/H_0)\), extends to an injective \(*\)-ring homomorphism \(U_G\to L^0(\mathcal N(G)\bar\otimes\mathcal N(G/H_0))\) carrying \(D_G\) into \(\operatorname{Div}(\mathbb C[G\times(G/H_0)])\), and satisfies \(u\in U_{H_0}\) if and only if \(\alpha_{G/H_0}(u)=u\otimes 1\).
3. For an arbitrary (possibly nonnormal) subgroup \(H_0\le G\) and any \(u\in U_G\), one has \(u\in U_{H_0}\) if and only if the orthogonal projection \(I_H\otimes P_{eH_0}\) reduces the closed operator \(\alpha_{G/H_0}(u)\), equivalently if and only if \(I_H\otimes P_{eH_0}\) commutes with both bounded graph factors \(\alpha_{G/H_0}\bigl((1+u^*u)^{-1}\bigr)\) and \(\alpha_{G/H_0}\bigl(u(1+u^*u)^{-1}\bigr)\).

*Proof.*
For part 1, on basis vectors \(\delta_x\otimes\delta_{zH_0}\) one has \(V_{G/H_0}^*(\delta_x\otimes\delta_{zH_0})=\delta_x\otimes\delta_{x^{-1}zH_0}\), whence
\[
 V_{G/H_0}(\lambda(g)\otimes I)V_{G/H_0}^*(\delta_x\otimes\delta_{zH_0})
 =V_{G/H_0}(\delta_{gx}\otimes\delta_{x^{-1}zH_0})
 =\delta_{gx}\otimes\delta_{gzH_0}
 =\bigl(\lambda(g)\otimes\lambda_{G/H_0}(g)\bigr)(\delta_x\otimes\delta_{zH_0}).
\]
Because \(P_{eH_0}\lambda_{G/H_0}(g)P_{eH_0}=\langle\delta_{eH_0},\delta_{gH_0}\rangle P_{eH_0}=\mathbf 1_{g\in H_0}P_{eH_0}\), linearity and SOT-continuity on \(\mathcal N(G)\) yield (4).

For part 2, unitary conjugation by \(V_{G/H_0}\) preserves strong-operator closures of domains, adjoints, and closed sums and products of operators affiliated with the finite von Neumann algebra \(\mathcal N(G)\otimes\mathbb C I_{\ell^2(G/H_0)}\), making \(u\mapsto\alpha_{G/H_0}(u)\) an injective \(*\)-ring homomorphism on \(U_G\).
When \(H_0\triangleleft G\), \(\lambda_{G/H_0}\) is the left regular representation of \(G/H_0\) and \(\tau_G\otimes\tau_{G/H_0}\) vanishes on \(\alpha_{G/H_0}(\lambda(g))=\lambda(g)\otimes\lambda_{G/H_0}(g)\) for every \(g\ne e\), so \(\alpha_{G/H_0}:\mathcal N(G)\to\mathcal N(G)\bar\otimes\mathcal N(G/H_0)\) preserves the faithful normal tracial states and preserves actual affiliated unit inverses, mapping \(D_G\) into \(\operatorname{Div}(\mathbb C[G\times(G/H_0)])\).

For part 3, put \(c:=(1+u^*u)^{-1/2}\in\mathcal N(G)_+\) and \(a:=uc\in\mathcal N(G)\), so that \(c\) is injective, \(c^2+a^*a=1\), \(u=ac^{-1}\), and the graph of \(u\) is \(\mathcal G(u)=\{(c\xi,a\xi):\xi\in H\}\) with orthogonal graph projection
\[
 P_{\mathcal G(u)}
 =\begin{pmatrix}c^2&ca^*\\ac&aa^*\end{pmatrix}\in M_2(\mathcal N(G)).
 \tag{5}
\]
By unitary conjugation, the graph projection of \(\alpha_{G/H_0}(u)\) is entrywise \(\alpha_{G/H_0}(P_{\mathcal G(u)})\).
A closed densely defined operator \(T\) is reduced by a projection \(Q\) (meaning \((Q\oplus Q)\mathcal G(T)\subseteq\mathcal G(T)\) and \((Q\oplus Q)\mathcal G(T^*)\subseteq\mathcal G(T^*)\), equivalently \(Q\oplus Q\) commutes with \(P_{\mathcal G(T)}\)) if and only if \(Q\) commutes with all four matrix entries of \(P_{\mathcal G(T)}\).
Now let \(x\in\mathcal N(G)\) have \(L^2\)-Fourier expansion \(x\delta_e=\sum_{g\in G}x_g\delta_g\).
If \(x\in\mathcal N(H_0)\), then \(x_g=0\) for \(g\notin H_0\); since \(\lambda_{G/H_0}(h)\delta_{eH_0}=\delta_{eH_0}\) and \(\lambda_{G/H_0}(h)^*\delta_{eH_0}=\delta_{eH_0}\) for every \(h\in H_0\), \(P_{eH_0}\) commutes with \(\lambda_{G/H_0}(H_0)\) and hence \(I_H\otimes P_{eH_0}\) commutes with \(\alpha_{G/H_0}(x)\) by SOT-continuity.
Conversely, if \([\alpha_{G/H_0}(x),I_H\otimes P_{eH_0}]=0\), evaluating both sides on \(\delta_e\otimes\delta_{eH_0}\) gives
\[
 \sum_{g\in G}x_g\,\delta_g\otimes\delta_{gH_0}
 =\alpha_{G/H_0}(x)(I_H\otimes P_{eH_0})(\delta_e\otimes\delta_{eH_0})
 =(I_H\otimes P_{eH_0})\alpha_{G/H_0}(x)(\delta_e\otimes\delta_{eH_0})
 =\sum_{g\in H_0}x_g\,\delta_g\otimes\delta_{eH_0}.
\]
Orthogonality of the basis \(\delta_g\otimes\delta_{yH_0}\) forces \(x_g=0\) for all \(g\notin H_0\), so \(x\in\mathcal N(H_0)\).
Applying this bounded equivalence to \(P_{\mathcal G(u)}\): if \(u\in U_{H_0}\), then \(c,a\in\mathcal N(H_0)\), so \(I_H\otimes P_{eH_0}\) commutes with \(\alpha_{G/H_0}(P_{\mathcal G(u)})\) and reduces \(\alpha_{G/H_0}(u)\).
Conversely, if \(I_H\otimes P_{eH_0}\) commutes with \(\alpha_{G/H_0}(c^2)\) and \(\alpha_{G/H_0}(ac)\), then \(c^2=(1+u^*u)^{-1}\in\mathcal N(H_0)_+\) and \(ac=u(1+u^*u)^{-1}\in\mathcal N(H_0)\).
Continuous functional calculus inside \(\mathcal N(H_0)\) puts \(c=(c^2)^{1/2}\in\mathcal N(H_0)_+\), and injectivity of \(c\) on \(H\) makes \(c\) an affiliated unit in \(U_{H_0}\), giving \(u=(ac)c^{-2}\in U_{H_0}\).
When \(H_0\triangleleft G\), \(x\in\mathcal N(H_0)\) clearly implies \(\alpha_{G/H_0}(x)=x\otimes 1\), while \(\alpha_{G/H_0}(u)=u\otimes 1\) implies commutation with \(I_H\otimes P_{eH_0}\), whence \(u\in U_{H_0}\). \(\square\)

<a id="dual-coaction-module-lift-and-commutator-fibers"></a>
## Dual-coaction Hilbert-module lift and right-orbit fiber decoupling of the commutator criterion

Let \(S\subset G\setminus\{e\}\) be a finite symmetric marking of \(G\), and write \(\partial_S(T):=\sum_{g\in S}[\rho_g,T_g]\) as in [C131](../claims/Yin_C_A0131_v1.md#statement), [C157 v1](../claims/Yin_C_A0157_v1.md#statement), [C157 v2](../claims/Yin_C_A0157_v2.md#statement), and [L96](Yin_L_A0096_v1.md#standing-setup-and-output-rank-spectrum).
For vectors \(\xi,\eta\in H\), write \(|\xi\rangle\langle\eta|\in\mathcal F(H)\) for the operator \(\zeta\mapsto\xi\langle\eta,\zeta\rangle\); note that for \(v,w\in\mathcal M\), the tracial identification \(\Theta(v\otimes w)=vP_e w\) satisfies \((vP_e w)\zeta=v\delta_e\langle w^*\delta_e,\zeta\rangle=|v\delta_e\rangle\langle w^*\delta_e|\zeta\).

### Proposition 2 (Isometric lift of \(\partial_S\) to finite-rank operators on \(\ell^2(G)\otimes C^*_r(G)\))

Using the vacuum-translate partition of unity (1), define the adjoint dual-coaction unitary \(\widetilde V\in\ell^\infty(G)\bar\otimes\mathcal N(G)\) on \(H\bar\otimes H\) by
\[
 \widetilde V:=\sum_{x\in G}\bigl(\lambda(x)P_e\lambda(x)^*\bigr)\otimes\lambda(x)^*,
 \qquad
 \widetilde V(\delta_x\otimes\delta_u)=\delta_x\otimes\delta_{x^{-1}u},
 \qquad
 \Psi(T):=\widetilde V(T\otimes I_H)\widetilde V^*\quad(T\in\mathcal B(H)).
 \tag{6}
\]
Let \(\mathcal E:=\ell^2(G)\otimes C^*_r(G)\) be the standard countably generated free right Hilbert \(C^*_r(G)\)-module with \(C^*_r(G)\)-valued inner product \(\langle\sum_x\delta_x\otimes c_x,\sum_x\delta_x\otimes d_x\rangle_{C^*_r(G)}:=\sum_{x\in G}c_x^*d_x\), naturally represented on \(H\bar\otimes H\), and write \(\mathcal F_{C^*_r(G)}(\mathcal E)\subseteq\mathcal K_{C^*_r(G)}(\mathcal E)\cong\mathcal K(H)\otimes_{\min}C^*_r(G)\) for the finite-rank \(C^*_r(G)\)-module operators generated by \(|u\rangle\langle v|(w):=u\langle v,w\rangle_{C^*_r(G)}\) (\(u,v,w\in\mathcal E\)).

1. \(\Psi:\mathcal B(H)\to\mathcal B(H)\bar\otimes\mathcal N(G)\) is an injective normal unital \(*\)-homomorphism satisfying the coaction identity \((\mathrm{id}\otimes\Delta_G)\circ\Psi=(\Psi\otimes\mathrm{id})\circ\Psi\), with \(\Psi(E_{x,y})=E_{x,y}\otimes\lambda(x^{-1}y)\) for all \(x,y\in G\) and
   \[
    \Psi(\rho_g)=\rho_g\otimes\lambda(g)^*\qquad(g\in G).
    \tag{7}
   \]
2. For every \(\xi\in H\), the series \(\widetilde\xi:=\sum_{x\in G}\delta_x\otimes\xi(x)\lambda(x)^*\) converges in Hilbert \(C^*_r(G)\)-module norm in \(\mathcal E\), and for all \(\xi,\eta\in H\) one has
   \[
    \langle\widetilde\eta,\widetilde\xi\rangle_{C^*_r(G)}=\langle\eta,\xi\rangle_H\cdot 1_{C^*_r(G)},
    \qquad
    \Psi\bigl(|\xi\rangle\langle\eta|\bigr)=|\widetilde\xi\rangle\langle\widetilde\eta|\in\mathcal F_{C^*_r(G)}(\mathcal E).
    \tag{8}
   \]
3. Consequently, for any tuple \(K=(K_g)_{g\in S}\in\mathcal F(H)^S\) and \(a,b,s,t\in\mathcal M\), the rank-one cross-corner commutator equation \(\partial_S(K)=bP_e a\) (\(a,b\in\mathcal M_+\)) and the rank-two regular-closure equation \(\partial_S(K)=sP_e b-aP_e t\) hold in \(\mathcal B(H)\) if and only if their lifted images \(\Psi(K_g)\in\mathcal F_{C^*_r(G)}(\mathcal E)\) satisfy, respectively,
   \[
    \sum_{g\in S}\bigl[\rho_g\otimes\lambda(g)^*,\;\Psi(K_g)\bigr]
    =|\widetilde{b\delta_e}\rangle\langle\widetilde{a\delta_e}|,
    \qquad
    \sum_{g\in S}\bigl[\rho_g\otimes\lambda(g)^*,\;\Psi(K_g)\bigr]
    =|\widetilde{s\delta_e}\rangle\langle\widetilde{b^*\delta_e}|-|\widetilde{a\delta_e}\rangle\langle\widetilde{t^*\delta_e}|.
    \tag{9}
   \]

*Proof.*
For part 1, \(\widetilde V^*(\delta_y\otimes\delta_w)=\delta_y\otimes\delta_{yw}\), so for any \(x,y\in G\),
\[
 \Psi(E_{x,y})(\delta_{y_0}\otimes\delta_w)
 =\widetilde V\bigl(E_{x,y}\delta_{y_0}\otimes\delta_{y_0 w}\bigr)
 =\mathbf 1_{y_0=y}\,\delta_x\otimes\delta_{x^{-1}yw}
 =\bigl(E_{x,y}\otimes\lambda(x^{-1}y)\bigr)(\delta_{y_0}\otimes\delta_w).
\]
Applying \(\mathrm{id}\otimes\Delta_G\) and \(\Psi\otimes\mathrm{id}\) to \(E_{x,y}\) gives \(E_{x,y}\otimes\lambda(x^{-1}y)\otimes\lambda(x^{-1}y)\) on both sides, and normality transfers the coaction identity to all of \(\mathcal B(H)\).
Since \(\rho_g=\text{SOT-}\sum_{y\in G}E_{yg,y}\) and \((yg)^{-1}y=g^{-1}\), normality gives \(\Psi(\rho_g)=\sum_{y\in G}E_{yg,y}\otimes\lambda(g^{-1})=\rho_g\otimes\lambda(g)^*\).

For part 2, for any finite subset \(F\Subset G\), the partial sum \(\widetilde\xi_F:=\sum_{x\in F}\delta_x\otimes\xi(x)\lambda(x)^*\) satisfies
\[
 \langle\widetilde\xi_F,\widetilde\xi_F\rangle_{C^*_r(G)}
 =\sum_{x\in F}|\xi(x)|^2\,\lambda(x)\lambda(x)^*
 =\Bigl(\sum_{x\in F}|\xi(x)|^2\Bigr)\cdot 1_{C^*_r(G)},
\]
so \(\|\widetilde\xi_F\|_{\mathcal E}=\|\xi_F\|_H\); Cauchy completeness in \(\mathcal E\) gives norm convergence \(\widetilde\xi_F\to\widetilde\xi\in\mathcal E\) and the inner-product identity in (8).
Evaluating the \(C^*_r(G)\)-rank-one operator \(|\widetilde\xi\rangle\langle\widetilde\eta|\) on \(\delta_y\otimes\delta_w\) (viewing \(C^*_r(G)\) on \(H\)) gives
\[
 |\widetilde\xi\rangle\langle\widetilde\eta|(\delta_y\otimes\delta_w)
 =\sum_{x\in G}\delta_x\otimes\xi(x)\overline{\eta(y)}\lambda(x^{-1}y)\delta_w
 =\Psi\bigl(|\xi\rangle\langle\eta|\bigr)(\delta_y\otimes\delta_w),
\]
establishing the second half of (8).
Part 3 follows immediately because \(\Psi\) is an injective \(*\)-homomorphism, \(bP_e a=|b\delta_e\rangle\langle a\delta_e|\) for \(a=a^*\), and \(sP_e b-aP_e t=|s\delta_e\rangle\langle b^*\delta_e|-|a\delta_e\rangle\langle t^*\delta_e|\). \(\square\)

*Remark (Separation of the canonical group trace).*
The isometric module lift in Proposition 2 depends essentially on \(\sum_{x\in G}\lambda(x)P_e\lambda(x)^*=I_H\): in a faithful noncanonical tracial representation \((\pi(G)'',\tau)\) where nonrational two-column or Gram kernel projections occur despite matching finite-ball or subgroup traces ([C140](../claims/Yin_C_A0140_v1.md#statement), [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control)), the translates \(\pi(x)P_\Omega\pi(x)^*\) are neither pairwise orthogonal nor a resolution of the identity.

### Proposition 3 (Right-orbit fiber decoupling, conjugacy-class \(\ell^1\)-commutators, bilateral congruence, and the trace-class/torsion boundary)

Let \(S\subset G\setminus\{e\}\) be a finite symmetric set, let \(\mathcal S_1(H)\subseteq\mathcal S_2(H)\) be the trace-class and Hilbert--Schmidt ideals defined from the usual trace \(\operatorname{Tr}\) on \(\mathcal B(H)\) ([AP18-U002](../audits/literature/AP18/Yin_U002.md)), and let \(K=(K_g)_{g\in S}\in\mathcal S_1(H)^S\) satisfy \(\partial_S(K)=|\beta\rangle\langle\alpha|\) for some \(\alpha,\beta\in H\).

1. (*Fiberwise \(\ell^1(G)\)-divergence decoupling and automatic left-translate orthogonality.*)
   For each fixed fiber label \(z\in G\) and each \(g\in S\), define \(\phi_{z,g}:G\to\mathbb C\) by \(\phi_{z,g}(y):=\langle\delta_{zyg^{-1}},K_g\delta_y\rangle\).
   Then \(\phi_{z,g}\in\ell^1(G)\) with \(\|\phi_{z,g}\|_{\ell^1(G)}\le\|K_g\|_{\mathcal S_1}\) and \(\sum_{z\in G}\|\phi_{z,g}\|_{\ell^2(G)}^2=\|K_g\|_{\mathcal S_2}^2\), and on every fiber \(z\in G\) the commutator equation decouples into the scalar Cayley-graph divergence identity
   \[
    \sum_{g\in S}\bigl(\phi_{z,g}(y)-\phi_{z,g}(yg)\bigr)=\beta(zy)\overline{\alpha(y)}
    \qquad(y\in G).
    \tag{10}
   \]
   In particular, without assuming \(\alpha,\beta\in\mathcal M\delta_e\), absolute summation over \(y\in G\) forces \(\langle\lambda(z)^*\beta,\alpha\rangle_H=\sum_{y\in G}\beta(zy)\overline{\alpha(y)}=0\) for all \(z\in G\) (so \(\overline{\operatorname{span}}\lambda(G)\beta\perp\overline{\operatorname{span}}\lambda(G)\alpha\)), and every finite window \(W\Subset G\) obeys the boundary-flux bound
   \[
    \left|\sum_{y\in W}\beta(zy)\overline{\alpha(y)}\right|
    \le\sum_{g\in S}\sum_{y\in W\triangle Wg^{-1}}|\phi_{z,g}(y)|.
    \tag{11}
   \]
2. (*Conjugacy-class \(\ell^1([z^{-1}]_G)\) commutator pushforward.*)
   For every \(z\in G\) and \(T\in\mathcal S_1(H)\), the series \(\Lambda_z(T):=\sum_{y\in G}\langle\delta_{zy},T\delta_y\rangle\,\lambda(y^{-1}z^{-1}y)\) converges absolutely in \(\ell^1([z^{-1}]_G)\subseteq\ell^1(G)\) with \(\|\Lambda_z(T)\|_{\ell^1(G)}\le\|T\|_{\mathcal S_1}\), and pushing (10) forward along \(y\mapsto y^{-1}z^{-1}y\) yields
   \[
    \Lambda_z\bigl(|\beta\rangle\langle\alpha|\bigr)
    =\sum_{y\in G}\beta(zy)\overline{\alpha(y)}\,\lambda(y^{-1}z^{-1}y)
    =\sum_{g\in S}\bigl(\Theta_{z,g}-\lambda(g)\Theta_{z,g}\lambda(g)^{-1}\bigr)
    \in[\ell^1(G),\mathbb CG],
    \tag{12}
   \]
   where \(\Theta_{z,g}:=\sum_{y\in G}\phi_{z,g}(y)\lambda(y^{-1}z^{-1}y)\in\ell^1([z^{-1}]_G)\).
3. (*Bilateral coset congruence and insufficiency of fiberwise \(\ell^1\)-identities without cross-fiber finite rank and torsion-freeness.*)
   If \(S\) generates \(G\) and \(a,b\in\mathcal M\), then for all \(x,w,h\in G\) one has
   \[
    bE_{xh,wh}a-bE_{x,w}a\in\partial_S\bigl(\mathcal F(H)^S\bigr),
    \qquad\text{and in particular}\qquad
    bP_{\delta_h}a\equiv bP_e a\pmod{\partial_S\bigl(\mathcal F(H)^S\bigr)}.
    \tag{13}
   \]
   Nevertheless, all conclusions in parts 1 and 2 hold both for nonrational measurable projections on the torsion-free group \(G=\mathbb Z\) under trace-class witnesses \(K_g\in\mathcal S_1(\ell^2(\mathbb Z))\) ([L96](Yin_L_A0096_v1.md#schatten-and-compact-relaxations) Proposition 2) and for finite-rank witnesses on the torsion free-product \(G=\langle s\rangle*\langle\sigma\mid\sigma^2=e\rangle\cong\mathbb Z*C_2\), where \(p=\frac{1+\sigma}{2}\), \(q=\frac{1-\sigma}{2}\), \(a=p(2+s+s^{-1})p\), and \(b=q\) exhibit a nonzero conjugacy-class commutator \(\Lambda_s(bP_e a)=\frac{1}{8}\bigl(\lambda(s^{-1})-\lambda(\sigma s^{-1}\sigma)\bigr)\) cancelled in one finite-rank step by \(g=\sigma\).

*Proof.*
For part 1, write the Schmidt expansion \(K_g=\sum_{r\ge 1}s_{g,r}|\xi_{g,r}\rangle\langle\eta_{g,r}|\) with \(s_{g,r}\ge 0\), \(\sum_r s_{g,r}=\|K_g\|_{\mathcal S_1}\), and orthonormal families \((\xi_{g,r})_r\), \((\eta_{g,r})_r\).
Because \(y\mapsto zyg^{-1}\) is a bijection of \(G\), Cauchy--Schwarz gives \(\sum_{y\in G}|\xi_{g,r}(zyg^{-1})\overline{\eta_{g,r}(y)}|\le\|\xi_{g,r}\|_H\|\eta_{g,r}\|_H=1\), whence \(\sum_{y\in G}|\phi_{z,g}(y)|\le\sum_r s_{g,r}=\|K_g\|_{\mathcal S_1}\), while \(\sum_{z,y\in G}|\phi_{z,g}(y)|^2=\sum_{x,y\in G}|\langle\delta_x,K_g\delta_y\rangle|^2=\|K_g\|_{\mathcal S_2}^2\).
Taking matrix coefficients \(\langle\delta_x,\,\cdot\,\delta_y\rangle=P_{\delta_x}(\,\cdot\,)P_{\delta_y}\) in \(\partial_S(K)=|\beta\rangle\langle\alpha|\) at \(x=zy\) and using \(\rho_g^*\delta_{zy}=\delta_{zyg^{-1}}\), \(\rho_g\delta_y=\delta_{yg}\) gives
\[
 \langle\delta_{zy},[\rho_g,K_g]\delta_y\rangle
 =\langle\delta_{zyg^{-1}},K_g\delta_y\rangle-\langle\delta_{zy},K_g\delta_{yg}\rangle
 =\phi_{z,g}(y)-\phi_{z,g}(yg),
\]
proving (10).
Since \(\phi_{z,g}\in\ell^1(G)\), summing (10) over \(y\in G\) cancels identically on the left and gives \(\sum_{y\in G}\beta(zy)\overline{\alpha(y)}=\langle\lambda(z)^*\beta,\alpha\rangle_H=0\); summing over \(y\in W\Subset G\) cancels on \(W\cap Wg^{-1}\) for each \(g\in S\) and leaves at most \(\sum_{y\in W\triangle Wg^{-1}}|\phi_{z,g}(y)|\), proving (11).

For part 2, the same Schmidt bound gives \(\sum_{y\in G}|\langle\delta_{zy},T\delta_y\rangle|\le\|T\|_{\mathcal S_1}\) for \(T\in\mathcal S_1(H)\).
Multiplying (10) by \(\lambda(y^{-1}z^{-1}y)\) and summing over \(y\in G\), the shifted term re-indexes via \(u=yg\) (\(y=ug^{-1}\), \(y^{-1}z^{-1}y=gu^{-1}z^{-1}ug^{-1}\)) as
\[
 \sum_{y\in G}\phi_{z,g}(yg)\,\lambda(y^{-1}z^{-1}y)
 =\sum_{u\in G}\phi_{z,g}(u)\,\lambda(gu^{-1}z^{-1}ug^{-1})
 =\lambda(g)\Theta_{z,g}\lambda(g)^{-1},
\]
yielding (12).

For part 3, since \(a,b\in\mathcal M=\rho(G)'\), direct action on \(\delta_u\) shows \(\rho_g E_{x,wg}=E_{xg,wg}\) and \(E_{x,wg}\rho_g=E_{x,w}\), so
\[
 bE_{xg,wg}a-bE_{x,w}a=\bigl[\rho_g,\,bE_{x,wg}a\bigr]\in\partial_S\bigl(\mathcal F(H)^S\bigr)
 \qquad(g\in S,\ x,w\in G);
\]
telescoping along any word \(h=g_1\cdots g_m\in G\) (\(g_i\in S\)) gives (13).
For the explicit torsion calibration on \(G=\mathbb Z*C_2\), \(b\delta_e=\frac{1}{2}(\delta_e-\delta_\sigma)\) is supported on \(\{e,\sigma\}\), while \(a\delta_e=\frac{1}{4}(1+\sigma)(2+s+s^{-1})(1+\sigma)\delta_e\) has coefficient \(\frac{1}{4}\) on both \(s^{-1}\) and \(s^{-1}\sigma\).
At \(z=s\), \(sy\in\{e,\sigma\}\) occurs only at \(y_1=s^{-1}\) (where \(y_1^{-1}s^{-1}y_1=s^{-1}\) and \(\widehat b(e)\overline{\widehat a(s^{-1})}=\frac{1}{8}\)) and at \(y_2=s^{-1}\sigma\) (where \(y_2^{-1}s^{-1}y_2=\sigma s^{-1}\sigma\ne s^{-1}\) and \(\widehat b(\sigma)\overline{\widehat a(s^{-1}\sigma)}=-\frac{1}{8}\)), giving \(\Lambda_s(bP_e a)=\frac{1}{8}(\lambda(s^{-1})-\lambda(\sigma s^{-1}\sigma))\ne 0\), which is realized by a finite-rank commutator on the torsion generator \(\sigma\) because \(p\in\mathbb C[C_2]\subseteq D_G\).
Thus any exclusion of \(0<p<1\) via (9)--(12) must exploit simultaneous cross-fiber finite rank \(\phi_{z,g}(y)=\sum_{r=1}^{\kappa_g}\xi_{g,r}(zyg^{-1})\overline{\eta_{g,r}(y)}\) (as in the endpoint spectral-radius obstruction of [C396](../claims/Yin_C_A0396_v1.md#subspaces-and-commutators)) together with torsion-freeness of \(G\). \(\square\)

<a id="normal-fredholm-module-integrality"></a>
## Normal tree Fredholm-module integrality on \(\mathcal N(G)\) without \(C^*_r(G)\)-membership

In Baum--Connes assembly arguments on torsion-free groups, deducing \(p\in\{0,1\}\) from \(\operatorname{im}(\tau_G\circ\mu_0^G)\subseteq\mathbb Z\) directly in \(K_0(C^*_r(G))\) requires placing the kernel projection \(p\in\mathcal N(G)\) inside \(C^*_r(G)\), which fails whenever \(0\) is nonisolated in the input spectrum.
When \(G\) admits a geometric Fredholm module whose representations are direct sums of the left regular representation (plus trivial zero summands), the module extends normally to all of \(\mathcal N(G)\), replacing \(C^*_r(G)\)-membership by a Schatten commutator condition.

### Proposition 4 (Unconditional \(\mathcal S_1\)-commutator integrality on \(\mathcal N(G)\) and the odd-Schatten index boundary)

Let \(G\) act freely on the vertex set \(T^0\) of a forest \(T\) with \(r\in\mathbb Z_{>0}\) connected components (trees), without edge inversions (hence freely on the unoriented edge set \(T^1\)).
Choose one root vertex \(p_1,\ldots,p_r\) in each component, let \(\phi:T^0\setminus\{p_1,\ldots,p_r\}\xrightarrow{\sim}T^1\) map each nonroot vertex to the final edge of the unique reduced path from its component root, and define the unitary \(W_T:H_+\to H_-\) between \(H_+:=\ell^2(T^0)\) and \(H_-:=\ell^2(T^1)\oplus\mathbb C^r\) by \(W_T\delta_{p_m}:=(0,e_m)\) (\(1\le m\le r\)) and \(W_T\delta_v:=(\delta_{\phi(v)},0)\) (\(v\notin\{p_1,\ldots,p_r\}\)), matching the single-tree construction of [Con94-U001](../audits/literature/Con94/Yin_U001.md#con94-u001) (where \(W_T\) is written \(P\) and \(r=1\)).
Let \(\pi_+:\mathcal N(G)\to\mathcal B(H_+)\) and \(\pi_-:\mathcal N(G)\to\mathcal B(H_-)\) be the normal extensions of the left vertex action and the left edge action padded by \(0_{\mathbb C^r}\), and put
\[
 \mathcal A_1^{\mathrm{vN}}(G,T):=\bigl\{a\in\mathcal N(G):\pi_+(a)-W_T^*\pi_-(a)W_T\in\mathcal S_1(H_+)\bigr\}\subseteq\mathcal N(G).
 \tag{14}
\]

1. \(\mathcal A_1^{\mathrm{vN}}(G,T)\) is a unital involutive subalgebra of \(\mathcal N(G)\) containing \(\mathbb CG\), and for every \(a\in\mathcal A_1^{\mathrm{vN}}(G,T)\) (without assuming \(a\in C^*_r(G)\)), the usual trace on \(\mathcal B(H_+)\) satisfies
   \[
    \operatorname{Tr}\bigl(\pi_+(a)-W_T^*\pi_-(a)W_T\bigr)=r\,\tau_G(a).
    \tag{15}
   \]
2. For any two orthogonal projections \(e_+,e_-\) on \(H_+\) whose difference \(D:=e_+-e_-\) lies in \(\mathcal S_{2k+1}(H_+)\) for some integer \(k\ge 0\), the compression \(T_{e_+,e_-}:=e_- e_+:\operatorname{Ran}(e_+)\to\operatorname{Ran}(e_-)\) is a Fredholm operator and
   \[
    \operatorname{Tr}\bigl((e_+-e_-)^{2k+1}\bigr)
    =\operatorname{Ind}(T_{e_+,e_-})
    \in\mathbb Z.
    \tag{16}
   \]
3. Combining parts 1 and 2 at \(k=0\), every orthogonal projection \(p\in\mathcal A_1^{\mathrm{vN}}(G,T)\) satisfies \(r\,\tau_G(p)\in\mathbb Z\); in particular, on a single tree (\(r=1\)), \(\mathcal A_1^{\mathrm{vN}}(G,T)\) contains no nontrivial projections (\(p\in\{0,1\}\)).

*Proof.*
For part 1, write \(\delta_T(a):=\pi_+(a)-W_T^*\pi_-(a)W_T\).
Note that \(\pi_+\) is unital while \(E_0:=I_{H_+}-W_T^*\pi_-(1)W_T\) is the rank-\(r\) projection onto \(\operatorname{span}\{\delta_{p_1},\ldots,\delta_{p_r}\}\).
For \(a,b\in\mathcal N(G)\),
\[
 \delta_T(ab)
 =\delta_T(a)\pi_+(b)+W_T^*\pi_-(a)W_T\,\delta_T(b),
 \qquad
 \delta_T(a^*)=\delta_T(a)^*,
 \qquad
 \delta_T(1)=E_0\in\mathcal F(H_+)\subseteq\mathcal S_1(H_+),
\]
so \(\mathcal A_1^{\mathrm{vN}}(G,T)\) is a unital \(*\)-subalgebra, and \(\mathbb CG\subseteq\mathcal A_1^{\mathrm{vN}}(G,T)\) because moving each root \(p_m\) to \(gp_m\) alters final edges only along the finite geodesic \([p_m,gp_m]\) ([Con94-U001](../audits/literature/Con94/Yin_U001.md#con94-u001) Lemma 1).
Because \(G\) acts freely on \(T^0\) and on \(T^1\), restricting \(\pi_+\) or \(\pi_-\) to each \(G\)-orbit is unitarily equivalent via the orbit map \(g\mapsto g\cdot v\) or \(g\mapsto g\cdot\eta\) to the left regular representation of \(\mathcal N(G)\) on \(\ell^2(G)\).
Hence SOT-continuity of vector states gives \(\langle\delta_v,\pi_+(a)\delta_v\rangle=\tau_G(a)\) for every \(v\in T^0\) and \(\langle\delta_\eta,\pi_-(a)\delta_\eta\rangle=\tau_G(a)\) for every \(\eta\in T^1\) and **all** \(a\in\mathcal N(G)\).
For \(v\notin\{p_1,\ldots,p_r\}\), \(W_T\delta_v=(\delta_{\phi(v)},0)\) gives \(\langle\delta_v,\delta_T(a)\delta_v\rangle=\tau_G(a)-\tau_G(a)=0\), whereas at each root \(p_m\) (\(1\le m\le r\)), \(W_T\delta_{p_m}=(0,e_m)\) lies in the zero-action summand, giving \(\langle\delta_{p_m},\delta_T(a)\delta_{p_m}\rangle=\tau_G(a)\).
When \(\delta_T(a)\in\mathcal S_1(H_+)\), its usual trace equals the absolutely convergent sum of its diagonal entries over the orthonormal basis \((\delta_v)_{v\in T^0}\), which has only the \(r\) root terms and equals \(r\,\tau_G(a)\), proving (15).

For part 2, \(D=e_+-e_-\) is selfadjoint, compact (since \(\mathcal S_{2k+1}(H_+)\subseteq\mathcal K(H_+)\)), and contractive (\(\|D\|\le 1\) because \(D^2=e_++e_--e_+e_--e_-e_+\) and \((I-e_+-e_-)^2=I-D^2\ge 0\)).
Moreover \(e_+D^2=e_+-e_+e_-e_+=D^2e_+\) and \(e_-D^2=D^2e_-\), so \(T_{e_+,e_-}^*T_{e_+,e_-}=e_+e_-e_+=e_+(I-D^2)|_{\operatorname{Ran}e_+}\) and \(T_{e_+,e_-}T_{e_+,e_-}^*=e_-(I-D^2)|_{\operatorname{Ran}e_-}\) are compact perturbations of the identities on \(\operatorname{Ran}(e_+)\) and \(\operatorname{Ran}(e_-)\), making \(T_{e_+,e_-}\) Fredholm with \(\ker T_{e_+,e_-}=\operatorname{Ran}(e_+)\cap\ker(e_-)=\ker(D-I)\) and \(\ker T_{e_+,e_-}^*=\operatorname{Ran}(e_-)\cap\ker(e_+)=\ker(D+I)\).
Set \(J_0:=I-e_+-e_-\); direct expansion gives \(J_0D+DJ_0=0\) and \(J_0^2=I-D^2\).
On \(\ker(D-\lambda I)\) for any \(\lambda\in(-1,1)\setminus\{0\}\), \(J_0^2=(1-\lambda^2)I\) is invertible, so \(J_0\) maps \(\ker(D-\lambda I)\) isomorphically onto \(\ker(D+\lambda I)\).
In the eigenbasis of the selfadjoint trace-class operator \(D^{2k+1}\), all nonzero pairs \(\pm\lambda\in(-1,1)\setminus\{0\}\) cancel in \(\operatorname{Tr}(D^{2k+1})\), leaving \(\dim_{\mathbb C}\ker(D-I)-\dim_{\mathbb C}\ker(D+I)=\operatorname{Ind}(T_{e_+,e_-})\in\mathbb Z\), proving (16).
Part 3 follows by setting \(e_+:=\pi_+(p)\) and \(e_-:=W_T^*\pi_-(p)W_T\) at \(k=0\), where \(0\le\tau_G(p)\le 1\) and faithfulness of \(\tau_G\) force \(p\in\{0,1\}\) when \(r=1\). \(\square\)

*Remark (The \(k\ge 1\) cyclic-cocycle gap on \(\mathcal N(G)\)).*
For \(k\ge 1\), \((e_+-e_-)^{2k+1}=e_+(I-e_-)e_+\cdots\) mixes \(\pi_+(p)\) with \(W_T^*\pi_-(p)W_T\), so its nonroot diagonal entries no longer vanish identically by separate orbit equivariance: while \(\operatorname{Tr}((e_+-e_-)^{2k+1})\in\mathbb Z\) holds unconditionally whenever \(\delta_T(p)\in\mathcal S_{2k+1}(H_+)\), identifying that integer with \(r\,\tau_G(p)\) outside \(\mathcal A_1^{\mathrm{vN}}(G,T)\) requires an additional homotopy or cyclic-cocycle continuity input (whereas on \(G=\mathbb Z\), Peller's theorem already excludes nontrivial measurable projections from \(\{\delta_T(p)\in\mathcal S_q\}\) for all \(0<q<\infty\); compare [L96](Yin_L_A0096_v1.md#schatten-and-compact-relaxations) Propositions 2 and 3).

<a id="bounded-torsion-inner-rank-and-determinant-comparison"></a>
## Bounded-torsion Atiyah inner-rank characterization and the Determinant Conjecture interface

Let \(G\) be a discrete group with bounded finite-subgroup orders \(\ell:=\operatorname{lcm}\{|H_0|:H_0\le G,\ |H_0|<\infty\}<\infty\), and let \(K\subseteq\mathbb C\) be a subfield closed under complex conjugation.
Write \(\operatorname{rk}_G(A):=n-\dim_{\mathcal N(G)}\ker A\) for an \(m\times n\) matrix \(A\in M_{m\times n}(KG)\) acting on rows, using von Neumann dimension ([Luc02](../audits/literature/Luc02/Yin_U001.md), Definition 1.10; unnormalized matrix trace convention as in [JZ19-U001](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) and [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#conventions-and-complete-definitions)).
For any unital ring \(R\) and \(B\in M_{m\times n}(R)\), denote by \(\operatorname{irk}_R(B):=\min\{k\ge 0:B=PQ,\ P\in M_{m\times k}(R),\ Q\in M_{k\times n}(R)\}\in\mathbb Z_{\ge 0}\) Cohn's raw inner rank over \(R\).

### Proposition 5 (External single-matrix-ring inner-rank equivalence versus internal affiliated Artinian blocks under \(\operatorname{lcm}(G)=\ell<\infty\))

With \(\ell=\operatorname{lcm}(G)<\infty\) and conjugation-closed \(K\subseteq\mathbb C\), let \(D_{K,G}:=\operatorname{Div}_{U_G}(KG)\), let \(E_{K,G}:=E(KG,U_G)\) be the transfinite central-idempotent division closure of [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#actual-division-closure-and-central-idempotent-extension), and let \(\mathcal R_{K,G}:=\mathcal R(KG,U_G)\) be the \(*\)-regular closure of [JZ19-U001](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).

1. (*Normalization of inner rank over \(M_\ell(\mathcal D)\).* )
   For any division ring \(\mathcal D\) and any \(B\in M_{m\times n}(M_\ell(\mathcal D))\cong M_{m\ell\times n\ell}(\mathcal D)\), the raw inner rank over \(R=M_\ell(\mathcal D)\) is the integer \(\operatorname{irk}_{M_\ell(\mathcal D)}(B)=\lceil\ell^{-1}\operatorname{irk}_{\mathcal D}(B)\rceil\), whereas the unique normalized Sylvester matrix rank on \(M_\ell(\mathcal D)\) is the \(\ell^{-1}\mathbb Z\)-valued normalized \(\mathcal D\)-inner rank \(\operatorname{rk}_{M_\ell(\mathcal D)}(B):=\ell^{-1}\operatorname{irk}_{\mathcal D}(B)\).
2. (*Equivalence of scalar strong Atiyah with an external homomorphism to one matrix algebra \(M_\ell(\mathcal D)\).* )
   Note that \(\sum_{H_0\le G,\,|H_0|<\infty}|H_0|^{-1}\mathbb Z=\ell^{-1}\mathbb Z\) by Sylow prime-power subgroups and Bézout's identity.
   The scalar strong Atiyah conjecture over \(K\) (\(\operatorname{rk}_G(A)\in\ell^{-1}\mathbb Z\) for all \(A\in M_{m\times n}(KG)\)) holds if and only if there exist a division \(K\)-algebra \(\mathcal D\) and a unital \(K\)-algebra homomorphism \(\varphi:KG\to M_\ell(\mathcal D)\) such that
   \[
    \operatorname{rk}_G(A)=\operatorname{rk}_{M_\ell(\mathcal D)}\bigl(\varphi(A)\bigr)=\frac{1}{\ell}\operatorname{irk}_{\mathcal D}\bigl(\varphi(A)\bigr)
    \qquad(\forall m,n\ge 1,\ \forall A\in M_{m\times n}(KG)).
    \tag{17}
   \]
3. (*Internal affiliated structure versus external amalgamation.*)
   Under scalar strong Atiyah (\(\operatorname{rk}_G\in\ell^{-1}\mathbb Z\)), the \(*\)-regular closure inside \(U_G\) is semisimple Artinian,
   \[
    \mathcal R_{K,G}\cong\bigoplus_{j=1}^c M_{r_j}(F_j),
    \qquad
    \operatorname{rk}_G(A)=\sum_{j=1}^c\frac{k_j}{\ell}\operatorname{irk}_{F_j}(P_j A),
    \qquad
    \sum_{j=1}^c k_j r_j=\ell\quad(k_j\in\mathbb Z_{>0}),
    \tag{18}
   \]
   for division \(K\)-algebras \(F_1,\ldots,F_c\) and primitive central projections \(P_1,\ldots,P_c\in\mathcal R_{K,G}\cap Z(\mathcal N(G))\).
   Inside \(U_G\) itself:
   - if \(G\) is ICC (so \(Z(\mathcal N(G))=\mathbb C\cdot 1\)), then scalar strong Atiyah alone gives \(c=1\), \(k_1=1\), \(r_1=\ell\) (attained on the trivial idempotent \(|H_0|^{-1}\sum_{h\in H_0}h\) of finite subgroups), and \(D_{K,G}=E_{K,G}=\mathcal R_{K,G}\cong M_\ell(F_1)\) is already a single \(\ell\times\ell\) matrix algebra over a division ring (realized concretely on \(G=\mathbb Z*C_2\) with \(\ell=2\));
   - under the stronger center-valued strong Atiyah conjecture ([KLS17-U001](../audits/literature/KLS17/Yin_U001.md#theorem-37-three-verified-formulations-and-the-unresolved-g-theory-branch) Theorems 1.10 and 3.7), \(D_{K,G}=E_{K,G}=\mathcal R_{K,G}\cong\bigoplus_{j=1}^c M_{L_j}(F_j)\) with \(P_1,\ldots,P_c\) the primitive central projections of \(Z(\mathcal N(G))\cap K[\Delta^+(G)]\), which is a single matrix ring \(M_\ell(F_1)\) inside \(U_G\) if and only if the largest finite normal subgroup \(\Delta^+(G)\) is trivial (whereas e.g. \(G=\mathbb Z\times C_2\) has \(D_{\mathbb C,G}=\mathcal R_{\mathbb C,G}\cong\mathbb C(t)\oplus\mathbb C(t)\), embedding into \(M_2(\mathbb C(t))\) only externally);
   - under scalar strong Atiyah alone with nontrivial \(Z(\mathcal N(G))\), whether \(D_{K,G}=\mathcal R_{K,G}\) remains Linnell--Schick's unresolved Conjecture 2.3 ([KLS17-U001](../audits/literature/KLS17/Yin_U001.md#actual-division-closure-and-central-idempotent-extension)).
4. (*Bounded-torsion interface with the Integral Determinant Property.*)
   The intrinsic algebraic-eigenvalue and generalized-kernel Brown-atom formula \(k\mu_Y(\{\lambda\})=\lim_{m\to\infty}\dim_{\mathcal N(G)}\ker(Y-\lambda I)^m\) of [C347 v7](../claims/Yin_C_A0347_v7.md#statement) under the integral determinant property \(\mathcal P(B)\ge 0\) (\(B\in M_k(\mathbb ZG)\)) requires no torsion-freeness hypothesis.
   However, when \(\ell>1\), the atomlessness characterization of [C347 v4](../claims/Yin_C_A0347_v4.md#statement) no longer applies (already finite-order elements in \(\mathbb QG\) have algebraic atoms of mass \(|H_0|^{-1}\)); under \(\mathcal P\ge 0\), strong Atiyah over \(\overline{\mathbb Q}G\) (and hence over \(\mathbb CG\) when \(G\) is sofic, by [JZ19-U001](../audits/literature/JZ19/Yin_U001.md#jz19-u001) Theorem 1.1) implies that all Brown-measure atoms of every \(Y\in M_k(D_{\overline{\mathbb Q},G})\) are algebraic eigenvalues with masses quantized in \((k\ell)^{-1}\mathbb Z\).

*Proof.*
For part 1, viewing \(B\) as a right \(\mathcal D\)-linear map \(\mathcal D^{n\ell}\to\mathcal D^{m\ell}\), a factorization \(B=PQ\) through \(M_{m\times k}(M_\ell(\mathcal D))\) and \(M_{k\times n}(M_\ell(\mathcal D))\) is equivalent to factoring through \(\mathcal D^{k\ell}\), which exists if and only if \(\operatorname{irk}_{\mathcal D}(B)=\operatorname{dim}_{\mathcal D}(\operatorname{im}B)\le k\ell\), i.e., \(k\ge\lceil\ell^{-1}\operatorname{irk}_{\mathcal D}(B)\rceil\).

For part 2, sufficiency of (17) for \(\operatorname{rk}_G(A)\in\ell^{-1}\mathbb Z\) is immediate since \(\operatorname{irk}_{\mathcal D}(\varphi(A))\in\mathbb Z_{\ge 0}\).
Conversely, suppose \(\operatorname{rk}_G(A)\in\ell^{-1}\mathbb Z\) for all rectangular matrices over \(KG\).
By [JZ19-U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) Corollary 6.2, every matrix over the epic \(*\)-regular envelope \(\mathcal R_{K,G}\subseteq U_G\) has \(\operatorname{rk}_G\) equal to a difference of two matrix ranks over \(KG\), so \(\operatorname{rk}_G\) takes values in \(\ell^{-1}\mathbb Z\) on all matrices over \(\mathcal R_{K,G}\).
Because \(\operatorname{rk}_G\) is faithful on \(U_G\), every nonzero projection \(e\in\mathcal R_{K,G}\) satisfies \(\operatorname{rk}_G(e)\ge\ell^{-1}\), so \(\mathcal R_{K,G}\) contains at most \(\ell\) pairwise orthogonal nonzero projections.
A von Neumann regular ring without infinite orthogonal families of idempotents is semisimple Artinian (Wedderburn--Artin), yielding \(\mathcal R_{K,G}\cong\bigoplus_{j=1}^c M_{r_j}(F_j)\) for division \(K\)-algebras \(F_j\) and central projections \(P_j\in\mathcal R_{K,G}\).
Each bounded projection \(P_j\) commutes with \(KG\), hence with \(\mathcal N(G)\) by SOT-density, so \(P_j\in Z(\mathcal N(G))\).
A minimal projection \(f_j\) in the \(j\)-th block satisfies \(\operatorname{rk}_G(f_j)=k_j/\ell\) for some integer \(k_j\ge 1\), and \(1=\sum_{j=1}^c P_j\) gives \(1=\operatorname{rk}_G(1)=\sum_{j=1}^c r_j(k_j/\ell)\), i.e., \(\sum_{j=1}^c k_j r_j=\ell\), together with (18).
By Cohn's skew-field coproduct theorem ([Coh71](../audits/literature/Coh71/Yin_U001.md), [Coh06](../audits/literature/Coh06/Yin_U001.md): the \(K\)-algebra coproduct \(F_1*_K\cdots *_K F_c\) of division \(K\)-algebras over the field \(K\) is a fir and embeds faithfully into its universal division ring of fractions \(\mathcal D\)), there exist unital \(K\)-embeddings \(\iota_j:F_j\hookrightarrow\mathcal D\) (\(1\le j\le c\)).
Repeating each induced block map \(M_{r_j}(F_j)\hookrightarrow M_{r_j}(\mathcal D)\) along the diagonal with multiplicity \(k_j\) produces an injective unital \(K\)-homomorphism \(\iota:\mathcal R_{K,G}\hookrightarrow M_\ell(\mathcal D)\) (since \(\sum_j k_j r_j=\ell\)), and \(\varphi:=\iota|_{KG}\) satisfies \(\ell^{-1}\operatorname{irk}_{\mathcal D}(\varphi(A))=\sum_{j=1}^c(k_j/\ell)\operatorname{irk}_{F_j}(P_j A)=\operatorname{rk}_G(A)\), proving (17).

For part 3, when \(Z(\mathcal N(G))=\mathbb C\cdot 1\), no nontrivial central projections exist in \(U_G\), so \(c=1\).
By LS12 Theorem 2.7 as audited in [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#recovering-the-specified-blocks-without-the-density-detour), bounded rank denominator makes \(E_{K,G}\) semisimple Artinian, hence a positive-definite \(*\)-regular subring of \(U_G\) containing \(KG\), which forces \(\mathcal R_{K,G}\subseteq E_{K,G}\); and because every central idempotent of \(U_G\) is a central projection in \(Z(\mathcal N(G))=\mathbb C\cdot 1\subseteq KG\), the transfinite construction of \(E_{K,G}\) adjoins no idempotents outside \(KG\), giving \(D_{K,G}=E_{K,G}=\mathcal R_{K,G}\cong M_{r_1}(F_1)\).
For any finite subgroup \(H_0\le G\), the projection \(Q_{H_0}:=|H_0|^{-1}\sum_{h\in H_0}h\in\mathbb QG\subseteq D_{K,G}\) has \(\operatorname{rk}_G(Q_{H_0})=|H_0|^{-1}\in(k_1/\ell)\mathbb Z\), so \(k_1/\ell\) divides \(\gcd_{H_0}|H_0|^{-1}=\ell^{-1}\), forcing \(k_1=1\) and \(r_1=\ell\).
Under center-valued strong Atiyah, [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#recovering-the-specified-blocks-without-the-density-detour) Theorems 1.10 and 3.7 establish \(D_{K,G}=E_{K,G}=\bigoplus_{j=1}^c M_{L_j}(F_j)\) (hence also \(=\mathcal R_{K,G}\)) with primitive central projections \(P_1,\ldots,P_c\) of \(Z(\mathcal N(G))\cap K[\Delta^+(G)]\), so \(c=1\) holds if and only if \(\Delta^+(G)=\{e\}\), in which case \(m=|\Delta^+(G)|=1\), \(d_1=1\), and formula (3) of [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#atiyah-expected-artinian-structure) gives \(L_1=\ell\).

For part 4, every step of [C347 v7](../claims/Yin_C_A0347_v7.md#statement) uses only \(\mathcal P(B)\ge 0\) on \(M_N(\mathbb ZG)\) and Galois restriction of scalars.
When \(D_{\overline{\mathbb Q},G}\subseteq\mathcal R_{\overline{\mathbb Q},G}\) and \(\operatorname{rk}_G\in\ell^{-1}\mathbb Z\) on \(\overline{\mathbb Q}G\), \(\mathcal R_{\overline{\mathbb Q},G}\) is semisimple Artinian of length \(\le\ell\), so for every \(Y\in M_k(D_{\overline{\mathbb Q},G})\) and \(\lambda\in\overline{\mathbb Q}\), \(\dim_{\mathcal N(G)}\ker(Y-\lambda I)^m\in\ell^{-1}\mathbb Z\) stabilizes in finitely many steps, giving \(\mu_Y(\{\lambda\})\in(k\ell)^{-1}\mathbb Z\) by the exact mass formula of [C347 v7](../claims/Yin_C_A0347_v7.md#statement). \(\square\)
