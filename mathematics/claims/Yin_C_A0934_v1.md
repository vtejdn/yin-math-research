---
author: Yin
---

# Rank transport for affiliated cocycles through a quotient

A matrix over a crossed product has a canonical dimension for its kernel.
We change the coefficient representation and multiply each group operator by an affiliated unit satisfying the cocycle law.
Under the quotient hypothesis below it suffices to check rank preservation on the preimage of the identity.
There is no restriction on the growth of the units.

## Statement

### Reduction to a normal subgroup

Use exactly the coefficient data of [C933](Yin_C_A0933_v1.md#coefficients-and-cocycles) with group \(G\).
In particular \(M,N\) are von Neumann algebras with faithful normal tracial states, with trace-preserving actions \(\alpha,\beta\).
The source coefficient algebra \(B\subseteq L^0(M)\) is unital complex, star-regular, rank closed and invariant.
The map \(f:B\to L^0(N)\) is a unital complex algebra homomorphism preserving all matrix ranks.
Use \(c_g\in L^0(N)^\times\) with \(c_{gh}=c_g\beta_g(c_h)\) and \(c_g\beta_g(f(b))c_g^{-1}=f(\alpha_g(b))\).
Write \(\mathsf R(L)\) for preservation of all rectangular ranks by
\[
              \Phi_L:\quad b u_g\longmapsto f(b)c_g v_g,
                               \qquad g\in L,\quad b\in B,
\]
on \(S_L=B\rtimes_{\alpha,{\rm alg}}L\) in the two tracial crossed products for \(L\le G\).
All matrix traces are summed.
Use \(\mathsf F_a(H,L)\) for the corresponding agreement of conditional projections from C933 (2), \(a=0\) in the source and \(a=1\) for the image lattice.

Let \(D\lhd G\) and \(G/D\in\mathcal A\), the class in [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes).
It starts with the trivial group and takes the following operations on groups from earlier stages, allowing unions of stages at limit ordinals.

- Take a group acting on a nonempty set with stabilizers in the earlier class and with finite nonempty Følner sets for each finite list and tolerance.
- Take the fundamental group of a connected graph of groups with injective edge maps and vertices in the earlier class.
- Take group extensions with kernel and quotient in the earlier class.

Then
\[
                        \mathsf R(G)\iff\mathsf R(D).              \tag{1}
\]
When these hold, for every \(H\le G\),
\[
 \begin{split}
         \mathsf F_0(H,G)&\iff\mathsf F_0(H\cap D,D),\\
         \mathsf F_0(H,G)\ \text{and}\ \mathsf F_1(H,G)
                &\iff\mathsf F_0(H\cap D,D)\ \text{and}\
                                      \mathsf F_1(H\cap D,D).        \tag{2}
 \end{split}
\]
The first equivalence also holds independently of (1).
In particular for \(G\in\mathcal A\) the crossed product map always preserves ranks under the stated assumptions on \(f\) and \(c\), and both comparisons hold for all subgroups.
The unique rank-preserving algebra extension in [C933](Yin_C_A0933_v1.md#passage-to-the-completed-source) then applies through all the source relative inverses and the rank closure.

### Regular twists on arbitrary groups

Let \(\theta:G\to L^0(N)^\times\) be any representation of a discrete group.
Take \(D\lhd G\) with \(G/D\in\mathcal A\).
With an independent von Neumann algebra \(M\) carrying a faithful normal tracial state, consider
\[
 \operatorname{rk}\sum_{s\in S} A_s\otimes\theta(s)\otimes\lambda_s
       =\operatorname{rk}\sum_{s\in S} A_s\otimes\lambda_s .           \tag{3}
\]
Here \(S\) is finite, the \(A_s\) are rectangular matrices of one size over \(L^0(M)\), and \(\lambda_s\) are left regular operators.
Use the probability trace on \(N\).
For a fixed \(M\), the assertion for all lists and sizes on \(G\) is equivalent to that on \(D\).
In particular it holds for every \(M\) in each of the following situations.

- The representation factors through some quotient in \(\mathcal A\).
  This holds in particular if its image belongs as an abstract group to \(\mathcal A\), or if \(G\) itself belongs to \(\mathcal A\).
- On \(D\), a single similarity by an affiliated unit makes the image unitary.
- For \(N=M_d(\mathbb C)\), the restriction to \(D\) admits an invariant probability on the complete flags of \(\mathbb C^d\), under any of the sufficient hypotheses in [C931](Yin_C_A0931_v1.md#which-changes-of-coordinates-suffice) or otherwise.

The original group need not be sofic or torsion-free in any of these assertions.
For finite-dimensional \(\theta\), replacing its internal probability trace by the ordinary matrix trace multiplies the left rank by \(d\).
At \(M=\mathbb C\) this gives the rank identity of [Boschheidgen and Jaikin-Zapirain, Conjecture 2](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) in these cases.
No assertion about every finite-dimensional representation of every group is made.

## Argument

### Finite windows for the cocycle

Suppose \(G\) acts on a nonempty set \(X\) with the Følner property in the first operation, and \(\mathsf R(G_x)\) holds at each stabilizer.
We prove \(\mathsf R(G)\).
Given a matrix \(Y=\sum_{s\in S} b_s u_s\) over \(S_G\), include the identity in \(S\).
Fix a stabilizer \(K\), representatives \(g_h\in h\) for the left cosets \(h\in G/K\) and a finite nonempty window \(F\) of those cosets.
Let \(Y_F\) have input coordinates indexed by \(F\), output coordinates indexed by \(S F\), and put the block
\[
                         u_{g_{s h}}^{-1} b_s u_s u_{g_h}
\]
in position \((s h,h)\), summing contributions to the same block.
Each block is over \(S_K\).
Use the analogous window for the target with its own group unitaries.

For either ambient algebra the corresponding rank satisfies
\[
          |F|\,\operatorname{rk} Y
               \le\operatorname{rk}Y_F
               \le |S F|\,\operatorname{rk}Y .                      \tag{4}
\]
Indeed for bounded coefficients use the right module decomposition in [C421](Yin_C_A0421_v1.md#amenable-actions-with-operator-coefficients).
The matrix is the restriction to the sum of the \(u_{g_h}L^2(M[K])\) input spaces, with output in the corresponding sum over \(S F\).
Each diagonal block of a compressed global support contributes the original trace by testing on \(u_{g_h}\), a right translate of the trace vector.
The compression of the global kernel projection to \(F\) dominates the window kernel projection since it acts identically on the latter's image.
This proves the lower rank bound by subtraction from the input size.
Compression of the global range projection to \(S F\) dominates the range projection of the restriction, giving the other bound.
These are compressions of right \(M[K]\)-module maps, with block trace given by the trace vector on each copy.
Use the same argument over \(N\) in the target.
For affiliated coefficients truncate their moduli to bounded intervals by cutting off the upper tails.
At each fixed \(F\) all sums, conjugations and finite window blocks converge in rank by subadditivity and invariance under unit factors.
The inequalities therefore pass to the limits.
This requires no uniform operator norm estimate as \(F\) varies.

Now put \(z_g=c_g v_g\) and \(d_h=v_{g_h}^{-1}z_{g_h}=\beta_{g_h}^{-1}(c_{g_h})\).
These are affiliated units and \(d_h\in L^0(N)\).
The target block multiplied on the right by \(d_h\) is
\[
 \begin{split}
     v_{g_{sh}}^{-1} f(b_s) z_s v_{g_h} d_h
         &= v_{g_{sh}}^{-1} f(b_s) z_s z_{g_h}\\
         &= d_{sh}\,\Phi_K\!\left(u_{g_{sh}}^{-1}b_s u_s u_{g_h}\right).
 \end{split}
\]
The factors act diagonally on the coefficient sizes.
Thus the two windows have equal ranks by \(\mathsf R(K)\) and multiplication by the two invertible diagonal matrices on the windows.
For any tolerance there is a window with \(|SF|/|F|\) within that tolerance of one.
Indeed choose a finite Følner set in \(X\) and keep an orbit on which the sum of the relative translation errors is no greater than the original ratio, identifying the orbit with \(G/K\).
The stabilizer can vary.
Equation (4) now compares the two global ranks in both directions with a factor tending to one.
This proves the assertion for the action.

### Induction on the quotient

Use induction on the stages defining \(\mathcal A\), simultaneously for all the coefficient data.
The [subgroup argument of C411](Yin_C_A0411_v1.md#passage-through-the-quotient-hierarchy) makes each stage subgroup closed.
For every quotient the first line of (2) is already [C421, comparison 1](Yin_C_A0421_v1.md#two-comparisons), since it uses only the source.
Rank preservation restricts to subgroups by C933.
At the trivial quotient all statements hold.
At a limit stage use the stage containing the particular quotient.

At a successor stage prove first the implication from right to left in (1), using (2) only from earlier stages.
For a quotient acting with the Følner property, pull the action back to \(G\).
Each stabilizer contains \(D\) with quotient at an earlier stage.
Induction gives its rank assertion, so the window proof applies.
For a graph quotient, pull back its action on the [Bass–Serre tree](Yin_C_A0399_v3.md#classes-and-tree-actions).
Each vertex stabilizer \(G_x\) contains \(D\) with quotient at an earlier stage.
Each incident edge stabilizer \(G_e\) also contains \(D\).
By induction \(\mathsf R(G_x)\) holds and the two comparisons for \(G_e\le G_x\) start at the identity comparison \(D\le D\).
Thus the [graph theorem of C933](Yin_C_A0933_v1.md#a-graph-and-its-incidences) gives \(\mathsf R(G)\).
For an extension of earlier groups apply rank transport first from \(D\) to the preimage of the normal subgroup in the quotient and then from that preimage to \(G\).

It remains to pass the second line of (2) from the kernel to the group **at this same stage**.
Assume its right side and \(\mathsf R(D)\).
Take the fold \(r:\Omega=*_{H,\,j\ge1}G_j\to G\) as in C933 and set
\[
                         D'=r^{-1}(D).
\]
On the tree of the ray of copies, each vertex stabilizer of \(D'\) is a conjugate of a copy of \(D\), since \(D\) is normal.
At each incidence, simultaneous conjugation brings the two stabilizers to \(H\cap D\le D\) in the indicated copy.
The actions and cocycle are pulled back by \(r\), so the conjugation verification of [C933](Yin_C_A0933_v1.md#passage-to-the-completed-source) applies even though the conjugating element can be outside \(D'\).
The required maps and comparisons transfer on the stabilizers alone.
Consequently (3) of C933 gives \(\mathsf R(D')\).
Since \(\Omega/D'\cong G/D\), apply (1) **just proved for all data at this stage** to get \(\mathsf R(\Omega)\).
By source comparison we have \(\mathsf F_0(H,G)\), and \(\mathsf R(G)\) is known.
The [fold test of C933](Yin_C_A0933_v1.md#copies-over-a-subgroup) now gives \(\mathsf F_1(H,G)\).
This order does not use a target comparison on the current quotient before it is proved.

For the converse apply the forward assertion to \(H\) with normal and tested subgroup \(H\cap D\), using the identity comparison there.
Indeed \(H/(H\cap D)\) is a subgroup of \(G/D\), and rank preservation restricts.
By transitivity with the comparisons for \(H\le G\) we get both comparisons for \(H\cap D\le G\).
Restrict the equality of maximal values on the same inputs to the intermediate lattices at \(D\), using [C933 (6)](Yin_C_A0933_v1.md#comparing-the-values).
This gives the other implication in (2) and completes the induction.

### Twisted group operators

In (1) take trivial actions on \(M\) and on the target coefficient algebra \(M\bar\otimes N\), with \(B=L^0(M)\), \(f(b)=b\otimes I\) and \(c_g=I\otimes\theta(g)\).
The embedding preserves ranks by spectral calculus and the product trace.
The canonical crossed products are the ordinary products with the group algebra in the tracial representation.
This proves the equivalence in (3).
For a representation factoring through a quotient as stated, use the kernel of that quotient.
The restricted twist is trivial.
One can also take \(D\) trivial when \(G\in\mathcal A\).

For a unitary restriction, the two squared moduli have identical traces of all powers for bounded coefficients.
In fact the group trace removes every term except identity degree, on which the product of the internal unitaries and their adjoints equals the identity.
Compact spectral support gives equality of the singular laws, hence ranks.
Pass to arbitrary affiliated coefficients by the same rank truncation as in (4).
An affiliated similarity preserves ranks on the two matrix sizes by multiplying with copies of the unit and its inverse.
Finally the [complete flag comparison of C931](Yin_C_A0931_v1.md#a-compact-test) gives the finite-dimensional case on \(D\) in exactly this coefficient generality.
This proves all the stated applications.

## Current assessment

[Selected decision](#decision-reviewed-quotient-cocycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:21 |
| status | open |
| reason | Test whether the obstruction to rank transport for a cocycle can always be confined to a fixed normal subgroup under the operations of the quotient class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both directions in the rank and filtration comparisons, all coefficients and cocycles as specified, rank closure and the three applications to regular twists. |
| argument | [Argument](#argument) | Truncation on fixed coset windows, diagonal changes on the two windows, induction using the previous target comparisons, and the same-stage rank comparison on the fold. |
| dependency | [C933](Yin_C_A0933_v1.md#statement) | Rank extension, conjugations, incidence theorem, equality of maxima and the equivalence for countably many copies. |
| dependency | [C421](Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Original source comparison for these coefficients, tracial models and the bounded coset decomposition. |
| dependency | [C411](Yin_C_A0411_v1.md#passage-through-the-quotient-hierarchy) | Definition of the quotient class and closure of every stage under subgroups. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree actions, graph presentations and incidence identifications. |
| dependency | [C931](Yin_C_A0931_v1.md#decision-reviewed-flag-variation) | The invariant flag hypothesis on the normal subgroup with arbitrary independent coefficients. |
| support | [BJZ24](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) | Conjecture 2 on p. 1 with the internal matrix trace summed. |

### Decision reviewed-quotient-cocycles

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:25 |
| status | proved |
| reason | The coset equations agree by invertible changes on each window. Proving rank transport before comparing the two filtrations at the same stage allows the new rank result on the fold, without circularity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both directions in the rank and filtration comparisons, all coefficients and cocycles as specified, rank closure and the three applications to regular twists. |
| argument | [Argument](#argument) | Truncation on fixed coset windows, diagonal changes on the two windows, induction using the previous target comparisons, and the same-stage rank comparison on the fold. |
| dependency | [C933](Yin_C_A0933_v1.md#statement) | Rank extension, conjugations, incidence theorem, equality of maxima and the equivalence for countably many copies. |
| dependency | [C421](Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Original source comparison for these coefficients, tracial models and the bounded coset decomposition. |
| dependency | [C411](Yin_C_A0411_v1.md#passage-through-the-quotient-hierarchy) | Definition of the quotient class and closure of every stage under subgroups. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree actions, graph presentations and incidence identifications. |
| dependency | [C931](Yin_C_A0931_v1.md#decision-reviewed-flag-variation) | The invariant flag hypothesis on the normal subgroup with arbitrary independent coefficients. |
| support | [BJZ24](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) | Conjecture 2 on p. 1 with the internal matrix trace summed. |
| review | [R892](../audits/reviews/Yin_R_A0892_v1.md#finding) | Whole quotient argument with the graph and fold inputs, both equivalences, trace normalization and all three applications. Uniqueness at rank completion means uniqueness among rank-preserving algebra maps. |
