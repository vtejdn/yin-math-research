---
author: Yin
---

# Recovering determinants when the two orientations have different costs

<a id="statement"></a>
## A bound for the sum of two perturbations

For the [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the two orientations of a type can be tested together at one scale and separately at a smaller scale.
We give a deterministic implication for both tests on the **same** initial matrix.
The determinant can use the sum of the two kinds of perturbations, even when the smaller scale is zero on some orbits.
No relation between the two diagonal squares is needed for this implication.

Use the [spaces and repeated variables](Yin_C_F0654_v1.md#statement) for
\[
        X\in\operatorname{End}(\mathscr V),\qquad
        \mathscr V=\bigoplus_a\mathbb C^{m_a}\otimes\mathscr F_a,
        \qquad \mathcal D(F)=\bigoplus_a I_{m_a}\otimes F_a .
\]
There are finitely many types with fixed positive multiplicities.
Each orbit is an unconstrained singleton, a singleton with sign \(\tau=\pm1\), or a pair \(a,c\) with the same physical space and possibly different multiplicities.
Let \(U_a\subset\mathscr F_a\) be conjugation invariant, with \(U_a=U_c\) in each pair.
Write \(I_a(u)\) for the matrix of the \(m_a\) columns \(e_j\otimes u\) at type \(a\), extended by zero to the other types.
Set \(E_a(u,w)=I_a(u)I_a(w)^{\mathsf T}\).
Fix \(0\le\varepsilon_o\le1\) separately for each orbit \(o\).
In the following table use every indicated insertion \(V=\rho S(u,w)\), with \(u,w\) in the physical unit ball of its orbit.
\[
\begin{array}{c|c|c}
 o & S(u,w) & \rho\\ \hline
 a\ \text{unconstrained} & E_a(u,w) &1\\
 a\ \text{of sign }\tau & E_a(u,w)+\tau E_a(w,u) &1\\
 a,c\ \text{paired} & E_a(u,w)+E_c(w,u) &1\\
 \text{any }o,\ a\in o & E_a(u,w) &\varepsilon_o
\end{array}                                                    \tag{1}
\]
The last line is redundant on an unconstrained singleton.
A list of insertions is allowed if all endpoints belong to their \(U_a\)'s with at most one exception in the entire list.
In particular either endpoint can be the exception in a single insertion.

For unit-ball column variables \(\xi=(x_i)\) on the initial physical spaces use complex polynomials \(p_X(\xi)\) in the evaluations \(x_i^{\mathsf T}X_{a\delta,c\gamma}x_l\) of compatible dimensions.
One variable may occur as both a row and a column, including on different members of a pair.
The norm \(\|p\|_X=\max_\xi |p_X(\xi)|\) respects those identifications and uses the whole initial balls.
Use the [commuting derivatives](Yin_C_F0650_v1.md#derivatives) obtained by substituting \(X[\sum_i t_iV_i]\), where \(X[B]=X(I-BX)^{-1}\), and differentiating once in each \(t_i\) at zero.
Thus \(\partial_V X=XVX\), and all endpoints and weights are held fixed.

For each fixed integer \(b\ge1\) there is a fixed finite list of these polynomial forms with the following property.
Assume for \(H\ge1\) and each form on the list that
\[
           \max_\xi|\partial_V p_X(\xi)|\le H\|p\|_X                 \tag{2}
\]
for every allowed single insertion (1), including the cases \(\|p\|_X=0\).
Suppose also that
\[
          \dim\ker X<\min_a\dim\mathscr F_a,\qquad
          \operatorname{rank}X\ge 2\max_a m_a .                     \tag{3}
\]
For \(A\ge1\) consider all tuples of supported matrices \(F_a=\pi_{U_a}F_a\pi_{U_a}\) satisfying
\[
\begin{aligned}
     &\operatorname{rank}F_a\le b,\qquad \|F_a\|\le A,\\
     &\|F_a-\tau F_a^{\mathsf T}\|\le 2A\varepsilon_o
                      &&\text{on a signed singleton},\\
     &\|F_c-F_a^{\mathsf T}\|\le 2A\varepsilon_o
                      &&\text{on a pair}.
\end{aligned}                                                     \tag{4}
\]
Then
\[
                  \max_F|\det(I+\mathcal D(F)X)|\le C(AH)^C .        \tag{5}
\]
The list, its degrees, its complex coefficients and \(C\) depend only on \(b\), the types, multiplicities and pattern of constraints.
In particular they are independent of all the \(\varepsilon_o\).
With no types the determinant is one.

If \(F=F_{\rm good}+F_{\rm small}\) with each summand of rank at most \(b_0\) per type, the good part obeying the exact constraints with norm at most \(L\ge1\) and the other of norm at most \(L\varepsilon_o\) per member, take \(A=2L\) and \(b=2b_0\) for the supported sum.
When the rank bound is known directly on the sum, (4) needs no separate rank bound on either summand.

<a id="argument"></a>
<a id="mixed"></a>
## Keeping the weights outside the minors

For each fixed form \(p\) and fixed order \(j\ge1\), a finite list in (2) implies
\[
       \max_\xi|\partial_{V_1}\cdots\partial_{V_j}p_X(\xi)|
                       \le C H^C\|p\|_X                              \tag{6}
\]
for every allowed list, mixing all the lines of (1).
We verify the changes to the [induction with shared variables](Yin_C_F0654_v1.md#argument).
Order one is (2).
At order \(j+1\) with \(j\ge1\), put a fully restricted insertion \(\rho S(u,w)\) first and denote the other insertions by \(V_1,\ldots,V_j\).
Form the **unweighted** bilinear function
\[
       L_\xi(v,y)=\partial_{S(v,y)}p_X(\xi),\qquad
       d_i=\det[L_\xi(v_k,y_l)]_{1\le k,l\le i},\qquad d_0=1 .
\]
The new variables \(v_k,y_l\) are independent unit-ball columns and \(\xi\) is shared throughout the determinant.
The [rank bound for one insertion](Yin_C_F0650_v1.md#rank) applies since each differentiated evaluation has at most \(2\sum_a m_a\) terms, each a product of one linear form in each endpoint, including when their roles are exchanged.
Take \(R\) to be \(2\sum_a m_a\) times the number of scalar evaluations in \(p\).
Then \(L_\xi\) has rank at most \(R\), and the \(d_i\) through \(R+1\) are forms of the prescribed kind with fixed coefficients.
Use the induction lists through order \(j\) for \(p\) and for all these \(d_i\), for each possible \(S\).
No first derivative estimate for the unweighted individual direction on a constrained orbit is being assumed.

Let \(r\) be the maximum rank over \(\xi\) at the initial \(X\).
Use the [simultaneous polynomial choice](Yin_C_F0650_v1.md#argument) for \(d_1,\ldots,d_r\) and the target \(\rho\,\partial_{V_1}\cdots\partial_{V_j}L_\xi(u,w)\) at the specified endpoints.
It suffices to bound the target at this choice, where \(|d_i|\ge c\|d_i\|_X>0\) for \(1\le i\le r\).
In the ring \(\mathbb C[t_1,\ldots,t_j]/(t_1^2,\ldots,t_j^2)\) use the substitution \(X[\sum_l t_l V_l]\).
All bordered minors of order \(r+1\) vanish there by (6) at the lower orders for \(d_{r+1}\) of zero norm.
This already settles \(r=0\).
For \(r>0\) the [elimination formula](Yin_C_F0650_v1.md#pivots) gives
\[
      \rho L_\xi(u,w)=\sum_{i=1}^r\rho\,\lambda_i P_i(u) Q_i(w),
      \qquad \lambda_i=d_i/d_{i-1},\quad
      P_i(u)=d_i[u]/d_i,\quad Q_i(w)=d_i[w]/d_i .
\]
Here \(d_i[u]\) replaces the last row argument and \(d_i[w]\) the last column argument.
All coefficients of \(P_i,Q_i,\lambda_i/\lambda_i(0)\) and \(\lambda_i(0)/\lambda_i\) are bounded by \(C H^C\) by the lower orders for the minors, normalization by their constant terms and the finite geometric series.

For a subset \(J\) of at most \(j-1\) remaining indices, all fully restricted, write \(\partial_J\) for the corresponding derivative at zero.
The [cofactor argument](Yin_C_F0650_v1.md#restriction) gives
\[
       \rho\,|\lambda_i(0)|\big(|\partial_J P_i(u)|
                           +|\partial_J Q_i(w)|\big)
                         \le C H^C\|p\|_X .                           \tag{7}
\]
Indeed expand \(\rho\lambda_i P_i(u)\) on the replaced row.
Each entry \(\rho L_\xi(u,y_l)\) is a derivative in an actual direction from (1), with only \(y_l\) possibly unrestricted.
Every derivative on that entry from \(J\) uses at most \(j\) insertions in total, so the lower orders for \(p\) apply.
The signed cofactors divided by \(d_{i-1}\) have bounded coefficients by the minor estimates.
Multiplication by \(\lambda_i(0)/\lambda_i\) yields the row estimate, and expansion on the replaced column uses \(\rho L_\xi(v_k,w)\) for the other estimate.
Among the disjoint sets of derivatives falling on \(P_i\) and \(Q_i\), at least one qualifies for (7).
If one set contains all \(j\) indices the other is empty, and otherwise at most one set contains an exceptional endpoint.
Apply (7) to the qualifying factor and the normalized estimates to the others.
This proves (6) with no division by a weight and no absolute lower bound on any pivot.

<a id="test"></a>
## Completing the rows and columns of the test

For each \(S\) in (1) write
\[
          S(u,w)=I_a(u)I_a(w)^{\mathsf T}
                         +\eta I_c(w)I_c(u)^{\mathsf T}.
\]
Use \(c=a,\ \eta=\tau\) in the signed case and \(\eta=1\) for distinct partners.
For an individual insertion omit the second term.
Write \(r=m_a\), and let \(s=m_c\) for the second term or \(s=0\) if absent.
In the [two-sided determinant variation](Yin_C_F0654_v1.md#determinants) keep only the required appearances of \(u\) and complete the remaining rows and columns freely.
Specifically take
\[
       R'=[I_a(u),Y],\qquad L^{\mathsf T}=[W,I_c(u)],\qquad
       p_X(u,Y,W)=\det(LXR') ,                                       \tag{8}
\]
where \(Y,W\) have respectively \(s,r\) columns in \(\mathscr V\), and the last group in \(L^{\mathsf T}\) has width \(s\).
Every physical component in each of these free columns is a separate unit-ball variable.
Expanding the full pairings into copy blocks makes (8) one of the specified forms.

We prove \(\|p\|_X>0\) from (3).
For some \(u\), \(XI_a(u)\) has rank \(r\).
Otherwise for every coordinate vector \(e_i\) on \(\mathscr F_a\) there is a nonzero \(v_i\in\mathbb C^r\) with \(v_i\otimes e_i\in\ker X\).
These vectors are independent across the coordinates, violating (3).
The same argument for \(X^{\mathsf T}\) gives rank \(s\) for \(I_c(u)^{\mathsf T}X\) at some \(u\) when \(s>0\).
The product of the corresponding nonzero minor polynomials is nonzero, so one \(u\) in the unit ball realizes both ranks, interpreting the empty minor as one.

On \(\mathcal R=\operatorname{ran}X\) the map \(T=I_c(u)^{\mathsf T}|_{\mathcal R}\) is onto \(\mathbb C^s\), with the zero target allowed.
Let \(\mathcal A=\operatorname{ran}(XI_a(u))\).
Choose in \(\mathcal R\) lifts of a basis of \(\mathbb C^s/T\mathcal A\) under \(v\mapsto Tv+T\mathcal A\).
They extend a basis of \(\mathcal A\) to an independent list because a relation modulo \(\mathcal A\) would give a relation in the quotient.
Complete that list in \(\mathcal R\) to length \(r+s\) using (3), and take as \(Y\) preimages under \(X\) of the \(s\) extra vectors.
On the span of this list \(T\) has rank \(s\).
Choose the \(r\) rows of \(W^{\mathsf T}\) to complete the rows of \(T\) to a basis of the dual of this span and extend them to \(\mathscr V\).
Then \(LXR'\) is invertible, and rescaling each free column by a nonzero scalar puts all its components in the balls while preserving invertibility.
This proves the required positivity even when the partner squares have no transpose relation.

Write \(S=R'P+QL\), with \(P\) having first \(r\) rows \(I_a(w)^{\mathsf T}\) and all others zero, and \(Q\) having last \(s\) columns \(\eta I_c(w)\) and all others zero.
When \(s=0\) take \(Q=0\).
Modulo \(t^2\), for \(V=\rho S(u,w)\),
\[
       LX[tV]R'=(I+t\rho LXQ)(LXR')(I+t\rho PXR').
\]
Taking determinants and cycling the two traces gives
\[
                    \partial_V p_X=p_X\,\operatorname{Tr}(VX) .       \tag{9}
\]
The identity holds even when this particular evaluation of (8) vanishes.
The same \(u\) in (8) and in both terms of the direction is essential.

<a id="powers"></a>
## Power traces of the sum

Put \(D=\mathcal D(F)\) and \(N=b\sum_a m_a\).
Use (6) for the tests (8) through order \(N\).
To decompose \(F\), keep it unchanged on an unconstrained singleton, replace it by \((F_a+\tau F_a^{\mathsf T})/2\) on a signed singleton and use \((F_a+F_c^{\mathsf T})/2\) and its transpose on a pair.
The resulting tuple satisfies the exact constraints and has norm at most \(A\) per member.
The remainder has norm at most \(A\varepsilon_o\) per member by (4).
Both tuples are supported on the retained spaces and have ranks at most \(2b\) per member.
Use singular decompositions on the first member of each pair for the exact part, on each singleton for that part and on each member separately for the remainder.
For a signed singleton average each summand of the exact part with its signed transpose.
The conjugate of each right singular vector for a nonzero singular value is retained by conjugation invariance.
Thus \(D\) is a sum of boundedly many fully restricted terms \(\alpha S(u,w)\) from (1) with \(|\alpha|\le A\rho\).
By multilinearity the modulus of any mixed derivative using such terms is bounded by \(A\) per term times its modulus with coefficients \(\rho\), also for zero weights.

For each line in (1), for \(V=\rho S(u,w)\) with \(w\) restricted and \(u\) free, we claim
\[
          \max_{u,w}\big|\operatorname{Tr}(V\partial_D^k X)\big|
                 \le C(AH)^C,\qquad 0\le k<N .                        \tag{10}
\]
At \(X[tD]\) differentiate (9) \(k\) times at zero.
By commutation, the decomposition of \(D\) and (6), the left side has modulus at most \(C(AH)^C\|p\|_X\), uniformly even when the endpoint \(u\) is chosen equal to the variable in (8).
On the right all terms with fewer than \(k\) derivatives on the trace satisfy this bound by induction and (6).
At \(k=0\) there are no such terms.
This leaves the same bound on \(p_X(u,Y,W)\operatorname{Tr}(V\partial_D^k X)\).
For fixed \(w\) use the simultaneous polynomial choice in \(u,Y,W\) on the two factors.
Canceling the positive norm of (8) proves (10) without any quantitative estimate from below.

For \(1\le l\le N\) the expansion of \(X[tD]\) gives
\[
           \operatorname{Tr}((DX)^l)
             =\frac{\operatorname{Tr}(D\,\partial_D^{l-1} X)}{(l-1)!}.
\]
Expand only the outside \(D\) on the right and use (10) with \(|\alpha|\le A\rho\).
All these power traces are bounded by \(C(AH)^C\).
The [coefficient recurrence](Yin_C_F0650_v1.md#trace) bounds the coefficients of \(\det(I+tDX)\) through degree \(N\), and the higher ones vanish by the rank bound on \(D\).
This proves (5) for the sum, including all interactions between the two kinds of perturbations.

Both rank and norm restrictions matter.
For a symmetric singleton of multiplicity one with \(X=I_n\), \(U=\mathbb C^n\) and \(\varepsilon_o=0\), (2) holds with a constant depending only on the maximal polynomial degree for any fixed list.
Indeed every direction in (1) is symmetric with norm at most two, and replacing each probe \(x\) by \((I+tV/2)x\) gives the same variation to first order.
On \(|t|=1\) the probes have norm at most two, so the resulting polynomial is bounded by \(2^d\|p\|_X\) for total probe degree at most \(d\), by the one-variable maximum principle on simultaneous dilations.
The first coefficient has the same bound.
Yet \(F=I_n\) gives determinant \(2^n\), and \(F=e^n e_1 e_1^{\mathsf T}\) gives \(1+e^n\).

<a id="arrays"></a>
## What is needed on the arrays

For \(R=D_{\rm out}-C Q^\dagger B\) use the [changed completed pencil and flag](Yin_C_F0628_v1.md#statement) at a regular nonsingular level.
Let \(Z\) be the compression of \(A_0^{-1}\) to the nonconstant copies after a common exclusion of \(o(n)\) site dimensions containing the kernel and cokernel images as there.
Assume \(J^{\mathsf T}XJ=Z\) for common real isometries assembled in \(J\), using the same isometry on both sides, on all copies of a type and on both members of each pair.
The initial and retained physical dimensions are each \(p_a(n-o(n))\).
Take \(U_a\) to be the retained range on that type.

Then (3) follows directly from triangularity and the size of the exclusions.
In the full changed pencil, isolate the \(h=o(n)\) excluded axes over all copies including constant types by replacing their rows and columns with those of the identity.
This costs rank at most \(2h\), so the remaining block has nullity at most \(2h\).
It is upper triangular in the flag since [the completion vanishes on the remaining axes](Yin_C_F0628_v1.md#polynomial).
Each diagonal block has nullity at most that of the remaining block.
Indeed, on the prefix ending in that block allow arbitrary earlier inputs and a last input in its diagonal kernel, with later inputs zero.
Only the earlier equations remain, as many as the earlier input coordinates.
This leaves a kernel of dimension at least that of the diagonal kernel.
Fill the singular directions of each diagonal square to make it invertible, identically on repeated copies of a type, at total additional rank \(O(h)\) since the flag length is fixed.
The inverse of the resulting matrix differs from the original \(A_0^{-1}\) by rank \(O(h)\) by the inverse difference formula.
Its new compression to the nonconstant copies is triangular with invertible diagonal blocks, even when these copies are interleaved with constant ones.
Hence \(\dim\ker Z=O(h)\), and \(\operatorname{rank}X\ge\operatorname{rank}Z\) gives \(\dim\ker X=o(n)\), proving (3) eventually.

The additional hypothesis is (2) for the single finite list on this \(X\), with the [shared probe convention](Yin_C_F0655_v1.md#polynomials) even for the weighted individual directions.
Separate estimates with the row and column variables made independent can have a larger norm on the right.
The list is fixed before the exclusions, levels and weights are known.
The estimates persist on taking a further common real compression of the allowed endpoints because the norms still use all initial probes.
On a constrained orbit it suffices to test the weighted individual directions with \(w\) restricted on every member if the joint direction is controlled with either endpoint restricted.
For \(u\) restricted, subtract the weighted reversed summand from the weighted joint insertion, using (1) and the triangle inequality at cost at most \(2H\).
On an unconstrained singleton use both endpoint choices directly.

For a final perturbation \(D_0\), \(D=JD_0J^{\mathsf T}\) preserves the bounds and constraints in (4), and \(\det(I+DX)=\det(I+D_0Z)\) by triangularity relative to the range of \(J\).
If \(\log A+\log H=o(n)\) outside sets of area tending to zero on bounded disks simultaneously on regular sheets, (5) bounds the logarithm of the maximum there by \(o(n)\), with lower bound zero from the zero perturbation.
This conclusion holds in the same pathwise or probabilistic sense as the hypotheses.
It does not establish the directional estimates for nearly signed arrays or compare their logarithmic potentials to this weighted maximum.

<a id="original"></a>
## If the original paired tests have already been selected

The [original testing determinants (6)](Yin_C_F0654_v1.md#determinants) also retain positive norm in the preceding triangular setting.
Write \(Z_0\) for the triangular compression after filling the diagonal squares and \(B_a\) for its invertible diagonal on type \(a\).
On the one or two relevant types intersect the kernels of \(Z-Z_0\) restricted to each input copy, identifying the physical spaces of a pair.
The common subspace has codimension \(O(h)\), so each bilinear form \(B_a\) restricted to it on both arguments has rank at least its order minus \(O(h)\), eventually at least three.
For \(u,y\) in this subspace use \(Z_0\) in the test and order the blocks by the flag as in [the exact case](Yin_C_F0654_v1.md#nonzero).
In a pair the factors \(y^{\mathsf T}B_a u\) and \(u^{\mathsf T}B_c y\) are nonzero polynomials and therefore have a nonzero product even when they differ.
For an unconstrained type use just the first factor.

For a signed singleton write its restricted bilinear form as \(S+K\) with \(S\) symmetric and \(K\) alternating.
Its two-dimensional determinant is
\[
               S(u,u)S(y,y)-S(u,y)^2+K(u,y)^2 .
\]
If \(S\) has rank at least three, choose \(u\) with \(S(u,u)\ne0\).
The first two terms as a quadratic form in \(y\) have rank \(\operatorname{rank}S-1\) by splitting off the line of \(u\) for \(S\), so the last square cannot cancel them.
Otherwise some \(u\) in the radical of \(S\) has \(K(u,\cdot)\ne0\), since the full form has rank at least three.
Only the last square then remains.
In every case rescaling the chosen arguments and lifting by the common real isometries gives positive norm on the initial balls.

## Current assessment

[Selected decision](#decision-mixed-reviewed)

## Assessment history

### Decision mixed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:46 |
| status | open |
| reason | A determinant with freely completed rows and columns detects the traces of a sum of perturbations at their respective scales. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both weights](#statement) | Determinant estimate for all fixed ranks from one list of first derivatives, with identified probe groups. |
| argument | [Mixed derivatives](#argument) | Whole proof for mixed insertions and applications. |
| support | [Free completion](#test) | Nonvanishing of (8) under rank bounds alone and the derivative identity. |
| support | [Trace powers](#powers) | Trace estimates of the sum and the need for the rank and norm restrictions. |
| support | [Compression](#arrays) | Application to the initial inverse with a common real compression. |
| support | [Original tests](#original) | Alternative proof of positive norm on a triangular comparison without exact transpose symmetry. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Determinant comparison on singular evaluations. |
| dependency | [spaces and repeated variables](Yin_C_F0654_v1.md#statement) | Common variables and transposed insertions. |
| dependency | [commuting derivatives](Yin_C_F0650_v1.md#derivatives) | Translation by resolvents and commutation of derivatives. |
| dependency | [induction with shared variables](Yin_C_F0654_v1.md#argument) | The mixed induction in the presence of variable identifications. |
| dependency | [rank bound for one insertion](Yin_C_F0650_v1.md#rank) | Rank bound on the derivative as a function of its two vector arguments. |
| dependency | [simultaneous polynomial choice](Yin_C_F0650_v1.md#argument) | Shared choices near the separate polynomial maxima. |
| dependency | [elimination formula](Yin_C_F0650_v1.md#pivots) | Elimination by normalized pivot minors in the square-free Taylor ring. |
| dependency | [cofactor argument](Yin_C_F0650_v1.md#restriction) | Using a lower derivative with at most one unrestricted endpoint. |
| dependency | [original testing determinants (6)](Yin_C_F0654_v1.md#determinants) | Determinants differentiated on both sides and the earlier choices. |
| dependency | [coefficient recurrence](Yin_C_F0650_v1.md#trace) | Newton recurrence up to the bound on rank. |
| dependency | [changed completed pencil and flag](Yin_C_F0628_v1.md#statement) | Initial and completed squares with nonconstant factors. |
| dependency | [the completion vanishes on the remaining axes](Yin_C_F0628_v1.md#polynomial) | Remaining diagonal equations and the exceptional axes. |
| dependency | [shared probe convention](Yin_C_F0655_v1.md#polynomials) | Shared probes for both roles even on the individual weighted directions. |
| dependency | [the exact case](Yin_C_F0654_v1.md#nonzero) | Reducing the earlier test to its diagonal blocks after the low-rank repair. |

### Decision mixed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:51 |
| status | proved |
| reason | The independent review verifies the mixed induction with weights outside the minors, both nonvanishing tests and the power traces of the sum at every fixed rank bound, including weights equal to zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both weights](#statement) | Determinant estimate for all fixed ranks from one list of first derivatives, with identified probe groups. |
| argument | [Mixed derivatives](#argument) | Whole proof for mixed insertions and applications. |
| support | [Free completion](#test) | Nonvanishing of (8) under rank bounds alone and the derivative identity. |
| support | [Trace powers](#powers) | Trace estimates of the sum and the need for the rank and norm restrictions. |
| support | [Compression](#arrays) | Application to the initial inverse with a common real compression. |
| support | [Original tests](#original) | Alternative proof of positive norm on a triangular comparison without exact transpose symmetry. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Determinant comparison on singular evaluations. |
| dependency | [spaces and repeated variables](Yin_C_F0654_v1.md#statement) | Common variables and transposed insertions. |
| dependency | [commuting derivatives](Yin_C_F0650_v1.md#derivatives) | Translation by resolvents and commutation of derivatives. |
| dependency | [induction with shared variables](Yin_C_F0654_v1.md#argument) | The mixed induction in the presence of variable identifications. |
| dependency | [rank bound for one insertion](Yin_C_F0650_v1.md#rank) | Rank bound on the derivative as a function of its two vector arguments. |
| dependency | [simultaneous polynomial choice](Yin_C_F0650_v1.md#argument) | Shared choices near the separate polynomial maxima. |
| dependency | [elimination formula](Yin_C_F0650_v1.md#pivots) | Elimination by normalized pivot minors in the square-free Taylor ring. |
| dependency | [cofactor argument](Yin_C_F0650_v1.md#restriction) | Using a lower derivative with at most one unrestricted endpoint. |
| dependency | [original testing determinants (6)](Yin_C_F0654_v1.md#determinants) | Determinants differentiated on both sides and the earlier choices. |
| dependency | [coefficient recurrence](Yin_C_F0650_v1.md#trace) | Newton recurrence up to the bound on rank. |
| dependency | [changed completed pencil and flag](Yin_C_F0628_v1.md#statement) | Initial and completed squares with nonconstant factors. |
| dependency | [the completion vanishes on the remaining axes](Yin_C_F0628_v1.md#polynomial) | Remaining diagonal equations and the exceptional axes. |
| dependency | [shared probe convention](Yin_C_F0655_v1.md#polynomials) | Shared probes for both roles even on the individual weighted directions. |
| dependency | [the exact case](Yin_C_F0654_v1.md#nonzero) | Reducing the earlier test to its diagonal blocks after the low-rank repair. |
| review | [Independent review](../audits/reviews/Yin_R_F0671_v1.md#finding) | Independent review of the determinant bound from first variations of different weights on one initial matrix. |
