---
author: Yin
---

# Independent review of adjoining torsion-free abelian markings in C1752

## Finding

At 2026-12-24T19:26 UTC I found the full statement and argument of [C1752 v1](../../claims/Yin_C_A1752_v1.md#decision-initial) valid through the initial decision of 2026-12-24T19:25 UTC.
I reviewed the proposal for Yin in an isolated agent context, with no role in developing the proof.
I read the fixed submission and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on this submission.
The only input from C1751 was the definition of the estimates.
This finding covers neither the free product transfer nor completion of either Task.

### Rank and partition

Deleting the central letters keeps a legal old list even when the remaining words coincide, since each occurrence retains its own complex parameter.
Adjoints of the new letters only change the signed exponents, so the old matrix is holomorphic in its independent slots as required by C1750.
For each fixed parameter, the trace of every polynomial in \(A^*A\) is the corresponding Haar integral by the product trace and character orthogonality on the generated subgroup.
The common bounded spectral interval gives equality of the measures by continuous approximation, hence also the counts with the specified open lower endpoint, including at zero.

For each complex rank test the largest coordinate difference between any two exponent vectors in its expansion suffices to decide all character collisions.
Orthogonality detects identical vanishing after summation within each class.
Otherwise a nonzero coefficient at the fixed parameter suffices for C1746 (3) as the threshold tends to zero.
This use requires no coefficient bound uniform in the parameter.
The simultaneous generic pattern has full measure because there are only finitely many tests.
Thus the integrated rank is one attained old rank, preserving its denominator.
For example, the scalar list \(1-g_1\) gives rank zero at the trivial marking and one at every nontrivial marking, even though the fiber at the identity character always vanishes.
The old graph assigns one value to each realizable pattern, and real elimination applies after encoding real and imaginary algebraic constants by isolating intervals and polynomial equations.

### Uniform estimate

The integral real tests in C1750 give Laurent coefficients over the Gaussian dyadic rationals in the real parameter coordinates.
All possible class sums form a finite list.
After clearing denominators, any coefficient nonzero at \(u\) has at least one nonzero scaled component of absolute value at least \(h_{\mathcal G}(u)\).
This argument still applies when other coefficients cancel exactly.
Writing \(h=h_{\mathcal G}(u)\), the norm term is unchanged by the phases and is at least \(h\).
For \(s\le h\), only nonidentically zero tests can contribute to the bad set, and \((D/h)^{1/k}\le D/h\) gives the displayed union bound.
For \(s>h\) one has \(h^{-1}s^{1/k}\ge1\).
The norm term alone suffices when the list is empty.

The mass on \((0,t]\) is bounded by the summed input dimension \(n\) on the bad set and by \(Cs^{-1}t^\alpha\) elsewhere.
Both terms have exponent \(\alpha/(k+1)\) after the stated choice of \(s\), with one common factor \(h^{-1}\) since \(h\le1\).
For old and new lists a valid modulus in C1750 is \(\sum_j B^{\ell_j}|u_j-u'_j|\), where \(B\) is the common entry norm bound enlarged to at least one and \(\ell_j\) is the corresponding word length.
Thus the converse in C1750 gives the required lower bound for all thresholds with equality at zero.
Nonempty old parts justify the holomorphic searches, and the maximum over their finite test lists covers the real tests as well.
For unrestricted markings, saturation rules out each negative answer in the rational span of the positives.
When none lies there, a single integral functional separating all the negatives from that span realizes the pattern as in C1747, including the all-positive case by the zero functional.

### Sources and limits

The cited inputs cover the uses checked here.
In particular C1746 (3) concerns the character sum itself, so its use requires no free group hypothesis on the old tuple.
I used the accepted project results and the recorded Coste elimination theorem at their cited scopes without re-auditing the underlying external proofs.
I found no missing source or required correction in this transfer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1752_v1.md#statement) | All scalar slots and markings, effective input estimates, finite relation refinement and preservation of rank values. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1752_v1.md#argument) | Whole proof from the fiber law through generic rank, the uniform weighted estimate and reconstruction of the lower count. |
| [Finding](#finding) | [C1751](../../claims/Yin_C_A1751_v1.md#input-estimates) | Definition of the old and new input estimates, including repeated words and nonempty parts. |
| [Finding](#finding) | [C1750](../../claims/Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Both effective conversions, the norm modulus, holomorphic zero tests and integral polynomial weights. |
| [Finding](#finding) | [C1746](../../claims/Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Character bound (3), trivial torus and Fourier integration for bounded matrices. |
| [Finding](#finding) | [C1747](../../claims/Yin_C_A1747_v1.md#decision-reviewed-central-extrema) | Rational span criterion and realization of finite answer patterns. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order rank selection after reduction to rational coefficients. |
