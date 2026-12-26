---
author: Yin
---

# Directed returns through prescribed segments at small singular values

## Finding

At 2026-12-26T14:31 UTC I found the full statement and argument of [C1965 v1](../../claims/Yin_C_A1965_v1.md#decision-initial), dated 2026-12-26T14:28 UTC, correct.
I performed this initial independent review as an isolated agent for Yin with no role in developing the proof.
I formed my findings from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the relevant inputs without development discussion, author defenses or prior verdicts on C1965.
I then checked the selected dependency decisions and their review coverage.
These are necessary conditions for large positive singular mass.
The existence of a sufficiently cheap cut on the remaining scales is open here, so neither torsion-free lower-bound question is settled by this test.

### Capacity and turns

For each term the two sequences of site values have norms at most one, even after translating the second, so the sum of absolute flows is at most \(K\).
On each side the sum of absolute divergences is at most \(t\) by the spectral bounds and Cauchy–Schwarz.
Absolute convergence permits cancellation of the total divergence, so every set has net inflow at most \(t\).
This includes either choice concerning zero and gives zero divergence for the kernel test.
In the remaining graph a shortest path from \(w\) to \(u\) would be simple and would close with \(e\).
In its absence through distance \(R\), every ball of radius \(0,\ldots,R-1\) has original inflow at least \(|f_e|\).
Its remaining outflow is at least \(|f_e|-t-b\).
An edge leaving such a ball has tail distance exactly the radius, so summing counts each remaining edge at most once.
This proves (1), including parallel edges.
Left multiplication along the closed path restores the initial group coordinate, and the vertex signs cancel in pairs, leaving one minus sign per reverse traversal.

For \(1+g+h\), polar decomposition identifies the positive traces and \(\mathrm t(XPX^*)\le t^2p\).
The sum of any two projected neighbors has norm between \((1-t)\sqrt p\) and \((1+t)\sqrt p\).
The absolute normalized inner product is thus at most \(0.605\) for the stated range of \(t\).
Removing the projection onto either unwanted neighbor leaves squared amplitude at least \(p/2\) after normalization, on both sides independently.
The capacity is at least \(p/2\), whereas for \(R=\lceil16/p\rceil\) the right side of (1) is at most \(t+3p/16<p/2\) when \(p>4t\).
The two zeros force the remaining turns, and changing one vector's sign reverses orientation.
For a free pair a simple cycle would give a nonempty reduced relation, since adjacent labels differ and omission of an identity step makes the neighboring nonidentity letters have the same exponent sign.
Letting \(R\) grow gives \(p\le2t\) without the assumption \(p>4t\).

For the positive projections of C1917, right translation carries the bounds at the identity to each lift.
The area of a marking pair exceeds \(c e^{-v/4}\) by the length and distance bounds, and wedging the row or column error with a vector of norm at most one loses at most \(e^{-v}\) for either other pair.
Thus each marked endpoint offers two distinct alternative neighbors, and dividing the area by the eliminated length, at most one, leaves amplitude at least \((c/2)e^{-v/4}\).
At unmarked endpoints \(e^{-v/16}\) suffices.
The resulting capacity dominates \(e^{-v}\) by an arbitrarily large factor for large \(v\), giving the asserted \(O(e^{v/2})\) length by (1).
This choice is per edge.

### Interpolation and simultaneous cycles

On each side one can restrict to the coset of the finitely generated subgroup of relative positions.
Right translations there commute with the compressed positive contraction.
Fourier transformation gives a multiplier \(h\) between zero and one with mean the site mass, since the image of the constant determines the images of all characters.
In [C1790 (4)](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies), an integer direction separating the frequencies and a shift by the farther endpoint leave a derivative divided by \(D\) with largest coefficient at least \(1/2\).
For \(j\ge3\) the derivative exception at \(y=u^{(j-2)/(j-1)}\) costs at most \(C_{j-1}(2y)^{1/(j-2)}\), also for \(2y\ge1\).
The \(O(D)\) monotone pieces of the two components contribute \(O(u/y)\) by the strip width \(2u\) and slope threshold \(Dy/\sqrt2\).
The two-term derivative has constant modulus \(D\).
For the resulting recurrence,
\[
 j-(j-1)2^{1/(j-2)}\longrightarrow 1-\log 2>0,
\]
so an absolute linear majorant absorbs the additive constant and finitely many starting cases.
I checked the coverage of this step in [R1752](Yin_R_A1752_v1.md#sublevel-estimate-and-fourier-approximation).
Its [comparison with Nazarov's Theorem 1.4](Yin_R_A1752_v1.md#source-checks) supplies context only.
The local derivative proof suffices for (6).

For a unit coefficient vector the maximal modulus is at least \(m^{-1/2}\).
With \(C\ge2C_0\), the complement of the small-value set retains \(h\)-mass at least \(p_*/2\).
Multiplying by the squared threshold yields exactly \(mB^2\) as a lower Gram bound, also valid directly at \(m=1\).
The evaluation map times its adjoint is this real Gram matrix, so its least-norm right inverse sends the data of norm at most \(\sqrt m B\) to a vector of norm at most one.

Alternating the distinct labels translates each side by powers of a nonidentity element, giving a line and a cyclic coset on each side by conjugation.
Each directed segment of one or more edges starts with a freely chosen sign and propagates it uniquely along its edges.
The intervening sites allow shared zeros without conflicting prescriptions.
At each internal site the two contributions of magnitude \(B^2\) cancel, so the only possible further edge has capacity at most \(Bt\).
Deleting these edges once for all segments costs at most \(2mBt\).
For \(R=\lceil4K/B^2\rceil\) the bound in (1) would then be less than \(3B^2/4\) by (3).
Thus a cycle survives through a chosen edge of each segment, and likewise through every nonzero prescribed edge in the test without deletions.
The internal degree forces continuation along the entire segment and the exterior zeros force the third edges at its ends, also for a single edge.
All cycles in the segment test use the same pair of vectors.

### Exceptional sets and uniformity

The positive spectral spaces have equal summed trace by polar decomposition, and integration in \(v\) counts the negative logarithm off zero by Tonelli's theorem.
For the projection \(E_j\) onto one input type, \(\mathrm t(PE_jP)=p_x\).
If \(p_x\le e^{-\rho v}\), discarding the spectrum of \(PE_jP\) above \(e^{-\rho v/2}\) in \(P\) loses at most \(e^{-\rho v/2}\) in trace.
On the remainder, forgetting type \(j\) is bounded below by \(1/2\) at the indicated depths and hence preserves dimension with closed image.
The image is orthogonal to \(\ker Y\) by extension by zero.
Its norm ratio for \(Y\) is at most \(2(e^{-v}+K e^{-\rho v/4})\).
Projection to the indicated positive low space of \(Y\) is injective there, since every nonzero vector strictly above the cutoff has strictly larger norm ratio.
This handles atoms and empty deletions.
After a bounded initial interval, changing variable to \(\rho v/4-\log(2(1+K))\) costs at most \(4\mathcal L(Y)/\rho\) for the spectral term.
The adjoint gives the row costs in the same measure.
The finite union over types is measurable and works for all sites, with \((2m-1)\rho<\epsilon/2\) ensuring (3) and the required length.

For a scalar the discarded tail costs at most \(\int_1^\infty v^{-2}\,dv=1\).
Eventually \(1\le m\le v\) in (5), and \(2m\log(Cmv^2)\le(6/100+o(1))\epsilon v\).
The remaining logarithmic factor is \(o(\epsilon v)\) for fixed \(\epsilon\), so \(B^2\ge e^{-\epsilon v/2}\) suffices even with the \(2mB\) term.
The growing site count retains the torsion-free hypothesis and the segment conclusion retains the degree bound.

I checked [R1882](Yin_R_A1882_v1.md#finding) for the sparse transfer and the two minima in C1917.
Minimizing the sum of the sizes makes every single deletion have finite loss in the individual problem.
In the uniform problem the smaller size pairs have a common bound because there are only finitely many of them and each has finite supremum.
Squaring positive singular values in the Gram matrix doubles the loss, and the positive log part is bounded at fixed size and coefficient sum.
The comparisons in the bindings below impose no further premise.

### Honeycomb test and limit of the argument

The three hexagons around one site leave three arcs of four edges, with three turns of one sign per arc and the opposite turn at each join.
Reflection gives both signs and the adjacent turn pairs exhaust the four possibilities.
On the low set the two subtractions give the stated bounds for \(zw-1\) and \(z^2+z+1\).
Multiplication by \(z-1\) gives the bound for \(z^3-1\).
For equal colors the exponent difference \((a,b)\) gives \((zw)^b(z^3)^{(a-b)/3}\).
Telescoping and Plancherel bound each forbidden value near the root by \(O(Rt\sqrt p)\) using its prescribed zero.
In the surviving two-by-two color table one matching repeats a step and the other uses the two remaining steps.
The circuit displacement is nonzero in \(\mathbb Z^2\), so each component is a line.
Deleting only the forbidden edges along the relevant \(O(R)\) sites blocks all short returns at cost \(O(R^2tp)\).
With \(R=\lfloor c t^{-1/2}\rfloor\) and \(c\) small, the term proportional to \(p\) is absorbed, giving the asserted small-\(t\) bound.
In general (1) excludes a cut of cost at most half the root capacity when the other two terms are each strictly below a quarter.
The example supplies no general construction of these cuts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1965_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T14:28 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1965_v1.md#statement) | All hypotheses and conclusions, including kernels, both turns, simultaneous segments, the two exceptional costs and the growing scalar count. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1965_v1.md#argument) | Whole proof including (1)–(6), the honeycomb test and the conditional cut criterion. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Circle reduction and derivative decomposition in (4), with the linear dependence on term count checked in C1965. |
| [Finding](#finding) | [C1917](../../claims/Yin_C_A1917_v1.md#decision-reviewed-cycle-constraints) | Positive spectral spaces, lengths and pair areas at marked vertices, exceptional cost and transfer to the two sparse minima. |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#the-minimum) | Comparison only with the minimum by occurrence count for a union of failures. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#consequences) | Identifies the torsion-free quotient tests with no nontrivial images in the target class where propagation remains unproved. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#statement) | Identifies the growing sizes of the prescribed-depth examples, outside the fixed-size conclusion sought in A0006. |
