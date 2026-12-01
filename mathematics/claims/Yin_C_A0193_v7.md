---
author: Yin
---

# Central cyclic terms remove a local scalar hypothesis

## Statement

This unit refines the precise scalar step in [C193 v6](../claims/Yin_C_A0193_v6.md#the-required-scalar-is-in-two-conjugate-cyclic-subgroups).
It does not assume regular scalar injectivity of the whole two-generator subgroup.
Let \(G\) be torsion-free with \(h\ne e\), put \(v=ghg^{-1}\), and suppose
\[
                z=h^m=v^n,\qquad m>0,\quad n\ne0.
\]
Then \(z\) is central in \(L=\langle h,v\rangle\), because it is a power of each generator.
Write
\[
              F=\mathbb C(z),\qquad B=\mathbb C(h),
                       \qquad B_v=\mathbb C(v).
\]
Every nonzero element of each cyclic rational field is an actual affiliated unit.
The [cyclic calculation](../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions) applies because \(h,v,z\) have infinite order.

For \(\alpha\in B^\times\) and \(\eta\in B_v^\times\), the difference
\[
                              S=\eta-\alpha               \tag{1}
\]
is zero or an affiliated unit in either of the following situations:

1. At least one of \(\alpha,\eta\) belongs to \(F\).
2. Both are single terms over the central cyclic field:
   \[
                \alpha=h^r a(z),\qquad
                \eta=v^s b(z),\qquad a,b\in F^\times,
                      \quad r,s\in\mathbb Z.              \tag{2}
   \]

The same conclusion holds when one common fractional linear transformation over \(F\), defined at both elements, sends the pair into either of these situations.
No assertion is made that every pair admits such a transformation.
The ordered identities below prove the scalar assertion and return it to the original finite-rank witness of C193 v6.

For the exact normalization-orbit discussion, take \(z\) to generate the actual intersection
\[
                 \langle h\rangle\cap\langle v\rangle
                                    =\langle z\rangle.
\]
Then [C193 v5](../claims/Yin_C_A0193_v5.md#the-actual-coefficient-field) gives \(C_g=F\) and \(\sigma_g(f(z))=f(h^n)\).
The scalar assertions themselves require only a nonzero common power, not minimality of its indices.

For the original three-rank witness of C193 v6, retain its actual character but omit its hypothesis about all nonzero scalars of \(\mathbb CL\).
If the actual multipliers produced by its same-label matrix reduction belong to the classes above, the original detected element belongs to \(D_G\).

With the third plane fixed, all legal invertible changes involving the repeated pair act on these two multipliers by one common element of \(\operatorname{PGL}_2(F)\).
Changing the common right basis of the third plane does not alter the multipliers.
A conjugate cross-ratio of \(\alpha=h+h^2\) over \(F=\mathbb C(h^4)\) proves that this whole fixed-pair orbit cannot always produce a single central cyclic term.
This last obstruction does not construct an original nonmember witness or exclude changes that mix the third plane with the pair.

## Argument

### Finite central cyclic expansions

The retained [central coefficient calculation](../claims/Yin_C_A0258_v1.md#central-coefficients-of-the-middle-product) applies separately to the two cyclic fields.
With \(N=|n|\), every pair has unique expansions
\[
       \alpha=\sum_{r=0}^{m-1}h^r a_r(z),\qquad
       \eta=\sum_{s=0}^{N-1}v^s b_s(z),
                       \qquad a_r,b_s\in F.               \tag{3}
\]
For \(n<0\), use \(v^N=z^{-1}\); its rational field is still \(F\).
The bases in (3) have respectively \(m\) and \(N\) elements, since the actual cyclic field extensions are \(\mathbb C(h)/\mathbb C(h^m)\) and \(\mathbb C(v)/\mathbb C(v^N)\).
This is finite algebra in the cyclic fields, not a Fourier truncation.
It supplies no claim that an arbitrary expansion has only one occupied residue.

If \(\alpha\in F\), equation (1) lies wholly in \(B_v\), and hence is zero or a unit.
If \(\eta\in F\), the same argument takes place in \(B\).
This proves the first case directly.

### A single term on each side reduces to an abelian subgroup

Assume (2), and put \(w=h^{-r}v^s\).
The element \(z\) commutes with \(w\), so the actual subgroup
\[
                            A=\langle z,w\rangle
\]
is finitely generated, abelian and torsion-free.
It is therefore free abelian of rank at most two.
The possible relation between \(z\) and \(w\) is retained; they are not assumed independent.
In the original multiplication order,
\[
 S=h^r a(z)\left(w\,\frac{b(z)}{a(z)}-1\right).             \tag{4}
\]
The leading factor is an affiliated unit.
The factor in parentheses is a rational expression in the commuting group elements \(z,w\), with nonzero denominators in \(\mathbb C(z)\).
After multiplying by such a denominator, it is an actual scalar in \(\mathbb CA\).
It may be zero in that group algebra.
If it is nonzero, its Fourier realization on the torus of \(A\) has Haar-null zero set, by the nonzero Laurent-polynomial calculation.
In rank two this follows by viewing the polynomial as a polynomial in one circle variable and excluding the null set where all its coefficient polynomials vanish.
It is then an affiliated unit, as is \(S\).
The subgroup embedding preserves its kernel trace and the resulting affiliated inverse in \(U_G\).
This proves the second case without an injectivity premise on \(\mathbb CL\).

When \(z\) generates the actual cyclic intersection, equality \(S=0\) means
\(\alpha=\eta\in B\cap B_v=F\).
For the reduced exponent ranges \(0\le r<m\), \(0\le s<N\) in (3), a nonzero term (2) belongs to \(F\) precisely at residue zero.
Consequently, in that normalized range the zero case has \(r=s=0\) and \(a=b\).
If either term is noncentral, the difference in (4) is a unit.

### A common fractional linear change preserves the scalar conclusion

Let
\[
        \phi(X)=(a_0X+b_0)(c_0X+d_0)^{-1},
        \qquad a_0,b_0,c_0,d_0\in F,\quad
        \Delta=a_0d_0-b_0c_0\ne0.                          \tag{5}
\]
Assume both denominators at \(\alpha,\eta\) are nonzero.
They lie in the appropriate cyclic rational fields and hence are affiliated units.
The coefficients of (5) are central in \(U_L\), even though \(\alpha\) and \(\eta\) need not commute.
Multiplication on the left by \(c_0\eta+d_0\) and on the right by \(c_0\alpha+d_0\) verifies the ordered identity
\[
 \phi(\eta)-\phi(\alpha)
    =(c_0\eta+d_0)^{-1}\Delta(\eta-\alpha)
                                   (c_0\alpha+d_0)^{-1}.   \tag{6}
\]
Indeed the two expanded numerators differ by
\[
 (a_0\eta+b_0)(c_0\alpha+d_0)
       -(c_0\eta+d_0)(a_0\alpha+b_0)
                         =\Delta(\eta-\alpha).
\]
All outer factors in (6) are units.
Thus the original difference is zero or a unit exactly when the transformed difference has that property.
This proves the stated enlargement of the scalar cases.
If a transformed value is zero, it is central and the same one-field argument applies directly.
It also shows that applying such a change cannot turn a noncentral element of either cyclic field into a central one: the inverse fractional linear function has coefficients in the same \(F\).

### Return to the original three-rank witness

Retain the original hypotheses and the actual character
\[
           \chi:\langle h,g\rangle\longrightarrow\mathbb Z,
                   \qquad \chi(h)=0,\quad \chi(g)\ne0
\]
from C193 v6, but omit its hypothesis about all nonzero scalars in \(\mathbb CL\).
Assume two of the three external terms have label \(g\).
If the endpoint planes fail the necessary complementary configuration, C193 v2 already recovers the detected element.
Otherwise retain its simultaneous projection bases, without replacing them by arbitrary fractions.

The [character step](../claims/Yin_C_A0193_v6.md#the-actual-character-excludes-an-invertible-coefficient-matrix) shows that a nonunit difference of the two actual same-label fractions forces both coefficient matrices of their two-by-two pencil to have rank one over \(B\).
With the same notation as the [normalization in C193 v6](../claims/Yin_C_A0193_v6.md#two-simultaneous-fractions-at-the-same-label), this gives
\[
 Q_2=\operatorname{diag}(\alpha,\beta)Q_1,\qquad
 \mathcal M Q_1^{-1}
           =\begin{pmatrix}1&g\\\alpha&g\beta\end{pmatrix},
          \qquad \alpha,\beta\in B^\times.                 \tag{7}
\]
Put \(\eta=g\beta g^{-1}\in B_v\).
The actual scalar residual is \((\eta-\alpha)g\).
If this \(\alpha,\eta\) belongs to one of the classes just proved, its residual is zero or a unit without any condition on all of \(\mathbb CL\).

Under a hypothetical nonmember \(u\notin D_G\), the simultaneous fractions have a nonunit difference, so the unit alternative is impossible.
It follows that \(\eta=\alpha\), whence
\[
       \alpha g=g\beta,\qquad
       \alpha\in C_g,\quad \beta=\sigma_g(\alpha).
\]
Multiplying (7) back by the actual \(Q_1\) yields
\(d_2=\alpha d_1\) and \(n_2=\alpha n_1\).
The original simultaneous coordinates therefore give
\[
              w_3=w_1+w_2
                   =(l_1+l_2\alpha)d_1=l_3d_3\ne0.        \tag{8}
\]
The legal change \(l_1\mapsto l_1+l_2\alpha\),
\(r_2\mapsto r_2-\sigma_g(\alpha)r_1\) creates the nonzero intersection in (8), with the permitted finite correction at \(h\) and the original external complex-rank budget.
If a term vanishes, the two-rank recovery theorem applies instead.
Either case contradicts the nonmembership configuration.
Thus a witness whose actual normalized pair lies in the proved classes recovers \(u\in D_G\).

The criterion is on the coefficients produced by that witness.
It does not assert that every three-rank witness has such coefficients.
The actual character is still required for the preceding matrix normalization; it is available from the commensuration ratio when \(m\ne|n|\), as proved in C193 v6.

### Exact action of changes involving the repeated pair

The remaining normalization question can be stated without guessing that all finite coefficient changes are independent.
Keep the third plane fixed and let \(\ell=(l_1,l_2)\).
For a legal change \(\ell'=\ell M\) with \(M\in\operatorname{GL}_2(C_g)\), write
\[
          M^{-1}=(c_{ij})_{1\le i,j\le2},\qquad C_g=F.
\]
The second factors undergo the \(\sigma_g\)-dual change of C193 v6.
For each retained vector \(w_3,z_3\) of the third plane, its coefficient pairs relative to \(\ell'\) are obtained by left multiplication by \(M^{-1}\).
Using \(c g=g\sigma_g(c)\), their constant and \(g\)-coefficient rows become
\[
 \begin{aligned}
 A_1&=c_{11}+c_{12}\alpha,&
 A_2&=c_{21}+c_{22}\alpha,\\
 B_1&=\sigma_g(c_{11})+\sigma_g(c_{12})\beta,&
 B_2&=\sigma_g(c_{21})+\sigma_g(c_{22})\beta.
 \end{aligned}                                             \tag{9}
\]
More precisely the two new coefficient bases are
\(\operatorname{diag}(A_j,B_j)Q_1\), \(j=1,2\).
Whenever they remain bases, the new normalized multipliers are
\[
 \alpha'=\frac{c_{21}+c_{22}\alpha}{c_{11}+c_{12}\alpha},
 \qquad
 \beta'=\frac{\sigma_g(c_{21})+\sigma_g(c_{22})\beta}
               {\sigma_g(c_{11})+\sigma_g(c_{12})\beta}.    \tag{10}
\]
The quotients in each expression lie in a single commutative cyclic field.
Conjugating the second expression by \(g\) and using
\(g\sigma_g(c)g^{-1}=c\) gives
\[
             \alpha'=\phi_M(\alpha),\qquad
             \eta'=\phi_M(\eta),\qquad
 \phi_M(X)=\frac{c_{21}+c_{22}X}{c_{11}+c_{12}X}.            \tag{11}
\]
Thus the two actual multipliers undergo one common fractional linear change over \(F\), rather than independently chosen changes in the two cyclic fields.

Under nonmembership the transformed simultaneous coefficients must still be bases, unless the change has already produced a recovery configuration.
In particular (11) applies throughout an unsuccessful sequence that changes only this pair.
If both \(\alpha,\eta\) are noncentral, every denominator in (11) from an invertible matrix is nonzero automatically.
Composing any finite number of such changes still gives a single element of \(\operatorname{PGL}_2(F)\).
Changing the ordered right \(B\)-basis of the fixed third plane does not alter \(\alpha,\beta\): it right-multiplies both \(Q_1,Q_2\) by the same matrix and preserves their relation in (7).
These observations account for the full coordinate freedom of this fixed-pair normalization.

### A conjugate cross-ratio obstructs universal single-term normalization

A cheap coefficient test already rules out treating that orbit as arbitrary normalization.
Take \(m=4\), so \(F=\mathbb C(h^4)\), and let
\[
                              \alpha=h+h^2.
\]
This is an actual element of the cyclic rational field \(B\).
The four conjugates under the automorphisms \(h\mapsto \mathrm i^{\,j}h\) over \(F\) are
\[
 \alpha_0=h+h^2,\quad
 \alpha_1=\mathrm i h-h^2,\quad
 \alpha_2=-h+h^2,\quad
 \alpha_3=-\mathrm i h-h^2.
\]
They are pairwise distinct, so \(\alpha\) has degree four over \(F\).
Their ordered cross-ratio is
\[
 \frac{(\alpha_0-\alpha_2)(\alpha_1-\alpha_3)}
      {(\alpha_0-\alpha_3)(\alpha_1-\alpha_2)}
              =\frac{2}{1+2\mathrm i h^2},                 \tag{12}
\]
which is not constant.
For example the numerator before cancellation is \(4\mathrm i h^2\), and the denominator is \(h^2(2\mathrm i-4h^2)\).

A fractional linear function over \(F\) commutes with all four cyclic field automorphisms and preserves the ordered cross-ratio.
The latter assertion follows directly from the commutative specialization of (6), since its determinant and denominator factors cancel between the four differences.
It also preserves the generated field, because its inverse recovers \(\alpha\).
If it sent \(\alpha\) to \(h^r a(h^4)\) for \(a\ne0\), that term would still have degree four, forcing \(r\) to be odd modulo four.
The four conjugates of such a term are a common nonzero factor times
\((1,\mathrm i^{\,r},(-1)^r,(-\mathrm i)^{\,r})\); their cross-ratio in the same order is the constant \(2\).
This contradicts (12).
Therefore no change in \(\operatorname{PGL}_2(F)\) can turn this \(\alpha\) into a single central cyclic term.
In particular it cannot simultaneously put this \(\alpha\) and any second coefficient into the two-term class (2).

This test introduces no detected element \(u\), rational or otherwise.
It refutes only an algebraic assertion that an arbitrary cyclic rational coefficient can always be made a single term by the legal fixed-pair coordinate freedom.
It does not construct an original nonmember witness having this coefficient, nor prove that the simultaneous nonunit-difference constraints allow it.
Conversely those constraints have not been shown to force the conjugate cross-ratio to be constant.
For a hypothetical remaining witness, a nonconstant cross-ratio would be a precise obstruction to this fixed-pair normalization.
Changes mixing the third plane with the repeated pair, when its label also equals \(g\), are not covered by (11) and are not ruled out.

### Consequence for continued investigation

The single-term and common-fractional-linear cases remove the local \(P_0(L)\) hypothesis at their stated actual-witness scope.
They require no new group-class theorem and do not claim a strict enlargement of known named group coverage.
The finite expansions (3) leave the genuinely mixed-residue case.
A universal normalization argument would need extra information from the original simultaneous witness to defeat invariants such as (12), or a move that changes the third plane and is not confined to the orbit (11).
Neither has been supplied here.
All the remaining nonunit-difference and original complex-rank conditions stay in force.

The argument has been checked within this development context.
The new scalar and orbit assertions await independent inspection before fixed adoption.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:38 |
| status | open |
| reason | The scalar cases without the local injectivity hypothesis, their original-witness transfer and the fixed-pair orbit obstruction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Central and single-cyclic-term recovery, common fractional-linear extension, exact pair-only coordinate orbit and its stated limitation. |
| argument | [Argument](#argument) | Whole actual-subgroup factorization, ordered difference identity, original simultaneous coordinates, orbit action and conjugate cross-ratio calculation. |

### Decision reviewed-central-cyclic-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:54 |
| status | proved |
| reason | Independent review verifies the scalar cases without the local injectivity hypothesis, original-witness transfer and the precisely limited fixed-pair orbit obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Central and single-term cases, common fractional-linear extension, full fixed-pair coordinate freedom and its algebraic obstruction. |
| argument | [Argument](#argument) | Complete actual-subgroup, ordered-identity, simultaneous-coordinate and cross-ratio argument with the actual character requirement retained. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0267_v1.md#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | Entire stated scope and its exact mathematical, source and computation interfaces, with all limitations retained. |

## Current assessment

[Selected decision](#decision-reviewed-central-cyclic-recovery)
