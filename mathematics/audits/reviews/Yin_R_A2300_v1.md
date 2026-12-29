---
author: Yin
---

# Independent review of separation over abelian subgroups in C2332

## Finding

At 2026-12-29T13:03 UTC I independently checked for Yin the entire statement and argument selected by [C2332 v1, initial decision](../../claims/Yin_C_A2332_v1.md#decision-initial).
I was a separate agent uninvolved in proof development.
I received the fixed proposal and inspected its cited inputs in isolation, without development discussion, author defenses or previous reviews.
The proof establishes (3) and the stated finite reduction for all the discrete groups allowed there.

Finite-index splitting clears the denominators into the common subgroup and distributes only finitely many numerator translates.
Commutativity within each original subgroup preserves (2) when these translates change endpoints.
The single right multiplier of C764 is injective on each coefficient span and its inverse recovers the original tensor assertion.
At rank zero disjoint left cosets separate the bounded coefficients.
In the minimal counterexample, changing a vector modulo the lower rank space preserves any failure at the top rank.
Renormalization of the resulting lower ranks leaves all higher tuples unchanged.
The sorted list decreases even if many smaller tuples appear, since the first reduced multiplicity has a strictly larger ordinal exponent than every new tuple.

For a group missing \(A\), the choice of finite index forces \(t<s\).
In (5) the common Fourier labels give precisely the fibre average on the intersection.
The free angles contribute \(O(\epsilon^{s-t})\) even if restriction has disconnected fibres.
This proves the needed estimate directly, including infinite intersections beyond the finite overlap in C581.
At \((a,\beta)=(1/M,m)\) the exponent \(2m-t-\beta(2-a)\) in the proof of (4) equals \(s-t>0\).
Increasing \(\beta\) and then slightly decreasing \(a\) makes the discarded rank \(o(\mu)\) while keeping the normalized squared norm exponent positive.
C2330 gives the required integrability for every entry since its pole ratio is at most \(M\).

For groups containing \(A\), every sheet has codimension \(s\), so a nonzero scaled limit requires equality in the global ratio and group rank at most \(p\).
The maximizing sheets satisfy the maximal codimension hypothesis of C2330.
The finite angular exclusions and compact tangential cutoffs give uniform bounds at fixed \(\delta\).
Each omitted projection inside \(E\) costs at most \(\delta\mu\) by the product law, and the join requires only subadditivity.
On the right support of the small rank error the bounded operator \(PZ_\epsilon\) contributes \(o(\mu)\) to its squared norm by polar decomposition.
On the complementary kernel (4) gives the same bound.
The conditional expectation preserves the left cut by \(P\), so the kernel intersection in (8) loses normalized trace at most \(n\delta\).

For each retained endpoint, centrality and (2) give \(A\cap H_g=\{1\}\), while \(W_i\cap A=\{1\}\) by the choice of complement.
The inclusions of \(W_i\) and \(H_g\) into \(C/A\) therefore preserve their respective coefficient norms, as does compression by \(E\) with normalized trace.
Finite Fourier inversion on \(L_i/A\) incurs only phases tending uniformly to one.
For each fixed group word the corner trace selects membership in \(A\), exactly the identity test in the quotient, and the remaining phase tends to one.
In each mixed moment the successive \(L^2\) approximations are uniform in \(\epsilon\) because previously chosen finite sums are fixed before the next error is chosen.
This checks (9) without extending the group quotient to the full operator algebra.
Weak convergence bounds the limiting mass of the open tail \((\lambda^2,\infty)\) by the lower limit of the masses in (8).
Letting \(\lambda\) decrease to zero gives the mean rank bound.
Summability yields almost everywhere decay, and all omitted terms for one \(i\) share a left support of trace at most \(\delta\).
Thus (10) holds for each fixed \(g\) outside a null set which may depend on \(g\).

Lifting transversality reduces it to (2) because \(b\) commutes with \(W_i A\).
Commensurable images of \(W_i,W_j\) of rank \(p-s\) have commensurable preimages \(W_i A,W_j A\) of finite index in \(B_i,B_j\), respectively.
Normalization at rank \(p\) therefore gives \(B_i=B_j\) and the same choice of complement.
Equality of quotient double cosets forces \(j=i\) upstairs.
Then (2) forces \(h=1\), so \(b,b'\) represent the same class in \(L_i/A\).
The induction applies also when \(p=s\) or \(C/A\) has torsion.
For \(g=x_0h\), the identity coefficient in (11) reads the \(h\) coefficient of the original bounded vector.
Finitely many such rows have full column rank, so only finitely many exceptional null sets must be discarded to recover all entries.
Fourier inversion returns the selected sheet, and the linear change of angles preserves null sets and has open image containing an allowed box.
C2330 now gives the strict decrease required for the contradiction.
Iteration terminates by lowering the maximum group rank.

I checked the cited project inputs at their uses and found no unresolved dependency there.
This review accepts their underlying affiliated calculus and does not audit external sources, the reported search or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2332_v1.md#statement) | All ranks, transverse endpoints, highest rank normalization and finite reduction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2332_v1.md#argument) | Whole proof through (11), coefficient recovery and strict descent. |
| [Finding](#finding) | [C2330](../../claims/Yin_C_A2330_v1.md#decision-reviewed-critical-poles) | Pole orders, integrability, angular limits and removal with finite dimensional coefficients. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated operations, subgroup and trace conventions, common multiplier and dimension bounds. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Fourier overlap comparison and its finite intersection hypothesis. |
