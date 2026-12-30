---
author: Yin
---

# When one phase on two sides has the law of two independent phases

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
[C2470](Yin_C_A2470_v1.md#statement) determines the rank of \(Au-uB\) for torsion-free groups and controls the logarithms when the sum of the shifted ranks is at most one.
Here a condition on closed walks also gives a lower bound for the logarithms above that threshold.
It can hold on a connected graph even when each of the two separate graphs has cycles after the row and column copies are identified.

## Statement

### Two sides of a matrix

Use left convolution over a countable discrete group \(G\), with its regular probability trace summed on matrix diagonals as \(\mathrm t\).
Write \(r(X)\) for trace rank and \(\mu_X(v)\) for the decreasing singular function, extended by zero beyond the rank.
Put
\[
               \Phi_X(a)=\mathrm t\log(I+aX^*X),\qquad a>0 .
\]
In the regular wreath product with lamp group \(\mathbb Z^2\), let \(u,w\) be the two generators at the identity.
Take any \(M\in M_2(\mathcal N(G))\) and put
\[
             D=[\,1\ \ w\,]M\binom{u}{1},\qquad
             T=[\,1\ \ u\,]M\binom{u}{1},\qquad
             r=\min(1,r(M)).
\]
Then
\[
 \Phi_D(a)\ \ge\ \int_0^1\log(1+a\mu_M(v)^2)\,dv-4\log 2,\qquad
 \mu_D(v)\le 2\mu_M(v)\quad(0<v<1).                                  \tag{1}
\]
In particular
\[
   r(D)=r,\qquad
   \int_0^r|\log\mu_D(v)-\log\mu_M(v)|\,dv
                           \le (2+2r)\log2 .                          \tag{2}
\]
Thus the logarithms on positive singular values of \(D\) are integrable exactly when the leading interval of length \(r\) for \(M\) has integrable logarithms.
The same comparison applies uniformly to the integrals of the negative parts in any family, including after truncation at any height.
When \(r(M)>1\), \(D\) is injective with finite logarithm regardless of the bottom of the spectrum of \(M\).

### The closed walk condition

Use a column and a row copy of \(G\).
For \(s\) in the Fourier support of \(M_{ij}\), put an edge from the column \(x\) to the row \(sx\) for each \(x\), labelled \((i,j,s)\).
Keep parallel edges separate.
On any finite closed walk count each traversal with sign \(+1\) in that direction and \(-1\) in reverse.
Use two finitely supported integer functions on \(G\).

* \(p(x)\) counts the signed traversals of edges incident at column \(x\) with \(j=1\).
* \(q(y)\) counts those incident at row \(y\) with \(i=2\).

Consider the condition
\[
            p+q=0\quad\Longrightarrow\quad p=q=0
                       \qquad\text{for every closed walk}.            \tag{3}
\]
If (3) holds, \(T,D\) have identical singular laws, so (1) and (2) hold with \(T\) as well.
Moreover (3) is necessary for equality of laws for **all** bounded matrices with the prescribed supports.
Failure of (3) alone gives no conclusion against a logarithmic bound.

### A difference of two operators

Take \(M=\operatorname{diag}(A,-B)\), so \(T=Au-uB\).
Suppose the two supports \(S_A,S_B\) are nonempty.
For \(X=A,B\) choose \(a_X\in S_X\), write \(H_X=\langle S_X^{-1}S_X\rangle\), and define an additive map on finitely supported integer functions by
\[
       E_X\colon \mathbb Z^{(G)}\longrightarrow
                     \mathbb Z^{(H_X\backslash G)},\qquad
       [x]\longmapsto[H_X x]-[H_X a_X^{-1}x].                          \tag{4}
\]
Here brackets denote point masses.
For \(S=S_A\cup S_B,\ H=\langle S^{-1}S\rangle\) choose \(a_0\in S\).
Then (3) holds exactly when
\[
          a_0\notin H\qquad\text{or}\qquad
                              \ker E_A\cap\ker E_B=0.                  \tag{5}
\]
One can apply the test after subtracting the same scalar from \(A,B\), using the shifted direct sum throughout the comparison.
If a shifted operator vanishes the singular law of the difference is immediate.

In particular, the second test in (5) holds without any restriction on \(B\) if
\(\langle a_A,H_A\rangle=\langle a_A\rangle*H_A\) internally and \(a_A\) has infinite order.
It also holds for
\[
    G=F(b,c)\times\langle z\rangle,\qquad
    S_A=\{z,zb\},\qquad S_B=\{z^2,z^2c\},                              \tag{6}
\]
where \(F(b,c)\) is free on \(b,c\) and \(z\) is infinite cyclic.
Here \(H=G\) and neither \(E_X\) is injective.
With nonzero integral coefficients this gives a torsion-free example of the comparison at \(r(M)=2\).

## Argument

### Both random rows in one positive form

In the Fourier model of [C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons) use independent diagonal Haar phase fields \(U,W\) for \(u,w\).
The trace is the expected sum of the diagonal entries at the identity.
For \(0<\delta\le1,\ h>0\) use the positive form on two input copies
\[
 L=\operatorname{diag}(\delta,1)+
       h[\,1\ \ {-U}\,]^*[\,1\ \ {-U}\,]
       +aM^*[\,1\ \ W\,]^*[\,1\ \ W\,]M .
\]
Apply [C2449 (1)](Yin_C_A2449_v1.md#rows-and-a-variational-bound) to two row types of length two with the deterministic blocks \(\sqrt h I_2,\sqrt a M\).
The minus sign preserves the law and the two types are independent at every site and across sites.
The loss per type is at most \(2\log 2\).
Set \(x=hs\) for the first weight \(s\) and denote the second weight by \(t\).
With \(J_x=\operatorname{diag}(\delta+x,1+x)\), this gives
\[
 \mathrm t\log L-\log h\ \ge\
   \inf_{0<x\le h,\ 0<t\le1}
       \left\{\log\frac{(\delta+x)(1+x)}{xt}
               +\Phi_{M J_x^{-1/2}}(at)\right\}-4\log2 .              \tag{7}
\]
Indeed factoring out \(J_x^{1/2}\) contributes \(\mathrm t\log J_x\).
For this congruence differentiate the trace logarithm of \(J_x^{v/2}YJ_x^{v/2}\) for fixed positive invertible \(Y\) and \(0\le v\le1\).
Cyclicity and the inverse of the positive form give the constant derivative \(\mathrm t\log J_x\).

Put \(\lambda=t/(1+x)\le1\).
Since \(J_x^{1/2}/\sqrt{1+x}\) is contractive, the expression in braces in (7) is at least
\[
     -\log\lambda+\Phi_M(a\lambda)
     \ \ge\ \int_0^1\log(1+a\mu_M(v)^2)\,dv .                          \tag{8}
\]
The contraction comparison is [C2423, singular counts](Yin_C_A2423_v1.md#singular-counts).
For the second inequality discard the integral on \((1,2)\) and use \(1+\lambda y\ge\lambda(1+y)\) on the remaining unit interval.

On the left of (7) make the substitution \((f,g)\mapsto(f+Ug,g)\).
It preserves the trace logarithm by the shear calculation in [C2449](Yin_C_A2449_v1.md#a-phase-between-two-projections).
The first diagonal block is \(hI\) plus a bounded fixed positive operator.
The off-diagonal blocks are independent of \(h\) and the last diagonal block is
\((1+\delta)I+aD^*D\).
Schur elimination now gives
\[
       \lim_{h\to\infty}(\mathrm t\log L-\log h)
                        =\mathrm t\log((1+\delta)I+aD^*D).
\]
In fact the first logarithm after subtraction tends to zero and the Schur complement converges in norm to the last block.
Letting \(\delta\) decrease to zero proves the lower estimate of (1).
The row and column surrounding \(M\) both have norm \(\sqrt2\), giving the other estimate by contraction.

Divide (1) by \(\log a\) and send \(a\) to infinity.
Boundedness gives dominated convergence for the two spectral integrals, yielding \(r(D)\ge r\), while the upper estimate gives the reverse inequality.
On \(0<v<r\) let
\[
              d_a(v)=\tfrac12\log\frac{1+a\mu_D(v)^2}
                                              {1+a\mu_M(v)^2}.
\]
It is at most \(\log2\), and its integral is at least \(-2\log2\) by (1), since both singular functions vanish on the rest of \((0,1)\).
Therefore \(\int_0^r|d_a|\le(2+2r)\log2\).
Fatou's lemma gives (2) without subtracting two infinite integrals.
Both the negative part and its truncations are 1-Lipschitz.
If \(r(M)>1\), \(\mu_M\) is bounded away from zero on \((0,1)\), proving the last assertions about (2).

### Integrating phases on a closed walk

Restrict the rows and columns of either random scalar operator to the same finite set containing the identity.
In the identity entry of the \(l\)-th power of its Gram matrix, expand along the closed walks of length \(2l\) starting at the identity column.
The contribution of a traversal from column to row uses the corresponding coefficient, multiplied by the phase at that column for \(j=1\) and the phase at that row for \(i=2\).
A reverse traversal uses the conjugate.
Hence the phase expectation for \(D\) is the indicator of \(p=q=0\) and for \(T\) is the indicator of \(p+q=0\).
The remaining coefficient factors agree.

Under (3) the expected entries agree on every such finite set.
Along an exhaustion the restricted operators and their adjoints converge strongly with a common norm bound \(2\|M\|\).
Taking the limit and expectation therefore proves equality of all moments of the two squared singular laws.
Polynomial approximation on a compact interval gives equality of the laws.

Conversely, if a walk violates (3), rotate its starting point to a column and translate on the right so that it starts at the identity column.
Choose strictly positive real Fourier coefficients, absolutely summable on the given supports, for all four entries of \(M\).
The difference of the expected entries for \(T\) and \(D\) is a sum of nonnegative contributions.
Once a finite set contains the whole walk, the difference at its length is bounded below by the fixed positive product on the walk.
The difference persists in the limit.
This proves the universal necessity, also for infinite prescribed supports.

### Computing the two kernels

For the diagonal matrix the graph has two colors \(A,B\).
The column vertices in one connected component are \(Hx\), since a pair of successive steps from column to column uses a multiplier in \(S^{-1}S\) and all these pairs are available.
The row vertices there are \(a_0 Hx\).
If \(a_0\notin H\), the two sets of labels do not meet.
Thus \(p+q=0\) already gives \(p=q=0\).

For every closed walk, at each column and at each row the signed counts across both colors sum to zero.
Thus \(p+q=0\) says that the signed column and row totals in color \(A\) are the same function \(n=p=-q\).
The corresponding totals in color \(B\) are both \(-n\).
For a single color \(X\) a finitely supported signed integer assignment on its edges with both totals \(n\) exists precisely if \(E_X n=0\).
Indeed the component with columns \(H_X x\) has rows \(a_X H_X x\).
The condition in (4) equates the sum on these columns to the sum on those rows.
This is necessary.
For sufficiency give the column vertices demands \(n\) and the row vertices demands \(-n\) for the signed outgoing flow.
Route the demands to one vertex in each affected component along finite paths.
Since their sum there is zero, this realizes the required totals.

If \(a_0\in H\), the two label sets of each joint component coincide.
Given a nonzero common kernel vector \(n\), restrict it to a joint component on which it is nonzero.
The vector still satisfies both equalities since every monochromatic component lies within a joint component.
The two assignments with totals \(n,-n\) now give a finite integer circulation on this connected graph.
Orient the occupied edges according to the signs, with multiplicities given by the absolute values.
Successively removing directed cycles exhausts this finite balanced multigraph.
Join the cycles by paths followed also in reverse, which contribute zero signed counts.
This produces a single closed walk with \(p=n,\ q=-n\), violating (3).
Together with necessity of the kernel equations this proves (5).
The common shift assertion follows from \((A-\alpha)u-u(B-\alpha)=Au-uB\) for every scalar \(\alpha\).

### Examples of the kernel test

Write \(a=a_A,\ K=H_A\).
The map \(E_A\) is the signed incidence map of the graph with vertices \(Kx\) and an edge indexed by \(x\) between \(Kx\) and \(Ka^{-1}x\).
When \(\langle a,K\rangle=\langle a\rangle*K\) and \(a\) has infinite order, this graph is a forest.
In fact a walk can be read by multiplying on the left first by an element of \(K\) and then by \(a\) or \(a^{-1}\) at each step.
In a walk without immediate reversals two opposite powers in consecutive steps must have a nonidentity intervening element of \(K\), since otherwise the same indexed edge is traversed twice in opposite directions.
After combining adjacent like powers separated only by identities, the normal form of any nonempty such walk contains a nonzero power of \(a\), so cannot close.
A finite circulation on a forest vanishes by successive removal of leaves.
This gives the first example.

In (6) the subgroups are \(H_A=\langle b\rangle,\ H_B=\langle c\rangle\) and \(H\) also contains \(z=z^{-1}z^2\).
For \(E_A n=0\) the sums on the right cosets of \(\langle b\rangle\) agree along translation by \(z\), since \(z\) is central.
These orbits are infinite and \(n\) is finitely supported, so all these sums vanish.
Conversely vanishing of the sums suffices.
The same reasoning for \(E_B\) uses \(\langle c\rangle\) and \(z^2\).
Each separate kernel thus contains a difference of two point masses.
For a common vector, view \(x\) as an edge from \(\langle b\rangle x\) to \(\langle c\rangle x\), with the two vertex types kept separate.
The zero sums make the vector a circulation.
A cycle without immediate reversals would give a product of alternating nonzero powers of \(b,c\) equal to the identity.
This is impossible by free reduction, so the common kernel is zero.
Each original color after identifying the two copies of \(G\) has a square from its two commuting independent generators.
Finally \(A\) and \(B\) are each a unitary times a binomial in one infinite cyclic generator.
Such a nonzero binomial has kernel zero by the bilateral shift on each cyclic coset, or by the scalar recurrence in both directions.
Hence \(r(M)=2\).
The group in (6) is torsion-free, as is the regular wreath product since both the lamp subgroup and the quotient are torsion-free.

## Current assessment

[Selected decision](#decision-reviewed-closed-walks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regularized and absolute logarithmic bounds, the criterion for equality of laws for all coefficients, the two-kernel test and its examples. |
| argument | [Argument](#argument) | A positive form using both independent rows, phase exponents along closed walks, signed flows and the free reductions. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Variational bound (1) with two independent row types and the trace logarithm under a shear. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier model for regular independent lamps. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Decrease of singular counts under contractions. |
| support | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Earlier rank and logarithmic comparison for one repeated phase and a small sum of ranks. |

### Decision reviewed-closed-walks

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:15 |
| status | proved |
| reason | Both independent rows can be included in a single positive form. The signed walk counts characterize equality of laws for all prescribed coefficients, with the two incidence maps giving the stated diagonal test. I directed the shear citation to the calculation itself as located in R2608. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regularized and absolute logarithmic bounds, the criterion for equality of laws for all coefficients, the two-kernel test and its examples. |
| argument | [Argument](#argument) | A positive form using both independent rows, phase exponents along closed walks, signed flows and the free reductions. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Variational bound (1) with two independent row types and the trace logarithm under a shear. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier model for regular independent lamps. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Decrease of singular counts under contractions. |
| support | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Earlier rank and logarithmic comparison for one repeated phase and a small sum of ranks. |
| review | [R2608](../audits/reviews/Yin_R_A2608_v1.md#finding) | Full isolated independent review of the bounds at every scale and rank, the equality criterion, the incidence calculation and the examples. |
