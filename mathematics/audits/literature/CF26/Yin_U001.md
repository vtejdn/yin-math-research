---
author: Yin
---
# Chakraborty and Flores: cocycle-hyperlinearity permanence under HNN extensions and central extensions

<a id="cf26-u001"></a>
## Twisted group von Neumann algebras, Schur-multiplier inflation on \(\operatorname{SL}_n(\mathbb Z)\), and amenable-edge graph-of-groups permanence

The inspected edition is [arXiv:2609.40246v1](readme.md#yin) (30 September 2026, 26 pages), read across all 26 pages on 15 December 2026 UTC at full statement, proof-architecture, and external-dependency depth (not yet an independent full-chain proof review).
Pages 23--24 carry an explicit disclosure of AI assistance during exploration and exposition.

### Definitions and main statements

For a countable discrete group \(G\) and a normalized circle-valued \(2\)-cocycle \(\sigma\in Z^2(G,\mathbb T)\) (\(\sigma(g,h)\sigma(gh,k)=\sigma(g,hk)\sigma(h,k)\), \(\sigma(e,g)=\sigma(g,e)=1\)), let \(L_\sigma(G)\) denote the twisted group von Neumann algebra generated on \(\ell^2(G)\) by \(\lambda_\sigma(g)\delta_h=\sigma(g,h)\delta_{gh}\) with canonical faithful normal trace \(\tau(T)=\langle\delta_e,T\delta_e\rangle\).
`Section 3` (pp. 7--11, adapting `Rad08` Proposition 2.5 and `Oza04` Proposition 7.1) proves that trace-preserving embeddability of \((L_\sigma(G),\tau)\) into \((R^\omega,\tau_\omega)\) is equivalent to **\(\sigma\)-hyperlinearity**: for every finite \(F\subseteq G\) and \(\varepsilon>0\), there exist \(k\ge 1\) and \(\rho:G\rightarrow U(k)\) such that \(\|\rho(g)\rho(h)-\sigma(g,h)\rho(gh)\|_2<\varepsilon\) for \(g,h\in F\) and \(|\operatorname{tr}_k(\rho(g))|<\varepsilon\) for \(g\in F\setminus\{e\}\); equivalently, the central extension \(1\rightarrow\mathbb Z/m\mathbb Z\rightarrow\widetilde G_\sigma\rightarrow G\rightarrow 1\) (when \(\sigma\) takes values in \(\mu_m\subset\mathbb T\)) maps the central generator to \(\zeta_m I_k\) in approximate Hilbert--Schmidt representations.

1. **All central extensions and \(2\)-cocycles of \(\operatorname{SL}_n(\mathbb Z)\) are cocycle-hyperlinear (Theorem B / Section 4, pp. 2--3, 12--15):**
   For every \(n\ge 2\) and every \(\sigma\in Z^2(\operatorname{SL}_n(\mathbb Z),\mathbb T)\), \((L_\sigma(\operatorname{SL}_n(\mathbb Z)),\tau)\) embeds trace-preservingly into \(R^\omega\).
   Crucially, `Section 4` proves this by classical algebraic K-theory (`Milnor` / `Steinberg` / `van der Kallen`): for \(n=2\), \(\operatorname{SL}_2(\mathbb Z)\cong(\mathbb Z/4\mathbb Z)*_{\mathbb Z/2\mathbb Z}(\mathbb Z/6\mathbb Z)\) is virtually free; for \(n\ge 3\), the congruence quotient \(\operatorname{SL}_n(\mathbb Z)\rightarrow\operatorname{SL}_n(\mathbb Z/4\mathbb Z)\) induces a surjection (isomorphism for \(n\ge 5\), and explicit check for \(n=3,4\)) on \(H^2(-,\mathbb T)\), so every \(2\)-cocycle on \(\operatorname{SL}_n(\mathbb Z)\) is cohomologous to the inflation of a \(2\)-cocycle from the **finite** quotient \(\operatorname{SL}_n(\mathbb Z/4\mathbb Z)\)!
2. **Permanence under amalgamated free products and HNN extensions over amenable subgroups (Theorem C / Section 5, pp. 3, 15--22):**
   - **Untwisted / cocycle-untwisted graph-of-groups permanence (`Proposition 5.1`, `Theorem 5.12`, `Corollary 5.17`, pp. 15, 19--22):**
     If \(G_1,G_2\) are hyperlinear (or \(\sigma_i\)-hyperlinear with compatible cocycles) and \(A\le G_i\) is **amenable** (in particular, if \(A\) is **finite**), then the amalgamated free product \(G_1*_A G_2\) is hyperlinear; similarly, if \(H\) is hyperlinear and \(\theta:A\xrightarrow{\sim} B\) is an isomorphism between **amenable** (in particular, **finite**) subgroups \(A,B\le H\), then the HNN extension \(\operatorname{HNN}(H,A,B,\theta)\)—and by finite induction any finite multiple HNN extension over finite subgroups—is hyperlinear!
   - **External operator-algebraic inputs of Section 5:**
     For amalgamated free products over amenable von Neumann subalgebras, `CF26` invokes Brown--Dykema--Jung (`BDJ08` Theorem 4.3, extending Brown--Dykema `Oza04` Proposition 7.3 for finite-dimensional amalgamated subalgebras); for HNN extensions over amenable subalgebras, `CF26` invokes Fima--Freslon (`FF14` Corollary 6.10; compare also Ueda `Ued08` Proposition 2.1, already audited locally in [Ued08/Yin_U001](../Ued08/Yin_U001.md#ued08-u001), which embeds the HNN von Neumann algebra over any finite subgroup \(K\) directly into a \(2\times 2\) matrix amplification of an amalgamated free product over \(M_2(\mathcal N(K))\)!).

### Strategic consequences for [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract)

1. **Exclusion of \(\operatorname{SL}_n(\mathbb Z)\) central extensions as nonsofic determinant counterexamples:**
   Because Theorem B shows every finite-order central extension of \(\operatorname{SL}_n(\mathbb Z)\) (\(n\ge 2\)) pulls back from the finite congruence quotient \(\operatorname{SL}_n(\mathbb Z/4\mathbb Z)\), every central extension of \(\operatorname{SL}_n(\mathbb Z)\) by a finite cyclic group is actually **residually finite (hence sofic)** and therefore automatically satisfies Lück's determinant bound \(D(G)\) by [ES05/Yin_U001](../ES05/Yin_U001.md#es05-u001)!
   Genuine hyperlinear nonsofic central extensions for testing \(D(G)\) must therefore use \(S\)-arithmetic, rational, or free-by-Kazhdan quotients whose \(H^2\) class does not factor through finite quotients, such as [C467](../../../claims/Yin_C_A0467_v1.md#statement) or [BJ26/Yin_U001](../BJ26/Yin_U001.md#bj26-u001).
2. **Exact reduction of hyperlinearity across finite-subgroup multiple HNN extensions:**
   Because finite subgroups \(K\) have finite-dimensional group von Neumann algebras \(\mathcal N(K)=\mathbb C[K]\), combining [Ued08/Yin_U001](../Ued08/Yin_U001.md#ued08-u001) Proposition 2.1 with Ozawa's finite-dimensional amalgamated free-product permanence ([Oza04](../../../literature/pdf/Oza04.pdf#page=24) Proposition 7.3 / Brown--Dykema, or `CF26` Corollary 5.17 via `FF14` Corollary 6.10) implies that any finite multiple HNN extension \(G\) of a base group \(H\) over **finite** subgroups is hyperlinear **if and only if** \(H\) is hyperlinear!
   Applied to Jaikin-Zapirain's word-hyperbolic multiple HNN extension \(G\) of \(H=N\times C_\ell\) over \((\mathbb Z/\ell\mathbb Z)^3\) ([JZ26/Yin_U001](../JZ26/Yin_U001.md#jz26-u001)), hyperlinearity of the wreath-free determinant-violating group \(G\) reduces without loss to hyperlinearity of the 2-dimensional CAT(-1) polygon complex \(N\) of finite abelian groups.
