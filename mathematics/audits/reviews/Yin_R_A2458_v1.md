---
author: Yin
---

# Independent review of the finitely presented torsion-free obstruction to linear soficity

## Finding

At 2026-12-29T23:59 UTC I found the full argument for the **single-prime family** in [C2485 v1, initial decision](../../claims/Yin_C_A2485_v1.md#decision-initial) sound.
In particular (3) and (1) hold in characteristics zero and \(p\), and the exhibited finitely presented torsion-free \(H\) is not linear sofic.
In (2) I take the lower limit as the precision \(m\to\infty\) through the unbounded set of admissible positive integers.
This matters for (3), since a lower limit by list position allowing infinitely many recurrences of a bounded precision would not suffice.
C2484 supplies every precision with the same ratio.

I was the isolated agent reviewer for Yin, with no role in developing the proof.
I received the fixed proposal dated 29 December 2026 and the scope, then followed its necessary arguments and original sources without prior review findings or development discussion.
The fixed project dependencies were inspected at commit 0ef47918b7aca93fe8c91bb15534d40c7efadb94.
This finding excludes the simultaneous universal-group assertion, its HNN and embedding steps, and any Task completion or priority claim.

### The group and the central element

In C2484 two legs at \(O\) determine the point and both block indices whenever they form a corner.
At \(V_u\) the lines with fixed \(v\) partition the points.
Two distinct points on one line have different \(t\), and their difference determines \(v\) from the first \(y\)-coordinate and \(t\).
This excludes a four-cycle.
In a six-cycle all three directions would differ, giving a vanishing sum of three nonzero multiples of \((1,v,v^2)\) with distinct \(v\).
The determinant is a product of nonzero differences even in characteristic two.
At \(W_v\) the same test uses \(x\) and \(u\).

I checked the subdivision and midpoint argument of C607 in the application of C787.
Each closed triangle has three distinct vertices and embedded edges.
Chains of faces distinguish parallel edges after subdivision.
At old vertices the respective angular lower bounds are \(4\pi/2\) and \(8\pi/4\), and new circuits at edge or face centers have length at least \(2\pi\).
The lifted simplicial complex has finitely many flat shapes and straight sides.
Thus [Osajda and Przytycki, published edition, §1](../../literature/pdf/OP22.pdf#page=1), [Theorem E](../../literature/pdf/OP22.pdf#page=2) and [Theorem 2.1](../../literature/pdf/OP22.pdf#page=3) give completeness, local and then global \(\mathrm{CAT}(0)\) on the connected simply connected cover.
Geodesic contraction is continuous by comparison.
For a finite orbit the squared maximum distance drops at a midpoint by at least a quarter of the squared separation relative to the average.
Consequently minimizing sequences are Cauchy and the unique minimizer is fixed.
A deck transformation fixing it is trivial.

The tree substitution has inverse \(e=q_A^{-1}g_e q_B\), with \(g_e=1\) on the tree.
Killing \(\zeta\) leaves free tree-path letters and the ordinary fundamental group in free product.
Cyclically reduced words of length greater than one retain positive length under powering, and the factors are torsion-free.
Before killing \(\zeta\), the corrected based relations retain their signs by centrality.
For a kernel word the lifted cycle bounds a finite integral two-chain because \(H_1=0\), uniquely because \(H_2=0\) and \(C_3=0\).
Reversed edges cancel, concatenation adds fillings, and conjugation translates the filling without changing weights.
The based face boundary has weight \(b_f\).
The graph of \(-\theta\) is therefore normal and misses the nonzero elements of the integer factor.
Its quotient satisfies the corrected relations, with tree-path letters free to map to the identity, so the original central generator has infinite order.
The kernel of killing it is precisely its cyclic subgroup.
All generators and relations form finite lists.

For these steps I checked Hatcher's electronic *Algebraic Topology*, [pp. 41–42](../../literature/pdf/Hat02--author-electronic.pdf#page=50), [Proposition 1.26(a)](../../literature/pdf/Hat02--author-electronic.pdf#page=59), [Propositions 1.31 and 1.34](../../literature/pdf/Hat02--author-electronic.pdf#page=70), [Theorem 1.38](../../literature/pdf/Hat02--author-electronic.pdf#page=76), [Proposition 1.39](../../literature/pdf/Hat02--author-electronic.pdf#page=80) and [Propositions 1A.1–2](../../literature/pdf/Hat02--author-electronic.pdf#page=93).
The finite connected complex is locally contractible, so the covering hypotheses hold, the trivial subgroup gives the universal cover and the deck group acts transitively on each fiber.
[Corollary 2.11](../../literature/pdf/Hat02--author-electronic.pdf#page=120), [Theorem 2.35](../../literature/pdf/Hat02--author-electronic.pdf#page=148) and the [boundary formula](../../literature/pdf/Hat02--author-electronic.pdf#page=149) apply to the lifted CW structure with ordinary finite chains and oriented incidences \(+1,+1,-1\).

### Fixed supports at every precision

The monic lift gives a free module of rank \(e\), and inverses lift through the nilpotent ideal \(pR\).
Differences of lifts of distinct field elements are units.
The powers of the corresponding linear ideals remain comaximal by expanding a sum representing \(1\) to exponent \(2m-1\).
Thus the interpolation polynomial in C2484 agrees with its input modulo the monic product of degree \(qm\), which forces equality below that degree even over the truncated coefficient ring.
The coefficient of degree \(qm-1\) vanishes for the line restrictions since \(10(sm-1)\le qm-2\).
The pairing is perfect by complementary monomials and the unit multiplier.
Modulo \(p\), first-variable interpolation followed by translation in four polynomial variables and then four interpolations gives exactly (8).
Translation preserves the separate degree bounds and occurs before truncation in those variables.
The square evaluation matrix therefore has unit determinant over \(R\).

Writing \(\delta\) for the marking indicator including \(u=v\), relation (4) gives \(\lambda^{-1}\rho=\zeta^\delta\xi\).
The unmarked baseline sums to zero on every line, leaving the marked diagonal (9).
The factor after \(\zeta-1\) is invertible since it is a product of invertible scalar matrices and diagonal blocks \(\xi J_t\).
Its negative inverse on the left gives the required sign and introduces only a single inverse line label per term.

At a fixed point each displacement lies componentwise in \((p,T,X_j)\) or \((p,T,Y_j)\), so its \(3m\)-th power vanishes.
The two cross expansions put all \(u\)-dependence on the left and all \(v\)-dependence on the right, with independent top-coefficient extractions in \(X,Y\).
The common \(T\)-pairing costs \(m\) coordinates for each of \((3m)^4\) choices.
Concatenation over \(q^5\) points and scalar restriction give width \(81eq^5m^5\) against order \(eq(sm)^5\).
The left labels have at most \(q(q^5)^2\) choices and the right at most \(q^6\), independent of \(m\).
Scalar restriction commutes with the group labels.
Since \(s\ge q/40\), increasing \(e\) first at any fixed prime permits ratio at most \(1/16\).

### The finite inequality and its consequence

Over the field generated by the entries, the ranks of \(\phi(x)\) and the horizontal concatenation of all defects agree with their original ranks by minors.
Restriction to the rational function field multiplies both ranks and the size by the same finite degree.
One rational specialization avoids all denominators and preserves a maximal nonzero minor of each positive rank.
Larger minors remain zero, including the zero-rank cases.
The dimension of the **sum** of the defect images is thus preserved after normalization.

Fix this rational model before varying \(m\).
The integral map \(L\) kills all defect images at once.
Consequently products with a common group label give the same projected block after clearing denominators, and (2) yields exactly (4) through \(b_m d\) coordinates.
The determinant \(c\) of the selected full-rank minor of \(B\) is fixed even if the denominator or \(c\) is divisible by \(p\).
For rank \(a>0\), blockwise restriction and adjugates give \((m-v_p(c))n_m a\le m b_m d\) for all sufficiently large admissible \(m\).
This proves the claimed lower-limit bound, with zero rank automatic.
Projection costs at most \(\dim E\) per output block.
In characteristic \(p\) the same projection after reduction gives the rank inequality directly.

For \(0<a=r(I-A)<1/8\), removing the intersection with \(\operatorname{im}(I-A)\) from the kernel by taking a vector space complement leaves a fixed summand \(W\) of dimension at least \(d(1-2a)\).
A complement to \(W\) can contain \(\operatorname{im}(I-A)\) and is then invariant, with \(I-A\) of rank \(ad\) on it.
On the tensor summands with one such complement the images are independent and have total rank at least \(d^l la(1-2a)^{l-1}\).
The ceiling choice gives \(la\ge1/4\), \(2a(l-1)<1/2\) and \(la\le3/8\).
Thus the amplified normalized rank is at least \(1/8\), whereas telescoping bounds the defect sum by \(l\Delta\).
Applying (3) again gives \(l\Delta\ge1/16\), hence \(a\le6\Delta\).
For \(a\ge1/8\) the first bound gives \(a\le2\Delta\), and \(a=0\) is immediate.
No diagonalizability or restriction on the characteristic enters this calculation.

The finite label list allows one representative per element and the identity at \(1\).
For a homomorphism each listed defect has ultralimit zero, so (1) kills the nonidentity \(\zeta\).
The group is countable by finite generation.
I checked the normalization, quotient and group embedding criterion in Arzhantseva and Păunescu's author manuscript, [Notation 2.1 and Definition 2.3](../../literature/pdf/AP17.pdf#page=4), [Observation 2.4 and Definition 2.5](../../literature/pdf/AP17.pdf#page=5) and [Definition 4.1](../../literature/pdf/AP17.pdf#page=7).
The conclusion covers their complex general linear groups and free ultrafilters with dimensions tending to infinity.

### Source scope

I found the sources sufficient for this chain.
I accepted the stated geometric, topological and algebraic inputs at statement and applicability depth, without a full audit of their proofs.
For algebraic background I also checked Hungerford's Springer printing of *Algebra*, [III.2.25 and III.2.27](../../literature/pdf/Hun74.pdf#page=157) for unital rings with pairwise comaximal ideals, [V.5.7–9](../../literature/pdf/Hun74.pdf#page=306) for finite fields and degree \(e\) irreducibles, and [V.1.6](../../literature/pdf/Hun74.pdf#page=260) and [VI.1.2 and VI.1.5](../../literature/pdf/Hun74.pdf#page=338) for the finite algebraic extension after taking a maximal independent subset of the entries.

The [finite-subgroup observation in MD26 v1](../../literature/pdf/MD26.pdf#page=35), [triangles and interpolation in MD26b v1](../../literature/pdf/MD26b.pdf#page=10) and [its link argument](../../literature/pdf/MD26b.pdf#page=13) are precedents.
The project supplies the midpoint proof and different incidence and interpolation arguments.
Neither C642 nor C2176 supplies a premise.
Likewise [AP17, Definition 5.5 and Proposition 5.6](../../literature/pdf/AP17.pdf#page=10) and [Proposition 6.4 and Theorem 6.5](../../literature/pdf/AP17.pdf#page=15) are comparisons only.
In particular the literal separation clause of Proposition 6.4 would fail for \(E=\{1\}\) and \(\varepsilon\le1/8\), since for invertible \(A\) the ranks of \(A^2-A\) and \(I-A\) coincide.
This does not affect the definitions or either local proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2485 initial](../../claims/Yin_C_A2485_v1.md#decision-initial) | The single-prime family, (1) and (3), and obstruction to linear soficity. |
| [Finding](#finding) | [C2485 statement](../../claims/Yin_C_A2485_v1.md#statement) | Fixed supports, lower limit as precision tends to infinity, both field cases and kernel at the central element of H. |
| [Finding](#finding) | [C2485 argument](../../claims/Yin_C_A2485_v1.md#argument) | Scalar reduction, block projection, counting, amplification and ultraproduct consequence through restriction to overgroups. |
| [Finding](#finding) | [C2485 source use](../../claims/Yin_C_A2485_v1.md#relation-to-linear-soficity) | AP17 group definition and comparison scope. |
| [Finding](#finding) | [C2484 selection](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed factorization input at each chosen prime. |
| [Finding](#finding) | [C2484 statement](../../claims/Yin_C_A2484_v1.md#statement) | Finitely presented torsion-free group, central element, sizes and uniform supports. |
| [Finding](#finding) | [C2484 argument](../../claims/Yin_C_A2484_v1.md#argument) | Incidence links, lifted interpolation, grid, separation, normalization and restriction of scalars. |
| [Finding](#finding) | [C787 central extension](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Presentation (2), torsion-freeness and infinite order for the triangular complex of C2484. |
| [Finding](#finding) | [C782 tree substitution](../../claims/Yin_C_A0782_v1.md#a-central-extension-for-one-direction) | Change of generators and free product only. |
| [Finding](#finding) | [C607 Euclidean argument](../../claims/Yin_C_A0607_v1.md#the-euclidean-triangle-complex) | Subdivision, global curvature and fixed point of a finite cyclic deck group only. |
