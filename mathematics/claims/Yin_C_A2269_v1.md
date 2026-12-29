---
author: Yin
---

# Summing the delays between two observations at one translation

The [A0009 construction](../tasks/Yin_T_A0009_v4.md#decision-reviewed-marked-walks) tests for a response after a finite trigger.
One multiplicity suffices for the complex rank question.
To test logarithmic integrability we can use the same two readings at increasing multiplicities and charge for the delay between them.
Apart from the first multiplicity, arbitrarily late triggers are free.
Each lower estimate of the cost uses only finitely many readings.
The estimates survive errors in the moment data with precision independent of the observation time.

I obtained this deduction for Yin on 29 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S110](../strategies/Yin_S_A0110.md#route) and [S111](../strategies/Yin_S_A0111.md#route).

## Statement

### Two finite observations

Let \(B\) be an \(n\)-square matrix from the [larger test list of C2258](Yin_C_A2258_v1.md#tests), with \(n\ge1\).
Thus the entries are sums of signed terms \(1,s_1,s_2\) over a marked pair in a discrete group, with at most three terms per row and per column.
The estimates for a single matrix allow torsion.
Use the regular group trace summed on matrix diagonals, denoted by \(\mathrm t\).
Write
\[
  H=B^*B/9,\qquad u(t)=\mathrm t\,\mathbf1_{[0,e^{-t}]}(H),\qquad
  q(s)=\int_0^\infty \mathbf1_{\{u(t)>s\}}\,dt\quad(s>0).
\]
Here \(H\) is a positive contraction and \(u\) counts the kernel.

**Definition.**
At integer multiplicity \(M\ge1\), apply C2258 (1) at \(g=\beta\) to \(B^{\oplus M}\).
Put \(d=nM\), let \(m\) be the least power of two at least \(12d\), and set \(j=3d-2,\ N=3d-1\).
Use degrees \(h,k\ge1\), one more than the walk times.
Use either of the following conventions throughout.

| Readings | Trigger at \(h\) | Response at \(k\) |
| --- | --- | --- |
| Exact | \(S_{h-1}>1/3\) | \(a_{k-1}<1/(9m^2N)\) |
| [C2260 (7)](Yin_C_A2260_v1.md#uniform-precision) | \(\widetilde S_{h-1}>1\) | \(\widetilde a_{k-1}<d/(18m^2N)\) |

In the second row allow any probability law on \([0,1]\) at each reading whose moments through that degree are within \(1/(5000m)\) of
\[
            f_l=1-3d/m+(3M/m)\mathrm t((I-H)^l).
\]
Use one law for each whole sum.
The choice may vary with the type, degree and multiplicity.
Both rows use only [the original moment data](Yin_C_A2260_v1.md#computation-at-the-two-original-column-counts).
All conclusions below hold for every such choice.

Use the multiplicities
\[
               M_0=3,\qquad M_{i+1}=\lfloor 4 M_i/3\rfloor .
\]
At \(M_i\), select any trigger at \(h\) and any degree \(k\) with **no response at that degree**.
There is no requirement about earlier degrees.
Set \(D_i\) to the supremum over those pairs of
\[
       \log k \quad (i=0),\qquad \log^+(k/h)\quad(i>0),
       \qquad  \log^+(x)=\max\{0,\log x\}.
\]
An empty supremum here is zero.
Put
\[
          D(B)=D_0+\sum_{i\ge1}D_i/M_i,\qquad
          J_*(B)=\int_0^\infty \min\{3/20,u(t)\}\,dt .              \tag{1}
\]
Equivalently take a supremum of finite sums, choosing at most one pair at each selected multiplicity.
Even the comparisons with \(\log r\) for rational \(r>0\) in the exact version of this finite procedure reduce to word equalities and rational arithmetic by clearing the denominators in the weights.
No decision procedure for the group word problem is assumed.

### Estimates and two scopes

If \(B\) is injective, every \(D_i\) is finite.
For an absolute constant \(C\),
\[
 \boxed{\quad J_*(B)\le D(B)+C\log(n+1),\qquad
              D(B)\le C\big(J_*(B)+\log(n+1)\big) .\quad}           \tag{2}
\]
These estimates allow \(+\infty\).
In particular with \(\mathcal P\) denoting the omitted-zero logarithmic determinant,
\[
   J_*(B)\le 2n\log3-2\mathcal P(B)\le (20n/3)J_*(B).              \tag{3}
\]
If \(B\) has nullity at least one, no trigger occurs, so \(D(B)=0\).
No assertion of (2) or (3) is made for singular inputs.

Use **all** the indicated tests \(B\) over **all** torsion-free groups, without presupposing injectivity, the nullity or a determinant bound.

1. [Complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) is equivalent to \(D_0<\infty\) on each test, or to \(D_i<\infty\) for every test and every \(i\).
2. Individual [determinant class](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) is equivalent to \(D(B)<\infty\) on each test.
   In this equivalence one may replace the first \(\log k\) by \(\log^+(k/h)\) as well.
3. Existence of finite lower bounds at bounded size and total absolute coefficient sum, equivalently at each fixed template, is equivalent to \(\sup_B D(B)<\infty\) at each fixed \(n\).
   Here the first cost is the absolute one in (1).

The equivalences persist if one merely asks for a permitted choice for each test, keeping the bound in part 3 uniform in the tests.
Part 3 concerns existence of finite constants and supplies no algorithm for them.
The estimates do not settle any of the three assertions.

## Argument

### A lower and an upper time at one multiplicity

Suppose \(B\) is injective.
For **any** \(M\ge1\) set
\[
             a=9/20,\qquad b=3/5,\qquad c=1/4 .
\]
Then every \(q(s)\) is finite by normality of the trace.
The following estimates are uniform over the two rows.

* There is a trigger at some \(h\) with \(\log h\le q(b/M)+C\log(d+1)\).
* All \(k\) with \(\log k>q(c/M)+C\log(d+1)\) give a response.
* No \(k\) with \(\log k<q(a/M)-\log32\) gives a response.                 (4)

For the last assertion take \(t<q(a/M)\) with \(ke^{-t}\le1/32\).
Then \(Mu(t)>a\), since the superlevel set defining \(q\) is an initial interval.
The input Gram matrix before the free change of basis is \(H^{\oplus3M}\) padded by \(m-3d\) zeros.
After the unitary change, its spectral projection through \(e^{-t}\) has summed trace \(m-3d+3Mu(t)\).
Its intersection with the \(N\) columns has trace at least \(3Mu(t)-1>7/20\), by the dimension inequality for projections.
On the intersection the quadratic form of \(Z^*Z\) is at most \(e^{-t}\).
Thus the spectral projection of \(Z^*Z\) through \(e^{-t}\) has at least that trace, by intersecting with its strict upper complement.

Use the [diagonal trace identity and signed estimate of C2254 v2](Yin_C_A2254_v2.md#a-rational-choice-of-columns).
For \(Q=I-Z^*Z\) and \(\mu=M\mathrm t(B^*B)/(3m)\) they give
\[
  a_{k-1}\ge\frac{\mu}{mN}\mathrm t(Q^{k-1})
       \ge\frac{d}{3m^2N}\frac7{20}\frac{31}{32}.                  \tag{5}
\]
Indeed each of the \(n\) columns is nonzero and the squared integral coefficients sum to at least one per column.
The factor \(31/32\) follows from Bernoulli's inequality.
Since \(217/1920>1/9\), the exact comparison fails.
The [error bound C2260 (6)](Yin_C_A2260_v1.md#computation-at-the-two-original-column-counts) costs at most \(1/(1000mN)\).
In units of \(d/(m^2N)\) this is at most \(24/1000\), which leaves more than \(1/18\).

For the first two assertions use the [spectral cutoff argument of C2258](Yin_C_A2258_v1.md#a-spectral-cutoff-from-finite-data).
If \(t>q(s/M)\), the summed trace strictly above \(e^{-t}\) in the padded Gram matrix is at least \(3d-3s\).
For \(s=b\) this exceeds \(j\) by at least \(1/5\), and for \(s=c\) it exceeds \(N\) by at least \(1/4\).
The full spectral projection is free from the corresponding constant column projection.
A difference in normalized traces of at least \(1/(5m)\) gives a lower bound \(1/(100m^2)\) for its compression by the free projection estimate in that argument.
Consequently
\[
  Y^*Y\ge \frac{e^{-t}}{100m^2}I\quad(s=b),\qquad
  Z^*Z\ge \frac{e^{-t}}{100m^2}I\quad(s=c).
\]
Use \(t=q(s/M)+1\) in each case.

For \(s=c\), \(a_{k-1}\le\|Q\|^k\le\exp(-ke^{-t}/(100m^2))\).
Taking \(k\ge100m^2e^t\log(100m^2N)\) suffices even after adding the error in (5), since \(1/100+24/1000<1/18\).
This gives the second assertion.

For \(s=b\) take \(v=\lceil100m^2e^t\log(10m)\rceil\).
The normalized \(j\)-column moment of degree \(v\) is at most \(1/(10m)\).
At degree \(h=2mv\), even the substitute law used for that reading gives a compressed moment at \(v\) below \(1/(8m)\), by [C2260 (3)](Yin_C_A2260_v1.md#compression-of-moments) with error at most \(1/(5000j)\) and \(m<24d\le24j\).
Now [C2260 (11)](Yin_C_A2260_v1.md#why-precision-need-not-grow) bounds the sum from below by \(2(1-1/(8m))^{2m}\ge3/2\) in both cases.
This proves the first assertion.

### Charging only the delay

For \(i>0\), (4) implies
\[
 \begin{split}
 q(a/M_i)-q(b/M_i)-C\log(nM_i+1)
             &\le D_i\le q(c/M_i)+C\log(nM_i+1),\\
 q(a/3)-\log64&\le D_0\le q(c/3)+C\log(3n+1).                    \tag{6}
 \end{split}
\]
For the lower bounds, when \(e^{q(a/M)}/32>1\) take the greatest integer strictly below this number, which is at least half the number.
Pair it with the trigger in (4), regardless of the ordering of the two degrees.
For smaller values use the zero lower bound.
Every \(D_i\) is finite by (4).

The ratios \(M_{i+1}/M_i\) lie in \([6/5,4/3]\), by direct inspection at \(3,4,5,6,7\) and the floor bound thereafter.
Hence \(\sum_i\log(nM_i+1)/M_i\le C\log(n+1)\).
The intervals \((a/M_i,b/M_i]\) for \(i\ge1\) cover \((0,3/20]\).
Indeed \(M_1=4\) and \(b/a=4/3\).
When \(0<u(t)\le3/20\), any covering interval contributes \(1/M_i\ge u(t)/b\) to
\[
       \sum_{i\ge1}\frac1{M_i}
         \big(\mathbf1_{\{u(t)>a/M_i\}}-\mathbf1_{\{u(t)>b/M_i\}}\big).
\]
For \(u(t)>3/20\) the initial interval of length \(q(a/3)\) covers all such \(t\).
Integrating and using (6) gives \(J_*\le D(B)+C\log(n+1)\).

In the reverse direction, for each \(u\ge0\),
\[
 \mathbf1_{\{u>c/3\}}+\sum_{i\ge1:\,M_i u>c}\frac1{M_i}
      \le C\min\{3/20,u\}.
\]
For the sum start the geometric bound at the first qualifying index.
Integration of the upper bounds in (6) now proves (2).
All sums under the integrals have nonnegative summands.
Finally \(\int u(t)\,dt=\mathrm t(-\log H)\) by integration on the positive spectrum and injectivity.
Since \(u\le n\), comparison with its truncation gives (3).

### From the observations to the two problems

For arbitrary torsion-free marks, if the nullity of \(B\) is at least one, the amplified rank \(3\operatorname{rk}(B^{\oplus M})\) is at most \(j-1\).
The [deficient case of C2258](Yin_C_A2258_v1.md#avoiding-both-transition-ranks) and its [perturbed version](Yin_C_A2260_v1.md#why-precision-need-not-grow) exclude the trigger.
These two estimates hold on arbitrary groups.
Together with the injective case this proves necessity in part 1.

If A0001 fails, [C781, test 1](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) supplies one \(B\) with nullity in \((4/27,5/27)\).
The input at \(M_0=3\) therefore has nullity in \((4/9,5/9)\).
The [simultaneous obstruction of C2258](Yin_C_A2258_v1.md#a-simultaneous-obstruction) and [C2260](Yin_C_A2260_v1.md#why-precision-need-not-grow) give a trigger and no response at any degree for every choice.
Thus even with the ratio in place of the first absolute cost, \(D_0\) is infinite.
This proves part 1.

For parts 2 and 3 use [C1397, part 1 at trivial finite subgroup](Yin_C_A1397_v1.md#statement).
Either determinant assertion implies A0001.
Then (2)–(3) on injective inputs and absence of triggers on the remaining inputs prove the required bounds.
For individual finiteness replacing the first term by the ratio maintains that implication.

Conversely it suffices by the same C1397 to test the determinant assertions on injective integral Gram matrices.
For an injective \(B\) the ratio version of \(D_0\) still suffices for individual finiteness because \(D_0<\infty\) already follows from (4).
We show explicitly how to pass from the sparse inputs to the required injective matrices at bounded complexity.

Given an injective integral square matrix \(W\) of size \(l\) with total absolute coefficient sum \(r\), restrict to the subgroup generated by its at most \(r\) labels.
Use the [two-generator embedding of C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
The labels become words in a pair of elements of a torsion-free group, of lengths bounded in terms of \(r\) alone.
Restriction and embedding preserve the spectral measure by the decomposition over right cosets.
Expand integral coefficients by repetition with signs.
As in the [sparse construction of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension), give each intermediate result a fresh variable and a defining equation.
Make copies by binary trees so each variable has at most two uses.
For an inverse letter \(s^{-1}\) use \(s w-v=0\) to define \(w\) from \(v\).
Add at most two terms at a time and impose one final output equation per original row.
This gives a square sparse \(B\) of size bounded in terms of \(l,r\), since each definition adds one row and one column.
The original inputs require no defining equations.
All defining pivots are units and elimination gives \(W\), so \(B\) is injective.

Solving the definitions on a spectral subspace \(|W|\le y\) gives a bounded invariant graph with unchanged dimension by projection onto the original inputs.
Its input norm has only increased and its output is that of \(W\) in the final rows.
Hence
\[
           \mathrm t\,\mathbf1_{[0,y]}(|W|)
                    \le \mathrm t\,\mathbf1_{[0,y]}(|B|)
\]
by dimension comparison with the strict upper complement.
This transfers the bound for the negative logarithmic integral of \(B\) to \(W\).
For \(B\) the negative part is bounded by \(\tfrac12\mathrm t(-\log H)\) since \(\|B\|\le3\).
Thus the required individual and uniform bounds follow from (2)–(3).
Uniformity over fixed templates and uniformity at bounded size and coefficient sum are equivalent since there are finitely many formal patterns there once the labels are replaced by at most \(r\) letters.
This proves the assertions without using rank as an admission test.

## Current assessment

[Selected decision](#decision-reviewed-delay-sum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:27 |
| status | open |
| reason | The one-multiplicity thresholds, covering argument and quantifiers of the two uniform tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conventions for the readings, two-sided comparison with the truncated spectral mass integral and three equivalences. |
| argument | [Argument](#argument) | One-multiplicity estimates, summing the delays, rank obstruction and passage to the determinant questions. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Uniform diagonal trace and signed lower estimate. |
| dependency | [C2258](Yin_C_A2258_v1.md#decision-reviewed-finite-implication) | Sparse input normalization, deficient case, simultaneous obstruction and free projection cutoff. |
| dependency | [C2260](Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Both series, moment stability, perturbation estimates and bounds on the sum. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Prescribed open interval for nullities and the sparse word construction. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | At trivial finite subgroup, either determinant problem reduces to injective tests and implies integer ranks. |
| dependency | [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Uniform coding of a finite list in a torsion-free group on a pair. |

### Decision reviewed-delay-sum

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:32 |
| status | proved |
| reason | I accept the proof after checking the covering of small masses, the two types of times, the uniformity over readings and the injective reduction against the independent finding. The absolute first cost appears in the uniform test. The equivalences supply no bound over the torsion-free class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conventions for the readings, two-sided comparison with the truncated spectral mass integral and three equivalences. |
| argument | [Argument](#argument) | One-multiplicity estimates, summing the delays, rank obstruction and passage to the determinant questions. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Uniform diagonal trace and signed lower estimate. |
| dependency | [C2258](Yin_C_A2258_v1.md#decision-reviewed-finite-implication) | Sparse input normalization, deficient case, simultaneous obstruction and free projection cutoff. |
| dependency | [C2260](Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Both series, moment stability, perturbation estimates and bounds on the sum. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Prescribed open interval for nullities and the sparse word construction. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | At trivial finite subgroup, either determinant problem reduces to injective tests and implies integer ranks. |
| dependency | [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Uniform coding of a finite list in a torsion-free group on a pair. |
| review | [R2236](../audits/reviews/Yin_R_A2236_v1.md#finding) | Independent inspection of both time comparisons, all quantifiers and the transfer to both tasks. |
