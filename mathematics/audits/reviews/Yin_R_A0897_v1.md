---
author: Yin
---

# Similarity and resolvent tails for the free normal pair on the square

## Finding

At 2026-12-20T12:04 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0939_v1.md#statement) and [argument](../../claims/Yin_C_A0939_v1.md#argument) of C939 v1 as registered at 2026-12-20T12:01 UTC.
I was the isolated reviewing agent and took no part in developing the proof.
I read the claim, then checked its mathematical inputs at their uses and the relevant Task scopes.
I received no development discussion, author defense or prior verdict on this claim.

The argument establishes the equivalence, the Brown probability and both tail estimates for every bounded measurable profile, including the asserted moment range and arbitrarily slow loss.
I found no unresolved mathematical step.
This finding concerns the stated operator family and the finite-plane comparison only.
It makes no Task completion or group-ring rank determination.

### Kernel and similarity

Cyclicity places the two first-factor functions together in the inner product of simple tensors, and freeness gives exactly the product inner product.
In the scalar case of [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data), a word beginning in the second factor has first coordinate the vacuum for the first action.
Words in the complement, including the empty word, have the corresponding property for the second action.
In the term with \(P\), orthogonality of the \(e_i\) ranges gives the sum of squares weighted by \(\mu(E_i)\), and discarding \(P\) then gives the column bound.
In the adjoint of the other term the \(f_j\) ranges give the row bound in precisely the same order.
Dyadic averaging contracts each squared bound by Jensen's inequality followed by averaging in the other variable.
The averages converge in \(L^2\), so the common operator bound passes to the limit by the singular tail estimate.
Multiplication by bounded functions on the prescribed sides also passes to this limit.
Polar integration shows that radial null sets have null preimages in each section and bounds the squared row and column norms of the divided kernel by \(2\pi\int_0^{\sqrt2}|w(r)|^2\,dr/r\) when \(H\) is bounded.
The upper entry after conjugation is \(W+YB-AY=0\).

