---
author: Yin
---

# Spread of the stable channel coordinates with missing equations at sparse sources

<a id="statement"></a>
## Passing from ordinary sites to every site

In the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the independent Hermitian arrays and channel notation](Yin_C_F0657_v1.md#statement).
In particular use (L-off), (D-trunc) and arbitrary couplings.
Fix a square tuple \(N\) over a finite extension of the level field with a fixed invertible substitution
\[
           U=\sum_{j\ge0} N_j\otimes U_j,\qquad U_0=I,
\]
and the channel spaces \(\mathscr A,\mathcal V,\mathcal T\) of the normalized input algebra, its stable noise ideal and that ideal multiplied on the right by \(U^{-1}\), respectively.
Here \(\mathscr A\) denotes the unamplified blocks, so every \(D\in\mathscr A\) gives \(D\otimes I\) in the amplified algebra.
Use compact regular chart regions after the finite level exclusions for the word bases and all fixed multipliers in use.
Use the same assertions for the transposed letters.

Suppose that, for deterministic \(v_n\ge1,\alpha_n>0\),
\[
 \begin{split}
       (v_n+\log n)\log n&=o(n),\qquad \liminf_n n\alpha_n/\log n>2,\\
      \sup_{z\in\mathbb C}\Pr\{|(W_j)_{il}-z|\le e^{-v_n}\}
              &\le1-\alpha_n\qquad(i<l,\ j\text{ active})
 \end{split}                                                         \tag{1}
\]
at all sufficiently large sizes.
One may instead use [the aggregate condition (2c)](Yin_C_F0657_v1.md#partial) with the spanning condition \(\sum_{j\in\mathcal J}\mathcal T N_j=\mathcal V\), leaving the condition on \(v_n\) as in (1).
The assertions are trivial for \(\mathcal V=0\) in the first conclusion below.

Let \(\mathcal B\) be a fixed basis of \(\mathcal V\).
For the conclusion (4) below fix **one** output idempotent \(P\) in the stable output noise ideal over the level field, before taking any columns or events.
Use its specializations on the regular compact regions, with finite exclusions also for this fixed choice.
The quantitative version below will specify separately how much a varying choice costs.
Take any bounded list \(x_\nu\) of columns, where bounded refers to the count only, on all \(n\) sites.
Assume their equations \(N(W)x_\nu=0\) hold outside at most a fixed number of sites, allowing arbitrary right sides there.
For any rows \(\rho_\nu\) put
\[
        h_i=\max_{D\in\mathcal B}
                    \left|\sum_\nu\rho_\nu D x_\nu(i)\right|.
\]
Use the maximum over an empty basis as zero.
For some fixed \(\xi>0\), almost surely eventually
\[
              \max_i h_i\le e^{C(v_n+\log n)\log n}
                             h^\downarrow_{\lfloor\xi n\rfloor},     \tag{2}
\]
where the decreasing rearrangement uses all sites.
This estimate is simultaneous in the rows, columns, missing sites and regular levels.
In particular the sites on the right may be required to lie in **any** set missing \(o(n)\) sites, decreasing the fraction there by a factor two.

Suppose moreover that the forcings at all sites are fixed by this prescribed \(P\) and that
\[
                 \log(1+\max_{j,i}|(W_j)_{ii}|)=o(n)
                                            \quad\text{almost surely}. \tag{3}
\]
For any fixed finite list of \(B\in\mathscr A\) this gives
\[
            \max_{i,B}\left|\sum_\nu\rho_\nu B x_\nu(i)\right|
                           \le e^{o(n)}h^\downarrow_{\lfloor\xi n\rfloor}.
                                                                         \tag{4}
\]
In particular this includes the identity matrix and all required blocks of normalized words before reaching the stable power.
More generally, at the same regular levels one can take a numerical output idempotent \(P'\) in the specialized stable output ideal, chosen using all data at each size and level, if the right side of (4) is multiplied by \(1+\|P'\|\).
For this variant require the forcings to be fixed by that same \(P'\) throughout the list at the given level and size.
The remaining subexponential factor is uniform in \(P'\).
An unrestricted size-dependent choice with no cost need not work.
The estimates apply when the forcing condition is only asserted on a specified sample event, with conclusions restricted to that event.
No assumption on the dependence of the sparse sources on the sample is needed.

<a id="argument"></a>
<a id="missing"></a>
## The sparse estimate survives deletion of a bounded number of rows

We adapt [the simultaneous sparse estimate (5)](Yin_C_F0657_v1.md#sparse).
Take no Gaussian columns.
For a fixed \(s\) we show that **more than \(s\)** of the exterior rows there have the indicated lower bound, uniformly in the vector coefficients.
Use the proof with threshold \(e^{-v_n} n^{-K_0}\) as there, a sufficiently large fixed \(K_0\), and the qualifying sets of colors for the current spanning condition.
In detail, for \(E'\) of size \(l'=\lfloor(1+\epsilon)l\rfloor\) take the rows of coefficients \(a_{hj}\) with a qualifying set at each of \(l\) sites \(h\) as there.
On the prescribed colors at \(h\) require \(\|a_{hj}\|_\infty\ge1\).
In the exterior use only rows \(i\) with all diagonals bounded by one.
Keep one separated fair pair where available among the indicated entries on each such row.
Given the indicators and candidate values, freeze the rest of the entries.
Write \(m'\) for the number of retained pairs.

For any admissible coefficients, a retained row has at most one bad choice since the two possible sums
\[
                       \sum_{h\in E',j>0}(W_j)_{ih}a_{hj}
\]
differ by more than \(e^{-v_n}/2\) in modulus on some coordinate.
Here one can use the bad condition that all real and imaginary parts have modulus at most \(e^{-v_n}n^{-K_0}\).
Failure in norm implies this condition.
By [the hyperplane count](Yin_C_F0398_v1.md#spread) used in that estimate, the number of possible patterns of bad choices is at most \(\exp(C l\log(2+m'/l))\).
Indeed only the \(O(l)\) real parameters of the coefficients enter, with \(O(m')\) affine comparisons, and a common slight contraction keeps weak threshold tests and removes equalities.
Count only patterns arising before contraction.

For a fixed such pattern, the probability of at most \(s\) successful rows among the \(m'\) is bounded by
\[
                       2^{-m'}\sum_{j=0}^{s}2^j\binom{m'}j .
\]
This simply specifies which rows need not be bad.
For every fixed \(\lambda>0\) the product of the sum and the pattern count is at most \(\exp(C_{\lambda,s}l+\lambda m')\).
Thus the same indicator averaging gives
\[
               \exp\left(C_{\lambda,s}l-
                         (1-e^\lambda/2)\sum_{i\in I'}q_i\right) ,
\]
where \(I'\) is the exterior set of bounded diagonals and \(q_i\) is the probability of retaining a fair choice there.
All mask probabilities and all sums in the two ranges of the cited sparse proof are unchanged.
In particular the small range uses a fixed strict margin above two for the capped sums, and the large range gives an exponential bound after choosing the maximum support fraction small.
The replacement of the constant \(C_\lambda\) by \(C_{\lambda,s}\) only requires a possibly smaller fixed maximum fraction.
The estimates are summable over all sizes and support counts after the union over \(E'\), the \(l\) tested sites, their colors and coordinates.
The number of possible choices of missing equations has not been multiplied into this estimate.
The estimate allows discarding up to \(s\) arbitrary successful rows chosen after all data.
Nothing here uses the growth bound on \(v_n\).

<a id="ideal"></a>
## The equation on the stable ideal

Write \(S_i=(x_\nu(i))_\nu\) as one column, and \(\rho=(\rho_\nu)_\nu\), repeating the channel matrices in all the copies.
The [identity of channel spaces (2)](Yin_C_F0657_v1.md#forcing) is
\(\sum_{j>0}\mathcal T N_j=\mathcal V\).
Also \(\mathcal T N_0\subseteq\mathcal V\).
Take rows indexed by bases \(B_\mu'\) of \(\mathcal T\) and \(D_\lambda\) of \(\mathcal V\).
Write
\[
     B_\mu' N_j=\sum_\lambda (D_j')_{\mu\lambda} D_\lambda,
                    \qquad Y_i=(\rho D_\lambda S_i)_\lambda .
\]
Thus the stack of \(D_j'\) over a spanning list of noise colors has a uniformly bounded left inverse.
Multiplying the actual equations by the fixed rows gives
\[
               D_0' Y_i+\sum_{j>0,l} (W_j)_{il} D_j'Y_l=0
\]
off the specified bounded set, keeping **all** inputs on the left.
Apply the sparse estimate just proved with \(s\) at least the number of omitted equations.
At least one supplied row is an equation.
By [the decreasing rearrangement argument (6)–(7)](Yin_C_F0657_v1.md#sparse), for the \(l\)-th largest norm \(r_l\) of \(Y\) we obtain
\[
                      r_l\le e^{C(v_n+\log n)}r_{l'+1}
\]
through a fixed small fraction of \(n\).
Indeed at each of the \(l\) largest sites the colors with \(\|D_j'Y_h\|_\infty\ge c r_l\) must meet every spanning set, provided \(c>0\) is sufficiently small and \(r_l>0\).
The selected row has bounded drift and diagonal terms and the other off-diagonal entries have polynomial norm eventually almost surely by the second moment bound.
Iterate at most \(O(\log n)\) times and compare maximum coordinates with Euclidean norms at fixed width.
This proves (2).
It used the full stable ideal in place of its left product by a marked coefficient, justified directly by the two displayed span relations.

With the additional forcing assumption use [the bounded iteration (3)–(4)](Yin_C_F0657_v1.md#forcing) at every site.
It writes \(S_i\) as a sum of the \(D_\lambda S_l\) with scalar coefficients bounded by a fixed power of \(n(1+\max_j\|W_j\|)\).
Even on multiplying by a fixed \(B\in\mathscr A\) on the left, each \(B D_\lambda\) belongs to the stable ideal, hence expands in the same basis with bounded coefficients.
After applying \(\rho\), summing and using (1)–(3) this gives (4).
If the stable ideal is zero, the iteration gives \(S_i=0\) under this forcing assumption.
This argument has no need of a level degree bound on the solutions or of a representation of their forces by independent probes.

<a id="choice"></a>
## Dependence on the output idempotent

Here are details of the more general estimate.
In the amplified expansion (4) of [the bounded iteration](Yin_C_F0657_v1.md#forcing), insert \(U^{-1}(P'\otimes I)U\) in the source term and then substitute the original equation for that forcing.
The terms involving the forcing now have stable multipliers linear in \(P'\), with norms at most \(C\|P'\|\) before multiplication by the site entries.
Stop every branch at the first use of the forcing in this recursion.
Only the remaining branches with no such factor require further expansion.
After the fixed stabilization count these also have stable multipliers and use no \(P'\).
This construction uses just the defining substitution at the chosen level and the stable power there.
All changes between the stable basis and its coordinates have bounded norms on the compact regions, with full specialized rank after the finite exclusions.
Thus, including the fixed \(B\)'s, the coefficient bound in the expansion preceding (4) is at most
\[
           C(1+\|P'\|)\big(n(1+\max_j\|W_j\|)\big)^C
\]
with a fixed exponent, absorbing also the number of terms.
This proves the quantitative version.

For clarity the following obstruction to removing the extra factor comes from [the first review](../audits/reviews/Yin_R_F0673_v1.md#finding).
Take \(N_0=I_2,N_1=E_{12},N_2=\mathrm i E_{22}\), with identity substitution at zero.
The noise ideal on both sides is spanned by \(E_{12},E_{22}\) and is idempotent since both elements are fixed by right multiplication by \(E_{22}\).
Use these two elements as basis.
For independent centered real signs divided by \(\sqrt n\) in both strict uppers, with Hermitian reflection and zero diagonal, (1) holds at \(v_n=\max(1,\log n)\), \(\alpha_n=1/2\) eventually, and (3) holds.
Let \(f=e_1\) on the sites, take \(t=e^n\) and force by \((t f,f)\), fixed by \(P'=E_{22}+t E_{12}\).
The solution satisfies
\[
                x_2=(I+\mathrm i W_2)^{-1}f,\qquad
                              x_1=tf-W_1 x_2 .
\]
Thus \(\|x_2\|\le1\) by Hermiticity and \(|x_1(1)|\ge t-1\) by the first row norm of \(W_1\).
For \(\rho=(1,0)\), \(h_i=|x_2(i)|\le1\).
Taking \(B=I_2\) violates the estimate without the factor.
All these statements hold even at one fixed regular level.

## Current assessment

[Selected decision](#decision-choices-reviewed)

## Assessment history

### Decision choices-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:09 |
| status | open |
| reason | This version specifies one fixed idempotent in (4), gives the quantitative cost for a varying choice, and retains the obstruction. The revised scope and proof await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All sites](#statement) | Estimates (2) and (4) with one fixed idempotent, the explicit cost for a varying choice, and its necessity on an example. |
| argument | [Missing rows](#argument) | Whole proof including the change to the small-support count and iteration. |
| support | [Idempotent choice](#choice) | Uniform bound for the numerical specialization and obstruction to omitting the cost. |
| support | [The full ideal](#ideal) | Injective stack, spread of the stable coordinates and the forcing idempotent. |
| support | [First review](../audits/reviews/Yin_R_F0673_v1.md#finding) | Origin of the counterexample for an unrestricted varying idempotent, proved directly here. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Ordinary and omitted sites in the singular rational problem. |
| dependency | [the independent Hermitian arrays and channel notation](Yin_C_F0657_v1.md#statement) | Fixed input algebra, stable powers and normalization of the laws. |
| dependency | [the aggregate condition (2c)](Yin_C_F0657_v1.md#partial) | Aggregate version of the scalar concentration criterion on a spanning set. |
| dependency | [the decreasing rearrangement argument (6)–(7)](Yin_C_F0657_v1.md#sparse) | Fair indicators, two ranges of the union bound and iteration using exterior equations. |
| dependency | [the hyperplane count](Yin_C_F0398_v1.md#spread) | Sign count for arbitrary coefficients of the sparse vectors. |
| dependency | [the bounded iteration (3)–(4)](Yin_C_F0657_v1.md#forcing) | Noise span relation and expansion from a right side in the stable output ideal. |

### Decision choices-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:40 |
| status | proved |
| reason | The independent recheck verifies the fixed idempotent, the cost of one numerical idempotent acting on the entire list, the obstruction to dropping its norm, and both sparse probability bounds. This resolves the ambiguity in the first version. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All sites](#statement) | Estimates (2) and (4) with one fixed idempotent, the explicit cost for a varying choice, and its necessity on an example. |
| argument | [Missing rows](#argument) | Whole proof including the change to the small-support count and iteration. |
| support | [Idempotent choice](#choice) | Uniform bound for the numerical specialization and obstruction to omitting the cost. |
| support | [The full ideal](#ideal) | Injective stack, spread of the stable coordinates and the forcing idempotent. |
| support | [First review](../audits/reviews/Yin_R_F0673_v1.md#finding) | Origin of the counterexample for an unrestricted varying idempotent, proved directly here. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Ordinary and omitted sites in the singular rational problem. |
| dependency | [the independent Hermitian arrays and channel notation](Yin_C_F0657_v1.md#statement) | Fixed input algebra, stable powers and normalization of the laws. |
| dependency | [the aggregate condition (2c)](Yin_C_F0657_v1.md#partial) | Aggregate version of the scalar concentration criterion on a spanning set. |
| dependency | [the decreasing rearrangement argument (6)–(7)](Yin_C_F0657_v1.md#sparse) | Fair indicators, two ranges of the union bound and iteration using exterior equations. |
| dependency | [the hyperplane count](Yin_C_F0398_v1.md#spread) | Sign count for arbitrary coefficients of the sparse vectors. |
| dependency | [the bounded iteration (3)–(4)](Yin_C_F0657_v1.md#forcing) | Noise span relation and expansion from a right side in the stable output ideal. |
| review | [Independent re-review](../audits/reviews/Yin_R_F0673_v2.md#finding) | Independent recheck of all-site spread with sparse forcing and the cost of a varying output idempotent. |
