---
author: Yin
---
# A single central projection for the determinant bound on a nonsofic extension

This project deduction for [A0007](../tasks/Yin_T_A0007_v1.md#contract) concerns the [group of C467](Yin_C_A0467_v1.md#the-group).
The quotient by its central involution is isomorphic to the group itself.
Consequently the part on which the involution acts by \(-1\) suffices to test the entire determinant bound.

## Statement

Take \(P=\Gamma\rtimes F_2\), \(F_2=\langle y,d\rangle\), \(H\), \(B=\mathbb Z[1/2]\) and \(\iota:B\to H\) as in [C467, (1) and (2)](Yin_C_A0467_v1.md#statement).
Let \(q:H\to P=H/\iota(\mathbb Z)\) be the quotient map and write \(j=q\iota(1/2)\).
For \(G=P\) or \(\Gamma\), use the group von Neumann algebra of left convolution with canonical trace \(\tau_G\).
Set
\[
  p=(1-j)/2,\qquad
  \tau_{G,-}(T)=2\tau_G(pT),\qquad
  \mathcal P_{G,-}(A)=(\operatorname{Tr}_m\otimes\tau_{G,-})(f(|A|)),
\]
where \(f(0)=0\), \(f(t)=\log t\) for \(t>0\), and \(\operatorname{Tr}_m(I_m)=m\).
Thus the trace is normalized on the central summand \(p\), while the matrix trace is unnormalized.
Use \(\mathcal P_G\) and \(D(G)\) in the [original convention](../tasks/Yin_T_A0007_v1.md#original-question).

1. There is a surjective endomorphism \(\phi:P\to P\) fixing \(F_2\) pointwise and mapping \(\Gamma\) onto itself, with \(\ker\phi^n=q\iota(2^{-n}\mathbb Z)\) for every \(n\ge0\).
   For both choices of \(G\), every \(m\ge1\) and every \(A\in M_m(\mathbb ZG)\),
   \[
        \mathcal P_G(A)=\sum_{n=0}^{\infty}2^{-n-1}
                           \mathcal P_{G,-}(\phi^n(A)).                     \tag{1}
   \]
   In particular \(D(G)\) is equivalent to \(\mathcal P_{G,-}(A)\ge0\) for all these matrices.
   This last inequality holds for \(\Gamma\).
2. The trace \(\tau_{P,-}\circ q\) on \(H\) is a pointwise limit of normalized traces of finite-image unitary representations.
   For every such approximating sequence and each fixed lift specified [below](#finite-image-models), the normalized logarithmic determinants of the lifted two-by-two matrix tend to \(-\infty\), although its value of \(\mathcal P_{P,-}\) is \(\log 2\).
   Moreover, under any surjection \(\pi:F_r\to P\) from a free group of finite rank, the trace \(\tau_{P,-}\circ\pi\) cannot be approximated pointwise by the full Galois averages of finite-image monomial unitary representations.
3. For an explicit invertible left convolution operator given by an element of \(\mathbb ZP\), [selection of whole coefficients on finite covers](#selection-on-finite-covers) followed by row and column translations into \(\Gamma\) loses at least one quarter of the normalized rank, even with trace \(\tau_{P,-}\).

These conclusions leave the inequality on the summand \(p\) of \(P\) open.

## Argument

### The endomorphism and the trace identity

In the [Laurent polynomial construction](Yin_C_A0467_v1.md#the-group), let \(tI_3\) act on the two summands \(X(R^3),Z(R^3)\) of the ring \(S_R\), where \(R=\mathbb Z[t,t^{-1}]\).
This automorphism commutes with the matrices \(Y,D\) giving the action of \(y,d\).
It preserves \(L_0=\ker\epsilon\) in both directions since \(\epsilon(tv)=2\epsilon(v)\).
It therefore induces an automorphism \(\theta\) of the [cover \(H\)](Yin_C_A0467_v1.md#two-central-quotients) fixing \(F_2\) pointwise and satisfying \(\theta\iota(b)=\iota(2b)\).
Since \(\theta\iota(\mathbb Z)\subseteq\iota(\mathbb Z)\), the formula \(\phi q=q\theta\) defines a surjective endomorphism of \(P\).
It preserves the free coordinate, so its restriction to \(\Gamma\) is surjective as well.
Taking the preimage of \(\iota(\mathbb Z)\) under \(\theta^n\) gives the asserted kernel \(C_n=q\iota(2^{-n}\mathbb Z)\), of order \(2^n\).

Put \(e_n=2^{-n}\sum_{h\in C_n}h\) and \(p_n=e_n-e_{n+1}\).
The \(e_n\) are decreasing central projections, with \(e_0=1\) and \(\tau_G(e_n)=2^{-n}\).
Their strong limit vanishes by faithfulness, so the \(p_n\) are pairwise orthogonal with sum \(1\), and \(p_0=p\).
On \(g\in G\),
\[
 \tau_G(e_ng)=2^{-n}\mathbf1_{C_n}(g)
             =2^{-n}\tau_G(\phi^n(g)).
\]
Since \(\phi^n(g)\in C_1\) exactly when \(g\in C_{n+1}\), subtraction gives
\[
     \tau_G(p_ng)=2^{-n}\tau_G(p\phi^n(g))
                 =2^{-n-1}\tau_{G,-}(\phi^n(g)).                         \tag{2}
\]
Apply (2) to diagonal entries of polynomials in \(A^*A\).
All \(\phi^n(A)\) have norm bounded by the sum of the absolute values of the coefficients of \(A\).
Polynomial approximation on the common compact spectral interval identifies the finite spectral measures of \(A^*A\) in (2), with the indicated weights.
Integrating \(t\mapsto f(\sqrt t)\) and summing over \(n\) proves (1).
The positive part has a finite total integral by the norm bound, and the negative part can be summed by monotone convergence even when its total integral is infinite.

Nonnegativity on the summand \(p\) now implies \(D(G)\).
Conversely let \(r=(\operatorname{Tr}_m\otimes\tau_G)(p\mathbf1_{(0,\infty)}(|A|))\).
For \(k\ge1\) the matrix \((1-j)(A^*A)^k\) is integral.
On \(p\) its nonzero singular values are obtained by \(t\mapsto 2t^{2k}\) from those of \(A\), while on \(1-p\) it vanishes.
Thus
\[
     \mathcal P_G((1-j)(A^*A)^k)=r\log 2+k\mathcal P_{G,-}(A).
\]
Nonnegativity for every \(k\) gives \(\mathcal P_{G,-}(A)\ge0\), including the case \(r=0\).
For \(\Gamma\) apply [C467, finite local models](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel).

### Finite-image models

The trace on group elements is \(\tau_{P,-}(g)=\mathbf1_{\{1\}}(g)-\mathbf1_{\{j\}}(g)\).
In the [selected-character construction of C467, (4)](Yin_C_A0467_v1.md#selected-characters) retain only odd \(k\) in \(0\le k<2^n\), with equal dimensions.
Outside \(\iota(B)\) the normalized trace still eventually vanishes.
At \(\iota(a/2^b)\) the phases differ from \(\exp(-2\pi i k a/2^b)\) by a quantity tending uniformly to zero for fixed \(a,b\).
For \(n\ge\max(b,1)\) the average of these latter phases over odd \(k\) is \(1\) on integers, \(-1\) on nonintegral half-integers and zero otherwise, by the finite geometric sum.
This gives the required approximation.

Write \(w=q\iota(1/4)\) and
\[
           A(z)=\begin{pmatrix}1&z\\-z&1\end{pmatrix}.
\]
On \(p\) we have \(w^2=j=-1\), so \(A(w)\) there is selfadjoint and \(A(w)^2=2A(w)\).
The projection \(pA(w)/2\) has trace \(1\) for the unnormalized matrix trace paired with \(\tau_{P,-}\).
It follows that \(\mathcal P_{P,-}(A(w))=\log 2\).
The same holds for \(jw\).
In particular the test uses only one representative of the nonidentity class \(w\langle j\rangle\) in \(P/\langle j\rangle\).

Fix any lift \(s=\iota(1/4+l/2)\), \(l\in\mathbb Z\), of this class to \(H\), using the same representative in both off-diagonal entries and lifting the identity to the identity.
Let \(\rho_n:H\to U(d_n)\) have finite image and normalized traces tending pointwise to \(\tau_{P,-}\circ q\).
With \(V_n=\rho_n(s)\), all eigenvalues of \(V_n\) have odd order because doubling is surjective on the finite abelian image of \(\iota(B)\).
Thus \(I+V_n^2\) is invertible.
Block elimination and the arithmetic-geometric mean inequality for squared singular values give
\[
 \frac1{d_n}\log|\det A(V_n)|
 =\frac1{d_n}\log|\det(I+V_n^2)|
 \le\frac12\log\!\left(2+2\operatorname{Re}\frac{\operatorname{Tr}_{d_n}(V_n^2)}{d_n}\right)
 \longrightarrow-\infty ,
\]
since \(q(s^2)=j\).
No zero singular value was omitted before taking this limit.

For the last assertion of part 2, suppose the full Galois averages in [C467](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) converge to \(\tau_{P,-}\circ\pi\).
The direct sum of all conjugates in the root-of-unity bases there is again finite-image monomial and its normalized trace is the rational-valued average.
Its tensor square is still finite-image monomial, and the normalized traces converge to
\[
          (\tau_{P,-}\circ\pi)^2=\mathbf1_{\ker(\phi\circ\pi)} .
\]
This contradicts [C467, the monomial characterization and nonsoficity](Yin_C_A0467_v1.md#statement), applied to the surjection \(\phi\circ\pi\).

### Selection on finite covers

The [extremal coefficient estimate](../ledger/Yin_L_A0098_v1.md#a-bound-from-an-extremal-coefficient) concerns the ordinary determinant, which vanishes when the coefficient has nonzero kernel.
We test the following way to find an injective coefficient.
Pass to a subgroup \(\Gamma\rtimes\Lambda\) with \(\Lambda\) of finite index in \(F_2\), select whole terms according to their free coordinates in each matrix entry, and translate rows and columns by group elements to place all selected terms over \(\Gamma\).
This permits arbitrary deletions, including those from choosing an extreme degree in a grading of the free coordinates.
It excludes splitting a coefficient by projections or adding rows or columns.

Take \(v=\operatorname{diag}\bigl(\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right),1\bigr)\) in \(\Gamma\).
It is the product \((I-E_{12})(I+E_{21})(I-E_{12})\) in \(E_R\), fixed by \(y,d\).
Its order is four and \(\langle v\rangle\cap\langle j\rangle=\{1\}\), as seen by projecting the ring \(S_R\) onto \(R\).
The elements
\[
   Q_1=(1+v+v^2+v^3)/4,\qquad
   Q_y=(1-v+v^2-v^3)/4,\qquad Q_d=(1-v^2)/2
\]
are orthogonal projections summing to \(1\), of respective traces \(1/4,1/4,1/2\) for both \(\tau_P\) and \(\tau_{P,-}\).
Choose generators \(\gamma_1,\ldots,\gamma_a\) of \(\Gamma\) and put
\[
       B_0=(a+2)+\sum_{i=1}^{a}\gamma_i,\qquad
       T=4\left(\sum_{g\in\{1,y,d\}}Q_g g\right) B_0\in\mathbb ZP .
\]
The sum in parentheses is unitary since all \(Q_g\) commute with \(y,d\).
The lower bound \(|B_0|\ge2\) follows from the triangle inequality, and \(B_0\) is invertible by the geometric series.
Thus \(T\) is invertible as an operator.
Its support generates \(P\), since \(Q_1B_0\) contains the identity and all \(\gamma_i\) with positive coefficients, and neither of the other two free coordinates vanishes.

Write \(X=F_2/\Lambda\), \(N=|X|\), and choose representatives \(s(x)\in F_2\).
In the decomposition into \(s(x)(\Gamma\rtimes\Lambda)\), the term of label \(g\) in column \(x\) occurs in row \(gx\) and is
\[
        4Q_g \bigl(s(gx)^{-1}g s(x)\bigr)
                  \bigl(s(x)^{-1} B_0 s(x)\bigr).
\]
Use the group trace of \(\Gamma\rtimes\Lambda\), or its normalized restriction to \(p\), paired with \(\operatorname{Tr}_N/N\).
This preserves the respective original trace because diagonal entries for a group element have identity coefficient only for the identity, and \(p\) acts diagonally.
After any selection the last factors still form a common invertible block diagonal factor on the right.
Removing this factor and the scalar \(4\) preserves the range.
For each fixed label the remaining blocks form a partial permutation with initial projections \(Q_g\) in the retained columns and final projections \(Q_g\) in the corresponding rows, since \(s(gx)^{-1}g s(x)\) commutes with \(Q_g\).
Distinct labels thus have orthogonal initial projections and orthogonal final projections.
Consequently the normalized rank, the trace of the range projection, drops by exactly \(\tau_P(Q_g)/N\) per deleted edge for either trace.
Row and column translations preserve this rank.

Draw the retained edges \(x\to gx\) between two copies of \(X\).
If translations put all retained terms over \(\Gamma\), the product of free coordinates along every cycle, in order of application and with inverses on reverse traversals, must be trivial.
Indeed the translated coordinates are all trivial and the row and column factors telescope around the cycle.
The factors \(s(x)\) also telescope, so the resulting alternating product of labels and inverses is trivial up to conjugation.
But along a cycle without backtracking consecutive labels are distinct, since each label gives a permutation.
On removing the identity labels the word is nonempty and freely reduced.
Two consecutive surviving letters either had different adjacent labels or were separated by a single identity label, in which case they have the same sign.
This contradiction also excludes cycles of two parallel edges.
The retained graph is therefore a forest, with at most \(2N-1\) of the \(3N\) edges.
Its normalized rank is at most \(1-(N+1)/(4N)\).
The loss persists as \(N\) increases.
This argument only rules out the stated method of obtaining a full-rank coefficient.

## Current assessment

[Selected decision](#decision-reviewed-central-projection)

## Assessment history

### Decision central-projection

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:21 |
| status | open |
| reason | The reduction, finite-image obstruction and rank estimate await independent review. The determinant inequality on the indicated summand of the semidirect product remains unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity (1), the equivalent determinant test, the two model obstructions and the finite-cover rank loss. |
| argument | [Argument](#argument) | The scaling automorphism of the cover, spectral measure calculation, powers, signed trace models, tensor squares and labeled graph. |
| dependency | [C467, construction](Yin_C_A0467_v1.md#the-group) | The Laurent ring, scalar quotient, action, finite generation and nonsoficity of the specified semidirect product. |
| dependency | [C467, kernel](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Integral determinant bound on the kernel. |
| dependency | [C467, cover](Yin_C_A0467_v1.md#two-central-quotients) | The central dyadic subgroup of the cover and the quotient by its integral subgroup. |
| dependency | [C467, finite models](Yin_C_A0467_v1.md#selected-characters) | The finite-image representations and phase computation (4) restricted here to odd indices. |
| dependency | [C467, monomial traces](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) | Monomial conjugation and the criterion relating the full Galois average to soficity. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#a-bound-from-an-extremal-coefficient) | The ordinary determinant estimate motivating the coefficient selection test. |

### Decision reviewed-central-projection

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:43 |
| status | proved |
| reason | The scaling map and trace splitting prove the equivalence. The two obstructions apply at the fixed choices and with the rank loss specified in the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity (1), the equivalent determinant test, the two model obstructions and the finite-cover rank loss. |
| argument | [Argument](#argument) | The scaling automorphism of the cover, spectral measure calculation, powers, signed trace models, tensor squares and labeled graph. |
| dependency | [C467, construction](Yin_C_A0467_v1.md#the-group) | The Laurent ring, scalar quotient, action, finite generation and nonsoficity of the specified semidirect product. |
| dependency | [C467, kernel](Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Integral determinant bound on the kernel. |
| dependency | [C467, cover](Yin_C_A0467_v1.md#two-central-quotients) | The central dyadic subgroup of the cover and the quotient by its integral subgroup. |
| dependency | [C467, finite models](Yin_C_A0467_v1.md#selected-characters) | The finite-image representations and phase computation (4) restricted here to odd indices. |
| dependency | [C467, monomial traces](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) | Monomial conjugation and the criterion relating the full Galois average to soficity. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#a-bound-from-an-extremal-coefficient) | The ordinary determinant estimate motivating the coefficient selection test. |
| review | [Independent finding R412](../audits/reviews/Yin_R_A0412_v1.md#finding) | All three parts and the exact uses of C467, including the lift, coset edge and normalization checks. |
