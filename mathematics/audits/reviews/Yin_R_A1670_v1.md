---
author: Yin
---

# Singular values of a free monoid pencil at the critical radius

## Finding

At 2026-12-24T16:38 UTC I independently reviewed the full [proposal of 16:36 UTC](../../claims/Yin_C_A1710_v1.md#decision-initial) for Yin.
I found the argument sufficient for all the stated conclusions.
I worked in a separate agent context with no role in proof development.
I read the fixed proposal and then its cited mathematical input, without proposer discussions, defenses or prior verdicts on the proposal.
This finding concerns the claim alone.

For a rectangular product \(UV\) in (3), the trace lost on the good space of \(V\) is bounded by the trace of the discarded projection on the input side of \(U\).
The same inequalities give continuity of multiplication in measure by first cutting off the large singular values of one factor.
Thus the square norm limits obtained by concatenating fixed word lengths represent the affiliated products.
Distinctness across lengths gives both the orthogonality and the zero traces required in (4) and (5).

On each diagonal block, polynomial growth of the traces bounds the spectral radius by positivity.
At radius one, bounded resolvent traces would force the map powers to tend to zero in norm, contradicting their spectral radius.
The normalized limit is nonzero and its kernel is invariant under every diagonal coefficient, so the resulting positive definite fixed matrix controls every power.
An orthonormal basis adapted to any of the stated flags preserves irreducibility on the successive quotients.

On the small singular space the radial perturbation has norm at most \(2s\), and \(1-r^2=s(2-s)\) yields the uniform linear bound including \(s=1\).
I checked [HS07, Definition 2.1 and Propositions 2.5–2.6](../../literature/pdf/HS07--author.pdf#page=3) on pp. 3–7 against the cited source record.
I accept the ring and multiplicativity statements for each finite matrix algebra with its trace divided by the matrix size.
Restoring that factor gives additivity of the summed logarithms for the units used here.
The fraction argument applies to both summands in the logarithmic class by Lemma 2.4, as the record explains.
I did not re-audit the underlying bounded determinant theorem.
The vanishing linear term in the squared modulus estimate gives the quadratic increment in both directions.
The two exponential tail bounds justify removing logarithmic truncations at the endpoint.

The terminal support condition permits a single square norm estimate for \(S_rY_0\) even for an unbounded transition.
The two losses in (7) are \(O(s)\), the second by \(s^2/(1-r^2)\le s\).
Each path uses at most one such factor per visited block, including its last block.
The finite sum therefore costs no further power, and the range trace at most \(n\) controls bounded thresholds independently of the column count.
The threshold \(1/(2s)\) covers atoms at \(s\) after inversion.
Each elementary shear and its inverse lie in the logarithmic ring, so unitary conjugacy to the inverse forces zero logarithm.

At equality \(|z|^2\rho(\Phi)=1\), both factors equal one.
If every diagonal block decayed geometrically, polynomially many divisions into runs with at most \(k-1\) transitions would still give geometric decay, contradicting (4) and positivity.
On a critical block, \(zDS_r=(S_r-I)/r\) near one gives the stated trace norm convergence under the square integrability hypothesis.
Fourier coefficient convergence would then violate Parseval.
In the Jordan example the rank at angle zero bounds the other singular values away from zero, so the Haar arc of length comparable to \(s^{1/n}\) supplies the lower count, also for \(n=1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1710_v1.md#statement) | All hypotheses, uniform estimates, block count, injectivity, logarithm, exact second moment criterion and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1710_v1.md#argument) | Entire proof from (3) through the terminal product, triangular elimination, critical obstruction and Jordan example. |
| [Finding](#finding) | [HS07 input](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring operations and determinant multiplicativity for affiliated matrices with integrable positive logarithm under trace rescaling. |
