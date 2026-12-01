---
author: Yin
---

# Arbitrary congruence lifts preserving a mixed Schur rank certificate

## Statement

Let
\[
 V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad G=V_1*_{\langle b\rangle}V_2,
\]
with \(b=I+3E_{12}\), \(a=I+9E_{13}\), \(s=I+3E_{21}\), and \(t=I+3E_{32}\).
Let \(\pi:V\to\mathrm{SL}_3(\mathbb F_2)\) be reduction and \(N=\ker\pi=\Gamma(6)\).
For nonzero complex \(\beta,\kappa\), any finite \(X\in\mathbb CV\) with
\[
                 \operatorname{supp}X\subset N\cup bN\cup aN\cup tN,
\]
and any finite complex Laurent polynomial \(L_2\), put
\[
 q=a_1+a_2,\quad c=1-b,\quad p=q+c,\qquad
 f_1=\beta s_1+X_1,\quad g_2=\kappa a_2+L_2(b).
\]
Then, in the actual regular representation with unnormalized coordinate trace,
\[
 \operatorname{rk}_G
 \begin{pmatrix}p&-(q+f_1)\\-(q+g_2)&p\end{pmatrix}=2,
 \qquad p-(q+g_2)p^{-1}(q+f_1)\in U_G^\times.
\]
There is no bound on the number, word lengths or complex magnitudes of the terms of \(X\), beyond finite support and the stated residue condition.
The phase used in the proof is chosen after these finite inputs are fixed; no simultaneous phase for all \(X\) is asserted.
In particular \(f_1=\alpha a_1+\beta s_1+\gamma t_1+L_1(b)\) is allowed with arbitrary complex \(\alpha,\gamma\), including zero, and arbitrary finite \(L_1\).

For the fixed matching, dual potentials and topological order specified below, the strict-upper predicate (3) has exactly the four allowed quotient labels \(I,\bar b,\bar a,\bar t\).
This finite classification is only for that sufficient certificate and order.
It is not a necessary classification of all original supports having full rank, and failure of the predicate does not imply a nonzero original kernel.
The actual group factors are retained for every lift.
No division-ring, localization or Tor premise is imposed on the unknown vertex or global closure, and no completion of A0001 is asserted.

## Argument

### Fixed data and the exact predicate

The selected order is retained in [upper_order.json](../computations/programs/Yin_J_A0012/inputs/upper_order.json).
The [base certificate](../computations/programs/Yin_J_A0012/inputs/trial1.json) retains the matching \(\sigma\), row potentials \(u_r\), column potentials \(v_c\), coset weights \(m_j=j\), and character-twisted phases.
Let \(\operatorname{pos}(r)\) be the position of row \(r\) in the fixed order.
The corresponding column order is specified by the matched column \(\sigma(r)\) of each ordered row.
The unchanged base certificate has all 168 matched entries labelled by the original \(s\).

Let \(D=\mathrm{SL}_3(\mathbb F_2)\), ordered lexicographically as in C_A0170 v2.
For \(x=kx_j\), write \(j(x)=j\) and \(\epsilon(x)=2j+257k_{13}\pmod{514}\).
For a quotient label \(d\in D\), its single possible corner position at source \(x\) has row \(r=dx\), column \(c=x\), and scalar Laurent factor
\[
 \tfrac12\left(1-\omega^{e(d,x)}\zeta^{\ell(d,x)}\right),\qquad
 \ell(d,x)=j(x)-j(dx),\quad e(d,x)=\epsilon(x)-\epsilon(dx),
 \quad \omega=e^{2\pi i/514}.                               \tag{1}
\]
If \(\ell(d,x)=0\) and \(e(d,x)=0\pmod{514}\), that entry is identically zero and imposes no condition.
Otherwise put
\[
        k(d,x)=\max(0,\ell(d,x))+u_{dx}+v_x.                 \tag{2}
\]
The fixed strict-upper predicate is
\[
 \begin{split}
 k(d,x)&\le0\quad\text{for every nonzero position},\\
 k(d,x)=0&\ \Longrightarrow\
       \operatorname{pos}(dx)<\operatorname{pos}(\sigma^{-1}(x)).
 \end{split}                                               \tag{3}
\]
The strict inequality prevents additions from modifying the already selected \(s\)-diagonal.
This predicate refers to this one retained order and these unchanged potentials; no optimization over orders or new potentials is included.

