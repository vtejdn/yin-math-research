---
author: Yin
---

# The omitted logarithm from ordinary norms of products of free pivots

For each number of copies form a single scalar product using only bounded leading inverses in a free extension.
Its trace, trace square norm and operator norm have the same exponential rate.
The logarithm of that rate recovers the original logarithmic integral off zero with an explicit rank correction.
Along doubling, the normalized negative logarithms for the first two measurements increase to their limits.

I obtained the formula on 27 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
For injective matrices the trace square norm has a second interpretation by [C2018](Yin_C_A2018_v1.md#the-two-task-consequences).
It uses only the regular initial values in a power series test.
Keeping the number of copies fixed then tests a much weaker form of control than bounding the rates uniformly as the number of copies varies.

## Statement

Let \(H\) be a positive contraction of size \(m\ge1\) over the group von Neumann algebra of a discrete group \(G\).
Use group trace \(\tau\), summed trace \(\mathrm t\), normalized matrix trace \(\tau_m\) and
\[
        r=\mathrm t(\operatorname{supp} H),\quad p=r/m,\quad
        L=\int_{(0,1]}-\log x\,d\mu_H(x),\qquad
        h(p)=-p\log p-(1-p)\log(1-p)
\]
with \(\mu_H\) in summed trace and \(0\log0=0\).
For \(N\ge1\) put \(M=mN,\ l_N=\lfloor Nr\rfloor\).
Use the basis of [C1693](Yin_C_A1693_v1.md#statement) on the \(N\) copies \(H^{\oplus N}\), and take the scalar pivots \(s_{N,j}\) in [C1695](Yin_C_A1695_v1.md#statement), starting at zero.
Keep the first \(l_N\), precisely the whole units of positive trace.
They are injective contractions.
Define
\[
             P_N=s_{N,0}\cdots s_{N,l_N-1}\in M_{G*\mathbb F_2},
\]
using the identity for an empty list.
In dyadic sizes \(M\), if \(H\) has rational group-ring entries, \(P_N\) uses only rational group-ring operations and inverses of boundedly invertible matrices over the rational group ring.

For any of \(b_N=\tau(P_N),\ \|P_N\|_2,\ \|P_N\|\), respectively, with \(\|X\|_2^2=\tau(X^*X)\), one has
\[
 \boxed{
      L+m h(p)=\sup_{N\ge1}\frac{-\log b_N}{N}
                  =\lim_{N\to\infty}\frac{-\log b_N}{N}.
 }                                                                    \tag{1}
\]
All three numbers \(b_N\) are strictly positive.
For the first two choices \(b_{2N}\le b_N^2\).
Every finite value of \((-\log b_N)/N\) is a lower estimate of the corrected loss, including when the latter is infinite.
One may restrict the supremum and limit to powers of two.
Over any nonempty family the supremum of the corrected loss equals the limit of the suprema of these estimates, including infinity.

Here are two consequences for integral matrices of fixed size and bounded total coefficient sum.

* For \(A\) square use \(H=A^*A/D^2\) padded by an identity to the least dyadic size at least its size, with \(D\ge1\) an integer bound on the total sum.
  The two torsion-free questions of A0006 are equivalent to \(b_N\ge e^{-C N}\) for the corresponding tests with \(C\) allowed to depend on the input or only on the two bounds, respectively.
  One may use just injective inputs.
  Then every pivot occurs and, for dyadic \(N\), \(1/b_N\) for the trace square norm is exactly the maximum radius in the integral recurrence of [C2014 (3)](Yin_C_A2014_v1.md#statement) on \(N\) copies with this padding and scaling, restricting the initial scalar to the regular closure.
* The existence, for every fixed size and coefficient bound, of a common **positive** lower bound for \(\|P_1\|_2\) on the injective torsion-free inputs is equivalent to continuity of **all complex matrix ranks** on the space of torsion-free marked groups for each fixed finite marking and word matrix.
  It is also equivalent to this positive lower bound separately at every fixed \(N\).
  No rate in \(N\) follows here.

In the radius description use the block construction for the repeated padded contraction itself with a common integer clearing the denominators.
The rank condition in the second item concerns convergence under eventual agreement of all word tests, not integrality of the ranks.

## Argument

### The means and the variance in a short interval

When \(H=0\) the list is empty for every \(N\) and (1) holds.
Otherwise take
\[
             f(u)=\log S_H(-u),\qquad 0<u<p
\]
using the [real transform of C1694](Yin_C_A1694_v1.md#statement).
This function is nonnegative, nondecreasing and continuously differentiable up to the left endpoint with \(f(0)=-\log\tau_m(H)\).
Indeed write \(x=x_H(u)\) and \(R=H(H+xI)^{-1}\), so \(\tau_m R=u\) and \(f=\log((1-u)/(ux))\).
Then
\[
                f'(u)=\frac{1}{\tau_m(R(1-R))}
                             -\frac{1}{u(1-u)}\ge0
\]
by differentiation and \(\tau_m(R^2)\ge u^2\).
For any nonzero positive contraction \(B\) in a tracial state with first two moments \(m_1,m_2\), the corresponding function has expansion
\[
                 \log S_B(-u)=-\log m_1+
                      (m_2/m_1^2-1)u+O(u^2).
\]
In fact \(u=m_1/x-m_2/x^2+O(x^{-3})\) has a convergent expansion in \(1/x\) near zero with nonzero first derivative, giving the assertion by analytic inversion.

Apply [C1695 (1)](Yin_C_A1695_v1.md#statement) with the same normalized law on \(M\) coordinates.
The pivot transform uses \(f((j+v)/M)\).
Hence for \(0\le j<l_N\),
\[
 \tau(s_{N,j})=e^{-f(j/M)},\qquad
 \|s_{N,j}\|_2^2=e^{-2f(j/M)}
                         \big(1+M^{-1}f'(j/M)\big).                 \tag{2}
\]
Moreover
\[
                      \int_0^p f(u)\,du=L/m+h(p).                   \tag{3}
\]
Indeed \(\log x_H(u)\) is the decreasing rearrangement of the logarithm on the positive spectrum after adding independent mean-zero logistic noise, as in [C1695](Yin_C_A1695_v1.md#pivots-and-inverse-variables).
Its integral is \(-L/m\), including divergence.
The other term in \(f\) integrates to \(h(p)\).

Freeness gives
\[
         \tau(P_N)=\prod_j\tau(s_{N,j}),\qquad
                      \|P_N\|_2=\prod_j\|s_{N,j}\|_2 .               \tag{4}
\]
For the second formula move the outer factors together by cyclicity and factor off their second moment successively.
Thus the trace measurement uses a left Riemann sum in (3), omitting the final fractional interval.
Since \(f\ge0\) is nondecreasing, it gives the claimed lower estimate for all three measurements and is increasing under dyadic refinement after normalization.
Convergence for the trace follows by taking prefixes ending short of \(p\) first.

For the trace square norm consider the interval \([j/M,(j+1)/M]\).
In size \(2M\), compress after the previous \(2j\) eliminations to the next two coordinates.
By [C1694 (3)](Yin_C_A1694_v1.md#statement), this two-square Schur complement has the law of \(s_{N,j}\) with normalized trace.
Indeed the eliminated and surviving proportions are \(j/M\) and \(1/M\), and the real transform determines the law by the resolvent identity there.
Write its diagonal entries as \(A_0,D_0\).
Its first scalar pivot is \(A_0=s_{2N,2j}\) and its second is \(s_{2N,2j+1}\le D_0\).
Successive elimination agrees with elimination of the combined leading block by minimizing the positive form, with bounded leading inverses since \((2j+1)/(2M)<p\).
For \(0\le X\le D_0\), \(\tau X^2\le\tau(XD_0)\le\tau D_0^2\) by tracial positivity.
Consequently
\[
         \|s_{2N,2j}\|_2\|s_{2N,2j+1}\|_2
                  \le(\tau A_0^2+\tau D_0^2)/2\le\|s_{N,j}\|_2^2 .
\]
The last inequality drops the two off-diagonal squares.
Any extra whole unit in the doubled list has norm at most one.
This proves the second doubling assertion.

### The operator norm

For free elements \(a_1,\ldots,a_l\) from distinct free factors in a faithful tracial state we use
\[
            \|a_1\cdots a_l\|
               \le\prod_i\|a_i\|_2+
                       \sum_i\|a_i\|\prod_{j\ne i}\|a_j\|_2 .        \tag{5}
\]
Here is a direct proof.
Work in the trace Hilbert space of the algebra generated by the factors.
Let \(E_i\) project onto reduced tensors beginning in the centered subspace of factor \(i\).
The orthogonal complement consists of the vacuum and the tensors beginning in other factors.
Indeed the tensor inner products follow by centering at the first meeting of two words and using freeness, and expansion into centered and scalar parts gives density.
On that complement \(a_i\) multiplies the norm by \(\|a_i\|_2\), since the scalar part leaves the starting tensor and the centered part adds one letter orthogonally.
The same is true of \(a_i^*\), hence \(\|(1-E_i)a_i\|\le\|a_i\|_2\).
On \(E_i\) the product \(a_1\cdots a_{i-1}\) multiplies norms by \(\prod_{j<i}\|a_j\|_2\), since each next index is absent from the possible first letters.
Now expand from the right, separating off \(E_i a_i\) at the first output retained in such a projection, and continuing left only on \((1-E_i)a_i\).
The term with no retained output gives the first bound on the right of (5).
The term at \(i\) gives the \(i\)-th summand by bounding \(E_i a_i\) by \(\|a_i\|\).
This proves (5) by the triangle inequality.

Fix \(0<v<p\) and take the first \(\lfloor Mv\rfloor\) factors.
They each have trace square norm at least \(e^{-f(v)}\).
By (2) and (5), using contraction of all remaining factors,
\[
       \log\|P_N\|
          \le -\sum_{j<\lfloor Mv\rfloor} f(j/M)
                  +\tfrac12\sup_{[0,v]}f'
                  +\log(1+M e^{f(v)}) .                           \tag{6}
\]
Divide by \(N\), take the upper limit and then let \(v\uparrow p\).
Together with \(\|P_N\|\ge\|P_N\|_2\ge\tau(P_N)>0\) this gives all limits and suprema in (1).
The family assertion uses the upper bound at every \(N\) and the limiting lower bound at every fixed member.
In particular no uniform estimate on \(f'\) is needed near the last point of positive trace.

### Integral inputs

For the indicated padding of an input of rank \(r_0\),
\[
                         L=2 r_0\log D-2\mathcal P_G(A),
\]
where \(\mathcal P\) omits zero as in the Task.
The corrections are bounded in terms of the two prescribed bounds.
This proves the first assertion about the original questions, including the version restricted to injectives by [C2014](Yin_C_A2014_v1.md#radius-and-scope).
For the radius at dyadic \(N\), take \(N\) copies of the padded input \(A\oplus D I\), normalized by the same \(D\).
Only the contraction bound and integral denominator are used in (4)–(5) of C2014.
Equivalently one may rescale an ordinary application with a larger total sum bound to use these pivots, by multiplying each pivot by the inverse of the common rescaling of its Gram matrix.
The block formula directly gives integral coefficients at \(q=(MD)^2\) by [C1693](Yin_C_A1693_v1.md#statement).
For \(K=G*\mathbb F_2\), the rate \(b\) for the corresponding list in C2018 is \(\|P_N\|_2\) by (4).
This yields the stated radius with the first coordinate in the regular closure.
When considering finitely supported inputs it suffices to take the subgroup generated by the labels, as all right coset copies preserve the measurements.
For an uncountable \(G\), the same radius statement follows also by taking a countable subgroup containing the labels of the initial regular expression.

### Fixed lengths and ranks at marked limits

Consider injective inputs \(A_i\) in one fixed integral word matrix on a convergent sequence of markings, with limit evaluation \(A\).
Take the same normalization and padding everywhere.
The squared singular laws converge weakly by moments and the common norm bound, since each word test stabilizes.
The same moment argument applies after adjoining the two free generators and using any one fixed basis from C1693, by free product normal form.
We claim that for every fixed \(N\),
\[
             \lim_i\|P_N(A_i)\|_2=0
                   \quad\Longleftrightarrow\quad N\dim\ker A\ge1 .  \tag{7}
\]
In the other case the limit exists and is positive.
Here \(P_N(A_i)\) uses all \(M\) pivots regardless of the nullity at the limit.

If \(N\dim\ker A<1\), every leading block of size at most \(M-1\) at the limit has a bounded inverse by C1695.
The same inverses at the approximants are uniformly bounded for all sufficiently large \(i\).
Indeed the normalized spectral mass above some positive threshold at the limit exceeds \((M-1)/M\).
Take a continuity point with a strict margin, transfer it by weak convergence and use [C1694 (4)](Yin_C_A1694_v1.md#bounded-inverses-in-the-required-corners) with the free coordinate projections.
Thus polynomial approximation of inversion on a compact positive interval gives convergence of each second moment.
All limiting pivots have positive support by C1695, including the possibly fractional last one.
Use (4) to get the positive limit.

If \(N\dim\ker A\ge1\), write \(J\) for the changed positive matrix of size \(M\) at the limit.
The first \(M-1\) columns of \(J^{1/2}\) span the entire closed image of \(J^{1/2}\) after closure.
Indeed if the rank \(r'\) is positive, the leading square of \(J\) of size \(\lceil r'\rceil\le M-1\) has rank \(r'\) by C1695 and Schur elimination.
This square is the Gram matrix of those initial columns.
Rank zero is immediate.
It follows that
\[
                \inf_z\tau\left(\binom{z}{I}^* J\binom{z}{I}\right)=0     \tag{8}
\]
over group-ring columns \(z\) of length \(M-1\), writing the last entry as the identity.
Indeed approximate the negative last column of \(J^{1/2}\) applied to the identity vector in the closed image, and then approximate the input by finite support.
For the approximants the trace of the final pivot is bounded by the value at any such trial column in their group, by minimization.
Each fixed trial uses finitely many words and its trace converges by moments.
Now (8) gives convergence of that pivot trace to zero.
Its second moment is no larger, proving (7).

If all complex ranks are continuous, every sequence at fixed size and total sum admits a subsequence with the same template and convergent markings on the generated groups.
There are finitely many integral templates up to naming the labels.
For compactness take a diagonal subsequence on all words, with the eventually trivial words a normal subgroup of the free group and the quotient torsion-free since each approximant is.
Injective inputs stay injective at the limit by continuity.
Thus (7) gives the claimed common positive lower bound at each fixed \(N\).

Conversely suppose some complex rank jumps.
By [C449](Yin_C_A0449_v1.md#statement) there is a jump of an integral matrix on torsion-free groups, allowing direct products with the limit group and infinite cyclic groups.
After a subsequence let the ranks tend to \(r_1>r_0\), the latter the rank at the limit.
The direction follows by weak convergence of singular laws using the open positive half-line.
Take \(s\) copies with \(s(r_1-r_0)>2\), and choose an integer \(j\) with \(s r_0+1\le j<s r_1\).
Pad the Gram matrix of these copies by zeros to a dyadic size and take the leading \(j\)-square after the free basis change.
Clear the fixed denominator.
These are one fixed square integral template on the enlarged markings.
It is injective eventually by [C1695](Yin_C_A1695_v1.md#statement) since the full rank before compression exceeds \(j\).
The limit rank is at most \(s r_0\), so its nullity is at least one.
Applying (7) with \(N=1\) contradicts the purported fixed-length lower bound.
This proves the last equivalence, leaving open the exponential lower bound of the first item.

## Current assessment

[Selected decision](#decision-reviewed-free-pivot-norms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:36 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Formula (1) with all three measurements and the rank correction, both doubling assertions, family and radius claims, and marked continuity at fixed lengths. |
| argument | [Argument](#argument) | Intervals and moments (2)–(4), refinement, free operator estimate (5)–(6), integral scaling and the two directions of (7) including the amplification of an arbitrary jump. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The basis, freeness from constant matrices and rationality in dyadic sizes. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Real transform, its recovery of the law, free compression bound (4) and the two-coordinate pivot formula. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Pivots, supports, independence, bounded denominators and logistic rearrangement. |
| dependency | [C2014](Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Integral block construction with the given scaling and equivalences for torsion-free injective inputs. |
| dependency | [C2018](Yin_C_A2018_v1.md#decision-reviewed-orbit-growth) | Exact radius with the first input in the regular closure. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Passage from a jump of a complex matrix rank to a jump of an integral matrix rank on marked products. |

### Decision reviewed-free-pivot-norms

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:40 |
| status | proved |
| reason | I accept (1)–(8). Omitting the last incomplete trace interval keeps every estimate on the required side. The two-coordinate compression proves monotonicity on doubling for the trace square norm. Fixed lengths test rank continuity, leaving control at unbounded lengths open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Formula (1) with all three measurements and the rank correction, both doubling assertions, family and radius claims, and marked continuity at fixed lengths. |
| argument | [Argument](#argument) | Intervals and moments (2)–(4), refinement, free operator estimate (5)–(6), integral scaling and the two directions of (7) including the amplification of an arbitrary jump. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The basis, freeness from constant matrices and rationality in dyadic sizes. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Real transform, its recovery of the law, free compression bound (4) and the two-coordinate pivot formula. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Pivots, supports, independence, bounded denominators and logistic rearrangement. |
| dependency | [C2014](Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Integral block construction with the given scaling and equivalences for torsion-free injective inputs. |
| dependency | [C2018](Yin_C_A2018_v1.md#decision-reviewed-orbit-growth) | Exact radius with the first input in the regular closure. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Passage from a jump of a complex matrix rank to a jump of an integral matrix rank on marked products. |
| review | [R1988](../audits/reviews/Yin_R_A1988_v1.md#finding) | Independent verification of all three norm formulas, both dyadic comparisons, the normalization for the recurrence, the marked rank equivalence and six direct dependencies. |
