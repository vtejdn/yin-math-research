---
author: Yin
---

# Which logarithms on groups with decidable word problem require slow tails?

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I compared [C3020](Yin_C_A3020_v1.md#values-and-groups) and [C3028](Yin_C_A3028_v1.md#values-and-simultaneous-choices) on 2 January 2027 UTC.
On one group with decidable word problem all computable logarithms occur.
But some computable values force slow decay for **every** representation of that value on that group, even after allowing any prescribed uniform list of additional word algorithms.
On a group chosen for such a value, a bounded inverse suffices.

## Statement

### Truncating the positive spectrum

For a square integral group-ring matrix \(B\) let \(\mu_B\) be the spectral measure of \(|B|\) for regular left convolution and summed group trace.
Put
\[
  \mathcal P(B)=\int_{(0,\infty)}\log t\,d\mu_B(t),\qquad
  R_B(m)=\int_{(0,2^{-m})}|\log t|\,d\mu_B(t)\qquad(m\ge1).
\]
Thus the tail \(R_B\) is a logarithmic integral, with the kernel omitted.
Write
\[
                   M_p(B)=\int_{(0,1)}|\log t|^p\,d\mu_B(t)
                                  \qquad(p>0).
\]
A uniform list of groups below consists of finitely generated marked groups together with an algorithm giving the marking size and deciding word equality uniformly in the index.
A uniformly computable list of reals has a single algorithm approximating each term to any specified positive rational error.

For a set \(S\subseteq\mathbb R\) the following are equivalent.

1. \(S\) is contained in the range of a uniformly computable sequence of reals.
2. On one two-generator torsion-free group with decidable word problem and no nontrivial finite-dimensional linear representations, every member of \(S\) is the logarithm of a boundedly invertible sparse pencil as in [C3028 (1)](Yin_C_A3028_v1.md#values-and-simultaneous-choices).
3. On a uniform list of groups, each member is represented by some \(B\) with \(M_p(B)<\infty\) for **some** \(p>1\), possibly depending on the member.
4. There are a uniform list of groups and a total computable table \(H_j(n)\) of positive integers, \(j,n\ge1\), such that for each member there is a representing \(B\) on this list and some \(j\) with
   \[
                   R_B(H_j(n))\le 1/n \quad\text{for all sufficiently large }n.      \tag{1}
   \]

Neither the assignment of matrices to members nor the indices or thresholds in (1) need be computable.
Containment in the first assertion allows subsets that do not themselves have computable enumerations.

### A computable value forcing slow loss on every representation

Fix **any** uniform list of groups and **any** table as in part 4, with no restriction (1).
In every nonempty open rational interval there is a computable real \(\lambda\), uniformly obtainable from these data, such that for every matrix on the list with \(\mathcal P(B)=\lambda\),
\[
                       \lim_{n\to\infty} n R_B(H_j(n))=\infty
                                      \qquad\text{for every }j.      \tag{2}
\]
One can include the [single finitely presented group of C3020](Yin_C_A3020_v1.md#values-and-groups) in the list.
Thus \(\lambda\) can be required to have an injective scalar square representative on that group.
Every representative on the entire list has finite \(M_1\) and infinite \(M_p\) for every \(p>1\), if we include \(H_1(n)=2^n\) in the tests.
The latter test can always be added.
Consequently no one group with decidable word problem can realize all computable reals with such higher moments, even with no fixed size or uniform moment order.
The same is true of any uniform list of groups.

More generally, include any countable family of nondecreasing weights \(w_j:[0,\infty)\to[0,\infty)\) with a total computable table of integers \(h_j(n)\ge1\) such that \(w_j(h_j(n)\log2)\ge n\).
The same choice of \(\lambda\), with these tests added, forces for every such representation and every \(j\)
\[
                 \int_{(0,1)}|\log t|\,w_j(|\log t|)\,d\mu_B(t)=\infty .             \tag{3}
\]
The conclusion concerns prescribed **uniform** families of rates.
For each particular representation of a computable logarithm with decidable word problem there is an individual computable decay bound for \(R_B\).

## Argument

### Continuous truncations vanishing at zero

We use the polynomial computation of [C1233 before (7)](Yin_C_A1233_v1.md#encoding-a-computably-enumerable-set), changing the test at zero.
For an integer \(m\ge1\) define \(q_m(x)\) for \(x\ge0\) to equal \(\tfrac12\log x\) for \(x\ge 2^{-2m}\) and to be linear from \(q_m(0)=0\) to the value \(-m\log2\) at \(2^{-2m}\).
Set \(Q_B(m)=\mathrm t\,q_m(B^*B)\).
Then at a finite logarithm
\[
      0\le Q_B(m)-\mathcal P(B)\le R_B(m),\qquad
             R_B(2m)\le 2\big(Q_B(m)-\mathcal P(B)\big).             \tag{4}
\]
In fact the test is exact above the cutoff and at zero.
Below the cutoff on the positive spectrum it lies between \(-m\log2\) and zero.
For \(0<t<2^{-2m}\) this makes \(q_m(t^2)-\log t\ge |\log t|/2\).
The first moment is finite since the positive part of the logarithm is bounded and the trace finite.
Thus \(R_B(m)\to0\) by integrability.
Given approximations to the finite logarithm, the second inequality and a search for a strictly small difference give the last individual assertion.

For clarity, these \(Q_B(m)\) are uniformly computable without any kernel or log input.
Take an integer \(D\ge1\) at least the square of the formal coefficient sum in absolute value.
On \([0,D]\) the Lipschitz bound \((m+1)2^{2m}\) suffices.
Using the degree \(N\) Bernstein polynomial after rescaling, the uniform error is at most \((m+1)2^{2m}D/(2\sqrt N)\), by the mean and variance of the binomial distribution and Cauchy–Schwarz.
Rounding the sampled values to rationals adds at most the maximum rounding error.
The total trace is the matrix size, and the rational polynomial traces are computed by the word tests.
This proves the asserted uniformity.

### A list covering the values with a tail estimate

Part 1 implies part 2 by C3028 applied to the entire covering sequence.
Part 2 implies part 3 since a bounded inverse gives a gap and a single group may be repeated.
For part 3 to imply part 4 take \(H_j(n)=2^n\) for all \(j\), using
\[
               R_B(m)\le M_p(B)/(m\log2)^{p-1}
\]
and the fact that \(2^{n(p-1)}/n\to\infty\).

For the remaining implication enumerate all triples of a matrix on a listed group, an index \(j\) and a positive integer \(N\) playing the role of a possible starting point in (1).
Every finite square integral matrix occurs by enumeration of its formal words on the marking.
At step \(r\ge1\) for such a triple, take \(n=N+2^{r+2}\) and compute a rational \(v_r\) within \(2^{-r-2}\) of \(Q_B(H_j(n))\).
If (1) holds from \(N\) on for the finite value \(\lambda=\mathcal P(B)\), (4) gives \(|v_r-\lambda|\le2^{-r-1}\).
To get a total procedure also for all incorrect guesses, start with \(z_1=v_1\) and project \(v_{r+1}\) to the interval
\[
                        [z_r-2^{-r},z_r+2^{-r}]
\]
to define \(z_{r+1}\).
Every resulting sequence has a computable limit uniformly in the triple since the remaining changes sum to at most \(2^{1-r}\).
On correct guesses no projection changes a term, by the two consecutive accuracy bounds.
Thus part 4 implies part 1.

### A diagonal choice with a lower bound at every large index

Enumerate the pairs of a matrix on the list and an index \(j\), with repetitions allowed.
An empty list would make (2) vacuous and can be enlarged by the trivial group.
Choose a closed rational subinterval of positive length \(d_0\) in the given open interval.
At step \(r\ge1\) take
\[
            N_r=2^{8r^2},\qquad d_r=d_0 2^{-3r^2},\qquad
            m_{j,r}=\max_{1\le n\le N_r}H_j(n).
\]
For the first \(r\) pairs compute \(Q_B(m_{j,r})\) to absolute error \(d_r/4\).
Inside the preceding interval choose a closed rational subinterval of length \(d_r\) whose distance from each computed rational is at least \(2d_r\).
For instance place \(r+1\) such candidate intervals starting at the left endpoint at successive spacings \(6d_r\).
They fit since \(d_{r-1}/d_r=2^{6r-3}\ge6r+1\).
Each rational rules out at most one candidate.

The unique nested point \(\lambda\) is computable.
If it equals \(\mathcal P(B)\), then for every fixed \(j\), once its pair with \(B\) has occurred,
\[
                 R_B(m_{j,r})\ge Q_B(m_{j,r})-\lambda\ge d_r .
\]
Here (4) supplies the sign, while the separation supplies the magnitude.
For \(N_{r-1}<n\le N_r\), where \(N_0=1\), monotonicity of the integral tail gives
\[
            n R_B(H_j(n))\ \ge\ N_{r-1}d_r
                    =d_0 2^{8(r-1)^2-3r^2}\longrightarrow\infty .
\]
This proves (2) even for a nonmonotone table.
The earlier moment bound excludes every \(p>1\) when the exponential test is included.
On \(0<t<2^{-h_j(n)}\), the integrand in (3) dominates \(n|\log t|\), proving (3) with the tests \(h_j\).
Adding the fixed group in C3020 is allowed by its word algorithm.
The logarithm just constructed is computable and hence upper semicomputable, so the scalar square assertion follows there.
On the other hand C3028 applied to this one computable number supplies a torsion-free group with decidable word problem and a boundedly invertible representative.

### Comparison with effective spectral estimates

The individual estimate in [C447](Yin_C_A0447_v1.md#how-much-positive-spectrum-must-accumulate-at-zero) uses computable decay of spectral counts to recover a nullity.
[Löh and Uschold, arXiv v4, Theorem 7.1 and its proof, pp. 24–25](../literature/pdf/LU23--arxiv-v4.pdf#page=24) obtain computability of the \(L^2\)-torsion of a finite free \(G\)-CW-complex over a finitely generated group with vanishing \(L^2\)-Betti numbers and positive Novikov–Shubin invariants, relative to the word problem.
In their proof the Laplacian logarithms have polynomial error bounds with constants that can be fixed for the individual input.
I checked that statement and the use of the error estimate in the proof as a comparison only.
Here (4) needs no acyclicity and the enumeration includes guesses for the individual constants.
The conclusion (2) is about the integrated logarithmic tail, distinct from the lower bounds for the spectral mass along a subsequence in C1233.

## Current assessment

[Selected decision](#decision-reviewed-uniform-lists)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between containment in a uniformly computable list and simultaneous realizations with higher logarithmic moments. A computable value forcing slow integrated tails on every representation on a given list. |
| argument | [Argument](#argument) | Truncations at zero and the word algorithm, an effective covering sequence over all possible individual thresholds, and a nested choice avoiding all specified tail rates at every sufficiently large index. |
| dependency | [C3028](Yin_C_A3028_v1.md#decision-reviewed-all-finite-logarithms) | Sparse simultaneous realization of a uniformly computable sequence with bounded inverses. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The fixed finitely presented group with decidable word problem realizing all upper semicomputable logarithms. |
| dependency | [C1233](Yin_C_A1233_v1.md#decision-reviewed-computable-rates) | Effective Bernstein polynomial trace estimates for the continuous logarithmic truncations, and comparison of the rate notions. |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Comparison with individual nullity recovery from small spectral counts. |
| support | [LU23](../literature/pdf/LU23--arxiv-v4.pdf#page=24) | Theorem 7.1 and the Laplacian logarithm estimate in its proof on pp. 24–25, for comparison only. |

### Decision reviewed-uniform-lists

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:02 |
| status | proved |
| reason | R3026 checks the kernel convention, the uniform procedure even for incorrect threshold guesses, and the lower estimate throughout each block of indices. The groups and rates are specified before choosing the exceptional value. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between containment in a uniformly computable list and simultaneous realizations with higher logarithmic moments. A computable value forcing slow integrated tails on every representation on a given list. |
| argument | [Argument](#argument) | Truncations at zero and the word algorithm, an effective covering sequence over all possible individual thresholds, and a nested choice avoiding all specified tail rates at every sufficiently large index. |
| dependency | [C3028](Yin_C_A3028_v1.md#decision-reviewed-all-finite-logarithms) | Sparse simultaneous realization of a uniformly computable sequence with bounded inverses. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The fixed finitely presented group with decidable word problem realizing all upper semicomputable logarithms. |
| dependency | [C1233](Yin_C_A1233_v1.md#decision-reviewed-computable-rates) | Effective Bernstein polynomial trace estimates for the continuous logarithmic truncations, and comparison of the rate notions. |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Comparison with individual nullity recovery from small spectral counts. |
| support | [LU23](../literature/pdf/LU23--arxiv-v4.pdf#page=24) | Theorem 7.1 and the Laplacian logarithm estimate in its proof on pp. 24–25, for comparison only. |
| review | [R3026](../audits/reviews/Yin_R_A3026_v1.md#finding) | Independent review of the equivalences, exceptional value, every-index limit and weighted conclusions, including comparison with the cited sources. |
