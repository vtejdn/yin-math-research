---
author: Yin
---

# Independent review of recovery from a finite partition by full lamp projections

## Finding

At 2026-12-26T05:57 UTC I verified for Yin the complete [initial inputs of C1914 v1](../../claims/Yin_C_A1914_v1.md#decision-initial) dated 2026-12-26T05:55 UTC in the working tree.
I was the separate reviewing agent and took no part in developing the proof.
I first assessed the statement and argument against the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior verdicts on C1914.
I then checked the seven selected dependency decisions and the scope and relationship of each cited review.

**The claim holds as stated.**
The kernel projections and the entire indicated regular closure lie in the actual ambient division closure \(D_W\).
The argument requires fullness of the letters in \(D_K\) and uses no regularity of that ring.
It gives no decision on deletion of the local commutation condition for all torsion-free groups.

### Pencil and mark

The [review of C131 v2](Yin_R_A0165_v2.md#division-closure-criterion) is a self-review.
I checked the required algebraic step independently.
In evaluation order the auxiliary equations have a triangular block with diagonal entries \(1\) or \(S\), since a backward shift uses \(Sy=x\).
Its inverse is over \(\mathcal B\), so elimination gives the original matrix and an invertible summand by bounded invertible row and column changes over \(\mathcal B\).
For a column change \(T\), the map \(TP\) has kernel projection \(1-P\) and closed image \(T\operatorname{ran}P\).
Its Gram matrix plus \(1-P\) is invertible, giving the displayed transport of the projection.

The [C379 v3 review](Yin_R_A0312_v2.md#local-block-recovery) covers the affiliated inclusions, product trace and matrix inverse step.
For any finite partition, independence on distinct sites and vanishing trace for nonzero shift powers give precisely the same trace on every word as in the height representation.
Faithfulness identifies the generated tracial algebras and bounded spectral calculus gives the fiber kernels.
With \((Sx)_i=x_{i-1}\), site \(j\) reads \(\omega_{i+j}\) at height \(i\), so the past used in (2) is on the correct side.
For a square matrix \(X\) over \(D_W\) invertible in the affiliated matrix algebra, the first diagonal entry of \(X^*X\) has zero kernel by injectivity of the first column.
It is a scalar affiliated unit by finiteness.
Its Schur complement is again an affiliated unit, so induction gives the Gram inverse and then \(X^{-1}\) over \(D_W\).

Write \(T_v\) for composition in reading order along \(v\).
If \(w\) maximizes \(\dim T_w(0)\), then \(T_w(0)\subseteq T_w(T_v(0))\) for every finite \(v\), and maximality gives equality even when the maximum is zero.
This equality retains every possible last column, hence every continuation.
Zeros can be prepended to later starts.
At the right end, \(C x_i=0\) is exactly the missing next equation after extension by zero.
After imposing the later-coordinate zeros, adding \((x_i)_j=0\) raises rank precisely when that coordinate is nonzero on some solution.

### Exact finite computation and the marker

For each fixed coefficient tuple a basis of the finite extension of the rational function field gives fixed multiplication matrices.
Restriction of scalars multiplies both ranks by its degree, as seen on the image spaces.
Clearing the fixed denominators preserves these ranks over the rational function field.
Every larger minor stays identically zero at every specialization, whereas a nonzero maximal minor survives somewhere on the grid by the degree bound in each variable.
The two maxima may be taken separately.
This is an existence argument for each tuple, with no numerical comparison oracle for complex inputs.

In the resulting integer matrix \(B\), columns can interact in \(B^{\mathsf T}B\) only within the same or adjacent layers.
Real positivity identifies the multiplicity of zero in its characteristic polynomial with nullity, including rank zero.
The determinant expansion for \(d=O(L)\) with polynomially bounded entries gives the stated exponential coefficient bound.
The central binomial estimate gives at least \(c L^{C_2}/\log L\) primes up to \(L^{C_2}\) for large \(L\) and some fixed \(c>0\).
Removing \(d+1\) possible small primes still leaves a product exceeding twice the bound for sufficiently large fixed \(C_2\), enlarged for small lengths since \(L\ge2\).
For \(0\le j,k\le d<q-1\), the exponent \(q-1-j+k\) is divisible by \(q-1\) exactly for \(k=j\).
The multiplicative group is cyclic by combining the maximal prime-power orders and counting roots of the exponent polynomial, the same argument as in [C1907's review](Yin_R_A1872_v1.md#finding).
The matching sum is \(q-1=-1\) modulo \(q\), verifying the sign in coefficient extraction.

At each row all prior columns larger than a legal choice are in the retained window.
Their count gives exactly the new inversions, and an unused departing column can never be filled.
Thus merging equal subsets preserves the signed determinant sum.
The number of subsets is bounded independently of the input length, and the counters and residues are polynomially bounded.
The number of nested loops is fixed, and each input scan takes polynomial time.
This meets both computational bounds.

For \(h=|w|\), multiplying the \(h\) finite expressions for one through the corresponding letters on distinct sites gives fullness of the word projection in the algebraic product.
The aligned blocks are independent, with marker probability \(p\in(0,1)\), so the probability of missing it in \(m\) trials is \((1-p)^m\).
Countably many heights preserve the conull assertion.
The [C1913 review](Yin_R_A1878_v1.md#finding) covers precisely these grouped sites, the full marker, zero intervening blocks, a current-block parameter and the ambient inverses.
In particular its supported encodings cancel on successive consistent visits, and exhaustion by finite coded intervals with bounded path length gives full range support for \(I-T\) with transition matrix \(T\).
Here the marker itself is fixed, the intervening blocks give the read-only word, and only the first letter of the current block is used.
The resulting diagonal element acts by the translated test at every height, yielding \(E\) over \(D_W\).

### Passage from finite intervals to the kernel

Within the zero-extended interval kernel, filtration by the last allowed coordinate gains either zero or one dimension, detected by that coordinate functional.
This counts exactly \(k_N\) marks.
Stationarity translates each probability to the origin with past length \(i-1\), where the events increase to the finite-support event.
Cesàro averaging over heights and summing over coordinates gives (3) with the unnormalized matrix trace.

Every interval solution extends by zero into the full kernel, so the compression of \(P\) to the interval fixes each such solution.
The compression is a positive contraction whose range satisfies the interior equations.
Adding the two boundary rows of \(b\) equations recovers the finite kernel, proving both bounds in (4), also for \(N=1\).
For the augmented system \(Ax=Ex=0\) all finite kernels vanish by the last nonzero coordinate.
The extra equations are diagonal and stationary with the full past retained, so the same bounded boundary loss divided by \(N\) proves \(P\wedge(1-E)=0\) by trace faithfulness.

Thus \(\ker\bigl(A(1-E)\bigr)=\operatorname{ran}E\).
The range support of \(A(1-E)\) lies under that of \(A\), and both have trace \(n-\mathrm t(E)=n-\mathrm t(P)\).
Faithfulness gives their equality.
The Gram operators in the two displayed recovery formulas are injective on their supports and act as identity on the complementary projections.
Polar decomposition therefore gives \(Q\) and \(P\) using actual affiliated inverses, with no lower bound on the nonzero singular values.

### Graphs, applications and sources

On affiliated columns the image of a matrix equals its final support module by relative inversion.
For the coordinate map \(J\), the kernel inside \(P\mathcal U^n\) is \(P_0\mathcal U^n\).
Consequently \(J(P-P_0)\) has initial support \(P-P_0\) and the same image as \(JP\), proving the coordinate projection step by the preceding Gram formula.
In (5), \(A^*\mathcal U^b\) is the initial support module of \(A\) and \(\ker A^*\) is the complementary final support module.
Hence \(Ay\) must equal the final support applied to \(x\), and the first condition makes this solution unique.
The recursion uses only finite systems over \(\mathcal B\), including adjoints by the relative inverse identity.
For the graph column the Gram matrix is \(I+T^*T\), an affiliated unit even for unbounded \(T\).
Right multiplication of the lower left block by the inverse of the upper left block recovers \(T\) over \(D_W\).
Applying the same argument to \(T^\dagger\) then gives the kernel projection \(I-T^\dagger T\) of \(T\) over \(D_W\).

The [C398 review](Yin_R_A0340_v1.md#whole-finding) and the [regular closure definitions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) supply uniqueness of supports and relative inverses in a proper regular involutive ring.
The support equations persist under inclusion, so the union of finite scalar relative inverse expressions is exactly the regular closure.
I used the [finite trace support criterion](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) at its recorded scope.
No graph localization hypothesis is needed here.

For \(K=K_i^m\) in C1896, the [reviewed compression estimate](Yin_R_A1860_v1.md#finding) gives an invertible sum of conjugates of each nonzero projection, which directly implies fullness in \(D_K\).
This uses the division closure conclusion for the specified family, without extrapolating from simplicity of a regular closure alone.
Finite-spectrum projections are given by Lagrange interpolation, subject to the stated partition hypothesis.
For two positive letter probabilities the Bernoulli law has full support, as required for the [C173 comparison](Yin_R_A0176_v1.md#two-run-kernel).
Its periodic obstruction concerns the smaller intrinsic division closure and plays no role in the positive inclusion.
I found no unresolved source requirement for these uses.
This review covers the cited interfaces and the whole proof of C1914, without reauditing the general foundations of affiliated operator theory or the other conclusions of the dependency claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1914 v1 statement](../../claims/Yin_C_A1914_v1.md#statement) | All finite full partitions, arbitrary fixed complex coefficients and matrix sizes, ambient recovery, regular closure, group and spectral applications. |
| [Finding](#finding) | [C1914 v1 argument](../../claims/Yin_C_A1914_v1.md#argument) | Whole argument (1)–(5), including linearization, the finite past, exact rank computation, grouped marker, trace bounds, range recovery and every relative inverse layer. |
| [Finding](#finding) | [C1913 v1](../../claims/Yin_C_A1913_v1.md#decision-reviewed-marker-program) | Grouped sites, one full marker, arbitrary finite alphabet, current parameter, logarithmic work space, polynomial time and ambient accepting projection. |
| [Finding](#finding) | [C379 v3](../../claims/Yin_C_A0379_v3.md#decision-reviewed-local-blocks) | Affiliated embeddings, product trace, height convention and closure under actual matrix inverses over the scalar division closure. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Algebraic block linearization and encoding an inverse shift with a positive shift pivot. |
| [Finding](#finding) | [C1907 v1](../../claims/Yin_C_A1907_v1.md#decision-reviewed-conjugate-involutions) | Exponent and root-count argument for cyclicity of a finite field's multiplicative group. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Actual support projections, uniqueness of relative inverses and generation of the regular closure. |
| [Finding](#finding) | [C1896 v1](../../claims/Yin_C_A1896_v1.md#decision-reviewed-compressions) | Simplicity of the actual division closure for the specified direct powers and iterated wreath products. |
| [Finding](#finding) | [C173 v1](../../claims/Yin_C_A0173_v1.md#decision-two-run-kernel) | Intrinsic binary nonmembership at full support, for comparison only. |
