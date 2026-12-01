---
author: Yin
---

# Independent review of the three-translation mixed Schur certificate

Review performed at 2026-12-01T22:45 UTC for Yin.
The target is the complete [Statement](../../claims/Yin_C_A0170_v2.md#statement) and [Argument](../../claims/Yin_C_A0170_v2.md#argument) of C_A0170 v2, together with the four fixed native inputs bound below.
The reviewer did not participate in this development and read no draft, proof-generation discussion, proposing-agent explanation, or prior verdict on this candidate.
The initial fixed-file read inadvertently included its open candidate-assessment metadata and declared dependencies before initial findings were formed.
That actual reading order is disclosed; no independence is inferred from a claim of blind reading.
The mathematics and programs were then independently checked in full at the scopes recorded here.

## Whole argument and native certificate

The stated full regular rank and actual Schur inverse follow for every specified nonzero coefficient choice and every pair of finite edge Laurent polynomials.
The finite certificate supplies an invertible endpoint over the original complex group algebra, and the two deformation comparisons apply with the stated trace normalization.
No missing mathematical premise or correction was found in the selected argument.
The result remains restricted to its stated mixed inputs.
Neither finite quotient rank nor a vertex division-ring assumption is substituted for original regular rank.

### Actual group and unitary representations

The four indicated integer transvections have determinant one and reduce to the identity modulo three.
Reduction modulo two maps V onto SL3(F2), because all elementary transvections are images of elements I+3Eij in V.
Elementary row elimination generates this finite group; the 7 times 6 times 4 choices of independent columns give order 168, and every invertible determinant over F2 equals one.
The verifier's binary-rank enumeration and the reviewer's independent determinant enumeration both produce exactly these 168 matrices in the declared lexicographic order.

K has four elements, and its displayed E13-entry character is multiplicative, nontrivial on the image of a and trivial on the image of b.
Left K-orbits are the sets Kx; their least-unused representatives give 42 disjoint cosets with unique expressions x=kxj.
The original integer group labels remain distinct from their binary reductions.

For unit zeta the diagonal W is unitary.
The two graphs with signs plus and minus are orthogonal 168-dimensional spaces whose direct sum is both copies of the quotient representation.
Their two off-diagonal blocks are exactly \(\tfrac12(\lambda_D(\bar h)-W^*\lambda_D(\bar h)W)\).
The phase changes by a minus sign under a and remains unchanged under b.
Consequently Ba equals lambda(a) and Bb vanishes.
The weight spaces reduce the whole cyclic edge representation, including inverse powers.
Conjugating the second vertex by a separate two-weight unitary therefore defines an actual representation of the original amalgam for every value of that second unit-circle parameter.
No relation other than the shared cyclic subgroup is imposed.

The three reduced labels are distinct fixed-point-free involutions.
For each source column their destinations are distinct, so each of the 504 supported positions has one original group label.
The formula for the phase quotient has column phase minus row phase, as required by W star lambda(h) W.
The primitive root has order 514; the checked nonzero exponent modulo 514 proves the nonvanishing needed when the Laurent degree difference is zero.
In particular the a positions have difference zero and root exponent 257.
The leading coefficients and the maximum of zero and the difference in (2) are therefore exact complex Laurent data, with no numerical root approximation.

The preliminary inverse-cycle observation is also correct.
The degree differences around a permutation cover sum to zero.
Reversing the involutive supported edges exchanges positive and negative differences, preserving the total positive part.
A unique maximum cover must equal its inverse and, since there are no fixed points, consists of two-cycles.
This observation alone asserts no existence of such a cover.

### Native verification and independent reconstruction

The reviewer ran the tracked verifier with assertions enabled, without importing or rerunning the search:

    python -B mathematics/computations/programs/Yin_J_A0012/verify.py --input mathematics/computations/programs/Yin_J_A0012/inputs/trial1.json --output mathematics/computations/outputs/Yin_J_A0012/independent-c170-v2-verification.json

The run completed successfully.
The checked Python runtime was 3.13.15 with optimization level zero.
The separately named replaceable output was read for its reported scope, values, permutation orders and all 168 diagonal labels.
It reports trial one, root order 514, matching weight 1244, 504 support entries and 305 tight entries.
The program uses no optimization solver and no search output.

The full verifier source and tracked JSON were inspected.
Binary Gaussian elimination enumerates the quotient independently of the search's generator traversal.
Coset, character and phase reconstruction agree with the fixed mathematical conventions.
The input labels are checked against the exact original integer matrices.
Every supported edge satisfies the integral dual inequality.
The matching is a permutation; all matched positions occur in the support and have equality.
The reported primal total equals minus the sum of both dual potential families.
The complete topological order covers every row and places every tight entry on or above its matched-column diagonal.
These checks establish the certificate; the program's success flag alone is not being used as a proof.

A second interactive reconstruction imported neither J program.
It enumerated the group by the parity of the ordinary determinant, rebuilt K-cosets and phases, checked the original labels modulo three, and checked every supported inequality and matching equality.
It removed sinks successively from the tight unmatched directed graph rather than using the verifier's indegree queue.
This independently confirmed 168 points, 42 cosets, 504 supported positions, 305 tight positions, total weight 1244, and the 2205-byte tracked input.
The matching is an involution.
The sink-removal procedure has five layers.
After the row and column gauges the actual polynomial degree is 35.
All 168 matched diagonal positions carry the original label s, with integer matrix I+3E21.
These are observations about this fixed certificate only; no wider coefficient range is adopted from them.

### What the bounded search does and does not establish

The search source was read completely, but its optimization search was not rerun and its ignored historical output was not read.
It uses only the standard library, fixes the 168-point quotient, and rejects requested attempt limits above 64 or time budgets above 120 seconds.
Its deadline is cooperative: it is checked between trials and at Hungarian augmentation boundaries, not by an external hard wall-clock watchdog.
Setup and individual finite calculation segments are not interrupted internally.
This distinction does not affect the retained exact certificate.

The assignment uses integral costs and integral dual potentials.
The penalty for unsupported positions exceeds any possible advantage from the other positions, while the a permutation supplies a supported perfect matching.
The returned supported primal and dual data are explicitly checked.
The deterministic trial zero assigns all weights zero, and trial one assigns the successive integers.
For trial zero there are already three different maximum supported permutation matchings.
Moreover its unmatched graph has two outgoing edges at each vertex; a terminal strongly connected component cannot satisfy the simple-cycle test.
Thus it cannot trigger either the unique-matching success or the alternative cycle success.
The exact trial-one certificate is unique, so successful completion of these two trials makes the source stop there.
This is consistent with the retained first-search account.
The historical elapsed time and original invocation were not independently replayed or inferred from the new verifier run.

The simple-cycle diagnostic and its integer group-product calculations were read as an unused program branch.
No mathematical correctness claim for that alternative certificate is adopted here.
No later seeded weight assignment, larger quotient, or additional search is required or represented.

### The original-group endpoint unit

The primal-dual equality proves maximality.
Any other maximum matching would use only tight edges, since every slack has one sign.
A different tight matching would yield a directed alternating cycle after identifying a column with its matched row.
Acyclicity therefore proves uniqueness.

More importantly for regular rank, the row and column gauges make both exponents in each supported Laurent entry nonpositive as powers of zeta.
Putting z equal to zeta inverse gives an ordinary polynomial over CG.
Its degree-zero entries are precisely the tight leading entries, with the correct combined coefficient in the zero-difference case.
The topological row order and corresponding matching column order make the endpoint upper triangular.

Each endpoint diagonal entry is a nonzero complex scalar times an actual original group element, hence a unit in CG.
Diagonal normalization and the finite geometric inverse of a strictly upper triangular matrix give an inverse in M168(CG).
This argument is valid in a noncommutative ring.
It supplies regular rank 168 in the original group before any generic-rank comparison.
No determinant or rank of a scalar finite quotient matrix is transferred to G.

### Polynomial comparison, the two corners and the Schur expression

Only the matrix-polynomial calculation inside the accepted C22 decision is used.
Its bounded finite-von-Neumann-algebra coefficients hypothesis holds for the finite group-ring coefficients of F.
Its finite-evaluation inequality bounds the total rank deficits on each finite set and yields a countable exceptional subset of the complex line.
Since F at zero already has rank 168, its generic rank is 168.
On the unit circle the scalar gauges and permutations are invertible, so Hf has full regular rank outside a countable set of phases.
Such a unit phase can be chosen, and Hf is an actual affiliated unit.
No nonunitary group representation at the polynomial endpoint is needed.

The accepted C121 interface supplies the same original double and the actual affiliated unit p=1-b+a1+a2.
Its property (T), amenable-action and support-generation assertions are not needed for this proof.

Adding the first column and then the first row gives exactly the displayed matrix M prime.
The edge terms have zero off-diagonal auxiliary blocks.
Allocating the first-vertex and second-vertex terms therefore gives the two displayed triangular corner matrices, with sizes 336 by 336.
The first has diagonal A1 and minus Hf.
The second has diagonal A2 and minus A2.
They are affiliated units and each has unnormalized rank 336.

For this fixed representation the two graph weight spaces have dimension d=168.
The accepted C123 twist is normal and preserves regular rank up to the factor 2d=336.
Its two-corner inequality applies to the actual amalgam for infinitely many, indeed all, unit values of the separate bending parameter.
It gives 336 times rk(M) at least 672.
The two-row upper bound then gives rk(M)=2.
Elimination at the known unit p leaves exactly p-(q+g2)p inverse(q+f1), with the displayed factor order and minus sign.
Its full scalar regular rank gives an actual unit of U(G).

### Coefficients, edge terms and final scope

For fixed nonzero alpha, beta and gamma, the supported entries remain single labels with their prescribed nonzero multipliers.
Their Laurent exponents, matching and tight graph are unchanged.
Every endpoint diagonal scalar remains nonzero, so the endpoint is still a unit in the original group-ring matrix algebra.
The exceptional phase set may depend on these coefficients.
Choosing the phase after fixing the coefficients is sufficient for the stated universal quantifier; no simultaneous phase for all complex coefficient choices is asserted.

Each finite Laurent polynomial in b has zero off-diagonal corner because both weight spaces reduce every positive and negative power of b.
The other corner becomes triangular with diagonal A2 and minus kappa A2, still full for nonzero kappa.
The same rank inequality and Schur elimination therefore apply with the original p and arbitrary stated edge Laurent additions.

No assertion for a zero coefficient, arbitrary matrix over the double, new division closure, universal localization or Tor group is included in this finding.
The preliminary comparison reports no adopted subgroup or height theorem and is not used as a mathematical premise or an exhaustive literature search.
The three accepted dependencies are checked only at their declared interfaces below; their unrelated conclusions and entire historical proof chains are not newly audited.
The complete new argument and its native certificate have been independently checked at the selected scope.
No unresolved mathematical, native-input or dependency-applicability issue remains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Statement](../../claims/Yin_C_A0170_v2.md#statement) | Entire actual regular-rank and Schur-unit conclusion for all specified nonzero coefficients and finite edge Laurent additions; no arbitrary-matrix or zero-coefficient extension. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Argument](../../claims/Yin_C_A0170_v2.md#argument) | Whole original-group representation, phase certificate, endpoint inversion, polynomial comparison, two corners, Schur elimination, coefficient quantifiers, search scope and limitations. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Accepted polynomial-rank decision](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Exactly the declared dependency: bounded matrix-polynomial generic-rank and degeneration calculation only; no zero-product support conclusions. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Polynomial-rank interface](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Finite-evaluation inequality and countable exceptional set, applied to the bounded CG polynomial with full-rank endpoint. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Accepted denominator decision](../../claims/Yin_C_A0121_v1.md#decision-property-t-bending-test) | Exactly the declared dependency: original congruence double and actual affiliated invertibility of p=1-b+a1+a2 only. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Denominator statement](../../claims/Yin_C_A0121_v1.md#statement) | Identification of the actual group and p; no use of property (T), amenable-action obstruction or other Schur-family conclusions. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Accepted two-corner decision](../../claims/Yin_C_A0123_v1.md#decision-mixed-denominator-chain-ranks) | Exactly the declared dependency: trace-preserving regular twists and the two-corner inequality at d=168 and both corner ranks 336. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Two-corner proof interface](../../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients) | Correct normal twists, unnormalized trace factor and degeneration inequality; no unrestricted rank conclusion imported. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Native group README](../../computations/programs/Yin_J_A0012/readme.md) | Entire question, fixed inputs, reproduction, recorded results and limits; cooperative deadline and unreplayed historical search distinguished above. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Search source](../../computations/programs/Yin_J_A0012/search.py) | Full source inspected for actual representation, assignment certificate, deterministic trial order, bounds, stop conditions and unused cycle-branch scope; search not rerun. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Verifier source](../../computations/programs/Yin_J_A0012/verify.py) | Full source inspected and independently executed with assertions enabled and a separate output path; every mathematical certificate check reviewed. |
| [Whole argument and native certificate](#whole-argument-and-native-certificate) | [Tracked certificate](../../computations/programs/Yin_J_A0012/inputs/trial1.json) | Exact native input, group labels, indexing, phases, weights, matching and dual potentials; independently reconstructed without importing either J program. |
