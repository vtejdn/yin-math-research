---
author: Yin
---

# Short relation tests and uniform singular tails for a free group times a torsion-free abelian group

## Finding

At 2026-12-24T19:08 UTC I independently checked both conclusions, the polynomial specialization and the whole argument of [C1746 v1 through its initial decision](../../claims/Yin_C_A1746_v1.md#decision-initial).
The proof establishes the stated results, including the uniformity over markings and the computability assertions.
One source locator should be added for the structure of the abelian subgroup, as detailed below.

I worked as a separate reviewing agent with no part in developing the proof.
I received the fixed proposal, then examined its mathematical inputs at their invoked scopes and checked the corresponding prerequisite findings.
I had no proposer discussion, defense or earlier review of this proposal.
This finding covers C1746 only and makes no Task completion assessment.

### Domain and rank

At fixed scalar and phase coordinates, the polynomial borders in C1744 test each new inverse on its preceding domain.
The output rank there is the largest size of a full square submatrix over the free division closure, with the empty choice giving zero.
This use of division-ring elimination occurs on the free fibers.
The product algebra needs only the Schur identities with invertible pivots.

The auxiliary equations for inverse letters have invertible diagonal entries at the free basis.
The finite substitutions of C833 test the resulting affine pencil in the positive generators, so no inverse of a singular substituted letter is required.
For each size the determinant over the commuting matrix entries vanishes identically precisely when all its complex coefficients vanish.
Their real and imaginary parts are integral polynomials in the real parameters.
The increasing ideals through successive sizes stabilize over the rationals by Noetherianity.
Thus the common zero set eventually gives exactly nonfullness, and comparison with C1744 by real elimination will certify a sufficient size.
This search precedes specialization of every scalar, and a constant pencil needs only size one.

The zero patterns of the resulting finite list determine the domain and exact rank.
This list qualifies for the proof of C1745 because on \(h\ge s>0\) each test is either zero or has modulus at least \(s\).
Each pattern therefore gives a closed set inside the norm bound, and the union for a given rank on the domain is compact.
The effective envelope argument there applies to this particular list, even if it is empty.

### The central variables

The formulas for the real and imaginary parts of a phase in terms of \(z,z^{-1}\) introduce only powers of two in denominators.
Two exponents in one list coincide as characters precisely when their difference gives a relation in the marking.
The maximum coordinate distance therefore suffices even for simultaneous cancellations.
Every surviving coefficient belongs to the finite collection of subset sums at fixed \(a\).
Algebraic inputs permit exact zero tests and positive lower bounds, while a common dyadic denominator works for all Gaussian integer inputs.

For \(r\) distinct surviving characters, \(2\le r\le k\), the chosen integral direction separates their frequencies.
Independent translation preserves Haar probability and multiplies each coefficient by a phase after conditioning on the initial point.
Removing a Laurent monomial gives a polynomial of height at least \(m_a\).
For \(s<m_a\) the bound in Dobrowolski's theorem is at most
\[
  6(r-1)(s/m_a)^{1/(r-1)}\le 6k(s/m_a)^{1/k}.
\]
The theorem already permits a weak inequality.
A single term has constant modulus, and the trivial group permits at most one surviving term.
Consequently each test has a fixed almost sure zero status, and finitely many tests give a common set of full measure.
For the norm term in \(h\), use \(1+\|u\|^2\le(1+p)H^2\) and \(s^{1/k}\ge s\) on the stated interval.
The union bound gives (4), with no penalty for identically zero tests.

### Inverses and integration

Character orthogonality gives the regular trace on bounded polynomials, with the same sum over input columns before and after integration.
Continuous approximation for \(W^*W\) thus gives the integral of the kernel traces.
Faithfulness and finiteness turn zero kernel into two-sided affiliated invertibility for a square pivot, globally and on almost every fiber.
Schur elimination at each successive inverse proves the domain equivalence in both directions.

For \(|W|\ge\delta>0\) the scalar error of the regularized inverse in polar coordinates is bounded by \(\epsilon/\delta^3\).
The discarded rank tends to zero as \(\delta\downarrow0\) for each injective pivot.
This proves convergence in measure separately on the product and on almost every fiber, without a common inverse norm bound.
Continuity of products and weak convergence of singular laws give convergence for every bounded continuous test function on the output singular values.
The fiber integrals are bounded by \(n\) times the supremum norm, so passing to the limit identifies the entire measures, including their atoms at zero.
The global rank is therefore the almost sure integer fiber rank.

The two contributions after splitting at \(s=t^{k\alpha/(k+1)}\) both have exponent \(\alpha/(k+1)\), with coefficient \(C+2nC'_a\) sufficient.
The bound \(2n\) includes the overlap at \(t=1\).
For \(n>0\), integrating the smaller of \(2n\) and \(C_a t^\beta\) against \(dt/t\) gives at most
\[
 \frac{2n}{\beta}\bigl(1+\log^+(C_a/(2n))\bigr).
\]
Each positive singular value contributes its absolute logarithm and the kernel contributes zero.
This also gives the claimed Gaussian integer growth since \(C_a=O(H^2)\) with computable constant.
Zero input size or zero output rank gives zero integral directly.
For polynomial matrices the bounds on terms and free word lengths leave only finitely many expression patterns up to renaming free generators.
The minimum of their positive rational exponents works with one central letter per term, including repeated labels.

### Source scope

I checked the cited Noetherianity and elimination records and the free-field, substitution and measure interfaces at their stated scopes.
I read the published statement of [Dobrowolski, Theorem 1.1, p. 484](../../literature/pdf/Dob17.pdf#page=1) and checked the use of C542 (4).
The proposal uses finite freeness of \(A\) without the specific locator.
I checked [The Stacks Project, Lemma 15.22.11(3)](../literature/The26b/readme.md#yin-on-finitely-generated-torsion-free-abelian-groups) in the retained Tag 0AUW snapshot.
The subgroup generated by the \(p\) labels is a finitely generated torsion-free module over the PID \(\mathbb Z\), so the source applies directly.
I recommend including this existing reference with the decision's dependencies.
These checks resolve the source inputs for the proof without a new audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1746_v1.md#statement) | Both conclusions, scalar dependence, omitted-zero logarithm and bounded free word specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1746_v1.md#argument) | Whole proof, from finite zero tests through Fourier decomposition, inverse limits and integration. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Applicability of the weighted first bound with the constructed tests and convergence of singular laws. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Polynomial borders, exact rank and effective fullness on the real parameter space. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure, affine pencils in positive generators and existence of finite nonsingular evaluations. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#decision-reviewed-mask-entropy) | The one-variable height estimate in (4) for complex Laurent polynomials. |
| [Finding](#finding) | [Dob17](../../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1, p. 484, coefficient height, constant, threshold and exponent. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity over the rational field in finitely many real parameter variables. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finitely-generated-torsion-free-abelian-groups) | Tag 0AUW, part (3), for the subgroup generated by the marking. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective universal equivalence test for polynomial conditions over the rationals. |
