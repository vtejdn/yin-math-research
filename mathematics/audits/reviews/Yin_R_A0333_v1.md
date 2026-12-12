---
author: Yin
---

# Independent review of finite quotient components and cyclic coefficients

## Whole finding

At 2026-12-12T18:20 UTC a separate agent outside proof development reviewed for Yin the [candidate dated 2026-12-12T18:18](../../claims/Yin_C_A0382_v8.md#decision-quotient-components).
The reviewer received the fixed worktree version and the assignment to check the whole argument, without drafts, development dialogue, author defenses or prior verdicts on this version.
The reviewer formed the initial findings from the statement, proof and mathematical inputs before consulting the earlier reviews of the two input arguments.
No repair was supplied.

The proof establishes (1), including its equality case, and both applications (2) and (3) at the stated scopes.
I found no unresolved mathematical gap.

### Affiliated components

In the left coset representation the summand for \(N\) reduces each \(x_s\in U(N)\), and multiplication by \(s\) carries this summand to the one for \(sN\) with the same coordinates.
Thus the first column of \(s x_s\) has exactly the required entry in row \(s\) and zeros elsewhere.
For an affiliated difference \(y\) with zero first column, left multiplication by \((1+yy^*)^{-1/2}\) preserves the zero column in the matrix ring.
Polar decomposition bounds the product by one through the scalar function \(t/\sqrt{1+t^2}\) on \(t\ge0\).
The resulting bounded operator annihilates \(\delta_e\), hence every right translate, and the multiplier has an affiliated inverse.
This proves uniqueness and recovery in (4) without evaluating an arbitrary unbounded operator at \(\delta_e\).

Refining \(sN_n\) by cosets of \(N_m\) for \(m\ge n\) gives the same expansion by uniqueness.
The same check inside a subgroup \(J\) uses the injection of \(J/(J\cap N_n)\) into \(K/N_n\).
For a term from \(U(A_i)d_i\), moving \(d_i\) past a coefficient in \(U(A_i\cap N_n)\) conjugates that coefficient into \(U(N_n)\) by normality.
Thus the union of the indicated cosets selects the entire sum, even when individual terms do not lie in \(U(J)\).
All selections act diagonally at a common finer level.

### Descent through finite unions

For a single nonempty level, \(X_{i,n}=B_n y_n\) since \(A_iN_n\) is a subgroup and \(y_n\) lies in \(J\).
Multiplication on the right by \(y_n^{-1}\) carries the selected components into \(U(B_n)\).
The common multiplier \(h=(1+xx^*)^{-1/2}\) therefore belongs to every \(\mathcal N(B_n)\), and \(hx\) is bounded in every \(\mathcal N(B_n)y_n\).
An empty level kills \(x\) directly.
Even if all levels are nonempty but their intersection is empty, the vector of \(hx\) vanishes, and separation followed by affiliated inversion gives \(x=0\).
Otherwise any \(y\in F_i\) identifies the intersection with \(By\) for the finite subgroup \(B=\bigcap_n B_n\).
The vectors of \(h\) and \(hx\) now have finite support in \(B\) and \(By\), respectively.
Separation identifies both operators with the corresponding finite sums.
Injectivity makes multiplication by \(h\) bijective on \(\mathbb CB\), giving \(h^{-1}\in\mathbb CB\) and \(x\in\mathbb CB y\).

For the induction, at every finer level \(m\ge n\), removing \(X_{l,n}\) removes all of \(X_{l,m}\).
The surviving components are in the other families, and nesting gives the coarser selections too.
Induction thus places all \(h_n\) in one space spanned by the finite set \(E\), allowing overlaps and empty families.
On each basis element, \(P_{l,n}\) is the membership indicator of \(X_{l,n}\), so all these actions stabilize simultaneously on \(E\).
For later \(m\ge n\), nestedness makes \(P_{l,n}-P_{l,m}\) idempotent.
Its image contains \(h_m-h_n\), while its kernel contains the same difference by stabilization.
This proves eventual equality and leaves a remainder fixed at every level of the last family.
The argument requires no continuity of an expectation or limiting projection.
Under the additional closure hypothesis, normality gives \(F_i=J\cap A_i d_i\), placing each basis element back in the intersection in (1).

### Congruence and support checks

For two putative exponents \(k,k'\) in (5), multiplying the first congruence by the inverse of the second on the right cancels \(d^{-1}\).
Thus \(t\) commutes modulo every \(3^n\) with \(b^{k-k'}\), and for \(k\ne k'\) integer entries imply commutation with \(E_{12}\).
The two equal diagonal entries \(\lambda\) satisfy \(\lambda^2 t_{33}=1\), and reduction modulo three forces both diagonal values to be one.
For \(D=t-I\), direct multiplication gives \(D^2=9c'z'E_{12}\) and \(D^3=0\).
This verifies the binomial formula for every integer exponent.
For a nonzero \(q\) among \(c',z'\), the congruence implies \(3^n\mid 3q(j_n-j'_n)\).
Hence the exponent difference tends to zero modulo every fixed power of three, and so does its binomial coefficient of order two since two is a unit modulo these powers.
This would force \(3(k-k')=0\), a contradiction.

For \(t_i\in H\) and \(d_i\notin H\), even one point of \(H\) in all the translated levels would put \(d_i\) in \(\bigcap_n HN_n=H\).
The terms indexed by \(I_0\) already lie in \(U(H)\), and all other terms contribute at most one possible label each.
The trivial subgroup gives precisely the labels of \(a\) in \(H\).
The count allows zero coefficients, cancellation and repeated labels.
For \(i\in I_0\), substitution of \(t_i=b^j\) in an actually defined rational expression preserves its denominator units by conjugation, also for the identity generator.
Multiplication by \(d_i\in H\) then preserves \(\mathbb C(b)\).

In (3), \(vE_{21}v^{-1}\equiv E_{21}\pmod 3\) excludes every corresponding conjugate generator from \(H\).
The entry test for \(\langle u\rangle\) passes to all its conjugates by normality of the kernels.
Thus any support label outside \(H\cap\operatorname{supp}a\) lies in one of the actual translates \(v\langle u\rangle w\), giving the asserted product bound also for empty outer supports.
The cyclic shift has Haar spectral measure, so \(1-u\) is an affiliated unit.
The [three specified labels](../../claims/Yin_C_A0382_v7.md#statement) are allowed independently of the intersection of their generated subgroup with \(H\).
The [bounded case](../../claims/Yin_C_A0382_v3.md#statement) and [two-label case](../../claims/Yin_C_A0382_v6.md#statement) both give the conditional group-ring conclusion under restrictions removed in (3).
It gives no general extraction of unbounded Fourier coefficients, unrestricted division-closure descent or resolution of the original matrix-rank problem.

### Sources and dependencies

I checked the actual subgroup and finite-index constructions back to the [coset representations](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors).
The earlier findings [on finite index](Yin_R_A0322_v1.md#whole-finding) and [on subgroup inclusion](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) apply to these unchanged interfaces only.
Right cosets give copies of the subgroup regular action, so this inclusion preserves spectral projections, supports and actual inverses, independently of any division-ring assumption.
The [earlier centralizer calculation](../../claims/Yin_C_A0382_v1.md#an-actual-arithmetic-rational-coefficient-family) agrees with the direct calculation above.

For source completeness I checked the retained [AP18 Theorem 7.2.8 inspection](../literature/Miy26/Yin_U004.md#miy26-u004), the [MSY23 Section 5.1 foundations](../literature/MSY23/Yin_U004.md#msy23-u004) and [Lin93 Section 2](../literature/Lin93/Yin_U001.md#routine-lemmas-and-induction).
These support the closed affiliated operations, finite matrix amplification, polar calculus and subgroup coset independence at the finite tracial scope used here.
Lin93 Lemma 2.1 concerns the generated crossed product, while surjectivity of the component expansion here follows from the first-column check.
I found no unresolved source issue for these uses.
I relied on the recorded source inspections without a new audit of the original foundational proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0382_v8.md#statement) | All hypotheses and conclusions of (1) through (3), including equality, rationality, support sets and cardinalities. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0382_v8.md#argument) | Complete affiliated decomposition, selection and stabilization proof, congruence separation, cyclic applications and limits. |
| [Whole finding](#whole-finding) | [Finite-index representation](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Left coset representation, affiliated matrix inclusion and first summand only. |
| [Whole finding](#whole-finding) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Actual regular inclusions, affiliated operations, spectral supports and units. |
