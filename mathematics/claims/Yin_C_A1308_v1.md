---
author: Yin
---

# Singular tails of a diagonal after subtracting arbitrary slices

For a discrete group put the same group element in each of \(h\ge2\) tensor coordinates.
Can one cancel the logarithmically divergent part of an affiliated operator on this diagonal by subtracting a fixed number of terms separating off one coordinate?
Even for completely unbounded factors the loss in truncated positive logarithmic integral has lower order whenever the integral diverges.
The same is true along a tight family in varying groups.

I developed these estimates on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
They apply to a large inverse on a set of arbitrarily small trace, with no change of rank at the limit required.
We eliminate the separated terms by range projections on a rectangular array of copies.
One estimate uses the overlap argument of [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces).
The other counts large directions on the whole array and permits the size of the array to depend on the trace.

## Statement

Let \(G\) be any discrete group.
Use the group trace \(\tau\), left convolution, \(\mathcal N(G)\) and its affiliated algebra \(L^0(\mathcal N(G))\).
Write
\[
        F_z(t)=\tau\mathbf1_{(t,\infty)}(|z|),\qquad
        J_R(z)=\int_0^R F_z(e^u)\,du
              =\tau\min\{\log^+|z|,R\}
\]
for \(t>0,\ R\ge0\), taking the positive part of the logarithm to vanish at zero.
Let \(\Delta_h\) be induced by the diagonal embedding into \(G^h\).
For \(x\in L^0(\mathcal N(G))\) set
\[
         Y=\Delta_h x-\sum_{i=1}^h\sum_{k=1}^{r_i}
                          b_{ik}^{(i)} a_{ik}^{(\widehat i)},
            \qquad \sum_i r_i\le r .                                 \tag{1}
\]
The two factors are arbitrary affiliated operators in coordinate \(i\) and on the complementary product respectively.
Such a product is called a slice.
There are constants \(C\ge1\) depending only on \(h,r\), allowed to increase from line to line, for which
\[
         F_x(Ct)\le C\big(F_x(t)^2+F_Y(t)\big)                         \tag{2}
\]
and, with \(\beta=1/(h+1)\),
\[
         J_R(x)\le J_R(Y)+C\left(1+\int_0^R F_x(e^u)^{1+\beta}\,du\right).
                                                                        \tag{3}
\]

In particular for a family with \(\sup F_x(t)\to0\) as \(t\to\infty\), allowing all of \(G,x,Y\) and the slices to vary, along every sequence with \(J_R(x)\to\infty\),
\[
                     \liminf\frac{J_R(Y)}{J_R(x)}\ge1.                \tag{4}
\]
Uniform boundedness of the integrals or uniform integrability of \((\log^+|Y|)^a\), for any fixed \(a>0\), passes to \((\log^+|x|)^a\).
The same holds for \(|Y|^a\) and \(|x|^a\) and for uniform bounds \(F_Y(t)=O(t^{-a})\) at infinity.
In particular all these implications hold for an individual test.
One cannot omit tightness for a family, as an arbitrarily large constant can be removed by one slice.

All assertions hold for matrices of any fixed size \(n\), using the sum of the diagonal traces and allowing \(r\) slices per entry, with constants also depending on \(n\).
For \(x=|B|^\dagger\), the inverse on the support of a bounded matrix \(B\) with zero on the kernel, \(F_x(t)\) is precisely the trace for \(0<|B|<1/t\).

## Argument

### The array and the projection

