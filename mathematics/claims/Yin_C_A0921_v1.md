---
author: Yin
---

# Fixed matrix sizes and the speed of a one-sided Fox derivative

The family of all weighted generator differences has one entry for each mark.
Multiplying on the right by a single polynomial gives a column of the same size, with norm at most one in the full free group algebra.
After division by the word budget its derivative recovers the harmonic part of **every** cocycle.
At any desired rectangular size one may then choose a left multiplier for the given data.

## Statement

### A fixed universal column

Use the hypotheses and notation of [C916 v2](Yin_C_A0916_v2.md#a-family-of-cocycles) and [C919](Yin_C_A0919_v1.md#the-increments-of-ordinary-walk-energy).
In particular \(S\) is a nonempty finite symmetric generating set with symmetric probability \(p\) supported on it, \(m=|S|\), and the left action \(u\) generates the tracial von Neumann algebra \(M\).
The right action is the augmentation \(\epsilon\).
Write \(U=L^0(M)\), \(L=(\sqrt{p(s)}(s-I))_{s\in S}\) in the group algebra and \(L_u=u(L)\).
For a row \(b\) of \(d\) affiliated cocycles write \(B=\partial_b L\), with entries \(\sqrt{p(s)}b(s)\), \(T=L_u^\dagger B\), \(P\) the weighted harmonic projection and \(H=|P B|\).
Write \(q=s(H)\), \(\beta=\mathcal Z_d(q)\) as before.

By an input of budget \(n\ge1\) we mean the image in the group algebra of a rectangular matrix over the free group on \(m\) letters, supported in its symmetric ball of radius \(n\), of full free \(C^*\)-norm at most one.
The free symbols for different members of \(S\) are independent before evaluation, even when the marks are inverse as group elements.
For the column put
\[
  h=I-\tfrac14 L^*L,\qquad
  Y_n=(n-\tfrac12)L f_{n-1}(h)
\]
where \(f_{n-1}\) is the polynomial in [C920](Yin_C_A0920_v1.md#a-polynomial-with-fixed-column-size).
Then \(Y_n\) is an \(m\)-by-one input of budget \(n\) with zero augmentation and
\[
   \partial_b Y_n=(n-\tfrac12) P B + u(Y_n)T,\qquad
                    n^{-1}\partial_b Y_n\longrightarrow P B
                                                \ \text{in measure}. \tag{1}
\]
The inner term is identically zero for a harmonic family.
For bounded \(B\) the convergence holds in every tracial \(L^r\) of finite positive order.
The column depends only on the weighted alphabet.
Reading its input squared modulus after normalization recovers \(W=B^*P B\) in measure.

### Fixed rectangular sizes

Use any positive \(l,k\), with no further amplification.
For an \(l\)-by-\(k\) input \(X\), use \(\Theta_s(\partial_b X)\) as in [C917](Yin_C_A0917_v1.md#the-escape-of-the-derivative) with \(N=1\), dividing the output trace by \(k\).
There are inputs \(X_n\) of budget \(n\), zero augmentation and this fixed size satisfying
\[
             \lim_{n\to\infty}\Theta_{s_n}(\partial_b X_n)
                   = \tau\big(\min(l/k,\beta)\big)
       \qquad(s_n\to\infty,\quad s_n/n\to0).                       \tag{2}
\]
The same limit holds for the supremum over inputs of this budget, even without the augmentation restriction.
It also holds for the supremum with the full norm on \(G\) itself and word support of length at most \(n\).
The \(X_n\) in (2) may depend on the given data, in contrast to the simultaneous test of C917.
If \(l=k\) and there is no nonzero invariant vector for the left action on the trace Hilbert space, one can take these \(X_n\) self-adjoint.
In particular for the regular representation of any infinite group in this setting and \(d=1\), scalar self-adjoint inputs suffice to recover \(\tau(q)\).

### Bounds at linear thresholds

Write \(p_*=\min_{s\in S}p(s)\), and let \(\mathrm t_d\) denote the summed trace on \(M_d(M)\).
For any fixed \(l,k\) and \(t>0\), taking the supremum over inputs of budget \(n\),
\[
          \limsup_n \sup_X\Theta_{nt}(\partial_b X)
                   \le \mathrm t_d(1_{[\sqrt{p_*}t,\infty)}(H)).
                                                                    \tag{3}
\]
At \(l=m,\ k=1\), the lower limit of this supremum is at least
\(\mathrm t_d(1_{(t,\infty)}(H))\).
For \(s_n/n\to\infty\) the upper limit of the supremum of \(\Theta_{s_n}\) is zero.
The upper bounds at linear and larger scales require the full **free** norm in the budget.

### Simultaneous tests of the quotient

In these same coordinates \(P U^m\) represents the first affiliated cohomology.
For any right \(U\)-linear map \(\Lambda:P U^m\to U\), there is a sequence \(x_j\in\ker\epsilon\) in \(\mathbb C G\) tending to zero in full group norm such that
\[
           \partial_b x_j\longrightarrow
                   \big(\Lambda(P B_{\cdot i})\big)_{i=1}^d
                       \quad\text{in measure for every }b .         \tag{4}
\]
Conversely every such null sequence whose derivatives converge for all single cocycles specifies one such \(\Lambda\).
If the left action has no invariant vector, one may take \(x_j=x_j^*\).
The maps in (4) are observations of cocycle classes and do not assign representatives by pointwise values on group elements.

## Argument

### Differentiating the filter

In the free algebra \(\|L\|\le2\), since each difference has norm at most two and the squared weights sum to one.
The entry \(L^*L\) has word length at most one by unitarity of every separate mark.
Apply [C920 (4)–(5)](Yin_C_A0920_v1.md#polynomial-differentiation-and-the-uniform-bound) with \(\lambda=1/4\) and polynomial index \(n-1\).
The norm bound for \(L f_{n-1}(h)\) is \(2/(2n-1)\) before the displayed normalization, giving the budget.
Since \(\epsilon(L)=0\), its derivative is \(f_{n-1}(J) B\) with \(J=I_m-L_u L_u^*/4\).
The generator matrix splits as \(B=P B+L_u T\).
On \(P\) the polynomial is the identity, and \(f_{n-1}(J)L_u=L_u f_{n-1}(u(h))\).
This gives (1).
The error after division by \(n\) tends to zero by multiplication in measure with the fixed \(T\).
For bounded \(B\), the polynomial formula gives the uniform bound \(\|\partial_b Y_n/n\|\le\|B\|\), so convergence in measure implies the stated \(L^r\) convergence by splitting the bounded singular integral at any positive threshold.
Continuity of products and adjoints in measure gives the statement on \(W\).

### Left multiplication without a derivative cost

For every contraction \(D\in M_{l,km}(M)\) there exist \(l\)-by-\(k\) inputs \(X_n\) of budget \(n\) and zero augmentation with
\[
                  n^{-1}\partial_b X_n\longrightarrow
                                       D(I_k\otimes P B).          \tag{5}
\]
This construction works simultaneously for the rows \(b\) once \(D\) is fixed.
First choose matrices \(D_j\) over the free group algebra with full free norm at most one and with \(u(D_j)\to D\) in measure, denoting evaluation through \(G\) by \(u\) as well.
To justify the norm constraint, [Kaplansky density](../audits/literature/AP18/Yin_U001.md#ap18-u001) gives contractions approximating the target in the represented algebra, using square matrix corners in the trace Hilbert space.
Each approximating matrix has a free polynomial lift \(R\).
Left multiply the lift by a real polynomial in \(R R^*\) uniformly approximating \(f(y)=\min(1,y^{-1/2})\), \(f(0)=1\), on \([0,\max(1,\|R\|_{\rm full}^2)]\).
On the represented contraction this continuous function is the identity multiplier.
In the free algebra the corrected norm can be made at most \(1+1/j\), with represented error at most \(1/j\), by taking the approximation error below \(1/(j\max(1,\|R\|_{\rm full}))\).
Divide by \(1+1/j\).
This proves the assertion, allowing arbitrarily large degrees in this preliminary list.

Let \(r_j\) bound the word length of \(D_j\).
Choose \(j(n)\to\infty\) sufficiently slowly that \(r_{j(n)}=o(n)\) and set \(h_n=n-r_{j(n)}\).
For large \(n\) take
\[
                      X_n=D_{j(n)}(I_k\otimes Y_{h_n}),
\]
evaluated on the group, with zero used at any omitted initial indices.
This is of the required budget.
The derivative of the left factor disappears because the last column has zero augmentation.
Now (1) and convergence in measure of the left factors give (5).

For \(l=k\) and no invariant vector, this choice can also ensure
\[
                         n^{-1}\partial_b(X_n^*)\to0
                                            \quad\text{in measure}. \tag{6}
\]
Indeed for the row \(Y_h^*\) the derivative divided by \(h\) is
\((1-1/(2h)) f_{h-1}(u(h_{\rm alg}))\partial_b(L^*)\), writing \(h_{\rm alg}=I-L^* L/4\) to distinguish the polynomial argument from the index.
The derivative of the first factor disappears since \(\epsilon(L^*)=0\).
The spectral projection of \(u(h_{\rm alg})\) at one is zero by the hypothesis, so this expression tends to zero in measure.
In differentiating \(X_n^*\) the remaining factor on the right of this term is the bounded scalar matrix \(\epsilon(D_{j(n)}^*)\).
The other term is bounded on the left by a contraction and involves \(n^{-1}\partial_b(D_{j(n)}^*)\).
Choose the indices slowly enough for this to tend to zero.
For simultaneity it suffices to do this for the single bounded cocycle row with weighted matrix \(K\), the full cocycle projection of [C916](Yin_C_A0916_v2.md#harmonic-coordinates).
For each fixed \(j\) its derivative of \(D_j^*\) is bounded.
All other rows are obtained by right multiplication by \(B\) on the coefficient columns since \(K B=B\), so the conclusion follows in measure.
The same reasoning applies to a rectangular \(X_n\) for (6) alone.
Symmetrization in the square case therefore gives half the limit in (5) with no increase of the budget.

### Saturation of the dimension bound

Choose \(D\) to be a rectangular partial isometry with initial projection under the output support \(F\) of \(I_k\otimes P B\) and final projection under \(I_l\), exhausting the smaller trace on each central part.
Here \(r_Z(F)=k\beta\) by polar decomposition.
For completeness, take a maximal family of nonzero partial isometries with pairwise orthogonal initial projections under \(F\) and pairwise orthogonal final projections under \(I_l\), and sum them strongly.
Such a family exists by unions of chains.
For the remaining projections \(F_0\) on the input side of \(D\) and \(E_0\) on its output side, every rectangular corner \(E_0 X F_0\) vanishes, or its polar part would enlarge the family.
Put them in a common square amplification.
The join of the ranges of all left matrix multiples of \(F_0\) is the smallest central projection above \(F_0\), since that span reduces the whole matrix algebra and the join belongs to it.
The vanishing corners make \(E_0\) orthogonal to this projection.
Thus at each of the two complementary central cuts one remaining projection is zero.
Equality of the center-valued traces of the paired projections gives \(r_Z(D)=\min(l,k\beta)\).

The range of the product on the right of (5) is dense in the final space of \(D\), by the definition of \(F\), or by composing with the affiliated partial inverse of \(I_k\otimes P B\).
Consequently its rank divided by \(k\) is the stated limit in (2), and multiplying by \(1/2\) in the self-adjoint case preserves it.
By (5), the lower limit in (2) is at least this value.
Indeed first bound below by the tails at each fixed positive threshold of the normalized limiting derivative, using twice the threshold there and discarding the tail of the difference.
Then send the threshold to zero since \(s_n/n\to0\).
The [uniform upper bound of C917](Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs) applies on the full group unit ball regardless of word budget.
The free budget inputs are among these, giving both suprema.
For the regular representation of an infinite group, invariant square summable functions are zero.

### A Bernstein estimate for the free lifts

For the normalized harmonic row \(a\) of C916 and every input of budget \(n\),
\[
                         \|\partial_a X\|\le n/\sqrt{p_*}.          \tag{7}
\]
For each independent generator use the unitary path in \(M_{1+d}(M)\)
\[
     U_s(t)=\begin{pmatrix}u_s&0\\0&I_d\end{pmatrix}
              \exp(t K_s),\qquad
     K_s=\begin{pmatrix}
             0&u_s^* a(s)\\-a(s)^*u_s&0
         \end{pmatrix}.
\]
It has upper right derivative \(a(s)\) at zero and \(\|K_s\|\le1/\sqrt{p_*}\) by the weighted square identity.
The upper right block of the derivative of the lifted polynomial at zero is \(\partial_a X\) by the product rule and differentiation of inverses.
Here the zeroth diagonal actions are \(u,\epsilon\) and the word derivative descends by the cocycle law.
Only at zero do we use the group relations.
Every real-time evaluation is a contraction by the full **free** norm bound.

We recall the scalar [Bernstein inequality](../audits/literature/QZ19/readme.md#unaudited-discovery-overview) used to bound the derivative and give the short argument.
If a trigonometric polynomial of frequencies between \(-r\) and \(r\), \(r\ge1\), has derivative at zero of modulus greater than \(r\) times its supremum norm, multiply by a phase and take the real part to obtain a real polynomial \(p\) with the same strict violation there.
The sinusoid
\[
                        p(0)\cos(rt)+p'(0)\sin(rt)/r
\]
has amplitude larger than \(\sup|p|\).
Its difference from \(p\) changes sign between every consecutive pair of its \(2r\) extrema on the circle, and has a multiple zero at zero.
This exceeds \(2r\) zeros counted with multiplicity, impossible after multiplication by \(\exp(irt)\) to obtain an ordinary polynomial in \(\exp(it)\).
The constant case is immediate.

Approximate each self-adjoint \(-i K_s\) in norm by a spectral step function with frequencies in \(j^{-1}\mathbb Z\) and norm at most \(1/\sqrt{p_*}+1/j\).
In the approximating paths evaluated at \(jt\) every vector matrix coefficient of the polynomial is a trigonometric polynomial of degree at most \(n j(1/\sqrt{p_*}+1/j)\).
For unit vectors it has supremum at most one by the same free norm bound.
Applying the scalar estimate, dividing by \(j\) and passing to the limit at zero proves (7).
Indeed the derivative at zero of a fixed word depends continuously on the finitely many generators of these paths, and rectangular operator norm is the supremum of the absolute pairings with two unit vectors.

Apply [C917 (4)](Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs).
The inner contribution divided by \(n\) tends uniformly to zero in measure on these inputs.
At any \(0<\delta<t\) cut \(H\) at \(\sqrt{p_*}(t-\delta)\).
By (7) the bounded part contributes norm at most \(t-\delta\) to the normalized derivative.
The discarded rank divided by \(k\) is at most \(\mathrm t_d(1_{(\sqrt{p_*}(t-\delta),\infty)}(H))\).
Sending \(\delta\downarrow0\) proves (3), with the closed endpoint.
For \(l=m,k=1\), (1) gives the claimed lower bound by taking tails at \(t+\delta\) and then decreasing \(\delta\) to zero.
Letting \(t\to\infty\) in (3) handles all larger scales.

### All classes simultaneously

Every right linear map in (4) is given by left multiplication by a row \(C=C P\in M_{1,m}(U)\).
Indeed extend it by precomposing with \(P\) and evaluate on the standard columns.
For a bounded row \(C\), use (5) at \(l=k=1\) for the contraction \(D=C/\max(1,\|C\|)\).
Multiply the resulting input by \(\max(1,\|C\|)/n\).
For a self-adjoint input under the invariant-vector hypothesis use (6) and twice this real factor after symmetrization.
This gives the desired limits for all columns.

For a general row take bounded spectral truncations converging to \(C\) in measure.
For each one take an input as above with norm at most \(1/j\) and error tending to zero in measure for the **single** family with weighted columns \(K\), by a diagonal choice of indices.
The limit on this family is \(C P K=C\).
The word rule for all other cocycles then gives the limit \(C B=C P B\) by continuity of multiplication by the fixed affiliated \(B\).
Conversely convergence on all single cocycles gives convergence on the columns for \(K\).
The limiting evaluation is right linear by the same product rule with fixed coefficients, and kills every inner column because the inputs tend to zero in norm.
It factors through \(P U^m\) by [the harmonic quotient](Yin_C_A0916_v2.md#harmonic-coordinates).
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-linear-fox)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:58 |
| status | open |
| reason | Test whether the cohomology dimension and its module of observations can be recovered at fixed matrix sizes and identify the growth rate with the full free norm constraint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Canonical weighted column on every symmetric alphabet, any generating tracial representation, all rectangular sizes, the separate hypotheses for self-adjoint inputs, both linear-scale bounds, and simultaneous recovery of right linear functionals. |
| argument | [Argument](#argument) | Polynomial identity and word lengths, contractive lifts of left multipliers, reversed adjoints with slow indices, polar comparison on central cuts, unitary paths and Bernstein inequality, and all columns at once. |
| dependency | [C920](Yin_C_A0920_v1.md#decision-reviewed-ideal-graph) | Exact polynomial rule and uniform norm bound on a column with zero augmentation. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#decision-reviewed-cohomology-law) | Harmonic quotient, weighted column decomposition and normalized representative. |
| dependency | [C917](Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs) | Uniform rank bound on the full group unit ball and the two terms for the inner part. |
| dependency | [C919](Yin_C_A0919_v1.md#the-increments-of-ordinary-walk-energy) | Canonical choice of the implementer on the complement of the fixed projection. |
| dependency | [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Approximation by contractions in the represented matrix algebra. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure convergence under multiplication by bounded and fixed affiliated matrices. |
| support | [QZ19, Theorem 1.1](../audits/literature/QZ19/readme.md#yin) | Classical trigonometric inequality also proved directly in the argument. |

### Decision reviewed-linear-fox

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:03 |
| status | proved |
| reason | The single polynomial column has the exact harmonic derivative. Before (5) the reference to (2) has been spelled out as the size, word budget and zero augmentation only, as checked in R879. Realizing the rank in (2) uses the subsequent choice of multiplier. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Canonical weighted column on every symmetric alphabet, any generating tracial representation, all rectangular sizes, the separate hypotheses for self-adjoint inputs, both linear-scale bounds, and simultaneous recovery of right linear functionals. |
| argument | [Argument](#argument) | Polynomial identity and word lengths, contractive lifts of left multipliers, reversed adjoints with slow indices, polar comparison on central cuts, unitary paths and Bernstein inequality, and all columns at once. |
| dependency | [C920](Yin_C_A0920_v1.md#decision-reviewed-ideal-graph) | Exact polynomial rule and uniform norm bound on a column with zero augmentation. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#decision-reviewed-cohomology-law) | Harmonic quotient, weighted column decomposition and normalized representative. |
| dependency | [C917](Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs) | Uniform rank bound on the full group unit ball and the two terms for the inner part. |
| dependency | [C919](Yin_C_A0919_v1.md#the-increments-of-ordinary-walk-energy) | Canonical choice of the implementer on the complement of the fixed projection. |
| dependency | [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Approximation by contractions in the represented matrix algebra. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure convergence under multiplication by bounded and fixed affiliated matrices. |
| support | [QZ19, Theorem 1.1](../audits/literature/QZ19/readme.md#yin) | Classical trigonometric inequality also proved directly in the argument. |
| review | [R879](../audits/reviews/Yin_R_A0879_v1.md#finding) | Independent review of all four conclusions, the distinction between the two choices of multiplier, the free norm hypothesis for the linear bounds and simultaneous recovery of the functionals. No necessity of the free norm hypothesis is claimed. |
