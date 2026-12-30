---
author: Yin
---
# The regular resolvent, the exceptional cyclic orbit and the two-scale estimates

## Finding

At 2026-12-30T23:26 UTC I checked the entire statement and argument of C2628 v2 as an isolated agent independent of proof development and revision.
The inputs were the mathematical text of v2, the original assertion and relevant bounds of v1, the specified direct mathematical inputs and the A0006 v2 contract.
I saw the example and its attribution in v2 itself and consulted no earlier review, development discussion or defense.

**C2628 v2 is valid at the stated scope.**
**C2628 v1 is false.**
The example in v2 violates both the old cyclic lower bound and the old lower bound for mixed input Gram matrices at distinct shifts.
The output lower bound survives.

### Real shifts and the three families

The identity padding and the unitary in C2601 give \(D\) the squared singular law of \(X\) with trace divided by \(K\).
In the conjugation by \(W\) all terms off the matrix diagonal have nonzero \(v\)-exponent, and the squared moduli of the mixing coefficients are \(1/K\).
This gives the same scalar law at every receiving coordinate.
Injectivity excludes mass at zero, so \(s(u)\) increases strictly from zero to one and \(9Kus/(2+s)\) increases strictly from zero to infinity.
With \(r^2=2\lambda\), C2601 (15) gives \(9u\lambda\) for the root cost.
The argument of the logarithm in (1) is exactly \(u(s)\).
The quantile calculation of C2601 (12) applies even at infinite loss, since \(\log(v/(1-v))\) for uniform \(v\in(0,1)\) is absolutely integrable of mean zero and the positive part of \(\log D\) is bounded.

In the forest a cancellation of adjacent free letters would retrace an edge.
The child lists are therefore disjoint, and their incidence operator at a receiving vector \(e\) satisfies \(TT^*=3I-ee^*\).
Substituting the proposed child values gives \(ea+Tz=3Pe\,a/(2+s)\).
The squared norm of the child list is at most \([3(1-s)-(1-s)^2]|a|^2/(2+s)^2=\lambda |a|^2\).
The first generation costs at most \(3\lambda\) and each later generation contracts the squared norm by \(2\lambda<1\).
The residual coefficient at a nonroot input is \(K(-3u+6u\lambda)+\beta=0\), while at the root it is \(9Ku\lambda+\beta=\beta/s\).
This proves the regular resolvent formula, including the zeros between components.
Positivity of \(Q\) gives the bound \(\lambda\), and off the diagonal \(Q_{f,e}=-P_{f,e}\) gives the second bound.

For (3) the diagonal correction is \(3-(1-s)=2+s\).
On the constant family direction the numerator is \(3I-mQ\), with \(m\) the number of families, and on its orthogonal complement it is \(3I\).
For \(m\le2\) this gives both claimed bounds.
For \(m=3\) the constant direction gives \(3P\), hence (4) after multiplication by \(s/(\beta(2+s))\).
The trace of the scalar logarithm contributes \(-K\log(3K)\), and truncation at \(u>0\) gives the claimed extended limit.
For the scalar identity the normalized compression is \(3s/(2+s)\).

### Orbit bounds and refutation of v1

The central nonidentity syllable of \(x^{-1}hx\) forces the passage at \(Hx\) whenever the two inputs are connected.
Right multiplication by this displacement fixes that output, so the two paths to it are translates by uniqueness.
Varying \(h\ne1\) preserves the two halves and keeps the central edges distinct.
The two products outside the central passage contribute \(|a|^2\), and the passage contributes \(P_{(i,hx),(i,x)}/(2+s)\).
Including the diagonal gives \((1-cs)I+cP_{ii}\) with \(0\le c\le1/2\), sufficient for both bounds.
Disconnected pairs contribute zero, and on \(H\) the reduced word condition excludes every off-diagonal path even across types.

The subgroup of cyclic translations preserving the component gives mutually orthogonal translated blocks.
A nonidentity element fixing a vertex must fix an output and belongs to the conjugate case.
Otherwise the least displacement is even and positive.
A reversal at a join of two successive translates would shorten the displacement by two, so their iterates give a line, excluding finite order.
For \(n>0\) the distance to the \(n\)-th translate is \(2a+2bn\), hence the off-diagonal absolute row sum is at most \(2^{1-a}/(2^b-1)\).
This is at most \(2/3\) for \(a\ge2\) or \(b\ge2\).
For \(a=0,b=1\) multiplicativity along the line gives the geometric symbol with minimum at least \((1-|c_1|)/(1+|c_1|)\ge1/3\) and maximum at most three.
For \(a=b=1\) a changed receiving coordinate bounds the row sum by \(1/9+1/2<2/3\).
Otherwise deleting the backtrack at each join leaves the two surviving edges at the same coordinate, giving \(c_n=(-\lambda)^{n+1}\) for \(n>0\).
The symbol is increasing in \(\cos t\) and ranges from \(1-2\lambda^2/(1-\lambda)=d_s\) to \(1+2\lambda^2/(1+\lambda)\le4/3\).
The alternating finite sums attain the lower endpoint in the limit on every such block.

