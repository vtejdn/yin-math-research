---
author: Yin
---
# A common scale at critical sampling on a free product

Suppose the sampled nullity formula on a free product has just the two endpoint maximizers at the sum of the support traces.
Then the two incoming weights at positive shift have a common scale, in the sense that their logarithms after centering by a single deterministic number form a tight family.
A separation of scales would give an interior maximizer.
In particular the conclusion holds for arbitrary positive summands from torsion-free abelian factors.

I obtained the criterion for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).

## Statement

Take \(K=B_1+B_2\), \(Y,A,Z_i=s+U_i\) as in [C1675](Yin_C_A1675_v1.md#statement), and suppose
\[
 q=p_1+p_2\le1,\qquad
 f_i(qv)<f_j^*(v)\quad (0<v<1,\quad \{i,j\}=\{1,2\}),             \tag{1}
\]
where \(f_i\) is the nullity function of \(R_i=\operatorname{supp}B_i\) on the factor and the conjugate is taken on \([0,1]\) as in [C1659](Yin_C_A1659_v1.md#statement).
Let \(b(s)\) be the lower median of the equally weighted mixture of the two laws of \(Z_i(s)\), the first level where its distribution function is at least \(1/2\).
Then \(A\) is injective almost surely and
\[
     \lim_{L\to\infty}\ \sup_{0<s\le1}\ \max_i
           \mathbb P\big(|\log(Z_i(s)/b(s))|>L\big)=0.              \tag{2}
\]
Both \(b(s)\to0\) and \(s/b(s)\to0\) as \(s\downarrow0\).
Condition (1) holds whenever \(f_i(x)=(x-p_i)_+\) on both sides, in particular on countable torsion-free abelian factors by [C1668](Yin_C_A1668_v1.md#statement).

## Argument

### Endpoint dimensions

Each \(f_i\) is nondecreasing and one-Lipschitz with \(f_i(0)=0\), \(f_i(1)=1-p_i\), so \(f_i^*(1)=p_i\) and \(f_i(q)\ge q-p_i=p_j\).
Equality follows from (1) by continuity at one.
Both objectives in [C1659 (2)](Yin_C_A1659_v1.md#statement) therefore have value zero at zero and one and are strictly negative inside.
Thus the compressed kernel has trace zero, giving injectivity.
For \(f_i(x)=(x-p_i)_+\) one has \(f_j^*(v)=p_j v\), and the inequality follows from \(p_i,p_j>0\).

For \(q<1\), writing \(f\) for the nullity on the free product, one has \(f(q)=0\) and \(f(x)\ge x-q\) by the full rank at one, so \(f'_+(q)=1\).
By [C1659 (1)](Yin_C_A1659_v1.md#statement) the projected root belongs almost surely to the closed span of the other selected columns.
Applying \(K^{1/2}\) and minimizing at root coordinate one gives \(U_1(0)+U_2(0)=0\) by [C1658](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors).
For \(q=1\) the incoming quantities are deterministic.
To see that both limiting branch costs are zero also here, use (1) of [C1675](Yin_C_A1675_v1.md#statement).
The left side tends to zero by injectivity.
If \(Z_j\) stayed bounded away from zero, the corresponding \(X_i\) would be uniformly bounded, contradicting the vanishing trace on \(R_i\) of positive dimension.
Thus \(b(s)\to0\) in all cases.

### A separation of two scales

Suppose along a sequence \(s\to0\) there are \(0<l<h\le2\) depending on the sequence index with \(l/h\to0\) and
\[
       \mathbb P(Z_i\le l)\to v_i,\qquad
       \mathbb P(l<Z_i<h)\to0,\qquad i=1,2.
\]
We show that the only possibilities are \((v_1,v_2)=(0,0),(1,1)\).
Call the three ranges low, middle and high, putting the endpoints in the low and high ranges.
If at least one \(v_i\) is positive, eventually \(s\le l\).
On coset \(i\) let \(F=E\mathbf1_{\{Z_j\le l\}}\), a Bernoulli set of probability tending to \(q v_j\).

First we claim
\[
                          v_i\in\partial f_i(q v_j),                 \tag{3}
\]
using supporting slopes in \([0,1]\).
For a lower bound take any \(0<y<qv_j\) and thin the low retained sites away from the entering site to independent bits of probability \(y\).
With probability \(f'_{i,-}(y)\) the entering column has a square summable kernel relation of root value one supported there and at the root by C1659.
This relation can also be used for \(B_i^{1/2}\), and the branch cost is at most \(l\) times the squared norm of its other coefficients.
Truncation is permitted by boundedness.
One can take the least norm solution, obtained by normalizing the projected root in the relation space.
Its norm on this event has a fixed law independent of the sequence index.
Hence the probability of \(Z_i\ge h\) on the relation event tends to zero.
Letting \(y\uparrow qv_j\) gives the lower supporting slope, with zero used at the left endpoint.

For the upper bound suppose some \(v_k>0\), the all-zero case of the conclusion already being settled.
Take \(qv_j<y<1\) if possible and enlarge the low and middle retained sites away from the entering site to independent bits of probability \(y\).
Both couplings can be made site by site with fresh independent uniform variables, by independence of incoming weights and bits on this coset.
Let \(d\) be the distance of the root column of \(B_i^{1/2}\) to the closed span for the enlarged set.
The remaining selected sites cost at least \(h\) per unit squared coefficient.
By the [branch minimum](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors), allowing the enlarged set for free gives
\[
            U_i\ge\inf_{z\ge0}\{(d-z)_+^2+h z^2\}
                       =h d^2/(1+h),
\]
since the remaining coefficients of norm \(z\) can reduce the distance by at most \(z\).
The law of \(d\) is fixed and its mass at zero is \(f'_{i,+}(y)\).
For the latter fact, the closed span test for \(B_i^{1/2}\) equals the one for \(R_i\) by [the dimension argument in C1658](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors), conditioning on root omission in a full sample of probability \(y\).
Thus \(v_i\le f'_{i,+}(y)\).
Letting \(y\downarrow qv_j\) gives the upper supporting slope, with one used at the right endpoint.
This proves (3), since the respective one-sided derivatives of a convex function are continuous from the indicated sides.

### Counting the low part of the incoming diagonal

In the coset notation of C1675 set \(L_i=Z_j^{1/2} C_i^{-1} Z_j^{1/2}\) on \(E\).
We claim
\[
                            \mathrm t_E(F L_i)\to f_i(qv_j).         \tag{4}
\]
For the lower bound \(L_i\) is identity on the image under \(Z_j^{1/2}\) of the kernel of \(F B_i F|_F\).
This follows from \(B_i w=0\) there.
The image lies in \(F\) and its dimension is the original one, giving the lower bound by continuity of \(f_i\).

For an upper bound raise the middle weights on \(E\) to \(h\).
This changes the inverse of \(C_i\) by rank at most the trace of the retained middle set, which tends to zero.
Within \(F\) the outside square root factors are unchanged, and the difference of the two compressed positive contractions therefore has trace tending to zero.
For the modified weights, minimizing over \(E-F\) for a fixed \(w\) on \(F\) costs at least
\[
      \langle Z_j w,w\rangle+\frac{h}{1+h}\|B_i^{1/2}w\|^2
\]
by the preceding scalar minimization with \(d=\|B_i^{1/2}w\|\).
The inverse of this minimized form dominates the compression of the inverse to \(F\), by the Schur complement identity.
After conjugation by \(Z_j^{1/2}|_F\), the trace is bounded above by
\[
             \mathrm t_F\left(I+\frac{h}{(1+h)l}F B_i F|_F\right)^{-1}.
\]
Indeed \(Z_j^{-1}|_F\ge l^{-1}I_F\), and in the product with \(F B_i F|_F\) the two orders of the square root factors give the same spectral trace by polar decomposition.

This last trace tends to \(f_i(qv_j)\).
For fixed site probability \(qv_j\) the assertion is monotone convergence to the kernel trace.
Changing the probability by \(\rho\) changes the trace by at most \(|\rho|\), uniformly in the multiplier.
Couple the sites by inclusion.
The dimension below any cutoff on the smaller corner is at most that on the larger one by quadratic form comparison, and falls short by at most the trace difference by intersecting with the smaller domain.
Integration for the decreasing scalar resolvent with range in \([0,1]\) proves the bound.
This completes (4).

### Excluding interior probabilities

The diagonal formula of [C1675](Yin_C_A1675_v1.md#diagonal-fractions) gives \(\mathrm t_E(F L_i)=q\mathbb E[\mathbf1_{\{Z_j\le l\}}Z_j/D]\).
Summing over the two types, middle events give a vanishing contribution.
On a low-high pair the contribution inside the expectation is at most \(l/h\).
On a low-low pair it is \(1+s/D\), and \(q\mathbb E[s/D]\to0\) by injectivity.
Independence and (4) yield
\[
            f_1(qv_2)+f_2(qv_1)=qv_1v_2 .
\]
By (3) this means \(f_i(qv_j)=f_j^*(v_j)\) for both orders.
Thus (1) excludes interior values.
A mixed endpoint pair is impossible since the right derivative at zero is zero for a nonzero support projection by C1659.
This proves the assertion about the two scales.

If (2) fails there are \(L_n\to\infty\) and a sequence of shifts with a fixed positive mixture mass either above \(e^{L_n}b(s)\) or below \(e^{-L_n}b(s)\), on a subsequence with the same side.
Since \(s\le Z_i\le2\), these shifts tend to zero.
Between that level and the median on the logarithmic axis divide the interval into \(\lfloor\sqrt{L_n}\rfloor\) equal intervals.
One open interval has mixture mass tending to zero.
Its exponentiated endpoints give \(l,h\) as above, with positive mixture masses bounded away from zero on both sides by the median and the chosen tail.
Take a subsequence on which both low probabilities converge.
This contradicts the preceding exclusion and proves (2).
Finally (2) gives \(D\le C b(s)\) with probability at least \(1/2\) for a fixed \(C\).
Thus \(s/b(s)\to0\) follows from \(q\mathbb E[s/D]\to0\).

## Current assessment

[Selected decision](#decision-reviewed-common-scale)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:50 |
| status | open |
| reason | The couplings at discontinuities, the trace comparison for separated weights and the resulting tightness await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tightness of the logarithms about a common median under strict inequalities for the nullity curves, with both limits for that median. |
| argument | [Argument](#argument) | Separate a putative pair of scales by an interval of negligible mass, identify the two supporting slopes and the low diagonal traces, and exclude all interior maximizers. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch variational problem and closed span for the positive operators and their supports. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Exact nullity and one-sided derivative probabilities. |
| dependency | [C1668](Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Example of the two rank curves on torsion-free abelian groups. |
| dependency | [C1675](Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) | Incoming diagonal traces and the dimension identity including full retention. |

### Decision reviewed-common-scale

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:54 |
| status | proved |
| reason | I accept the proof after independent inspection of the low and high couplings, the limiting trace at a separation of scales, the two endpoint cases and both median limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tightness of the logarithms about a common median under strict inequalities for the nullity curves, with both limits for that median. |
| argument | [Argument](#argument) | Separate a putative pair of scales by an interval of negligible mass, identify the two supporting slopes and the low diagonal traces, and exclude all interior maximizers. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch variational problem and closed span for the positive operators and their supports. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Exact nullity and one-sided derivative probabilities. |
| dependency | [C1668](Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Example of the two rank curves on torsion-free abelian groups. |
| dependency | [C1675](Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) | Incoming diagonal traces and the dimension identity including full retention. |
| review | [R1636](../audits/reviews/Yin_R_A1636_v1.md#finding) | Full proof of the common scale criterion with its application to torsion-free abelian factors. |
