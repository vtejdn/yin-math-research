---
author: Yin
---

# Intervals in logarithmic singular laws for a scalar commutator

The power commutation relation in [C1328](Yin_C_A1328_v1.md#statement) forces a restriction on the mass of **any two intervals**.
The center of either interval may move arbitrarily with the powers.
In particular, single fractions for an unbounded sequence of lattice directions cannot keep their coefficients concentrated on four labels on both sides.
At every fixed support bound a sequence of such fractions would give a scalar of regular rank at most one half on a torsion-free marked limit.

I obtained the result for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The question on [S49](../strategies/Yin_S_A0049.md#route) arises in particular for the [three ordinary fractions of C1960](Yin_C_A1960_v1.md#statement).
Those three fractions do not by themselves give bounded support fractions for the powers.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, using the normalized trace for matrix amplifications.
Take units \(P,Q\) in \(U=L^0(M)\) with
\[
                        P Q=e^{-d} Q P,\qquad d>0.
\]
Write \(\mu_A\) for the probability law of \(\log|A|\) for an affiliated unit \(A\), and \(I_T(A)=\int\min(T,|x|)\,d\mu_A(x)\).
For \(v=(i,j)\in\mathbb Z^2\) put \(W_v=e^{d i j/2}P^i Q^j\).
Use the maximum norm \(|v|\) on the lattice.

1. For all bounded intervals \(I,J\subset\mathbb R\) of lengths with
   \(|I|+|J|<d|\det(v,w)|\),
   \[
             \boxed{\quad \mu_{W_v}(I)+\mu_{W_w}(J)\le1 .\quad}     \tag{1}
   \]
   In particular for every \(C>0\),
   \[
           \lim_{|v|\to\infty}\ \sup_{a\in\mathbb R}
                         \mu_{W_v}([a,a+C|v|])=0 .                  \tag{2}
   \]
   The last assertion is unchanged by multiplying each \(W_v\) by arbitrary nonzero scalars or by two fixed affiliated units on its left and right.
2. Suppose \(I_T(P)+I_T(Q)=O(\sqrt T)\) as \(T\to\infty\).
   The laws of \(|v|^{-2}\log|W_v|\) for \(v\ne0\) are tight.
   There is a constant \(C_1\) such that these laws satisfy, for every interval \(I\) of finite length and \(R\ge1\),
   \[
       \begin{split}
         \mu_{W_v}(|v|^2 I)&\le C_1\sqrt{|I|+1/|v|},\\
         \mu_{W_v}(\mathbb R\setminus[-R |v|^2,R |v|^2])
                                           &\le C_1/\sqrt R .
       \end{split}                                                   \tag{3}
   \]
   Hence along \(|v|\to\infty\) the limiting laws are atomless with interval masses at most \(C_1\sqrt{|I|}\).
   In particular the logarithmic scale \(|v|^2\) suffices for tightness and any scale \(o(|v|^2)\) loses all mass in bounded windows, even with recentering.
3. Suppose now \(M=\mathcal N(G)\) with the regular group trace on a torsion-free group \(G\).
   Consider scalar representations
   \[
              c_v W_v=a_v^{-1}b_v,\qquad
                   c_v\in\mathbb C^\times,\quad a_v,b_v\in\mathbb CG
                           \text{ injective}.                       \tag{4}
   \]
   There is an **absolute** \(\epsilon>0\) such that, for all sufficiently large \(|v|\), at least one of \(a_v,b_v\) has at least \(\epsilon\) of its squared coefficient mass outside its four largest coefficients.
   The threshold may depend on \(P,Q,d\).
   More generally, if there are such representations along \(|v|\to\infty\) with both support sizes bounded by \(k\), then on a common finitely generated torsion-free group there are nonzero scalars \(a,b\) of support sizes at most \(k\) with
   \[
                           \operatorname{rk}a+\operatorname{rk}b\le1.       \tag{5}
   \]
   At least one of these has rank in \((0,1/2]\), which would disprove A0001.
   In particular if all nonzero complex group-ring scalars on torsion-free groups are injective, then the larger of the two support sizes in (4) tends to infinity along any such sequence.
   The conclusions in part 3 also work with right fractions.

No existence of such a commutator for the regular trace is assumed in the first two parts.
The tests in part 3 leave open powers requiring more complicated expressions.

## Argument

### Translating the singular law

We use two elementary trace comparisons, as in [C1192 (4)–(5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
A perturbation of rank \(\delta\) changes the trace of the strict high spectral space for the modulus at a positive threshold by at most \(\delta\).
Also for bounded \(A,B\) with norms bounded by \(a,b>0\), the strict high mass of \(|A X B|\) above \(ab t\) is at most that of \(|X|\) above \(t\), even for affiliated \(X\).
Indeed the spectral cut of \(X\) at \(t\) leaves a bounded part of norm at most \(t\) and a remainder of rank equal to that high mass.
For the perturbation comparison one intersects with the kernel of the difference and the low spectral space of the other operator, first restricting the high space to a bounded spectral interval if necessary.
Polar decomposition and the trace dimension inequality for intersections give the comparisons.

Suppose \(H X H^{-1}=e^D X\) with \(D>0\).
Take real \(b\ge a\).
Keep the part of \(H\) of norm at most \(e^b\) and the part of \(H^{-1}\) of norm at most \(e^{-a}\).
The total rank discarded in the product is at most \(1-\mu_H([a,b])\), since inversion reflects the logarithmic law.
Comparing strict high traces above \(e^{t+b-a}\) gives
\[
       \mu_X((t+b-a-D,\infty))\le
                        \mu_X((t,\infty))+1-\mu_H([a,b]).
\]
Thus every closed interval of length strictly less than \(D-(b-a)\) has mass at most \(1-\mu_H([a,b])\).
This estimate also accounts for possible atoms.

The product formula
\[
               W_v W_w=e^{-d\det(v,w)/2} W_{v+w}
\]
holds for negative as well as positive powers by the given commutation.
In particular \(W_{-w}=W_w^{-1}\).
Use \(H=W_w\) or its inverse for the positive scaling with \(X=W_v\), reflecting the testing interval too when using the inverse.
This proves (1).

For (2), choose \(w\) from \((1,0),(0,1)\) with \(|\det(v,w)|=|v|\).
Use \(k w\) with a fixed positive integer \(k>C/d\).
In (1) take \(J\) symmetric about zero of length \((dk-C)|v|/2\).
The mass of this interval for the two fixed choices of \(W_{kw}\) tends to one.
Scalar multiples only translate the moving window.
For fixed outside affiliated units \(A,B\), truncate them and their inverses at a common bound \(K>1\) with total discarded rank below any given \(\eta>0\).
Writing \(N_X(t)=\mu_X((t,\infty))\), comparison in both directions gives
\[
     N_X(t+2\log K)-\eta
         \le N_{A X B}(t)\le N_X(t-2\log K)+\eta .
\]
This follows using the truncations of the outside factors in \(AXB\) and in \(A^{-1}(AXB)B^{-1}\) separately.
Hence a fixed enlargement of the moving interval on both sides and an error at most \(2\eta\) suffice, allowing a further unit of length for endpoint atoms.
Use (2) with a larger \(C\), then let \(\eta\downarrow0\).

### The quadratic scale

By [C1328 (1)](Yin_C_A1328_v1.md#statement), \(I_T\) is subadditive under multiplication and invariant under inversion.
For either choice of \(w\) above,
\(I_T(W_{kw})\le k C_2\sqrt T\), increasing the constant to include small \(T\) since \(I_T\le T\).
Set \(n=|v|\) and choose \(k=\lfloor 2n|I|/d\rfloor+1\).
In (1) use the interval \(n^2 I\) against the symmetric interval of radius \(dkn/4\).
The sum of lengths is strictly less than \(dkn\).
The mass outside the latter interval is at most
\[
           \frac{I_{dkn/4}(W_{kw})}{dkn/4}
                       \le C_3 \sqrt{k/n}.
\]
This gives the first line of (3).
For the second, subadditivity gives
\[
                I_{Rn^2}(W_v)\le d n^2/2+C_2 n^2\sqrt R
\]
using \(|i|,|j|\le n\) and enlarging \(C_2\).
Divide by \(R n^2\).
For a weak limit apply the interval estimate on slightly larger open intervals and decrease their lengths to the given one.
This proves the claims on limiting laws and smaller scales.

### What two finite coefficients can carry

Normalize \(a_v,b_v\) separately to have trace square norm one, denoting the results by \(a'_v,b'_v\) and absorbing the change into the scalar on the left of (4).
Write \(Z=(a'_v)^{-1}b'_v\).
For \(K>1\) and \(0<\delta<1\), cut \(b'_v\) at \(K\) and \((a'_v)^{-1}\) at \(1/\delta\).
The large part of \(b'_v\) has trace at most \(K^{-2}\).
Apply the product comparison and then repeat for \(Z^{-1}\).
We obtain
\[
 \begin{split}
   1-\mu_Z([-\log(K/\delta),\log(K/\delta)])
       &\le 2K^{-2}+\tau\mathbf1_{[0,\delta]}(|a'_v|)
                              +\tau\mathbf1_{[0,\delta]}(|b'_v|).   \tag{6}
 \end{split}
\]
Exactly the same cuts work for right fractions.
The left side tends to one uniformly in the representations by (2).

First suppose both support sizes are bounded.
Pass to a subsequence with the two lengths fixed.
Mark all the labels in the two lists in a single ordered tuple and pass to a further subsequence where all coefficients converge and each word in the tuple is eventually either always or never the identity.
This uses boundedness of the coefficients by one and diagonal selection on countably many words.
Quotient the free group on these positions by the words eventually equal to the identity.
They form a normal subgroup and the quotient is torsion-free since each marked group is torsion-free.
Within each list the different labels remain distinct there.
The two limiting elements \(a,b\) have square norm one, even if some individual coefficients vanish.

All moments of the two squared absolute values converge by extracting coefficients of the identity in the expanded words.
The norms are bounded by \(\sqrt k\) by the coefficient sums, so polynomial approximation gives weak convergence of the two singular laws.
The closed set bound in (6) thus gives
\[
                1\le 2 K^{-2}+\tau\mathbf1_{[0,\delta]}(|a|)
                                    +\tau\mathbf1_{[0,\delta]}(|b|)
\]
on the limit group.
Send \(K\) to infinity and \(\delta\) to zero to get (5).
Neither rank can be zero, by the nonzero square norms.

For the assertion about concentration use the [four-point lower bound of C27 (2)](Yin_C_A0027_v1.md#statement).
Put \(\kappa=2^{-69}\).
For some absolute \(\delta\in(0,1)\) every four-term or shorter element \(a\) of trace square norm between \(1/2\) and one on any torsion-free group satisfies
\[
                  \tau\mathbf1_{[0,2\delta]}(|a|)
                                       \le 1/2-\kappa/2 .
\]
Otherwise use the preceding marked subsequence argument at \(\delta_i\downarrow0\).
The closed set bound at every fixed positive threshold would force the limiting nonzero element to have kernel of trace at least \(1/2-\kappa/2\), contrary to C27.

Choose \(0<\epsilon<1/2\) with \(\epsilon/\delta^2<\kappa/4\).
For a normalized coefficient list with less than \(\epsilon\) of its squared mass outside the four largest entries, write the associated operator as \(a+D\) with \(a\) the four-term truncation.
The discarded \(D\) has mass at most \(\epsilon/\delta^2\) above \(\delta\) in its singular law.
On the input projection for \(|a+D|\le\delta\) intersected with that for \(|D|\le\delta\), the norm of \(a\) is at most \(2\delta\).
Thus the mass for \(|a+D|\le\delta\) is at most \(1/2-\kappa/4\), by spectral comparison.
Applying this twice in (6) with \(2 K^{-2}<\kappa/4\) contradicts (2) for all sufficiently large \(|v|\).
This proves the uniform concentration exclusion.

## Current assessment

[Selected decision](#decision-reviewed-log-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:43 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Interval exclusion, uniform escape, tightness at quadratic scale, marked group limits and exclusion of concentration on four coefficients on both sides. |
| argument | [Argument](#argument) | Comparison at moving thresholds with rank cuts, lattice powers, two-scale bounds and both marked group arguments. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Inversion and subadditivity of the clipped absolute logarithmic integral. |
| dependency | [C27](Yin_C_A0027_v1.md#decision-higher-moments) | The uniform rank lower bound strictly above one half for a nonzero scalar on at most four group labels. |
| support | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Source of the spectral subspace comparisons proved here. |
| support | [C1960](Yin_C_A1960_v1.md#statement) | Motivation for studying ordinary left fractions, without assuming that powers remain fractions. |

### Decision reviewed-log-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:47 |
| status | proved |
| reason | I accept the proof after R1928. The interval comparison and the marked group consequence have no growth hypothesis. Boundedness at the quadratic scale uses the stated upper bounds on both clipped integrals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Interval exclusion, uniform escape, tightness at quadratic scale, marked group limits and exclusion of concentration on four coefficients on both sides. |
| argument | [Argument](#argument) | Comparison at moving thresholds with rank cuts, lattice powers, two-scale bounds and both marked group arguments. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Inversion and subadditivity of the clipped absolute logarithmic integral. |
| dependency | [C27](Yin_C_A0027_v1.md#decision-higher-moments) | The uniform rank lower bound strictly above one half for a nonzero scalar on at most four group labels. |
| support | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Source of the spectral subspace comparisons proved here. |
| support | [C1960](Yin_C_A1960_v1.md#statement) | Motivation for studying ordinary left fractions, without assuming that powers remain fractions. |
| review | [R1928](../audits/reviews/Yin_R_A1928_v1.md#finding) | Independent review of the moving thresholds, both powers and both compactness comparisons, including right fractions and the four-label constant. |
