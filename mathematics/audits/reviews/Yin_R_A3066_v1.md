---
author: Yin
---

# Simultaneous invertibility and passage to the larger lattice in C3071 v1

## Finding

On 2027-01-02T10:37 UTC an isolated agent for Yin, uninvolved in developing the proof, independently checked the full statement and argument of C3071 v1.
The initial inputs were the fixed Claim, the A0006 v2 contract and the specified upstream mathematics.
The reviewer saw no development discussion, assessments or prior review conclusions for C3071.
The argument establishes all the stated conclusions.

### Simultaneous invertibility

Here \(\lambda\) is the invariant integral homomorphism, so \(e^{it\lambda}\) is a character for every real \(t\).
In a fixed off-identity coset for index \(i\), independence of the integral frequencies forces each frequency group to vanish in transverse degrees below \(k_i\).
Within one such nonempty group the transverse linear forms are distinct, since they and the common frequency determine the lattice elements.
The first \(k_i\) directional derivatives starting at order zero along a separating direction would annihilate all coefficients by Vandermonde if the group had at most \(k_i\) terms.
Its \(k_i+1\) or more elements and one from each other pair give \(N\ge k_i+R\) even with overlapping supports between indices and with coset zero included.

At fixed \(t\), a nonzero earlier diagonal coefficient gives a nonzero leading determinant polynomial.
Indeed the least monomial at that degree can contribute to its \(n\)-fold power only by occurring in every column, since the order is additive and the transverse substitution acts diagonally on monomials.
Otherwise the coefficient at \(n\alpha_i\) is, up to a nonzero column factor, the product over \(b\) of the discrepancies in (4), by the shift eigenvalues in C3069.
Failure of (4) therefore suffices even at a zero of all selected off-diagonal coefficients.
At the common lowest degree \(d_i\le k_i\) for matrix \(i\), each entry has remainder \(o(\|y\|^{d_i})\), giving remainder \(o(\|y\|^{nd_i})\) in the determinant.
If all conditions fail at one \(t\), the product of the leading polynomials is nonzero on some real direction because a polynomial vanishing on the real space also vanishes on its complexification.
One small step works for every index in the given neighborhood.
In transverse dimension zero the constant terms alone give the point.

For the least remaining \(\alpha\), (3) gives \(N-1-|\alpha|\ge R-1\) derivatives in \(t\) of the common coefficient.
Coprimality separates all \(R\) frequencies, including those from coset zero.
Consequently distinct branches have unequal jets through order \(R-1\) at every crossing.
After identifying duplicate functions, continuity selects a branch on each component of the complement of the locally finite crossing set, and the jet condition prevents switching at a crossing.
This also covers \(R=1\), when distinct branches never meet.
Every branch for \(\alpha_i=\alpha\) has at least one nonzero nonintegral frequency, whereas the common coefficient is periodic.
Its globally selected branch can thus coincide with those branches only on a locally finite set.
The remaining closed conditions cover a dense set and hence the line, contradicting finite exhaustion.

### Changing lattices

The element \(s^n\) centralizes both \(A\) and \(s\), and \(n\mid m\).
Thus \(L\) is normal abelian, torsion-free of rank \(d\), with the two indices \(k,n\) as stated.
For squarefree \(n\ge2\) C3069 applies to \(G/L\) and gives coprimality for the full list of cosets.
Regrouping powers modulo \(n\) leaves the finite terms distinct by their original \(A\)-cosets.
Translation by \(\chi\) fixes the pullback of \(f\) and commutes with the substitutions since the action on \(L/A\) is trivial.
In the last column of the shift the extra factor after conjugation is \(\eta^{1-n}\chi(s^n A)=\eta\), as in every other column.
The resulting phases leave the union size \(N\) unchanged.
When an off-\(L\) term occurs, every translated input meets the simultaneous test.
At the restricted character the unitary shift within each coefficient copy has the \(k\) distinct roots of \(\xi(s^m)\) as eigenvalues.
Using the same eigenbasis in each copy gives exactly the \(k\) translated matrices, so all summands are invertible at this one fiber.
Continuity gives the open set.

