---
author: Yin
---
# Stable kernel classes and comparison groups on quantum tori

## Finding

At 2026-12-22T00:01 UTC I independently checked the [statement](../../claims/Yin_C_A1185_v1.md#statement) and [argument](../../claims/Yin_C_A1185_v1.md#argument) of C1185 v1 for Yin at Git blob `0789591966f9c6072a6f1ca8b8915821a8c44833`.
I worked in an isolated agent context and took no part in developing or repairing the proof.
I formed my findings from the candidate and its mathematical inputs before consulting assessments or prior reviews.
Both parts follow, including the distinction between the bounds for projection classes and finite support generators.
This finding concerns the Claim alone.

### Smooth coefficients and the two bounds

The diagonal action on the regular basis multiplies each shift by its character, independently of the twist.
Density gives norm continuity and identifies the Fourier subspace at \(a\) with \(\mathbb C u_a\).
Differentiation in each circle variable bounds every power of the corresponding coordinate times the coefficient.
This gives rapid decrease, which in turn gives absolute norm convergence after every derivative and recovers the orbit by scalar Fourier uniqueness.
For \(Y^*Y\) the spectrum is constant along the orbit, so fixed contours separate the positive spectrum from zero.
Derivatives of the resolvent are bounded on these compact contours, and the integral gives the inverse on the positive part and zero on the kernel.
Multiplication by \(Y^*\) gives the rectangular inverse in the smooth algebra, including the zero case.

The two nonnegative integers \(c-k\) and \(n-c\) sum to \(n-k\).
Their minimum is at most two for \(n-k\le5\) and at most one for \(n-k\le3\).
C1183 gives the range resolution and both classes when \(c-k\le2\), and the kernel resolution when \(c-k\le1\).
Its construction of the saturated image uses neither bound.
In particular \(pX=X\) and \(Y=XT\) there give \(XTY^\dagger=p\) for \(p=YY^\dagger\).
Thus \(X\) has closed range with the same projection, and adjoining the equations for the saturation makes the free complex exact at degree one.

With \(K=\Lambda\) and a commuting subgroup of rank \(c\), C1184 bounds the left flat dimension by \(\max(0,n-c-1)\) without a primitivity assumption.
For \(n-c\le2\) the tensor complex for \(\operatorname{coker}d_1\) is therefore exact from degree two up.
The image of \(X\) is the summand cut out by \(XX^\dagger\) already over the smooth algebra.
Splitting onto this summand makes the next kernel projective, and iteration gives a resolution whose splittings and image inclusion survive extension to \(A\).
The alternating sum uses the original free ranks.
For \(Y\) with \(s\) columns, polar decomposition gives kernel class \(s[1_A]-[p]\), and the summed trace recovers both integer coefficients.

For \(n-c\le1\) flatness preserves exactness at the source of \(Y\) in the complex obtained from its algebraic kernel.
Splitting first onto the smooth range of \(Y\) therefore gives the kernel resolution as well.
Whenever \(b\le1\), composing a section of the last surjection in the kernel resolution with the kernel projection gives a bounded matrix over \(A\).
Hence the last matrix with finite support maps onto the whole regular Hilbert space kernel.
Its values on the standard basis are right monomial translates of its columns at the identity, so their span is dense in that kernel.

### Stable groups

Right monomial translation identifies each coset copy of the subgroup representation with its regular representation.
Powers of the next basis unitary implement the action of \(\mathbb Z\), and the resulting map from the full crossed product is onto.
Rotation of that unitary intertwines the circle averages.
Finite sums have average in the coefficient algebra, on which the map is faithful.
For a positive element of the kernel, the average is therefore zero, forcing every state to vanish on the element by continuity and positivity along the circle.
This proves injectivity for each twist.

The phase path acts continuously on each polynomial and hence on the completion by isometry.
Both \(1-\alpha_*\) maps vanish.
The map \(K_i(A_j)\to K_i(A_{j+1})\) induced by inclusion is therefore injective with cokernel \(K_{1-i}(A_j)\) for \(i=0,1\).
Lifting a basis of each free quotient extends the preceding basis, preserving the unit in degree zero.
Starting with ranks \((1,0)\) gives \((1,1)\) at the first step and doubles both at every later step.

The words in the generators and adjoints span \(R\) since all twisting factors are nonzero.
The zero pencil supplies the unit kernel class, so (1) and C1178 give exactly \(\mathbb Z[1_A]\) as the image of the algebraic group of the inverse closure.
Both projections of a gapped matrix over that closure belong to it, giving (1) there by the trace.
At \(\delta=0\) C1179 identifies the groups with ordinary \(K_0(A),K_1(A)\), including generation by negative projections in degree zero.
For \(0<\delta\le1\) comparison with \(K_j^\delta(A;A)\) includes the unit summand into \(K_0(A)\) on the kernel coordinate and acts identically on the additional even coordinate.
Thus the two source ranks are \(h+1\) and \(1\), and both cokernels are free of rank \(h-1\), including zero at \(n=1\) and fifteen at \(n=5\).

### Evidence and source scope

I checked the applications against [R1134](Yin_R_A1134_v1.md#finding), [R1135](Yin_R_A1135_v1.md#finding), [R1129](Yin_R_A1129_v1.md#finding) and [R1130](Yin_R_A1130_v1.md#finding), using their coverage of the underlying results.
Restoring each initial selector and omitting its later decision in memory reproduced all four reviewed blobs, including `76eebc2b34027cd47ece3204699d831d0755cc7e` for C1184.

I checked Blackadar's author revision of 8 February 2017 for [holomorphic calculus](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=65), [continuous calculus](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=71), [full crossed products](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=223) and the [Pimsner–Voiculescu sequence](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=439).
The line defining \(\iota\) below the diagram in V.1.3.1 prints \(\otimes_\alpha\).
Both targets in the diagram use \(\rtimes_\alpha\), and II.10.3.7–10 identify the inclusion into that full crossed product for a discrete group.
I accept the sequence with these inclusion maps, without auditing the original theorem's proof.
I found no unresolved source issue affecting the argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1185_v1.md#statement) | Both classes, the separate resolution bounds, Hilbert space generation, inverse closure, groups and comparison at all stated parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1185_v1.md#argument) | Whole proof from the smooth orbit criterion through the two lattice bounds, split resolutions, crossed products and group computations. |
| [Finding](#finding) | [C1183](../../claims/Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Part 1 for the central rank bound and the unrestricted finite free resolutions and saturation through equality of analytic ranges. |
| [Finding](#finding) | [C1184](../../claims/Yin_C_A1184_v1.md#statement) | Left flatness and left flat dimension at most one for the full lattice with commuting rank of codimension at most one and two respectively. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Gapped rectangular matrices and part 1 for the image of the inverse closure in the ambient projection group. |
| [Finding](#finding) | [C1179](../../claims/Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Parts 1–2 for indices zero and one, identity stabilization, negative projection generation and comparison on the kernel coordinate. |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=439) | V.1.3.1, printed p. 431, for the automorphism and both inclusion arrows, with II.10.3.7–10 for the crossed product convention. |
