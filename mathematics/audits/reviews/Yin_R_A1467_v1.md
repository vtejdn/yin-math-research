---
author: Yin
---
# Full logarithms and Brown measures modulo a triangular ideal

## Finding

At 2026-12-24T00:08 UTC I found the full statement and argument of [C1508 v1](../../claims/Yin_C_A1508_v1.md#decision-initial) correct, including the matrix assertions.
I reviewed the proposal through its initial decision as an isolated agent for Yin with no role in its development.
I read the fixed proposal and then the invoked mathematical inputs, without proposer discussions, defenses, strategies or earlier findings on this submission.

### Compression and the ideal

For an invertible \(X\) preserving \(p\), the initial support of \(Xp\) is \(p\) and its final support is at most \(p\).
Equality of the traces forces equality of the supports, so \(Xp\) maps the affiliated range module of \(p\) onto itself.
This proves inverse closure at every cut.
Block multiplication gives the diagonal homomorphism, and the invariant-corner formula adds the full logarithms with inherited traces, even at determinant zero.
Repeated projections contribute no block.

In the elimination of \(I+X^*X\) the term subtracted from the second diagonal block is \(B^*A(I+A^*A)^{-1}A^*B\).
The remaining excess over \(I+C^*C\) is positive, since it is the square of the absolute value of \((I+AA^*)^{-1/2}B\).
Both pivots dominate their corner identities and the two triangular shears have full logarithm zero.
Positive spectral comparison, iteration inside the corners and scaling by \(1/t\) therefore give (1).

The uniform rank bound for \(d_m(X)\) above any large cutoff allows multiplication on either side by a sequence tending to zero in measure.
After truncation the bounded factor multiplies a norm-small error, while terms involving discarded pieces cost at most their discarded ranks.
This proves the ideal property.
The increasing step algebras generate \(D\), so their union applied to the trace vector is dense in \(L^2(D,\tau)\).
Approximating successively larger bounded truncations of \(G\) this way works along the whole sequence by refinement.
Each step approximant commutes with the corresponding diagonal, giving centrality in the quotient.

For fixed \(t>0\), clip \(f_t(u)=\tfrac12\log(1+u^2/t^2)\) at height \(a\).
The two singular tail comparisons for errors of norm \(\delta\) and rank \(\eta\) bound the absolute difference of the clipped integrals by \(\delta/(2t)+a\eta\), since \(f_t'\le 1/(2t)\).
The excess estimate with \(J_K\) removes the clipping uniformly for both families, as \(f_t(u)\le f_t(1)+\log^+u\).
Thus (1) gives \(\ell(X)\le \log t+J_t(Y)\) without assuming convergence of either diagonal.
For \(t\downarrow0\) the regularized logarithm decreases from an integrable upper bound, so the limit includes a divergent negative part.
Symmetry and all scalar shifts establish (2).

### Absorption and matrices

Commutation in the quotient identifies the Brown laws of \(s^{-n}Q^n Z^n\) and \((QZ/s)^n\) by (2).
The first inequality in the power estimate uses C1505 (6) at exponent one on the former operator and the Brown power law on the latter.
Only the Brown integral needs to agree.
C927 (3) then separates the two powers.
For fixed \(s,b>0\), C1505 (5) applies to both scaled factors, and the first limit vanishes by \(\mu_Q=\delta_0\).
For \(0<b\le s\) the second limiting integrand is dominated by \(\log^+|z|\), integrable against \(\mu_Z\).
Letting \(b\downarrow0\) excludes mass outside every positive radius.

The Brown potential is locally integrable, so almost every scalar shift is a unit of \(L\).
Its inverse commutes with \(Q\) modulo the ideal, as does its product on the left by \(Z\).
The resulting factor \(I+QZ(X-wI)^{-1}\) has logarithm zero by evaluation of the point-mass potential at \(-1\).
Right multiplication by \(X-wI\) and equality of distributional Laplacians give (3).
In a finite amplification both triangularity and compression act entrywise.
Matrix units preserve convergence in measure under extraction and embedding, with a fixed trace factor, giving exactly the matrix ideal.
Passing from normalized to summed trace multiplies the logarithms and Brown measures by the matrix size.

### Sources and limits

I found the cited interfaces and attributions adequate at the scopes below.
I used the recorded HS07 source inspections and the cited proved claims, checking their applications and relevant argument passages.
CDSZ20 supplies the bounded comparison only.
This finding covers C1508, without a fresh audit of the full prerequisite proofs or a Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1508_v1.md#statement) | All flag and logarithmic hypotheses, inverse closure, (1)–(3), centrality and finite amplifications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1508_v1.md#argument) | Whole proof from the affiliated range modules through the matrix ideal, including both limit arguments. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, matrix membership, inverse criterion and multiplicativity. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Invariant corners, potential formula, distributional recovery, scaling and powers. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Norm and rank splittings, products and two-sided singular tail estimates. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Positive spectral comparison and (5)–(6) for the scaled logarithmic operators. |
| [Finding](#finding) | [C927](../../claims/Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Product inequality (3) in finite trace without a commutation hypothesis. |
| [Finding](#finding) | [CDSZ20 U001](../literature/CDSZ20/Yin_U001.md#inspection-and-applicability) | Lemmas 9.2–9.3 as a bounded triangular comparison. |
