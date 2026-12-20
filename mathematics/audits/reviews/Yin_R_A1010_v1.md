---
author: Yin
---

# Total order of matrix rank loss at the finite points and infinity

## Finding

At 2026-12-20T22:40 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1051_v1.md#statement) and [argument](../../claims/Yin_C_A1051_v1.md#argument) of C1051 v1 [registered at 2026-12-20T22:37 UTC](../../claims/Yin_C_A1051_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human requirements, and access to its mathematical inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I saw no development dialogue, defense or earlier review of this claim.
I checked the argument and the needed parts of its dependencies before comparing the independent findings cited below.
In particular I first checked the local calculation in C1050 while its decision was open and then verified the same calculation at its reviewed decision.

**Mathematical finding.**
The proof establishes (1)–(5), sharpness on the line and both consequences under their stated hypotheses.
I found no unresolved step.
The contribution at infinity is that of the chosen polynomial matrix and nonnegative integer degree bound \(d\).
The result makes no assertion of invariance of this contribution under a change of presentation.
The denominator hypothesis is used only for the conclusion about discrete multiplicities and finite support.
This review concerns the curve estimate alone and leaves Task completion outside its scope.

### Scalar restriction and the local orders

Write \(F=\operatorname{Frac}(A)\).
After inverting the nonzero elements of \(K[t]\), multiplication by any nonzero element of the resulting domain is an injective endomorphism of an \(s\)-dimensional \(K(t)\)-space.
It is surjective, so the localization is \(F\).
In the chosen basis the row matrices satisfy \(M(ab)=M(a)M(b)\) because the \(i\)-th row of the product expands \((b_i a)b\).
The scalar blocks commute with the diagonal copies of \(E\).
Consequently this expansion preserves multiplication in its original order, direct sums and triangular forms up to permutations.
It sends the unit to \(I_s\), so division of ranks by \(s\) gives a normalized Sylvester rank on \(E\otimes_K F\).
The hypotheses on \(E\) and its full center \(K\) are those of C1023, which gives the generic rank \(sg\) of \(Y\) over \(E\otimes_K K(t)\) even for inseparable \(F/K(t)\).
The same reasoning applies to a finite residue field extension with divisor \(b_{\mathfrak p}=[\kappa(\mathfrak p):K]\).
These divisors scale real ranks in every characteristic.

Every maximal ideal \(\mathfrak p\) is nonzero.
For \(0\ne a_0\in\mathfrak p\), the determinant of \(M(a_0)\) is nonzero by the field calculation.
Applying the adjugate identity to the coordinate row of the unit gives a multiple of \(a_0\) equal to that determinant in \(A\).
It follows that \(\kappa(\mathfrak p)\) is a quotient of a finite-dimensional \(K\)-algebra, since \(A\) is free of finite rank over \(K[t]\).
For a monic \(f\) of positive degree \(a\), the product basis first expands in \(A\) and then modulo \(f\), giving precisely \(Y_f\) on the \(as\)-dimensional algebra \(A/fA\).
Its local factors are \(A_{\mathfrak p}/fA_{\mathfrak p}\) for the maximal ideals containing \(f\).
The valuation criterion gives \(fA_{\mathfrak p}=\mathfrak p^{e_{\mathfrak p}}A_{\mathfrak p}\), retaining arbitrary multiplicity.

In C1038 separability of \(L=\kappa(\mathfrak p)\) over \(K\) gives compatible sections through the successive square-zero kernels.
A uniformizer generates each graded piece by its corresponding power, giving \(L[u]/(u^e)\) over \(K\) at level \(e\).
Thus changing to the local product basis gives \(as=\sum_{\mathfrak p\mid f} b_{\mathfrak p} e_{\mathfrak p}\).
For an expansion with coefficients \(X_i\) the row block from power \(i\) to power \(j\) is \(X_{j-i}\), with negative coefficients zero.
Reversing the \(e\) power indices on both sides gives block \(X_{i-j}\) of \(T_e\), preserving the order and dimensions inside every block.
The scalar change of basis and these separate permutations work for rectangular matrices.
The local rank over \(E\) is therefore \(b_{\mathfrak p} e\,r_{\mathfrak p,e}(X)\), independently of the adapted basis.
Additivity gives (4), and the same calculation applies to a single quotient at any positive level \(n\).

By the local embedding of C1038, \(F\) embeds over \(K\) into \(L((u))\).
The coefficients of the image of \(X\) lie in the \(L\)-span of its finitely many original \(E\)-coefficients.
Thus C1046 at \(E\otimes_K L\) gives the limit on the tensor subring, where C1023 identifies its restriction to \(E\otimes_K F\) with the generic rank.
In the notation of C1050 the increments \(d_{\mathfrak p,i}\) increase to \(g\).
In summing \(g-d_{\mathfrak p,i}=\sum_{j\ge i}h_{\mathfrak p,j}\) for \(1\le i\le n\), each nonnegative term occurs \(\min(n,j)\) times.
This proves (1) by monotone convergence, initially in the extended reals.
At infinity, \(t\mapsto 1/v\) transports the unique rank and \(v^d\) is a unit over \(K(v)\).
Restriction from \(K((v))\) therefore gives the same rank \(sg\) by C1023.
C1046 makes every increment of the truncated rank at most \(sg\), giving a nonnegative nondecreasing sequence in (2) starting from zero at level zero.

### Simultaneous interpolation

Let \(P\) denote the row matrix of multiplication by \(Y\) from \(U_{N-d}\) to \(U_N\) on the respective input and output coordinates, with scalars extended to \(E\).
Let \(B\) denote the direct sum multiplication at the finite quotient and at infinity.
Write \(J\) for the map on the smaller input space in the claim and \(H\) for the map on the output space.
The last \(l\) coefficients in degree below \(N=a+l\) are exactly those read in reverse at infinity by \(H\).
If they vanish, the remaining polynomial has degree below \(a\), so its residue modulo \(f\) determines it.
The dimensions agree and \(H\) is invertible, also after extension to \(E\).

