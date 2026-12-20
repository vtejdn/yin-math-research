---
author: Yin
---

# One free Haar unitary determines the complex rank up to coefficient change

Suppose two bounded tracial tuples give the same ranks on all rational polynomial matrices when one free Haar unitary is added to each.
We prove that one field automorphism suffices to identify their ranks on all complex polynomial matrices.
We can even compare a tracial rank with an abstract Sylvester rank by using the greatest extension in place of its free product law.
The extra unitary is dispensable for the comparison of two generating factor representations.

## Statement

### Comparing arbitrary candidates with a tracial rank

Let \(R\) be a countable unital star algebra over \(\mathbb Q\), \(T=R\otimes_{\mathbb Q}\mathbb C\).
Take a unital star representation \(\pi:R\to M\) in a von Neumann algebra with a faithful normal tracial state.
Use the rank \(r\) on \(T\) given by complex linear extension and tracial rank with summed diagonal traces.
Neither map is required to be injective.
For \(\gamma\in\operatorname{Aut}(\mathbb C)\) let
\[
                        r^\gamma(V)
                         =r((\mathrm{id}\otimes\gamma^{-1})V).
\]
Use the greatest joint rank \(\star\) over \(\mathbb C\) of [C982](Yin_C_A0982_v1.md#the-extension) on unital algebra free products.
Write \(h\) for the Haar rank on \(\mathbb C[t^{\pm1}]\), namely fraction field rank.
Compare two normalized Sylvester ranks \(\sigma,\tau\) on \(T\) with \(r\).

These conditions are equivalent.

1. \(\sigma=\tau=r^\gamma\) for one \(\gamma\).
2. On matrices over \(R*_{\mathbb Q}\mathbb Q[t^{\pm1}]\), one has \(\sigma\star h=r\star h\), and \(\tau=\sigma\) on \(T\).
3. On matrices over \(R*_{\mathbb Q}R*_{\mathbb Q}\mathbb Q[t^{\pm1}]\), one has
   \[
                         \sigma\star\tau\star h=r\star r\star h .
   \]
4. For all \(b,c\ge1\) the rank on the free product of \(b\) copies with rank \(\sigma\) and \(c\) copies with rank \(\tau\) agrees on all matrices over the rational free product with the rank from \(b+c\) copies of \(r\).

On rational free products take pullbacks by the prescribed maps into the complex free products.
Taking \(\tau=r\) in condition 3 tests \(\sigma=r\) exactly.
For a tracial candidate the products with Haar and the mixed products can all be computed as tracial ranks of reduced free products with their given markings.
In particular one may take \(R\) to be the free rational star algebra on a finite or countable tuple.
Then integer word matrices, allowing the adjoints and the extra Haar unitary and its inverse, suffice in the rational comparisons.

### When two factors suffice

Write \(N=W^*(\pi(R))\), \(A=\pi(R)\), \(D\) for the star-regular closure of \(A\) in \(L^0(N)\) and \(E\) for its rank closure.
Assume
\[
                         Z(E)=E\cap\mathbb C,                     \tag{1}
\]
as holds when \(N\) is a factor.
Then the four conditions are also equivalent to
\[
 \sigma|_R=\tau|_R=r|_R,\qquad
              \sigma\star\tau\le r\star r
                       \quad\text{on matrices over }R*_{\mathbb Q}R .         \tag{2}
\]
If \(\sigma\) comes from another tracial representation satisfying its own condition (1), then just \(\sigma|_R=r|_R\) is equivalent to \(\sigma=r^\gamma\) for some \(\gamma\), without using any extra factor.
In this last assertion \(\gamma\) can be taken to preserve adjoints on \(E\cap\mathbb C\) in the sense that it takes conjugates there to conjugates of the images.
No compatibility with complex conjugation on the whole scalar field is required.

## Argument

### Tracial free products and algebraic ranks

On any pair of complex algebras represented in tracial von Neumann algebras the reduced tracial free product rank is the greatest extension of their respective ranks.
Indeed take the two vertex algebras with one scalar edge in [C839](Yin_C_A0839_v1.md#statement).
On a stack of row blocks from the two factors, the input width is the edge width and the output blocks are the vertex outputs of [C981, (1)–(3)](Yin_C_A0981_v1.md#incidence-matrices).
The edge unitary is the identity.
Each scalar edge projection corresponds to an ordinary complex trial subspace and its trace is the dimension.
The two image dimensions are the ranks after inserting any basis of the trial.
This gives exactly the supremum of C982, (3).
As in [the two-group calculation of C820](Yin_C_A0820_v1.md#analytic-rank-on-a-free-product), stack the defining equations of a computation of any matrix together with the zero output rows, putting scalar rows in one factor.
Elimination of the assignments is a common integer rank shift.
Thus all ranks agree, including for nonfaithful representations.

The restriction and grouping argument in [C1043](Yin_C_A1043_v1.md#restriction-and-grouping) uses only scalar trials.
It applies to arbitrary complex algebras, since every trial and the expression for each evaluation are unchanged when considering a subfamily.
This extends the preceding calculation to finite families and then countable ones since every matrix uses only finitely many factors.
One may take the countable reduced product by the tracial representation of the consistent finite products on their algebraic union.
Indeed each element acts boundedly with its finite product bound on the dense union of tracial Hilbert spaces, and right multiplication gives a commuting action with cyclic vacuum, hence a faithful trace on the generated von Neumann algebra.
The trace property follows from the one on the union by separate weak operator continuity of the vacuum functional on products.

Simultaneous coefficient change transports the set of competitors and its greatest member, and leaves \(h\) fixed by its field description.
This proves all the required implications from condition 1, including (2).
For integer word tests clear the finitely many rational denominators by one nonzero integer.

### Comparing two copies when the completed center is scalar

Assume (1) and (2).
Every matrix rank on \(T\) restricting to \(r|_R\) vanishes on the elements of \(\ker\pi\).
It descends to \(A\otimes_{\mathbb Q}\mathbb C\) by the product bounds, subadditivity and exactness of tensoring over a field.
Use [C1042](Yin_C_A1042_v1.md#the-space-of-lifts) there to lift \(\sigma,\tau\) to \(S=E\otimes_{\mathbb Q}\mathbb C\), with the same rank on \(E\).

We spell out the substitution into [the two-copy proof of C1043](Yin_C_A1043_v1.md#forcing-one-scalar-value-on-two-icc-factors).
Use \(S*_{\mathbb C}S\) with the greatest rank \(v\) extending the two lifts.
Its pullback under the maps from \(T\) is bounded by \(\sigma\star\tau\).
On the comparison side take the actual two copies of \(N\) in the reduced tracial free product \(N*N\).
The trace-preserving embeddings preserve the rank and operations on affiliated operators.
For each \(a\in D\), the two finite graphs of [C1040](Yin_C_A1040_v1.md#graphs-over-the-original-ring) are over \(A\) by [epicity of the star-regular closure](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
Choose lifts of their coefficients to \(R\).
In both targets the graph systems with common input and disjoint remaining variables have the same rank before requiring equality of the two outputs.
Indeed their kernel dimensions are one plus the two side kernel dimensions with input zero, fixed by (2).
After appending the equality, the comparison of the two ranks is given by (2), since the comparison side has rank \(r\star r\).
Subtracting gives
\[
                 v(a_1-a_2)\le r_{N*N}(a'_1-a'_2)
\]
for the corresponding two images on each side.

For \(f\in F=Z(E)\) approximation by such \(a\) gives \(v(f_1-f_2)=0\), since the two actual images of \(f\) are the same scalar.
The error is at most four times the approximation error as in C1043.
Formula (4) of C1043 uses only two rows over the scalar field and forces both lifts to identify \(f\) with a single scalar \(\beta(f)\).
The proof there gives a field embedding \(\beta:F\to\mathbb C\).
By countability and C1042 it extends to an automorphism \(\gamma\), and the two ranks are \(r^\gamma\) by the scalar zero and one test there.
This proves condition 1 from (2) whenever (1) holds.

For the last assertion of the statement take the second tracial representation with the same rational ranks.
The two actual star-regular closures are isomorphic as ranked star rings over \(R\) by [Jaikin-Zapirain, Theorem 6.3](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
Both are generated by the indicated star-regular closures and their ranks are faithful.
The isomorphism extends to the two rank completions, commuting with the involution since adjunction is an isometry.
Thus under (1) on both sides it gives an embedding \(\beta\) of \(F\) as actual scalars on the second side with the stated compatibility.
The map \(S\to L^0(N')\), where \(N'\) is generated by the second representation, uses this isomorphism on \(E\) and ordinary scalars on the second tensor factor.
Its rank is the unique lift of \(\sigma\), and the scalar zero and one test again gives \(\sigma=r^\gamma\).

### Passing to independent copies

Write \(R_\infty\) for the unital free product of countably many copies of \(R\) over \(\mathbb Q\).
It is countable.
Complex scalar extension identifies its complexification with the free product of the copies of \(T\) over \(\mathbb C\), by their universal properties.
Use the tracial representation by countably many free copies.
Its generated von Neumann algebra is a factor.
This is immediate when \(N=\mathbb C\).
Otherwise take a nonzero centered bounded \(z\) in \(N\).
For a centered central element \(x\) of the generated algebra, approximate it in trace \(L^2\) by a centered element \(y\) from a finite product.
This density follows from the tracial construction above.
In a fresh copy choose the image \(z_i\) of \(z\).
The two vectors \(y z_i\) and \(z_i y\) are orthogonal by the vanishing alternating centered trace and both have norm \(\|y\|_2\|z\|_2\) by freeness.
Since \(x\) commutes with \(z_i\),
\[
             \sqrt{2}\,\|y\|_2\|z\|_2
                 =\|y z_i-z_i y\|_2
                    \le 2\|z\|\,\|x-y\|_2 .
\]
This forces \(x=0\).
The scalar-center hypothesis (1) therefore holds for the new representation by [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions).

If condition 4 holds, group the countable copies with rank \(\sigma\) on one side and countable copies with rank \(\tau\) on the other.
Every rational matrix on the two sides together uses only a finite number of factors, and missing factors may be inserted by restriction.
Thus (2) holds for the two ranks on the complexification of \(R_\infty\).
By the preceding argument they are identified with the reference rank by a common automorphism.
Restrict to the first copy on each side to obtain 1.

### The single free unitary

For any normalized rank \(u\) on \(T\), the pullback of \(u\star h\) under the maps
\[
                       x\longmapsto t^j x t^{-j},
                                 \qquad 0\le j<d
\]
from \(d\) copies of \(T\) is their greatest joint rank with every restriction \(u\).
One direction is immediate by conjugation invariance.
The reverse uses [the periodic calculation of C1043](Yin_C_A1043_v1.md#four-factors-and-one-free-generator).
For \(n=dm\) use the diagonal of the \(d\) maps from \(T\) to its free product repeated \(m\) times, and the cyclic shift on \(n\) coordinates.
On the \(d\) conjugates the resulting normalized rank is the average over the cyclic rotations of the greatest extension, constant since all restrictions are \(u\).
Any cluster point as \(m\to\infty\) has cyclic rank \(h\), because the normalized kernel of each nonzero polynomial in the shift tends to zero.
Thus it is a competitor for \(u\star h\), giving the other direction.
No assertion of injectivity for a map of represented products is necessary.

Applying this to both sides of 2 gives 4 since \(\sigma=\tau\).
For 3 apply it to \(T*_{\mathbb C} T\) with \(u=\sigma\star\tau\) and with \(u=r\star r\).
One gets equality on the rational free products of any finite number of pairs.
By restriction, grouping and permutation, this gives 4 for all \(b,c\).
The proof is complete.

## Current assessment

[Selected decision](#decision-reviewed-free-haar)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:07 |
| status | open |
| reason | Check the passage from group ranks to arbitrary tracial representations, as well as comparison with abstract competitors and the claim without any extra generator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four tests, the mixed comparison, the factor case with or without a free product and the application to marked tuples. |
| argument | [Argument](#argument) | Analytic realization of the greatest rank, quotient and two-copy arguments, the isomorphism of ranked closures, a countable family of free copies and periodic substitution. |
| dependency | [C982](Yin_C_A0982_v1.md#statement) | Greatest ranks on coproducts and projected equation dimensions. |
| dependency | [C839](Yin_C_A0839_v1.md#statement) | Construction of reduced tracial products. |
| dependency | [C981](Yin_C_A0981_v1.md#the-two-extreme-optimizers) | Kernel formula on two tracial vertices over the scalar edge. |
| dependency | [C820](Yin_C_A0820_v1.md#analytic-rank-on-a-free-product) | Comparison from stacks to general matrices. |
| dependency | [C1043](Yin_C_A1043_v1.md#argument) | Restriction, two-row comparison and periodic shift, applied with the factor and quotient changes written out here. |
| dependency | [C1042](Yin_C_A1042_v1.md#statement) | The two scalar copies and identification at an embedding. |
| dependency | [C1040](Yin_C_A1040_v1.md#graphs-over-the-original-ring) | Finite graph equations on all modules. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual closure and Theorem 6.3 for ranked star-regular envelopes. |
| dependency | [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Scalar center when the von Neumann algebra generated is a factor. |

### Decision reviewed-free-haar

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:11 |
| status | proved |
| reason | The factor comparison uses both scalar centers when there is no added variable. Countably many free copies reduce a general tracial reference to the factor case. Periodic substitution recovers them from one extra generator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four tests, the mixed comparison, the factor case with or without a free product and the application to marked tuples. |
| argument | [Argument](#argument) | Analytic realization of the greatest rank, quotient and two-copy arguments, the isomorphism of ranked closures, a countable family of free copies and periodic substitution. |
| dependency | [C982](Yin_C_A0982_v1.md#statement) | Greatest ranks on coproducts and projected equation dimensions. |
| dependency | [C839](Yin_C_A0839_v1.md#statement) | Construction of reduced tracial products. |
| dependency | [C981](Yin_C_A0981_v1.md#the-two-extreme-optimizers) | Kernel formula on two tracial vertices over the scalar edge. |
| dependency | [C820](Yin_C_A0820_v1.md#analytic-rank-on-a-free-product) | Comparison from stacks to general matrices. |
| dependency | [C1043](Yin_C_A1043_v1.md#argument) | Restriction, two-row comparison and periodic shift, applied with the factor and quotient changes written out here. |
| dependency | [C1042](Yin_C_A1042_v1.md#statement) | The two scalar copies and identification at an embedding. |
| dependency | [C1040](Yin_C_A1040_v1.md#graphs-over-the-original-ring) | Finite graph equations on all modules. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual closure and Theorem 6.3 for ranked star-regular envelopes. |
| dependency | [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Scalar center when the von Neumann algebra generated is a factor. |
| review | [R1003](../audits/reviews/Yin_R_A1003_v1.md#finding) | The four conditions and the two-factor refinements, arbitrary abstract competitors, tracial realization with tracial markings and the exact scope of the no-generator statement. |
