---
author: Yin
---
# Stable classes of gapped kernels for every twist in dimensions up to five

On a quantum torus a finite Laurent matrix can have a kernel separated by a gap from all the other spectral values.
Its trace then determines its stable class in every dimension up to five, for every multiplier.
A spectral projection at a cut through a gap has no such restriction.
Already in dimension five the kernel classes omit a free quotient of rank fifteen in the full group of stable projection classes.

I obtained the result for Yin on 21 December 2026 UTC for [the distinction between exact kernels and spectral cuts](../strategies/Yin_S_A0103.md#route).
It combines the two ways of choosing a commuting sublattice in [C1183](Yin_C_A1183_v1.md#statement) and [C1184](Yin_C_A1184_v1.md#statement).

## Statement

Let \(\Lambda=\mathbb Z^n\), \(n\ge1\), let \(\sigma\) be a unitary normalized multiplier and put \(R=\mathbb C_\sigma[\Lambda]\), \(A=C^*_{r,\sigma}(\Lambda)\).
Use the central lattice \(Z\), largest commuting rank \(c\), unitaries \(u_a\) and summed trace \(\mathrm t\) of [C1183](Yin_C_A1183_v1.md#statement).
Put
\[
           k=\operatorname{rank}Z,\qquad
           b=\min\{c-k,n-c\},\qquad h=2^{n-1}.
\]
Thus \(2b\le n-k\).

Assume \(b\le2\), in particular allowing **every multiplier when \(n-k\le5\)**.

1. For a finite matrix over \(R\) with a gap at zero the kernel and range projections \(p\) satisfy
   \[
                   [p]=\mathrm t(p)[1_A]\quad\text{in }K_0(A).
                                                                    \tag{1}
   \]
   The range has a split finite free resolution over \(A\) by maps given by finite support matrices, with the last codomain restricted to the range.
   For \(b\le1\), in particular whenever \(n-k\le3\), the same holds for the kernel.
   In this case finitely many vectors of finite support in the kernel and their right translates span the Hilbert space kernel after closure.

2. Let \(S\) be the unital selfadjoint span of finitely many group unitaries whose indices generate \(\Lambda\).
   The conclusion (1) holds for gapped matrices over the ring obtained by closing \(R\) under gapped Moore–Penrose inverses in all matrix sizes.
   With [the gap and stabilization conventions of C1179](Yin_C_A1179_v1.md#statement) one has
   \[
   \begin{array}{c|cc}
     & K_0^\delta(S;A)& K_1^\delta(S;A)\\ \hline
     \delta=0 &\mathbb Z^h&\mathbb Z^h\\
     0<\delta\le1&\mathbb Z^{h+1}&\mathbb Z .
   \end{array}
   \]
   The comparison maps into the groups of \(A\) are injective.
   At positive gap their cokernels in both indices are free of rank \(h-1\).
   The entire cokernel comes from the kernel coordinate.
   The negative spectral projections of invertible Hermitian pencils generate all of \(K_0(A)\).
   Here the statements concern stable classes and group generation, with no bound on pencil size.

## Argument

### Passing to smooth coefficients

We need the ring \(\mathscr S_\Lambda\) of [C1184](Yin_C_A1184_v1.md#statement).
It contains the Moore–Penrose inverse of any gapped matrix over it.
Indeed it consists exactly of elements with a smooth orbit map in \(A\) for the action
\[
                         \gamma_w(u_a)=w^a u_a,\qquad w\in\mathbb T^n.
\]
These are isometric automorphisms by implementation with diagonal unitaries in the regular representation.
They act continuously on each element by polynomial approximation.
Rapid decrease implies norm smoothness by differentiation of the absolutely convergent series.
Conversely all derivatives of a smooth orbit map have bounded Fourier coefficients.
Integration by parts gives rapid decrease, since the coefficient of index \(a\) is a scalar times \(u_a\), first for polynomials and then by density.
The series recovers the element by Fourier uniqueness, tested by continuous linear functionals.

For a gapped \(Y\) the inverse \((Y^*Y)^\dagger\) is given by the holomorphic calculus with the function zero near zero and \(z^{-1}\) near the rest of the spectrum.
On fixed contours the resolvents of the orbit are smooth by the inverse rule, locally uniformly along the contours, so integration gives a smooth orbit also for this inverse.
This gives \(Y^\dagger=(Y^*Y)^\dagger Y^*\) in the same smooth algebra, in all rectangular sizes.
Equivalently the formula is the integral of the resolvent times \(z^{-1}\) around the positive cluster divided by \(2\pi\mathrm i\), by the spectral theorem.
The zero matrix has inverse zero in this convention.

### Two bounds on the commuting lattice

For \(c-k\le2\), [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) gives the assertions about the image, its resolution and the projection classes.
It also gives the kernel resolution for \(c-k\le1\).
We supply the other bound, including when both bounds hold but the better one comes from codimension.

Suppose \(n-c\le2\).
Use the [saturated image in C1183](Yin_C_A1183_v1.md#saturating-the-image) for \(Y\) with \(m\) rows.
That argument, up to applying the dimension bound there, gives a finite complex
\[
           0\longrightarrow F_l\longrightarrow\cdots
           \longrightarrow F_2\xrightarrow{X}R^m
                 \xrightarrow{d_1}F_0
\]
of finite free right \(R\)-modules exact at every place of positive degree.
Here \(R^m\) has degree one.
The matrix \(X\) is gapped over \(A\) and its range is the range of \(Y\).
In particular \(X X^\dagger=Y Y^\dagger\).

Using a commuting lattice of rank \(c\), [C1184](Yin_C_A1184_v1.md#statement) bounds the left flat dimension of \(\mathscr S_\Lambda\) over \(R\) by one.
After tensoring with \(\mathscr S_\Lambda\) the displayed complex is therefore exact in degrees at least two, since it computes positive Tor of \(\operatorname{coker}d_1\).
The image of \(X\) is a direct summand there by its smooth inverse on the support.
Thus the resolution onto this image splits successively, starting with the projective image itself.
The splittings persist on extension to \(A\), without requiring flatness of \(A\).
Alternating the free classes gives an integer times the unit for the range.
The partial isometry of \(Y\) gives the class of the kernel by subtraction from the class of the full domain.
Applying the trace gives (1).

When \(n-c\le1\), \(\mathscr S_\Lambda\) is flat over \(R\).
Begin with a finite free resolution of the algebraic kernel of \(Y\), follow its last map by inclusion in the source of \(Y\), and append \(Y\).
Tensoring now preserves exactness also at the source of \(Y\).
Starting with the projective smooth range of \(Y\) gives the desired splittings up the complex.
This proves the kernel resolution in the remaining case.
In either case giving this resolution, the last matrix onto the kernel has finite support and a bounded right inverse on the kernel over \(A\).
Its columns applied to the identity basis vector therefore have right translates spanning a dense subspace in the Hilbert space kernel, since the finite linear combinations of basis vectors are dense in the source.

### The two groups

We include the topological calculation, independent of \(b\).
For a basis of \(\Lambda\) let \(A_j\) be the reduced algebra on the first \(j\) directions, so \(A_0=\mathbb C\).
The copies in \(A\) are faithful by restriction to the subgroup Hilbert space and decomposition over its cosets.
Adjoining the next basis unitary realizes \(A_{j+1}\) as a crossed product \(A_j\rtimes_\alpha\mathbb Z\).
Indeed the next unitary acts by multiplying each of the earlier unitaries by a fixed phase.
The full crossed product maps onto \(A_{j+1}\) and this map intertwines the circle actions rotating the last unitary.
Averaging a positive element is faithful since every state gives a continuous nonnegative function on the circle, which must vanish if its integral vanishes.
The fixed algebra in the full crossed product is \(A_j\) by averaging finite sums and using density.
The map is faithful on that copy, so applying the averaging test to \(x^*x\) proves injectivity.

There is a path of such phase automorphisms to the identity by moving each phase along the circle.
This gives the identity map on both \(K\)-groups by the homotopies of the corresponding matrices.
I use the [Pimsner–Voiculescu sequence in Blackadar, V.1.3.1](../literature/pdf/Bla06--author-2017-02-08.pdf#page=439) for this automorphism of the unital \(C^*\)-algebra \(A_j\).
I checked the statement and the two inclusion arrows in the author revision of 8 February 2017, without rechecking the proof of [Pimsner and Voiculescu](https://jot.theta.ro/jot/archive/1980-004-001/1980-004-001-005.html).
It yields short exact sequences
\[
     0\longrightarrow K_i(A_j)\longrightarrow K_i(A_{j+1})
       \longrightarrow K_{1-i}(A_j)\longrightarrow0,\quad i=0,1 .
\]
The initial groups are \(\mathbb Z\) with unit generator and zero, by ordinary complex matrix rank and connectedness of the complex invertible groups.
Thus the sequences split as abelian groups by induction and lifting a basis of the free quotient.
For \(j\ge1\) both ranks are \(2^{j-1}\), and the class of the unit stays a member of a basis of \(K_0(A_j)\).

The algebraic words in \(S\) give exactly \(R\).
Hence [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) and (1) identify \(Z(S;A)\) with \(\mathbb Z[1_A]\), the reverse inclusion following from the zero pencil.
Every gapped matrix over the closure there has both projections over that closure, giving (1) again.
The group formulas, comparison and generation by negative projections follow from [C1179, parts 1–2](Yin_C_A1179_v1.md#decision-reviewed-gap-classification), using the unit summand just computed.
In particular arbitrary twists outside the bounds still have the indicated topological \(K\)-groups.
The kernel class computation outside the bounds is left open.

## Current assessment

[Selected decision](#decision-reviewed-five-dimensions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:58 |
| status | open |
| reason | I submit the combined bounds and the computation of the two stable groups, with the stronger bounds for a finite set of kernel generators kept separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, the two resolution ranges and the stable comparison groups. |
| argument | [Argument](#argument) | Smooth relative inverse, saturation and codimension bound, Hilbert space generation and topological calculation. |
| dependency | [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Free resolutions and saturation, dimension bound and analytic ranges. |
| dependency | [C1184](Yin_C_A1184_v1.md#statement) | Flat dimension for the full lattice from a commuting sublattice. |
| dependency | [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Kernel subgroup and relative inverse closure. |
| dependency | [C1179](Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Both indices, sign and kernel coordinates, comparison and generation. |
| dependency | [Bla06](../literature/pdf/Bla06--author-2017-02-08.pdf#page=439) | Theorem V.1.3.1 on the crossed product by one automorphism. |

### Decision reviewed-five-dimensions

| Field | Value |
| --- | --- |
| date | 2026-12-22T00:03 |
| status | proved |
| reason | I accept the proof and independent inspection. The two bounds cover every twist in dimensions up to five. Finite support generation of the kernel uses the smaller bound. The crossed product inclusion is specified by the diagram. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, the two resolution ranges and the stable comparison groups. |
| argument | [Argument](#argument) | Smooth relative inverse, saturation and codimension bound, Hilbert space generation and topological calculation. |
| dependency | [C1183](Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Free resolutions and saturation, dimension bound and analytic ranges. |
| dependency | [C1184](Yin_C_A1184_v1.md#statement) | Flat dimension for the full lattice from a commuting sublattice. |
| dependency | [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Kernel subgroup and relative inverse closure. |
| dependency | [C1179](Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Both indices, sign and kernel coordinates, comparison and generation. |
| dependency | [Bla06](../literature/pdf/Bla06--author-2017-02-08.pdf#page=439) | Theorem V.1.3.1 on the crossed product by one automorphism. |
| review | [R1136](../audits/reviews/Yin_R_A1136_v1.md#finding) | Both parts and all inputs, including the two inclusion arrows of the Pimsner–Voiculescu sequence. |
