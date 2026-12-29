---
author: Yin
---

# A single integral square sum separating two tracial faces on two letters

The word comparison in [C2439](Yin_C_A2439_v1.md#two-generators-and-a-tracial-separation) still allows exact solutions of the relators in matrices, including the trivial one.
On 29 December 2026 UTC I asked in [S116](../strategies/Yin_S_A0116.md#route) for a positive observation in the [A0009 v6 tracial comparison](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) whose zero set in factor models is separated by a uniform gap from **every** finite unitary matrix pair.
The zero set can retain enough information to project back onto the entire spectrum of tracial pairs.

## Statement

### A trace gap and a rank gap

There is a finite list \(b_i\) in the integral free group algebra \(\mathbb Z F_2\) and a number \(\epsilon>0\) such that, for
\[
                            H=\sum_i b_i^* b_i ,
\]
the following hold.

1. For all unitary matrices \(U,V\) of any common positive size, with normalized trace and rank,
   \[
                       \tau(H(U,V))\ge\epsilon,\qquad
                       \operatorname{rk}(H(U,V))\ge\epsilon .
   \tag{1}
   \]
2. Some unitaries \(U,V\) generating a \(\mathrm{II}_1\) factor satisfy
   \[
                   H(U,V)=0,\qquad U^2=V^3=(UV)^{1225}=1 .
   \tag{2}
   \]
   In fact every unitary solution to \(H=0\) satisfies these three group relations.

This is an existence assertion, with no numerical estimate for the gap or bound on the degrees.

### Surjections preserving all other tracial observations

Use the notation of [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits), with \(k\subseteq\mathbb C\) a subfield closed under complex conjugation.
Write \(T\) for the tracial state space of \(C^*(F_2)\), \(K\) for the joint closure of word traces and ranks over \(kF_2\) using all tracial unitary models, and \(F\) for its rank projection.
Form the three exposed faces
\[
 \begin{split}
       E_T &=\{\tau\in T:\tau(H)=0\},\\
       E_K &=\{(\tau,r)\in K:r(H)=0\},\\
       E_F &=\{r\in F:r(H)=0\}.
 \end{split}
\tag{3}
\]
They are nonempty, proper and disjoint from the corresponding closed spaces for finite matrix models.
The two projections of \(E_K\) are exactly \(E_T,E_F\).
The rank face \(E_F\) is a closed face also of \(P(kF_2)\), and lies in the face remaining after removal of all isolated extreme tracial ranks in [C2424](Yin_C_A2424_v1.md#two-faces-and-their-isolated-extreme-points).

There are compatible continuous affine surjections
\[
                    E_T\to T,\qquad E_K\to K,\qquad E_F\to F
\tag{4}
\]
commuting with both projections and taking actual pairs to actual pairs.
In **every fiber** of the middle map the points whose two coordinates are both extreme in their respective ambient spaces \(T,P(kF_2)\) are dense.
Their trace can be taken to generate a \(\mathrm{II}_1\) factor.
The corresponding density of ambient extreme points holds also in each fiber of the other two maps.
The middle points in this assertion are limiting pairs, without an assertion of equality between their ranks and the ranks of their traces.

Moreover \(E_T\) is a Poulsen simplex.
So is \(E_F\) for countable \(k\), and for all the indicated fields \(E_F\) is a Choquet simplex with dense extreme points.
\(E_K\) and **each fiber** of its map in (4) have dense extreme points and fail to be Choquet simplices.
In every such fiber there are two distinct traces and two distinct ranks giving all four combinations as extreme points of \(E_K\).

## Argument

### A finite system with no tracial matrix limit

Take a sufficiently high Brin–Thompson group \(G\) as in [SS26, Theorem 1.4 and Appendix A](../audits/literature/SS26/Yin_U001.md#group-input).
It is infinite, simple, finitely presented and non-hyperlinear.
Take a presentation on \(l\) letters \(g_i\) with finitely many relators \(R_j\).
Choose a word \(w\) for a nontrivial involution.
For instance interchanging the two initial cylinders in one coordinate gives such an element.
As recalled in [ALT26](../audits/literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences), hyperlinearity here means existence of an embedding into a tracial matrix ultraproduct unitary group.
Thus every homomorphism to any such group is trivial by simplicity.

On these letters and one more unitary \(z\) impose the zero equations
\[
                        R_j-1=0,\qquad wz+zw=0.
\tag{5}
\]
They are impossible in a nonzero corner of a tracial matrix ultraproduct.
Indeed extend the \(g_i\) unitaries by the identity on the complement, so they give a homomorphism on the entire space.
Triviality gives \(w=1\) on the corner, contradicting the second equation.

The group von Neumann algebra of \(G\) is a \(\mathrm{II}_1\) factor.
As in [C2439](Yin_C_A2439_v1.md#failure-at-a-factor), the conjugacy classes off one are infinite by simplicity and the trivial center, so the square summable central coefficients vanish off one.
In this model \(w\) has trace zero.
Its two spectral projections have equal trace one half and are equivalent by finite factor comparison.
A partial isometry exchanging the two ranges in one direction, added to its adjoint, gives a unitary \(z\) exchanging them and hence satisfying (5).
This tuple generates the factor already on the group letters.

### Passing to two letters

Set \(d=l+6\), using five more letters
\[
                          y_1,\ y_2,\ h,\ a,\ b .
\]
For \(q=864(2d+5)\) use the rational star surjection
\[
             \varphi:\mathbb QF_2\longrightarrow M_q(\mathbb QF_d)
\]
of [C2428](Yin_C_A2428_v1.md#a-uniform-quotient-with-matrix-units) factoring through \(\mathbb Q\Gamma\).
Take finitely many two-sided ideal generators for its kernel.
Adjoin lifts of the left sides in (5) placed in the first matrix corner.
Clear denominators separately to get the integral list \(b_i\) and its square sum \(H\).
In a unitary solution to \(H=0\) each summand vanishes and hence the star representation factors through \(\varphi\).
This gives the three group identities.
The first corner is nonzero in a nonzero unital representation because the diagonal matrix units are equivalent and sum to one.
There (5) holds.
Conversely apply the substitution to the factor model of (5), using identities for the five extra letters.
The resulting tuple generates the full matrix amplification of the factor by surjectivity.
This proves (2).

If the trace infimum in (1) were zero, unitary matrix pairs with traces tending to zero on \(H\) would give a solution to \(H=0\) in a tracial matrix ultraproduct.
Indeed each summand is the squared tracial norm of the corresponding word polynomial upon taking traces, and all these operators are uniformly bounded.
The first corner contradiction above applies.
Thus the trace has a positive lower bound.
The uniform upper norm bound \(M=\sum_i\|b_i\|_{\ell^1(F_2)}^2\) gives
\[
                             \tau(H)\le M\operatorname{rk}(H)
\]
in all matrix pairs, proving (1) after decreasing the common constant.

### Description of the three faces

Use [C2429](Yin_C_A2429_v1.md#faces-at-the-limit) with the map \(\varphi\), initially imposing only its kernel.
In trace coordinates this means vanishing of the trace of the sum of the kernel squares.
In rank and joint coordinates use rank zero of that sum.
The affine identifications read blocks as matrices and use normalized matrix amplification, with inverse given by first corners.
They preserve the relation for actual pairs and commute with both projections.

Adjoining the remaining equations defining \(H\) restricts the resulting spaces on the \(d\) letters precisely by (5).
For a trace require the equations in its tracial representation, and for ranks and pairs require rank zero for their left sides.
In fact the rank of a sum of squares is bounded below by the maximum of the individual ranks of the unsquared terms and above by their sum.
These statements follow from the common kernel and persist in the closures.
A first-corner entry from the list has rank the corresponding original rank divided by \(q\), before the harmless nonzero scalar change.
The normalized trace also divides that corner square trace by \(q\).
Thus the identifications restrict as claimed.
The faces in (3) are exposed by the respective negative coordinates.
They are separated from the matrix closures by (1).
The projection to ranks is onto \(E_F\) by definition, which is a face also of \(P(kF_2)\) by [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits).
For the projection to traces use domination \(r_\tau\le r\) on every joint pair and the availability of the actual pair at every trace.
The exclusion of isolated extreme ranks follows from C2424 since all those isolated ranks are actual matrix ranks, and any positive finite module weight forces a component of that form in the face.
In more detail, the weight gives a module rank component by [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices), necessarily in the face and isolated among extreme points of the entire rank space.

To define (4) apply these inverse identifications, then restrict to \(y_1,y_2\).
Every actual unitary pair can be placed in a tensor factor beside the fixed model of (5), using the identity for the other three letters and the product trace.
Thus all three maps are onto by compactness, including for joint limits.
This also verifies compatibility and preservation of actual pairs.

In any pair satisfying the rank conditions (5) its trace satisfies the equations by domination.
In the tracial representation the algebra generated by the \(g_i,z\) has no matrix summand by impossibility in matrices.
It is diffuse by the minimal projection argument in [C2419](Yin_C_A2419_v1.md#the-simultaneous-kernel).
Any larger generated tracial algebra is also diffuse, since a matrix summand would give a unital normal finite dimensional representation of this diffuse algebra, which would then have a matrix summand by the weakly closed ideal description.

Apply [C2437](Yin_C_A2437_v1.md#relative-density-criteria) with the first \(d-1\) observations fixed and only \(b\) free.
The preceding diffuseness gives density of extensions having a factor trace and an extreme rank.
These extensions stay in the indicated face and have the same pair on \(y_1,y_2\).
Transporting by matrix amplification gives the density assertion in each joint fiber.
The trace is still factorial and extreme, and the rank is extreme in \(P(kF_2)\) by the facial statements.
Every rank in \(E_F\) can be treated by taking any accompanying trace and projecting these approximations.
Every trace in \(E_T\) can be treated by starting with its actual pair.
This proves the other two density assertions.

### Four extreme pairs over every prescribed pair

Fix **any** \((\sigma,s)\in K\) for the observation on \(y_1,y_2\).
Use models converging to the pair along an ultrafilter with an auxiliary integer tending to infinity as in C2422.
Put each in a tensor product beside the fixed model of (5), as above.
Write \(M_j\) for these product algebras.
Take \(N_j\) to be the tracial free product of \(M_j\) with the algebra of one projection \(p_j\) of trace \(1/2\), and set \(h_j=1-2p_j\).
These \(N_j\) are \(\mathrm{II}_1\) factors by [the free projection argument in C2419](Yin_C_A2419_v1.md#from-a-diffuse-algebra-to-a-factor), since \(M_j\) contains the diffuse group factor unitally.

In the tracial ultraproduct of the \(N_j\), the common commutant of the group letters and \(h=[h_j]\) is scalar.
Indeed the fixed group letters generate a diffuse algebra in the tracial product of the \(M_j\), and the [free projection case of C2435](Yin_C_A2435_v1.md#the-case-allowing-a-free-projection) applies at \(1/2\).
It follows that any further choice of \(a_j,b_j\) in these same factors gives a factorial limiting trace and an extreme limiting rank.
For the trace use the commutant and the diffuse subalgebra.
For the rank apply the [central projection test in C2437](Yin_C_A2437_v1.md#how-to-force-an-extreme-rank).
Every projection family commuting up to vanishing rank with the letters commutes with them in the tracial product and thus has limiting trace zero or one.

At each coordinate take the complex unital star algebra generated by all the letters already chosen.
It is generated by a finite list of bounded operators in a \(\mathrm{II}_1\) factor.
Apply [C977](Yin_C_A0977_v1.md#realization-in-a-factor), whose countable generation hypothesis therefore holds.
Choose the two following types of completion in that factor.

* Adjoin \(a_j,b_j\) realizing the greatest extension by two free units.
* Adjoin just \(a_j\) realizing the greatest extension by one free unit, and put \(b_j=1\).

For each type we can make \(a_j\) tend in norm to either \(1\) or \(-1\), and \(b_j\) tend to \(1\).
At a fixed coordinate and within a type the ranks of **all** matrices over the complex group algebra are the same for either sign, since they are computed by the same greatest rank over the unchanged coefficient algebra.
In the second type first substitute one for \(b_j\).
This gives equality also after restriction to \(k\).
The types have distinct ranks in the limit since \(b-1\) has rank one in the first type by the free Haar evaluation of C977 and zero in the second.
The two signs give distinct limiting traces and the limiting trace at each sign is independent of the type by norm convergence of these last letters.

Under the affine identifications we have four pairs in one fiber with both coordinates extreme.
Their opposite pairs have equal midpoint and give two distinct probabilities supported on extreme points with that barycenter.
Hence neither the fiber nor \(E_K\) is a Choquet simplex.
This obstruction applies also to nonmetrizable rank spaces, since a finite probability on extreme points is maximal in the Choquet order, as in the [four-point argument of C2424](Yin_C_A2424_v1.md#the-two-convex-geometries).

### The simplex conclusions

The trace space on the two letters is a metrizable Choquet simplex by [C849](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law).
Use the real and imaginary parts and impose the unitary identities, which persist throughout the support of the resolution.
Those identities define a face by the vanishing of the traces of squared errors.
The full rank space is a Choquet simplex by [Liu and Zhang, Theorem C](../literature/pdf/LZ26--arxiv-v1.pdf#page=2).
Closed faces are again Choquet simplices by the hereditary cone argument in C2424.
The trace and rank faces in (3) are nontrivial by (4).
We proved density of their extreme points, and the rank coordinates are countable for countable \(k\).
The metrizable cases therefore give Poulsen simplices by [Lindenstrauss, Olsen and Sternfeld, Theorem 2.3](../literature/pdf/LOS78--journal.pdf#page=6).

## Current assessment

[Selected decision](#decision-reviewed-integral-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:26 |
| status | open |
| reason | The uniform gap and the structure of the three faces and fibers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral positive witness, matrix trace and rank gaps, the three faces, simultaneous projections and the geometry of every joint fiber. |
| argument | [Argument](#argument) | The anticommutator, rational presentation, extremality in fixed fibers and the four combinations using the same enlargements. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factorial resolution for the trace simplex. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Norm dense realizations of one and two greatest free extensions in each fixed factor. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Positive finite weights give isolated extreme components. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Matrix summands and the free projection construction of a factor. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, rank faces and rank domination. |
| dependency | [C2424](Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Isolated extreme ranks and convex geometry in the two model classes. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Fixed rational matrix quotient with finite kernel list and triangle relations. |
| dependency | [C2429](Yin_C_A2429_v1.md#decision-reviewed-simultaneous-correction) | Face identifications after taking joint limits. |
| dependency | [C2435](Yin_C_A2435_v1.md#decision-reviewed-relative-projections) | Scalar commutant in the product against the added free projection. |
| dependency | [C2437](Yin_C_A2437_v1.md#decision-reviewed-density-in-fibers) | Relative density for diffuse fixed data and the central projection test. |
| dependency | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | The group factor test for an infinite simple group and comparison with the word example. |
| dependency | [SS26 U001](../audits/literature/SS26/Yin_U001.md#group-input) | Infinite finitely presented simple non-hyperlinear groups with involutions, [Theorem 1.4 in v2](../literature/pdf/SS26.pdf#page=4) and Appendix A. |
| dependency | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C, simplex property in the [checked scope](../audits/literature/LZ26/readme.md#yin). |
| dependency | [LOS78](../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 for the Poulsen identification. |
| support | [ALT26 U001](../audits/literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences) | Definition of hyperlinearity and tracial matrix ultraproducts. |
| support | [AP18](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 and [Proposition 2.4.15](../literature/pdf/AP18.pdf#page=46) on comparison and weakly closed ideals. |

### Decision reviewed-integral-gap

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:34 |
| status | proved |
| reason | I accept both strict gaps and the assertions about the three faces and every fiber. The bound is existential and the joint face uses the rank of the square sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral positive witness, matrix trace and rank gaps, the three faces, simultaneous projections and the geometry of every joint fiber. |
| argument | [Argument](#argument) | The anticommutator, rational presentation, extremality in fixed fibers and the four combinations using the same enlargements. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factorial resolution for the trace simplex. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Norm dense realizations of one and two greatest free extensions in each fixed factor. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Positive finite weights give isolated extreme components. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Matrix summands and the free projection construction of a factor. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, rank faces and rank domination. |
| dependency | [C2424](Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Isolated extreme ranks and convex geometry in the two model classes. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Fixed rational matrix quotient with finite kernel list and triangle relations. |
| dependency | [C2429](Yin_C_A2429_v1.md#decision-reviewed-simultaneous-correction) | Face identifications after taking joint limits. |
| dependency | [C2435](Yin_C_A2435_v1.md#decision-reviewed-relative-projections) | Scalar commutant in the product against the added free projection. |
| dependency | [C2437](Yin_C_A2437_v1.md#decision-reviewed-density-in-fibers) | Relative density for diffuse fixed data and the central projection test. |
| dependency | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | The group factor test for an infinite simple group and comparison with the word example. |
| dependency | [SS26 U001](../audits/literature/SS26/Yin_U001.md#group-input) | Infinite finitely presented simple non-hyperlinear groups with involutions, [Theorem 1.4 in v2](../literature/pdf/SS26.pdf#page=4) and Appendix A. |
| dependency | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C, simplex property in the [checked scope](../audits/literature/LZ26/readme.md#yin). |
| dependency | [LOS78](../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 for the Poulsen identification. |
| support | [ALT26 U001](../audits/literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences) | Definition of hyperlinearity and tracial matrix ultraproducts. |
| support | [AP18](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 and [Proposition 2.4.15](../literature/pdf/AP18.pdf#page=46) on comparison and weakly closed ideals. |
| review | [R2416](../audits/reviews/Yin_R_A2416_v1.md#finding) | Independent verification of the full Claim, including the group input, matrix obstruction and geometry after restriction. |
