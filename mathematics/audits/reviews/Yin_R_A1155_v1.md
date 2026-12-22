---
author: Yin
---
# Independent review of integral substitutions in the frame test

## Finding

At 2026-12-22T02:40 UTC I reviewed the [C1204 v1 proposal](../../claims/Yin_C_A1204_v1.md#decision-initial) for Yin at Git blob `c22aac2619aa30653c6c104f0a02c2bc83cc4782`.
I worked in an isolated agent context and took no part in development or repair.
I formed my initial findings from the statement, argument, input locators and relevant mathematics before consulting assessments or prior reviews.
I received no development discussion, author defense or prior verdict.

The proof establishes the equivalence with soficity when the first factor is fixed and the strict quantitative obstruction (2)–(3) for unrestricted substitutions.
The obstruction uses a positive invertible matrix on a group satisfying the determinant bound on every finite power.
It concerns the requirement on all tests and leaves [direct-product permanence](../../tasks/Yin_T_A0008_v2.md#original-question) undecided.
This finding gives no Task completion verdict.

### Recovering the finite table

The energy is positive whenever \(v_i\ne0\), since vanishing would put \(v_i=B^*w_i\) in \(\ker B\).
In (4) the lower right block tests \(M_bM_b^*-I\) and the upper right block tests \(M_tM_b^*-M_a\).
The triples \(1b=b\) therefore control every required label.
The squared row lengths are integers, so \(\sum_i(l_i-1)^2=o(d)\) bounds both the number of exceptional rows and their total squared length by \(o(d)\).
For the remaining rows, every collision in a column gives an off-diagonal squared norm one even with signs.
Keeping one row per occupied column and completing the permutation thus changes squared norm by \(o(d)\) before normalization.

In the normalized trace norm the error in replacing \(M_tM_b^*\) by \(S_tS_b^*\) is bounded by
\[
 \|M_t-S_t\|_{2,d}\|M_b\|_{2,d}
     +\|S_t\|_{2,d}\|M_b-S_b\|_{2,d}=o(1).
\]
The two unchanged factors have bounded normalized \(L^2\) norm.
Together with (4) this makes \(S_tS_b^*-S_a\) small in normalized trace norm.
Its operator norm is at most two, so its normalized squared \(L^2\) norm tends to zero as well.
Integrality converts this to agreement on all but \(o(d)\) columns.
For expanded words, each good prefix of monomials sends a site to one site by a permutation.
Pulling back the exceptional sets along these finitely many permutations also works for adjoints, whose discrepancies have the same squared norm.
No operator norm bound on \(M_b\) is needed.

The Gram trace bound uses the identity coefficient \(d'_i\) of each diagonal entry and rectangular trace cyclicity.
For \(o(d)\) exceptional columns the loss with \(d'_i\le L\) is at most \(o(d)L\log L\) for fixed \(L>1\).
The remaining loss divided by \(d\) is bounded by \(O(1)\sup_{u>L}(\log u)/u\), since \(e'_i\ge1\) on every nonzero column.
Taking \(L\) large proves the required one-sided estimate, including when some substituted columns vanish.

### Fixing the first factor

For sofic \(H\), distinct second labels are separated on almost all sites by testing their differences and the intermediate products.
The unchanged first labels separate the remaining distinct group elements there.
This preserves the coefficient norms and the tightness identity on good sites, with bounded exceptional contributions from the fixed finite sums of monomials.

Conversely the two orders of multiplication by each generator force the second labels into the center outside a vanishing union of exceptional sets.
Here finite generation of \(G\) suffices even if its center has infinite rank.
In each model a finite quotient separating the nonidentity signed labels makes the fiber action free for every such label.
A site fixed with label \(+1\) then accounts for its whole fiber of fixed points.

The product blocks have zero cost because \(B=I\) and \(V=W\) throughout.
In the extra block the two original energies are \(6,2\) and both weights are two.
At a good site the squared length of \(2+S_h\) on that column is at least one, and is nine at a fixed site with label \(+1\).
The two energies are therefore at least two each, with the first at least ten on the latter sites.
The original cost \(2\log 3\) bounds the limiting upper fixed fraction by \(\log 3/\log 5\).
For a finite table one can first take the product over its nonidentity elements, then a common fixed power, and only then choose the input errors small enough.
This order handles tests with unrelated substitutions and dimensions.
For trivial \(H\) the identity action suffices.

### Optimality and the uniform obstruction

In the product blocks \(CC^*=NI_2\), and in the scalar block each element of \(E\) occurs \(N\) times in the square of its sum.
Consequently \(P=T/N\) is a projection.
Its diagonal identity coefficients are \(2/N\) or \(1/N\), strictly between zero and one for \(r\ge2\).
Thus both spectral values occur and each original frame column is nonzero.
The two halves in (5) are \(N(N+1)P\) and \(N(N+1)(I-P)\), and \(B^*W=V\).
The first half has weight \(c\,\mathrm t(P)\), so the ratio \(\Phi/(2c)\) is exactly \(\mathrm t(P)\log(N+1)\).
This is the summed logarithm and attains [C1203, (2)](../../claims/Yin_C_A1203_v1.md#two-finite-lists-of-columns) with its stated integral columns.

Writing \(T'=\sigma(T)\), the leading corner of \(T'(T')^*\) is \(4I+(N-2)\sigma(U)\sigma(U)^*\).
The two halves of \(V'\) therefore give the coefficient \(2(N+1)^2(N-2)>0\) in front of the error in (4).
This uses only the first block row of \(T'\).
The inverse laws and \(t=ab\) restore both orthogonality identities for \(U\) on good columns.
The unchanged diagonal entries and spectral identities then restore the product block weights and energy ratios there.

For the group of C696, restriction to each coordinate kills \(E\) in every sofic image.
Residual finiteness of \(\{\pm1\}\times(Q/S)^s\) permits simultaneous finite separation of the projected labels for each model, also when \(s=0\).
The regular action on that quotient preserves the fraction of sites fixed with trivial projected label.
Asymptotic multiplication and the bi-invariant Hamming metric make the zero limits of moved fractions a normal subgroup along a common convergent subsequence.
For each fixed quotient table all its nonidentity differences have a common positive lower bound on eventual movement.
The Cartesian power argument of C580 supplies a sofic quotient, so positive limiting movement of any \(x\in E\) is impossible.

Intersecting the good sets for the finite table of \(E\) now gives a homomorphism at each such site into \(S^s\) with positive signs.
The elements killed by two in \(\mathbb Z[1/2]/2\mathbb Z\) are the two classes of integers.
Thus the kernel has size \(k\ge2^{r-s}\), and the \(N/k\) distinct image elements with coefficient \(k\) give squared norm \(Nk\).
The second half contributes zero also for \(k=N\), when its column vanishes.
The excess on the scalar block at each good site is \((N+1)^2 N(k-1)\log((N+1)^2)\), at least the endpoint in (2).

For each fixed list, failure of (3) allows arbitrarily late choices with excess below \(\delta\).
The finite sum of product block losses can be made smaller than the reciprocal list index before enlarging the list.
The scalar block has its own uniform Gram bound because it has fixed size and its tightness error is bounded by the total error.
Hence the additional discarded sites from the quotient argument cost \(o(1)\) per site even as the list grows.
The resulting lower limit contradicts the strict inequality in (2).
The proof needs no assertion at equality in (2).

### Evidence and source scope

I checked the cited arguments and the applicable independent findings of [R1154](Yin_R_A1154_v1.md#finding), [R647](Yin_R_A0647_v1.md#finding), [R525](Yin_R_A0525_v1.md#finding) and [R528](Yin_R_A0528_v1.md#finding).
For C1203, C696 and C580 I recovered the reviewed proposal hashes by restoring the initial selectors and omitting later decisions in memory.
I reuse their coverage at the interfaces below, including the construction of the single group with the common kernel and simultaneous bounds.
I did not repeat the underlying group construction or audit its external proofs.

The proposal invokes the decomposition of finitely generated abelian groups without a source locator.
I accept [Hungerford, Algebra, Theorem II.2.1, printed p. 76](../../literature/pdf/Hun74.pdf#page=102) using the [edition record](../literature/Hun74/readme.md#yin-edition) and [direct source check in R526](Yin_R_A0526_v1.md#finding).
The signed central labels generate a finitely generated abelian subgroup in each finite model.
Keeping its finite summands and reducing the free coordinates modulo a sufficiently large integer separates the required finite list.
This citation should accompany adoption.
I did not re-audit the book proof.
I found no unresolved mathematical input or further substantive source omission at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A1204_v1.md#decision-initial) | Fixed proposal with both conclusions and all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1204_v1.md#statement) | All substitution quantifiers, fixed-factor equivalence, optimality and strict range of the obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1204_v1.md#argument) | Whole proof including both fiber actions, exceptional columns, the spectral blocks and the choice of one finite test. |
| [Finding](#finding) | [C1203](../../claims/Yin_C_A1203_v1.md#statement) | Formula (2), its summed trace normalization and attainment by the two lists in (5). |
| [Finding](#finding) | [C696](../../claims/Yin_C_A0696_v1.md#decision-reviewed-hyperlinear-family) | Single nonhalting example, central dyadic kernel, residual finiteness of the quotient and the determinant bound on each finite power. |
| [Finding](#finding) | [C580](../../claims/Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Normal subgroup of zero limiting movement and Cartesian amplification for finite quotient tables. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76, for finite separation in the signed central label subgroup. |
