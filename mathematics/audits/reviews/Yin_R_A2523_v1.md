---
author: Yin
---
# Upper singular bands and translates in a scalar transfer

## Finding

At 2026-12-30T12:34 UTC an isolated Codex reviewer outside proof development independently checked the full [statement](../../claims/Yin_C_A2544_v1.md#statement) and [argument](../../claims/Yin_C_A2544_v1.md#argument) of C2544 v1.
The initial inputs were the fixed mathematics, the indicated dependency passages and source records, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules.
The reviewer received no development discussion, author defense or earlier verdict on this proof.

**Mathematical finding.**
The argument establishes (1)–(14) and the stated consequences under their respective hypotheses.
In particular (14) needs no integer rank assumption.
The estimates constrain proposed transfers and leave both torsion-free questions of the contract open.

### Growth and restriction

The tree change sends each edge to the label of its based loop and conjugates the adjacency projection by the corresponding diagonal unitary.
The trace of its positive band is the input singular mass once, also for rectangular matrices since \(1-h>0\).
The energy identity counts every signed occurrence, including those canceled on evaluation.
A generator loop has length below \(2v\) and multiplicity at most two on each edge.
The resulting displacement through radius \(R\) is at most \(2R\sqrt{vhq}\le\sqrt{q/(8M)}\le\lambda/2\).
Thus the root coefficient gives (1) by Parseval, including \(R=0\).
For \(R\ge1\) the tree error is at most \(\lambda/4\), so summing the squared coefficient bounds over all targets gives \(16/(2M\lambda^2)\le16/q\).
This verifies the path and growth arguments directly, including the adaptations of [C1889](../../claims/Yin_C_A1889_v1.md#the-critical-scalar-matrix) and [C1895](../../claims/Yin_C_A1895_v1.md#finite-sets-of-coefficients).

For a negative unscaled logarithm, [C1895 (6)](../../claims/Yin_C_A1895_v1.md#small-positive-mass-on-subgroups-of-polynomial-growth) excludes polynomial growth even with torsion.
The one-scale bound at \(d=2a-1\) therefore gives (2) when the unrounded radius is at least two, with \(q\le M\) sufficient otherwise.
Conversely bounded \(M\) bounds \(v\), and one lower bound \(q\ge c h^A\) in the image gives volume \(O(R^{2A})\) uniformly as \(h\) decreases.
The strict exponent gap \(d+1>2A\) suffices at that one scale.

In the resulting torsion-free virtually nilpotent group the normal core \(N\) may be trivial, in which case the group is trivial.
Otherwise [C583](../../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) propagates finiteness of a lower central factor to the remaining factors.
Hence each nontrivial layer contributes at least one independent exponent to the growth count.
Both the class and the free abelianization rank are at most \(d\).
The [valuation calculation of C377 v5](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) uses powers of a single matrix and works in every size at three.
It bounds the finite action image by \(3^{d^2}\).
On its kernel the rational layer maps are invariant by multilinearity.
The coset averages extend them additively and uniquely by finite index, so their successive kernels contain the required commutators and differ from the next lower central groups by finite index.
The terminal finite subgroup vanishes by torsion-freeness.

The [restriction in C1271](../../claims/Yin_C_A1271_v1.md#heights-and-the-location-of-a-possible-failure) multiplies the summed trace by the index and replaces each occurrence by one per coset.
The rank grid passes to the support subgroup.
In [C1592 (1)](../../claims/Yin_C_A1592_v1.md#a-uniform-list) every subgroup used to generate the test group has finite abelianization and hence finite image in the nilpotent subgroup by C583.
The image is trivial, placing every test in \(K\).
The finitely many signed placements give uniform complexity and a single list for all clipping depths including infinity.
The [C1114 alternative](../../claims/Yin_C_A1114_v1.md#statement) concerns existence on the torsion-free class and makes no assertion of (3) after rank failure.

### The two spectral tests

For the indicator, the [C1484 list estimate](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) loses \(o(D)\) at the half-depth threshold.
Its [tree ball](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) yields a positive power lower bound on \(l\).
On each [deleted-edge block](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) the constant trial vector counts \(2(3l-1)\) oriented internal incidences on \(2l\) vertices.
The \(3m\) independent copies have no cross terms, giving the inclusive upper threshold in (4).
For (5) the normalized positive logarithm is bounded by \(M/k\), whereas the loss is at least \(c^2\rho LD/N\).
Inserting (2) gives \(2\log k\ge\log l-a^{-1}\log(l/\rho)-O_a(1)\).
Since \(\rho\ge1/L\) eventually, the order of limits gives (6).
On \(k\le\sqrt l\) the inverse degree change costs at most \(M\) in threshold and preserves nullity, so the variant using \(|T|\) follows as well.

For (7) the [C1999 tail inequalities](../../claims/Yin_C_A1999_v1.md#statement) give the required positive band since \(\delta=o(1/l)\).
When \(k\le l^{1/4}\) the path error relative to the starting row is at most \(2k\sqrt b=o(1)\).
This rules out a deficient type, and \(g\sqrt{kb}=o(1)\) excludes every short negative identity return.
The ball estimate then gives volume \(O(R^4)\) at \(R\gtrsim l^{1/4}\), enough for the uniform class and index bounds with \(d=5\).
Counting reduced paths in a ball with at most one chord gives at most \(2r+1\) choices per endpoint even with parallel edges.
Two chords therefore give free loops of logarithmic length.
After the prescribed powers, five commutations kill the transport and preserve a nonempty reduced word by the free-pair centralizer argument.
Its sign is positive.
For sufficiently small fixed \(\epsilon\), its even length \(n\) stays below \(g\) and \(k\delta(1+n)3^n=o(1)\).
The extra contribution of at least \(1/(2k)\) in the normalized moment contradicts [C1999 (5)](../../claims/Yin_C_A1999_v1.md#from-approximation-to-exact-moments), whose tail integration only needs the common support bound three.

At bounded size a component carrying a fixed fraction of this band becomes cubic and hence square.
Fixing the finite quotient on a subsequence preserves the class bound in the marked limit.
The absence of short negative identity returns makes the limiting signs a character after the tree change.
Removing it and testing Følner balls gives norm three, hence positive spectral mass above \(2\sqrt2\) by faithfulness.
The component retains positive weight, contradicting [the tree limit](../../claims/Yin_C_A1484_v1.md#the-common-local-law).
This yields no rate for disconnection.
Conversely the [C1222 pencil](../../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together) with [fixed-girth C1483 (1)–(3)](../../claims/Yin_C_A1483_v1.md#the-comparison) has the claimed lower band and a fixed gap at three, so the low test alone does not force the upper one.

### Translates and the quotient

For (8) the row contraction and Bessel's inequality allow total projected squared norm at most \(n^2\).
Each word contributes at least \(\rho/4\) by telescoping without a representation assumption.
The rank error costs at most \((2+e^{-cL})\sqrt\rho L^{-\beta/2}\), and the operator error is negligible relative to \(\sqrt\rho\) under the polynomial bound.
Replacing the exceptional labels has the asserted cost by summing squared column norms.
The alternating path count gives the three matchings, and composing with the first inverse adds at most its own exceptional positions to each list.
A polynomial radius and polynomial bounds on \(n,1/\rho\) force polynomial growth by the one-scale theorem, even if a fixed fraction of the ball meets the projection estimate.
For a scalar supported on a left translate, unitarity and C1895 (6) then give the claimed sign.
The matching application requires the individual translation estimates.

For (9) [C1572](../../claims/Yin_C_A1572_v1.md#counting-without-an-order) gives star-closed division rings.
Taking adjoints turns the intersections into right modules over \(D_K\).
Normality gives the normalizers and distinct quotient elements give orthogonality over \(\mathcal N(K)\).
One nonzero entry over \(D_G\) gives column rank one, so [C1571 (1)](../../claims/Yin_C_A1571_v1.md#statement) applies with each weight one.
Subadditivity through the middle space gives the factor \(n-Rb\).
For small defect the resulting volume bound \(2n\) suffices at radius of order \(n^\alpha\).
The kernel reduction uses a torsion-free quotient, and the sign conclusion here uses trivial \(K\).
For (10) the group difference of a pair of sites is unique, giving the same count without ranks.
The group generated by \(U^{-1}U\) contains a left translate of \(U\), so polynomial growth again contradicts the negative logarithm.
A bounded number of incoming terms per coset yields the asserted multiplicity consequence.
For (11) disjoint input and output cosets turn the sums into complex dimensions, so (9) with trivial \(K\) applies under the integer rank hypothesis.

In (12) the [incidence forest](../../claims/Yin_C_A2006_v1.md#a-harmonic-function-on-the-oriented-tree) allows at most \(|F|-1\) additions in the closure.
Removing a farthest center exposes two surviving leaf coefficients and keeps its entire triple in the closed support set.
Consequently division of the difference across two separated closed sets splits, with each quotient supported on its own side since the center's first site belongs to the triple.
Right cancellation lowers the remaining exponent by one.
For infinite depth the [longest word argument](../../claims/Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent) excludes every nonzero finite sum divisible at all depths, also over \(\mathbb C\).
The seven possible ratios give at most \(7(2|F|-1)^2\) shifts independently of width and depth.

For (13) a small excess would put every word through radius \(\lfloor n^\alpha/(2C)\rfloor\) among those shifts.
Taking \(d+1>2A/\alpha\) forces polynomial growth and contradicts C1895 (6) after left translation.
In [C2006 (14)](../../claims/Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) the quotient is by \(\mathbb C G h^m\) on each entry.
It respects the left coset decomposition, and a finite complex witness for divisibility of a rational row gives a rational witness by linear elimination.
Thus all retained rows survive independently.
The [count preceding the final translations](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) bounds the union of coefficient sites polynomially in \(L\) since \(N,D\) are polynomial and \(n\ge D\ge L\).
With the fixed coefficient bound, injectivity and fixed positive \(\theta\) of [C2006](../../claims/Yin_C_A2006_v1.md#statement), divisibility gives negative logarithm for large \(L\).
This proves (14) both after quotienting and in its stated unquotiented variant.
Splitting outputs can only increase the dimension sum, and a single relation per part gives no contrary upper bound.

**Source scope.**
The [Tessera–Tointon Theorem 1.12(ii) record](../literature/TT20/readme.md#growth-at-one-scale) gives the uniform threshold without a degree factor on each finite-generator Cayley graph.
The [Löh Theorem 6.3.1 record](../literature/Loh17/readme.md#yin) supplies both directions of Gromov's theorem for the finitely generated groups used here.
I accept these statements at their recorded locators and found no unresolved source use in the reviewed deductions.
I checked the cited mathematical interfaces, without re-auditing the original external proofs, the full ancestry of each supporting Claim or the background comparisons.
This finding covers C2544 v1 alone and makes no Task completion decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2544_v1.md#statement) | All hypotheses, quantifiers, conclusions (1)–(14) and stated limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2544_v1.md#argument) | Whole argument, variants, consequences and direct mathematical interfaces at the scopes above. |
