---
author: Yin
---

# Strict decrease for four phases and failure for fewer phases

## Finding

At 2027-01-02T11:12 UTC an isolated agent for Yin independently checked the full statement and argument of C3077 v1 and found them valid.
The agent had no role in the development and received the fixed claim, the A0006 v2 contract, the relevant C2207 and C2206 mathematics and J25, including its reported intervals.
No claim assessment, earlier review file or development discussion was used.

### Kernel estimates

The two independent copies of the mixture in C2207 apply at every real frequency since the factorization is in law.
Their positive mixing variables allow conditioning for all \(s>0\).
The substitution \(v=\sin x/r\) against \(-\log v\) gives (3), and the differentiated cosine is bounded in absolute value by \(\pi\).
For \(0<\lambda a\le\pi\), the middle interval used in C3077 gives a fixed positive multiple of \(\lambda a^3\).
Scaling \(x=au\) in the upper bound leaves the finite integral of \(u^2\log(\pi/(2u))\) over \((0,1)\).

I checked (5) using the derivative of \(\sin z-z\cos z\) on the first half period and the decreasing absolute half-period integrals thereafter.
The chord on \([\pi,2\pi]\) integrates against \(|\sin t|\) to \(3/(2\pi)\).
Even using \(3.141<\pi<22/7\) separately in the positive and negative terms, the two lower bounds for \(F\) starting at \(\pi/2\) and \(\pi\) exceed \(1/3\).
The upper bound follows from \(1+\pi/2+\log 2<33/10\).

Differentiating \(B\) gives the displayed \(B'\), with both contributions to \(-2x\) present.
The estimate by \(1-8x/3\) inside the parentheses gives the required sign for \(x\ge2/5\).
Below this cutoff the constant term after factoring out \(x\) is at most \(21/300-8/3<-(21/10)(6/5)\).
Thus the negative mass in the integration by parts is at most \((21/40)e^{-12/5}<1/20\).
The derivative is integrable at zero and the original expression for \(B\) is regular at \(a=\pi/2\).
The primitive identity uses \(dF(\lambda t)/dt=(\sin(\lambda t)-\lambda t\cos(\lambda t))/t\), and the absolute interchange costs at most \(\int_0^a t|B(t)|\,dt/2\).
The signed mass on the upper half is \(B(a/2)\ge1/2\) since \(x/\sin x\ge1\).
Consequently for \(\lambda a\ge\pi\) the positive part there contributes at least \(1/6\), leaving at least \(1/600\) after all negative contributions.
The total positive mass is at most \(21/20\), giving the matching upper bound in (4).

After multiplication by \(2y/r\), the two regimes in (4) give bounds comparable to \(h(yr)\).
For each atom, \(h(v)\le8\int_{1/2}^1h(uv)\,du\) allows comparison with the uniform integral even though \(h\) changes monotonicity.
The uniform positive lower bounds on both densities give the reverse comparison.
For \(z\ge2\) the contribution from \(1\le t\le z\) has order \(\log^2(z)/z\), while the part from \(0<t<1\) is at most a constant times \((1+\log z)/z\).
For \(z\le2\) the quadratic comparison is uniform.
Dividing by \(y\) gives the first line of (1) with effective constants.
On \([n-1,n]\) for \(n\ge2\) the lower endpoint is at least \(n/2\), and \(\log(1+ns/2)\ge\log(1+ns)/2\).
For \(n=1\) direct integration of the comparison with \(ys^2\) suffices.
Strict decrease and the integer limit in C2207 (9) imply positivity at every finite frequency for \(s>0\).
At \(s=0\) the defining cosine is one.

### Trace and exact witnesses

The slot construction gives \(W^*V=A/4\) and \(\|A/4\|\le3/4\).
The paired singular spectrum, the two kernels and the complement of trace \(6k\) in C2206 give precisely the stated probability law after division by \(8k\).
Each squaring step duplicates the previous square with factor \(b_i^2\), giving size \(2^h\cdot8k\) and the same normalized law of \(|X|\) on the repeated blocks.
Functional calculus gives \(|\arg U|=\arccos(\operatorname{Re}U)\), including at \(-1\), and the last involution pairs \(U\) with \(U^*\).
This verifies (2) and the real integer traces.
The mass \(3/4\) at one ensures strictness even for \(A=0\).
For every \(h\ge4\), conditioning on the additional almost surely positive factors and using bounded convergence gives the limit \(\nu(A)/(4k)\).
The ordering concerns nonnegative frequencies.

For \(A=[1]\) the slot law gives weight \(1/4\) at \(1/4\) and \(3/4\) at one.
I checked the Haar moments by the constant term, inspected the indexing, zero padding and exact arithmetic of [the program](../../computations/programs/Yin_J_A0025/phase_differences.py), and reproduced the three intervals with the documented command.
Independently, setting \(t=\sin^2\theta\), I expanded \(2\sin\theta\sin((2n+1)\theta)\) by the binomial theorem.
The coefficient of \(t^{r+1}\) is
\[
  2(-1)^r\sum_{j=0}^r\binom{2n+1}{2j+1}\binom{n-j}{r-j}
  \qquad(0\le r\le n).
\]
Using exact integers, I checked these coefficients against the recurrence and evaluated their moments over the common denominator \(4\cdot 2^{(2h+4)(n+1)}\).
For \((h,n)=(1,8),(2,10),(3,225)\) the values of \(10^{10}(T_h(n)-T_h(n+1))\) lie strictly between \(L\) and \(L+1\) for \(L=-208142794,-65003049,-17278\), respectively.
These witnesses establish minimality among positive phase counts in this recursion alone.

### Sources and limits

The cited internal inputs cover the required laws, construction, integer decay and finite calculations.
I found no missing substantive source for the new argument.
This review checks the upstream results at these interfaces only.
The monotonicity and the three failures leave the individual and uniform determinant questions of A0006 v2 unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3077 v1 statement](../../claims/Yin_C_A3077_v1.md#statement) | All estimates, trace conclusions, phase counts and witnesses. |
| [Finding](#finding) | [C3077 v1 argument](../../claims/Yin_C_A3077_v1.md#argument) | Entire proof including (3) through (7), endpoints, constants and computations. |
| [Finding](#finding) | [C2207 v1 construction](../../claims/Yin_C_A2207_v1.md#four-conjugations) | Equations (6) through (8), normalization and the recursion used for other counts. |
| [Finding](#finding) | [C2207 v1 mixture](../../claims/Yin_C_A2207_v1.md#a-product-of-two-uniforms-inside-the-four-phases) | Independent mixing laws, density bounds and integer decay in (9). |
| [Finding](#finding) | [C2206 v1 slots](../../claims/Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates) | Admissibility and overlap of the two isometries. |
| [Finding](#finding) | [C2206 v1 spectral calculation](../../claims/Yin_C_A2206_v1.md#the-two-dimensional-calculation) | Positive singular pairs, kernel traces and complement for the law of the absolute value. |
| [Finding](#finding) | [J25 results](../../computations/programs/Yin_J_A0025/readme.md#results-and-limits) | Program inspection, reproduction and independent exact check of the three strict intervals. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison of scope only. |
