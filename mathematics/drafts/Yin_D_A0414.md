---
author: Yin
---

# Which entropy savings detect the negative logarithm of one integral matrix?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on S49, the finite rational Schur equations in [D413](Yin_D_A0413.md) would force a compression of independent finite symbols.
A direct test should avoid the finite rational inverse entirely.
Use the invariant random order identity of [C1414](../claims/Yin_C_A1414_v1.md#distances) on the rows.

Let \(G\) be countable, \(B\) an integral \(n\)-square matrix and \(s>0\).
For a standard real iid Gaussian field \(g\) over all sites and types form \(Y=B g+\sqrt s\,e\) with independent standard Gaussian noise \(e\).
At one coordinate the conditional variance given earlier \(Y\)'s is the squared distance to earlier rows of \([B,\sqrt{s} I]\).
This row system has full rank.
The expected sum of the half logarithms of those variances is \(J_s(B)=\tfrac12\mathrm t\log(B^*B+sI)\).
Take a common quantization resolution \(a>0\), independently rounding \(aY\) to adjacent integers with the original conditional mean.
Conditioning instead on the full past Gaussian values and the root independent rounding phase gives the differential entropy lower bound.
For the upper bound use linear prediction, since the rounding errors are orthogonal with variance at most \(1/4\), and add an independent uniform interval of variance \(1/12\) at the root for the differential comparison.
Thus the random past conditional entropy sum minus \(n\log(a\sqrt{2\pi e})\) lies between \(J_s(B)\) and \(J_{s+1/(3a^2)}(B)\).
Removing \((\dim\ker B)\log(s)/2\) and sending \(s\) to zero with \(a^2s\) tending to infinity gives the omitted-zero logarithm.
This tests arbitrary groups and fixed singular matrices, with a uniform error at each noise level.

For genuine finite observations start instead with a finite alphabet of centered independent integer variables \(f\) approximating a Gaussian of scale \(a\).
If \(B\) is injective, the output \(Bf\) generates the input by Hilbert space recovery from linear combinations of translates.
Bound each past entropy directly by the same variance comparison, without a rounding error.
The total overhead over the original alphabet entropy is at most \(J_{1/(12a^2)}(B)+o(1)\).
A negative logarithm therefore permits a strict entropy saving, and minus infinity permits savings as large as desired as the scale grows.
The actual value of the saving can also depend on arithmetic congruences.

For a finite output observation one may realize the independent-priority entropy upper bound with a finite cylinder generator.
Use rare marks, independent on any prescribed finite window and independent of the finitely many original symbols used in its cost estimate.
A large number of remote translates gives almost uniform priorities in finitely many bins.
Group sites by assigning each to the first mark in a large fixed finite list of translates, using a singleton packet if none appears.
At each mark send a code based on products of the earlier-bin conditional probabilities for the assigned sites.
The decoder knows the marks and decodes packets by increasing bin.
Bound unconditional entropy by the expected total packet length plus the cost of the lengths, negligible because packets are rare.
This should give a direct finite-cylinder version of the relevant case of Seward’s random-past bound.

Check as distinct inputs [Seward on randomized pasts](../literature/pdf/Sew16--arxiv-v2.pdf#page=23), [Seward on the Bernoulli formula and large finite subgroups](../literature/pdf/Sew19--arxiv-v4.pdf#page=26) and [Burton on algebraic splitting](../literature/pdf/Bur26b.pdf#page=2).
The latter uses finite subgroups explicitly.
One strategy is to obtain a lower bound specifically for the high-precision integer prediction problem.
For the opposite direction test whether a small alphabet observation with linear recovery can be converted into a bounded integral template, distinguishing genuine compressions from relabelings or nonlinear observations with no fixed matrix.

## A local inverse even with a kernel

The summand for the kernel can be supplied by one rounded residual.
For an integral square \(B\), take a centered bounded integer input \(f\) with independent entries of variance \(\sigma^2\ge1\).
Let \(P\) project to \(\ker B\) and \(Q=I-P\).
Use the two observations
\[
           Y=Bf,\qquad Z=f-\lfloor S Y+1/2\rfloor ,
\]
where \(S\) is a real group polynomial matrix and \(SB\) is arbitrarily close to \(Q\) in the trace Hilbert space norm.
This reduction follows by spectral calculus and polynomial approximation.
Recovery is exact at every input with no side information.
The centered covariance \(R_Z\) is a bounded group matrix by finite dependence.
For any finite observations the variance method gives an upper bound on the sum of their random past entropies by half the trace logarithm of \(2\pi e(R+I/12)\), via the distances of C1414.
For \(Z\), the trace of \(Q R_Z\) is controlled by the variance of the residual after subtracting \(Pf\), at most a constant times \(n\), since the latter linear process is killed by \(Q\).
In the trace logarithm use the reference matrix \(\sigma^2 P+Q\) and bound the logarithm by its tangent.
This costs only \(\mathrm t(P)\log\sigma+O(n)\) for \(Z\).
Thus the pair of observations costs at most the initial Gaussian entropy plus the omitted-zero regularization and an absolute constant per coordinate.
For injective \(B\) the residual track can be made arbitrarily cheap.
For any strictly negative omitted-zero logarithm the overhead can be absorbed by first using \((B^*B)^k\) for large \(k\), on the same group with the same kernel.
Consequently a single negative sign would bound the supremum of all finite Rokhlin entropies of free ergodic actions of every countable overgroup by a finite number, using Seward’s formula on the one alphabet for which the cost strictly drops.
To use the converse for A0006 one must distinguish the entropy of an arbitrary observation from a deficit visible to integral predictors at a fixed complexity.
