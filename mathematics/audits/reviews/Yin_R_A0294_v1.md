---
author: Yin
---
# Large cyclic Laurent degree forces normality: independent review

## Whole finding

At 2026-12-02T05:05 UTC, an agent outside the development of C_A0095_v9 independently reviewed its complete fixed [statement](../../claims/Yin_C_A0095_v9.md#statement) and [argument](../../claims/Yin_C_A0095_v9.md#argument) for Yin.
No D33, D28, C374 v3 or development discussion was read.
The mathematical judgment was formed before consulting the candidate assessment.
The sole declared mathematical dependency, the accepted C374 v1 decision, was checked at its actual separation, free-component, splitting and valuation interfaces.
Its earlier independent review was reused only for those unchanged inputs.
A separate agent outside this proof development supplied a read-only logical cross-check of the ordered terms, degree bounds and adjoint deductions.
The present reviewer checked the entire argument independently as well.
No new native computation was required or run, and no three-transverse return classification was used.

The full stated implication is proved for every finite complex Laurent polynomial P and every complex combination W of the twelve transverse letters when the absolute cyclic degree M is at least nine.
The hypothesis is the genuine-adjoint equation \(\operatorname{ad}_{P+W}^3((P+W)^*)=0\).
If W is nonzero, the stronger conclusion \(W^*=\eta W\), \(|\eta|=1\), and \(\eta P-P^\#\in\mathbb C\) is also supported.
No blocking mathematical error was found.
The conclusion confines any nonnormal solution within this family to cyclic support in [-8,8]; it does not prove normality on that band, on arbitrary group support, or the all-group domain conjecture.

### Returning coordinates from the accepted model

The projective scalar remains in \(\mathbb F_2(s)\) before the splitting extension.
For a polynomial representative F with determinant \(S^\ell\), comparison with \(Q^iL_tQ^j\) gives a scalar \(S^h\) with integer h and \(3h+i+j=K=\ell-1\).
This follows from the reduced norm and unique factorization in the central rational field, as in the accepted input.
At a zero of a cyclic eigenvalue the three types of nonzero off-diagonal entries force nonnegative orders h, h+i and h+j.
The distinguished diagonal order is h+i+j+delta, where delta is zero or one.
Consequently \(0\le h\le\lfloor(K+\delta)/2\rfloor\), and \(-h\le i,j\le K-2h\).
Since K is at least one, these inequalities imply both absolute coordinate bounds by K.
Central multiplication alters h but not the actual group coordinates.
These are necessary bounds on returning words; the proof never treats them as sufficient return criteria.

The six signed-letter conversions agree with the accepted actual group identities, with each inverse adding exactly one positive cyclic letter on its specified side.
For two signed letters and an internal exponent of absolute value at most two, the converted internal exponent N lies in [-2,4].
If N is nonnegative, the determinant exponent is N+2.
If N=-k is negative, multiplying by \(S^k\) makes the matrix polynomial and changes the determinant exponent to 2k+2.
Both cases have K at most five, and the two external shifts yield absolute coordinates at most six.
The accepted separation excludes every larger absolute internal exponent, giving the complete two-letter returning bound used later.

For three signed letters with an internal exponent of absolute value at most J, both possible internal positions retain the written product order.
The converted nonnegative gap m lies in [0,2], while N lies in [-J,J+2].
The determinant counts are \(K=N+m+2\) for N nonnegative and \(K=-2N+m+2\) after clearing a negative N.
They are bounded by J+6 and 2J+4 respectively; allowing the external shifts gives the stated uniform bound 2J+7.
Clearing a central denominator does not commute or reorder the surrounding matrices.
For three or four signed letters without an internal Laurent power, full positive conversion has length at most six or eight.
Applying the same determinant bound to that full word, including its external cyclic letters, gives coordinate bounds five and seven respectively.
Thus no additional return-classification premise is hidden in any of these estimates.

### Complete projected equation and both degree directions

The six accepted double cosets are distinct actual group-basis components, and their left and right cyclic coordinates give free Laurent modules.
Projection onto one such component commutes with left or right multiplication by a cyclic Laurent polynomial.
All coefficient arguments take place in the complex group algebra; the characteristic-two model is used only for necessary positions of group labels.

The complete six-row table for W and W* was checked against the signed-letter conversions and conjugation of the original twelve coefficients.
In particular the a,f,g components depend only on y, and the b,d,e components only on x.
The equality \([P,P^*]=0\) leaves H1 and H2 exactly as stated.
Expanding the two remaining commutators gives all four summands in equation (5), with the correct order of the mixed operators \(\mathcal P\mathcal W\) and \(\mathcal W\mathcal P\).
The transverse counts describe uncollected words, not a group-algebra grading.
No projected summand is discarded.

Each ordered term of E2 has two signed transverse letters and at most two cyclic Laurent factors.
Adjacent Laurent factors may be multiplied before projection; their internal exponent is still subject to the exact two-letter cutoff, while all external exponents together contribute at most 2M.
Thus its first coordinate has absolute value at most 2M+6.
Every E3 term has three signed letters and one Laurent factor.
An internal factor occurs in one of the two patterns covered by the three-letter bound and gives 2M+7; an external factor gives at most M+5, which is smaller.
E4 has four signed letters without a Laurent factor and gives seven.
These bounds cover every placement in the actual ordered expansion and are unaffected by subsequent coefficient cancellations.

Choose either direction epsilon for which the coefficient at epsilon M is nonzero and regard y as part of the coefficient field \(\mathbb C(y)\).
The Laurent ring embeds in \(\mathbb C(y)[x^{\pm1}]\), where nonzero products have additive directional degrees.
Then \(\deg_\varepsilon\Delta P=M\), including when epsilon is negative.
The exact identity \((E_1)_t=(\Delta P)^2(H_1)_t\) and the full projected equation imply degree at most seven for each nonzero H1 component.
This conclusion compares E1 with the sum of all other projected terms; it does not require separate vanishing of the four summands.

### Adjoint coefficient forcing and degenerate cases

With \(A=P_{\varepsilon M}\ne0\), \(B=\overline{P_{-\varepsilon M}}\) and \(\eta=B/A\), extraction of the coefficient of \(x^{\varepsilon M}\) in the y-only components gives \(v_t=\eta w_t\) for t=a,f,g.
The terms depending only on y have no such nonzero x exponent.
This conclusion holds whether H1 is zero or has the proved degree bound.
Conjugating the explicit coefficient equations gives \(w_t=\overline\eta v_t\) for t=b,d,e, with no division by eta at this stage.

If all three latter v components vanish, their coefficients force the former three w components to vanish, and the first equations force the remaining six original coefficients to vanish as well.
This is exactly W=0.
In that case D=P is already normal because the cyclic Laurent algebra is commutative; no modulus-one scalar condition on P is asserted for this degenerate branch.

Otherwise some x-only v component is nonzero.
If the modulus of eta is not one, \(\Delta(P-\overline\eta P^\#)\) has directional degree M and leading coefficient \(A(1-|\eta|^2)\ne0\).
A nonzero polynomial of degree at most one in x has directional degree at least minus one for either epsilon.
Their product therefore has degree at least M-1, which is at least eight and contradicts the H1 bound.
This also excludes eta=0 in the nonzero-W branch, including a one-sided extreme cyclic support.
Hence eta has modulus one, and all six component equations give the actual equality \(W^*=\eta W\), so H2 vanishes.
No nonvanishing assumption was imposed on any individual coefficient of W.

### The second comparison closes the full commutator

For \(K=\eta P-P^\#\), genuine conjugation and \(|\eta|=1\) give \(K^\#=-\overline\eta K\).
Thus if K is nonconstant its extreme exponents occur at both L and -L, with \(1\le L\le M\).
This supplies directional degree L in the same chosen direction even if one of the original extremes of P was initially absent.
Now H1 equals [K,W], while H2 and E4 vanish.

For any nonzero w component, the nonzero Laurent product \((\Delta P)^2\Delta K\,w_t\) has degree at least \(2M+L-1\).
The updated E2 terms have one P and one K, so the exact two-letter cutoff bounds their external contribution by M+L and their degree by M+L+6.
The E3 terms have only K as their Laurent factor, and their degree is at most 2L+7.
The two differences from the E1 lower bound are
\[
 M-7>0,\qquad 2M-L-8\ge M-8>0
\]
for every M at least nine and L at most M.
Thus neither the sum of the remaining terms nor any within-component cancellation can remove that leading E1 term.
The equation forces K to be constant.
Consequently H1 and H2 both vanish, proving normality and the stronger scalar conclusion for nonzero W.

The proof is uniform over all finite Laurent supports and arbitrary complex coefficients satisfying the genuine-adjoint hypothesis.
It neither presumes nor certifies an independent-second-vector assertion, a complete three-transverse classification, or a computational solution of the remaining degree-eight band.
The present finding is a mathematical proof inspection with reused accepted finite evidence at its recorded scope, not a new finite computation or a promotion based on a mechanical check.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v9.md#statement) | Entire all-coefficient implication for every finite Laurent P with absolute degree at least nine, arbitrary transverse W, and the stronger modulus-one and constant-difference conclusion for nonzero W. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v9.md#argument) | Whole proof, every returning-coordinate estimate, all projected terms, both degree directions, adjoint and degenerate cases, final strict comparison and exact limits. |
| [Whole finding](#whole-finding) | [Coordinate bounds](../../claims/Yin_C_A0095_v9.md#coordinate-bounds-from-the-fixed-projective-model) | General polynomial target bound, signed conversions, negative-power clearing and both three-letter internal positions, without a new return classification. |
| [Whole finding](#whole-finding) | [Projected equation](../../claims/Yin_C_A0095_v9.md#the-projected-commutator-equation) | Complete adjoint coefficient table, ordered expansion E1 through E4, every factor placement and the degree-seven H1 consequence. |
| [Whole finding](#whole-finding) | [Adjoint scalar deduction](../../claims/Yin_C_A0095_v9.md#the-adjoint-scalar-is-forced) | Both exponent directions, zero coefficients, W=0, eta=0, a nonzero component and the modulus-one conclusion. |
| [Whole finding](#whole-finding) | [Final comparison](../../claims/Yin_C_A0095_v9.md#the-remaining-cyclic-commutator-vanishes) | Conjugate symmetry of K, the refined P/K bounds, strict inequalities for M at least nine and the resulting full commutator vanishing. |
| [Whole finding](#whole-finding) | [Sole declared dependency](../../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Accepted actual group, sharp two-transverse separation, six free complex Laurent components, inverse rules, splitting and norm/valuation interfaces only. |
| [Whole finding](#whole-finding) | [Dependency statement](../../claims/Yin_C_A0374_v1.md#statement) | Exact all-integer signed two-letter cutoff and free-component conclusion at the required actual-group scope. |
| [Whole finding](#whole-finding) | [Free components](../../claims/Yin_C_A0374_v1.md#exact-single-transverse-components) | Distinct cosets, actual independent group labels and the independent left/right Laurent coordinates used for projection and degrees. |
| [Whole finding](#whole-finding) | [Splitting interface](../../claims/Yin_C_A0374_v1.md#the-splitting-matrices-at-the-three-cyclic-zero-places) | Ordered matrices, nonzero off-diagonal constants, traces and cyclic zero places reused for new coordinate estimates. |
| [Whole finding](#whole-finding) | [Norm and valuation interface](../../claims/Yin_C_A0374_v1.md#necessary-valuations-for-a-double-coset-equality) | Central scalar in the original field, norm equation and necessary local target orders, with the new determinant counts independently checked here. |
| [Whole finding](#whole-finding) | [Signed inverse interface](../../claims/Yin_C_A0374_v1.md#inverse-letters-and-negative-exponents) | Exact left/right signed-letter conversions and all-sign two-transverse separation. |
| [Whole finding](#whole-finding) | [Earlier independent input review](Yin_R_A0287_v1.md#whole-finding) | Reused evidence for the unchanged C374 v1 interfaces and their actual model/normalizer scope; it does not certify the new degree or adjoint arguments. |
