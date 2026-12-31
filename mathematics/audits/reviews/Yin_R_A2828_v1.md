---
author: Yin
---

# A single word forcing the level quotient

## Finding

On 2026-12-31T22:58 UTC an isolated agent who took no part in the proof development independently reviewed the full statement and argument of C2839 v1 for Yin.
The reviewer received the fixed mathematics, the indicated inputs from C2833 v1 and the A0006 v2 contract, without prior assessments or development discussion.
The proof establishes all the stated conclusions.

The directed generators have commuting labels at their sole common site \(e\), both in \(W\) by presentation and in \(L\) by the recursion in C2833.
With output indexing, the label of \(gh\) at \(gh(v)\) is the product of the label of \(g\) at \(gh(v)\) and that of \(h\) at \(h(v)\).
Refining each of the finitely many nontrivial labels determines the action on the children and their labels.
Hence the kernel on words defining \(B_n\) is contained in the one defining \(B_{n+1}\).
Evaluating the labels in \(L\) determines the action below every vertex, so the maps \(B_n\to B_{n+1}\to L\to Q_n\) are surjective on the given marks.

At any first section, \(j>0\) surviving directed blocks require at least \(j\) original directed blocks to supply them and \(j-1\) others to separate them by root powers.
Thus \(k\) original blocks leave at most \(\lceil k/2^i\rceil\) at depth \(i\).
For length at most \(2^{n-2}\), this leaves at most one at depth \(n-2\), including when \(n=2\).
Trivial action on the two remaining levels first cancels the outer root factors up to conjugation, then forces both directed exponents to vanish at the distinct translates of \(a,b\).
This proves triviality in \(B_{n-2}\), hence in \(B_n\), whenever the word dies in \(Q_n\).
Using depth \(n+2\) gives the claimed \(B_n,L\) identity tests through \(2^n\), including \(B_0=W\).

For \(x=a,b\), the section of \(x^{-1}d_x x\) at \(v\) is that of \(d_x\) at \(xv\).
The label at \(e\) is \(x\) and the extra label at \(x^{-1}\) is \(d_x\).
For \(\psi(d_x)\) the labels are \(d_x\) at \(e\) and \(x\) at \(x\).
The four extra sites are distinct, so zero exponent sums cancel their labels already in \(W\).
Substitution preserves zero sums, giving just the original label at \(e^n\) after \(n\) steps.
This covers \(W'\) since \(W_{\mathrm{ab}}=\mathbb Z^4\).
The same four first sections generate \(L\) at \(e\), and root translations give this at every letter, proving level transitivity by induction.
Conjugating the single copy by lifts of level permutations preserves the full \(W'\) in each new coordinate by normality.

If a kernel element moves a vertex, normality and transitivity give one moving each specified \(v\).
In \(H\) the copy of \(W'\) at \(v\) has unchanged image under that conjugation, while its conjugate has disjoint support upstairs.
Thus the copy has abelian image.
Writing \(N=\ker(B_n\to Q_n)\), we obtain
\[
 (W'')^{(A^n)}\le N\cap\ker p,\qquad
 N/(W'')^{(A^n)}\ \le\ (W/W'')^{(A^n)}.
\]
This makes \(p(N)\) metabelian.
Surjectivity onto \(L\) takes \(N\) onto \(K_n\) and each \(W''\) onto the corresponding \(L''\), giving the same assertions there.

For \(c=[a,b]\) and \(d=[a,b^{-1}]\), the products \(cd\) and \(dc\) are reduced with different second letters.
Thus \([c,d]\) belongs to \(W''\) and acts nontrivially at the root in \(L\).
Hence \(w_n\) dies on level \(n\) but moves a child of \(e^n\).
Survival forces \(\ker p\le N\), giving the required map \(H\to Q_n\), whereas \(H=Q_n\) kills the word.
Each of the sixteen original letters costs at most \(2^{n+1}-1\) letters by the recursion \(\ell_{i+1}=2\ell_i+1,\ \ell_0=1\).
For \(n\ge3\), \(Q_{n-1}\) preserves every nonidentity test in \(L\) through \(2^{n-3}\) but kills \(\psi^{n-1}([a,b])\), which survives in \(Q_n\).
Consequently \(Q_{n-1}\) violates the forcing implication for every candidate of length at most \(2^{n-3}\).

The common identity tests for \(B_n,Q_n\) pass to every intermediate \(H\).
A nontrivial subgroup generated in the finite word ball therefore has nontrivial finitely generated image in \(Q_n\), whose surjection onto \(\mathbb Z\) pulls back to the subgroup.
For this last step the review takes local indicability from C2833 as given.
The cited inputs suffice and no additional external result requires verification here.
This review covers neither the rest of C2833 nor the determinant questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2839 statement](../../claims/Yin_C_A2839_v1.md#statement) | All marked covers, quotient assertions, radii and lengths. |
| [Finding](#finding) | [C2839 argument](../../claims/Yin_C_A2839_v1.md#argument) | Entire proof including the substitution, kernel inclusions and subgroup conclusion. |
| [Finding](#finding) | [C2833 statement](../../claims/Yin_C_A2833_v1.md#statement) | Action, section convention, level kernels and local indicability of the level images as inputs. |
| [Finding](#finding) | [C2833 commutation](../../claims/Yin_C_A2833_v1.md#an-exponential-radius-and-a-lower-bound-for-the-number-of-layers) | Only the recursion proving that the directed generators commute in the tree action. |
