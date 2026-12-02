---
author: Yin
---

# Universal mixed-Schur regularization and its unchanged endpoint kernel

This bounded comparison concerns [A0001](../tasks/Yin_T_A0001_v1.md#contract) on the actual congruence double.
The punctured full-rank assertion below is a direct reuse of the single-translation corner mechanism and its matrix amplification.
The question is whether that assertion supplies any independent information about the kernel at the zero parameter.
It does not use a vertex or global division-ring hypothesis, a zero-parameter inverse, or a finite-jet bound.

## Statement

Retain
\[
 V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad G=V_1*_{\langle b\rangle}V_2,
\]
with \(b=I+3E_{12}\), \(a=I+9E_{13}\), \(s=I+3E_{21}\), and
\[
 N=\Gamma(6)=\ker(V\to\mathrm{SL}_3(\mathbb F_2)),\qquad
 q_0=a_1+a_2,\quad c=1-b,\quad p=q_0+c.
\]
The scalar \(p\) is the established actual affiliated unit from [C_A0121 v1](../claims/Yin_C_A0121_v1.md#statement).
Let \(n\ge1\) and \(X\in M_n(\mathbb CN)\), using the first vertex inclusion.
All scalar group operators in matrix formulas act by their \(n\)-fold diagonal amplification.

For \(z\in\mathbb C\), put
\[
 f_1(z)=zs_1I_n+cI_n-X,\qquad
 g_2(z)=za_2I_n+cI_n,
\]
\[
 M_X(z)=
 \begin{pmatrix}
 pI_n&-(q_0I_n+f_1(z))\\
 -(q_0I_n+g_2(z))&pI_n
 \end{pmatrix}.                                             \tag{1}
\]
Then every \(z\ne0\) gives \(\operatorname{rk}_G M_X(z)=2n\).
The Schur complement at \(pI_n\) is
\[
 Q_X(z)=X-zs_1I_n-za_2I_n
       +za_2p^{-1}X-z^2a_2p^{-1}s_1I_n,                    \tag{2}
\]
which belongs to \(M_n(U_G)^\times\) for \(z\ne0\), while \(Q_X(0)=X\).

No claim of a bounded inverse is made.
The actual endpoint rank is
\[
 \operatorname{rk}_G M_X(0)=n+\operatorname{rk}_G X.           \tag{3}
\]
Thus this construction retains the numerical rank of \(X\) without calculating it.
The endpoint kernel projection is exactly one half of the two-by-two matrix with every entry equal to the original \(P_X\), as in (6).
On that diagonal kernel subspace, the original bounded matrix has norm exactly \(|z|\) times the vector norm, as in (7).
Consequently the spectral projection of \(|M_X(z)|\) on \([0,|z|]\) has trace at least \(\dim_G\ker X\), and any bounded inverse, if it exists and that dimension is positive, has norm at least \(1/|z|\).
For \(n=2\) and \(X=\operatorname{diag}(0,1)\), the ranks are four off zero and three at zero in the same actual torsion-free group.
This disproves endpoint rank preservation from punctured invertibility, not Atiyah integrality.

## Argument

### Which existing mechanism proves punctured invertibility

Use the mod-two graph representation from [C_A0170 v2](../claims/Yin_C_A0170_v2.md#the-exact-fixed-representation), but no matching or strict-upper classification is needed.
One can fix the coset phases before \(n,X,z\).
On \(K=\langle\bar a,\bar b\rangle\cong C_2^2\), use the character taking \(\bar a\) to \(-1\) and \(\bar b\) to \(1\).
Give the 42 coset representatives distinct 257th roots of unity and extend by this character.
Then \(B(a)\) is a permutation unit and \(B(b)=0\).
Since \(\bar s\notin K\), every point \(x\in D\) satisfies \(K\bar s x\ne Kx\).
The resulting phase ratio is a sign times a nontrivial 257th root and cannot be one.
Therefore \(B(s)\) is also an invertible weighted permutation.

For \(h\in N\), the quotient representation sends \(h\) to the identity.
In the regular twist its action is still
\[
                         \lambda_G(h)\otimes I_{2d},
 \qquad d=168.
\]
In particular every entry of \(X\) has zero off-diagonal auxiliary corner, while its original regular group operator is retained on the diagonal auxiliary blocks.
The same is true of \(c\), since the auxiliary representation of \(b\) preserves the two graph weight spaces.

The column and row additions in [C_A0170 v1](../claims/Yin_C_A0170_v1.md#two-triangular-vertex-corners), now in blocks of size \(n\), transform (1) into
\[
 M'_X(z)=
 \begin{pmatrix}
 pI_n&X-zs_1I_n\\
 -za_2I_n&X-zs_1I_n-za_2I_n
 \end{pmatrix}.                                             \tag{4}
\]
Write \(A_j=I_n\otimes(\lambda_G(a_j)\otimes B(a))\) and
\(S_1=I_n\otimes(\lambda_G(s_1)\otimes B(s))\), up to a fixed permutation of coordinates.
The unbent first-vertex \(12\) corner and second-vertex \(21\) corner of (4) are
\[
 \begin{pmatrix}A_1&-zS_1\\0&-zS_1\end{pmatrix},
 \qquad
 \begin{pmatrix}A_2&0\\-zA_2&-zA_2\end{pmatrix}.              \tag{5}
\]
They are boundedly invertible of size \(2nd\) whenever \(z\ne0\).
A separate unit-circle bending parameter for the second vertex preserves the common edge.
The [two-corner inequality](../claims/Yin_C_A0123_v1.md#statement) therefore gives
\[
           2d\,\operatorname{rk}_G M_X(z)\ge 2nd+2nd,
\]
proving full rank \(2n\).

This is a matrix amplification and a proof-level adaptation of C_A0170 v1: the additional terms are not merely edge Laurent terms as in that theorem's statement, but have zero corner because they lie in the actual kernel of the chosen quotient.
C_A0123 already permits the required matrix sizes and vertex coefficients.
The three-translation matching in C_A0170 v2 and the four-residue classification in v3 are not needed for this argument.

### Ordered Schur calculation

Since
\[
 q_0I_n+f_1(z)=pI_n+zs_1I_n-X,\qquad
 q_0I_n+g_2(z)=pI_n+za_2I_n,
\]
the legitimate Schur complement is
\[
 pI_n-(pI_n+za_2I_n)p^{-1}(pI_n+zs_1I_n-X).
\]
Expanding in that order gives (2).
No commutation of \(X\) with \(p^{-1}\), \(a_2\), or \(s_1\) is used.
The fixed inverse \(p^{-1}\) exists at every value of \(z\), but this says nothing about an inverse for \(Q_X(0)=X\).
The standard affiliated block elimination gives
\[
              \operatorname{rk}_G M_X(z)
                         =n+\operatorname{rk}_G Q_X(z).
\]
For \(z\ne0\), full rank in a square finite tracial affiliated algebra gives the asserted inverse of \(Q_X(z)\).

### The original kernel is retained exactly at zero

Let \(P_X\in M_n(\mathcal N(G))\) be the actual kernel projection of \(X\).
At \(z=0\),
\[
 M_X(0)=\begin{pmatrix}pI_n&-pI_n+X\\-pI_n&pI_n\end{pmatrix}.
\]
Its second equation and injectivity of \(p\) give \(x=y\); the first then gives \(Xy=0\).
Thus its Hilbert-space kernel is exactly
\[
                  \{(v,v):v\in\ker X\}.
\]
The orthogonal projection is
\[
 P_{M_X(0)}=\tfrac12
       \begin{pmatrix}P_X&P_X\\P_X&P_X\end{pmatrix}.          \tag{6}
\]
Taking the unnormalized coordinate trace proves (3).
Subgroup inclusion preserves the original regular kernel dimension of \(X\), so this is also the same dimension over \(N\).
Formula (6) transports the original projection exactly; this calculation alone does not determine its trace.

For a concrete nonzero input in the actual torsion-free group, take \(n=2\), \(X=\operatorname{diag}(0,1)\in M_2(\mathbb CN)\).
Then
\[
 \operatorname{rk}_G M_X(z)=4\quad(z\ne0),\qquad
 \operatorname{rk}_G M_X(0)=3.
\]
All matrices in this example are over the actual complex group ring.
The example refutes the proposed inference from punctured invertibility to endpoint rank preservation; it is not an Atiyah counterexample, and all its ranks are integral.

### Quantitative collapse on the transported kernel

For \(v\in\ker X\) and \(w=(v,v)/\sqrt2\), the original bounded matrix (1) gives
\[
 M_X(z)w=-\frac z{\sqrt2}(s_1v,a_2v),\qquad
                         \|M_X(z)w\|=|z|\,\|w\|.            \tag{7}
\]
Both translations are unitary in the regular Hilbert space.
This calculation has no domain issue from \(p^{-1}\), since it uses \(M_X(z)\) directly.

Write \(\nu=\dim_G\ker X\).
The spectral projection of \(|M_X(z)|\) on \([0,|z|]\) has trace at least \(\nu\).
Indeed if its trace were smaller, its orthogonal complement would meet the range of (6) nontrivially by finite von Neumann dimension comparison.
Every nonzero vector in that intersection would have norm strictly increased beyond \(|z|\), contradicting (7).
Thus the original endpoint mass can accumulate at scale \(|z|\) although the kernel is zero at every nonzero parameter.

If \(\nu>0\) and \(z\ne0\), any bounded inverse of \(M_X(z)\), when one exists, has norm at least \(1/|z|\).
An affiliated inverse may instead be unbounded.
Consequently no uniform bounded-inverse or small-spectrum conclusion follows merely from the punctured full-rank proof.

### The gap left by this construction

The same actual-group limitation is consistent with the accepted [marker-degeneration example](../claims/Yin_C_A0121_v3.md#consequence-for-continuation): expected graph support can drop at a zero marker even when the row rank is unchanged.
The current family has the stronger immediate endpoint rank jump (6).
Its kernel projections are zero for every \(z\ne0\), but need not equal or converge to the endpoint projection.

The polynomial generic-rank comparison controls generic rank and permits exceptional parameters; it provides no converse forcing the rank at zero to be generic.
Likewise [C_A0143](../claims/Yin_C_A0143_v1.md#statement) distinguishes actual rational evaluation from a formal Laurent representation and its pole conditions.
The present argument establishes neither a zero-regular inverse for \(Q_X\) nor a uniform finite-jet or pole bound.
That separate theorem is not applied automatically to this different polynomial family.

The corner test deliberately discards all off-diagonal auxiliary information about \(X\), because \(N\) acts trivially in the chosen finite quotient.
It therefore gives the same punctured conclusion for every \(X\), including the explicit endpoint-kernel example above.
The [existing congruence-group coverage](../ledger/Yin_L_A0001_v2.md#consequences-in-the-actual-regular-representation), independently checked in [R293](../audits/reviews/Yin_R_A0293_v1.md#congruence-vertex-source-applicability), separately supplies integer rank for every \(X\in M_n(\mathbb CN)\) by JZ19.
Hence the entire endpoint family already has integer rank, although the exact integer is not calculated here.
That source application is not used in the proof of the punctured units, projection identity or spectral estimate above.
Those formulas remain a boundary on endpoint rank preservation.
The later [analytic-double theorem](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) independently covers every complex matrix over the whole double.
It is not an input to the corner proof or an endpoint rank-preservation statement; the exact jump and spectral formulas above retain their original scope.
Further enlargement of this vertex-endpoint family supplies no additional integrality coverage for that group.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:24 |
| status | open |
| reason | The universal matrix regularization, ordered Schur formula, exact endpoint kernel and quantitative collapse await independent whole-proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every matrix size and every finite matrix over the level-six subgroup, punctured full rank, exact Schur expression, unchanged endpoint kernel, spectral estimate and actual integral-rank jump example. |
| argument | [Argument](#argument) | Whole fixed representation and matrix amplification, actual zero corners, two-corner inequality, ordered elimination, projection and trace calculation, Hilbert norm estimate and endpoint limitations. |
| dependency | [Accepted actual graph representation](Yin_C_A0170_v2.md#decision-reviewed-three-translation-corner) | Only the congruence double, mod-two graph representation and exact single-translation blocks; the matching and arbitrary-lift classifications are not invoked. |
| dependency | [Accepted mixed denominator](Yin_C_A0121_v1.md#decision-property-t-bending-test) | Only the actual affiliated unit p=1-b+a1+a2 in the original group. |
| dependency | [Accepted two-corner inequality](Yin_C_A0123_v1.md#decision-mixed-denominator-chain-ranks) | Actual normal twists, unnormalized trace factor and rectangular or amplified corner inequality at the stated matrix sizes. |

### Decision reviewed-punctured-endpoint

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:51 |
| status | proved |
| reason | Independent complete review verifies the universal punctured matrix units, ordered Schur expression, unchanged endpoint kernel and quantitative spectral collapse, retaining the actual rank-jump and unknown-rank limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every matrix size and every finite matrix over the level-six subgroup, punctured full rank, exact Schur expression, unchanged endpoint kernel, spectral estimate and actual integral-rank jump example. |
| argument | [Argument](#argument) | Whole fixed representation and matrix amplification, actual zero corners, two-corner inequality, ordered elimination, projection and trace calculation, Hilbert norm estimate and endpoint limitations. |
| dependency | [Accepted actual graph representation](Yin_C_A0170_v2.md#decision-reviewed-three-translation-corner) | Only the congruence double, mod-two graph representation and exact single-translation blocks; the matching and arbitrary-lift classifications are not invoked. |
| dependency | [Accepted mixed denominator](Yin_C_A0121_v1.md#decision-property-t-bending-test) | Only the actual affiliated unit p=1-b+a1+a2 in the original group. |
| dependency | [Accepted two-corner inequality](Yin_C_A0123_v1.md#decision-mixed-denominator-chain-ranks) | Actual normal twists, unnormalized trace factor and rectangular or amplified corner inequality at the stated matrix sizes. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0288_v1.md#whole-punctured-family-and-endpoint-argument) | Entire fixed statement and argument, exact declared dependencies and all actual mathematical, native where applicable, quantifier and scope limits recorded in this finding. |

## Current assessment

[Selected decision](#decision-reviewed-punctured-endpoint)
