---
author: Yin
---
# Flatness of smooth twisted coefficients and the codimension bound

## Finding

At 2026-12-21T23:58 UTC I independently checked both parts of [C1184](../../claims/Yin_C_A1184_v1.md#statement) for Yin at Git blob `76eebc2b34027cd47ece3204699d831d0755cc7e`.
I worked in an isolated agent context and took no part in proof development or repair.
I formed my findings from the statement, argument and mathematical inputs before reading assessments or prior reviews.
Both conclusions follow for every stated ambient lattice, on both module sides.
This finding covers the Claim alone.

### Smooth relations and formal membership

Putting the commuting monomials first makes their left action ordinary multiplication in the Fourier coordinates even when the remaining monomials fail to commute with them.
I checked Malgrange's 1966 TIFR edition at [III, Example 4.11](../../literature/pdf/Mal66--tifr.pdf#page=54), [VI, Theorem 1.1](../../literature/pdf/Mal66--tifr.pdf#page=92) and [VI, Corollary 1.12](../../literature/pdf/Mal66--tifr.pdf#page=98).
I accept the statements on polynomial, analytic and smooth germs and on families of formal series without auditing their proofs.
Complexification preserves the flat extensions, and the rational circle charts and their inverses have denominators invertible at the chosen points.
This gives flatness of each smooth germ over the Laurent ring of the commuting variables.
Every tensor cycle involves a finite matrix, so a finite partition of unity combines the local polynomial relations into a finite expression in global smooth coefficients.

Theorem 1.1 uses all nearby Taylor series.
The proof supplies them also in the auxiliary real variables, since any formal solution in the original coordinates works at each value of the auxiliary variables.
Differentiation at zero recovers the two real components with common multipliers because the linear forms vanish there.
This verifies the complex membership test using the germ equality, independently of the variable mismatch in the open set restatement.

### Injectivity after imposing central equations

The lowest exponents in a power series ideal have finitely many minimal elements, and cancellation in increasing order reaches arbitrarily high degree since each bounded range of degrees is finite.
For a finite module the module of powers over the Rees ring is generated in degree zero, so the intersection estimate (5) of C1182 extends as used.
It gives both separation and the inclusion \(I\cap\mathfrak m^j\subseteq\mathfrak m I\) for large \(j\).

The regular coefficient keeps \(J^j I\) nonzero in every degree for \(I\ne0\).
If all degree-one generators acted nilpotently on the finite generating set of \(E\), all sufficiently high degrees would vanish.
The resulting nonzero localization therefore has a nonzero fiber at a maximal ideal over its annihilator by finite generation and Nakayama's lemma.
Inverting one generator preserves finite type over \(\mathbb C\).
I checked the [Stacks Project, Tag 00FV, part 1](../../literature/pdf/The26b/00FV--20261125.html#00FW) against the cited source unit and accept the residue field assertion without rechecking the source proof.
The field is \(\mathbb C\) by algebraic closure.
The images of the \(f_b\) in degree zero span this fiber over that field.
Thus the functional gives a nonzero sequence, square summable by the finite jet estimate.
In degree one it carries each product \(h_i f_b\) to \(\chi(d_i)\ell(f_b\bmod\mathfrak m I)\), with a nonzero scalar polynomial on distinct exponents.
The regular representation argument of C1183 applies to this sequence without a rank restriction.

At a central zero the substitution into formal variables has invertible linear part.
Equation (4) of C1182 with field coefficients applies to finite free resolutions over the central Laurent ring, preserving injectivity of multiplication by the selected coefficient modulo the prime.
This use precedes any gap hypothesis and allows zero divisors in the completed quotient.
Rapid decrease gives absolute convergence after each fixed number of derivatives, hence square summability of the individual jets and passage through Fourier summation in each finite jet space.
Separation then gives central ideal membership for every coefficient of the remaining formal variables.
Finite generation permits collecting the multipliers, giving full Taylor membership even at singular zeros.
Away from the zeros some generator is a unit in the formal ring.
The membership test therefore proves (2) for the left module.

### The fixed space and flat dimension

The identity \(a u^{-1}=u^{-1}\alpha(a)\) makes both factors of \(L\) semilinear for the same automorphism.
A maximal annihilator of a nonzero fixed vector over \(P_0\) is prime because central multiplication preserves the fixed space.
Distinct \(H_1\) exponents have distinct eigenvalues, so Vandermonde inversion and the monomial units give the full annihilator \(\mathfrak p P\).
Flatness over \(P\) preserves the kernel of the map given by a finite list of generators of \(\mathfrak p\).
The vector thus survives in the indicated tensor over the fraction field.
The span obtained by contraction is intrinsic and nonzero, and the invertible semilinear maps preserve independence in a shortest presentation.
The resulting dependence of iterates gives a nonzero skew polynomial.
Moving the denominator through \(U^j\) applies \(\alpha^j\) to it.
Clearing denominators and multiplying by a further scalar witnessing zero in the localization preserve a nonzero coefficient over the domain.
The numerator of the surviving vector is nonzero, contradicting (2).

In (3) the first difference on finitely supported sequences is injective and has image the kernel of summation.
The sequences split degreewise on a free resolution, so the homology sequence identifies the first Tor with the fixed space when the preceding module is flat.
Each later generator costs at most one degree by the same sequence and dimension shifting.
For \(d=0\) the commuting case suffices.
Multiplying the first extra generator kills the finite torsion in its commutator image and leaves a free quotient of \(H\), ensuring the required splitting.
Right monomial translates preserve rapid decrease and the left module structure.
In the averaging section a change of representative by a left subring unit cancels by balancing, and right multiplication permutes the cosets.
Induction from the finite index subring therefore passes the bound to all right test modules by direct summands.
Conjugation by the involution gives the other side.

I compared the cited inputs with [R1133](Yin_R_A1133_v1.md#finding) and [R1134](Yin_R_A1134_v1.md#finding).
Restoring each initial selector and omitting its subsequent decision in memory reproduced the reviewed blobs.
The formal exactness and filtration arguments, scalar box estimate, minimal exponent argument, finite free resolutions and first Tor test apply here independently of the later restrictions on projection classes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1184_v1.md#statement) | Both module sides for \(d\le1\) and the bound \(\max(0,d-1)\) for arbitrary \(H\le K\le\Lambda\) with \(H\) commuting. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1184_v1.md#argument) | Entire proof from smooth relations and (1) through (2), the fixed space, (3), finite index and involution. |
| [Finding](#finding) | [C1183](../../claims/Yin_C_A1183_v1.md#decision-reviewed-quantum-classes) | Twisted monomials, regular scalar injectivity, finite minimal exponent sets, finite free resolutions and the first Tor criterion. |
| [Finding](#finding) | [C1182](../../claims/Yin_C_A1182_v1.md#decision-reviewed-formal-splitting) | Equation (4) over the field and the graded proof of (5) with its extension to finite modules. |
| [Finding](#finding) | [Mal66](../../literature/pdf/Mal66--tifr.pdf#page=92) | III, Example 4.11 and VI, Theorem 1.1 and Corollary 1.12 on printed pp. 48, 86 and 92, including applicability to the two complex reductions. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the localized finitely generated commutative algebra over \(\mathbb C\). |
