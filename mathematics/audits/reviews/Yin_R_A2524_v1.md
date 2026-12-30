---
author: Yin
---

# Independent review of the integer estimate for a separated band of a signed kernel

## Finding

At 2026-12-30T12:45 UTC an isolated agent acting for Yin found the full [statement](../../claims/Yin_C_A2545_v1.md#statement) proved by the [argument](../../claims/Yin_C_A2545_v1.md#argument) in the 30 December 2026 revision of C2545 v1.
The reviewer had no part in developing the proof and received no prior review findings, development discussion or author defense.
The review used the fixed claim for the mathematics and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) only to compare scopes.
The conclusion covers the integer realized by the disjoint signed sets, both errors in (2) and the uniformity of the threshold in (1).

### Trace and signed energy

Symmetry gives the column bound, so the absolute kernel is contractive on \(\ell^2\) by weighted Cauchy–Schwarz.
In (3) the two orientations contribute one exit weight or four times the weight of an inconsistent internal pair, and a negative loop contributes twice its weight.
Restriction can increase the cost only by the new exits.
For opposite signs and \(B=|b|\ge D=|c|\), the integral of the squared threshold difference is \(B^2+3D^2\le 2(B+D)^2\).
For equal signs it is \(B^2-D^2\) in the same ordering.
Including the deficits as pairs with zero, the weighted sum of \((|b|+|c|)^2\) is at most \(2\|f\|_2^2\) with the factors of (3).
This proves (4) by Cauchy–Schwarz and nonnegative summation, also for infinite support.

Free transitivity gives exactly one translate covering each site of each represented type when the type occurs once.
A repeated type would give coincident sites in two indexed translates.
Thus the maximum exists in \(\{0,\ldots,N\}\), and each set of size \(k\) contributes \(1/k\) on each of its \(k\) types to the diagonal of \(Q\).
The off-diagonal row bound follows since the indicated weight changes the normalization to \(1/|C|\), and the reverse weight is reciprocal.
Together with the diagonal this gives the claimed \(2Ks^2\) bound, first on finite linear combinations and then by closure.
On the low band \(I-H\ge 1-1/R\), so \((P+M)Q\) is injective on the range of \(Q\) for large \(R\).
Its polar decomposition in the equivariant algebra gives \(d\le\mathrm t P+\mathrm t M\).
Likewise \(QP\) has initial projection \(P-F\) and final projection bounded by \(Q\), giving \(\mathrm t F\ge\mathrm t P-d\).
These comparisons use the sum of the regular traces with \(\mathrm t I=N\) and require no commutation of \(P\) with \(Q\).

### Uniform bounds and repeated cutting

If \(\mathrm t P>d+\theta\), then \(|F_{xx_0}|^2\le F_{xx}F_{x_0x_0}\le b^4\) and \(\|F\delta_{x_0}\|_2^2=b^2>\theta/N\).
Reality and orthogonality give the stated signed cancellations for \(w\).
Put \(A=R^{1/200}\).
The Taylor remainder on the upper band is bounded in norm by \(\exp(A/2-J\log(R)/4)\), uniformly even for the smallest allowed \(\theta\).
The cosine expansion bounds the derivative by \(O(J^3/m)=O(R^{-147/200})\) times the continuous maximum, including endpoints by continuity.
The value at a maximizer differs from the value at the nearest integer by at most half that derivative bound, so the integer estimates control the continuous maximum.
The values at zero and one are exact for \(J\ge2\), proving (5).

The endpoint counts cannot all more than double since \(2^{J_0}>4N/\theta\) for large \(R\).
At least half the lower count survives at the upper endpoint, giving the required squared norm after truncation.
Oddness handles negative edges in the monotone contraction inequality, and (4) gives cost per site \(O(R^{-47/200})=o(\delta)\).
All selected sites have the sign of \(w\) and magnitude of \(w\) at least \(1-s\).

