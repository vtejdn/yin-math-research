---
author: Yin
---

# Ranks of cocycles on central powers

## Finding

At 2026-12-16T16:14 UTC I independently reviewed for Yin the complete [C803 v1 proposal](../../claims/Yin_C_A0803_v1.md#decision-initial) at Git blob `695a4a519560c8d2fe8317b0926f6efcde1ca59f`.
I worked in an isolated agent context and took no part in developing the proof.
I read the fixed statement and argument, the applicable requirements and the relevant parts of C765, C777 and C798.
The proposal itself briefly credits the origin of the method.
I received no development dialogue or author defense and reported my first findings before consulting the assessments and reviews.

The proof establishes the equivalence, both quantitative bounds under the stated generator rank bound, and the application to fixed marked levels and their quotients.
I found no unresolved mathematical or source dependency.

### The finite stages

For a finite-rank map, a basis of the image and its coordinate functionals pulled back to \(V^*\) give a tensor of length equal to the rank.
Every expression as a sum of simple tensors bounds the image dimension by its length, even for infinite-dimensional \(V,W\).
Comparing \(c(gz)\) with \(c(zg)\) gives the sign in (5).
The relations in (6) map to relations at the next stage by commutation.
For \(v\in Y_0\), the relation on \(C_zv\in Y_1\) gives \(tC_zv=v\) in \(J_{r+1}\) for \(r\ge1\).
Together with \(Zu=tu\) this kills the contribution of \((T-I)c(g)\) at that stage.

If \(d_N>0\), there are at most \(a-1\) strict drops in \(a\) disjoint blocks of length \(L\).
On a constant block, contraction of the transformed tensor puts its first support inside the image of the previous support for every letter.
Equality of dimensions gives isomorphisms there, including for the identity letter, even if the maps on the ambient quotients have kernels.
Composing a letter with the identity in either order gives the same map across two steps, so after identification the letter has a single matrix throughout the block.
The same two-step check gives inverse matrices when commutators occur.
Padding with identities lets both words act from the same initial to the same final support.
In common dimension \(d>0\), the power acts by \(t^lI\) and the commutators have determinant one.
This would force \(t^{ld}=1\), impossible in \(k(t)\) in any characteristic.
For an empty product the comparison uses only \(z\) and the identity, so it works even for \(L=1\).

### Recovering ranks over the original field

The kernel of the tensor of the quotient maps is the sum of the two spaces of relations in (7).
A nonsingular row minor on independent spanning columns determines their unique coefficients on all rows because \(x\) lies in their span.
Clearing that one determinant costs degree at most the number of rows, at most \(M^2\), with \(p=1\) allowed when the span is zero.
Evaluation by \(Z\) on the first factor takes place in the original space and requires no invariance of \(W_N\).
It kills the first relations and turns the others into \((T-I)(w\otimes Dy)\).
All coefficient polynomials still act on the first factor alone, leaving second support in \(DY_{N-1}\) and rank at most \(M\) for \(q\).
Telescoping therefore bounds the rank after multiplication by \(p(Z)\) by \(2M\).

For \(d=\deg p\), elimination gives \(\dim p(Z)E_r'\ge\dim E_{r+d}'-a_0d\ge\dim E_r'-a_0d\).
Thus the kernel bound passes to the increasing union, including \(d=0\).
For \(E=\operatorname{im}c(z)\) we have \(a_0=\dim E\le a\), and \(\operatorname{im}c(z^j)\) lies in that union for every \(j>0\).
This gives (3), and the inverse cocycle formula preserves rank while \(c(1)=0\).
The calculation uses only the listed words, commutations and ranks, which persist with the same upper bounds on marked images.

### Converse and compression

Finite generation permits clearing denominators on the generators after choosing a rational functional detecting the infinite-order class.
The shift coboundary has generator ranks at most \(2\max_{s\in S}|\psi(s)|\) by telescoping unit shifts.
At dimension \(2j|\psi(z)|\) the two projections are complementary, so their difference is the identity in characteristic two.
This violates a uniform bound for one fixed positive integer \(b\), as needed to negate the binary test.

For (4) take \(j>0\), since inversion preserves rank and the zero power is immediate.
The difference between the translated map and \(c(z^j)\) has rank at most \(2b|g|_S\).
Modulo \(E=\operatorname{im}c(z^j)\), each \(B_g E\) therefore contributes at most that many dimensions.
The intermediate image under \(V'\) uses their sum with \(E\) in each of \(m\) coordinates.
The final image has dimension \(n\dim(1-Z)E\), with loss at most \(nb|z|_S\) by the degree-one kernel estimate.
Comparing gives exactly (4), and extension of a basis preserves all finite ranks under the stated scalar extension.

### Scope of the application

I checked the [level compression](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) and [finite images](../../claims/Yin_C_A0777_v1.md#the-group-and-its-finite-images) against the relevant findings and bindings in [R717](Yin_R_A0717_v1.md#finding) and [R730](Yin_R_A0730_v1.md#finding).
Restoring each initial selector and omitting the later decision recovers the exact proposal hash in its review.
I reuse the underlying construction at that scope.
The marked relation gives \(g_l^{-1}g_rg_x^{-1}=\zeta\), so the compressed diagonal is \((1-\zeta)I_{n_h}\) over the construction field.
The factorization survives taking quotients and the field contains \(\mathbb F_2\) in characteristic two.

In a finite image \(J\) with central order \(a'\), the permutation cycles give rank \(|J|(1-1/a')\) for \(1-\zeta\), also in modular characteristic.
The width \(m_h\le n_h/32\) forces \(a'=1\).
An infinite-order abelianized class would give a map to \(\mathbb Z\) detecting it, hence a detecting character of finite order by reduction modulo an integer larger than the absolute nonzero value.
This already verifies the scalar case used here.
For the stronger linear-image assertion in C777, I checked [Nica, arXiv v1, p. 1](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1) and the [congruence argument on p. 7](../../literature/pdf/Nic13--arxiv-v1.pdf#page=7) against [Nic13 U001](../literature/Nic13/Yin_U001.md#nic13-u001).
Each finite-dimensional image of the finitely generated level group meets the hypotheses over any field.
I accept Malcev's theorem at that scope without a new proof audit of Lemma 3.2.

For [C798 (1)–(2)](../../claims/Yin_C_A0798_v1.md#statement) this excludes unbounded binary rank for central powers when the entire fixed generating set has uniformly bounded displacement.
It leaves single bounded-rank instances and lists without that generator control undecided.
The converse gives no regular expression or determinant conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0803_v1.md#statement) | All fields and dimensions, finite binary test, marked images, (2)–(4) and scalar extension. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0803_v1.md#argument) | All stages, determinant comparison, polynomial elimination, rank recovery, converse, compression and central extensions. |
| [Finding](#finding) | [C765](../../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Finitely generated central extension and the width, diagonal and field of the one-level compression. |
| [Finding](#finding) | [C777](../../claims/Yin_C_A0777_v1.md#decision-reviewed-common-traces) | Part 1 on finite-dimensional linear images, in particular finite scalar characters. |
| [Finding](#finding) | [C798](../../claims/Yin_C_A0798_v1.md#decision-reviewed-binary-coset) | Only the binary cocycle and displacement hypotheses in (1)–(2). |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of the finite-dimensional linear images in C777. |
