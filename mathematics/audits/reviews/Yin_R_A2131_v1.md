---
author: Yin
---

# Finite equations for the inverse and the height of the coefficients

## Finding

At 2026-12-27T23:26 UTC I independently reviewed the full [C2162 v1 statement and argument](../../claims/Yin_C_A2162_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I had no development discussion or previous verdict on C2162.

The proof establishes the equivalence with (7), the representation (2) when solvable, and both transfers under the hypotheses of part 2.
The additional index bound on \(K\) gives (4).
The geometric example satisfies the graph assumptions.
Membership of the individual inverse in the measure closure remains an essential premise of the estimates, so this is a partial result for A0006.

### Detection of a coordinate

The evaluation at the identity of a bounded column is faithful by the group trace.
On the \(m\)-fold product group the trace Hilbert space of columns with row indices in the Cartesian product is the Hilbert tensor product of the original column spaces.
Applying \(P^{\otimes m}\) to the alternating column gives \(\gamma-z\) times the alternating tensor of the basis vectors, since every other summand repeats a vector.
The latter tensor is nonzero by applying the ordered product of the dual basis functionals on their finite span.
If the span is zero there are no coordinates to estimate.

For the horizontal block \(U\), the kernel of its adjoint is the intersection of the kernels from the individual slots.
Their projections commute, with product \(P^{\otimes m}\).
Thus for \(X_z=[U,w(z)]\) the closed range increases strictly from that of \(U\) exactly when \(z\ne\gamma\).
In particular \(\operatorname{rk}X_\gamma=\operatorname{rk}U\).
A nontrivial finitely generated subgroup of the product of locally indicable groups has a nontrivial finitely generated projection, hence maps onto \(\mathbb Z\).
At index \(q\le j^m\) the matrix on coset coordinates has rank \(q\) times the original rank, since each diagonal trace at a coset representative equals that at the identity by right translation.
Complex rank integrality on the subgroup therefore gives a rank increase of at least \(1/q\).

Put \(\delta=\|X_z-X_\gamma\|\) for \(z\ne\gamma\).
The input spectral space of \(|X_z|\) above \(\delta\) meets \(\ker X_\gamma\) trivially, so its trace is at most \(\operatorname{rk}X_\gamma\).
Consequently \(b_{X_z}(\delta)\ge j^{-m}\).
As \(z\to\gamma\), the positive logarithmic part stays bounded by the local norm bound and the negative part grows by at least \(j^{-m}\log(1/\delta)\) for \(\delta<1\).
This gives divergence with zero omitted.

The entries of \(X_z\) use the finitely many original integer coefficient slots as scalar parameters and the group labels in separate slots of \(H^m\) as marked letters.
At fixed sizes and list length the alternating sum has bounded length, so only finitely many templates occur.
C1271 (2) applies with index bound \(j^m\).
After fixing the integer parameters, identically zero specializations contribute nothing and each specialization nonzero at \(\gamma\) contributes a locally bounded term.
Thus some nonzero specialized polynomial vanishes at \(\gamma\).
The uniform degree and the bound on each integer substituted give the asserted polynomial height bound.

### From the inverse to the finite system and back

In C2161 (5)–(8) the cuts use the first coloring, the translated projections have small pairwise products by the third graph assumption, and the second assumption limits the surviving cosets.
All three arguments precede the commutative Gram calculation.
The estimate \(h\le s\) follows since each distinct coset \(a_iH\) contains an occupied label.
This yields \(DA^{-1}=JZ'\) under the membership condition, and hence (6).
Conversely \(PJZ'=0\) gives \(JZ'=DD^\dagger JZ'\), and \(LJZ'=I_k\) gives \(A D^\dagger JZ'=I_k\).
The injective square matrix has full range support by equality of the two support traces, so this recovers its affiliated inverse.
Every label \(x\) used by \(J\) satisfies \(HxK\subseteq\Omega\).
Bounded truncations on both subgroups and continuity in measure put this inverse in the required closure.

For a column of unknowns, stack the finitely many entries over \(U_K\) into \(Y\) and clear on the right by the unit \((I+Y^*Y)^{-1/2}\).
The cleared products are bounded and supported in their respective double cosets, which therefore separate.
For each fixed \(g\) write \(f_a=Pv_a\) and denote the cleared right factors by \(y_a^0\).
At \((h,k')\) the Fourier array of the cleared tensor is
\[
  \sum_a\sum_{\ell\in L_g}
       \widehat f_a(h\ell^{-1})\,\widehat {y_a^0}(g^{-1}\ell g k'),
\]
where \(a\) ranges over the column list.
These are precisely the decompositions of \(hgk'\) in the convolution of the factors with \(g\) between them.
There is no normalization factor since the tensor uses the sum over \(L_g\).
On each finite span the coordinate evaluations have zero common kernel and therefore span its dual.
This proves the tensor test in both directions after cancellation of the clearing unit.

The first factors are the projected single-label columns \(P(v_a\ell)\).
Expansion in a basis gives scalar coefficients multiplying \((g^{-1}\ell^{-1}g)k_x\) on the left of the unknowns.
Together with the independent cosets for \(LJ\) this gives exactly (7), with the identity coset retained even if absent from \(LJ\).
There are at most \(kh(1+(h-1)b)\) input coordinates and at most \(e\) terms per coordinate before basis expansion.
The basis sizes, equation counts and term counts are consequently bounded as asserted.
Empty coset lists and zero spans contribute no such terms.

For the homogeneous system \(JZ'=Du\) and \(Au=0\) force \(JZ'=0\).
Disjoint \(xK\) in each block force \(Z'=0\) after the same clearing.
A nonzero kernel projection of \(C\) would supply a nonzero kernel column.
For \(X=D,C\) the inverse \((X^*X)^{-1}X^*\) thus uses an invertible Gram matrix.
The finitely generated support subgroup preserves injectivity by right coset decomposition, and the scalar Gram inversions there remain valid in the actual subgroup algebra of affiliated operators.
This checks both division closures and \(Z'=C^\dagger E\) when solvable.

### Integral realization and the logarithm

The splitting preserves \(|D|_1=|A|_1\).
The primitive minimal polynomial divides the specialized integral polynomial over the integers up to content, so its leading coefficient is bounded by the original height.
Its roots satisfy the same elementary root bound, giving height at most \(B^{O(1)}\) by expansion in bounded degree.
The roots are distinct in characteristic zero.
The squared Vandermonde determinant is a nonzero symmetric integral polynomial in these roots, hence a nonzero rational with denominator bounded by a fixed power of the leading coefficient.
This bounds the inverse evaluation matrix by \(B^{O(1)}\) via cofactors, and the forward matrix has the same type of bound.

Tensoring the separate rational companion representations uses bounded dimension.
Simultaneous evaluation splits the matrix into the direct sum \(F\) of all root choices, including the actual \(C\) even if some variables are algebraically dependent.
The empty tensor product gives the scalar space.
The product of the boundedly many rational denominators is at most \(B^{O(1)}\), which also bounds the coefficient sum after clearing.
For \(C_0=SFT\) including the clearing scalar in a multiplier, the multipliers are invertible with \(\|S\|\|T\|\le B^{c_0}\) on increasing \(c_0\).
The strict count for \(C_0\) above \(B^{c_0}t\) is at most that for \(F\) above \(t\).
Subtracting from the equal ranks gives \(b_{C_0}(B^{c_0}t)\ge b_F(t)\ge b_C(t)\) with summed traces, including atoms and singular extra blocks.

Truncating each relative inverse in (2) at \(1/u\) leaves norm at most \(\|J\|/u^2\) for the product and changes it by rank at most \(b_D(u)+b_C(u)\).
Use \(c\ge\max(1,\|J\|)\), bounded by the input count, and let \(u\downarrow t\) in the strict upper count of the inverse above \(c/u^2\).
Reciprocity gives the closed upper endpoint on the left of (3).
Integration for \(0<t<1\) gives
\[
 I_A\le 2I_D+2I_{C_0}+k\log c+2\operatorname{rk}(C_0)c_0\log B .
\]
Here \(t^2/c\) covers \((0,1/c)\), and \(B^{c_0}t\) adds at most \(c_0\log B\) of logarithmic length above one.
The positive logarithmic parts are \(O(\log B)\) by the coefficient sums and sizes.
C1271 (3) therefore bounds \(I_D\) by \(O(\log B)\) and does the same for \(I_{C_0}\) under the index bound on \(K\).
For general \(K\), zero padding preserves the positive laws and the input budget is bounded at fixed \(k,|A|_1,b,e,j\) since \(s\) can be taken at most \(|A|_1\).
This proves the two stated transfers separately.

### Geometry and source scope

Elements of a finite subgroup occupy distinct cosets of a locally indicable subgroup because their pairwise quotients have finite order.
Thus \(e=j\) suffices once the intersections are finite.
In the geometric case both orbit quasiconvexities are assumed directly.
The coloring argument of C2161 applies to the finitely many translates and separately to each conjugate pair.
Malnormality gives bounded overlap of neighborhoods of distinct translates of \(Ho\).
The closest-pair estimate then fixes a ball near which every joining geodesic passes.
For a common neighbor \(zK\), two points of \(zKo\) are within the fixed representative displacement bound of the respective translates.
Slim quadrilaterals and quasiconvexity bring \(zKo\) into a uniformly enlarged ball.
Free action makes these orbits disjoint, so bounded valence bounds their number.
No cyclicity is used in this application.

I found the direct source coverage sufficient.
I checked the selected decisions against the relevant parts of [R2130](Yin_R_A2130_v1.md#finding), [R1222](Yin_R_A1222_v1.md#finding), [R1940](Yin_R_A1940_v1.md#finding), [R2019](Yin_R_A2019_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding) and [R1830](Yin_R_A1830_v1.md#finding).
I accept complex rank integrality from JZLA20, arXiv:1810.12135v4, Corollary 6.2, at the scope of the cited source inspection.
I checked its hypotheses and use here without repeating the original source proof or the full proofs behind the accepted dependency decisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2162 v1 statement](../../claims/Yin_C_A2162_v1.md#statement) | All three parts, graph and intersection assumptions, quantitative dependencies, measure membership and geometric case. |
| [Finding](#finding) | [C2162 v1 argument](../../claims/Yin_C_A2162_v1.md#argument) | Whole proof including (5)–(7), coordinate heights, the integral realization, the positive counts and both logarithmic transfers. |
| [Finding](#finding) | [C2161 v1](../../claims/Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Separation before the abelian step, first coset equation, closure under subgroup multiplication, truncation and the geometric neighbor bound. |
| [Finding](#finding) | [C1271 v1](../../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Complex estimate (2) on product groups, index scaling and (3) for integral rectangles of bounded support size. |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 for complex matrix ranks on the locally indicable subgroup of the product. |
| [Finding](#finding) | [C1973 v1](../../claims/Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Separation of distinct double cosets after bounded clearing. |
| [Finding](#finding) | [C2052 v1](../../claims/Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Untwisted version of (9)–(10) with the full intersection sum and injectivity of Fourier arrays on finite tensors. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Affiliated image identities and rational Gram inverses for injective rectangles on the support subgroups. |
| [Finding](#finding) | [C1867 v1](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Strict counts under bounded multipliers and rank perturbations, including rectangular corners. |
