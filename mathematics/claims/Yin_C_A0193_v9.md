---
author: Yin
---

# Common kernels and isolated characters for mixed subgroup fractions

## Statement

Let \(G\) be finitely generated and torsion-free, \(H=\langle h\rangle\) with \(h\ne e\), \(B=\mathbb C(h)\), \(U=U_G\), and \(D=D_G\).
Start from the original finite-rank equation for \(u\in U\), with arbitrary finite rank on \(h\) and total complex rank at most three on the other labels.
For each occupied external label \(v\), assume every nonzero element of both \(B+vB\) and \(B+Bv\) is an affiliated unit.
Use exactly the simultaneous fractions \(f_1,f_2,f_3\) and their endpoint bases from the accepted [three-boundary reduction](Yin_C_A0193_v2.md#decision-reviewed-three-boundaries).
If \(u\notin D\), then the two differences have a nonzero common right kernel:
\[
        \ker_U(f_1-f_3)\cap\ker_U(f_2-f_3)\ne0.
\]
This is a necessary condition on those simultaneous fractions, not a claim about arbitrary pairs of nonunits.

For the remaining assertions, take the mixed list \((g,g,k)\), so the original rank is at most two on \(g\), at most one on \(k\), and arbitrary finite on \(h\).
Put \(K=\langle h,g,k\rangle\) and \(L=\langle h,g\rangle\).
If an actual character \(\widetilde\chi:K\to\mathbb Z\) kills \(h,g\) and is nonzero on \(k\), then the original detected element belongs to \(D\).
No division property of \(D_L\) or \(D_K\) is a premise.

Suppose instead only that an actual character \(\chi:K\to C_2\) kills \(h,g\) and sends \(k\) to the nonzero class, and set \(K_0=\ker\chi\).
Under the hypothetical nonmembership \(u\notin D\), write the simultaneous third fraction as
\[
 f_3=(d_0+kd_1)^{-1}(n_0+kn_1),\qquad d_j,n_j\in B,
\]
with its two coefficient columns independent over \(B\).
For \(i=1,2\), define actual units
\[
 A_i=d_0f_i-n_0,\quad B_i=d_1f_i-n_1,\quad
 C_i=B_iA_i^{-1}\in D_L^\times,\quad V_i=kC_i.
\]
Use right affiliated kernel modules over \(U_K\) and put
\[
 Q=\ker(f_1-f_3)\cap\ker(f_2-f_3),\qquad
 W=\ker(1+V_1)\cap\ker(1+V_2).
\]
Then \(A_1Q=A_2Q=W\), and \(A_1v=A_2v\) for every \(v\in Q\).
Also
\[
 A_1\ker(f_1-f_2)=A_2\ker(f_1-f_2)=\ker(C_1-C_2).
\]
Set \(a=k^2\), \(\sigma(X)=kXk^{-1}\), and
\[
 N_i=1-\sigma(C_i)aC_i,\qquad
 J=\begin{pmatrix}C_1-C_2\\N_1\\N_2\end{pmatrix}\in M_{3,1}(D_{K_0}).
\]
The exact index-two kernel formula and relative bound are
\[
 \dim_K Q=\dim_K W=\tfrac12\dim_{K_0}\ker J>0,
 \qquad 0<2\dim_K Q\le\dim_K\ker(f_1-f_2).
\]
Dimensions use the canonical normalized group trace on the indicated scalar modules; the displayed one-half factor is the subgroup-index normalization.
The original adjoint-flipped endpoint data give the corresponding necessary common-kernel construction on the other side.
No independence of the two sides, injectivity of \(J\), recovery under the finite character alone, or complete deletion of A0003's local condition is asserted.

## Argument

### Original simultaneous data and scope

Let \(G\) be finitely generated and torsion-free, \(H=\langle h\rangle\) with \(h\ne e\), \(B=\mathbb C(h)\), \(U=U_G\), and \(D=D_G\).
Start with an actual original finite-rank solution with arbitrary finite rank on \(h\), at most two complex rank-one terms at \(g\notin H\), and one at \(k\notin H\).
Keep the two-sided binomial-unit assumptions for these labels.
Let
\[
 K=\langle h,g,k\rangle,\qquad
 \chi:K\to C_2,\quad \chi(h)=\chi(g)=0,\quad\chi(k)=1,
 \qquad K_0=\ker\chi,\quad L=\langle h,g\rangle.
\]
Assume, for the necessary conditions below, that the detected element satisfies \(u\notin D\).

Use the actual simultaneous construction of [C193 v2](../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions).
Thus the first-factor space has right \(B\)-basis \(w_1,w_1f_1,w_2,w_2f_2\), with
\[
 f_1,f_2\in D_L\setminus B,\qquad
 f_3=(d_0+kd_1)^{-1}(n_0+kn_1)\notin B,\qquad d_j,n_j\in B,
\]
and
\[
                 w_1(f_1-f_3)+w_2(f_2-f_3)=0.       \tag{1}
\]
The two coefficient columns \((d_0,d_1)^{\mathsf T}\) and \((n_0,n_1)^{\mathsf T}\) are independent over \(B\).
All three fractions arise from the same original basis construction, not from separately chosen rational elements.
The original second-factor spaces and their pairings are retained, even though the first common-kernel argument uses only the first-factor consequence (1).

The first factor space of \(\delta_Bu\) is \(1B+uB\), so there are columns \(c,e\in D^2\) with
\[
                         wc=1,\qquad we=u,\qquad w=(w_1,w_2). \tag{2}
\]
Indeed each entry of \(c,e\) lies in the appropriate space \(B+f_iB\).
Equations (1) and (2) are the original endpoint information used below.

### A nonmember forces a common kernel, not just two separate kernels

Put
\[
                 P=\begin{pmatrix}f_1-f_3\\ f_2-f_3\end{pmatrix}
                    \in M_{2,1}(D_K).
\]
Then
\[
                              \ker_U P\ne0.         \tag{3}
\]
The kernel here is the right affiliated module, equivalently the module of the common Hilbert-kernel projection of the two differences.
Since the entries lie in \(U_K\), the subgroup embedding preserves and reflects this kernel and its dimension.

Suppose instead that \(P\) is injective.
Form \(M=[P\ c]\in M_2(D)\).
If \(M(v,t)^{\mathsf T}=0\), multiplication by the original row \(w\), using \(wP=0\) and \(wc=1\), gives \(t=0\).
Then \(Pv=0\), and injectivity gives \(v=0\).
The square affiliated matrix \(M\) is therefore a unit in the finite affiliated matrix algebra.

Its inverse belongs to \(M_2(D)\).
For completeness, \(D\) is closed under adjoints, and for any two-by-two matrix \(M\) over \(D\) that is an affiliated unit, the first diagonal entry of \(M^*M\) is a positive injective scalar.
It is \(m_{11}^*m_{11}+m_{21}^*m_{21}\), whose kernel is the zero common kernel of the first column.
Invert that scalar in \(D\).
The scalar Schur complement of \(M^*M\) is a unit because both the full matrix and that pivot are units.
It and its inverse lie in \(D\).
The two-by-two Schur formula puts \((M^*M)^{-1}\) in \(M_2(D)\), and \(M^{-1}=(M^*M)^{-1}M^*\) has entries in \(D\).
This is the actual scalar-Gram inversion mechanism used in [C131 v2](../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations); no division assumption on \(D\) is made.

Now
\[
                           w=(0,1)M^{-1}\in M_{1,2}(D).
\]
Equation (2) gives \(u=we\in D\), contradicting the original assumption.
This proves (3).
It is stronger than asserting that each individual difference is a nonunit.

The argument applies to the actual simultaneous fractions for any C193 v2 failure, independently of the finite character.
It makes no assertion that arbitrary pairs of nonunits have a common kernel.

### The shared fractional coefficients give one common transform

For each \(i=1,2\), a nonzero expression \(a f_i-b\), \(a,b\in B\), is an affiliated unit.
Indeed write \(f_i=s_i^{-1}t_i\), with \(s_i,t_i\in B+gB\) independent on the right over \(B\).
For \(b'\in B\),
\[
                       f_i-b'=s_i^{-1}(t_i-s_i b')
\]
is a unit by the binomial assumption and \(f_i\notin B\).
If \(a\ne0\), apply this to \(a(f_i-a^{-1}b)\); if \(a=0\), use \(b\ne0\).

Set
\[
 A_i=d_0f_i-n_0,\qquad B_i=d_1f_i-n_1,\qquad
 C_i=B_iA_i^{-1}\in D_L^\times,\qquad V_i=kC_i.       \tag{4}
\]
Neither coefficient pair \((d_0,n_0)\), \((d_1,n_1)\) vanishes, by independence of the third fraction's coefficient columns.
Thus both \(A_i,B_i\) are units, and
\[
             (d_0+kd_1)(f_i-f_3)=(1+V_i)A_i.         \tag{5}
\]
All inverses in (4) are actual subgroup inverses and remain in \(D_L\).

Let
\[
 Q=\ker_{U_K}(f_1-f_3)\cap\ker_{U_K}(f_2-f_3),\qquad
 W=\ker_{U_K}(1+V_1)\cap\ker_{U_K}(1+V_2).
\]
These are now the native right \(U_K\)-modules; their kernel projections have the same canonical traces after embedding in \(U_G\), so (3) makes \(Q\) nonzero.
Then
\[
                         A_1Q=A_2Q=W,              \tag{6}
\]
and \(A_1v=A_2v\) for each \(v\in Q\).
Thus the passage to \(W\) uses the same vector, not two independent normalizations.

For the forward inclusion, \(v\in Q\) has \(f_1v=f_2v=f_3v\).
Consequently \(A_1v=A_2v=:w\) and \(B_1v=B_2v\).
Equation (5) gives \(w\in W\).

Conversely, let \(w\in W\), and put \(v_i=A_i^{-1}w\).
Then
\[
 A_1v_1=A_2v_2=w,\qquad
 B_1v_1=C_1w=-k^{-1}w=C_2w=B_2v_2.
\]
Writing
\(\Delta=f_1v_1-f_2v_2\), \(\eta=v_1-v_2\), these are
\[
                  d_0\Delta-n_0\eta=0,\qquad
                  d_1\Delta-n_1\eta=0.
\]
The matrix with columns \((d_0,d_1)^{\mathsf T}\) and \((-n_0,-n_1)^{\mathsf T}\) is invertible over \(B\).
Hence \(\Delta=\eta=0\).
Thus \(v_1=v_2=:v\), and (5) gives \(v\in Q\).
This proves (6).
In particular \(Q,W\) have the same Murray-von Neumann dimension under the canonical trace.

The same calculation, without the equations \(V_iw=-w\), gives
\[
                 A_1\ker_{U_K}(f_1-f_2)=
                 A_2\ker_{U_K}(f_1-f_2)=\ker_{U_K}(C_1-C_2). \tag{7}
\]
For the converse, equality \(C_1w=C_2w\) supplies the same two-by-two system for \(v_i=A_i^{-1}w\).
This is an exact consequence of the common third-fraction coefficients.

### The three-row even-subgroup condition

Put \(a=k^2\in K_0\), and let \(\sigma(X)=kXk^{-1}\) for \(X\in U_{K_0}\).
This automorphism need not have order two; its square is conjugation by \(a\).
In the actual subgroup decomposition
\(\ell^2(K)=\ell^2(K_0)\oplus k\ell^2(K_0)\), the matrix of \(V_i=kC_i\) is
\[
                    \begin{pmatrix}0&\sigma(C_i)a\\ C_i&0\end{pmatrix}.
\]
Define
\[
 N_i=1-\sigma(C_i)aC_i,\qquad
 J=\begin{pmatrix}C_1-C_2\\N_1\\N_2\end{pmatrix}
             \in M_{3,1}(D_{K_0}).                  \tag{8}
\]
Then the common kernel \(W\) corresponds exactly to
\[
                x\in\ker J
                \quad\longmapsto\quad (x,-C_1x).    \tag{9}
\]
In fact the two odd-coordinate equations are
\(y=-C_1x=-C_2x\), giving \((C_1-C_2)x=0\).
Under that equality the two even-coordinate equations are precisely \(N_1x=N_2x=0\).
Both implications of (9) follow from these same equations.

Using the index-two trace normalization and (6),
\[
          \dim_K Q=\dim_K W
               =\tfrac12\dim_{K_0}\ker J>0.         \tag{10}
\]
The strict inequality is the new necessary consequence of (3).
The row \(C_1-C_2\) cannot be omitted: two nonzero kernels of \(N_1,N_2\) separately do not supply a common solution with the same odd coordinate.

For comparison, the character automorphism fixes \(C_1,C_2\) and sends each \(V_i\) to \(-V_i\).
It maps \(W\) to the common kernel \(W_-\) of \(1-V_1,1-V_2\), preserving dimension.
Both \(W,W_-\) lie in \(\ker(C_1-C_2)\), and their intersection is zero, since an element in both satisfies \(V_1w=-w=w\).
Equations (6) and (7) therefore imply the relative estimate
\[
                0<2\dim_K Q
                  \le\dim_K\ker(f_1-f_2).           \tag{11}
\]
This bound concerns the same-label difference from the original simultaneous basis.
It is not a trace lower bound or an injectivity result.
When \(f_1=f_2\), its right side equals one and (8) reduces to the single defect condition with \(C_1=C_2\).
No false exclusion of that remaining case is asserted.

### What is and is not used from the second endpoints

The first-factor argument leading to (3) uses (1) and the two actual coordinates (2).
It does not replace the original second-factor constraints by independent choices.
A corresponding necessary common-kernel condition can be formed from those second endpoints by applying the same argument to the adjoint-flipped original identity.

Precisely, if
\(\delta u=\sum_i\Psi_{g_i}(l_i,r_i)\) before balancing, including the original subgroup-labelled terms, then
\[
                        \delta u^*
                           =\sum_i\Psi_{g_i^{-1}}(r_i^*,l_i^*).
\]
The repeated labels become \(g^{-1}\) and the third label \(k^{-1}\), with the same actual \(C_2\) character.
The original second planes, after taking adjoints, are the first planes of this identity.
The inverse-label binomial hypotheses follow from the original ones by multiplication by the group unitary.
Thus the foregoing construction gives a second three-row kernel condition for the simultaneous fractions obtained from these actual adjointed planes.
Those fractions are not freely chosen replacements for the first-side fractions.

No identity has been proved here that forces either this adjoint-side stack or \(J\) to be injective.
The remaining unused information is the pairing of the two endpoint bases in the original three primitive tensors, beyond their separate containment of \(1,u\) and \(1,u^*\).
In the four-dimensional first \(B\)-basis, the balanced original boundary has a specified rank-two coefficient matrix whose second factor space is exactly \(B1+Bu\).
Its coefficients must be retained when relating the two stack kernels; separate positive nullities and (11) do not impose that cross-side relation.

### Bounded outcome

A hypothetical nonmember now requires a nonzero common kernel of the two original differences, and equivalently the positive-nullity stack (8)--(10) with the shared coefficients fixed.
This adds a joint condition beyond the separate half-rank and norm equations.
It does not prove that either \(N_i\) or \(J\) is injective, recover a general separating projection, or settle the mixed-label case.

The current calculation stops here rather than assuming division of \(D_L\) or \(D_{K_0}\), or replacing the common kernel by the sum of the two separate kernels.
A further unit would need to use the exact cross-side coefficient pairing just identified, or prove an actual original-group restriction on this coupled stack.
Repeating (10) as another general rationality criterion would not constitute that step.
The common-kernel lemma and exact shared-transform formulas retain these limits.

### Recovery under an infinite separating character

Now suppose the mixed list has an actual character \(\widetilde\chi:K\to\mathbb Z\) that kills \(h,g\) and is nonzero on \(k\).
Assume for contradiction that \(u\notin D\), and use the simultaneous fractions and the units \(A_i,B_i,C_i\) from the preceding purely algebraic construction.
That construction, including (5), did not use the finite character.
The character action fixes the affiliated algebra \(U_L\) and multiplies \(k\) by every phase on the unit circle.
It therefore rotates \(V_i=kC_i\) through all phases and preserves the canonical trace.

For finitely many distinct nonzero scalars \(\lambda_j\), the right kernel modules of \(V_i-\lambda_j\) form a direct sum inside \(U_K\).
Indeed, polynomial interpolation in left multiplication by \(V_i\) isolates each summand in a finite relation among eigenvectors.
Their dimensions therefore have sum at most one.
The character action makes the dimensions equal for all scalars on the same nonzero circle.
Choosing arbitrarily many such scalars forces each of those dimensions to vanish.
In particular \(1+V_i\) has zero kernel and hence is a unit in the finite affiliated ring.
Equation (5) then makes \(f_i-f_3\) a unit, contradicting the nonunit consequence of the actual simultaneous construction.
This proves \(u\in D\).
It uses the actual infinite character and does not assert that a character to \(C_2\) lifts to it.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:31 |
| status | open |
| reason | The common-kernel strengthening, exact shared transforms, finite-character stack and infinite-character recovery await independent whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common-kernel necessity for the original simultaneous fractions, exact mixed-label shared transforms and index-two stack, and recovery under the actual infinite separating character. |
| argument | [Argument](#argument) | Whole original endpoint argument, actual scalar-Gram matrix inverse, ordered common transforms, two-sheet normalization, adjoint-side scope and character-rotation proof, with unresolved pairing retained. |
| dependency | [Accepted simultaneous three-boundary geometry](Yin_C_A0193_v2.md#decision-reviewed-three-boundaries) | Exactly the original finite-rank reduction, simultaneous bases and fractions, their nonunit differences, and the containment of the detected element and identity in the endpoint spaces. |

### Decision reviewed-common-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:44 |
| status | proved |
| reason | Independent whole-argument review verifies the simultaneous common-kernel necessity, exact shared fractional transforms and finite-character normalization, together with the separate original-witness recovery theorem under an actual infinite separating character. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire common-kernel strengthening, mixed-label transforms, index-two stack and relative bound, adjoint-side scope and infinite-character recovery. |
| argument | [Argument](#argument) | Whole actual endpoint and scalar-Gram argument, ordered shared transforms, subgroup matrix realization and dimensions, original adjoint data, and character-rotation proof with retained finite-character limits. |
| dependency | [Accepted simultaneous three-boundary geometry](Yin_C_A0193_v2.md#decision-reviewed-three-boundaries) | Exactly the original finite-rank reduction, simultaneous bases and fractions, their nonunit differences, and containment of the detected element and identity in the endpoint spaces. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0283_v1.md#common-kernels-and-isolated-characters) | Whole fixed statement and proof, all declared dependency interfaces, actual inverse orders, kernel modules, index-two normalization and distinct recovery and necessary-condition scopes. |

## Current assessment

[Selected decision](#decision-reviewed-common-kernels)
