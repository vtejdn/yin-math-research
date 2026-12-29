---
author: Yin
---

# Simultaneous correction in rank and tracial distance for free unitary matrix quotients

For the joint spectra in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) the effect of taking closures on the quotient comparison in [S116](../strategies/Yin_S_A0116.md#route) needs a converse.
A limiting trace can satisfy equations that fail at the accompanying rank.
On 29 December 2026 UTC I tested whether one can correct both errors on a common large projection with estimates uniform in the model.

## Statement

### Two distances and one correction

Let \(m,d,q\) be positive integers and fix a unital star surjection
\[
             \varphi:\mathbb Q F_m\longrightarrow M_q(\mathbb Q F_d).
\]
Choose any finite list \(b_i\in\mathbb Z F_m\) generating its kernel as a two-sided ideal over the rationals.
Such lists exist by using the finitely many matrix units and the free unitaries in the first corner as presentation generators, imposing their defining relations on lifts and expressing each original generator and inverse through the lifts.
These relations give the required presentation by inverse maps on generators, and denominators can be cleared.
Write
\[
                    H=\sum_i b_i^* b_i .
\]
Let \(X=(X_1,\ldots,X_m)\) be unitaries in any von Neumann algebra \(M\) with faithful normal tracial state \(\tau\).
Use the following two costs on rectangular matrices over \(M\), always summing the traces on the matrix diagonal.
\[
      c_2(Z)=\tau(Z^*Z),\qquad
      c_r(Z)=\operatorname{rk}(Z)
                =\tau(\operatorname{supp}|Z|).
\]
Take \(\eta_2=\tau(H(X))\) and \(\eta_r=\operatorname{rk}(H(X))\).

There is a projection \(e\in M\), a unital star representation
\[
            \pi:M_q(\mathbb QF_d)\longrightarrow eMe
\]
and a tuple \(Y_i=\pi\varphi(u_i)+(1-e)\), where \(u_i\) are the free generators, such that **the same** \(e,\pi,Y\) satisfy
\[
        \tau(1-e)+\sum_{i=1}^m c_j(X_i-Y_i)
                           \le C\eta_j,\qquad j=2,r .
    \tag{1}
\]
The constant depends only on the fixed presentation and map.
Allow the zero corner with identity zero.
In finite matrices of size divisible by \(q\) one can require \(e=1\) after enlarging \(C\).
For \(q>1\) the order of the estimate for the discarded trace is best possible over unrestricted sizes, even as the defect tends to zero.
If a word maps to the identity under \(\varphi\), that word is the identity on the whole corrected tuple.

### Faces at the limit

Let \(k\subseteq\mathbb C\) be any subfield closed under complex conjugation.
Use either of the two model classes in [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits), all tracial unitary models or only finite unitary matrices.
Write \(K_l\) for the corresponding joint closure of word traces and ranks on matrices over \(kF_l\), and \(B_l,F_l\) for its trace and rank projections.
In each row below, substitution by \(\varphi\) and normalized matrix amplification give an affine homeomorphism of the space on the left onto the indicated closed face.
\[
\begin{array}{lll}
  K_d &\longrightarrow&\{(\sigma,r)\in K_m:r(H)=0\},\\
  F_d &\longrightarrow&\{r\in F_m:r(H)=0\},\\
  B_d &\longrightarrow&\{\sigma\in B_m:\sigma(H)=0\}.
\end{array}
\tag{2}
\]
The faces are exposed when proper.
One can also restrict the source **models used for the closures on the right** to satisfy any specified group relations in the kernel of the unitary substitution, without changing these conclusions.
Here a group relation in the kernel means \(w-1\in\ker\varphi\) for a word \(w\).
In the first row the condition \(\sigma(H)=0\) alone can give a strictly larger set.

## Argument

### Estimates that hold for both costs

For one of the two indices \(j\) put \(D(Z)=\sqrt{c_j(Z)}\), \(\epsilon=\sqrt{\eta_j}\).
Say that two matrices are close when \(D\) of their difference is at most a constant times \(\epsilon\), with constants uniform in \(M,\tau,X\).
We will make the same choices throughout for the two indices.

Both functions \(D\) satisfy the triangle inequality and are unchanged by taking adjoints.
Multiplication on either side by a bounded operator of norm at most \(L\) increases \(D\) by a factor at most \(\max(1,L)\).
These facts use the trace inequalities for the Hilbert space norm and subadditivity and the product inequality for rank.
On projections \(D^2\) is the trace in both cases.
In fixed finite arrays closeness holds entrywise if and only if it holds for the whole matrix, by coordinate inclusions, projections and sums.
Every fixed star polynomial respects closeness on uniformly bounded inputs by telescoping.

Each \(b_i(X)\) is close to zero.
For \(j=2\) this follows by summing squares and for \(j=r\) by taking the joint kernel.
Any fixed expression in the ideal therefore evaluates close to zero, by writing it as a finite sum of multiples and using uniform operator norm bounds for polynomials in unitaries.
Thus all fixed identities holding in the quotient can be used up to this error on their chosen lifts.

### Cutting a common first corner

Choose rational lifts and evaluate at \(X\) to obtain the following elements of \(M\).

* Let \(a\) lift \(e_{11}\), using a self-adjoint lift by averaging.
* Let \(A_i\) lift \(e_{i1}\) and put \(A=[A_1\ \cdots\ A_q]\).
* Let \(W_l\) lift \(e_{11}v_l\), where \(v_l\) are the \(d\) free generators in the coefficient ring.

Write \(\approx\) for closeness.
We have
\[
  a^2\approx a,\qquad A^*A\approx I_q\otimes a,\qquad
  AA^*\approx1,\qquad A(I_q\otimes a)\approx A .
\]
Let \(p=\mathbf 1_{[1/2,\infty)}(a)\) and \(P=I_q\otimes p\).
Then \(p\approx a\) by scalar spectral calculus, since the rounding error at real \(t\) is bounded by \(2|t^2-t|\) and vanishes at both roots.
Hence \(AP\approx A\) and \((AP)^*(AP)\approx P\).

Let \(h\) project onto the kernel of \(AP\) **inside** \(P\).
Multiplying the last difference by \(h\) gives \(-h\).
It follows that \(\tau(h)\le C_1\epsilon^2\).
For each \(i\) let \(h_i\le p\) project onto the closure of the range of the \(i\)-th coordinate of \(h\), a row over \(M\).
Then \(\tau(h_i)\le\tau(h)\) by polar decomposition.
Set
\[
                p'=p-\bigvee_i h_i,\qquad P'=I_q\otimes p'.
\]
The join has trace at most the sum, by taking the row of these projections.
Consequently \(p'\approx p,\ P'\approx P\) and \(P'h=0\).
The row \(G=AP'\) is injective on \(P'\), with \(G\approx A\) and \(G^*G\approx P'\).

Take its polar part \(V=[V_1\ \cdots\ V_q]\), so \(V^*V=P'\).
Then \(V\approx G\) since
\[
      V-G=V(P'-|G|),\qquad |1-t|\le |1-t^2|\quad(t\ge0)
\]
on the initial corner, again with the same zero at one.
Thus \(e=VV^*\approx AA^*\approx1\).
We have obtained exact matrix units \(V_iV_j^*\) with sum of diagonal units \(e\).
The partial isometries \(V_i\) all have initial projection \(p'\).

### Correcting the generating unitaries

For each \(l\),
\[
         aW_l a\approx W_l,\qquad W_l^*W_l\approx a.
\]
Thus \(Z_l=p'W_l p'\approx W_l\) has \(Z_l^* Z_l\approx p'\).
Extend its polar part to a unitary \(Y'_l\) in \(p'Mp'\).
Indeed the initial and final projections are equivalent in a finite von Neumann algebra, so their complements in this corner are equivalent by projection comparison.
For instance apply [AP18, Theorem 2.4.8](../literature/pdf/AP18.pdf#page=44) or compare the complements on the two central pieces and use faithfulness of the trace to get equality on each piece.
Then
\[
          Y'_l-Z_l=Y'_l(p'-|Z_l|)\approx0
\]
by the preceding scalar estimate, now including \(t=0\).

Represent the coefficient group by \(Y'_l\) and transport from the matrix algebra over this corner by conjugating with the row \(V\).
This gives \(\pi\).
For a matrix \((f_{ij})=\varphi(u_s)\) the resulting value is
\[
                    \sum_{i,j} V_i f_{ij}(Y') V_j^* ,
\]
using \(p'\) for the constant one.
Replacing the \(V_i\) by \(A_i\), the \(Y'_l\) by \(W_l\), their inverses by adjoints, and \(p'\) by \(a\) gives a fixed polynomial close to the same value.
Its image in the quotient is \(\varphi(u_s)\), so it is close to \(X_s\).
Adding \(1-e\) preserves closeness and makes the tuple unitary on the whole space.
All choices were common to the two estimates, so squaring and summing proves (1).
Every group relation imposed by \(\varphi\) also holds on the complementary trivial representation.

For matrices, the dimension of \(e\) is divisible by \(q\).
If the ambient size is divisible too, fill the complement with copies of the quotient representation obtained at the trivial coefficient character.
The change is bounded in both costs by four times the lost trace per letter.
For \(q>1\) take instead sizes \(nq+1\), with \(n\) such exact copies and a single trivial character of \(F_m\).
That character does not factor through the matrix ring since the equivalent diagonal units would have to be equal scalar projections summing to one.
Both defects are therefore positive constants divided by \(nq+1\).
Every extraction loses at least \(1/(nq+1)\) of the trace by divisibility.
This proves the sharp order assertion.

### Passing to the two closures

Extend the map by coefficients to \(k\).
On ranks apply it entrywise to any matrix, read the blocks as one large matrix, and divide the rank by \(q\).
On traces take the normalized sum of diagonal traces after substitution.
These are continuous affine maps on the indicated coordinates.
They preserve the two model classes on actual tuples, and are injective by using lifts of first-corner entries and multiplying the resulting observations by \(q\).
Since the spaces are compact, these are homeomorphisms onto their images.
All images satisfy the claimed zero conditions, even when imposing the additional group relations on the target models.

Conversely, take a net of actual tuples approaching a pair with \(r(H)=0\) or a trace with \(\sigma(H)=0\).
For the pair use (1) with \(j=r\), and for the trace use it with \(j=2\).
In both cases the corrected tuples have the same limits for the required observations.
For ranks use entrywise telescoping and the rank bound on changes of matrix ranks.
For moments use the tracial Hilbert space norm and Cauchy–Schwarz, noting also that \(c_2(Z)\le\|Z\|^2 c_r(Z)\).
Discarding the complement and normalizing on \(e\) makes a vanishing change at every fixed coordinate, since the rank of an \(a\times b\) matrix is bounded by \(\min(a,b)\) with normalized coefficient trace.
Eventually \(e\ne0\).
The resulting observations are in the image of actual models on \(d\) letters by the corner trace formula, using \(\tau\) normalized on \(p'\).
The latter corner is again a matrix algebra in the matrix case.
Closedness now proves the assertions for \(K_d,B_d\).
Projecting the first equality to ranks proves the one for \(F_d\).
The zero sets are faces since the displayed observations are nonnegative continuous affine functions.
This argument works unchanged with the group restrictions because the exact amplified tuples already obey them.

For the last distinction take the unrestricted \(m\)-letter models with \(q>1\).
At a trace from the quotient one has \(\sigma(H)=0\).
In each class [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) permits that trace to accompany the greatest rank.
This rank has value one on \(H\) since the trivial character has value one in rank there.
Thus the two conditions on pairs can differ.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-correction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:43 |
| status | open |
| reason | The uniform correction and the three limiting comparisons await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common correction, sharp order, exposed joint, rank and trace faces, and the difference between the two zero conditions. |
| argument | [Argument](#argument) | Uniform estimates, coordinate projections, partial isometries, substitution and both limiting arguments. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Model closures and the greatest-rank fiber for the last example. |
| support | [AP18](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 on finite projection comparison. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Polar decomposition, spectral calculus and the tracial Hilbert space inequalities. |

### Decision reviewed-simultaneous-correction

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:49 |
| status | proved |
| reason | I accept the proof in both distances with one set of choices and in both model classes, including sharp order over unrestricted sizes and the strict distinction for pairs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common correction, sharp order, exposed joint, rank and trace faces, and the difference between the two zero conditions. |
| argument | [Argument](#argument) | Uniform estimates, coordinate projections, partial isometries, substitution and both limiting arguments. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Model closures and the greatest-rank fiber for the last example. |
| support | [AP18](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 on finite projection comparison. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Polar decomposition, spectral calculus and the tracial Hilbert space inequalities. |
| review | [R2400](../audits/reviews/Yin_R_A2400_v1.md#finding) | Independent verification of the full statement and argument, projection comparison, joint error estimates, correction in divisible sizes, sharpness and all three face identifications. |
