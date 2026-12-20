---
author: Yin
---

# All Sylvester ranks on the two-arrow algebra over any field

Let \(k\) be a field and \(R\) the path algebra of two arrows \(A,B:0\to1\), with vertex idempotents \(e_0,e_1\) and \(A=e_1 A e_0,\ B=e_1 B e_0\).
An \(R\)-module is a pair of maps from the source space to the target space.
We determine the residual rank left by [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) after all finite-dimensional components have been subtracted.
No initial realization by matrices over a regular ring is assumed.

## Statement

### The rank space

Let \(\mathcal I\) be the set of isomorphism classes of nonzero finite-dimensional indecomposable left \(R\)-modules.
Write \(d_C=\dim_k C\) and \(\rho_C\) for the matrix rank obtained on \(C\) divided by \(d_C\).
For an indeterminate \(t\), let \(\rho_*\) be the rank obtained over \(k(t)\) on the diagram
\[
                        k(t)\ \overset{1,\ t}{\rightrightarrows}\ k(t),
\]
divided by two.
Every normalized Sylvester matrix rank on \(R\) has exactly one expression
\[
                     \rho=c_*\rho_*+\sum_{C\in\mathcal I}c_C\rho_C,
             \qquad c_*,c_C\ge0,\quad c_*+\sum_C c_C=1.             \tag{1}
\]
The finite coefficients are the continuous weights \(w_C(\rho)\) of C990.
Only countably many can be nonzero.
Every such list occurs.

The extreme boundary consists precisely of these finite ranks and \(\rho_*\).
In the topology of pointwise convergence of matrix ranks it is the one-point compactification of the discrete space \(\mathcal I\), with \(\rho_*\) the extra point.
On the whole normalized rank space, convergence is equivalent to convergence in each of the coordinates \(c_C\), \(C\in\mathcal I\).
It need not give convergence of \(c_*\).
Thus every net of finite labels escaping finite subsets has the same limit, and the rank of the generic pair is already the limit of a sequence of finite-dimensional ranks.

### The two chain computations

