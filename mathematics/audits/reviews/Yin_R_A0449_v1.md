---
author: Yin
---

# Independent review of augmentation bounds for integral elimination of modular pivots

## Finding

I reviewed the entire [initial candidate of C506](../../claims/Yin_C_A0506_v1.md#decision-initial) for Yin at 2026-12-13T22:37 UTC.
The decision was dated 2026-12-13T22:32 UTC and the unfiltered Git blob was `3f5090dd806da959fc5f5320b7927d9c37d0562a`.
I worked in a separate agent context and took no part in developing the argument.
I received the candidate locator, hash and review instructions without the proposer's dialogue, defenses or prior findings on C506.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the cited constructions and the relator calculation in C465 before consulting R419–R422 for their coverage of the inputs and R405 for format.

**The argument proves the statement, including sharpness of (2) and all three applications.**
The obstruction applies to the integral equivalence (1) with arbitrary stabilization and overgroup.
It leaves open the construction of unrelated matrices of bounded size and supplies no general determinant estimate.

### Counting the two kernels

The augmentation of an overgroup agrees with the original one on every entry.
After augmentation and reduction modulo \(n\), the left change of basis is injective and the right one transports kernels bijectively.
The added identities have trivial kernel, giving \(|K_n|\le n^h\).
For an invertible integral block \(P\) in the upper left, the clearing multipliers are \(-LP^{-1}\) on the left and \(-P^{-1}R\) on the right, in that order of factors.
This verifies inclusion of the stated eliminations even over a noncommutative group ring.

The adjugate identity shows that the nonzero integer \(\det J_0\) annihilates the finitely generated cokernel \(C\), so \(C\) and its subquotients are finite.
The map \(\varphi\) is well defined since adding \(J_0u\) changes the representative by \(L_0u\).
Its restriction to \(D\) maps onto \(M\), hence \(D/pD\) maps onto \(M/pM\).
Counting fibers of multiplication by \(p\) and using \(D[p]\subseteq C[p]\) gives \(r_p\le d_p\), since the square reduction of \(J_0\) has equal kernel and cokernel dimensions.

Projection onto the first \(m\) coordinates induces a surjection from the cokernel of \(A_0\bmod n\) onto \(C/(D+nC)\), because the first block row vanishes there and \((v,0)\) lifts every class.
The two finite endomorphisms \(A_0\bmod n\) and multiplication by \(n\) on \(C/D\) each have equal kernel and cokernel orders.
This gives (4).
For (5), the inverse maps \(x\mapsto[J_0x/n]\) and \([v]\mapsto nJ_0^{-1}v\bmod n\) are integral on the indicated kernels and independent of lifts.
In these coordinates \(\varphi=0\) means \(L_0x=0\bmod n\).
Thus the kernel on \(D[n]\) injects into \(K_n\) by \(x\mapsto(x,0)\), regardless of \(W\).
Only the inclusion \(\varphi(D[n])\subseteq M[n]\) is needed.
The map \(C[n]\rightarrow(C/D)[n]\) induced by the quotient \(C\rightarrow C/D\) has kernel \(D[n]\) even when its image is proper.
The two order bounds therefore multiply to (3), and taking base-\(p\) logarithms at \(n=p\) gives (2) with the ceiling.

### Extremal examples and prime powers

Each two-by-two block has determinant \(-1\) and contributes one copy of \(p^{-1}\mathbb Z/\mathbb Z\) to \(M\).
In the three-by-three block the two off-diagonal factors use different pivot indices, and the specified minor has determinant \(-1\).
Each pair thus leaves one coordinate with zero contribution to \(M\), and a single unpaired pivot adds one coordinate.
This attains the ceiling, including the empty remainder when \(d_p=r_p\).
An identity pivot suffices when \(d_p=r_p=0\).
For direct sums the pivot nullities add even if \(L,R\) couple the copies.
For the coupled pivot the shift has rank \((l-1)b\) modulo \(p\), and the inverse of the two-pivot example has upper right entry \(-p^{-2}\), retained by the indicated diagonal selectors.

For \(H=qJ^{-1}\) the isomorphism \(q^{-1}\mathbb Z^t/\mathbb Z^t\rightarrow(\mathbb Z/q)^t\) given by \(v+\mathbb Z^t\mapsto qv\bmod q\) sends \(M\) to the image of \(L_0HR_0\).
The input columns can be prescribed independently at the exact prime powers, so the image splits accordingly.
Only the \(p^e\) component contributes \(p\)-torsion.
Thus \(r_p\) counts the dimension of that torsion and equals the ordinary augmented rank for \(e=1\).
Multiplication by \(p\) modulo \(p^2\) has an image of order \(p\) despite reducing to zero modulo \(p\).
Since \(HJ=qI_m\), the image \(E\) of \(H\bmod p^e\) is a quotient of \(C\).
Lifts of generators modulo \(pE\) generate \(E\) by iteration to \(p^eE=0\), including the case \(d_p=0\).
Since \(C/pC\) has dimension \(d_p\), a list of \(d_p\) lifts suffices.
Those lifts and the coefficients expressing the columns of \(H\) give the two scalar matrices of the claimed sizes.
The scalar entries are central in the group ring, so the factorization survives multiplication by \(L,R\).
For the squarefree diagonal pivot only the \(p\)-block remains modulo \(p\), weighted by \(q/p\).

### Sizes in the constructions

For large even \(N\) every selected prime is odd and exceeds the fixed thresholds in C477 and C479.
In the central binomial coefficient each prime power contributes at most one to its prime's valuation.
Primes at most \(\sqrt N\) cost at most \(\sqrt N\log N\) in the logarithm, so \(\log q\ge N\log 2-\log(N+1)-\sqrt N\log N\ge N/2\).
For the largest selected prime \(P\), sum \(u\log 4\) over powers of two \(u<P\), using the divisibility of \(\binom{2u}{u}\) by every prime in \((u,2u]\).
Since \(\sum_{u}u<2P\), this gives \(P\ge N/(8\log 2)\).

C479 uses \(m=(p^{12})^{103}=p^{1236}\) and \(w=2m+(p^5-2)|E|\ge2m\).
The difference of two conjugate blocks doubles \(w\) and scalar restriction multiplies it by twelve.
Repetition and restriction of the outer coordinates in L102 retain the full width \(b_p=24w\lceil t/t_p\rceil\).
The target \(1-s\) has zero augmentation, so \(h\ge b_p/2\ge24p^{1236}\) for every \(W\).
The unit triangular minor in L102 admits integral elimination, and further changes compose in (1) by adjoining the extra identities.
The same lower bound holds for C480 since each term in its expansion of \(y\) uses that width and there is at least one term.

Indeed the relator matrix in [C465](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) has range in the kernel of the dense-range row \((a-1,b-1)\) and has an injective first entry, giving regular rank one.
With the group trace summed on the diagonal, the tensor range projection has trace \(1^l=1\), so \(S=V^*V\) has regular rank one in size \(d>1\).
Hence \(y\ne0\), while \(\varepsilon(W)=4I_2\) for the relator matrix gives \(\varepsilon(S)=16^l I_d=d^4 I_d\) and \(\varepsilon(y)=0\).
Both constructions thus admit \(c=24(8\log 2)^{-1236}\).
For C480's original last block, reduction of the augmented Schur complement modulo two is legitimate because every pivot and \(q\) are odd.
Its value \(-d^4 I_{dt}\) vanishes there since \(l\ge1\), giving nullity \(dt\).

In C478 the projection \((1-a)/2\) has trace \(1/2\) and augmentation zero.
Both left factors have the multiplier \(1-z_p\), so copying, restricting, scaling by \((2q/p)^{-1}\) and lifting preserve zero augmentation modulo \(p\).
All \(2r'_p\lceil t/m_p\rceil\) pivot columns at that prime consequently vanish modulo \(p\) for arbitrary \(W\).
In C477 the hole fraction is at most \(6p^5/D^2\le6p^{-195}\).
The retained points and \(\ell_p<p^{s+1}\) give \(r'_p\ge p^{10(s+20)}/(2\ell_p^2)>p^{8s+198}/2\) with \(s\ge100\).
This forces the largest block to grow.
The scalar in C478 uses finite group matrix units in a corner followed by denominator clearing, outside (1).

### Source coverage and limits

I found no missing substantive source input.
I used [R419](Yin_R_A0419_v1.md#finding), [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), [R421](Yin_R_A0421_v1.md#modular-factorizations) and [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss) for the underlying constructions at their recorded scopes.
An in-memory comparison using the initial selectors and excluding the appended decisions reproduced the four reviewed candidate hashes.
I checked the applications above directly, including the arithmetic from L102 and L103.
I did not re-audit the original external papers, the determinant estimates in those constructions or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0506_v1.md#decision-initial) | Fixed candidate and declared inputs at the inspected revision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0506_v1.md#statement) | All quantifiers, (1)–(3), sharpness, modular factorization and three applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0506_v1.md#argument) | Whole proof including (4)–(6), repeated and coupled pivots, prime powers, trace and size estimates. |
| [Finding](#finding) | [C479](../../claims/Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Binomial factorization and exact dimensions in (7) and (10) after restriction of scalars. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Rank and augmentation, dimensions in (2)–(3) and Schur complement in (4)–(5). |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Relator row, injective entry and augmentation used in C480. |
| [Finding](#finding) | [C477](../../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) | Affine dimension, hole fraction and width before any optional padding. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | Prime product, left multipliers, repeated widths and distinction from the scalar corner construction. |
| [Finding](#finding) | [L102](../../ledger/Yin_L_A0102_v1.md#a-triangular-choice-of-the-desired-output) | Binomial target, repetition, pivot sizes and integral triangular elimination. |
| [Finding](#finding) | [L103](../../ledger/Yin_L_A0103_v1.md#which-cost-would-suffice) | Dyadic binomial estimate applied at the largest prime. |
