---
author: Yin
---
# Independent review of the perfect virtually abelian group and weighted substitution

## Finding

At 2026-12-24T09:35 UTC I found the full [C1622 proposal](../../claims/Yin_C_A1622_v1.md#decision-initial) correct, including (1)–(4) and the matrix and real coefficient cases.
I reviewed the version through its initial decision of 2026-12-24T09:33 UTC as a separate agent uninvolved in development.
I first checked the statement, proof and cited mathematical interfaces in isolation, then checked the existing evidence for the two prerequisites at the scopes below.
I received no proposer discussion, defense or earlier review of this proposal.

### Group and lengths

Swapping two letters of a three-cycle and exchanging the two unused letters gives an even permutation conjugating that cycle to its inverse.
Thus each three-cycle generator of \(A_5\) has order dividing both two and three in its abelianization.
For each \(H\), cancellation of the representative of \(hx\) gives the left cocycle identity at \(ghx\).
Summation therefore gives a character, necessarily zero.
An integral correction of the sum of any lift leaves its residues unchanged, and two corrected lifts differ in \(L_H\).
Consequently the inverse image of the cocycle graph is a group with kernel \(L\) and quotient \(F\).
For \(g\in F\) of prime order \(p\), the coordinate at \(\langle g\rangle\) in its own summand has residue \(\chi_{\langle g\rangle}(g)\ne0\).
It is fixed under the permutation by \(g\), so the corresponding coordinate in the \(p\)-th power of any lift is a nonzero integer.
This excludes prime-order elements, including in the kernel since \(L\) is free abelian.
The differences \(e_{gH}-e_H\) generate \(L_H\) and become additive in \(g\) in the coinvariants.
Their images vanish by perfectness, giving \([K,L]=L\), and the derived group also maps onto \(F\).
The lattice has positive rank since each \(H\) is proper.

The finite action and lift multiplication tables give unique lattice and quotient coordinates, hence a presentation and word test.
Each loop identifies two infinite cyclic subgroups of this same base.
For \(r_z u r_z^{-1}\) test membership in \(\langle z\rangle\), and for \(r_z^{-1}u r_z\) in \(\langle z^2\rangle\), checking parity in the second test.
The [C413 normal form and tree argument](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) applies to these injective edge maps.
Pinches decrease stable-letter length, and a finite cyclic subgroup fixes a vertex, hence lies in a conjugate of the torsion-free base.
Right multiplication by a base generator adds one of finitely many lattice increments.
Thus each exponent is \(O(n)\) on the intrinsic ball of radius \(n\), giving the claimed ball count.
Writing \(a=2q+s\) for nonnegative exponents, \(s\in\{0,1\}\), costs at most three letters beyond the cost of \(z^q\).
Inversion handles negative exponents and the number of coordinates is fixed.

### Nullity and spectral measures

The commutator words have zero exponent sums, giving the identity block of \(\varepsilon W\) by telescoping the relators.
The added rows have zero augmentation, and their products with \(D\) cancel because \(g_1^a\) and \(g_i^a\) commute.
Restricting these rows to the last \(m-1\) columns gives a diagonal matrix whose entries are compositions of two injective operators, even though the factors need not commute.
On the cyclic cosets each factor has a nonzero Laurent symbol with only finitely many circle zeros.
The restriction therefore gives rank at least \(m-1\).
By polar decomposition the closure of the range of the injective \(D\) has dimension one, and \(WD=0\) places it in the kernel.
Thus \(W^*W\) has nullity one and augmentation \(I_m\).
The [C513 virtual conclusion](../../claims/Yin_C_A0513_v1.md#statement) applies to this singular positive matrix since \(L\) is locally indicable and has finite index.
The sum trace and omission of zero agree exactly.

Augmentation substitutes \(1\), whereas compression to the zero spectral projection substitutes \(0\) with trace multiplier one.
For the full measure, Gram moments factor under the product trace with the second variable integrated against \(\mu_S\).
The common compact bound for the singular values over the spectrum and continuous approximation give the measure identity, including atoms, by uniqueness.
In particular the full multiplier on total mass is \(m\).

### Weighted inverse

For the scalar exponential take \(c_\rho\ge 2e\|S\|_\rho\), enlarged to at least one.
Each discarded term has weighted norm at most \(2^{-j}\), which also bounds its regular norm.
Unitarity then bounds the truncated operator by two.
Each entry has coefficient \(\ell^2\) norm at most two and support of cardinality \(O((1+n)^l)\) with weights at most \(C_\rho(1+n)^{C\rho}\).
This gives (4) by Cauchy–Schwarz, including at \(\rho=0\).
The scalar estimate costs precisely a factor \(\|f_j\|_A\) for the corresponding tensor term.
After integration by parts the nonzero frequencies are summable for \(d_\rho>l/2+C\rho+1\), and the mean uses only the uniform norm.
The least such integer grows at most linearly in \(1+\rho\).

Absolute convergence permits ordered multiplication of the coefficient series since the two tensor factors commute.
Testing by bounded linear functionals commutes with the sums, and scalar spectral calculus followed by evaluation at the identity detects every scalar coefficient.
Separation therefore gives agreement on the spectrum also for arbitrary Banach algebra coefficients.
Inversion is smooth on the unit group and the strict margin \(b>\|S\|\) permits a single cutoff for both functions.
The two products equal the identity on the spectrum, and differentiating the cutoff times the inverse gives (3) independently of polynomial degree.
This works with a submultiplicative matrix norm and descends to real coefficients by conjugation and uniqueness.

### Source scope

I found the cited support adequate.
I relied on the [normal-form and tree checks in R355](Yin_R_A0355_v1.md#conjugacy-orbit) and the [virtual determinant-class check in R456](Yin_R_A0456_v1.md#finding) at their recorded scopes, without reauditing the underlying external proofs.
The relator and shortening precedents supply ideas only.
The present calculation uses its own kernel trace and lattice rank.
This finding concerns the fixed claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1622_v1.md#statement) | Both groups, (1)–(3), tensor measures and all stated coefficient cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1622_v1.md#argument) | Whole proof including cocycle lifts, coinvariants, normal forms, rank, logarithm, (4) and the two-sided functional calculus. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Base injection, both pinch tests and finite-order elements for cyclic HNN edges. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Singular positive matrices on a finite extension of a free abelian group with the sum trace and zero omitted. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Precedent for exponent rows and the product trace on reducing summands. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Precedent for doubling translations and counting the intrinsic support. |
