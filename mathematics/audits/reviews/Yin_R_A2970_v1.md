---
author: Yin
---

# Independent review of the obstruction for general actions in C2979 v1

## Finding

At 2027-01-01T23:06 UTC, a separate Codex agent for Yin independently checked the full statement and argument of C2979 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the necessary upstream inputs without development discussion, author defenses or prior findings on the proof.
The review takes the cited upstream results as inputs and checks their applicability, including the particular portions of proofs used beyond the hypotheses of their original statements.

**Mathematical conclusion.**
The argument establishes both necessary conditions and the exclusion for moving coordinates.
The following checks address the changes of hypotheses and the quantifiers in those conclusions.

Group automorphisms permute the regular basis fixing the identity, so their matrix actions are normal and preserve the normalized trace.
For a square injective factor the two support projections have equal trace, giving injectivity of its Gram matrix, and the scalar phase can be put in \(U\).
In the finite acting group case the indicated rescaling preserves \(d\), while deterministic depths have unbounded mean and at most \(|\Gamma|\) terminal values, exactly the exclusion of C2344.

The finite-orbit elements form an invariant subgroup by taking products and inverses of finite orbits.
Equality of right cosets \(Kg_i=Kg_j\) is equivalent to \(g_i g_j^{-1}\in K\), without normality.
Thus compression of \(X\) to \(K\) yields \(\sum_i A_i A_i^*\), injective there by positivity and injective on the full space by right translation.
The inverse letters generate the entire finite permutation image on the tuple orbit as a monoid.
The average includes the original tuple and is invariant.
By Cauchy–Schwarz, \(X\le m\sum_i A_i A_i^*\le m|I|M=R^2\), so \(R^2\) also dominates both translates and each \(A_i A_i^*\).
The dense-range factorization in C2977 therefore applies, with uniqueness preserving the finite tuple orbit and cancellation giving (3) and the normalized equation.
In particular \(E\) is nonempty.

C2978 allows a kernel at this stage.
Its lower estimate gives \(p(t)>0\), and \(F(e)\ge t\) ensures a nonempty test set at large \(t\).
The inequality at \(gs^{-1}\) has \(g\) as one successor and a nonnegative value at the other, including the extended value at zero expectation.
For \(r\) the largest chosen word length, \(M_0\ge 2^r(T+2d)\) suffices for (4) simultaneously, since the squared norm there equals \(\tau(Q_t(ghP))\).
No translate of \(Q_t\) is required.
Freezing the finitely many tuples costs a fixed fraction, and multiplying on the left by the diagonal unitary \(gh(g_i)\) puts the ratio before \(C_{hj}^*\) in (5).
Applying any one retained \(g\) to (3) and tracing against \(Q_t\) gives the asserted lower bound.
The choice of \(T\) rules out \(m=1\) and leaves at least half the largest guaranteed first-term norm to be supplied by the other \(m-1\) terms.

For \(A\) of width \(w\), write \(D=C_{hj}^*Q_t\) and use the sum of diagonal traces divided by \(k\) in both sizes.
Then \(DD^*\) is a positive contraction of trace at most \(p(t)\).
With scalar group norms on the right, contractivity and tracial Cauchy–Schwarz respectively give
\[
 \|ZD\|_2^2\le (w/k)\|Z\|_2^2,\qquad
 \|ZD\|_2^2\le \sqrt{w/k}\,\|Z^*Z\|_2\sqrt{p(t)} .
\]
Right multiplication by fixed \(h\) keeps the acting elements distinct, so each image has multiplicity at most \(b_0\).
The first bound and \(\|Z\|_2^2\le b_0/n\) control every finite subset of \(\Omega_t\) before assuming finiteness.
This proves C2978 (2) for each sufficiently large fixed threshold, giving injectivity, the two rates and positive entropy even with relations between the generators.
Taking the whole set now gives \(n\asymp t\) and the second bound yields \(n^4\|Z^*Z\|_2^2\gtrsim n^3\).
This counts ordered solutions of \(x_1^{-1}x_2=x_3^{-1}x_4\) with multiplicity at most \(b_0^4\) per image quadruple, on at least \(n/b_0\) images.
Finiteness of \(S\) gives a single ratio along an unbounded sequence.

