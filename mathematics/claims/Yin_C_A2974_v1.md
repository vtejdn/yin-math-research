---
author: Yin
---

# A single integral scalar and two weights force logarithmic error at each finite order

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested on 1 January 2027 UTC the norm dependence in [C2973](Yin_C_A2973_v1.md#finite-order-greater-than-one).
Requiring one tuple at both weights tests the two directions of a singular-value comparison.
Here the weights can depend on the input but remain fixed while the matrix approximations approach that input.

## Statement

### Error for all weights at once

Use the [finite table](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) of C2966, with \(s\) of infinite order in \(H\), and its regular join hypothesis.
At each input \(Y\) use the weighted subtracted gains \(G_n(\theta),g_N(\theta)\) in [C2972](Yin_C_A2972_v1.md#all-binary-tensor-mixtures), allowing \(A_1=B\) from the actual second selection even for approximate transport.
The data within an approximation are the same at every weight.
Take
\[
           E(Y)=\inf\limsup\sup_{0\le\theta\le1}
                                    |g_N(\theta)-G_n(\theta)|        \tag{1}
\]
over sequences with \(n,N\to\infty\), table errors \(\epsilon\to0\), transport errors \(\xi\to0\), rational assignments and \(\mathcal I_N\to0\).
The conclusions below hold also if one uses unrestricted real assignments without index requirements, or restricts to dyadic words with exact transport and only identity columns.
They also hold with \(\liminf\) replacing \(\limsup\).

* If \(q=\infty\), then \(E(Y)=0\) for every input.
* For each fixed \(2\le q<\infty\), the supremum of \(E(Y)\) over inputs of operator norm at most \(M\) grows as \(\log M\), with positive comparison constants depending only on \(q\), as \(M\to\infty\).
  The same holds with the total absolute coefficient sum in place of the norm.
  The upper bound applies to singular matrices of arbitrary size.
  Both lower bounds only need the powers of one boundedly invertible positive integral **scalar** in one group, described below.
* For \(q=1\), the supremum is infinite even at operator norm at most four, with varying size.

For the last two assertions one can keep the ambient input group torsion-free if \(H\) is.
Thus only infinite order allows arbitrarily accurate simultaneous approximation at every input.
For finite \(q>1\) every fixed compact subinterval of \((0,1)\) has bounded worst error independent of norm and size if one only takes the supremum there.

### A pair of moving weights

For \(2\le q<\infty\) put \(k=2q\) and
\[
             \Gamma=\left(\bigoplus_{H/\langle s^k\rangle}
                                              \mathbb Z\right)\rtimes H .
\]
There are an integral scalar \(Y\ge I\) in the regular algebra of this group and a number \(t>0\), depending on the order in the sense that the same expression in the first \(k\) coordinates works for every such table, with the following property.
For every \(l\ge1\), the input \(Y^l\) satisfies
\[
 \inf\liminf\max_{\theta\in\{\theta(lt),\,1-\theta((q-1)lt)\}}
            |g_N(\theta)-G_n(\theta)|
                  \ \ge\ \frac{lt}{4q}-\tfrac12\log 2,\qquad
                          \theta(x)=\frac1{1+e^{2x}}.                 \tag{2}
\]
All three classes of approximations above are allowed.
The omitted logarithm of each of these inputs is nonnegative.

## Argument

### What two weights see

First fix a boundedly invertible input and let the approximation index tend to infinity.
The regular matrices \(K_n\) converge to \(X=Y^*Y\) in norm with a common strictly positive lower bound.
It follows by differentiation of the trace logarithm on this interval that \(G_n(\theta)\) converges uniformly to \(f(X,s;\theta)\) in the [notation of C2973](Yin_C_A2973_v1.md#a-reference-value-at-every-weight).
For finite \(q\), round \(L=\phi(s)\) to a unitary \(U^q=I\) as in [C2968](Yin_C_A2968_v1.md#passing-the-bound-to-all-approximate-assignments).
The same argument gives \(\|B-U^*A_0U\|_{2,D}=o(1)\).
The ordinary weighted gains after subtraction therefore satisfy
\[
             \sup_\theta|g_N(\theta)-f(A_0,U;\theta)|=o(1).          \tag{3}
\]
Indeed the change in the first gain is controlled on the fixed positive interval by the same trace derivative.
For the two constant paths use the [one-position argument of C2961](Yin_C_A2961_v1.md#shifted-real-volumes), with the fixed lower bound in place of its shift.
The factor \(\theta\) is included in the positive multiplier of the second factor as there, and the sum over positions cancels the divisor \(N\).
After replacement the constant paths have gain \(O_Y(N^{-1/2})\) uniformly in \(\theta\) by [C2972 (3)](Yin_C_A2972_v1.md#all-binary-tensor-mixtures).
This proves (3) without a rate assumption on any of the approximations.

For \(D_0\) positive invertible and \(W\) unitary put
\[
              S=D_0^{1/2} W D_0^{-1/2},\qquad
              J_x(S)=\tau\left((\log|S|-x)_+\right) ,
\]
where the positive part is taken before the probability trace.
For \(x\ge0\),
\[
 \begin{split}
       |f(D_0,W;\theta(x))-J_x(S)| &\le\tfrac12\log2,\\
       |f(D_0,W;1-\theta(x))-J_x(S^{-1})|&\le\tfrac12\log2 .        \tag{4}
 \end{split}
\]
The first log sum is one half the trace of \(\log(I+e^{-2x}S^*S)\) minus \(\tfrac12\log(1+e^{-2x})\), by congruence.
For each log singular value \(z\), \(\log(1+e^{2(z-x)})/2\) is between \((z-x)_+\) and \((z-x)_++(\log2)/2\).
The second weight interchanges the summands and therefore uses \(W^*\) after conjugation.

For \(W^q=I,\ q\ge2\), use \(S^{-1}=S^{q-1}\).
The [product inequality of C1312 (4)](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) applied to \(q-1\) copies of \(e^{-x}S\) gives
\[
                         J_{(q-1)x}(S^{-1})\le(q-1)J_x(S).           \tag{5}
\]
The product inequality applies to ordinary matrices by using the trivial group and dividing by the common size.
Thus the second ordinary gain in (2) is at most \(q-1\) times the first, plus \(q(\log2)/2+o(1)\).
For the regular pair it suffices to find
\[
             f(X,s;1-\theta((q-1)lt))
                      -(q-1)f(X,s;\theta(lt))\ge lt/4               \tag{6}
\]
on \(Y^l\), where \(X=(Y^l)^*Y^l\).
Indeed the two errors with their absolute coefficients sum to at most \(q\) times their maximum.

### Putting a cyclic list of levels on commuting group elements

Let \(u_i\) for \(0\le i<k\) be the generators at the cosets \(s^i\langle s^k\rangle\), permuted cyclically by conjugation by \(s\).
Their law is product Haar measure on \(k\) circles under the [abelian Fourier representation](Yin_C_A0552_v1.md#intersections-and-countable-groups).
The ambient group is torsion-free when \(H\) is, by its torsion-free kernel.
Write \(x_i=u_i+u_i^{-1}\).
Almost everywhere there is a unique largest \(x_i\), whose index \(J\) is uniform by the continuous laws and permutation symmetry.
Substitution of \(s^{-1}u_i s=u_{i-1}\), reading indices modulo \(k\), changes this winning index from \(J\) to \(J+1\) modulo \(k\).

We first prescribe the real function \(e^{tJ}\) on this torus, with \(t\ge8q\log2\).
For its \(l\)-th power the log singular variable of the regular comparison is
\[
        z_l=lt\,(((J+1)\bmod k)-J).
\]
Indeed \(|Y^l s Y^{-l}|\) for a positive invertible torus function \(Y\) is \((s^{-1}Y^l s)Y^{-l}\) by commutativity.
The two values of \(z_l\) are \(lt\) with probability \((k-1)/k\) and \(-(k-1)lt\) with probability \(1/k\).
Consequently
\[
             \mathbb E(-z_l-(q-1)lt)_+-(q-1)\mathbb E(z_l-lt)_+
                        =(k-q)lt/k=lt/2.                             \tag{7}
\]

To pass to an integral scalar choose \(t=\log b\) with \(b\) a sufficiently large integer.
For odd \(d\) set
\[
 \begin{split}
       B_d(y)&=\sum_{h>d/2}^d\binom dh y^h(1-y)^{d-h},\\
       D_i&=\prod_{j\ne i} B_d((4+x_i-x_j)/8),\\
       Y&=8^{d(k-1)}\left(1+\sum_{i=0}^{k-1}(b^i-1)D_i\right).
 \end{split}
\]
As in [C2968 (5)](Yin_C_A2968_v1.md#scalar-tests-in-a-fixed-group), the polynomial takes values in \([0,1]\) on \([0,1]\) and tends to the upper-half indicator off \(1/2\), by the variance bound for the Bernoulli average.
Thus \(D_i\to\mathbf1_{\{J=i\}}\) almost everywhere.
The factor outside clears the integer denominators, and \(Y\ge I\) by pointwise positivity.
The logarithm of the parenthesis tends to \(tJ\) in \(L^1\) by bounded convergence at fixed \(b,k\).
Choose \(d\) once so that this last distance is at most \(t/(16q)\).

The external scalar factor cancels from the comparison, and conjugation preserves the probability trace.
The change of the log singular variable from \(z_l\) therefore costs at most \(lt/(8q)\) in \(L^1\).
Each positive part in (7) is one-Lipschitz.
The log singular law for the inverse is the reflection of the original one by polar decomposition.
Thus the regular difference of positive parts stays at least \(3lt/8\).
Using (4) costs at most \(q(\log2)/2\le lt/8\).
This gives (6) and proves (2).
The lower bound on \(Y\) guarantees the join condition and a nonnegative logarithm at every power.

### Uniform bounds and their limits

For the power family, \(\|Y^l\|\le\|Y^l\|_{\ell^1}\le\|Y\|_{\ell^1}^l\) with a fixed base greater than one.
Taking \(l=\lfloor\log M/\log\|Y\|_{\ell^1}\rfloor\) in (2) gives both logarithmic lower bounds for all sufficiently large \(M\).
The construction and the \(L^1\) approximation of the elementary torus functions depend only on \(q\).
The upper bounds are [C2973 (2)](Yin_C_A2973_v1.md#finite-order-greater-than-one) with \(R\le1+M^2\).
Infinite order is [C2972 (3)](Yin_C_A2972_v1.md#all-binary-tensor-mixtures).
For order one use \(\theta=1/2\) and [C2966 (3)](Yin_C_A2966_v1.md#tables-forcing-the-identity) with the [shear examples of C2951](Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear).
Replacing the auxiliary group of that shear by the given \(H\) uses only \(s\ne e\) to obtain the free product binomial, as in C2966.
The original matrices have norm at most three, giving shear norm at most four by adding the off-diagonal unitary block.
Their loss per column is unbounded, giving the order-one conclusion in every comparison class.

Finally at weights in \([a,1-a]\) for \(0<a\le1/2\), each averaged positive matrix is between \(2a\) and \(2(1-a)\) times the average at one half.
Thus the change in each normalized volume from one half is bounded solely in terms of \(a\).
Use the same approximations as [C2967 (2)](Yin_C_A2967_v1.md#a-bound-for-the-difference-after-subtraction), choosing the tensor order sufficiently large at each precision for the constant paths to have uniformly vanishing gain at all weights.
This gives the compact interval assertion.

## Current assessment

[Selected decision](#decision-reviewed-moving-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:33 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The simultaneous weight classification, unavoidable logarithmic error on powers of one integral scalar, lower bounds from just two weights, and the restriction away from endpoints. |
| argument | [Argument](#argument) | Uniform passage to a rounded power in finite order, opposing log tails for the two weights, a cyclic list of abelian levels, clearing denominators and applying the upper comparisons. |
| dependency | [C2972](Yin_C_A2972_v1.md#statement) | Weighted volumes at every tensor order and the infinite-order approximation. |
| dependency | [C2973](Yin_C_A2973_v1.md#statement) | The uniform norm bound for finite order greater than one. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Definitions and order-one equivalence. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Recovery at weight one half and control on compact subintervals. |
| dependency | [C2968](Yin_C_A2968_v1.md#decision-reviewed-sharp-orders) | Spectral rounding and the polynomial tests on exchanged lamps. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The shear preserving the logarithmic loss at bounded norm. |
| dependency | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Changing one tensor position at a time. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Positive logarithmic part for products over the trivial group. |
| dependency | [C552](Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) | Independent Haar coordinates on a free abelian subgroup. |

### Decision reviewed-moving-weights

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:38 |
| status | proved |
| reason | A finite-order solution has opposing positive log tails constrained by a product of q minus one factors. Two moving weights separate the two tails of a fixed abelian scalar at every power. The upper and lower bounds therefore have the same logarithmic order for each fixed finite order greater than one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The simultaneous weight classification, unavoidable logarithmic error on powers of one integral scalar, lower bounds from just two weights, and the restriction away from endpoints. |
| argument | [Argument](#argument) | Uniform passage to a rounded power in finite order, opposing log tails for the two weights, a cyclic list of abelian levels, clearing denominators and applying the upper comparisons. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Weighted volumes at every tensor order and the infinite-order approximation. |
| dependency | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The uniform norm bound for finite order greater than one. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Definitions and order-one equivalence. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Recovery at weight one half and control on compact subintervals. |
| dependency | [C2968](Yin_C_A2968_v1.md#decision-reviewed-sharp-orders) | Spectral rounding and the polynomial tests on exchanged lamps. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The shear preserving the logarithmic loss at bounded norm. |
| dependency | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Changing one tensor position at a time. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Positive logarithmic part for products over the trivial group. |
| dependency | [C552](Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) | Independent Haar coordinates on a free abelian subgroup. |
| review | [R2965](../audits/reviews/Yin_R_A2965_v1.md#finding) | Independent review of both limiting conventions and all three comparison classes, including uniformity, the sign of the level increments and the norm and coefficient bounds. |
