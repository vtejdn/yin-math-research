---
author: Yin
---

# Singular laws at small regular norm

## Finding

At 2026-12-24T20:13 UTC an independent agent for Yin checked the full [C1762 v1 proposal](../../claims/Yin_C_A1762_v1.md#decision-initial) and found no mathematical gap.
The reviewer had no part in development and examined the fixed proposal, C1761 v1 through its initial decision and the other cited prerequisites at their invoked passages.
No proposer dialogue, defense, strategy or earlier review of this proposal informed the finding.
The scope ends at this claim and includes no Task completion assessment.

### Representation and constants

The tree substitutions preserve distinct labels within each entry, and the column unitary conjugates the absolute value.
Restriction to the identity coset preserves the diagonal trace and realizes the full norm because the other cosets give identical copies.
The square of the Hermitian dilation has diagonal blocks \(BB^*\) and \(B^*B\).
Tree paths connect the types at each coordinate, and the remaining edges generate all coordinates in both directions.
This verifies simplicity, connectivity, the weight condition and the free right action required in the infinite case.

I checked the geometric estimate including cancellation at the extra neighbor.
Replacing the middle vertex between two line contacts preserves geodesicity and leaves one attachment for the third arm.
The lifted orbit path produces a second branch far enough from that arm to exclude any additional contribution there.
The two possible line contacts differ by two indices, and each incident weight to the extra neighbor has square at most \(u_d-2<64/25\).
The resulting squared gain less the three tip losses, divided by four, is at least \((2^{10}/25-9)2^{-2d-16}/4>2^{-2d-14}\).
The projection error \(2R\) gives the signed displacement error \(5R\) by comparison at one end.
Comparing a vertex with the earlier of the two equivalent line points doubles this error, giving the lower increment \(L-10R=4R+10\) and upper increment \(W\).
The band of \(W+1\) balls of radius \(R\) therefore bounds the number of cyclic orbits by \(J\).

The dimension bound holds even after summing over all infinite blocks.
C1761 applies separately with the number \(d_i\) of types in each block since \(u_d\le u_{d_i}\).
The bounds \(R,W,J\) increase with the argument, and \(J(s+1)>2J(s)\) for \(s\ge1\), so \(\sum_i J(d_i)\le J(d)\).
For an edge the projection difference is at most \(1+2R\), giving the asserted exponent bound after allowing \(W\) for the initial representatives.
Each column type contributes one equal diagonal entry per subgroup coset to the Fourier trace, including for the projection at zero.
This verifies division by the index, or by the group order for a finite block.
An isolated column contributes one unit at zero and an isolated row contributes no column mass.

### Logarithms and torsion-free conclusions

At generic rank \(r>0\) the only nonzero singular value of the \(r\)-th exterior power is the product of the positive singular values.
Its square is the sum of squared minor moduli, a nonzero Laurent polynomial on the circle.
The unit-root calculation in C1713 applies after rotation, since \(|1-\rho e^{it}|^2\ge 2\rho(1-\cos t)\) gives the integrable logarithmic majorant as \(\rho\) increases to one.
Factoring the polynomial therefore yields a finite logarithmic integral, with algebraicity after exponentiation and trace division for algebraic coefficients.
An integral leading coefficient of modulus at least one gives nonnegativity.
Rank zero contributes zero logarithm, and the exceptional rank drops of nonconstant symbols have circle measure zero.

The finite kernel in C1368 vanishes by torsion-freeness, which also excludes every element whose square belongs to that kernel except the identity.
Thus an infinite block group is cyclic.
For \(g=h^a\), repetition of the tree and label path in the appropriate direction gives \(|b|(L-10R)\le 2d|a|+2R\le C\) for a label \(h^b\).
Using the generator removes the index factor, and block addition only needs the marginal law of each symbol.
The integral coefficient bound follows by a column test, and every listed symbol occurs over \(\mathbb Z\).
Generation forces the exponent tuple to be primitive in a nontrivial block.
The finite Bézout tests are sufficient because a successful generator has infinite order, and the resulting symbol still undergoes the norm test.
The squared norm maximum uses polynomial conditions with rational coefficients on compact real spheres after separating real and imaginary parts and replacing \(z^{-1}\) by \(\bar z\).
The recorded Cos00 elimination theorem suffices for this maximum, and polynomial root isolation suffices for the minor formula.

For \(q=3^{k-1}t<1\), a positive singular value at most \(t\) forces every \(r\)-rowed minor to have modulus at most \(q\) since the other \(r-1\) positive singular values are below three.
A nonzero shifted minor of degree \(s\le D\) outside all the indicated disks would have modulus greater than \(q^{s/D}\ge q\) for \(s>0\), while a nonzero constant has modulus at least one.
Each radius \(\delta<1\) disk cuts off at most \(\arcsin(\delta)/\pi\le\delta\) of the circle.
The union bound with multiplicity \(k\) gives (3), and \(q\ge1\) follows from the rank bound.

### Source scope

The cited group and circle calculations supply the stated interfaces.
I used the recorded Cos00 theorem and its locator without auditing the original elimination proof.
The local argument proves the one-variable Jensen formula for polynomials, whose separate literature attribution I could not confirm from the scoped passages.
This attribution check remains distinct from mathematical validity.
The proposal's initial C1761 dependency points to an open decision, so an accepting decision should select the applicable proved support for the same geometric argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1762 statement](../../claims/Yin_C_A1762_v1.md#statement) | All group, coefficient and norm hypotheses, measures, ranks, logarithms, finite tests and estimate (3). |
| [Finding](#finding) | [C1762 argument](../../claims/Yin_C_A1762_v1.md#argument) | Complete proof from the connected cover to the positive singular mass bound, including normalization and effective constants. |
| [Finding](#finding) | [C1761 statement](../../claims/Yin_C_A1761_v1.md#statement) | Norm threshold, geometric constants and free action conclusion used on infinite blocks. |
| [Finding](#finding) | [C1761 argument](../../claims/Yin_C_A1761_v1.md#argument) | Tripod, second branch, projection estimates and cyclic orbit count at the invoked scope. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#virtually-cyclic-vertices) | Finite kernel and orientation argument for the torsion-free case. |
| [Finding](#finding) | [C1713](../../claims/Yin_C_A1713_v1.md#an-integral-product-with-independent-orders) | Logarithmic mean of a linear factor at a unit root. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Rational-coefficient quantifier elimination for the squared norm maximum. |
