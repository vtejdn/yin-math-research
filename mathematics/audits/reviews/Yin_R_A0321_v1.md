---
author: Yin
---

# Independent review of characteristic-polynomial heights and cyclic matching bounds

## Review arrangement and inputs

This review was performed for Yin at 2026-12-02T12:12 UTC by an agent outside the substantive development of C386.
The fixed [Yin_C_A0386_v1](../../claims/Yin_C_A0386_v1.md), selected at [the height candidate](../../claims/Yin_C_A0386_v1.md#decision-height-candidate), its declared native computation and exact mathematical/source inputs were supplied.
No development draft, strategy dialogue, developer explanation or prior verdict on C386 was consulted.
No substantive proof repair was supplied.

The full Statement, Argument, examples and scope limitations were checked.
The accepted C383 torsion, faithful-adjoint, power-conjugacy and nilpotent matching conclusions are used at their stated scopes.
Its current accepted decision and the actual interface to this proof were read; this is not a new whole audit of its Bass source proof.
C108's actual central basis and letter parameters and C110 v5's full reduced-trace pairing argument were read at their exact uses.
The unrelated cubic hypotheses and short-chain assertions of C110 are not imported.

The official Stacks [Tag 00IA](https://stacks.math.columbia.edu/tag/00IA) and [Tag 0ASH](https://stacks.math.columbia.edu/tag/0ASH) statements and displayed proofs were read directly online on 2 December 2026.
The needed valuation existence and finite-index statements are accepted at that scope.
The Zorn and lying-over foundations are not recursively re-audited, and no pinned whole-project revision is asserted.

The entire authored characteristic-height native, its declared reproduction subsection, and the actually used GF(8), letter-parameter and normalizer interfaces were inspected.
The fixed six-word computation was run to separate reviewer output files.
A supplementary checker was constructed during review to cross-check the finite data without importing the author's arithmetic or normalizer.
That checking instrument was self-checked and actually run; its separate relationship below does not claim independent peer review of the reviewer's own code.
It supplied no repair to the frozen mathematical proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole height finding](#whole-height-finding) | independently reviewed |
| [Supplementary native verification](#supplementary-native-verification) | self-reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole height finding](#whole-height-finding) | [Full statement](../../claims/Yin_C_A0386_v1.md#statement) | All-integer height formula, finite-order equivalence, actual positive heights, computable matching bound, nilpotent support consequence, inverse symmetry and both exact matching examples. |
| [Whole height finding](#whole-height-finding) | [Complete argument](../../claims/Yin_C_A0386_v1.md#argument) | Every local and global height step, actual-group interface, computability step, all ten coefficients in each finite example, parity and projective noncommutation. |
| [Whole height finding](#whole-height-finding) | [Scope and evidence](../../claims/Yin_C_A0386_v1.md#scope-and-evidence) | Source acceptance and native limits, supplied finite transverse sets, necessary conditions only and the original Task boundary. |
| [Whole height finding](#whole-height-finding) | [Accepted class matching](../../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Exact accepted torsion-free actual group, faithful full adjoint representation, separation of all integer powers and nilpotent cyclic class equations; no K1 or all-support conclusion. |
| [Whole height finding](#whole-height-finding) | [Accepted skew model](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Actual faithful projective model, center, nine-dimensional central basis, GF(8) multiplication and exact positive-letter parameters. |
| [Whole height finding](#whole-height-finding) | [Full trace-pairing input](../../claims/Yin_C_A0110_v5.md#decision-reviewed-short-chains) | Only the full reduced-trace pairing proof in the actual-rank section; no cubic, rank-six, common-kernel or short-chain hypothesis is used. |
| [Whole height finding](#whole-height-finding) | [Pairing proof section](../../claims/Yin_C_A0110_v5.md#the-actual-rank-and-common-kernel-inputs) | Nondegeneracy of the full matrix trace pairing after splitting and descent before extension of scalars, independently of that section's other conditional applications. |
| [Whole height finding](#whole-height-finding) | [Valuation unit input](../literature/The26b/Yin_U001.md#the26b-u001) | Only finite-extension-valuation: official Tags 00IA and 0ASH, giving an extension with rational value group and the original base normalization, including inseparable finite extensions. |
| [Whole height finding](#whole-height-finding) | [Valuation normalization](../literature/The26b/Yin_U001.md#finite-extension-valuation) | The actual domination, intersection with the base field and order-preserving rational normalization argument, with the recorded external-foundation limits. |
| [Whole height finding](#whole-height-finding) | [Exact authored finite native](../../computations/programs/Yin_J_A0005/characteristic_height_probe.py) | The complete fixed-word implementation, basis product, adjoint/inverse orientations, characteristic determinant, rational normalization, primitive coordinates, heights and parity controls; actual isolated rerun. |
| [Whole height finding](#whole-height-finding) | [Native reproduction and scope](../../computations/programs/Yin_J_A0005/readme.md#characteristic-polynomial-height-diagnostic) | Exact six-word range, actual basis and helper dependencies, standard-library commands, output content and no word-ball or universal-theorem inference. |
| [Whole height finding](#whole-height-finding) | [Actual GF(8) helper](../../computations/programs/Yin_J_A0005/flag_probe.py) | Only gm, gp, PSI and PARAM as used by the height native; not its other flag or trace-zero computations. |
| [Whole height finding](#whole-height-finding) | [Actual word helper](../../computations/programs/Yin_J_A0005/verify.py) | The seven triangles, make_rules and normal_form for the six reported diagnostic words; no new review of unrelated word-ball or product experiments. |
| [Whole height finding](#whole-height-finding) | [A0002 contract](../../tasks/Yin_T_A0002_v1.md#contract) | The universal complex group-algebra domain question remains unresolved; finite matching bounds are not a completion or an arbitrary-support domain theorem. |
| [Supplementary native verification](#supplementary-native-verification) | [Reviewer's independent-method checker](../../computations/programs/Yin_J_A0005/verify_characteristic_height_independent.py) | Self-checked reproducible instrument using a separate GF(64) split model, matrix conjugation and Gaussian determinants for exactly the six fixed native records; observed execution and degree-bound interpretation only. |

<a id="whole-height-finding"></a>
## Finding: the complete candidate holds with its stated limits

No unresolved mathematical gap was found in the complete candidate proof, with its accepted project and external inputs restricted as above.
The height formula is exact for every integer power and every prime-power constant field in the statement.
The actual finite candidate bound and nilpotent support consequence follow with their full stated quantifiers.
All finite characteristic coefficients and the two exact matching controls were checked.
No numerical or program result is being substituted for the all-integer proof.

### Local and global height

Clearing denominators and dividing the common polynomial gcd gives a primitive coordinate vector unique up to a nonzero constant.
At a finite irreducible place its minimum coordinate valuation is zero.
At infinity that minimum is the negative of its maximum degree.
Scaling coordinates changes the weighted sum by the product formula for the scaling rational function, proving (1).
Zero coefficients correctly contribute infinite valuation and do not alter a finite minimum.

The selected source interface does apply to every finite algebraic splitting field used here.
A valuation ring dominating the base valuation ring has intersection with the base field equal to the original ring: the inverse of an excluded base element is in its maximal ideal.
The extension therefore preserves the original valuation-ring structure.
The finite-index value-group statement allows the extension value group to be embedded order preservingly into the rationals with restriction exactly the original integer valuation.
No separability or ramification equality is needed.

For the local polynomial minimum, choose the first coefficient attaining the minimum in each factor.
At the sum of those two indices, every other product has an index below one of those first indices, hence strictly greater valuation.
The minimum term is unique and cannot cancel.
Repeated multiplication of the linear factors proves (2), even with repeated or inseparable roots.
The chosen extension is normalized on the base field, so the base place weights in (1) remain unchanged and no ramification multiplier occurs.

Triangularization gives the eigenvalues of every positive power with their algebraic multiplicities.
Positive multiplication of all root valuations scales every local minimum by the same integer, including when that integer is divisible by the characteristic.
Summing gives the exact positive-power formula.

For an invertible matrix,
\[
 \chi_{A^{-1}}(T)=T^d\chi_A(T^{-1})/c_d.
\]
Thus the reversed coefficient vector is projectively the required vector in every characteristic, with no missing sign.
Its height is unchanged.
The identity matrix has constant characteristic coefficients, so zero and negative powers are included.

If the height is zero, every primitive coordinate is constant and the nonzero first coordinate shows that the monic characteristic coefficients lie in the finite constant field.
All nonzero eigenvalues then lie in a finite field and have finite multiplicative order.
A common power is unipotent; if its nilpotent part has index at most d, a characteristic power at least d kills it.
This proves finite order without assuming diagonalizability.
Conversely a finite-order power and the proved height identity force zero height.
The finite constant field is essential to this direction.

### Actual group interface and exponent bound

The accepted C383 conclusions identify a faithful nine-dimensional representation of the actual torsion-free group.
A nonidentity element cannot have a finite-order image.
The general height theorem therefore gives a positive integer \(H(g)\).
Conjugacy invariance follows from the actual characteristic polynomial.

For \(w\sim g^n\) with both elements nonidentity, n is nonzero and the exact power formula gives (M).
Each supplied transverse word contributes at most the two displayed signed ratios when the positive integer divisibility test holds.
Taking their finite union proves (B) and its cardinality bound.
The calculation only requires the supplied words and the promised transverse-set hypothesis; it does not purport to decide that hypothesis for arbitrary inputs.

C383's class equation applies to arbitrary finite complex coefficients and every nilpotence index.
Its support inclusion in the actual matching set therefore implies the inclusion in B, and the zero-exponent equation remains \(P_0=0\).
The stated maximum-height bound follows even when some words contribute no candidate, and the empty-set case gives \(P=0\).
No term deletion preserving nilpotence or converse to these coefficient conditions is used.

On the full central simple algebra the reduced-trace pairing is nondegenerate, as the cited C110 paragraph proves by splitting to all three-by-three matrices.
Conjugation preserves this pairing.
If its matrix is J and the adjoint matrix is A, then \(A^{\mathsf T}JA=J\), hence \(A^{-1}=J^{-1}A^{\mathsf T}J\).
This gives exact inverse spectral symmetry.
The argument uses the full nine-dimensional space; it does not assume the cubic equation or a rank assertion on the trace-zero space.
Thus a characteristic-polynomial filter either retains or removes both signed candidates and cannot choose their sign.

### Exact word computation and authored native

C108 gives \(\psi(a,\ldots,g)=(6,1,0,4,2,5,3)\), so the native parameters are precisely \(c_p=\theta^{3\psi(p)}\).
Its GF(8) reduction polynomial is \(\theta^3+\theta+1\).
The basis index is \(i+3j\), and multiplication uses
\[
 (\theta^iX^j)(\theta^kX^\ell)
   =\theta^i(\theta^k)^{2^j}s^{\lfloor(j+\ell)/3\rfloor}
         X^{j+\ell\bmod3}.
\]
This matches the implementation's coefficient bits and central shifts.

For \(c\in E^\times\), both orders of the product of \(X+c\) and \(X^2+c^4X+c^6\) equal \(s+1\).
The positive adjoint applies the first factor on the left and the second on the right, divided by \(s+1\); the inverse adjoint reverses them.
The matrix multiplication order matches the given word order.
The retained basis has nine entries, rather than a trace-zero truncation.

The characteristic determinant's subset recurrence assigns one column to each successive row.
Every permutation appears once and its sign is one in characteristic two.
The diagonal contribution supplies the formal T term, so this is a full characteristic determinant without division by characteristic-dependent integers.
For a word of length \(\ell\), dividing its i-th characteristic coefficient by \((s+1)^{\ell i}\) is the correct scalar-matrix rescaling.
The polynomial gcd/lcm operations reduce all rational coefficients and clear their common denominator.
The primitive-coordinate gcd and maximum degree implement the height definition.

The actual isolated run completed successfully with the four main words and the two declared controls.
The normal forms reported are c, bca, cc, BA, C and ccc in that order.
The normalizer is not used to infer conjugacy or to enumerate additional words.
The ten coefficients agree exactly with the displayed table, including their reciprocal order.
The three primitive vectors, in the native binary polynomial encoding, are
\[
\begin{array}{c|l}
 c,\ acA,\ C &(5,3,2,6,2,2,6,2,3,5)\\
 cc &(17,5,4,20,4,4,20,4,5,17)\\
 bca,\ ccc &(85,119,62,42,54,54,42,62,119,85).
\end{array}
\]
Their gcds are one and their maximum degrees are respectively 2, 4 and 6.
This verifies every coefficient, not merely the height or a characteristic-polynomial hash.

### The two actual matching controls

The displayed parity assignment sums to zero on all seven actual relators, so it defines a homomorphism of the actual group.
Its values on bca and \(c^{\pm3}\) differ.
The height ratio has already excluded every other nonzero exponent, and nonidentity excludes zero.
Together these facts give no conjugate cyclic power and also prove \(bca\notin\langle c\rangle\).

The word acA is literally \(aca^{-1}\), hence is conjugate to c.
If it were \(c^n\), the accepted all-sign power separation would force n=1.
For the actual representatives \(L_a=X+\theta^4\) and \(L_c=X+1\), projective commutation requires a central scalar multiple.
The two \(X^2\) coefficients force that scalar to be one.
The difference of the X coefficients is \(\theta^4+\theta^8=\theta^2\ne0\), so they do not commute.
Thus \(acA\notin\langle c\rangle\).
Power separation now gives exactly the singleton matching set \(\{1\}\).
The isospectral bca/ccc example and the equal spectra of c and its inverse therefore do not become false conjugacy assertions.

<a id="supplementary-native-verification"></a>
## Supplementary finite verification instrument and observed run

The reviewer-owned [checker](../../computations/programs/Yin_J_A0005/verify_characteristic_height_independent.py) is a self-checked verification instrument, separate from the independent relationship of the frozen C386 proof.
It imports no author field arithmetic, basis multiplication, determinant routine or normalizer.
Its use and successful execution do not constitute independent peer review of its own newly written code.

It constructs \(\mathbb F_{64}\) using \(Z^6+Z+1\) and checks that every nonzero residue has an inverse.
A root of \(\theta^3+\theta+1\) supplies the constant subfield.
For each of the 62 parameters \(s\ne0,1\), it uses
\[
 \theta\longmapsto\operatorname{diag}(\theta,\theta^2,\theta^4),
 \qquad
 X\longmapsto
 \begin{pmatrix}0&1&0\\0&0&1\\s&0&0\end{pmatrix}.
\]
It verifies the defining relations and invertibility of the nine basis columns.
Actual letter words and inverses are evaluated by three-by-three field matrix multiplication and Gaussian inversion.
Their conjugation on all matrix units is compared with the recorded nine-dimensional matrices after the explicit basis change.

Gaussian determinants at ten distinct T values check each degree-nine characteristic polynomial at each of those 62 parameters.
This is more than numerical sampling of a rational function with unknown degree.
For a word of length \(\ell\le3\), the recorded numerator matrix has degree at most \(\ell\), so the i-th characteristic numerator over denominator \((s+1)^{\ell i}\) has degree at most \(\ell i\le27\).
The checker verifies that each recorded reduced coefficient can be put over this denominator with the same degree bound.
At each parameter the ten T values force equality of the characteristic coefficients, and 62 distinct parameters exceed the numerator degree bound.
Thus these checks verify the six fixed rational characteristic polynomials exactly.
They do not prove the height theorem for arbitrary matrices, arbitrary powers or arbitrary words.

From an empty output directory, reproduce the observed finite run with Python 3.10 or later, the standard library and assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/characteristic_height_probe.py --seconds 120 --output mathematics/computations/outputs/Yin_J_A0005/characteristic_height_probe_review.json
python -B mathematics/computations/programs/Yin_J_A0005/verify_characteristic_height_independent.py --input mathematics/computations/outputs/Yin_J_A0005/characteristic_height_probe_review.json --output mathematics/computations/outputs/Yin_J_A0005/characteristic_height_independent_review.json --seconds 120
~~~

Both commands completed successfully.
The first returned complete_fixed_word_diagnostic.
The second returned complete_independent_fixed_word_check with 62 parameters, 3348 compared adjoint columns, 3720 characteristic determinant values, and heights \(2,6,4,2,2,6\) for c, bca, cc, acA, C, ccc.
The two JSON files are replaceable generated outputs, not fixed review targets.
The retained programs, parameters, full Claim table and degree argument supply the reproduction basis.

## Supported conclusion and remaining limits

The complete fixed candidate, including its native-supported examples and all stated mathematical interfaces, passes this independent review.
The source input is valuation existence with exact normalization; the local Gauss minimum formula and the global all-integer formula were checked as project arguments.
The actual group bounds are necessary finite matching and nilpotence conditions.
They do not decide conjugacy of arbitrary remaining candidates, turn spectral equality into group conjugacy, settle class-balanced nilpotence, or resolve the arbitrary-support or universal A0002 domain question.
No source reading, native PASS or review-owned checker enlarges those conclusions.
