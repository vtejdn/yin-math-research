---
author: Yin
---

# Independent review of the single-site comparison for lamp reductions

## Finding

Reviewed at 2026-12-13T22:50 UTC for Yin.
I reviewed the [initial decision of C508 v1](../../claims/Yin_C_A0508_v1.md#decision-initial) and its full statement, argument and selected inputs in a separate agent context.
The unfiltered candidate had Git blob hash `73a804adbb2564b20060eed09fbe007910d1b290`.
I took no part in proof development and received the fixed candidate and the review scope without the proposer's dialogue, defenses or prior findings on C508.
I formed my findings from the candidate, the A0006 contract, C468 and the Den09 source unit before consulting the earlier review of C468.

**Verdict.** The proof establishes both parts of the statement, including the sharp nullity bound, the two regularized estimates and the stated limits.
The comparison allows dependence in the original field and infinite stabilizers.
It gives no lower bound for the unregularized quotient logarithms at the scales lost below the cutoff and leaves the general questions in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) open.

### The derivative and the conditional law

With the character convention \(b\mapsto\omega^b\) on the lamp factor of \(rb\), multiplication by \(ag\) puts the phase \(\omega^{r^{-1}a}\) in output row \(r\).
The identity vector gives the expected identity entry and the sum over scalar rows gives total mass \(k\).
The exponent at \(o\) is \(a(ro)\), so a pair \((i,x)\) of positive width contributes exactly one orbit \(rH\) with \(ro=x\).
Left shifts preserve the collection of right-\(H\) orbits.
In the trace of a product, the sum over each pair of orbits converges absolutely by the row and column norm bounds.
Translation by the inverse of the summation index in \(H\) interchanges the two factors after taking expectations, also for the law conditioned on any invariant event of positive probability.
This gives trace \(h\) on \(E\) with no factor from the size of \(H\).

For polynomial tests, varying the Bernoulli parameter with all original labels fixed differentiates finitely many mark probabilities.
Translating the site \(ro\) to \(o\) moves the original diagonal entry to \(r\), giving the sum in C468 (4).
In its interpolation by \(C_0+tR^*R\), the spectra lie in \([0,M^2]\) for \(M=\sum_{a,g}\|A_{a,g}\|\).
The trace error for the derivative is bounded by \(hM^2\) times the uniform scalar derivative error for each choice of row field before the factor \(1/2\).
Thus (5) of C468 applies for fixed \(\epsilon>0\), with fresh value minus old value.

Here \(\eta\) contains the original coordinates outside \(o\) and the auxiliary randomness outside \(o\).
Conditioning on the additional independent fields leaves the old conditional law unchanged.
For each binary sequence ending in a tail of ones, the nested half-open arcs have empty intersection, so conditional continuity from above excludes its mass.
Countability permits imposing this and the \(H\)-invariance of all dyadic probabilities simultaneously almost surely.
Hence a measurable discretization of the probability vector gives invariant level sets up to null sets.
On each such set the approximant is constant, and the two terms in (6) use the same conditional trace.
Only the old-label integral is approximated.
The circle integrands have a common modulus of continuity by polynomial approximation on \([1,1+M^2/\epsilon]\).
The truncated logarithms after subtracting \(\log^+|a|\) are bounded uniformly in \(a\) and have Lipschitz constant at most \(1/\delta\).
Both errors therefore vanish, also after rotation averaging when the original kernel has the prescribed symmetry.

### The two potential estimates

