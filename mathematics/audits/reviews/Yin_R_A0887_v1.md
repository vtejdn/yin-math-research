---
author: Yin
---
# Brown atoms, projection products and triangular twists

## Finding

At 2026-12-20T10:57 UTC I found the full [statement](../../claims/Yin_C_A0929_v1.md#statement) supported by the [argument](../../claims/Yin_C_A0929_v1.md#argument) in the revision of [20 December 2026 at 10:54 UTC](../../claims/Yin_C_A0929_v1.md#decision-initial).
I was the separate initial review agent for Yin and took no part in proof development.
I received the fixed claim, the applicable rules and the task scope, then inspected the named dependencies at their uses.
I had no development dialogue, author defense or earlier review of this claim.
This finding concerns the logarithmic identities and their rank hypotheses.
It makes no decision about the [spectral framework](../../tasks/Yin_T_A0009_v1.md#contract) or the rank lattices for [finitely presented torsion-free groups](../../tasks/Yin_T_A0004_v2.md#contract) and [groups with bounded torsion](../../tasks/Yin_T_A0005_v1.md#contract).

### The power and the two projections

For each positive integer \(j\), the only preimage of zero under \(w\mapsto(w-z)^j\) is \(z\).
The invariant kernel of \(L\) accounts for exactly the assumed mass, leaving no atom at zero in the complementary compression.
Any nonzero kernel of that compression would contribute positive mass by the same invariant-corner identity.
When \(E=0\) the off-atom measure and both omitted logarithms vanish, while for \(E=I\) the compression is \(L\) and \(F=I\).

In the nonzero \(E\) corner, \(EV=EVE\) has full rank since its product with \(|L|\) does.
The equality \((EV)(EV)^*=(EF)(EF)^*=EFE\) identifies the nonzero singular laws and gives final support \(E\) for \(EF\).
Its initial support is dominated by \(F\) and has the same trace, hence equals \(F\).
Consequently the corner product gives (1) with a **plus** sign on \(\mathcal P(EF)\).
Positive logarithmic parts are finite throughout, so a finite right side forces both summands finite and a divergent negative integral requires no cancellation.
On \(F\), \(FEF\le F\) gives the nonpositive sign and zero logarithm forces \(FEF=F\), hence \(F\le E\) and \(F=E\).
The converse follows from \(EF=E\) in that case.

### The filtered input

I inspected the needed [C928 argument](../../claims/Yin_C_A0928_v1.md#argument) directly, starting from its [initial registration](../../claims/Yin_C_A0928_v1.md#decision-initial).
Its common cuts lose at most the sum of their complementary traces in normalized matrix rank.
The cosine coefficients of order \(n\) cost \(O((1+n)^{-r-2})\) against growth \(O((1+n)^r)\), giving continuity in measure by [rank cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) and extension by [measure completeness](../literature/FK86/Yin_U001.md#measure-topology-interface).
On the smooth interval, cutoffs and local reciprocals exist and strict contractions have powers tending to zero in every derivative.
Thus [C927](../../claims/Yin_C_A0927_v1.md#statement) applies to each integrable polynomial image with the [base probability](../../claims/Yin_C_A0924_v1.md#central-functions).
The compact Brown support makes its first moment accessible by the two signs of the real and imaginary trace-norm tests.
The truncation error divided by the modulus of the parameter is bounded by the \(L^1\) tail, so trace preservation identifies the spectral probability on polynomials.
The [localized polynomials](../../claims/Yin_C_A0925_v1.md#an-order-bound-from-polynomial-growth) tend to zero in cut square norm after evaluation by bounded convergence at each fixed tolerance.
Letting the rank loss decrease to zero yields convergence in measure.
The resulting equality of the two consecutive local ranks excludes every finite length above \(r\), and [continuity](../../claims/Yin_C_A0925_v1.md#realization) excludes infinite length.

Hence for \(m\)-by-\(m\) self-adjoint \(H\), the summed Brown mass at zero and the kernel trace of each power \(j\ge r\) both equal \(m-\operatorname{rk}H\).
The remaining integral in (1), including its factor \(j\), is \(j\mathcal P(H)\).
At \(r=j=1\) the off-diagonal matrix with blocks \(X,Y\) has squared input modulus \(\operatorname{diag}(Y^*Y,X^*X)\) and squared output modulus \(\operatorname{diag}(XX^*,YY^*)\).
This gives exactly the ordered products in (2), and the source contributes twice the same nonzero singular law.
Both projection logarithms are nonpositive, proving the inequality even at \(-\infty\) and the two simultaneous equality conditions at finite source logarithm.

### The triangular matrix

On [affiliated columns](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the bottom projection of the image has rank \(\operatorname{rk}D\).
Its kernel inside the image projects by \(Q\) onto the image of \(QWP\) with kernel the image of \(C\).
This gives the exact extra rank and its vanishing criterion by faithfulness.
When \(QWP=0\), injectivity of \(U_2\) confines the kernel to \(\ker U_1\), and surjectivity of \(U_1\) lets the first output vary independently of the second.
The sum of the [two polar partial isometries](../../claims/Yin_C_A0893_v1.md#necessity-and-two-elementary-facts) therefore identifies precisely the used supports.
Multiplication on the left by its adjoint preserves the restricted input Gram matrix and leaves a square upper triangular matrix with diagonal \(|U_1|,|U_2|\) on their supports.
The affiliated corner formula gives (3) even for a zero determinant.
Empty supports contribute zero, including when either diagonal vanishes, and the inequality is automatic for a divergent negative diagonal logarithm.

At finite diagonal logarithms both relative inverses have integrable positive logarithm.
The condition \(QWP=0\) gives \(CR=WP\) and \(TD=QW\).
The two Gram factorizations consequently place \(I+RR^*\) on the input support of \(C\) and \(I+T^*T\) on the output support of \(D\), with identity on each complement.
Their logarithms are integrable by the bound \(\log(1+s^2)\le\log 2+2\log^+s\).
Multiplicativity and the square roots give the two halves in (4), with no contribution from the strictly upper block.
Faithfulness gives equality exactly for \(R=T=0\), equivalently \(WP=QW=0\).

### The group traces and source coverage

The cocycle vanishes at the identity and the two unitary actions bound its norm by word length times the maximum step norm on each finite symmetric generating set.
The internal squared norm with normalized trace is \(1+\|b(g)\|_2^2/2\).
This meets [C928 (4)](../../claims/Yin_C_A0928_v1.md#twisting-a-regular-representation) with full cuts.
Regular orthogonality gives the filtered estimate on each finite support by [subgroup inclusion](../../claims/Yin_C_A0836_v1.md#inclusions).
For the rectangular rank assertion the two off-diagonal blocks each have rank at least the source rank by the nonzero spectral contributions for \(BB^*,B^*B\), and their sum is twice that rank by the self-adjoint test.
Thus the twist has ordinary group rank in normalized internal trace and twice that rank on summing the internal coordinates.
Each diagonal separately has the regular star moments, hence the same compact squared singular law and omitted logarithm.
This forces \(QWP=0\) and gives the stated comparison.
For full square input \(P=Q=0\), so (3) gives equality even at \(-\infty\).

I found the source coverage adequate.
I used [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) for the logarithmic ring and multiplicativity, and [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) for the full potential, [invariant corners](../literature/HS07/Yin_U002.md#invariant-corners) and [translation and integer powers](../literature/HS07/Yin_U002.md#powers-and-reciprocals).
Multiplying the normalized corner formula by the trace of the ambient unit restores the inherited trace on every nonempty summand.
The bounded argument of C893 supplies only the support identification.
I relied on the recorded external theorem inspections at their stated depth and did not re-audit the original source proofs or assess the separate regular-closure extension in C928.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C929 statement](../../claims/Yin_C_A0929_v1.md#statement) | All saturated positive integer powers, filtered changes of representation, rectangular and triangular formulas with their equality conditions, and all indicated group twists. |
| [Finding](#finding) | [C929 argument](../../claims/Yin_C_A0929_v1.md#argument) | Whole argument including the filtered Brown and rank inputs, ordered projections, paired supports, zero corners, extended logarithms and both trace conventions. |
