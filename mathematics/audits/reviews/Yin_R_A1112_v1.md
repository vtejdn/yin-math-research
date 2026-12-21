---
author: Yin
---
# Independent review of the finite group example for repeated labels

## Finding

At 2026-12-21T21:10 UTC I independently inspected the full [statement](../../claims/Yin_C_A1160_v1.md#statement) and [argument](../../claims/Yin_C_A1160_v1.md#argument) of C1160 v1 for Yin at Git content hash `57fce6cf2c8e6cd00cf890a67960421ec307d9fc`.
I worked in a separate agent context and took no part in development or repair.
I formed my findings from the candidate and mathematical inputs before reading the assessments and prior review findings, without development dialogue or author defenses.

The proof establishes the full comparison family, invariance under all group endomorphisms at every height, the minimum support, and both directions of (2) with minimum witnesses for every failure.
Equation (3) separates two uses of a label from a single endomorphism even under the full comparisons.
The same groups have a faithful regular family, so the example leaves the general implications in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) open.
This finding concerns the Claim alone.

### The two families of ranks

Each sign character on \(L\) gives one block of dimension \(q\).
In its orthonormal character basis the quotient translations contribute every character trivial on \(L\) once.
Twisting gives exactly the characters with the chosen restriction, and these lists partition the \(q^2\) characters of \(V\).
The basis change on each coset thus intertwines the induced action with the regular action unitarily over \(\mathbb C\).
The original coset matrices are integral signed permutations, so reduction preserves the representation and takes the adjoint to transpose.

Image length is additive on direct sums, cannot increase under either composition and satisfies the triangular bound by projection to the last output and restriction to the first input.
The identity has length \(ad\).
The embedding from height \(a\) to height \(b\) by multiplication by \(p^{b-a}\) carries the smaller image onto the scaled larger image, including for rectangular matrices.
Smith reduction preserves image lengths on reduction and gives the same nonzero entries for the transpose.
Each positive entry \(s\) contributes \((a-v_p(s))_+/d\) to \(a\rho_{p,a}\).
Its contribution to the increment becomes \(1/d\) precisely after height \(v_p(s)\), giving monotonicity and the correct limit.

Unimodular row and column changes preserve the ideal of maximal nonzero minors by multilinearity in both directions.
Hence the product of the positive Smith entries generates that ideal.
For ordinary rank \(l>0\), summing the order \(l\) principal minors of the Gram matrix gives both the sum of squares of all order \(l\) minors and the product of the positive Gram eigenvalues.
The gcd is therefore at most the product of positive singular values.
After logarithms and division by \(d=|G|\), the two sides are the total prime deficit and the omitted-zero logarithm respectively.
For rank zero both products are one.
This proves the bound for all integral matrices with one fixed choice and gives \(D(G)\).

For [C663](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations) the common pivot of size \(k\) is invertible modulo \(p\), so its expanded determinant is a unit at \(p\) and nonzero over \(\mathbb C\).
The border with lower left block \(-B\) has Schur complement \(BA^{-1}C\).
Elimination removes \(ak\) from the scaled modular rank and \(k\) from the regular rank, preserving every deficit at that prime.
Keeping just this prime gives (3) of C663, and nonnegative increasing increments with the stated limit give its common kernel assertion.
The regular permutation matrices also satisfy these calculations and detect every nonzero residue on the identity vector.
The division in [C587 (6)](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) lowers a nonzero completed kernel element to a nonzero first residue, excluded by the regular family.
This gives evaluation faithfulness at each prime.
Finite dimensionality gives direct finiteness at each matrix size.

### The rank-zero ideals

For fixed input coset \(u\) the output cosets \(hu\) distinguish the terms indexed by \(h\).
Moving the coefficient past \(hu\) applies \((hu)^{-1}\) to its labels.
The signed entries then sum over translates of \(L\), and replacing an extension multiplies each such sum by a constant sign.
All directions occur as \(u\) varies, giving (4) in both directions at any modulus.
All signs become one at the first binary level, giving the direct sum in (1).

The projection of the image of \(V\) in the odd order quotient is trivial.
Invariance of the restriction kernel under the transitive scalar action leaves only zero and all of \(V\).
For a zero restriction the sum of the trivial-character tests in one parallel class is the augmentation of each \(f_h\).
For an invertible restriction, conjugating the action of \(H\) by it gives a subgroup of \(H\) of the same order.
The commutators with \(\sigma\) give all cubes, and the quotient by the cubes is abelian.
No nontrivial \(\sigma^j\), \(1\le j<m\), fixes all these cubes since \((4^m-1)/3>4^{m-1}\ge4^j\).
Their centralizer is therefore exactly the scalar group, making its unique subgroup of order \(q-1\) characteristic in \(H\).
Its nonzero orbits determine the directions.
The restriction permutes affine lines and sign characters, preserving (4) for each coefficient before multiplication by the image of \(h\).

