---
author: Yin
---

# Testing an ordinary matrix by logarithmically many random pairs

<a id="statement"></a>
## Replacement at a small random set of positions

Use the [deterministic visibility and singular tail hypotheses](Yin_C_F0514_v1.md#statement) for an ordinary matrix \(L\) on \(O\subseteq[n]\) with \(q\) channels per site, \(N=q|O|\), \(b=\log n,\ h=\lceil400q^2 b\rceil\).
In particular \(s_{h+1}(L)\ge e^{-b^4}\) with increasing singular values.
Let \(B\) be a \(q\)-square matrix of norm bounded above and away from zero.
Let \(\mathcal I\) be any set of at least \(c n^2\) ordered pairs of distinct sites in \(O\), containing at most one orientation per pair, with fixed \(c>0\).
Use the visibility hypothesis at \(0<\eta<\min(c/100,1/20)\).
Prescribe complex base values \(w_{il}\) of modulus at most \(n^2\) on these pairs.

For a fixed \(K\ge10^4 q^2\) take \(m=\lceil K b\rceil\) distinct pairs uniformly without replacement from \(\mathcal I\).
Replace the selected values \(w_{il}\) by random \(v_{il}\), independently across the selected pairs, with
\[
     L'= L+\sum_{\text{selected }(i,l)}
           \big((v_{il}-w_{il})e_{il}
                     +(\overline{v_{il}}-\overline{w_{il}})e_{li}\big)\otimes B .
\]
Allow laws specified after seeing all selected pairs.
Take \(a_n\ge0,\ 0<\epsilon\le1\), and assume each conditional law satisfies
\[
  \mathbb P\{|P(\Re v,\Im v)|<e^{-a_n}\|P\|_{\rm coef}\}\le n^{-1-\epsilon}
                                                                       \tag{1}
\]
for every complex polynomial of total degree at most \(2q\) in two variables, with the maximum absolute monomial coefficient norm.
This tests values on the distinguished component, complementing the [derivative condition](Yin_C_F0515_v1.md#statement).

Except with probability \(O(b n^{-1-\epsilon})\), if \(\max |v_{il}|\le n^3\) on the selected set, then \(L'\) is invertible and
\[
             \sum_{i\le h}\log^-s_i(L')\le C(b^7+b a_n).              \tag{2}
\]
The constants are uniform for the bounds above, including an arbitrarily large \(\|L\|\).
In particular if \(a_n=o(n/b)\) the entire loss at these indices is \(o(n)\).
The result supplies a small random test for [the affine determinant question](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions).

<a id="proof"></a>
## A large determinant at complex values of the real coordinates

Use the [successive directed changes](Yin_C_F0514_v1.md#changes) with coefficient \(B\).
There are \(k\le h\) and \(t>0\), with
\(2b^5\le\log(1/t)\le(4h+3)b^5\), such that \(s_i(L)>t e^{b^5}\) for \(i>k\).
The construction requires \(k\) successive ordered pairs, at each step excluding at most \(3\eta n^2\) ordered pairs.
Keep the good pairs in the order sampled, ignoring unsuccessful draws.
As long as another is needed, the conditional probability of a miss is at most
\(3\eta n^2/(c n^2-m)<1/10\).
Thus except with probability at most \(2^m(1/10)^{m-h}\le n^{-40}\) the selected positions suffice.
Indeed failure requires misses in at least \(m-h\) specified steps for one of at most \(2^m\) choices, and each such list has the product upper bound by successive conditioning.
On success, for a subset of the selected positions, the cited construction gives unit complex \(\lambda_a\) with
\[
       \left|\det\left(L+t\sum_{a=1}^k\lambda_a e_{i_a l_a}\otimes B\right)\right|
                      \ge e^{-C_q b^4} t^k \prod_{i>k}s_i(L) .          \tag{3}
\]
This includes \(k=0\).

Write \(\det L'\) as a polynomial \(P\) in the \(m\) pairs of real coordinates of the **new** values.
Its degree in each pair is at most \(2q\) by multilinearity in the rows.
Evaluate it formally at complex coordinates, keeping the coordinates of all unused pairs equal to the base ones.
At a used pair take
\[
     \big(\Re w_{i_a l_a}+t\lambda_a/2,\
                \Im w_{i_a l_a}+t\lambda_a/(2\mathrm i)\big).
\]
The forward change is \(t\lambda_a\) and the reflected change is zero since the two forms use opposite signs of \(\mathrm i\).
This gives exactly (3).
Each coordinate has modulus at most \(n^2+1\), and there are at most \(\left(\binom{2q+2}{2}\right)^m\) monomials.
Consequently
\[
           \log\|P\|_{\rm coef}\ge
                    \sum_{i>k}\log s_i(L)-O(b^7) .                    \tag{4}
\]
Indeed the evaluation costs \(O_q(m b)\) in logarithm, while \(k\log(1/t)=O_q(b^7)\).

Now substitute the actual values one pair at a time.
At each step choose a coefficient of a monomial in the still later pairs whose polynomial in the current pair has maximum coefficient norm.
Its norm is exactly that of the current full polynomial.
Apply (1) conditionally, taking the first such coefficient in case of ties.
Thus the coefficient norm loses at most \(e^{a_n}\) at this step except with probability at most \(n^{-1-\epsilon}\).
A union bound over \(m\) steps proves
\[
            \log|\det L'|\ge
                 \sum_{i>k}\log s_i(L)-O(b^7+b a_n)                   \tag{5}
\]
with the required probability.
In particular the matrix is then invertible.

<a id="clip"></a>
## The upper bound after clipping

Put \(u=e^{-b^4}\) and \(H_u(D)=\sum_i\log\max\{s_i(D),u\}\).
Since \(s_i(L)\ge u\) for \(i>h\),
\[
                   H_u(L)\le\sum_{i>k}\log s_i(L)+O(b^7).
\]
Indeed the first \(k\) singular values are at most \(t e^{-b^5}<u\) by the same gap construction, and at the next at most \(h\) indices the losses from clipping are at most \((4h+3)b^5\) each.

When the new values have modulus at most \(n^3\), the difference \(L'-L\) has rank at most \(2qm\) and norm at most \(n^4\) eventually.
Clip the function defining \(H_u\) also above at \(\log(n^6)\).
The clipped sums differ by at most
\(2qm\log(n^6/u)\), since the numbers of singular values above any threshold differ by at most the rank by the min-max principle on the kernel of the change.
Integrate these counts over the log thresholds.
The remaining function \(\log^+(x/n^6)\) for \(x\ge0\) is Lipschitz with constant \(n^{-6}\).
Individual singular values change by at most \(n^4\), so the remaining sums differ by at most \(N/n^2\).
Combining with (5),
\[
     \sum_{i\le h}\log^- s_i(L')\le
                 h b^4 + H_u(L')-\log|\det L'|
                                \le C(b^7+b a_n).
\]
This proves (2) even if the largest singular values grow faster than any specified rate.

<a id="laws"></a>
## Examples of the two-coordinate test

For clarity, put \(d=2q\).
Suppose both real coordinates are bounded by \(n^3\) in modulus, and each has conditional concentration on intervals of radius \(0<\rho_n\le1\) at most \(n^{-1-\epsilon_0}\) given the other, with fixed \(\epsilon_0>0\).
Then (1) holds with \(a_n=C_q(1+b+\log(1/\rho_n))\) for any \(0<\epsilon<\min(\epsilon_0,1)\).
Indeed a one-variable sublevel set of probability above \(d n^{-1-\epsilon_0}\) contains \(d+1\) points mutually more than \(\rho_n\) apart, by successive deletion of intervals.
Interpolation there bounds the coefficient norm by the maximum value times
\((d+1)((1+n^3)/\rho_n)^d\), by expanding the Lagrange numerators.
Use the one-coordinate bound first for a coefficient polynomial in the second variable having full coefficient norm, then condition on that variable and use the bound for the first.
The exceptional probabilities add and the norm factors multiply.
The same proof works for two independent coordinates with total tail above \(n^3\) bounded by \(O(n^{-1-\epsilon_0})\), adding these tail probabilities in selecting the interpolation points.
This includes independent Gaussian coordinates of standard deviation \(\sigma_n\le1\) and means of modulus at most \(n^2\), with \(\rho_n=\sigma_n n^{-4}\), as well as independent uniform grids of at least \(n^3\) values in the bounded interval with spacing greater than \(2\rho_n\).

## Current assessment

[Selected decision](#decision-few-reviewed)

## Assessment history

### Decision few-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:52 |
| status | open |
| reason | The directed determinant witness can be evaluated at complex arguments of real coordinates. One scalar coefficient per substitution then suffices, with clipping controlling the rest of the determinant. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Random pairs](#statement) | Conditional input hypotheses and lower tail at the logarithmic cutoff. |
| argument | [Directed target](#proof) | Proof starting with the ordered draws, complex evaluation and successive coefficient bounds. |
| support | [Clipping](#clip) | Rank and norm estimates uniform in the upper singular tail. |
| support | [Examples](#laws) | Interpolation for independent or conditionally diffuse coordinates, Gaussian and discrete examples. |
| dependency | [Deterministic visibility and singular tail hypotheses](Yin_C_F0514_v1.md#statement) | Visibility hypotheses and the sequential choice of directed pairs. |
| support | [Derivative condition](Yin_C_F0515_v1.md#statement) | Comparison of component tests. |
| support | [The affine determinant question](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Intended fixed-level application. |
| dependency | [Successive directed changes](Yin_C_F0514_v1.md#changes) | Gap, directed changes, determinant and number of exclusions. |

### Decision few-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:56 |
| status | proved |
| reason | The complex arguments isolate the directed changes in the very same determinant polynomial. The independent inspection verifies the successive scalar tests and the uniform clipped bound, including the joint nature of the failure event. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Random pairs](#statement) | Conditional input hypotheses and lower tail at the logarithmic cutoff. |
| argument | [Directed target](#proof) | Proof starting with the ordered draws, complex evaluation and successive coefficient bounds. |
| support | [Clipping](#clip) | Rank and norm estimates uniform in the upper singular tail. |
| support | [Examples](#laws) | Interpolation for independent or conditionally diffuse coordinates, Gaussian and discrete examples. |
| dependency | [Deterministic visibility and singular tail hypotheses](Yin_C_F0514_v1.md#statement) | Visibility hypotheses and the sequential choice of directed pairs. |
| support | [Derivative condition](Yin_C_F0515_v1.md#statement) | Comparison of component tests. |
| support | [The affine determinant question](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Intended fixed-level application. |
| dependency | [Successive directed changes](Yin_C_F0514_v1.md#changes) | Gap, directed changes, determinant and number of exclusions. |
| review | [Independent review](../audits/reviews/Yin_R_F0532_v1.md#finding) | The entire implication at the prescribed cap, sampling, polynomial and tail estimates and examples of the value hypothesis. |