Use the [actual affiliated inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and the [tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables).
All matrix traces in the argument sum the diagonal group traces.
For a rectangular operator we count its positive singular tail on its source, equivalently on its target by polar decomposition.
We use the dimension rule that a bound \(\|T e\|\le t\) on a right projection \(e\) implies \(F_T(t)\le\tau(1-e)\), by intersecting with the spectral projection for \(|T|>t\).
A lower bound strictly greater than \(t\) on a subspace gives the reverse estimate by the same intersection argument.
Equivalently one can use the order of the positive affiliated squares compressed to the indicated projections.
In particular cutting a column of \(M\) operators at level \(t\) entry by entry gives a norm bound \(\sqrt M\,t\) on a common right projection, with loss of trace at most the sum of the tail traces.

First take \(n=1\).
Give each coordinate \(i\) its own set of \(m\ge1\) copies of the group.
For \(p\in\{1,\ldots,m\}^h\) use the \(p_i\)-th copy in each set, writing \(X_p\) for the corresponding image of \(\Delta_h x\), and \(Y_p\) for that of \(Y\).
Stack all \(M=m^h\) choices in columns \(\mathbf X,\mathbf Y\).
On the \(i\)-th set of copies form the \(m\times r_i\) matrix with \(jk\)-entry \(b_{ik}\) on copy \(j\).
Let \(D_i\) be its range projection.
Then \(\operatorname{Tr}(D_i)\le r_i\), with \(\operatorname{Tr}\) denoting the sum of group traces in the indicated matrix size.
Extend it by the identity on the other indices and groups.
These extensions commute and the product
\[
             Q=\prod_i (1-D_i)
\]
satisfies
\[
                Q\mathbf X=Q\mathbf Y,\qquad
                1-Q\le\sum_i D_i .                                   \tag{5}
\]
Indeed for fixed complementary indices every slice at \(i\) has its column in the range of \(D_i\), by right multiplication in the affiliated algebra.

Write \(e_p\) for the inclusion at index \(p\).
For a projection \(L_p\) from the diagonal subgroup of choice \(p\),
\[
 \operatorname{Tr}\big(e_p L_p e_p^*(1-Q)\big)
      \le \sum_i \tau(L_p)\,\tau\big((D_i)_{p_i p_i}\big).               \tag{6}
\]
That diagonal meets each full set of copies of one coordinate only at the identity since \(h\ge2\).
Consequently the trace of the product with an entry from that set is the product of the traces by Fourier orthogonality.
Likewise for \(p\ne q\) and such projections \(L_p,L_q\) we have
\[
                        \tau(L_p L_q)=\tau(L_p)\tau(L_q).             \tag{7}
\]
The two diagonal subgroups meet trivially in view of a coordinate where the choices differ.
In (6) the sum of coefficients multiplying \(\tau(L_p)\), averaged over \(p\), is at most \(r/m\).

### One position

Fix \(m=4r+1\) and a choice \(p\) having coefficient sum at most \(r/m\) in (6).
Put \(U_q=Q e_q X_q\), so \(\sum_q U_q=Q\mathbf Y\).
For \(s>0\),
\[
                         F_{U_p}(s/2)\ge F_x(s)/2 .                   \tag{8}
\]
To see this take \(L_p=\mathbf1_{(s,\infty)}(|X_p^*|)\).
In this projection the compression of \(e_p^*Qe_p\) has at most \(2r\,\tau(L_p)/m\) trace below \(1/2\), by (6).
Inside the right spectral projection of \(|X_p|\) above \(s\), require \(X_p\) to have image in the remaining part of \(L_p\).
This costs at most that same trace by polar decomposition applied to the discarded left part times \(X_p\).
There \(U_p\) has lower bound \(s/\sqrt2\), giving (8).

Let \(P_q=\mathbf1_{(t,\infty)}(|X_q|)\), and let \(B\) be the right cut of \(\mathbf Y\) above \(\sqrt M\,t\), of trace at most \(M F_Y(t)\).
Write \(J=\bigvee_{q\ne p}P_q\), \(K=J\vee B\) and \(S=\sum_{q\ne p} P_q\).
By (7),
\[
 \tau((S-J)^2)\le\tau(S^2)-\tau(S)\le M^2 F_x(t)^2 .
\]
Here \(JS=S\) and \(\tau(J)\le\tau(S)\).
Since \(J\le 2S+(S-J)^2\) by positivity of \(S^2\),
\[
          \tau(P_p K)\le 3M^2 F_x(t)^2+M F_Y(t) .                     \tag{9}
\]
We used \(\tau(K-J)\le\tau(B)\).
Both \(U_p(1-P_p)\) and \(U_p(1-K)\) have norm at most \((M+\sqrt M)t\), using (5) and the other terms for the latter.
Put \(R'=\mathbf1_{(4(M+\sqrt M)t,\infty)}(|U_p|)\).
By multiplication on the left with the partial inverse of \(U_p\) restricted to this cut, then taking adjoints, both \((1-P_p)R'\) and \((1-K)R'\) have norm at most \(1/4\).
Thus
\[
        \sqrt{\tau(R')}/2\le\|K P_p R'\|_2\le\sqrt{\tau(P_p K)}
\]
by subtracting \(K P_p R'\) from \(R'\) in trace square norm.
This is the argument of [C581 (9)–(10)](Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace).
Now (8) and (9) give (2).

### Counting all positions

We now allow arbitrary \(m\) and write \(a=F_x(t)\).
Take \(P\) block diagonal with entries \(\mathbf1_{(t,\infty)}(|X_p^*|)\).
The projection \(D=\mathbf1_{(1/2,\infty)}(P(1-Q)P)\le P\) satisfies \(\operatorname{Tr}(D)\le 2Mr a/m\) by (6).
On \(P-D\) the projection \(Q\) has lower bound \(1/\sqrt2\).
Meet the kernel of \(D\mathbf X\) with the right spectral cut of \(\mathbf Y\) at most \(\sqrt M\,t\), obtaining \(E\) with
\[
           \tau(1-E)\le 2Mr a/m+M F_Y(t).
\]
Since \(\|(1-P)\mathbf X\|\le\sqrt M\,t\), (5) gives
\[
     \|Q P\mathbf X E\|\le2\sqrt M\,t,\qquad
     \|\mathbf X E\|\le (2\sqrt2+1)\sqrt M\,t<4\sqrt M\,t.             \tag{10}
\]
For the second bound \(P\mathbf X E\) has image in \(P-D\), so one may apply the bounded partial inverse of \(Q(P-D)\).

Let \(S\) now be the sum of all the right cuts of \(X_p\) above \(8\sqrt M\,t\), and set \(a'=F_x(8\sqrt M\,t)\).
Then \(\mathbf X^*\mathbf X\ge64M t^2 S\), so \(E S E\le E/4\).
The trace of \(\mathbf1_{(1/4,\infty)}(S)\) is at most \(\tau(1-E)\).
For \(J=s(S)\) the same calculation as before yields
\[
      \tau(S)-\tau(J)+\tau((S-J)^2)
                =\tau(S^2)-\tau(S)\le M^2(a')^2.
\]
On \(0<S\le1/4\) the square \((S-J)^2\) is at least \(9/16\).
Hence
\[
      M a'-2M^2 (a')^2\le\tau(1-E),\qquad
      F_x(8\sqrt M\,t)\le F_Y(t)+2r a/m+2M a^2.                       \tag{11}
\]

### Integration and fixed matrices

For \(a>0\) take \(m=\lceil a^{-\beta}\rceil\).
Then (11) gives
\[
            F_x(C t\,a^{-h\beta/2})\le F_Y(t)+C a^{1+\beta}.          \tag{12}
\]
Take the left side to be zero if \(a=0\).
To integrate write \(g(u)=F_x(e^u)\), and let \(d(u)=\log C+(h\beta/2)\log(1/g(u))\) when \(g(u)>0\).
The integral over \([0,R]\) of \(g(u)-g(u+d(u))\), interpreted as zero at \(g(u)=0\), is at most \(\log C+h\beta/2\).
Indeed for a level \(q\in(0,1)\), the set where \(g(u)>q\ge g(u+d(u))\) lies within \(\log C+(h\beta/2)\log(1/q)\) of the upper endpoint of the interval \(g>q\) on the nonnegative axis.
Integrating the length bound over \(q\) proves this assertion.
Now (12) proves (3).
Under tightness, for every \(\eta>0\) the integral of \(g^{1+\beta}\) is at most a uniform constant depending on \(\eta\) plus \(\eta J_R(x)\), by cutting at \(g^\beta=\eta\).
This gives (4).

For the other transfers use (2), say with \(C>1\), and set \(g_k=F_x(C^k),\ y_k=F_Y(C^k)\).
For any \(\theta>0\) we have \(g_{k+1}\le\theta g_k+C y_k\) for all sufficiently large \(k\) uniformly by tightness.
Multiplying by \(C^{a(k+1)}\) or \((k+1)^{a-1}\), with \(\theta\) chosen small enough that the ratio of successive weights times \(\theta\) is at most \(1/2\), gives the bounds on the corresponding weighted sums.
Explicitly, each weighted term is bounded by the initial weighted term times a geometric factor plus a convolution of the weighted \(y_k\) with a summable geometric sequence times a constant.
This also passes uniform smallness of the sum tails by splitting the convolution at half the tail index.
The weighted sums are comparable with the tail integrals of the positive powers or logarithmic powers by monotonicity on each grid interval.
For uniform integrability one can use the integrals of excess above a threshold, since on values exceeding twice the threshold the excess is at least half the value.
For a power bound take suprema of the exponentially weighted terms instead.

For \(n\times n\) tests first use the normalized trace on this fixed size at all positions, still summing over the \(M\) choices.
Collect the separated first factors of all entries by coordinate, with total number at most \(n^2r\).
Apply the same projections on the array, tensored with \(I_n\).
They kill the slices entrywise.
Equation (6) thus holds by summing the scalar factorizations on the diagonal entries.
In (7) the trace becomes the normalized matrix trace of the product of the two entrywise traces, by the same Fourier computation.
These are positive matrices, each bounded above by \(n\) times its normalized trace times the identity.
Thus (7) is replaced by the corresponding upper bound with factor \(n\).
Only the error terms in (9) and (11) increase, with \(r\) also replaced by \(n^2r\) in the choice of \(m\) for (8).
After (12) and integration, multiplying back by \(n\) gives the assertions with the stated trace.
Finally the identity for \(|B|^\dagger\) follows directly from spectral calculus, with the zero projection omitted.

The use of slices follows the finite diagonal problem in [Tao16, Lemma 1](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/).
We use no conclusion from that lemma.
A search on tensor diagonals, affiliated operators and singular tails gave no other input to these estimates.
The argument only treats the splits in (1), or the same splits after grouping coordinates in fixed disjoint blocks.
It gives no general replacement of an inverse of a sum by a sum of slices.

## Current assessment

[Selected decision](#decision-reviewed-slice-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:23 |
| status | open |
| reason | The array estimates and their logarithmic and moment consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), all transfers, fixed matrix sizes and the inverse interpretation. |
| argument | [Argument](#argument) | Projection on the array, one-position and joint counts, integration and matrix extension. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace-preserving affiliated inclusions from the specified group embeddings. |
| dependency | [C581](Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace) | Method of (9)–(10) with the estimates reproved here for columns. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |

### Decision reviewed-slice-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:28 |
| status | proved |
| reason | The per-position and joint projections give the stated bounds. The variable threshold shift has bounded integral loss, leaving coefficient one in (3). The review checks all transfers including the fixed matrix case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), all transfers, fixed matrix sizes and the inverse interpretation. |
| argument | [Argument](#argument) | Projection on the array, one-position and joint counts, integration and matrix extension. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace-preserving affiliated inclusions from the specified group embeddings. |
| dependency | [C581](Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace) | Method of (9)–(10) with the estimates reproved here for columns. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| review | [R1259](../audits/reviews/Yin_R_A1259_v1.md#finding) | Independent check of (1)–(4), overlap and dimension counts, layer integration, uniform consequences and matrix traces. |
