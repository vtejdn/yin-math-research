---
author: Yin
---
# Finite corners for counting measure and for weights on factors

A positive density on an infinite type I factor must be bounded if every approximation by finite corners is to work.
On a type \(\mathrm{II}_\infty\) factor, both the density and its inverse can be unbounded.
On a type III algebra no normal semifinite weight of infinite mass passes this test.

I developed these cases on 22 December 2026 UTC for Yin's [weight calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
All uses of finite mass refer to the weight under test, with no division by the mass of a corner.
Use the [type, trace and integration conventions of Hiai](../audits/literature/Hia20/Yin_U001.md#examples-and-types).

## Statement

### A scalar minimization and the factor tests

Say that a normal semifinite weight passes the approximation test if [the four numbered conditions of C1264](Yin_C_A1264_v1.md#three-tests-with-finite-corners) hold.
They include convergence of all the fits after entrywise compression along every increasing exhaustion by projections of finite weight.

Let \(\mathcal M\) be a semifinite factor with a faithful normal semifinite trace \(\tau\).
For normal semifinite weights \(\varphi=\tau_A,\ \psi=\tau_B\) use the positive densities of [C1265](Yin_C_A1265_v1.md#oppositely-moving-cuts).
Then
\[
        D(\varphi,\psi)
          =\min_{t\ge0}\big\{\tau((A-t)_+)+\tau((t-B)_+)\big\}.       \tag{1}
\]
If all values are infinite this means \(D=\infty\).
In particular \(\varphi\) passes the test exactly when either it has finite mass or
\[
                 \tau((A-b)_+)+\tau((a-A)_+)<\infty
                    \quad\text{for some }0<a\le b<\infty .           \tag{2}
\]
This gives the following distinctions.

1. For \(\mathcal B(H)\) on an infinite-dimensional Hilbert space, with the usual trace, the test at infinite mass is equivalent to boundedness of \(A\) together with finite rank of \(1_{[0,\epsilon)}(A)\) for some \(\epsilon>0\).
   The lattice condition on projections of finite weight alone does not suffice.
   There are also faithful examples where even the join of two projections of finite weight has infinite weight.
2. On every type \(\mathrm{II}_\infty\) factor there are faithful infinite-mass examples passing the test with \(A\) and \(A^{-1}\) both unbounded.
   There are also faithful examples failing it with \(A\ge1\).
3. On every nonzero type III algebra there are faithful normal semifinite weights of infinite mass, and none pass the test.
   There is no nonzero normal semifinite trace.
4. Integration for counting measure passes even the monotone test on positive elements.
   On the other hand, convergence on every projection need not imply pointwise convergence of normal weights on all positive elements.
   Outside normal weights even complete agreement on all projections need not imply equality.

## Argument

### Scalar thresholds

By the [optimal intervening trace of C1265](Yin_C_A1265_v1.md#decision-reviewed-trace-comparison), finite error gives a normal semifinite minimizing trace.
By [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) its bounded density coordinate is central and has no spectral mass at one.
Thus that trace is \(t\tau\) for a finite scalar \(t\ge0\), including zero.
For this scalar the least correction masses in the two inequalities of C1265 are precisely the two summands in (1).
Indeed the positive parts give admissible corrections when finite.
Conversely, test the inequalities on finite-\(\tau\) subprojections of \(1_{(t,\infty)}(A)\) and \(1_{[0,t)}(B)\) respectively.
Exhausting the two cuts gives the lower bounds by [the argument for C1265 (6)](Yin_C_A1265_v1.md#matching-both-sides-of-a-threshold).
This proves (1), including the infinite case by the upper bound for every finite choice of costs.

Take \(B=L A\) for finite \(L\ge1\).
In (1) the scalar \(t=0\) gives \(\varphi(1)\).
A positive \(t\) gives the upper tail at \(b=t\) and \(L\) times the lower tail at \(a=t/L\).
Conversely take \(t=b,\ L=b/a\).
Now [C1265 (4)](Yin_C_A1265_v1.md#which-weights-allow-arbitrary-finite-corners) proves the criterion.

### Type I

For the usual trace a positive density with finite integral is bounded.
Indeed any spectral subspace above a given positive threshold has rank at most the integral divided by the threshold.
In particular the spectral subspace is zero for thresholds larger than the integral.
Applying this to \((A-b)_+\) gives boundedness of \(A\).
Finiteness of the lower integral implies finite rank below \(a/2\), and conversely boundedness and the stated finite rank condition give (2).

On \(\ell^2(\mathbb N)\), indexing from one, take \(A\) diagonal with entries \(j\).
Projections of finite weight have finite rank since \(A\ge1\).
They are precisely those projecting onto finite-dimensional subspaces of the form domain
\[
               \{\xi:\ \sum_j j|\xi_j|^2<\infty\}.
\]
This follows by summing the form in an orthonormal basis of the range, using bounded truncations and then monotone convergence.
This family is closed under finite joins and meets by linearity of the form domain.
Yet the density is unbounded, so the approximation test fails.
This separates the question in [Halpern, Kaftal and Zsidó](../audits/literature/HKZ91/readme.md#unaudited-discovery-overview) from the convergence requirement.

For an explicit failure, on two copies of \(\ell^2(\mathbb N)\) take orthonormal bases \(f_j,g_j\) and density
\[
                   A f_j=2^{-j}f_j,\qquad A g_j=2^j g_j .
\]
Both diagonal examples are faithful normal semifinite weights by the endpoints in C1256.
Let \(p\) project onto the span, always closed here, of the \(f_j\)'s.
It has weight \(1\).
The projection onto the span of \(f_j+2^{-j}g_j\) has weight
\(\sum_j 2^{1-j}/(1+2^{-2j})<\infty\), yet their join is \(1\) of infinite weight.
At step \(2j-1\) of an exhaustion \(\pi_k\) take the earlier full pairs together with the line of \((f_j+g_j)/\sqrt2\).
At step \(2j\) complete that pair.
Then
\[
   \varphi(\pi_{2j-1}p\pi_{2j-1})
       =\sum_{k<j}2^{-k}+(2^{-j}+2^j)/4,\qquad
   \varphi(\pi_{2j}p\pi_{2j})=\sum_{k\le j}2^{-k}.
\]
For the cost of the compressed mark \(p\) itself, the last summand in the odd formula has denominator eight instead of four, since the current block is squared.
The same nonconvergence holds for this cost.

### Type II with infinite trace

Let \(\mathcal M\) be a type \(\mathrm{II}_\infty\) factor.
Choose a faithful normal semifinite trace \(\tau\) as in C1265.
Its mass is infinite since otherwise faithfulness and the trace identity would force the unit to be finite.
There is no nonzero minimal projection, since such a projection would have scalar corner by spectral calculus and hence be abelian.
Consequently any nonzero projection contains projections of arbitrarily small strictly positive trace.
Start with a nonzero finite-trace subprojection, then split it into two nonzero pieces and keep one of smaller or equal trace at each step.

Choose pairwise orthogonal nonzero \(e_j,f_j\) of trace at most \(4^{-j}\) each for \(j\ge1\).
Their complement still has infinite trace.
Give \(A\) the values \(2^j\) on \(e_j\), \(2^{-j}\) on \(f_j\), and one elsewhere.
This defines a positive density by the indicated spectral projections, with zero kernel and no spectral mass at infinity.
It and its inverse are unbounded.
But \(\tau(|A-1|)\le\sum_j(2^j+1)4^{-j}<\infty\), giving (2) with \(a=b=1\).
For a failure take \(A\) equal to \(1+j/\tau(e_j)\) on \(e_j\) and one elsewhere.
The upper integral in (2) is infinite at every \(b<\infty\), since the individual terms are eventually at least \(j/2\).
Both examples are faithful normal semifinite by C1256.

### Type III

Use the construction by supports of normal states from [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281).
Here are the details ensuring infinite mass.
Since the unit is infinite, the defect translates used in [C1265](Yin_C_A1265_v1.md#type-iii) give infinitely many disjoint nonzero projections.
Inside each choose the support of a vector state.
Enlarge this family of states to one maximal for pairwise orthogonality of supports.
These supports sum to one, since a remaining nonzero projection would contain another vector support.
The sum of the states is a normal weight by taking suprema of finite sums.
It is faithful by the support property and has infinite mass.
Finite sums of the supporting projections have finite weight and increase to one, giving semifiniteness as in [C1264](Yin_C_A1264_v1.md#exhaustions).
The type III conclusion of C1265 excludes every infinite-mass example from the test.
For any normal semifinite trace \(\sigma\), traciality gives \(D(\sigma,\sigma)=0\), whereas C1265 (3) gives \(D(\sigma,\sigma)=\sigma(1)\).
This forces \(\sigma=0\).

### Infinite measures and the limits of projection data

On \(\ell^\infty(\mathbb N)\) the counting integral \(\varphi(h)=\sum_{j\ge1}h_j\) on positive sequences is a normal semifinite trace, by finite partial sums and the exhaustion by initial intervals.
Thus it passes the monotone test of C1264.
The normal semifinite weights
\[
                        \varphi_n(h)=\varphi(h)+2^n h_n
\]
converge to \(\varphi\) on every projection.
For a finite set the extra term vanishes eventually, and for an infinite set the mass is always infinite.
But on \(h_j=2^{-j}\) the values are two instead of one.

On \(\mathcal B(\ell^2(\mathbb N))\) use the usual trace on finite-rank positives and the value infinity on all other positive operators.
This defines a weight since the sum of two positive operators has finite rank exactly when both do, by the intersection formula for their kernels.
It agrees with the usual trace on every projection, even though its value on the diagonal with entries \(2^{-j}\) is infinite.
Its failure of normality follows by taking increasing finite truncations of that diagonal.
This example preserves even complete additivity on projections, by coincidence there with the normal trace.

## Current assessment

[Selected decision](#decision-reviewed-factor-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:42 |
| status | open |
| reason | The proposed scalar formula yields separate tests for the three infinite types and explicit limitations of convergence on projections. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar minimum, tail criterion, types I, II and III, counting measure and two projection pitfalls. |
| argument | [Argument](#argument) | Optimal corrections, spectral examples, small trace pieces, support families and explicit costs. |
| dependency | [C1265](Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) | Optimal trace, projection lower estimates, type III and equivalence with finite ideals. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Densities, endpoints and characterization of traces. |
| dependency | [C1264](Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Approximation, support properties, finite-weight exhaustion and monotone trace test. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#examples-and-types) | Infinite types, integration and usual trace. |
| dependency | [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Normal semifinite weights using mutually orthogonal supports of positive functionals. |

### Decision reviewed-factor-tests

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:48 |
| status | proved |
| reason | I accept R1218 including the [scope of the source statements](../audits/reviews/Yin_R_A1218_v1.md#inputs-and-attribution). The support construction explicitly uses normal states and the examples separate convergence of positive elements from convergence on projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar minimum, tail criterion, types I, II and III, counting measure and two projection pitfalls. |
| argument | [Argument](#argument) | Optimal corrections, spectral examples, small trace pieces, support families and explicit costs. |
| dependency | [C1265](Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) | Optimal trace, projection lower estimates, type III and equivalence with finite ideals. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Densities, endpoints and characterization of traces. |
| dependency | [C1264](Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Approximation, support properties, finite-weight exhaustion and monotone trace test. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#examples-and-types) | Infinite types, integration and usual trace. |
| dependency | [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Normal semifinite weights using mutually orthogonal supports of positive functionals. |
| review | [R1218](../audits/reviews/Yin_R_A1218_v1.md#finding) | Independent review of the factor minimum, both density tails, all three types, infinite measure and projection examples, with all dependencies. |
