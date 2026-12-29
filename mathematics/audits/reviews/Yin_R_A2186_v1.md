---
author: Yin
---

# Independent review of the sharp logarithmic test in rational directions

## Finding

At 2026-12-29T01:54 UTC I found the full statement of [C2221 v1](../../claims/Yin_C_A2221_v1.md#decision-initial) proved by its proposed argument.
I reviewed it for Yin as an isolated agent with no role in developing the proof.
I read the fixed proposal and the two cited comparison statements without prior findings, development discussion or author defenses.
The equivalence concerns the guarantee for **every** admissible probability, allowing its own constant \(D\).

### From the slope cover to logarithmic integrability

On a continued fraction cylinder the child length fractions are bounded by \(2/k^2\), and the denominator ratio is at most \(k+1\).
Thus the square root moment iterates to at most \(C_0^{2N}\), so choosing \(2\epsilon\log C_0<1/16\) makes the loss from the upper cutoff exponentially small.
The lower bound \(q_N\ge 2^{\lfloor N/2\rfloor}\) controls both the denominators and the overhang at the ends of \(J\).
The stopped tail uses its parent's denominator even when it contains children of arbitrarily large denominator.
For \(s\ge16\) its fraction is between \(8/s\) and \(32/s\), and for \(s<16\) it takes the whole parent.
Consequently the squared costs per unit initial length sum to at most
\[
 C N^{-8}\sum_{s=1}^N (s+1)^8/s^2=O(N^{-1}).
\]
Disjoint interiors allow at most two intervals per endpoint, giving even \(O(e^{T/4})\) intervals by counting reduced fractions.

The inverse slope map has Lipschitz constant \(1/w\).
This controls both the discarded set by the first marginal and the length on which the projected derivative is at most \(q_I|I|\).
In (1) the direction has \(R=q_I\), so the density factor divided by \(Dq_I\) is at most \(e^{-\eta T}+1/h(\eta T)\).
The count in (6) makes the translation error at most a constant times \(D e^{-5T/12}\).
The remaining squared costs divided by \(w\) give (7) since \(|J|\le 2w|I_0|\).

For an irreducible factor of positive \(Y\)-degree other than \(Y\), separability and the coefficient cuts allow simple nonzero roots to continue throughout each interval.
The reflected root has modulus \(1/|\beta|\), so separation in the square-free product gives the stated radial separation using the two power bounds on \(|\beta|\).
For the rational derivatives, irreducibility ensures a nonzero resultant whenever the numerator does not vanish identically on the curve.
The product formulas then bound each nonzero factor from below because all other factors have power upper bounds.
This justifies finite cuts for slope orientation and monotonicity of the absolute second derivative in both coordinates.
A piece with \(|f'|\ge1\) has finitely many turns by the generic fiber count.
On the truncated image \(f^{-1}\) is 1-Lipschitz, and points outside that image but within the tube cost only the endpoint neighborhoods under the second marginal.

Choosing \(M\alpha<1/(2l)\) with strict slack handles the leading coefficient and excludes off-circle roots for large \(t\).
Decreasing \(\alpha\) further as in the proof leaves the sum of the exponentially small errors in (7) exponentially small even over \(O_P(1+\alpha t)\) curvature ranges.
The main terms sum using the bounded total input length.
Distinct frequencies exclude irrational affine slopes, and a fixed rational slope or a one-variable factor costs only an exponentially small marginal bound.
Factoring with multiplicity loses at most a fixed rescaling of \(t\) for large \(t\).
Monotonicity of \(h\) allows a common smaller \(c\) in (3) and gives the dyadic integral test after the substitution \(u=ct\).
No regularity of \(h\) beyond the stated assumptions is needed.

### The divergent case

Solving \(P(X,Y)=0\) in (4) gives \(Y=(2-X)/(2X-1)\) of modulus one on the circle, and differentiation gives the stated \(f'\) and strictly positive \(f''\) on \(I'\).
The exclusion in (8) costs at most \(C\epsilon_0 T_j^{-1}\sum_{q\le e^{T_j}}q^{-1}\), uniformly in \(j\).
Each level has a density by the independent shift, and the Haar remainder gives equivalence.
Level \(j\) contributes at least \(w_j(T_j-\log 6)\) to the negative logarithmic integral, and the sum diverges by the one-index shift in (2).

For \(q>0\) the large shifts have uniformly bounded wrapped density.
Outside the critical slope range the derivative lower bound cancels the number of turns, and for \(q=0\) integer multiplication preserves the first marginal bound.
In the critical range the lifts \(k\ge1\) cost \(O(q^{-1/2}\sum_{k\le Cq}k^{-1/2})=O(1)\).
For small shifts with \(s>4qd_j\), every contributing nearest lift has shifted argument between \(s/2\) and \(s\).
By (9) its weight is at most \(B=Cq^{3/2}\sqrt{s}/h(\log(4q))\).
All such weights together are at most \(2B\) by geometric decrease, which cancels the singular factor up to \(Cq/h(\log(4q))\).
When \(s<qd_j\) the shifted argument wraps to near \(2\pi\).
Only one small-shift level can have \(qd_j\le s\le4qd_j\), where (8) bounds the weighted inverse derivative directly.
Since \(q\le R\le3q\), the estimate holds even at jumps of \(h\).

Integrating the unshifted square-root singularity gives the uniform set estimate, preserved by shifts and mixtures.
Distinct primitive lines give pairwise product Haar images even for determinant of modulus greater than one, by surjectivity.
Thus each listed conditional expectation of the corrected density is one, also settling all multiples.
Its bounded correction to \(\epsilon_1F_0\) preserves the two upper bounds, and the stated positive lower bound preserves equivalence and divergence.

### Higher dimensions and matrices

After normalization the angular derivative loses a term, and its induction exponent is multiplied by \(b/8>0\).
Since \(\rho=o(\theta)\), the derivative threshold persists throughout each relevant cube.
Integrating on monotone pieces gives the claimed cube count, including lines with identically zero derivative.
The Taylor remainder and the sublevel threshold are both \(O_P(\rho^2)\).
The scalar-product pigeonhole argument permits ties and passage to a primitive vector.
Dividing the projected plate and thickening volumes by \((2\pi)^{d-1}/|n|\) gives the two terms in the quotient estimate, including a plate projecting to lower dimension.
The total cost on the region of large derivative is bounded by
\[
 C_P D\theta^{-1} Q^a(Q^{1-d}+Q\rho/\theta)
 \ll_P D\delta^{b(3-b)/8},
\]
which closes the induction for \(0<b<1\) with the constant-modulus base case.

Exponentials of indicators recover the quotient density comparison exactly.
A nonzero maximal minor gives almost sure generic rank.
Its modulus is bounded above by the product of the positive singular values there, by the exterior power norm.
Thus the sum of their negative logarithms is bounded by the negative logarithm of the minor's modulus plus the bounded sum of positive logarithms.
Rank zero contributes nothing.

### Inputs and limits

The cited Fourier criterion and changed traces match the comparisons in the proposal.
Neither supplies a premise of the proof.
I found no missing substantive source input beyond standard background in calculus, polynomial algebra, measure theory and linear algebra.
I did not audit external sources, the proofs of the comparison results or any Task completion.
The counterexamples concern changed traces on commuting labels.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2221_v1.md#statement) | All quantifiers, both sides of the series criterion, the sublevel bounds, optional simultaneous restrictions and matrix conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2221_v1.md#argument) | Whole proof from the stopping cover through the construction, projection estimates and operator comparison. |
| [Finding](#finding) | [C1951](../../claims/Yin_C_A1951_v1.md#statement) | Scope of the Fourier sufficient condition used for comparison. |
| [Finding](#finding) | [C1952](../../claims/Yin_C_A1952_v1.md#statement) | Scope of the changed traces, prescribed restrictions and lower-rank power estimates used for comparison. |
