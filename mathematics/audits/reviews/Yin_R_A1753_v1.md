---
author: Yin
---

# Linear orbit counts and logarithmic moments below two

## Finding

At 2026-12-24T22:49 UTC I independently checked the full statement and argument of [C1791 v1 as submitted](../../claims/Yin_C_A1791_v1.md#decision-initial), including the sharpness example.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed proposal, access to the mathematical inputs used below, the review rules and neutral standards.
I saw no proposer discussion, defense or earlier review of this proposal.
I find the mathematics correct.

### Algebraic estimate

For an orbit with nonzero image in the localized module, clear a common denominator and choose a nonzero coordinate of one visit.
Its Laurent support is nonempty and lies in a fixed exponent interval.
The same coordinate at every other visit is a translate of that support, so the interval length bounds the difference of the visit times independently of the initial point.
In the kernel, the finite generation argument applies to the preimage in the free module and hence to its image.
An annihilating Laurent polynomial with nonzero extreme coefficients bounds both positive and negative iterates of each generator in a finite rational span.
Extending its coordinate maps to include the rational span of the lattice gives one denominator for every box, even when the action moves the lattice.

For integral endpoints, a nonzero minor of the first \(j\) iterates and its column replacements give the asserted \(O(R^m)\) integers after clearing a fixed denominator.
They give the same scalar identity at every conjugate of a chosen eigenvalue since the relation annihilates the cyclic vector.
The multiplication determinant gives \(Q_n\) up to sign, retaining multiplicities even if distinct conjugates have equal powers.
In any prime characteristic each root of the reduced nonzero \(p\) is algebraic over the prime field and cannot have \(n\)-th power equal to the indeterminate \(Y\).
Thus multiplication stays invertible over the rational function field, even when the degree drops or the characteristic divides \(n\).
This proves primitivity.
The product built from the minors is a rational scalar multiple of \(Q_n\), with a fixed common denominator for its coefficients since each involves only bounded powers of the original roots.
After clearing that denominator the scalar is a nonzero integer.
The circle formula therefore gives \(M(p)^n\le\|Q_n\|_{\ell^1}\ll R^{m\deg p}\), where the norm sums absolute coefficients.
The finite list of factors with \(M(p)>1\) gives uniform logarithmic separation bounds.

On the remaining cyclic spaces, in each residue class the last nonzero nilpotent layer gives a vector in a fixed rational lattice.
Its norm is bounded away from zero, so the displayed difference identity bounds the span of the visit times by \(O(R)\) unless the orbit in that class is constant.
Constant classes, the zero orbit and the rank zero box all satisfy the count of distinct points.

### Singular values and sharpness

I checked the invoked parts of the [C1790 submission](../../claims/Yin_C_A1790_v1.md#decision-initial) directly.
In (4) the choice of extreme frequency retains a derivative coefficient of modulus at least \(D/2\), and the \(O(D)\) monotone intervals cancel the derivative scale in the sublevel estimate.
This yields square integrability of the log modulus of each nonzero weight and excludes identically zero coordinate slices almost everywhere.
The one-variable root expansion, including its \(L^2\) radial limit for circle roots, bounds the nonconstant coefficients independently of the scalar factor.
Parseval in the sliced coordinate and integration in the others give the \(O(1/R)\) squared tail by a union over coordinates.
The same sum starting at frequency one bounds the centered norm uniformly.

In C1790 (7) complete finite cycles disappear after invariant projection, and a remainder of length \(r\) has norm at most \(\sqrt r\) on one character before division by \(n\).
Distinct orbits are orthogonal, so the count in each shell applies even if the lattice is not invariant.
For \(2^j\le n\) each shell costs \(O(n^{-1/2})\), and all higher shells together cost \(O(n^{-1/2})\).
The shell series converges in \(L^2\), and subtracting the ordinary mean before applying the centered averaging operator does not change the result.
Conditional Jensen and the Lipschitz bound for the maximum give the two sides of the determinant comparison using the invariant logarithm formula of C1789.

For \(s\ge2\) bounding both list lengths, division by \(sb\) puts both weights in the unit ball.
After an optional reversal the first has maximum coefficient modulus \(1/s\), so integrating (4) supplies the required positive exponential rate independently of the other weight.
The centered difference has variance at most \(Cn(1+\log n)^2\) for its sum of length \(n\).
C1789 (3) at \(\beta=1/2,\ a=2\) gives precisely \(t^{-2}(1+\log t)^4\), and the normalized threshold \(e^{-t}/s\) lies within its range.
This also excludes kernel mass by faithfulness of the trace.
One weight alone uses (4), constant weights have vanishing centered sums, and omission of zero covers the zero operator.
Translation and passage to the subgroup generated by the kernel and the shift power preserve the regular singular law.
Integrating at any \(q\) with \(p<q<2\) proves uniform integrability at \(p\).
For \(1-a+b=1-a(1-a^{-1}b)\), conjugation by \(a\) preserves the free abelian subgroup generated by \(a^{-1}b\) and \(z\).
C1206 (2)–(3) at \(M=1\) gives a positive limit for \(t^2\) times the singular tail, forcing divergence at order two.

### Sources and limits

The cited circle formula includes repeated roots and unit-circle zeros.
I checked the accepted stationary estimate and Heisenberg asymptotic at their invoked interfaces without reauditing the whole underlying proofs.
The submitted argument also proves the equality case \(M(p)=1\) of Kronecker's theorem locally.
The added attribution to Damianou covers this step.
I verified the matching statement in [P. A. Damianou, arXiv:1507.02419v1, Theorem 2, p. 3](https://arxiv.org/pdf/1507.02419#page=3) and the root-of-unity conclusion in the proof of Theorem 1 on pp. 1–2.
Equality forces monicity and all roots in the closed disk, and invertibility excludes zero.
This is a source credit only.
The local argument supplies the implication independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1791 statement](../../claims/Yin_C_A1791_v1.md#statement) | All quantifiers, uniformity for fixed lists, log determinant comparison, moments and sharpness. |
| [Finding](#finding) | [C1791 argument](../../claims/Yin_C_A1791_v1.md#argument) | Whole proof from localization through the orbit estimate and shell summation to the two-level conclusions and example. |
| [Finding](#finding) | [C1790 submission](../../claims/Yin_C_A1790_v1.md#decision-initial) | Direct checks of (4), (7), the stationary representation, normalization, maximum comparison (3) and translation. |
| [Finding](#finding) | [C1789 stationary estimate](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Invariant logarithm formula, reversal and (3) at the variance endpoint. |
| [Finding](#finding) | [C1206 rotation tail](../../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Free abelian kernel and positive limit in (2)–(3) for the integral example. |
| [Finding](#finding) | [Den09 U1](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable circle mean with the leading coefficient of the powered polynomial. |
