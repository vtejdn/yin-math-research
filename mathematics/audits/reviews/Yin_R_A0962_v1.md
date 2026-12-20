---
author: Yin
---

# Centering and full support in a prescribed corner

## Finding

At 2026-12-20T18:32 UTC I independently reviewed the full equivalence in C1004 v1 as registered at 2026-12-20T18:27 UTC and, separately, the two counterexamples in the 20 December 2026 revision of Pop14 U001.
I was the isolated initial reviewer for Yin and took no part in developing the arguments.
I received the fixed claim, the specified source comparison and access to their mathematical inputs, with A0009 available for scope.
I saw no prior verdict on this claim, development discussion or author defense.

The proof establishes the equivalence for a finite tracial von Neumann algebra with all the stated nonembedding hypotheses, simultaneous finite tests and arbitrary outside coefficients.
In (4) the nonzero \(q\) is a projection, as required by the corner notation, Theorem 1.5 and every invocation.
I found no missing mathematical step.

### The corner and the simultaneous tests

For necessity, traciality and commutation with \(D\) give \(E_D(v^*xv)=E_D(fxf)\) whenever \(vv^*=f\).
The length-two test with both endpoints equal to the identity therefore detects the full obstruction.

For (3), the join argument in C991 applies already to the ranges of \(ap\) for bounded \(a\in Q\), since their closed span reduces \(Q\) and its projection is in \(Q\).
Thus the maximal orthogonal ranges exhaust the central support in \(Q\).
In the diagonal lift the two orders of multiplication by \(a\) agree in each block because \(w_i^*aw_j\in pQp\), and the complementary central block contributes zero.
The block indexed by \(p\) recovers the original element, with the lift contractive.
Consequently the unit ball of \(D\) compresses onto that of \(Dp\).
For \(z\in pMp\) both unit balls give the same supremum of \(|\tau(yz)|\).
This gives the asserted equality of norms by C839 with the same unnormalized trace on both sides.

An abelian corner of \(Q\) would force \(\|E_D(w)\|_1=\tau(p)\) for every corner unitary, contradicting Theorem 1.5 with both coefficients equal to the identity.
A noncentral projection in each remaining nonzero corner supplies the off-diagonal partial isometry needed for the halving argument.
The dyadic pieces are equivalent also in \(M\), so each has full central support there.
By AP18, Proposition 5.5.2, an abelian projection in \(M\) would have trace at most \(2^{-k}\) for every \(k\).
This verifies the type hypothesis for both algebras and their corners without a factor assumption.

For the repeated diagonal inclusion a nonzero matrix entry gives an intertwiner with a single target component.
Its polar part \(u\) retains the relation and both commutant conditions.
The normal representation \(x\mapsto xuu^*\) has a central kernel summand.
On the complementary summand \(zQz\), the implication \(\psi_j(x)=0\Rightarrow xu=0\Rightarrow x=0\) gives injectivity, and \(zu=u=u\psi_j(z)\) gives the correct two corners.
This would realize the forbidden embedding with the required faithfulness on the range.
Theorem 1.5 thus applies to the repeated projection and the finite span of the repeated coefficients and their adjoints.
A normalized matrix \(L^2\) norm below \(\eta/\sqrt m\) puts each diagonal component below \(\eta\) in \(L^1\).
Taking adjoints covers \(w^*\) with the same \(w\).

### The two support estimates

Along a chain, both the maps and their adjoints agree on earlier supports.
The support trace controls squared \(L^2\) differences, and bounded products pass to the limit by telescoping.
The non-strict inequalities thus admit the claimed upper bound.

For \(p=f-vv^*\) the exact trace pairing gives
\[
E_D(pZp)=E_D(fZf)-E_D(v^*Zv).
\]
For \(j=0\) the first term vanishes by compressed centering.
For \(j>0\) the endpoints \(fx\) and \(xf\) make it a tested word of length \(j\), and the second term always has length \(j+2\).
Theorem 1.4(2) with zero included gives a nonzero \(q\), and both sides of its local estimate scale by \(\tau(p)\) on returning to the original trace.
Since the expectation of \(|d|\) onto \(pQp\) is central for \(d\in Dp\), the scalar central trace of \(q\) gives the exact factor \(\tau(q)/\tau(p)\).

