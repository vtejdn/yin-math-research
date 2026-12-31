---
author: Yin
---

# Two possible certificates for a rank drop and an obstruction from free generators

I continued A0006 v2 on S49 on 31 December 2026 UTC.
The one additional inverse in [C2731](Yin_C_A2731_v1.md#the-remaining-test) could be avoided if the singular limiting matrix had a kernel column or a factorization of smaller size over the expressions already controlled there.
These two certificates have different scopes.
Even with a closed range at the limit the first can fail for a row of two terms per entry.
Compare the group-ring column criterion in [C161](Yin_C_A0161_v1.md#statement).

## Statement

### Conditional consequences for the positive matrix

Take the setting of C2731, including the fixed group \(U\), regular probability trace summed over matrix diagonals, and convergence by eventual agreement on each word test.
Use the ring \(S\) of limiting values of scalar expressions in the marked letters built using rational constants, blocks, arithmetic, adjoints and square inversions with common operator norm bounds on the inverses along the sequence and at the limit.
We allow discarding a finite initial segment.
Values are taken in the group von Neumann algebra of the limiting marking.

Assume the single-coordinate bound of C2731 (1) and failure of the uniform bound in A0006 on torsion-free groups.
Use the positive \(B\) of C2731 (3), writing
\[
                        B_\infty=\begin{pmatrix}a&b\\b^*&d\end{pmatrix}.
\]
The following also hold on every subsequence with a convergent enlargement by finitely many labels of \(U\), using its corresponding ring \(S\).

* No nonzero column over \(S\) lies in \(\ker B_\infty\), and no nonzero row over \(S\) annihilates it on the left.
  All three entries \(a,b,d\) are nonzero.
  In particular
  \[
                 aS\cap bS=0,\qquad b^*S\cap dS=0.                       \tag{1}
  \]
* For every \(h\ge1,\ l\ge0\), the inner rank over \(S\) of
  \[
                  B_\infty^{\oplus h}\oplus I_l
  \]
  is \(2h+l\), although the actual rank is \(h+l\).
  Inner rank means the least intermediate size in a rectangular factorization.

### A free augmentation ideal along a sequence

Now work without either conjectural hypothesis above.
Let \(F_r\) be free on \(u_1,\ldots,u_r\) for \(r\ge2\).
Use any sequence of torsion-free amenable marked groups on \(r\) generators converging to this free marking.
One can take torsion-free nilpotent groups, represented by tuples in \(U\).
Use the same definition of \(S\) with these generators and even allow complex constants, keeping each expression fixed along the sequence.

Augmentation on \(\mathbb C F_r\), sending all generators to one, extends to a homomorphism \(\epsilon:S\to\mathbb C\), and
\[
                     \ker\epsilon=\bigoplus_{j=1}^r (1-u_j) S            \tag{2}
\]
as a free right module, with the displayed generators as a basis.
In particular for \(R=[1-u_1,\ 1-u_2]\) there is no nonzero \(S\)-column in \(\ker R\).
This holds even in the presence of the other \(r-2\) letters.

On the free group \(R\) is surjective, so \(R^*R\) has closed range and actual rank one, with both its diagonal entries injective.
Its kernel contains no nonzero column over \(S\), but \(R^*R\) factors through size one already over the integral group ring.
At every sufficiently late finite index \(R_i\) has rank one and its kernel contains a nonzero integral column.
The least total number of nonzero group coefficients of such a column tends to infinity.
Thus this example separates the two certificates, without giving a rank drop.

## Argument

### Transferring a certificate

C2731 (2) transfers any finite list of equalities among expressions of the specified kind from the limit to every sufficiently late index.
This follows entry by entry on taking differences, including entries of products of matrices.
Nonzero entries stay nonzero eventually by convergence of their squared trace norms.
On an enlarged tuple, the old limiting group embeds in the new one because the old word tests are unchanged.
Right cosets preserve the regular ranks and the operator bounds.

If a nonzero column in the first assertion existed, its image equation and its nonvanishing would therefore hold before the limit, contradicting injectivity.
Apply the adjoint for rows.
The diagonal entries are injective by C2731.
Since \(d=b^*a^{-1}b\) using an affiliated inverse, \(b\ne0\).
Every nonzero member of \(S\) has rank one by the integral realization in C2731 (7) and integer ranks there.
Hence \(b^*\) also has an affiliated inverse.
If \(a x=b y\) then \(b^* x=d y\), so the column \((x,-y)^{\mathsf T}\) belongs to the kernel.
Conversely \(b^* x=d y\) implies \(a x=b y\) by the same identity and injectivity of \(b^*\).
This proves (1).

A rectangular factorization would also transfer to all late finite indices.
The actual ranks there are \(2h+l\), so the intermediate size must be at least \(2h+l\).
The identity factorization attains this bound.
Thus neither taking many copies nor adjoining identities can lower the required size.

### Markings and the two evaluations

For the unconditioned example take the marked subgroups generated by the \(1+X_j\) in the truncated noncommutative series construction of [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups), with the cutoff tending to infinity.
That argument separates every fixed nonidentity word eventually.
The groups embed into unitriangular integer groups and are torsion-free nilpotent, in particular amenable.
The finite truncation gives a word algorithm, hence a recursive presentation.
They embed in finitely presented torsion-free groups by [C413](Yin_C_A0413_v1.md#statement), and hence in \(U\).

Take any approximating sequence as in the statement.
The algebraic construction in [C2731 (7)](Yin_C_A2731_v1.md#uniformly-bounded-inverses) applies with arbitrary fixed complex coefficients.
It needs no single-coordinate bound.
It realizes each matrix expression as \(D-CA^{-1}b\) with free group-ring matrices and with \(A\) square, boundedly invertible along the sequence and at the limit, having uniformly bounded inverses.
Here and below insert a dummy identity block if needed.
The same reasoning applies to matrices of expressions by taking direct sums of the auxiliary systems.

For a polynomial matrix \(A\) as above its augmented matrix \(\epsilon(A)\) is invertible.
Indeed take any one late amenable marking.
On a unit vector given by a normalized Følner indicator, each of the finitely many group elements of \(A\) acts arbitrarily close to the identity.
Thus a unit vector in the kernel of the square \(\epsilon(A)\), tensored with such indicators, would violate boundedness below of \(A\) at that marking.
The same argument also shows by the system realization at each inversion that all required augmented inverses exist.
More explicitly, after realizing a square expression to be inverted, its bordered matrix with blocks \(A,b,C,D\) is invertible at the amenable marking.
Applying the preceding argument to both polynomial squares gives invertibility of the augmented Schur complement.

By [C398, conclusion 4](Yin_C_A0398_v1.md#conclusions), actual rank over the free group equals inner rank over \(\mathbb C F_r\).
Use the graph with one trivial vertex and \(r\) loop edges with trivial groups.
Every coefficient ring at the vertex and edges is \(\mathbb C\), and the edge support condition is automatic since expectation to the trivial group has complex matrix entries.

If \(D-CA^{-1}b=0\) holds in the free regular algebra, the bordered polynomial matrix
\[
                               \begin{pmatrix}A&b\\ C&D\end{pmatrix}
\]
has actual rank \(n\), the order of \(A\), by elimination.
It therefore factors through \(n\) over \(\mathbb C F_r\).
After augmentation its rank is at most \(n\), hence the augmented Schur complement is zero.
This proves independence of the augmented value from the expression, by applying the same argument to differences.
The homomorphism assertions follow by evaluation.

### Cancellation with the first differences

Write \(P=[1-u_1,\ldots,1-u_r]\).
Every group-ring element of zero augmentation lies in \(P(\mathbb C F_r)^r\), by telescoping the differences of words from one and using \(1-u_j^{-1}=-(1-u_j)u_j^{-1}\).
Also \(P\) has zero kernel on polynomial columns.
Indeed \(P\) is the edge boundary up to sign on the Cayley tree with edges from \(g\) to \(u_jg\).
Any nonempty finite set of edges has a vertex of degree one in the forest it spans, so a nonzero finitely supported edge function has nonzero boundary.

For generation in (2), put \(A_0=\epsilon(A)\) and similarly for the other blocks.
Then the difference of \(D-CA^{-1}b\) from its augmentation is
\[
  (D-D_0)-(C-C_0)A^{-1}b
       +C_0 A_0^{-1}\big((A-A_0)A^{-1}b-(b-b_0)\big).
\]
Each polynomial difference in this expression is in the image of \(P\) entrywise.
Left multiplication by complex constants only takes scalar linear combinations.
This proves generation.

To prove independence take a column \(D-CA^{-1}b\) of length \(r\) over \(S\) killed by \(P\).
The same inner rank argument gives a polynomial factorization
\[
                   \begin{pmatrix} A&b\\PC&PD\end{pmatrix}
                    =\begin{pmatrix} V_0\\ V_1\end{pmatrix}
                                      [W_0\ \ W_1] ,
\]
where \(V_0,W_0\) are square of order \(n\).
Both have invertible augmentation since \(V_0 W_0=A\).
Thus \(\epsilon(V_1)=0\) from \(V_1W_0=PC\).
Write \(V_1=P Z\) with \(Z\) polynomial.
Cancel \(P\) on polynomial columns to get
\[
                          C=Z W_0,\qquad D=Z W_1 .
\]
Since \(A\) is invertible in the free regular von Neumann algebra, both square factors are invertible there by finiteness.
Using \(b=V_0 W_1\) gives \(D-CA^{-1}b=0\) as required.
This proves (2), and padding a pair by zeros gives the assertion about \(R\).

### Hilbert kernels and integral columns

For the two selected letters,
\[
                     RR^*=4I-u_1-u_1^{-1}-u_2-u_2^{-1}
\]
is the graph Laplacian on a disjoint union of four-regular trees.
Root each tree.
For each edge from parent to child bound twice the absolute product of the values by \(1/\sqrt3\) times the squared parent value plus \(\sqrt3\) times the squared child value.
Every nonroot vertex has three children, and the root has four.
Summing on a finitely supported vector bounds the adjacency form in modulus by \(2\sqrt3\) times its squared norm.
Thus \(RR^*\ge (4-2\sqrt3)I\).
It follows that \(R\) is surjective, \(R^*R\) has closed range and both have rank one.
Each diagonal entry of \(R^*R\) is injective since an infinite order generator has no nonzero invariant square summable vector.

At all sufficiently late indices the two generators are still of infinite order.
The first entry alone therefore has dense range, and the row has rank one.
Choose a finite nonempty Følner set \(F\) with \(|F\cup u_1 F\cup u_2 F|<2|F|\) at that index, writing the same letters for their images.
The row on the two copies of \(F\) has fewer output coordinates than inputs and integer entries, so has a nonzero integral kernel column by rational elimination and clearing denominators.
For late indices the edges for these two generators are loop-free and have no repetitions as unoriented edges, by the word tests up to length two.
Every finitely supported nonzero column in the kernel has a cycle among its occupied edges by the degree-one argument.
A cycle of minimal length gives a nonempty reduced word in the two free generators which is trivial at that index.
Its length is bounded by the number of occupied edges.
Marked convergence excludes all such words up to any fixed length eventually, proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-free-augmentation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two algebraic obstructions at a conditional rank drop and freeness of the augmentation ideal along amenable markings. |
| argument | [Argument](#argument) | Lifting identities, free group inner rank, two evaluations and cancellation on finite forests. |
| dependency | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | Lifting of zero identities, the two by two limit and the elementary auxiliary equations. |
| dependency | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Truncated series giving nilpotent approximations of free markings. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Embedding recursively presented torsion-free groups in the fixed ambient class. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Part 4 for the graph with trivial groups giving inner rank over the complex free group ring. |
| support | [C161](Yin_C_A0161_v1.md#decision-ore-graph-kernels) | Comparison with the group-ring Ore and kernel tests. |

### Decision reviewed-free-augmentation

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:36 |
| status | proved |
| reason | The two exclusions follow by lifting only finitely many identities at a time. The independent review verifies the augmentation map, the injectivity on columns over the indicated ring and the distinction from a rank drop. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two algebraic obstructions at a conditional rank drop and freeness of the augmentation ideal along amenable markings. |
| argument | [Argument](#argument) | Lifting identities, free group inner rank, two evaluations and cancellation on finite forests. |
| dependency | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | Lifting of zero identities, the two by two limit and the elementary auxiliary equations. |
| dependency | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Truncated series giving nilpotent approximations of free markings. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Embedding recursively presented torsion-free groups in the fixed ambient class. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Part 4 for the graph with trivial groups giving inner rank over the complex free group ring. |
| support | [C161](Yin_C_A0161_v1.md#decision-ore-graph-kernels) | Comparison with the group-ring Ore and kernel tests. |
| review | [R2717](../audits/reviews/Yin_R_A2717_v1.md#finding) | Full independent review including the enlarged markings and the unconditioned example. |
