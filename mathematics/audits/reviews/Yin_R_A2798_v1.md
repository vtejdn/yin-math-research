---
author: Yin
---

# Independent review of cyclic row relations and the coordinate bound in C2809

## Finding

At 2026-12-31T20:31 UTC an isolated agent who had no part in developing the proof checked the full statement and argument of C2809 v1.
The initial inputs were the mathematical text of that Claim, the two sections of C2804 v1 identified below and the A0006 v2 contract for scope.
The reviewer saw no earlier assessments, development discussion or author defenses.
The argument establishes all the stated conclusions with the indicated dependence of \(p\) on the finite supports.
The coordinate bound concerns a factorization of \(1-z\) in the torsion-free case and does not settle either determinant question in the contract.

**Lifts and division.**
In the right action on \(Z_p\backslash G\), a relation \(r\) satisfies \(0=(rY)A=r(1-z)\).
Invariance forces each occupied \(Z_pg\) to have finite orbit, so \(gz^mg^{-1}\in Z_p\) for some \(m>0\), giving \(g\in C\).
On each progression \(z^{pn}g\), zero coefficient sum makes the running sums finitely supported, giving the unique quotient by \(d_p\) on the left and preserving integrality.
Thus changing \(T\) by \(d_pU\) adds exactly \(UY\) to \(V_T\).

The two divisibility choices use opposite conjugations.
For \(c\) in a block \(Y_i\), choose a common \(m>0\) with \(cz^mc^{-1}=z^l\).
Then \(d^{-1}c(1-z^m)=(1-z^l)d^{-1}c\) is finite even for negative \(l\).
Right multiplication by \(1-z^m\) preserves the left cosets \(u_bC\) in the finite matrix \(Ad^{-1}Y_i\).
Restricting the product to each such coset and cancelling the invertible right factor in the affiliated algebra proves finiteness of \(A_bd^{-1}Y_i\) over \(C\).
For \(c\) in \(A_b\), one instead needs \(c^{-1}z^pc=z^q\), which makes \(d_pc d^{-1}=c(1-z^q)d^{-1}\) finite.
Commensurability supplies each exponent and every positive multiple works.
Substituting \(V_{T_b}=A_bd^{-1}Y\) into the sum in (3) gives \(Ad^{-1}Y=I_k\) by C2804.
Only finitely many spanning relations are needed to express the projected rows of all \(T_b\).
Their divided lifts together with the rows of \(Y\) therefore generate the identity rows on the left by (3) and the lift formula.

**Module generation.**
When \(Z\lhd C\), both choices allow exponent one.
The disjoint right cosets \(Cx_i\) separate the reduced row products, giving (4), and translation by \(C/Z\) preserves the number of occupied coordinate and coset pairs.
On an element \(c\) reversing \(z\), conjugation by \(d\) and its inverse give \(-zc\) and \(-z^{-1}c\), respectively.
Both fix elements centralizing \(z\), so both preserve \(\mathbb QC\).
For \(T\) lifted in \(C\), the identity \(Td=dV_TA\) puts \(V_TA\) in \(\mathbb QC\) entrywise.
Restriction to \(C\) commutes with right multiplication by \(A_b\), since a term outside \(C\) stays outside under multiplication by \(C\).
Applying \(\sigma\) to the resulting sum gives left coefficients \(\sigma(P_C(V_Tu_b))\) on \(T_b\) before reduction, proving the asserted generation.

**Evaluation and dimension.**
For each fixed \(j\), left translation by \(w_j^{-1}\) sends distinct \(u_bC\) to distinct left cosets of \(C\), so every nonzero \(U_{j,x,h}\) is a \(C\)-translate of a row of some \(A_b\).
This proves finiteness of \(B_{j,x,h}\) and allows the second divisibility choice on the new finite union of supports.
The identity obtained by multiplying (5) by \(d^{-1}Y\) has finite entries on both sides before evaluation on \(G/H\).
At \(H\) the left side reads \(v_{b_j,w_jH}\), and each \(hx\) on the right selects \(x^{-1}h^{-1}H=x^{-1}H\).
For every relation, \(d_pV_Tv=TYv=0\).
The stabilizer of \(x^{-1}H\) in \(Z_p\) is \(Z_p\cap x^{-1}Hx\), trivial precisely when \(H\cap xZx^{-1}\) is trivial since \(Z_p\) has finite index in \(Z\).
Finite support forces the invariant value to vanish on those infinite orbits.
When \(G=C\) and \(Z\le H\), the unique double coset survives by commensurability.

The two kernel conditions make evaluation of \(V_Tv\) at each remaining \(x^{-1}H\) independent of the lift and zero on \(\mathcal S\).
Summing these evaluations defines a rational linear map from the direct sum in (6) to the complex dual of \(\mathcal K_p(\mathcal S)\), viewed as a rational vector space.
It sends \(\gamma_j\) to the \(j\)-th coordinate functional.
A rational basis from this finite list therefore spans all those functionals over \(\mathbb C\) after taking images.
Their complex rank equals the dimension of the projected space because the target has finitely many coordinates, proving (7) even for a zero span or an infinite-dimensional relation quotient.

**Dependency scope.**
The two C2804 sections supply exactly the inverse identity and rational block finiteness under the same factorization and coset conventions.
The review checked this application and took those results as given.
It did not re-audit their upstream proofs or sources.
No other substantive result is needed from the background links.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2809 statement](../../claims/Yin_C_A2809_v1.md#statement) | All hypotheses and conclusions, including admissible exponents and the two scalar fields in (7). |
| [Finding](#finding) | [C2809 argument](../../claims/Yin_C_A2809_v1.md#argument) | Entire proof from finite lifts through module generation and evaluation on the left coset space. |
| [Finding](#finding) | [C2804 factorization](../../claims/Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator) | Hypotheses, commensurator and right coset decomposition for the supplied block result. |
| [Finding](#finding) | [C2804 block separation](../../claims/Yin_C_A2804_v1.md#separating-the-blocks-on-the-right) | Applicability of (8) and rational block finiteness as given inputs. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
