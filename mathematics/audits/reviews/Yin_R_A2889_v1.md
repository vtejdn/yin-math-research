---
author: Yin
---
# Denominators in the Pfaffian test and the real norm comparison

## Finding

On 2027-01-01T09:32 UTC an isolated agent for Yin independently checked the entire statement and argument of C2899 v2.
The reviewer had no part in developing or revising the proof.
The review began with the fixed claim and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), followed by the mathematical inputs below and the cited source passages.
No prior review of the claim, development discussion or author defense was supplied.
The conclusions (1)–(5) are supported with the stated hypotheses.
The estimates leave both torsion-free lower-bound questions open.

### Completed paths and integral boundaries

For any finitely generated \(G\) and infinite-order \(g\), the action of \(J/\langle g\rangle\) on \(\langle g\rangle\backslash G\) is free on vertices, since \(ch=g^a h\) implies \(c=g^a\).
This gives unique exponent differences before antisymmetrization, including for pairs with coincident projections.
Changing lifts adds \(\alpha\wedge v\) to \(2\beta\), with \(v_i\) twice the lift changes, so the top coefficient after wedging with \(\alpha\) is unchanged.
It is integral by the Pfaffian expansion, vanishes on equal vertices and is a cocycle by double deletion.

I checked the change from the [finite path argument of C400 v1](../../claims/Yin_C_A0400_v1.md#the-path-argument-with-an-arbitrary-linear-trace) to \(c_0(G,\mathbb Q_p)\).
At length \(t\), a product with one increment outside a finite set has norm at most the tail supremum times \(\|E\|^{t-1}\), using the maximum coefficient norm.
There is at most one lift orbit per increment list, and a Pfaffian of \(\beta\) of size \(2m\) has norm at most \(2^m\) even at two.
Thus rotations, grouping by a retained tuple and successive deletions preserve the sums.
The retained lifts have trivial stabilizer and the first deletion uses cyclicity and \(h_0\mapsto gh_0\).
The even rotation contributes a minus sign and the last-column correction has alternating signs summing to one.
At \(m=1\) the empty minor uses the total \(\lambda\).
This gives \(2q_m=q_{m-1}\), and the odd deletion sum with \(2\beta\) gives precisely (1).

For integral \(E\), any specified \(D\) preserves the evaluation modulo \(p^s\), hence its valuation for \(s>\ell\).
In the full tuple sum, moving position \(i\) to the front shifts the remaining even list with sign \((-1)^i\).
All signed deletions therefore agree, giving the factor \(t\) before using the congruence.
The first deletion uses \(D^2\) at the closing step, and replacing it by \(D\) leaves a zero even-length chain by rotation in rational coinvariants.
The error has an integral factor \(p^s\).
Projection onto the simplices of \(K\) is equivariant and integral degree by degree, so the divisibility survives in the image lattice even with orientation-reversing stabilizers.
Evaluating \(p^d L\) gives \(d+\ell\ge s+v_p(t)\).

For fixed \(D\), the right-step graph with loops and duplicate edges removed is countable and connected, with a degree bound independent of \(n\).
The top paths span connected subgraphs and have finitely many orbits, as do all their faces.
The complex vanishing theorem applies to the complexification of every rational cycle and the integral cocycle.
Consequently the rational functional factors through the boundary image and extends over the rational face space in all sufficiently large even degrees.
At odd \(t=p^r\) a rotation orbit of size \(p^b\) contributing valuation at most \(\ell\) exists by the ultrametric inequality.
Integrality gives \(b\le\ell\) and detector valuation at most \(\ell-b\).
The vertices are distinct, and the shift by \(p^b\) preserves orientation and cycles the signed faces in blocks of \(p^{r-b}\).
This verifies the single-simplex assertion as well as the unbounded loss at fixed precision.

### The cyclic examples

The fixed-group construction uses an infinite-order \(g\) with the specified powering conjugacy.
Iteration gives \(h^{-1}gh=g^t\), so \(c=hgh^{-1}\) has \(c^t=g\) and order exactly \(t\) modulo \(\langle g\rangle\).
Freeness makes any translate intersecting the orbit act on it by a rotation.
The same holds in the cyclic model.
Since \(\partial\omega=0\), the boundary of \(z_m\) is the sum of the oriented matchings in \(\omega^{[m]}\).
Their stabilizers act freely on the chosen edges, so have order dividing both \(m\) and \(t\), and the even edge blocks permute with positive sign.
This proves the divisibility in (3) after the same lattice projection.
Coning in the full orbit simplex by its barycenter gives a consistent primitive on all translates by the contraction identity and cocycle property.
Restriction costs at most \(r\) at \(p\).

Contraction of \(z_m\) by \(\alpha\) gives the principal Pfaffian pairing, with the possible full even term zero by the sum-zero dimension.
In the block Pfaffian expansion the all-cross sign on a selected \(2m\)-set is \((-1)^m\), canceling the sign of \((-z)^m\).
Squaring and eliminating the identity block gives \(\det(I-zB\Omega)=\det(I-z\Omega B)\) by transposition.
The displayed reference exponent obeys the shift and lift laws, so the difference from \(B^0\) is integral skew circulant, zero at the antipode in even size.
The adjacent differences of the partial sums in \(B^0v\) give the cyclic second-order expression also at the two ends when \(\sum v_i=0\).
Thus \(X^i\) has trace \(t b_i-4^i\) by removing the constant mode of the circulant and using the zero quotient action of \(X\).
The nonconstant coefficients of \(L^i\) pair under inversion and \(L(1)^i=4^i\), hence \(b_i\) is even.
The logarithmic derivative therefore has the stated congruence modulo \(t\) even at two.
In (8), counting multiples in the factorials gives
\[
 v_p\!\left(m\binom{2m}{m}\right)\le r-1
\]
because \(2m<t\).
Induction thus compares valuations before canceling \(m\), proving the equality in (3) for every allowed exponent and the strictly positive lower bound (4).

For odd \(p\), doubling either indicated \(m\) gives no carries, and \(v_p((t-3)/2)\le1\) for large \(r\).
Deleting \(v_0\) leaves a unique perfect matching at full size.
At two, \(m=2^{r-1}-2^j+1\) is odd with \(r-j\) nonzero bits.
The missing \(2^{j+1}-3\) vertices allow steps up to \(2^{j+1}\) to connect each support.
With \(r\ge8j\), the degree bound gives \(D^2\log D/\sqrt{2m}=O(j2^{-2j})\), sufficient for the strict volume inequality for large \(j\).
In the fixed group the conjugacy reduces a power exponent by division by \(p^a\) at bounded word cost, and the gaps around an ordered tuple sum to \(t\).
These examples need no realization by a single idempotent.

### Group assumptions and real norms

For the original support group at \(j>\max(M,3)\), the [zero-trace argument of C2531 v1](../../claims/Yin_C_A2531_v1.md#what-an-infinite-string-would-imply) gives injectivity since the kernel dimensions double and are bounded by \(k\).
The [single-square law of C2529 v1](../../claims/Yin_C_A2529_v1.md#statement) applies by integrality and \(I-T^2\ge0\) from the next link.
Restriction to the support group preserves the regular laws by right cosets.
Thus [C2616 v1](../../claims/Yin_C_A2616_v1.md#statement) supplies the completed \(E\), its augmentation and summed trace, \(NE=0\), and injectivity of \(N\) on finite columns at each denominator prime.
No torsion-free hypothesis enters those facts or (5).

The class sums have total \(k\) and identity coordinate zero, so a nonidentity class survives.
Torsion-freeness makes its elements of infinite order.
The [powering conclusion of C2617 v1](../../claims/Yin_C_A2617_v1.md#congruences-for-the-class-trace) likewise gives a nonidentity element, which on a group with torsion need not have infinite order.
It uses integrality at odd primes and the stated resolution hypothesis at two.
That hypothesis alone supplies no coefficient integrality for applying (2) at two.

Augmentation forces \(Y\ne0\) at precision \(s\ge1\).
Thus \(NDY\) has a nonzero integer coefficient, divisible by \(p^{s+v_p(D)}\) since \(NY=N(Y-E)\).
Its real absolute value is bounded by \(\|N\|_{\ell^1}D M(Y)\).
For \(A=I-T\), the preceding link gives coefficientwise divisibility of \(A^*A\) by \(p\) even if the previous support is larger.
Each column is nonzero with zero augmentation and even squared norm.
At squared norm two, the difference \(x-y\) in one row would give a kernel column via \(1+x^{-1}y\) if \(x^{-1}y\) had order two.
Otherwise the Gram coefficient at \(x^{-1}y\) would be \(-1\).
Both cases are excluded, so \(\mathrm t a\ge k\).
Equality of the first two moments of \(a,b\) follows from the single-square law at zero trace and cyclicity.
If \(b\le I\), faithfulness forces \(b=I\) and then \(a=I\), contradicting \(\varepsilon a=0\).
Positivity and domination by the weighted coefficient norm give the power bound in (5).

### Source checks and limits

I checked the [September source unit](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) and the 24 September 2026 PDF at [Theorem 2.1, pp. 6–7](../../literature/pdf/Ope26g.pdf#page=6), [(3.5)–(3.6), p. 10](../../literature/pdf/Ope26g.pdf#page=10) and [Sections 7–8, pp. 22–28](../../literature/pdf/Ope26g.pdf#page=22).
The hypotheses and normalization match, including the last-column signs in (8.2).
I accept Theorem 2.1 as an input at its stated scope.
I checked the [October source unit](../literature/Ope26h/Yin_U001.md#real-curvature-estimate) and the 5 October 2026 PDF at [pp. 3–6](../../literature/pdf/Ope26h.pdf#page=3), [p. 22](../../literature/pdf/Ope26h.pdf#page=22), [p. 25](../../literature/pdf/Ope26h.pdf#page=25) and [p. 32](../../literature/pdf/Ope26h.pdf#page=32).
The Pfaffian convention, weighted norm, parameter restrictions and (7.1)–(7.2) agree.
Clearing \(n+1\) factors changes the exponential base to \(Q_R D M(Y)\).
Using \(S\ge1\) gives both stated necessary radius bounds, and \(n>10\beta_{b_*}\) implies \(n>10R^{100}\).
This comparison supplies no denominator control on individual simplex averages and makes no application of the exact complex idempotent theorem to the approximation.
I found no missing mathematical citation for these uses.
I checked the upstream claims at their invoked interfaces without re-auditing their full proofs, either preprint's full proof or the literature search.
This finding covers C2899 v2 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2899_v2.md#statement) | All hypotheses and conclusions (1)–(5), the prime-power and cyclic specializations, and the scope of the zero-trace string test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2899_v2.md#argument) | Whole argument, including group assumptions, completed sums, integral lattices, valuation and norm estimates, and the applicability of the cited inputs. |
