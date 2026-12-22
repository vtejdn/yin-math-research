---
author: Yin
---

# Conditional spectral cuts and sums of affiliated operators over a common subalgebra

In a finite tracial algebra the square-integrable parts of two subalgebras can be orthogonal off their common subalgebra.
Does this still exclude cancellation in a finite sum when the summands need not have any moments?
A common multiplier in the smaller algebra makes the **conditional** traces of large singular projections small.
When the sum vanishes this implies square integrability after multiplication, and the original question follows by orthogonality.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It addresses the role of logarithmic moments in [the higher diagonal test](Yin_C_A1301_v1.md#statement).
The large projection argument extends [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces), where a finite intersection controls the trace of a product of projections.
Here their common subalgebra can be arbitrary.

## Statement

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state and \(\mathcal N\subseteq\mathcal M\) a unital von Neumann subalgebra.
Use \(E\) for the trace-preserving expectation onto \(\mathcal N\).
Take sums and products in \(L^0(\mathcal M)\), the algebra of affiliated operators.
Write \(f(t)=t/(1+t)\) for \(t\ge0\).

1. For every positive \(A\in L^0(\mathcal M)\) and \(0<\epsilon<1\), there is a positive contraction \(b\in\mathcal N\) with zero kernel satisfying
   \[
                   E f(b A b)=\epsilon\,\frac{1-b^2}{1-\epsilon b^2}
                       \ \le\ \epsilon .                             \tag{1}
   \]
   In particular the conditional expectation of the spectral projection of \(bAb\) on \((1,\infty)\) has norm at most \(2\epsilon\).
   One can take \(b\) satisfying for all \(L>2\)
   \[
      \tau\mathbf1_{(0,L^{-1/2})}(b)
           \le (4/\epsilon)\,\tau\mathbf1_{(\epsilon L/4,\infty)}(A).
                                                                        \tag{2}
   \]
2. Let \(\mathcal M_1,\ldots,\mathcal M_r\subseteq\mathcal M\) be von Neumann subalgebras containing \(\mathcal N\).
   Assume for \(i\ne j\)
   \[
                \tau(x^* y)=\tau(E(x)^*E(y))
                 \qquad(x\in\mathcal M_i,\ y\in\mathcal M_j).         \tag{3}
   \]
   Then for arbitrary \(a_i\in L^0(\mathcal M_i)\),
   \[
              \sum_i a_i=0\quad\Longrightarrow\quad
                    a_i\in L^0(\mathcal N)\quad\text{for every }i.     \tag{4}
   \]
   More generally, if \(Y=\sum_i a_i\) is square integrable, then
   \[
                    a_i-E_i(Y)\in L^0(\mathcal N),                    \tag{5}
   \]
   where \(E_i\) denotes orthogonal projection onto \(L^2(\mathcal M_i)\).
   For bounded \(Y\) the \(E_i(Y)\) are bounded.
   The same conclusions hold for finite matrices over these algebras.

Condition (3) does not require the factors to commute or to be free with amalgamation.
For example (4) holds in group von Neumann algebras for subgroups \(H_i\) such that \(H_i\cap H_j=K\) for every \(i\ne j\), with \(\mathcal N=\mathcal N(K)\), allowing \(K\) infinite.

## Argument

### Bounded positive inputs

We use the spectral and affiliated operations of [AP18, §7.2](../audits/literature/AP18/readme.md#central-spectral-variables) and its [Theorem 9.1.2 and Remark 9.1.3](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) for the trace-preserving expectation.
In particular \(E\) is bimodular, normal and positive, and is the restriction of the orthogonal projection in trace square norm.

First take \(A\) bounded.
Starting with \(D^{(0)}=1\) in \(\mathcal N\), iterate
\[
             D^{(l+1)}=\epsilon+(1-\epsilon)
                     \left[E\big((D^{(l)}+A)^{-1}\big)\right]^{-1}.
                                                                        \tag{6}
\]
The right side increases in both \(D^{(l)}\ge1\) and \(A\ge0\), by inverse order twice.
All the bounded inverses exist since \(D^{(l)}+A\) lies between the identity and a scalar bound.
The first value after the initial one is at least one.
The scalar \(1+(1-\epsilon)\|A\|/\epsilon\) is an upper bound preserved by (6), by comparison with the scalar input \(\|A\|\).
Hence the iterates increase to a bounded positive \(D\) depending monotonically on \(A\).
We use bounded monotone convergence in the strong operator topology.
Indeed differences of iterates are positive and uniformly bounded, so convergence of their quadratic forms gives strong convergence by bounding the square of a difference by a constant times the difference.
The inverse identity gives strong continuity of inversion here, and normality gives monotone passage through \(E\).
Thus \(D\) solves (6) with no iteration index.

Set \(b=D^{-1/2}\).
Since \(1+b A b=b(D+A)b\), the fixed point equation gives
\[
       E((1+b A b)^{-1})=D^{1/2} E((D+A)^{-1})D^{1/2}
                         =(1-\epsilon)D(D-\epsilon)^{-1}.
\]
Subtract from one to obtain (1).

Let \(p=\mathbf1_{(L,\infty)}(D)\) for \(L>2\).
By (1),
\[
                     \tau(p f(b A b))\ge (\epsilon/2)\tau(p).
\]
For \(R=\epsilon L/4\) truncate \(A\) at \(R\) to \(A_0=\min(A,R)\) by spectral calculus.
The difference \(f(b A b)-f(b A_0 b)\) is a positive contraction by inverse order.
Its support has trace at most \(\tau\mathbf1_{(R,\infty)}(A)\).
Indeed the inverse difference is a product with middle factor \(b(A-A_0)b\), and left and right multiplication cannot increase support trace by polar decomposition.
Also \(f(b A_0 b)\le b A_0 b\le R D^{-1}\), giving
\[
           (\epsilon/2)\tau(p)\le (R/L)\tau(p)+
                                   \tau\mathbf1_{(R,\infty)}(A).
\]
This is (2).

### Passing to an arbitrary input

Apply the construction to \(A_m=\min(A,m)\).
Then the \(D_m\) increase and \(b_m^2=D_m^{-1}\) decrease strongly to a positive contraction \(b^2\) in \(\mathcal N\).
Also \(b_m\rightarrow b\) strongly by continuous functional calculus on \([0,1]\), hence in trace square norm by taking the trace vector.
Continuous approximation from below on the relative open set \([0,L^{-1/2})\) in \([0,1]\) gives from (2)
\[
      \tau\mathbf1_{[0,L^{-1/2})}(b)\le (4/\epsilon)
                             \tau\mathbf1_{(\epsilon L/4,\infty)}(A).
\]
Here the bounded \(b_m\) have no kernel, and the laws converge by polynomial approximation on the common interval.
Letting \(L\) increase gives zero kernel, and also (2) as stated.
Thus \(b\) has an affiliated inverse.

The products \(b_m A_m b_m\) converge in measure to \(b A b\).
For clarity, convergence in measure means that the singular mass of the difference above every fixed positive threshold tends to zero.
Truncation of \(A\) costs vanishing support trace and the factors in each convergent sequence are tight in measure.
For products, if one factor tends to zero and the other is tight, their product tends to zero.
Indeed use right cuts on both factors, requiring the rightmost factor to map its low space into the low space of the left one.
The extra codimension is bounded by the trace of the discarded target projection by polar decomposition.
The threshold for the product is the product of the two bounds.
The corresponding sum estimate uses intersection of the low spaces.
These estimates apply to the differences of products and to the inverse difference for \(1+b_m A_m b_m\), since the inverses are contractions.
Consequently the images under \(f\) converge in measure, hence in trace square norm by the common bound.
This permits passage through \(E\).
The right side of (1) passes to the limit by continuity on \([0,1]\).
The conditional spectral cut follows from \(\mathbf1_{(1,\infty)}\le2 f\).
This completes part 1.

### Making all summands square integrable

Assume \(r\ge1\) and \(Y=\sum a_i\in L^2(\mathcal M)\).
Apply part 1 to \(A=\sum_i a_i^*a_i\), with \(\epsilon\) to be chosen depending only on \(r\).
Write
\[
  x_i=a_i b,\qquad Y b=\sum_i x_i,\qquad
  P_i=\mathbf1_{(t,\infty)}(|x_i|),\qquad
  T(t)=\sum_i \tau(P_i),\qquad t\ge1 .
\]
Then \(\|E(P_i)\|\le 2\epsilon\) for all \(i\).
Indeed \(P_i\le 2 f(b a_i^*a_i b)\le 2 f(b A b)\).
The last comparison follows by inverse order also for affiliated inputs.
For \(0\le C\le D\) in affiliated order, write \(1+D=(1+C)^{1/2}(1+R)(1+C)^{1/2}\) with \(R=(1+C)^{-1/2}(D-C)(1+C)^{-1/2}\ge0\), and invert in the affiliated algebra.

By (3),
\[
             \tau(P_i P_j)=\tau(E(P_i)E(P_j))\le 2\epsilon\,\tau(P_j)
                                    \qquad(i\ne j).
\]
Use the [join estimate in C581 (9)](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) with this bound.
Specifically let \(S_i=\sum_{j\ne i}P_j\), \(J_i\) its support, and
\[
           Q_i=J_i\vee\mathbf1_{(t,\infty)}(|Y b|),\qquad
           H(t)=\tau\mathbf1_{(t,\infty)}(|Y b|).
\]
Then \(\tau(J_i)\le\tau(S_i)\) and \(\tau(Q_i-J_i)\le H(t)\) by the dimension inequality for a join.
It follows that
\[
 \begin{split}
      \tau((S_i-J_i)^2)&\le\tau(S_i^2-S_i)\le 2r\epsilon T(t),\\
      \tau(P_i Q_i)&\le2\tau(P_iS_i)+\tau((S_i-J_i)^2)+H(t)
                      \le(4+2r)\epsilon T(t)+H(t).
 \end{split}
\]
For the second inequality on the left use \(J_i\le2S_i+(S_i-J_i)^2\), since the difference is \(S_i^2\).

Let \(R_i=\mathbf1_{(2rt,\infty)}(|x_i|)\le P_i\).
By the sum equation, \(x_i(1-Q_i)\) is bounded by \(rt\).
Multiplying on the left by the inverse of \(|x_i|\) on \(R_i\) times the adjoint of the polar part gives \(\|R_i(1-Q_i)\|\le1/2\), as in [C581 (10)](Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace).
Hence \(\tau(R_i Q_i)\ge3\tau(R_i)/4\).
Summing and weakening the constant gives
\[
               T(2rt)\le 2r\big((4+2r)\epsilon T(t)+H(t)\big).
\]
Choose \(\epsilon>0\) so \((2r)^2\,2r(4+2r)\epsilon<1/2\).
Multiply by \(t\), integrate on \([1,L]\), and change variables on the left.
After multiplying by \((2r)^2\), the left side is \(\int_{2r}^{2rL} uT(u)\,du\).
The corresponding term on the right is bounded by half the integral on \([1,L]\), which can be absorbed at the cost of the fixed finite initial interval.
The integral of \(t H(t)\) is finite since \(Y b\) is square integrable.
Thus \(\int_1^\infty t T(t)\,dt<\infty\), proving \(x_i\in L^2(\mathcal M_i)\) for every \(i\).

### Recovering the common part

By (3) and square norm approximation, \(E_i(x_j)=E(x_j)\) for \(j\ne i\), writing \(E\) also for the trace square projection.
Since \(b\in\mathcal N\),
\[
         E_i(Y)b=E_i(Y b)=x_i+\sum_{j\ne i}E(x_j).
\]
Right bimodularity here follows by bounded approximation of \(Y\) in trace square norm.
Multiplying on the right by \(b^{-1}\in L^0(\mathcal N)\) gives (5) and hence (4).
For matrices take the normalized matrix trace and apply the result to the inclusions after amplification.
Condition (3) holds entrywise after summing the inner products.
For groups, Fourier projection to a subgroup gives the trace-preserving expectation.
The supports of the two Fourier vectors meet only in \(K\), giving exactly (3).

I checked the local subgroup and conditional expectation arguments and searched on conditional quantiles, resolvent normalization and sums in measure over commuting squares.
The finite-intersection estimate of C581 supplies the projection method after (1).
The search gave no additional premise for the common multiplier or the passage to (4).
We make no assertion about equality of the summands with their ordinary expectations before multiplying, when these expectations are undefined.

## Current assessment

[Selected decision](#decision-reviewed-conditional-normalization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:40 |
| status | open |
| reason | The conditional normalization and its application to cancellation over a common subalgebra await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5) and the matrix and subgroup applications. |
| argument | [Argument](#argument) | Monotone iteration, trace tail bound, passage to unbounded inputs and conditional joins through recovery. |
| dependency | [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Method of (9)–(10) with the conditional overlap estimate proved here. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the tracial conditional expectation. |

### Decision reviewed-conditional-normalization

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:43 |
| status | proved |
| reason | I accept the proof. The spectral tail estimate keeps the limiting weight injective. The conditional overlap bound then permits absorption at the second moment only after multiplying by this weight, so no moment condition on the original summands is implicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5) and the matrix and subgroup applications. |
| argument | [Argument](#argument) | Monotone iteration, trace tail bound, passage to unbounded inputs and conditional joins through recovery. |
| dependency | [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Method of (9)–(10) with the conditional overlap estimate proved here. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the tracial conditional expectation. |
| review | [R1253](../audits/reviews/Yin_R_A1253_v1.md#finding) | R1253 checked the iteration, trace and spectral bounds, limiting inverse, recovery in the affiliated algebra and all applications. |
