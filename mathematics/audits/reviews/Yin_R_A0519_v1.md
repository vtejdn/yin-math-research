---
author: Yin
---

# Independent review of the recovery of positive singular values by Fourier tests

## Finding

At 2026-12-14T07:36 UTC I independently reviewed for Yin the entire [C574 v1 candidate](../../claims/Yin_C_A0574_v1.md#decision-initial) dated 2026-12-14T07:32 UTC.
Its unfiltered Git blob hash was `84a70ada40d2f9c304322a50f0649c579fd23089`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the cited height definition before consulting the supporting reviews and a format example.

The proof establishes (1)–(19) and the stated determinant consequences.
For a given positive Gram matrix the trace test can attain equality over the original group.
In the prescribed cyclic extension a single solution works at every threshold and for all four tests, with the radii fixed before constructing the solution.
The result leaves open whether an integral matrix admits a divergent family and does not settle A0006.

### The restriction and the variational bounds

Compression to the subgroup preserves the trace and keeps precisely the coefficients on \(G\).
Orthogonality in \(L^2\) therefore gives the same pairing against every contraction supported there, including infinite supports.
The polar part of \(E_G B\) realizes its trace norm in this pairing.
For a singleton \(g\) use the ordinary matrix polar part times \(g\), giving the trace norm of that coefficient.

The affiliated image of \(D_z\) is the module of \(I-E\) by the inverse on its supports.
Thus the outputs at zero input form \(\ker E D_y\), and minimality gives \(s(A_0)Y=Y\).
This also gives the support condition of (6) and its formulation through the affiliated image of \(T^*\) when there are no auxiliary columns.
On the range of \(E\) the norm of \(T^*\xi\) equals that of \(D_y^*\xi\).
The projection onto the full singular subspace through \(t\) is injective on the corresponding restricted subspace, since every nonzero vector supported strictly above \(t\) has norm ratio strictly larger than \(t\).
The full kernel lies in the restriction, so the two zero masses cancel before extension by zero.
Polar decomposition identifies the restricted positive count with \(b_{A_0}(t)\) and the full count with \(b_T(t)\).
Only the restriction of \([D_y\ D_z]^*\) is needed here, so the extra summand \(D_z\) in the approximation criterion of C570 v2 contributes no term.
This proves (10) even at a threshold atom.

Multiplying by \(U^*E\) removes the affiliated block and gives \(A_0Y=WP\).
Left multiplication by matrices over \(G\) preserves the union of right cosets containing the input labels.
Since \(Pp=p\), cyclicity gives \(\operatorname{tr}((Yp)^*W)=\operatorname{tr}(A_0Q_p)\).
The projection \(Q_p\) has trace \(\operatorname{tr}p\) and lies in \(s(A_0)\), so faithfulness gives strict positivity for \(p\ne0\).
The partial isometry carries orthogonal input projections to orthogonal \(Q_p\)'s.
Their sum over just the positive terms of (12) is bounded by \(s(A_0)\), so the trace of the positive part of \(tI-A_0\) on this support bounds the sum.
Integrating the count comparison in (10) gives the bound \(I_T(t)\).
At \(0<s<1\) the integral in (13) equals \(-\log s-1+s\), and both terms vanish for \(s\ge1\).
Nonnegative integration gives the logarithmic bound with no integrability assumption, and finite partial sums exhaust each countable family.

### Attainment and the single cyclic factor

Under (14) the projection for \((0,t)\) attains the upper bound since the atom at \(t\) has weight zero.
On each positive part of the logarithmic partition the mean lies between the same endpoints as its spectral values.
Thus the total error is bounded by \(\eta\operatorname{tr}s(|T|)\), and a single partition already gives an infinite sum in the divergent case.
This argument includes \(t=0\) and the empty family when the positive spectrum is empty.

In (15) the two contributions to \(V^*V\) sum to \(F\), and the last rows of \(VV^*\) are \(TV^*/\kappa\).
Conjugation by \(V\) preserves trace and orthogonality on \(F\).
Only the last block of \(F'V^*\) remains over \(G\), and the positive square root of \(F'T^*TF'\) is \(|T|F'\).
This proves (14) for the rectangular matrix with the unnormalized trace.
For \(A=T^*T\), taking adjoints of the equation gives the last columns of \(P\) as \(Y^*A/\kappa\).
Consequently the last columns of \(Yp\) are \(Q_pA/\kappa\), whose trace gives \(m_{\rm tr}(p)/\kappa\) even if \(Q_p\) and \(A\) do not commute.
Testing the identity coefficient against the last column selector gives \(m_{\rm tr}\le m_e\), and both \(m_h\) and \(m_G\) dominate \(m_e\).
For \(YY^*=s(A)\), taking \(p=Y^*F'Y\) gives \(Q_p=F'\), as needed for equality in the trace test over \(G\).

The function \(u(z)=(I-2z)(2I-z)^{-1}\) from C570 v2 is unitary since its numerator and denominator have squared modulus \(5-2(z+z^*)\ge1\).
Its geometric expansion has largest coefficient modulus \(3/4\).
For fixed \(n\), uniqueness of the \(n\) base-\(d\) digits bounds the truncated product coefficients by \((3/4)^n\).
Telescoping gives the stated norm error tending to zero with \(d\), hence a uniform error bound on every coefficient.
Shifting this unitary past the prescribed radius preserves the bound.

In (16) the upper summands and their adjoints preserve the mutually orthogonal dyadic spaces because the cyclic operators commute with \(A\).
Both series converge strongly by the sum of squared norms on these spaces, so coefficient extraction passes to the limit.
Each coefficient of the first block has trace norm at most
\[
 \kappa^{-1}\sum_j\lambda_j\operatorname{tr}(F'F_j)
 \le \kappa^{-1}\operatorname{tr}(F'A)
\]
by the product trace and \(0\le B_0\le I\).
The second block lies at cyclic exponent zero and the first has strictly negative exponents.
Positivity of \(F'A\) gives equality at the identity, establishing (17) and simultaneous attainment.
Squaring the singular values doubles the negative logarithm on the positive spectrum.

For (9) either test includes the identity coefficient, so each allowed term is bounded by the corresponding term for \(m_e\).
After refinement at dyadic endpoints the mean \(\epsilon\) of each part below or at one satisfies \(\lambda_j<\epsilon\le1\).
The first block misses the ball since each word length dominates the absolute cyclic exponent and \(R(\lambda_j)\ge R(\epsilon)\).
The trace norm of the last block gives the required allowance, and the same logarithmic error estimate proves equality including divergence.
Continuity of \(R\) and generation of \(G\) by the chosen letters are unnecessary.

### Consequences and sources

Right differentiation of (1) counts the atom at the threshold and omits the kernel.
The change of threshold \(u\mapsto u^2\) recovers \(b_T\) from \(b_A\), and integration of \(\log(M_1/s)\) over positive values gives the asserted logarithm, including zero for the zero matrix.
The trace norm of each coefficient is at most \(\sqrt{\min(a,b)}\) times its Hilbert–Schmidt norm, which gives the cost \(a\log C_{a,b}\) after summing the traces.

When (18) fails, \(g_iK\) misses every \(Gf\), so the target pairs to zero throughout the test.
This contradicts (11) for an exact label on a nonzero projection.
For an approximate label the error has right support under \(p_i\), giving trace norm at most \(\sqrt{\theta_i}\) times its \(L^2\) norm.
Thus \(m(p_i)\le\kappa\epsilon_i\theta_i\), yielding (19) by monotonicity of \(\log^-\).

Right cosets preserve the matrix law in overgroups and zero padding leaves positive counts unchanged.
Thus the divergent countable witness for \(T^*T\) and the upper bounds give both fixed-group implications.
For a fixed template the coefficient sum permits one integer scale and bounds the positive logarithm uniformly.
In C448 (7) the weights sum to \(1/2\), so the discarded scale costs at most \((N/2)\log c\) for padded size \(N\).
Choosing evaluations \(T_j\) with \(L(T_j)\ge4^j\) makes \(\sum_j 2^{-j-2}L(T_j)\) infinite.
The interval argument uses the order-two projection when torsion is allowed and the stated failure of complex strong Atiyah in the torsion-free case.
Once an individual divergent matrix is available, the exact-nullity supplement in C461 permits an injective integral Gram matrix, possibly over a further group in the same class.

I checked the cited project interfaces and found no unresolved source issue.
In [Ioana, Popa and Vaes, p. 240, (3.1)](../../literature/pdf/IPV13.pdf#page=10) the scalar maximum agrees with the supremum by square summability, and traciality gives the same coefficient convention.
I used the recorded source inspections below for affiliated operations and determinant conventions without auditing their original proofs.
The argument makes no assertion that the constructed partial isometries have finite Fourier support or belong to a regular closure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0574_v1.md#decision-initial) | The open decision of 2026-12-14T07:32 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0574_v1.md#statement) | All four tests, rectangular systems, exact realizations, prescribed radii and determinant-class criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0574_v1.md#argument) | Whole proof of (1)–(17), including positive thresholds, logarithmic partitions, the cyclic construction and simultaneous equality. |
| [Finding](#finding) | [Applications and scope](../../claims/Yin_C_A0574_v1.md#applications-and-scope) | Omitted-zero recovery, height conversion, (18)–(19) and both group regimes. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated support inverses and restriction retaining the kernel as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The integrated interval bound (7) and its fixed scale as in [R390](Yin_R_A0390_v1.md#injective-determinants). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The order-two construction and the exact-nullity supplement as in [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [C570 v2](../../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels) | Minimal output, the scalar cyclic unitary and entrywise height as in [R515 v2](Yin_R_A0515_v2.md#finding) and its [unchanged inputs](Yin_R_A0515_v1.md#the-equivalence-and-determinant-consequences). |
| [Finding](#finding) | [C573](../../claims/Yin_C_A0573_v1.md#distances-and-logarithmic-losses) | The distance test in [R518](Yin_R_A0518_v1.md#finding) motivates the question only. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support inverses in matrix rings over the affiliated algebra. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 on affiliated sums and products in a finite tracial algebra. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 with the corrected singular distribution and the zero mass excluded. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, group classes, uniformity and scope of the implications. |
