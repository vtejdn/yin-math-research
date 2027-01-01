---
author: Yin
---

# Independent review of the two Brown radius tests in C2922

## Finding

On 2027-01-01T14:40 UTC an isolated agent for Yin reviewed the complete statement and argument of C2922 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the specified mathematical inputs without previous project verdicts or development discussions.
Both tests, the assertion about the scalar and the transfer of bounds hold as stated.
The review found no gap in the new argument or in the applicability of the cited inputs.

### The shift and the logarithmic potential

At distinct sites the algebras commute with each other and the trace factors, first on group elements and then by normality.
After removing the left unitary \(u^n\), the modulus of \((ua)^n\) is therefore a product of independent copies of \(|a|\), even for nonnormal \(a\).
For \(a\ne0\) the extended logarithm is bounded above.
For each fixed truncation below at \(-N\), the variance of the sample mean tends to zero as the sample size grows.
With finite mean the expected truncation error goes to zero uniformly in the sample size.
With mean \(-\infty\) the truncated expectations tend to \(-\infty\) and each truncated sample mean bounds the original one from above, also when the law charges zero before taking logarithms.
Thus the root law converges to the point mass at \(\exp\ell_G(a)\).
The [singular law assertion of C1505](../../claims/Yin_C_A1505_v1.md#statement) applies to \(ua\) in the finite algebra with probability trace because it is bounded.
It identifies the radial law, while the shift characters give rotation invariance.
For positive radius, scaling the [circle integral in C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) gives (6) even at equality by integrability of the angular logarithmic singularity.
Radius zero gives (6) directly.
The [lamp](../../claims/Yin_C_A1220_v1.md#a-single-lamp) and [stationary](../../claims/Yin_C_A1789_v1.md#statement) examples serve as comparisons only.
Their integrability assumptions are unnecessary here.

I used the 50-page author edition of HS07 through the recorded checks of [multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms), [triangular formula](../literature/HS07/Yin_U001.md#block-trace-weights) and [potential theorem](../literature/HS07/Yin_U002.md#hs07-u002), Propositions 2.5–2.6 and 2.24 and Theorem 2.7.
All operators in the determinant factorizations are bounded and multiplying by matrix size converts normalized corner weights to sums.
The radial limit also confines the Brown law of a bounded matrix to its norm disk.
Consequently off the support the potential is smooth, so a genuine corner on a real line forces support there.
Harmonicity in a neighborhood excludes support by the Laplacian formula.

### The two products and the kernel

The coefficient bound gives \(\|B\|\le b\), hence \(C_i\le H^2+H\le K I\).
The two pivots in (7) are invertible off the segment and the scalar complement has the plus sign from the row \(-b_i^*\).
The logarithms telescope to the difference for \(H^2+H\) and \(H^2\).
In (9) the nonzero Gram laws coincide by polar decomposition, with exactly \(i\) extra units of mass at zero for \(A_i\).
The last inverse corner is the inverse Schur complement, so \(k\log|w|\) cancels the extra zero mass in the product and leaves \(-\Phi(w)\).
At positive \(w\downarrow0\) the ratio integrand increases to \(\log(1+1/x)\) on \(x>0\) and vanishes on the kernel.
This gives (1) with the factor two from squaring singular values, even for infinite loss.

The [JZ19 journal edition, Sections 3–4, pp. 476–481](../literature/JZ19/Yin_U001.md#regular-closure-definitions) supplies matrix regularity in the actual closure over \(\mathbb QJ\).
The [rectangular embedding in C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) applies to \(D_i\), giving the projection \(P_i=I-D_i^\dagger D_i\) there.
It remains at site zero by spectral calculus.
Since \(BB^\dagger\) projects onto the closure of the range of \(B\), the proposed affiliated column \(h_i\) satisfies \(D_i h_i=0\) and \(v_i^*P_i h_i=1\).
Thus the row \(v_i^*P_i\) has full left support and its product with its adjoint is injective.
For \(w\chi_i(w)\downarrow p_i\) strongly, spectral dimension comparison orders the traces of the truncated logarithms, and bounded continuous functional calculus gives their limits at each truncation.
The infima over \(w>0\) and the truncation level commute.
Multiplicativity then gives the full logarithm \(-\log E(B)\) for the product of the injective contractions, including \(-\infty\).
The shift calculation proves the scalar assertion without requiring determinant class for any affiliated inverse.

### The thresholds

The triangular solves act by left multiplication, giving \(u g_k\cdots g_1\) in (8) and \(s u w^k\chi_k\cdots\chi_1\) in (10), with the shift outside each ordered product.
All pivots have bounded inverses on the indicated domains.
Both potentials are finite there, including on the equality sets, which excludes a kernel by faithfulness.
Positive shift degree kills every term containing \(u\) in the traces of positive powers of either matrix.
The remaining triangular diagonal for \(T_m\) lies between zero and \(mI\).
For \(r=|z|>m\), \(m-x^2\ge0\) gives the real majorant \(\Phi(r-m)\).
The difference \(\log r-\Phi(r-m)\) has positive derivative, tends to \(+\infty\) at infinity and starts at \(\log m-\log E(B)\).
This gives either exterior harmonicity, including \(m=E(B)\), or a transverse crossing at the stated outermost point.

For the second pencil, \(R^{-1}L^{-1}v_0=e_1\) and \(v_k^*R=e_1^*\), giving exactly one moving coefficient.
The coefficient one on the omitted basis vector makes \(R\) unimodular, and \(L\) is unit triangular, so the factorization \(wI+X_s=R^{-1}L^{-1}(J_s+wL)R\) preserves the full logarithm.
At \(w=1\), put \(q=(1+K)^k\).
The inverse norm of \(u\chi_k(1)\cdots\chi_1(1)\) is at most \(q\), so \((M+1)q/s\le1/2\) gives the scalar inverse bound \(2q/s\).
The remaining pivot inverse is a sum of \(k\) contractions by the subdiagonal expansion.
The resulting bound for the full inverse is at most
\[
 \|R^{-1}\|\,\|LR\|\bigl(k+2q(1+k)(k+1/s)\bigr),
\]
uniform for \(s\ge S_0\).

Nonzero integrality gives \(\mathrm tH\ge1\), hence \(-\Phi'(x)\ge c=(2+K)^{-2}\) for \(0<x\le2\).
Thus \(\log(M+x)+\Phi(x)\) decreases strictly from \(\log M+\log E(B)\) to a value below \(\log S_0\) at one.
This proves the unique real crossing in the asserted range.
In \(|1-w|<1\), with \(x=\operatorname{Re}w\), the bounds \(|w|^2<2x\) and \(\Phi(w)\le\Phi(x)\) give
\[
 \log|M+w|+\Phi(w)\le\log M+\Phi(0+)-(c-M^{-1}-M^{-2})x
\]
when \(E(B)\) is finite.
The coefficient of \(x\) in parentheses is positive, so the open disk is excluded even at \(s=ME(B)\).
The potential in (10) tests the point \(-w\) for \(X_s\).
Bounded invertibility at \(w=1\) permits the [HS07 translation and inverse laws, Propositions 2.14–2.16](../literature/HS07/Yin_U002.md#powers-and-reciprocals).
The translated support stays away from zero since its reciprocal law has bounded support and there is no atom at zero.
Reciprocation therefore carries the support itself to the inverse support, proving (5).

### Scope

The bound \(0\le\mathrm t\log(I+H)\le k\log(1+b^2)\) gives both stated forward thresholds and the reverse bounds \(-\tfrac12\log m\) and \(-\tfrac12\log(s/M)\).
All fixed coefficients and word lengths in the support labels are bounded by expanding the finite constructions, with the original words substituted for a fixed template.
Zero inputs have zero omitted logarithm.
A torsion element of \(J\) projects trivially to \(\mathbb Z\), and then all its site coordinates are trivial whenever \(G\) is torsion-free.
Uniformity ranges over the original inputs and uses a single wreath product for each fixed group.
This proves the reductions without deciding eventual containment in the [full contract](../../tasks/Yin_T_A0006_v2.md#contract).
The source records cover the stated uses.
This review checked applicability of the upstream results and did not independently audit their entire proofs or the original publications.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2922 v1 statement](../../claims/Yin_C_A2922_v1.md#statement) | All hypotheses, both tests, inverse bound, scalar law and quantifiers. |
| [Finding](#finding) | [C2922 v1 argument](../../claims/Yin_C_A2922_v1.md#argument) | Whole proof, including both ordered eliminations, endpoints and source interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and scope of the individual and uniform reductions only. |
