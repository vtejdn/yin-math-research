---
author: Yin
---

# Canonical coefficient information and limits of free-extension kernel descent

This bounded comparison was developed for Yin on 2 December 2026 for the full [A0003 contract](../tasks/Yin_T_A0003_v3.md#contract): all finitely generated torsion-free groups, all actual affiliated elements, and complete removal of the local condition.
The target permits zero divisors in the division closure.
The comparison does not select a smaller known strong-Atiyah class or replace kernel recovery by an equivalent regularity assertion.
The newly supplied comparison arguments below have not received independent review.

## Outcome and exact reuse

No usable new mechanism for the universal target was found in the inspected scope.
Three candidates were compared: finite canonical-trace tests, specialization of the specific free-extension expression, and replacement of free copies by finite conjugates inside the original group.
The first has a strong existing obstruction, the second fails on the actual pivots of the retained construction, and the third needs information about rational input coefficients which does not follow from canonical trace alone.
The useful remaining distinction is between an arbitrary projection in a canonical group algebra and the kernel projection of an actual rational group-ring expression.

[C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control) already supplies a faithful noncanonical represented control with zero base annihilator and nonzero rational annihilation after free extension.
[C124](../claims/Yin_C_A0124_v1.md#decision-free-cyclic-kernel) already recovers every rational-rank kernel in a free cyclic extension and supplies rank-metric approximants at irrational rank.
The [single-Gram comparison L91](../ledger/Yin_L_A0091_v1.md#comparison-of-depth-size-and-the-remaining-boundary) changes neither membership nor the best established scalar inverse-depth bound and supplies no original-factor descent.
Its new matrix-support argument remains an unreviewed exploratory calculation.
None of those conclusions is being reproved or extended here as a new membership result.

## Finite trace agreement does not repair the represented control

The particular unitary in C389 has trace one half, so one canonical group-basis trace equation excludes that exact realization.
That observation alone is not a mechanism for an arbitrary rational input.
[C140](../claims/Yin_C_A0140_v1.md#decision-finite-regular-moments) supplies a stronger comparison: for every prescribed radius, the marked trace agrees exactly with the regular trace on that ball, on every two-generator subgroup in its marking, and on one specified four-generator subgroup.
Every nonzero represented group-ring scalar is injective, yet one scalar rational Schur complement has a nonrational kernel projection of trace one half.
The generic summand embeds the entire scalar division closure into a division ring, so that scalar closure is a domain and the nonzero Schur complement has zero annihilator in it.

This also combines directly with the mechanism already proved in C389.
Take that C140 Schur complement x, replace it by the nonzero bounded element
\[
                         x_0=(1+xx^*)^{-1}x,
\]
and adjoin an independent free Haar unitary v in a reduced tracial free product.
The right and left kernel projections of x_0 have trace one half.
The same free-meet and polar Gram calculation gives
\[
 C=x_0x_0^*+vx_0x_0^*v^*\text{ an actual affiliated unit},
 \qquad p_{\ker x}=1-x_0^*C^{-1}x_0.
\]
Thus the nonzero projection becomes rational in the enlarged represented closure, while the original domain still has zero annihilator for x.
The original trace agreements and scalar injectivity remain unchanged on the original subgroup.
Trace agreement on the prescribed ball also extends to the marking with v: each nontrivial old-factor block of a reduced word in that ball has zero trace, each nontrivial power of v has zero trace, and freeness evaluates their alternating product to zero.

This is reuse of the two fixed mechanisms, not a canonical counterexample.
The represented trace is still noncanonical outside the retained tests, and C140's witnessing rational expression depends on the prescribed radius.
Consequently these examples do not exclude an input-dependent finite certificate whose support or degree is determined by one fixed rational realization.
They do exclude treating finitely many regular moments, the stated complete marginal agreements, faithfulness and scalar group-ring injectivity as a uniform replacement for the canonical input.

The elementary canonical identity
\[
             \tau(a^*a)=\sum_{g\in F}|a_g|^2,
             \qquad a=\sum_{g\in F}a_g g,
\]
uses only products in the finite set F^{-1}F.
It certifies that a nonzero group-ring coefficient vector is not the zero operator, but not that the operator is injective.
C140 already preserves analogous finite-ball inner products while its rational Schur kernel survives.
Any proposed finite coefficient certificate must therefore use more than the nonvanishing of these finite Gram norms and must explain its dependence on the actual rational input.

## The actual C124 pivots cannot be specialized to constant unitary matrices

Fix the C124 situation: an actual nonzero scalar \(S\in D_j(K)\) has rank \(\alpha\) strictly between zero and one and kernel projection \(P\).
Write \(X=S^*S\), so \(XP=PX=0\), and let \(t\) be the free cyclic generator used there.
C124 constructs positive \(y_n\) from finitely many conjugates of \(X\) at positive \(t\)-positions, by positive sums and positive Schur complements.
The required inverses are sums of the current positive inputs when their free ranks reach or exceed one, followed by the final pivot \(X^2+y_n\).

Consider the proposed substitution
\[
       a\in D_K\longmapsto a\otimes I_m,
       \qquad t\longmapsto U\in U(m,\mathbb C).
\]
At the group-ring level the two assignments define a homomorphism, since K and the new generator have no imposed relation.
Every substituted conjugate of \(X\) is \(X\otimes I_m\), because the two tensor factors commute.
It is killed on both sides by the nonzero projection \(P\otimes I_m\).
Every sum of these positive operators has the same annihilation property.

More generally, at any stage for which previous inverses were legally evaluated, a Schur expression
\[
                     A-A(A+B)^{-1}A
\]
is killed on both sides by \(P\otimes I_m\) whenever \(A\) and \(B\) are.
But the required pivot \(A+B\) is already killed by that nonzero projection and therefore is not an actual affiliated unit.
Thus the first such inverse cannot be evaluated.
If the construction reaches its final step without a preceding Schur inverse, its final pivot \(X^2+y_n\) is likewise killed by \(P\otimes I_m\) and cannot be inverted.
This covers every nontrivial rational-rank C124 recovery expression and each selected irrational-rank approximation of that construction.

The obstruction is stronger than observing that a retraction sends t-1 to zero.
It applies to the actual pivots used for this target and to every matrix size and every constant unitary U, not merely to a particular unused inverse elsewhere in the division closure.
It also applies to a proposed substitution \(t\mapsto v\) in the original factor whenever \(vPv^*=P\): every conjugate of \(X\) still vanishes on \(P\), so the first required inverse or final pivot fails in the same way.
No universal specialization map on all rational expressions is assumed in this argument; even evaluation of this one finite list of required gates is impossible.

The argument is conditional on the specified actual rational input S and its nontrivial kernel.
It does not produce such an input for a torsion-free K and does not refute recovery by another formula.
Nonconstant matrix twists of the K-action, substitutions moving the kernel support, and other rational representations are outside this exclusion and would need their own actual unit and identity-preservation arguments.

## A condition weaker than free copies, and why it gives no new route yet

At trace one half, the existing Gram calculation needs much less than freeness as an operator hypothesis.
Let \(x_0\) be the bounded normalization of an actual \(x\in D_K\) with right and left kernel projections \(p,q\) of trace one half.
If a specified \(g\in K\) satisfies
\[
                            q\wedge gqg^{-1}=0,           \tag{1}
\]
then
\[
 C=x_0x_0^*+gx_0x_0^*g^{-1}
\]
is an actual affiliated unit in the original factor.
The row \([x_0,gx_0]\) has full left support and unnormalized kernel trace one, and it kills \(\operatorname{diag}(p,p)\), which has the same trace.
The polar Gram identity consequently yields
\[
                         p=1-x_0^*C^{-1}x_0\in D_K.
\]
This is the final calculation already used in C389, with its meet hypothesis supplied inside K.
It is not a new free-extension membership theorem.

Condition (1) is strictly weaker than freeness of the two projections as an operator condition: complementary commuting rank-one projections in M_2(C), interchanged by the flip unitary, have zero meet but are not free.
For example their product has trace zero, whereas a free pair of trace-one-half projections would have product trace one quarter.
This finite-dimensional comparison establishes strictness of the position condition only; it is not a canonical torsion-free input satisfying (1).

For other rational traces, the analogous sufficient condition is actual injectivity of the finite weighted Gram pivot formed from conjugates in K, together with the exact source/target dimension balance.
The final rank and polar calculation is already the interface isolated in L91.
Rewriting that pivot condition, increasing the number of copies, or checking only scalar trace balance would repeat the stopped calibration.
What is missing is a reason from the original rational group-ring coefficients that supplies the necessary position inside K.

## Canonical torsion-free trace alone does not give finite conjugate coverage

There is an actual canonical torsion-free model distinguishing this missing information from a general fact about projections.
Take
\[
          W=\mathbb Z\wr\mathbb Z
            =\Big(\bigoplus_{j\in\mathbb Z}\mathbb Z\Big)\rtimes\mathbb Z,
\]
with commuting lamp generators \(a_j\) and shift \(t\), using \(ta_jt^{-1}=a_{j+1}\).
The group is generated by a_0 and t and is torsion-free: a finite-order element has zero image in the shift quotient and then lies in the torsion-free abelian base.
It is amenable because its abelian base and cyclic quotient are amenable.
All algebras and traces in this paragraph are the canonical regular ones.

Under Fourier transformation on the abelian base, the a_j are independent Haar coordinates on the product torus.
Let \(E\) be a half-circle and put
\[
                        q_j=1_E(a_j)\in N_W.
\]
Then \(\tau(q_j)=1/2\).
Every element g of W is a product of a base element and a power t^n, and the base commutes with q_0.
Hence every group conjugate of q_0 equals some q_n.
For any finite list g_1,...,g_k, let J be the set of distinct resulting shift positions.
The projections commute, and product Haar measure gives the exact meet formula
\[
          \bigwedge_{i=1}^k g_iq_0g_i^{-1}
             =\prod_{j\in J}q_j,
          \qquad
          \tau\Big(\prod_{j\in J}q_j\Big)=2^{-|J|}>0.    \tag{2}
\]
Nevertheless the meet of all distinct shifts has trace zero, by continuity from above and \(2^{-m}\longrightarrow0\).
Thus the obstruction is finite attainment, not a nonzero common invariant part left by every conjugate.

In particular no finite sum of the conjugates of 1-q_0 is injective.
More generally, if constant columns c_i are used to form
\[
             C=\sum_i c_i\,g_i(1-q_0)g_i^{-1}c_i^*,
\]
then \(C\) kills the nonzero projection \(I\otimes\prod_{j\in J}q_j\).
Every summand vanishes there because the lamp projections commute and that product is dominated by its own q_{n_i}.
Thus neither additional finitely many conjugates nor full-spark complex columns repair this model.

This is not a rational-input counterexample to A0003.
Let \(A=\langle a_0\rangle\) be the cyclic subgroup.
Its actual division closure is the field \(\mathbb C(a_0)\), so \(q_0\), a nontrivial idempotent, does not belong to \(D_A\).
By [C158](../claims/Yin_C_A0158_v1.md#decision-subgroup-kernel-support), since W is amenable and D_A is semisimple Artinian,
\[
                    R_W\cap U_A=D_A,
\]
where R_W is the regular closure of the canonical group ring.
If \(q_0\) were the kernel projection of any actual \(x\in D_W\), it would belong to \(R_W\) by the definition of regular closure.
It already belongs to \(U_A\), so the intersection theorem would put it in \(D_A\), a contradiction.
Consequently (2) refutes a projection-geometric inference from canonical trace alone, while the same existing theorem excludes this projection as a rational scalar kernel target.
The distinction is essential and is not supplied by an arbitrary represented tracial model.

## Other inspected inputs and the next selection criterion

[L80](../ledger/Yin_L_A0080_v1.md#finite-dimensional-matrix-coefficients) gives a genuine canonical mechanism: finite-dimensional unitary matrix coefficients preserve rationality through the group coproduct because the twist is an actual amplified star-homomorphism and preserves every actual inverse.
Its [two-torus comparison](../ledger/Yin_L_A0080_v1.md#a-positive-rational-density-on-the-two-torus) shows that a positive normal slice with strictly positive rational density need not preserve even a rational two-column kernel entry.
Thus replacing the failed specialization by an arbitrary positive rational Fourier slice has no basis.
The finite-dimensional twist result does not itself produce a homomorphism or inverse-preserving evaluation removing the free cyclic generator from C124's expression.

[C134](../claims/Yin_C_A0134_v1.md#statement) already supplies rational annihilators approaching full kernel rank when a coamenable subgroup has regular division closure, including the amenable case with the trivial subgroup.
The finite-family attainment step remains precisely the unresolved kernel recovery condition.
Using only nonzero annihilator detection, density, or an approximation tending to the right trace would therefore add no missing exact step.

The present comparison leaves no reason to switch the main direction to refutation: neither the represented controls nor (2) give an actual torsion-free rational kernel outside its division closure.
It also supplies no new universal proof route.
The next useful selection must propose an input-dependent constraint on the actual group-ring coefficients of a specified rational realization, checkable without already knowing its kernel projection is rational.
Such a constraint would have to yield a legal original-factor rational operation or a finite position/annihilator conclusion that the represented controls and the arbitrary canonical projection above do not have.
A proposed lemma should first be checked against C140's dependence of the witness on the moment window, the C124 pivot obstruction, the canonical wreath-product projection, and the positive-slice obstruction in L80.
A general assertion of regularity, all scalar kernel memberships, or exact finite attainment merely renamed as a certificate would not meet this criterion.
No such additional coefficient lemma was found in this bounded comparison, so further constant-matrix specialization and free/rational-trace Gram calibrations are not recommended.
