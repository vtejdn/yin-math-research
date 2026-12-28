---
author: Yin
---

# Index-two Tamari-Ore crossed-product height dichotomy and collapse of torsion-free elementary-amenable quotients

When a countable torsion-free amenable group \(H\) contains an index-two normal subgroup \(N\triangleleft_2 H\) whose division closure \(D_{\mathbb C}(N)\) is already a skew field, Følner dimension counting identifies \(D_{\mathbb C}(N)=\operatorname{Frac}(\mathbb C[N])\) and collapses the zero-divisor question on \(\mathbb C[H]\) to a single involutive unit equation \(\alpha_t(v)n_0 v=1\) in \(D_{\mathbb C}(N)^\times\).
Whenever \(N\) admits a surjective homomorphism \(\eta\colon N\twoheadrightarrow\mathbb Z\), pairing \(\eta\) with \(\eta\circ\alpha_t\) unconditionally rules out zero divisors when the invariant height translation is odd, reduces even invariant translation to \(b_1(H)>0\) ([C513](Yin_C_A0513_v1.md#statement)), and isolates the sole \(b_1(H)=0\) bottleneck to anti-invariant heights \(\eta\circ\alpha_t=-\eta\) where every solution must have zero \(\eta\)-width in the skew Euclidean principal ideal domain \(D_{\mathbb C}(\ker\eta)[c^{\pm1};\operatorname{Ad}_c]\).
Pairing Promislow's virtually abelian group \(P\) ([C776](Yin_C_A0776_v1.md#the-fourteen-labels)) in a wreath product over any finitely generated torsion-free non-elementary amenable group \(\mathcal B\) produces an explicit finitely generated torsion-free amenable benchmark schema \(G_{\mathrm{test}}(\mathcal B)\) that escapes elementary amenability, virtual local indicability, and residual torsion-free elementary amenability simultaneously while reducing to a two-step index-\(4\) crossed product whenever \(\mathcal B\) is locally indicable.

These results were obtained for Yin on 28 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S10](../strategies/Yin_S_A0010.md#route), and revised in `v2` following [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v1-finding).

## Statement

1. **Index-two Tamari--Ore crossed-product criterion and \((\eta,\eta\circ\alpha_t)\) height dichotomy.**
   Let \(H\) be a countable torsion-free amenable group containing an index-two normal subgroup \(N\triangleleft_2 H\) (\(H=N\sqcup tN\), \(t^2=n_0\in N\setminus\{1\}\), \(\alpha_t(n)=tnt^{-1}\)) for which \(D_{\mathbb C}(N)\) is a skew field.
   * The ring \(\mathbb C[N]\) is a two-sided Ore domain with \(D_{\mathbb C}(N)=\operatorname{Frac}(\mathbb C[N])\), and \(D_{\mathbb C}(H)=D_{\mathbb C}(N)\oplus t D_{\mathbb C}(N)\) inside \(L^0(\mathcal N(H))\).
     Moreover, \(D_{\mathbb C}(H)\) fails to be a skew field (equivalently, \(\mathbb C[H]\) has a nonzero zero divisor) if and only if there exists \(v\in D_{\mathbb C}(N)^\times\) satisfying
     \[
       \alpha_t(v)\,n_0\,v=1\qquad\bigl(\text{equivalently }(tv)^2=1\bigr). \tag{1}
     \]
     Whenever (1) holds, every nontrivial self-adjoint projection \(e=e_++te_-\in D_{\mathbb C}(H)\cap\mathcal N(H)\) satisfies \(e_-\in D_{\mathbb C}(N)^\times\cap\mathcal N(N)\), \(\tau_H(e)=\tau_N(e_+)=1/2\), and clears a common right Ore denominator \(0\ne b_0\in\mathbb C[N]\) to \(eb_0=a\in\mathbb C[H]\) with \(0\in\sigma_{C_r^*(N)}(b_0^*b_0)\).
   * Suppose \(N\) admits a surjective homomorphism \(\eta\colon N\twoheadrightarrow\mathbb Z\), and put \(\eta'=\eta\circ\alpha_t\colon N\twoheadrightarrow\mathbb Z\).
     Highest and lowest \(\eta\)-degrees on \(\mathbb C[N]\setminus\{0\}\) extend uniquely to group homomorphisms \(d_\eta^+,d_\eta^-\colon D_{\mathbb C}(N)^\times\to\mathbb Z\) agreeing with \(\eta\) on \(N\), with width homomorphism \(w_\eta=d_\eta^+-d_\eta^-\colon D_{\mathbb C}(N)^\times\to\mathbb Z\), and exactly one of the following holds:
     - **Case 1 (Nontrivial invariant sum \(\psi=\eta+\eta'\ne0\)).**
       Writing \(\psi_0=\psi/\gcd(\operatorname{im}\psi)\colon N\twoheadrightarrow\mathbb Z\) (\(\psi_0\circ\alpha_t=\psi_0\)), if \(\psi_0(n_0)\) is **odd**, then (1) has no solution in \(D_{\mathbb C}(N)^\times\), so \(D_{\mathbb C}(H)\) is **unconditionally a skew field** and \(\mathbb C[H]\) is a domain; if \(\psi_0(n_0)=2m_0\) is **even**, then \(\widetilde\psi_1(n)=\psi_0(n)\), \(\widetilde\psi_1(tn)=m_0+\psi_0(n)\) defines a surjective homomorphism \(\widetilde\psi_1\colon H\twoheadrightarrow\mathbb Z\) (\(b_1(H)>0\)), so \(D_{\mathbb C}(H)\) is a skew field if and only if \(D_{\mathbb C}(\ker\widetilde\psi_1)\) is a skew field by [C513 (1)](Yin_C_A0513_v1.md#statement).
     - **Case 2 (Anti-invariant height \(\eta\circ\alpha_t=-\eta\)).**
       Then \(\eta(n_0)=0\), \(K_0=\ker\eta\triangleleft H\) is normal in \(H\), every solution \(v=a_0 b_0^{-1}\in D_{\mathbb C}(N)^\times\) of (1) has **zero \(\eta\)-width**
       \[
         w_\eta(v)=d_\eta^+(v)-d_\eta^-(v)=0, \tag{2}
       \]
       and for any \(c\in N\) with \(\eta(c)=1\) (\(N=K_0\rtimes\langle c\rangle\)), \(D_{\mathbb C}(N)\) is the skew field of fractions of the skew Euclidean principal ideal domain \(R_c=D_{\mathbb C}(K_0)[c^{\pm1};\operatorname{Ad}_c]\) on which \(\alpha_t\) acts as a width-preserving ring automorphism (\(\alpha_t(D_{\mathbb C}(K_0))=D_{\mathbb C}(K_0)\), \(\alpha_t(c)=k_1 c^{-1}\) with \(k_1\in K_0\)).

2. **Benchmark schema \(G_{\mathrm{test}}(\mathcal B)\) and complete collapse of torsion-free elementary-amenable quotients.**
   Let \(\mathcal B\) be any finitely generated torsion-free non-elementary amenable group, let \(P\) be Promislow's two-generator torsion-free virtually abelian group of [C776](Yin_C_A0776_v1.md#the-fourteen-labels) (\(|P^{\mathrm{ab}}|=16\), translation subgroup \(T\cong\mathbb Z^3\triangleleft_4 P\)), let \(\chi\colon P\to\{\pm1\}\) be a surjective homomorphism acting on \(\mathcal B\times\mathcal B\) by swapping the two factors in \(Q_0=(\mathcal B\times\mathcal B)\rtimes_\chi P\), and define
   \[
     G_{\mathrm{test}}(\mathcal B)=P\wr Q_0=\Bigl(\bigoplus_{q\in Q_0}P_q\Bigr)\rtimes Q_0.
   \]
   * The group \(G_{\mathrm{test}}(\mathcal B)\) is finitely generated, torsion-free, amenable, non-elementary amenable, and **not virtually locally indicable**.
   * **Every** group homomorphism \(\Psi\colon G_{\mathrm{test}}(\mathcal B)\to E\) into **any** torsion-free elementary amenable group \(E\) vanishes identically on the entire nontrivial base \(\bigoplus_{q\in Q_0}P_q\triangleleft G_{\mathrm{test}}(\mathcal B)\); in particular, \(G_{\mathrm{test}}(\mathcal B)\) is **not residually torsion-free elementary amenable**.
   * Whenever \(\mathcal B\) is locally indicable, the index-\(4\) normal subgroup \(G_1=(\bigoplus_{q\in Q_0}P_q)\rtimes((\mathcal B\times\mathcal B)\rtimes T)\triangleleft_4 G_{\mathrm{test}}(\mathcal B)\) satisfies \(D_{\mathbb C}(G_1)\) being a skew field.

## Argument

### Ore localization, two-dimensional crossed products and height valuations

In part 1, because \(D_{\mathbb C}(N)\) is a skew field, its subring \(\mathbb C[N]\) is a domain.
For any nonzero \(x,y\in\mathbb C[N]\) with \(S=\operatorname{supp}(x)\cup\operatorname{supp}(y)\), amenability of \(N\) provides a finite nonempty subset \(F\subset N\) with \(|SF|<2|F|\) (and similarly \(|FS|<2|F|\) via inversion); the \(\mathbb C\)-linear map \((u,v)\mapsto xu-yv\) from \(\mathbb C[F]^2\) into \(\mathbb C[SF]\) has a nonzero kernel element \((u,v)\), and since \(\mathbb C[N]\) is a domain both \(u\) and \(v\) are nonzero, proving the right and left Ore conditions directly (matching Tamari's amenable Ore theorem recorded in [Lin06, Theorem 2.6](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization)).
Thus \(\operatorname{Frac}(\mathbb C[N])\subseteq D_{\mathbb C}(N)\) is already a division subring containing \(\mathbb C[N]\), so \(D_{\mathbb C}(N)=\operatorname{Frac}(\mathbb C[N])\).

Put \(D=D_{\mathbb C}(N)\) and \(A=D\oplus tD\subseteq D_{\mathbb C}(H)\subseteq L^0(\mathcal N(H))\).
Because \(\alpha_t(D)=tDt^{-1}=D\) and \(t^2=n_0\in D^\times\), \(A\) is a \(2\)-dimensional right \(D\)-vector space and a \(*\)-subalgebra of \(L^0(\mathcal N(H))\) containing \(\mathbb C[H]\).
Its inherited involution is positive definite (\(u^*u=0\implies u=0\) in \(L^0(\mathcal N(H))\)), so \(A\) has no nonzero nilpotent ideals; being right Artinian (\(\dim_D A=2\)), \(A\) is semisimple Artinian and \(*\)-regular, hence closed under affiliated inverses in \(L^0(\mathcal N(H))\), proving \(D_{\mathbb C}(H)=A\).
Moreover, by right Ore denominator clearing over \(\mathbb C[N]\), \(\mathbb C[H]=\mathbb C[N]\oplus t\mathbb C[N]\) has a nonzero zero divisor if and only if \(A\) is not a skew field.

If \((tv)^2=\alpha_t(v)n_0 v=1\) for some \(v\in D^\times\), then \((1-tv)(1+tv)=0\) with \(1\pm tv\ne0\) in \(A\).
Conversely, if \((x_1+y_1 t)(x_2+t y_2)=0\) with both factors nonzero in \(A\), then \(x_1,y_1,x_2,y_2\in D^\times\) because \(D\) is a skew field and \(t\in A^\times\); multiplying on the left by \(y_1^{-1}\) and on the right by \(x_2^{-1}\) gives \((z+t)(1+tv)=(z+n_0 v)+t(1+\alpha_t^{-1}(z)v)=0\) with \(z=y_1^{-1}x_1\in D^\times\) and \(v=y_2 x_2^{-1}\in D^\times\), whence \(z=-\alpha_t(v)^{-1}\) and \(\alpha_t(v)n_0 v=1\), proving (1).

When \(A\) is not a skew field, every nontrivial self-adjoint projection \(e=e_++te_-\in A\cap\mathcal N(H)\) (\(e=e^*=e^2\notin\{0,1\}\)) has \(e_-\ne0\) (since \(D\) has no nontrivial idempotents).
Conjugating \(e\) on \(\ell^2(H)\) by the sign character unitary \(M_\chi\delta_h=\chi_H(h)\delta_h\) (\(\ker\chi_H=N\)) gives \(e^{\chi_H}=e_+-te_-\in\mathcal N(H)\), so \(e_+=\frac{1}{2}(e+e^{\chi_H})\in D\cap\mathcal N(N)\) and \(e_-=\frac{1}{2}t^{-1}(e-e^{\chi_H})\in D^\times\cap\mathcal N(N)\).
The \(t\)-component of \(e^2=e\) reads \((1-\alpha_t^{-1}(e_+))e_-=e_- e_+\); because \(e_-\in\mathcal N(N)\cap L^0(\mathcal N(N))^\times\) has unitary polar phase in \(\mathcal N(N)\), traciality and \(\tau_N\circ\alpha_t^{-1}=\tau_N\) yield \(1-\tau_N(e_+)=\tau_N(e_+)\), so \(\tau_H(e)=\tau_N(e_+)=1/2\).
Choosing a common right Ore denominator \(0\ne b_0\in\mathbb C[N]\) for \(e_+=a_1 b_0^{-1}\) and \(e_-=a_2 b_0^{-1}\) gives \(eb_0=a_1+ta_2=a\in\mathbb C[H]\); if \(0\notin\sigma_{C_r^*(N)}(b_0^*b_0)\), then \(b_0^{-1}=(b_0^*b_0)^{-1}b_0^*\in C_r^*(N)\subseteq C_r^*(H)\) would place \(e=ab_0^{-1}\in C_r^*(H)\) of trace \(1/2\notin\mathbb Z\), contradicting [C1098 (1)](Yin_C_A1098_v1.md#projections-and-finite-sets-of-cosets).

Now let \(\eta\colon N\twoheadrightarrow\mathbb Z\) be surjective, and pick \(c\in N\) with \(\eta(c)=1\) so \(N=K_0\rtimes\langle c\rangle\) (\(K_0=\ker\eta\)).
Because \(\mathbb C[K_0]\subseteq D\) is a domain, highest and lowest \(c\)-degrees on \(\mathbb C[N]\setminus\{0\}\) satisfy \(\deg_\eta^\pm(u_1 u_2)=\deg_\eta^\pm(u_1)+\deg_\eta^\pm(u_2)\), and right Ore common multiples verify that \(d_\eta^\pm(a_0 b_0^{-1})=\deg_\eta^\pm(a_0)-\deg_\eta^\pm(b_0)\) and \(w_\eta=d_\eta^+-d_\eta^-\) are well-defined homomorphisms \(D^\times\to\mathbb Z\).
In Case 1 (\(\psi=\eta+\eta'\ne0\)), \(\alpha_t^2(n)=n_0 n n_0^{-1}\) and commutativity of \(\mathbb Z\) give \(\psi\circ\alpha_t=\psi\) and \(\psi_0\circ\alpha_t=\psi_0\), whence \(d_{\psi_0}^+(\alpha_t(v))=d_{\psi_0}^+(v)\) on \(D^\times\); applying \(d_{\psi_0}^+\) to (1) yields \(2d_{\psi_0}^+(v)+\psi_0(n_0)=0\), which has no integer solution when \(\psi_0(n_0)\) is odd, while when \(\psi_0(n_0)=2m_0\) is even checking the four coset multiplications verifies that \(\widetilde\psi_1(n)=\psi_0(n)\), \(\widetilde\psi_1(tn)=m_0+\psi_0(n)\) is a surjective homomorphism \(H\twoheadrightarrow\mathbb Z\), so [C513 (1)](Yin_C_A0513_v1.md#statement) applies.
In Case 2 (\(\eta\circ\alpha_t=-\eta\)), \(\eta(n_0)=\eta(\alpha_t(n_0))=-\eta(n_0)\) gives \(\eta(n_0)=0\) and \(\alpha_t(K_0)=K_0\), so \(K_0\triangleleft H\); moreover \(\deg_\eta^+(\alpha_t(u))=-\deg_\eta^-(u)\) on \(\mathbb C[N]\setminus\{0\}\) gives \(d_\eta^+(\alpha_t(v))=-d_\eta^-(v)\), so applying \(d_\eta^+\) to (1) proves \(-d_\eta^-(v)+0+d_\eta^+(v)=w_\eta(v)=0\).
Since \(D_0=D_{\mathbb C}(K_0)\subseteq D\) is a skew field, \(R_c=D_0[c^{\pm1};\operatorname{Ad}_c]\subseteq D\) is a left and right Euclidean domain under polynomial \(c\)-width with \(\operatorname{Frac}(R_c)=D\), and \(\eta(\alpha_t(c)c)=-1+1=0\) writes \(\alpha_t(c)=k_1 c^{-1}\) (\(k_1\in K_0\)).

### Escape from virtual local indicability and torsion-free elementary-amenable quotients

In part 2, recall from [C776 (6)--(7)](Yin_C_A0776_v1.md#the-fourteen-labels) that Promislow's group \(P=\langle b,c\mid b^2 c b^2=c,\ c^2 b c^2=b\rangle\) is finitely generated, torsion-free, and virtually abelian with translation subgroup \(T=\langle x,y,w\rangle\cong\mathbb Z^3\triangleleft_4 P\) (generated directly by \(x=b^2,y=c^2,w=(bc)^2\), with \(P/T\cong(\mathbb Z/2\mathbb Z)^2\) supplying a surjection \(\chi\colon P\twoheadrightarrow\{\pm1\}\)) and finite abelianization \(P^{\mathrm{ab}}=\langle\bar b,\bar c\mid [\bar b,\bar c]=1,\ \bar b^4=\bar c^4=1\rangle\cong(\mathbb Z/4\mathbb Z)^2\) of exact order \(|P^{\mathrm{ab}}|=16\).
Because \(\mathcal B\) and \(P\) are finitely generated, torsion-free, and amenable, the semidirect product \(Q_0=(\mathcal B\times\mathcal B)\rtimes_\chi P\) and wreath product \(G_{\mathrm{test}}(\mathcal B)=P\wr Q_0\) are finitely generated (by the generators of \(\mathcal B\times\{1\}\), \(P\le Q_0\), and the single base coordinate \(P_1\) at \(1\in Q_0\)), torsion-free, amenable, and non-elementary amenable (containing \(\mathcal B\)).

Let \(M\le G_{\mathrm{test}}(\mathcal B)\) be any finite-index subgroup, and let \(M_0=\bigcap_{g\in G_{\mathrm{test}}(\mathcal B)}gMg^{-1}\triangleleft G_{\mathrm{test}}(\mathcal B)\) be its finite-index normal core of index \(K=[G_{\mathrm{test}}(\mathcal B):M_0]<\infty\).
Because \(P\) is two-generator, \(|\operatorname{Hom}(P,G_{\mathrm{test}}(\mathcal B)/M_0)|\le K^2<\infty\), whereas \(Q_0\) is infinite; by the pigeonhole principle, there exist \(K\) distinct coordinates \(q_1,\ldots,q_K\in Q_0\) on which the quotient map \(G_{\mathrm{test}}(\mathcal B)\to G_{\mathrm{test}}(\mathcal B)/M_0\) restricts on \(P_{q_i}\cong P\) to the **same** homomorphism \(\phi\colon P\to G_{\mathrm{test}}(\mathcal B)/M_0\).
Because distinct coordinates \(P_{q_1},\ldots,P_{q_K}\) commute elementwise in \(\bigoplus_{q\in Q_0}P_q\), the diagonal subgroup \(\Delta_K(P)=\{\prod_{i=1}^K p_{q_i}:p\in P\}\cong P\) is a subgroup of \(G_{\mathrm{test}}(\mathcal B)\) whose image under the quotient map sends \(p\) to \(\phi(p)^K=1\) by Lagrange's theorem.
Hence \(P\cong\Delta_K(P)\le M_0\le M\); since \(P\ne\{1\}\) is finitely generated with finite abelianization, \(M\) is not locally indicable, proving that \(G_{\mathrm{test}}(\mathcal B)\) is not virtually locally indicable.

Next let \(\Psi\colon G_{\mathrm{test}}(\mathcal B)\to E\) be any homomorphism into a torsion-free elementary amenable group \(E\).
Because every subgroup of an elementary amenable group is elementary amenable while \(Q_0\) contains the non-elementary amenable subgroup \(\mathcal B\), \(\Psi|_{Q_0}\) cannot be injective, so there exists \(1\ne k_0\in Q_0\) with \(\Psi(k_0)=1_E\).
In \(G_{\mathrm{test}}(\mathcal B)\), the distinct base coordinates \(P_1\) and \(P_{k_0}=k_0 P_1 k_0^{-1}\) commute elementwise, so \([x_1,k_0 y_1 k_0^{-1}]=1\) for all \(x,y\in P\).
Applying \(\Psi\) and substituting \(\Psi(k_0)=1_E\) yields \(1_E=[\Psi(x_1),\Psi(y_1)]=\Psi([x_1,y_1])\) for all \(x,y\in P\), so \(\Psi(P_1)\) is a finite abelian quotient of \(P\); torsion-freeness of \(E\) forces \(\Psi(P_1)=\{1_E\}\) and hence \(\Psi(P_q)=\Psi(q)\Psi(P_1)\Psi(q)^{-1}=\{1_E\}\) for every \(q\in Q_0\).

Finally, assume \(\mathcal B\) is locally indicable.
Every nontrivial finitely generated subgroup \(J\le(\mathcal B\times\mathcal B)\rtimes T\) either projects nontrivially to \(T\cong\mathbb Z^3\) (yielding a surjection \(J\twoheadrightarrow\mathbb Z\)) or lies inside \(\mathcal B\times\mathcal B\) (projecting nontrivially to one locally indicable factor \(\mathcal B\) and hence onto \(\mathbb Z\)), so \((\mathcal B\times\mathcal B)\rtimes T\) is locally indicable.
The base \(B_{\mathrm{base}}=\bigoplus_{q\in Q_0}P_q\) is the directed union of finite direct products of the torsion-free virtually abelian group \(P\), which is torsion-free elementary amenable and therefore has \(D_{\mathbb C}(B_{\mathrm{base}})\) a skew field by [Lin93, Theorem 1.5](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) (or [C513](Yin_C_A0513_v1.md#statement) on virtually abelian groups plus directed unions).
Since \(G_1/B_{\mathrm{base}}\cong(\mathcal B\times\mathcal B)\rtimes T\) is locally indicable, every nontrivial finitely generated subgroup \(L\le G_1\) with finite abelianization must map trivially to \(G_1/B_{\mathrm{base}}\) and therefore lie inside \(B_{\mathrm{base}}\), where \(D_{\mathbb C}(L)\subseteq D_{\mathbb C}(B_{\mathrm{base}})\) is a skew field; by [C513 (1)](Yin_C_A0513_v1.md#statement), \(D_{\mathbb C}(G_1)\) is a skew field.

## Current assessment

[Selected decision](#decision-reviewed-tamari-ore-dichotomy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:38 |
| status | open |
| reason | Initial formulation in v1 before repairing the C776 (7) translation-subgroup and abelianization parenthetical and adding the Lin06 U001 Tamari--Ore source link per R2135. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2169_v1.md#statement) | Initial statement of Parts 1 and 2. |
| argument | [Earlier v1 argument](Yin_C_A2169_v1.md#argument) | Initial proof inspected in R2135. |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v1-finding) | Independent review verifying Parts 1 and 2 and identifying the line 80 C776 parenthetical and Lin06 U001 attribution repairs. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:16 |
| status | open |
| reason | Repaired the line 80 C776 (6)--(7) translation-subgroup and abelianization description and linked Lin06 U001 for Tamari--Ore localization per R2135; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index-two Tamari--Ore equivalence (1), height valuation/width dichotomy (2), and non-elementary benchmark schema \(G_{\mathrm{test}}(\mathcal B)\) escaping virtual local indicability and torsion-free elementary-amenable quotients. |
| argument | [Argument](#argument) | Complete proof via Følner Ore localization, two-dimensional positive-definite Artinian crossed products, C1098 Baum--Connes trace integrality, Ore degree valuations, diagonal pigeonhole embedding of Promislow's group, and commutator collapse. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 1 reducing skew-field division closure to finitely generated subgroups with finite abelianization. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equation (1) giving scalar projection trace integrality on \(C_r^*(H)\) of a countable torsion-free amenable group. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Promislow's two-generator torsion-free virtually abelian group (6)--(7) with \(P^{\mathrm{ab}}\cong(\mathbb Z/4\mathbb Z)^2\) of order 16 and index-four translation subgroup \(T\cong\mathbb Z^3\). |
| dependency | [Lin93 U001](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Theorem 1.5 establishing skew-field division closure for torsion-free elementary amenable groups (applied to finite direct powers of Promislow's virtually abelian group). |
| support | [Lin06 U001](../audits/literature/Lin06/Yin_U001.md#lin06-u001) | Theorem 2.6 recording Tamari's amenable Ore localization theorem matched by the self-contained Følner proof in Part 1. |
| support | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v1-finding) | Initial isolated independent review of v1 motivating the line 80 and Lin06 U001 repairs. |

### Decision reviewed-tamari-ore-dichotomy

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:22 |
| status | proved |
| reason | Isolated independent gap-repair recheck R2135 verified the repaired C776 (6)--(7) translation-subgroup and abelianization proof, Lin06 U001 attribution, and all four resolved dependencies, completing whole-argument independent coverage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index-two Tamari--Ore equivalence (1), height valuation/width dichotomy (2), and non-elementary benchmark schema \(G_{\mathrm{test}}(\mathcal B)\) escaping virtual local indicability and torsion-free elementary-amenable quotients. |
| argument | [Argument](#argument) | Complete proof via Følner Ore localization, two-dimensional positive-definite Artinian crossed products, C1098 Baum--Connes trace integrality, Ore degree valuations, diagonal pigeonhole embedding of Promislow's group, and commutator collapse. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 1 reducing skew-field division closure to finitely generated subgroups with finite abelianization. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equation (1) giving scalar projection trace integrality on \(C_r^*(H)\) of a countable torsion-free amenable group. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Promislow's two-generator torsion-free virtually abelian group (6)--(7) with \(P^{\mathrm{ab}}\cong(\mathbb Z/4\mathbb Z)^2\) of order 16 and index-four translation subgroup \(T\cong\mathbb Z^3\). |
| dependency | [Lin93 U001](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Theorem 1.5 establishing skew-field division closure for torsion-free elementary amenable groups (applied to finite direct powers of Promislow's virtually abelian group). |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v2-finding) | Isolated independent whole-argument verification of v2 and all declared dependencies. |
| support | [Lin06 U001](../audits/literature/Lin06/Yin_U001.md#lin06-u001) | Theorem 2.6 recording Tamari's amenable Ore localization theorem matched by the self-contained Følner proof in Part 1. |
| support | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
