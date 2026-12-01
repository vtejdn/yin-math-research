---
author: Yin
---

# Independent review of the subgroup-division-ring finite-coset criterion

Review time: 2026-12-01T21:26 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C373 v3 and read no D11, development discussion or proposing-agent explanation.
The fixed statement and complete argument were inspected and an initial mathematical judgment was formed before the candidate assessment was read.
Earlier independent inspections of v1 and v2 were available, but their cyclic flatness conclusion was not transferred to the new subgroup setting.

## Inputs and scope

The target is the worktree revision of [C373 v3, Statement](../../claims/Yin_C_A0373_v3.md#statement) and [Argument](../../claims/Yin_C_A0373_v3.md#argument) inspected at the review time.
Coverage is the entire statement and argument, including equations (1)--(14), actual subgroup embeddings, both noncommutative cutoffs, inverse balancing, the particular tensor injection, the converse and exact label scope, the free-group nonflatness example, the original finite-rank interface, the square-integrable limitation and the non-subgroup denominator control.
Exact dependency and comparison interfaces are bound below.
This finding does not review unrestricted A0003 or establish general division-closure descent.

## Exact one-sided criterion over the actual subgroup division ring

The complete stated result is mathematically supported under its hypotheses.
No unresolved mathematical gap was found.
The hypothesis is the specified actual division closure \(D_H\subset U_H\) being a division ring.
Both the inverse-balancing step and the converse use that precise closure; an arbitrary abstract skew field containing the group algebra would not supply those arguments.
No Ore property or flatness of \(U_H/D_H\) over the group ring is assumed.

### Actual containment and noncommutative induced embeddings

Canonical subgroup inclusion preserves spectral supports and reflects affiliated invertibility.
The proof that \(D_H\subset D_G\) is correctly one-sided: \(D_G\cap U_H\) contains \(\mathbb CH\) and is closed under the required actual inverses in \(U_H\).
Minimality of \(D_H\) gives the inclusion, without proving a general descent equality.

Right-coset representatives make \(R\) free as a left \(A\)-module.
The multiplication map \(U_H\otimes_A R\to U\) is balanced and right \(R\)-linear.
For a finite relation on distinct right cosets, the common left cutoff is
\[
 q=(1+\sum_\nu f_\nu f_\nu^*)^{-1/2}.
\]
It is bounded, has zero kernel and is an affiliated unit.
The finite row with entries \(f_\nu\) and its polar decomposition give bounded \(qf_\nu\), with norm at most one; equivalently the positive inequalities displayed in (5) give this conclusion.
The order \(f_\nu f_\nu^*\) is the correct one for this left cutoff.
It need not belong to \(D\).

After multiplication by \(q\), the relation is a finite bounded sum on mutually orthogonal right-coset subspaces.
Every coefficient vanishes, and cancellation of \(q\) proves injectivity for the original unbounded coefficients.
The right cutoff for left-coset expressions instead uses \(\sum f_\nu^*f_\nu\), making \(f_\nu q_{\mathrm r}\) bounded.
The mirror injection is therefore also valid, with no normality or amenability premise.

Restriction to \(D\)-coefficients identifies \(P=D\otimes_A R\) with \(X_D\).
The multiplication map \(P\hookrightarrow U\) is left \(D\)-linear as well as right \(R\)-linear.
That particular left \(D\)-linearity is essential to the later injection.
These are finite algebraic expressions, not completions or unqualified support assertions about unbounded operators.

### The quotient and the extension of balancing

The subspace \(D\subset U_H\) is a right \(D\)-submodule.
Hence \(V=U_H/D\) has the stated right \(D\)-action and is a right vector space over the division ring.
No ring structure on the quotient is needed.
Left freeness of \(R\) over \(A\) preserves the short exact sequence of right \(A\)-modules, giving
\[
 N=X/X_D\cong V\otimes_A R.
\]
This exactness uses \(R\), not flatness of \(V\).

For (8), let \(S\) be the set of elements of \(D\) satisfying the balancing relation (9) for every \(v,w\).
It contains \(A\), is closed under sums and products, and contains the identity.
If \(d\in S\) is an actual unit, its inverse belongs to \(D\).
Substituting \(vd^{-1}\) and \(d^{-1}w\) in (9) gives
\[
 v\otimes_A d^{-1}w=vd^{-1}\otimes_A w,
\]
which is precisely the required inverse-balancing relation.
No coefficient is commuted through either tensor leg.
Thus \(S\) is an inverse-closed subring of \(U_H\) containing \(A\), and the defining minimality of the actual division closure implies \(S=D\).
This supplies the inverse map to the natural quotient
\[
 V\otimes_A U\longrightarrow V\otimes_D U.
\]
The claimed isomorphism follows without an Ore fraction expression.

### Identification and injectivity of the particular target map

Associativity and the right \(D\)-action on \(V\) give
\[
 V\otimes_D(D\otimes_A R)\cong V\otimes_A R=N.
\]
Similarly \(N\otimes_R U\cong V\otimes_A U\cong V\otimes_D U\).
On \(v\otimes_A r\), the canonical map \(n\mapsto n\otimes1\) becomes \(v\otimes_D r\).
This is exactly \(V\otimes_D-\) applied to the actual left \(D\)-linear inclusion \(P\hookrightarrow U\).

A right vector space over a division ring is free, so its tensor product preserves an injection of left \(D\)-modules.
Equivalently the inclusion splits as left \(D\)-vector spaces.
This proves (11) for its actual source and target.
It neither states nor requires that \(N\) preserve arbitrary injections of left \(R\)-modules.

### The forward complex-tensor argument and its mirror

Right \(R\)-invariance of \(X\) puts the whole boundary representation in \(X\otimes_{\mathbb C}U\).
The first complex quotient gives \([u]\otimes1=0\), since \(1\in X\).
Over \(\mathbb C\), with \(1\ne0\), this forces \(u\in X\).
The identity is then an equality in the embedded smaller complex tensor product.

The first rational quotient and subsequent \(R\)-balancing are now defined on that equality.
Every boundary vanishes, and \([1]=0\) leaves \([u]\otimes_R1=0\).
The specific injection just checked yields \(u\in X_D\subset D_G\).
The argument covers arbitrary finite tensor length and places no condition on the second legs beyond actual affiliation.

The proof does not use injectivity of \(X\otimes_RU\to U\otimes_RU\).
An unrestricted certificate with first legs outside \(X\) cannot be moved into the smaller complex tensor product merely from \(u\in X\).

The actual division closure is adjoint closed because \(A\) is and adjoints preserve actual inverses.
The conjugate-linear flip sends \(\delta u\) to \(-\delta(u^*)\) and each boundary to the negative inverse-label boundary with factors \(r_j^*,l_j^*\).
The signs cancel.
A finite left-coset expression becomes a finite right-coset expression after adjoint.
Applying the proved theorem to \(u^*\), and taking adjoints again, gives the stated mirror conclusion.

### The converse, freely chosen labels and prescribed markings

The elements \(d\in D\) admitting (12) form an inverse-closed subring of \(U_H\) containing \(A\).
For a group element \(h\in H\), the boundary is \(\Psi_h(1,1)\); constants contribute zero.
The derivation rule preserves first and second primitive factors in \(D\) under multiplication.
The inverse rule uses actual inverses in \(D\) on the two outer sides and again preserves those factors.
Every operation preserves a finite list.
Minimality of \(D\) therefore establishes (12) for every \(d\), without an Ore formula.

For a summand \(dg\), the identity
\[
 \delta(dg)=(\delta d)g+d\,\delta g
\]
changes only the second primitive factors of (12) to \(q_\nu g\), and adds \(\Psi_g(d,1)\).
Thus every finite sum in \(X_D\) has a finite identity with all first primitive factors in \(D\) itself, when the finite set of labels is allowed to be selected.

Both telescoping identities in (13) have the correct multiplication order.
Their intermediate tensors cancel directly.
On a prescribed finite generating set of \(G\), the resulting first factors acquire right group translates, so they remain in the right \(R\)-module \(X_D\).
They need not remain in \(D\).
Each of the finitely many labels has a finite word, so the resulting list is finite, but its length and individual ranks need not be preserved.
The assertion about a prescribed finite generating set is conditional on such a marking; the underlying group statement otherwise allows arbitrary discrete groups.

Common outer denominators for the finite affiliated identity yield bounded original finite-rank witnesses by the established tensor interface.
No assertion is made that those chosen denominators lie in the subgroup algebra.
This proves the exact normalized-tensor criterion at the stated label scopes, and adjoints give the mirrored converse.

### The free-group nonflatness calculation

For \(H=F(a,b)\), the accepted free-group case of Lin93 supplies the actual division ring \(D_H\).
The spectral projection of \(a\) onto an upper semicircle is a selfadjoint idempotent of trace one half.
It lies in \(U_H\) but not in \(D_H\), because a division ring has no idempotents other than zero and one.
Thus \(v=p+D_H\) is a nonzero vector in \(V\).

The map (14) is a left \(A\)-module map: its entries multiply the two inputs on the right.
Its injectivity follows from the actual free Cayley tree.
A nonzero finite edge chain has a leaf in its occupied forest, where one nonzero coefficient cannot cancel.
The retained free-pair lemma applies at weights one; its separate matrix-face hypotheses are not used here.
It also shows that \(a-1\) and \(b-1\) have no nonzero common left multiple, giving the asserted failure of the left Ore requirement.

Tensoring this left-module injection with the right \(A\)-module \(V\) gives the displayed map \(V^2\to V\).
The vector
\[
 \bigl(v,-v(a-1)(b-1)^{-1}\bigr)
\]
is nonzero, and its image is zero in exactly that order.
Both inverses are actual elements of \(D_H\).
Hence \(V\) is not flat as a right \(A\)-module.
Adjoints give the left-side failure.
When \(G=H\), the induced quotient is \(N=V\), so general \(R\)-flatness of \(N\) is false as well.
None of this contradicts the particular injection into the actual affiliated target proved above.

### Original witnesses and the square-integrable limitation

The sign convention \(T_j=-\sum_k\Theta(x_{jk}\otimes y_{jk})\) and the original bounded fractions give the restored first legs \(s^{-1}x_{jk}\) and second legs \(y_{jk}t^{-1}\).
The new criterion is imposed on every restored first leg.
No finite-coset hypothesis on the opposite restored legs is used.

For original finite right-coset \(L^2\) first vectors and a bounded subgroup denominator \(s\) that is an affiliated unit, the actual inverse lies in \(U_H\).
Left multiplication by \(U_H\) preserves \(X\), in the order \((s^{-1}f_\nu)g_\nu\).
Thus the sufficient preservation assertion holds without a bounded inverse or a further \(L^2\) assumption.
The opposite denominator remains merely an admissible original denominator.
The mirrored assertion has the corresponding reversed sides.

If the restored first legs themselves are square-integrable finite-coset vectors, that subspace is right \(R\)-invariant.
The initial complex quotient puts \(u\) in it.
Comparing its actual \(L^2(H)\) coefficients with its \(D_H\)-coefficients through the injective induced-module map puts them in \(D_H\cap L^2(H)\).
No boundedness assertion for these general noncommutative rational coefficients follows or is made.

### The non-subgroup denominator control

For \(G=F(a,b)\times\langle x\rangle\), the displayed fraction uses only the central cyclic variable \(x\).
Direct multiplication gives
\[
 c=(2-x^{-1})(2-x)/9,\qquad
 cu=uc=d,\qquad dx=2d-c.
\]
The unit-circle bounds give \(1/9\le c\le1\), so \(c\) is a positive contraction with bounded inverse.
The last identity gives
\(\Psi_x(d,d)=d\otimes c-c\otimes d\), and the negative sign in \(T_x\) yields precisely the displayed commutator.
The nonzero bounded vector and functional give an actual rank-one witness.
All original primitive vectors and fraction entries are in \(\mathbb CG\).

Both restored legs are \(u\).
Its norm-convergent expansion has a nonzero term on every distinct right and left \(H\)-coset indexed by \(x^k\).
If \(u\) had a finite expression with unbounded \(U_H\) coefficients, the left cutoff (5) would make it a finite-coset \(L^2\) vector.
Multiplication of the series by the same nonzero \(q\in\mathcal N(H)\) leaves the nonzero component \(2^{-k-1}qx^k\) on every coset, a contradiction.
The right-cutoff proof is the mirror.
This checks the adaptation of the earlier cyclic example to a genuinely nonabelian subgroup; it does not depend on cyclic coefficients commuting with one another.

Here \(D_H\) is a division ring and \(u\in D_G\), but the restored finite-coset condition fails.
The first complex quotient alone excludes any alternative normalized identity with all first legs in \(X\) for this fixed \(H\).
The control therefore limits the proposed certificate mechanism, not rationality.

### Source and verification limits

All noncommutative orders, module actions, quotient identifications, tensor maps, converse identities and control examples were checked directly.
The subgroup observation from C169 was used only for actual subgroup embeddings and inverses, not its free-group descent theorem.
The accepted finite-trace foundations and Lin93 free-group theorem were reused at their retained scope.
The earlier C373 versions were used for comparison and the control's origin, not to assume flatness in this new setting.
No full re-audit of external foundations, numerical evidence, formal verification or Task-completion conclusion is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C373 v3 statement](../../claims/Yin_C_A0373_v3.md#statement) | Entire exact one-sided and mirrored criterion, actual division-ring hypothesis, arbitrary finite tensor length, converse and precise label scope. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C373 v3 argument](../../claims/Yin_C_A0373_v3.md#argument) | Whole argument and equations (1)--(14), noncommutative embeddings, actual inverse balancing, the particular tensor injection, both controls and all original-witness limitations. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C169 subgroup interface](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors) | Only the initial general subgroup affiliated embedding, support and inverse observation; not the later free-group descent proof. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C135 bounded cutoff reasoning](../../claims/Yin_C_A0135_v1.md#transport-of-the-finite-rank-witnesses) | Positive affiliated cutoff and bounded-product reasoning at the indicated multiplication sides; no other theorem of C135 is used. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [Common denominators](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Accepted finite row/column functional calculus, bounded products and affiliated-unit denominators for the cutoffs and reconstruction. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [Free-pair injection](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) | Only the finite Cayley-tree proof for an actual free pair, at weights one, giving the left-module injection and absence of nonzero common left multiples. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [Lin93 free-group theorem](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Accepted actual division-ring conclusion for H=F(a,b), used in the nonflatness and denominator controls with its retained source-inspection limits. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C131 original equation](../../claims/Yin_C_A0131_v1.md#statement) | Original bounded-fraction and finite-rank commutator conventions only, without invoking the regular-closure equalizer theorem. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C131 tensor interface](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Theta, the signs, restored outer legs, finite label conversion and bounded finite-rank reconstruction. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C373 v2 comparison](../../claims/Yin_C_A0373_v2.md#statement) | Comparison with the earlier cyclic one-sided statement; its localization-flatness proof is not imported to arbitrary H. |
| [Exact one-sided criterion over the actual subgroup division ring](#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | [C373 v1 denominator control](../../claims/Yin_C_A0373_v1.md#a-positive-boundedly-invertible-denominator-that-destroys-the-condition) | Origin of the explicit positive denominator formulas; their adaptation to F(a,b) times the infinite cyclic group was checked in the present argument. |
