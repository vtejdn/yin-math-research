---
author: Yin
---

# Regular determinants with prescribed behavior in finite-dimensional representations

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Reduce uniform and individual determinant-bound tests to positive integral matrices that become the identity in all finite-dimensional linear representations. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Preserve the additive nullity group of arbitrary complex matrices when embedding torsion-free groups into two-generator representation-trivial overgroups. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish the forward closure-equality transfer $D_Q=R_Q\Rightarrow D_V=R_V$ across the representation-trivial two-generator embedding $Q\hookrightarrow V(Q)$. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Construct a single finitely presented two-generator torsion-free universal test group $V_*$ admitting no nontrivial finite-dimensional linear representations. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Preserve the least common multiple of finite subgroup orders across identity-augmentation and representation-trivial embeddings. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | none (completed; identity-augmentation and representation-trivial two-generator reductions proved via C560, C561, and C562) |

## Mechanism

For any discrete group \(J\), write \(U_J=L^0(\mathcal N(J))\) for its affiliated \(*\)-regular algebra and \(D_J,R_J,E_J\subseteq U_J\) for its complex division closure, \(*\)-regular closure, and rank-metric closure.
Because the [augmentation obstruction C506](../claims/Yin_C_A0506_v1.md#statement) prevented stable integral compression of non-unimodular matrices, this route replaces the virtually abelian auxiliary group of [C465](../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) by a lifted \((2,3,7)\)-triangle group relator matrix of unimodular augmentation so that tensoring preserves small positive singular values while normalizing finite-dimensional representations to the identity.
In parallel, combining the [diagonal machine of C559](../claims/Yin_C_A0559_v1.md#an-effective-class-and-a-diagonal-machine) with iterated cyclic HNN conjugacy embeddings and wreath shifts compares groups that share identical proper quotients and finite-dimensional representations while exhibiting sharply different regular determinants ([C480](../claims/Yin_C_A0480_v1.md#statement)).

## Results of the comparison

The [identity-augmentation doubling C560](../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) ([R505](../audits/reviews/Yin_R_A0505_v1.md#finding)) doubles matrix size while preserving regular nullity and bidirectional determinant class, and the [two-generator amalgam embedding \(Q\hookrightarrow V=V(Q)\) of C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) ([R506](../audits/reviews/Yin_R_A0506_v1.md#finding)) embeds every finitely marked group \(Q\) into a two-generator overgroup \(V\) having only trivial finite-dimensional linear representations over every field while preserving finite/recursive presentability, word-problem Turing degree, finite subgroup orders up to conjugacy, and equation (1) of [C561](../claims/Yin_C_A0561_v1.md#statement):
\[
   E_V\cap U_Q=E_Q,\qquad \Lambda(V)=\Lambda(Q),\qquad D_Q=R_Q\ \Longrightarrow\ D_V=R_V.
\]
In particular, equation (1) yields the forward complete-deletion transfer \(D_Q=R_Q\Longrightarrow D_V=R_V\) for `A0003 v3`, and supplies a single finitely presented two-generator torsion-free representation-trivial group \(V_*\) sufficient for `A0004` and for uniform torsion-free template lower bounds in `A0006 v2` (without reducing individual determinant-class finiteness on arbitrary groups to \(V_*\)).

Finally, the [conjugacy constructions of C562](../claims/Yin_C_A0562_v1.md#decision-reviewed-proper-quotients) ([R507](../audits/reviews/Yin_R_A0507_v1.md#finding)) produce a countable torsion-free simple nonsofic group satisfying \(D\) across all normalized traces on all positive finite direct powers, alongside two-generator torsion-free groups sharing identical marked proper quotients and finite-dimensional representations whose regular determinants diverge polynomially per coordinate.
Fixed-size torsion-free Mahler-measure compression continues in [Yin_S_A0025](Yin_S_A0025.md#route), while microstate-free operator-analytic determinant and rank bounds on representation-trivial test groups such as \(V_*\) proceed in [Yin_S_A0035](Yin_S_A0035.md#route).
