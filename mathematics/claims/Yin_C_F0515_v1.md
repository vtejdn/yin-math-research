---
author: Yin
---

# A least singular value bound from sparse directions in one color

<a id="statement"></a>
## A condition on single-entry laws

Use [the strict tuple and ordinary matrix](Yin_C_F0502_v1.md#statement), including (L-off), (D-trunc), arbitrary coupling across sizes and the information restriction on \(K\) for the tail test.
The parameter can be unused for a numerical strict tuple.
Write \(b=\log n,\ h=\lceil400q^2 b\rceil\).
Assume the following condition for one active color, that is, one with a noise coefficient nonzero over the field.
The color can vary with \(n\) among the active ones.

At each sufficiently large size there is a deterministic set of at least \(c n^2\) strict-upper positions in that color for some fixed \(c>0\).
At each such position represent the law of the **normalized** entry \(w\) as a mixture with a distinguished component of weight \(p_n\), where
\[
                      0<p_n\le1,\qquad np_n/b^2\to\infty .              \tag{1}
\]
The remaining law is unrestricted subject to the original input conditions.
In the distinguished law couple \(w\) to a complex unit \(\gamma\).
Use common deterministic \(a_n\ge0,\ c_0>0,\ \epsilon>0\).
Require, in that law,

1. for any \(u,v\in\mathbb C\),
\[
     \mathbb P\{|\gamma u+\bar\gamma v|
                             \ge e^{-a_n}\max(|u|,|v|)\}\ge c_0 ,
                                                                         \tag{2}
\]
2. for every complex polynomial \(P\) in the two real coordinates of total degree at most \(2q\),
\[
      \mathbb P\{|D_\gamma P(w)|>e^{a_n}|P(w)|\}\le n^{-1-\epsilon},
          \qquad D_\gamma P(w)=\left.\frac d{dt}P(w+t\gamma)\right|_{t=0},
          \quad t\in\mathbb R .                                         \tag{3}
\]

The laws and couplings in these two tests may depend on the entry.
They are used independently at different positions within the size.
A larger mixture weight is allowed by thinning to \(p_n\).
No conditional independence between \(w\) and \(\gamma\) is required.
Some [examples](#examples) use mixtures of real lines, fine discrete laws or a single curve.

Off a finite exceptional set, on each compact set of regular evaluations, almost surely eventually, except on a set of base area tending to zero, the ordinary matrix \(L=M_{O,O}-K\) is invertible and
\[
                        \log^- s_1(L)\le 4b^4+3a_n                      \tag{4}
\]
on every sheet.
At one fixed regular point outside the finite set this holds eventually almost surely there.
In particular these conclusions apply to a constant strict tuple without a restriction on its entries beyond strict expansion, activity and the law conditions.
For \(a_n=o(n/b)\) we get
\[
                   \frac1n\sum_{i\le h}\log^-s_i(L)\longrightarrow0     \tag{5}
\]
uniformly on the retained sets.
For \(a_n=o(n)\) the same holds with any bounded cutoff in place of \(h\).
No inverse of the full pencil is assumed.
The purpose is to control the last losses in the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="sample"></a>
## Uniform sampling of low rank matrices

Realize the distinguished components by independent Bernoulli marks of mean \(p_n\) on the specified positions, drawing the coupled unit on a success.
All unused auxiliary variables may be sampled from the conditional laws given the array, preserving its coupling across sizes.
Put \(m_n=p_n n^2\) in this proof.
For an \(n\)-by-\(n\) scalar matrix \(G\) consider the marked strict uppers in the specified set where
\[
                  |\gamma G_{il}+\bar\gamma G_{li}|
                                           >e^{-a_n-4b^3}.              \tag{6}
\]
Almost surely eventually the count is at least \(\delta m_n\) simultaneously for all matrices of rank at most \(qh\) with
\[
           |G_{il}|\ge e^{-3b^3}
        \quad\text{on at least } c n^2/2 \text{ specified positions},    \tag{7}
\]
where \(\delta=cc_0/16\).

Here are counting details to handle the dependence of \(G\) on the sample.
It suffices to rule out a count below \(\delta m_n\) with the weaker condition \(|G_{il}|>e^{-3b^3}/2\) on \(c n^2/2\) positions and rational real and imaginary parts in a complex factorization of width \(qh\).
Indeed first scale a failing matrix in (7) down slightly to make all nonpasses strict, then perturb the factors.
Take the first such witness if it exists.
In an independent second sample its expected count is at least \(8\delta m_n\) by (2), for large \(n\).
Its count is at least \(4\delta m_n\) with probability at least \(1/2\) by the independent Bernoulli variance bound.
The total number of marks in both samples is at most \(4m_n\) except with probability \(e^{-c' m_n}\), by the exponential Markov inequality for a sum of independent indicators of mean at most \(2m_n\) in total.

Independently interchange the two samples at each position with fair probabilities.
Conditional on the two samples before the swaps, a fixed pattern of passes on them gives a difference of counts distributed as a sum of at most \(4m_n\) independent signs on the count bound above.
Thus the probability of a difference at least \(3\delta m_n\) is at most \(e^{-c''m_n}\) by the exponential moment bound for signs.
There are only \(\exp(O_q(n b^2))\) possible patterns.
Indeed (6) uses squared moduli of polynomials in \(4nqh\) real coordinates of the two factors, with test degrees at most four and at most \(2n^2\) tests.
Equality on a nonpass causes no extra patterns by slight common contraction.
Apply the [strict sign count (4) without equations](Yin_C_F0470_v1.md#count).
The union bound is summable by (1).
The swaps preserve the joint law, so the second sample argument proves the claimed uniform statement.
This uses a constant lower bound \(c_0\) even when the threshold in (2) is very small.

Uniformly deleting any \(o(n)\) sites costs \(o(m_n)\) marks almost surely.
Indeed, for each fixed rational \(\theta>0\) small enough, at most \(\theta n\) sites touch marks of total expected count at most \(\theta m_n\) for each fixed set of those sites.
The bound \(2\theta m_n\) therefore holds eventually for all such sets by the same exponential estimate, paying at most \(2^n\) choices.
Take \(\theta\) down to zero.

<a id="conditional"></a>
## The derivative on a marked edge

At a deterministic regular evaluation, consider the marked positions in \(O\setminus A\), meaning both endpoints lie there, where \(A\) is the initial interval of the ordinary site construction.
At such a position \(i<l\), condition on its mark and all entries and representations at other positions, including other colors.
Whether the position is available, the ordinary sites and the correction are determined without its value.
More precisely, for positions outside \(A\) the test of membership in \(T\) uses no such entry.
On passing the test the entries touching \(A\cup T\) do not include it.
The remaining pair \((w,\gamma)\) thus has the distinguished law.
With \(B\) the noise coefficient at the chosen color, the change per unit of the real parameter in (3) is
\[
                       E=\big(\gamma e_{il}+\bar\gamma e_{li}\big)\otimes B .
\]
Use \(N=q|O|\) and \(F_j(L)=\wedge^{N-j}L\) for \(0\le j<h,\ j<N\).
The operator polynomial in the two real coordinates of \(w\) has degree at most \(2q\), since only \(2q\) rows change.

For any operator polynomial \(F\) of that degree, (3) gives
\[
                 \|D_\gamma F(w)\|\le C_q e^{a_n}\|F(w)\|              \tag{8}
\]
except with probability at most \(C_q n^{-1-\epsilon}\).
In fact the coefficient span with the operator norm has dimension at most \(\binom{2q+2}2\).
Choose a \(1/2\)-net on its unit sphere of cardinality bounded just in terms of \(q\), by packing the real norm ball, and one norm-one complex functional attaining one at each net point.
These exist here by norming pairs of input and output unit vectors for an operator.
Their maximum in modulus dominates half the norm on the span, so apply (3) to their compositions with \(F\).
The zero span is trivial.
This is a bound for each fixed conditional law of the coefficients, with a measurable failure event in (8), needing no measurable net.

By expectation and Markov, the probability that at least \(\delta m_n/2\) available marks fail (8) for some tested index is \(O_q(h n^{-1-\epsilon})\), with the fixed law parameters understood.
Here the union in \(j\) is inside the count.
In particular this is summable at a fixed evaluation.
On a regular compact set sum over sheets and integrate in base area.
The probability that the exceptional area exceeds \(n^{-\epsilon/2}\) is \(O(h n^{-1-\epsilon/2})\).
This reasoning never conditions the one-entry laws on visibility or on the uniform sampling event.

<a id="bottom"></a>
## Combining the two estimates

Work on the eventual events just proved and those of the ordinary site theorem, using \(0<\eta<\min(1/20,c/10)\).
Discard its small area exception also.
Exclude the zeros and poles needed for each active choice, so \(\|B\|\) is bounded above and away from zero on each compact set.
In particular \(s_{h+1}\ge e^{-b^4}\) eventually.
Suppose \(s_1\le e^{-4b^4-3a_n}\), allowing zero.

Use the [single-edge derivative proof](Yin_C_F0514_v1.md#derivative) and its [bilinear test](Yin_C_F0514_v1.md#tensor) with coefficient \(B\).
Take the indicated \(j\) and put \(R=\prod_{a=j+2}^{N}s_a>0\).
In the singular case, in singular coordinates the chosen scalar entry of \(D F_j(L)[E]\), divided by \(R\), equals
\(\gamma G_{il}+\bar\gamma G_{li}\).
In the invertible case, up to a common phase, the corresponding normalized scalar derivative equals
\[
                  r(\gamma G_{il}+\bar\gamma G_{li})+\mathcal E ,
           \qquad r\ge1,\qquad
                  |\mathcal E|\le 2N\|B\|s_1 e^{b^4}.
\]
Indeed the normalization of the first functional contributes \(r\), and the discarded indices have \(s_a\ge e^{-b^4}\).
This keeps the error small even for rapidly growing \(a_n\).

Extend \(G\) by zero off the ordinary sites.
Its rank is at most \(qh\), and at most \(2\eta n^2+o(n^2)\) ordered pairs miss the modulus threshold, proving (7).
The uniform sample, the deletion bound for \(A\cup T\) and the conditional estimate give an available mark satisfying (6) and (8).
There
\[
        \|D F_j(L)[E]\|/R\ge \tfrac12 e^{-a_n-4b^3}.
\]
In the singular case this contradicts (8) because \(F_j(L)=0\).
In the invertible case (8) bounds the same ratio by \(C_q e^{a_n}s_1\), again impossible.
This proves (4), and summing gives the two stated consequences.

<a id="examples"></a>
## Direction laws and scales

The following are sufficient tests for the distinguished component, subject always to the overall input hypotheses.
Suppose \(0<\rho_n\le1/2\) and the conditional concentration of a real parameter on intervals of radius \(\rho_n\) is at most \(n^{-1-\epsilon_0}\) for some fixed \(\epsilon_0>0\).
One can take \(a_n=O_q(1+\log(1/\rho_n))\) in the first two examples, and include dependence on a fixed degree bound in the last.
Use \(\epsilon=\epsilon_0/2\) eventually.

* Given a line and an offset let \(w=v_0+\gamma t\), with this concentration of \(t\) conditional on the revealed line, unit direction and offset.
  It suffices for the directions to obey (2) with threshold \(\rho_n/2\).
  For example mix two fixed directions with weights bounded below and \(|\Im(\bar\gamma_1\gamma_2)|\ge\rho_n\).
  Inverting the two-by-two matrix with rows \((\gamma_j,\bar\gamma_j)\) shows that at least one direction works.
* For \(w=v_0+\gamma_1 t_1+\gamma_2 t_2\) with that same angle separation almost surely, assume the concentration for each parameter conditional on all the other displayed data.
  Choose which direction to use by an independent fair coin, giving (2) by the same argument.
  This includes [two-coordinate perturbations](Yin_C_F0398_v1.md#smoothing).
  Independent normalized planar Gaussian noise of standard deviation \(\sigma_n\le1\) in each real coordinate works with \(\rho_n=\sigma_n n^{-4}\).
  The one-dimensional parameters can also be uniform on \(n^3\) equally spaced values with spacing above \(2\rho_n\).
* More generally, condition on a complex polynomial \(f\) of a real variable of bounded degree and use \(w=f(t)\) with the indicated conditional concentration.
  Assume \(|f'(t)|\ge\rho_n\) almost surely and that \(\gamma=f'(t)/|f'(t)|\) meets (2) with threshold \(\rho_n/2\).
  For example take \(f(t)=\sigma_n(t+\mathrm i t^2)\) with \(0<\sigma_n\le1\) and uniform \(t\) on \([-1,1]\).
  The subintervals \([-1,-1/2]\) and \([1/2,1]\) give directions separated across the two sets by a fixed positive sine.
  Thus one whole subinterval works for each pair in (2) with \(\rho_n=\sigma_n n^{-4}\).

To check (3), restrict the polynomial to the line or the parameterized curve.
If it vanishes identically, the derivative along that parameter is zero.
Otherwise its logarithmic derivative has modulus at most its degree divided by \(\rho_n\) off the complex disks of radius \(\rho_n\) about its roots, by factorization.
The sum of the exceptional probabilities is \(O_q(n^{-1-\epsilon_0})\) for fixed curve degree.
For the unit tangent divide also by \(|f'(t)|\), giving the asserted scale.

## Current assessment

[Selected decision](#decision-directions-reviewed)

## Assessment history

### Decision directions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:50 |
| status | open |
| reason | Uniform sampling tests the directed derivative even when the direction depends on the entry. Only single-variable polynomial estimates are required on the marked laws. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse component](#statement) | Law hypothesis and least singular value and sum bounds. |
| argument | [Sampling](#sample) | Full proof starting with two samples, sign count and deleting sites. |
| support | [One edge](#conditional) | Conditioning order, norm tests, area and summability. |
| support | [Derivative contradiction](#bottom) | Reflected directions and singular and invertible cases. |
| support | [Examples](#examples) | Conditional concentration, angle separation, curves and discrete parameters. |
| dependency | [The strict tuple and ordinary matrix](Yin_C_F0502_v1.md#statement) | Input and site hypotheses, visibility and tail cutoff. |
| support | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Motivating application. |
| dependency | [Strict sign count (4) without equations](Yin_C_F0470_v1.md#count) | Sign count with no implicit variables. |
| dependency | [Single-edge derivative proof](Yin_C_F0514_v1.md#derivative) | Exterior coefficient and its error. |
| dependency | [Bilinear test](Yin_C_F0514_v1.md#tensor) | Rank, scalar functional and density of ordered pairs. |
| support | [Two-coordinate perturbations](Yin_C_F0398_v1.md#smoothing) | Earlier two-coordinate example. |

### Decision directions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:55 |
| status | proved |
| reason | The sample works for every candidate observation matrix after choosing the marks. Independent inspection verified the sign count, exposure, comparison of scales and examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse component](#statement) | Law hypothesis and least singular value and sum bounds. |
| argument | [Sampling](#sample) | Full proof starting with two samples, sign count and deleting sites. |
| support | [One edge](#conditional) | Conditioning order, norm tests, area and summability. |
| support | [Derivative contradiction](#bottom) | Reflected directions and singular and invertible cases. |
| support | [Examples](#examples) | Conditional concentration, angle separation, curves and discrete parameters. |
| dependency | [The strict tuple and ordinary matrix](Yin_C_F0502_v1.md#statement) | Input and site hypotheses, visibility and tail cutoff. |
| support | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Motivating application. |
| dependency | [Strict sign count (4) without equations](Yin_C_F0470_v1.md#count) | Sign count with no implicit variables. |
| dependency | [Single-edge derivative proof](Yin_C_F0514_v1.md#derivative) | Exterior coefficient and its error. |
| dependency | [Bilinear test](Yin_C_F0514_v1.md#tensor) | Rank, scalar functional and density of ordered pairs. |
| support | [Two-coordinate perturbations](Yin_C_F0398_v1.md#smoothing) | Earlier two-coordinate example. |
| review | [Independent review](../audits/reviews/Yin_R_F0519_v1.md#finding) | All hypotheses, (4), (5), the bounded-cutoff variant and the examples. |
