---
author: Yin
---

# The cost of correcting a matrix on tensor powers to recover the ranks of finite cuts

On 30 December 2026 UTC I tested [S49](../strategies/Yin_S_A0049.md#route) for the torsion-free questions of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a matrix with negative logarithm, ordered cuts with finite components on tensor powers recover at most an exponentially decreasing fraction of the rank.
This holds even when the cuts count the actual ranks after all cancellations.

We ask how much one has to amplify the inputs to approximate an integer matrix that recovers the rank.
An arbitrarily small fixed improvement over unit mean squared error per recovered row costs the same exponential rate as exact simultaneous interpolation on almost the full rank.
With a contraction also allowed on the output the rate gives the omitted-zero logarithm itself after normalization.
With no such contraction the cost can be higher.

## Statement

### Operators and traces

Let \(T\ne0\) be a bounded \(k\)-square matrix over the group von Neumann algebra of a countable discrete group \(G\).
Use left convolution and divide the summed regular trace by \(k\).
Write
\[
  S=TT^*,\qquad \nu=\operatorname{law}(S),\qquad r=\nu((0,\infty)),\qquad
  L=\frac1r\int_{(0,\infty)}\log s\,d\nu(s)=\frac{2\mathcal P(T)}{kr}.
\]
Thus \(\mathcal P\) uses the **summed** trace on the positive singular values while \(L\) uses the conditional law of their squares.
For \(t\in\mathbb R^k\) put \(T_t=\operatorname{diag}(e^{t_i/2})T\), define \(L(t)\) in the same way, and set
\[
          D(t)=k^{-1}\sum_i e^{t_i},\qquad
          A_*=\log r+\sup_t\{L(t)-\log D(t)\}.
\]
By [C2483 (5)](Yin_C_A2483_v1.md#decision-reviewed-earlier-errors),
\(L+\log r\le A_*\le L\), including \(L=-\infty\).

Take \(Y=T^{\otimes n}\) on \(G^n\) with \(k^n\) types.
Use \(\tau\) for the expected summed root trace divided by \(k^n\), \(\|V\|_2^2=\tau V^*V\) and \(\Phi_V(u)=\tau\log(I+uVV^*)\).
All random data at each \(n\) are jointly stationary under right translations by \(G^n\).
Operators are measurable and bounded with a deterministic bound for each \(n\).
A selection is a diagonal projection, with density its trace.
A finite propagation matrix has entries only at a fixed finite set of group displacements for each \(n\).

### The cuts

Let \(B\) be a stationary integer matrix of finite propagation on the same sites.
Order the row and column sites together by a stationary total order.
For every initial segment take the graph of nonzero entries between rows in the segment and columns outside it.
Require almost surely that **at all cuts** the components are finite.
When a row enters, count one if it increases the ordinary rank on the columns still outside, computed in its new component.
Otherwise count zero.
Write \(E\) for the selection of counted rows and \(\gamma=\tau E\).

For integral group-ring \(T\), taking \(B=Y\) gives
\[
             \gamma\le \frac{C_\alpha}{\log 2}
                        \left(\int s^\alpha\,d\nu\right)^n
                    \qquad(0<\alpha\le1),                            \tag{1}
\]
where \(C_\alpha=\sup_{s>0}s^{-\alpha}\log(1+s)\).
If \(L<0\), some \(\alpha>0\) gives a base strictly below \(r\).
This also bounds the density of ranks on any stationary triangular selection of disjoint finite blocks as in [C2465](Yin_C_A2465_v1.md#decision-reviewed-simultaneous-matchings), summing the actual rank on each block.
For that density distribute the rank equally on the rows of its block and take the normalized expected sum.

### Correcting the matrix

Use either \(U=I\) throughout or arbitrary stationary contractions \(U\).
For a real \(a\), along an unbounded sequence of \(n\), allow a target \(B\) as above, an operator \(W\) and numbers \(0<\eta_n\le1\) satisfying
\[
 \begin{split}
   &\gamma\ge r^n e^{-o(n)},\qquad \log(1/\eta_n)=o(n),\\
   &\|E(B-UYW)\|_2^2\le(1-\eta_n)\gamma,\\
   &\min\{\|W\|^2,\ \|W\|_2^2/\gamma\}\le e^{-an+o(n)} .              \tag{2}
 \end{split}
\]
Here \(\|W\|\) is the essential operator norm.
The last line permits just an average bound on the squared cost per counted row.
No independence of the order, matrices or errors is required.

The suprema of the possible rates are
\[
  \boxed{\quad
             \sup a =
             \begin{cases}
                A_* & (U=I),\\
                L   & (\|U\|\le1).
             \end{cases}\quad}                                       \tag{3}
\]
Use empty supremum \(-\infty\).
Even the following stronger requirements give the same rates, with attainment at a finite endpoint:
\[
      B=E,\qquad \gamma=(1-o(1))r^n,\qquad
      E U Y W=E,\qquad W=W E,\qquad \|W\|^2\le e^{-an+o(n)}           \tag{4}
\]
for all sufficiently large \(n\).
Thus the same right inverse works on the whole selected space.
For integral group-ring \(T\), if equality \(EUYW=E\) is relaxed to **any prescribed positive error in operator norm** at each \(n\), (4) is possible with rational finite propagation \(U,W\), retaining \(U=I\) in the first case.
No quantitative bound on propagation or denominators is asserted.

For example, for the scalar matrix of order two having both rows equal to \((1,0)\), \(L=\log 2\) and \(A_*=0\).
Indeed the positive eigenvalue of \(T_tT_t^*\) is \(2D(t)\).
The threshold for error in (2) also matters.
At squared error \(\gamma\) take the identity as target, count every row and use \(W=0\) at any rate.

For any nonzero integral group-ring square the two rates are simultaneously finite precisely in determinant class.
At bounded size and coefficient sum, a common finite lower bound on either rate is equivalent to such a bound on \(\mathcal P\).
In particular these tests retain both torsion-free questions of A0006.
The existence of a common finite price in (2) on that class remains open.

## Argument

### What the rank gains imply

We first show for the stated stationary integer targets
\[
                       \Phi_{E B}(u)\ge\gamma\log(1+u)
                                    \qquad(u>0).                     \tag{5}
\]
Dropping the rows outside \(E\) preserves the gain one of every counted row.
Indeed a vector on the remaining columns annihilated by all earlier rows and detected by this row still works.
Restrict it to the new component, since earlier rows on that component have no entries on remaining columns outside it.
All other gains are now zero.
Finiteness at all cuts is preserved.

We detail the use of [C2462 (2)–(4)](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) for random integer entries.
Write \(V=EB\).
At a counted row \(i\), let \(d_i>0\) be the norm of that row restricted to the kernel of the earlier rows on the remaining columns of its cut component.
Use \(\langle\cdot\rangle\) for the normalized expected sum over row types, with summands zero at uncounted rows.
Then
\[
        \Phi_V(u)\ge\langle \log(1+u d_i^2)\rangle,\qquad
                   \langle\log d_i\rangle\ge0.                       \tag{6}
\]

For the first inequality use the minimum of the form \(I+uVV^*\) at \(\delta_i+z\) with \(z\) on earlier rows.
The sum of the logarithms of these minima in normalized expectation is \(\Phi_V(u)\) by the proof of C2462 (4).
Indeed all the minimizing columns are covariant functions of the entries and order.
After applying the square root of the form and normalizing, the columns are orthonormal by past orthogonality and give a unitary in the finite stationary algebra of [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds).
The derivative of the logarithm of each minimum is the corresponding diagonal of the conjugate of \((I+uVV^*)^{-1}VV^*\) by this unitary.
The derivatives of the minimizing columns do not contribute by the same orthogonality, and the bounds on the form and its inverse are uniform on each compact interval of \(u\ge0\).
Thus integration gives the identity also for the random entries.
Projection to the indicated kernel gives a lower bound \(1+u d_i^2\) on the minimum at a counted row.

For the second inequality charge each finite component the logarithm of the covolume of the integer lattice in its kernel on the columns.
Isolated sites have charge zero.
When a row increases rank, the change in total charge on the affected components is
\(\log d_i-\log j\) for an integer \(j\ge1\).
In fact the image of the old lattice under the row is \(j\mathbb Z\), since the real kernel has a rational basis.
A lattice basis of the new kernel together with a preimage of \(j\) gives a basis of the old lattice.
The last vector has orthogonal distance \(j/d_i\) from the new kernel.
Rows of zero gain give no change.
Deleting a column amounts to imposing the vanishing of one coordinate on the old kernel and removing that zero coordinate.
The same calculation gives change at most zero, since the coordinate has norm at most one on the kernel.
Additivity on disjoint components justifies all these calculations on their union.

With uniformly bounded component sizes, the charges are uniformly bounded, since the integer entries are bounded for fixed \(n\).
The finite-component transport of C2462 applies verbatim.
Every nontrivial component with specified sites and entries persists over one interval of cuts with a creating and a destroying event determined by its sites and neighbors.
Sending its charge from creation to destruction gives zero expected total change by stationarity.
This proves the second inequality under the size bound.
Without it, the maximum component size at each fixed site over all cuts is finite almost surely by compactness of the space of initial segments, as in C2462.
Delete all edges at sites with this maximum above a given bound.
Apply the charge calculation to the resulting rows that increase rank, which need not be the same ones yet.
Every fixed event and its component eventually agree with the originals.
The positive parts of the row contributions are bounded by a fixed constant from the row norms, so reverse Fatou proves the assertion.

If \(\gamma>0\), use convexity of \(x\mapsto\log(1+u e^{2x})\) on the conditional law of \(\log d_i\) at counted rows.
This proves (5), which is automatic at \(\gamma=0\).

Taking \(B=Y\), \(\Phi_{EY}(1)\le\Phi_Y(1)\) by passing to \(Y^*E Y\le Y^*Y\) and using trace monotonicity.
The squared singular law is the product law of \(n\) independent samples from \(\nu\).
This gives (1).
The right derivative at zero of the positive-spectrum moment, with value \(r\) there, equals \(rL\) even if \(-\infty\), by monotone convergence below one and boundedness above.
For a triangular selection put all unselected columns first and unselected rows last, and within the given block order put each block's rows just before its columns.
Use independent continuous marks for any needed refinements.
There are no crossing edges outside a single block at any cut.
During the row insertions of a block its gains sum to its rank.
Distribute this sum among its rows by stationarity as in C2465 to obtain the asserted extension.

### Removing the error and the large values of the multiplier

We use
\[
  \Phi_{X+Z}(u)\le
       \Phi_X(u(1+1/v))+\Phi_Z(u(1+v))\qquad(u,v>0).
\]
Use the two-square inequality, then
\(\tau\log(I+H+J)\le\tau\log(I+H)+\tau\log(I+J)\) for positive \(H,J\).
For the latter integrate in \(s\) from zero to one with \(sJ\) in place of \(J\).
The inverse in the trace derivative is smaller with \(H\) present.
The derivative follows by polynomial approximation of the logarithm and its derivative on the positive compact interval, using trace cyclicity.

In (2) put \(\eta=\eta_n\) and \(X=E U Y W\), \(Z=EB-X\).
Since \(Z=EZ\), scalar Jensen in this corner gives
\[
   \Phi_Z(1+\eta/2)
          \le\gamma\log(1+(1+\eta/2)(1-\eta))
          \le\gamma\log(2-\eta/2).
\]
By (5), with \(v=\eta/2\) and \(u=1\),
\[
             \Phi_X(1+2/\eta)\ge \eta\gamma/4 .                       \tag{7}
\]

Write \(H_n=e^{-an+o(n)}\) for the upper bound in the last line of (2).
Put \(J_n=e^{\sqrt n}\eta^{-2}\) and split \(W=W_0+W_1\) at squared singular value \(J_n H_n\), keeping the larger values in \(W_1\).
In the operator norm case \(W_1=0\).
Otherwise its normalized rank is at most \(\gamma/J_n\), and \(\|W_1\|_2^2\le\gamma H_n\).
With \(s_n=2(1+2/\eta)\), Jensen on the support gives
\[
  \Phi_{E U Y W_1}(s_n)
     \le\frac{\gamma}{J_n}
       \log(1+s_n\|T\|^{2n}J_n H_n)=o(\eta\gamma).
\]
Here \(x\log(1+c/x)\) increases in \(x>0\) for \(c\ge0\), and the logarithm in the bound is \(O(n)\).
Split the sum in (7) with \(v=1\) and use \(W_0 W_0^*\le J_n H_n I\).
For \(u_n=s_n J_n H_n=e^{-an+o(n)}\) this gives, eventually,
\[
                 \Phi_{E U Y}(u_n)\ge\eta\gamma/8.                    \tag{8}
\]

For arbitrary contractions \(U\), the left side is at most \(\Phi_Y(u_n)\).
If \(a>L\), choose \(0<\alpha\le1\) with
\[
               \log\left(r^{-1}\int s^\alpha\,d\nu(s)\right)<a\alpha
\]
using the same right derivative.
Then \(\Phi_Y(u_n)\le C_\alpha u_n^\alpha(\int s^\alpha\,d\nu)^n\) is exponentially small relative to \(r^n\), contradicting (8).

For \(U=I\) apply [C2525 (3)](Yin_C_A2525_v1.md#decision-reviewed-stationary-selections) with initial selection \(E\) to the positive contraction
\[
             P=\min\{u_n E Y Y^* E,I\}
\]
by spectral calculus.
Its mean \(\rho=\tau P/\gamma\) on \(E\) is at least \(e^{-o(n)}\).
Indeed \(\log(1+x)\le\max(1,\log(1+u_n\|T\|^{2n}))\min(x,1)\) on the spectral interval of \(u_n EYY^*E\), and the factor is \(O(n)\).
Thus (8) applies with only this loss.
There is a stationary \(F\le E\) with
\[
       \tau F=\gamma\rho/4,\qquad
       F Y Y^* F\ge u_n^{-1}(\rho/4) F .                              \tag{9}
\]
Consequently \(FY\) has a right inverse on \(F\) of squared norm at most \(4u_n/\rho\), by composing its adjoint with the corner inverse of its Gram.
Order the rows in \(F\) first, with independent uniform refinements.
Each selected row has a column with output one there and zero on the other selected rows.
Approximate that column in norm by a finite vector and divide by its root output, which tends to one.
At each fixed \(n\) we may make the earlier squared error at most one with squared cost at most \(8u_n/\rho\).
The selected density is at least \(r^n e^{-o(n)}\).
This gives \(a\le A_*\) by C2483 (5).
It also finishes the case \(L=-\infty\).

### Nearly the full rank with the prescribed output coordinates

Suppose \(L>-\infty\).
Fix a tilt \(t\) and put \(S_t=T_t T_t^*\).
Its rank fraction is \(r\), and \(L(t)\) is finite by invertibility and boundedness of the diagonal scaling and its inverse, as in C2483.
Let \(Q\) be its support projection.
Write
\[
           w_i=\tau_G(Q_{ii})/(kr),\qquad
           K(w)=\sum_i w_i\log(k w_i)
\]
with zero summands omitted.
We use two elementary concentrations.
First there exist \(v_n=\exp(nL(t)-o(n))>0\) such that
\[
           P=\mathbf1_{[v_n,\infty)}(S_t^{\otimes n}),\qquad
           \tau P=(1-o(1))r^n.
\]
Use the weak law for the logarithms in the positive law of \(S_t\), by truncation, the variance bound for bounded variables and the vanishing mean absolute truncation error.
Tolerances can decrease sufficiently slowly.

Second, put \(F\) on the row words whose letter frequencies differ from \(w\) by at most \(n^{-1/4}\) in each component, retaining every group site at each such word.
Then
\[
       f=\tau F\le e^{-nK(w)+o(n)},\qquad
       \tau(F P F)=(1-o(1))r^n .                                    \tag{10}
\]
For the first bound there are polynomially many types of frequency vector \(q\), and each has at most \(\exp(-n\sum_i q_i\log q_i)\) words by their probabilities under \(q\).
For the second, \(P\le Q^{\otimes n}\).
Under the diagonal weights of \(Q^{\otimes n}\) divided by \(r^n\) in the normalized trace, the word law is the product of \(w\).
The variance estimate for the frequencies gives \(\tau((I-F)P)=o(r^n)\).

Take \(\rho=\tau(FPF)/f\) and \(c=(1-1/n)\rho\) for large \(n\).
C2525 (3) gives \(E\le F\) with
\[
            \tau E=cf=(1-o(1))r^n,\qquad
            E P E\ge \frac{\rho}{4n^2} E .                            \tag{11}
\]
Indeed the difference in (3) there equals \((\rho-c)\) divided by a sum at most \(2\sqrt\rho\).
The estimate gives \(E S_t^{\otimes n} E\ge v_n\rho E/(4n^2)\).
On \(F\) the diagonal scaling on \(Y\) has squared entries at most \(\exp(n w\cdot t+o(n))\).
Conjugate the last inequality by its inverse on \(E\).
Using (10), this gives
\[
       E Y Y^* E\ge
          \exp\big(n[L(t)-w\cdot t+K(w)+\log r]-o(n)\big) E .
\]
By concavity of the logarithm on the positive coordinates of \(w\),
\(w\cdot t-K(w)\le\log D(t)\).
Take \(U=I\) and \(W=Y^*E(EYY^*E)^{-1}_E\).
This gives (4) at rate \(\log r+L(t)-\log D(t)\).
Taking a sequence of fixed tilts approaching the supremum and changing to each only after the density and exponent errors divided by their corresponding scales are sufficiently small proves (4) at \(A_*\).
More explicitly, for tilt number \(j\) use all \(n\) above a cutoff until the next cutoff, with relative density error and additive error in the rate at most \(1/j\), and take the cutoffs strictly increasing.

### Allowing an output contraction

Apply the first concentration above with \(t=0\) and put \(H=Y Y^*\).
Use (11) now with \(F=I\), \(\rho=\tau P\).
Choose a continuous function \(g\) with values in \([0,1]\), zero up to \(v_n/2\) and one on \([v_n,\infty)\).
Then \(E g(H)^2 E\ge E P E\).
Set
\[
 \begin{split}
         V&=g(H) E(E g(H)^2 E)^{-1/2}_E,\\
         U&=V^*,\qquad W=Y^* l(H)V,\qquad
                  l(x)=1/\max(x,v_n/2).
 \end{split}
\]
We have \(V^*V=E\), \(V=VE\), and \(H l(H)V=V\) by the support of \(g\).
Also \(x l(x)^2\le2/v_n\) for \(x\ge0\).
Thus \(EUYW=E\) with \(\|W\|^2\le 2/v_n\), giving rate \(L\).
For either construction use \(B=E\) and order each row immediately before its corresponding column in pairs ordered by independent continuous marks.
Only single edges and isolated sites occur at cuts, and the counted rows are exactly \(E\).

For group-ring inputs with integer coefficients, the diagonal selection and \(Y,Y^*\) have finite propagation and integer entries.
All the bounded functional calculi in the formulas for \(U,W\) can be approximated in operator norm for fixed \(n\) by polynomials with rational coefficients on deterministic compact intervals.
For the corner functions use the strictly positive lower bounds there and extend continuously with value zero at zero.
This works also for nested expressions by first fixing the outer polynomial and then approximating its arguments sufficiently closely.
Keep the right factor \(E\) in \(W\) and, when needed, multiply the approximation to \(U\) by a rational factor just below one to retain contractivity.
Arbitrary accuracy for each \(n\) gives the asserted error while keeping the norm bound to within a factor two.
Since the error is supported on \(E\) on the left, its trace square is at most \(\gamma\) times its squared operator norm.

Finally if the coefficient sum of \(T\ne0\) is \(m\), then \(\|T\|\le m\) and its squared norm in the summed trace is at least one.
Thus \(1/(km^2)\le r\le1\), giving the claimed equivalences including uniformity by the formulas for \(L,A_*\).
Take the generated countable support subgroup for an arbitrary discrete group, using the copies on right cosets.
The zero matrix has zero omitted logarithm separately.
The lower constructions used concentration at the unknown logarithmic mean, so they give no unconditional finite bound for all torsion-free inputs.

## Current assessment

[Selected decision](#decision-reviewed-correction-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rates (1)–(4) with stationary choices, the distinction between the two output conventions, both cost tests, rational approximation and the A0006 equivalences. |
| argument | [Argument](#argument) | Integral rank gains on random cuts, error and norm truncation estimates, passage to a common inverse, concentration, tilting and the output contraction. |
| dependency | [C2525](Yin_C_A2525_v1.md#decision-reviewed-stationary-selections) | Stationary selection for a positive contraction in any initial selection, including (3). |
| dependency | [C2483](Yin_C_A2483_v1.md#decision-reviewed-earlier-errors) | Rate (5) for finite witnesses on a stationary order, its bounds, rank convention and tilted laws. |
| dependency | [C2462](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Component transport, truncation and the row minimum proof of (4), here applied with random integer entries. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Stationary operator fields with the expected trace and the isometry argument. |
| support | [C2465](Yin_C_A2465_v1.md#decision-reviewed-simultaneous-matchings) | Meaning of a triangular selection and ordering the sites of its blocks. |

### Decision reviewed-correction-rates

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:07 |
| status | proved |
| reason | The integer targets pay for every rank gain. The log estimate survives the permitted errors and the weaker average cost bound, and the common right inverses attain the two finite endpoints. I accept these rates and the stated equivalences, with no bound on propagation or denominators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rates (1)–(4) with stationary choices, the distinction between the two output conventions, both cost tests, rational approximation and the A0006 equivalences. |
| argument | [Argument](#argument) | Integral rank gains on random cuts, error and norm truncation estimates, passage to a common inverse, concentration, tilting and the output contraction. |
| dependency | [C2525](Yin_C_A2525_v1.md#decision-reviewed-stationary-selections) | Stationary selection for a positive contraction in any initial selection, including (3). |
| dependency | [C2483](Yin_C_A2483_v1.md#decision-reviewed-earlier-errors) | Rate (5) for finite witnesses on a stationary order, its bounds, rank convention and tilted laws. |
| dependency | [C2462](Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Component transport, truncation and the row minimum proof of (4), here applied with random integer entries. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Stationary operator fields with the expected trace and the isometry argument. |
| support | [C2465](Yin_C_A2465_v1.md#decision-reviewed-simultaneous-matchings) | Meaning of a triangular selection and ordering the sites of its blocks. |
| review | [R2504](../audits/reviews/Yin_R_A2504_v1.md#finding) | Independent review of the entire proof, including both error thresholds, the two output conventions, simultaneous attainment and the limits of the A0006 consequences. |
