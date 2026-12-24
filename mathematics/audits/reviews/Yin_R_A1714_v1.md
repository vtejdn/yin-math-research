---
author: Yin
---

# Rank tests and both singular tails for iterated free and central products

## Finding

On 2026-12-24T19:35 UTC I independently reviewed the whole [initial proposal](../../claims/Yin_C_A1754_v1.md#decision-initial) for Yin in a separate agent context.
I had no role in developing the proof.
I read the statement and argument first, then checked the cited mathematical inputs at their uses.
I received no proposer discussion, defense or earlier finding on this proposal.

**Mathematical conclusion.**
The argument establishes both assertions and the group and closure consequences for the fixed tree, fixed tuple sizes and prescribed expressions.
No bound on the lengths of the marked abelian elements enters the proof.

At the trivial group one can count the eigenvalues of \(X^*X\) strictly above \(t^2\) by finite diagonalization.
This count is lower semicontinuous even at zero and takes integer values.
For a free product the alternating products of centered group polynomials have zero trace by reduction of words, and separate normality extends this to the factor algebras.
The scalar base in C1751 has trace weight one.
At each direct product the group trace factors, as required in C1752.
Thus each step preserves denominator one and produces effective estimates for the finitely many requested lists, with letter norms bounded by one.
The empty free product gives the initial group.

Clearing denominators in a rational dependence shows that a proposed nonrelation in the span of the relations is impossible.
If every proposed nonrelation lies outside the span, the rational annihilator contains a functional avoiding all the forbidden hyperplanes, and scaling gives a marking in a subgroup of \(\mathbb Z\).
This includes the all-relations pattern via the zero map.
Independence of the nodes now allows empty refinements to be discarded before the next application of the estimates.
Taking the largest relation bound across the finite refinements preserves all decisions.
Replacing each quantified marking by its realizable patterns, consistently across its occurrences, works in the original quantifier order even with interspersed scalar quantifiers.

For each retained part independent coefficients give holomorphic dependence and the sum of absolute coefficient differences bounds the operator norm difference.
C1750 therefore applies before the slots are identified or conjugated.
For a signed substitution \(u=u(a)\) in a graph matrix, every specialized real weight polynomial remains integral.
If \(1+\|u(a)\|^2\le K(1+\|a\|^2)\) with \(K\ge1\), the old weight is at least \(h(a)/K\) for the union of the specialized lists, including when some tests vanish.
This verifies the direction of the uniform estimate and permits the smallest exponent and enlarged integer constants.

In C837 the relative inverse equations impose the initial support condition and prescribe the image on the final support.
Separate intermediate variables keep the graph coefficients in the allowed list and permit distinct input and output coordinates.
The output projection on \(\ker D\) has kernel \(\ker B_y\), giving exactly \(r(B_y)-r(D)\) with summed traces.
Faithfulness detects zero differences, and full square rank gives both supports by finiteness.
Checking ordinary inversions from the inside consequently detects their domains before using the modified evaluations.
The column projection construction in C837 uses scalar relative inverses even for a zero remainder.
All their inputs are finite regular expressions, so their ranks can be tested by the same graph method without first making any inversion choices.
The only scalar ranks are zero and one, which give respectively zero and the ordinary inverse.
This proves the finite formulas and puts the entire regular closure in the division closure, since the latter is stable under adjoints.
The reverse inclusion follows from agreement on units.

The marking generates the group, so C131 applies with its existential choice of fractions and unrestricted finite-rank witnesses.
The trivial group also satisfies the criterion with an empty sum and scalar fractions.
Finite presentations follow from the finitely generated free abelian factors, disjoint presentations and cross commutators.
In a free product a cyclically reduced word of length at least two has reduced powers of increasing length, and the length-one case uses torsion-freeness of the factor.
Direct products preserve this property coordinatewise.

C516 uses only the affiliated graph image for its comparison with the two coordinate compressions.
The auxiliary kernel causes no loss because restriction of each border to \(\ker D\) retains its entire kernel.
The output threshold for \(t\) and input threshold for \(1/t\) both equal \(t/\sqrt{1+t^2}\), with the upper endpoints included.
Adding the two bounds covers \(t=1\) even for an atom at one.
Integrating the two counts at \(t=e^{-v}\) counts each positive singular value \(s\) with weight \(|\log s|\).
The split at \(\log(C/h(a))/\beta\) gives the stated \(2n\log(C/h(a))/\beta+1/\beta\) bound for positive width, and zero width gives zero mass.
For Gaussian integer slots each nonzero value of an integral weight polynomial has absolute value at least one, leaving only the norm term in \(h\).

**Sources and limits.**
The cited inputs suffice at the scopes below.
The rational span test is justified locally and agrees with C1747.
The inspected Coste source record supplies rational real elimination, which handles algebraic constants by their defining polynomials and rational isolating intervals.
I found no outstanding source issue in the proposal.
I used the established project results at their indicated interfaces without independently reauditing their full chains or the original elimination proof.
This finding concerns the claim alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1754_v1.md#statement) | All quantifiers, finite tests and formulas, both uniform powers, logarithmic bounds, group properties and closure criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1754_v1.md#argument) | Whole proof including the refinements, signed substitutions, nested inversions, both borders and Gaussian integer specialization. |
| [Finding](#finding) | [C1751](../../claims/Yin_C_A1751_v1.md#decision-reviewed-free-products) | Scalar-base freeness, finite list refinements, effective lower counts and denominator one. |
| [Finding](#finding) | [C1752](../../claims/Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Independent product trace, short relation refinements and preservation of the input estimates and rank values. |
| [Finding](#finding) | [C1747](../../claims/Yin_C_A1747_v1.md#the-set-of-values) | Comparison with the finite relation pattern argument. |
| [Finding](#finding) | [C1750](../../claims/Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Holomorphic rank tests and integral polynomial weights with inverse first power. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph equations, dimension of the output and scalar construction of rectangular relative inverses. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both positive singular counts for the same graph system and the endpoint conventions. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure membership for finitely generated groups by the unrestricted equation. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination for finite diagonalization and scalar quantifiers. |
