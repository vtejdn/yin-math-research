---
author: Yin
---

# PT11: affiliated-operator group cohomology, weak-Atiyah free-subgroup splitting, and wq-normal cocycle untwisting

<a id="pt11-u001"></a>
## Source scope and inspection depth

The inspected source is the [arXiv v2 preprint edition](readme.md#arxiv-v2-edition) (`arXiv:0708.4327v2`, 18 March 2010, 24 pages, printed and PDF pages equal).
All 24 pages of `arXiv:0708.4327v2` were read directly on 12 December 2026, with line-by-line checking of the proofs of Theorem 2.2 (for \(k=1\)), Corollary 2.4, Theorems 2.5 and 2.6, Theorem 3.2, Proposition 3.5, Theorem 4.1, Lemma 4.3, Corollaries 4.7 and 4.8, Lemma 5.2, Theorem 5.6, Lemma 6.5, Theorems 6.6 and 6.9, and Propositions 7.1--7.7.
This is a direct source reading and self-checked proof/applicability inspection for Yin, not an independent project review or a collation with the published 2011 *Inventiones Mathematicae* text.
Foundational external inputs cited by the authors---specifically self-injectivity of \(\mathcal UG\) (Berberian [6] and Goodearl [21]), dimension preservation under rank-dense inclusions and flat \(\mathcal UG\)-extension (Reich [42] and Thom [46]), vanishing of zero-dimension dual \(\mathcal UG\)-modules (Thom [47], Corollaries 3.3--3.4), and discrete measured groupoid Ext/index foundations (Sauer--Thom [43])---are accepted at their stated interfaces rather than re-audited in their primary papers.

<a id="rank-dense-and-affiliated-cohomology"></a>
## Affiliated operators, rank-dense inclusions, and first L2-cohomology

Throughout `arXiv:0708.4327v2`, \(G\) denotes a countable discrete group, \(\ell^2 G\) the Hilbert space with orthonormal basis \(G\), \(LG=\lambda(G)''\) and \(RG=\rho(G)''=(LG)'\) the left and right group von Neumann algebras with canonical trace \(\tau\), and \(\mathcal UG\) the ring of closed densely defined operators on \(\ell^2 G\) affiliated with \(LG\) (Section 1, p. 1, and Section 2, pp. 4--5; in Yin's notation, \(\mathcal N(G)=LG\) and \(U_G=L^0(\mathcal N(G))=\mathcal UG\)).
For any left \(G\)-module \(M\), a \(1\)-cocycle is a map \(c:G\to M\) satisfying
\[
 c(gh)=g\cdot c(h)+c(g)
 \qquad(\forall g,h\in G),
\]
and \(c\) is inner when \(c(g)=(g-1)\xi\) for some \(\xi\in M\); the spaces of \(1\)-cocycles, inner \(1\)-cocycles, and first cohomology are \(Z^1(G;M)\), \(B^1(G;M)\), and \(H^1(G;M)=Z^1(G;M)/B^1(G;M)\) (Section 1, p. 1, and Section 2.1, p. 6).
Because left translation by \(G\) commutes with right multiplication in \(\mathcal UG\), the chain \(LG\subset\ell^2 G\subset\mathcal UG\) is a chain of \((G,LG)\)-bimodules (with \(Z^1(G;\mathcal UG)\), \(B^1(G;\mathcal UG)\), and \(H^1(G;\mathcal UG)\) carrying right \(\mathcal UG\)-module structures).

On p. 6, an inclusion \(M_1\subset M_2\) of right \(LG\)-modules is defined to be *rank dense* if for every \(\xi\in M_2\) there exists an increasing sequence of projections \(p_n\uparrow 1\) in \(LG\) (acting on the right, equivalently in \(RG\)) such that \(\xi p_n\in M_1\) for all \(n\in\mathbb N\).
Lemma 2.1 (p. 5, where the statement writes \(\mathcal UG\) as a minor notation slip for the ring \(\mathcal U(M)\) of operators affiliated with a general finite tracial von Neumann algebra \((M,\tau)\)) recalls that \(\mathcal U(M)\) is self-injective, giving \(\operatorname{hom}_{\mathcal UG}(H_n(G;\mathcal UG),\mathcal UG)\cong H^n(G;\mathcal UG)\) in equation (2) on p. 5.

**Theorem 2.2 and Remark 2.3 (p. 6).**
For every countable discrete group \(G\) and degree \(k\), Lück's dimension function \(\dim_{LG}\) satisfies
\[
 \beta_k^{(2)}(G)
 =\dim_{LG}H^k(G,\mathcal UG)
 =\dim_{LG}H^k(G,\ell^2 G)
 =\dim_{LG}H^k(G,LG),
\]
and if \(\beta_k^{(2)}(G)=0\), then \(H^k(G,\mathcal UG)=0\) identically (not merely of zero dimension).
By Remark 2.3 (p. 6), for every subgroup \(H\subset G\), \(\beta_1^{(2)}(H)=\dim_{LG}H^1(H,\mathcal UG)\), and \(H^1(H,\mathcal UG)=0\) if and only if \(\beta_1^{(2)}(H)=0\).

*Checked proof mechanism and minor finite-group detail.*
The source writes the proof of Theorem 2.2 for \(k=1\) on p. 6.
When \(G\) is infinite, no nonzero \(\xi\in\mathcal UG\) is fixed by all of \(G\), so \(B^1(G;M)\cong M\) for \(M\in\{LG,\ell^2 G,\mathcal UG\}\), and \(LG\subset\ell^2 G\subset\mathcal UG\) are rank-dense inclusions.
(When \(G\) is finite, \(\beta_1^{(2)}(G)=0\) and averaging \(\xi:=-|G|^{-1}\sum_{h\in G}c(h)\in\mathcal UG\) already shows directly that \(H^1(G,\mathcal UG)=0\), even though \(B^1(G;M)\cong M/M^G\).)
For the middle column \(Z^1(G;LG)\subset Z^1(G;\ell^2 G)\subset Z^1(G;\mathcal UG)\), given \(c\in Z^1(G;\mathcal UG)\) and summable \(\varepsilon_g>0\) (\(g\in G\)), each \(c(g)\in\mathcal UG\) admits a right projection \(p_g\) of trace larger than \(1-\varepsilon_g\) with \(c(g)p_g\in LG\); setting \(p:=\bigwedge_{g\in G}p_g\) gives \(\tau(p)>1-\sum_{g\in G}\varepsilon_g\) and \((cp)(g)=c(g)p\in LG\) for all \(g\in G\), proving rank density.
Rank-dense dimension isomorphism ([46]) equates the three \(\dim_{LG}H^1\) values, and Thom's dual-vanishing criterion ([47], Corollary 3.3) upgrades \(\beta_1^{(2)}(G)=0\) to literal vanishing \(H^1(G,\mathcal UG)=0\).

**Corollary 2.4 and Theorems 2.5--2.6 (pp. 7--8).**
For non-amenable countable \(G\), Corollary 2.4 proves \(\beta_1^{(2)}(G)=0\iff H^1(G,\ell^2 G)=0\) without finite generation by partitioning unity \(\{p_n\}_{n\in\mathbb N}\subset RG\) so that \(p_n c(g)\in\ell^2 G\) and gluing inner generators \(\xi=\sum_n\xi_n\in\mathcal UG\).
For countable amenable \(G\), Theorem 2.5 proves that every \(c\in Z^1(G;\ell^2 G)\) has the form \(c(g)=(g-1)\xi\) for some \(\xi\in\mathcal UG\) (since \(\beta_1^{(2)}(G)=0\implies H^1(G,\mathcal UG)=0\)), and using a partition of unity \(\{p_m\}\subset RG\) with \(p_m\xi\in\ell^2 G\) together with mixing \(\lim_{g\to\infty}\|(g-1)p_m\xi\|_2^2=2\|p_m\xi\|_2^2\) shows that \(c\) is either bounded (when \(\sum_m\|p_m\xi\|_2^2<\infty\), i.e., \(\xi\in\ell^2 G\)) or proper (when \(\sum_m\|p_m\xi\|_2^2=\infty\)).
Conversely, Theorem 2.6 shows that if \(\beta_1^{(2)}(G)\ne 0\) and \(G\) contains an infinite amenable subgroup \(H\), then \(\mathrm{res}^G_H:H^1(G,\ell^2 G)\to H^1(H,\ell^2 G)\) is non-injective and yields an \(\ell^2\)-cocycle on \(G\) that is neither bounded nor proper.

<a id="presentations-and-weak-atiyah-splitting"></a>
## Presentation lower bounds and the weak-Atiyah free-subgroup decomposition

In Section 3 (pp. 8--11, with convention \(|G|^{-1}=0\) for infinite \(G\)), Proposition 3.1 recalls the Mayer--Vietoris bound for \(G=A*_C B\) and notes on p. 9 that for an HNN extension \(G=A*_B\),
\[
 \beta_1^{(2)}(G)\ge\left(\beta_1^{(2)}(A)-\frac{1}{|A|}\right)-\left(\beta_1^{(2)}(B)-\frac{1}{|B|}\right),
\]
with equality when \(\beta_1^{(2)}(B)=0\) (citing Brown--Dykema--Jung [11], Appendix A).
Theorem 3.2 (pp. 9--10) proves that for an infinite countable group \(G=\langle G_1,\ldots,G_n\mid r_1^{w_1},\ldots,r_k^{w_k}\rangle\) (\(r_j\in G_1*\cdots*G_n\), \(w_j\ge 1\)) that is irredundant in the sense that \(r_i^l\ne e\) in \(G\) for \(1<l<w_i\) (note that \(r_i\ne e\) when \(w_i\ge 2\) is also tacitly used so that \(r_i\) has exact order \(w_i\) in \(G\)),
\[
 \beta_1^{(2)}(G)\ge n-1+\sum_{i=1}^n\left(\beta_1^{(2)}(G_i)-\frac{1}{|G_i|}\right)-\sum_{j=1}^k\frac{1}{w_j}.
\]
In the proof on p. 10, the printed expansion \(c(r_j^{w_j})=\sum_{l=1}^{w_j}r_j^l\cdot c(r_j)\) equals the true cocycle sum \(\sum_{l=0}^{w_j-1}r_j^l\cdot c(r_j)\) because \(r_j^{w_j}=e\) in \(G\), confining the image of evaluation at \(r_j^{w_j}\) to the right ideal generated by the trace-\(1/w_j\) projection \(w_j^{-1}\sum_{l=0}^{w_j-1}r_j^l\).
Proposition 3.5 (pp. 10--11) gives \(\beta_1^{(2)}(G)\ge n-1-\dim_{LG}(R_{\mathrm{ab}}\otimes_{\mathbb ZG}\mathcal UG)\) for any presentation \(1\to R\to F_n\to G\to 1\).

<a id="weak-atiyah-condition-star"></a>
Section 4.1 (p. 11) studies torsion-free countable discrete groups \(G\) and isolates the integral weak-Atiyah condition:
\[
 (\star)\qquad\text{Every nontrivial element of }\mathbb ZG\text{ acts without kernel on }\ell^2 G.
\]
Two basic affiliated-operator facts underlie Section 4:

1. Without assuming \((\star)\), every infinite-order element \(g\in G\) has \(1-g\) invertible in \(\mathcal UG\) (p. 11, because \(\lambda(g)\) is a Haar unitary so \(1-\lambda(g)\) has trivial kernel on \(\ell^2 G\)).
2. Under \((\star)\), if \(x\in\mathbb ZG\) and \(0\ne\xi\in\mathcal UG\) satisfy \(x\xi=0\) in \(\mathcal UG\), then choosing a spectral cut \(p\in RG\) with \(\xi p\in\ell^2 G\setminus\{0\}\) gives \(x(\xi p)=(x\xi)p=0\) in \(\ell^2 G\), so \((\star)\) forces \(x=0\) in \(\mathbb ZG\subset\mathbb CG\) (supplying the implicit bridge on p. 12 line 8 of the proof of Theorem 4.1(iii)).

**Theorem 4.1 and Lemma 4.3 (pp. 11--12).**
For every torsion-free discrete countable group \(G\), partitioning \(\dot G:=G\setminus\{e\}\) by \(g\sim h\iff(\forall c\in Z^1(G;\mathcal UG),\ c(g)=0\Leftrightarrow c(h)=0)\) (iterated transfinitely while any piece has positive \(\beta_1^{(2)}\)) produces a family of malnormal subgroups \(\{G_i\mid i\in I\}\) with \(\dot G=\bigsqcup_{i\in I}\dot G_i\) and \(\beta_1^{(2)}(G_i)=0\) for all \(i\in I\); if \(G\) satisfies \((\star)\), then \(G_i\) is free from \(G_j\) (that is, \(\langle G_i,G_j\rangle\cong G_i*G_j\)) whenever \(i\ne j\).
More generally, Lemma 4.3 (p. 12) proves that if \(G\) is torsion-free and satisfies \((\star)\), \(H\subset G\) is a subgroup, and the restriction map
\[
 \mathrm{res}^G_H:H^1(G,\mathcal UG)\longrightarrow H^1(H,\mathcal UG)
\]
is *not* injective, then any nontrivial cocycle \(c\in Z^1(G;\mathcal UG)\) vanishing on \(H\) and any \(h\in G\) with \(c(h)=(h-1)\xi\ne 0\) satisfy \(\langle h,H\rangle\cong\mathbb Z*H\).
Indeed, if \(w=w_1 v_1\cdots w_n v_n=e\) were a shortest nontrivial alternating word with \(w_k\in\langle h\rangle\setminus\{e\}\) and \(v_k\in H\setminus\{e\}\) (or vice versa), expanding \(0=c(w)\) using \(c|_H=0\) and \(c(h^m)=(h^m-1)\xi\) produces a nonzero integral group-ring sum \(x=\sum_k u_k(v_k-1)\in\mathbb ZG\) (with distinct coset prefixes by minimality) annihilating \(\xi\ne 0\), contradicting \((\star)\).
Corollaries 4.7 and 4.8 (p. 13) iterate Lemma 4.3 to obtain the Freiheitssatz (any \(n\)-element generating set of a torsion-free group satisfying \((\star)\) contains a free basis of rank \(\lceil\beta_1^{(2)}(G)\rceil+1\) when \(\beta_1^{(2)}(G)>0\)) and uniform exponential growth \(e_S(G)\ge 2\lceil\beta_1^{(2)}(G)\rceil+1\).

<a id="wq-and-ws-normality-definitions"></a>
## Subgroup normality hierarchy and cocycle untwisting

Section 5.1 (p. 14) defines the following hierarchy for an infinite subgroup \(H\subset G\) of a countable discrete group \(G\):

- \(H\) is *s-normal* in \(G\) if \(gHg^{-1}\cap H\) is infinite for every \(g\in G\).
- \(H\) is *q-normal* in \(G\) if \(gHg^{-1}\cap H\) is infinite for a set of elements \(g\in G\) that generates \(G\).
- \(H\) is *ws-normal* (respectively *wq-normal*, following Popa [38, 40]) in \(G\) if there exist an ordinal \(\alpha\) and an ascending chain \(\{H_\beta\}_{\beta\le\alpha}\) of subgroups with \(H_0=H\), \(H_\alpha=G\), and \(\bigcup_{\beta<\gamma}H_\beta\) \(s\)-normal (respectively \(q\)-normal) in \(H_\gamma\) for every \(0<\gamma\le\alpha\).

Lemma 5.2 (p. 14) characterizes \(wq\)-normality without ordinals: an infinite subgroup \(H\subset G\) is \(wq\)-normal in \(G\) if and only if for every intermediate subgroup \(H\subset K\subsetneq G\) there exists \(g\in G\setminus K\) such that \(gKg^{-1}\cap K\) is infinite.

**Theorem 5.6 (p. 15) and Theorem 5.12 (pp. 16--20).**
1. If \(H\subset G\) is an infinite \(wq\)-normal subgroup of a countable discrete group \(G\), then \(\mathrm{res}^G_H:H^1(G,\mathcal UG)\to H^1(H,\mathcal UG)\) is injective, and therefore \(\beta_1^{(2)}(H)\ge\beta_1^{(2)}(G)\).
2. If \(H\subset G\) is an infinite-index, infinite \(ws\)-normal subgroup with \(\beta_1^{(2)}(H)<\infty\), then \(\beta_1^{(2)}(G)=0\).

*Checked proof mechanism of Theorem 5.6 and minor Section 6--7 slips.*
In Theorem 5.6 (p. 15), if \([c]\in\ker(\mathrm{res}^G_H)\), subtracting an inner cocycle makes \(c|_H\equiv 0\), so \(K:=\{g\in G:c(g)=0\}\) is a subgroup containing \(H\).
For any \(g\in G\) and any \(k\in gKg^{-1}\cap K\), both \(c(k)=0\) and \(c(g^{-1}kg)=0\), so \(kc(g)=c(kg)=c(g(g^{-1}kg))=c(g)\), meaning \((1-k)c(g)=0\) in \(\mathcal UG\).
Cutting \(c(g)\) on the right by projections \(p_n\uparrow 1\) in \(RG\) with \(c(g)p_n\in\ell^2 G\) yields \((1-k)(c(g)p_n)=0\) for infinitely many \(k\in gKg^{-1}\cap K\), which forces \(c(g)p_n=0\) by strong mixing of \(\lambda\) and hence \(c(g)=0\) by rank-metric approximation; Lemma 5.2 then forces \(K=G\).
In Section 6, Theorem 5.12 is deduced by passing to a Bernoulli translation groupoid \(X\rtimes G\) containing finite-index subgroupoids of arbitrarily large index above \(X\rtimes H\) (Lemmas 6.1--6.2, citing Sauer--Thom [43], Lemma 3.7) and extending \(ws\)-normal injectivity to groupoids (Theorem 6.9).
Note two harmless typographical slips in Sections 6--7: on p. 18 line 22 in the proof of Theorem 6.6, \((A\cap(gh^{-1}g^{-1})A)\times\{ghg^{-1}\}\) should read \((A\cap(ghg^{-1})A)\times\{ghg^{-1}\}\) (Lemma 6.5 still gives infinite measure over the infinite subgroup \(H\cap g^{-1}Hg\)), and on p. 21 line 2 in Proposition 7.2, \(\sum_{\alpha\in V}\beta_1^{(2)}(G_i)\) means \(\sum_{\alpha\in V}\beta_1^{(2)}(G_\alpha)\).

<a id="applicability-boundary-for-scaling-hnn"></a>
## Applicability boundary for scaling HNN extensions and Atiyah routes

`PT11` clarifies a decisive structural distinction for the scaling HNN test group \(G_{\mathrm{sc}}=\langle V,t\mid tbt^{-1}=b^2\rangle\) with \(V=\Gamma(3)\cong F_N\) ([L94](../../../ledger/Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure)):

1. **Untwisted left-module cocycles carry no HNN edge degree of freedom on \(G_{\mathrm{sc}}\).**
   Because \(G_{\mathrm{sc}}=\langle V,t\rangle\) and \(tVt^{-1}\cap V\supset\langle b^2\rangle\) is infinite, \(V\subset G_{\mathrm{sc}}\) is *\(q\)-normal* (though not \(s\)-normal).
   Hence Theorem 5.6 applies directly without any Atiyah hypothesis on \(G_{\mathrm{sc}}\): the restriction map \(\mathrm{res}^{G_{\mathrm{sc}}}_V:H^1(G_{\mathrm{sc}},\mathcal UG_{\mathrm{sc}})\to H^1(V,\mathcal UG_{\mathrm{sc}})\) is **injective** (indeed, if \(c\in Z^1(G_{\mathrm{sc}};\mathcal UG_{\mathrm{sc}})\) vanishes on \(V\), then \(0=c(b^2)=c(tbt^{-1})=(1-b^2)c(t)\) forces \(c(t)=0\) because \(1-b^2\in(\mathcal UG_{\mathrm{sc}})^\times\)), and \(\beta_1^{(2)}(G_{\mathrm{sc}})=\beta_1^{(2)}(V)=N-1>0\) by the HNN equality remark after Proposition 3.1 (since \(\beta_1^{(2)}(\langle b\rangle)=0\)).
   Consequently, Lemma 4.3 cannot split off \(t\) freely from \(V\), and untwisted cocycles in \(Z^1(G_{\mathrm{sc}};\mathcal UG_{\mathrm{sc}})\) are uniquely determined by their restriction to \(V\).
2. **Bimodule Bass--Serre derivations versus untwisted cocycles.**
   To differentiate with respect to the stable letter \(t\) while vanishing on \(V\), one must use a *bimodule* derivation \(d:\mathbb CG_{\mathrm{sc}}\to M\) satisfying \(d(gh)=g\cdot d(h)+d(g)\cdot h\), for which \(tb=b^2 t\) requires \(d(t)\cdot b=b^2\cdot d(t)\) (satisfied by \(d_{\mathcal T}(t)=1\otimes_{\mathcal U\langle b\rangle}t\) in the amalgamated bimodule \(\mathcal UG_{\mathrm{sc}}\otimes_{\mathcal U\langle b\rangle}\mathcal UG_{\mathrm{sc}}\), not in the untwisted left module \(\mathcal UG_{\mathrm{sc}}\)).
3. **Direction of Condition \((\star)\).**
   In Section 4, Condition \((\star)\) (absence of \(\ell^2\)-zero divisors in \(\mathbb ZG\)) is an *input hypothesis* used to deduce free-subgroup splittings from non-injective cohomology restriction; `PT11` does not prove \((\star)\) or rational/affiliated rank integrality for new HNN extensions.
