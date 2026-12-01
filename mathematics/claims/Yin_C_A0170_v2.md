---
author: Yin
---

# Three-translation mixed Schur ranks in the congruence double

## Statement

Let
\[
 V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad G=V_1*_{\langle b\rangle}V_2,
\]
where \(b=I+3E_{12}\), \(a=I+9E_{13}\), \(s=I+3E_{21}\), and \(t=I+3E_{32}\) belong to \(V\).
Subscripts specify the vertex copy.
In the original complex group algebra put
\[
 q=a_1+a_2,\qquad c=1-b,\qquad p=q+c.
\]
For any nonzero complex \(\alpha,\beta,\gamma,\kappa\) and any finite complex Laurent polynomials \(L_1,L_2\), set
\[
 f_1=\alpha a_1+\beta s_1+\gamma t_1+L_1(b),\qquad
 g_2=\kappa a_2+L_2(b).
\]
Then the actual regular ranks and inverses satisfy
\[
 \operatorname{rk}_G
 \begin{pmatrix}p&-(q+f_1)\\-(q+g_2)&p\end{pmatrix}=2,
 \qquad
 p-(q+g_2)p^{-1}(q+f_1)\in U_G^\times.
\]
Matrix rank uses the unnormalized matrix trace, and \(p\) is the already established actual affiliated unit.
In particular the fixed input \(f_1=a_1+s_1+t_1\), \(g_2=a_2\) has full rank.
The proof retains all original group translations in a 168-dimensional corner and uses an exact finite Laurent initial-matrix certificate, followed by the accepted polynomial-rank and two-corner comparisons.
No division property of the vertex or global closure, actual universal-localization identification, or Tor vanishing is assumed.
This is a theorem for the stated mixed inputs, not for arbitrary matrices over the congruence double and not a completion of A0001.

## Argument

### Preliminary coverage and exact structural checks

The retained C_A0170 and C_A0165 arguments do not directly settle the three-term corner.
No existing subgroup identification for \(\langle a^{-1}s,a^{-1}t\rangle\) was located in the scoped comparison.
No direct subgroup or height coverage is adopted as a premise here.

The reductions of \(a,s,t\) modulo two are three distinct involutions.
Their left permutations have no fixed points.
For phases with exponent constant on \(K\)-cosets, the exponent on an oriented \(h\)-edge \(x\to hx\) is the difference of the two coset exponents.
A reverse edge has the opposite difference.
Thus a directed cycle cover and its inverse have the same maximum total Laurent exponent.
A unique extremal cover, if one is found, must consist of two-cycles.
This is only a restriction on a certificate, not a proof that such a cover exists or fails to exist.

### Bounded search

The first search used a limit of 120 seconds and at most 64 reproducible assignments in [J_A0012](../computations/programs/Yin_J_A0012/readme.md).
It stopped after two completed assignments because trial one, with \(m_j=j\) for \(0\le j<42\), supplied a unique maximum matching of total exponent 1244.
Trial zero was the constant assignment and did not give this certificate.
The successful tight initial matrix has 305 entries, including the 168 matched entries, and its directed alternating graph is acyclic.

The exact retained input is [trial1.json](../computations/programs/Yin_J_A0012/inputs/trial1.json).
It contains the index conventions, original group-label matrices, phase parameters, weights, matching and dual potentials.
The [separate verifier](../computations/programs/Yin_J_A0012/verify.py) needs only that tracked input, not the search program or ignored search output.
It independently enumerates the binary matrices, reconstructs the twisted cosets and every Laurent edge, checks the integral dual inequalities, and topologically orders the tight graph.
Both programs completed successfully.
This is developer-side computational checking, not independent mathematical review.

### The exact fixed representation

Use the original group and labels:
\[
 V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \quad G=V_1*_{\langle b\rangle}V_2,\quad
 b=I+3E_{12},\quad a=I+9E_{13},\quad
 s=I+3E_{21},\quad t=I+3E_{32}.
\]
The reduction of \(V\) modulo two is all of \(D=\mathrm{SL}_3(\mathbb F_2)\), since the images of \(I+3E_{ij}\in V\) give its elementary transvections.
Gaussian elimination generates the group, whose order is \(7\cdot6\cdot4=168\).
Order its matrices lexicographically as row-major binary nine-tuples.
Set \(K=\{I+xE_{12}+yE_{13}:x,y\in\mathbb F_2\}\) and successively choose each coset representative as the least remaining matrix.
This fixes all 42 coset indices.

