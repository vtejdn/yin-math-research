---
author: Yin
---

# Independent review of recovery for a finite partition of commuting lamp laws

## Finding

At 2026-12-26T06:01 UTC I independently checked the full statement and argument selected by [C1915 v1](../../claims/Yin_C_A1915_v1.md#decision-initial), including the example and all five direct dependencies at their stated scopes.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the fixed mathematics and the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) before checking the selected decisions and review coverage of the inputs.
I find the proof correct.
It establishes ambient recovery for the specified observations and leaves the general deletion question in A0003 open.

### Conditional ranks and the finite past

The joint spectral measure includes the label since the projections are orthogonal, sum to one and commute with the selfadjoint tuple.
The product trace on distinct sites and the identity \(\tau(gS^k)=0\) for each bounded lamp coefficient \(g\) and \(k\ne0\) give the independent height representation used in C1611.
Conditioning on a finite label word gives the product of the normalized corner laws, since every label has positive trace.
The auxiliary columns in C1914 use the original bounded generators, with \(Sy=x\) for an inverse shift.
Their triangular block is invertible with polynomial inverse, so elimination and the projection formula for an invertible column change transfer recovery from (3).

For a polynomial nonzero at a point of the product support, freeze its last tuple at that point.
Induction gives a nonzero evaluation for almost every preceding tuple list, so (1) at the last site and Fubini give almost sure nonvanishing.
A maximal nonzero minor therefore witnesses the maximum rank almost surely, with rank zero automatic if all entries vanish.
For each fixed pencil only countably many intervals, words and endpoint tests are needed.
This avoids any simultaneous assertion for uncountably many polynomials.

The reachable dimension is the nullity lost by setting the terminal column to zero.
Prepending a finite past enlarges the reachable space by zero padding.
For a maximizing word the enlargement has the same dimension almost surely, hence gives the same space with the **same realized tuples** on the suffix.
This suffices even when that space varies with the tuples.
The last nonzero coordinate test adds \(Cy_i=0\) and vanishing after \(j\) in the final column, then checks whether imposing \((y_i)_j=0\) increases rank.
Both ranks are almost surely fixed by the labels.
The one-label case gives a constant mark, even for maximum reachable dimension zero.

### The finite rank computation

Each site contributes variable entries to only a bounded number of affine rows, giving a uniform degree bound per tuple for every minor.
On the space of polynomials of that degree, a basis for the span of support evaluations has the same common kernel as all support evaluations.
Applying this separately at every site preserves detection of a nonzero minor.
Different ranks may use different witnessing assignments.

All sampled coefficients lie in one finitely generated field.
Restriction to a rational function field multiplies ranks by the fixed extension degree.
Clearing one nonzero common denominator preserves these ranks, and integer specialization cannot increase them since the larger polynomial minors vanish identically.
The grid in C1914 detects a maximizing minor separately for each assignment by the linear degree bound in the length.
At each grid point the coefficient of lowest degree in each real Gram determinant is positive, at degree \(d-\operatorname{rank} B_\xi\).
Thus (4) gives the maximum rank there even in a tie or when every matrix is zero.
The extra factor in the coefficient bound is at most \((\max_a |T_a|)^l\), absorbed by increasing the constant in the logarithmic bound \(O((l+2)\log(l+2))\).

In the Gram matrix a row for layer \(i\) uses original equations from layers \(i,i+1\), including the fixed terminal constraints at the end.
The fixed scalar blocks preserve this locality.
Branching once per new site and summing only after its last use counts each assignment once and prevents inconsistent choices within a determinant.
The used columns in the bandwidth window determine every inversion sign, since all earlier columns outside it must already be used and all later ones outside it are untouched.
Consequently the merged residues sum precisely the signed permutation terms for the assignments.
The number of table entries is bounded independently of \(l\), with logarithmically many bits per residue.
For primes \(q>d+1\) the coefficient extraction has no exponent collisions, and the polynomial prime bound of C1914 can be increased to cover the enlarged integer bound.
Scans and the fixed number of polynomially bounded loops preserve polynomial time and logarithmic work space.
The choice of constants is existential for each pencil.

### Ambient recovery

For a nontrivial alphabet the grouped marker has positive probability and is full by multiplying the finite single-site expressions for the identity.
Independent aligned past blocks almost surely contain such a marker.
Its fixed word, the intervening blocks and the first letter of the current block give precisely the input allowed by C1913.
The conversion between block and site lengths has fixed overhead.
The resulting diagonal projection \(E\) marks the actual finite kernel vectors by their last coordinates.

For \(N\) input layers the finite nullity counts restricted marks by successive coordinate increments.
Stationarity and increasing available past give convergence of its expected value divided by \(N\) to the summed trace of \(E\) by Cesàro averaging.
If \(k_N\) is the finite nullity and there are \(m\) output rows per layer, the trace of the compressed kernel projection lies between \(k_N\) and \(k_N+2m\).
Indeed the finite solutions extend by zero, and the restrictions of full solutions already satisfy every interior row.
The expected trace per layer therefore has the same limit.
Adding \(Ex=0\) leaves no nonzero finitely supported kernel vector by the last coordinate test.
The same boundary estimate gives zero full kernel for this augmented system since \(E\) acts diagonally even when it depends on an unbounded past.
Thus \(A(1-E)\) has kernel projection \(E\), and its range has the same closure as that of \(A\) by inclusion and equality of traces.
The two Gram inverses in C1914 are actual units on adding the complementary projections.

For a coordinate map \(J\) on a solution space with projection \(P\), adjoining \(Jx=0\) gives \(P_0\le P\), and \(J(P-P_0)\) has kernel projection \(1-P+P_0\).
This recovers the projection onto the image module over affiliated operators.
In C1914 (5), \(y=A^*z\) imposes initial support and \(A^*(Ay-x)=0\) fixes \(Ay\) to the final support applied to \(x\).
These conditions characterize the relative inverse in both directions.
The graph projection then recovers each expression from its lower left block by right multiplication by the affiliated inverse of its upper left block.
This covers every finite layer and rectangular matrix, including kernel projections via \(1-A^\dagger A\).

### Scope and example

Real and imaginary parts of the stated normal tuple commute, and a single real atomless law satisfies (1) by finiteness of the roots of a nonzero polynomial.
In one variable a conditional law with an atom must by (1) be concentrated there, so finitely many labels cannot cover infinitely many atoms.

The nontrivial projection implies \(J\ne\{1\}\), so C1896 applies with \(\Lambda=\mathbb Z\) and powers one and two.
The three orthogonal pieces are nonzero and full, and the finite expressions for fullness survive inclusion into the product with the new cyclic group.
Writing \(t=\tau(b)\), both endpoint traces are \(t(1-t)=\theta\in(0,1/4]\).
The remaining law is \(1/2+\cos(s)/8\) for uniform angle \(s\), atomless with support \([3/8,5/8]\).
C1603 gives the actual inverse and identifies the kernel projection with the product of the spectral projections at one at sites \(0,k\) and at zero at all intermediate sites.
Its trace is \(\theta^2\theta^{k-1}\), including for \(k=1\).
C1611 applies to the infinite support and the translation action of \(\mathbb Z\), excluding this nonzero kernel projection in the smaller division closure.
The larger closure contains it and all the asserted matrix operations.
The torsion-free assertion follows from free product normal form and the torsion-free bases and quotients, conditional on the initial group and projection.

### Source coverage

I checked the cited mathematical passages against their uses and verified the selected decisions and matching independent review bindings in [R1878](Yin_R_A1878_v1.md#finding), [R1879](Yin_R_A1879_v1.md#finding), [R1571](Yin_R_A1571_v1.md#finding), [R1563](Yin_R_A1563_v1.md#finding) and [R1860](Yin_R_A1860_v1.md#finding), respectively in the order of the five dependencies below.
I found no missing substantive source for this argument.
This check concerns the stated uses of the established inputs and does not repeat the audits of their entire dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1915 v1 statement](../../claims/Yin_C_A1915_v1.md#statement) | All conditional laws, full partitions including one part, matrix and regular closure assertions, normal tuples and single real observations. |
| [Finding](#finding) | [C1915 v1 argument](../../claims/Yin_C_A1915_v1.md#argument) | Whole argument including the common conull set, reset, sampling, determinant sum, resource bounds, recovery and geometric example. |
| [Finding](#finding) | [C1913 v1](../../claims/Yin_C_A1913_v1.md#decision-reviewed-marker-program) | Grouped shift, full marker, intervening word and current parameter, program bounds and ambient projection. |
| [Finding](#finding) | [C1914 v1](../../claims/Yin_C_A1914_v1.md#decision-reviewed-full-alphabet) | Affine reduction, finite rank and modular computations, boundary estimates, range formulas and relative inverse graphs. |
| [Finding](#finding) | [C1611 v1](../../claims/Yin_C_A1611_v1.md#decision-reviewed-atomless-replacement) | Independent height representation and the geometric obstruction for the intrinsic division closure. |
| [Finding](#finding) | [C1603 v1](../../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Scalar construction (3) and (4), actual inverse, endpoint product and trace for every positive power. |
| [Finding](#finding) | [C1896 v1](../../claims/Yin_C_A1896_v1.md#decision-reviewed-compressions) | Simplicity of the actual division closures of the free product with the integers and its direct square. |
