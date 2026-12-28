---
author: Yin
---

# Detecting square-zero elements by making two letters commute

I obtained this project deduction for Yin on 28 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route), [S10](../strategies/Yin_S_A0010.md#route) and [S13](../strategies/Yin_S_A0013.md#route).
It tests [A0002](../tasks/Yin_T_A0002_v2.md#contract) on each individual group, and [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) in their respective universal scopes.
The bound for one letter in [C2188](Yin_C_A2188_v1.md#statement) suggests looking for the entire loss in a pair of complementary subspaces.
Here a second single letter suffices, even if the group on the two letters must be nilpotent.

## Statement

### A test on one group

Let \(J\) be any discrete group and \(k=\mathbb Q\) or \(\mathbb C\).
Write \(R_k(J)\) for the \(*\)-regular closure of \(kJ\) in the affiliated ring of \(L(J)\).
Use the group trace summed on matrix diagonals for rank and nullity.
Test a rectangular matrix
\[
                        A+E_{ij}x+E_{lm}y,\qquad A\text{ over } kJ,    \tag{1}
\]
over \(J\times L\), with \(x,y\) in \(L\).
The three choices for \(L\) are the free group \(F\) on these two letters, the discrete integral Heisenberg group \(N\) on them and the free abelian group \(C\) on them.
Thus for \(N\) one can take the two elementary generators in positions \((1,2),(2,3)\) of the upper unitriangular group in size three.
Write \(\nu_F,\nu_N,\nu_C\) for the nullities.

The spread of the three numbers is at most \(1/2\).
The following are equivalent.

1. \(R_k(J)\) has no nonzero element \(V\) with \(V^2=0\).
2. Every projection in \(R_k(J)\) is central in \(L(J)\).
3. \(\nu_F=\nu_C\) for all tests (1).
4. \(\nu_N=\nu_C\) for all tests (1).
5. The nullity is the same for every group \(L=\langle x,y\rangle\) with \(x\) of infinite order and a homomorphism to \(\mathbb Z\) taking \(y\) to \(1\) and \(x\) to \(0\), for each fixed test (1).

In 5 one may even allow the fixed part \(A+E_{ij}x\) to be an arbitrary matrix over \(k[J\times\langle x\rangle]\).
For every \(V\) in 1 with \(V^2=0\), one can realize
\[
                     \nu_C-\nu_N=\nu_C-\nu_F=\operatorname{rk} V       \tag{2}
\]
by a single test (1).
Here and below, for \(k=\mathbb Q\) one can require integral coefficients.
One may require the two entries to be distinct, empty in \(A\), with at most three signed terms per row and per column for integral tests.

### The amenable scalar question

For torsion-free amenable \(J\), the equivalent conditions with \(k=\mathbb C\) say exactly that \(\mathbb CJ\) has no zero divisors.
For this question it suffices to compare \(N\) and \(C\) on the following **four by six** matrices indexed by a single \(V\in\mathbb CJ\), with no preliminary requirement on \(V\).
Set \(a=V^*, b=VV^*\).
Use the six inputs \(\xi,\eta,\zeta,\rho,h,l\) and four outputs
\[
  \begin{pmatrix}
       h-a\xi-b\zeta\\
       l-a\xi-b\eta\\
       xh-a\eta-b\rho\\
       yl-a\zeta-b\rho
  \end{pmatrix}.                                                       \tag{3}
\]
In fact if \(A_1,A_2\ne0\) in \(\mathbb CJ\) have \(A_1A_2=0\), one can take \(V=A_2 g A_1\) for a single \(g\in J\) to obtain strict inequality (2).
Both product groups tested here are again torsion-free amenable.

### The universal rank questions

Use either [scope of C2174](Yin_C_A2174_v1.md#two-scopes).

| Question for complex matrices | Groups \(J\) to test |
| --- | --- |
| Integral rank on all finitely presented torsion-free groups | The single universal finitely presented torsion-free group \(U\) of C2174 |
| Integral rank on all torsion-free groups | All finitely generated torsion-free groups |

In each row the answer is positive exactly when **no integral test (1) has \(\nu_C-\nu_N=1/2\)**.
The same criterion works with \(F\) in place of \(N\).
In fact either both differences vanish on every test or the same sparse integral test attains \(1/2\) for both.
The second row also tests complete deletion of the local condition by [C2090](Yin_C_A2090_v1.md#statement).
These equivalences do not determine the answers.

## Argument

### One occurrence of the letter of nonzero height

Use the more general fixed part of condition 5.
Let \(H=J\times\langle x\rangle\).
First project off the range of all columns other than the one containing \(y\), as in [C2188](Yin_C_A2188_v1.md#groups-and-individual-occurrences).
The rank of these columns is common to all groups by decomposition into right cosets of \(H\).
It remains to compare a column \(Y_0+Y_1y\) with bounded coefficients in \(L(H)\).
Put \(r_j=\operatorname{rk}Y_j\).
For every \(L\) in 5 its rank lies in
\[
                      [\max(r_0,r_1),\ \min(1,r_0+r_1)].              \tag{4}
\]
The upper bound follows by subadditivity.
For the lower bound let \(D\) be the kernel of the height homomorphism on \(J\times L\), so \(D\) contains \(H\).
Use the inputs on \(D y^j\), \(0\le j<s\), identifying each with the regular right \(D\)-module by \(u\mapsto y^j u\) since \(D\) is normal.
Keep all outputs, on heights \(0,\ldots,s\).
This gives a block bidiagonal matrix over \(L(D)\) with entries of ranks \(r_0,r_1\), conjugated by powers of \(y\).
Dropping the last or the first height gives a triangular matrix of rank at least \(s r_0\) or \(s r_1\), respectively.
Indeed the kernel of a triangular system has dimension at most the sum of the diagonal nullities by projecting successively onto the first unknown in the solving order.
The range projection of the full finite system is dominated by the compression of the whole range projection to these output heights.
The latter compression has \(D\)-trace \((s+1)\operatorname{rk}(Y_0+Y_1y)\) by the diagonal trace at the identity translated to each height.
Division and passage to the limit prove (4).
The length of this interval is at most \(1/2\), proving the spread assertion.
The argument also works after cutting all spaces by any common central projection from \(L(J)\), with \(1\) replaced by its trace.

### Centrality suffices

If a projection \(p\in R_k(J)\) is noncentral, some \(g\in J\) gives a nonzero off-diagonal corner for \(p,1-p\), hence a nonzero square-zero element.
Conversely for such an element \(V\) its initial and range projections are orthogonal since the image lies in the kernel.
Centrality of the initial projection would force the image into that projection as well.
This proves \(1\iff2\).

Under 2, every element of \(R_k(J)\) is zero on one central summand and a unit on the complementary summand, using its initial projection and relative inverse.
Indeed the range and initial projections are central and each contains the other by commuting with the element and its adjoint.
For any finite list of matrices over \(kH\) there is a finite partition of the identity by central projections in \(R_k(J)\) such that each matrix has rank an integer multiple of the trace of the piece on that piece.

To see this, treat \(x\) as a central variable, clear negative exponents and use polynomial elimination with coefficients in the regular closure of \(kJ\).
Whenever a nonzero leading coefficient is needed, split its support from its complement and proceed on each nonzero piece.
On the complement the degree drops, possibly to the zero polynomial.
Once an entry with invertible leading coefficient has been placed first, divide the rest of the first column by row operations and the rest of the first row by column operations, on the appropriate sides.
At a nonzero remainder put it first and restart with smaller pivot degree, splitting as needed.
If all remainders vanish, the pivot is isolated and one continues on the smaller matrix.
All operations are invertible after evaluation, apart from the splits which simply restrict to central pieces.
The splitting tree is finite since every branch terminates by matrix size, pivot degree and finite polynomial divisions at each pivot, and each split has only two children.

A nonzero isolated pivot with invertible leading coefficient is a unit in the affiliated corner after evaluation.
For a polynomial of degree \(d\), restrict inputs to \(s\) consecutive powers of \(x\).
The highest terms form a triangular invertible system after dropping the first \(d\) output heights.
For unbounded coefficients first multiply the polynomial on the left by
\((1+\sum a_i a_i^*)^{-1/2}\) in that corner for its coefficients \(a_i\), making all coefficients bounded and retaining an affiliated unit as leading coefficient.
The trace comparison just used in (4), now with \(s+d\) output heights, gives full rank.
This proves the partition assertion by diagonalization and common refinement.

Apply the partition to the matrix of the fixed columns and to each of its two extensions by the unprojected constant or \(y\)-coefficient column.
Subtracting the fixed rank shows that on each piece each \(r_j\) is either zero or the whole trace of that piece.
Thus (4) has identical endpoints on every piece.
This gives 5, which implies 3 and 4.

### Two packed equations

Let \(V^2=0\) in \(R_k(J)\) with initial projection \(p\) and range projection \(q\), so \(pq=0\).
Work on affiliated columns, where \(V:p\to q\) is bijective.
In (3) write \(\xi'=a\xi,\eta'=a\eta,\zeta'=a\zeta,\rho'=a\rho\).
These variables independently range over the entire \(p\)-summand.
Their lift has kernel of dimension \(4(1-\operatorname{rk}V)\), common to every choice of \(L\).
The first two outputs determine \(h,l\) uniquely on the solution space.
In the last two equations compare the \(p\) and \(q\) parts separately, using commutation with \(J\).
This gives precisely
\[
           \eta'=x\xi',\qquad \zeta'=y\xi',\qquad
                   \rho'=x\zeta'=y\eta'.
\]
For \(L=C\) the parameter \(\xi'\) is arbitrary in \(p\).
For \(N,F\) it vanishes since \(xy-yx\) is injective, the two group elements differing by an element of infinite order.
This proves (2) at the level of regular coefficients.

To return to \(kJ\), describe each application of \(a,b\) by the [graph equations of C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system), using [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
At a relative inverse \(v=T^\dagger u\) the equations \(v=T^*z,\ T^*(Tv-u)=0\) give the entire graph, with possible nonunique witnesses.
Push adjoints to the leaves and apply the graph construction also to the occurrences of \(T,T^*\).
The projection of the auxiliary solution module to the old variables is onto the old kernel.
Its kernel is the direct sum of the individual graph fibers at zero, specified entirely over \(kJ\).
Their dimensions are unchanged by each product extension.
Thus all differences persist, and \(x,y\) still occur only in the two displayed rows, with coefficient one.
For rational coefficients clear denominators in the auxiliary rows.
The sparsification of [C2174](Yin_C_A2174_v1.md#keeping-just-one-occurrence-of-the-variable) works for both occurrences together.
Use separate copies of the input for individual terms joined by chains of equality equations and add partial sums with fresh variables.
All added variables are uniquely determined and all term columns are used at most three times.
This proves the stated forms and the converses from 3 and 4.

### The scalar case

Suppose \(J\) is amenable and \(\mathbb CJ\) has no zero divisors.
By [finite solution density in C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), each nonzero scalar then has zero kernel in the regular representation.
It is an affiliated unit.
Any two nonzero elements \(a,b\) have a nonzero common right multiple.
Indeed on a sufficiently invariant finite left Følner set \(S\) the injective maps \(a,b\) on \(\mathbb C S\) have their images in a common space of dimension less than \(2|S|\), using the union of their two supports times \(S\).
Intersect the images.
Thus right fractions \(a b^{-1}\) with \(b\ne0\) in the group ring form a division ring inside the affiliated ring.
For addition take common right denominators and for multiplication rewrite \(b^{-1}c\) using \(b u=c v\) when \(c\ne0\).
This ring is closed under adjoints by the same rewrite and under relative inverses since it is a division ring.
Hence 1 holds.

Conversely, on any torsion-free \(J\) a nonzero group-ring element cannot kill a nonzero central projection of \(L(J)\).
Indeed a central projection has Fourier support in the subgroup of finite conjugacy classes, since the coefficients are square summable and constant on classes.
This subgroup is torsion-free abelian by the [finite-orbit argument of C2183](Yin_C_A2183_v1.md#argument).
Its finitely generated subgroups have center of finite index by intersecting the centralizers of their generators.
In a product of the group-ring element with the projection, split the former over left cosets of this subgroup.
Any nonzero coset coefficient after removing the representative is injective by Fourier transformation on the finite-rank free abelian subgroup generated by its support.
A nonzero Laurent polynomial vanishes on a Haar null set by induction in the variables.
The coset outputs are orthogonal, proving the assertion.

If \(A_1A_2=0\) with both factors nonzero and \(A_2gA_1=0\) for every \(g\), then \(A_2\) kills the join of all left translates of the range projection of \(A_1\).
This is a nonzero central projection by invariance under all group unitaries, a contradiction.
Thus \(V=A_2gA_1\) works, since \(V^2=0\) and now (3) already has group-ring coefficients.
This proves the scalar test.
The two auxiliary groups \(C,N\) are torsion-free and amenable, the latter by its central cyclic extension of \(C\).
Direct products preserve the asserted group properties.

### Attaining the bound

In the two universal scopes, integrality makes the three nullities integers since the products are torsion-free and preserve finite presentation when required.
The spread bound forces equality.
Under failure use [C1394 with trivial central group](Yin_C_A1394_v1.md#an-actual-half-projection), including its [recursively presented construction](Yin_C_A1394_v1.md#a-recursively-presented-choice-without-computing-the-dimension).
It provides a projection \(p\) of trace \(1/2\) in the rational-coefficient regular closure on a finitely generated torsion-free group, recursively presented in the first row.
Adjoin a free cyclic generator \(s\) by free product.
Then \(V=(1-p)sp\) is square-zero of rank \(1/2\), since \(sps^{-1}\) and \(p\) are free projections of trace \(1/2\) with zero meet by [C124](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators).
This group is still finitely generated and torsion-free and in the first row still recursively presented, so it embeds into \(U\) there.
All relative inverses and traces persist by right coset decomposition.
Apply (2) and the integral sparsification.
This argument permits a common auxiliary kernel in the three tests.

## Current assessment

[Selected decision](#decision-reviewed-two-letters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:44 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-group equivalences, spread and realized differences, four by six test in the amenable case and sharp alternatives for the universal questions. |
| argument | [Argument](#argument) | Height truncation, central pieces, two equations, auxiliary dimensions, scalar reduction and half projection. |
| dependency | [C2188](Yin_C_A2188_v1.md#decision-reviewed-commutation-losses) | Projecting out the fixed columns. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated systems and generation by relative inverses. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Graphs with auxiliary kernels. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Sparsification, universal group and scopes. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite solutions dense in the regular kernel over an amenable group. |
| dependency | [C2183](Yin_C_A2183_v1.md#decision-reviewed-central-commutators) | Torsion-free finite-orbit subgroups are abelian. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Rational-coefficient regular half projection in both scopes. |
| dependency | [C124](Yin_C_A0124_v1.md#decision-free-cyclic-kernel) | Free projection intersection. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the second row to universal deletion. |

### Decision reviewed-two-letters

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:47 |
| status | proved |
| reason | The height bounds agree on the central pieces. The two equations for a square-zero element retain the same auxiliary nullity after taking graph systems, including when a half projection requires relative inverses. I accept the reviewed criteria. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-group equivalences, spread and realized differences, four by six test in the amenable case and sharp alternatives for the universal questions. |
| argument | [Argument](#argument) | Height truncation, central pieces, two equations, auxiliary dimensions, scalar reduction and half projection. |
| dependency | [C2188](Yin_C_A2188_v1.md#decision-reviewed-commutation-losses) | Projecting out the fixed columns. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated systems and generation by relative inverses. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Graphs with auxiliary kernels. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Sparsification, universal group and scopes. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite solutions dense in the regular kernel over an amenable group. |
| dependency | [C2183](Yin_C_A2183_v1.md#decision-reviewed-central-commutators) | Torsion-free finite-orbit subgroups are abelian. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Rational-coefficient regular half projection in both scopes. |
| dependency | [C124](Yin_C_A0124_v1.md#decision-free-cyclic-kernel) | Free projection intersection. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the second row to universal deletion. |
| review | [R2154](../audits/reviews/Yin_R_A2154_v1.md#finding) | Both single-group criteria, all three spreads and realizations, both universal scopes and the nine declared inputs at their uses. |
