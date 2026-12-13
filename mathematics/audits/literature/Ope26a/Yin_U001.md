---
author: Yin
---
# Characteristic-two scalar direct-finiteness failure via punctured affine-line pairings

<a id="ope26a-u001"></a>
## Source scope and inspection depth

The inspected source is the [28-page author PDF](readme.md#yin) (*A Counterexample to Kaplansky's Direct-Finiteness Conjecture in Characteristic Two*, OpenAI, 23 September 2026, where printed and PDF page numbers coincide).
All 28 pages of `Ope26a.pdf` were read on 13 December 2026, with a complete line-by-line proof audit of Sections 1--6 (pp. 1--25), covering Lemma 2.1, Lemma 2.2, Proposition 2.3, Theorem 3.1, Lemma 3.2, all constructions and identities in Sections 4.1--4.6, Theorem 5.1, Lemmas 5.2--5.9, and the terminating finite prescription in Sections 6.1--6.3 proving Theorem 1.1.
This unit records Yin's direct source-proof audit; the separate independent full-chain review for completing [Yin_T_A0006_v1](../../../tasks/Yin_T_A0006_v1.md#contract) is recorded in [Yin_R_A0404_v1](../../reviews/Yin_R_A0404_v1.md).

Theorem 1.1 (p. 1, proved on p. 24) establishes that there exist a finite field \(K\) of characteristic two, a finitely presented group \(G\) containing an element of odd prime order \(\ell\), and finite sums \(a_{\mathrm{out}},b_{\mathrm{out}}\in K[G]\) specified by a terminating finite prescription such that
\[
 a_{\mathrm{out}}b_{\mathrm{out}}=1,
 \qquad
 b_{\mathrm{out}}a_{\mathrm{out}}\ne 1.
\]
Across Sections 1--6, the **sole non-elementary external theorem** imported into the proof is **Linnik's theorem** on the least prime in an arithmetic progression (Linnik 1944; Xylouris 2011, Theorem 1.1, cited on pp. 4, 15, 23, and 28): there exist absolute constants \(c,L>0\) such that for every \(q=2^h\) (\(h\ge 2\)), the residue class \(-1\bmod q^{100}\) (which is coprime to \(q^{100}\)) contains an odd prime \(\ell\le c q^{100L}\).
Linnik's theorem is an established classical theorem of analytic number theory accepted at its exact statement under the [external-input rule](../../../../framework/rules/literature-audits.md#accepted-external-inputs); every other algebraic, group-embedding, planar-graph, matrix-unit, polynomial-interpolation, finite-geometry, and Lovász-local-lemma step is proved locally in Sections 2--6 and verified below.
Section 7.1--7.2 (pp. 25--26, Gottschalk surjunctivity transfer) was also read and holds as stated, while Corollary 7.4 in Section 7.3 (p. 27, transport to type \(F_\infty\) via a separate embedding preprint) is downstream of Theorem 1.1 and unused here.

<a id="finite-field-simplex-and-line-sums"></a>
## Section 2: Simplex interpolation and punctured affine-line pairings

Let \(Q\) be a finite field of order \(q\) with enumeration \(a_0,\dots,a_{q-1}\), and let \(0\le d<q\) and \(n\ge 1\).
- **Lemma 2.1 (pp. 4--5):** On the index simplex \(S_d=\{(a_{k_1},\dots,a_{k_n}):k_i\ge 0,\,\sum_{i=1}^n k_i\le d\}\subset Q^n\), the lower-set Newton polynomials \(N_k(X_1,\dots,X_n)=\prod_{i=1}^n\prod_{0\le u<k_i}(X_i-a_u)\) (\(\sum_i k_i\le d\)) vanish at \((a_{j_1},\dots,a_{j_n})\) whenever \(j_i<k_i\) for some \(i\), and take the nonzero value \(\prod_{i=1}^n\prod_{0\le u<k_i}(a_{k_i}-a_u)\) at \(j=k\).
  Ordering tuples lexicographically makes the \(\binom{d+n}{n}\times\binom{d+n}{n}\) evaluation matrix triangular with nonzero diagonal entries, proving that evaluation on \(S_d\) is a linear isomorphism from polynomials of total degree at most \(d\) onto \(Q^{S_d}\).
- **Lemma 2.2 (p. 5):** For any polynomial \(P\) on \(Q^n\) of total degree at most \(q-2\), restricting \(P\) to any full affine \(Q\)-line gives a univariate polynomial in \(z\in Q\) of degree at most \(q-2\).
  For \(k=0\), \(\sum_{z\in Q}1=q\cdot 1_Q=0\) when \(\operatorname{char}(Q)=2\) (in general \(q=\operatorname{char}(Q)^h=0\) in \(Q\)); for \(1\le k\le q-2\), choosing a generator \(c\in Q^\times\) of the cyclic group \(Q^\times\) of order \(q-1\) gives \(c^k\ne 1\) and \((1-c^k)\sum_{z\in Q}z^k=0\), hence \(\sum_{z\in Q}z^k=0\).
  Partitioning \(Q^n\) into parallel lines gives \(\sum_{v\in Q^n}P(v)=0\) as well.
- **Proposition 2.3 (pp. 5--6):** Take \(q\ge 4\) a power of two, \(d_0=(q-2)/2\), \(S=S_{d_0}\subset\mathcal A=Q^n\), \(N_{\mathrm{pt}}=q^n\), an odd prime \(\ell\ge 3\), and \(D=\ell+1\ge 4\).
  Given \(O\subset S\) with \(2N_{\mathrm{pt}}/D^2\le m=|O|\le 7N_{\mathrm{pt}}/D^2\) and a family \(\mathcal F\) of full affine \(Q\)-lines in \(V=\mathcal A\setminus O\), Lemma 2.1 supplies for each \(o\in O\) the unique polynomial \(f_o\) of total degree at most \(d_0\) equal to \(\delta_o\) on \(S\).
  Setting \(x_v=(f_o(v))_{o\in O}\in Q^m\subset K^m\) and \(W_v=x_vx_v^{\mathsf T}\), every entry of \(W_v\) has total degree at most \(2d_0=q-2\), so Lemma 2.2 gives \(\sum_{v\in f}W_v=0\) for all \(f\in\mathcal F\) and \(\sum_{v\in\mathcal A}W_v=0\).
  Because \(x_o\) (\(o\in O\)) are the standard basis vectors of \(K^m\), \(\sum_{o\in O}W_o=I_m\), so subtraction yields \(\sum_{v\in V}W_v=-I_m\) (\(=I_m\) in characteristic two; Remark 2.4 notes compatibility with \(D\)-regularity because \(D=\ell+1=0\) in \(K\)).
  Since \(D\ge 4\), \(m\le 7N_{\mathrm{pt}}/16<N_{\mathrm{pt}}/2\), giving \(0<m<t=|V|=N_{\mathrm{pt}}-m\), and \(t/m=N_{\mathrm{pt}}/m-1\le D^2/2-1\le (D-1)^2=\ell^2\) because \((D-1)^2-(D^2/2-1)=(D-2)^2/2\ge 0\).

<a id="local-to-global-group-construction-and-packing"></a>
## Sections 3--4: Girth-12 local embeddings, HNN character packing, and scalarization

Theorem 3.1 (p. 6) converts any finite \((\ell+1)\)-regular incidence system \((V,\mathcal F)\) of bipartite incidence girth at least \(12\) equipped with vectors \(x_v\in K^m\) (\(0<m<t=|V|\le m\kappa\), \(\kappa=\ell^2\), \(\operatorname{char}(K)=2\), \(\zeta\in K^\times\) of order \(\ell\)) satisfying (3.2) into a finitely presented group \(G\) with order-\(\ell\) torsion and \(a_{\mathrm{out}},b_{\mathrm{out}}\in K[G]\) satisfying \(a_{\mathrm{out}}b_{\mathrm{out}}=1\ne b_{\mathrm{out}}a_{\mathrm{out}}\).

1. **Glued local group \(N\) and planar Euler embedding (Section 3.1 and Lemma 3.2, pp. 7--9):**
   For each \(v\in V\), \(K_v^0\cong(\mathbb F_\ell^2,+)\) has \(\ell+1\) one-dimensional subspaces partitioning \(K_v^0\setminus\{0\}\), matched to the \(\ell+1\) hyperedges \(f\ni v\) via additive injections \(\iota_{vf}:L_f^0\to K_v^0\) (\(L_f^0\cong(\mathbb F_\ell,+)\)).
   The group \(N\) is generated by \(s_{f,c}\) (\(f\in\mathcal F\), \(0\ne c\in L_f^0\)) subject to all signed words \(s_{f_1,c_1}^{\varepsilon_1}\cdots s_{f_k,c_k}^{\varepsilon_k}=1\) whose hyperedges share a vertex \(v\) with \(\sum_{i=1}^k\varepsilon_i\iota_{vf_i}(c_i)=0\) in \(K_v^0\); local multiplication-table and inverse relators of length at most three already generate all such relators, making \(N\) finitely presented.
   To prove each homomorphism \(\theta_v:K_v^0\to N\) injective (Lemma 3.2), suppose \(s_{f,c}=1\) (\(c\ne 0\)).
   Contiguous relator insertions/deletions encode this word reduction as a planar drawing whose connected component containing the initial token's exceptional white endpoint is a connected planar bipartite multigraph with black labels in \(V\), white labels in \(\mathcal F\), nonzero edge weights in \(L_i^0\), zero black balances \(\sum_{a\ni x}\iota_{v,i(a)}(\omega(a))=0\), zero ordinary white balances \(\sum_{a\ni y}\omega(a)=0\), and nonzero sum at the single exceptional white vertex (eq. (3.3), p. 8).
   Minimizing \((|\text{vertices}|,|\text{edges}|)\) lexicographically in this comparison class eliminates parallel edges (summing weights in \(L_i^0\) or deleting zero-sum pairs while retaining the exception's component) and eliminates cyclically consecutive same-label neighbors around any vertex of degree at least two (contracting a local empty-sector auxiliary arc, Figure 1, pp. 8--9).
   Injectivity of \(\iota_{vi}\) and distinctness of consecutive neighbor subspaces in \(K_v^0\) force every black vertex to have degree at least \(3\) and every white vertex except possibly the unique exception to have degree at least \(2\) (the exception has degree at least \(1\)).
   Every facial boundary walk turns without backtracking in the incidence graph except possibly at a unique degree-one exceptional vertex on a single face, so at least \(n_f-1\) faces have length at least the girth \(12\).
   With \(E\ge 1\) edges, \(3n_b\le E\), \(2(n_w-1)+1\le E\), and \(12(n_f-1)\le 2E\) give
   \[
    n_b+n_w+n_f
    \le \frac{E}{3}+\frac{E+1}{2}+\left(\frac{E}{6}+1\right)
    =E+\frac{3}{2}<E+2,
   \]
   contradicting Euler's formula \(n_b+n_w-E+n_f=2\).
   Thus every \(K_v\cong\mathbb F_\ell^2\) and \(L_f\cong\mathbb F_\ell\) embeds faithfully into \(N\).

2. **Rectangular forward identity, HNN character twists, and reverse-defect specialization (Sections 4.1--4.4, pp. 10--12):**
   Since \(\kappa=\ell^2\) is odd, \(P_v=\kappa^{-1}\sum_{u\in K_v}u\in K[N]\) is idempotent, and partitioning \(K_v\setminus\{1\}\) into \(\bigsqcup_{f\ni v}(L_f\setminus\{1\})\) gives \(\sum_{u\in K_v}u=1+\sum_{f\ni v}(\sum_{u\in L_f}u-1)\) (eq. (4.2)).
   Defining \(U\in M_{m\times t}(K[N])\) by \(U_{-,v}=-\kappa x_v P_v\), \(T\in M_{t\times m}(K[N])\) by \(T_{v,-}=P_v x_v^{\mathsf T}\), and \(P=\operatorname{diag}_{v\in V}(P_v)\) yields \(UP=U\), \(PT=T\), and \(UT=-\sum_{v\in V}W_v-\sum_{f\in\mathcal F}(\sum_{v\in f}W_v)(\sum_{u\in L_f}u-1)=I_m\) (eq. (4.4)).
   In \(H=N\times\langle z\rangle\) (\(z^\ell=1\)), fixing \(K_*=K_{v_*}\) and coordinate isomorphisms \(\phi_v:K_v\to K_*\), the bound \(t\le m\kappa\) allows assigning distinct slot-character pairs \((s(v),\alpha_v)\in\{1,\dots,m\}\times\operatorname{Hom}(K_*,\mathbb F_\ell)\).
   Adjoining stable letters \(\tau_v\) (\(v\in V\)) with \(\tau_v(uz^r)\tau_v^{-1}=\phi_v(u)z^{r+\alpha_v(\phi_v(u))}\) (\(u\in K_v\), eq. (4.5)) defines a finitely presented group \(L\).
   Because \(K_v\times\langle z\rangle\) and \(K_*\times\langle z\rangle\) both have finite order \(\ell^3\), their left-multiplication coset decompositions of \(H\) have equal orbit cardinalities, so explicit orbit-pairing bijections \(F_v\in\operatorname{Sym}(H)\) give a permutation representation of \(L\) faithful on \(H\) (proving \(K[H]\hookrightarrow K[L]\) directly, p. 11).
   With \(z\) central in \(L\), \(e=\ell^{-1}\sum_{r=0}^{\ell-1}\zeta^{-r}z^r\) is a central idempotent satisfying \(ez=\zeta e\) (eq. (4.6)), \(Q_\alpha=\kappa^{-1}\sum_{u\in K_*}\zeta^{\alpha(u)}u\) satisfy \(Q_\alpha Q_\beta=\delta_{\alpha\beta}Q_\alpha\) (eq. (4.8)), and \(\tau_v e P_v\tau_v^{-1}=e Q_{\alpha_v}\) (eq. (4.9)).
   The packing matrices \(C\in M_{m\times t}(K[L])\) and \(J_0\in M_{t\times m}(K[L])\) (eq. (4.10)) therefore satisfy \(J_0 C=eP\) (eq. (4.11)), so \(a_{\mathrm{mat}}=UJ_0+(1-e)I_m\) and \(b_{\mathrm{mat}}=CT+(1-e)I_m\) satisfy \(a_{\mathrm{mat}}b_{\mathrm{mat}}=I_m\) (eq. (4.13)).
   Meanwhile \(\Delta=b_{\mathrm{mat}}a_{\mathrm{mat}}-I_m\) satisfies \(J_0\Delta C=e(TU-P)\in M_t(K[H])\) (eq. (4.14)), and the well-defined \(K\)-algebra homomorphism \(\varepsilon:K[H]\to K\), \(\varepsilon(nz^r)=\zeta^r\) (\(n\in N\), eq. (4.15)), sends \(e\mapsto 1\), \(P_v\mapsto 1\), \(U\mapsto X\) (since \(-\kappa=1\) in characteristic two), and \(T\mapsto X^{\mathsf T}\), giving \(\varepsilon(e(TU-P))=X^{\mathsf T}X-I_t\ne 0\) because \(\operatorname{rank}_K(X^{\mathsf T}X)\le m<t\) (eqs. (4.16)--(4.17)).
   By \(K[H]\hookrightarrow K[L]\), \(\Delta\ne 0\) in \(M_m(K[L])\).

3. **Explicit finite-group matrix units and finite presentation (Sections 4.5--4.6, pp. 13--14):**
   For \(B=(\mathbb Z/\ell)^m\) and \(F=B\rtimes S_m\), the coordinate-character averages \(p_i=\ell^{-m}\sum_{w\in B}\zeta^{-w_i}w\in K[F]\) (\(1\le i\le m\)) invert only the odd integer \(\ell^m\) (never \(|S_m|\)) and form pairwise orthogonal nonzero idempotents.
   With transpositions \(\sigma_i=(1\ i)\in S_m\) (\(\sigma_1=1\)), the elements \(p_{ij}=\sigma_i p_1\sigma_j^{-1}\) satisfy \(p_{ij}p_{kr}=\delta_{jk}p_{ir}\) and are \(K\)-linearly independent (left/right multiplication by \(p_i,p_j\) isolates the \(p_{ij}\) term).
   Setting \(G=L\times F\) and \(f_{\mathrm{blk}}=\sum_{i=1}^m p_{ii}\), the map \(\Phi:M_m(K[L])\to K[G]\), \(\Phi(Z)=\sum_{i,j=1}^m Z_{ij}p_{ij}\), is an injective multiplicative map into the corner \(f_{\mathrm{blk}}K[G]f_{\mathrm{blk}}\), so \(a_{\mathrm{out}}=1-f_{\mathrm{blk}}+\Phi(a_{\mathrm{mat}})\) and \(b_{\mathrm{out}}=1-f_{\mathrm{blk}}+\Phi(b_{\mathrm{mat}})\) satisfy \(a_{\mathrm{out}}b_{\mathrm{out}}=1-f_{\mathrm{blk}}+\Phi(I_m)=1\) and \(b_{\mathrm{out}}a_{\mathrm{out}}-1=\Phi(\Delta)\ne 0\) (eqs. (4.24)--(4.25)).
   Section 4.6 verifies directly that \(N\), \(H\), \(L\) (adding \(|V|\) generators and at most \(|V|\ell^3\) relators), and \(G=L\times F\) are finitely presented and contain \(K_v\cong\mathbb F_\ell^2\) of odd prime exponent \(\ell\).

<a id="girth-twelve-line-geometry-and-linnik-input"></a>
## Sections 5--6: Random three-dimensional slabs, local trades, and terminating search

Section 5 (pp. 14--22) proves Theorem 5.1: for all sufficiently large \(h\), with \(q=2^h\), \(\ell\) the least prime congruent to \(-1\pmod{q^{100}}\), \(D=\ell+1\), \(s=\lfloor\log_q D\rfloor\), \(b=s+20\), \(n=10b\), and \(N_{\mathrm{pt}}=q^n\), there exist \(O\subset S_{d_0}\subset\mathcal A=Q^n\) and a family \(\mathcal F\) of full affine \(Q\)-lines in \(V=\mathcal A\setminus O\) satisfying \(2N_{\mathrm{pt}}/D^2\le |O|\le 7N_{\mathrm{pt}}/D^2\), exact point degree \(D\) on \(V\), and bipartite incidence girth at least \(12\).
By Linnik's theorem (\(\ell\le c q^{100L}\)), \(100\le s\le 100L+\log_2(c+1)\) is bounded uniformly in \(h\), and \(q^{100}\mid D\) (so \(q\mid D\)).

- **Ten-wise direct direction spaces (Lemma 5.2, pp. 15--16):** Identifying \(\mathcal A=Q^{10b}\) with \((Q')^{10}\) for a degree-\(b\) field extension \(Q'/Q\), Vandermonde vectors \((1,\xi,\dots,\xi^9)\) (\(\xi\in Q'\), using \(D+D/q<q^{s+2}\le q^b\)) yield \(D/q\) two-dimensional subspaces \(W_r\) and \(D\) subspaces \(E_j\) of dimension \(b-1\) any ten of which have direct sum.
  Splitting the \(q+1\) directions of \(W_r\) into one replacement direction \(e_r\) and \(q\) bundle directions \(d_j\) (\(\rho(j)=r\)) produces \(b\)-dimensional spaces \(U_j=d_j\oplus E_j\) satisfying \(U_j\cap U_{j'}=0\) (\(j\ne j'\)), \(U_j\cap e_r=0\), and \(U_j\cap W_r=d_j\) if \(r=\rho(j)\) and \(0\) otherwise (eq. (5.5)).
- **Compatible hole sampling (Lemmas 5.3--5.4, pp. 17--18):** Because \(n=10b\) is uniformly bounded, \(|S|=\binom{d_0+n}{n}\ge c_S N_{\mathrm{pt}}\) (\(c_S>0\) independent of \(h\)) for large \(h\).
  Sampling \(S\) independently at rate \(\theta=5M/|S|=O(D^{-2})\) (\(M=N_{\mathrm{pt}}/D^2>q^{8s+198}\to\infty\)) gives \(\Pr(4M\le |X|\le 6M)=1-o(1)\) by Chebyshev's inequality; a union bound \(D^2 N_{\mathrm{pt}}(\theta q^{b+2})^{100}=O(q^{2402-88s})=o(1)\) (negative exponent since \(s\ge 100\)) bounds occupancy \(|X\cap(C+W_r)|\le 100\) across all \(U_j\)-cosets \(C\) and bundles \(r\); and Markov deletion of at most \(M\) points belonging to \(W_r\)-translate collision pairs or four-witness exceptional rectangles (\(\mathbb E Z/M=O(q/D+q^8/D^4)=o(1)\)) leaves \(O\subset S\) with \(3M\le |O|\le 6M\) such that replacement lines \(R_r\) in \(T_r=\bigcup_{o\in O}(o+W_r)\) (parallel to \(e_r\), omitting \(o+e_r\)) avoid \(O\), are pairwise disjoint per bundle, and form no four-replacement rectangle.
- **Random slabs and local-lemma avoidance (Lemmas 5.5--5.7, pp. 18--21):** Choosing independent uniformly random two-dimensional subspaces \(P_{j,C}\subset E_j\) for each \(j\) and \(U_j\)-coset \(C\) includes any fixed nonzero vector of \(E_j\) with probability \(p_*=(q^2-1)/(q^{b-1}-1)\le 2q^{3-b}\) (eq. (5.7)).
  Ten-wise directness classifies every closed non-adjacent sequence of \(k\in\{3,4,5\}\) steps containing at least one generic step \(G_j\) (\(u\in U_j\), \(u^{(E_j)}\ne 0\)) into \((G_j,R_r,G_j,R_r)\) rectangles, \((G_j,G_{j'},G_j,G_{j'})\) rectangles, or \((G_j,G_{j'},\dots,R_r)\) pentagons with \(\rho(j)=\rho(j')=r\), each determined by \(2g\in\{2,4\}\) distinct independent variables \(P_{j,C}\) (intervening steps lie outside \(U_j\), shifting cosets; Lemma 5.5).
  With \(b=s+20\), the total bad-event probability at any single \(P_{j,C}\) (hole-pair slab collisions plus generic rectangles, mixed rectangles, and pentagons) satisfies
  \[
   \mu
   \le 100^2 p_*+O\bigl(Dq^{3b}p_*^4+(D+q^3)p_*^2+q^{3b+2}p_*^4\bigr)
   =O\bigl(q^{-s-17}+q^{-7}+q^{-s-33}+q^{-2s-31}+q^{-s-6}\bigr)
   =O(q^{-7})
  \]
  uniformly in \(P_{j,C}\) (Lemma 5.6), and Lemma 5.7 supplies a complete local conditional-probability proof of the asymmetric Lovász local lemma for four-variable events once \(\mu\le 1/16\).
- **Three-dimensional slab line partitions, simultaneous trades, and finite termination (Lemmas 5.8--5.9, Theorem 5.1, and Section 6, pp. 21--25):** Inside each three-dimensional slab of direction \(P\oplus d_j\) (\(\dim_Q P=2\)) containing a unique hole \(o\), identifying \(P\) with a quadratic extension of \(Q\) supplies an eigenvalue-free \(Q\)-linear map \(J:P\to P\) so that \(o+d_j\) together with the \(q^2-1\) affine lines \(\{o+x+\gamma(Jx)\delta:x\in P,\,\gamma(x)=1\}\) (\(0\ne\gamma\in\operatorname{Hom}_Q(P,Q)\)) partitions the slab with nonzero \(P\)-projections off \(o+d_j\) (Lemma 5.8).
  Trading the \(q\) hole axes \(o+d_j\) (\(\rho(j)=r\)) for the \(q-1\) parallel replacement lines in \(o+W_r\) preserves degree \(D\) at every point of \(V\), removes all incidences at \(O\), creates no duplicate lines across labels, and ensures girth at least \(12\) because every cycle of length less than \(12\) in the incidence graph projects to a \(3\)-, \(4\)-, or \(5\)-step polygon already excluded by Lemmas 5.4 and 5.6--5.7 (Lemma 5.9 and Theorem 5.1, pp. 21--22).
  Section 6 (pp. 22--25) orders all finite choices lexicographically for \(h=2,3,\dots\) in \(K=\mathbb F_2[Z]/(g(Z))\) (\(\deg g=h(\ell-1)\), containing \(Q\) of size \(q=2^h\) and \(\zeta\) of order \(\ell\) since \(\ell\mid 2^{\ell-1}-1\mid 2^{h(\ell-1)}-1\)); termination is guaranteed by Theorem 5.1, defining a concrete finite field \(K\), finitely presented group \(G\), and finite sums \(a_{\mathrm{out}},b_{\mathrm{out}}\in K[G]\) satisfying Theorem 1.1 without requiring practical execution or word-problem normalization.
