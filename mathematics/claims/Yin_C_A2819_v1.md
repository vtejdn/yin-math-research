---
author: Yin
---

# No bounded diagonal triangular transfer inside the arithmetic groups

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the modular obstruction [C2815](Yin_C_A2815_v1.md#triangular-transformations) allows the off-diagonal entries to create excess rank.
We eliminate that possibility for the original groups and for transfers detected by them.
The images of the central elements need not be central in the target.

## Statement

Start with \(u\ge1\) full copies of \(X\) in C2815, with any of its weight choices, placed by arbitrary homomorphisms \(\alpha_j:H\to G\), and any additional identity summands.
Take invertible rational group-ring changes of basis on the two sides giving a block upper triangular matrix with square diagonal blocks \(D_i\).
The transformations may also start from the circuit linearizations as there.
Write \(z_j=\alpha_j(\zeta)\) for the distinguished elements.
Suppose one of the following holds.

* Under a homomorphism of \(G\) to a group \(G'\), the \(z_j\) have infinite order and satisfy the condition on centralizers of all powers in [C2818](Yin_C_A2818_v1.md#statement).
* For each \(z_j\) there is a homomorphism of \(G\) to a group from the [triangle construction of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) with nonidentity image of \(z_j\).
  The homomorphisms may differ.

Then the rank excess \(\sigma\) in C2815 is zero.
In particular its bounds (2)–(3) hold with \(\sigma=0\) for each stated prime set.
For all sufficiently large stages and changes invertible over the integral group ring,
\[
                 \sum_{i\in I}\|D_i\|_{\ell^1}\ge
                    c u n P^{1-10^{-6}+20\cdot10^{-9}} ,                  \tag{1}
\]
where \(n\) counts the original outer inputs in one full \(X\).
Take all table primes in defining \(I\) as in C2815.
One may omit auxiliary blocks with zero augmented rank drop at every table prime.
The remaining diagonal blocks cannot all have uniformly bounded total absolute coefficient sum per block, even with no bound on their number or the upper triangular couplings.

In particular the second condition covers arbitrary embeddings into the original data group or into any product of such triangle groups.
The conclusion is specific to the stated upper triangular presentations, with the estimates of C2815 for a restricted set of primes when the changes are only rational.

## Argument

### Passing to cyclic differences

By the [original Schur identity](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) and [C2801 with the new weights](Yin_C_A2801_v1.md#line-identities-and-integral-division), rational group-ring equivalence removes the scalar pivot and leaves the diagonal \(1-\zeta\) up to nonzero rational scalars and group translations.
Indeed the pivot has a rational scalar inverse and every diagonal weight is nonzero.
The gate equations are eliminated by the [unit triangular calculation in C2814](Yin_C_A2814_v1.md#the-two-normalizations).
These operations specialize under every group homomorphism.
We obtain a rational equivalence with identity summands and \(n\) differences \(1-z_j\) per full copy.
In the first case C2818 therefore gives \(\sigma=0\).

For the second case take the product of the finitely many homomorphisms, one per \(z_j\).
All distinguished images have infinite order by torsion-freeness of the triangle groups.
We verify the local condition of [C2816](Yin_C_A2816_v1.md#statement) for **every** nonidentity element of such a finite product.
It gives the required rank equality there, which transfers back because the entries have the same augmentation.
For an embedding into an arbitrary product, some coordinate detects each \(z_j\), giving the same argument.

### Projective dimension and displacement in the product

For one triangle group the quotient by its specified central generator is the free product of the triangle fundamental group with a finitely generated free group by C787.
It has a finite complex with contractible \(\mathrm{CAT}(0)\) universal cover.
Indeed add at one vertex a separate three-edge loop with two new vertices for each free generator, using all three vertex types but no face on that loop.
This gives the free product by the edge and tree presentation.
The link conditions of C787 are unchanged apart from isolated directions.
The deck action is free, and by the [displacement argument of C2806](Yin_C_A2806_v1.md#lengths-in-the-fundamental-group) every nonidentity deck element has strictly positive stable displacement.

Write \(G'\) for the finite product, \(A\) for the product of the indicated central cyclic subgroups, and \(Q'=G'/A\).
Then \(Q'\) has finite rational cohomological dimension by taking the augmented rational cellular resolution on each contractible cover and tensoring over the field.
Indeed the cells lift freely, the cellular homology is that of a point as in the [cover argument of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations), and over the field a tensor product of these resolutions is exact in positive degrees by splitting.

We record the dimension facts for the extensions here.
An extension of \(Q'\) by a finitely generated abelian kernel has finite rational cohomological dimension.
For the kernel, take the line resolutions on a free abelian subgroup of finite index and induce and average as in [C2818](Yin_C_A2818_v1.md#recovering-the-commensurator-action).
Inducing a finite length resolution of its trivial module to the extension group gives such a resolution of the inflated regular module of \(Q'\).
Consequently each inflated projective term of the resolution for \(Q'\) has projective dimension bounded by the kernel's dimension, by direct sums and summands.
This implies a finite resolution of the trivial module over the extension.
For detail, in any exact sequence \(0\to U\to V\to W\to0\) finite projective dimensions of \(U,V\) give one for \(W\).
Lift the inclusion to a chain map of finite projective resolutions recursively using projectivity and exactness, extending the resolutions by zeros.
The cone, with terms \(V_i\oplus U_{i-1}\), has homology \(W\) in degree zero and zero elsewhere by the sequence of the two complexes and the injective map on degree zero homology.
Apply this from the left end of the inflated resolution.
These arguments and the [summand, restriction and averaging facts in C2816](Yin_C_A2816_v1.md#projective-dimension-at-one-cyclic-subgroup) apply also with infinite ranks of the projective terms.

It follows that \(G'\) has finite rational cohomological dimension.
If \(1\ne w\in A\), each quotient \(G'/\langle w^p\rangle\) with \(p\ge1\) still has this property since \(A/\langle w^p\rangle\) is finitely generated abelian.
As \(w\) is central, this proves the required local condition in this case.

### A character on a centralizer

Otherwise act on the universal cover in a factor where the image of \(w\) in the corresponding quotient is nontrivial.
Write \(o\) for any point and \(d\) for distance.
The stable displacement \(\lim_{j\to\infty}d(o,w^j o)/j\) exists by subadditivity, since division with remainder by any positive integer bounds the upper limit by the displacement at that integer divided by it.
It is positive as above, independent of \(o\) by the triangle inequality, invariant under conjugation, and multiplied by \(|m|\) on passing to \(w^m\).
Thus elements commensurating \(\langle w\rangle\) conjugate some power to itself or its inverse.

Given a finite list in the commensurator, choose \(p\) divisible by all the required exponents and any prescribed positive integer.
The group \(K\) generated by this list and \(w\) normalizes \(\langle w^p\rangle\).
Set \(a=w^p\).
The centralizer \(K_0=C_K(a)\) is of index at most two and is finitely generated, using the corrections for a finite transversal as in [C2813](Yin_C_A2813_v1.md#a-central-power-and-a-finite-change-of-coordinates).

The finite-index direct factor argument for a hyperbolic central element is [Bridson and Haefliger, II.6.12, p. 234](../literature/pdf/BH99.pdf#page=257).
I inspected the statement and the splitting proof there, which uses the action on the axes.
Here is a calculation needing only positive stable displacement.
For \(g\in K_0\) put
\[
  f_N(g)=\frac{1}{N^2}\sum_{j=0}^{N-1}
         \big(d(o,a^j g o)^2-d(o,a^j o)^2\big).
\]
These values are bounded for fixed \(g\) since the two distances differ by at most \(d(o,g o)\) and are \(O_g(j+1)\).
For \(g,h\in K_0\), the absolute defect of a summand for \(gh\) compared to the sum for \(g,h\) is at most \(d(o,g o)^2+d(o,h o)^2\).
Indeed for \(x=o,\ y=g^{-1}o,\ v=a^j o,\ t=a^j h o\) that defect in signed form is
\[
                   d(y,t)^2+d(x,v)^2-d(y,v)^2-d(x,t)^2 .
\]
The two diagonals of any quadrilateral in a \(\mathrm{CAT}(0)\) space have sum of squares at most the sum of the squares of its four sides.
To see this take the midpoint of one diagonal and bound the other squared diagonal by twice the sum of the squared distances of its ends to that midpoint.
Apply triangle comparison for both midpoint distances, subtracting one fourth of the squared first diagonal in each comparison.
Using both orders gives the stated absolute bound.

A common subsequence on the countable \(K_0\) now gives a homomorphism to \(\mathbb R\), since the total defect after normalization tends to zero.
Also \(f_N(a)=d(o,a^N o)^2/N^2\) by telescoping, so its value on \(a\) is positive in the limit.
The image is finitely generated free abelian.
Project to an integer coordinate nonzero on \(a\) to obtain \(\phi:K_0\to\mathbb Z\).
The subgroup \(\phi^{-1}(\phi(a)\mathbb Z)\) has finite index and is the direct product of \(\ker\phi\) and \(\langle a\rangle\) since \(a\) is central in \(K_0\).
Thus \(K/\langle a\rangle\) has a subgroup of finite index isomorphic to a subgroup of \(G'\).
Restriction and finite-index averaging give it finite rational cohomological dimension.
This verifies the local condition.

### Consequence at the table primes

Apply [C2815 (2)–(4)](Yin_C_A2815_v1.md#triangular-transformations) with \(\sigma=0\).
For (1) take all table primes.
If the retained blocks had uniformly bounded coefficient sum per block, their individual nonzero maximal augmented minors could not be divisible by the growing primes, by the column bound there.
The omitted blocks have zero drops by hypothesis.
This contradicts the positive drop required at every table prime.

## Current assessment

[Selected decision](#decision-reviewed-triangular-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Vanishing rank excess for the stated homomorphic images, bounded diagonal obstruction and summed estimate. |
| argument | [Argument](#argument) | Rational equivalence, projective resolutions in the central extension, positive stable displacement and separating characters. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | Prime sets, rank excess, zero-drop auxiliaries and all diagonal costs. |
| dependency | [C2816](Yin_C_A2816_v1.md#decision-reviewed-filtration-splitting) | Splitting under the local cohomological dimension test and projective dimension calculations. |
| dependency | [C2818](Yin_C_A2818_v1.md#decision-reviewed-centralizer-criterion) | Centralizer version and free abelian resolution. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Schur complement at the original arithmetic weights. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Schur identity for prescribed weights. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Unit triangular gate elimination. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Presentation of the cyclic quotient, universal cover, its metric and cellular homology. |
| dependency | [C2806](Yin_C_A2806_v1.md#decision-reviewed-uniform-powers) | Positive stable displacement on the triangle cover. |
| support | [C2813](Yin_C_A2813_v1.md#decision-reviewed-block-commutators) | Finite transversal argument. |
| support | [BH99](../literature/pdf/BH99.pdf#page=257) | Comparison to the finite-index splitting in II.6.12, proved here by averaging squared distances under positive stable displacement. |

### Decision reviewed-triangular-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:21 |
| status | proved |
| reason | I accept the proof. Only the rational rank passes back from a detecting image. The quotient action gives a character seeing each noncentral test power by the squared distance estimate. For integral equivalence the modular comparison uses the full set of primes, with the omission rule applied at every one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Vanishing rank excess for the stated homomorphic images, bounded diagonal obstruction and summed estimate. |
| argument | [Argument](#argument) | Rational equivalence, projective resolutions in the central extension, positive stable displacement and separating characters. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | Prime sets, rank excess, zero-drop auxiliaries and all diagonal costs. |
| dependency | [C2816](Yin_C_A2816_v1.md#decision-reviewed-filtration-splitting) | Splitting under the local cohomological dimension test and projective dimension calculations. |
| dependency | [C2818](Yin_C_A2818_v1.md#decision-reviewed-centralizer-criterion) | Centralizer version and free abelian resolution. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Schur complement at the original arithmetic weights. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Schur identity for prescribed weights. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Unit triangular gate elimination. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Presentation of the cyclic quotient, universal cover, its metric and cellular homology. |
| dependency | [C2806](Yin_C_A2806_v1.md#decision-reviewed-uniform-powers) | Positive stable displacement on the triangle cover. |
| support | [C2813](Yin_C_A2813_v1.md#decision-reviewed-block-commutators) | Finite transversal argument. |
| support | [BH99](../literature/pdf/BH99.pdf#page=257) | Comparison to the finite-index splitting in II.6.12, proved here by averaging squared distances under positive stable displacement. |
| review | [R2808](../audits/reviews/Yin_R_A2808_v1.md#finding) | Independent review of specialization, both central cases in products, projective dimension, the direct character proof and the augmented rank and diagonal bounds. |
