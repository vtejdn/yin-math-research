---
author: Yin
---

# Independent review of the size obstruction for the singular law of cubic covers

## Finding

At 2026-12-26T19:53 UTC I found that the full argument of [C1999 v1, initial proposal](../../claims/Yin_C_A1999_v1.md#decision-initial), dated 2026-12-26T19:51 UTC, establishes its statement.
I reviewed it for Yin in an isolated agent context and took no part in developing the proof.
I first checked the fixed mathematics, the relevant conventions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and the indicated mathematical inputs without prior findings on C1999, development discussions or drafts.
After forming my judgment I checked the selected decisions and independent review scopes of the four direct dependencies.
The result concerns the specified last edge substitution outside the stated exceptional sets.
The test in (6) is sufficient, and its realization and the torsion-free lower-bound questions remain open here.

### The first moment that differs

The tree ball has \(1+3(2^{s-1}-1)\) vertices, which already exceeds \(2\ell\) for \(s=m+1\) and \(\ell>2\).
The reflection graph is edge transitive and has a cycle, so \(b\ge1\).
Two different nonbacktracking paths of length \(s\) with the same endpoints are simple and internally disjoint, since otherwise their union contains a cycle shorter than \(2s\).
There are at most three such paths by the degree bound.
Fixing a directed edge leaves \(2^{s-1}\) choices at most for the outgoing half and two for the other half, which gives \(b\le2^s\).

Restoring the deleted edge closes a path between the ports, so crossing a replacement takes at least \(2s-1+2\) steps.
Each copy retains \(b(3\ell/(2s)-1)>0\) cycles of length \(2s\), by edge incidence counting and \(s\le m\).
Every shortest cycle in the new graph therefore lies entirely in an identity-labelled copy and lifts closed at each starting point.
A closed walk with a nonempty reduction at length at most \(2s\) must itself be one such cycle, since any reversal or proper subcycle would give a shorter cycle after reduction.
Walks with empty reduction are exactly the returns in the covering tree, which is also the bipartite graph for \(T\) by contraction of its identity matching.
For \(q\) original vertices per side the excess per vertex is
\[
 \frac{3q\,(3\ell b/(2s)-b)\,4s}{2q(1+3\ell)}
 =\frac{3b(3\ell-2s)}{1+3\ell}.
\]
The two diagonal blocks of the adjacency power have equal summed traces by cyclicity.
Thus this is the normalized singular moment excess, including for the finite base, independently of the old edge labels.
The integral invertible finite base of C1484 has determinant of absolute value at least one, so this excess by itself gives no negative logarithm.

For an integral matrix on a torsion-free group, a primitive edge cycle of length \(a\) has \(a\) rotations even at its \(r\)-th repetition.
The factor \(a/(ar)\) in the formal exponent gives the integral factor \(1-\beta x^a\) for coefficient product \(\beta\) and trivial group product, and factor one otherwise since no positive power of a nonidentity group product is trivial.
This verifies the part of C1894 (5) used for both \(Y^*Y\) and the free group comparison.
The quotient of the series is integral since the denominator has constant term one.
The summed traces give \(k M_j\) on each side.
Equality below \(s\) makes the coefficient at \(s\) precisely \(-3kb(3\ell-2s)/(ds)\).
For \(w=3\ell-2s\), prime valuations give \(\gcd(ds,w)\le\gcd(d,w)\gcd(s,w)\), even when \(d,s\) share factors.
These last two divisors are \(\gcd(d,2s+1)\) and \(\gcd(s,3\ell)\), yielding (3).

### Counting exceptional parameters

The lower bound from (3) is at least \(s2^z/D_z(m)\).
When \(2^z\ge m^2\), the elementary bound \(D_z(m)\le(2s+1)s\le3m^2\) suffices.
For the other \(z\) I checked (4) simultaneously over the larger indicated range.
With \(h=u+z\log 2\), the positive divisor weights for \(n_A^\gamma\) telescope on prime powers.
Bounding the number of multiples of each divisor \(b\) by \(B/b\) bounds the mean of \(n_A^\gamma\) by the Euler product in the proof.
Its logarithm is bounded by \(C\gamma\sum_{p\le A}(\log p)/p\) because \(p^\gamma\le\sqrt e\) and \(1-p^{\gamma-1}\) is bounded away from zero.
The factorial estimate bounds the sum by \(2\log A\).
Each of \(s,2s+1\) is injective in \(m\) for fixed \(z\), with values in \([1,4M+1]\) for large \(M\).
The tail bound therefore costs \(O(M\exp(-h/(4\log A)))\), with \(h/(4\log A)\ge\sqrt h/20\).

Only the first divisor can have a prime above \(A\).
For each such prime the two congruences give at most one class modulo \(p r_p\), since \(r_p\mid p-1\).
The part of the reciprocal sum with \(r_p\ge p^{1/4}\) is \(O(A^{-1/4})\).
For the remaining primes in \([P,2P)\) their product divides the product of \(2^i-1\) up to \(i\le(2P)^{1/4}\), with logarithm \(O(P^{1/2})\).
Their reciprocal contribution is \(O(P^{-1/2})\) per dyadic interval.
The rounding terms for \(p\le M^{2/3}\) cost at most \(M^{2/3}\).
For larger \(p\), writing \(2s+1=ap\) gives \(a=O(M^{1/3})\).
Squaring \(3\cdot2^m\equiv-1\) and using \(2^{ap}\equiv2^a\) modulo \(p\) gives \(p\mid 9\cdot2^{a+2z}-2\).
This positive integer has \(O(a+z+1)\) prime divisors, each determining at most one \(m\).
Summing the latter bound over \(a\) and then all polynomial error terms over \(z\) costs \(O(M^{2/3}\log M+M^{1/3}\log^2 M)\).
This is \(o(M\exp(-c\sqrt u))\) uniformly for \(u\le2\log M\).
The exponential terms sum by \(\sqrt h\ge c'(\sqrt u+\sqrt z)\).
Off that union of exceptions, \(D_z(m)\le s_A(2s+1)_A\le e^h\), as required.

I multiplied the two reflections and obtained the displayed \(J\), with only entries \((1,3),(2,3)\) of \(J^2\) nonzero, both eight, and \(J^3=0\).
At \(r=2^{v-1}\) the quadratic term is divisible by \(2^{v+1}\) and the upper left entry of \(rJ\) is \(2^v\).
Reduction from any larger exponent thus has nontrivial kernel and is onto by the common generators.
The minimal exponent \(v\) increases strictly since \(5^{g+1}+1>2(5^g+1)\).
Consequently \(m(g)\) is injective, and \(g/2<s\le m=O(g)\) puts the image of the interval in a bounded number of dyadic ranges with \(M\asymp J\) and \(2\log M\ge\log J\) for large \(J\).
The resulting exceptions depend only on the indicated graph parameters and \(u,J\).
The dyadic choice of \(u\) tends to infinity for every prescribed \(\omega\) in the statement and ensures \(e^u\le\omega(g)\) on each interval.
Summing the \(o(J)\) exceptional counts up through the interval containing a given endpoint gives natural density zero.

### Stability and the two comparisons

Integrating each shifted tail against \(2jt^{2j-1}\) on \([0,R]\) and bounding the change of \(x^{2j}\) by \(2j\delta R^{2j-1}\) gives (5) including any mass at zero.
For \(k\le g\) the first test degree is \(O(1+\log g)<s\).
At fixed \(K\) the error multiplied by \(k\) tends uniformly to zero since it is at most \(L^{-1/8}\) times a fixed power of \(1+\log L\).
The integral tree moment and \(k M_j(Y)\in\mathbb Z\) force equality.
Jensen's inequality at a coordinate vector bounds the \(j\)-th power of the sum of squares of the coefficients in each column or row by \(k9^j\), whereas \(10^j\ge2k9^j\).
Integrality bounds the absolute sums by nine, hence the operator norm by nine.
Now \(9^{2s}\le\ell^7\) and \(d\le4\ell\), so the error through \(s\) times \(kd\) is \(O((1+\log L)^2L^{-1/8+2\eta})=o(1)\).
Formula (2) puts every difference on the grid \((kd)^{-1}\mathbb Z\).
This proves equality through \(s\), with \(k>g\) already sufficient for the size bound.
Exact laws bypass both estimates and require no coefficient bound.

For the indicator the set where \(w\ge1/2\) has length \(Np/D\), by taking thresholds increasing to \(1/2\) in the strict tail formula.
Its symmetric difference with the first interval has length at most twice the list error, including ties.
This gives \(Lp\to\infty\) by the upper size bound of C1484, while the \(hj\) summands of C1222 each retain at least \(n\) inputs and give \(N\ge hnj=hD\).
Hence \(p=O(L^{-1/4})=o(\delta)\).
For the common tracial realization, unitaries preserve the laws and the strict upper space, rank-error kernel and opposite closed lower space have zero triple intersection by the norm estimate.
The trace bound for this intersection gives the two shifted tail comparisons with additive error \(\rho\).
Taking \(t=e^{-L/2}\) in the upper bound for the tail of \(Y\) leaves mass at least \(p-\rho\) through \(2e^{-L/3}\) under the specified errors.
Injectivity makes this positive singular mass, so the claimed logarithmic bound follows with the normalization \(\mathcal P_G(Y)/k\).

In (6) the distinct left cosets give an isometry intertwining right \(\Gamma\)-translations, and keeping all outputs preserves the squared norm summed over input trace vectors.
The product estimate gives \(\|YWP\|_2^2\le N e^{L/4} e^{-L}=N e^{-3L/4}\) in these coordinates.
The complementary spectral bound for \(Y\) then gives
\[
 Np-Ne^{-L/4}\le \mathrm t_\Gamma(PW^*QWP)
 \le\mathrm t_\Gamma(W^*QW)=N\tau_G(Q).
\]
The middle inequality uses positivity and cyclicity, and the last equality uses the identical diagonal entries of \(Q\) on all group vectors by right translation.
Injectivity and bounded coefficient cost would thus force logarithms tending to minus infinity along the hypothesized sequence.
With bounded total coefficient sum one can even pass to a fixed scalar template by enumerating the support and passing to a subsequence with the same integer coefficients.

I verified that [R1441](Yin_R_A1441_v1.md#finding), [R1440](Yin_R_A1440_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding) and [R1858](Yin_R_A1858_v1.md#finding) cover the corresponding fixed inputs used below.
I relied on these findings for the established constructions at their recorded scopes without reopening the full chains behind them.
The four comparisons concern differences of hypotheses only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1999_v1.md#decision-initial) | Fixed proposal and declared uses of its inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1999_v1.md#statement) | All quantifiers, exact and approximate laws, exceptional parameters, indicator, rank and norm errors, and conditional transfer. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1999_v1.md#argument) | Whole proof through (6), including the walk count, integrality, simultaneous divisor estimates, strict growth, moment stability and both projection comparisons. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Reflection graph, group order, edge action, cutoff, size, invertibility, finite specialization and list approximation. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Last edge substitution, two attachments, identity labels inside each copy and normalization on the cover. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Direct sum, retained inputs in each block, trace units and the lower size bound for the indicator. |
| [Finding](#finding) | [C1894](../../claims/Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Formula (5) for integral matrices over torsion-free groups with summed trace, including its primitive cycle argument. |
| [Finding](#finding) | [C1978](../../claims/Yin_C_A1978_v1.md#full-restrictions-and-windows) | Comparison only with restrictions using graph coordinates and signed label changes. |
| [Finding](#finding) | [C1621](../../claims/Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test) | Comparison only with full algebra changes of coordinates tested in every unitary representation. |
| [Finding](#finding) | [C1947](../../claims/Yin_C_A1947_v1.md#two-copies-of-each-output) | Comparison only with the prescribed pair of oppositely signed output copies. |
| [Finding](#finding) | [C1995](../../claims/Yin_C_A1995_v1.md#the-shifts) | Comparison only with shifts having infinite Fourier support outside the integral group ring. |
