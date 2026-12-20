---
author: Yin
---

# Scaling a semicircular perturbation between two projections

## Finding

At 2026-12-20T07:18 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [C891 v1](../../claims/Yin_C_A0891_v1.md#statement) as registered at 2026-12-20T07:15 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical dependencies, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion or prior verdict on this claim entered the review.
The earlier reviews cited below concern only the two supporting claims at the indicated uses.

The proof establishes attainment, the scaled singular law, both supports, the linear bound and (5) under the strict hypothesis (2).
No mathematical gap or unresolved source dependency was found.
This is a sufficient condition for the two corners, with no conclusion about necessity, the equality case of the dimension test or completion of the Task.

### The two conditional moments and their iteration

For each matrix entry, testing against the initial algebra determines its conditional expectation by faithfulness.
In the mixed pairing formula a pair separates all its interior letters from the suffix.
After evaluating the inner pairs, the intervening coefficients are traced in their original order.
A pair starting with \(D\) gives \(\tau(v_i b v_i^*)=\tau(b)\) for the corresponding intervening entry \(b\).
A pair starting with \(D^*\) leaves \(v_i^*\) and \(v_i\) around the scalar matrix of traces, so they cancel.
Only the same index can close a pair, and every pair in the alternating word has opposite parities.
This justifies both maps in (1) at every nesting depth, with no independence assumption on the initial unitaries.
Cyclicity gives the common summed trace \(\sum_i\operatorname{Tr}(\bar U A_i\bar V A_i^*)\).

For \(W=U^{1/2}DV^{1/2}\), the two second moments under (3) are \(Q\) and \(P\), respectively.
Pairing the first letter with letter \(2j+2\) in a word of length \(2k\) multiplies the interior and suffix Catalan factors of orders \(j\) and \(k-1-j\).
The resulting moments of \(W^*W\) in the state \(\mathrm t_P/a\) are the Catalan numbers, including the zeroth moment one.
Compact support determines the squared singular law and hence the singular law.

### The strict test and the logarithmic loss

Faithfulness gives \(P\le P_s\) and \(Q\le Q_s\) by testing against the respective scalar complements.
A nonzero \(q\le Q_s\) orthogonal to all \(Q_s A_i P_s\) ranges would violate (2) with \(p=P_s\), since the first meet already has trace \(a\).
The adjoint argument takes \(q=Q_s\).
Thus the finite matrix sums compressed to the scalar supports are strictly positive whenever their inputs are strictly positive on the opposite supports.
Compression again to \(P,Q\) preserves the corresponding lower bounds.

On a normalized minimizing sequence both eigenvalue sums are \(a\), so each side has at least one exponent zero, even if other exponents are infinite.
If the numerator \(m\) tends to zero, write \(L=-\log m\).
For \(x_i+y_j<1\), the nonnegative summands in \(m\) bound every corresponding squared matrix entry in the moving bases by \(m/(u_i v'_j)\to0\).
The limiting flags therefore give two nonzero projections satisfying the antecedent of (2) for every \(0<t<1\).

For (6), away from the finite exceptional thresholds, the excluded eigenvalues satisfy \(e^{Lt}v'_j\to0\).
For \(r_L=1_{(e^{-Lt},\infty)}(V)\) the error from replacing the moving projection by \(p_t\) in the trace pairing is at most \(a\|p_t^{(L)}-p_t\|\).
Choose a subsequence realizing the upper limit of \(\mathrm t(r_L)\) and a weak-star convergent subnet of it.
The limit \(h\) satisfies \(0\le h\le P\) and \(\mathrm t((I-p_t)h(I-p_t))=0\) by normality.
Faithfulness gives \(h\le P\wedge p_t\), proving the upper trace bound without assuming that \(h\) is a projection or the algebra is atomic.
The exact spectral integral is
\[
  \int_0^1(a-\mathrm t(r_L))\,dt
     =\mathrm t_P\!\left(\min\{1,(\log V)_-/L\}\right).
\]
Fatou's lemma and \(\mathrm t_P((\log V)_+)\le a\) give (6).
Applying the same argument to \(U\) at \(1-t\), the lower limit of the logarithm of the ratio in (4) divided by \(L\) is at least
\[
  \frac1a\int_0^1
    \bigl(a-\mathrm t(P\wedge p_t)-\mathrm t(Q\wedge q_t)\bigr)\,dt>0 .
\]
The term \(-1\) from \(\log m/L\) is included here.
Strictness follows from (2) on the finitely many flag pairs.
This contradicts boundedness above of the minimizing ratios, so \(m\) stays bounded below by a positive constant.

### Attainment and the two traces

Each normalized determinant is at most one by Jensen, and the bound on \(m\) and the upper bound on the ratio give a positive lower bound on each determinant.
A new scalar kernel projection \(p\le P_s\) of a subsequential limit of \(\bar V\) would give \(0\ne PpP\ge c e\) for some \(c>0\) and nonzero projection \(e\le P\).
Then \(c\,\mathrm t(eV)\le\mathrm t(pV)\to0\), by tracing the inequality against \(V\).
For each fixed \(\delta\in(0,1)\) the spectral trace below or at \(\delta\) is eventually at least \(\mathrm t(e)/2\).
Consequently \(\mathrm t_P\log V\le a+\mathrm t(e)\log(\delta)/2\) eventually, contradicting the lower bound as \(\delta\downarrow0\).
The same reasoning applies to \(\bar U\).

For fixed \(V\), Jensen and multiplicativity give
\(\mathrm t(U\eta(V))/a\ge\Delta_Q(U)\Delta_Q(\eta(V))\)
with equality precisely for scalar multiples of the inverse choice.
The corresponding inequality for fixed \(U\) uses the adjoint trace pairing.
Convergence of a subsequence of \(\bar V\) to a strictly positive matrix on \(P_s\) yields norm convergence of \(\eta(V)\) to an invertible element in \(Q\), hence of \(U'=\eta(V)^{-1}\).
Its limit has strictly positive trace matrix on \(Q_s\), giving the same conclusion for \(V'=\eta^*(U')^{-1}\) in \(P\).
No norm compactness of the original corner variables is needed.
The twice replaced ratios still converge to the infimum, and both logarithms are norm continuous at the invertible limits.
At the limit the second equation gives numerator \(\mathrm t_P(P)=a\).
Equality for fixed limiting \(V'\) therefore forces the scalar in the first equation to be one.

### Support, small singular values and determinant

The absolute semicircular density is \(\sqrt{4-s^2}/\pi\) on \([0,2]\), with no atom at zero.
Thus \(W\) has initial support \(P\), and its final support in \(Q\) has trace \(a\), hence equals \(Q\).
The bounded invertible multipliers preserve both full supports.
For \(K=\|U^{1/2}\|\|V^{1/2}\|\), truncating \(D\) at \(s\) gives \(W\) as a term of norm at most \(Ks\) plus an error of rank at most \(\mathrm t(1_{(s,\infty)}(|D|))\).
Subtracting the resulting upper tail inequality from \(a\) gives the claimed bound with \(C=2aK/\pi\), including atoms at the threshold.
This also gives integrability of the negative logarithm.

Write \(J\) for the polar isometry of \(D\).
Then \(|J^*W|=|W|\) and \(J^*W=(J^*U^{1/2}J)|D|V^{1/2}\) in the \(P\) corner.
Conjugation by \(J\) identifies the two normalized corner traces.
The identity coefficient in (5) of C874 v2 has determinant ratio one, hence the standard semicircular logarithmic integral is \(-1/2\).
Multiplicativity in the state \(\mathrm t_P/a\) now gives
\[
   -\tfrac12=\mathcal P(D)/a+
          \tfrac12\bigl(\log\Delta_Q(U)+\log\Delta_P(V)\bigr).
\]
At the minimizer the determinant product is \(1/\mathcal C\), giving (5) with the summed trace.
Both maps and the minimizing problem are independent of the choices of \(v_i\).

### Source coverage

I checked [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) for the tracial inclusion of the initial algebra in the free product and [NS06, (14.5)](../../literature/pdf/NS06.pdf#page=245) for the mixed moments with the initial algebra free from the standard semicircular family.
I accept these established inputs at statement and applicability depth.
The retained FK52 audit supplies the bounded product formula, including the positive sandwich limit in a finite tracial algebra, which applies even when \(|D|\) has no bounded inverse.
The [ordinary determinant convention](../literature/MS24/Yin_U001.md#determinant-convention) includes zeros.
No full original source proof was independently re-audited here.

I checked the identity specialization of [C874 v2](../../claims/Yin_C_A0874_v2.md#removing-the-regularization) with the trace derivative in [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) and the corresponding coverage of [R831](Yin_R_A0831_v1.md#finding).
Only the scalar logarithmic value is used from that tensor product calculation.
The rectangular comparison of C885 uses the [C875 rank split](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) as checked in [R842](Yin_R_A0842_v1.md#finding).
The same split applies here since the input and range traces of the error supports agree by polar decomposition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0891_v1.md#statement) | Both corners, all initial unitaries, the strict scalar projection test, scaling, singular law, tails, attainment and determinant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0891_v1.md#argument) | Whole proof including (6), both successive replacements and the return to the original operator. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 for expectation and trace testing. |
| [Finding](#finding) | [NS06 U004](../literature/NS06/Yin_U004.md#inspected-mathematical-input) | Mixed moments (14.5), equal indices and initial-algebra insertions. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Product formula for bounded operators under the normalized corner states. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Identity coefficient and the standard semicircular logarithmic integral. |
| [Finding](#finding) | [C885](../../claims/Yin_C_A0885_v1.md#consequences-for-matrices) | Rank comparison of tails for two multipliers between the full supports. |
