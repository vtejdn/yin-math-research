---
author: Yin
---

# A fractional regular rank cannot be detected by the two linear equations for a single formal inverse alone

A delegated researcher for Yin worked out this test on 26 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The question concerns simultaneous left and right equations against **all** finitely supported group-ring matrices.
The equations test the original group coefficients through the canonical trace and can also be imposed over the integers.
I obtain a negative answer to the proposed test in the sense of a rank-preserving construction.
If there is any failure of A0001, a failure at the smallest rational matrix size passes all these tests, including a quantitative version with decay.
I checked the construction and give the weighted estimate for the intertwiner equations on [S99](../strategies/Yin_S_A0099.md#route).

## Statement

### The test

Write \(t\) for the sum of the identity coefficients on the diagonal and use the unnormalized matrix trace in regular ranks.
For a square group-ring matrix \(B\), a formal inverse is a matrix of coefficient functions \(Z\) on the group satisfying
\[
                        BZ=ZB=I .                                      \tag{1}
\]
Each convolution in (1) has a finitely supported factor.
No multiplication of arbitrary coefficient functions is understood.

In particular, for finitely supported matrices \(X,Y\), (1) gives
\[
                   t(X)-t(Y)=t\big(Z(XB-BY)\big).                     \tag{2}
\]
Cyclicity here only moves a finitely supported factor past a coefficient function.
Conversely a functional on the group-ring matrices taking \(XB-BY\) to \(t(X)-t(Y)\) gives (1) by testing one matrix unit times one group element at a time.
Over a field, (1) is therefore equivalent to equality of the two traces whenever \(XB=BY\), by linear extension.

There is a reason to test this identity on a least failure.
Over the complex numbers, if \(XB=BY\), put \(P:=\pi_{\ker B}\), \(Q:=\pi_{\ker B^*}\).
Then
\[
                    t(X)-t(Y)=t(QXQ)-t(PYP).                          \tag{3}
\]
Indeed \(Y\) preserves the kernel and \(X\) preserves the closed range.
The complementary compressions \(X_0:=(I-Q)X(I-Q)\), \(Y_0:=(I-P)Y(I-P)\) satisfy \(X_0 B=B Y_0\).
For \(s>0\), multiplying by \((B^*B+sI)^{-1}B^*\) on the right and taking traces gives
\[
 t\big(X_0 BB^*(BB^*+sI)^{-1}\big)
       = t\big(Y_0 B^*B(B^*B+sI)^{-1}\big).
\]
The bounded factors multiplying \(X_0,Y_0\) converge strongly to \(I-Q,I-P\), respectively, giving (3).
Thus a discrepancy between the actions on the two small spaces could obstruct (1).

[C1401](../claims/Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) preserves regular ranks while making both operators injective on one prescribed \(\ell^q\), \(1\le q<2\), and on finite columns over all relevant fields.
Here the same coefficient function has to invert on both sides.
The further issue is to control the difference \(XB-BY\), allowing cancellation between the two terms.
The construction resolves this issue by splitting its part of highest free length.

### What a single inverse permits

Let \(A^{\rm in}\ne0\) be an \(n\)-by-\(n\) matrix over \(\mathbb QG\) for a finitely generated group \(G\).
Fix a finite generating set of \(G\), \(2<p<\infty\), \(q:=p/(p-1)\) and \(R>1\).
There is a free product \(\Gamma:=G*F\) with \(F\) a finitely generated free group, and \(B\in M_n(\mathbb Z\Gamma)\) of augmentation zero, with
\[
              \operatorname{rk}_{\Gamma} B
                      =\operatorname{rk}_{G} A^{\rm in}.              \tag{4}
\]
Use word length \(|g|\) for the given generators and the chosen free basis.

* Over every commutative unital ring, all finitely supported solutions of \(XB=BY\) have the unique form
  \[
               X=BT+cI,\qquad Y=TB+cI                                \tag{5}
  \]
  with \(T\) finitely supported and \(c\) in the coefficient ring.
  Over \(\mathbb C\), (5) also holds when the coefficients of \(X,Y\) multiplied by \(R^{-|g|}\) belong to \(\ell^q\), with \(T\) in the same weighted space.
  It holds separately with weight one.
  In both norms the distance of an arbitrary pair from the space (5) is bounded by a constant times \(\|XB-BY\|\) in the corresponding norm.
* There is a formal inverse taking integer values.
  For each \(b\in\{2,3\}\) there is also a formal inverse \(Z_b\) taking values in \(\mathbb Z[1/b]\) with
  \[
                    \sum_{g,i,j}R^{p|g|}|Z_b(g)_{ij}|^p<\infty.       \tag{6}
  \]
  The same \(B\) works in all assertions.
  The two decaying inverses allow the use of coefficients integral at any one specified prime.
  In fact \(Z_2,Z_3\) cannot coincide, since their common values would be integers and (6) would then give finite support, contradicting the augmentation of (1).
  The integral inverse has no asserted decay.

In particular every finitely supported complex intertwining pair acts on the kernel and cokernel by the **same scalar**, since \(BP=0\) and \(QB=0\).
The trace equality holds for all their powers and products.
This includes an obstruction to proving integrality by lifting the separation of these two spaces to integral chain maps of the two-term complex.

## Argument

### Construction and preservation of rank

First clear denominators and divide by the common gcd of all integer coefficients.
Over \(H:=G*F_{4(n-1)}\) multiply the resulting matrix on the left by
\[
              (I+\textstyle\sum_{i>1}s_i E_{i1})
              (I+\textstyle\sum_{j>1}t_j E_{1j})
\]
and on the right by a matrix of the same form using new letters.
Here \(E_{ij}\) are matrix units and all the letters are distinct free generators.
These four factors are invertible by changing the sign of the corresponding sum.
Denote the new matrix by \(A\).
Every entry of \(A\) has content one.
Indeed for each fixed output row the left multiplier has in each column a monomial of coefficient one belonging to no other column in that row.
In row one these are the identity and the \(t_j\).
In row \(i>1\) these are \(s_i\) and the \(s_i t_j\).
The analogous property in each fixed output column holds for the right multiplier, using the identity and the new \(s_i\) in column one and the new \(t_j,s_i t_j\) in column \(j>1\).
Normal form separates the left letters, the original group element and the right letters, even when the original group element is the identity.
Thus each entry contains all original coefficients at distinct positions.
Fix finitely supported integers \(l_{ab}(g)\), \(g\in H\), supported on the support of \(A_{ab}\), with
\[
                      \sum_g l_{ab}(g) A_{ab}(g)=1.                  \tag{7}
\]

Take an even integer \(k\ge4\), to be chosen large.
Use \(2nk\) additional free letters \(u_{ar},v_{bs}\), and signs \(\sigma_r\in\{1,-1\}\) of sum zero for \(1\le r\le k\).
Put
\[
 U:=\operatorname{diag}_a\Big(\sum_r\sigma_r u_{ar}\Big),\qquad
 V:=\operatorname{diag}_b\Big(\sum_s\sigma_s v_{bs}\Big),\qquad B:=UAV .
\]
Each sum of signed distinct free generators acts injectively with dense range on \(\ell^2(\Gamma)\).
Indeed its incidence graph with inputs \(x\) and outputs \(u_{ar}x\) is a \(k\)-regular forest, since a reduced cycle would give a nonempty reduced relation in the letters.
Starting at a nonzero input of a kernel vector, each forward output forces squared mass on its \(k-1\) children at least the squared mass of the parent divided by \(k-1\), by Cauchy–Schwarz.
There are at least \(k-1\) forward outputs at each input, contradicting square summability.
The adjoint has the same argument.
Right multiplication of the matrix by a dense range operator preserves the closure of its range.
An injective left factor preserves its kernel.
The group inclusions preserve rank by the right coset decomposition.
Together these facts give (4).

### The part of highest degree

For a group word let its degree be its number of additional letters \(u_{ar}^{\pm1},v_{bs}^{\pm1}\) in reduced form relative to \(H\).
Use the same grading on finitely supported matrices.
Write \(\mathcal L,\mathcal R\) for left and right multiplication by \(B\).
On degree \(d\) denote their degree \(d+2\) parts by \(L_0,R_0\).
All other terms have degree at most \(d\) since any cancellation of additional letters removes at least two.
In \(L_0\) we prepend \(u_{ar}g v_{bs}\) with coefficient \(\sigma_r\sigma_s A_{ab}(g)\) whenever the word does not begin with \(v_{bs}^{-1}\), using the indicated matrix indices.
The suffix rule for \(R_0\) excludes a final \(u_{ar}^{-1}\).
We have \(L_0 R_0=R_0 L_0\) by taking the highest degree in associativity.

Write
\[
 \begin{split}
 \partial(X,Y)&:=\mathcal R X-\mathcal L Y,\qquad
 J(T,c):=(\mathcal L T+cI,\mathcal R T+cI),\\
 \partial_0(X,Y)&:= R_0 X-L_0 Y,\qquad
 J_0(T,c):=(L_0T+cI,R_0T+cI).
 \end{split}
\]
Thus \(\partial J=0\).
We construct linear maps \(h,s\) such that
\[
                          h\partial_0+J_0s=I                         \tag{8}
\]
on pairs.
For integer coefficients below take \(M=1\).
For the decaying construction take an integer \(1\le M\le k-1\) and allow division by \(M\).

### Removing a prefix or suffix

Define \(D_L\) on an output matrix \(Z\) by
\[
 (D_L Z)_{bc}(w):=
 \frac1{M^2}\sum_{r,s}\sigma_r\sigma_s
       \sum_g l_{1b}(g)Z_{1c}(u_{1r}g v_{bs} w).                    \tag{9}
\]
Here \(r\) runs through the first \(M\) indices and \(s\) through the first \(M\) for which \(w\) does not start with \(v_{bs}^{-1}\).
There is at most one forbidden index.
Define \(D_R\) by
\[
 (D_R Z)_{ca}(w):=
 \frac1{M^2}\sum_{r,s}\sigma_r\sigma_s
       \sum_g l_{a1}(g)Z_{c1}(w u_{ar}g v_{1s}),
\]
using the first \(M\) allowed \(r\)'s at the end of \(w\) and the first \(M\) indices \(s\).
Both maps lower degree by two and vanish in degrees zero and one.
The first two or last two additional letters and the intervening \(H\)-word are uniquely read off.
Consequently (7) gives \(D_L L_0=D_R R_0=I\).

On every degree \(d\ge1\),
\[
                         D_L R_0=R_0 D_L.                            \tag{10}
\]
For \(d=1\) the second additional letter after appending the suffix is a \(u\), so neither side contributes.
For \(d\ge2\) the original first two additional letters are preserved by appending an allowed suffix.
If they match the prefix in (9), write the remaining word as \(w\).
The suffix restriction depends only on \(w\) since the removed prefix ends in a \(v\).
The set of allowed \(s\)'s at the beginning of \(w\) stays the same on appending the suffix, including when \(w\in H\), since the suffix starts in a \(u\).
This gives (10) with the same averages on both sides.

For pairs of degree \(d\ge1\) set \(s(X,Y):=(D_L X,0)\), and on outputs of degree \(d+2\) put
\[
               h(Z):=\big(D_R(I-L_0D_L)Z,-D_L Z\big).
\]
Indeed for \(Z=R_0X-L_0Y\), (10) gives \(-D_L Z=Y-R_0 D_L X\).
Then \((I-L_0D_L)Z=R_0(X-L_0D_L X)\), proving (8) in these degrees.

### Degree zero

For \(x,y\in H\) define
\[
  f_{ij}^{ab}(x,y;Z):=
    \frac1{M^2}\sum_{r,s\le M}\sigma_r\sigma_s
            \sum_g l_{ab}(g)\,Z_{ij}(x u_{ar}g v_{bs} y).
\]
On \(Z=\partial_0(X,Y)\) with \(X,Y\) supported in \(H\), normal form gives
\[
 f_{ij}^{ab}(x,y;Z)=
        \mathbf1_{\{b=j,\ y=e\}}X_{ia}(x)
           -\mathbf1_{\{a=i,\ x=e\}}Y_{bj}(y).                       \tag{11}
\]
Set \(s(X,Y):=(0,Y_{11}(e))\).
For degree two outputs use \(h(Z):=(X',Y')\) with
\[
 \begin{split}
       X'_{ia}(x)&:=f_{i1}^{a1}(x,e;Z),\\
       Y'_{bj}(y)&:=-f_{1j}^{1b}(e,y;Z)
                  +\mathbf1_{\{b=j,\ y=e\}}f_{11}^{11}(e,e;Z).
 \end{split}
\]
Substituting (11) gives \(X'=X-Y_{11}(e)I\) and \(Y'=Y-Y_{11}(e)I\).
This gives (8) in the remaining degree.
Take \(h=0\) on outputs of degree less than two.

### Exact equations with all cancellations

Put
\[
             T_*:=h\partial+Js=I+K,\qquad
             K:=h(\partial-\partial_0)+(J-J_0)s .
\]
The scalar component of \(s\) contributes nothing to \(J-J_0\).
Thus \(K\) lowers degree by at least two.
On finite matrices \(T_*^{-1}=\sum_{j\ge0}(-K)^j\) is a finite sum on each input.
Both \(T_*\) and its inverse preserve the image of \(J\), the former by \(\partial J=0\) and the latter by the series.
For \(\partial(X,Y)=0\), this proves (5).
Uniqueness follows from \(D_L L_0=I\) applied to the highest degree of a nonzero \(T\) in \(BT+cI=0\).
The choice \(M=1\) works over every commutative unital ring, including rings with zero divisors.

Let \(\phi(X,Y):=t(X)-t(Y)\).
Then \(\phi J=0\) by trace cyclicity.
Consequently
\[
            \psi:=\phi T_*^{-1}h,\qquad
            \psi\partial=\phi T_*^{-1}(T_*-Js)=\phi .               \tag{12}
\]
Define \(Z(g)_{ji}:=\psi(E_{ij}g^{-1})\).
This gives \(\psi(C)=t(ZC)\) for every finite matrix \(C\).
Taking \(Y=0\) and then \(X=0\) in (12) proves (1).
For \(M=1\) it gives the integral inverse.
For general \(M\), the values are in \(\mathbb Z[1/M]\) since (7) uses integer coefficients.
In fact \(h\) and \(K\) each cost at most \(M^4\) in denominators, and \(h\) also lowers degree by two, so the common denominator for all values at degree \(d\) divides \(M^{4\lfloor d/2\rfloor}\).

### Decay

Use the entrywise \(\ell^q\) norm with the coefficient at \(w\) multiplied by \(R^{-|w|}\), summing also over both components of pairs.
In estimates here constants may depend on \(A\), the lists in (7), the fixed generators of \(H\), \(q\) and \(R\).
They are independent of \(k,M\) when \(k/4\le M\le k-1\).
All individual multiplications or removals of \(u_{ar}g v_{bs}\) used in the formulas change the ordinary word length by a bounded amount since \(g\) is in a fixed finite set.
This also holds for (11) with either \(x=e\) or \(y=e\), as used by \(h\).

The unique reading of prefixes and suffixes gives
\[
    \|L_0\|+\|R_0\|=O(k^{2/q}),\qquad
    \|D_L\|+\|D_R\|=O(k^{-2/q}).
\]
Indeed each input contributes at most \(O(k^2)\) output positions for the first bound, with bounded overlap at each position.
For the second, Hölder's inequality on the \(M^2\) terms of an average gives a factor \(M^{-2/q}\) against the entrywise \(q\)-norm of those terms.
Each sampled position occurs a bounded number of times in the list of all such averages since the word recovers the additional letters and the remaining input.
The same reasoning applies to the averages in (11).
It follows that \(\|h\|=O(k^{-2/q})\), and the matrix component of \(s\) has this bound as well.

For one sum of \(k\) distinct signed free letters, its action by left multiplication without cancellation has norm \(O(k^{1/q})\).
The cancelling part has norm \(O(k^{1-1/q})\) since the inputs beginning with the \(k\) corresponding inverse letters have disjoint supports and at most \(k\) contributions can meet at an output.
For \(\mathcal L\), cancellation can occur only if the initial action by \(V\) cancels.
Otherwise the intervening \(H\)-letter and the final action by \(U\) cannot remove the prepended \(v\).
Thus the whole error is \(U A\) applied to the cancelling part of the action of \(V\).
The suffix argument is the same with \(U,V\) in the opposite order.
As \(q<2\), we have
\[
       \|\mathcal L-L_0\|+\|\mathcal R-R_0\|=O(k),\qquad
                          \|K\|=O(k^{1-2/q}).
\]
Choose \(k\) even and large enough that \(\|K\|<1/2\), both for the given weight and for weight one.
For \(b=2,3\) take as \(M\) the largest power of \(b\) at most \(k-1\).
Both choices are in the required range.
Then (12) is bounded on the weighted space by the norm-convergent inverse series.
By sequence space duality the coefficient function \(Z_b\) satisfies (6), with inversion of the group element preserving length.
This uses the very same values as the finite series, so no change of coefficient field occurs in this extension.

For (5) in each of the two norms, the image of \(J\) is closed.
In fact, writing \(\pi_0\) for the degree zero projection, \(J_0(T,c)\) controls \(|c|\) by \(\pi_0\) of its first component and controls \(k^{2/q}\|T\|_q\) by \(D_L\) of that component.
The error from \(J-J_0\) is at most \(C k\|T\|_q\).
Increasing \(k\) if necessary gives the same lower bound up to a constant for \(J\).
Hence \(J\) is injective with closed image, and \(T_*^{-1}\) preserves that image by norm convergence of the series.
More explicitly, \((X,Y)-T_*^{-1}h\partial(X,Y)\) belongs to that image by the identity for \(T_*\).
This proves (5) and the distance bound in both norms, with distance at most \(O(k^{-2/q})\|\partial(X,Y)\|\).
Finite support is dense in both spaces, so all operator identities extend by boundedness.

### Consequences and the unresolved step

If [A0001](../tasks/Yin_T_A0001_v1.md#contract) fails, [C96](../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) gives a rational failure over some torsion-free group.
Choose the least sum of row and column counts among rational failures over all such groups and restrict to the group generated by the labels.
The size argument of [C892](../claims/Yin_C_A0892_v1.md#the-size-of-the-witness) uses minimality only on submatrices up to its conclusion about dimension.
It therefore gives a square matrix with kernel trace strictly between zero and one here as well.
A free product with a free group preserves torsion-freeness by cyclic reduction.
By (4) the resulting \(B\) is still a least-size rational failure with the very same fractional rank.
The number of nonzero coefficients need not be minimal.
Without torsion-freeness one can check the test unconditionally on \(A^{\rm in}=1+h\) for an involution \(h\ne e\).
Its kernel projection \((1-h)/2\) has trace \(1/2\).

The conclusion concerns exact linear tests of one inverse with finite group-ring coefficients.
Even allowing a prescribed exponential weight for any one \(p>2\), their universal solvability at a suitable least-size failure would follow from the failure itself.
The group and matrix may depend on \(p,R\).
At \(p=2\), already \(BZ=I\) with square-summable coefficients would put every identity basis column in the range of \(B\), and right translation would give dense range.
This would contradict the fractional rank.
In the dual formulation \((Q,0)\) satisfies \(XB=BY\) with trace discrepancy \(t(Q)>0\) and has square-summable coefficients.
Equation (6) and Hölder's inequality would exclude this discrepancy if the coefficients of \(Q\) belonged to \(\ell^q\), by extending (2) from finite matrices by density.
A way to cross from the two-sided equations to that endpoint is missing.
For instance one could seek a restriction from compatibility with multiplication of several inverse expressions on the original labels.
Equation (1) alone gives no such multiplication.

## Current assessment

[Selected decision](#decision-reviewed-formal-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided formal trace test, preservation of size and rank, scalar action, integral and localized coefficient functions with exponential weights and the weighted distance bound. |
| argument | [Argument](#argument) | The complete construction, degree splitting, control of all lower terms, duality, arithmetic, least-size reduction and endpoint. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Passage from a failure over the complex numbers to one over the rationals, allowing finite direct powers. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Submatrix dimension argument for a least size, restricted here to rational coefficients. |
| support | [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Comparison with the previous single-sided injectivity construction. The new proof uses its own tree calculation. |

### Decision reviewed-formal-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:05 |
| status | proved |
| reason | I accept the proof. The two sequence space estimates use a common choice for the specified exponent and weight. The construction preserves rational matrix size and rank but allows more terms and gives no rule for multiplying general formal inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided formal trace test, preservation of size and rank, scalar action, integral and localized coefficient functions with exponential weights and the weighted distance bound. |
| argument | [Argument](#argument) | The complete construction, degree splitting, control of all lower terms, duality, arithmetic, least-size reduction and endpoint. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Passage from a failure over the complex numbers to one over the rationals, allowing finite direct powers. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Submatrix dimension argument for a least size, restricted here to rational coefficients. |
| support | [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Comparison with the previous single-sided injectivity construction. The new proof uses its own tree calculation. |
| review | [R1959](../audits/reviews/Yin_R_A1959_v1.md#finding) | Independent verification of the full two-sided construction, including weighted estimates, coefficient rings, endpoint and least-size implication. |
