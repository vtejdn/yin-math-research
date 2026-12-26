---
author: Yin
---

# Rank profiles and positive singular values near a change of polynomial

## Finding

At 2026-12-26T13:03 UTC I independently reviewed for Yin the full statement and argument of [C1955 v1, initial decision](../../claims/Yin_C_A1955_v1.md#decision-initial), unfiltered Git blob bf456d790192fdbfcaae7b939fccb7d0d2d23819.
I worked in a separate agent context and took no part in developing the proof.
I formed my judgment from the fixed text, the [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) contracts and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior findings on C1955.
I then checked the selected decisions and the scope and bindings of the independent findings [R1117](Yin_R_A1117_v1.md#finding), [R1037](Yin_R_A1037_v1.md#finding), [R645](Yin_R_A0645_v1.md#finding) and [R1920](Yin_R_A1920_v1.md#finding) for the four dependencies used below.
I relied on these results at the indicated interfaces without repeating their full upstream proofs.

**The argument proves the statement.**
The two matrix consequences are conditional on the specified rank behavior.
No example with varying rank or resolution of either Task follows from this review.

### The profile and the prime grids

For every integer \(m\), the cohomology condition in C1166 reads \([mc]^{D+1}=m^{D+1}[c]^{D+1}=0\).
Finite support permits the common decay parameter one.
The bounded cocycle and the fixed generator lifts bound the central displacement per letter, giving \(|m|\le C|h^m|\) in the word metric.
The change of angle to \(2\pi t\) preserves the probability measure and the punctured upper limit in C1080.
The test uses the actual punctured limit superior, which can detect exceptional values on null sets.

In an interval of strict order, separate two positive-measure choices by consecutive polynomials \(P<Q\).
The set above their midpoint is open by lower semicontinuity and misses the relative measure support of the lower set.
At an interior endpoint \(a\) of the complement of that support, nonatomicity supplies distinct approaching points with rank at most \(P\).
The punctured upper limit of nullity is at least \(n-P(a)\), while on the adjacent component the almost everywhere bound \(n-Q(t)\) is locally strictly below that number by a fixed margin.
This contradicts (1) by C1080 (2).
The same gap argument applies to unequal one-sided limits, including at the seam, and to an accumulation of exceptions inside a compact interval with separated alternatives.
Lower semicontinuity gives \(r\le f\) by density of agreement.

At a drop of size \(\Delta\), the estimate on \((I-Q_t)P\) bounds its adjoint in norm as well.
Decomposing \(P=PQ_t+P(I-Q_t)\) on the trace vectors gives the claimed square-root inequality without identifying the two fiber algebras.
For \(c\) small the total mass on \([0,s]\) for \(|t-a|\le cs\) is at least \(n-r(a)-\Delta/4\).
For small \(s\) the zero mass there is at most \(n-f(a)+\Delta/4\) almost everywhere.
Thus \(b(s)\ge c\Delta s\), excluding every drop when the lower limit is zero.

The rank bound in C1166 is pointwise, so adding \(k\) to its list covers the cap almost everywhere, hence everywhere by continuity and finiteness.
There are finitely many choices on the components between crossings.
An average below \(k\) ensures that a constant cap is strictly below \(k\) and coincides with \(f\).
Rational coefficients give algebraic crossings and integrals for the uncapped profile, with integral constants also when \(D=0\).

For \(D=1\), the trapezoid rule is exact on the grid and periodicity combines the two half weights, giving a denominator dividing \(q^2\).
At a break \(a\) with slope jump \(m\), both \(ma\) and \(qa\) are integers, so \(qm(1-a)^2\) is integral.
The hinge expansion thus also gives a denominator dividing \(2q\), proving (2) by taking the greatest common divisor.
On an interior interval of length \(d>0\) with nonzero slope \(m\) below the cap, deletion around the uncapped crossings leaves at least \(dp/2-O_X(1)\) grid points of agreement.
For prime \(p>|m|\), the numerator at index \(i\) is \(mi\) modulo \(p\), nonzero for \(0<i<p\).
The minimum of \(d/4\) over the finitely many nonconstant capped profiles works when the family is nonempty.
Only the threshold must absorb the matrix-dependent losses.

### Localization at the change

Bounded integral phases and finite support give finite Laurent degree in the fixed regular basis.
Testing \(P(X_t^*X_t/M_0^2)\) on the identity vectors preserves the degree bound \(LN\).
All frequencies of the shifted test are at least \((L+1)N\), so its pairing with \(F\) vanishes.
In local coordinates the derivatives of the cutoff nullity agree across zero through order \(j-1\) and differ at order \(j\).
Its distributional derivative of order \(j+1\) is the right-minus-left jump \(J\) times the unit mass at zero plus a piecewise smooth function of bounded variation.
Pairing with the positive exponential therefore gives \(J/(-2\pi i k)^{j+1}\) with error \(O(k^{-j-2})\).
The leading terms have the same phase and magnitudes bounded below by a common multiple of \(N^{-j-1}\).
The nonnegative weights sum to one, and replacing the cutoff by the true nullity costs \(O(N^{-j-2})\) by the assumed decay and bounded mass.
This proves (8) even with only local almost everywhere agreement.
Since \(P(0)=1\), subtraction in (7) removes exactly the kernel and yields (9).

The squared normalized geometric sum has triangular nonnegative Fourier coefficients.
Taking its \(p\)-th power keeps their sum equal to one and gives degree \(p(m-1)\).
The cosine substitution gives a polynomial in \(u\), and the sine denominator is at least \(2|x|\) on the circle and exactly \(v/M_0\) at the spectral argument.
With \(p\) fixed, the dyadic bound on the complement of \(R_0\le 2^u/m\) has ratio \(2^{j+1-2p}<1\).
If \(b_a(s)=O(s^{j+1})\), a fixed \(u\) makes the integral over that complement less than half the lower bound in (9).
Taking \(m=\lceil 2^u/s\rceil\) then yields the lower bound for all small \(s\).
Failure of the upper bound gives infinite limsup directly.

For the logarithmic choice, \(2C_1\log 2>j+2\) absorbs the logarithmic factor in \(N\asymp s^{-1}\log(1/s)\).
The discarded product costs at most \(n2^{-2p}=O(N^{-j-2})\), proving the other bound in (3).
Both global smallness tests force zero linear lower limit.
The hypothesis \(b(s)=o(s^{D+1})\) contradicts the positive limsup at any change, and (5) contradicts the lower bound for all small \(s\) since \(j\le D\).
Matching through the seam would give a periodic polynomial if there were no change.
In degree one the slope jumps sum to zero, forcing both signs for a nonconstant profile.

### Compression and divergence

Under the conjugacy hypothesis, square summability confines the Fourier support of each central operator to \(\langle h\rangle\).
Pairing the initial projection \(E\) with all central monomials identifies its center-valued dimension with \(r\), using the summed matrix trace.
C420 supplies the idea of successive polar decompositions.
Here countability suffices because the orthogonal initial spaces bound the sum of squared norms on each vector, and the final spaces are also orthogonal.
The strong sum \(V_0\) is therefore a partial isometry.
The vanishing of every residual product persists under both decreasing projections.
The translated coordinate span for \(Q'\) reduces both regular actions and is contained in every central subspace supporting \(Q'\).
Orthogonality to the coordinates of \(P'\) gives disjoint central supports.
If \(d\) is the dimension function of \(V_0^*V_0\), the residual functions \(r-d\) and \(l-d\) are nonnegative with disjoint supports, hence \(d=\min(r,l)\).

The range in \(E\) gives \(\ker XV_0=\ker V_0\).
For the trace square norm approximants the intersection estimate gives
\[
 \operatorname{rk}(XV)\ge
 \operatorname{Tr}\mathbf1_{(\epsilon,\infty)}(|XV_0|)
 -\epsilon^{-2}\|X(V-V_0)\|_2^2 .
\]
Taking the lower limit before sending \(\epsilon\) to zero gives the integral in (6), and the fiber rank bound supplies the reverse inequality for each approximant.
Real conjugation commutes with the polar construction for real \(X\), so rational Fourier approximation and denominator clearing give the stated coefficient rings.
The Gram operation preserves the kernel.
The essential infimum gives strict inequality at the upper endpoint of (6), and equality at the lower endpoint would force an almost everywhere constant integer.
The finite lists for \(1\le l\le\lfloor B_0\rfloor+1\) give a uniform positive distance after allowing half the minimum gap for approximation.
Zero columns can pad the approximants to the common upper size while preserving rank.

Finally the rectangular relative inverse property used in C1953, stated explicitly in [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems), gives \(E=X^{[-1]}X\) over the actual regular closure, hence over its rank closure.
Even without the conjugacy hypothesis, \(\operatorname{Tr}(h^{-m}E)=\int e^{-2\pi i mt}r(t)\,dt\) by central Fourier transformation.
Essential variation gives a nonzero such coefficient with \(m\ne0\).
The power \(h^m\) is central of infinite order, and any torsion element of the extension maps to the identity and hence lies in its torsion-free kernel.
C694 thus gives the conditional divergent integral Gram matrix in the torsion-free class, with a possible change of group.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1955 v1 statement](../../claims/Yin_C_A1955_v1.md#statement) | All hypotheses and conclusions, including (1)–(6), the local version, uniformity and both matrix consequences. |
| [Finding](#finding) | [C1955 v1 argument](../../claims/Yin_C_A1955_v1.md#argument) | Whole proof including the punctured test, drops, caps, arithmetic, (7)–(9), both cutoff choices, compression, approximation and central pairing. |
| [Finding](#finding) | [C1166 v1](../../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) | Parts 2 and 3 for one variable, pointwise rank bounds, integer-valued alternatives, lower semicontinuity and Fourier averaging. |
| [Finding](#finding) | [C1080 v1](../../claims/Yin_C_A1080_v1.md#decision-reviewed-central-scales) | First-order (1)–(2) for the undistorted generator, including the actual punctured upper limit and the one-sided almost everywhere bound. |
| [Finding](#finding) | [C694 v1](../../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Nonzero central pairing of a commuting projection in the complex rank closure implies divergence on an integral Gram matrix in the torsion-free class. |
| [Finding](#finding) | [C1953 v1](../../claims/Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Rectangular relative inverses in the regular closure, giving the initial projection used for the pairing. |
| [Finding](#finding) | [C420 v1](../../claims/Yin_C_A0420_v1.md#word-balls-and-central-projections) | Source of the successive matching method only. The countable argument here uses no word-ball or nilpotence bound. |
