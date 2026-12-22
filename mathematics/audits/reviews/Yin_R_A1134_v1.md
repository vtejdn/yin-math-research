---
author: Yin
---
# Stable kernel classes and finite support on twisted tori

## Finding

At 2026-12-21T23:51 UTC I independently checked the full [statement](../../claims/Yin_C_A1183_v1.md#statement) and [argument](../../claims/Yin_C_A1183_v1.md#argument) of C1183 v1 for Yin at Git blob `fd1aeca58d1b1d1e8bb18a04a3c2aee9dbbe32fb`.
I worked in an isolated agent context and took no part in proof development or repair.
I formed my findings from the candidate and its mathematical inputs before consulting assessments or prior reviews.
All three parts follow, including the stronger assertion about generators under the smaller rank bound.
This finding concerns the Claim alone.

### Fractions and finite free resolutions

The leading exponent of a product is the sum of the two leading exponents, with nonzero scalar factor.
For \(0\ne x\in R\) the compressed range projection of left multiplication by \(x\) fixes the entire image of the smaller box.
Its trace is therefore at least the size of that box, while translation makes it the size of the larger box times one fixed diagonal entry.
The ratio tends to one, so the complementary projection vanishes on every basis vector.
Applying the same test to the adjoint gives both full supports.
The two image spaces for common multiples have dimensions summing to more than the containing box dimension for large \(N\), on either side.
Thus common denominators exist in both orders, and the inverses of nonzero denominators exist in the finite tracial affiliated algebra by C837.
Right denominators give the directed family of free left modules \(R y^{-1}\).
The affiliated column image is the final support summand, so invertible changes of coordinates preserve its dimension, with polar decomposition identifying the two supports of an isomorphism.
Diagonal reduction over \(Q\) gives the integer rank without (1), consistent with C1177 for the torsion-free lattice \(\mathbb Z^n\).

For the positive cone the leading exponents in each component are upward closed, so C393 gives finitely many minimal exponents.
Right monomial cancellation decreases the chosen well-order, and clearing negative exponents on the right works for an entire column at once.
In the left Koszul resolution the factors for two successive actions of degrees \(b\) then \(d\) satisfy
\[
  \sigma(b,a)\sigma(d,b+a)=\sigma(d,b)\sigma(d+b,a).
\]
The differentials preserve multidegree, and the underlying vector space contraction of C1116 still applies in every nonzero multidegree.
In the minimal right resolution each kernel has finitely many homogeneous generators and reduces to zero in the preceding free module modulo positive degree.
As in C1138 the two augmentations of the tensor complex compute the same homology by elimination on finite diagonals.
The left complex has length \(n\), and the right differentials vanish after augmentation, forcing the free terms above \(n\) to vanish.
Surjectivity at each filtration level permits lifting the successive graded kernels without changing their associated graded modules.
The filtrations are bounded below, so the last kernel really vanishes.
Clearing one monomial per relation preserves the presented module over \(R\), and the directed free left translates give flat extension from \(T\).

### The coefficient bound

Intersecting a commuting lattice of rank \(c\) containing \(Z\) with the finite index lattice \(Z\oplus\Lambda_0\) preserves rank.
The projection of the resulting lattice along \(Z\) is its intersection with \(\Lambda_0\), since it already contains \(Z\).
Conversely adjoining \(Z\) to a commuting lattice in \(\Lambda_0\) adds exactly \(k\) independent directions.
Thus \(r=c-k\), even when \(Z\) is not primitive.

I checked [Gupta, arXiv:1409.6434v2, pp. 1–2](../../literature/pdf/Gup16--arxiv-v2.pdf#page=1) and [Theorem 5.1, p. 9](../../literature/pdf/Gup16--arxiv-v2.pdf#page=9) directly.
The dimension convention includes global dimension, and commutativity of a twisted subgroup algebra is precisely triviality of the restricted commutator.
I accept the stated formula for the field \(\mathbb C\) and the finite rank free abelian lattice in \(D\).
The opposite twist reverses the bicharacter and gives the same bound on the other side.
For the zero lattice \(D=\mathbb C\).
I did not audit the original proofs of Brookes or McConnell and Pettit.

The affiliated algebra \(\mathcal U_0\) is free over the embedded fraction division ring on the left and therefore flat over \(D\).
For every right module \(N\), the positive Tor groups with \(B\) shift up by one to those with \(\mathcal U_0/B\).
The latter vanish above \(r\).
For \(r\le2\) and a free surjection onto \(B\) with kernel \(K\), this gives \(\operatorname{Tor}_1^D(N,K)\cong\operatorname{Tor}_2^D(N,B)=0\).
For \(r\le1\) already \(\operatorname{Tor}_1^D(N,B)=0\).
The pullback to a free module tests arbitrary inclusions since the two tensor quotients remove the image of the same kernel.
These are the two distinct flatness bounds used below.

### Saturation, descent and classes

Clearing left denominators of the equations for \(YQ^b\) preserves their kernel on \(R^m\).
Thus (3) supplies exactness at the target of \(X\) as required in C1182.
In the affiliated algebra \(pY=Y\) implies \(pX=X\), an equality of bounded matrices in \(A\).
The reverse inclusion follows from \(Y=XT\), hence \(XTY^\dagger=p\).
This checks equality of the actual module and Hilbert space ranges with their respective projection summands, including \(Y=0\).
In particular \(X\) has closed range.

Products of powers of the central basis unitaries with the complementary monomials form an orthonormal basis up to phases.
This yields the claimed continuous function algebra by Fourier transformation, with the supremum norm by full support of Haar measure.
Left multiplication on the coset decomposition acts by the same blocks as restriction of the free right modules.
The decomposition is unitary, so these blocks represent \(A\) faithfully and preserve the gap.
For \(r\le2\) C1182 gives a split resolution starting at degree two and ending in \(pA^m\).
Invertibility of the positive matrices descends before taking classes, so the alternating sum uses the original free ranks and requires no division by the coset count.
The partial isometry for \(Y\) gives kernel class \(b[1_A]-[p]\), and the summed trace evaluates the coefficient of \([1_A]\) in each formula.

For \(r\le1\) the complex ending in \(Y\) is exact at its source over the Laurent algebra.
Equation (4) of [C1182](../../claims/Yin_C_A1182_v1.md#exactness-in-formal-variables-with-flat-coefficients) applies with \(L=B\) itself, so formal exactness holds already at that source.
The formal image of \(Y\) splits by the gap, and the resulting split complex specializes with the image inclusion intact.
The same positive matrix test now includes \(\Delta_1=Y^*Y+d_2d_2^*\).
Consequently \(\ker_A Y=\operatorname{im}_A d_2\) with a split resolution and generators given by the columns of \(d_2\) over \(R\).
This argument includes \(k=0\) and the zero kernel.

### Subgroup and parameter tests

Words in the stated span generate \(R\) algebraically and have dense linear span in \(A\).
The zero pencil gives \([1_A]\), and (2) puts every pencil kernel in its cyclic subgroup.
For a gapped matrix over the inverse closure both support projections belong to that closure.
C1178 identifies their classes and the class of the complementary kernel in the same subgroup.
The comparison map in C1179 acts by inclusion on the kernel coordinate and by the identity on the additional even coordinate, giving the asserted quotient in both indices for \(0<\delta\le1\).

Full commuting rank forces \(\beta^{b^2}=1\) for a positive integer \(b\) with \(b\Lambda\) commuting, hence full central rank.
Otherwise \(c\le n-1\), which suffices through dimension three.
If the basic commutators are roots of unity, their common order gives a full rank central sublattice.
Multiplication by root-of-unity factors preserves both ranks since passing to multiples by a common order works in both directions.
Multiplicative independence forces every two-row minor of a commuting pair to vanish.
After adjoining an ordinary torus factor, projection onto the old lattice bounds the increase in commuting rank by the dimension of that factor.
Adjoining its whole lattice attains that bound and increases the central rank by the same amount.

### Evidence used

I compared the applications with [R1133](Yin_R_A1133_v1.md#finding), [R1129](Yin_R_A1129_v1.md#finding), [R1130](Yin_R_A1130_v1.md#finding) and [R1128](Yin_R_A1128_v1.md#finding) at their respective scopes.
Restoring each initial selector and omitting the later decision in memory reproduced the four reviewed blobs, including `521e736553602b779763231d6d73f9dc698f94b8` for C1182.
I used the prior reviews for underlying results and checked the flat degree-one application separately.
I checked the affiliated inverse, exponent and resolution arguments at the cited passages against [R791](Yin_R_A0791_v1.md#finding), [R334](Yin_R_A0334_v1.md#finding), [R1071](Yin_R_A1071_v1.md#finding) and [R1091](Yin_R_A1091_v1.md#finding).
I found no unresolved source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1183_v1.md#statement) | All three parts, both rank bounds, the subgroup and cokernels, inverse closure and parameter tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1183_v1.md#argument) | Whole argument from fractions and finite free resolutions through coefficient dimension, saturation, block descent and projection classes. |
| [Finding](#finding) | [C1182](../../claims/Yin_C_A1182_v1.md#statement) | Parts 1–2 for the saturated image and the flat coefficient case of (4) with splitting from degree one for the kernel. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Closed range, gap, relative inverse, kernel subgroup and image of algebraic projection classes in part 1. |
| [Finding](#finding) | [C1179](../../claims/Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Part 2 for the two indicated comparison cokernels at \(0<\delta\le1\). |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated inverse and support summands in a finite tracial algebra. |
| [Finding](#finding) | [C393](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Dickson's lemma for the componentwise order on nonnegative exponents. |
| [Finding](#finding) | [Gup16](../../literature/pdf/Gup16--arxiv-v2.pdf#page=9) | Theorem 5.1 and the convention on pp. 1–2 for global dimension, also for the opposite twist. |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#finite-modules-and-their-tables) | Untwisted contraction in each supported multidegree. |
| [Finding](#finding) | [C1138](../../claims/Yin_C_A1138_v1.md#the-koszul-complex) | Minimal generators and homology of the two augmented resolutions. |
| [Finding](#finding) | [C1177](../../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Comparison with part 1 for the torsion-free group \(\mathbb Z^n\) and arbitrary normalized unitary multiplier. |