Let \(\omega=\exp(2\pi i/514)\).
For \(x=kx_j\), put
\[
 \eta(x;\zeta)=\omega^{2j+257k_{13}}\zeta^j,\qquad
 W(\zeta)\delta_x=\eta(x;\zeta)\delta_x,\qquad |\zeta|=1.
\]
The factor \(\omega^{257k_{13}}\) is the character of \(K\) that is nontrivial on \(\bar a\) and trivial on \(\bar b\).
On the graph spaces \((v,\pm Wv)/\sqrt2\) of two copies of the quotient representation, the off-diagonal blocks are
\[
 B_h(\zeta)=\tfrac12\bigl(\lambda_D(\bar h)
                  -W(\zeta)^*\lambda_D(\bar h)W(\zeta)\bigr).
\]
Thus \(B_a=\lambda_D(\bar a)\) is invertible and \(B_b=0\).
This retains the actual complex regular group factors in
\[
 H_f(\zeta)=\lambda_G(a_1)\otimes B_a(\zeta)
           +\lambda_G(s_1)\otimes B_s(\zeta)
           +\lambda_G(t_1)\otimes B_t(\zeta).                 \tag{1}
\]
No characteristic-two coefficient arithmetic is imposed on (1).

For any source point \(x\), the three destination points \(\bar a x,\bar s x,\bar t x\) are distinct.
Each of the 504 supported positions consequently contains exactly one original group label \(h_1\), with \(h\in\{a,s,t\}\).
At row \(r\), column \(c\), its scalar factor is
\[
 \tfrac12(1-\omega^{e_{rc}}\zeta^{d_{rc}}),\qquad
 d_{rc}=m_{[c]}-m_{[r]},\qquad
 e_{rc}=2([c]-[r])+257(k_{13,c}-k_{13,r})\pmod{514}.
\]
The verifier checks \(e_{rc}\ne0\) at every supported position.
At each \(a\)-position \(d_{rc}=0\) and \(e_{rc}=257\), so its scalar factor is one.
Thus each supported entry has exact degree at infinity
\[
                         d^+_{rc}=\max(0,d_{rc}).            \tag{2}
\]
The leading scalar is respectively \(-\omega^{e_{rc}}/2\), \(1/2\), or \((1-\omega^{e_{rc}})/2\), according to the sign of \(d_{rc}\), and is nonzero.
No floating-point comparison is used for this fact.

### From the tight graph to a group-ring endpoint unit

Let \(\pi\) be the retained row-to-column matching and \(u_r,v_c\) the integral dual potentials.
The verifier checks all 504 inequalities
\[
 d^+_{rc}+u_r+v_c\le0,\qquad
 d^+_{r,\pi(r)}+u_r+v_{\pi(r)}=0.                            \tag{3}
\]
The matched-degree sum is 1244 and equals \(-\sum_r u_r-\sum_c v_c\).
For each tight unmatched entry direct an edge from \(r\) to \(\pi^{-1}(c)\).
The verifier supplies a topological ordering of all 168 row vertices, proving acyclicity.

Multiply row \(r\) of (1) by \(\zeta^{u_r}\), column \(c\) by \(\zeta^{v_c}\), and put \(z=\zeta^{-1}\).
Every resulting exponent of \(z\) is nonnegative by (2)--(3), so this gives an ordinary polynomial matrix \(F(z)\) over \(\mathbb CG\).
Its constant term has exactly the tight leading entries.
Order rows topologically and columns by their matched rows.
All off-diagonal tight entries are then above the diagonal.
Every diagonal entry is a nonzero complex scalar times an original group unit \(a_1,s_1\), or \(t_1\).
Consequently \(F(0)\) is a unit already in \(M_{168}(\mathbb CG)\): normalize the diagonal and invert the strictly upper triangular remainder by a finite geometric sum.
Its regular rank is 168 in the original group.
This uses no implication from numerical quotient rank to original regular rank.

### Returning to the original mixed Schur matrix

