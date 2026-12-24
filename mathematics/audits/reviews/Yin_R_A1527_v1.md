---
author: Yin
---
# Two by two tests for polynomials in one affiliated operator

## Finding

At 2026-12-24T03:41 UTC I independently checked the full [C1567 proposal](../../claims/Yin_C_A1567_v1.md#decision-initial) of 2026-12-24T03:37 UTC, including the example.
I was a separate agent for Yin with no part in developing the proof.
I read the fixed proposal and the mathematical inputs used below in isolation from development discussions, defenses and prior assessments of this submission.
After checking the argument I compared its lattice steps with the standard references below for attribution.

**Mathematical finding.**
The equivalence, sharp infima, nonnegativity criterion and example follow with the stated inputs.
I found no gap in the deduction.
I took C1565 and C1566 at their initial decisions as hypotheses and checked their applicability here.
Their independent justification remains separate from this finding.

### Scalar and matrix bounds

For \(p\ne0\) the test \(\operatorname{diag}(p,1)\) has polynomial rank two and cost \(\mathcal P(p(X))\), even if \(p(X)=0\).
The resulting finite lower bound \(a\) applies also to \(p^j\), so division by \(j\) gives the power hypothesis of both inputs.
In C1565 (3) the limiting kernel dimension dominates the first one, which is positive at an eigenvalue by faithfulness.
Thus the atom assertion gives algebraicity before the arithmetic test.

Under condition 2, C1566 (2) counts exactly \(q\) nonzero polynomial factors, each of cost at least \(a\).
Scalar multiples \(pI_q\) give the reverse bound on the infimum, including within the two by two tests for \(q=2\).
Consequently condition 3 implies condition 1, and nonnegative tests force \(a=0\) since \(p=1\) is admissible.
Rank zero means the zero polynomial matrix, of cost zero.

### The unit test

Gauss's lemma contracts the minimal polynomial ideal from \(K[z]\) to \((f)\) in \(A[z]\) even for a nonmonic primitive representative.
An inverse for \(s\) modulo \(f\) lifts modulo \(f^k\) because the error has zero \(k\)-th power in the latter quotient.
Hence \(B_l\) has determinant one and \(H_l\) has nonzero determinant \(h\) before evaluation.
The volume identity and layer calculation in C1566 (3) and (5) require no arithmetic assumption, so their use in proving necessity is independent of the comparison in (2).

The lower left entries of \(B_l\) and its inverse are \(h\) and \(-h\).
Both maps preserve \(F\oplus W\) and \(W\oplus W\), the latter by polynomial invariance.
Thus the volume term on \(F\oplus W\) is the full logarithm of an automorphism there.
On \(W\oplus W\) one evaluates the polynomial matrix at the restriction of \(X\) to \(W\).
Polynomial elimination costs zero in total since the shears have logarithm zero and the constant determinants multiply to one in modulus.
On the quotient \(F/W\) the inverse of the action of \(s^l\) is induced by \(u\).
All these diagonal inverses belong to the logarithmic ring, allowing elimination of the off-diagonal blocks.

For \(g=1\) the initial kernel dimension in C1566 (5) vanishes.
The remaining layers have total trace \(w_\sigma\) at each distinct root and the nonzero scalar there is \((\sigma x)^l\).
This gives (1) with the summed trace, also when \(W=0\).
The fixed cost of \(h\) is finite by the scalar bound and logarithmic integrability.
Testing arbitrarily large \(l\) for the unit and its inverse therefore forces (2).

### Equality of weights and integrality

For \(c\) the leading coefficient of \(f\), the polynomial \(c^{d-1}f(z/c)\) is monic over \(A\).
The power basis and the distinct embeddings thus give the claimed full lattice \(O\) of real rank \(2d\).
The two real coordinates per embedding give the squared modulus in the index and make the tilted box volume independent of \(j\).
The bounded indices of \(y_jO\) yield an infinite subsequence with the same principal ideal, so all pairwise ratios there lie in \(O^\times\subseteq R^\times\).
Equation (2) then fixes the weighted logarithm on that subsequence.
The coefficient of \(j\) in its upper bound is \(-\sum_\sigma(w_\sigma-\bar w)^2\), forcing equality of all weights.
Their sum is positive for each \(k\) because the identity embedding contributes at least the original eigenspace dimension.

If \(I_m=I_{m+1}\), multiplication by \(\theta\) preserves the lattice, and its monic integer characteristic polynomial vanishes at \(\theta\) by evaluation on \(1\).
Thus if \(\theta\) is nonintegral, every inclusion is strict.
The small vector estimate gives
\[
 [z_m^{-1}I_m:O]
 =\frac{\operatorname{covol}(O)\prod_\sigma|\sigma z_m|^2}
         {\operatorname{covol}(I_m)}
 \le C^{2d}\operatorname{covol}(O)
\]
for a fixed box constant \(C\).
All such superlattices lie in \(N^{-1}O\) for a common multiple \(N\) of their possible indices, leaving finitely many choices.
For a repeated pair with \(m>n\), the ratio \(x=z_m/z_n\) satisfies \(xI_{n+j}=I_{m+j}\) for every \(j\ge0\) by the product identity.
Both unions are \(R\), so \(x\) and \(x^{-1}\) lie in \(R\).
The strict covolume decrease gives \(\sum_\sigma\log|\sigma x|<0\), contradicting (2) with the common positive weight.
This also covers degree one.

### Normal example

At the atom \(2^mp(1/2)\) is a Gaussian integer, so it has modulus at least one whenever it is nonzero.
A vanishing value contributes zero.
Each linear factor contributes at least \(\log 2\) on the circle by C1519 (5), including roots on the circle.
The equal masses give \(a=0\).
Here \(v=-\sum_{j=0}^{l-1}(2z)^j\) is integral.
At the atom \(H_l\) has sole positive singular value \(2^{-l}\), while on the circle it is invertible with mean log determinant modulus \(\log4\).
The total cost is \((\log4-l\log2)/2\) with the same polynomial determinant for every \(l\).

### Source scope

C1550 identifies the Gaussian arithmetic and Gauss's lemma in Hungerford III.3 and III.6.
C1519 supplies the circle identity directly.
The logarithmic ring and shear uses agree with [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) after trace scaling on nonzero corners.
C469 motivates the test and boxes.
Its argument about weights assumes an inequality for every nonzero element of the generated ring, whereas C1567 obtains (2) only for units.

Two standard attributions are missing from the initial proposal.
The two box arguments use the bounded measurable case of Blichfeldt's principle, with volume strictly above the covolume, as recorded for [Vaughan, Theorem 3.8, p. 4](../literature/VauND/readme.md#yin).
Equality of the weights on restricting (2) to \(O^\times\) is the dual of the spanning assertion in [Keith Conrad, *Dirichlet's Unit Theorem*, §3, pp. 4–7](https://kconrad.math.uconn.edu/blurbs/gradnumthy/unittheorem.pdf#page=4).
Here \(O\) is an order, the embeddings fixing \(i\) select one from each conjugate pair, and Conrad's logarithmic coordinates are twice those used here.
The unit logarithms span the sum-zero hyperplane, whose annihilator consists of the constant vectors.
I checked the identification and scope of these references for attribution only.
Both steps have direct proofs in the proposal, and the argument with \(I_m\) treats \(R\) without presuming it is an order.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1567 statement](../../claims/Yin_C_A1567_v1.md#statement) | All three conditions, all rectangular ranks, the sharp two by two infimum and nonnegativity. |
| [Finding](#finding) | [C1567 argument](../../claims/Yin_C_A1567_v1.md#argument) | All implications, restriction and quotient logarithms, both lattice arguments and the normal example. |
| [Finding](#finding) | [C1565](../../claims/Yin_C_A1565_v1.md#decision-initial) | Power condition, algebraicity and atom formula (3) as hypotheses. |
| [Finding](#finding) | [C1566](../../claims/Yin_C_A1566_v1.md#decision-initial) | Conditional comparison (2) and the separate volume and layer formulas (3) and (5) as hypotheses. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Primitive divisibility over the Gaussian integers. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Linear factors at radius two including the circle itself. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Comparison with the kernel test and tilted boxes, with a different unit hypothesis here. |
