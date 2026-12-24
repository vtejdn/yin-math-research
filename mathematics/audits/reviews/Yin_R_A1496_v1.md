---
author: Yin
---
# The equalizer of one affiliated operator and the finite-rank equation

## Finding

At 2026-12-24T01:44 UTC an isolated agent independent of proof development checked the whole [proposal through the initial decision](../../claims/Yin_C_A1537_v1.md#decision-initial) dated 2026-12-24T01:43 UTC.
The reviewer read the statement and argument, then the cited mathematical interfaces, without proposer discussions, defenses or prior findings on this proposal.
Both (1) for affiliated \(X\) and (2) for bounded \(X\) pass.

For \(T=A^j\), inversion between supports gives \(TU=TT^\dagger U\) and \(\ker T=(1-T^\dagger T)U\).
The two support projections have equal trace by polar decomposition, so faithfulness transfers stabilization between the nested chains.
Image equality persists by multiplication, hence kernel equality persists as well.
The equality \(A^s w=A^{2s}v\) gives the decomposition \(w=A^s v+(w-A^s v)\), and stabilization kills the intersection.
The first summand admits a bijective action of \(A\), including on all of \(U\) when \(s=0\).
The resulting idempotent need not be orthogonal.
Commutation with \(A\) preserves the summands and intertwines the inverse on the first, which gives pairwise commutativity.
Conversely the displayed inverse identities give image equality and \(D=D^{s+1}A^s\), so they fix the action on both summands.
Balancing \(A^s\) gives both \(e\otimes1=e\otimes e=1\otimes e\) and, using \(De=eD=D\) and balancing \(A\), equality for \(D\).
Only the outer module actions are needed for products of equalizer elements.

Telescoping monomials gives a finite identity (3).
The relation columns account for every linear dependency in \(V+VX\), where \(V\) is the span of the basis row.
The first column forces the map associated to a left annihilator row \(z\) to kill \(1\).
Applying it to (3) and multiplying cancels each summand in its given order, leaving \(z\gamma=0\).
In particular all rows of \(1-KK^\dagger\) annihilate \(\gamma\), since \(KK^\dagger K=K\) for the evaluated rectangular matrix by polar decomposition in a finite matrix amplification.
This proves solvability of the second equation without assuming injectivity.
Euclidean division lowers the pivot degree at each restart, and clearing a row after clearing the column preserves its zeros.
The polynomial row and column operations remain invertible on evaluation.
Thus \(v'(LKR)(X)=\epsilon R(X)\) and \((LKR)(X)y'=L(X)\gamma\) yield (4) with the factors on the stipulated sides.

For a root of multiplicity \(l\) in \(r\), (4) gives \(d_0(X)U\subseteq A^lU\).
If \(d_0\) has order \(a<l\), Bézout gives \(A^aU\subseteq A^lU\), forcing equality at time \(a\) and hence at \(l\).
This contradiction also covers shifts stabilizing only after \(l\).
Thus each full power \((t-\lambda)^l\) in \(r\) divides \(d_0\), including trivially when \(d_0=0\).
The commuting idempotents for the powers in \(q\) fix \(q(X)U\), so their product \(f=q(X)B\) does too.
Then \((1-f)d_1(X)\) is killed by both \(r(X)\) and \(q(X)\), and coprimality makes it zero.
This justifies \(v_0d_0(X)=c_0(X)Bd_1(X)\) without cancelling a zero divisor, even if a nonzero pivot evaluates to zero.
Constant \(q\) gives \(f=1\), and only finitely many shifts enter the sum.

In the Hilbert space identification, \(w^*\) represents the functional and \(\tau(w\xi X)=\tau(Xw\xi)\) for bounded \(X\) and \(w,\xi\in L^2\).
Thus the indicated tensor difference has commutator sign \(\rho(X)W-W\rho(X)\).
The proposed denominator satisfies \((aZ)(aZ)^*=1-a^2\le1\) and has an affiliated inverse.
Applying the same argument to adjoints clears the right factors.
Negating (3) and clearing gives \(a\otimes c-b\otimes d\), precisely the tensor of the right side of (2).
Conversely finite rank yields an algebraic tensor, and balancing followed by outer multiplication gives \(1\otimes u=u\otimes1\).
The introductory rank observation holds already for \(X=u=0\), \(a=d=1\), \(b=c=0\) on an infinite-dimensional tracial \(L^2\), where any finite-rank \(W\) works.

The cited [finite-rank argument](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank), [single-vector test](../../claims/Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector) and [stable splitting](../../claims/Yin_C_A0143_v1.md#resolvent-poles-and-strict-inclusion) supply the indicated constructions.
Their extensions here are justified locally without the group or Laurent series conclusions of those claims.
I found no missing source for a substantive invoked result at this scope.
The review covers neither the other conclusions of those claims nor completion of the broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1537_v1.md#statement) | All shifts, finite expressions and commutativity for affiliated \(X\), and both directions of (2) for bounded \(X\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1537_v1.md#argument) | Whole proof, including stabilization, balancing, the two matrix equations, polynomial elimination and the Hilbert space translation. |
| [Finding](#finding) | [Finite rank](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor correspondence, outer denominators and sign only. |
| [Finding](#finding) | [Finite relations](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Relation matrix, vanishing on the distinguished vector and support identity only. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Stabilized images and kernels in the affiliated module only. |
