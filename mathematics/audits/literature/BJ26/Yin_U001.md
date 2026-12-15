---
author: Yin
---
# Burton and Juschenko: explicit hyperlinear nonsofic central quotients of \(S\)-arithmetic and rational Jacobi groups

<a id="bj26-u001"></a>
## Kazhdan-center nonsoficity criterion and explicit hyperlinear nonsofic matrix quotients \(K_\ell\) and \(P_n\)

The inspected edition is [arXiv:2612.02968v1](readme.md#yin) (2 December 2026, 8 pages), read across all 8 pages on 15 December 2026 UTC at full statement, proof-step, and dependency depth.
Page 7 carries an explicit AI-assistance acknowledgment during drafting.
Note that the general action criterion of `BJ26` (page 7) was already used as an ingredient in the repository's reviewed Claim [C467](../../../claims/Yin_C_A0467_v1.md#statement); this unit records the source's own explicit matrix families \(K_\ell\) and \(P_n\) and their properties.

### Main theorems and explicit matrix constructions

1. **\(p\)-adic / dyadic de Cornulier--Thom \((1,3,3,1)\)-block matrix quotient \(K_\ell\) (Theorems A and B, pp. 1--6):**
   For any integer \(\ell\ge 2\) (with \(\ell=2\) the dyadic case), let \(R=\mathbb Z[1/\ell]\), and let \(K_0(R)\le\operatorname{GL}_8(R)\) be the group of block upper-triangular matrices with diagonal block sizes \((1,3,3,1)\) of the form
   \[
      \begin{pmatrix}
         1 & u^{\mathsf T} & v^{\mathsf T} & t\\
         0 & A & B & v'\\
         0 & 0 & A & u'\\
         0 & 0 & 0 & 1
      \end{pmatrix}
      \qquad\bigl(A\in\operatorname{SL}_3(R),\ AB^{-1}\text{ or }A^{-1}B\in\mathfrak{sl}_3(R)\text{ per eq. (2.1), pp. 2--3}\bigr),
   \]
   whose center contains the additive subgroup \(Z(R)=\{I_8+t E_{18}: t\in R\}\cong(R,+)\).
   Quotienting by the discrete central subgroup \(z(\mathbb Z)=\{I_8+m E_{18}: m\in\mathbb Z\}\) yields \(K_\ell:=K_0(\mathbb Z[1/\ell])/z(\mathbb Z)\), whose center contains \(\mathbb Z[1/\ell]/\mathbb Z\) (Prüfer \(\ell\)-torsion when \(\ell\) is prime).
   - **Finite generation and finite-presentability caveat:**
     \(K_\ell\) is finitely generated (because \(\operatorname{SL}_3(\mathbb Z[1/\ell])\) is finitely generated and its action generates the unipotent blocks over \(\mathbb Z[1/\ell]\)).
     As noted in `BJ26` reference `[4]` (p. 8), de Cornulier published a corrigendum withdrawing the finite-presentability claim of `Cor07` for the corresponding group, so \(K_\ell\) is treated purely as a **finitely generated** group, not finitely presented.
   - **Hyperlinearity:**
     By Andreas Thom's theorem (`Tho10` Proposition 3.3), \(K_0(\mathbb Z[1/\ell])\) is residually finite and the central quotient \(K_\ell=K_0(\mathbb Z[1/\ell])/z(\mathbb Z)\) embeds into a metric ultraproduct of unitary groups via root-of-unity central characters \(\mathbb Z[1/\ell]/\mathbb Z\hookrightarrow\mathbb T\), so \(K_\ell\) is **hyperlinear**.
   - **Nonsoficity (`Theorem A` / `Theorem B`, pp. 1--6):**
     Using Kazhdan's Property (T) on the \(\operatorname{SL}_3(\mathbb Z)\)-action on the unipotent Heisenberg/abelian layers together with non-triviality of central commutators landing in \(\frac{1}{\ell}\mathbb Z/\mathbb Z\), `BJ26` proves that any approximate permutation representation of \(K_\ell\) would force invariant subsets separating central torsion elements on which the Kazhdan action has no non-trivial finite quotient separation, contradicting soficity.
2. **Rational Jacobi central quotients \(P_n\) (Theorem C, pp. 2, 6--7):**
   For \(n\ge 5\), let \(G_n(\mathbb Q)=\operatorname{Sp}_{2n}(\mathbb Q)\ltimes H_{2n+1}(\mathbb Q)\) be the rational Jacobi group (semidirect product of the rational symplectic group with the \((2n+1)\)-dimensional rational Heisenberg group, whose center is \(\mathbb Q\)), and put \(P_n:=G_n(\mathbb Q)/z_n(\mathbb Z)\) (center \(\mathbb Q/\mathbb Z\)).
   Although \(P_n\) is countably infinitely generated, every finitely generated subgroup of \(G_n(\mathbb Q)\) lies in \(G_n(\mathbb Z[1/M])\) for some \(M\ge 1\), so \(P_n\) is locally hyperlinear (hence **hyperlinear** under the contract convention of [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract)), while `Theorem C` proves that \(P_n\) (and hence a sufficiently large finitely generated subgroup \(P_{n,M}\le P_n\)) is **not sofic**!

### Role in [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract) and [Yin_S_A0022](../../../strategies/Yin_S_A0022.md)

`BJ26` supplies two concrete, purely linear-algebraic families (\(K_\ell\) and finitely generated subgroups of \(P_n\)) of hyperlinear nonsofic central extensions with locally finite cyclic/Prüfer center \(\mathbb Z[1/\ell]/\mathbb Z\) over residually finite quotients, complementing the free-by-Kazhdan extension \(P=\Gamma\rtimes F_2\) of [C467](../../../claims/Yin_C_A0467_v1.md#statement) for testing whether Lück's integral determinant bound \(D(G)\) persists across central extensions by locally finite abelian groups.
