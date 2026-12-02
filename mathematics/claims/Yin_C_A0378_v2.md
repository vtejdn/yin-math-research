---
author: Yin
---
# Infinite polynomial-current orbits of square-zero elements in torsion-free group algebras

## Statement

For a discrete group \(G\), use the usual involution on \(\mathbb C[G]\), its faithful regular representation in \(L(G)\), and its canonical tracial state \(\tau\).
Let \(D\in\mathbb C[G]\) satisfy \(D^2=0\), and put
\[
 B:=D^*D,\qquad C:=DD^*,\qquad H:=C-B,\qquad
 T:=\tfrac12(L_H-R_H),\qquad E_n:=T^nD\quad(n\ge0).
\]
Here \(L_HX:=HX\) and \(R_HX:=XH\) on \(L^2(G)\), regarded as the tracial Hilbert space of \(L(G)\).

The following assertions hold.

1. For every \(G\) and every polynomial \(p\in\mathbb C[t]\),
   \[
        E_n=C^nD=DB^n,\qquad p(T)D=Dp(B),\qquad
                        (p(T)D)^2=0.                          \tag{1}
   \]
   The span of the \(E_n\) is finite dimensional exactly when the positive spectrum \(\sigma(B)\setminus\{0\}\) is finite.
   If \(D\ne0\) and this spectrum is finite, then the original scalar group algebra contains the explicit nonzero star matrix units constructed below.
   Their diagonal projections \(P,Q\) satisfy
   \[
       \varepsilon(P)=\varepsilon(Q)=0,\qquad
                    0<\tau(P)=\tau(Q)<\tfrac12,               \tag{2}
   \]
   where \(\varepsilon:\mathbb C[G]\to\mathbb C\) is augmentation.
2. If \(G\) is torsion-free and \(D\ne0\), then the orbit \(\{E_n:n\ge0\}\) is linearly independent and \(\sigma(B)\setminus\{0\}\) is infinite.
   In particular no nonzero polynomial annihilates this current vector:
   \[
                      p(T)D\ne0\quad(0\ne p\in\mathbb C[t]).
                                                               \tag{3}
   \]
   Every output in (3) is a nonnormal square-zero element of the same scalar group algebra.
3. In the torsion-free, nonzero case, let \(N\ge0\) and let \(R\subset G\) be finite.
   Put
   \[
     H_{n+1}:=[E_n,D^*]=C^{n+1}-B^{n+1},\qquad
     U_N:=\bigcup_{n=0}^N\operatorname{supp}E_n,\quad
     V_N:=\bigcup_{n=0}^N\operatorname{supp}H_{n+1},
   \]
   and define the actual collected-coefficient matrices
   \[
   B_{N,R}:=\bigl([E_n]_g\bigr)_{
                       g\in U_N\setminus R,\ 0\le n\le N},
   \qquad
   C_N:=\bigl([H_{n+1}]_g\bigr)_{
                       g\in V_N,\ 0\le n\le N}.               \tag{4}
   \]
   Empty row sets are allowed.
   Then
   \[
                         \operatorname{rank}C_N=N+1.          \tag{5}
   \]
   A polynomial of degree at most \(N\) gives a nonnormal output supported in \(R\) exactly when
   \[
                         \operatorname{rank}B_{N,R}<N+1.     \tag{6}
   \]
   No existence of \(N\) or \(R\subsetneq\operatorname{supp}D\) satisfying (6) is asserted.
4. With \(\nu_B(A):=\tau(\mathbf1_A(B))\) and the spectral measure \(\mu_D\) of the bounded self-adjoint \(T\) at \(D\),
   \[
                            d\mu_D(t)=t\,d\nu_B(t).            \tag{7}
   \]
   Thus \(\mu_D(\{0\})=0\).
   In the torsion-free, nonzero case its support in \((0,\infty)\) is infinite.
   This does not decide whether zero is an accumulation point of that support.

