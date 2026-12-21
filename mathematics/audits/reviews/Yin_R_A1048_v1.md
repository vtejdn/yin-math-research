---
author: Yin
---

# Independent review of integral factorizations of a central difference

## Finding

At 2026-12-21T13:35 UTC I found that the [argument of C1091 v1](../../claims/Yin_C_A1091_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1091_v1.md#statement), including the order two quotient at the prime two.
I reviewed the working file with Git blob ID `775fcf72db3447309e4cf0df64dda98e08406501` for Yin in a separate agent context and took no part in development or repair.
I formed my initial findings from the statement, proof, applicable rules, necessary mathematics and source units before consulting the assessment tables and prior project reviews.
I received no proposer discussion or defense.
This finding covers the Claim only.

### Prime powers and the marked lines

The monic lift in C686 gives a free module of rank \(a\), and the roots of \(X^{q-1}-1\) lift uniquely since the derivative is a unit at each nonzero residue.
They multiply as in the residue field.
In raising congruent elements modulo \(p^j\) to their \(p\)-th powers, the intermediate binomial terms gain a factor \(p\) and the last difference term is divisible by \(p^{pj}\).
Thus the gain is at least one place even at \(p=2,j=1\).
Iterating \(a\) times proves the asserted replacement by the representative, also at residue zero.

In the expansion for (3), a positive \(j_i\) with \(v_p(j_i)\le a-r\) makes that binomial coefficient divisible by \(p^r\) on its own.
Thus each contributing exponent is a multiple of \(p^{a-r+1}\).
The term of degree zero in the line parameter sums to a multiple of \(q\), which vanishes since \(a\ge r\).
For \(J>0\) the sum vanishes by scaling unless \(q-1\) divides \(J\).
Coprimality would then require \(J\ge p^{a-r+1}(q-1)>qD\), beyond the degree of the expansion.
This uses total degree and works also for constant grid polynomials when \(s=1\).

Distinct grid scalars differ by units after lifting, so the grid values remain exactly the Kronecker deltas.
The lines of C755 are affine in every coordinate, with first coordinate parametrizing the points.
At most one point of a line can have first coordinate equal to the color.
Subtracting the full line contribution in C754 leaves only \(b=b'\) and \(v=u+b_0\) in its grid notation.
At that position the based relation \(g_l g_x g_r^{-1}=z^{-1}\) gives \(g_l^{-1}g_r-g_x=(z-1)g_x\).
The column permutation and right multiplication by \(-g_x^{-1}\) therefore give \(1-z\).
The coefficient representation repeats this scalar diagonal \(a\) times and multiplies both dimensions by \(a\).
For fixed \(p,r\) the chosen \(s/q\) tends to \(1/(4dp^{r-1})>0\), so \(M/N\) tends to zero.
For the original C755 parameters \(q\ge32(8d)^d\), \(s=\lfloor q/(4d)\rfloor\) gives both \(4d(s-1)<q-1\) and \(N/M\ge32\), as needed at \(p=2,r=2\).

### The groups and the simultaneous moduli

C754 orders the words before imposing any chosen subset of the relations.
Thus the new nonempty grid still supplies a basis subset of omitted words at all labels.
After abelianization their span modulo the kernel of coefficient sum is infinite cyclic with trivial action of the labels.
In C756 conjugation by the based paths fixes this common class, detecting the infinite order of \(z\).
Filling all faces leaves precisely the full complex of C755, with the same girth and matching hypotheses for the displacement bound.
The labeling of the full complex has free kernel and image separated by finite quotients.
The finite kernel of \(H_l\to Q\) has exact order \(l\) and preserves hyperbolicity by the bounded word distance discrepancy.
The diffuse extension argument applies to \(H\), and the separated augmentation powers for the free and infinite cyclic kernels apply over every stably finite coefficient ring.
Successive use of the preceding group ring as coefficients gives the mixed products.

The inequalities selecting triples \((p,r,a)\) with \(N\ge32M\) are decidable by finite arithmetic and admit arbitrarily large \(a\) at each \(p,r\).
Identifying the central generators in the restricted product kills a subgroup meeting each factor trivially and gives exactly the common cyclic kernel over the restricted product of the \(Q\)'s.
This quotient is diffuse and belongs to the class of C747 by finite products and directed unions of the torsion-free hyperbolic inputs.
Inverse pairs on any power use only finitely many coordinates, so the mixed product conclusion supplies stable finiteness.
These are precisely the inputs to both steps of C757.
The two edge maps there remain injective by projection and the infinite order of \(z\).
After killing \(z\), the ordinary HNN extensions of C746 have free product kernels over groups with finite subnormal series of free quotients.
C747 supplies rational vanishing of the negative groups of the field algebras of all powers in positive characteristic, so C748 applies at both steps.
Characteristic zero uses the finite trace argument of C755.
The recursive list retains a specified word for \(z\), so the additional commutation in each step preserves the recursive first presentation and finite second presentation.
The central kernel of \(P^j\to P_1^j\) is free abelian, giving separated augmentation powers again.

Repeating the prime power matrices to a common outer size preserves each ratio, and padding to the largest width preserves the common strict upper bound.
The Chinese remainder map applies coefficientwise since there are finitely many prime divisors and each matrix has finite support.
Over any coefficient ring in the stated range the resulting inequalities give rank zero for each coordinate difference.
Coset summation identifies their generated ideal with the quotient kernel, also for the finite central quotients.
The product and sum bounds give rank zero on matrices over this ideal and hence equality of ranks on any two lifts.
Block triangular matrices lift with the required zero block, so all rank axioms descend.
Pullback along the surjection is inverse to descent.

### Finite orders and the summed logarithm

Centrality of \(t\) verifies the telescoping product (4) in the displayed order.
The inverse power \(u_j\) on \(e\) is rational by invertibility of multiplication by \(t\) on the complementary summand to the trivial character in the rational cyclic algebra.
At each \(p\mid b\), C686 gives \(v(1-\xi)=0\) for a root with nontrivial prime-to-\(p\) part and \(v(1-\xi)=1/\varphi(p^h)\le1\) at exact order \(p^h>1\).
The Fourier denominator costs \(v_p(l)\) once, so \(j(2v_p(b)-1)-v_p(l)\) tends to infinity even at the sign character for \(p=2\).
One \(j\) therefore makes this lower bound at least \(v_p(b)\) at every prime divisor of \(b\).
The common denominator of \(b^{2j}u_j\) is coprime to \(b\), so a multiple \(\lambda\equiv1\bmod b\) exists and the correction in \(S\) is divisible by \(b\).

The equality \(eS=\lambda u_j U W_j\) factors the restriction through \(M\) copies of the central summand of trace \(1-1/l\).
Subtracting its maximum range dimension from \(N(1-1/l)\) gives the claimed positive kernel bound.
The entries of the completed inverse of \(S\) are rational evaluations using coordinate rows and columns.
Scalar pivots prime to \(p\), followed by inversion of \(p\), give the rational coefficients needed for \(e,u_j\).
Multiplication by the completed inverse gives the asserted factorization of \(eI_N\) there, while the regular kernel excludes an affiliated inverse.

For \(j=2\), the numerator of the lower right block of \(A\) is \(-b^4(B^2+LI_N)\).
All character values of \(Y\) are nonzero, so the Schur complement and both eliminating shears are invertible over \(\mathbb QG\).
The product and triangular rules in [Lück, Theorem 14.18](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) apply to these bounded invertibles.
The shears have logarithm zero, and the diagonal blocks contribute \(4(M-N)\log b+N\tau_G(\log|Y|)\).
Each character has weight \(1/l\), and the trivial value \(b^4l\) times the product \(l^2\) of the remaining values gives \(b^4l^3\), yielding (2).
The correction divided by \(4N\log b\) is largest at \(b=2,l=2\), since the comparison function at \(b=2\) has negative derivative for \(x\ge2\).
Its value \(7/8\) plus \(M/N\le1/32\) is strictly below one.
The same calculation uses only centrality in the image and the exact cyclic order there.
Decomposition over right cosets preserves the kernel in any overgroup, giving the homomorphism obstruction at a single prime.
The proof leaves the inverse requirement on the infinite cyclic extension undecided.

### Evidence and limits

I checked the relevant argument sections and the relationships and bindings in [R637](Yin_R_A0637_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding), [R709](Yin_R_A0709_v1.md#finding) and [R1046](Yin_R_A1046_v1.md#finding).
Restoring each initial selector and excluding its later decision in memory reproduced all seven proposal blob IDs, with both R704 and R705 covering C753.
I reused the unchanged findings at the scopes below, including their source checks, and checked the changed hypotheses and applications directly.
I used the recorded external theorem statements and applicability checks without a fresh audit of their original proofs.
I found no unresolved mathematical reliance within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1091_v1.md#statement) | All parameters, groups, moduli, powers, rank pullbacks, finite orders and image consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1091_v1.md#argument) | All three sections, including (1)–(4), the original grid, both embeddings, simultaneous inverse obstruction and determinant sign. |
| [Finding](#finding) | [C686](../../claims/Yin_C_A0686_v1.md#decision-reviewed-character-selection) | Free unramified lift, multiplicative representatives and valuations after adjoining the cyclotomic roots. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Grid weights and interpolation, coefficient restriction and the summed determinant conventions. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Permitted omissions, simultaneous free basis, based sections, free kernel and the rectangular product. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Affine lines, full links, displacement bound, original grid size and the characteristic zero argument. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the omitted words, exact orders, full quotient, finite kernel, mixed stable finiteness and diagonal sign. |
| [Finding](#finding) | [C757](../../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) | Common center, both HNN embeddings, finite presentation, all field powers and the rank descent argument. |
| [Finding](#finding) | [C1089](../../claims/Yin_C_A1089_v1.md#decision-reviewed-central-modular) | Central telescoping identity, Schur complement and triangular calculation with normalized cyclic weights. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Definitions of the completed evaluations, inverse condition and regular trace only. |
