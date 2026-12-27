---
author: Yin
---

# Clearing the two ends of the kernel projection identity

## Finding

At 2026-12-27T09:13 UTC I independently reviewed for Yin the entire statement and argument of [C2056 v1](../../claims/Yin_C_A2056_v1.md#decision-initial), fixed at 2026-12-27T09:11 UTC.
I worked in an isolated agent context outside proof development, with no draft, development discussion, defense or earlier review of this claim.
I formed my assessment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs before checking the selected decisions and review coverage of the dependencies.

The proof is correct, including the entrywise criterion (3) and its examples.
For two infinite quotient subgroups the two orders of multiplication can be handled together even if no restriction is imposed on their common products.
The intersection assumption and the Fourier cover remain essential hypotheses of the argument.

### The original support and the fiber expressions

Include \(Z\), all the \(J_i\), the coset representatives and the matrix labels in the countable subgroup.
The regular copies on right cosets preserve the kernel projection coefficients at the identity input and the summed trace.
The smaller quotient embeds in \(Q\) with the same \(B_i\) and their products, so both \(I_{ab}\) and the rectangle tests are unchanged.
A formal lift maps forward since the target inverts the same denominators.

Adjunction inverts the union of supports.
A right and a left coset meeting at \(q\) have intersection \((B_i\cap qB_jq^{-1})q\), finite except when (1) allows the whole \(B_i\).
The central Fourier formula in C2052 applies separately to each entry by bounded convergence of the polynomial approximants to the kernel projections.
For \(q\notin\pi(\operatorname{supp}P_{ab})\), all central Fourier coefficients of \(w\mapsto P(w)_{ab,q}\) vanish.
Completeness and countability give the asserted entrywise inclusions on one conull set, also when the dual is a singleton.

For the restriction to \(B_i\), compression gives bounded operators and finite intersections give a polynomial correction for overlaps.
Multiplication by \(A_w^*\) on the right leaves only polynomial output, since the other terms of \(P(w)A_w^*=0\) can cancel this output only on the finite overlaps of cosets from different groups or at finitely many points.
The invariant rational complement in C2049 gives the finite \(Y_i\)-coset coordinates, so the restricted row map is Laurent.
With the notation of C2052 (8), extending a row in its kernel by zero and taking adjoints gives a column in \(\ker A_w\).
Consequently \((d-v)(I-M_iM_i^\dagger)=0\), while \(vM_iM_i^\dagger=bM_i^\dagger\).
The generic minor and Gram formulas give rational entries, including the zero inverse at rank zero.
This recovers the bounded restriction without a product exclusion.
When \(i\notin I_{ab}\), that entry has finite support and its formal representative equals the polynomial by linear injectivity.
Moving it to \(D\) gives (4), so a mixed term can occur only in \(E_{ab}\).

### Formal linear relations and mixed terms

Conjugating a fraction by a lifted group element puts each two-sided translate in the form of a fraction on a conjugate lattice times a right translation.
For conjugators with images \(s,t\), apply (1) to \(s^{-1}t\).
In the exceptional case the lifts differ on the right by a member of \(J_i\), preserving the lifted field.
Otherwise the intersection of the quotient lattices is finite and hence trivial.
The denominators of the conjugate fields are inverted by conjugation.
Thus the linear injectivity proof of C2050 applies after merging equal fields and absorbing scalar terms.
It gives injectivity on \(\mathcal W\).
In particular \(F-F^*\) belongs entrywise to this space and evaluates to \(P(w)-P(w)^*=0\), so \(F=F^*\).

Fix \(a,b\) and a pair \((i,j)\in E_{ab}\setminus D_{ab}\).
Write \(K=B_i\cap B_j\) and \(B=(F_iF_j)_{ab}\).
For \(x\in B_i,y\in B_j\), inserting \(u_e\) and \(u_e^{-1}\) into the two factors moves the input pair \((xe^{-1},ey)\) to \((x,y)\).
These are all representations of \(xy\), once each for \(e\in K\).
Associativity preserves the product phase, so the averaged tensor has Fourier array
\[
             T'(x,y)=\frac{B_{xy}}{|K|\alpha(x,y)} .
\]
Here \(B_{xy}\) denotes the evaluated coefficient and \(\alpha\) the twisted multiplication factor.
The factors are bounded and the convolution has only finitely many contributing pairs at each label.

In the original evaluated equation all terms outside the mixed products have support on finitely many points or single subgroup cosets, including the individual squares since \(L_i\) is a ring.
For \(xy\in B_s v\) with \(s\ne i\), fixing \(y\) leaves at most \(\lvert B_i\cap B_s\rvert\) possible \(x\).
For \(s=i\) one needs \(y\in B_j\cap B_i v\), a finite set.
For \(xy\in v B_s\) the bounds use \(\lvert B_j\cap B_s\rvert\) at fixed \(x\) when \(s\ne j\), and \(x\in B_i\cap v B_j\) otherwise.
If the finite rank array lacked strip support, the two array facts in C2052 would therefore give an infinite nonzero rectangle avoiding all these exceptions.
Every product in it would require cancellation by a different pair of \(E_{ab}\), contradicting \((i,j)\notin D_{ab}\).

On each finite span of bounded factors the Fourier coordinates span the dual by linear injectivity.
Their pairs separate algebraic tensors.
Truncating to the finitely many rows and then the finitely many columns on the complementary rows thus preserves the averaged tensor itself.
Each piece has a polynomial factor, giving \(B\in\mathcal W\) formally.
Using the original equation for each pair avoids imposing a support condition on the rewritten terms.

### The two multipliers and descent

The conjugation action on \(Y_i\) factors through \(J_i/H_i\).
The orbit product of the common denominator is nonzero in the Laurent domain, is divisible by that denominator and commutes with the subgroup representatives.
It clears every entry on either side and is a unit of \(S_w\).
For \(\Delta=(F^2-F)_{ab}\), the preceding reduction leaves only the pairs in \(D_{ab}\) outside \(\mathcal W\).
In \(p_{i_0}\Delta p_{j_0}\) each such product has its first or last factor cleared by (3).
The other multiplier preserves \(\mathcal W\) by polynomial multiplication.
The result evaluates to zero, hence vanishes formally by linear injectivity.
Multiplying by the two inverses on their respective sides gives \(\Delta=0\).
No multiplier is needed for an empty \(D_{ab}\), and no uniform choice across entries or characters is required.

With just two infinite quotient subgroups, every pair in \(E_{ab}\) meets the first of their indices at one end.
More generally, a common incident index works at both ends, with independent choices on separate blocks.
Adjunction gives \(I_{cb}=I_{bc}\).
For row unions of size at most two sharing an index, clearing the other index on each side when present leaves only the equal pair, excluded from \(E_{ab}\).
Disjoint unions among three indices force one side to have size at most one, so one multiplier suffices or \(E_{ab}\) is empty.
Six distinct ordered pairs on three indices cannot be covered by one row and one column.

The original \(F\) still has entries in \(V_w\) and evaluates to the full kernel projection almost everywhere.
This is the full-measure hypothesis of C2050 (3), giving the summed integer trace and the asserted linear form of both the projection and its formal selfadjoint lift.
Finite quotient subgroups contribute only polynomial terms, and the empty list also satisfies this argument.
The argument assumes a Fourier cover and does not settle [A0001](../../tasks/Yin_T_A0001_v1.md#contract) for unrestricted matrices and groups.

### Sources and limits

I checked [R2019](Yin_R_A2019_v1.md#finding), [R2017](Yin_R_A2017_v1.md#finding) and [R2016](Yin_R_A2016_v1.md#finding) at the unchanged uses below.
C2052 now credits Ramsey's theorem for the thinning step proved there.
I found no missing source at the reviewed interfaces and relied on the prior checks of the underlying external inputs without a new audit of their proofs.
C2055 gives a comparison for two abelian groups under additional hypotheses.
Neither its one-row bound nor its projection theorem enters the deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2056_v1.md#statement) | Both cover orientations, (1)–(3), the summed trace, projection and formal lift, the two-group case and the longer-list tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2056_v1.md#argument) | Whole proof including (4)–(6), the entrywise reductions, formal cancellation, descent and all examples. |
| [Finding](#finding) | [C2052](../../claims/Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Saturation and recovery through (8) without the product exclusion, both array facts, (9)–(10), truncation and the conjugate lattice argument. |
| [Finding](#finding) | [C2050](../../claims/Yin_C_A2050_v1.md#decision-reviewed-character-descent) | Twisted algebras and evaluation, orbit products, linear injectivity and descent under the full-measure form of (3). |
| [Finding](#finding) | [C2049](../../claims/Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Normal lattices with invariant free complements and the central orbit products in the subgroup algebras. |
| [Finding](#finding) | [C2055](../../claims/Yin_C_A2055_v1.md#statement) | Comparison only with the extra assumptions in the two-abelian-group case and the separate density estimate. |
