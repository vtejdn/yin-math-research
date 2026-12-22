---
author: Yin
---
# Independent review of quadratic observations from states of almost minimal cost

## Finding

At 2026-12-22T02:33 UTC I found that the [argument of C1202 v1](../../claims/Yin_C_A1202_v1.md#argument) establishes the [whole statement](../../claims/Yin_C_A1202_v1.md#statement), including the assertion for the full regular closure without logarithmic integrability.
I inspected Git blob `af70289ec0e401bbbf1df2dbfc0ca215df681bc3` for Yin in an isolated agent context with no role in developing or repairing the proof.
I received the fixed input, objective, scope and applicable rules without proposer dialogue or defenses.
I formed my initial findings from the statement, argument and necessary mathematics before consulting assessment outcomes or prior project reviews.
This finding makes no Task completion judgment.

### Extension and the logarithmic gap

In C1200 the initial and final support projections force the Hilbert space inverse on its actual domain.
The reducing cyclic subspace respects that domain, so the word and relation tests pass to both components of a proper convex decomposition.
For a normal vector the spectral truncations identify the domain test with square integrability of each affiliated product.
In C1201 the central support of the tracial summand gives the largest dominated normal density.
The binomial measurements and simultaneous approximation on the trace and state vectors give the two bounds for its negative logarithmic integral, with the normal mass retained.
Thus finite cost gives an injective \(k\), and the face and uniqueness properties give a positive residual \(\rho\) on the whole extension, including the case of zero residual mass.
These steps require no enumeration of the generators.

Both factors in \(x=(xk^{1/2})k^{-1/2}\) have integrable positive logarithm, the first by square integrability and the second by finite cost.
The lower bound \(B\ge bI\) controls the negative logarithm of \(B\).
Writing \(T=B^{1/2}k^{1/2}\), the sum of squares gives \(\|T\|_2^2=m_\varphi-\rho(B)\), so \(K=TT^*/m_\varphi\) is integrable.
The normal contribution at \(D\) is \(\tau(T^*PT)\), which can be cycled since \(P\) is a bounded contraction and \(T\in L^2\).
Multiplicativity gives (6) with finite logarithms.
Strict Jensen equality forces \(K=I\) at zero gap, and \(\rho(B)\ge b\rho(1)\) eliminates the residual.
Normalization then forces the stated density, whose extension exists exactly under (2) by the normal vector test.

For (3), \(0\le\rho(D)\le\rho(B)\) gives the scalar contraction even when \(\rho(B)=0\), since then both residual contributions vanish.
When the two vectors differ, the nonzero eigenvalues of the projection difference are \(\pm\sqrt{1-\tau(K^{1/2})^2}\).
The absolute difference of expectations of a positive contraction is bounded by the positive eigenvalue, giving (3) by Jensen uniformly in \(D\).
The expectations coincide for equal vectors.
Infinite cost gives the trivial bound one.
Testing all contractions of \(\mathcal M\) with zero scalar component gives \(\|K-I\|_1\le 2\sqrt{1-\tau(K^{1/2})^2}\).
On a minimizing net \(m_\varphi\) stays bounded eventually by nonnegativity of the cost.
The bounds using \(b\) therefore give \(w\to1\) and \(k-m_\varphi B^{-1}\to0\) in \(L^1\).
Taking traces fixes the limiting scalar since \(\tau(B^{-1})>0\).
Every represented norm is bounded by the universal norm, so the residual is bounded by \(1-w\) on the universal unit ball of \(A\).

### Approximating the infimum

Both factorizations of \(B+l^{-1}k_*^{-1}\) hold in the affiliated algebra.
The first gives \(h_l\le B^{-1}\), and the second gives \(h_l\le l k_*\) by conjugating a bounded positive inverse.
Each \(h_l\) has strictly positive finite trace, and domination gives the required products simultaneously on \(E\).
Its inverse has integrable positive logarithm by addition, so its normalized density has finite cost.
For \(Q_l=(I+Z/l)^{-1}\), normalization cancels in \(K=Q_l/\tau(Q_l)\).
The sign of \(\log\tau(Q_l)\) gives the asserted upper bound, and \(\log(I+Z)\) is an integrable majorant by the same algebra property.
This proves approximation without requiring convergence of unbounded state evaluations.
In the circle example there are countably many generating words and every finite sum has at most a pole of finite order.
The logarithmic singularity is integrable but the squared inverse grows as \(|t|^{-2}\), confirming nonattainment for \(B=1\).

### Matrix sizes and the graph limit

Scalar matrix unitaries together with the diagonal copies of the generating unitaries generate \(M_n(A)\).
Embedding the selected rectangles in matrix corners preserves their relative inverse relations with the corners reversed.
The entrywise \(L^2\) test for \(I_n\otimes k_*\) and normalized trace thus give a single admissible state at this size.
For the bounded rectangle \(CB^{-1/2}\), the two squared absolute values on the input and output sides have equal summed traces.
By [C1074](../../claims/Yin_C_A1074_v1.md#from-a-law-to-observations) this yields \(2n\tau_n(P)\) in C1078, including zero output.
For \(t>0\) the changed energy still has a positive scalar term and a sum of squares.
The scalar derivative of \(\log(1+(t-1)p)\) is uniformly bounded for \(0\le p\le1\) near one, validating the derivative after determinant factorization.

The [equations of C1191](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) select each relative inverse by its initial support and the prescribed final component.
The closure of the coordinate image of the kernel thus has the graph projection of the stack.
In C1196 the low nonzero spectral band changes each compression and the limiting projection by rank at most the trace of that band, independently of the weights.
The contraction bounds transfer the strong limit from the case with a spectral gap.
For each fixed \(s\) the inverse square root of \(B_s\) is bounded, so (2) supplies a minimizer on \(M_d(A)\).
The subselector makes \(D\) and \(B_s-D\) sums of squares.
Cycling the bounded factors changes \(d\tau_d(B_s^{-1/2}D B_s^{-1/2})\) into the summed trace on the selected output block.
Strong convergence on the finitely many trace vectors gives the graph block in (5), and the error in (3) tends to zero independently of the weights.

### Evidence and source scope

I checked the invoked arguments against [R1151](Yin_R_A1151_v1.md#finding), [R1152](Yin_R_A1152_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding) and [R1147](Yin_R_A1147_v1.md#finding), including the applicable parts of [R1031](Yin_R_A1031_v1.md#finding) and [R1142](Yin_R_A1142_v1.md#finding).
Restoring each initial selector and omitting the subsequent decision reproduced the reviewed blobs for C1200, C1201, C1078, C1196, C1074 and C1191.
I used the recorded [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) and [tracial predual identification](../literature/AP18/Yin_U003.md#l1-predual-interface) at statement and applicability depth.

I checked Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 in the [HS07 author edition, pp. 3–7](../../literature/pdf/HS07--author.pdf#page=3), including the fraction arguments and the two printing errors recorded in U001.
The denominator term on p. 6 uses the logarithm of its determinant, and the fractions on p. 7 apply to the whole logarithmic class.
I accept these results for the faithful normal tracial state and its normalized amplifications, using the [bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without a new audit of its original proof.
I checked [BL07, arXiv v2, Lemma 3.1, p. 5](../../literature/pdf/BL07--arxiv-v2.pdf#page=5) for the comparison at \(p=2,\ q=1\).
That formula concerns positive \(L^1\) input and bounded positive competitors with determinant at least one.
It supplies no premise about common domains or attainment here.
I found no unresolved source dependency at the reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1202_v1.md#statement) | All of (1)–(5), including attainment, convergence, the uniform estimate and both graph interpretations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1202_v1.md#argument) | Whole proof, including (6), the approximating sequence, nonattainment example, amplification, derivative and graph limit. |
| [Finding](#finding) | [C1200](../../claims/Yin_C_A1200_v1.md#decision-reviewed-common-domains) | Extension face, uniqueness, normal vector test and countable cutoff for the example. |
| [Finding](#finding) | [C1201](../../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost) | Measured cost, largest normal part, domination on the extension and existence on the circle. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive logarithms, involution, sums, products and determinant multiplicativity counting the kernel. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Affiliated quadratic observation and summed trace normalization in (2). |
| [Finding](#finding) | [C1196](../../claims/Yin_C_A1196_v1.md#decision-reviewed-cofinality) | Finite graph equations and strong convergence with weights \(s^{-1},s\), without a spectral gap. |
