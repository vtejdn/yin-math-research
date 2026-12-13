---
author: Yin
---
# Finite determinant tests and soficity

## Finding

At 2026-12-13T17:27 UTC an independent Codex reviewer for Yin checked the whole [claim](../../claims/Yin_C_A0466_v1.md#statement) at Git blob `103d5321de8e4a8f8f9b43b03d0651135abf33cc`.
The reviewer had no part in developing the proof and received its fixed address and the review assignment in a separate context, without the development discussion or a proposed verdict.
The reviewer first assessed the argument against the original question, then checked the source units and original passages below.
No prior proof review supplies any part of this finding.

**Conclusion.**
The argument establishes all three assertions and both sufficient criteria for disproof.
Each criterion suffices separately.
The claim leaves open whether either obstruction occurs and whether every discrete group satisfying \(D\) is sofic.
It gives no general lower bound for matrices over groups outside \(D\).

### The determinant condition

In every unitary representation each matrix unit times a word has norm one, so the sum of the absolute values of the coefficients bounds the norm of the matrix before passing to any quotient.
One can take \(M\) to be the maximum of one and the square of this sum.
With \(x:=t/M\) and \(q:=1-x\), the difference \(p_l-p_{l+1}\) equals
\[
 x\left((u_l-u_{l+1})\sum_{j=0}^l q^j
       +(H_{l+1}-u_{l+1})q^{l+1}\right)\ge 0 .
\]
The second upper bound for \(\log M\) in (2) decreases by the stated amount, since \(M-1=Ms\), and converges to \(\log M\) because its geometric tail tends to zero.
Taking the minimum with \(H_M\) preserves the upper bound.
For \(x>0\), summing first over \(j\ge i\) gives \(x\sum_j H_j q^j=\sum_{i\ge1}q^i/i=-\log x\), including \(x=1\).
The limit is \(\log M+\log x=\log t\).
At zero each polynomial vanishes, and \(M=1\) gives \(u_l=0\) throughout.

For the finite spectral measure of the Gram matrix the nonnegative functions \(p_M-p_l\) increase to \(p_M-f\).
The polynomial \(p_M\) is bounded on this interval, so monotone convergence applies even if the limiting logarithmic integral is \(-\infty\).
The resulting limit of the traces in (3) is twice the original logarithmic determinant with unnormalized matrix trace, including for a zero matrix.
Every integral quotient matrix lifts entrywise, and expanding a polynomial trace uses only rational coefficients and the identity tests on finitely many reduced words.
The bound and all expansions are computable uniformly in the rank and matrix.

### Finite certificates and quotients

Identity, inversion, multiplication and conjugation by generators and their inverses give an effective list of finite constraints for normality.
For a computably enumerable list of relators, append the prescribed positive bits and the negative bit for the tested word to the normality constraints and (3).
Inconsistency is equivalent both to membership in the determinant radical and, by compactness, to inconsistency on a finite prefix.
Each finite test terminates by enumeration on its support, giving the required uniform semidecision.

Sofic quotients form a subfamily of the quotients satisfying \(D\), so intersecting their kernels gives the larger radical.
Under equality for finite relator sets, the words of \(N\) in one ball suffice as relators.
For each other word in that ball, \(N\) itself witnesses avoidance in the determinant intersection, hence at least one sofic quotient avoids the word.
The kernel of the diagonal map is the intersection of these finitely many kernels.
The finite product actions have fixed fractions equal to the products of the individual fractions, converging to the indicator of this intersection.
The empty product gives the trivial quotient.
Thus each ball admits a model to the specified accuracy, even though the diagonal image need only match the original marking on that ball.

Choosing a model for each radius gives pointwise convergence, since each fixed word eventually has error less than \(1/n\).
For any fixed finite ball the proportion of points with an incorrect stabilizer pattern is bounded by the sum of those errors on that fixed ball.
This recovers the simultaneous tests of [the contract](../../tasks/Yin_T_A0007_v1.md#contract), also for right actions by using inverse permutations.
Conversely simultaneous agreement on a ball implies each required trace estimate in the limit.
The reduction to finitely generated groups preserves the whole question because right cosets give copies of the subgroup representation with the same group trace, and soficity is tested on finitely generated subgroups.

For fixed \(d,n\), each ball assignment either admits a finite inconsistency certificate or extends to a \(D\)-marking.
Under the proposed implication every such extension supplies a finite permutation model.
Both searches use finite exact comparisons, including the strict inequality in (1).
Taking maxima over the first successful searches gives computable bounds on model size and on the constraint prefix, allowing an empty prefix if no inconsistency was used.
A pattern satisfying this prefix cannot restrict to a ball assignment discarded by an inconsistency certificate.
An inconsistent assignment handled first by a model causes no problem.
No algorithm deciding extendibility enters the proof.
The converse follows from pointwise convergence alone.
Equality of the radicals would transfer uniform enumerability to the sofic radical, and the bound would apply to all marked finite groups since they are sofic by their regular actions.

### Word problem degrees

Failure of soficity in a finitely generated counterexample supplies one finite pattern with no model at its prescribed tolerance, by the convergence argument above.
Fixing this pattern requires no effective search for it.
The class extending it and satisfying \(D\) is nonempty and effectively closed, also after imposing all the torsion-free implications when the witness is torsion-free.
At each stage the divergence condition is effectively closed, since each halting computation specifies a finite cylinder.
The emptiness test on its intersection with the current class is decidable in \(0'\) from an ordinary index for that class.
Only finitely many previous choices are needed for this index.
Keeping the intersection forces divergence, and an empty intersection forces convergence throughout the preceding class.
Compactness therefore yields a member \(X\) with \(X\le_T X'\le_T0'\).

In the group encoding \(Y\), bilinearity gives the cocycle identity and the inverse of \((v,z)\) is \((-v,-z+\beta(v,v))\).
The successive extensions have torsion-free kernels and quotients.
Translation preserves differences, and the commutator of two basis elements has central coordinate \(\beta(e_i,e_h)-\beta(e_h,e_i)\).
Thus the words testing \(j>0\) detect exactly membership in \(Y\), while multiplication and inversion on finite supports are computable relative to \(Y\).
For any finite table, after including the shifted indices in its products, one may take \(b\) greater than twice every relevant absolute index, difference, shift and central label.
Positive relevant differences then retain their labels, negative ones have residue above \(b/2\), and zero contributes nothing.
The cyclic shift preserves the resulting bilinear map, and a modulus larger than all absolute coefficient differences preserves every remaining distinction between table entries.
Applying these finite embeddings to balls with their word prefixes and taking the subgroup generated by the marked images gives convergence of marked finite groups.

For a finite factor \(F\), replacing its elements by regular permutation matrices multiplies the product trace by \(|F|\), since only the identity permutation in that regular action has nonzero trace.
The same factor holds on spectral measures by polynomial approximation on a compact spectral interval.
The resulting integral matrix over \(G\) therefore gives \(D(G\times F)\).
With the two factors marked separately, each product word is trivial precisely when both projections are trivial.
This gives marked convergence of the products and hence \(D(G\times H_Y)\) by closedness.
The low factor remains a nonsofic subgroup, and the product word problem has degree \(\deg_T(X\oplus Y)=\deg_T(Y)\) because \(X\le_T0'\le_TY\).
The direct product preserves torsion-freeness when both factors have it.

### Source verification

The two external theorems are accepted at the following checked scopes.
This review did not audit the complete source proofs.

* In [ES05](../literature/ES05/Yin_U001.md#es05-u001), arXiv v2, Section 1.5 on p. 5 and Theorem 5 on p. 18 apply to the positive integral matrix \(B^*B\) for any integral square \(B\) over a sofic group.
  The trace sums the diagonal group traces and the spectral integral starts at \(0^+\), giving \(2\mathcal P_G(B)\ge0\).
  For precision, Section 6 starts on p. 16 with a positive self-adjoint input \(A\).
  At 2026-12-13T17:28 UTC the reviewer rechecked the revised source unit against pp. 16–18.
  With \(A:=B^*B\), Proposition 6.1(b) concerns \(\Delta=(B^*B)^2\) and its logarithmic integral equals \(4\mathcal P_G(B)\), as the unit now records.
  The claim uses only Theorem 5.
* In [BS15](../literature/BS15/Yin_U001.md#bs15-u001), arXiv v1, Proposition 3.4 and Remark 3.6 on pp. 7–8 give the regular trace criterion for countable groups.
  A finite-rank presentation extends to the countably generated free group by sending extra generators to the identity.
  Restriction gives the forward approximation, and Proposition 3.4(ii) accepts the original surjection in the reverse direction.
  The approximating permutations need satisfy only the free group law.

The remaining sources supply comparison and attribution.
[Man25](../literature/Man25/Yin_U001.md#finite-word-tests), arXiv v2, Lemma 3.5 on p. 10 gives a computable decreasing polynomial approximation on a fixed interval.
Equation (2) has its own proof and requires no comparison between different intervals or result on invariant random subgroups.
[Hir14](../../literature/pdf/Hir14--author.pdf#page=30), Theorem 3.10 in the author's manuscript, attributes the low basis theorem to Jockusch and Soare.
Proposition 3.9 there and Exercise 3.11 on p. 31 agree with the emptiness and jump arguments checked above.
These sources cover their declared uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0466_v1.md#statement) | All ranks, effective closedness, both equivalences, both sufficient obstructions and conditional degrees including the torsion-free case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0466_v1.md#argument) | Whole proof from the rational polynomials through compactness, diagonal quotients, model bounds and the degree-preserving product. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0466_v1.md#decision-initial) | Open candidate and its complete selection of mathematical inputs before review. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 on a positive Gram matrix, with the original trace and kernel convention. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Proposition 3.4 and Remark 3.6 for regular traces pulled back to finite-rank free groups. |
| [Finding](#finding) | [Man25](../literature/Man25/Yin_U001.md#finite-word-tests) | Comparison with Lemma 3.5 on a fixed spectral interval. |
| [Finding](#finding) | [Hir14](../../literature/pdf/Hir14--author.pdf#page=30) | Theorem 3.10 and attribution of the low basis theorem used with a local proof. |
| [Finding](#finding) | [Original contract](../../tasks/Yin_T_A0007_v1.md#contract) | Comparison of the exact determinant and soficity conditions with the reductions and their remaining open alternatives. |
