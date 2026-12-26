---
author: Yin
---

# Moore–Penrose spectra for fixed Wigner laws in every dimension

## Finding

**2026-12-26T14:15 UTC.**
An independent agent for Yin reviewed the complete [statement](../../claims/Yin_C_F0614_v1.md#statement) and [argument](../../claims/Yin_C_F0614_v1.md#argument) in the version submitted at 2026-12-26T14:10.
The reviewer took no part in development and received the fixed candidate, the permitted inputs below and the review instructions in isolation.
No proposer discussion, defense or earlier review was used.

**The proof establishes the stated conclusions for each fixed realization and each coupling under the fixed laws.**
I found no mathematical gap requiring repair.
This covers the specified use of the Moore–Penrose inverse at one affine denominator, including an unbounded affiliated inverse in the free model.
The other regimes and the full completion assessment of F0012 lie outside this finding.

### Free and finite determinants

A shrunk coefficient subspace of \(Q\), including the drift, would give a free domain projection whose trace exceeds that of a projection containing its image.
Polar decomposition would then give a nonzero kernel.
Thus the free affine logarithm of \(Q\) is finite by the fixed-law theorem.
The reciprocal singular law puts \(Q(s)^{-1}\) in the class with finite positive log integral.
This class is closed under the required matrix sums and products, so the Brown probability and potential formula apply to \(R\).
In the affiliated Schur factorization the two shears have determinant one, since conjugation by a sign unitary takes each to its inverse.
The diagonal corners have weights \(m/(m+q)\) and \(q/(m+q)\).
Consequently (3) has the correct signs and weights even when the numerator logarithm is \(-\infty\).
On even sizes, at fixed nonshrunk \(M_z\), the two almost sure ordinary determinant limits apply on their intersection and \(Q\) is eventually invertible.

For (4), set \(K=\ker Q\) and \(L=\ker Q^*\) at the finite substitution.
In both unbordered matrices the last input copy of \(L\) maps to zero and the first output component lies in \(K^\perp\).
With the specified border the only map between these distinguished spaces is the isometry \(L\to K\), and neither cross term survives.
Thus the border replaces exactly \(k'\) zeros by ones in the singular list, even if additional zeros remain.
For \(A_E\) elimination reduces invertibility to \(Q^*QQ^*+E\), whose restriction from \(L^\perp\) to \(K^\perp\) has the cubed positive singular values of \(Q\).
Solving \(A_E(r,y,v)^t=(0,b,0)^t\) gives
\[
 y=Q^*v,\qquad (Q^*QQ^*+E)v=Q^*b,\qquad y=Q^\dagger b
\]
by the same singular bases.
The Schur complement in \(H_E(z)\) is therefore \(R_N-zI\).
Block elimination preserves nullity, and the matching row and column permutations preserve the determinant.
The determinant modulus equals the original positive singular product for each invertible bordered matrix.
Both nullity identities hold for every \(z\).
The quotient gives the required modulus precisely when the output avoids \(z\).
These checks include \(k'=0\) and \(Q=0\).
Only finite linear algebra from the border input is needed here.

### Admissibility and exceptional levels

In the unbordered pencils the coefficients of \(Q^*\) are adjointed while the input letters remain the same Hermitian matrices.
The three pencils use the same real spans of the upper entries, reflection and allowed diagonal spaces.
An algebraic witness may lie outside the probabilistic support.
For nonshrunk \(M_z\), simultaneous regular even evaluations of \(Q,M_z\) make \(A_0,H_0(z)\) invertible by block triangularity, ruling out shrunk subspaces for both.
The two summands in the nullity of \(H_0(z)\) are bounded below by \(k\) and zero respectively on odd tuples.
Equality of its minimum to \(k\) therefore tests simultaneous attainment and avoidance at a single tuple.
The finite minimum theorem applies separately to each pencil, including its invariance under the optional extra real-axis diagonals.
The exact nullity theorem now forces avoidance eventually on odd sizes in the equality case.
Without a witness, actual admissibility and eventual attainment of \(k\) for \(Q\) force \(R_N-zI\) to be singular eventually along odd sizes.

For shrunk \(M_z\) the rank bound is \((m+q-1)N\).
Restoring the deleted columns and rows costs at most \(2qN\) in rank, leaving nullity at least \(N\) for \(H_0(z)\).
The nullity of \(R_N-zI\) is thus at least \(N-k'\), eventually positive since \(k'\le q\) almost surely for all sufficiently large sizes.
This argument explains the order of the two tests.
For example, with purely imaginary upper entries of law uniform on \(\{\mathrm i,-\mathrm i\}\), zero diagonal and \(Q=x\), odd skew symmetry and size one give \(k=1\).
At \(z=0\), \(D=0,C=-1,B=1\) give an invertible \(M_0\) and no odd witness, since \(Q^\dagger\) is singular.
Taking \(D=1,C=x,B=1\) gives equal rows in \(M_0\) and a size-one output of one, although the output \(I-QQ^\dagger\) is eventually singular.

One regular even output excludes shrinkage outside its spectrum and one minimum odd output supplies witnesses outside its spectrum.
These spectra are finite.
For each residual level the projection inclusions with integer traces test shrinkage, and the finite minor tests apply in the nonshrunk case.
The even base search terminates by even regularity with zero diagonals.
This uses exact parameters and the specified real spaces throughout.

### The cost of the last site

For each of \(P=A_0,H_0(z)\) in the witness case, the prefix theorem applies at \(d=1\) since the prefix is even, still at scale \(N^{-1/2}\).
The full pseudoinverse bound and prefix inverse bound give the lower endpoint \(N^{-C}\) for all positive values.
The upper endpoint \(N^C\) follows since a norm exceeding \(N^2\) for an input has probability \(O(N^{-3})\) by its squared Frobenius expectation.
Together with the pseudoinverse bound for \(Q\) this also gives a deterministic eventual exponent for the output norm.

For either matrix \(T\) in the padded comparison let \(c_T(t)\) count its singular values greater than \(t\).
On the indicated interval,
\[
 \log d_+(T)=-C\log N\,\operatorname{rank}T+
       \int_{N^{-C}}^{N^C} c_T(t)\,\frac{dt}{t}.
\]
For order \(p\) the last block row and column cost at most \(2p\) in rank, hence at most \(2p\) in the rank difference and in each count difference by minimax.
The log cost is at most \(6pC\log N\), including the missing singular values.
The prefix determinant moduli have common factor \(|\det Q(W)|^2\), with remaining factors \(|\det M_z(W)|\) and \(|\det Q(W)|\).
Subtracting proves (2).
The two prefix limits divided by \(mN\) acquire the factors \((m+q)n/(mN)\) and \(qn/(mN)\), giving (3) as \(n/N\to1\).

### Events and tests

Rank-stratum measurability and the Brown potential formula give joint measurability for the convergence test.
Outside the finite exceptional set the fixed-level result suffices for Fubini on countably many disks.
This yields almost everywhere convergence on one event without interchanging an uncountable intersection with probability.
On a fixed disk the centered kernel has uniform finite-power integrals by translation of the local log singularity for bounded \(y\) and by bounding \(|1-z/y|\) away from zero and infinity for large \(y\).
Unbounded centering constants would force divergence in measure along a subsequence.
Their boundedness and the next larger integer power give convergence in every stated local norm.
The distributional Laplacian gives vague convergence, total mass one gives weak convergence, and bounded tests give the weak mean limit.

The positive singular logs of \(Q^\dagger\) use the negative logs on the nonzero singular values of \(Q\) with zero contribution from its kernel.
Their normalized integer moments are bounded by the positive singular law.
The input path bound suffices for every positive log power since \((\log^+t)^b\le C_b t\) for \(b>0\).
After compatible zero padding, the decreasing singular value at \(2i-1\) for a binary sum or product is bounded by the sum or product at \(i\), with each bound used at most twice.
Fixed channel ratios therefore preserve the normalized bounds for the output.
For \(t\ge0\), the exterior power of order equal to the number of eigenvalue moduli above \(e^t\) bounds the sum of their log excesses by the singular log excess sum.
At \(t=0\) this gives the first power directly, and integration against \(b(b-1)t^{b-2}\,dt\) gives each \(b>1\).
Weak convergence and bounded truncations transfer the bounds to the limit.
Choosing an integer \(b>r\) controls the tails for every stated test simultaneously on the intersection for integer powers.
No integrability in the sample variable of the unbounded tests or local norm errors is needed.

### Source scope

I checked the cited project inputs at their uses and found no missing substantive source in this argument.
For the affiliated logarithm rules and Brown representation I used the recorded Haagerup–Schultz source checks, including Theorem 2.7 as identified in the affiliated Schur proof, in the finite algebra with faithful normal tracial state and its normalized amplifications.
I did not re-audit the external proofs or the entire chains behind the fixed input theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0614_v1.md#statement) | All hypotheses, fixed-level cases, all-size conclusions, tests, norm bound and quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0614_v1.md#argument) | Whole proof, including free weights, both nullities and the exact singular product quotient. |
| [Finding](#finding) | [Exceptional levels](../../claims/Yin_C_F0614_v1.md#exceptional) | Common admissible spaces, witnesses, shrinkage and finite tests. |
| [Finding](#finding) | [Prefix comparison](../../claims/Yin_C_F0614_v1.md#comparison) | Rank and logarithmic costs, normalization and output norm. |
| [Finding](#finding) | [Plane and tests](../../claims/Yin_C_F0614_v1.md#plane) | Common event, local powers, weak and weak mean limits, unbounded tests. |
| [Finding](#finding) | [F0012 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed-law rational evaluation question and probability normalization only. |
| [Finding](#finding) | [Prefix theorem](../../claims/Yin_C_F0604_v1.md#statement) | Wigner laws, even prefix with one removed site, ambient scale and deterministic exponents. |
| [Finding](#finding) | [Odd minimum](../../claims/Yin_C_F0612_v1.md#statement) | Same substitution spaces for all three nonshrunk pencils and finite minimum tests. |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_F0607_v1.md#statement) | Upper and diagonal real spaces as used by the odd minimum theorem. |
| [Finding](#finding) | [Affiliated Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Determinant class, Brown representation and weighting of normalized traces. |
| [Finding](#finding) | [Affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Recorded inverse and ring rules from the author edition, pp. 3–7. |
| [Finding](#finding) | [Exact nullity theorem](../../claims/Yin_C_F0610_v1.md#statement) | Eventual minima, polynomial pseudoinverse bounds and positive singular tests. |
| [Finding](#finding) | [Log moments](../../claims/Yin_C_F0610_v1.md#rank) | Finite normalized moment bounds with zero singular values omitted. |
| [Finding](#finding) | [Ordinary affine theorem](../../claims/Yin_C_F0385_v17.md#statement) | Free shrinkage criterion, even invertibility and normalized logarithms. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0599_v1.md#border) | Finite cubic elimination and Moore–Penrose Schur complement only. |
| [Finding](#finding) | [Witness construction](../../claims/Yin_C_F0612_v1.md#argument) | Attainment and auxiliary even bases in the finite test. |
| [Finding](#finding) | [Terminating search](../../claims/Yin_C_F0612_v1.md#formal) | Zero-diagonal even base and finite minor tests. |
| [Finding](#finding) | [Centered potentials](../../claims/Yin_C_F0394_v3.md#proof) | Deterministic convergence on disks and exterior power inequalities. |
| [Finding](#finding) | [Sample powers](../../claims/Yin_C_F0393_v1.md#paths) | Pathwise input singular bounds for fixed finite-variance laws. |
| [Finding](#finding) | [Singular inequalities](../../claims/Yin_C_F0187_v32.md#triangular) | Sums, products, multiplicities and rectangular padding. |
