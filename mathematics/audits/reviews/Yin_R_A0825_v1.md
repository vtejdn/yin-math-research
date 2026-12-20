---
author: Yin
---
# Rational disk cuts and affiliated intertwiners for commuting tuples

## Finding

At 2026-12-20T05:25 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0869_v1.md#statement) and [argument](../../claims/Yin_C_A0869_v1.md#argument) of Yin_C_A0869_v1 in the [initial decision](../../claims/Yin_C_A0869_v1.md#decision-initial) of 2026-12-20T05:20 UTC.
I worked as a separate reviewing agent for Yin with no role in the proof development.
For this initial review I received the fixed claim, its named mathematical inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#flexible-milestones).
I read the claim first and checked its dependencies at their uses without proposer discussion or earlier findings on this claim.

I find the full argument valid, including (1)–(3) with the stated quantifiers.
It identifies and approximates the subspaces relevant to spectral integration in measure.
It makes no assertion that every tuple admits an affiliated similarity to a normal family or that these idempotents give back the original operators as first moments.
This review covers the claim alone.

### Modules, Borel sets and changes of variables

The [projection lattice](../literature/CDSZ20/Yin_U002.md#cdsz20-u002) gives zero meet and full join for complementary sets, including null and conull sets by faithfulness.
For an affiliated matrix \(X\), the inverse between supports in [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) satisfies \(XX^\dagger=[X]\), the range projection.
This verifies surjectivity onto the range module even when the Hilbert space range fails to be closed.
Applying this to \((p,q)\) gives the sum formula, and the range projection of a common column gives the intersection formula.
Each cell of a finite partition has zero intersection with the sum for all other cells by the same lattice identities.
Thus the coordinate projections give the unique idempotent right module maps with the prescribed image and kernel.
Their values on the identity represent them in \(\mathcal U\).
On the common refinement the difference acts invertibly on the two cells of \(B\triangle C\) together and vanishes on the rest.
This gives (1), the Boolean operations and rank convergence of partial sums since the omitted tail has probability tending to zero.

For [holomorphic mapping](../literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) I checked the [graph argument](../literature/CDSZ20/Yin_U001.md#domain-of-the-displayed-division-in-lemma-111) for the enlarged tuple \((T,h(T))\).
Proposition 8.6 places its law in the left Harte spectrum, hence in the character image of the same commutative Banach algebra, since any unit ideal identity there holds in the ambient algebra.
Functoriality of the Arens calculus at a character puts this image on the graph of \(h\).
The projections of each marginal agree with the corresponding coordinate preimages on rectangles, then on open sets by countable joins.
Every Borel set can be enclosed in decreasing open sets with excess mass tending to zero for both finite measures, so meets and faithfulness give the same projection there as well.
On the graph the two preimages agree, as do the preimages for complements up to null sets.
This verifies the two modules of the idempotent without using the questionable coordinate substitution in Lemma 11.1 or shrinking the character spectrum.
In a nonzero normal spectral corner the ordinary orthogonal measure has trace norm variation one and represents the operator by its first moment.
Thus [C860](../../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) gives precisely its Brown probability there.
The one-coordinate characterization followed by the rectangle and Borel argument identifies the usual joint spectral measure.

### Invariance and rectangular graphs

For a proper nonzero invariant \(Q\), formula (21) of CDSZ20 gives the two meets with \(Q\) as the projections of the restricted tuple, with the corner trace divided by \(\tau(Q)\).
They give complementary modules in \(Q\mathcal U\), so the restriction of the idempotent is determined there.
The zero and identity cases are immediate.
The two coordinate summands of a block tuple therefore carry the two expected idempotents.
In the direct sum of the source and target corners the column \(\binom{I}{D}\) has the full graph module as its range summand.
The equations \(DT_j=Z_jD\) imply that each bounded block operator preserves this summand, so its product from the graph projection to the complementary projection vanishes as a bounded operator.
The block tuple's joint idempotent preserves the same graph by the restriction just checked.
Comparing the two components at every input column gives (3) for every Borel set.
Normalizing the trace on the whole sum and then on either coordinate gives that coordinate's own normalized trace.
For a unit at equal matrix sizes the initial support of \(DP_T(B)\) is \(P_T(B)\) and its range module is the one for \(P_Z(B)\).
Polar decomposition gives equality of the probabilities, with no moment bound on \(D\) or its inverse.

### Rates, kernels and approximation

Any nonzero eigenprojection forces positive Brown mass at that eigenvalue by the invariant corner mixture.
All linear factors of \(I+\eta_nY^n\) have roots on the unit circle, so all are injective and are affiliated units by finiteness.
For \(p=P_T(B)\) and \(q=P_T(B^c)\), formula (28) of CDSZ20 applies separately to \(p\) and \(q\), which need not be orthogonal.
A full corner has the original law and an absent corner contributes nothing.
Affine mapping and the null boundary put the two laws strictly inside and strictly outside the unit circle respectively.
The row \(J\) is bijective on the indicated modules, so its polar partial isometry \(W\) has initial projection \(\operatorname{diag}(p,q)\) and final projection \(I\).
The summed trace on the initial corner has total mass \(\tau(p)+\tau(q)=1\) and is transported by \(W\) to \(\tau\).
This gives the original weights for the two normalized laws.
The unit \(JW^*\) carries both the block operator and the first coordinate idempotent into the required coordinates.

The [radial limit](../literature/CDSZ20/Yin_U002.md#roots-of-powers) applies to the bounded operator in each nonzero corner.
The roots are uniformly norm bounded, so strong convergence gives weak convergence of their spectral laws by polynomial approximation.
Closed positive radii determine the entire probability, including its mass at zero.
On the exterior corner polar decomposition gives the reciprocal law for inverse powers, and the limiting law before reciprocation has no mass at zero.
Cutting off near zero therefore justifies bounded continuous tests after reciprocation.
For either decaying block, a continuity point \(s<1\) sufficiently close to one gives arbitrarily small limiting upper tail.
As \(s^n\) tends to zero this proves convergence of the powers in measure.

For \(C_n\) equal to either decaying power times its specified phase, the spectral subspaces \(|I+C_n|\le 1/2\) and \(|C_n|\le 1/4\) have zero intersection by the triangle inequality.
The first has vanishing trace, which controls the tail above two for \((I+C_n)^{-1}\).
The boundedness in measure and product estimates of [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) now give inverse convergence to \(I\) by the inverse identity.
The two error blocks in the claim follow by factoring the denominators, with \(\bar\eta_n=\eta_n^{-1}\) on the exterior.
All these estimates work for every phase sequence.

For a multiplier \(D_n\) and its inverse bounded in measure, truncate each at the same \(K\) with remainder rank at most \(\epsilon\).
Truncating \(A_n\) at \(t/K\) bounds the retained product by \(t\), and the discarded part has rank at most \(\epsilon+N_{A_n}(t/K)\) in either order.
Applying the bound to the inverse with threshold \(Kt\) gives the claimed lower bound.
At \(t=s^n\) the resulting root thresholds tend to \(s\) for each fixed \(K\).
Squeezing at positive continuity points and then sending \(\epsilon\) to zero proves weak convergence, including when the limit has an atom at zero.
This applies to both inverse factors and the fixed similarity.
The two weighted laws give the minimum in (2), and [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) justifies transport of convergence in measure through the fixed products.

The exterior error and exterior power are units.
The interior error has exactly the kernel of the interior power since the remaining factor is an invertible commuting multiplier.
The module isomorphism preserves kernel dimensions by polar decomposition, proving the second equality in (2) independently of the weak limit.
A diffuse normal law gives rank error one for every stage.
For the matrix \(W\) at the alternative trace in [C856](../../claims/Yin_C_A0856_v1.md#decision-reviewed-fractional-mass), the zero mass and the kernel dimension of each positive power are respectively \((1+\alpha)/2\) and \(1/2\) after normalization.
The gap for \(\alpha>0\) persists for any admissible radius centered at zero.

At each of countably many dense centers the excluded radii are countable by disjointness of the charged circles.
The remaining dense choices give a countable base in each coordinate.
Each disk approximant uses an inverse of a scalar polynomial that is a unit.
The measure closure is an algebra by continuity, and increasing finite unions converge in rank by (1).
Complements and countable unions therefore give every joint Borel idempotent without adjoining adjoints.

### Source scope

I checked the cited [CDSZ20 preprint](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=4) at its finite trace conventions, Theorem 2.3.1, Section 2.4, Definitions 4.1–4.2, Theorems 6.6, 6.7 and 6.9 as used above, Proposition 8.6, the Arens convention on pp. 48–50 and Theorem 11.5.
For the radial input I accept the finite trace statement there, keeping the [original HS09 statement](../literature/HS09/Yin_U001.md#hs09-u001) at its factor scope.
[Schultz, Theorem 3.2](../../literature/pdf/Sch06--arxiv-v1.pdf#page=10) is specifically for one operator in a type \(\mathrm{II}_1\) factor under the convention at the end of p. 9.
[CDSZ20, Theorems 12.3–12.4](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=53) concern bounded similarities with bounded inverse.
These attributions are supported at those scopes.
The module and graph proofs supply the wider assertions.
I used the existing FK86 source inspection for the finite trace topological algebra and the cited project results at the interfaces described above.
I found no outstanding source dependency for this argument.
This review does not independently reprove the foundational external theorems or recheck unrelated conclusions of the cited project claims.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0869_v1.md#statement) | All hypotheses and conclusions for bounded commuting tuples, Borel and holomorphic inputs, all admissible circles and phases, rectangular affiliated intertwiners, similarities and corners. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0869_v1.md#argument) | Whole proof of (1)–(3), normal case, rational approximation, examples, invoked dependency interfaces and attribution scope. |