Row monomials act unitarily on the circle, and each shifted polynomial coefficient has norm at most \(M\) by Fourier integration.
For \(S=I_E+YY^*\) the mixed derivative of \(2v\) is the trace of \(WW^*\) with \(W=S^{-1/2}Y'(I+Y^*Y)^{-1/2}\).
Scaling each row by \(\max(1,|z|)^{-d_{ix}}\) bounds the scaled polynomial uniformly for fixed \(\epsilon\).
The resulting upper bound for \(S\) by a constant times the diagonal weights \(\max(1,|z|)^{2d_{ix}}\) gives growth coefficient \(D\) for \(v\).
The disk mean formula then bounds the mass of each fixed inner disk by \(D\) on sending the outer radius to infinity.
For (7), the differentiated trace can be taken on \(E\) in the order \(dY\,Y^*S^{-1}\).
The norm bound \(1/2\) for \(Y^*S^{-1}\) and \(\|Y'\|\le M\sum_{j=1}^d j2^{j-1}/\sqrt\epsilon\) on the radius-two disk suffice.
If \(h=0\), the matrix field is constant and all differences vanish.

The disk Green kernel has singular term \(+\log|z-a|\) for the positive measure \(\Delta v/(2\pi)\).
On subtracting two probability averages, the constant term cancels, the reflected term is \(O(1/R)\) and the harmonic term is \(O_\epsilon((1+\log R)/R)\).
Local absolute integrability follows uniformly for \(|z|\le2\) from the smooth density on compact disks.
At infinity one can subtract \(\log|a|\) inside each average, leaving \(O(1/|a|)\) against a finite measure.
No separate logarithmic moment at infinity is required.
The orbit product upper bound \(2\max(1,|a|^q)\) gives the lower bound \(-D\log(2)/q\) on (6), with \(q=1\) available for every law.
The circle mean at radius \(\delta\) gives the truncated kernel exactly, at cost at most \(C\delta/\sqrt\epsilon\) in the average of \(v\).
This bounds (6) above by \(D U_\delta+C\delta/\sqrt\epsilon\).
Integration goes from \(\nu\) to \(\mu\), reversing these bounds for (1).

### Nullities, roots and the limiting scales

The supremum of the masses of closed balls of radius \(r\) decreases to the largest atom by compactness of the possible centers of balls meeting the circle for \(r\le1\).
Splitting the truncated integral at distance \(r\) and testing any atom give the two directions of (8).
For \(\delta=\sqrt\epsilon\) its normalized deficit is bounded by \(1+\log(2)/|\log\delta|\) near zero.
The spectral ratio \(\log(u^2+\epsilon)/\log\epsilon\) is uniformly bounded there and tends to the indicator of zero.
The negative denominator reverses (1) and the constant error vanishes, proving (2).
Finite expected \(U_0\) excludes atoms almost surely.
The equal kernel terms then cancel, and the bounded comparison passes first through \(\delta\downarrow0\) and then through \(\epsilon\downarrow0\), giving simultaneous finiteness or simultaneous divergence.

For (9) inside the unit disk, the range \(r\le1-1/q\) gives \(1-e^{-1}\ge q\delta/4\).
In the remaining range with \(q\ge2\), the radial difference dominates \(q(1-r)/e\) and the angular term \(2r^{q/2}|\sin(q\theta/2)|\) dominates \((q/4)2\sqrt r|\sin(\theta/2)|\).
This proves the product bound after removing the nearest factor, including its limit at a root.
For \(q=1\) the truncated factor alone suffices.
Inversion at \(1<r\le2\) replaces \(\delta\) by \(\delta/r\) after extracting \(r^q\), losing at most a factor two.
For \(r>2\) the normalized untruncated product is at least \(1-r^{-q}>1/2\).
Thus \(\delta=\sqrt\epsilon/q\) gives the asserted lower bound on the difference of the \(F_\epsilon\)'s.
Each atom has mass at most \(1/q\), so omitting the kernels adds a number in \([0,D|\log\epsilon|/(2q)]\) to that difference.
This verifies both signs and constants in (3).

The dual of \(L/J\) is invariant under single-coordinate rotation by any \(q\)-th root because \(J\le qL\).
Haar translation invariance with the outside coordinates fixed yields the required conditional symmetry.
For \(J=qL\) and \(d\mid q\), exactly \(d\) of the \(q\) possible labels kill \(1-x_o^d\), whereas their Haar mass on the circle is zero.
The width is \(d\), giving equality.
The errors in (3) tend to zero at the stated sublinear logarithmic scale and stay bounded at the linear scale, which suffices for the equivalence of divergence.
For each fixed \(0<\epsilon\le1\), the upper bound \(P(\nu_q)\le P_\epsilon(\nu_q)\) gives the last limsup after passing to the limit in \(q\) and then decreasing \(\epsilon\).

### Source coverage

I found no missing substantive source input.
I used the [Den09 source inspection](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) for the abelian Fourier transform and normalized Haar trace on the dual of the countable discrete group \(L/J\).
The right-translation convention there introduces character inversion, which preserves Haar probability.
The left action used above follows directly from the product in \(G\).
I reused [R409](Yin_R_A0409_v1.md#lamp-comparison) for its checks of the resolvent integral for the operator logarithm in the local HP03 calculation and of the smooth disk formulas in Saf10 v1, printed pp. 173 and 179–181.
I checked their normalizations and applications here without re-auditing the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0508_v1.md#decision-initial) | Fixed open candidate and its selected statement, argument and two dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0508_v1.md#statement) | Both parts, all invariant fields, regularization scales, nullities, quotient laws and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0508_v1.md#argument) | Entire proof including conditional resampling, (6)–(9), the two comparison directions, omission of zero and all limiting assertions. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Fourier coordinates, trace on finite unions of stabilizer orbits, (4)–(5), polynomial extension, subharmonicity, growth and disk estimates. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Discrete abelian Fourier representation, inversion convention and normalized Haar trace for the lamp quotient. |
| [Finding](#finding) | [R409](Yin_R_A0409_v1.md#lamp-comparison) | Earlier source checks for the resolvent and disk formulas used in C468. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Sum trace, omission of zero and limits of the comparison. |
