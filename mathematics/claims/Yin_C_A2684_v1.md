---
author: Yin
---

# Modular right annihilators forced by the original translated trial columns

For A0006 v2 on S49, use the unmodified arithmetic matrices of [C2006](Yin_C_A2006_v1.md#statement).
The two extra equations of [C2683](Yin_C_A2683_v1.md#statement) are absent.
The same small inverse cost would now require a single scalar to have right annihilators at many primes and at large powers of a common modulus.
The comparison with [C1455](Yin_C_A1455_v1.md#statement) is only thematic.
Here no valuation on a division ring or local indicability is assumed.

## Statement

### Original columns

Use the first unit interval in C2006, \(B\) of order \(N\) over \(\Gamma\), the actual array \(V\) of \(D\) trial columns, and
\[
 P\asymp\sqrt L,\quad \log Q\asymp P,\quad
 r=\lceil L/(2\log Q)\rceil,\quad
 h=2-\zeta_1-\zeta_2,\qquad m=\lfloor\theta r\rfloor
\]
with fixed \(0<\theta<3/4\).
The letters \(\zeta_1,\zeta_2\) generate a free group.
Use the diagonal \(C'\) of C2008 and the indices of C2537, writing
\[
 s=\lfloor P^{1-10^{-9}}\rfloor,\quad N_0=84(s-1)+2,\quad n_0=N_0-1,\qquad
 |C'_j|=D_0\binom{n_0}{b_j},\qquad 0\le b_j<s ,
\]
where \(D_0\) is a positive integer and each index occurs \(D/s\) times.
All primes in \(Q\) exceed \(P\).

Take any overgroup \(G\supseteq\Gamma\), representatives \(w_i\) of \(N\) distinct left cosets \(w_i\Gamma\), and put \(X_j=\sum_i w_i V_{ij}\).
Let \(Y\in\mathbb ZG\) be nonzero and primitive, meaning its coefficients have gcd one.
Assume, along the choices as \(L\) grows, that
\[
 K=|\operatorname{supp}Y|,\qquad \log(2K)=o(P),\qquad
                   YX_j\in\mathbb QG h^m\quad(1\le j\le D).            \tag{1}
\]
In particular C2006 (1) with its hypotheses implies (1) here after removing the content of \(Y\).
For (1) itself there is no size bound on the coefficients, no injectivity requirement and no torsion restriction on the overgroup.

### Conclusion

There is a positive integer \(d_*\) depending just on the construction such that \(d_*X_j\in\mathbb Z[1/Q]G\).
There is a common integer \(u=m-O(\log(2KL))=m-o(P)\), \(1\le u\le m\), with the following property for all large \(L\).

For every integer \(A>1\) prime to \(Q\), write \(J_A=\{j:A\mid C'_j\}\).
For every divisor \(M>1\) of \(A^u\) the reductions of \(d_*X_j\), \(j\in J_A\), give an injection of right modules
\[
 \big((\mathbb Z/M)\Gamma\big)^{J_A}
       \longrightarrow
       \{f\in (\mathbb Z/M)G:\overline Y f=0\},\qquad
       (f_j)\longmapsto\sum_{j\in J_A}\overline{d_*X_j} f_j.           \tag{2}
\]
Every reduction of \(Y\) to a prime field is nonzero.
Modulo \(A\) one may use the same integral vectors of polynomial support in place of the cleared \(X_j\), as specified below.

In particular the following two conclusions hold.

1. For all but at most two primes \(p\le s\), including always \(2,3,7\) among the successful primes, (2) gives a nonzero right annihilator modulo \(p^u\) which stays nonzero modulo \(p\).
2. A single modulus \(A\), independent of \(G,Y,w_i\), works on at least \(D/2\) columns with
   \[
        \log A\ge s,\qquad \log\operatorname{rad}(A)\ge s-o(s),\qquad
        \log(A^u)\ge (1-o(1))sm .                                     \tag{3}
   \]
   Here \(\operatorname{rad}\) is the product of distinct prime factors.
   These columns therefore work simultaneously at \(\gg s/\log s\) distinct primes and their \(u\)-th powers.

With \(G\) torsion-free this requires actual zero divisors over those prime fields in the same torsion-free group, even when \(Y\) is injective on the complex regular representation.
The conclusion by itself supplies neither (1) nor a characteristic-zero zero divisor.

## Argument

### Common denominators and separate coordinates

For the final edge replacement of C1483 write \(D_g=C_g-e_\alpha e_\beta^{\mathsf T}\), put \(z=D_g^{-1}e_\alpha\), and take the least positive \(d_z\) with \(d_z z\) integral.
Use \(d_*=3d_z\).
In (3) of C2008 and (7) of C2006 we can take this denominator in place of \(9|\det D_g|\) for the actual columns.
In detail, for some constant \(C\) we have
\[
 d_* X_j=\sum_{t=0}^{r-1} \frac{(C'_j)^t}{Q^{t+1}} Z_{jt}h^t,\qquad
 Z_{jt}\in\mathbb ZG,\qquad
 \sum_{j,t}|\operatorname{supp}Z_{jt}|\le L^C.                         \tag{4}
\]
Before the last two kinds of blocks, the input to each stage has the factor \((C'_j)^t/Q^t\) and its remaining denominator divides \(Q\) by the pivot formula.
The triangle factors commute with \(h\) and the word and degree operations are integral.
The five by five block has a single input, with inverse column
\((0,0,-2/3,2/3,1/3)^{\mathsf T}\).
The last edge copies each use \(-z\) times a single old variable.
Blocks of each kind are solved in parallel.
This proves the denominator assertion, retaining the polynomial count of C2006 before expanding each power of \(h\), since the sizes, including the number of columns and the number of translating elements \(w_i\), are polynomial.

For every \(j\) use the separate retained variable of C2006 with entry \(a-1\) in column \(j\) and zeros elsewhere, where \(a\in\Gamma\) has infinite order.
It survives degree splitting, and no variable there is isolated.
Choose an incident edge just before the positive path replacements of C1483.
Its first new variable is a signed left translate of \(a-1\) on this column and zero on the others, by the path equations.
The prescribed completion of that first pair supplies a last variable of the five by five block equal to \(-1/3\) times this value.
Any one of the final links on that variable supplies also the full vector of its multiples by \(-z\).
The old variables are retained at this step.
Thus after multiplying by \(d_*\) the multipliers on those rows include \(d_z\) and the entries of \(d_z z\) up to signs, times left translates of \(a-1\).
Their gcd is one by minimality of \(d_z\).

If a right combination of the cleared columns over \((\mathbb Z/M)\Gamma\) vanishes, with \(M\) prime to \(Q\), restrict to those individual cosets \(w_i\Gamma\).
Remove left translations in each.
An integer Bézout combination gives \((a-1)f_j=0\) for each coefficient \(f_j\).
This forces \(f_j=0\) by finite support on the infinite translation orbits, over the residue ring itself.
This proves independence of all the columns, including at the prime three.

### Simultaneous vanishing

Use
\[
             u=m-\lceil \log_2(K L^C)\rceil-4 .
\]
This is positive for large \(L\) since \(m\asymp P\).
In \((\mathbb Z/A^u)G\) all terms of (4) for \(t\ge u\) vanish when \(j\in J_A\).
For \(t<u\), \(h^t\) uses only positive words of lengths up to \(t\), hence fewer than \(2^{t+1}\) terms.
Consequently
\[
   \left|\operatorname{supp}\big(d_*YX_j\bmod A^u\big)\right|
                      \le K L^C 2^u<2^{m-1}.                          \tag{5}
\]

For each prime \(p\mid A\), (1) expresses \(d_*YX_j\) as \(E h^m\) with \(E\in\mathbb QG\).
Its product lies in \(\mathbb Z_{(p)}G\) by (4).
C2683 (5) and the denominator consequence there give \(E\in\mathbb Z_{(p)}G\).
Indeed in one left coset of the free group every longest word with a nonzero coefficient allows at least \(2^{m-1}\) positive suffixes of length \(m\) without cancellation, with unique contribution up to sign at the resulting words.
This works modulo any positive power of \(p\), so reduction modulo \(p\) after clearing a minimal excess denominator rules out such a denominator.
Now apply the same bound modulo \(p^{u\nu_p(A)}\).
By (5) the product must vanish there.
This holds for every prime factor and proves vanishing modulo \(A^u\), hence (2) by independence and reduction.
For \(M=A\) only \(Q^{-1}Z_{j0}\) remains in (4), so the integral vectors \(Z_{j0}\) themselves work, with no change of representative as \(A\) varies for a given column.

### Individual primes

For \(p\le s\) set \(v=\nu_p(N_0)\).
The base \(p\) digit \(d\) at place \(v\) of \(n_0=N_0-1\) is less than \(p-1\).
If \(p^{v+1}\le s\), the index \(b=(d+1)p^v\) is less than \(s\) and its binomial is divisible by \(p\).
Indeed \((1+x)^{n_0}\) modulo \(p\) factors as the product of \((1+x^{p^i})^{d_i}\) over its digits \(d_i\), and the digit \(d+1\) cannot be attained.
The prime is outside \(Q\).
If the inequality fails then \(v\ge1\) and \(p^v>\sqrt s\).
Three such distinct primes would give \(N_0>s^{3/2}\), impossible for large \(s\).
For \(2,3,7\) one may take \(b=2\) directly since \(n_0=84(s-1)+1\).

### Many columns for one modulus

Take \(b=\lfloor s/2\rfloor\) and
\[
         A=\gcd_{b\le t<s}\binom{n_0}{t},\qquad H_s=\operatorname{lcm}(1,\ldots,s).
\]
For \(b\le t<s\) one has \(\binom tb\mid H_s\).
Indeed in its factorial valuation each power \(p^i\le t\) gives a difference of floors in \(\{0,1\}\).
The same argument shows that every prime power dividing \(A\) is at most \(n_0\).
In particular \(A\) is prime to \(Q\) for large \(L\) since \(n_0=o(P)\).
The identity
\[
       \binom{n_0}t\binom tb=\binom{n_0}b\binom{n_0-b}{t-b}
\]
shows that \(\binom{n_0}b\) divides \(H_s A\).
For \(n\ge2\) one has
\[
                H_n\mid H_{\lceil n/2\rceil}\binom n{\lfloor n/2\rfloor}.
\]
Each prime power in \((\lceil n/2\rceil,n]\) contributes one in the floor calculation for this binomial and there is at most one such power per prime.
Iterating and using \(\binom n{\lfloor n/2\rfloor}\le 2^n\) gives \(\log H_s\le s\log 4+O(\log s)\), since the rounded arguments down to two sum to at most \(2s+O(\log s)\).
Consequently
\[
         \log A\ \ge\ b\log(n_0/b)-s\log4-O(\log s)\ \ge\ s
\]
for large \(s\), using \(\binom{n_0}b\ge(n_0/b)^b,\ n_0/b\ge160\) and \(\tfrac12\log160-\log4>1\).
Repeated prime factors cost at most \(\sqrt{n_0}\log n_0=o(s)\) in passing to the radical, since their primes are at most \(\sqrt{n_0}\).
This gives (3) and the claimed number of distinct primes.
All columns with \(b_j\ge b\) are included, at least half by the equal multiplicities.

## Current assessment

[Selected decision](#decision-reviewed-modular-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:04 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All choices in (1), the common right submodules in (2) and both prime estimates. |
| argument | [Argument](#argument) | Circuit variables, reduction, the free support argument and the binomial divisibilities in full. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Unmodified array, surviving separate variables, exact division from its inverse test and polynomial support count. |
| dependency | [C2008](Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | The stage formula (3) and linearity in the diagonal input. |
| dependency | [C2537](Yin_C_A2537_v1.md#decision-reviewed-projected-rows) | Values of the diagonal and multiplicities at every index. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The prime product and the parameter choice. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting, positive paths, five by five block and final edge lifts. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Actual indicator construction and sizes used in C2006. |
| dependency | [C2683](Yin_C_A2683_v1.md#decision-reviewed-halving) | Support and localization in (5) for arbitrary group extensions. |
| support | [C1455](Yin_C_A1455_v1.md#decision-reviewed-uniform-valuations) | Comparison only with valuation bounds over locally indicable groups. |

### Decision reviewed-modular-columns

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:09 |
| status | proved |
| reason | The path and two successive lifts supply a primitive list of multipliers, including at three. The common support threshold and the gcd estimate give all the claimed modular injections under the stated divisibility. No characteristic-zero kernel is inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All choices in (1), the common right submodules in (2) and both prime estimates. |
| argument | [Argument](#argument) | Circuit variables, reduction, the free support argument and the binomial divisibilities in full. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Unmodified array, surviving separate variables, exact division from its inverse test and polynomial support count. |
| dependency | [C2008](Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | The stage formula (3) and linearity in the diagonal input. |
| dependency | [C2537](Yin_C_A2537_v1.md#decision-reviewed-projected-rows) | Values of the diagonal and multiplicities at every index. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The prime product and the parameter choice. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting, positive paths, five by five block and final edge lifts. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Actual indicator construction and sizes used in C2006. |
| dependency | [C2683](Yin_C_A2683_v1.md#decision-reviewed-halving) | Support and localization in (5) for arbitrary group extensions. |
| support | [C1455](Yin_C_A1455_v1.md#decision-reviewed-uniform-valuations) | Comparison only with valuation bounds over locally indicable groups. |
| review | [R2667](../audits/reviews/Yin_R_A2667_v1.md#finding) | Independent check of the full statement and argument, including separate coordinates at composite moduli, both prime counts and the original inverse implication. |
