---
author: Yin
---

# Two fixed translations detect every time step of two compressed walks

One column of a contraction is observed twice.
We include it in one walk and remove it from the other.
After a rational change of coordinates, two predetermined translations see a definite fraction of the full return signal at **every** time, including time zero.
Both coefficient signs are fixed.
The resulting Laplacian uses the same finite set of directions at all times.

I derived this project deduction for Yin on 29 December 2026 UTC for [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract) along [S110](../strategies/Yin_S_A0110.md#route) and [S111](../strategies/Yin_S_A0111.md#route).
It combines the free change of basis of [C1693](Yin_C_A1693_v1.md#statement) with the group labels of the individual Fourier coefficients.
The argument passes from a regularized Schur complement and its inverse to finite powers by extracting coefficients of two series with nonnegative terms.

### Correction of the individual signs

The [first version](Yin_C_A2254_v1.md#statement) assigned the opposite signs to both individual coefficients in (3).
I corrected (3), (11), (12) and (14) on 29 December 2026 UTC after the independent check of the covariance conversion in (7).
For \(T=[1]\) and \(m=4\), (2) gives \(x=d_0(\sum_k w_k)u_0^{-1}/4\), hence \(a_{g_v}=1/16\), contradicting the earlier \(-1/16\).
The product in (4), the Laplacian in (5) and the underlying columns are unchanged.

## Statement

### Group coefficients and the two walks

**Definition.**
For a discrete group \(\Gamma\) and an integer \(h\ge1\) use the inclusions
\[
 M_h(\mathbb Z\Gamma)\subset M_h(\mathbb Q\Gamma)
 \subset \mathcal A=M_h(\mathbb C\Gamma)
 \subset M_h(C_r^*(\Gamma))\subset M_h(\mathcal N(\Gamma)).
\]
We use left convolution, involution, the group trace \(\tau\) at the identity and the normalized matrix trace \(\operatorname{tr}_h\).
Retain the group grading, namely the subspaces \(M_h(\mathbb C)g\) with their labels and group law, with coefficient maps \(U\mapsto U_g\).
They extend to the last algebra by the trace pairing with the matrix units times \(g\).
The associated coefficient pairing at \(g\) is \(\operatorname{tr}_h(U_g^* V_g)\), with \(\|U_g\|_{2,h}^2=\operatorname{tr}_h(U_g^*U_g)\).
We transport labels by group isomorphisms and allow a common constant unitary change of internal coordinates preserving the indicated subrings.
The pairing is invariant under that change.

One can retain on \(\mathcal A\) the [compatible space](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) with unit scale and the Hermitian-square row and column comparisons.
These compare \(AA^*\) with \(BB^*\), respectively \(A^*A\) with \(B^*B\), by requiring the latter minus the former to be a sum of squares \(C^*C\).
The grading is extra data.

For a finite column \(x\) and \(j\ge0\) other columns \(Y\) over \(\mathcal A\), assume \(Z=[Y\ x]\) is a contraction.
Write \(e\) for the last coordinate column, with unit entries understood in the coefficient algebra.
For \(l=0,1,\ldots\) form
\[
 \begin{split}
 Q&=I-Z^*Z,\qquad D=I-YY^*,\\
 R_l&=e^*Q^l e,\qquad B_l=x^*D^l x,\qquad a=B_0,\\
 w_l(g)&=\|a_g\|_{2,h}^2
       \left|\operatorname{tr}_h\big((B_l)_g^*(R_{l+1})_g\big)\right|,\\
 L_l&=\sum_{g\ne1}w_l(g)(2-g-g^{-1})\ \in\mathbb R\Gamma .
 \end{split}                                                        \tag{1}
\]
The walks here are powers of positive contractions and can have signed or complex coefficients.
The Laplacian in (1) is positive in every unitary representation, has augmentation zero and uses only directions in the support of \(a\).
Indeed the weights are symmetric and \(2-g-g^{-1}=(1-g)^*(1-g)\).
The weights are rational for rational inputs.

### A rational choice of columns

Take any discrete group \(G\), any finite contraction \(T\) over \(\mathbb CG\) on \(n\ge1\) inputs and any power \(m=2^d\ge4n\).
Pad \(T\) on the right by zeros to get \(T_0\) with \(m\) columns.
Use \(h=1\) and \(\Gamma=G*\mathbb F(\alpha,\beta)\).
The following choice of \(W\in M_m(\mathbb Q\mathbb F(\alpha,\beta))\) is unitary and independent of \(T,G\).

Index the coordinates by \(k\in\mathbb F_2^d\), in binary order starting at \(0\), and use the Walsh matrix \(J_{ik}=m^{-1/2}(-1)^{i\cdot k}\).
Use disjoint lists of free letters \(d_i,w_i,u_i\) and put
\[
 W=\operatorname{diag}(d_i)\,J\,\operatorname{diag}(w_i)\,J\,
                  \operatorname{diag}(u_i)^*,\qquad X=T_0W.
                                                               \tag{2}
\]
For \(v\) one of the first two coordinate vectors put \(g_v=u_0 w_0^{-1}w_v u_0^{-1}\).
Realize the letters so that these two words, in order, are exactly
\[
                         \beta,\quad\alpha\beta\alpha^{-1}.
\]
Indeed replacing the two \(w_v\)'s by the indicated \(g_v\)'s is an invertible free change of generators.
Send the resulting list starting with those two to \(\alpha^k\beta\alpha^{-k}\), \(k=0,1,\ldots,3m-1\).
These freely generate by reduction between successive distinct indices after grouping consecutive powers of the same generator.
The same realization works over \(G\).
Right cosets preserve the regular calculus of the subgroup.

Use \(x=X_0\), the column indexed by \(0\), and any \(j\) of the other columns for \(Y\), in any order, \(0\le j<m\).
Put
\[
 \mu=m^{-1}\sum_i\tau((T_0^*T_0)_{ii}),\qquad
 p_l=\tau R_l,\qquad b_l=\tau B_l .
\]
Then \(\tau a=\mu\), \(p_0=1\), and at **each** of the two words \(g=g_v\),
\[
 \boxed{\quad
     a_g=\mu/m,\qquad
     -(R_{l+1})_g\ge\mu p_l/m,\qquad (B_l)_g\ge b_l/m .
       \quad}                                                     \tag{3}
\]
In particular these coefficients are real even for complex inputs.
For all \(f,k\in\Gamma\) we have
\[
 \frac{\mu}{m^2}|(R_{l+1})_f(B_l)_k|
 \le\frac{\mu}{m^2}p_l b_l
 \le -(R_{l+1})_g(B_l)_g\le p_l b_l .
                                                               \tag{4}
\]
The reduced operator order and the sum of absolute coefficients satisfy
\[
 \boxed{\quad
 (4-2\sqrt3)\frac{\mu^3}{m^4}\,p_l b_l I
     \ \le\ L_l\ \le\ \|L_l\|_{\ell^1(\Gamma)} I
     \ \le\ 4p_l b_l I .
 \quad}                                                         \tag{5}
\]
All statements include the zero input.

### What is lost without the grading

There are two pairs of columns as in (1), with \(h=2\), \(j=0\) and \(\Gamma\) free on two generators, related by an inner \(*\)-automorphism of the ungraded base.
It preserves the integral and rational subrings, the trace and both comparisons at every matrix size, and extends to the reduced and von Neumann algebras.
All tracial word data of the column and all word traces reduced modulo integers after the same clearing of denominators agree.
Nevertheless \(L_0\) has a regular spectral gap at zero for just one of the pairs.
Here and below a gap for a positive operator means a strictly positive lower bound on the whole Hilbert space.
Thus even an abstract integral order equipped with the ordinary trace congruences, or an ambient tracial factor without the grading, does not determine this part of (1).
The assertion concerns the given base including its internal \(h\) by \(h\) matrices, with no distinguished internal matrix units.
It makes no assertion about forgetting labels while retaining all group translations as named tests.

## Argument

### Freeness and equal coefficients

Set \(A=X^*X\) and use the normalized full trace \(\varphi=\operatorname{tr}_m\otimes\tau\).
By [C1693 (1)](Yin_C_A1693_v1.md#statement) the algebra \(W^*M_m(\mathcal N(G))W\) is free from the constant matrix algebra.
Indeed (2) is the [dyadic construction there](Yin_C_A1693_v1.md#dyadic-sizes-and-short-words) with each product of two middle letters written as one free letter.
Those products form a free family, and all substitutions here preserve their joint trace with the original group.
In particular \(\tau(A_{ii})=\mu\) by testing against coordinate projections.
The two Walsh factors give rational coefficients.

Fix one of the bit flips \(v\) used in (2).
Let \(P_0\) project onto the indices where that bit is one, and put \(P=W^*P_0W\).
We have \(AP=PA=0\) because the nonzero columns are confined to the first quarter, and \(\varphi(P)=1/2\).
Conjugating \(P_0\) by \(J\) gives half the identity minus half the permutation adding \(v\).
Consequently
\[
 P_{00}=\frac12-\frac1{2m}\sum_k u_0 w_k^{-1}w_{k+v}u_0^{-1}.       \tag{6}
\]
All \(m\) terms are distinct and inversion permutes them.

For \(q\in\mathbb F_2^d\), permute \(w_k\) to \(w_{k+q}\) and multiply \(d_i\) by the sign \((-1)^{i\cdot q}\).
These substitutions act on the subgroup generated by the three lists and \(G\) by a group automorphism followed by a character, fixing \(G\).
They preserve the trace.
Since the permutation becomes the same diagonal of signs on conjugating by \(J\), the net effect on \(W\) is right multiplication by that diagonal.
It leaves \(a,R_l,B_l\) unchanged, as the sign at \(0\) is positive and the signs on the other columns cancel.
Thus their coefficients at all the terms of (6) agree and are real by selfadjointness.
The same is true of their real generating series inside the disk of convergence on the real axis.
For each such element \(U\),
\[
             \tau(P_{00}U)-\tfrac12\tau U=-\tfrac12 U_{g_v}.        \tag{7}
\]

### Two trace identities

Let \(E\) be a constant coordinate projection of positive trace \(c\), \(F=I-E\).
For \(t>0\) put
\[
 M=t(EAE+tE)^{-1},\qquad \beta_E=\varphi(M)/c,\qquad
 u=c(1-\beta_E),\qquad T'=A-AMA/t .
\]
An inverse in a corner is extended by zero.
Then \(0\le u<c\) and \(\varphi(AM)=tu\).
We claim
\[
       (1-u)\varphi(PM)=\tfrac12(c-u),\qquad
       (c-u)\varphi(T')=t u(1-u).                                \tag{8}
\]

Use the word rule of [Voiculescu, Section 5.3](../audits/literature/Voi99/Yin_U003.md#liberation-derivation-and-gradient).
On expressions in the two free algebras use the outer product rule with \(\delta U=U\otimes1-1\otimes U\) on the first algebra containing \(A,P\) and \(\delta=0\) on constants.
Then \((\varphi\otimes\varphi)\delta\) is zero.
Indeed expand into scalars and centered alternating words.
Every derivative term on such a word has a nonempty centered alternating factor on at least one side.
The rule respects products within each algebra, which suffices for this formal calculation.
For the corner inverse the rule gives
\[
           \delta M=-t^{-1}(MA\otimes M-M\otimes AM).
\]
To justify the trace calculation expand \(M=(1-z)\sum_{l\ge0}z^l(E-EAE)^l\) with \(z=(1+t)^{-1}\), using \(E\) as zeroth power.
Differentiated terms have sums of products of factor norms bounded by \(2l\|A\|\) before the scalar coefficient.
Thus the product rule for the inverse follows by summing or by differentiating the inverse identity.
For \(U=P,A\) we obtain
\[
 0=\varphi(U)\varphi(M)-\varphi(UM)
       -t^{-1}\big(\varphi(UMA)\varphi(M)-\varphi(UM)\varphi(AM)\big).
\]
Using \(AP=0\) for the first choice and collecting \(\varphi(T')\) for the second proves (8).

For \(c<1\) write \(\varphi_F=\varphi/(1-c)\) on the complementary corner.
Since \(ET'E=t(E-M)\), (8) gives
\[
 \varphi_F(FT'F)=y:=\frac{t u}{c-u},\qquad
 \varphi_F(FPF\,FT'F)=\frac{t u}{2(1-u)}.                         \tag{9}
\]
For the latter identity use \(PT'=T'P=0\) to replace \(\varphi(PFT'F)\) by \(\varphi(PET'E)=t(c/2-\varphi(PM))\).

### From a block trace to the marked column

In either nonempty block \(H=E,F\), with \(k=m\varphi(H)\) coordinates, take \(U,V\) in the compression by \(H\) of the algebra generated by \(A,P,E\), allowing the norm limits above.
The corresponding normalized block trace is \(\varphi_H\).
For a coordinate \(i\) of the block we have
\[
 \tau(U_{ii})=\varphi_H(U),\qquad
 \tau(U_{ii}V_{ii})-\varphi_H(U)\varphi_H(V)
    =\frac{\varphi_H(UV)-\varphi_H(U)\varphi_H(V)}{k}.              \tag{10}
\]
Indeed that corner algebra is free from the constant matrices of the block.
Its centered polynomials are spanned by words \(H a_1 d_1 a_2\cdots d_{s-1}a_s H\) with \(s\ge1\), where the \(a_i\) are centered elements of the first free algebra and the \(d_i\) are centered elements of the span of \(I,E\).
This follows by alternating centered expansion, as the end constants act by scalars on \(H\) and each displayed word has trace zero.
A centered block constant is also centered in the full algebra.
An alternating product with centered block constants between these words thus has trace zero by freeness, using the trace to combine any outside \(H\)'s.
Equivalently one can first check cyclically alternating products and reduce adjacent factors from the same algebra by centering.
For centered \(U,V\) expand the two occurrences of the projection onto \(i\) about \(H/k\) in the trace of their alternating product with \(U,V\).
Only the scalar terms survive, giving (10) after multiplying by \(k\).
The one-factor identity and general case follow by centering.

Take first \(E\) on the \(j+1\) columns of \(Z\), including index \(0\).
Use \(U=EPE,V=M\) in (10), and write \(R=M_{00}\).
Before applying (7) the block covariance is \(\beta_E u/(2(1-u))\).
Since (7) multiplies the individual coefficient by \(-1/2\), equations (7), (8) and (10) give
\[
                R_{g_v}=-\frac{\beta_E(1-\beta_E)}{m(1-u)} .         \tag{11}
\]
Next take \(E\) on the \(j\) columns of \(Y\) and let \(B=T'_{00}\) in the complementary block.
For \(j>0\), (7), (9) and (10) give
\[
             \tau B=y,\qquad B_{g_v}=\frac{y}{m(1-u)} .            \tag{12}
\]
Indeed the block covariance is \(-y(1-c)/(2(1-u))\).
For \(j=0\) take \(B=a,\ y=\mu,\ u=0\).
Then (12) follows directly from (7) and (10) on the full block with \(P,A\), using \(PA=0\).
In fact the diagonal covariance for \(P,A\) is \(-\mu/(2m)\), so (7) gives \(a_{g_v}=\mu/m\) for every \(j\).

### Positivity at each step

With \(z=(1+t)^{-1}\) and the two choices of block just made we have
\[
 R=(1-z)\sum_{l\ge0}R_l z^l,\qquad
 B=a-x^*Y(Y^*Y+tI)^{-1}Y^*x
   =t x^*(YY^*+tI)^{-1}x=(1-z)\sum_{l\ge0} B_l z^l .              \tag{13}
\]
The two middle expressions agree by multiplying the rectangular factors through the inverses.
In Schur form \(t+B\) is the last pivot of \(Z^*Z+tI\) and \(R=t(t+B)^{-1}\).
All equalities include an empty \(Y\).

For each of these blocks of size \(k>0\) put \(d_k(z)=1-\beta_E\), and set \(d_0=0\).
The coefficient of \(z^{l+1}\) in \(d_k\) is \(\varphi_E(EAE(E-EAE)^l)\) for \(l\ge0\), by the geometric series.
These numbers are nonnegative, the first is \(\mu\), and the constant term is zero.
By (10) the mean of \(R\) is \(\beta_E\) in the first block.
Equations (11)–(13) imply
\[
 \begin{split}
 -\sum_{l\ge0}(R_l)_{g_v}z^l
    &=\frac{d_{j+1}(z)}{m(1-(j+1)d_{j+1}(z)/m)}
                   \sum_{l\ge0}p_l z^l,\\
 \sum_{l\ge0}(B_l)_{g_v}z^l
    &=\frac{1}{m(1-jd_j(z)/m)}
                   \sum_{l\ge0} b_l z^l .
 \end{split}                                                      \tag{14}
\]
The equalities on \(0<z<1\) determine the Taylor series at zero.
Expand the reciprocal denominators as geometric series.
Keeping the first nonzero degree available in each prefactor gives (3).
For any positive element \(U\) of the group von Neumann algebra, \(|U_g|\le\tau U\) by tracial Cauchy-Schwarz applied with \(U^{1/2}\).
Since \(p_{l+1}\le p_l\), this proves (4).

By Parseval, \(\sum |a_g|^2=\tau(a^2)\le1\), giving the upper estimates in (5).
The two chosen directions have weights at least \(\mu^3 p_l b_l/m^4\).
The sum of their two unweighted Laplacians is at least \(4-2\sqrt3\) in the regular representation, by the free group bound of [Kesten, Theorem 3, (4.5)–(4.6)](../literature/pdf/Kes59.pdf#page=12) in the normalization of [C1759](Yin_C_A1759_v1.md#fixed-columns-and-their-supports).
For completeness, on each right coset orient the degree-four tree away from a root.
The edge contribution to the adjacency form is bounded above by the squared parent value divided by \(\sqrt3\) plus \(\sqrt3\) times the squared child value.
The total coefficient at each nonroot is \(2\sqrt3\), and that at the root is \(4/\sqrt3\).
This gives (5) on finitely supported vectors and hence everywhere.

### An integral change of the internal coordinates

Write \(\Gamma=\mathbb F(a_1,a_2)\).
Take \(x=(1-a_1)I_2/2\) as one entry over the base with \(h=2\), and \(Y\) empty.
The second input is \(U x U^*\) with \(U=\operatorname{diag}(1,a_2)\).
Both are contractions.
Conjugation on the base by \(U\) preserves the two subrings and carries sums of squares and all the compared matrices to their corresponding images.
It preserves the trace, extends to both completions indicated in the statement and acts integrally with integral inverse.
In particular the underlying compatible spaces with the specified input are isomorphic, so any valuations and their constraints transport by substitution.
The tracial von Neumann algebra is a factor, since the free group has infinite nontrivial conjugacy classes and central square-summable coefficients must be constant on each of them.
Trace values of all integral words agree even before taking congruences, also with the summed matrix trace if integer values are required.

For the first input \(B_0=(2-a_1-a_1^{-1})I_2/4\) and \(R_1=I-B_0\).
Each of \(a_1,a_1^{-1}\) has weight \(1/256\), and there are no other nonidentity directions.
Normalized characteristic functions of increasing intervals in the cyclic subgroup have Laplacian energy tending to zero.
For the second input the coefficients split between the two diagonal positions.
Each of \(a_1,a_2a_1a_2^{-1}\) and their inverses has weight \(1/1024\), since each corresponding coefficient has just one nonzero entry of modulus \(1/4\).
The same free group estimate gives a positive lower bound.
This proves the claimed loss on forgetting the group grading.

## Current assessment

[Selected decision](#decision-reviewed-two-translations)

## Assessment history

### Decision corrected-signs

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:20 |
| status | open |
| reason | The corrected individual signs and their use in all subsequent inequalities require a new independent check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graded coefficient measurement, rational columns, estimates (3)–(5) at all times and separation on forgetting the grading. |
| argument | [Argument](#argument) | Bit symmetries, the two differentiated trace identities, block covariance, positive generating series, tree inequality and internal conjugation. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Freeness with the constant matrix algebra for the dyadic basis in (2). |
| support | [C1258 v2](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Compatible spaces and the ungraded comparisons used in the example. |
| support | [Voi99 U003](../audits/literature/Voi99/Yin_U003.md#liberation-derivation-and-gradient) | Section 5.3 word convention for the formal trace calculation in (8). |
| support | [Kesten, Theorem 3](../literature/pdf/Kes59.pdf#page=12) | Attribution of the free group bound, with the needed inequality proved here. |

### Decision reviewed-two-translations

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:26 |
| status | proved |
| reason | I accept the corrected coefficient formulas and uniform comparison after checking the minus sign from (7), the block normalizations, the free embedding and both spectral bounds. The loss of the grading is tested on the same measurement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graded coefficient measurement, rational columns, estimates (3)–(5) at all times and separation on forgetting the grading. |
| argument | [Argument](#argument) | Bit symmetries, the two differentiated trace identities, block covariance, positive generating series, tree inequality and internal conjugation. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Freeness with the constant matrix algebra for the dyadic basis in (2). |
| support | [C1258 v2](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Compatible spaces and the ungraded comparisons used in the example. |
| support | [Voi99 U003](../audits/literature/Voi99/Yin_U003.md#liberation-derivation-and-gradient) | Section 5.3 word convention for the formal trace calculation in (8). |
| support | [Kesten, Theorem 3](../literature/pdf/Kes59.pdf#page=12) | Attribution of the free group bound, with the needed inequality proved here. |
| review | [R2221](../audits/reviews/Yin_R_A2221_v1.md#finding) | Independent recheck of all of v2 including the correction, finite powers, operator inequalities, integral separation and exact input interfaces. |
