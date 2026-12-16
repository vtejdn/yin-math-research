---
author: Yin
---

# Independent review of polynomial estimates on geometric annuli and two-column compression

## Finding

At 2026-12-15T22:45 UTC a separate Codex agent with no role in proof development independently reviewed the entire [F0469 v1 candidate](../../claims/Yin_C_F0469_v1.md#decision-annuli-candidate) for Yin.
The reviewer formed the findings from the fixed claim, the relevant passages of F0449 and F0431 and the Task scope, without prior reviews, development dialogue or proposer defenses.
The ledger reference was checked only as a context locator after the mathematical findings.
The proof establishes (1)–(3), including the holomorphic deficit bound and the changes of coordinates, with no unresolved mathematical gap.
The result is conditional on the stated tests and anchor bounds and leaves their probabilistic verification and the F0012 convergence questions open.

### Quantitative transfer

There are \(m=\lfloor\log_4(n^\gamma/8)\rfloor\) integer choices of \(j\).
By averaging, at least \(m\delta/2\) corresponding annuli pass the test on at least a fraction \(\delta/2\) of their area.
For each such \(R\), the passing area is at least \(3\pi R^2\delta/2\).
This gives lower bounds of \(\delta/6\) for the fraction in each indicated disk of radius \(3R\) and \(3\delta/32\) in the concentric disk of radius \(4R\).
The first gives the claimed contraction by log submean wherever the positive part is nonzero.
The second bounds the outermost \(M(4R)\) by \(O_\delta(d)\) using the polynomial estimate in F0449.
Indeed after rescaling to the unit disk, each root of modulus at most two contributes at most \(\log 3+1/2\) to the mean log deficit by integrating the negative part over the unit disk about that root.
For roots farther away the ratio of maximum to minimum distance is at most three.
Summing these bounds is valid since the supremum of a product is at most the product of the suprema.
Successive passing radii differ by a factor of at least four and the smallest exceeds \(2r\).
Thus the total multiplier is at most \((1-\delta/6)^{m\delta/2}=O(n^{-c})\) with \(c=-\gamma\delta\log(1-\delta/6)/(2\log 4)>0\).
Constants and the zero polynomial satisfy (1) directly.

Every point passing the norm test passes the scalar test for every norm-one complex linear functional, so duality gives the same constants for arbitrary finite-dimensional complex norms.
For any fixed positive lower bound on the probability in (2), applying (1) at the lowered threshold contradicts the value at \(z_*\) since \(d n^{-c}=o(n/(\log n)^A)\) for fixed \(A\) and bounded \(d/n\).
The estimates are uniform in the coefficients, disk and height.
For the holomorphic assertion the scalar functional norming the value at \(z_*\) has a nonzero value there, so its log modulus is locally integrable and has disk mean at least \(B\) about \(z_*\).
The disks of radii \(3R\) and \(3r\) about that point lie inside \(D^+\) and contain the respective annulus and \(2D\).
Their area ratios are \(3\) and \(9/4\), so the nonnegative norm deficit has the asserted bound even for \(w=0\).

### Common subspace and division

The counting argument of F0431 only needs the two prescribed source sets.
For either source, the sites below the incoming threshold receive strictly fewer than \(n^{2-\chi}\) edges in total, so there are fewer than \(\eta n\) such sites.
Each remaining site has at least \(n^{2-2\chi}\) ordered anchor choices among at most \(n^2\) pairs.
Averaging while at least \(\eta n\) sites remain gives disjoint groups of size at least \(\eta n^{1-2\chi}\).
The two exceptional sets and the final remainder cost at most \(3\eta n\) sites inside \(V_0\).
Each group adds at most \(2n^\xi\) dimensions, giving the stated dimension bound even if some spans fill their groups.

Fix one coefficient choice per used edge.
Its scalar wedge has degree at most \(2C_1 n\), so (1) at height \(-t\) needs neither bounds on the coefficients nor a common passing set.
For a fixed unit vector orthogonal to both families of coefficient columns, the conjugated weights cancel all offsets and have sum of absolute values at most \(\sqrt n\).
The identity
\[
 (P_i\wedge P_k)u=(P_i\wedge u)P_k-(P_k\wedge u)P_i
\]
gives the asserted product bound.
For \(a=P_i\wedge P_k\), the bounds \(\sup_{D^+}|a|\le e^{2l}\) and \(|a(z_*)|\ge e^{-l}\) give mean deficit at most \(27l/4\) on \(2D\), hence at most \(27l\) on each radius-\(r\) disk centered in \(D\).
The isolated zeros of \(a\) do not affect integration.
Subtracting its log in the mean and applying submean to each nonzero component of \(u\) bounds that component on \(D\) by \(2\sqrt n\exp(-t+C n^{1-c}+26l)\).
The same estimate holds for identically zero components.
Duality within each fixed group and the sum of squares over two columns and at most \(n\) disjoint groups cost at most another factor \(\sqrt{2n}\), absorbed by the logarithmic term in (3).
Finally the common right multiplier scales every wedge by its determinant, with inverse determinant bounded by \(e^{2l'}\) on the tested sets and determinant bounded by \(e^{2l'}\) at the anchor under the respective assumptions.
These give exactly the stated changes to \(t\) and \(l\).

The cited project passages supply the degree estimate, counting and determinant arguments at the scopes below.
The remaining steps use elementary log submean, finite-dimensional duality and direct estimates.
The review found no missing substantive source attribution or reliance on a stronger conclusion from either project input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sampling and deficits](../../claims/Yin_C_F0469_v1.md#statement) | All hypotheses and uniform conclusions in (1), (2) and the holomorphic mean assertion. |
| [Finding](#finding) | [Area iteration](../../claims/Yin_C_F0469_v1.md#proof) | Entire scalar proof, degree input, norm extension, converse and deficit estimate. |
| [Finding](#finding) | [Two columns](../../claims/Yin_C_F0469_v1.md#columns) | Full pair and anchor conditions, exceptional sites, dimension, (3) and both coordinate changes. |
| [Finding](#finding) | [Division](../../claims/Yin_C_F0469_v1.md#proof-columns) | Full covering, cancellation, uniform transfer, submean division and projection argument. |
| [Finding](#finding) | [Polynomial deficit](../../claims/Yin_C_F0449_v1.md#transfer) | Disk mean estimate by factorization for the actual polynomial degree. |
| [Finding](#finding) | [Pair covering](../../claims/Yin_C_F0431_v1.md#proof) | Incoming counts and averaging for the two fixed source sets. |
| [Finding](#finding) | [Determinant identity](../../claims/Yin_C_F0431_v1.md#division) | Coefficient spans, bilinear determinant identity and group duality with the new bounds checked above. |
| [Finding](#finding) | [Annular proposal](../../ledger/Yin_L_F0080_v11.md#annuli) | Context locator only. No mathematical premise or assessment of the proposal. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the motivating problem only. Task completion lies outside this review. |
