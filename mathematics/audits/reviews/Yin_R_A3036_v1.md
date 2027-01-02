---
author: Yin
---

# Sharp separation from the six-lamp coefficient in every size

## Finding

At 2027-01-02T07:02 UTC an isolated agent for Yin independently checked the entire statement and argument of C3042 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules without prior assessments, reviews or development discussion.
The proof establishes (2)–(4) and the asserted sharpness with the summed matrix trace.

### Specialization and logarithms

Both \(N\) and \(G\) are locally indicable, by testing a nontrivial finitely generated subgroup first in the quotient and then in the kernel if the image is trivial.
In [C513](../../claims/Yin_C_A0513_v1.md#statement) only the trivial finitely generated subgroup can have finite abelianization here.
This supplies division, the logarithmic ring inclusion and the injective square matrix hypothesis over \(\mathbb C N\) for [C3041](../../claims/Yin_C_A3041_v1.md#statement).
I use isometries in the group von Neumann algebra as in that input.
Elimination identifies the trace \(b\) with the dimension of the image over \(D_G\).
The zero projection gives empty columns and both bounds directly.

The finite-index step for (1) works even if the six generators span a nonprimitive sublattice.
Over the fraction field of \((\mathbb C J_0)[t]\), multiplication by \(p\) on the localized finite free algebra remains injective, so its determinant is a nonzero polynomial in the smaller ring.
The adjugate on the identity makes this determinant \(pq\) in \((\mathbb C J)[t]\).
The [individual tests in C2622](../../claims/Yin_C_A2622_v1.md#individual-polynomial-tests) allow all the extra independent coordinates of \(J_0\).
Their Haar law is preserved by subgroup inclusion.
Boundedness of \(q(D)\) transfers the negative logarithm estimate to \(p(D)\), and injectivity of the product rules out a zero factor on a set of positive measure.

For the specialized basis, the degree-zero and leading coefficients of square minors give \(a\ge\max_i\operatorname{rank} B_i\), hence \(a\ge\lceil b/2\rceil\).
The projection formula preserves the image over the fraction field and almost everywhere after substitution.
For \(a>0\), clearing a nonzero minor of order \(a\) gives a numerator covered by (1) and a bounded denominator nonzero almost everywhere.
The minor is bounded above in modulus by the product of the \(a\) positive singular values in each rank-\(a\) fiber.
The common upper norm bound therefore gives an integrable negative logarithm for the smallest one.
Equality of output Grams transfers the positive law to \(W_0\).

C3041 (1) bounds the kernel dimension on the original range by \(b-a\).
Its (3) uses one test for each \(T\), with the same specialization and cost for all \(T\).
The appended rows make the input Gram strictly positive and the specialized zero singular values contribute exactly \(-(b-a)T\) to its half log trace.
Replacing the regularized log by the truncated log costs at most \(b\log(2)/2\).
Thus the primitives of \(a-\Delta_{e^{-u}}(W)\) are bounded above.
Monotonicity puts the entire positive part before any negative part, giving the required integral even if \(r(W)>a\).

For a graph, \(H=(I_k+X^*X)^{-1/2}\) takes values in the domain of \(X\).
The kernel of \((I-E)H\) loses at most \(\mathrm t(I-E)\) dimensions.
On it the bounded graph restriction \(W\) has norm at most \(s\), so [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applies to \(W\) even for unbounded \(X\).
This proves the threshold comparison including \(s=0\).
For \(k=1\) full rank gives an affiliated unit.
The integral controls its negative logarithm and [the ring property in C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) controls the positive part after bounded subtraction.

### Limits and equality

The [two actions of C3035](../../claims/Yin_C_A3035_v1.md#smooth-input-and-remaining-group-operations) and [specified extensions in C3040](../../claims/Yin_C_A3040_v1.md#across-the-scales-and-the-signed-action) preserve the pulled-back length and the six independent lamps.
Both enlarged tuples have locally indicable marked limits by [C3033](../../claims/Yin_C_A3033_v1.md#a-condition-on-finite-sets) at height three.
Eventual word relations give the quotient map, commutation of any two kernel words and independence of the six lamps.
Local indicability gives torsion-freeness of the kernel.

For each fixed affine pencil C3033 (2) bounds the positive mass through \(e^{-T}\) by \(O(1/T)\) along the tail.
Together with moment convergence this gives rank convergence as in [C3036](../../claims/Yin_C_A3036_v1.md#passing-to-a-graph-with-integral-coordinate-ranks).
On the limit tuple the regular closure is \(D_G\), since for a full rank factorization \(BC\) the relative inverse is \(C^*(CC^*)^{-1}(B^*B)^{-1}B^*\).
Integral ranks make this ring rank closed.
[C2148 part 2](../../claims/Yin_C_A2148_v1.md#discrete-limiting-ranks) therefore compares products of graph entries with the same arbitrary moving parameters, including each lamp via its graph.
[C973 parts 1–2](../../claims/Yin_C_A0973_v1.md#compactness-and-approximation-by-smaller-submodules) give a subsequential limit of the graph projections on the fixed tuple over this ring, still of trace \(k\).
The [absolute summability in C2622](../../claims/Yin_C_A2622_v1.md#statement) gives uniform Laurent approximation, preserving joint convergence with \(D\) and hence with its graph.

On the subsequence realizing the lower limit, lifting through \(\delta_j\) and adjoining \(I-P_j\) gives dimension \(2k-\Delta_{\delta_j}(X_j-D I_k)\) with norm bound \(\delta_j\) for \((I-Q_j)P_j\).
C448 (4) and weak convergence on fixed closed intervals give the lower bound on the limiting kernel after decreasing the interval to zero.
Removing \(I-P\) leaves the intersection bounded in (2).
Failure at fixed tolerance would give a contradicting sequence with \(c=\delta=1/j\) and \(R\ge j\).
The bounded lists and word lengths for \(A\) in C3035 allow subtraction in the same fixed forms, passing to one layout on a subsequence if necessary.

The [pair exchange in C2622](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) fixes \(w\) and gives \(DD^\sigma=w^2\).
Conjugation by \(\operatorname{diag}(I,\sigma)\) makes both off-diagonal entries \(w\), so the determinant vanishes and injectivity of \(D\) gives rank one almost everywhere.
Each pair has a fixed positive singular law, and the extra zero scalar in odd size contributes one unit of rank to the difference.
The length-zero subgroup projects into the locally indicable length-zero acting subgroup with torsion-free abelian kernel containing the six lamps.
Thus the examples for \(D\) attain the rank bound in (3) there.
They attain (4) along every stated threshold sequence, and adding \(A\) gives equality for \(Y\) at its matching size.

### Source scope and limits

The cited fixed inputs cover the uses above, with no additional substantive external result required by this argument.
I checked their applicability, taking only the statement of C3041 as input and undertaking no independent audit of upstream proofs or original literature.
The result controls the indicated portion of the singular law and gives no integral group-ring counterexample or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3042 v1 statement](../../claims/Yin_C_A3042_v1.md#statement) | All fixed-group, marked-limit, uniform and sharpness assertions. |
| [Finding](#finding) | [C3042 v1 argument](../../claims/Yin_C_A3042_v1.md#argument) | Complete proof including the polynomial tests, specialization, integrated bounds, varying parameters, equality and applicability of the cited inputs. |
