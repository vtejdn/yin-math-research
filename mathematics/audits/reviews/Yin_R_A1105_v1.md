---
author: Yin
---
# Continuity of order measures under moving scalar parameters and ranks

## Finding

At 2026-12-21T20:24 UTC I found that the [argument of C1152 v1](../../claims/Yin_C_A1152_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1152_v1.md#statement), including the quantitative estimate and the converse for nets.
I checked Git blob 156728b8dc589fef08a0039b33b0452cb5dbed94 for Yin as a separate reviewing agent with no role in proof development or repair.
I received the fixed proposal, scope and applicable rules with access to the mathematical inputs, without proposer discussion or defense.
I formed my initial findings from the mathematics before consulting the assessment tables or earlier project reviews.
This finding concerns the continuity theorem alone and gives no Task completion judgment.

### Extension and passage to the limit

The greatest extension restricts correctly by composition of natural extensions over the algebraically closed base.
In an algebraic closure, invariance under scalar automorphisms fixes each reduced echelon basis of sublevel equations.
Translation of a member of a transcendence basis extends to the algebraic closure and moves that member even in positive characteristic.
Thus the equations descend to \(k\).
Inverting a nonzero polynomial value in the coordinate algebra leaves a nonzero finite type \(k\)-algebra with a \(k\)-point.
Consequently \(V_c\) lies in the sublevel at the rank of \(Y(c)\), and \(c\) satisfies the descended equations at the supremum over \(V_c\).
This proves (2).

Finite expansions on a \(k\)-basis of \(R\) respect addition and multiplication of representatives, so the ultralimit in (3) defines a competing rank.
For \(a\) strictly above that limit, (2) puts \(V_{c_i}\) in the \(k\)-sublevel at \(a\) on a set in the ultrafilter.
The same specialization argument forces each equation of that sublevel to vanish at \(c_i\) there, hence at \(c\).
Closedness gives \(V_c\) in the sublevel, proving the other inequality in (3).

In the limiting valued field, a finite limiting order permits inversion, and monic lifts have roots of orders bounded below along the ultrafilter.
The residue field contains the algebraically closed field \(L\) of coefficient classes, and the section construction of C1151 applies over \(L\).
At height \(T\), differences of limiting order at least \(T\) cost zero in rank by the scalar formula and subadditivity.
A common correction for finitely many negative orders tending to zero has limiting rank one and nonzero residue.
The product inequalities thus preserve matrix ranks on clearing denominators and the residue rank is unchanged.

### The lower bound for moving lifts

For (5), \(r_l\) extends \(r_L\), and transposition over the opposite ring converts the row comparison to the required column comparison.
The input space is contained in the output space, which also accommodates all required products.
At fixed \(\ell\) the finitely many multiplication errors have a common positive lower bound on their orders along the ultrafilter.
If nonzero vectors of coefficients could give orders bounded away from zero there, their classes would give a nonzero vector over \(L\) since the length \(q\) is fixed.
This would contradict independence in \(l\).
For fixed \(0<\epsilon<\min(c,T-s)\), cancellation of equal leading residues over \(l_i\) therefore gives a basis with strictly increasing orders below \(\epsilon\) on a set in the ultrafilter.
The output basis change and its inverse use coefficients of nonnegative order, preserving the error bound.

For output block \(j\), let \(V\) be the preceding kernel and \(C_j\) the block in these coordinates.
The multiplier has order \(\epsilon-\beta_{i,j}\ge0\).
On \(V\) the earlier blocks vanish, later blocks have order at least \(\epsilon+\beta_{i,j+1}-\beta_{i,j}\) when present, and errors have order at least \(c\).
For all sufficiently small \(\delta>0\) at this index the resulting image at height \(\epsilon+\delta\) is \(u_\epsilon C_j V\).
By C1151 (6) and (10) the difference quotient of \(F_{X_i}\) at \(\epsilon\) dominates the dimension of \(C_j V\) at \(r_{l_i}\).
Taking the right derivative here requires no uniform gap between basis orders.
These dimensions are the successive increments of C982, so averaging gives (6) with denominator \(q\).

The height identity weights this bound by \((T-s-\epsilon)/T\).
The basis changes preserve rank, so (3) applies to the original multiplication constants before any changes.
Taking the ultralimit and then decreasing \(\epsilon\) gives the claimed lower bound times \(h/q\).
The monomial count of C1150 works over \(L\) and gives \(h/q\to1\) as \(\ell\) increases.
At \(s=0,T/2\) the upper bounds by greatestness and triangularity now agree with (4) on the section.
Uniqueness in C1151 identifies the limiting rank at every height.
The height tests and the fixed total mass yield weak convergence by piecewise linear approximation with a constant tail, including possible mass at infinity.

### Uniformity and the converse

Every stack has at most \(mH_{\ell+d}+nH_\ell\) rows and \(nH_\ell\) columns, both bounded by \(N\).
Including \(1\) in \(U\) covers the identity rows.
After zero padding, each increment changes by at most \(2\Delta_{U,N}\), and the lower bound averages exactly \(H_{\ell+d}\) output increments.
Each distribution function differs from its own lower bound by a number in the same interval from zero to \(npd/(\ell+d+1)\), so this width enters (1) only once.
This also covers \(d=0\) and ties at threshold zero.
Taking \(\ell\) large before passing along the net gives 2, and integration up to any fixed height gives 3 by fixed-rank continuity.

The quantifier over \(Z\) permits any finite number of variables.
On a subnet violating 1, one coordinate per basis coefficient per matrix entry suffices for a single affine \(Z\).
The scalar profiles admit a converging subnet since the semivaluation conditions are closed under coordinatewise limits in the compact product.
Evaluation gives measures supported on zero and infinity.
The continuous test \((1-x)_+\) reads the separated ranks, contradicting the common weak limit forced by 3 and fixed-rank continuity.
For distinct scalar evaluations on \(k[y]\), each fixed matrix has its generic rank off finitely many values by minors, while \(y-a_i\) gives a discrepancy of one on the fixed space spanned by \(1,y\).

### Sources and limits

I checked the cited arguments at these uses and compared the applicable findings [R940](Yin_R_A0940_v1.md#finding), [R981](Yin_R_A0981_v1.md#finding), [R987](Yin_R_A0987_v1.md#finding), [R1095](Yin_R_A1095_v1.md#finding), [R1096](Yin_R_A1096_v1.md#finding), [R1101](Yin_R_A1101_v1.md#finding) and [R1103](Yin_R_A1103_v1.md#finding).
For the last four I reproduced the recorded hashes in memory by restoring the initial selections and omitting the later decisions, also reverting the clarification of finite \(a\) in C1151 (5), which is outside this use.
C1145 gives the tracial comparison, while the present proof uses no regular realization.
I reused the [Stacks inspection](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) of Theorem 10.34.1(1), item 00FW, and [R987's source checks](Yin_R_A0987_v1.md#source-coverage) for the field arguments and [Jiang and Li, Proposition 9.1](../literature/JL21/Yin_U002.md#jl21-u002) on field towers.
I accept these inputs at the indicated scopes without a new audit of the external proofs.
The local lower-set count proves the growth estimate independently of the issue in the Boij and Smith argument discussed in [R1103](Yin_R_A1103_v1.md#source-scope).
I found no outstanding mathematical or source issue affecting this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1152_v1.md#statement) | Fixed-rank continuity, equivalence for all nets and finite arities, uniform estimate (1) and the distinction from pointwise convergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1152_v1.md#argument) | Whole proof including (2)–(6), the varying bases, order of limits, uniform bounds, subnet argument and example. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural extensions, tower restriction, invariance and finite restriction on the opposite ring. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels over the ground field and algebraically closed extensions. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specialization preserving nonvanishing in (2) and (3). |
| [Finding](#finding) | [C1151](../../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Valued realizations, sections, half-height test and uniqueness, height identities, image dimensions, threshold bounds and endpoint masses. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Limiting field, monic root bound and rank localization by scalars of limiting order zero. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Image dimension on each preceding kernel as a rank increment on all modules. |
| [Finding](#finding) | [C1150](../../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Polynomial dimension ratios, total increments and width of the mass interval. |
| [Finding](#finding) | [C1145](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Earlier continuity for complex tracial ranks and the role of the regular realization there. |