In the explicit example \(p^{-1}(rq^{-1})^n p\) is reduced and the successive pairs read from the right preserve their receiving coordinates.
The distinct powers thus give exactly these coefficients, independently of \(A\).
For the alternating unit vectors in v2 the error above the minimum is
\[
  2\lambda^2\sum_{n\ge1}\min(1,n/N)\lambda^{n-1}
       \le \frac{2\lambda^2}{N(1-\lambda)^2}\le\frac{2}{N}.
\]
At \(A=1,\ K=1,\ u=1/36\) the parameters are \(s=1/37,\ \lambda=12/25,\ \beta=1/300\).
Already \(N=128\) gives a quotient at most \(37/325+1/64<1/7\), strictly below \(1/3\) in v1 (5).
For \(\gamma=2\beta\) both shifts are below \(\beta(1/4)=1/3\).
Since \(1/\sqrt2\le f_\gamma/f_\beta\le1\), the mixed input quotient divided by its own diagonal is at most \(\sqrt2(21/19)^2<7/4\) times the preceding quotient, including both approximation errors and canceling both positive integer factors.
The same finite vector therefore violates the factor \(1/4\) in v1.
Taking \(N\) large and \(s\) small also excludes every uniform positive input lower factor on this orbit.

### Finite columns and logarithms

The expansion at infinity gives the equal moments and the scalar compression on \(H\), hence the continuous functional calculus statements by uniform approximation.
For the output weight \(I-R_\beta\) the lower estimate only needs \(1-3s\ge(1-s)/3\) and the upper estimate follows from \(1\le3(1-s)\).
The substitution \(\tan t\) gives the positive average for \(f_\beta f_\gamma\) with all interpolating shifts in range, also after multiplication by the spectral variable.
Rational approximation with relative error is available because each inverse square root has positive minimum on the compact interval.
The integral matrix \(M\) has finite support, so clearing denominators gives finite integral columns.
The pointwise bounds on \(q_\beta q_\gamma\) place each operator and its diagonal within factors \((19/20)^2,(21/20)^2\) of their counterparts formed with \(f_\beta f_\gamma\) and the same integer factors.
Thus \(3(21/19)^2<4\) suffices in both directions wherever the original lower estimate holds.
Positive sums preserve these bounds, whereas the all-ones matrix vanishes on the zero-sum subspace and adding the identity changes that form despite entrywise comparability.

For (6), \(B_\beta^2\) is boundedly invertible at each fixed shift.
The logarithmic compression inequality of C2558 for \(\iota_j\) and equality of the diagonal laws give \(\tau\log(z^*z)\ge\mathrm t\log(B_\beta^2)/K\).
The norm bound follows from \(\sqrt x\,q_\beta(x)\le1+\epsilon_\beta\).
After canceling \(2\log d_\beta\), the remaining error tends to zero because \(d_\beta\to\infty\) and \(\epsilon_\beta\to0\).
Injectivity of \(Z\) gives \(\mathrm t\log(M+\beta)\downarrow2\mathcal P_\Gamma(Z)\), including the infinite negative limit.
Replacing the squared operator norm by trace energy only decreases the subtracted term.

C1114 supplies an injective scalar on a group with involutions and a tail bounded below by \(a t^{-1+\eta}\), whose integral diverges.
C2601 (1) transfers that loss to the scalar lift.
The same formula changes the logarithm by a bounded amount at fixed size, and the coefficient sum is at most \(3K(\|A\|_{\ell^1}+K-k)\).
The injective reduction of C2541 therefore applies to the two questions over the torsion-free class, which is preserved by both group extensions.
This is a conditional transfer across the class and need not keep the original group.
C2548 serves as a comparison concerning nearly parallel translates.
C2549 (2) applies to rectangular integral columns over torsion-free groups, but \(z^*z\ge d_\beta^2(1-\epsilon_\beta)^2 I/(\|M\|+\beta)\) rules out a bounded trace norm along (6).

### Complex shifts and scope