The right singular labels are
\[
                    R_j=([0\ I_j],[I_j\ 0]),\qquad j\ge0 .
\]
The source dimension is \(j+1\), including the map to zero for \(j=0\).
For \(\lambda\in k\) use the regular labels
\[
                    C_{\lambda,k'}=(J_{k'}(\lambda),I_{k'}),
                          \qquad k'\ge1 ,
\]
where the Jordan block has ones above the diagonal.
These are the conventions of the [classical Kronecker form](../audits/literature/FRS14/readme.md#yin), allowing interchange of the two arrows and reversal of the bases.
We will prove directly everything needed about them.

Use \(d_\rho\) for [dimensions of projected equations](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
The following spaces define such formulas on every left module, with variables in its source \(e_0 L\).
Let \(F_{-1}=0\) and let \(F_j\) consist of all last coordinates in the systems
\[
    A x_0=0,\qquad A x_i=B x_{i-1}\ (1\le i\le j),\qquad Bx_j=0.    \tag{2}
\]
For \(l\ge1\) let \(V_l(\lambda)\) consist of all first coordinates in
\[
            (A-\lambda B)y_i=B y_{i-1}\ (1\le i\le l),\qquad y_0=0.   \tag{3}
\]
Then
\[
 \begin{split}
 \frac{w_{R_j}(\rho)}{2j+1}
           &=d_\rho F_j-d_\rho F_{j-1},\\
 \frac{w_{C_{\lambda,l}}(\rho)}{2l}
           &=d_\rho V_l(\lambda)-d_\rho V_{l+1}(\lambda).
 \end{split}                                                       \tag{4}
\]
In particular the formulas use no division in \(k\) by the displayed module sizes.
Divisions of real weights in (4) are in \(\mathbb R\).

## Argument

### Reading the two differences

We use the formula pair \(H\subseteq K\) of [C990, (3)–(4)](Yin_C_A0990_v1.md#a-finite-pair-of-formulas).
Here \(K=\operatorname{Hom}_R(C,L)\).
The test defining \(H\) is the vanishing of the image of a prescribed array of coordinates of this map in \(C^\vee\otimes_R L\).
For clarity, if \(C=(A_C,B_C)\), after balancing the two vertex idempotents this quotient uses a source array and a target array, indexed by bases of the two spaces of \(C\).
The remaining relations are exactly all pairs
\[
                 (S_A A_C+S_B B_C,\ -A S_A-B S_B),                 \tag{5}
\]
where \(S_A,S_B\) are lists of source vectors of \(L\) indexed by the target basis of \(C\).
This follows by balancing the two arrows on basis functionals.
It is the algebraic calculation in [C997](Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns), here over \(k\) with the functional chosen one coordinate at a time.
Formula dimensions add for a map on a formula under passage to the kernel and image by [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).
All these assertions extend by homogeneity to unnormalized ranks.

For \(R_j\) a map is exactly a solution of (2).
Its source images are \(x_0,\ldots,x_j\), and the target images are \(Bx_0,\ldots,Bx_{j-1}\).
The endomorphism ring of \(R_j\) is \(k\).
Indeed the column polynomial \(\sum_{i=0}^j x_i t^i\) of an endomorphism is killed by \([0\ I_j]-t[I_j\ 0]\).
It is a polynomial multiple of \((1,t,\ldots,t^j)^{\mathsf T}\), necessarily by a constant.
The target images are then fixed as well.
This also proves indecomposability.
Use for the functional of C990 the last diagonal entry on the source.
The test (5) for membership in \(H\) has all coordinates zero except \(x_j\) in the last source slot.
For \(j>0\), writing \(s_1,\ldots,s_j\) for the columns of \(S_A\), the equations give
\[
           S_B=(0,-s_1,\ldots,-s_{j-1}),\qquad s_j=x_j,
           \qquad A s_i=B s_{i-1},\quad s_0=0 .
\]
Since \(Bx_j=0\), this means exactly \(x_j\in F_{j-1}\).
For \(j=0\) it requires \(x_0=0\).
Prepending a zero gives \(F_{j-1}\subseteq F_j\).
Taking the last coordinate therefore gives the first identity in (4), since its kernel on \(K\) lies in \(H\).

For \(C_{\lambda,l}\) a map has source columns \(y_1,\ldots,y_l\) from (3) and target columns \(B y_i\).
Its endomorphisms have identical matrices at the two vertices commuting with the Jordan block.
Entry comparison gives the upper triangular Toeplitz matrices, with scalar residue the first diagonal entry.
The kernel of that residue consists of nilpotents and every element with nonzero residue is invertible.
Thus the label is indecomposable.
Use that first diagonal entry on the source for the functional.
In (5) only the first source slot \(y_1\) is retained.
Eliminating \(S_B\) gives
\[
              A S_A-B S_A J_l(\lambda)=-(B y_1,0,\ldots,0).
\]
Changing the sign of \(S_A\) shows this is exactly the condition \(y_1\in V_{l+1}(\lambda)\).
Dropping the last coordinate of a chain gives \(V_{l+1}(\lambda)\subseteq V_l(\lambda)\).
This proves the second difference.
The factors in (4) are \(d_C\) because both residue dimensions are one.

### If the finite weights vanish

Let \(\rho\) be normalized with every finite weight zero.
Every replacement of the two arrows by invertible linear combinations has this same property for the transported rank, by the maximal component assertion of C990.
Indeed the induced algebra automorphism permutes the finite indecomposable ranks.

By (4) every \(F_j\) has dimension zero.
The whole solution space of (2) also has dimension zero, by induction since the kernel of taking the last coordinate is the preceding system.
The same is true with \(A-\lambda B,B\) in place of \(A,B\).
On the other hand the solutions of (3) have dimension \(l\,d_\rho V_1(\lambda)\).
In fact (4) makes the first-coordinate dimensions constant and the kernel of that projection is the preceding chain.
Taking the last coordinate in (3) has kernel of dimension zero.
For \(l=1\) this is immediate, and otherwise its kernel is (2) of index \(l-2\) for \(A-\lambda B,B\) with a final zero appended.
We conclude
\[
                  l\,d_\rho V_1(\lambda)\le \rho(e_0)
                    \quad\text{for all }l,\qquad
                  \rho(A-\lambda B)=\rho(e_0).
\]
The last equality uses the kernel on the source and \(A-\lambda B=(A-\lambda B)e_0\).
By changing arrows every nonzero scalar linear combination has this same rank.

There is an anti-automorphism exchanging \(e_0,e_1\) and fixing \(A,B\).
Applying it to entries and transposing a matrix gives a rank on \(R\) from any given rank by the Sylvester axioms, using block reversal for triangularity.
This involution of the cone preserves finite indecomposable ranks as a set, since on modules it uses the dual with the two vertex spaces exchanged.
Thus the same argument gives \(\rho(A)=\rho(e_1)\).
The two vertex dimensions add to one, so they are both \(1/2\).

### Every pencil over the two arrows

First suppose \(k\) is algebraically closed.
For scalar \(p\times q\) matrices \(E,F\) we claim
\[
           \rho(E\otimes A+F\otimes B)
                          =\tfrac12\operatorname{rank}_{k(t)}(E+tF). \tag{6}
\]
Use the preceding conclusion that every nonzero linear combination of the arrows has rank \(1/2\).
A square minor of \(E+tF\) of full generic rank \(r\) gives the lower bound \(r/2\).
Indeed for that minor choose \(c\in k\) at which it is invertible.
Multiplication by its inverse at \(c\) puts it in the form \(I+(t-c)T\).
Triangularize \(T\) over \(k\), by successively taking an eigenvector and passing to the quotient.
The triangular lower bound now applies to \(r\) nonzero linear combinations of \(A,B\).
The case \(r=0\) needs no minor.

For the upper bound we give the finite subspace argument, as in the [increasing sequence of C993](Yin_C_A0993_v1.md#the-increasing-sequence).
Start with \(W_0=0\) and set \(P_{i+1}=E^{-1}W_i,\ W_{i+1}=F P_{i+1}\) as subspaces.
Both sequences increase and stabilize at \(P,W\).
Over \(k(t)\), \(E+tF\) takes \(P_i\) onto \(W_i\).
This follows inductively since the image already contains \(W_{i-1}\), which contains \(E P_i\), and \(t\) is invertible.
On the quotient by \(P,W\) the induced \(E\) is injective by stabilization.
Consequently the induced pencil is injective over \(k(t)\) by a minor nonzero at zero, with the empty case immediate.
Thus \(r=q-\dim P+\dim W\).
Choose scalar bases adapted to \(P,W\).
The columns from \(P\) of the matrix on the left of (6) take values only in the \(\dim W\) target coordinates, and the remaining \(q-\dim P\) columns use only source coordinates.
By the rank bound on a product, factoring through the corresponding vertex projections, and subadditivity on concatenation, we get the upper bound \(r/2\).

For an arbitrary matrix over \(R\) split input and output coordinates by the two idempotents.
It then has scalar diagonal blocks at the vertices and an arrow block from source to target.
More explicitly, as a map on any left module it takes the form
\[
                   \begin{pmatrix}D_0&0\\E A+F B&D_1\end{pmatrix}
\]
on the two vertex spaces, with scalar matrices \(D_0,D_1,E,F\).
Reduce \(D_0,D_1\) separately by scalar row and column changes to identity and zero blocks.
These operations are invertible over \(R\) by using the corresponding scalar matrices times the two idempotents.
Clear the entries of the arrow block in the pivot columns of \(D_0\) by adding source outputs to target outputs with arrow coefficients.
Clear its pivot rows for \(D_1\) by changing target inputs using source inputs in the same manner.
Both operations are invertible shears.
What remains consists of the scalar pivots and a rectangular block as in (6) on unused coordinates.
The image formula is the direct product of these image spaces, so their dimensions add by C982.
Thus \(\rho\) agrees with \(\rho_*\) on all matrices.

### Passing to an algebraic closure

For general \(k\) extend \(\rho\) to \(\bar k Q\), where here \(Q\) denotes the two-arrow quiver.
For each finite subextension \(K/k\) apply the regular multiplication matrices of \(K\) in a \(k\)-basis entrywise to \(K\otimes_k R\).
This gives a homomorphism to \(M_{[K:k]}(R)\), so dividing the induced rank by \([K:k]\) gives a normalized Sylvester rank extending \(\rho\).
Basis changes make no difference by invariance under invertibles.
For nested extensions, a basis of the larger field over the smaller shows that each earlier multiplication representation simply repeats upon restriction.
Thus the ranks agree on the intersections, using the compositum, and define an extension to \(\bar k\).

Any finite-dimensional component of positive weight upstairs descends on restriction to a component given by a finite-dimensional representation over \(k\).
Indeed the two matrices of the component over \(\bar k\) have entries in a finite subextension \(K\).
For a matrix over \(R\) its ordinary rank in this representation is unchanged on passing from \(K\) to \(\bar k\), by minors.
On restricting scalars from \(K\) to \(k\) that rank and the dimension both multiply by \([K:k]\).
Restriction also preserves the nonnegative residual rank.
Decomposing the finite-dimensional representation over \(k\) would therefore give a positive finite indecomposable weight downstairs.
This is excluded, so the extension has no finite weights.
It equals the generic rank over \(\bar k(t)\) by the preceding proof.
On restriction this is \(\rho_*\), again by minors.

### Uniqueness and topology

The generic rank has no finite weights.
Otherwise in a positive finite component both arrow maps must be bijective.
Indeed the differences of each vertex dimension from the rank of each arrow are nonnegative on the whole cone and vanish at \(\rho_*\).
On this finite component identify the two spaces by the first arrow and write \(T\) for the matrix of the second, of size \(l\ge1\).
The matrix
\[
                           I_l\otimes B-T^{\mathsf T}\otimes A
\]
has rank \(l/2\) at \(\rho_*\), by invertibility of \(tI_l-T^{\mathsf T}\).
It must likewise saturate the bound by the \(l\) source dimensions on the component.
But on the identified spaces it kills the nonzero array of the identity, since \(T I_l-I_lT=0\).
This contradiction proves the assertion.

Apply [C990, (1)](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) to an arbitrary rank and normalize any nonzero residual.
The preceding argument identifies the residual, and the weight formula proves uniqueness.
Pointwise sums with the indicated masses satisfy every rank axiom by taking limits, so every list occurs.
This gives the extreme boundary immediately.

The normalized ranks are compact in the topology of pointwise convergence, as the axioms are closed constraints in the product of the bounded closed rank intervals.
The map to the coordinates \((w_C)_{C\in\mathcal I}\) is continuous and injective by (1), hence a homeomorphism onto its image.
The extreme points map to the coordinate vectors and zero, giving the asserted one-point compactification.
There are infinitely many distinct \(R_j\), and their sequence converges to the generic point although the coefficient \(c_*\) along it is zero.

## Current assessment

[Selected decision](#decision-reviewed-two-arrow-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:50 |
| status | open |
| reason | Identify the residual with no finite weights on the two-arrow algebra and distinguish it from the generic point only if the rank axioms allow that. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification (1) for every field, the exact topology and extreme boundary, and both chain formulas (4). |
| argument | [Argument](#argument) | The two functionals in the formula pair, the vanishing argument in both directions, the generic pencil bound, vertex elimination, field passage and uniqueness. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | The formula pair and its coefficient, positivity after subtraction, maximality, and the full residual decomposition for finitely generated algebras. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions on formulas, kernel and image addition, direct products and invariance under equivalence on all modules. |
| support | [C997](Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns) | Balancing by the vertex and arrow relations, here written over an arbitrary field. |
| support | [C993](Yin_C_A0993_v1.md#the-increasing-sequence) | The earlier increasing sequence, here used in ordinary finite-dimensional linear algebra with a direct proof. |
| support | [FRS14](../audits/literature/FRS14/readme.md#yin) | The classical finite block conventions for comparison. No normal form theorem for abstract rank functions is assumed. |

### Decision reviewed-two-arrow-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:55 |
| status | proved |
| reason | The last and first coordinate tests work over arbitrary fields. After finite weights vanish the two vertex masses agree, and the rank of every remaining scalar pencil equals half its generic rank. This determines all matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification (1) for every field, the exact topology and extreme boundary, and both chain formulas (4). |
| argument | [Argument](#argument) | The two functionals in the formula pair, the vanishing argument in both directions, the generic pencil bound, vertex elimination, field passage and uniqueness. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | The formula pair and its coefficient, positivity after subtraction, maximality, and the full residual decomposition for finitely generated algebras. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions on formulas, kernel and image addition, direct products and invariance under equivalence on all modules. |
| support | [C997](Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns) | Balancing by the vertex and arrow relations, here written over an arbitrary field. |
| support | [C993](Yin_C_A0993_v1.md#the-increasing-sequence) | The earlier increasing sequence, here used in ordinary finite-dimensional linear algebra with a direct proof. |
| support | [FRS14](../audits/literature/FRS14/readme.md#yin) | The classical finite block conventions for comparison. No normal form theorem for abstract rank functions is assumed. |
| review | [R956](../audits/reviews/Yin_R_A0956_v1.md#finding) | All statements and proofs including the two functionals, both inequalities, passage through finite scalar extensions, identification of the generic point and topology. |
