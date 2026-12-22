---
author: Yin
---
# Independent review of logarithmic spectral tails at growing wreath depth

## Finding

At 2026-12-22T04:31 UTC I found that the [argument of C1223 v1](../../claims/Yin_C_A1223_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1223_v1.md#statement) through (8) at Git blob `d36db97febbbe28d483dde4c4f80ccb45473e4d8`.
I reviewed the mathematics for Yin in a separate Codex context with no role in its development or repair.
I received the fixed input, scope and applicable requirements without development discussions or author defenses.
I formed my findings from the statement, proof and necessary mathematical inputs before reading the assessment decisions and earlier review findings.
This review makes no Task completion assessment.

### Realization and first moment

The shift of generators respects the inclusions at site zero, and applying an injection on each lamp and preserving height gives an injection at the next stage.
In the direct limit the two maps on the copies are inverse by the transition relation.
Conjugating by positive and negative powers of \(s\) therefore reaches every copy from the original generators.
The finite stages are torsion-free solvable, and directed unions and the extension by the integers preserve torsion-freeness and elementary amenability.
The coordinate sums distinguish the suffix products.
In each suffix the conjugating powers telescope after right multiplication by \(s^n\), giving length at most \(n+i\le2n\) in (1).
Right cosets preserve the subgroup trace and right multiplication conjugates the squared modulus by a unitary.

I checked the [scalar reduction](../../claims/Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights) on \(Y_{j+1}Y_{j+1}^*\).
The diagonal conjugation removes the polar factors even for nonnormal lamps, and the product trace gives independence.
The diagonal at site \(i\) is \(1+x_i\) and its right edge is \(-\sqrt{x_i}\), apart from the finite boundary.
Each pair of opposite crossings contributes one power at the left endpoint.
For one pair the cyclic location of the right move and the \(i\) intervening stays determine the path rooted at zero, including when the left move comes first in the rooted order.
The \(k\) choices for a single constant stay supply the missing \(i=k-1\) term of the convolution.
Lower degrees use only lower moments, so summation divides the leading coefficient by \(k\) and gives the Catalan recursion with \(C_0=C_1=1\).
The stated density has moment \(4^{k+1}B(k+1/2,3/2)/(2\pi)=C_k\).
The even polynomial bounds \(\Pr(X_j\le\epsilon)\) without any common support bound on \(X_j\).
Taking the limits in the stated order excludes concentration at zero, and centering and the Jensen bound give \(m_j\sim\ell_j\).

### Uniform bounds and renewal

The [stationary inequalities](../../claims/Yin_C_A1220_v1.md#estimates-without-a-tail-assumption) apply at every depth by integrability, centering and nondegeneracy.
The smoothing cost in (9) uses \(1+m_{j+1}=O(\log(j+3))\).
In (10) the small positions cost at most \(K\), while scaling the integral at the other positions costs \(G_a S_j(a)\).
With \(u=2\log t\), the additional \(t^{a-2}\) fits the stated error.
At \(D=N^4\) the accumulated additive error divided by \(K\) is \(O(N\log N/D)\) uniformly up to both ends of \(0<a<1\).
The multiplicative error tends to one.
For (12) the stepwise errors grow at most polynomially before division by \(G_a^{j+1}\), with \(\min_J G_a>1\).

Summing (9) telescopes up to \(O(N\log(N+3)/t)\).
In the average over the last half of the depths the \(t^{-1/2}\) term integrates against \(dt/t\) to at most \(2/\sqrt{t_0}\).
The \(N^{-1/2}\) term costs at most \(c\), which allows the choice of a depth with the required mass before propagation to \(N\).
For (14) the [fixed depth seven](../../claims/Yin_C_A1220_v1.md#integral-examples-of-each-depth) alone supplies \(s^6 e^{-s}\) up to a constant.
For \(s\ge c\sqrt N\) this dominates the cumulative cost \(O(N\log(N+3)e^{-s})\).

The geometric bound on \(\Pr(T_n\le x)\) ensures local finiteness and an almost sure unique crossing of each fixed level.
On \(y\le q\) centering gives conditional gain \(R_j(q-y)\) for the positive part.
The crossing identity thus gives gain at least \(r(0)\) after integration, and the upper clipping loss is at most \(k_{j,t}\mu([0,b])\) in expectation.
The event defining \(p_\epsilon\) forces crossing by the second selected step, with every step so far at most \(b\).
Consequently \(\mu([0,b])r(b)/r(0)\le1-p_\epsilon\), with positive left side, giving (15) in the required direction.

### Comparison at all slopes

The initial \(m=0\) comparison follows from (13) and (14) on adjoining ranges.
At any failure of (17), (13) forces \(s\ge c\sqrt j\) and (14) at depth \(j+1\) gives \(r(t)\ge c'j^3/t\) since the proposed ratio is bounded.
Thus the relative smoothing cost is \(O(\log(j+3)/j^3)\).
At slopes tending to zero, \(a^2\) is bounded below by a positive multiple of \(1/j\), so the amplitude increase and this cost are both \(o(a^2)\).
On each fixed \([\epsilon,1]\) the conditional step density is uniformly \((1+o(1))a/z\) by integrating the slopes over bounded distances.
The two-step coefficient increases to \(\int_0^1-\log(1-x)\,dx/x=A\), so it exceeds \(A_0\) for a suitable fixed cutoff.

For positive limiting slope \(u\), (19) gives \(\limsup\Pr(Q\le\xi)\le C\xi^u\).
Restricting to \(Q,z\ge\xi\) gives uniform power comparison on \(Qz\in[\xi^2,1]\).
The factor \(Q^{b-u}\ge1\) gives \(\liminf k/r(t)\ge G_b\) for \(0<b\le u,\ b<1\) as \(\xi\downarrow0\).
This excludes \(u=1\) and forces contact with \(\Lambda\) elsewhere.

At contact the second derivative in depth contributes \(-v^2/(2Dm)\) to the log ratio, with the additional \(-\beta/m\) from the amplitude.
The spatial expansion (22) is uniform up to \(2C_0\log m\) since \(s/m\to v>0\) and \(H''(u)=D>0\).
Both tail exponents \(a,1-a\) stay away from zero, so the discarded probability is \(o(1/m)\), including any atom at \(Q=0\).
For each fixed admissible \(h\) the relative error in the restricted integral at \(b=a-h\) tends uniformly to zero.
Multiplication by the independent beta moment yields the upper bound
\[
  \frac{\Gamma(1+u)\Gamma(1-u-h)}
       {\Gamma(1+u-h)\Gamma(1-u)}
\]
for \(\limsup\mathbb E[e^{h(X+Y)}\mathbf1_E]\).
Its logarithm has first and second derivatives \(v\) and \(D-2g''(1+u)\) at zero.
Adding the two signs before letting \(h\) tend to zero therefore bounds the restricted second moment by \(v^2+D-2g''(1+u)+o(1)\).
This order of limits requires no integrability of \(X\) outside the restriction.
At \(b=a\) the powers cancel, leaving the normalized beta density and the curvature loss in (22).
The bound on the second moment makes the coefficient of \(1/m\) in the loss at most \(v^2/(2D)+1/2-g''(1+u)/D+o(1)\), strictly below that in (21) by (16).
The strict choice is possible by positivity of the log variance and compactness of the contact set.

### Rates, moments and sampling

The continuation of \(H''\) is positive with finite limit \(c_0/(1-d)\), and strict curvature reduction after \(d\) prevents further contacts.
The two choices preserve positive curvature, giving respectively the empty contact set and the indicated closed interval.
The fixed offset \(j_0\) in (18) leaves the small-slope limits unchanged and costs only \(O(1)\) in the exponent on the window of (23).
In (11) at \(a=s/(2AN)\), \(4a\log N=o(s^2/N)\) in both positive small-slope regimes.
At fixed \(v>0\) the interior maximizer persists below \(d\) for small \(\delta\), and strict increase of \(I\) makes the forward endpoint negligible in the difference quotient for (5).

The truncation inequalities give the second limit of (2), including \(x=0\) by the unit bound on the omitted part.
The positive difference of the profile at \(x,y\) divided by the logarithmic interval length gives (8).
Since \(t_N^{p-1}\) grows faster than any polynomial in \(N\) when \(p>1\), the support and length estimates in (1) give the asserted obstruction.
Each logarithmic determinant remains zero and the coefficient norms grow.

In (24) the integral below one supplies the unit term of (3) after normalization, and testing at \((b+1)/\sqrt N\) gives an integrable majorant proportional to \(e^{-x}\) above one.
At fixed \(a\), integrating (23) over width \(2\sqrt N\) yields \(\kappa=1/2-\beta\), while the two perturbed powers bound the upper integral by \(O(\sqrt N\,G_a^N)\).
For (7) the depths with \(|N-s/v|\le\sqrt s\) satisfy (23) for a fixed \(C_1\) and number at least \(\sqrt s\).
The two geometric sums decay away from \(s/v\) with log ratio \(-v/\sqrt s+O(1/s)\).
Taking \(M=C_2 s^{\beta/a}\) makes \(R(tM)/R(t)\) at most a constant times \(C_2^{-a}\) for large \(s\), yielding the stated loss \(\beta/a\) in the tail bound.
Even at \(\theta=-1\) the critical series dominates a multiple of \(\sum N^{\kappa-1}\).
Every lower positive order is covered by a moment of order \(1+b\) with \(0<b<a\), since \(G_b/G_a<1\).
These conclusions apply to the stated mixture of laws.

### Input and source scope

I checked the invoked arguments and compared their scope with [R1172](Yin_R_A1172_v1.md#finding), [R1167](Yin_R_A1167_v1.md#finding), [R1157](Yin_R_A1157_v1.md#finding) and [F0270 v2](Yin_R_F0270_v2.md#finding).
Restoring the initial selectors and omitting the appended decisions reproduced the reviewed blobs of C1220, C1216 and C1206.
The [transposed minors](../../claims/Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse) retain the interval gaps and the [clipping recursion](../../claims/Yin_C_A1216_v1.md#reflection-at-the-two-endpoints) gives the upper gains used in C1220.
The [Haar calculation](../../claims/Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) gives the finite second moment and the sine coefficients yield \(\sum n^{-2}=\pi^2/6\).
The [slit integral](../../claims/Yin_C_F0261_v2.md#a-positive-scale-average-of-the-signed-resolvent-test) at \(p=1-a\) gives \(G_a\) after multiplication by \(a\).
I found the source coverage adequate for these uses.
The [regular variation notes](../literature/Kev19/readme.md#yin) concern attribution for locally proved estimates in C1220.
No random hopping comparison or external asymptotic formula enters this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1223_v1.md#statement) | All hypotheses and conclusions through (8), including the common group, fixed depths, first moment, profile, rates, critical growth, modified geometric weights and polynomial obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1223_v1.md#argument) | Whole argument from the group construction and moment recursion through uniform estimates, renewal, all limiting slopes, curvature errors, integration and geometric summation. |
| [Finding](#finding) | [C1220](../../claims/Yin_C_A1220_v1.md#statement) | Independent scalar weights, centering, (4)–(5) and the fixed-depth law (7), including the use of depth seven. |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Haar logarithm at depth zero, its second moment and the reciprocal square sum. |
| [Finding](#finding) | [F0261 v2](../../claims/Yin_C_F0261_v2.md#decision-reviewed) | Slit annulus integral at \(p=1-a\) for the beta normalization over \(0<a<1\). |
