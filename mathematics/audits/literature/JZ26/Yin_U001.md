---
author: Yin
---
# Jaikin-Zapirain: word-hyperbolic positive-characteristic direct-finiteness counterexamples without wreath products

<a id="jz26-u001"></a>
## Two-dimensional CAT(-1) finite-abelian polygon complex \(N\) and central-\(C_\ell\) HNN direct-finiteness failure

The inspected edition is [arXiv:2611.08268v1](readme.md#yin) (5 November 2026, 32 pages), read across all 32 pages on 15 December 2026 UTC at full statement, algebraic-construction, and dependency depth (not yet an independent full-chain proof review).
Page 2 carries an explicit AI-assistance acknowledgment during exploration and exposition.

### Section 3 construction: CAT(-1) polygon complex \(N\) and multiple HNN extension \(G\) (pp. 12--20)

Fix a prime \(p\) (in particular \(p=2\) for lifting to characteristic-zero determinants via [Ope26b/Yin_U001](../Ope26b/Yin_U001.md#ope26b-u001)), a prime power \(q=p^h\ge 4\) (so \(q=4\) at \(p=2,h=2\) already suffices), and an odd prime \(\ell\ne p\) (for instance \(\ell=3\) when \(p=2\)).

1. **High-girth finite-abelian polygon complex \(N\) (Section 3.1, Proposition 3.1, pp. 12--14):**
   Starting from a finite simple bipartite incidence graph \(\Gamma\) of girth at least \(14\) built in `Section 2` (`pp. 4--12`, simplifying and extending [Ope26a/Yin_U001](../Ope26a/Yin_U001.md#ope26a-u001) from characteristic \(2\) to arbitrary finite fields \(\mathbb F_q\)), `JZ26` defines \(N\) as the colimit (complex of groups over polygons of girth \(\ge 14\)) of finite elementary abelian vertex groups \(K_v\cong(\mathbb Z/\ell\mathbb Z)^2\) amalgamated along cyclic edge subgroups \(\mathbb Z/\ell\mathbb Z\).
   By `Proposition 3.1` (pp. 13--14, using Bridson--Haefliger's link criterion for 2-dimensional polygon complexes of groups at girth \(\ge 14\)):
   - Each vertex group \(K_v\cong(\mathbb Z/\ell\mathbb Z)^2\) embeds injectively into \(N\);
   - \(N\) is finitely presented and **word-hyperbolic** (acting properly and cocompactly on a 2-dimensional CAT(-1) polygonal complex).
2. **Central-\(C_\ell\) character projections and finite-subgroup multiple HNN extension \(G\) (Sections 3.2--3.3, pp. 14--20):**
   Let \(H=N\times\langle x\rangle\) where \(x\) is central of prime order \(\ell\).
   For a distinguished vertex group \(K_*=K_{v_0}\cong(\mathbb Z/\ell\mathbb Z)^2\le N\) and any homomorphism \(\alpha:K_*\rightarrow\mathbb Z/\ell\mathbb Z\), form the character-twisted average in \(\mathbb Z[1/\ell][H]\) (and in \(\mathbb F_q[H]\) since \(\ell\ne p\)):
   \[
      e_{\mathbb Q}:=1-\frac{1}{\ell}\sum_{j=0}^{\ell-1} x^j,
      \qquad
      Q_\alpha:=\frac{1}{\ell^2}\sum_{g\in K_*} x^{\alpha(g)} g,
      \qquad
      P_\alpha:=e_{\mathbb Q} Q_\alpha\in\mathbb Z[1/\ell][H].
   \]
   Under the group-ring involution \((x^k g)^*=x^{-k} g^{-1}\), every \(g\in K_*\cong(\mathbb Z/\ell\mathbb Z)^2\) and \(\alpha\in\operatorname{Hom}(K_*,\mathbb Z/\ell\mathbb Z)\) satisfy \(\alpha(g^{-1})\equiv -\alpha(g)\pmod\ell\), so \((x^{\alpha(g)}g)^*=x^{-\alpha(g)}g^{-1}=x^{\alpha(g^{-1})}g^{-1}\).
   As \(g\) ranges over \(K_*\), \(g^{-1}\) ranges over \(K_*\), so \(e_{\mathbb Q}^*=e_{\mathbb Q}=e_{\mathbb Q}^2\) and \(Q_\alpha^*=Q_\alpha=Q_\alpha^2\) hold identically in \(\mathbb Z[1/\ell][H]\), giving \(\ell^3 P_\alpha\in\mathbb Z[H]\), \(P_\alpha^*=P_\alpha=P_\alpha^2\), and canonical group trace
   \[
      \tau_H(P_\alpha)=[1](e_{\mathbb Q} Q_\alpha)=\frac{\ell-1}{\ell}\cdot\frac{1}{\ell^2}=\frac{\ell-1}{\ell^3}>0.
   \]
   Next, `Section 3.3` forms a **finite multiple HNN extension** \(G\) of \(H=N\times\langle x\rangle\) over finite subgroups of the form \(K_v\times\langle x\rangle\cong(\mathbb Z/\ell\mathbb Z)^3\), keeping \(x\) central in \(G\) (`t_i x t_i^{-1}=x`), so that \(G\) remains finitely presented and **word-hyperbolic** (as a multiple HNN extension of a word-hyperbolic group over finite subgroups, by standard combination theorems cited in `Section 3.3`, p. 18), while over \(\mathbb F_q[G]\) (\(q=p^h\ge 4\)) there exist \(m\times m\) matrices \(A,B\in M_m(e_{\mathbb F_q}\mathbb F_q[G])\) satisfying \(AB=e_{\mathbb F_q}I_m\) and \(e_{\mathbb F_q}I_m-BA\succeq\bar P_{\alpha_0}\) (more precisely, `Theorem 3.7`, p. 19 produces \(a,b\in\mathbb F_q[G]\) with \(ab=1\ne ba\) by Morita compression to a rank-one corner, and already at matrix size \(m\) over \(\mathbb F_2[G]\) when \(p=2,q=2^h\), the projection \(\operatorname{diag}(I_{mh},\bar P_{\alpha_0})\in M_{mh+1}(\mathbb F_2[G])\) factors through \(r=mh\) columns over \(\mathbb F_2[G]\)!).

### Direct wreath-free interface with `Ope26b` and `CF26` for [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract)

At \(p=2\), \(q=4\) (\(h=2\)), and \(\ell=3\):
- Unlike [Ope26a/Yin_U001](../Ope26a/Yin_U001.md#ope26a-u001) + [Ope26b/Yin_U001](../Ope26b/Yin_U001.md#ope26b-u001) (which had to pass to the wreath product \(G_D=C_3\wr H_2\) in `Ope26b` Proposition 2.2 in order to isolate a single support element of \(I_d-YX\) via commuting \(C_3\) lamps), `JZ26` Section 3.3 **already constructs the rank-excess mod-2 factorization on a self-adjoint rational projection \(P=\operatorname{diag}(I_r,P_{\alpha_0})\in M_{r+1}(\mathbb Z[1/3][G])\) of odd denominator \(D=27\) and trace \(r+\frac{2}{27}>r\) inside the word-hyperbolic group \(G\) itself** (or if one starts from scalar \(a,b\in\mathbb F_4[G]\) with \(ab=1\ne ba\) whose defect \(1-ba\) in `JZ26` Section 3.3 already equals a single central-character projection \(\bar P_{\alpha_0}\), no wreath product is needed at all!).
- Feeding \(P\in M_{r+1}(\mathbb Z[1/3][G])\) directly into `Ope26b` Lemmas 3.1--3.2 and Proposition 4.3 (which hold for **any** discrete group \(G\) and any self-adjoint projection \(P\in M_m(\mathbb Z[1/D][G])\) of odd denominator \(D\) whose mod-2 reduction factors through \(r<\tau_m(P)\) columns!) yields an explicit integral matrix \(A\in M_{2r+1}(\mathbb Z[G])\) invertible in \(M_{2r+1}(\mathbb Q[G])\) with \(\mathcal P_G(A)=-(\tau_{r+1}(P)-r)\log q'<0\) (for \(q'=2^k\equiv 1\pmod{27}\)), proving directly that the finitely presented **word-hyperbolic** group \(G\) violates Lück's determinant bound \(D(G)\) (and is non-sofic).
- Furthermore, because \(G\) is obtained from \(H=N\times C_3\) by finitely many HNN extensions over **finite** subgroups \((\mathbb Z/3\mathbb Z)^3\), [Ued08/Yin_U001](../Ued08/Yin_U001.md#ued08-u001) Proposition 2.1 + [Oza04](../../../literature/pdf/Oza04.pdf#page=24) Proposition 7.3 (and [CF26/Yin_U001](../CF26/Yin_U001.md#cf26-u001) Corollary 5.17) imply that **\(G\) is hyperlinear if and only if the 2-dimensional CAT(-1) finite-abelian polygon complex \(N\) is hyperlinear**.
  (This exact wreath-free hyperbolic deduction is a project synthesis for [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract); formal verification and independent review belong to a dedicated Claim if pursued.)