For positive \(z\), \(9Kum=2+s\) converts (3) to (7).
For \(\Im z>0\), \(m\) has negative imaginary part, so \(u\) is in the upper half-plane and the continuation through neighborhoods of the positive axis is valid entrywise.
Taking negative imaginary parts of \(9Km=2/u+\tau_D((D+u)^{-1})\) gives
\[
  9Kb=h\bigl(2+\tau_D|u(D+u)^{-1}|^2\bigr).
\]
The normalized trace inequality and \(h=9K(2b+y|m|^2)/|2+s|^2\) give \(|s|^2\le4\Re s\), hence \(|2+s|\le6\) and \(h\ge Kb/2\).
For at most two families the smallest eigenvalue of \(3I_l-J_l\) is at least one.
Since \(-\Im(D+u)^{-1}=(\Im u)|D+u|^{-2}\ge0\), the other summand contributes a nonnegative operator, yielding the bound \(bI/18\).
The Poisson kernels have unit mass and uniformly vanishing tails outside any fixed radius.
Uniform continuity therefore gives norm convergence for continuous compactly supported tests, and regularity of the finite scalar measures on each vector gives the Borel comparison.
This includes squared moduli of signed finite sums at positive shifts.

The cited project inputs match their uses, and I found no missing substantive source in v2.
I checked their indicated interfaces, taking the underlying project results as inputs without a new audit of their transitive proofs or external sources.
This review covers the whole v2 argument and the refutation of the v1 conjunction, without assessing the rest of the v1 proof.
It settles neither a general upper bound for Borel weights nor the torsion-free questions of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2628 v2 statement](../../claims/Yin_C_A2628_v2.md#statement) | All hypotheses and conclusions, including the cyclic exception and arbitrary nonnegative bounded Borel weights. |
| [Finding](#finding) | [C2628 v2 argument](../../claims/Yin_C_A2628_v2.md#argument) | Whole proof, (1) through (8) including (5a), consequences and direct interfaces. |
| [Finding](#finding) | [C2628 v1 statement](../../claims/Yin_C_A2628_v1.md#statement) | Original conjunction refuted by the two cyclic input bounds. |
| [Finding](#finding) | [C2628 v1 orbit assertion](../../claims/Yin_C_A2628_v1.md#cyclic-orbits-and-conjugates-of-the-original-group) | The universal lower factor in (5) for distinct powers at small shifts. |
| [Finding](#finding) | [C2628 v1 mixed assertion](../../claims/Yin_C_A2628_v1.md#finite-integral-columns-at-different-scales) | The two-scale cyclic input estimate and its factor relative to the mixed diagonal. |
| [Finding](#finding) | [C2628 v2 orbit calculation](../../claims/Yin_C_A2628_v2.md#cyclic-orbits-and-conjugates-of-the-original-group) | Conjugates, all cyclic cases and the exact exceptional endpoint (5a). |
| [Finding](#finding) | [C2628 v2 counterexample](../../claims/Yin_C_A2628_v2.md#the-exceptional-cyclic-orbit) | Reduced powers and alternating vectors disproving v1 (5). |
| [Finding](#finding) | [C2628 v2 mixed counterexample](../../claims/Yin_C_A2628_v2.md#finite-integral-columns-at-different-scales) | Distinct shifts, relative errors and the strict violation of the v1 mixed input bound. |
| [Finding](#finding) | [C2601 v1 construction](../../claims/Yin_C_A2601_v1.md#statement) | Padding, integrality, coefficient bound and preservation of torsion-freeness. |
| [Finding](#finding) | [C2601 v1 forest](../../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) | Logarithm transfer, equal laws and incidence maps (1) through (3). |
| [Finding](#finding) | [C2601 v1 scalar cost](../../claims/Yin_C_A2601_v1.md#fixing-one-scalar-input) | Parameter substitution in (15). |
| [Finding](#finding) | [C2601 v1 integral](../../claims/Yin_C_A2601_v1.md#integrating-the-root-cost) | Quantile identity and normalization in (12). |
| [Finding](#finding) | [C2558 v1 compression](../../claims/Yin_C_A2558_v1.md#logarithmic-compression) | Logarithm of an isometric compression of a positive invertible operator. |
| [Finding](#finding) | [C1114 v1 scalar](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional injective integral scalar and the nonintegrable tail (1). |
| [Finding](#finding) | [C1114 v1 scalar construction](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element) | Involutions in the unconditional example. |
| [Finding](#finding) | [C2541 v1 reduction](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Both injective reductions over the torsion-free class. |
| [Finding](#finding) | [C2548 v1 translate test](../../claims/Yin_C_A2548_v1.md#a-condition-at-the-original-zero-endpoint) | Comparison only with the near-parallelism condition. |
| [Finding](#finding) | [C2549 v1 trace norm](../../claims/Yin_C_A2549_v1.md#statement) | Scope and boundedness hypothesis of (2) for integral columns. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Original normalization and class-wide quantifiers for the conditional consequences only. |