For necessity [C870](../../claims/Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) applies in the normalized matrix algebra.
Its bounded normal cuts intertwine by affiliated bijections with invariant compressions of the bounded input.
The range identification uses the inverse between supports in [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The graph argument in [C869](../../claims/Yin_C_A0869_v1.md#invariant-modules-and-graphs) gives equality of the normalized corner laws, hence the norm bound by spectral support and faithfulness.
The same range identification sends the first column summand to the full summand of an invariant projection \(p\).
Normality gives \(\|pN\|_2^2=\|Np\|_2^2=\|pNp\|_2^2\), forcing \(pN(I-p)=0\).
The pulled-back idempotent acts identically on its first-coordinate image, so commutation gives \(AY-YB=W\) with the stated sign.

On separated sets the displayed kernel in (3) is bounded and solves the cut equation.
For the difference \(D\), [C869 (3)](../../claims/Yin_C_A0869_v1.md#intertwiners-and-corners) applies to \(DB=AD\) without any integrability assumption on \(D\).
The [normal case](../../claims/Yin_C_A0869_v1.md#complementary-modules) gives \(D=1_E(A)D=D1_F(B)1_E(B)=0\).
By [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices), cutting a fixed \(Y\) once leaves a bounded part and an arbitrarily small rank error uniformly under these compressions.

### Separation and the diverging integral

For \(x\) in the middle half square the full annulus from \(2/n\) to \(1/4\) gives a lower bound with coefficient \(\pi/2\) after integration in \(x\).
The omitted part of \(H(n)-1\) costs at most \(\|w\|_\infty^2\log 8\) before the angular factor.
With the distance cutoff, every row and column costs at most \(2\pi(H(n)-1+\|w\|_\infty^2\log\sqrt2)\).
This justifies the strip error \(8\delta C_1 H(n)\) and a single sufficiently small \(\delta>0\).
The cutoff exceeds a cell diameter, so each surviving ordered pair has the required color probability \(1/4\).
For a coloring attaining at least the mean, the full kernel includes all the selected ordered pairs and has separation at least \(2\delta/n\).
Extending the radial range down to this separation adds at most a fixed logarithmic cost to each row and column.
Thus \(\tau(|V(k_n)|^2)\) is at least \(c_2 H(n)\) while the squared operator norm is at most \(4C_2 H(n)\).
At least \(c_2/(8C_2)\) of the trace exceeds the squared level \(c_2H(n)/2\), contradicting the uniform measure bound.

### Tail scales and comparison

Atomlessness makes both diagonal inverses affiliated units at every parameter, and triangular multiplication verifies the inverse formula.
For a compression \(Q R Q\) the two errors \((I-Q)R\) and \(QR(I-Q)\) cost at most \(2\pi/u^2\) together in normalized rank.
C766 also gives monotonicity of singular tails under two-sided projection by compressing the spectral truncation at the same height.
For the far region of (4), \(r=|x-y|>a\) and \(1/|z-y|^2\le 9/(4r^2)\).
The integration about \(x\) retains the exact value \(w(r)\).
The near region uses boundedness of \(\log(2s)/s^2\) for \(s=ua\ge1\).
Thus the bound is uniform in \(z\), and the upper choice \(u=t/(C_4\sqrt{H(t)})\) tends to infinity with \(H(u)\le H(t)\).

For bounded \(H\) the first diagonal alone gives \(\pi/(2t^2)\) on the middle square for large \(t\).
Otherwise the left shell has area \(3\pi/u^2\), and for large \(u\) every stated annulus about its points lies inside the square.
There \(r-2/u\ge4/u\) and \(r+2/u\le4r/3\).
Discarding the radial endpoints loses at most \(\|w\|_\infty^2\log 48\) from \(H(u)-1\).
The annular integral therefore gives \(\tau(|D|^2)\ge c_4 H(u)\) after integrating over the left shell.
The contribution at or below the proposed height is at most \(3\pi c_5^2 H(u)\) by the left support, leaving at least \(c_4 H(u)/2\) above it.
Dividing by the squared norm bound and then by two gives the asserted matrix tail with normalized trace.
At \(u=2t/(c_5\sqrt{H(t)})\), the logarithmic growth bound ensures \(u\to\infty\), and divergence ensures \(u\le t\) eventually.
The loss \(O(1+\log H(t))=o(H(t))\) puts the height above \(t\) for every sufficiently large \(t\).

The [measurability argument of C938](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) applies everywhere here.
The exterior Neumann bound localizes the large tails, and the middle square has fixed positive area.
Integration against \(pt^{p-1}\) is locally finite for \(0<p<2\) by the unit probability bound near zero and \(H(t)=O(1+\log t)\) at infinity.
Integrating from \(t\) to infinity gives order \(H(t)/t\) for the positive part by the stated logarithmic increment bound and the lower estimate on \([t,2t]\).
For \(w=1\) the tensor is the identity and the integral gives \(1+\log t\).

For any \(m(t)\to\infty\) the required bounds on entire half-lines hold successively, even for nonmonotone \(m\).
Each disjoint radial interval adds one in logarithmic length and costs at most one while partly traversed.
The resulting profiles have \(\|T\|\le\sqrt2+2\), so radius four works throughout.
The relaxed area probability bound \(O(m(t)/t^2)\) holds with identity weights, while \(t\) times the integrated positive part diverges.
This distinguishes the probability estimate from the liminf in [C938 (3)](../../claims/Yin_C_A0938_v1.md#two-charts), whose disk requires radius greater than \(\|T\|\).

### Source coverage

I found no missing source input at these uses.
I used [HS07, Proposition 2.24](../literature/HS07/Yin_U002.md#invariant-corners) at its [bounded specialization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) with the first projection invariant and both weights \(1/2\).
Each normal corner has the area law by spectral integration of the logarithm, so their mixture is the same probability.
For C869 and C870 I checked the [invariant compression and lattice formulas](../literature/CDSZ20/Yin_U002.md#cdsz20-u002) and [spectral support](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) at the single-operator and corner uses.
I accepted these external statements through the cited source inspections without a new audit of the original proofs.
I checked the cited project arguments at their required interfaces only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0939_v1.md#statement) | All bounded measurable profiles, the three equivalent conditions, Brown probability, both uniform ranges, integrated tails, moments and every prescribed divergent loss. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0939_v1.md#argument) | Whole argument including the free product estimate, affiliated similarities, separated cuts, color averaging, trace normalizations, all height changes, integrated consequences, sparse intervals and cited inputs at use. |
