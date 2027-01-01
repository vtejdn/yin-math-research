---
author: Yin
---

# Independent review of the signed resolvent products in C2895 v1

## Finding

On 2027-01-01T08:31 UTC an isolated agent who had no part in developing the proof reviewed the complete statement and argument of C2895 v1 for Yin.
The reviewer received the fixed mathematical text, the A0006 v2 contract and the four upstream Claims listed below, without development discussions, assessments or prior review findings.
The proof supports (1)–(4), including the stated uniformity in the scales, the restriction to three shifts in (2), and the specified generality of the minor identities.
The upstream results were taken as inputs and checked for applicability.

### Normalization and reduction

Projection to the shift and then restriction to the lamps give torsion-freeness.
At \(a=0\) the operator in C1849 is exactly \(T\), so injectivity identifies the omitted-zero logarithm with the stated trace of the logarithm.
For \(H=TT^*\) the row \([T\ \ 1]\) satisfies \(I\le I+H\le10I\).
In C2170 v2 the profile at \(\log(t-1)\) is the trace of \((I+H)(I+tH)^{-1}=t^{-1}I+(1-t^{-1})Q_t\), giving the constant in (1).
The lamp convention and energy in C2548 (6) agree with \(f_0=1-x_0\) and this order of \(T,T^*\).

Reality and selfadjointness give \(M_{ij}(g)=[u_i Q u_j^*]_g\).
Writing \(S=\sum_i u_i\), the row and column sums thus come from \(u_i Q S^*\) and \(S Q u_j^*\).
The completion changes the last row and column by linear combinations of these sums, and its entries have \(\ell^2\) norms bounded by \(C\|Q\|_2\).
The cyclic minors coincide after completion since the third row and column are each the negative sum of the preceding two.
Pairing one correction at a time costs \(O(\|SQ\|_2\|Q\|_2)\) for the minors and the same bound times the form norms for equal-scale products.
Here \(S=-UT^*\) gives \(\|SQ_t\|_{\rm op}\le1/(2\sqrt t)\), so this proves both equal-scale error assertions, including the upper bound when \(P=0\).
Before completion the nine entries have total squared norm at most \(9p_t\), giving the claimed general upper bound by monotonicity and Cauchy–Schwarz.

### Coupling and replacement

Minimizing at the adjacent coordinate on either half-line gives (6), and substituting the minimizing first coordinate at \(v_0=F_t\) gives the numerator \(1-\xi_1\) and denominator in (7).
The one-sided infima are increasing in the parameter and use disjoint lamps.
For the joint law at two parameters, shifting the half-line supplies the same fresh multiplier to both updates, independent of their past.
For both negative powers in (8), the conditional gain above \(K\) follows from \(\mathbb E Z^{-\alpha}>1\) and monotone convergence.
Stationarity bounds that part of the moment by a constant times the part below \(K\).
The two bounded events and the integrable factor \(z_0^{-1/4}\) then give both directions of (8).