By [C_A0022's polynomial rank comparison](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration), \(F(z)\) has rank 168 outside at most a countable subset of the complex line.
Its bounded group-ring coefficients meet that result's hypotheses.
For unit \(\zeta\), the scalar row and column gauges and coordinate permutations preserve rank.
Thus \(H_f(\zeta)\) is full rank for all but countably many unit values.
Fix one such value and the associated finite unitary vertex representation.

Put
\[
 q=a_1+a_2,\quad c=1-b,\quad p=q+c,\quad
 f_1=a_1+s_1+t_1,\quad g_2=a_2,\qquad
 M=\begin{pmatrix}p&-(q+f_1)\\-(q+g_2)&p\end{pmatrix}.
\]
The fixed \(p\) is an affiliated unit by [C_A0121 v1](../claims/Yin_C_A0121_v1.md#statement).
Use a separate unit-circle parameter to bend the second vertex by the two graph weights.
It gives representations of the actual amalgam for every bending parameter because \(B_b=0\).
The regular twists and their trace normalization are those of [C_A0123](../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients).

Add the first column of \(M\) to the second, then the first row to the second.
The resulting matrix is
\[
 M'=\begin{pmatrix}p&c-f_1\\c-g_2&2c-f_1-g_2\end{pmatrix}.
\]
Its unbent left \(12\) corner and right \(21\) corner are
\[
 \begin{pmatrix}A_1&-H_f\\0&-H_f\end{pmatrix},\qquad
 \begin{pmatrix}A_2&0\\-A_2&-A_2\end{pmatrix},\qquad
 A_j=\lambda_G(a_j)\otimes B_a .
\]
The \(A_j\) are bounded units and \(H_f\) is an affiliated unit of size 168.
Each corner therefore has rank 336.
The two-corner inequality gives
\[
                 336\operatorname{rk}_G M\ge336+336,
\]
and hence \(\operatorname{rk}_G M=2\).
Elimination at the known unit \(p\) makes
\[
                     p-(q+g_2)p^{-1}(q+f_1)
\]
an affiliated unit.
The core conclusion concerns the fixed matrix and original group labels stated above.
No vertex or global division-ring hypothesis, unknown localization identification, or Tor vanishing was used.

### Direct coefficient and edge-Laurent consequence

The same certificate also tolerates replacing
\[
 f_1=\alpha a_1+\beta s_1+\gamma t_1+L_1(b),\qquad
 g_2=\kappa a_2+L_2(b),
\]
where \(\alpha,\beta,\gamma,\kappa\ne0\) and \(L_1,L_2\) are arbitrary finite complex Laurent polynomials.
Indeed the three quotient permutations have disjoint support at each input point, so scaling their labels introduces no within-entry cancellation and leaves every exponent, tight edge, and matching unchanged.
The diagonal scalars of \(F(0)\) acquire only the corresponding nonzero coefficient.
The endpoint therefore remains a group-ring unit for each such coefficient choice.
The countable exceptional set of \(\zeta\) may depend on the coefficients, which does not affect the argument: choose \(\zeta\) after fixing them.
Every edge Laurent term has zero off-diagonal corner, term by term, because the two weight spaces reduce the entire cyclic subgroup generated by \(b\).
The other corner contains the nonzero scalar multiple \(\kappa A_2\), so it remains full.
Thus the same rank and Schur conclusions hold for these directly scaled inputs, with the original \(p\).
This consequence uses no additional search, prime, group label or coefficient-bound assumption.

### Evidence and remaining scope

The native certificate and its separate exact reconstruction are complete.
The quick subgroup comparison did not identify a direct prior theorem for the selected relative pair; no freeness assertion was used or proved.
The result does not settle arbitrary matrices over the congruence vertex or double and supplies no original-task counterexample.
No larger prime or further weight samples after success were investigated.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:38 |
| status | open |
| reason | The exact original-group Laurent endpoint certificate, mixed Schur rank transfer and uniform nonzero-coefficient extension await independent whole-proof and native-input inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full regular rank and actual Schur inverse for the fixed three-translation correction and all stated nonzero coefficient scalings and edge Laurent additions. |
| argument | [Argument](#argument) | Whole actual quotient and character construction, exact matching and polynomial endpoint unit, generic-rank passage, original-amalgam two corners, Schur elimination and parameter scope. |
| dependency | [Accepted polynomial-rank comparison](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Only its bounded matrix-polynomial generic-rank and degeneration argument, without an application of the unrelated zero-product support conclusions. |
| dependency | [Accepted mixed denominator](Yin_C_A0121_v1.md#decision-property-t-bending-test) | Only the original congruence double and the actual affiliated invertibility of p=a1+a2+1-b. |
| dependency | [Accepted two-corner rank inequality](Yin_C_A0123_v1.md#decision-mixed-denominator-chain-ranks) | Trace-preserving twists and the exact inequality for the two specified auxiliary corner ranks, not an unrestricted matrix-rank conclusion. |

### Decision reviewed-three-translation-corner

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:46 |
| status | proved |
| reason | Independent complete mathematical and native review verifies the actual group-ring endpoint unit, generic-rank and two-corner transfer, and all stated nonzero coefficient scalings and edge Laurent additions, without a vertex or global division premise. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire original mixed Schur rank and affiliated-unit conclusion for the specified nonzero coefficients and arbitrary finite edge Laurent additions. |
| argument | [Argument](#argument) | Whole exact finite representation, tracked certificate and group-ring endpoint, generic-rank comparison, original two corners, Schur elimination, coefficient quantifiers and native limits. |
| dependency | [Accepted polynomial-rank comparison](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Only the bounded matrix-polynomial generic-rank and degeneration argument. |
| dependency | [Accepted mixed denominator](Yin_C_A0121_v1.md#decision-property-t-bending-test) | Only the original congruence double and actual affiliated invertibility of p=a1+a2+1-b. |
| dependency | [Accepted two-corner inequality](Yin_C_A0123_v1.md#decision-mixed-denominator-chain-ranks) | Actual regular twists and the exact two-corner rank inequality, with the stated unnormalized trace factor. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0284_v1.md#whole-argument-and-native-certificate) | Whole fixed proof, all declared dependencies, exact native input and separate verifier/reconstruction, with actual reading order and cooperative search bounds disclosed. |

## Current assessment

[Selected decision](#decision-reviewed-three-translation-corner)
