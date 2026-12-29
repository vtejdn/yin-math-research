---
author: Yin
---

# Every metrizable Choquet simplex as the same exposed face for two unitaries

On 29 December 2026 UTC I tested the small-weight realization of [C2455](Yin_C_A2455_v1.md#statement) against the two-generator comparison of [C2446](Yin_C_A2446_v1.md#statement), on [S116](../strategies/Yin_S_A0116.md#route) for the [realization milestone in A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones).
One list of integral relations can force trace and rank to determine each other even on the joint closure of finite matrix data.
The algebraic images can be simple while containing an explicit element without an inner inverse.

## Statement

### Compatible exposed faces

Let \(K\) be any nonempty metrizable Choquet simplex and let \(F_2\) be free on \(s,t\).
There is a countable list \(h_i\in\mathbb Z F_2\), including
\[
                            s^2-1,\qquad t^3-1,\qquad (st)^{1225}-1 ,
 \tag{1}
\]
having the following simultaneous properties.
Take any subfield \(k\subseteq\mathbb C\) closed under conjugation.
Write \(P\) for the normalized Sylvester rank space of \(kF_2\) and \(T\) for the tracial state space of \(C^*(F_2)\).
Use either joint closure \(J\) of [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits), taking word traces and ranks of all matrices over \(kF_2\) on unitary pairs in arbitrary finite tracial models or only in finite unitary matrices.
The following are proper exposed faces in their indicated compact convex spaces:
\[
 \begin{split}
 P_0&=\{r\in P:r(h_i)=0\ \forall i\},\\
 T_0&=\{\tau\in T:\tau(h_i^*h_i)=0\ \forall i\},\\
 J_0&=\{(\tau,r)\in J:r(h_i)=0\ \forall i\}.
 \end{split}
 \tag{2}
\]
Both projections from \(J_0\) are affine homeomorphisms onto \(T_0,P_0\), respectively.
These three faces are affinely homeomorphic to \(K\).
The resulting map \(T_0\to P_0\) is exactly \(\tau\mapsto r_\tau\) on \(kF_2\), with ranks of support projections in the tracial representation.
The joint face is the same in both classes.
The identifications commute with coefficient restrictions.
Each pair on the face is a sequential limit of finite matrices satisfying (1) exactly, with one sequence working over all the fields.
No nonzero finite dimensional unitary pair satisfies all \(h_i=0\).

### The quotient algebras and number of equations

The full universal \(C^*\)-algebra of these equations on two unitaries is simple and approximately finite dimensional.
The algebraic quotient \(B_k=kF_2/(h_i:i\ge1)\) embeds in it as a simple ring, dense for \(k=\mathbb C\).
Here the quotient ideal is two-sided.
An element of \(B_{\mathbb Q}\) has **no inner inverse even in the operator completion**, so none of \(B_k\) is von Neumann regular.
All ranks on \(B_k\) are faithful.
Each extreme trace in (2) generates a hyperfinite \(\mathrm{II}_1\) factor.

For the purely algebraic realization there is also a simple quotient of the single integral group ring
\[
          \mathbb Z\Gamma,\qquad
          \Gamma=\langle s,t:s^2=t^3=(st)^{1225}=1\rangle,
\]
whose space of ranks is \(K\).
This last assertion does not require the quotient to carry a compatible involution.

There exist metrizable Choquet simplices for which no finite list of integral equations suffices for (2).
For the first line alone over \(k=\mathbb C\), the impossibility for some simplices persists even with arbitrary complex coefficients in a finite list.

## Argument

### Passing to two letters

Use [C2455](Yin_C_A2455_v1.md#a-single-diagram-over-every-field) in its sequential case to get simple \(R_k\) with common diagonal block maps and permutations.
Let \(A\) be the completion of \(R_{\mathbb C}\).
The rational algebra \(R_{\mathbb Q}\) has a sequence \(a_i\) of orthogonal generators.
At each finite stage take signed permutations in each block.
Changing the sign in one position only and subtracting from one gives twice the corresponding diagonal unit.
Using permutations gives all matrix units.
List generators from all stages and insert \(-1\) at every even index.
They generate \(R_k\) over \(k\) by the same formulas and generate \(A\) as a \(C^*\)-algebra.

Put \(q=864\cdot13\), \(\lambda=3/5\) and \(U=\bigotimes_{i\ge1}M_q(\mathbb C)\).
In \(D=U\otimes A\), with spatial norms, take the unitaries \(S,T\) and the auxiliary unmarked flip \(S^0\) of [C2444, unitary case](Yin_C_A2444_v1.md#unitary-data-and-the-tracial-faces) for these \(a_i\).
Write \(B_k\) temporarily for the algebraic image of \(kF_2\) by this pair.
Recall the following facts of the construction and [C2446](Yin_C_A2446_v1.md#bounded-representations-of-the-algebraic-image).

* Equation (1) holds, \(S,T\) generate \(D\) in norm, and every prefix matrix unit, coefficient \(a_i\), and tail flip or rotation repeated on the preceding prefixes is a rational polynomial in \(S,T\).
  In particular \(B_k\) contains each prefix algebra \(M_{q^m}(R_k)\).
* In the representation on strings eventually equal to the fixed letter \(c\), every word is a row and column finite matrix with entries in \(R_{\mathbb Q}\).
  The truncation \(S^{(m)}\) setting the terminal rotations and flips to one after \(m\ge1\) steps belongs to \(M_{q^m}(R_{\mathbb Q})\), satisfies (1) with \(T\), and
  \[
     \|S-S^{(m)}\|\le 2\lambda^m,\qquad
                  (S-S^{(m)})(1-D_m)=0 ,
   \tag{3}
  \]
  where \(D_m\) projects onto prefixes of length \(m\) omitting \(c\).
  Its normalized matrix rank is \(\theta^m\) for \(\theta=(q-1)/q\).

These statements apply also with the present coefficient relations.
Indeed they follow from the free case of C2446 by the map taking the countable free unitaries to \(a_i\).
In the string representation, entries are obtained by compression between fixed basis vectors followed by the coefficient representation.
Thus the finite support of each row and column is retained.
Use a faithful representation of \(A\) in this model, so matrix equalities can be read on entries.

Let \(h_i\) enumerate all integral elements in the kernel.
On any finite list of words, the equations for an element in the kernel are linear with rational coefficients.
In fact \(k\otimes_{\mathbb Q}R_{\mathbb Q}\to R_k\) is an isomorphism by the common finite stages, so one can expand every matrix entry in a fixed rational vector space basis.
There are finitely many unknowns on the given list, so finitely many rows of this system span the rest over \(\mathbb Q\).
A basis of solutions can be taken rational and then scaled to be integral.
Thus the kernel over every \(k\) is the linear span of the \(h_i\) and \(B_k\) is the stated quotient.

### Two simple algebras

A nonzero ideal in \(B_k\) contains a matrix with a nonzero entry between two eventually constant strings.
We justify the compression of this entry to a constant coefficient by following finitely many paths through a word.

Start on the given infinite column string and apply successively the finitely many factors of each word, from right to left, using \(S^{-1}=S,\ T^{-1}=T^2\).
At each step only finitely many strings occur.
Choose \(m\) beyond all their nonconstant parts, including the indicated endpoints.
For each such input string, \(T\) acts at the first site only, and the column of \(S\) has stabilized once the prefix has met \(c\), by [the constant-column construction](Yin_C_A2446_v1.md#bounded-representations-of-the-algebraic-image).
Thus on every continuation of its prefix of length \(m\) the same coefficients and output prefixes occur, with the remaining tail unchanged.
Induction on the factors now gives the original nonzero entry as a constant tail coefficient in the compressed matrix at depth \(m\).
Using prefix matrix units on both sides and summing the diagonal copies puts that nonzero element of \(R_k\) in the ideal.
Simplicity of \(R_k\) forces the unit.

The following argument identifies the full universal norm.
Every unital complex star representation of \(B_{\mathbb C}\) by bounded operators is contractive on each prefix algebra \(M_{q^m}(R_{\mathbb C})\), since that algebra is a directed union of finite dimensional star algebras with the given matrix norms.
Moreover the first estimate in (3) holds after such a representation.
Indeed the tail recursion of [C2444 (6)](Yin_C_A2444_v1.md#convergence-in-operator-norm) is algebraic in the recovered matrix units, the coefficient unitaries and the tail unitaries.
At each step the largest change of the terminal arguments is multiplied by \(\lambda\) in norm, by the block rotation formula.
Start with differences of unitaries of norm at most two and use \(m\) steps.
Hence for every polynomial the represented finite truncations converge to its image.
Contractivity follows, proving that \(D\) is the full universal algebra.
The prefix algebras contain matrix units of unbounded sizes sharing the same unit, excluding finite dimensional solutions.
The direct limit of their finite dimensional stages is dense in \(D\).
Any proper closed ideal has quotient injective on the dense simple \(B_{\mathbb C}\), hence isometric on the finite stages and so on \(D\).
This proves simplicity.

### An explicit failure of regularity

Take \(X=S-S^0\).
At tail \(i\) put \(X_i=S_i-S_i^0\) as in C2444 (6), so \(X_0=X\).
Each \(X_i\) is selfadjoint.
Among the diagonal blocks of \(X_i^*X_i\) with respect to the \(q\) positions there are
\[
           \lambda^2(a_{i+1}-1)^*(a_{i+1}-1),\qquad
           \lambda^2 X_{i+1}^*X_{i+1}.
 \tag{4}
\]
To see this directly, the difference of the flips has the same weighted permutation pattern as each flip, with differences of the weights.
Its square in the form \(X_i^*X_i\) is diagonal in the outer blocks.
Use the weight \(V_2\) of [C2444](Yin_C_A2444_v1.md#changing-two-coefficient-slots).
In each variable pair its difference has off-diagonal entries \(D-D'\) and \(-(D-D')^*\).
The difference \(D-D'\) of the two rotations \(R_*(y)\) in turn has off-diagonal entries \(\lambda(y-y')\) and \(-\lambda(y-y')^*\) repeated on scalar coordinates.
This proves the diagonal decomposition in that weight and (4) from the first two slots.
The relevant positions therefore reduce the positive operator.

Iterating the second slot and then taking the first one gives a nonzero subspace on which \(X^*X\) is \(4\lambda^{2m}\) times the identity for every even \(m\ge2\), because \(a_m=-1\).
Thus the positive spectrum accumulates at zero.
If \(XYX=X\) for a bounded \(Y\), then \(XY\) is an idempotent with exactly the range of \(X\).
That range would be closed, contradicting this spectrum by the lower bound for \(X\) on the orthogonal complement of its kernel.
This proves the claimed nonregularity.

### The three faces

The rank condition in (2) is precisely factorization through \(B_k\), by subadditivity and the product bound.
The trace condition is precisely factorization through \(D\), by taking the tracial representation with faithful trace on its image.
Restriction to \(A\) identifies the traces of \(D\) with \(K\), by (1) of C2455 and uniqueness of normalized matrix trace on each prefix.
Restriction to \(R_k\) is an affine homeomorphism of the ranks of \(B_k\) onto \(P(R_k)\).
Here are the details.

For any rank on \(B_k\) its value at a matrix \(L(S,T)\) of group polynomials differs from its value at \(L(S^{(m)},T)\) by at most
\[
                              C_L\theta^m .
 \tag{5}
\]
Indeed \(D_m\) has this normalized rank \(\theta^m\) by the prefix matrix units.
Use the second identity of (3) and telescope the words, taking \(C_L\) to count the occurrences of \(S\) in all entries after replacing inverse letters by powers.
Subadditivity applies also to the sum of the single-entry error matrices.
The truncated value is the rank over \(R_k\) of the unfolded matrix divided by \(q^m\), by the matrix unit calculation of [C2428](Yin_C_A2428_v1.md#faces).
This proves uniqueness.
Every rank of \(R_k\) extends because it is the restriction of a trace rank by C2455, and that trace extends to \(D\).
The inverse is continuous by (5), or by compactness.
Every normalized rank on a simple unital ring is faithful since its scalar kernel is a proper two-sided ideal.

For a pair in \(J_0\), [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) gives \(r_\tau\le r\) on all matrices.
Hence the trace factors through \(D\), and both ranks descend to \(B_k\).
On any idempotent \(p\) of \(R_k\), comparison also at \(1-p\) forces equality at \(p\).
Thus the ranks coincide on the finite stages and then on \(B_k\) by uniqueness.
This excludes any additional pairs on the face even in the larger closure.

Conversely fix a trace on \(D\).
For each \(m\) place \(S^{(m)},T\) in one finite prefix stage with a finite dimensional coefficient stage containing \(a_1,\ldots,a_m\).
Approximate the trace's probability weights on the blocks by weights from a unital finite dimensional matrix representation, with sum of absolute errors below \(1/m\).
This is possible by repeating blocks with multiplicities proportional up to rounding to the desired weights divided by the block sizes.
The resulting pair satisfies (1) exactly.
For a word the weight error in normalized trace is at most \(1/m\).
For any fixed \(p\)-by-\(n\) group polynomial matrix the rank error from weights alone is at most \(\min(p,n)/m\).
Both statements follow by computing in the blocks.
By (3) the trace values at truncations converge to those of the given trace, and by (5) the ranks converge to the corresponding ranks.
No enumeration of the coefficient field is needed.
This proves membership in the finite matrix closure by one sequence for each point.
It proves as well the agreement across coefficient restrictions.

Consequently (2) gives the claimed homeomorphisms by compactness, including both projections of \(J_0\).
The trivial unitary pair ensures properness.
Positive summable coefficients expose the faces by summing the rank tests, or the trace tests divided by \(1+\|h_i\|_1^2\), where the norm denotes the sum of absolute coefficients.
These sums converge uniformly and vanish precisely on the required faces.
An extreme trace of the face is extreme globally, hence factorial.
In the tracial representation the increasing sequence of finite dimensional algebras generates the von Neumann algebra, so it is hyperfinite, and the unital matrix units of unbounded sizes exclude a finite type I factor.

For the bare integral assertion take \(R_{\mathbb Q}\), countable even as a ring, and apply [C2441](Yin_C_A2441_v1.md#ideals-and-ranks) over \(\mathbb Z\).
That construction preserves simplicity and extends every rank uniquely with the stated topology.

### Why one cannot always use a finite list

There are uncountably many affine homeomorphism types of metrizable Choquet simplices.
For each infinite subset of \(\{3,4,\ldots\}\), take the disjoint sum of one compact star graph with \(n\) closed arms for each included \(n\), and adjoin a point at infinity.
This space is compact metrizable, for example by scaling the \(j\)-th graph to diameter at most \(1/j\), giving its points distance \(1/j\) from infinity and using the sum of distances to infinity between graphs.
Its nonsingleton connected components are the graphs, each clopen, and the number of components on removing a central vertex from its graph reads the corresponding \(n\).
Thus the spaces are pairwise nonhomeomorphic.
Take their Radon probability spaces.
These are Choquet simplices by the positive measure cone and Jordan decomposition, and are metrizable by testing on a countable dense list of continuous functions, obtained by finite graph approximations and rational piecewise linear interpolation on the arms.
Their extreme points are exactly the point masses, since a probability with two distinct support points splits over a Borel set of intermediate mass.
The point masses recover the compact space homeomorphically.

There are only countably many finite lists of integral equations.
Even for complex coefficients and the rank line of (2), only countably many types arise from finite lists.
Fix the finite words used in such a list.
The tuple of coefficients has a prime ideal of rational polynomial relations, with only countably many possible ideals by finite generation of ideals in polynomial rings over \(\mathbb Q\).
Tuples with the same ideal give an isomorphism of their generated fields taking each coefficient to its counterpart.
It extends to an automorphism of \(\mathbb C\) by matching transcendence bases over the countable generated fields and extending to algebraic closures.
Both bases have cardinality that of the continuum by counting rational expressions and their algebraic extensions.
The automorphism acts on the complex group ring, giving affine homeomorphisms on the corresponding rank faces by substitution.
The rank line uses no adjoint requirement on this automorphism.
This proves the finite-list limitation.

## Current assessment

[Selected decision](#decision-reviewed-compatible-exposed-faces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:13 |
| status | open |
| reason | The simultaneous exposed faces and quotient comparisons await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common exposed face in all the indicated classes, the quotient algebras and necessity of infinite lists for some simplices. |
| argument | [Argument](#argument) | Construction, rings, universal norm, failure of regularity, limits, simplicity and count of types. |
| dependency | [C2455](Yin_C_A2455_v1.md#decision-reviewed-simultaneous-realization) | Sequential common realization, elementary block maps, simplicity and the comparison of ranks and traces. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, actual pairs and lower bound by the trace rank. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Block rank transfer through full matrix units. |
| dependency | [C2441](Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Integral quotient preserving simplicity and all ranks. |
| dependency | [C2444](Yin_C_A2444_v1.md#decision-reviewed-one-square) | Unitary recursion with geometric norm contraction, rational extraction and generation. |
| dependency | [C2446](Yin_C_A2446_v1.md#decision-reviewed-simultaneous-compression) | Finite prefix stabilization and bounds for the free construction before imposing the coefficient relations. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Sections VIII.1–5 on spectra, bounded operators, closed range and representations. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Tracial representations and factor terminology. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Radon probabilities as states. |

### Decision reviewed-compatible-exposed-faces

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:23 |
| status | proved |
| reason | I accept the proof that a single countable list of integral equations realizes any nonempty metrizable Choquet simplex simultaneously in the indicated spaces. The two projections agree with the trace rank correspondence. The construction separates approximation from exact finite solvability, and the counting argument allows complex coefficients only for the assertion about ranks alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common exposed face in all the indicated classes, the quotient algebras and necessity of infinite lists for some simplices. |
| argument | [Argument](#argument) | Construction, rings, universal norm, failure of regularity, limits, simplicity and count of types. |
| dependency | [C2455](Yin_C_A2455_v1.md#decision-reviewed-simultaneous-realization) | Sequential common realization, elementary block maps, simplicity and the comparison of ranks and traces. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Joint closures, actual pairs and lower bound by the trace rank. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Block rank transfer through full matrix units. |
| dependency | [C2441](Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Integral quotient preserving simplicity and all ranks. |
| dependency | [C2444](Yin_C_A2444_v1.md#decision-reviewed-one-square) | Unitary recursion with geometric norm contraction, rational extraction and generation. |
| dependency | [C2446](Yin_C_A2446_v1.md#decision-reviewed-simultaneous-compression) | Finite prefix stabilization and bounds for the free construction before imposing the coefficient relations. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Sections VIII.1–5 on spectra, bounded operators, closed range and representations. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Tracial representations and factor terminology. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=322) | Radon probabilities as states. |
| review | [R2429](../audits/reviews/Yin_R_A2429_v1.md#finding) | Independent review of the entire proof including the coefficient diagram, the two distinct estimates, nonregularity, the projections, approximation and the limits on finite lists. |