For (6), \(\delta n\le s j\) follows from \(j\ge s^4 n\).
In (7), \(t^2(1-t)\le R^{-1}\) on both closed outer bands, including the endpoints.
On the middle band the estimate \(\|Mv\|_2^2\le l^2\mathrm t M\le 4l/R\) uses the column norms and the preserved size bound.
The squared threshold interval has length \(1/3\), and \(\|Hv\|_2\le\sqrt l\), so the claimed cost follows from (4).
A changed coordinate contributes at most four after rounding and at least \(1/9\) before rounding to the respective squared distances from \(v\).
There are at most \(72s j\) changes, which keeps \(n'\ge l/2>0\) and \(n-n'\ge(n-l)/2\).
Sign reversals change the numerator of the average by at most two per site.
The average loss is therefore \(O(s j/l)\), with \(j/l\le2(n-l)/n\le4\log(n/n')\).
The total loss is \(O(s\log(4N/\theta))=O(R^{-1/200})\) by telescoping, so (8) holds uniformly at termination.

### Translates and the final cut

The first element of \(T_x\cup T_y\) is uniform, giving exactly the stated probability of different colors.
For each fixed type, averaging the outgoing weights over its possible preimages \(xg^{-1}\) and summing over \(x\) cancels the multiplicity.
Thus the expected weight is bounded by \(2\delta n\).
Unless one color exceeds \((1-\alpha)n\), a balanced union exists since \(2\alpha\le1-\alpha\).
The exceptional probability is at most \(2\delta/(s\alpha)=2s^{15}\), giving mean distance \(O(s^4)\).
Markov's inequality at \(s^2\) and \(|T_x\cup T|\le|T|+|T_x\triangle T|\) give (9).

Some type has a fraction \(1-O(s^2)\) of sites satisfying (9), and its multiplicity differs from \(|T|\) by at most \(Cs^2|T|\).
For two such sites \(x,xg\) of this type, right multiplication gives \(T_{xg}=T_x g\) without commutativity.
These distinct shifts from a fixed \(x\) give the lower bound on \(|E|\).
For each \(g\in E^2\), applying the symmetric difference estimate twice gives \(|Tg\cap T|\ge(1-2Cs^2)|T|\).
Summing the intersection sizes over \(G\) counts exactly \(|T|^2\) ordered pairs.
Thus \(|E^2|<3|E|/2\) for large \(R\).
By symmetry every \(h\in E^2\) is \(a^{-1}b\) with \(a,b\in E\), so \(|E\cap hE|=|aE\cap bE|>|E|/2\).
Any two such translates meet inside \(E\), giving closure under quotients.
Torsion-freeness then forces \(|E|=1\), hence \(|T|=1\) by integrality, and (9) makes every good site's type unique in \(S\).

For the old translates the sum of the sizes of all classes of size at most half their translate is bounded by \(20\delta n/s\), since a consistent edge crossing classes costs at least its weight and is counted at most twice.
A translate covering half of \(S\) or more must therefore have a nonzero majority, and signed cancellation on it would bound the total average by \(1/2+O(\delta/s)\).
This contradicts (8).
In the proposed union each translate has more than half its sites in \(S\), so the total exit weight is at most \(2Ks^2 l\).
The smaller side of the resulting cut has size at least \(l/2\) for large \(R\) since \(l\le(1/2+\alpha)n\).
This excludes such a union once \(4Ks<1\).
The initial removal bound \(C_0s^2n\) thus has an absolute coefficient independent of \(K\).

In (10) the initial rows cost at most their number, all inconsistent edges together cost at most \(\delta n\), and each subsequent cut charges only its deleted side.
At the first crossing of \(10(C_0+1)sn\), the first two terms total at most \(s j/10\), and \(n-j\ge j/2\) for large \(R\) by the overshoot bound.
Both sides have size at least \(\alpha n\), so this crossing contradicts the stopping condition of (8).
The remaining set therefore has size at least \(n/2\) and cost at most \((2C_0+1)s^2 n+2\delta n\) by restriction.
This suffices for \(K=20(C_0+1)\), fixed before taking \(R\) sufficiently large.
The retained types are unused and distinct, and the final consistent expansion supplies condition 3, contradicting maximality even if the original list was empty.

### Consequence and source scope

For fixed \(N\) and \(\mathrm t M=0\), taking \(\theta=2N\exp(-R^{1/200})\) gives \(0\le\mathrm t P-d\le\theta\) for sufficiently large \(R\).
The argument gives no logarithmic integrability at zero or completion of A0006.
The proof uses elementary estimates and the spectral calculus and polar decomposition for bounded equivariant operators.
I found no unresolved mathematical dependency.
The symmetric-set \(3/2\) subgroup criterion is a known small-doubling result proved directly here.
The claim gives no precise source for that criterion, so its attribution remains to be checked separately.
I did not audit the background literature search or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2545_v1.md#statement) | All hypotheses and quantifiers in (1)–(2), both errors, the signed orbit count and the consequence for fixed N and zero middle trace. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2545_v1.md#argument) | Whole proof through (3)–(10), including trace comparisons, all uniform estimates, the translate argument, choice of constants and final contradiction. |