**Source applicability.**
The extraction in C2942 (9)–(10) works separately at every large \(t\).
In [C2898](../../claims/Yin_C_A2898_v1.md#from-positive-energy-to-small-products) the input after removing multiplicities is precisely the set count now available.
With \(N=|B|\), the graph argument in [C2549 (5)](../../claims/Yin_C_A2549_v1.md#a-large-subset-with-few-differences) can take its integer threshold parameter to be \(\lceil 2/c_0\rceil\).
Then [C2549 (6)–(7)](../../claims/Yin_C_A2549_v1.md#from-differences-to-an-ordered-subgroup) gives a symmetric set \(P_0\) with all fixed powers of size \(O_j(N)\), a right translate \(P_0y\) meeting \(B\) in \(\gtrsim N\) points and a bounded approximate group constant for \(P_0^2\).
The [Gup26 v2 cover](../literature/Gup26/Yin_U001.md#approximate-groups-and-the-bound) applies in a global group, and torsion-freeness kills the finite normal subgroup.
The [triangular relations](../literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) give the bounded cyclic central series.
Right translation conjugates the subgroup in the left coset and puts the retained difference powers inside \(y^{-1}P_0^{2j}y\).
All constants here are independent of \(t\) for each fixed power.
The cited inputs suffice for these uses.
This check uses the recorded source inspection and does not re-audit the external theorem or the full upstream proofs.

**Moving coordinates and scope.**
Symmetry and subadditivity preserve decay under inverses and products, and commutation with \(J\) makes the shifts automorphisms of the semidirect product.
For nontrivial \(f\), evaluation at \(h_0\) injects its stabilizer into the finite level set \(A\), so \(K=J\).
Taking all positions allows the test even when the ratio list is initially empty.
For points \((u,j),(v,j)\) the difference is \((j^{-1}\cdot(u^{-1}v),e)\), so equality cancels that same automorphism.
At an isolated vertex the length bound would give \(\delta<3\delta/4\), also for noncommuting lamps.
Each intersection forces the child shift into the parent shift times \(AA^{-1}\).
At most two roots and boundedly many forests give \(O_f(l^2)\) ordered solutions even with repeated indices, contradicting the cubic count uniformly over the finite list.
The argument persists under the indicated restrictions, the discrete length gives finite support, and torsion-freeness follows by projection to \(J\) and evaluation in each coordinate.
This exclusion of a particular Gram identity does not decide either determinant question in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2979 v1 statement](../../claims/Yin_C_A2979_v1.md#statement) | All hypotheses and conclusions, including the moving-coordinate specializations. |
| [Finding](#finding) | [C2979 v1 argument](../../claims/Yin_C_A2979_v1.md#argument) | Whole proof and applicability of the cited inputs. |
| [Finding](#finding) | [C2977 v1 argument](../../claims/Yin_C_A2977_v1.md#argument) | Right-coset normalization, selected positions and the averaging identity (6) with inverse words. |
| [Finding](#finding) | [C2978 v1 statement](../../claims/Yin_C_A2978_v1.md#statement) | Common test, positivity, conditional rates, injectivity and entropy on the acting group. |
| [Finding](#finding) | [C2978 v1 inequality](../../claims/Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) | Inverse propagation from the two forward successors. |
| [Finding](#finding) | [C2344 v1 exclusion](../../claims/Yin_C_A2344_v1.md#restrictions-without-a-prescribed-tail) | Bounded terminal counts at deterministic depths. |
| [Finding](#finding) | [C2942 v1 extraction](../../claims/Yin_C_A2942_v1.md#choosing-cosets-on-a-dense-family-of-words) | Only (9)–(10) from a set count in a torsion-free group. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no Task completion finding. |
