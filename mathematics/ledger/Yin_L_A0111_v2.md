---
author: Yin
---
# Novikov's conjecture, l1-crossed-product assembly, and exact boundaries for the A-line Atiyah and determinant problems

The main agent for Yin prepared this v2 cross-source synthesis, non-implication boundary record, and methodological comparison on 20 December 2026 UTC for the `A`-line tasks ([A0001](../tasks/Yin_T_A0001_v1.md#contract)–[A0009](../tasks/Yin_T_A0009_v1.md#contract)), triggered by registering the public preprint `Gu26` ([Gu26/readme.md](../audits/literature/Gu26/readme.md)) and its companion Bost-conjecture preprint `Gu26b`.
Relative to [v1](Yin_L_A0111_v1.md) (preserved untouched), this v2 revision repairs and narrows Item 1 of [the exact non-implication boundaries](#exact-non-implication-boundaries) after mathematical review on 20 December 2026:
it distinguishes failure of norm convergence of functional-calculus and regularized truncations from failure of the kernel projection to lie in \(M_k(C^*_r(G))\) via the counterexample \(A=\operatorname{diag}(0,1-u)\in M_2(\mathbb Z[\mathbb Z])\), adds an explicit integral non-descent example \(A=\begin{pmatrix}u-1 & v-1\\ 0 & 0\end{pmatrix}\in M_2(\mathbb Z[\mathbb Z^2])\) whose kernel projection has trace \(1\) yet lies in \(M_2(\mathcal N(\mathbb Z^2))\setminus M_2(C^*_r(\mathbb Z^2))\), and replaces the erroneous matrix-level claim that Higson–Kasparov excludes every nontrivial projection in \(M_k(C^*_r(G))\) with integrality of the unnormalized matrix trace \(\operatorname{Tr}_G(P)\in\mathbb Z\) (reserving absence of nontrivial projections to the scalar level \(k=1\)).
Both `Gu26` (`hexagon:2612.04025v1`) and `Gu26b` (`hexagon:2612.02514v3`) are unaudited AI-generated preprints (`human-understanding: none` on Hexagon), so their claimed assembly isomorphisms are analyzed strictly as conditional external statements without adopting them into any repository proof chain.
The structural non-implication boundaries below rely on audited local source units ([HK97-U001](../audits/literature/HK97/Yin_U001.md#amenable-assembly), [BCM04-U001](../audits/literature/BCM04/Yin_U001.md#amenable-projective-trace), [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#kls17-u001), [Ope26h-U001](../audits/literature/Ope26h/Yin_U001.md#trace-support)) and verified local Claims ([C347 v7](../claims/Yin_C_A0347_v7.md#statement), [C462](../claims/Yin_C_A0462_v1.md#statement), [C463](../claims/Yin_C_A0463_v1.md#statement), [C561](../claims/Yin_C_A0561_v1.md#statement)).

<a id="completion-chain-and-conditional-consequences"></a>
## Completion-chain placement and conditional trace/signature consequences

For a discrete group \(G\), the `A`-line problems and the \(\ell^1\)-assembly programme sit on the same six-stage chain of group-algebra completions:
\[
 \mathbb Z[G] \subset \mathbb C[G] \hookrightarrow \ell^1(G) \hookrightarrow C^*_r(G) \hookrightarrow \mathcal N(G) \hookrightarrow L^0\bigl(\mathcal N(G)\bigr).
\]
Across this chain, both assembly conjectures (Novikov, Bost, Baum–Connes, Farrell–Jones) and the `A`-line problems ([A0001](../tasks/Yin_T_A0001_v1.md#contract)–[A0005](../tasks/Yin_T_A0005_v1.md#contract)) ask how completely finite-subgroup induction generates projective modules, idempotents, or Hermitian forms at a given completion level.
Separating the exact hypotheses on \(\ell^1(G)\) clarifies what `Gu26` and `Gu26b` would imply if verified.

1. **Conditional consequences of `Gu26` Theorem 1.2 (rational projective \(L\)-theory assembly on \(\ell^1(G)\)):**
   `Gu26` Theorem 1.2 asserts that for every countable discrete group \(G\) and every \(j\in\mathbb Z\), the composite assembly and completion map
   \[
    H_j^G(\underline{E}G;\mathbf L_{\mathbb C})\otimes\mathbb Q \longrightarrow L_j(\mathbb C[G])\otimes\mathbb Q \longrightarrow L_j(\ell^1(G))\otimes\mathbb Q
   \]
   is an isomorphism (implying Novikov's conjecture on oriented homotopy invariance of higher signatures for all discrete groups).
   On a torsion-free countable discrete group \(G\), the canonical \(L^2\)-signature homomorphism \(\operatorname{sign}_G:L_0(\ell^1(G))\to\mathbb R\) and the augmentation signature \(\operatorname{sign}\circ\varepsilon:L_0(\ell^1(G))\to\mathbb Z\) agree on the image of \(H_0(BG;\mathbf L_{\mathbb C})\otimes\mathbb Q\) (by Atiyah's \(L^2\)-signature theorem on the rational assembly image).
   Conditionally on rational surjectivity of \(H_0(BG;\mathbf L_{\mathbb C})\otimes\mathbb Q\to L_0(\ell^1(G))\otimes\mathbb Q\), every Hermitian invertible matrix \(H\in\mathrm{GL}_k(\ell^1(G))\) satisfies \(\operatorname{sign}_G(H)=\operatorname{sign}(\varepsilon_k(H))\in\mathbb Z\);
   in particular, for every selfadjoint projection \(P=P^2=P^*\in M_k(\ell^1(G))\), applying this to the Hermitian involution \(H=2P-I_k\in\mathrm{GL}_k(\ell^1(G))\) yields
   \[
    2\operatorname{Tr}_G(P)-k = \operatorname{sign}_G(2P-I_k) = \operatorname{sign}\bigl(\varepsilon_k(2P-I_k)\bigr) = 2\operatorname{rank}_{\mathbb C}(\varepsilon_k(P))-k,
   \]
   and therefore \(\operatorname{Tr}_G(P)=\operatorname{rank}_{\mathbb C}(\varepsilon_k(P))\in\mathbb Z\).
2. **Conditional consequences of Bost \(K_0\)-assembly (`Gu26b`) and bounded-torsion trace quantization ([A0005](../tasks/Yin_T_A0005_v1.md#contract) / [S36](../strategies/Yin_S_A0036.md#route)):**
   Because \(\ell^1(G)\) is not a \(C^*\)-algebra in general, a non-selfadjoint idempotent \(e=e^2\in M_k(\ell^1(G))\) need not be similar inside \(M_k(\ell^1(G))\) to a selfadjoint projection.
   On a torsion-free countable discrete group \(G\), rational surjectivity of the degree-zero Bost assembly map \(K_0^G(EG)\otimes\mathbb Q\twoheadrightarrow K_0(\ell^1(G))\otimes\mathbb Q\) already forces \(\operatorname{Tr}_G(e)=\operatorname{Tr}_{\mathbb C}(\varepsilon_k(e))\in\mathbb Z\) for every idempotent \(e\in M_k(\ell^1(G))\) (matching [BCM04-U001](../audits/literature/BCM04/Yin_U001.md#amenable-projective-trace) and the separate trace-support statement of [Ope26h-U001](../audits/literature/Ope26h/Yin_U001.md#trace-support)).
   On a countable discrete group \(G\) with bounded torsion (\(\ell(G)<\infty\), the setting of [A0005](../tasks/Yin_T_A0005_v1.md#contract), [S36](../strategies/Yin_S_A0036.md#route), and [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#kls17-u001)), **integral** surjectivity of Bost assembly \(K_0^G(\underline{E}G)\twoheadrightarrow K_0(\ell^1(G))\) (as claimed in `Gu26b`), combined with Lück's modified trace theorem on the Baum–Connes assembly image (\(\tau_G(\mu_0(K_0^G(\underline{E}G)))=\sum_{F\le G,\ |F|<\infty}|F|^{-1}\mathbb Z=\ell(G)^{-1}\mathbb Z\)), implies
   \[
    \operatorname{Tr}_G(e)\in\frac{1}{\ell(G)}\mathbb Z
    \qquad\text{for every idempotent }e\in M_k(\ell^1(G)).
   \]
   Notably, working at the intermediate Banach algebra \(\ell^1(G)\) avoids reduced \(C^*_r(G)\) Baum–Connes surjectivity and injectivity failures on nonamenable and Kazhdan Property-(T) groups (compare [S36](../strategies/Yin_S_A0036.md#route) and [S48](../strategies/Yin_S_A0048.md#route)).
3. **The \(\ell^1\)-spectral-gap versus \(C^*_r(G)\)-spectral-gap caveat:**
   For a group-ring matrix \(A\in M_k(\mathbb C[G])\), Riesz holomorphic functional calculus places the kernel projection \(\pi_{\ker A}=\mathbf 1_{\{0\}}(|A|)\) inside \(M_k(\ell^1(G))\) whenever \(0\) is isolated in the **Banach-algebra spectrum** \(\sigma_{M_k(\ell^1(G))}(A^*A)\).
   On non-symmetric groups (including nonamenable groups containing \(F_2\) and exponential-growth groups where \(\ell^1(G)\) is not spectrally invariant in \(C^*_r(G)\)), a \(C^*_r(G)\)-spectral gap at \(0\) (giving \(\pi_{\ker A}\in M_k(C^*_r(G))\)) does not automatically imply \(\pi_{\ker A}\in M_k(\ell^1(G))\).
   Thus passing from \(\ell^1(G)\) to \(\mathcal N(G)\) encounters both an \(\ell^1\)-to-\(C^*_r(G)\) non-symmetry gap and the \(C^*_r(G)\)-to-\(\mathcal N(G)\) zero-spectral-gap obstruction below.

<a id="exact-non-implication-boundaries"></a>
## Exact non-implication boundaries relative to `A0001`–`A0008`

Even if both Novikov's conjecture (`Gu26`) and the full integral Bost isomorphism (`Gu26b`) hold for every countable discrete group, three precise mathematical barriers prevent direct deduction of the repository's main `A`-line targets.

1. **Zero spectral gap (infrared obstruction for [A0001](../tasks/Yin_T_A0001_v1.md#contract)–[A0005](../tasks/Yin_T_A0005_v1.md#contract)):**
   The kernel projection \(\pi_{\ker A}=\mathbf 1_{\{0\}}(|A|)\) of \(A\in M_k(\mathbb C[G])\) always lies in \(M_k(\mathcal N(G))\cap M_k(R_{\mathbb C}(G))\).
   Whenever \(0\) is an accumulation point of the positive spectrum of \(|A|\), the indicator \(\mathbf 1_{\{0\}}\) is discontinuous on \(\sigma(|A|)\), so \(\pi_{\ker A}\notin C^*(1,|A|)\) and regularized truncations \(\varepsilon^2(|A|^2+\varepsilon^2 I_k)^{-1}\) cannot converge in operator norm to \(\pi_{\ker A}\).
   Absence of a spectral gap at \(0\) does not by itself force \(\pi_{\ker A}\notin M_k(C^*_r(G))\): for \(G=\mathbb Z=\langle u\rangle\) and \(A=\operatorname{diag}(0,1-u)\in M_2(\mathbb Z[\mathbb Z])\), under the Fourier identification \(C^*_r(\mathbb Z)\cong C(\mathbb T)\) (\(u\mapsto z\)) the operator \(1-u\) acts as multiplication by \(1-z\), which has trivial kernel on \(L^2(\mathbb T)\) while its positive singular spectrum accumulates at \(0\), so \(\|\varepsilon^2(|A|^2+\varepsilon^2 I_2)^{-1}-\pi_{\ker A}\|=1\) for every \(\varepsilon>0\) (indeed \(\|f(|A|)-\pi_{\ker A}\|\ge 1\) for every \(f\in C([0,\infty))\) with \(f(0)=1\)), yet \(\pi_{\ker A}=\operatorname{diag}(1,0)\) already belongs to \(M_2(\mathbb Z[\mathbb Z])\subset M_2(\ell^1(\mathbb Z))\subset M_2(C^*_r(\mathbb Z))\).
   Conversely, genuine failure of descent to \(M_k(C^*_r(G))\) does occur even for integral matrices over torsion-free abelian groups: for \(G=\mathbb Z^2=\langle u,v\rangle\) and \(A=\begin{pmatrix}u-1 & v-1\\ 0 & 0\end{pmatrix}\in M_2(\mathbb Z[\mathbb Z^2])\) (Fourier symbol \(\begin{pmatrix}z-1 & w-1\\ 0 & 0\end{pmatrix}\) on \(\mathbb T^2\), equivalently the row \((u-1,v-1)\)), the kernel projection at \((z,w)\in\mathbb T^2\setminus\{(1,1)\}\) is
   \[
    \pi_{\ker A}(z,w)
      =\frac{1}{|z-1|^2+|w-1|^2}
       \begin{pmatrix}
        |w-1|^2 & -(w-1)\overline{(z-1)}\\
        -(z-1)\overline{(w-1)} & |z-1|^2
       \end{pmatrix},
   \]
   which has pointwise trace \(1\) almost everywhere (hence \(\operatorname{Tr}_{\mathbb Z^2}(\pi_{\ker A})=1\)) and is continuous on the open dense set \(\mathbb T^2\setminus\{(1,1)\}\), yet approaches \(\operatorname{diag}(1,0)\) along \(z=1,w\to 1\) and \(\operatorname{diag}(0,1)\) along \(w=1,z\to 1\); thus it admits no continuous representative on \(\mathbb T^2\) and satisfies \(\pi_{\ker A}\in M_2(\mathcal N(\mathbb Z^2))\setminus M_2(C^*_r(\mathbb Z^2))\).
   The sharpest internal witness is the torsion-free amenable class ([A0002](../tasks/Yin_T_A0002_v2.md#contract), [S10](../strategies/Yin_S_A0010.md#route)):
   the strictly stronger reduced \(C^*_r(G)\) Baum–Connes isomorphism \(K_*^G(\underline{E}G)\xrightarrow{\sim} K_*(C^*_r(G))\) is already proved unconditionally for all countable amenable groups by Higson–Kasparov ([HK97-U001](../audits/literature/HK97/Yin_U001.md#amenable-assembly)), which together with the assembly-trace theorem ([BCM04-U001](../audits/literature/BCM04/Yin_U001.md#assembly-trace)) forces the unnormalized matrix trace \(\operatorname{Tr}_G(P)\) of every projection (and idempotent) \(P\in M_k(C^*_r(G))\) to be an integer (excluding every nontrivial projection at the scalar level \(k=1\)), yet bridging from \(C^*_r(G)\) matrix-trace integrality (and scalar idempotent-freeness) to gapless kernel projections in \(M_k(\mathcal N(G))\)—where regularized truncations fail to converge in norm and \(\pi_{\ker A}\) need not lie in \(M_k(C^*_r(G))\)—remains the exact quasi-idempotent spectral-pinch barrier of [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration) and [C347 v7](../claims/Yin_C_A0347_v7.md#statement).
2. **Topological \(K_1^{\mathrm{top}}(\ell^1(G))\) blindness to Fuglede–Kadison determinants ([A0006](../tasks/Yin_T_A0006_v2.md#contract)–[A0008](../tasks/Yin_T_A0008_v2.md#contract)):**
   Even when an integral group-ring matrix \(B\in M_k(\mathbb Z[G])\) has a strict \(\ell^1\)-spectral gap with \(B^{-1}\in M_k(\ell^1(G))\), topological \(K\)- and \(L\)-theory assembly on \(\ell^1(G)\) imposes no lower bound on \(\det_{\mathcal N(G)}(B)\).
   Concretely, [C463](../claims/Yin_C_A0463_v1.md#statement) constructs a finitely presented torsion-free group \(G\) and a matrix \(B\in M_2(\mathbb Z[G])\) satisfying \(B^{-1}\in M_2(\ell^1(G))\) and \(\det_{\mathcal N(G)}(B)=2/3<1\), while [C462](../claims/Yin_C_A0462_v1.md#statement) constructs matrices \(A_m\in M_{2d+1}(\mathbb Z[G_D])\cap\mathrm{GL}_{2d+1}(\mathbb Q[G_D])\subset\mathrm{GL}_{2d+1}(\ell^1(G_D))\) with \(\mathcal P_{G_D}(A_m)=-m k_0\theta\log 2\to-\infty\).
   Structurally, \(K_1^{\mathrm{top}}(\ell^1(G))=\pi_0(\mathrm{GL}_\infty(\ell^1(G)))\) quotients out the identity connected component \(\mathrm{GL}_\infty^0(\ell^1(G))\), whereas \(\det_{\mathcal N(G)}(\exp X)=\exp\operatorname{Re}\operatorname{Tr}_G(X)\) already surjects onto \(\mathbb R_{>0}\) on \(\mathrm{GL}_\infty^0(\ell^1(G))\).
   Consequently, topological \(\ell^1\)-assembly cannot constrain real determinant sizes or complexity lower bounds in [A0006](../tasks/Yin_T_A0006_v2.md#contract)–[A0008](../tasks/Yin_T_A0008_v2.md#contract).
3. **Completion kernel of \(\mathbb C[G]\to\ell^1(G)\) versus algebraic Farrell–Jones and zero-divisor absence:**
   `Gu26` Theorem 1.2 yields rational split injectivity \(H_j(BG;\mathbf L_{\mathbb C})\otimes\mathbb Q\hookrightarrow L_j(\mathbb C[G])\otimes\mathbb Q\) (which suffices for Novikov's conjecture), with an isomorphism only after completion to \(L_j(\ell^1(G))\otimes\mathbb Q\).
   It leaves uncontrolled any algebraic classes in the kernel of \(\mathbb C[G]\to\ell^1(G)\), does not supply integral algebraic Farrell–Jones isomorphisms on \(\mathbb Z[G]\) (such as vanishing of Whitehead groups), and implies neither absence of zero divisors in \(\mathbb C[G]\) nor division-closure regularity \(D_{\mathbb C}(G)=R_{\mathbb C}(G)\) ([A0003](../tasks/Yin_T_A0003_v3.md#contract)).

<a id="methodological-transfer-interfaces"></a>
## Methodological transfer candidates from `Gu26` and audit gate

While the main assembly theorems do not resolve `A0001`–`A0008`, three operator-algebraic constructions in `Gu26` target obstacles closely aligned with active `A`-line strategies without assuming amenability, Property RD, group orderability, or finite-dimensional unitary microstates (in particular remaining applicable in principle to the representation-trivial finitely presented torsion-free universal group \(V_*\) of [C561](../claims/Yin_C_A0561_v1.md#statement)).

1. **Opposite-order two-path tensor algebra \(A_1\boxtimes A_2\cong A_1\otimes A_2^{\mathsf t}\), mixed product-ideal congruences, and curvature-corrected odd-derivation series (`Gu26` Sections 1.2, 4, 5.2, Lemmas 4.1–4.3):**
   To control an operator and its inverse simultaneously with small propagation, `Gu26` lifts group elements to \(U_g\boxtimes U_{g^{-1}}\) (acting in opposite word orders on two path factors interchanged by a graded exchange adjoint \(\sharp\)), upgrades cutoff errors by a pure polynomial identity from the sum ideal \(I_x+I_y\) to the mixed product ideal \(I_x I_y+I_y I_x\) for \(C\) and \(C^{-1}\) simultaneously (Lemmas 4.1–4.2), and solves the curvature-corrected Riccati odd-derivation series \(O-1+\partial W+W^2=0\) (Lemma 4.3).
   This two-sided generator-symmetric perturbation structure directly parallels KVV upper-triangular bimodule cotangent elimination in [A0009](../tasks/Yin_T_A0009_v1.md#contract) ([S50](../strategies/Yin_S_A0050.md#route)–[S52](../strategies/Yin_S_A0052.md#route)), right-commutator elimination in [S13](../strategies/Yin_S_A0013.md#route), and cross-corner comultiplication pairings in [S35](../strategies/Yin_S_A0035.md#route).
2. **Fixed-degree polynomial \((S^2)^m\) Bott localization to finite-subset stabilizers before holomorphic idempotent correction (`Gu26` Section 3, Lemmas 3.1–3.2):**
   `Gu26` observes that applying holomorphic idempotent correction \((1+4(v^2-v))^{-1/2}\) directly to a quasi-idempotent causes group-support propagation to diverge—the same propagation blowup obstructing quasi-idempotent pinching in [S10](../strategies/Yin_S_A0010.md#route) and [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration).
   By reversing the order—first applying fixed-degree polynomial \((S^2)^m\) Bott products over probability-measure mass gaps to pin supports onto left-translation orbits of nonempty finite subsets \(U_j(z)\subset G\) (whose stabilizers are automatically finite subgroups \(H\le G\)) and performing power-series idempotent correction only inside those finite-stabilizer blocks—`Gu26` isolates a finite-subgroup localization order relevant to [S10](../strategies/Yin_S_A0010.md#route) and [S36](../strategies/Yin_S_A0036.md#route).
3. **Row-transpose projective tensor norm \(\|\cdot\|_{\mathrm{pr}}\) (`Gu26` eq. (1.3)):**
   This Banach norm closes small-propagation matrix operators inside \(\mathcal B(\mathcal H)\widehat\otimes\ell^1(G)\) using only absolute summability along rows, without requiring Property RD, bi-orderability, or finite-dimensional representations, providing a microstate-free norm template relevant to [S49](../strategies/Yin_S_A0049.md#route) and [S50](../strategies/Yin_S_A0050.md#route) on \(V_*\).

### Audit and adoption gate

Neither `Gu26` (`hexagon:2612.04025v1`) nor `Gu26b` (`hexagon:2612.02514v3`) has been audited here ([Gu26/readme.md](../audits/literature/Gu26/readme.md)), and no repository Claim may rely on their assembly theorems without a primary-source proof audit.
If an active route later borrows the self-contained algebraic or Banach-algebraic arguments of `Gu26` (in particular Lemmas 3.1–3.2 on finite-stabilizer Bott localization or Lemmas 4.1–4.3 on mixed product-ideal congruences and odd-derivation correction), those statements should be extracted and proved independently or audited line by line into a `Gu26/Yin_U001.md` source unit before adoption.
