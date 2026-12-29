---
author: Yin
---

# Entropy of norm loss, successive kernel coordinates and stopped shifts

## Finding

At 2026-12-29T00:32 UTC an isolated agent for Yin independently checked the full statement and argument of [C2212 v1, initial decision](../../claims/Yin_C_A2212_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its input locators without prior findings or author discussion.
The review used the cited mathematical passages and the relevant Task contracts.
The proof passes at its stated scope.

### Loss and return

The two positive factors in the trace for \(p_n-p_{n+1}\) give a nonnegative trace even without commutation.
For \(b_\infty=0\), telescoping and monotonicity therefore give \(np_n\le1\).
Summing tails gives the harmonic moment, so \(\sum p_n\log n\le\Phi\le1+\sum p_n\log n\).
Since \(-\log p_n\ge\log n\) on the support, the lower estimate holds even at infinity.
For finite \(\Phi\) the comparison distribution has finite cross entropy, since \(s\Phi\le1\) and \(Z\le2+\Phi\).
The error \(\sum_{n\le m}(q_n-p_n)\) tends to zero, so the upper estimate assumes no entropy integrability.
C2210 (6) with the full projection controls every power, and injectivity removes the atom at one from the law of \(T^*T\).
Normality gives equality termwise.
The two block identities for a unitary give exactly the squared norm of the return coefficient in L175 by rectangular cyclicity.
Summing the nonnegative second differences twice leaves \(b_m-b_\infty\), also for a surviving unitary summand.

### The singular case in (3)

The discarded \((1-Q)\) summand in the middle variable of \(\ker V_i\) is orthogonal to \(\ker L_i\) and invisible to the final compression.
The block row has dense range both before and after adding the last column because \(F\) is injective.
The kernel dimension thus increases by one, exactly the dimension of the closure of the final coordinate image.
Faithfulness gives full support for the compression \(d_i\), without assuming closed range.

At positive \(\epsilon\) the resolvent calculation of C1681 applies with common lower bound \(\epsilon I\) along the whole segment.
Integrating \(\tau(g(1+s g)^{-1})\) gives the sign in \(-\tau\log d_i(\epsilon)\).
The argument uses the one-column calculation of C1697 only at positive regularization.
For ordered positive contractions the derivative of the trace of a power along their increasing segment is nonnegative by cyclicity.
Thus strong convergence of the compressed resolvents gives increasing traces of the powers used in the logarithm series.
After summation over \(i\) the upper endpoint stays finite and the lower endpoint tends to \(2\mathcal P(A)\).
On \(Q\) the endpoints have limiting eigenvalues two and one respectively, giving exactly \(\nu\log2\).
For \(A=0\) each \(d_i=1/2\), consistent with this term.
The identity \(1-T_i^2=d_i(1+T_i)\) has a bounded logarithmic correction, including when the other term diverges.

### Bounds and group scopes

C1093 (1) controls the punctured negative logarithm of the defect, which here has zero nullity.
Zero padding preserves positive singular values.
The positive part bound and the finite integral graph give effective bounds for each fixed expression.
Conversely the blocks \(A^*,A\), the identity and the coordinate columns cost exactly \(2\|A\|_{\ell^1}+k+i\).
Finitely many signed templates suffice at bounded cost and fixed size, and (1) and (3) bound \(-2\mathcal P(A)\) by the stated entropy sum plus \(k(1+\log2)\).
C1396 with trivial finite subgroup supplies the additional rank implication separately for the two full torsion-free classes.
The nullity difference in C1093 forces a nonzero scalar defect to have full rank under integrality, and a zero defect would keep \(b_n=1\).

C2090 supplies the universal deletion equivalence.
In the amenable row the division ring in C2189 gives integer ranks by elimination under the domain assumption, while the integral estimate of C2197 applies independently of it.
Under integer ranks the only projection in (4) compatible with decay is \(p=1\).
Under failure, a graph of the prescribed type selects one period on each \(F_l\) by C2196 and C2201 or C2202 (5).
Computability in the first row suffices for enumerable complement and the embedding into \(U\).
The translates partition \(F_l C\) of trace \(c\,2^{-l-2}\), including the factor \(1/4\) from C2202 (3).
The remaining summand is killed at the first step, so (5) starts at \(n=1\).
On each tower the initial sites avoiding the killed transition for \(n\) steps number \((N_l-n)_+\), each of trace \(\omega_l/N_l\).
The power \(T^n\) carries them isometrically to disjoint sites and kills every other site.
The example's unitary block matrix is the product of \(\left(\begin{smallmatrix}1-p&p\\p&1-p\end{smallmatrix}\right)\), a self-adjoint involution, and \(\operatorname{diag}(t,1)\).
The summable masses give decay and each tower contributes \(\omega_l(h_{N_l}-1)\) to \(\Phi\).
For \(j_l=2^{l+1}\) these contributions stay bounded away from zero, whereas \(t^*pt\) has only the positive spectral value one.

### Sources and limits

The direct inputs listed in the initial decision cover the invoked results at these interfaces.
No missing direct source was identified.
The review takes the cited project results as inputs and does not re-audit their full proofs, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2212_v1.md#statement) | All entropy bounds, the matrix identity, individual and uniform equivalences, the three group scopes and the prescribed survival laws. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2212_v1.md#argument) | Whole proof, including the return identity, singular limits, effective transfers and all uses of the declared inputs at their cited interfaces. |