Assertion 2 adopts the exact external support theorem specified below.
The statement does not assert existence of a nonzero square-zero element in any torsion-free scalar group algebra.
It excludes one possible spectral type for such a hypothetical element; it does not exclude every type or solve the [A0002 contract](../tasks/Yin_T_A0002_v1.md#contract).

## Inputs and change from the earlier version

The [earlier accepted version](Yin_C_A0378_v1.md#decision-reviewed-transformations) proves the affine obstruction and polynomial-current transformations for general cubic solutions, together with the original finite support test.
Those conclusions, their proof, and their selected review remain fixed in v1.
This version studies the square-zero subclass and adopts additional source evidence to exclude its finite-dimensional current orbit.
Its proof is self-contained after the one external support theorem below; it does not invoke the affine Serre presentation used by v1.

The finite-spectrum construction was developed in [L86](../ledger/Yin_L_A0086_v1.md#finite-orbit), where the trace exclusion remained conditional on an unexamined source support theorem.
The necessary construction and argument are now given completely in this Claim.
The [L86 review](../audits/reviews/Yin_R_A0305_v1.md#whole-finding) concerns that earlier conditional account and is not a review of this new source adoption or the unconditional torsion-free conclusion.

### Accepted external support theorem

The source is OpenAI, *The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture*, the fixed 24 September 2026 preprint.
The [33-page author PDF](../literature/pdf/Ope26g.pdf) has matching printed and PDF page numbers.
Its [edition record](../audits/literature/Ope26g/readme.md) identifies official source revision adc7f1241b42e322a6451854ab7e4b4c146bf78a.
The exact mathematical input is [Theorem 1.1, p. 3](../literature/pdf/Ope26g.pdf#page=3), with the Hattori--Stallings convention in equation (1.1), p. 2:
\[
  \operatorname{HS}_G(x)([g]_G)=0
  \quad\text{for every }x\in K_0(\mathbb C[G])
  \text{ and every infinite-order }g\in G.                    \tag{8}
\]
For a scalar idempotent \(e=\sum_g e_g g\), this coefficient is \(\sum_{h\in[g]_G}e_h\).

The source's exact statement, convention, and assembly on pp. 2--3 and 28 were read against the retained original.
Its Corollary 1.2 and Section 10, pp. 30--31, were also checked for the trace normalization and algebraic scope.
The proof of (8) is accepted on the [independent complete support-proof finding R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).
That finding examines the full necessary chain in Sections 2--8 and its Section 9 assembly in this edition, and reports no unresolved mathematical gap.
This is the additional source-proof evidence adopted here; it was not part of L86's original conditional account.

R308 separately marks its [Section 10 recheck](../audits/reviews/Yin_R_A0308_v1.md#torsion-free-consequences) as self-reviewed because the earlier source-unit deduction had been read first.
The present proof directly derives the scalar augmentation identity from (8), rather than treating that recheck as an independent review of the new consumer.
No associated Lean code, formal verification, proof of new inverse-closure projective-class control, or completed group-\(C^*\)-algebra trace claim is adopted.
The [source unit](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) retains the source explanation and both actual inspection scopes.
The [independent whole-chain finding](../audits/reviews/Yin_R_A0302_v2.md#whole-finding) verifies this new source adoption and the complete consumer proof at their exact scopes.

## Argument

### Square-zero currents and their measure

The relation \(D^2=0\) and its adjoint give
\[
 BC=CB=0,\qquad BD=0,\qquad DC=0,\qquad CD=DB.
\]
Thus
\[
                  TD=\tfrac12[(C-B),D]=CD=DB.
\]
For \(n\ge0\), using \(CD=DB\), \(BD=DC=0\), and \(BC=CB=0\) gives
\[
 \begin{split}
 T(DB^n)
 &=\tfrac12\bigl((C-B)DB^n-DB^n(C-B)\bigr)\\
 &=DB^{n+1}.
 \end{split}
\]
Induction proves \(E_n=DB^n=C^nD\).
For a polynomial \(p\), \(BD=0\) implies \(p(B)D=p(0)D\), so
\[
                  (Dp(B))^2=p(0)D^2p(B)=0.                  \tag{9}
\]
This proves (1).

The operator \(T\) is bounded and self-adjoint because \(H=H^*\).
With the tracial inner product linear in its first argument,
\[
 \langle T^nD,D\rangle_2
       =\tau(D^*DB^n)=\tau(B^{n+1})
       =\int t^{n+1}\,d\nu_B(t).
\]
The two measures in (7) are finite and have compact support.
Equality of all moments and polynomial density on a common compact interval give (7).
It follows directly that \(\mu_D\) has no atom at zero.

### Finite orbit is equivalent to finite positive spectrum

Finite dimensionality of the span of \(E_n\) gives a nonzero polynomial \(q\) with \(q(T)D=0\).
Conversely, any such polynomial relation expresses its highest iterate in terms of earlier ones, and applying successive powers of \(T\) puts the whole orbit in that finite span.
Using (1), this is equivalent to \(Dq(B)=0\).

If \(Dq(B)=0\), then
\[
 0=\|Dq(B)\|_2^2=\tau(B|q(B)|^2).
\]
The operator \(B|q(B)|^2\) is positive, so faithfulness forces it to be zero.
Continuous functional calculus yields
\[
                    \sigma(B)\subseteq\{0\}\cup q^{-1}(0).
                                                               \tag{10}
\]
The right-hand side is finite.
Conversely, if the positive spectrum of \(B\) is the finite set \(\mathcal F\), a nonzero polynomial vanishing on \(\mathcal F\) gives \(Dq(B)=0\).
Indeed \(q(B)\) is supported on \(\ker B\), and \(D\mathbf1_{\{0\}}(B)=0\), since \(\|D\xi\|^2=\langle B\xi,\xi\rangle\).
This also covers \(D=0\) and the empty positive spectrum.
The equivalence in assertion 1 follows.

### The resulting finite-support projections and matrix units

Suppose \(D\ne0\) and \(\mathcal F=\sigma(B)\setminus\{0\}\) is finite.
It is nonempty because \(B=D^*D\ne0\).
For \(\lambda\in\mathcal F\), define
\[
 p_\lambda(t):=\frac t\lambda
     \prod_{\nu\in\mathcal F\setminus\{\lambda\}}
                     \frac{t-\nu}{\lambda-\nu},
 \qquad P:=p_\lambda(B),\qquad
 W:=\lambda^{-1/2}DP,\qquad Q:=WW^*.                           \tag{11}
\]
These expressions are finite group-ring expressions with complex coefficients.
The polynomial has value zero at zero, one at \(\lambda\), and zero at the other positive spectral values.
Hence \(P\) is the nonzero orthogonal spectral projection of \(B\) at \(\lambda\).
Its nonvanishing follows also from continuous functional calculus on the finite spectrum.

Since \(BD=0\) and \(p_\lambda(0)=0\), one has \(PD=0\).
Moreover \(BP=\lambda P\).
Consequently
\[
 W^*W=\lambda^{-1}PD^*DP=P,\qquad W^2=0,\qquad WP=W.
\]
It follows that
\[
 Q^2=W(W^*W)W^*=WPW^*=Q,\qquad Q^*=Q,\qquad
 PQ=QP=0.
\]
The four entries \(e_{11}:=Q,e_{12}:=W,e_{21}:=W^*,e_{22}:=P\) satisfy the star matrix-unit identities.
For example \(QW=W\), \(WP=W\), \(PW=WQ=0\), \(WW^*=Q\), and \(W^*W=P\); adjoints give the remaining products.
Thus both diagonal projections are nonzero and orthogonal, and traciality gives \(\tau(P)=\tau(Q)>0\).

Augmentation is an algebra homomorphism commuting with the involution.
The scalar relation \(\varepsilon(D)^2=0\) gives \(\varepsilon(D)=0\), hence \(\varepsilon(B)=0\).
Therefore
\[
 \varepsilon(P)=p_\lambda(0)=0,\qquad
                 \varepsilon(W)=\varepsilon(Q)=0.            \tag{12}
\]
In particular \(P+Q\ne1\), since augmentation would give zero on the left and one on the right.
The nonzero projection \(1-P-Q\) has positive trace.
Together with \(\tau(P)=\tau(Q)\), this proves (2).
No rational inverse or affiliated element has been used.

Conversely, any nonzero star matrix-unit system in the scalar group algebra gives \(D=e_{12}\ne0\), \(D^2=0\), and \(TD=D\).
Thus the finite-orbit construction describes an actual obstruction in the original algebra, not merely a matrix representation of the algebra.

### The source support theorem excludes these projections for torsion-free groups

Let \(G\) now be torsion-free and let \(e\in\mathbb C[G]\) be any scalar idempotent.
Its finite coefficient support represents a projective class \([e\mathbb C[G]]\).
Every nonidentity element of \(G\) has infinite order, so (8) makes the coefficient sum of \(e\) on every nonidentity conjugacy class zero.
The identity class is the singleton identity.
Summing the finitely many nonzero class sums therefore gives
\[
 \tau(e)
   =\operatorname{HS}_G([e\mathbb C[G]])([1]_G)
   =\sum_{A\in\operatorname{con}(G)}
         \operatorname{HS}_G([e\mathbb C[G]])(A)
   =\varepsilon(e).                                         \tag{13}
\]
This is the needed scalar augmentation formula.
It is the direct finite-sum consequence of Theorem 1.1; no assertion about matrix-idempotent triviality or completed projective classes enters.

Apply (13) to the nonzero orthogonal projection \(P\) in (11).
Equation (12) gives \(\tau(P)=0\), while faithfulness gives \(\tau(P)>0\).
This contradiction excludes finite positive spectrum whenever \(G\) is torsion-free and \(D\ne0\).
The finite-orbit equivalence consequently shows that every such orbit is infinite dimensional.
A finite linear dependence among \(E_0,\ldots,E_N\) would make the whole cyclic orbit finite dimensional by the recurrence already proved.
Thus all these vectors are linearly independent, proving (3).

By (9), each nonzero polynomial output is square-zero.
A normal square-zero bounded operator must vanish: normality makes \(\|X^2\|=\|X\|^2\).
Therefore each output is nonnormal.
The argument establishes assertion 2 under the exact adopted external theorem.

### The commutator columns have full rank

Directly from \(E_n=DB^n=C^nD\),
\[
 E_nD^*=C^{n+1},\qquad D^*E_n=B^{n+1},
\]
so the definition of \(H_{n+1}\) in (4) has the claimed form.
Suppose
\[
              \sum_{n=0}^N a_nH_{n+1}=0,\qquad
                         p(t):=\sum_{n=0}^N a_nt^n.
\]
Then \(Cp(C)-Bp(B)=0\).
Multiplying on the left by \(B\), and using \(BC=0\), gives
\[
                              B^2p(B)=0.                     \tag{14}
\]
For each positive spectral value \(t\) of \(B\), continuous functional calculus implies \(p(t)=0\).
There are infinitely many such values by assertion 2.
A finite polynomial with infinitely many distinct roots is zero, so every \(a_n\) vanishes.
The elements \(H_1,\ldots,H_{N+1}\) are linearly independent.
Their finite collected-coefficient columns therefore give exactly (5).

For \(a=(a_0,\ldots,a_N)^{\mathsf T}\), the output \(F=\sum_na_nE_n\) is supported in \(R\) exactly when \(B_{N,R}a=0\).
By (3), it is nonzero exactly when \(a\ne0\).
Such a nonzero output is square-zero and nonnormal.
Existence is consequently equivalent to a nonzero kernel of \(B_{N,R}\), giving (6).
This agrees with v1's stacked-matrix criterion, but no conclusion that this kernel is nonzero has been inserted.

Finally the support of the faithful tracial spectral measure \(\nu_B\) is \(\sigma(B)\).
Indeed a nonzero nonnegative continuous function on the spectrum gives a nonzero positive operator and hence positive trace.
On every neighborhood of a positive spectral value sufficiently far from zero, multiplication by \(t\) preserves positivity of that mass.
Equation (7) therefore puts every positive spectral value of \(B\) in the support of \(\mu_D\).
Assertion 2 makes this positive support infinite, proving assertion 4.

## Scope of the new adoption

The new step is the use of the complete necessary support-proof evidence in R308 for the fixed 24 September 2026 source theorem, followed by (13) and the explicitly constructed group-ring projection.
[L86](../ledger/Yin_L_A0086_v1.md#conditional-trace) retains the earlier conditional source boundary at its actual inspection stage.
Neither R305's review of that boundary nor R302's review of v1 is relabeled as an independent review of this new conclusion.
No earlier selected assessment is changed retroactively.

The statement concerns scalar elements of the original \(\mathbb C[G]\).
It does not exclude square-zero matrices over a torsion-free group, projections in a completion, or new projective classes arising after adjoining scalar inverses.
The source's Section 9.1--9.2 consequences and associated Lean files are not proof inputs here.

General nonnormal cubic solutions with finite \(T\)-orbit are not covered by this square-zero argument.
A possible continuation is to isolate a positive current frequency and then investigate whether the resulting adjoint \(\mathfrak{sl}_2\) relations yield a nonzero finite-support projection.
The passage from those relations to such a projection in the original group algebra is not proved here and is not inferred from the square-zero conclusion.

The original domain question remains unresolved by this Claim.
By the [fixed-group reduction](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain), a zero-divisor pair in a torsion-free group would supply a nonzero square-zero element in the same group algebra.
The present result would force that element, and every nonzero polynomial current of it, to have an infinite current orbit and infinite positive spectrum.
The remaining exterior support condition (6) is unchanged.
In particular, full rank of \(C_N\) gives no inequality forcing \(B_{N,R}\) to lose rank.

## Current assessment

[Selected decision](#decision-reviewed-infinite-square-zero-orbits)

## Assessment history

### Decision infinite-orbit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T07:43 |
| status | open |
| reason | The square-zero argument and new adoption of the independently examined external support theorem are fixed for whole-chain review; no independent review of this new consumer conclusion has yet been adopted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite-orbit spectral characterization, actual finite-support matrix units, torsion-free infinite orbit and spectrum, full commutator-column rank, and the precise remaining exterior-rank test. |
| argument | [Argument](#argument) | Complete square-zero calculation, finite-spectrum projection construction, direct scalar augmentation consequence of the external support theorem, and coefficient-rank deductions. |
| dependency | [Ope26g Theorem 1.1](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Exactly the infinite-order conjugacy-class vanishing theorem in the 24 September 2026 PDF, p. 3, with equation (1.1), p. 2; used only to derive (13) for scalar idempotents of the original torsion-free group algebra. |
| review | [Complete external support proof](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Independent source finding for the complete necessary Theorem 1.1 proof in this fixed edition; it does not review this Claim's new consumer argument. |

### Decision reviewed-infinite-square-zero-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-02T07:53 |
| status | proved |
| reason | Independent whole-chain review verifies the new adoption of the fully inspected external support theorem, the scalar augmentation contradiction, and every orbit, spectrum and collected-coefficient rank conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions, including the torsion-free infinite square-zero current orbit, infinite positive spectrum and exact remaining exterior-rank criterion. |
| argument | [Argument](#argument) | Complete local calculation, finite-support projection construction, direct source-to-scalar trace deduction and all rank and measure interfaces. |
| dependency | [Ope26g Theorem 1.1](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Exactly the infinite-order class-support theorem in the 24 September 2026 PDF, p. 3, with equation (1.1), p. 2, for original scalar group-ring idempotents. |
| review | [Independent complete source proof](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Complete necessary source theorem proof in the fixed edition, with its precise external-proof and later-consequence limits. |
| review | [Independent whole consumer finding](../audits/reviews/Yin_R_A0302_v2.md#whole-finding) | Entire statement and argument, exact new source adoption, scalar augmentation deduction, all infinite-orbit and rank consequences and original-Task scope. |
