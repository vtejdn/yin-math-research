---
author: Yin
---

# Independent reviews of finite cyclic-coset tensor recovery

Human record author: Yin.
The reviewer was outside the substantive development of both C373 v1 and v2.
No D2, D10, development discussion or proposing-agent explanation was read.
For each version, its statement and complete argument were checked and an initial mathematical judgment was formed before its candidate assessment was read.
The v1 review was completed first; v2 was separately checked as a strengthening, using the exact v1 argument as its declared dependency.
The two findings below retain their distinct targets, times and scopes.

## Two-sided finite-coset recovery

Review time: 2026-12-01T20:57 UTC.

The entire [v1 statement](../../claims/Yin_C_A0373_v1.md#statement) and [v1 argument](../../claims/Yin_C_A0373_v1.md#argument) are mathematically supported under their stated hypotheses.
No unresolved mathematical gap was found.
Coverage includes every equation (1)--(13), arbitrary finite tensor length, unbounded cyclic coefficients, both rational coset conclusions, the square-integrable refinement, saturation, the original finite-rank interface, cyclic-denominator preservation and the positive-denominator obstruction.
The group need only be discrete with the specified infinite cyclic subgroup.
The proof does not use torsion-freeness of all of \(G\), scalar injectivity of \(\mathbb CG\), or flatness of \(U_G\) over that group ring.

### Actual induced-module embeddings

The right-coset decomposition makes \(R\) free as a left \(\Lambda\)-module, and the left-coset decomposition makes it free as a right \(\Lambda\)-module.
These statements concern algebraic direct sums and do not require normality of \(H\).
The multiplication maps in (4)--(5) are balanced and linear on the indicated \(R\)-sides.

For a finite relation on distinct right cosets, the common cutoff
\[
 q=(1+\sum_\nu |f_\nu|^2)^{-1/2}
\]
is bounded, positive almost everywhere and an affiliated unit in \(U_H\), and hence in \(U_G\).
Each \(qf_\nu\) is bounded.
Left multiplication gives a finite bounded sum whose vectors have disjoint right-coset supports.
Orthogonality forces every coefficient to vanish; cancellation of the actual unit \(q\) then proves injectivity for the original unbounded coefficients.
No coefficient is commuted across its group representative.
The right-cutoff, left-coset argument proves the mirror injection.
The cutoff is chosen for the finite relation only.

Thus the images are exactly the finite-expression subspaces in the statement, with unique coefficients for any fixed coset representatives.
The same reasoning applies to rational coefficients.
The latter subspaces lie in \(D_G\): nonzero cyclic Laurent polynomials have affiliated inverses, so \(B\subset D_G\), and finite sums and products with group elements remain in that closure.
No inverse of an arbitrary nonzero group-ring element is assumed.

The C370 interface reused here is only its square-integrable induced-module identification.
Its amalgam, tree sequence and vertex-intersection theorem are not used in the unbounded embedding.

### Flat induced quotients and the required injections

The nonzero elements of \(B\) are units on \(U_H\).
Therefore \(U_H\) is a vector space over \(B\), its subspace \(B\) is invariant under that field, and \(V=U_H/B\) is a \(B\)-vector space.
As a \(\Lambda\)-module it is a direct sum of copies of the localization field \(B\).
Localization preserves injections: if the image of \(m/s\) becomes zero, some nonzero element of \(\Lambda\) kills the image of \(m\), and injectivity reflects that equality.
Thus \(B\), and then \(V\), is flat over \(\Lambda\).

Freeness of \(R\) on the appropriate \(\Lambda\)-side preserves the short exact sequence defining \(V\).
Together with the actual embeddings, it gives
\[
 \widetilde X/X_{\mathrm{rat}}^0\cong V\otimes_\Lambda R
\]
as a right \(R\)-module, and the mirrored left quotient \(R\otimes_\Lambda V\).
Associativity of tensor products reduces the first quotient's tensor with any left \(R\)-module to \(V\otimes_\Lambda W\).
Restriction of an injection to \(\Lambda\) is still injective, so this induced quotient is flat as a right \(R\)-module.
The mirror quotient is flat as a left \(R\)-module.
These are exactly the sides needed later.

The actual maps \(R\hookrightarrow\widetilde Y\) and \(R\hookrightarrow\widetilde X\) are injective on their respective sides.
The regular group-ring embedding is faithful for arbitrary \(G\); it does not require the group ring to be a domain.
Flatness of the two quotients therefore gives the injections (8)--(9).
Faithful flatness or flatness of the whole affiliated ring is not being inferred or needed.

### The two tensor steps and their domains

The module properties place every boundary in
\(\widetilde X\otimes_{\mathbb C}\widetilde Y\).
This tensor product embeds in \(U\otimes_{\mathbb C}U\) because the inclusions are inclusions of complex vector spaces.

Projecting the first factor to \(U/\widetilde X\) gives \([u]\otimes1=0\), since \(1\in\widetilde X\).
Over the field \(\mathbb C\), tensoring a nonzero vector with \(1\ne0\) cannot give zero.
Thus \(u\in\widetilde X\).
The second projection gives \(u\in\widetilde Y\), including the scalar case.

Only after these steps is the whole identity an equality in the smaller complex tensor product.
The first rational quotient is a right \(R\)-module quotient.
Balancing then makes every term
\([l_j]g_j\otimes r_j-[l_j]\otimes g_jr_j\)
zero, and the other left-hand term vanishes because \([1]=0\).
The resulting \([u]\otimes_R1=0\) lies in the actual target of (8), whose injectivity yields \(u\in X_{\mathrm{rat}}^0\).
The second quotient gives \(-1\otimes_R[u]=0\), and (9) yields the mirror rational expression.

This establishes both conclusions for arbitrary finite \(N\).
Every term, including subgroup-labelled terms, is covered by the leg assumptions.
No map from all of \(U\otimes_{\mathbb C}U\) to a smaller balanced product is presumed, and no injectivity of multiplication \(U\otimes_RU\to U\) is used.

### Square-integrable legs, rational boundedness and saturation

For \(x\in\widetilde X\cap L^2(G)\), choose the finite-list cutoff above.
Every right-coset projection commutes with the bounded left action of \(q\), since the right coset is reducing for the subgroup action.
The product \(qx\) has support in the displayed finite cosets.
Injectivity of \(q\) forces the same finite support for \(x\); this does not assert that \(q^{-1}\) preserves arbitrary \(L^2\) vectors.
The actual \(L^2\) coset coefficients then agree with the original affiliated coefficients by injectivity of the induced-module map.
This proves the first equality in (10).
Right multiplication and left-coset projections give the mirror equality.

When all legs lie in \(X,Y\), the initial complex-vector-space argument can be applied directly to these smaller subspaces.
It gives \(u\in X\cap Y\).
Uniqueness of coset coefficients then puts the coefficients of both rational expressions in \(B\cap H_2\).
A nonremovable rational pole of positive integer order on the unit circle is not square-integrable there.
After removing cancellations, a rational \(L^2\) coefficient therefore has no circle poles and is bounded.
The finite sum of these bounded coefficients times group unitaries is bounded, proving the stated refinement.

The saturation assertion is also correct.
If \(pf\in B_2\) for \(0\ne p\in\Lambda\) and \(f\in H_2\), the actual cyclic inverse gives \(f=p^{-1}(pf)\in B\).
The assumed \(f\in H_2\) then gives \(f\in B_2\).
Thus \(H_2/B_2\) is torsion-free over the Laurent polynomial PID.
The finite-free-submodule argument in C370 proves its flatness as stated.
This extra \(L^2\) argument is not used to replace the simpler \(B\)-vector-space flatness of the unbounded quotient.

### Original finite-rank denominators and the positive control

With the sign \(T_j=-\sum_k\Theta(x_{jk}\otimes y_{jk})\), the original commutator equation gives
\[
 \sum_{j,k}\Psi_{g_j}(x_{jk},y_{jk})=a\otimes t-s\otimes b.
\]
Multiplying on the outer left by \(s^{-1}\) and on the outer right by \(t^{-1}\) gives the displayed restored legs
\(s^{-1}x_{jk}\) and \(y_{jk}t^{-1}\), with exactly the sign of (2).
They are actual affiliated products and need not be square-integrable.
The theorem's hypothesis is on those products.

If the actual admissible outer denominators lie in \(\mathcal N(H)\) and are affiliated units, their inverses lie in \(U_H\).
They preserve the finite expressions by multiplying the cyclic coefficients on the required outer sides.
This proves the sufficient preservation assertion without a bounded-inverse or further \(L^2\) premise.
Arbitrary right \(R\)-invariance of \(\widetilde X\) and left \(R\)-invariance of \(\widetilde Y\) do not justify these opposite outer operations for an arbitrary denominator.

For the example, direct multiplication gives
\[
 s=(2-x^{-1})(2-x)/9,\qquad
 su=us=(2-x^{-1})/9=a,\qquad ax=2a-s.
\]
On the unit circle, \(|2-x|^2\) ranges from \(1\) to \(9\).
Thus \(s\) is a positive contraction with bounded inverse and the stated lower bound.
The identity \(ax=2a-s\), together with commutativity, gives
\(\Psi_x(a,a)=a\otimes s-s\otimes a\).
With the negative sign in \(T_x\), its commutator is exactly \(sP_ea-aP_es\).
The vector and functional determined by the nonzero bounded \(a\) are nonzero, so this is an actual rank-one witness.
Its legs and all fraction entries are in the group ring.

Restoring the denominators gives \(u\) on both tensor legs.
The norm-convergent geometric series in (13) has coefficient \(2^{-k-1}\ne0\) in each of the distinct cosets \(Hx^k=x^kH\).
Therefore the bounded \(u\) lies in neither \(X\) nor \(Y\), and (10) excludes it from both enlarged finite-expression spaces.
Any nonzero bounded cyclic cutoff still leaves a nonzero component on each of those cosets.
This proves the claimed exact obstruction despite positivity and a uniformly bounded inverse.

For this fixed \(H\), an alternative identity with all normalized legs in the specified spaces would contradict the already checked first complex tensor step.
The example is rational, so it disproves automatic preservation and a universal necessary fixed-\(H\) condition, not rational recovery itself.
All denominator and original-witness scope restrictions in v1 are maintained.

## One-sided strengthening

Review time: 2026-12-01T20:59 UTC.

The entire [v2 statement](../../claims/Yin_C_A0373_v2.md#statement) and [v2 argument](../../claims/Yin_C_A0373_v2.md#argument) are mathematically supported.
No unresolved mathematical gap was found.
This finding separately checks the strengthening with arbitrary affiliated second legs, its mirror, the one-sided original-witness consequence, the one-sided \(L^2\) boundedness consequence and the retained obstruction.
It uses the exact v1 argument as the declared dependency, at the verified embedding, quotient, coset-uniqueness and denominator scopes above.

### The stronger injection and the one-sided tensor argument

The right \(R\)-module \(N\) from v1 is flat.
The actual map \(R\hookrightarrow U\) is injective as a left \(R\)-module map.
Consequently
\[
 N\cong N\otimes_RR\longrightarrow N\otimes_RU,
 \qquad n\longmapsto n\otimes1
\]
is injective.
This step uses flatness of \(N\), not flatness of \(U\), and uses faithful regular representation, not a domain assertion about \(R\).
It is a genuinely stronger permitted target for the quotient argument than \(\widetilde Y\).

Because \(\widetilde X\) is right \(R\)-invariant, the given finite sum lies in
\(\widetilde X\otimes_{\mathbb C}U\) with no condition on the second legs beyond their actual membership in \(U\).
The complex first-factor quotient proves \(u\in\widetilde X\).
The equality is then in that embedded smaller complex tensor product, so its first rational quotient and subsequent balancing are defined.
Every boundary vanishes, and \([1]=0\) leaves \([u]\otimes_R1=0\).
The stronger injection gives \(u\in X_{\mathrm{rat}}^0\).

For the mirror statement, the flat left quotient from v1 is tensored with the injective right \(R\)-module map \(R\hookrightarrow U\).
The complex second-factor projection first puts \(u\) in \(\widetilde Y\).
The rational quotient then leaves \(-1\otimes_R[u]=0\), and the mirrored injection gives \(u\in Y_{\mathrm{rat}}^0\).
Neither argument requires finite cyclic-coset expressions on the opposite side.
Only the appropriate one-sided rational conclusion is asserted.

### Original witnesses, square-integrable first legs and limits

The restored first factors remain exactly \(s^{-1}x_{jk}\) by the checked original finite-rank interface.
If those products lie in \(\widetilde X\), v2 applies whatever the actual affiliated products \(y_{jk}t^{-1}\) are.
In particular, primitive first legs in \(X\) and an actual cyclic affiliated-unit denominator \(s\) suffice.
The other denominator must still be admissible for the original equation, but it needs no cyclic or finite-coset property.
The second-leg mirror has the corresponding reversed scope.

If every restored first leg lies in \(X\), its right \(R\)-invariance permits the first complex quotient directly by \(X\).
Thus \(u\in X\).
Combining this with the one-sided rational conclusion and unique coset coefficients gives coefficients in \(B\cap H_2\), hence boundedness by the rational-pole argument of v1.
One side is enough for that consequence.

The v1 example has restored first leg \(u\notin\widetilde X\), despite original group-ring first legs and a positive boundedly invertible noncyclic denominator.
It therefore remains a valid obstruction to automatically applying the stronger theorem.
Indeed the initial one-sided complex tensor step also prevents any alternative certificate with the required restored first legs at that fixed \(H\).
The mirror obstruction holds on the other side.
No unrestricted original-witness theorem, necessary condition for all rational elements, or A0003 completion follows.

## Source and verification limits

The finite-list cutoffs, module sides, localization argument, tensor quotient domains, \(L^2\) saturation, original commutator signs and every stated example/control were checked directly.
The C370 material was used only for the induced \(L^2\) subspaces and the torsion-free PID flatness argument.
Its separate tree and vertex-intersection theorem were not used.
The finite-tracial affiliated and \(L^2\) foundations were reused at their retained scope; no new recursive source audit was performed.
The two findings claim neither formal verification nor a structural-check substitute for the mathematical arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | independently reviewed |
| [One-sided strengthening](#one-sided-strengthening) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [C373 v1 statement](../../claims/Yin_C_A0373_v1.md#statement) | Entire arbitrary-finite-rank statement, both rational coset conclusions, unbounded and square-integrable legs, original-denominator scope and stated absence of extra group assumptions. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [C373 v1 argument](../../claims/Yin_C_A0373_v1.md#argument) | Whole argument and equations (1)--(13), including both induced embeddings and flat quotients, tensor domains, saturation, cyclic preservation and the complete positive-denominator example and controls. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [C370 induced subspaces](../../claims/Yin_C_A0370_v1.md#the-induced-modules-are-the-stated-subspaces) | Only the square-integrable right- and left-coset induced-module identifications, without a normality or amalgam assumption. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [C370 cyclic flatness](../../claims/Yin_C_A0370_v1.md#flatness-uses-the-cyclic-edge) | The torsion-free Laurent-PID finite-free-submodule argument applied to the saturated quotient H_2/B_2; no reuse of the tree or vertex-intersection theorem. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [C131 original equation](../../claims/Yin_C_A0131_v1.md#statement) | The actual bounded fractions and finite-rank commutator conventions only; no reuse of the regular-closure equalizer theorem. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [C131 finite-rank tensor interface](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Theta, the commutator sign and the restored outer tensor legs s inverse times x and y times t inverse. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [Finite-trace foundations](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) | Accepted affiliated-ring operations, finite-tracial realization and the L2-to-affiliated interface used for the cutoff and original tensor arguments. |
| [Two-sided finite-coset recovery](#two-sided-finite-coset-recovery) | [Cyclic rational units](../../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions) | Faithful cyclic rational evaluation and invertibility for an infinite-order h; torsion-freeness of the ambient group is not imported. |
| [One-sided strengthening](#one-sided-strengthening) | [C373 v2 statement](../../claims/Yin_C_A0373_v2.md#statement) | Entire one-sided recovery assertion, arbitrary other affiliated tensor legs and the mirrored conclusion. |
| [One-sided strengthening](#one-sided-strengthening) | [C373 v2 argument](../../claims/Yin_C_A0373_v2.md#argument) | Whole strengthening, the new injection against U, complex restriction before balancing, original-witness application, one-sided L2 boundedness and the retained denominator obstruction. |
| [One-sided strengthening](#one-sided-strengthening) | [C373 v1 settings](../../claims/Yin_C_A0373_v1.md#statement) | Exact discrete-group, infinite-cyclic, affiliated-ring and finite-expression definitions inherited by v2. |
| [One-sided strengthening](#one-sided-strengthening) | [C373 v1 declared dependency](../../claims/Yin_C_A0373_v1.md#argument) | The exact declared underlying input: actual unbounded embeddings, flat induced rational quotients, L2 coset uniqueness and bounded rational coefficients, cyclic inverse preservation, original tensor signs and the complete noncyclic denominator obstruction. |
