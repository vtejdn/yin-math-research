---
author: Yin
---
# Independent review of the determinant bound on kernels and its arithmetic consequences

## Kernel determinants and arithmetic

At 2026-12-13T17:27 UTC I completed the mathematical inspection for Yin of the [initial C469 v1 candidate](../../claims/Yin_C_A0469_v1.md#decision-initial), worktree Git blob `10255b70a8c0a9234fab565aa51604d6c242d272`.
I received the fixed candidate, task scope and review instructions in a separate agent context and took no part in development or repair.
I had no development discussion, author defense or prior verdict on the candidate.
I formed my first findings from the argument and its mathematical inputs before consulting the supporting project reviews and comparing C352.

The [whole argument](../../claims/Yin_C_A0469_v1.md#argument) establishes all three parts of the [statement](../../claims/Yin_C_A0469_v1.md#statement) for the stated single-group hypothesis.
I found no unresolved mathematical premise.
These necessary conditions for \(D(G)\) leave open the implication to soficity in [A0007](../../tasks/Yin_T_A0007_v1.md#contract) and the lower bounds without \(D(G)\) in [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Effective domain and range

Put \(H=\ell^2(G)^l\), \(F=E^\perp\) and \(Y_F=Y|_F\).
In the kernel equations for \(T_j\) the second input \(v\) belongs to \(E\), so \(V^jv\in E\) is orthogonal to \(Yu\in F\).
Both vanish, whence \(v=0\) and \(u\in E\).
On \(F\oplus H\) identify the output space \(H\oplus F\) with the input space by sending \((a+b,c)\) to \((a,b+c)\) for \(a,c\in F\), \(b\in E\).
This equivariant isometry onto the input space preserves the absolute value of the restriction.
The resulting upper triangular operator has diagonal \(Y_F,V_E^j,Y_F\), and its adjoint is injective by successive solution of the lower triangular equations.
The possible entry \(eV^j(1-e)\) requires no invariance of \(F\).

The ordinary logarithm on this injective restriction accounts for precisely the positive singular spectrum of \(T_j\).
I checked the bounded invariant-corner formula in [HS07, Proposition 2.24](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and the [finite tracial product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at the scope of the existing source inspections.
Normalizing the effective corner and multiplying back by its trace gives exactly the three inherited traces, omitting empty corners.
The two \(Y_F\) terms each give \(\mathcal P(Y)\), finite by boundedness and \(D(G)\), and invertibility on \(E\) gives the middle term \(j\operatorname{tr}_E\log|V_E|\).
This covers \(E=0\), \(E=H\) and nonclosed range of \(Y\).
Dividing (2) by \(j\) proves (1) without a spectral gap.
The [C451 calculation](../../claims/Yin_C_A0451_v1.md#the-determinant-identity) supplies the precedent for the off-diagonal powers only.
Its central unitary and determinant hypothesis on a direct square play no role here.

### Weights and scalar restriction

For a generator \(\theta\) the real evaluation map on polynomials of degree below \(b\) is injective since vanishing at the chosen places implies vanishing at all \(b\) distinct roots.
Thus the indicated lattice is full even before integrality is known.
A nonzero element of \(\mathbb Z[\theta]\) with every modulus below one would contradict (3), since some weight is positive.
The image is therefore uniformly discrete by taking differences, so its representatives modulo the lattice in a bounded fundamental region are finite in number.
It is free of rank \(b\) and closed under multiplication by \(\theta\), giving the asserted monic integral annihilator.

The half-size box has volume \(C^b\) since each complex pair supplies two real coordinates with the same \(r_\sigma\).
The lattice count over a fundamental region has mean \(C^b/\operatorname{covol}(\Lambda)>1\), giving the required difference of two distinct points.
This is [Blichfeldt's principle, Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](https://personal.science.psu.edu/rcv4/677C03.pdf#page=4), checked for attribution to the argument proved locally.
Complex moduli cost at most the factor \(\sqrt2\).
Nonnegative weights allow substitution of the modulus bounds to majorize the sum in (3).
Since \(\sum_\sigma w_\sigma r_\sigma=-\sum_\sigma(w_\sigma-\bar w)^2\), letting \(s\) grow forces equality of the weights even if some were initially allowed to vanish.
The case of zero total weight already gives equal nullities.

The primitive element exists by separability in characteristic zero, as in [Hungerford, Proposition V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313).
I checked the statement and its applicability.
If \(a>0\) clears the denominators of the monic minimal polynomial \(f\), then \(a^b f(X/a)\) is monic integral and annihilates the scaled generator.
For \(A\) of size \(m\) by \(n\), \(B\) intertwines the \(n\) and \(m\) copies of the multiplication matrix, also for the inverse scalar.
After the two evaluation changes of basis, \(B\) becomes the direct sum of the embedded matrices times the same nonzero integer.
On the kernels the resulting equivariant isomorphism has a polar isometry identifying the inherited traces and an invertible positive part whose determinant cancels with that of its inverse.
Thus the trace in (1) gives precisely (3), without a factor \(1/b\).
Coordinate conjugation fixes the real group shifts and preserves the trace of projections, giving the required pair symmetry.

### Eigenvalues and modular inverses

I checked [C347 v7](../../claims/Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) and reused the [independent time-chain review](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains) for its unchanged proof.
The intrinsic estimates replace the finite-model estimates, and the [punctured logarithmic bound](../../claims/Yin_C_A0347_v6.md#removing-exactly-the-zero-mass) excludes transcendental atoms without assuming integrality of eigenvalues.
For the bounded integral input \(T\), faithfulness and the increasing kernels give \(k\mu_T(\{\lambda\})\ge\nu(T-\lambda)>0\) at every eigenvalue.
This gives precisely the algebraicity needed to choose \(p\).

On \(\ker p(T)\) the interpolation idempotents sum to the identity and have pairwise zero products because the corresponding polynomial identities hold modulo the square-free polynomial \(p\).
Their ranges are the full individual eigenspaces, and their boundedness gives the inverse to the sum map even for nonnormal \(T\).
For \(h(\lambda)\ne0\) every \(\sigma(h(\lambda))\) is nonzero.
The same similarity calculation therefore tests every nonzero element of \(\mathbb Z[\lambda]\), with positive total weight at most \(k\).
This proves integrality and the bound \(k/[\mathbb Q(\lambda):\mathbb Q]\).
Part 1 applies for each positive exponent separately because embeddings fix \(T\) and carry powers to powers.

For the modular left inverse, \((I-CA)/q\) is integral and square on the input coordinates.
Any nonzero kernel vector would give eigenvalue \(1/q\), excluded for every integer \(q>1\).
For a modular right inverse the adjoint has a modular left inverse and \((\operatorname{ran} A)^\perp=\ker A^*=0\).
There is no assertion of closed range or of a two-sided inverse modulo \(q\).
The stated \(1/3\) eigenvalue in [C465](../../claims/Yin_C_A0465_v1.md#statement) would therefore obstruct \(D(G)\) on that overgroup.
I checked this implication only, without relying on or reviewing the example's construction.

### Source scope and overlap

I verified [Balci–Skandalis, arXiv:1501.05753v1, Proposition 4.5 and Corollary 4.6, p. 11](../../literature/pdf/BS15.pdf#page=11) as a comparison.
The proposition concerns sofic traces on the free group and the corollary covers square matrices over the algebraic numbers for sofic groups.
Extend the embeddings of \(K\) to the algebraic closure and pad with zero rows or columns.
Adding rows preserves nullity and each added column increases it by one for every embedding.
For arbitrary group size the finite support lies in a finitely generated subgroup, and the right-coset decomposition preserves the canonical trace.
I used the existing source inspections for HS07 and FK52 and did not conduct fresh full proof audits of the cited external works.

[C352 v1](../../claims/Yin_C_A0352_v1.md#statement), with its [independent review](Yin_R_A0242_v1.md#regular-ranks-across-number-field-embeddings), already gives part 1 and equality at every power under the same \(D(G)\).
Its [volume argument](../../claims/Yin_C_A0352_v1.md#varying-the-archimedean-sizes) applies to ranks for an integral generator.
Here testing on a kernel gives the inequality also for a generator whose integrality is still to be proved.
This distinction matters for part 2 and hence part 3.
The sofic special case of eigenvalue integrality is also recorded in the [earlier check of Thom's theorem](Yin_R_A0070_v3.md#whole-finding).
The comparisons supply no premise of this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Kernel determinants and arithmetic](#kernel-determinants-and-arithmetic) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#kernel-determinants-and-arithmetic) | [Initial decision](../../claims/Yin_C_A0469_v1.md#decision-initial) | Fixed open candidate and its declared proof inputs and comparisons. |
| [Finding](#kernel-determinants-and-arithmetic) | [Statement](../../claims/Yin_C_A0469_v1.md#statement) | All three assertions under the single-group determinant bound with the summed canonical trace. |
| [Finding](#kernel-determinants-and-arithmetic) | [Argument](../../claims/Yin_C_A0469_v1.md#argument) | Whole argument including (1)–(3), both changes of coordinates, every positive power and both modular implications. |
| [Finding](#kernel-determinants-and-arithmetic) | [C347 v7](../../claims/Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Algebraicity through positive Brown mass for bounded integral matrices under the same hypothesis. |
| [Finding](#kernel-determinants-and-arithmetic) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Iteration on the effective corner and conversion to inherited traces. |
| [Finding](#kernel-determinants-and-arithmetic) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products, powers and invertible similarities in the identified corners. |
| [Finding](#kernel-determinants-and-arithmetic) | [C451](../../claims/Yin_C_A0451_v1.md#the-determinant-identity) | Precedent for the growing off-diagonal power only. |
| [Finding](#kernel-determinants-and-arithmetic) | [BS15](../../literature/pdf/BS15.pdf#page=11) | Proposition 4.5 and Corollary 4.6 with the rectangular reduction for the sofic comparison. |
| [Finding](#kernel-determinants-and-arithmetic) | [C352](../../claims/Yin_C_A0352_v1.md#statement) | Existing rank and power invariance under the same hypothesis, for comparison. |
| [Finding](#kernel-determinants-and-arithmetic) | [Hungerford](../../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) on finite separable extensions. |
| [Finding](#kernel-determinants-and-arithmetic) | [Lattice argument](../../claims/Yin_C_A0469_v1.md#weights-at-the-embeddings-of-a-number-field) | Local proof of the box count, attribution to Blichfeldt's principle and the implication for nonintegral generators. |