### Minimum witnesses and classification

The \(q+1\) lines through a support point require distinct additional points.
The norm-one subgroup has \(q+1\) members and meets each direction once because the norm on scalar multiples varies by a square.
Away from zero the linear term in the norm equation is nonzero since the base point and direction vector are independent.
Any root then has a distinct second root in the field.
Adjoining zero gives the required even intersections, and disjoint cosets preserve the lower bound.

The relative trace is a nonzero linear map onto \(\mathbb F_q\), and the absolute trace takes one to one for odd \(m\).
Thus both identifications by trace pairing are nondegenerate.
On the norm-one group all nonzero exponents in (5) have absolute value at most \(q<q+1\).
Opposite signs and equal indices give exactly the surviving terms \((cd^q+c^qd)^{2^i}\), each with multiplicity one in characteristic two.
Choosing relative trace one for \(d\) with \(c=1\) makes the forms independent and the binary sum one.
An invertible change of coordinates transfers this calculation to any independent pair and preserves all line parities.

If a dual line has images spanning two dimensions, two of its members give the pair in (6).
The product of the two trace functions has odd sum after pullback by \(T\), although on the output it factors through the single form \(a\), contradicting even mass on its fibers.
This accounts for cancellations under \(T_*\) and gives an input witness of size \(q+2\).

Suppose now that each dual line maps into a line.
If the whole dual image lies in one line, its annihilator \(\ker T\) contains the corresponding primal line, also for the zero map.
Otherwise two independent images give a basis, and their preimages are independent by the line condition.
Comparing their coordinates on the line of \(a+b\) identifies the two additive scalar functions, and on the line of \(a+db\) gives multiplicativity for every \(d\).
The resulting unital field map is bijective by finiteness.
Moving a scalar across the trace pairing changes this automorphism to its inverse, so \(T\) is an invertible semilinear map.
Conversely a kernel line partitions every nonempty fiber into affine lines, and a semilinear automorphism permutes lines.
Finally the two conjugations in (3) give the additive map \(v\mapsto v+v^4\), whose kernel has four elements, strictly between one and \(q\) even at \(m=3\).

### Evidence and source scope

Restoring the initial selectors and omitting later decisions in memory reproduced the reviewed input hashes in [R614](Yin_R_A0614_v1.md#finding) and [R1109](Yin_R_A1109_v1.md#finding).
I checked their coverage and the cited arguments at the interfaces used here.
In C1156 the recurrence bounds the rank of \(X_n\) by \(ad=n/2\) at \(n=2ad\), so \(p^a>n\) forces the deficit through that height above the logarithm bound.
Its endomorphism and repeated-label results concern the generic first kernel, and its unrestricted comparison fails.
The length computation applies independently of that free group construction.

I checked the [September 1998 revision of Calkin, Key and de Resmini](../../literature/pdf/CKdR99--revised.pdf#page=2), pp. 1–2.
Theorem 1 for the binary dual of the affine design with dimension two and flat dimension one gives \(q+2\) for even \(q\).
The local proof supplies the needed case and the particular witnesses.
I reused the statement checks in [R611](Yin_R_A0611_v1.md#finding) for Smith reduction over the principal ideal domain \(\mathbb Z\), [R555](Yin_R_A0555_v1.md#sources-and-limits) for Cauchy–Binet on real matrices and [C482](../../claims/Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit) for cyclicity of a finite field's multiplicative group.
I found no unresolved source issue at these uses and did not audit the general external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1160_v1.md#statement) | Both families, all comparisons, all endomorphisms, (1)–(3), minimum support and the group property limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1160_v1.md#argument) | Whole proof including signed induction, Smith and border calculations, (4), normalizers, (5)–(6) and both directions of the classification. |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Normalizations, (1)–(3), completed evaluations, common kernel and the faithful first digit implication. |
| [Finding](#finding) | [C1156](../../claims/Yin_C_A1156_v1.md#decision-reviewed-first-kernel) | Lengths and minors, restricted free group example, violation of the unrestricted comparison and repeated labels. |
| [Finding](#finding) | [CKdR99](../literature/CKdR99/readme.md#yin) | September 1998 revision, Theorem 1 on p. 2, affine plane and lines, for attribution. |
| [Finding](#finding) | [Hungerford, VII, Proposition 2.11](../../literature/pdf/Hun74.pdf#page=365) | Smith reduction of positive rank rectangular matrices over a principal ideal domain, via R611. |
| [Finding](#finding) | [Lyons, (4.1)](../../literature/pdf/Lyo03--arxiv-v4.pdf#page=11) | Finite real Cauchy–Binet identity, arXiv v4, via R555. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit) | The Stacks Project, Tag 09HY, cyclicity for finite fields only. |
