---
author: Yin
---

# Independent review of prescribed kernels under integral congruences

## Finding

At 2026-12-21T13:31 UTC I found that the [argument of C1090 v1](../../claims/Yin_C_A1090_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1090_v1.md#statement), including the uniform estimate, all character prescriptions and the equivalence on direct powers.
I checked the working file with Git blob ID `7c4f602c6cb2801dd094f2211e5ee2fe12aa0894`.
I worked for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, scope, rules and human objective without development dialogue or author defenses.
I formed my initial findings from the statement, proof and relevant mathematics of the inputs before consulting assessment outcomes or prior reviews.
This finding concerns the Claim only.

### Keeping the width fixed

Finite support at each precision makes the coefficient description and multiplication of [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) applicable to arbitrary discrete groups.
Both products of an integral pivot with a lifted modular inverse invert by geometric series at each precision.
In particular all integers prime to \(p\) are units in \(\mathcal E_p(G)\), and adjoining \(1/p\) gives the rational scalars.
Centrality of \(e\) extends by continuity after clearing its denominators.
Thus (1) gives a factorization of \(I_e\) over the smaller localized ring using the inverse of \(S_0\), since \(p\mid M\).
Inclusion gives the implication to the larger ring.

Conversely restriction of a factorization to size \(D\le b_p\) preserves the identity there.
For \(D>b_p\) the intervening size \(w+D-b_p\) lies strictly between \(w\) and \(D\), so induction works in the given multiplication order.
For \(k=v_p(M)\), projection by \(e\) and division by \(h\) lose at most \(2c\) digits together.
The errors and the two diagonal shifts therefore have valuation at least \(k+2c\).
Each mixed term with an original factor has valuation at least \(k+c\), proving (7) even for \(c=0\).
The prime powers used for the finite union of coefficient supports are pairwise coprime.
I checked [the Stacks Project, Commutative Algebra, version ed88ff78, Lemma 15.4(1), p. 30](../../literature/pdf/The26b--algebra-20261002.pdf#page=30) for this simultaneous choice over \(\mathbb Z\).

The coefficient sums bound the unshifted blocks in every unitary representation.
Arbitrarily large permitted shifts therefore make both ratios in (8) as small as required.
Away from the chosen primes only the single surviving factor \(e\) can contribute a denominator.
The corresponding part of \(d\) is coprime to \(M\), so a positive multiple can be chosen congruent to one and can be one when that part is one.
Scaling the entire first factor preserves the ratio in (8).
By the [Sylvester rank axioms, JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures), insertion of \(eI_w\) bounds \(b_p r(e)\) by \(wr(e)\) in either localized ring.
This forces \(r(e)=0\), precluding extension of the regular rank since \(\tau_G(e)>0\).
In a factorization \(UV=I_e\), column \(w+1\) of \(V\) maps under \(U\) to a nonzero coordinate vector on \(e\) and is killed by the first \(w\) rows of \(U\).
Adding the complementary identities thus leaves the reverse product defective.

### The visible projection and the resolvent

The first equation on \(e\) determines the first variable uniquely as \(-Hx\), leaving precisely \(\rho Ax=0\).
The inverse to the output map has norm at most \(\sqrt{1+\epsilon^2}\), and the complementary scalar has no kernel.
This also covers representations killing \(e\).
In the [tracial realizations of C1078](../../claims/Yin_C_A1078_v1.md#what-the-points-are), a group element and its inverse are adjoints, so its affiliated image is a bounded unitary.
The block operations therefore hold on affiliated columns, where the output is the entire kernel summand of \(A\).
By [C1076 (1)](../../claims/Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows) its trace equals the rank of the stack minus the rank of \(S\).
The stack has full column rank, giving (3) with the summed trace and no division by \(\tau_G(e)\).

For finite \(t>0\) the positive operator before inversion dominates the identity, so its first diagonal block is invertible.
Minimization in the first variable gives the Schur complement, whose inverse is the compressed resolvent in (4) on \(e\).
The row \((-F,I_e)\) has squared norm at most \(1+\epsilon^2\) and sends \((z,Fz+\rho Ax)\) to \(\rho Ax\).
Together with the trial vector \(-Hx\) this gives the two form bounds with factor \(a=1+\epsilon^2\).
After inversion the difference in (4) lies between \(-(1-a^{-1})K_A(t)\) and \((a-1)K_A(t)\).
Since \(K_A(t)\) is a positive contraction this proves the claimed norm bound for the same matrices at every scale.
The graph block follows by projecting onto the columns of \([I;\sqrt t\,S/\rho]\).
The strong limit follows from bounded spectral convergence, and the compressed kernel operator can change lengths even though its range is exactly the visible space.

The kernel of \(B^*B\) equals that of \(B\), which for \(B=(X\ {-I_e})\) is the graph on the summand.
Restriction to \(e\) recovers the nullity of any matrix in the larger integral class because the other block is invertible.
Conversely choosing \(\rho\) divisible by \(M\) times a denominator realizes every stated rational nullity.
For complex coefficients the field generated by the finite coefficient list and its conjugates is countable.
Transcendence of the real \(s\) over that field makes the constant term well defined in the proposed subring, with values in \(\mathbb Z\).
This gives precisely the separate coefficient and congruence assertion.

### Simultaneous character choices

Averaging over \(K\) retains characters of \(C/K\), and the factor for \(q\) removes those of order dividing \(o/q\).
The denominator divides \(|K|\prod_{q\mid o,\ q\ \mathrm{prime}}q\), which divides \(|C|\).
In [C1089](../../claims/Yin_C_A1089_v1.md#diagonal-reduction-and-its-lift) changing a primitive generator preserves the number of diagonal ideals, and restriction to the prime field repeats each ideal \(a\) times.
The discrepancy in (6) there is a multiple of \(\Phi_o\) after the correction, and the product in (7) takes the same value \(p\) at every primitive root.
The trivial character uses the constant \(p\).
Thus the same integral lifts and rational factors work on the entire orbit.
Before padding or taking products the matrix is invertible modulo \(p\) by nilpotence of the central difference, giving (9) in size \(ab_\chi\) through \(am\) columns.
A positive deficit excludes \(m=0\), since then \(F=0\).

Orthogonality eliminates every mixed term on adding factors of common size.
For a deficient character \(0<a(b_\chi-m)\le a(N-m)\), so the prescribed diagonal fits in the final block.
The trace of each free coordinate there is one for the character trace, yielding equality in (5) with one matrix.
The complementary block contributes zero nullity, including the case with no deficits by taking the identity.
Setting \(A=0\) leaves exactly \(am\) as rank at each deficient character for every indicated larger size.

The [C756 construction](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) gives order exactly \(l\) in the cyclic quotient and the required modular factorization.
For \(o\) a power of \(p\), raising the generator to the prime-to-\(p\) part of \(l\) preserves order \(o\) on the selected character.
The linear term survives precisely when \(\varphi(o)>1\), excluding just \(p=o=2\) among those nontrivial prime powers.
For a different prime \(q\mid o\), the value of \(z^{o/q}\) on this orbit has order \(q\).
Only this character value is needed to annihilate the geometric sum.
Division of the complementary polynomial by \(1-z\) uses only \(1/q\), so \(I+pTY\) is invertible before localizing at \(p\).
Projection to the orbit then gives the required identity factorization.
The [common generator of C757](../../claims/Yin_C_A0757_v1.md#all-the-modular-ranks-vanish-on-the-central-difference) provides these inputs at every prime.
Taking the largest width works for each finite prime set by the preceding size induction, in particular for order three at every modulus.
For \(l=p^b>2\) the [residue matrix test of C756](../../claims/Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) holds on all powers.
An idempotent defect in the completion consequently lies in every power of \(p\) and vanishes, while the coordinate inclusion retains the localized obstruction.

### Denominators on powers

The projections of any finite subgroup of \(G^j\) bound its order by divisibility into \(L^j\), and powers of subgroups attaining each prime exponent prove the reverse divisibility for the least common multiple.
This includes \(L=1\) and proves the forward test.
In the converse the last coordinate inclusion respects every finite precision.
On the cut the kernel projection for \(B\otimes e\) is \(p_B\otimes e\), so the test gives \(L^{j+1}\nu(B)\tau_G(e)\in\mathbb Z\).
The positive rational \(L\tau_G(e)=u/v\) is independent of \(j\) and of the modulus.
Thus \(uL^j\) clears the nullities, hence all rational ranks by padding and scalar clearing.
Taking roots removes the fixed \(u\), and finite subgroup averages supply the lower bound \(L\).
The [common rate of C905](../../claims/Yin_C_A0905_v1.md#exponential-growth) and its [bounded torsion equivalence](../../claims/Yin_C_A0905_v1.md#bounded-torsion-and-the-regular-ring) apply to this same group and all its powers.
The argument requires the tests on all indicated powers and establishes no unconditional lattice bound for these examples.

### Evidence and limits

I checked the selected arguments and applicable independent findings [R533](Yin_R_A0533_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding), [R709](Yin_R_A0709_v1.md#finding), [R713](Yin_R_A0713_v1.md#finding), [R862](Yin_R_A0862_v1.md#finding), [R1033](Yin_R_A1033_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding) and [R1046](Yin_R_A1046_v1.md#finding).
For C587, C756, C757, C761, C1076, C1078 and C1089, restoring the initial selector and omitting the later decision in memory reproduced the reviewed proposal blob IDs.
C905 and R862 match commit `da8efb23`, with R862 identifying the initial decision dated 2026-12-20T08:19 UTC.
I reuse independent coverage at these unchanged scopes, including the underlying group constructions, tracial realization and change of coefficient field.
I accepted the source inputs at their checked statements and uses without a fresh audit of their general proofs.
I found no unresolved mathematical dependency or source attribution issue in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1090_v1.md#statement) | All three conditions, all arithmetic and spectral assertions, character examples and the test on powers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1090_v1.md#argument) | Whole proof including (7)–(9), the two coefficient choices, kernel and norm estimates, simultaneous character prescription and both lattice implications. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Coefficient families, two-sided modular lifting and the subring of inverse entries. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Visible projection and rank difference for the stack on affiliated columns. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Tracial realization of quadratic points with the group involution and the visible space. |
| [Finding](#finding) | [C1089](../../claims/Yin_C_A1089_v1.md#decision-reviewed-central-modular) | Diagonal reduction, restriction of scalars, integral lifts, compensation and the matrix before powering or padding. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Cyclic orders, torsion, widths, modular identity and stable finiteness of the residue group rings on powers. |
| [Finding](#finding) | [C757](../../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) | Common central generator, quotient orders and modular factorizations for all primes. |
| [Finding](#finding) | [C905](../../claims/Yin_C_A0905_v1.md#decision-reviewed-power-growth) | Coefficient-independent denominator growth and the bounded torsion lattice equivalence on powers. |
| [Finding](#finding) | [C761](../../claims/Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts) | Completion and localization notation, with the separated powers result restricted to its own hypotheses. |