Only the replacement of the first and last positions alone can have \(j+2=l\).
Its cost divided by \(\varepsilon_l\tau(q)\) is at most \(1/3+4/(3K^2)<1/2\).
Every other new term costs at most \(2\varepsilon_{l-1}\tau(q)\), including the single replacements by (4) after fixing \(q\).
Their sum is at most \(\varepsilon_l\tau(q)/8\), also for \(l=1\) when the exceptional term is absent.
The extension therefore contradicts maximality whenever \(\tau(vv^*)\le\tau(f)/4\).

In the iteration the same pairing bounds each subtracted expectation by \(2\alpha\) in the global trace norm.
Equation (3) gives exact compressed centering of each new internal coefficient, so the partial assertion applies with the original targets and with all outside products.
Scaling the finite lists only changes the required tolerance by a finite factor.
With at most \(n-1\) differences and the replaced coefficients bounded by two, the telescoping cost lies within \(n2^{n+1}\alpha\) per term.
For fixed \(J\), (6) iterated from zero gives at most \(2^n\eta\sum_{s=0}^{J-1}(1+n2^{2n+1})^s\).
The remaining identity changes each word by at most \(n(3/4)^J\tau(f)\) in trace norm.
Choosing \(J\) first and then \(\eta\) yields the strict tolerance with both supports equal to \(f\).

### The two source counterexamples

I checked the second text of Pop14, arXiv:1308.3982v3, including the rendered PDF pages 38–39, 46–48 and 51–55.
Notation 3.1 allows both identity endpoints and the signs in \(v^*(f-I/2)v\).
For \(Q=M\) a \(\mathrm{II}_1\) factor, no nonzero corner embeds in \(D=\mathbb C I\).
With \(\tau(f)=1/2\), the coefficient is centered, but the tested word equals \(v^*v/2\).
Its expectation has trace norm strictly greater than \(1/16\) under Lemma 3.2 and at least \(1/16\) under Lemma 4.5 in the full ultrapower.
The latter is again a factor by §1.6 and satisfies §4.1.1 with the constant sequence of full factors.
Thus the two arbitrary-corner conclusions fail as stated.
On printed pp. 16–17, (5) uses \(I-vv^*\) where \(p=f-v^*v=f-vv^*\) is required.
The quarter gain on printed p. 24 by itself gives the remaining fraction \(3/4\) per step.
Neither failed lemma enters the proof of C1004.

I accepted the stated inputs in Pop14 §§1.4–1.6 after checking their hypotheses and uses, without re-auditing their cited originals.
I checked the indicated passages of the undated 338-page AP18 draft, including the comparison argument in Proposition 5.5.2, without re-auditing the underlying comparison theory.
I did not check the journal edition, assess the validity of Pop14 Theorem 4.3 or review A0009 for completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 statement](../../claims/Yin_C_A1004_v1.md#statement) | Both directions for the prescribed projection, arbitrary finite coefficient tests, all lengths up to the prescribed bound and all listed targets. |
| [Finding](#finding) | [C1004 argument](../../claims/Yin_C_A1004_v1.md#argument) | Whole proof including necessity in the statement, (3)–(6), the chain bound, strict quarter gain and finite iteration to full support. |
| [Finding](#finding) | [Pop14 local inputs](../literature/Pop14/Yin_U001.md#pop14-u001) | Second text, Theorems 1.4(2) and 1.5 for the normalized corners, abelian projection test and repeated diagonal inclusion. |
| [Finding](#finding) | [AP18 corners and projections](../literature/AP18/readme.md#corners-and-projections-in-finite-algebras) | Exercises 2.4–2.5, Lemma 4.1.1, Corollary 4.1.2, Proposition 5.5.2 and Definition 5.5.3 at their stated uses and the local halving adaptation. |
| [Finding](#finding) | [C991 central support](../../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Join description for a projection of the von Neumann subalgebra. |
| [Finding](#finding) | [C839 trace pairing](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations, bimodularity and trace duality in the ambient algebra and corners. |
| [Finding](#finding) | [Pop14 arbitrary corner](../literature/Pop14/Yin_U001.md#an-arbitrary-corner) | Separate check of both counterexamples to Lemmas 3.2 and 4.5 in the second arXiv v3 text, using §§1.6, 3.1 and 4.1, the lost compression in (5) and the quarter gain. |
