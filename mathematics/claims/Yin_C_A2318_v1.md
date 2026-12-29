---
author: Yin
---

# Positive solutions with sharp tails for the hyperbolic triples

I developed these realizations for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
They use the [two trees of C2317](Yin_C_A2317_v1.md#two-spanning-trees) with a different assignment of edge values.
It is enough to twist the permutation of the factors by two group elements acting on a single positive variable as in [C2314](Yin_C_A2314_v1.md#two-translates-of-the-same-sequence).

## Statement

Fix \(a,b,c\ge2\) integral and \(\lambda>1\) rational.
Take group automorphisms \(\alpha,\beta\) with \(\alpha,\beta,\alpha^{-1}\beta\) of orders \(a,b,c\), respectively.
Use the group trace \(\tau\).
Consider the following equations and tail requirements on a positive affiliated unit \(X\) of matrix size one.
\[
 \begin{split}
       \alpha^{a-1}(X)\cdots\alpha(X)X&=1,\qquad
       \beta^{b-1}(X)\cdots\beta(X)X=\lambda^b,\\
       \tau\mathbf1_{(0,e^{-T})}(X)&\asymp T^{-1},\qquad
       \tau\mathbf1_{(e^T,\infty)}(X)\asymp T^{-1}
                  \quad(T\longrightarrow\infty).                     \tag{1}
 \end{split}
\]

Such solutions exist in the full affiliated algebra of a finitely generated torsion-free amenable group exactly when
\[
                            1/a+1/b+1/c<1.                            \tag{2}
\]
The same criterion holds in the actual rational division closure of a finitely generated group when torsion is allowed.

Under (2) we also have the following equivalences, with \(D\) the actual division closure and \(R\) the star-regular closure in the affiliated algebra.

| Assertion | Group for the existence test | Ring for construction |
| --- | --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Finitely presented torsion-free | \(R_{\mathbb Q}\) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Finitely generated torsion-free | \(D_{\mathbb Q}\) |

Failure of the assertion in a row is equivalent to existence of a solution of (1) with **at least one atom** in the spectral law of \(X\) and \(X\) in the indicated ring.
It suffices for failure to have an atomic mass anywhere for a positive solution of the two product equations in \(R_{\mathbb C}\) in that group class, without prescribing either tail.
The conclusions concern existence on some group in each class.

In all four constructions \(X\) can be taken to have its entire law on \(\lambda^{\mathbb Z}\).
On the same group one obtains bounded positive injective contractions \(A,B\), units in the same affiliated ring as \(X\), satisfying
\[
 \begin{split}
          X&=\alpha(A)^{-1}A=\lambda\,\beta(B)B^{-1},\qquad
          AB=\lambda\alpha(A)\beta(B),\\
          \tau\mathbf1_{(0,e^{-T})}(A)&\asymp
          \tau\mathbf1_{(0,e^{-T})}(B)\asymp T^{-1}.                  \tag{3}
 \end{split}
\]
All translates of \(X,A,B\) under \(\langle\alpha,\beta\rangle\) belong to a common abelian affiliated algebra.
For each fixed triple, the choices of group and automorphisms work simultaneously for all rational \(\lambda>1\).
In particular with \(a=2,b=3\) the sharp order in (1) is possible exactly from \(c=7\) onwards in the two unconditional settings.

The statements impose no finite Fourier support.
They give neither a failure of a torsion-free rank assertion nor a decision for an atomless solution in a rational closure.

## Argument

### Necessity and the input variable

By [C2317 (2)–(3)](Yin_C_A2317_v1.md#statement), (1) requires (2) in every case.
A positive scalar constant cannot satisfy both product equations.
Consequently any spectral atom at \(t\) has mass strictly between zero and one.
The scalar \(X-t\) in \(R_{\mathbb C}\) then has nonintegral rank, impossible under the assertion of the corresponding row by the [rank argument of C2296](Yin_C_A2296_v1.md#two-immediate-rank-bounds).
The equivalence used in the second row is [C2090 (1)](Yin_C_A2090_v1.md#statement).

For the constructions take a group \(H\) and two elements \(s,t\) acting by conjugation on an abelian von Neumann algebra in the group von Neumann algebra of \(H\).
Use the same notation for the actions on its affiliated functions.
We need a positive integer-valued function \(w\) there with
\[
             \Pr(w=2^j)=2^{-j-1}\quad(j\ge0),\qquad
                          s(w)+t(w)-2w=1 .                            \tag{4}
\]
Only \(\lambda^{-w}\) and its inverse must be in the chosen ring.
In the three constructions requiring a rational closure, use the [realizations of C2314](Yin_C_A2314_v1.md#two-translates-of-the-same-sequence), either under the rank failure in the chosen row or unconditionally with torsion.
Take \(w=2^j\) on the first-success event \(E_j\) there, so \(X_{1/\lambda}=\lambda^{-w}\).
The two translates have exponents \(1,2w\) in some order by (5) there.
The bit algebra is invariant under both elements and their inverses.
The first row uses the finitely presented universal group, the second a finitely generated torsion-free group, and all rational parameters use the same bits.

For the full affiliated algebra take
\[
        H=\left(\bigoplus_{i\in\mathbb Z}\mathbb Z\right)
                                   \rtimes(\mathbb Z\wr\mathbb Z).
\]
Here the wreath product is restricted.
Its shift \(s\) moves index \(i\) to \(i-1\) on the first direct sum and on its own lamps.
Its lamp generator \(f\) at zero inverts the first direct sum's generator at zero and fixes all its other generators.
The shift conjugates of this action commute as required, and we take \(t=fs\).
The group is generated by \(s,f\) and the first direct sum's generator at zero.
It is torsion-free by successive projections and amenable by its extensions of abelian groups.
On the first direct sum the group trace gives independent Haar circle coordinates, since the nonconstant character monomials all have trace zero.
Let \(b_i\) indicate the upper semicircle at index \(i\), with endpoints immaterial.
The action of \(f\) complements \(b_0\) while \(s\) shifts the bits.
Thus setting \(w=2^j\) on \((1-b_1)\cdots(1-b_j)b_{j+1}\) gives (4) by inserting the new first bit.

### Two prescribed labels with trivial face products

Use the [finite permutation graph of C2317](Yin_C_A2317_v1.md#a-finite-set-for-the-three-periods) with its permutations \(u,v,r=u^{-1}v\) on the edge set \(D\).
By (2) and the [enlargement there](Yin_C_A2317_v1.md#two-spanning-trees), choose it so at least four edges remain outside the two spanning trees \(T_0,T_1\).
We seek edge labels \(\ell_d\in\langle s,t\rangle\), equal to one on \(T_0\), with two edges outside both trees labelled \(s,t\).
For each \(r\)-cycle impose the face equation
\[
           (\ell_{v r^{c-1}d}^{-1}\ell_{r^{c-1}d})\cdots
           (\ell_{v d}^{-1}\ell_d)=1 .                               \tag{5}
\]

Erase the tree labels and join the face equations along \(T_1\) by [cyclic elimination](Yin_C_A2317_v1.md#equations-on-cyclic-words).
In the resulting single word each remaining variable occurs once in each sign.
If two pairs fail to alternate, set those two variables to \(s,t\) and every other one to the identity.
The reduced expression equals one by cancellation.
If all pairs alternate, retain three variables and put all others equal to one.
Up to a cyclic rotation their occurrences are \(x y z x^{-1}y^{-1}z^{-1}\), allowing first occurrences to denote the variables or their inverses.
Indeed the two occurrences of the first letter separate the occurrences of each of the others, and their mutual alternation fixes the same order on both sides.
Take \(x=z=s^{\epsilon}\) and \(y=t^{\eta}\), with \(\epsilon,\eta\in\{1,-1\}\) chosen so that the actual first two edge labels are \(s,t\).
This gives the identity by cancellation.
Undo the eliminations, retaining these two labels, to solve (5).
Call the two selected edges \(e_s,e_t\).

### Exponents on the edges

Use additive variables \(F_d\) in the group of integer combinations of translates of \(w\) by \(\langle s,t\rangle\), including integer constants.
Select one right vertex \(v_0\).
Impose
\[
       -\sum_{d\text{ at }L}F_d=0,\qquad
        \sum_{d\text{ at }R}\ell_d(F_d)=\mathbf1_{\{R=v_0\}}          \tag{6}
\]
at all left vertices \(L\) and all right vertices \(R\).
Set \(F_{e_s}=F_{e_t}=w\) and set the variables on all other edges outside \(T_0\) to zero.
Their total contribution to the left sides in (6), summed over the vertices, is \(s(w)+t(w)-2w=1\).
The residual vertex targets therefore sum to zero.
Since \(\ell_d=1\) on \(T_0\), solve by removing its leaves, using only additions and subtractions, with the last equation automatic.
This gives finite expressions for the \(F_d\).

Take \(G=H^D\).
It retains the required group properties in each construction.
Let \(\alpha\) take the factor at \(d\) to \(ud\) without change of coordinates, and let \(\beta\) take it to \(vd\) by conjugation by \(\ell_{vd}^{-1}\ell_d\).
Then \(\alpha^a=\beta^b=1\), the second by telescoping.
The quotient \(\alpha^{-1}\beta\) takes the same factor to \(rd\) with the same conjugation.
Its \(c\)-th power is one by (5).
All three orders are exact on the set of factors.

In factor \(d\) use the positive unit \(\lambda^{F_d}\).
This is a finite product of translates of \(\lambda^{-w}\) and their inverses, times an integer power of \(\lambda\).
Thus the exponential notation needs no extra functional calculus in the rational rings.
Let \(X\) be the product over the factors, with ring inclusions as in [C2317](Yin_C_A2317_v1.md#from-the-two-products-to-actual-commutators).
All translates lie in the abelian affiliated algebra given by the factors' bit algebras.
The law is supported on \(\lambda^{\mathbb Z}\) in the sense of full measure.

The exponent at any factor in the first product of (1) is zero by the left equation of (6).
In the second product the exponent at \(d\) equals
\[
           \ell_d^{-1}\left(\sum_{e\text{ at }R(d)}\ell_e(F_e)\right)
            =\mathbf1_{\{R(d)=v_0\}},
\]
by telescoping the conjugations along the \(v\)-cycle with right endpoint \(R(d)\).
Since \(v_0\) has \(b\) incident edges, the required scalar is \(\lambda^b\).
For (1) the upper estimates follow by the union bound on the finitely many terms in \(\log X\), since \(\Pr(w>z)=O(1/z)\).
The two separate lower estimates follow from C2317.
All group actions and all exponent formulas used the same data for every \(\lambda\).

### Bounded positive factors

Put \(Y=X/\lambda\) and use the empty product one.
Define
\[
       A=\left(\sum_{i=0}^{a-1}\prod_{j=0}^{i-1}\alpha^j(X^{-1})\right)^{-1},
       \qquad
       B=\left(\sum_{i=0}^{b-1}\prod_{j=0}^{i-1}\beta^j(Y)\right)^{-1}.
\]
The two sums are positive and at least one, so their inverses are injective contractions in the indicated ring.
The full cyclic products of \(X^{-1}\) and \(Y\) are one by (1) and commutation.
Hence \(\alpha(A^{-1})=X A^{-1}\) and \(\beta(B^{-1})=Y^{-1}B^{-1}\), proving the identities in (3).

For the upper bounds, \(-\log A\) is at most \(\log a\) plus the sum of the \(a\) translates of \(|\log X|\).
The same estimate holds for \(-\log B\) with \(b,Y\).
Use the union bound and (1).
For the lower bounds, \(X\le\alpha(A)^{-1}\) and \(X\ge\lambda\beta(B)\).
Use the upper tail of \(X\) for \(A\) and the lower tail for \(B\), with trace preservation, to obtain (3).

## Current assessment

[Selected decision](#decision-reviewed-hyperbolic-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:42 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact triples, two conditional equivalences, commuting translates, tails and bounded realizations. |
| argument | [Argument](#argument) | Construction of the exponent, flat labels, vertex equations and bounded positive ratios. |
| dependency | [C2317](Yin_C_A2317_v1.md#decision-reviewed-three-periods) | Necessity, lower tail bounds, finite permutation graph with two trees, joining equations and inclusion of the factor rings. |
| dependency | [C2314](Yin_C_A2314_v1.md#decision-reviewed-two-conjugates) | The common bits, their actions and the actual rational units under either rank failure or with torsion. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Rank zero or one in the complex regular closure under either assertion. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the second assertion with universal complete deletion. |

### Decision reviewed-hyperbolic-tails

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:45 |
| status | proved |
| reason | The twisted permutation action makes the two orbit products meet both lower bounds in order. A nontrivial atom forces rank failure in the corresponding rational test. R2286 confirms the face and vertex calculations, the group choices and the two bounded positive ratios. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact triples, two conditional equivalences, commuting translates, tails and bounded realizations. |
| argument | [Argument](#argument) | Construction of the exponent, flat labels, vertex equations and bounded positive ratios. |
| dependency | [C2317](Yin_C_A2317_v1.md#decision-reviewed-three-periods) | Necessity, lower tail bounds, finite permutation graph with two trees, joining equations and inclusion of the factor rings. |
| dependency | [C2314](Yin_C_A2314_v1.md#decision-reviewed-two-conjugates) | The common bits, their actions and the actual rational units under either rank failure or with torsion. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Rank zero or one in the complex regular closure under either assertion. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the second assertion with universal complete deletion. |
| review | [R2286](../audits/reviews/Yin_R_A2286_v1.md#finding) | Independent inspection of both unconditional settings, the two equivalences and all constructions. |
