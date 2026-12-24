---
author: Yin
---

# Independent review of the determinant and uniform bound for coefficient cycles

## Finding

On 2026-12-24T16:45 UTC an isolated agent for Yin checked the entire [C1713 v1 proposal](../../claims/Yin_C_A1713_v1.md#decision-initial) dated 2026-12-24T16:43 UTC.
The reviewer had no role in developing the proof and received the proposal and its mathematical prerequisites without proposer discussion, defenses or prior findings on the submission.
The review supports all three conclusions, including the stated integral special case.
It covers the indicated interfaces of the prerequisites and makes no assessment of a broader group determinant problem.

### Reduction and logarithms

The rationality of \(A_0^{-1}A_i\) and the word count give exactly the hypotheses for the rational flag in C1712.
Each position has a single outgoing isomorphism within its cycle, so even repeated labels leave one transition per block column.
Substituting successive equations multiplies the next transition on the left.
This yields \(I-H_j u_j\) and \(p_j-1\) identity blocks, also for \(p_j=1\).
Changing the starting position conjugates both returns in their respective groups.
Each pivot uses bounded shears with bounded inverses uniformly in the labels, since the labels are unitary and the decomposition can be fixed in advance.
With no cycles the normalized triangular matrix has identity diagonal and \(d=\det A_0\).

For square matrices in a finite von Neumann algebra, an injective operator has full range support by polar decomposition and so is invertible in the affiliated algebra.
An injective triangular matrix restricts injectively to its first block, whose affiliated inverse then permits separation of that block by a column shear.
Induction proves necessity, and successive solution in the same algebra proves sufficiency.
The moments of the cyclic unitary give the uniform law on its finite subgroup or Haar measure for infinite order.
The finite singularity test follows from \(\prod_{x^t=1}(I-Hx)=I-H^t\).
At infinite order the determinant polynomial has finitely many zeros and integrable logarithm.
The positive parts of the logarithms of the singular values are bounded, so integrability of the log absolute determinant gives integrability of their negative parts as well.

The inspected HS07 source unit supplies the inverse criterion in Lemma 2.3 and ring closure and multiplicativity in Propositions 2.5–2.6.
These apply to the finite matrix algebra after normalizing its trace, and multiplication by the matrix size restores the summed logarithm.
Each remaining shear and its inverse lie in that ring, with equal logarithms by diagonal sign conjugation and opposite logarithms by multiplicativity.
Consequently their contribution vanishes, and undoing the normalization adds exactly \(\log|\det A_0|\) in (4).

### Denominators and cycle orders

The commuting substitution is a separate polynomial calculation on the coefficient list and imposes no relation on the group labels.
Each return acquires \(x^{p_j}\), with no sign change from paired permutations or shears.
The primitive factors remain nonzero modulo every prime, so their product has content one and no prime can divide a reduced denominator of \(d\).
For each cycle separately the power map pushes \(\nu_{p_jt_j}\) to \(\nu_{t_j}\), and normalization subtracts \(\log f_j(0)\) from the constant contribution in (4).
For finite \(t_j\) the resulting mean is the log absolute determinant of an integral cyclic matrix polynomial divided by \(p_jt_j\), with nonvanishing guaranteed by (1).
For Haar measure the power series and reciprocal factorization give the asserted means away from the boundary.
At the boundary, \(|1-re^{i\theta}|^2=(1-r)^2+4r\sin^2(\theta/2)\) for \(r\ge1/2\) near one gives the required integrable logarithmic majorant.
These checks justify (2) even when the cycle orders differ and the labels satisfy relations.

### Uniformity

For torsion-free groups only orders one and infinity occur.
The identity case has a fixed gap under (1), and the Haar arc bound is linear in \(s\).
In the extension to arbitrary groups a root of unity eigenvalue of order \(a\) gives a nonzero chord of length at least \(4/(at_j)\) at each finite-order sample under (1).
Thus whenever there is a sample in the arc, \(1/t_j\le as/4\), which absorbs the endpoint error in the count.
Other eigenvalues have a fixed radial gap.
C1712 provides the claimed finite-order returns when the normalized coefficients are integral and satisfy its spectral radius bound (1).

After triangularization a term of the inverse has \(k\le n\) diagonal inverses separated by bounded entries.
Cutting each inverse at \(c t^{1/n}\) gives a product threshold at most \(t\) divided by the fixed number of terms for all large \(t\), by taking \(c>0\) sufficiently small.
The lost trace is \(O(t^{-1/n})\) by C1710 (3), whose projection proof requires no freeness.
Finite summation and the bounded changes of basis preserve this estimate.
Reciprocal singular values give the required closed lower interval by using the open upper tail above \(1/(2s)\), with the trace bound \(n\) sufficient away from zero.

### Source scope

The cited interfaces suffice, and the original HS07 proof was not re-audited.
Two standard facts proved locally can be identified precisely.
The primitive-product calculation is Gauss's lemma over \(\mathbb Z\), as in [Kna16, Knapp, Basic Algebra, digital second edition, Theorem 8.18, p. 395](https://www.math.stonybrook.edu/~aknapp/download/b2-alg-clickable.pdf#page=423).
The circle mean is Jensen's formula in the linear case recorded in [Lal03, Lalín, arXiv:math/0308075v2, §1, p. 1](https://arxiv.org/pdf/math/0308075v2#page=1), since \(|1-cx|=|\bar x-c|\) on the circle.
These references identify the calculations and supply no extra premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1713 statement](../../claims/Yin_C_A1713_v1.md#statement) | All quantifiers, injectivity, integrality, formula (2), uniform bound (3) and integral specialization. |
| [Finding](#finding) | [C1713 argument](../../claims/Yin_C_A1713_v1.md#argument) | All three sections, including affiliated elimination, separate cycle orders and inverse tails. |
| [Finding](#finding) | [C1712](../../claims/Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles) | Rational cycle decomposition from the growth condition and finite-order returns under the integral hypothesis. |
| [Finding](#finding) | [C1710](../../claims/Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Only the finite tracial sum and product inequalities (3) and their projection argument. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Lemma 2.3 and Propositions 2.5–2.6 for inverse logarithms, ring operations and multiplicativity with summed matrix trace. |
