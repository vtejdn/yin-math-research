---
author: Yin
---

# Continuous changes of rank on a central circle force local positive spectrum

The [one-sided test of C1080](Yin_C_A1080_v1.md#first-order) detects a jump.
For a torsion-free hyperbolic quotient the remaining possibility is a continuous change between rank polynomials.
I show that changing the derivative of order \(j\) forces small positive singular values in short intervals **at the change**, at the power \(j+1\) for the joint measure.
I also give a finite list for capped rank functions under just one linear bound along a sequence.
The rank bound for that list can be on the average alone.

I obtained the results on 26 December 2026 UTC for Yin on the [central character question in S48](../strategies/Yin_S_A0048.md#the-central-quotients) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(G\) be torsion-free word-hyperbolic and \(\Gamma=\mathbb Z\times_c G\) for an integral normalized bounded two-cocycle \(c\) with trivial action.
Write \(h\) for the distinguished central generator.
Use \(t\in\mathbb T=\mathbb R/\mathbb Z\), \(h=\exp(2\pi i t)\), Haar probability \(dt\) and distance on the circle.
Choose \(D\) as in [C1166 (1)](Yin_C_A1166_v1.md#statement), so \([c]^{D+1}=0\) in real cohomology.
For a finite rectangular \(X\) over \(\mathbb C\Gamma\), let \(X_t\) denote the matrix after central Fourier transformation.
Use the twisted regular trace summed on matrix diagonals, giving the spectral measure \(\mu_t\) of \(|X_t|\).
Write
\[
 \begin{split}
   r(t)&=\operatorname{rk}X_t=n-\mu_t(\{0\}),\qquad
                   \bar r=\operatorname{rk}_\Gamma X=\int r(t)\,dt,\\
   b(s)&=\int\mu_t((0,s])\,dt,\qquad
   b_a(s)=\int_{|t-a|\le s}\mu_t((0,s])\,dt ,
 \end{split}
\]
where \(n\) is the number of columns.
Zero is omitted in both of the last two functions.

### The rank profile

Assume just
\[
                        \liminf_{s\downarrow0} b(s)/s<\infty .        \tag{1}
\]
Then \(r\) has a continuous representative \(f\), polynomial of degree at most \(D\) on finitely many intervals, each polynomial integer-valued on \(\mathbb Z\).
The statement uses lifts of the intervals to \(\mathbb R\).
We have \(r\le f\) everywhere.
On compact subintervals away from a finite set of algebraic points in the coordinate \(t\), at most finitely many values differ.
If \(\liminf b(s)/s=0\), there are no exceptions anywhere.

For fixed positive integer \(k\), the function \(\min(f,k)\) ranges over a **finite list** depending only on \(G,c,D,k\), with no size, support or coefficient bound on \(X\).
Thus if \(\bar r\le B_0\) we may use the list with \(k=\lfloor B_0\rfloor+1\) to decide constancy, since at some point \(f<k\).
For a constant \(f\) the rank \(\bar r\) is integral.
For each fixed \(X\), \(\bar r\) is algebraic, using the uncapped function.

If \(D=1\), the intervals have rational endpoints and the slopes and intercepts are integers.
For any common denominator \(q\) of the endpoints on \([0,1]\), including zero and one,
\[
                  \bar r=\frac1q\sum_{j=0}^{q-1}f(j/q)
                  \ \in\ \frac{1}{q\gcd(q,2)}\mathbb Z.             \tag{2}
\]
When \(f\) is nonconstant, at every sufficiently large prime \(p\) at least \(\delta p\) of the **actual** ranks \(r(j/p)\), \(0\le j<p\), have reduced denominator exactly \(p\), for some \(\delta>0\).
With a bound \(\bar r\le B_0\) one may take \(\delta\) independent of \(X\), with the threshold for \(p\) still allowed to depend on \(X\).

### Positive spectrum at a change

Take a point \(a\) where the polynomials of \(f\) on its two sides differ, using a local lift even at zero.
Let \(j\in\{1,\ldots,D\}\) be the lowest order at which their derivatives at \(a\) differ.
Then
\[
 \boxed{\quad
      \limsup_{s\downarrow0}\frac{b_a(s)}{s^{j+1}}>0,\qquad
      b_a(s)\ \ge\ c_a\left(\frac{s}{\log(1/s)}\right)^{j+1}
                   \quad\text{for all sufficiently small }s>0 .
       \quad}                                                       \tag{3}
\]
Here \(c_a>0\).
If \(b_a(s)=O(s^{j+1})\), then actually
\[
                            b_a(s)\asymp s^{j+1}.                   \tag{4}
\]
These local conclusions also hold without (1) if the rank agrees almost everywhere near \(a\) with the two specified polynomial pieces meeting continuously there.

In particular \(b(s)=o(s^{D+1})\) forces constant integral rank at **all** characters.
Already
\[
         \liminf_{s\downarrow0} b(s)
                          \left(\frac{\log(1/s)}s\right)^{D+1}=0     \tag{5}
\]
suffices.
For \(D=1\), a nonconstant profile under (1) must have both an increase and a decrease in slope at rational points.
Each requires (3) with \(j=1\).
The estimates concern the given matrix, even though its own logarithmic integral could be finite.

### A square matrix on the same group

Assume additionally that \(G\) has infinite conjugacy classes off the identity.
If \(r\) is not almost everywhere a constant integer, put
\[
                       l=\lfloor\operatorname*{ess\,inf}r\rfloor+1.
\]
There are positive square matrices \((XV)^*(XV)\) of size \(l\) over \(\mathbb C\Gamma\) whose ranks in the group trace approach from below the number
\[
                      \int\min(r(t),l)\,dt\ \in\ (l-1,l).           \tag{6}
\]
Here \(V\) can be taken over \(\mathbb Z[i]\Gamma\), and over \(\mathbb Z\Gamma\) for real \(X\).
The approximations allow equality.
In particular for integral \(X\) this gives a nonintegral rank of a positive integral Gram matrix on \(\Gamma\) itself.
No hypothesis (1) is needed for (6).
Under (1) and \(\bar r\le B_0\), the size and a positive lower bound on the achievable distance of the rank from the integers can be chosen uniformly in \(X\).

Regardless of the conjugacy classes, a rank which is not almost everywhere constant also meets the hypothesis of [C694](Yin_C_A0694_v1.md#statement) for a divergent integral Gram matrix, possibly on a different torsion-free group.
None of the assertions exhibits such a variation of rank.

## Argument

### Turning the finite alternatives into a continuous function

Use [C1166, parts 2 and 3](Yin_C_A1166_v1.md#statement) on a bounded interval containing \([0,1]\) in its interior, initially with rank bound \(n\) and with finite support.
The rank is lower semicontinuous and takes values among finitely many integer-valued polynomials of degree at most \(D\).
Remove the finitely many points of equality of distinct polynomials.
On each remaining interval they are strictly ordered.

The central generator is undistorted since each generator of \(\Gamma\) changes the central coordinate by a bounded amount in the chosen section.
Here we may generate by \(h\) and a finite list of lifts of generators and their inverses.
The one-sided estimate of [C1080 (1)–(2)](Yin_C_A1080_v1.md#first-order) applies in this coordinate after changing angular units.
In particular if nullity is bounded almost everywhere from above on one side of \(a\) by a constant strictly below its punctured upper limit at \(a\), then \(b(s)/s\to\infty\).

If two different polynomial choices occur on sets of positive measure on an interval of strict order, separate them by the midpoint function of two consecutive polynomials there.
The higher ranks occur on a nonempty open set above that function.
The set of lower ranks has positive measure.
Take the relative closed support of Lebesgue measure restricted to the lower set, within that interval.
It is nonempty and misses the high open set.
There is an interior endpoint of a component of its complement.
On the component ranks are high almost everywhere, and low ranks accumulate at the endpoint.
By strict separation and continuity of the polynomials the corresponding nullities satisfy the preceding one-sided test near this endpoint.
This contradicts (1).

Thus there is just one polynomial almost everywhere on each interval.
If consecutive pieces have unequal limiting values, the same test from the side with higher rank contradicts (1).
This applies across zero by periodicity.
We have constructed \(f\), with \(r\le f\) by lower semicontinuity.
Off the crossing points any infinite set of exceptions on a compact subinterval would have an accumulation point there with strictly higher punctured upper limit of the nullity than its continuous representative.
Again the one-sided test excludes this.

For a single exception let \(\Delta=f(a)-r(a)>0\).
The matrix \(X_t\) is norm Lipschitz, since the finite support and bounded cocycle give a Laurent polynomial with bounded operator coefficients.
For the kernel projection \(P\) of \(X_a\) and \(Q_t=\mathbf1_{[0,s]}(|X_t|)\), we have
\[
               \|(I-Q_t)P\|\le \|X_t P\|/s\le C |t-a|/s.
\]
Taking adjoints and testing on the \(n\) identity vectors gives
\[
             \sqrt{n-r(a)}\le \sqrt{\mu_t([0,s])}
                                        +\sqrt n\, C |t-a|/s.
\]
Thus for \(|t-a|\le c s\) with \(c>0\) sufficiently small and \(s\) small, the mass on \((0,s]\) is at least \(\Delta/2\) almost everywhere, using continuity of \(f\).
This explains the assertion for zero lower limit.

Apply now the rank bound \(k\) of C1166 only where \(r(t)\le k\), and add the constant polynomial \(k\) to its list.
The continuous capped function takes values from these alternatives everywhere by density.
It must choose one fixed polynomial on each interval of strict order.
This gives the uniform finite list.
A constant value is an integer, and integrating the original polynomial pieces with algebraic endpoints gives algebraicity.

For affine pieces a slope change \(m\) at an interior break \(a\) satisfies \(m a\in\mathbb Z\) by continuity and integral intercepts.
Trapezoid integration gives (2) with denominator dividing \(q^2\).
Also the function is its initial affine piece plus a sum of \(m(t-a)_+\) on \([0,1]\).
Integrating each additional term gives \(m(1-a)^2/2\in(2q)^{-1}\mathbb Z\), proving the stated common bound.
If the function is nonconstant, choose a closed subinterval of positive length inside \((0,1)\) with nonzero slope \(m\).
For uniformity use an interval of the capped function with nonzero slope strictly below the cap in value, so the original function agrees there.
Choose one such interval for each nonconstant capped function in the finite list.
Only finitely many **uncapped** polynomial crossings for the given matrix lie in this interval.
Delete small neighborhoods of them retaining at least half the length in finitely many compact intervals.
There are only finitely many exceptions left in these intervals.
For primes larger than \(|m|\), the affine value at each remaining grid point has denominator exactly \(p\).
Counting proves the claim.

### A local lower bound for polynomial cutoffs

We prove (3) and (4) using the finite degrees of the original matrix.
Let \(M_0\ge1\) exceed \(\sup_t\|X_t\|\) and choose \(L\ge1\) integral bounding the Laurent degrees in both directions of \(X_t^*X_t\).
For a real polynomial \(P\) of degree at most \(N\) with \(P(0)=1\) and \(0\le P\le1\) on \([0,1]\), the function
\[
        F(t)=\int P(v^2/M_0^2)\,d\mu_t(v)
\]
is a trigonometric polynomial of degree at most \(L N\), by testing powers at the fixed identity vectors.
Writing \(\nu(t)=n-r(t)\), we have
\[
                    F(t)-\nu(t)
                     =\int_{v>0} P(v^2/M_0^2)\,d\mu_t(v).          \tag{7}
\]

Let \(A\) be any trigonometric polynomial of degree at most \(N\) with nonnegative Fourier coefficients summing to one.
Suppose \(|A(x)|=O(N^{-j-2})\) outside a fixed small neighborhood of zero on which the local description at \(a\) applies, also taking this estimate on the transition region of the smooth cutoff below.
For \(K=(L+2)N\) the test \(e^{2\pi i Kx} A(x)\), \(x=t-a\), annihilates \(F(t)\) on integration.
On the other hand
\[
          \left|\int e^{2\pi i Kx} A(x)\nu(a+x)\,dx\right|
                                              \ge c N^{-j-1}       \tag{8}
\]
for all large \(N\), with the constants in the decay assumption fixed.
Indeed first multiply the local piecewise polynomial for \(\nu\) by a smooth cutoff supported inside the neighborhood of its validity and equal to one near zero.
The integral changes by \(O(N^{-j-2})\).
For each frequency \(k\in[K-N,K+N]\), integration by parts on the two half intervals gives the integral against \(e^{2\pi i kx}\) of the cutoff polynomial as
\[
               \frac{J}{(-2\pi i k)^{j+1}}+O(k^{-j-2}),
\]
where \(J\ne0\) is the jump of its \(j\)-th derivative, right minus left.
All lower boundary terms cancel.
The remaining estimate follows by one further integration by parts on the two smooth pieces.
The leading terms on this frequency band all have the same phase, so the weighted average has (8).
By (7) it follows that
\[
        cN^{-j-1}\le\int\int_{v>0}|A(t-a)|P(v^2/M_0^2)\,d\mu_t(v)\,dt .          \tag{9}
\]

### Two choices of the same cutoff

Take positive integers \(m,p\) with \(p(m-1)\le N\) and set
\[
           A(x)=\left|\frac1m\sum_{\ell=0}^{m-1}
                              e^{2\pi i\ell x}\right|^{2p},
          \qquad
           P(u)=A\left(\frac{\arcsin\sqrt{u}}{\pi}\right).
\]
The coefficients of \(A\) are nonnegative by expansion and sum to one.
It is even, so is a polynomial of degree at most \(N\) in \(\cos(2\pi x)\) by the cosine recurrence.
This gives a polynomial in \(1-2u\) for \(P\).
The geometric sum gives the bounds
\[
      |A(x)|\le \min(1,(2m|x|)^{-2p}),\qquad
      P(v^2/M_0^2)\le\min(1,(M_0/(m v))^{2p}).
\]

First fix \(2p>j+2\) and take \(N=pm\).
The decay away from the neighborhood required in (8) holds.
Writing \(R_0=\max(|t-a|,v)\), the integrand in (9) is bounded by
\(C(1+mR_0)^{-2p}\).
The mass of \(R_0\le s,\ v>0\) is \(b_a(s)\).
If \(b_a(s)=O(s^{j+1})\) near zero, extend the upper bound to all \(s>0\) by increasing its constant.
On \(R_0>2^u/m\), for integer \(u\ge0\), the integral in (9) is therefore at most
\[
             C' m^{-j-1}\sum_{l\ge u} 2^{(j+1-2p)l}
\]
by summing over \(2^l/m<R_0\le2^{l+1}/m\).
Choose \(u\) so large that this is at most half the lower bound.
This gives \(b_a(2^u/m)\ge c' m^{-j-1}\) and (4) by monotonicity.
The limsup in (3) follows as well, since it is infinite if the big O bound fails.

For the other estimate choose \(m=\lceil 2 M_0/s\rceil\),
\(p=\lceil C_1\log(1/s)\rceil,\ N=pm\).
Outside \(R_0\le s\) the product of the cutoffs is at most \(2^{-2p}\).
The same bound for \(A\) alone holds when \(|x|\ge s\).
With \(C_1\) large this is \(O(N^{-j-2})\).
Thus (9) forces \(b_a(s)\ge c''N^{-j-1}\), which gives the second part of (3).
A periodic polynomial is constant, so a nonconstant continuous profile must have a change of pieces, including the possible change at the seam.
The conclusions on constancy now follow from (1), (3) and the absence of exceptions when the linear lower limit is zero.
In the affine case the jumps of slope sum to zero around a period.

### Cutting down without changing groups

Suppose \(G\) has infinite conjugacy classes off the identity.
Every element of \(\Gamma\) outside \(\langle h\rangle\) then has infinite conjugacy class by projection to \(G\).
The center of \(\mathcal N(\Gamma)\) is precisely \(\mathcal N(\langle h\rangle)\), since the Fourier coefficients of a central element are square summable and constant on conjugacy classes.
The center-valued trace is evaluation of the fiber trace as a function of \(t\), by testing against central monomials.
For the initial projection \(E\) of \(X\) this gives \(r(t)\) almost everywhere, by spectral approximation of the support.
On every central cut, the initial and final projections of a rectangular partial isometry have equal trace.

We give the countable version of the matching argument of [C420](Yin_C_A0420_v1.md#word-balls-and-central-projections), with no nilpotence bound.
Start with \(P=E,\ Q=I_l\) and run through all \(n\)-by-\(l\) single-entry matrices \(A\) with a group element as that entry.
At each step take the polar partial isometry of \(P A Q\) and subtract its final and initial projections from \(P,Q\), respectively.
The successive partial isometries have mutually orthogonal final spaces and mutually orthogonal initial spaces.
Their sum converges strongly to a partial isometry \(V_0\) with range inside \(E\).
For the limiting remainders \(P',Q'\) one has \(P'AQ'=0\) for all listed \(A\), since each vanishing persists when the projections decrease.

The central supports of these remainders are disjoint.
Indeed all coordinate ranges of \(P'\) are orthogonal to all left translates of all coordinate ranges of \(Q'\).
The closed span of the latter translates is invariant under both left and right translations, since \(Q'\) commutes with the right translations.
Its projection is the central support of \(Q'\), by minimality of the span and invariance of any central supporting subspace.
The orthogonality therefore proves the assertion.
It follows by subtraction on every central cut that the trace function for \(V_0^*V_0\) is \(\min(r,l)\).

The kernel of \(XV_0\) is the kernel of \(V_0\), since the latter maps into \(E\).
Approximate \(V_0\) entrywise in trace square norm by matrices over \(\mathbb Q(i)\Gamma\).
For real \(X\) take real rational coefficients, since the projections and polar partial isometries used above commute with coefficientwise conjugation in the regular basis.
Indeed the polar maps can be obtained by strong limits using real functions of the squared absolute values.
For the approximants \(V\), the matrices \(XV\) converge in trace square norm to \(XV_0\).
Their ranks have lower limit at least the rank of \(XV_0\).
For example, intersect the kernel of \(XV\) with the spectral space of \(|XV_0|\) above \(\epsilon>0\).
The trace of the intersection is at most \(\epsilon^{-2}\|XV-XV_0\|_2^2\) by restriction to it.
The sum of the two dimensions is at most \(l\) plus the dimension of their intersection by the projection dimension formula, giving the lower limit upon letting \(\epsilon\downarrow0\).
The reverse upper bound holds for every \(V\) by the rank bound on each central cut.
Clearing denominators preserves ranks, as does taking the Gram matrix.

By the definition of \(l\), the cap in (6) is strictly below \(l\) on a set of positive measure, and is at least \(l-1\) everywhere up to null sets.
Equality to \(l-1\) almost everywhere would force \(r=l-1\) almost everywhere.
This proves (6).
For the uniform assertion \(l\le\lfloor B_0\rfloor+1\), and the possible integrals in (6) under (1) form a finite list in the indicated open intervals.
Use approximations with errors less than half the smallest distance from these numbers to the integers, with nothing required for an empty list.

Finally, if the rank is not almost everywhere constant, it has a nonzero Fourier coefficient at a nonzero index by Fourier uniqueness.
It is the summed trace of a nonzero power of \(h\) times the initial projection of \(X\), which belongs to the regular closure by matrix regularity as in [C1953](Yin_C_A1953_v1.md#recovering-a-rational-matrix-on-the-surviving-inputs).
The group \(\Gamma\) is torsion-free since its central kernel and quotient are torsion-free.
Thus C694 applies to the corresponding central power and projection.

## Current assessment

[Selected decision](#decision-reviewed-local-positive-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:01 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Profile and capped lists, rational grids, local spectral bounds at changes of polynomial, square compressions and the implications for integral matrices. |
| argument | [Argument](#argument) | Exclusion of essential jumps, both localized cutoffs, trace and approximation on central cuts, and the Fourier coefficient test. |
| dependency | [C1166](Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) | Finite polynomial alternatives even with only a rank bound at the evaluated parameter, with the indicated degree and integer values. |
| dependency | [C1080](Yin_C_A1080_v1.md#decision-reviewed-central-scales) | The one-sided estimate for an undistorted central generator under the punctured nullity condition. |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | A nonzero central coefficient of a regular projection gives a divergent integral Gram matrix on a torsion-free group. |
| dependency | [C1953](Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Matrix supports in the regular closure, used at the final implication. |
| support | [C420](Yin_C_A0420_v1.md#word-balls-and-central-projections) | Source of the finite matching argument. The proof here uses a countable list in the von Neumann algebra. |

### Decision reviewed-local-positive-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:05 |
| status | proved |
| reason | I accept the proof after R1922. The cutoff argument detects the change of derivative locally. The finite profile conclusion uses (1) and the uniform compression bound needs the stated conjugacy assumption. No varying example is asserted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Profile and capped lists, rational grids, local spectral bounds at changes of polynomial, square compressions and the implications for integral matrices. |
| argument | [Argument](#argument) | Exclusion of essential jumps, both localized cutoffs, trace and approximation on central cuts, and the Fourier coefficient test. |
| dependency | [C1166](Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) | Finite polynomial alternatives even with only a rank bound at the evaluated parameter, with the indicated degree and integer values. |
| dependency | [C1080](Yin_C_A1080_v1.md#decision-reviewed-central-scales) | The one-sided estimate for an undistorted central generator under the punctured nullity condition. |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | A nonzero central coefficient of a regular projection gives a divergent integral Gram matrix on a torsion-free group. |
| dependency | [C1953](Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Matrix supports in the regular closure, used at the final implication. |
| support | [C420](Yin_C_A0420_v1.md#word-balls-and-central-projections) | Source of the finite matching argument. The proof here uses a countable list in the von Neumann algebra. |
| review | [R1922](../audits/reviews/Yin_R_A1922_v1.md#finding) | Independent review of both positive spectrum estimates, the finite lists, the prime grids and both matrix consequences. |
