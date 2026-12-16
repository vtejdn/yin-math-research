---
author: Yin
---

# Exclusion of five columns per part

## Finding

At 2026-12-16T19:48 UTC I found the entire [statement and argument of C829](../../claims/Yin_C_A0829_v1.md#decision-initial) valid at Git blob `b3af594f61d43318653e9431537ae2ee47b20c76`.
I reviewed the proof for Yin in an isolated agent context and took no part in its development.
I formed and reported initial findings from the statement, proof and necessary mathematical inputs before consulting assessments or earlier reviews.
I then checked the selected dependencies and the original algebra passages below.
The exclusion concerns the stated minimal pair tables at equality with complete rows and leaves the general [domain question](../../tasks/Yin_T_A0002_v2.md#contract) open.

### Inputs at equality

The normalized supports generate the same infinite amenable subgroup, and complex inclusion-minimality makes every real additive grading constant on each side.
These are the uses of [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) in the [spectral equality argument](../../claims/Yin_C_A0795_v1.md#when-every-product-occurs-twice).
I checked the passage to zero centered maxima, the zero sums and the [unit list identities](../../claims/Yin_C_A0801_v1.md#the-affine-action), reusing [R747](Yin_R_A0747_v1.md#source-checks) for the subgroup, Følner and spectral calculus inputs.
Complete rows give \(U_i S_Y=\{X_h:h\ne i\}\) in C819, so a singleton \(X\) value would make all values singletons and all \(P_i\) equal, contrary to their zero sum.
The identity row and generation then give the common set \(\Omega\), and the orbit indicators give transitivity by the grading condition.
The column walk averages \(D\) over the complement of each part, so its kernel equation and the total zero sum give zero within every part.
The repetition in C827 applies to this same choice of lists.
Indeed distinctness in every part would already require \(3\mid t\) by [C826](../../claims/Yin_C_A0826_v1.md#decision-reviewed-transported-direction), checked in [R780](Yin_R_A0780_v1.md#finding).

For \(t=5\), the degree \(t+1=6\) in C818 for \(k\ge4\) gives \(6(k-4)\le k\), hence \(k\le4\).
At \(k=4\) the integer row multiplicities are at most \(2n/m=8/3\), hence at most two.
Thus \(m\le15\), giving \(2\le v\le7\) by repetition and the zero sum of \(X\).
Averaging over the finite transitive image gives the unweighted zero sum since the average multiplicity of every direction is \(m/v\).

### Prime cardinalities and four directions

For prime \(v\) the permutation image has order divisible by \(v\), since equally many elements take a fixed direction to each target.
Rotation preserves product one even for noncommuting entries, and its fixed tuples number a positive multiple of \(v\), yielding a nonidentity element of order \(v\).
It acts as a full cycle and its lift acts linearly on the span of \(\Omega\).
The annihilators of the first vector in \(\mathbb Q[x]\) form a proper ideal since that vector is nonzero.
This ideal is principal by [Hun74, III.6.4](../../literature/pdf/Hun74.pdf#page=185), p. 159, applied to the field \(\mathbb Q\), so the annihilators have a common nonconstant factor.
The irreducible cycle sum polynomial has degree \(v-1\), so any annihilating count polynomial of degree at most \(v-1\) is its scalar multiple.
Uniform counts totaling five require \(v=5\) with every count one, contradicting the repeated part.

For \(v=4\), unit norms and zero total give matching Gram entries on opposite edges.
The four orthogonal sign vectors in the argument diagonalize this matrix, whose trace is four and whose constant eigenvalue is zero.
Orthogonality of a count vector in the kernel to any sign eigenvector of positive eigenvalue forces two complementary pairs to have equal total counts, impossible for five.

### Six directions

Now \(m\ge12\) gives \(m=15,n=20\).
Removing two full copies leaves three unit vectors summing to zero, with all mutual inner products \(-1/2\).
The complementary triple also sums to zero.
Any zero-sum triple has three distinct entries and contains a pair from one triangle, which forces its third vertex.
Thus the partition is preserved as an unordered pair.

After two copies of \(z\) in a part the residual sum must have norm two, and another \(z\) is impossible.
The sum of three entries of the other triangle has norm in \(\{0,\sqrt3,3\}\).
One entry \(u\) of the first triangle would leave norm \(\|2z+u\|=\sqrt3\) for two entries of the other triangle, impossible.
Two copies of \(u\) would leave norm \(\|2z+2u\|=2\) for one entry.
The two different remaining vertices of the first triangle therefore occur, forcing \(-z\) as the last entry.
Transitivity propagates antipodality, and each antipode lies in the other triangle.

In the zero sum of \(Y\), the three signed multiplicities along \(T\) are equal by the rank-two Gram matrix of a triangle.
Thus \(a-b\) is divisible by three and even.
If nonzero, it has absolute value at least six, so the larger count is at least thirteen.
The swap identity and the invariant partition make the number of cells sent to the six \(L\) rows either \(a\) or \(b\) in each row.
The upper bound twelve therefore forces a constant count, also when \(a=b\).
Mating is a bijection, so this count is \(6\cdot20/15=8\), incompatible with \(3\mid a-b\) since the other count would be twelve.

### Source checks

I inspected the rendered pages of Hungerford's Algebra (Hun74, Springer, copyright 1974).
The rotation proof is J. H. McKay's proof of [Cauchy's theorem, II.5.2](../../literature/pdf/Hun74.pdf#page=119), p. 93.
I checked the statement and proof against the finite permutation image.
I accept [Gauss's lemma and its consequences, III.6.11–13](../../literature/pdf/Hun74.pdf#page=188), pp. 162–164, as the factorization input after checking the statements and the content argument.
Over \(\mathbb Z\) the shifted polynomial is monic and primitive, so clearing denominators and taking primitive parts gives integral factors whose leading coefficients are units.
The shift gives \(((1+x)^v-1)/x\), with lower coefficients divisible by \(v\) and constant term exactly \(v\).
This is the application of [Eisenstein's criterion, III.6.15](../../literature/pdf/Hun74.pdf#page=190), pp. 164–165, in [III.6, Exercise 10(a)–(b)](../../literature/pdf/Hun74.pdf#page=192), p. 166.
I checked the criterion and exercise against the local reduction modulo \(v\).
The inspected blob lacks these precise locators.
They supply attribution for the two local arguments and identify the invoked Gauss lemma, leaving no unresolved mathematical input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0829_v1.md#statement) | All hypotheses inherited from C827 and exclusion of \(t=n-m=5\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0829_v1.md#argument) | Entire proof from the cardinality bounds through the six directions, antipodes and mate count. |
| [Finding](#finding) | [C827](../../claims/Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) | Repetition for the same unit directions at equality, without global support minimality. |
| [Finding](#finding) | [C819](../../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | Finite transitive orthogonal action, list and part sums, repeated row values and mate identity. |
| [Finding](#finding) | [C818](../../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Equal column parts, complete-row bounds on \(k\) and row multiplicities at \(k=4\). |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=185) | III.6.4 on principal ideals of the polynomial ring over a field. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–13 on primitive polynomials over the integers and their rational factorizations. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=119) | II.5.2 and McKay's proof for the transitive image of prime degree. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=190) | III.6.15 and III.6 Exercise 10 for the translated prime cyclotomic polynomial. |