The identity in the row convention is \(JB=PH\).
At the finite quotient this is reduction of a product.
At infinity the exponents satisfy \((N-d-1)+d=N-1\), and \(\deg(hY)\le N-1\) for every input of degree below \(N-d\).
All reversals are polynomials since \(N>d\), even when \(l>N-d\).
The product inequality gives \(r_E(B)\ge r_E(JB)=r_E(P)\) without a surjectivity requirement on \(J\).

For C1028, (3), take the base \(K\), extension \(K(t)\), coefficient ring \(E\) and the unique normalized extension of \(r_E\).
A nonconstant algebraic Laurent series would yield a nonzero algebraic series of positive order by inversion or subtraction of its constant term.
Distinct powers then have distinct orders, which precludes a polynomial relation over \(K\).
Hence even the algebraic part of \(K(t)\) over \(K\) is trivial.
The space \(U_{N-d}\) is nonzero and \(U_N\) contains it and all its products by the scalar monomials through degree \(d\).
The row restriction in C1028 is exactly \(P\), so \(r_E(P)\ge(N-d)sg\).
The same reversal of power indices as above gives rank \(r_E(T_l(Y^\vee))\) for the block at infinity.
Subtracting the direct sum rank from \(Nsg=(as+ls)g\) and using (4) now gives (5) with the stated sign and constant.

For a fixed finite set of points, raising the product of the selected monic polynomials to the \(m\)-th power makes every required valuation at least \(m\), including when several points lie over the same base prime.
Increasing \(l\) simultaneously ensures \(N>d\) eventually.
Dropping all extra nonnegative terms first allows passage to the limit for the fixed set, with one common contribution at infinity.
The supremum over finite sets gives (3) and finiteness of both kinds of limits.
The case \(d=0\) or \(g=0\) forces every loss to vanish.
For \(t^d\) in the usual basis the truncated rank before normalization is \(\max(0,n-d)\) at zero and \(n\) at every other finite point.
The reversed polynomial is the unit.
This gives equality, also for \(d=0\).

Each level \(n\) contributes at most \(dsg\) after multiplication of its loss by \(n b_{\mathfrak p}\), proving the convergence estimate.
Writing \(q_n=b_{\mathfrak p} n r_{\mathfrak p,n}(X)\) and \(q_0=0\) gives \(b_{\mathfrak p}h_{\mathfrak p,j}=q_{j+1}-2q_j+q_{j-1}\).
By the local calculation for (4) these second differences lie in the same lattice as the ranks over \(E\).
Each positive coefficient contributes at least \(j/D\) to (3), bounding both the number of such pairs and every occurring order by \(D d s g\).

### Source coverage

I compared the uses of field uniqueness, the filtered finite restriction, the local section, the terminal increments and the local loss identity with [R982](Yin_R_A0982_v1.md#finding), [R987](Yin_R_A0987_v1.md#finding), [R997](Yin_R_A0997_v1.md#finding), [R1005](Yin_R_A1005_v1.md#finding) and [R1009](Yin_R_A1009_v1.md#finding) respectively.
Only the specified local calculation of C1050 is needed for the estimate.
I checked [The26b, Lemmas 53.2 and 53.6, pp. 125–126](../../literature/pdf/The26b--algebra-20261002.pdf#page=125), Tags 00J6 and 00JB, including the reduction to Lemmas 53.3–53.5.
They apply to the commutative finite-dimensional algebra \(A/fA\).
I accept the valuation, formal smoothness, graded ring and intersection results at their recorded scopes.
I found no outstanding source issue at these uses and did not re-audit the underlying external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1051_v1.md#statement) | Monotonicity and finiteness of both limits, the simultaneous bound, all matrix sizes, field hypotheses, sharpness and both consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1051_v1.md#argument) | Whole proof including both scalar restrictions, rank normalizations, the two reversals, interpolation, common limits and discrete bounds. |
| [Finding](#finding) | [C1050](../../claims/Yin_C_A1050_v1.md#statement) | The coefficient and curve hypotheses, generic and local ranks and the multiplicities in (2). |
| [Finding](#finding) | [C1050 local losses](../../claims/Yin_C_A1050_v1.md#recovering-all-matrix-values) | Terminal increments and the tail identity at each maximal ideal. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Existence and uniqueness of normalized ranks under all field extensions and restrictions used here. |
| [Finding](#finding) | [C1046](../../claims/Yin_C_A1046_v1.md#statement) | Power truncations and their increasing rank differences at finite points and infinity. |
| [Finding](#finding) | [C1046 Laurent argument](../../claims/Yin_C_A1046_v1.md#arbitrary-ground-field) | Relative algebraic closedness used for the rational function extension. |
| [Finding](#finding) | [The26b products](../literature/The26b/readme.md#yin-on-artinian-products) | Finite product of localizations of the quotient by a monic polynomial of positive degree. |
| [Finding](#finding) | [The26b valuations](../literature/The26b/Yin_U001.md#local-valuation-interface) | Discrete valuation rings at nonzero maximal ideals. |
| [Finding](#finding) | [The26b parameters](../literature/The26b/readme.md#yin-on-regular-parameters) | Formal smoothness of the separable residue field, graded pieces and injection into the completion. |
| [Finding](#finding) | [C1038](../../claims/Yin_C_A1038_v1.md#regular-parameters) | Compatible truncated polynomial descriptions over the original center and the local series embedding. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) | Equation (3) for the stated two polynomial spaces and right multiplication of rows over the coefficient ring. |
