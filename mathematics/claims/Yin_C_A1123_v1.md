---
author: Yin
---
# Conditioning by intersections commutes with finite-dimensional unitary twists

The optimal cuts for a twist descend to the rank closure even when the group has torsion and the ranks have no common denominator.
This works in the other direction as well.
For an arbitrary positive integrable operator, conditioning it on the rank closure and twisting give the same answer in either order.
On subgroups separated by fixed vectors this reduces agreement of filtrations to one intersection in the original group.

I developed this extension of [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) for Yin on 21 December 2026 UTC for [the graph problem](../strategies/Yin_S_A0002.md#route) in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), using the conditional spectral projections of [A0009](Yin_C_A0984_v1.md#conditional-spectral-projections).

## Statement

### Two orders of conditioning

Let \(G\) be any discrete group, \(M=\mathcal N(G)\) with group trace \(\tau\) and \(U=L^0(M)\).
Use the sum \(\mathrm t\) of \(\tau\) on the diagonal of matrices and write \(\dim\) for the corresponding dimension of projections, \(\operatorname{rk}\) for the dimension of an image on affiliated columns, and \(\operatorname{lp}\) for its projection.
Let \(B\subseteq U\) be a unital complex \(*\)-regular subalgebra closed for rank distance.
For each finite-dimensional unitary representation \(V\) of \(G\) write
\[
                        \Phi_V(g)=\rho_V(g)\otimes g
\]
for the normal twist, extended to affiliated matrices.
Assume its entries lie in \(B\) on \(B\), for all such \(V\).
In particular one can take
\[
             B=E_G=\overline{R_G}^{\,\operatorname{rk}},
\]
where \(R_G\) is the \(*\)-regular closure of \(\mathbb C G\) in \(U\).
Fix a twist \(\Phi=\Phi_V\) of dimension \(r\ge1\).

* Let \(H\) be a projection in \(M_a(B)\), \(X\) a projection over \(B\) with \(X\le\Phi(H)\).
  At each \(t\in\mathbb R\) both the smallest and the largest maximizers of
  \[
               t\dim p-\operatorname{rk}(\Phi(p)X)
                       \qquad(p\le H\text{ over }M)                 \tag{1}
  \]
  are over \(B\).
* For a positive integrable affiliated matrix \(Y\) of size \(a\), write \(W^B_t(Y)\) for the largest maximizing projection in
  \[
   a^B_Y(t)=\max_{W\text{ over }B}
             \{m_Y(W)-t\dim W\},\qquad
   m_Y(W)=\int_0^\infty \dim(W\wedge 1_{(s,\infty)}(Y))\,ds
                          \quad(t>0).
  \]
  Let \(D_B(Y)\) be the conditional operator of [C984](Yin_C_A0984_v1.md#conditional-spectral-projections) with these projections as its closed upper cuts.
  Then
  \[
  \boxed{\quad
       W^B_t(\Phi(Y))=\Phi(W^B_t(Y)),\qquad
       D_B(\Phi(Y))=\Phi(D_B(Y)),\qquad
       a^B_{\Phi(Y)}(t)=r a^B_Y(t).
       \quad}                                                       \tag{2}
  \]
  The projection identity also holds for the smallest maximizers.

### Subgroups separated by fixed vectors

For \(J\le G\) put \(U_J=L^0(\mathcal N(J))\) and define
\[
    J'=\{g\in G:\rho_V(g)\xi=\xi
             \text{ for every finite-dimensional unitary }V
                         \text{ and every }\xi\in V^J\}.
\]
If \(Y\) in (2) is over \(U_J\), all the displayed cuts \(W^B_t(Y)\) are over \(B\cap U_{J'}\), and \(D_B(Y)\) is over \(U_{J'}\).

In particular, when \(J'=J\),
\[
 \boxed{\quad
      \text{the filtrations for }J\le G\text{ agree}
          \quad\Longleftrightarrow\quad E_G\cap U_J=E_J .
       \quad}                                                       \tag{3}
\]
Here agreement means [C417 (1)](Yin_C_A0417_v1.md#comparing-two-projection-lattices) for every finite matrix projection over \(\mathcal N(J)\).
The test on the right uses the original group, dispensing with the countable amalgam in C417.
When it holds, the two conditional operators in (2) for \(E_J,E_G\) agree on every positive integrable matrix over \(U_J\).

Thus for a connected graph of groups it suffices to check these fixed vector and intersection conditions separately at each incidence.
One then has the graph conclusions of [C417, part 2](Yin_C_A0417_v1.md#conclusions).
In particular if each edge regular closure is rank closed, the additive group of complex group matrix nullities is the sum of those for the vertices, and equality of division and regular closures at the vertices implies that equality on the graph group.
The intersection in (3) remains a condition to prove.

## Argument

### A lower bound after removing a small subspace

We use the [complete lattice and module operations of C417](Yin_C_A0417_v1.md#operations-and-limits).
The same argument applies to \(B\), since finite matrix relative inverses are over the \(*\)-regular ring and monotone limits of projections converge in rank.
The [unitary conjugation formula of C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) proves normality of each twist, multiplication of traces and ranks by the representation dimension and preservation of relative inverses, independently of any division hypothesis.
Thus \(R_G\) and \(E_G\) satisfy the twist assumption, by first starting on the group algebra and then using rank continuity.
Tensor products, permutations of representation positions and scalar intertwiners are respected by these actions, first on group elements, then by normality and bounded fractions.

Fix \(0\ne p\le H\) over \(M\).
Write \(H_0\le H\) for the smallest projection over \(B\) containing \(p\).
For \(0<\lambda<1\) take the largest maximizing \(Q_\lambda\le H_0\) over \(B\) of
\[
               \dim((H_0-p)\wedge Q)- (1-\lambda)\dim Q .
\]
By the [complete lattice maximization in C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) the \(Q_\lambda\) decrease as \(\lambda\downarrow0\).
Their limit lies under \(H_0-p\) since the maximum is nonnegative.
It is over \(B\), so is zero by minimality of \(H_0\).
Set \(H_\lambda=H_0-Q_\lambda\).
Comparison with \(Q_\lambda+L\) gives
\[
       \operatorname{rk}(p L)\ge\lambda\dim L
                   \quad(L\le H_\lambda\text{ over }B),\qquad
                     H_\lambda\uparrow H_0 .                       \tag{4}
\]
Indeed the gain in intersection dimension is at least \(\dim((H_0-p)\wedge L)\).

For a unitary representation \(A\) of dimension \(b\) and a projection \(W\le\Phi_A(H_\lambda)\) over \(B\), apply the twist by \(A^*\), the dual representation.
Contract the two representation positions by the evaluation row \(C\).
Let \(L\) be the image projection of \(C\Phi_{A^*}(W)\).
It lies over \(B\) under \(H_\lambda\) by intertwining.
One has
\[
            W\le\Phi_A(L),\qquad
            \lambda\dim L\le\operatorname{rk}(pL)
                     \le b\operatorname{rk}(\Phi_A(p) W).
\]
For the inclusion, twist \((1-L)C\Phi_{A^*}(W)=0\) by \(A\), then insert the invariant column \(\sum_j e_j^*\otimes e_j\) on the two added positions, using a basis and its dual.
The double twist of \(W\) on these positions takes this column to the same column times \(W\).
Contraction of the first two positions then leaves \((1-\Phi_A(L))W=0\).
The rank inequality follows from (4) and \(p C=C\Phi_{A^*}(\Phi_A(p))\).
Consequently
\[
                       \operatorname{rk}(\Phi_A(p)W)
                              \ge \lambda b^{-2}\dim W.             \tag{5}
\]

Put \(U_k=V^{\otimes k}\) and \(M_k=\binom{k+r^2-1}{r^2-1}\).
As in [C1120 (5)](Yin_C_A1120_v1.md#a-polynomial-lower-bound-for-tensor-powers), \(U_k\) is an orthogonal sum of invariant spaces of dimensions at most \(M_k\), by the monomial count for the orbit of each tensor basis vector.
For any number of copies of \(\Phi_{U_k}(H_\lambda)\) and any subspace \(W\) over \(B\) inside these copies we get
\[
          \operatorname{rk}(\Phi_{U_k}(p)W)
                              \ge \lambda M_k^{-2}\dim W,           \tag{6}
\]
with diagonal copies understood.
Filter the input by requiring successive summand coordinates to vanish.
Its dimension is the sum of the dimensions of the successive coordinate images, all over \(B\) by regularity.
The corresponding output coordinate images contain the images of these input spaces under the diagonal action.
Apply (5) on each summand and sum.

### Transfer without a positive lower bound for all nonzero ranks

Write \(u(p)=\operatorname{rk}(\Phi(p)X)\).
Suppose \(u(e)\ge t\dim e\) on all \(B\)-projections \(e\le H\), yet this fails over \(M\).
Then \(0<t\le r\).
Choose \(0<c<t\) with a strict violation still at \(c\), and take \(p\) maximizing (1) at \(c\) over \(M\).
In particular \(p\ne0\).
Use \(H_0,H_\lambda\) from (4).
Since \(u(H_0)\ge t\dim H_0\), for some \(c<t'<t\) and fixed sufficiently small \(\lambda>0\) the space
\[
           Y=\operatorname{lp}(\Phi(H_0)X)\wedge\Phi(H_\lambda)
           \qquad\text{satisfies}\qquad
           \dim Y\ge t'\dim H_\lambda,\quad \dim H_\lambda>0.        \tag{7}
\]
Indeed the loss from the intersection is at most \(r\dim(H_0-H_\lambda)\).
This intersection permits use of (6) at fixed \(\lambda\), while keeping \(\Phi(p)Y\) inside the original image of \(\Phi(p)X\).

Here are the other details of the [substitution argument of C1120](Yin_C_A1120_v1.md#transfer-of-a-lower-rank-inequality) in this setting.
Put \(Z^0=\operatorname{lp}(\Phi(p)X)\).
For \(q\le p\) maximality at \(c\) gives
\[
             \dim(Z^0\wedge\Phi(q))
                       =u(p)-u(p-q)\le c\dim q .
\]
Thus for the space \(Z^0\) over the corner \(p\), the optimal operator of [C1106](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) has spectrum at most \(c\).
Indeed the full projection \(p\) maximizes (1) there at \(c\).
Normalize both traces by \(\dim p\) for this use of C1106.
For a fixed integer \(s>2(r^2-1)\) and each \(k\) take a bounded invertible \(b\in pM_a(M)p\) on this corner with
\[
     Z=\operatorname{lp}(\Phi(b)Z^0),\qquad z=T(Z)/r,\qquad
                       \mathrm t((z-c/r)_+)<k^{-s},
\]
using C1106 for the convex positive part with arbitrarily small error and returning to the original trace.
Here \(T\) is the trace adjoint of the twist, which restricts to the corner by the trace pairing.

Choose \(\eta>0\) and, for all large \(k\), integers \(m=m(k)\) with
\[
                  c/r+2\eta<m/k<t'/r-\eta .
\]
For \(i=1,\ldots,k\) let \(Z_i,Y_i\) be the copies obtained by twisting with the \(k-1\) other positions and putting the distinguished position at \(i\).
Use \(\mathrm t_k=r^{-k}\mathrm t\).
By [C1120 (6)](Yin_C_A1120_v1.md#concentration-in-different-tensor-positions), for every projection \(L\) on the common target,
\[
                 \mathrm t_k\big(L(\sum_i Z_i-m I)\big)
                                          \le C k^{1-s}.             \tag{8}
\]
In fact the \(2s\)-th trace moment of \(k^{-1}\sum_iZ_i-\Phi_{U_k}(z)\) is \(O_{a,s}(k^{-s})\) by cancellation at a singleton position, a calculation involving no division ring.
Use \((x-\eta)_+\le \eta^{1-2s}x^{2s}\) and the displayed estimate for \(z\).
The constant in (8) is independent of \(k,b,L\).

Apply the [finite tracial substitution formula and intersection bound of C1120 (2), (4)](Yin_C_A1120_v1.md#matrix-substitutions).
There is an \(m\)-by-\(k\) matrix of scalar blocks of some size \(l\) with kernel on \(\bigoplus_i Z_i^l\) of dimension at most \(l(C+1)k^{1-s}\) in trace \(\mathrm t_k\).
On \(\bigoplus_i Y_i^l\) its kernel \(W\) is over \(B\) by matrix regularity.
Since each \(Y_i\le\Phi_{U_k}(H_\lambda)\), this kernel has dimension at least
\[
              l(k\dim Y/r-m\dim H_\lambda)
                          \ge l k\eta\dim H_\lambda
\]
by (7).
The diagonal application of \(\Phi_{U_k}(b)\) maps \(W\) into the first kernel.
Indeed \(\Phi(b)Y\) has image contained in \(Z\), and the action on all positions commutes with the scalar blocks.
Its rank on \(W\) equals that of \(\Phi_{U_k}(p)\).
By (6) the same trace normalization gives
\[
             \lambda M_k^{-2}l k\eta\dim H_\lambda
                                     \le l(C+1)k^{1-s},
\]
impossible since \(M_k=O_r(k^{r^2-1})\).
This proves transfer of every such lower rank inequality.

To obtain (1) use the [two complementary tests of C1120](Yin_C_A1120_v1.md#both-extreme-projections).
In detail the objective is supermodular and continuous under nested limits, since
\[
                      u(q)=\dim X-\dim(X\wedge\Phi(H-q)).
\]
Thus it has a maximizer \(e\) over \(B\) by the complete lattice argument of C417.
On \(H-e\) transfer the inequality at \(t\) for \(X\wedge\Phi(H-e)\).
For \(q\le H-e\) its tested rank is \(u(e+q)-u(e)\), by projecting onto \(\Phi(e)\) first.
On \(e\) transfer at \(r-t\) for \(\Phi(e)-\operatorname{lp}(\Phi(e)X)\).
For \(q\le e\) its rank is \(r\dim q-u(e)+u(e-q)\).
Both lower inequalities hold over \(B\) by optimality of \(e\), so over \(M\) no larger or smaller trial improves on \(e\).
Supermodularity applied with \(e\) gives the same conclusion for all trials.
Off the countably many levels with more than one optimizer, the unique optimizer is therefore over \(B\).
Taking left and right limits from such levels gives both extreme optimizers at every price by C1106, still over \(B\) by rank closedness.

### Conditioning a twisted input

Take any projection \(X\) over \(B\) of size \(ar\).
For \(0<v<1\) let \(L_v\) be the largest maximizing projection in \(M_a(M)\) for
\[
                  \dim(X\wedge\Phi(L))-rv\dim L.
\]
Complementing \(L\) gives (1) at \(rv\), with \(H=I_a\).
Thus \(L_v\) is over \(B\).
Use [C984 (2)–(3)](Yin_C_A0984_v1.md#conditional-spectral-projections) for the full source \(U\), the map \(\Phi\) and the target with trace divided by \(r\).
The input to that conditioning is \(X\), so its conditional operator is a contraction.
We obtain
\[
        \dim X=r\int_0^1\dim L_v\,dv,\qquad
        \dim(X\wedge\Phi(P))\le r\int_0^1\dim(P\wedge L_v)\,dv
\]
for every projection \(P\) over \(M\).
Now substitute the upper spectral projections of \(Y\) for \(P\) and integrate.
The integrands are nonnegative and measurable by monotonicity and continuity of the intersection dimensions on monotone sequences of projections.
This gives
\[
           m_{\Phi(Y)}(X)-t\dim X
             \le r\int_0^1(m_Y(L_v)-t\dim L_v)\,dv
             \le r a^B_Y(t).                                      \tag{9}
\]
Conversely \(X=\Phi(W^B_t(Y))\) achieves the rightmost bound, since the twist preserves meets and multiplies dimensions by \(r\).
This proves the maximum identity.
Taking the unique cuts off the countably many exceptional levels and then monotone limits gives both extreme projection identities, and hence the operator identity in (2).

### Detecting the support of a cut

Let \(Y\) be over \(U_J\) and take a unit vector \(\xi\in V^J\).
The scalar projection onto the copy along \(\xi\) reduces \(\Phi(Y)\) and the restriction there is \(Y\).
Indeed the assertion holds for group elements of \(J\), hence by normality and spectral calculus on the whole affiliated algebra.
The largest maximizing cut for a block diagonal input is the direct sum of the largest cuts.
Conjugation by a scalar unitary preserves all the objectives and carries largest cuts to largest cuts.
In particular changing the sign on one block fixes the largest cut, so it is block diagonal, and the separated maxima give the assertion.
Apply this to (2).
For each entry \(a\) of \(W^B_t(Y)\) it follows that
\[
                         \Phi(a)\xi=\xi a ,
\]
using \(\xi\) as a scalar column.
At group coefficient \(g\) this says \((\rho_V(g)\xi-\xi)\tau(g^*a)=0\).
Thus every Fourier coefficient outside \(J'\) vanishes.
The trace-preserving subgroup expectation retains exactly the coefficients in \(J'\), so the entries lie in \(\mathcal N(J')\).
The conditional operator has the same affiliation by its spectral projections.

If \(J'=J\) and the right side of (3) holds, all the largest maximizing cuts over \(E_G\) therefore lie over \(E_J\).
As \(E_J\subseteq E_G\), they must be the same largest maximizing cuts as over \(E_J\).
This proves agreement even for positive integrable inputs, in particular on projections.
Conversely agreement on projections implies the intersection equality by [C417, part 1](Yin_C_A0417_v1.md#conclusions).
Part 2 there gives the graph assertions after applying the result at each incidence.

## Current assessment

[Selected decision](#decision-reviewed-conditioning-twists)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:15 |
| status | open |
| reason | The small loss argument, covariance of the conditional spectral projections and reduction to a single subgroup intersection await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both extreme cuts, both orders of conditioning, support, subgroup equivalence and graph applications. |
| argument | [Argument](#argument) | Equations (1)–(9), truncation, dual contraction, concentration, substitution and spectral integration. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Matrix substitution formula and intersection bound over finite tracial algebras, tensor monomial count, concentration proof and complement identities. The division ring conclusion is replaced here. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Normal twist, intertwining, trace adjoint and Fourier formula, independent of integrality. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Extreme maximizing projections and approximation of the convex trace in a corner. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank closure, projection lattices, optimization, subgroup intersection and graph conclusions. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Conditional upper cuts, extremality and inequality by integration over the cuts. |

### Decision reviewed-conditioning-twists

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:19 |
| status | proved |
| reason | One fixed truncation suffices for the tensor rank bound and preserves the strict gap. The integrated comparison then gives exact covariance and the support of every spectral cut. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both extreme cuts, both orders of conditioning, support, subgroup equivalence and graph applications. |
| argument | [Argument](#argument) | Equations (1)–(9), truncation, dual contraction, concentration, substitution and spectral integration. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Matrix substitution formula and intersection bound over finite tracial algebras, tensor monomial count, concentration proof and complement identities. The division ring conclusion is replaced here. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Normal twist, intertwining, trace adjoint and Fourier formula, independent of integrality. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Extreme maximizing projections and approximation of the convex trace in a corner. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank closure, projection lattices, optimization, subgroup intersection and graph conclusions. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Conditional upper cuts, extremality and inequality by integration over the cuts. |
| review | [R1076](../audits/reviews/Yin_R_A1076_v1.md#finding) | Both optimizers, positive integrable inputs, the fixed vector criterion and the graph implications under the stated assumptions. |
