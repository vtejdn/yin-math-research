---
author: Yin
---

# Independent review of the kernel-projection cross-corner rank cost

Review time: 2026-12-01T22:11 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C157 v2 and read no D16, development discussion or proposing-agent explanation.
The fixed statement and complete argument were inspected and an initial mathematical judgment was formed before the candidate assessment was read.
The retained C157 v1 separator and joint-range interfaces were read at their actual scopes; they were not treated as an automatic review of the new construction.

## Inputs and scope

The target is the worktree revision of [C157 v2, Statement](../../claims/Yin_C_A0157_v2.md#statement) and [Argument](../../claims/Yin_C_A0157_v2.md#argument) inspected at the review time.
Coverage is the entire statement and argument, including equations (1)--(9), the original bounded witness, the projection-commuting denominator, exact ordinary ranks, total and external lower bounds, the compressed endpoint limitation and the retained rational-separator equivalence.
The exact declared C157 v1 dependency and the other necessary interfaces are bound below.
This is no proof of projection rationality, a universal lower bound for all projection witnesses, or completion of A0003.

## Direct construction and exact constructed-rank bounds

The complete stated result is mathematically supported under its hypotheses.
No unresolved mathematical gap was found.
The identities and exact rank formulas do not require \(D_G\) to be a division ring or \(G\) to be torsion-free.
The lower bounds additionally require \(0<p<1\) and their stated infinite-order or binomial-unit hypotheses.
They apply to the specified paired tuple on its symmetric marking.

### Rational primitives and the relative-inverse identities

Every \(x\in D_G\) has a finite expression using group-ring elements, ring operations and actual unit inverses.
The derivation rule, inverse rule and finite word telescoping produce the finite \(D\otimes_{\mathbb C}D\) primitives on a chosen generating marking.
They do not require all nonzero elements of \(D\) to be invertible.
The finite expression and marking impose no uniform bound of three on the tensor ranks.

For the actual relative inverse, the relations
\[
 zx=q,\qquad xp=0,\qquad qz=z
\]
hold with \(p\) the kernel projection even when \(x\) is not normal.
Therefore
\[
 z(\delta x)p=zx\otimes p-z\otimes xp=q\otimes p.
\]
Outer multiplication preserves the boundary label, giving (3).
It also puts each first factor in \(qU\) and each second factor in \(Up\).
Compression need not be injective, so the correct conclusion here is only \(\kappa_g\le k_g\).

The conjugate-linear flip satisfies
\(J\Psi_g=-\Psi_{g^{-1}}J\).
Since \(p,q\) are selfadjoint, applying it to (3) and subtracting the original identity gives
\[
 p\otimes q-q\otimes p
 =-\sum_{g\in S}\Psi_g(a_g+Ja_{g^{-1}}).
\]
Symmetry of \(S\) justifies the reindexing.
The left side is \(\delta p\).
The ungrouped formula is also correct: \(px^*=0\) and \(x^*z^*=q\) give
\[
 -z(\delta x)p-p(\delta x^*)z^*
 =-q\otimes p+p\otimes q.
\]
No derivative or rational formula for the relative inverse is invoked.
The cases \(p=0,1\) give the already rational trivial projections and cause no failure of the construction.

### The corner-preserving denominator and original operators

Minimal tensor decompositions can be taken inside \(qU\otimes_{\mathbb C}Up\), since the factor spaces of each tensor lie in those subspaces.
For each such factor pair,
\[
 ee^*\in qUq,\qquad f^*f\in pUp.
\]
Thus the positive affiliated sum defining \(c\) commutes with \(p,q\), and so does its bounded functional-calculus inverse square root.
It is a positive injective contraction and an affiliated unit.
The inequalities \(cee^*c\le1\) and \(cf^*fc\le1\) prove boundedness of \(ce\) and \(fc\), with the correct noncommutative orders.
Their adjoints also clear the factors of the flipped tensors.
The cutoff is not asserted to lie in \(D\).

The finite-rank identification has
\[
 [\rho_g,\Theta(v\otimes w)]
 =\Theta(vg\otimes w-v\otimes gw),\qquad
 \Theta(Jt)=\Theta(t)^*
\]
for the bounded factors obtained here.
Consequently
\[
 F=\sum_g[\rho_g,K_g]=cqP_epc.
\]
For \(0<p<1\), both \(cp\) and \(cq\) are nonzero positive bounded elements with supports \(p,q\).
The vector and functional in \(F=(cq)P_e(cp)\) are nonzero, so its ordinary complex rank is one.

Adjointing the first commutator sum gives
\[
 \sum_g[\rho_g,K_{g^{-1}}^*]=-F^*.
\]
Hence the paired tuple has sum \(F-F^*\).
Using \(p+q=1\) and commutation of \(c\) with these projections gives exactly
\[
 F-F^*=cP_e(pc)-(cp)P_ec.
\]
This is the original equation with \(s=t=c\), both bounded numerators \(cp=pc\), and
\(p=c^{-1}(cp)=(pc)c^{-1}\).
Also \(T_{g^{-1}}=T_g^*\).
No membership of \(p,z,c\) in \(D\) is used or inferred.

### Exact rank addition in the two opposite corners

Left and right multiplication by the affiliated unit \(c\) are injective complex-linear maps on the corresponding tensor factors.
They preserve algebraic tensor rank before the factors are placed in \(L^2(G)\).
After the factors are bounded, the finite-rank identification therefore gives
\(\operatorname{rank}_{\mathbb C}K_g=\kappa_g\).

The corner conditions and commutation of \(c\) with \(p\) give
\[
 K_g=qK_gp,\qquad K_{g^{-1}}^*=pK_{g^{-1}}^*q
\]
as bounded operators on \(L^2(G)\), where \(p,q\) act by left multiplication.
The first operator uses the \(pL^2(G)\) input and has range in \(qL^2(G)\).
The second uses the \(qL^2(G)\) input and has range in \(pL^2(G)\).
Inputs in the two subspaces can be varied independently and their output ranges are orthogonal.
Thus the ranks add exactly, rather than only satisfying an upper bound.

This remains true for a self-inverse group label: then the two summands are \(K_g\) and \(K_g^*\), still in opposite corners.
Inversion permutes the finite symmetric marking, so
\[
 \operatorname{rank}T_g=\kappa_g+\kappa_{g^{-1}},
 \qquad
 \sum_g\operatorname{rank}T_g=2\sum_g\kappa_g
 \le2\sum_g k_g.
\]
The equalities concern this tuple and marking.
They are not asserted for arbitrary other witnesses, homogeneous modifications or a subsequent nonsymmetric regrouping.

### Total and external lower bounds

For \(0<p<1\), \(q\otimes p\) is a nonzero complex elementary tensor.
A zero boundary list cannot represent it.
If the sum of the \(\kappa_g\) were one, there would be one nonzero simple primitive at one occupied label.

For an infinite-order label \(g\), every nonzero scalar affine polynomial in \(g\) is an affiliated unit.
Thus \(l,lg\) are independent for nonzero \(l\), and \(r,gr\) are independent for nonzero \(r\).
The boundary \(lg\otimes r-l\otimes gr\) has complex tensor rank two.
It cannot equal the rank-one tensor \(q\otimes p\).
This proves \(\sum_g\kappa_g\ge2\) under exactly the stated infinite-order assumption, and hence total paired rank at least four.
No such lower bound is asserted when that hypothesis fails.

For the external version, subgroup-labelled boundaries vanish after balancing over \(B=\mathbb C(h)\).
The tensor \(q\otimes_Bp\) remains nonzero and of rank one because \(B\) is a field and both vectors are nonzero in their indicated right and left \(B\)-spaces.
The product \(qp=0\) does not make this elementary tensor zero.

One external complex-rank-one primitive would have two-dimensional factor spaces over \(B\).
On the first side this follows from invertibility of every nonzero \(b_0+gb_1\); on the second it follows from the hypothesis for \(b_0+b_1g\).
Also \(g\notin H\) implies \(g\notin B\) by the canonical subgroup Fourier support.
The resulting balanced boundary has rank two, contradicting the rank-one left side.
Thus the external sum of complex tensor ranks is at least two.

The external set \(S\setminus H\) is invariant under inversion.
The exact paired rank formula consequently doubles that sum and gives the external lower bound four.
Arbitrary finite subgroup terms cannot change this argument.
This bound applies to the automatic paired construction, not to the minimum rank of all possible original witnesses for a projection.

### The compressed endpoint does not supply a unit

The balanced corner tensor has rank one, so the finite matrix rank inequality indeed gives \(a+b\le2k+1\).
Every first endpoint belongs to the right \(B\)-space \(qU\).
That space cannot contain \(1\) when \(p\ne0\), since left multiplication by \(p\) annihilates it.
The actual first and second factor spaces of the corner tensor are only \(qB\) and \(Bp\).

The earlier common-multiplier recovery uses an equation \(1=wd\), not merely \(q=wd\).
The latter does not make \(w\) a unit; the elementary factorization \(q=q\cdot1\) already shows why that inference is unavailable.
Thus replacing the rank-two uncompressed input by this corner loses the unit endpoint needed by that proof.
The improved numerical dimension inequality alone does not justify the proposed transfer to the earlier low-rank rationality argument.
No new nonmember configuration or global impossibility of other projection arguments is claimed.

### The exact retained separator and joint-space scopes

For the constructed rank-one \(F=(cq)P_e(cp)\), the closed spans of the left \(G\)-translates of its two ranges are
\[
 L^2(G)q,\qquad L^2(G)p,
\]
because the positive directions have right supports \(q,p\).
These translated spaces are distinct from the left-support corners used in the operator-rank calculation above.
A right-multiplication separator \(e\) must satisfy \(qe=0\) and \(pe=p\).
Therefore \(e=(q+p)e=p\).
Rational separation of this boundary is exactly rationality of the original kernel projection.

This is the precise application of the declared C157 v1 separator dependency.
Its complete-deletion equivalence is reused at its stated scope; the new construction supplies no independent rationality of the separator.
The ordinary rank one of \(F\) is not a rank-one bound on the tuple producing \(F\).

The C157 v1 joint-range construction and C137 auxiliary-vector equivalence concern a common witness space and matrix size.
For a group-ring scalar they give the retained small joint-space construction.
A general rational scalar instead has a finite affine realization of expression-dependent size.
The new argument provides no uniform three-term or three-external-rank bound for that realization.
The positive denominator preserves the ranks actually constructed and cannot be counted as a rank reduction.

The resulting method limitation is therefore supported exactly as stated: this cross-corner and adjoint procedure has the computed rank cost and loses the uncompressed unit endpoint.
A different construction or new rational separator information remains outside the result.
Neither the complete deletion problem nor A0003 is settled.

### Source and verification limits

All relative-inverse identities, tensor signs, denominator properties, ordinary rank equalities, lower-bound hypotheses and original-witness formulas were checked directly.
The exact C157 v1 separator, rank-one boundary and joint-space interfaces were read, along with the necessary C131, C135, C137 and low-rank recovery interfaces.
Their unrelated equivalences and external foundations were not newly re-audited.
No numerical evidence, formal verification or structural-check substitute for the mathematical findings is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C157 v2 statement](../../claims/Yin_C_A0157_v2.md#statement) | Entire actual kernel-projection witness, positive commuting denominator, exact ranks, conditional total and external lower bounds, and their stated limits. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C157 v2 argument](../../claims/Yin_C_A0157_v2.md#argument) | Whole argument and equations (1)--(9), original signs, minimal corner decompositions, operator corners, lower-bound scopes, endpoint limitation and separator comparison. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C157 v1 declared separator dependency](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Exact retained equivalence and its application to complementary translated ranges, where the only separator is p; no new rational separator is inferred. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C157 v1 positive rank-one boundary](../../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) | Retained positive-factor boundary and closed left-translation span determined by right supports, on the actual fixed marking. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C157 v1 joint-range construction](../../claims/Yin_C_A0157_v1.md#commutators-for-a-compression-of-the-kernel-projection) | The separate common witness-space size parameter and its group-ring-scalar case; it is not interpreted as a total external-rank bound. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C137 size interface](../../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) | Comparison with the retained matrix-size and auxiliary-vector equivalence, preserving its actual finite-dimensional parameter. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C131 v2 rational expressions](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Finite scalar ring-and-unit-inverse expressions and expression-dependent affine realizations; no bound of three is imported. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C131 v1 relative inverse scope](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | D lies in the regular closure, relative inverses and kernel projections lie there, and kernel-projection membership is the retained rationality obligation. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C131 original equation](../../claims/Yin_C_A0131_v1.md#statement) | Bounded fractions, actual affiliated-unit denominators and the sign of the original finite-rank equation. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C131 tensor interface](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Theta, adjoint flip, boundary signs and reconstruction of the displayed bounded finite-rank operators. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C135 positive denominator](../../claims/Yin_C_A0135_v1.md#transport-of-the-finite-rank-witnesses) | Actual positive affiliated cutoff and bounded-product reasoning, with the extra corner commutation verified in this review. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [Cyclic affine units](../../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions) | Infinite-order cyclic rational embedding and invertibility of every nonzero scalar affine polynomial, used only under its stated order hypothesis. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C189 endpoint interface](../../claims/Yin_C_A0189_v1.md#endpoint-spaces) | Ordinary tensor rank and the common-multiplier recovery step requiring the unit endpoint. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C193 v2 binomial scope](../../claims/Yin_C_A0193_v2.md#statement) | Both one-sided binomial-unit hypotheses and their original external-rank scope, without transferring a conclusion to the compressed corner. |
| [Direct construction and exact constructed-rank bounds](#direct-construction-and-exact-constructed-rank-bounds) | [C193 v2 common-multiplier step](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | The use of 1 in the endpoint space to obtain a unit, which is absent from the new corner tensor. |