For \(k=2\) with all support in \(L\), the only possible nonidentity power is \(s^n\).
If \(c\in A\) satisfied \(c^2=a=s^m\), then \(c^{-1}s^n\) would be a nonidentity involution.
Hence a sign character detecting \(a\) exists modulo \(2A\), and all its translates still send \(a\) to \(-1\).
Real Fourier coefficients imply conjugation under angle reversal at each such character by Fourier uniqueness and continuity.
Thus the first nonzero pair of homogeneous terms, of degree \(j\le N-1\) by Vandermonde for \(P\), gives \((-1)^j\) times a nonzero sum of real squares in the block determinant.
The translated substitutions are invertible, so one real direction works for all finitely many blocks, including the case \(n=1\).

### Moments and rank

Integral linear substitutions and multiplication by Laurent polynomials preserve the C3065 bound with changed constants.
The original coset representation multiplies summed spectral traces by \(m\), preserving finiteness of the omitted-zero moment.
With divergent series, C3065 forces almost everywhere constant rank, which is full by the open set when a term lies outside \(L\).
Inside \(L\) the disjoint Fourier cosets over \(A\) guarantee a nonzero scalar on \(\widehat L\).
Subgroup inclusion preserves its spectral law, so the same criterion gives rank one there.

Restriction \(\widehat L\to\widehat A\) is onto and sends Haar probability to Haar probability.
For a rational pullback, the product of the translates of a Laurent denominator is nonzero and invariant.
Multiplication by it gives an invariant Laurent numerator, since almost everywhere polynomial identities hold everywhere.
Character separation on \(L/A\) places both supports in \(A\), proving descent and preserving the nonrationality hypothesis of C3070 (2).
For \(n\ge2\) the division closure, output and augmented ranks refer to the same group in C3070 over \(L\).
For \(n=1\), \(G=L\) and its division closure is the fraction field.
Clearing denominators in C3070 (3) leaves a nonzero smooth scalar for every rational shift of a nonrational input.
C3065 applies, and the rational changes and triangular eliminations of C3070 preserve moment finiteness by the same positive logarithm estimates, including for unbounded entries.
This yields the stated integer and minimum rank conclusions.

### Sources and limits

The fixed project inputs cover the cited uses.
The real Fourier symmetry also agrees with C3067 and is justified directly here.
No missing external input was identified in the new argument.
This review checks applicability of the upstream results, without a fresh audit of their full proofs or original literature.
It assumes moment finiteness where stated and supplies no general determinant lower bound or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3071 statement](../../claims/Yin_C_A3071_v1.md#statement) | All hypotheses and conclusions, including union size, smoothness and action order. |
| [Finding](#finding) | [C3071 argument](../../claims/Yin_C_A3071_v1.md#argument) | Whole proof, including simultaneous choice, character extensions, real blocks, moments and rank. |
| [Finding](#finding) | [C3069 argument](../../claims/Yin_C_A3069_v1.md#argument) | Squarefree case, transverse jets, shift formulas (6)–(8) and branch crossings. |
| [Finding](#finding) | [C3070 statement](../../claims/Yin_C_A3070_v1.md#statement) | Single occurrence, moment hypothesis (1) and rank formula (2). |
| [Finding](#finding) | [C3070 argument](../../claims/Yin_C_A3070_v1.md#argument) | Scalar reduction (3), log costs and rational elimination at index one. |
| [Finding](#finding) | [C3065 statement](../../claims/Yin_C_A3065_v1.md#statement) | Derivative bound (1) and constant rank implication at divergent (2). |
| [Finding](#finding) | [C3065 argument](../../claims/Yin_C_A3065_v1.md#maximal-minors-and-the-integral-criterion) | Product bound for the weight sequence. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Left coset realization and trace factor. |
| [Finding](#finding) | [C3067 argument](../../claims/Yin_C_A3067_v1.md#a-calculation-in-a-field-of-formal-series) | Comparison of real Fourier symmetry only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction from the full lower-bound questions. |