### Complete enumeration

The [classifier](../computations/programs/Yin_J_A0012/classify_upper.py) enumerated all 168 quotient matrices, reconstructing (1)--(3) with exact integer and root-of-unity exponent arithmetic.
It first rechecked the original 305 tight entries against the retained order, all base inequalities and matched equalities, and that every matched entry is labelled \(s\).
It uses no matching solver or search and does not change the prime.
The complete enumeration finished within its 120-second limit.
Its replaceable report contains every tested matrix and, for each excluded label, a concrete first violating position.

The allowed class is exactly
\[
                         \mathcal A=\{I,\bar b,\bar a,\bar t\}.       \tag{4}
\]
In the fixed zero-based matrix enumeration these are respectively \(76,124,100,77\).
The following finite data were checked.

| Quotient label | Nonzero corner positions | Tight positions | Predicate |
| --- | ---: | ---: | --- |
| \(I\) | 0 | 0 | passes |
| \(\bar b\) | 0 | 0 | passes |
| \(\bar a\) | 168 | 55 | passes |
| \(\bar t\) | 168 | 82 | passes |
| \(\bar s\) | 168 | 168 | fails at the matched diagonal |

The other 163 labels also fail (3).
In particular (4) includes both identically zero corners rather than interpreting their missing entries as zero-degree constraints.
The conclusion is an exact classification for (3), not a necessary classification of all supports giving full rank or all supports that might be handled by another certificate.

### Arbitrary original lifts preserve the diagonal

Let \(\pi:V\to D\) be reduction modulo two and let
\[
 N=\ker\pi
   =\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb Z/6\mathbb Z)).
\]
The equality follows entrywise from the simultaneous congruences modulo two and three.
Since \(N\) is normal,
\[
           \pi^{-1}(\mathcal A)=N\cup bN\cup aN\cup tN.       \tag{5}
\]
Choose \(\beta\ne0\) and any finite \(X\in\mathbb CV\) supported in (5).
In the first vertex put
\[
                            f_1=\beta s_1+X_1.              \tag{6}
\]
The coefficient of \(s_1\) in (6) cannot be cancelled by \(X_1\), because \(\bar s\notin\mathcal A\).

In the actual regular twist, a term \(c_hh_1\) of \(X_1\) contributes
\[
                      c_h\lambda_G(h_1)\otimes B_{\pi(h)}(\zeta).
\]
Its original group factor is retained, even if \(\pi(h)=I\) or \(\bar b\).
For those two images the entire corner is zero because its finite representation block is zero; no equality \(h=1\) or \(h=b\) in the original group is inferred.
Every other term has the scalar Laurent positions described by (1), depending only on \(\pi(h)\).
By (3), after the unchanged scalar row and column gauges and \(z=\zeta^{-1}\), it is a polynomial matrix whose constant term is strictly upper triangular in the fixed order.
Several original lifts can contribute to one position, but sums can only alter that strictly upper entry or cancel it; they cannot create a lower or diagonal entry.

The \(\beta s_1\) contribution has at every matched position the same nonzero leading scalar as in the base certificate, multiplied by \(\beta\lambda_G(s_1)\).
Every other \(s\)-entry is either strictly above the diagonal or of strictly lower Laurent order, by the base-certificate check.
Consequently the complete initial matrix for (6) is upper triangular with units on every diagonal position.
It is a unit already in \(M_{168}(\mathbb CG)\), by diagonal normalization followed by a finite nilpotent inverse.
There is no bound on the number, word lengths or complex magnitudes of the terms of \(X\), beyond finite support.

For each fixed \(\beta,X\), the accepted polynomial-rank comparison makes the original first corner full rank for all but countably many unit values of \(\zeta\).
The exceptional set may depend on \(\beta,X\); the parameter is chosen after these inputs.
No single phase is claimed to work for all finite \(X\) simultaneously.