In (10) the loss before truncation is \(-\log(1-d/(1+ZX))\ge d/(1+ZY)\).
The lower bound for the update at \(s\) adds at most \((1+ZY)/s\).
For (11), the fourth and second moments give \(\mathbb E|S_N|\gtrsim\sqrt N\) for the future centered sum \(S_N\).
Stopping at the first exit costs at most \(O(\sqrt N/B)\) in its expected negative part by the conditional second moment and Cauchy–Schwarz.
The logarithmic sum on the retained paths bounds that negative part up to \(\log(2K')\).
Enlarging each indicator to its prefix leaves the next multiplier independent, bounding the conditional expectation of the corresponding logarithm by \(C Y_{i+j}^{-\alpha}\).

For (12) the earliest contributing site controls the entire remaining path to the common endpoint.
Each product after its first step is bounded by \(e^{2B\sqrt N}\le s^{1/4}\), so all truncation errors together cost \(O(N(K'+N)s^{-3/4})\).
Telescoping from \(D_i\le\log(2K)\) to \(D_n\ge0\) bounds the sum of weights.
Stationarity and (11) now give (13) since the fresh event \(Z\le4\) has fixed positive probability.
Updating \(X\) at \(t\) can only decrease the next relative discrepancy.
For this common update both displayed multipliers of \(d\) tend uniformly to one on the chosen compact multiplier interval when \(K<Y\le\sqrt t\) and \(K,t\) are large.
The strict gain in the weighted discrepancy there allows the same stationarity argument as in (8).
The remaining tail \(t^{-1/8}\) is \(O(b_t(Y)/\log s)\) since \(b_t(Y)\gtrsim p_t\) and \(s\le t\).
This verifies (9) without a restriction on the scale ratio.

In (7) the changes of \(A,L\) cost at most \(d_A+d_L\) relative to the later denominator with \(1/t\) held fixed.
The change of \(1/t\) costs at most \((1+4L)/s\), using the lower bound \(A\) for that denominator.
The bound by one on the entries permits the truncation in (15).
Its right side is independent of the extracted endpoint angles, and (14) is integrable in those angles.
Thus partial Fourier pairing preserves the product estimate from (8) and (9), including when only the exponent at \(x_{-1}\) is fixed.
The earlier completion error has the fiber operator bound \(O(s_\nu^{-1/2})\) and pairs with an \(O(p_t)\) integral.
The later error costs \(O(t^{-1/2})=O(p_t/\log s)\) by (1).
This proves (16) with the sum of form norms.

### Detection and signed total

The test norms are \(O(p_t)\) by the squared entry bound, so passage to a limiting unit quadratic form in the finite-dimensional space is valid.
At shift zero the tests for \(k\ge1\) multiply \(P(r,1,r^2,r)\) by consecutive powers of \(r^2\) and \(D^2\).
Cancelling its sign changes by a polynomial in \(r^2\) gives an integral of absolute value at least \(c_P p_t\) unless the restriction vanishes identically.
Indeed, on the two bounded half-line events the fresh lamp varies \(r\) strictly on \(1\le z_{-1}\le2\), even at \(1/t=0\), giving the uniform bound by compactness.
Equating coefficients leaves only \(a^2-bc\) on \(a=d\), which \(k=0\) detects through \(D^2(1-r^2)\).

At shift one \(x_0U=Ux_{-1}\) gives the four exponent pairs in the argument.
The relation \(f_1=-f_0\) gives \((a,b,-a,-b)\) for \(j=0\), with \(a,b\) exchanged between the two tests.
The positive factors \(a_0\pm a_1\) are uniformly bounded below on the bounded half-line events, forcing \(\alpha=\gamma,\ \beta=\delta\).
Inversion transposes the completed matrix and exchanges \(b,c\), forcing equality of all four coefficients.
For \(j=1\), pairing with the complex conjugate in the free angle leaves \((1+\Re\xi_0)f_1^2(1-(r')^2)\), strictly bounded below on the indicated event of probability \(\gtrsim p_t\).
This excludes a nonzero limiting form and proves the finite-test lower bound.
Each signed test is bounded by the absolute sum on the three shifts, so (16) gives (2).
For fixed forms with \(P\ne0\) the error eventually costs at most half the main term, and a bounded ratio \(\log t/\log s\) gives \(p_s=O(p_t)\) in the upper bound.
For (3) the signed second row contributes two cancelling signs, and the first row can be prescribed arbitrarily with zero sum while the second vanishes.
Only the lower estimate is used here, allowing arbitrary \(t\ge s\).

For (4), pairing the four real coefficient arrays gives the difference of traces in the argument.
Cyclicity and reality identify the two mixed terms and the two square terms respectively in the squared norm expansion, yielding the factor \(1/2\) for general \(Q\).
In the wreath model a diagonal change of phases along the line leaves the squared moduli dependent only on the \(z_j\).
The absolute sum in (17) is dominated by \((Q_t^2)_{00}\), so reflection of each noncentral angle eliminates all its terms under integration.
The central term is bounded below on the two bounded half-line events with \(|\Im\xi_0|\ge1/2\), proving the order \(p_t\) there.

### Sources and limits

The cited fixed inputs support their uses.
C2867 supplies the single-product comparison and the example of two zero-sum triples with constant sum of squares.
The new coupling estimate is proved locally.
No unverified external recurrence theorem is needed.
This review did not repeat the reported literature search or audit the dependencies of the upstream proofs.
The different-scale estimate supplies no positive lower bound when the total quadratic restriction vanishes.
It concerns one torsion-free wreath example and leaves the individual and uniform determinant questions of A0006 v2 open at the scope of this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2895 v1 statement](../../claims/Yin_C_A2895_v1.md#statement) | All hypotheses, estimates, identities and limitations. |
| [Finding](#finding) | [C2895 v1 argument](../../claims/Yin_C_A2895_v1.md#argument) | Complete proof and direct input applications. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, logarithm and scope comparison only. |
| [Finding](#finding) | [C1849 v1 statement](../../claims/Yin_C_A1849_v1.md#statement) | Zero-drift operator and logarithm. |
| [Finding](#finding) | [C1849 v1 argument](../../claims/Yin_C_A1849_v1.md#argument) | Applicability of the zero-drift specialization. |
| [Finding](#finding) | [C2170 v2 statement](../../claims/Yin_C_A2170_v2.md#statement) | Wreath profile (4). |
| [Finding](#finding) | [C2170 v2 argument](../../claims/Yin_C_A2170_v2.md#exact-fourier-and-wreath-continued-fraction-profiles) | Profile parameter and spectral normalization. |
| [Finding](#finding) | [C2548 v1 statement](../../claims/Yin_C_A2548_v1.md#statement) | Wreath setting. |
| [Finding](#finding) | [C2548 v1 argument](../../claims/Yin_C_A2548_v1.md#uniform-separation-for-all-words) | Lamp indexing, trace and energy (6). |
| [Finding](#finding) | [C2867 v1 statement](../../claims/Yin_C_A2867_v1.md#statement) | Single-product scope. |
| [Finding](#finding) | [C2867 v1 argument](../../claims/Yin_C_A2867_v1.md#argument) | Real triples and cancellation example. |
