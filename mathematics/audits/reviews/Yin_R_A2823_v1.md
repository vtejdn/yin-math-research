---
author: Yin
---

# Review of the return estimate and amenability criterion for wreath products

## Finding

At 2026-12-31T22:36 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of Yin_C_A2834_v1.
The agent received the fixed mathematical text and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope comparison, without development discussions, author defenses or prior assessments of the Claim.
The estimates and both directions of the existence criterion hold as stated.
The mathematical argument needs no result from the background comparisons.
This review did not check their attribution or source completeness and makes no determination of the determinant bounds in the Task.

### Switches and cosets

Writing \(p_j=h_1\cdots h_j\) with \(p_0=e\), the two switches of step \(j\) occur at \(p_{j-1}o\) and \(p_jo\).
Choosing one occurrence per site from the moves alone leaves independent uniform switches after conditioning on the others, even with repeated visits.
If \(u p_n x=x\), then \(v p_n x=x\) for \(v\in U\) exactly when \(vu^{-1}\in H\), giving the right coset \(Hu\).
Two extensions of a common prefix have this same ratio in \(H\) with trivial prefix, so their next coordinates lie in one right coset of the prescribed projection.
If that coset contained \(a_i T b_i\), the ratios to \(a_i b_i\) would put the generating set \(a_i T a_i^{-1}\) in the projection.

For each coordinate the subgroups trivial before and after it have possible common support only there.
Surjectivity of both projections would therefore realize every single-site commutator in \(H\), contradicting (1).
The two counts of proper projections sum to at least \(|I_n|\), so a single order can be chosen before exposing the remaining switches.
Survival of any prefix depends only on the exposed coordinates.
The conditional bounds for successive extensions thus multiply to at most \((1-1/d)^{\lceil |I_n|/2\rceil}\le\theta^{|I_n|}\), also covering a single visited site.

### Spectral bounds

Symmetry of the sandwich measure gives a self-adjoint contraction.
If \(r\) is the limsup in (2), any positive spectral mass for a basis vector on \(\{|t|\ge r+\epsilon\}\) would force its even moment roots to have liminf at least \(r+\epsilon\).
The projection outside \([-r,r]\) therefore vanishes on the dense span of all basis vectors, regardless of the orbit decomposition.
For the regular free group action the distinct \(p_j o\) count the distinct vertices \(p_j\), which include a vertex at every distance up to \(R_n\).
The expected multiplier away from the root is \(q=(3\theta+\theta^{-1})/4\), and \(\theta<q\) at the root.
Hence \(\mathbb E\theta^{|I_n|}\le\theta q^n\), with \(q<1\) since \((3\theta-1)(\theta-1)<0\).

### Amenable actions

The separation argument works in a finite product of real \(\ell^1\) spaces and scalar coordinates, since the mean kills each difference and each failure indicator in the separating functional evaluated on point masses.
The reverse implication follows by taking a limit along an ultrafilter containing the tails of the finite tests.
Square roots give the asserted unit vectors.
Conversely the inequality \(|\langle Pf,f\rangle|\le\langle P|f|,|f|\rangle\) handles even a negative spectral endpoint.
For nonnegative finitely supported unit vectors whose quadratic forms tend to \(1\), the averaged squared displacement tends to zero, hence so does each displacement on the finite generating support.
The triangle inequality extends this to each fixed group element \(g\), and Cauchy–Schwarz gives \(\|g(f^2)-f^2\|_1\le 2\|gf-f\|_2\).

Restriction to \(K_o\) preserves amenability and gives the required exclusion.
For \(\theta^a\le 1/2\), Jensen's inequality bounds the binary return probability below by \((\mathbb E\theta^{|I_n|})^a\), since one independent fair toggle remains at each visited site.
Along the even subsequence where the \(n\)-th roots of the latter bound tend to one, contractivity and the return probabilities force the binary operator to have norm one.
The binary support generates by cancellation of an unswitched move and conjugation by translations, so the preceding vector argument applies.
For a finite set \(F\), toggle invariance to sufficient accuracy makes each omission probability at most \(3/4\).
Choosing \(b\) first controls \(|F|(3/4)^b\), and then arbitrarily accurate translation invariance absorbs the factor \(b\) for unions.

In the converse construction the subset law and each coordinate law have finite support, so the mixture also has finite support.
Permutation equivariance controls the moves.
For a lamp tuple supported on \(D\), coordinate errors at most \(\eta\) give total displacement at most \(|D|\eta+2\Pr(D\not\subseteq S)\) for the random subset \(S\).
These estimates hold simultaneously for any finite test and combine by the triangle inequality.
At each coordinate some element of \(K'\) moves the assigned value, including the default value.
A nonabelian finite quotient has nontrivial commutator image acting freely by translations and preserves the uniform law.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2834_v1.md#statement) | All action hypotheses, return and spectral estimates, amenability formulations and existence criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2834_v1.md#argument) | Whole proof, including both exposure orders, the general spectral bound, the free group estimate, binary comparison and converse construction. |
