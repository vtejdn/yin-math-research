---
author: Yin
---

# Algebraic extension of coefficients and the ranks of idempotents

## Finding

At 2026-12-20T08:20 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0904_v1.md#statement) and [argument](../../claims/Yin_C_A0904_v1.md#argument) of [C904 v1 as registered at 2026-12-20T08:16 UTC](../../claims/Yin_C_A0904_v1.md#decision-initial).
I was an isolated Codex reviewer and took no part in developing the proof.
I received the candidate, its necessary inputs, the applicable requirements and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings without proposer discussion, defenses or prior conclusions on C904.
I then compared the relevant dependency checks in [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks), [R751](Yin_R_A0751_v1.md#finding), [R856](Yin_R_A0856_v1.md#finding), [R859](Yin_R_A0859_v1.md#finding) and [R860](Yin_R_A0860_v1.md#finding).

The argument proves the full statement.
The hypothesis on injectivity over \(F\) at every power remains in force in (3) and (4).
Finiteness of \(B_F(G)\) supplies (1) by the exponential bound on \(d_F(G^j)\).
This review concerns the stated coefficient extensions and leaves the broader Task open.

### Length and Fourier support

The subgroup inclusions preserve ranks by the [right coset decomposition](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Thus one infinite denominator would force an infinite lower limit in (1).
For a finite subgroup \(H\), its average lies over \(F\) and has trace \(1/|H|\), so \(|H|\mid d_F(G)\).
In C412 a finitely generated subgroup of the finite conjugacy subgroup has center of finite index \(s\).
For torsion generators the determinant over the center's group algebra has finite image and sends each central \(z\) to \(z^s\).
The finitely generated center is therefore finite, giving local finiteness of the torsion subgroup.
The order bound makes it finite, and every finite normal subgroup lies in it.

C399 v4, (8) at the identity, applies with the initial ring \(FJ\).
The [finite equations for a relative inverse](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) use adjoints in this ring, so each projection trace over \(S\) is a difference of two nullities over \(FJ\).
Each nonzero scalar projection thus has trace at least \(1/d_F(J)\).
Splitting off minimal principal right ideals gives the length bound for \(S\).
The assumed injection and a basis of \(K\) give \(A_S\simeq S_S^l\) before any rank comparison.

The chain \(b^nA\) consists of right \(S\)-submodules.
Since \(b=b^*\), the ambient \(b^\dagger\) commutes with \(b\), and \((b^\dagger)^n b^{n+1}=b\) for \(n\ge1\).
Thus \(s(b)=bc\in A\) precedes \(b^\dagger=s(b)c\in A\), including \(b=0\).
Adjoint stability now gives \(a^\dagger=b^\dagger a^*\).
Minimality and \(KJ\subseteq A\) give \(R_K(J)\subseteq A\), while \(S,K\subseteq R_K(J)\) give the reverse inclusion.
Finite length bounds all chains of right ideals in this regular ring and permits the same splitting into simple summands.
Orthogonal nonzero projections give an internal direct sum of nonzero right \(S\)-submodules, hence \(b_K(J)\le l d_F(J)\).

For fixed \(K\), the added term \((\log_2 l)/j^2\) tends to zero.
I checked the contrapositive in C902 with this same \(K\) on every power.
Keeping the old coordinates makes each diagonal map injective, and averaging over \(T\) on the extra coordinates alone retains every old coset component.
A nonzero component outside \(T^m\) gives a nonconstant character section on a positive measure set.
Discarding sections exceptional for any of the finitely many null patterns allows the [C799 pattern bound and unconditional estimate](../../claims/Yin_C_A0799_v1.md#statement) to apply.
The resulting scalar projections force lower quadratic coefficient at least one even after the fixed shift \(m\).
Thus only \(T^j\) remains.
Associativity identifies \(A\otimes_K\mathbb C\) with \(S\otimes_F\mathbb C\) compatibly with multiplication.
The group elements of \(T^j\) are independent on the trace vector, so a central projection outside their \(K\)-span would violate this injection.

### Two rank calculations

Each central block identity is a projection by [the support argument](../../claims/Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers).
Indeed it commutes with its range projection and the products in the two orders give the two elements.
For a matrix over \(\mathbb C[T^j]\) the tracial rank equals ordinary regular representation rank divided by \(|T|^j\), with no division by the matrix size.
For an idempotent this is the sum of the identity coefficients on the diagonal, since the finite matrix is diagonalizable with spectrum contained in \(\{0,1\}\).
In particular \(t_e\in\mathbb Q\subseteq F\), so the coefficient becomes \(t_e I_l\) under restriction and stays \(t_e\) under any embedding fixing \(F\).

Both substitutions extend multiplicatively on the tensor product since they agree on \(F\) with the corresponding copy of \(S\) and their scalar images commute with that copy.
If \(eA\simeq M_h(D)\), the matrix units identify the \(h\) diagonal image modules in the ambient affiliated columns in pairs.
Their algebraic direct sum is the image of the transformed \(e\), since distinct diagonal units annihilate one another.
Consequently their dimensions are \(l t_e/h\) and \(t_e/h\), respectively, compared with \(t_e/h\) originally.
This uses no adjoints of the substituted entries and assigns no operator trace to an arbitrary unbounded idempotent.
A rectangular matrix of division ring rank \(r\) on this block contributes \(r\) such summands by invertible elimination, which both maps preserve.
Summing across blocks gives both formulas, including zero ranks.

### Denominators and powers

Restriction takes matrices over \(KJ\) to matrices over \(FJ\).
Hence \(\Lambda_F(J)\subseteq\Lambda_K(J)\subseteq (l d_F(J))^{-1}\mathbb Z\).
The groups contain one, so the intermediate group has a finite least denominator satisfying exactly (2).
For each fixed \(K\), taking roots removes \(l\) in the limit.
The product argument of C903 puts \(1/(d_u d_v)\) in the rank group at \(u+v\) by distributing tensor products of signed sums, where \(d_j=d_K(G^j)\).
Thus \(d_j\ge d_u^{\lfloor j/u\rfloor}\), which makes the limit the supremum and yields \(d_j\le B_F(G)^j\) uniformly in \(K\).

At each fixed \(j\) the finite extensions are directed by compositum, and adjoining conjugates keeps each finite list in a conjugation-stable finite extension.
The operations generating the actual regular closure and each rank combination use finite lists.
The attained maximum of the bounded denominators is divisible by each of them, since a common extension with a maximizing field can have no larger denominator.
This proves the asserted union formulas, (3) by inclusion and the uniform bound, and injectivity by tensor associativity.
For each \(m\), keep one maximizing field on \(G^m\) for every \(n\).
The product argument gives \(d_k(G^m)^n\mid d_K(G^{mn})\), and (2) gives (4) with a single factor \([K:F]\).
The choice may depend on \(m\).

### Sources

I found the evidence adequate for these uses.
I checked [AP18, Theorem 9.1.2 and Remark 9.1.3, p. 140](../../literature/pdf/AP18.pdf#page=146) for the trace expectation realizing the subgroup Fourier projection in C902.
I used [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and generation of the actual closure.
The [KLS17 terminology](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup) and [Wedderburn–Artin description](../literature/Hun74/readme.md#density-and-simple-artinian-rings) agree with the locally proved subgroup and simple block arguments.
I relied on the indicated source checks at their recorded scopes without a new full audit of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0904_v1.md#statement) | All hypotheses and conclusions, including every power, both substitutions on all rectangular matrices and (1)–(4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0904_v1.md#argument) | Whole argument from finite length through support, trace and block ranks to the directed union and fixed degree in (4). |
| [Finding](#finding) | [C903](../../claims/Yin_C_A0903_v1.md#denominators-on-powers) | Rank groups and rate formula (3) for arbitrary conjugation-stable coefficient fields. |
| [Finding](#finding) | [C903 products](../../claims/Yin_C_A0903_v1.md#reusing-the-last-coordinates) | Products on independent coordinates, denominator divisibility and supremum argument. |
| [Finding](#finding) | [C902](../../claims/Yin_C_A0902_v1.md#statement) | Central support at every power from the lower limit for scalar orthogonal projections. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Largest finite normal subgroup under bounded finite subgroup orders. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Subgroup inclusions, (8) for the coefficient ring, rank groups, splitting and finite length. |
| [Finding](#finding) | [C899](../../claims/Yin_C_A0899_v1.md#algebraic-extension-and-actual-inverses) | Equal dimensions of equivalent idempotents and elimination within each matrix block. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support identities, matrix regularity and generation by finite expressions. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 on tracial conditional expectations for C902. |