### The original mixed matrix and its precise scope

Retain
\[
 q=a_1+a_2,\qquad c=1-b,\qquad p=q+c,\qquad
 g_2=\kappa a_2+L_2(b),\qquad \kappa\ne0,
\]
where \(L_2\) is any finite complex Laurent polynomial and \(f_1\) is as in (6).
The second-vertex corner remains full because \(B_a\) is a permutation unit and every edge Laurent term has zero corner.
Fix a unit phase where the first corner is full, then apply the separate genuine amalgam bending parameter and the two-corner inequality exactly as in [C_A0170 v2](../claims/Yin_C_A0170_v2.md#returning-to-the-original-mixed-schur-matrix).
The two triangular corners both have rank 336.
Thus, with unnormalized coordinate trace,
\[
 \operatorname{rk}_G
   \begin{pmatrix}p&-(q+f_1)\\-(q+g_2)&p\end{pmatrix}=2,
 \qquad
 p-(q+g_2)p^{-1}(q+f_1)\in U_G^\times.                       \tag{7}
\]
The known actual unit \(p\) and the original polynomial-rank and two-corner theorems remain the same inputs.
No vertex or global division property or Tor vanishing is used.

In particular one may take
\[
 f_1=\alpha a_1+\beta s_1+\gamma t_1+L_1(b)
\]
with \(\beta\ne0\), arbitrary \(\alpha,\gamma\in\mathbb C\), and arbitrary finite \(L_1\).
The parameters \(\alpha\) and \(\gamma\) may now be zero because their terms lie in the strict-upper class rather than on the preserved matched diagonal.
This consequence does not modify the accepted earlier version; it follows from the same fixed certificate with the present additional inspection.

The actual generality in (5)--(7) concerns arbitrary finite sums of arbitrary original lifts of the four allowed residues, not just the four displayed representatives.
The finite predicate is sufficient.
Failure of (3) does not show that an original lift has a nonzero kernel, and another order, certificate, or cancellation between chosen coefficients could have a wider scope.
No such wider class was investigated here.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:01 |
| status | open |
| reason | The complete finite-label classification and the uniform arbitrary-original-lift rank theorem await independent mathematical and native inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact fixed-predicate classification and full mixed Schur rank for arbitrary finite original lifts in the four stated residue fibers, including zero alpha or gamma. |
| argument | [Argument](#argument) | Whole exact scalar predicate, complete 168-label enumeration, identity-image treatment, unchanged original diagonal, arbitrary sums of lifts, coefficient quantifiers and original-rank transfer. |
| dependency | [Accepted original corner construction](Yin_C_A0170_v2.md#decision-reviewed-three-translation-corner) | The actual group and phase setup, fixed base certificate, unit p and accepted polynomial-rank and two-corner interfaces, without borrowing the new zero-coefficient or arbitrary-lift conclusions. |

### Decision reviewed-arbitrary-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:14 |
| status | proved |
| reason | Independent full mathematical and native review verifies the complete fixed-predicate classification and the original mixed Schur rank theorem for arbitrary finite lifts in the four allowed residue fibers, including zero alpha or gamma. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire exact finite classification, arbitrary-original-lift rank and Schur-unit theorem, all coefficient quantifiers and sufficient-predicate limits. |
| argument | [Argument](#argument) | Whole zero-entry-aware predicate, complete 168-label computation, unchanged diagonal under arbitrary finite sums, phase choice and actual original-matrix transfer. |
| dependency | [Accepted original corner construction](Yin_C_A0170_v2.md#decision-reviewed-three-translation-corner) | Unchanged actual group and phase setup, base certificate, unit p and polynomial-rank/two-corner interfaces only; the wider support and zero-coefficient conclusions are proved here. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0286_v1.md#whole-fixed-classification-and-arbitrary-lift-argument) | Whole proof, all declared inputs, fixed order and native classifier, independent reconstruction of every record and exclusion witness, with exact execution and scope limits. |

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-lifts)
