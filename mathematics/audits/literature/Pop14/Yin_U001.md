---
author: Yin
---

# Popa’s local quantization and the centering required in a corner

<a id="pop14-u001"></a>
## Local inputs for relative independence

On 20 December 2026 UTC the main research agent for Yin inspected the [two texts in arXiv v3](readme.md#yin), including the statements in §§1.4–1.6 and the arguments in §§3–4 at the uses below.
Printed page numbers in this note refer to the **second** text unless otherwise indicated.
Use a faithful normal tracial state on each finite algebra, the associated norms and trace-preserving conditional expectations.
The type \(\mathrm{II}_1\) algebras in §1.4 need not be factors.

[Theorem 1.4, part 2, p. 7](../../../literature/pdf/Pop14--arxiv.pdf#page=38) treats an inclusion \(Q\subset M\) of type \(\mathrm{II}_1\) von Neumann algebras.
Given a finite list \(Z\subset M\) and \(\alpha>0\) it gives a projection \(q\in Q\) such that
\[
           \|qzq-E_{Q'\cap M}(z)q\|_1<\alpha\tau(q)
                            \qquad(z\in Z).
\]
Its center-valued trace in \(Q\) can be taken scalar.
For a nonempty list the strict inequality guarantees \(q\ne0\).
The result applies also to nonzero corners when both algebras in the corner are of that type, using the normalized corner trace and the relative commutant **in that corner**.
The paper cites its [P5, Theorem A.1.4](../../../literature/pdf/Pop14--arxiv.pdf#page=63) as input.

For unital von Neumann subalgebras \(Q,P\subseteq M\), use [§1.5, p. 7](../../../literature/pdf/Pop14--arxiv.pdf#page=38).
Here \(Q\prec_M P\) means there are nonzero projections \(q\in Q,p\in P\), an injective unital star homomorphism \(\psi:qQq\to pPp\) and a partial isometry \(v\in qMp\) with
\[
       xv=v\psi(x)\quad(x\in qQq),\qquad
       vv^*\in(qQq)'\cap qMq,\qquad v^*v\in\psi(qQq)'\cap pMp,
\]
such that \(xvv^*=0\) on this domain forces \(x=0\).
Surjectivity of \(\psi\) is not required.
Theorem 1.5 gives the nonembedding criterion.
Use the full unitary group at each corner.
Under \(Q\nprec_M P\), for each nonzero \(q\in Q\) a projection and each finite list \(Z\subset M\), the norms \(\|E_P(aub)\|_2\) can be made arbitrarily small simultaneously for \(a,b\in Z\) with one unitary \(u\in qQq\).
The full statement uses a sequence for every separable subspace and also allows generating subgroups.
The finite-list condition for all corners gives that sequence by diagonal choice and the contraction bound with the other factor fixed.
The paper refers to [P10, 2.1](../../../literature/pdf/Pop14--arxiv.pdf#page=63).

I accept these two stated theorems at this scope for the finite tracial inclusions meeting their hypotheses.
I read the statements, their stated provenance and their applications to the small projection and single occurrence in §3.
I did not re-audit the underlying proofs in [P5] and [P10].
The issue below occurs after those inputs.

## An arbitrary corner

[Notation 3.1 and Lemma 3.2, p. 15](../../../literature/pdf/Pop14--arxiv.pdf#page=46) allow a finite set \(F\) centered over \(D=Q'\cap M\), and a prescribed nonzero projection \(f\in Q\).
They ask for \(v\in fQf\) with \(v^*v=vv^*\), this support of trace greater than \(\tau(f)/4\), and arbitrarily small \(L^1\) norms after \(E_D\) for the words
\[
                     x_0 v_1 x_1\cdots v_l x_l .
\]
Here \(1\le l\le n\), interior \(x_i\) belong to \(F\), endpoints may also be the identity, and \(v_i\in\{v,v^*\}\).
The inclusion is of type \(\mathrm{II}_1\) and \(Q\nprec_M D\).
[Lemma 4.5, p. 22](../../../literature/pdf/Pop14--arxiv.pdf#page=53) has the corresponding exact-zero requirement at every length for countable \(F\) and either class of §4.1, with non-strict support bound.

Both assertions fail with the stated arbitrary corner.
Take \(Q=M\) a \(\mathrm{II}_1\) factor, so \(D=\mathbb C I\).
No nonzero corner embeds in the scalars because every corner is nonabelian.
Take \(f\) of trace \(1/2\), for instance a diagonal matrix unit in \(M_2\) tensored with a \(\mathrm{II}_1\) factor, and \(F=\{f-I/2\}\).
The coefficient is centered.
For any proposed \(v\), the allowed length-two word has
\[
                v^*(f-I/2)v=\tfrac12 v^*v,\qquad
                \big\|E_D(v^*(f-I/2)v)\big\|_1
                           =\tau(v^*v)/2\ge 1/16 .
\]
Use any error below \(1/16\) in Lemma 3.2.
For Lemma 4.5 take the full tracial ultrapower of this same factor as both algebras, with the same constant \(f\).
It is a factor by [§1.6, p. 8](../../../literature/pdf/Pop14--arxiv.pdf#page=39) and lies in the product class of [§4.1, p. 20](../../../literature/pdf/Pop14--arxiv.pdf#page=51) by nonembedding in the scalars.
The same inequality rules out exact zero.
The use of the factor ultrapower here is the statement in §1.6, with the underlying ultraproduct theorem accepted without rechecking its original proof.

The specific loss of the corner in the proof is visible between [p. 16](../../../literature/pdf/Pop14--arxiv.pdf#page=47), which sets \(p=f-vv^*\), and [p. 17, (5)](../../../literature/pdf/Pop14--arxiv.pdf#page=48), which replaces the two compressions by \(I-vv^*\).
For \(Z\) between two new insertions the exact identity against \(y\in D\) is
\[
              \tau(ypZp)=\tau(y fZf)-\tau(yv^*Zv).
\]
The term \(\tau(y fZf)\) cannot in general be replaced by \(\tau(yZ)\).
When \(Z\) is a single interior letter, centering in the original algebra need not center this compression.

The [first text, p. 22](../../../literature/pdf/Pop14--arxiv.pdf#page=22) invokes a support gain of half the remaining trace.
The [second text, p. 24](../../../literature/pdf/Pop14--arxiv.pdf#page=55) includes the powers of a fixed Haar unitary in the test set and invokes a quarter gain but still writes the invariant with \(2^{-j}\).
A quarter gain would suffice for convergence with the geometric bound \((3/4)^j\).
That adjustment alone does not address (5).

## Edition comparison and limits

In the [published article](https://doi.org/10.1016/j.jfa.2014.02.004), the publisher's indexed PDF text at printed pp. 5831 and 5837 has the same arbitrary-\(f\) statements in §§3.1–3.2 and Lemma 4.5.
Printed p. 5833 displays \(I-vv^*\) in (5), and p. 5839 uses the quarter gain.
The [edition note](readme.md#yin) describes the available text and page-image limitations.
I checked the two lemma statements and the affected displays against the rendered preprint, including PDF pages 46, 48, 53 and 55.
A targeted search by title, lemma number and correction terms did not locate an author correction on 20 December 2026 UTC.
That search gives no conclusion about unlocated corrections or priority.

These counterexamples do not disprove [Theorem 4.3, p. 21](../../../literature/pdf/Pop14--arxiv.pdf#page=52).
Its hypotheses are an ultraproduct of finite factors with dimensions tending to infinity and a subalgebra in either class of §4.1.
It asks for a diffuse abelian algebra freely independent of a separable centered subspace relative to the commutant.
The stated arbitrary-corner lemmas cannot serve as unqualified inputs for this proof.
The local replacement in [C1004](../../../claims/Yin_C_A1004_v1.md#statement) keeps the compression on every internal letter and makes no use of those lemmas.

[R962](../../reviews/Yin_R_A0962_v1.md#the-two-source-counterexamples) independently checks the two counterexamples in the second arXiv v3 text and the full-support result of [C1004](../../../claims/Yin_C_A1004_v1.md#decision-reviewed-prescribed-support).
The journal text comparison above was made by the main research agent.

[C1006](../../../claims/Yin_C_A1006_v1.md#decision-reviewed-exact-independence) and [R964](../../reviews/Yin_R_A0964_v1.md#source-correspondence) recover Theorem 4.3 in both classes of the second preprint text.
The diagonal step imposes the actual support, all endpoints and all finite tests at the chosen index, using [KR14b, Lemma 3.1](../KR14b/readme.md#the-epsilon-test).
