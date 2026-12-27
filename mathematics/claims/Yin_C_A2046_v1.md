---
author: Yin
---

# Recovering rational functions from the support of the output on abelian cosets

I obtained this argument as a delegated researcher for Yin on 27 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#route).
The [witness theorem of C763](Yin_C_A0763_v1.md#statement) imposes a support condition on the ranges of a tuple solving the commutator equation.
Here only the output \(u\) has prescribed support.
The extra group hypothesis used below is soficity.

## Statement

Let \(G\) be countable and sofic.
Use left convolution, the group trace and \(U_G=L^0(\mathcal N(G))\), with affiliated sums and products.
Write \(D_G,R_G,E_G\) for the actual division closure of \(\mathbb CG\), its \(*\)-regular closure and the closure of \(R_G\) in the metric given by the trace of the range projection of a difference.
For a finite list \(C_i=g_iH_i\) of left cosets of torsion-free abelian subgroups put \(K_i=\operatorname{Frac}(\mathbb CH_i)\).
The subgroups may be infinitely generated and all intersections are allowed.

Use independent infinite cyclic lamps as in [C2041](Yin_C_A2041_v1.md#isolating-one-summand).
For each \(i\) take the free abelian group on \(v_{i,x}\), \(x\in G/H_i\), and let \(L\) be their direct sum over \(i\).
In \(L\rtimes G\) the action is by left translation on each set of sites.
Define commuting linear maps on its affiliated algebra by
\[
        T_i X=v_{i,g_iH_i}Xv_{i,H_i}^{-1},\qquad \delta_i=1-T_i .
\]
Then
\[
 \boxed{\quad
  \{u\in E_G:\prod_i\delta_i u=0\}
      =E_G\cap\sum_i g_iU_{H_i}
      =\sum_i g_iK_i .
 \quad}                                                               \tag{1}
\]
All sums of spaces are algebraic.
The empty list gives the zero space.

For \(u\in L^2(\mathcal N(G))=\ell^2(G)\), the mixed difference vanishes exactly when its Fourier support is contained in \(\bigcup_i C_i\).
Indeed each label in the union is fixed by one of the \(T_i\).
For a label outside the union, every nonempty subset of the translations introduces a nonidentity lamp, and the term with no lamps retains the original coefficient.
This calculation extends from finite sums by Hilbert space continuity.
Thus, on any such support in a finitely generated torsion-free sofic group, [A0003 (1)](../tasks/Yin_T_A0003_v3.md#contract) is equivalent to \(u\in D_G\), by [C131 v1](Yin_C_A0131_v1.md#statement) and (1).
In fact \(u\) then belongs to the space of sums of abelian fractions in [C2041](Yin_C_A2041_v1.md#statement), by conjugating each subgroup and taking the finitely generated subgroup used by each fraction.
The conclusion does not require the separate fractions to be in \(L^2\).

## Argument

### Descent after introducing lamps

The group \(L\rtimes G\) is sofic.
Here are details for the particular permutation actions needed.
Take a sofic approximation \(\sigma\) of \(G\) on finite sets \(X\).
For each \(H_i\) the [partitions in C454](Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup) have the following properties after a diagonal choice of the Følner shapes and model sizes.
For each fixed \(a\in H_i\) the points \(x,\sigma_a x\) are in the same block for a proportion tending to one.
For fixed \(a\notin H_i\) that proportion tends to zero.
One can choose the partitions separately on the same models for the finitely many groups, by first fixing the shapes for all the tests and then going far enough in the approximation.

At a root \(x\) let \(\pi_x(rH_i)\) be the block for \(H_i\) containing \(\sigma_{r^{-1}}x\), tagged by \(i\), using fixed representatives.
On any finite test the assignments are injective and satisfy
\[
                         \pi_{\sigma_s x}(s y)=\pi_x(y)
\]
outside a vanishing fraction of roots.
Indeed the two points being compared differ, up to the multiplication errors, by a fixed element of \(H_i\) when the cosets agree and by a fixed element outside it for distinct cosets of the same family.
For example if \(r'H_i=srH_i\) then \(r'^{-1}sr\in H_i\).
This is the [finite-site construction of C460 (6)](Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product).
Explicitly one may act on \(X\) times the group of configurations on these finitely many block labels with values modulo \(q\), where \(q\rightarrow\infty\).
The group elements permute the first coordinate, and the tested lamps add one at the assigned coordinate for the current root.
Use arbitrary assignments at bad roots.
The displayed equality gives covariance on good tests and lamp additions commute.
Collecting a fixed word incurs only a vanishing fraction of bad roots.
A nontrivial group component moves almost every root, while a nonzero lamp configuration with trivial group component moves every configuration over each good root for sufficiently large \(q\).
This proves the assertion, including when some of the coset spaces are finite.

For any one of the given groups \(H=H_i\), put \(B=L\rtimes H\).
This is amenable as an extension of abelian groups.
By [C454 (1)](Yin_C_A0454_v1.md#statement),
\[
                      E_{L\rtimes G}\cap U_B=E_B .                   \tag{2}
\]
Here \(E_B\) is the Ore division ring of \(\mathbb CB\).
Indeed the ring has no zero divisors by taking the least \(H\)-term in a translation invariant order, since the coefficient ring \(\mathbb CL\) is a domain and the action uses automorphisms.
One obtains the order by embedding \(H\) into its rational vector space and ordering in a basis.
Each nonzero polynomial is an affiliated unit by [amenable kernel localization](Yin_C_A0001_v2.md#rational-kernel-localization) and [passage beyond finite generation](Yin_C_A0001_v2.md#passage-beyond-finite-generation), since its group-ring kernel is zero.
Two nonzero polynomials have a common nonzero right multiple by applying both to the span of a sufficiently invariant finite Følner set.
Both images have the size of that set as dimension, and the union of the translates used by the two polynomials has size less than twice that dimension.
The left assertion follows by taking adjoints.
The fractions thus form a division ring inside \(U_B\), closed under adjoints and relative inverses, and distinct fractions have rank distance one.
This proves the identification.

### Isolating one coset

Assume the mixed difference in (1) vanishes and fix an index \(i\).
Put \(H=H_i\) and
\[
              Z=g_i^{-1}\prod_{j\ne i}\delta_j u .
\]
This belongs to \(E_{L\rtimes G}\) by trace-preserving subgroup inclusion, which preserves relative inverses and rank distances.
It lies in \(U_B\) by the [fixed point argument of C1934](Yin_C_A1934_v1.md#two-mixed-differences).
Indeed it uses no lamps of index \(i\) and commutes with the lamp at \(H_i\).
The bounded right spectral cutoffs of \(Z\) still commute with that lamp.
Conjugation moves every label with group component outside \(H_i\) to a label with a nontrivial lamp of index \(i\).
Thus each cutoff belongs to the group von Neumann algebra with acting group \(H_i\) and the other lamp families, and one passes to the limit in measure.
The formula defining \(Z\) already uses only the other families, so it lies in the rank closure of the extension with family \(i\) deleted.
Apply (2) with that family deleted, and omit it in the remainder of this step.

Choose a left fraction \(bZ=p\) with \(b\ne0\) and \(b,p\) in the group ring of the remaining lamps extended by \(H\).
Choose a finitely generated subgroup \(A\le H\) containing the acting labels of both \(b,p\).
Write \(V\) for the remaining lamp variables and order the free abelian group \(A\) lexicographically.
Expand this fraction as
\[
                      Z=\sum_{h\in A} F_h(V)h,\qquad
                      F_h\in\mathbb C(V),                           \tag{3}
\]
using well-ordered support and the multiplication \(h f=\alpha_h(f)h\) with \(\alpha_h\) the shift of variables.
For clarity, invert the least monomial of \(b\) on the left, then invert the resulting \(1+c\) by its geometric series.
The finite support of \(c\) consists of strictly positive elements of \(A\).
The monoid they generate is well ordered and each element has only finitely many expressions as a sum of these generators up to order.
Indeed induct on the number of ordered coordinates, bounding the counts of generators positive in the first coordinate for each fixed first coordinate, then using the generators with zero first coordinate on the remaining ones.
At each fixed first coordinate the allowed tails form a finite union of translates of well-ordered sets.
Consequently the convolutions in this construction are coefficientwise finite, also on combining finitely many such monoids and translates.
Common left multiples of denominators show that the expansion respects equality and addition of fractions.
It is injective by multiplication by the original denominator.
The same construction commutes with injective equivariant substitutions into larger lamp families.

For \(j\ne i\) put \(a_j=g_i^{-1}g_jH_j\), \(d_j=H_j\), both sites in \(G/H_j\).
Before expansion \(Z\) is obtained from \(g_i^{-1}u\) by the commuting differences associated to \(X\mapsto v_{j,a_j}Xv_{j,d_j}^{-1}\).
Replace one family \(j\) by two independent families \(s,t\).
Substituting \(s,t\) or their sitewise product \(st\) for this family gives three injective group maps into the enlarged group, preserving the trace and the original \(u\).
The identity \(1-T_sT_t=(1-T_s)+T_s(1-T_t)\) therefore gives
\[
          F_h(st)=F_h(s)+\frac{s_{a_j}}{s_{h d_j}}F_h(t).           \tag{4}
\]
The other families are held fixed.
This is an identity of rational functions by (3), with common denominators available in the enlarged amenable subgroup.

When \(a_j=h d_j\), the constant Laurent coefficient in the independent variables \(s\) on both sides gives \(F_h(t)=0\).
Indeed multiplication of \(s\) by \(t\) does not change that coefficient in an iterated Laurent expansion.
Otherwise interchange \(s,t\) in (4).
It follows that \(F_h(s)/(1-s_{a_j}/s_{h d_j})\) is independent of \(s\), since it agrees with the same expression in disjoint indeterminates \(t\).
Doing this for every family gives
\[
            F_h(V)=c_h\prod_{j\ne i}
                   \left(1-\frac{v_{j,a_j}}{v_{j,h d_j}}\right),
                 \qquad c_h\in\mathbb C .                            \tag{5}
\]
Take \(c_h=0\) whenever a factor vanishes.
The scalar series \(\sum c_h h\) has well-ordered support.
It suffices to find a rational function on \(A\) agreeing with these coefficients at every \(h\) where all factors are nonzero.

### A rational series on a larger abelian group

Let \(J\) consist of those \(j\ne i\) for which \(a_j\) belongs to the \(A\)-orbit of \(d_j\).
For \(j\in J\) choose \(h_j\in A\) with \(a_j=h_j d_j\).
Write the quotient by the stabilizer as a direct sum
\[
        A/(A\cap H_j)=P_j\oplus Q_j,\qquad
        h\longmapsto(\lambda_j(h),\nu_j(h)),
\]
with \(P_j\) free abelian and \(Q_j\) finite, in additive notation.
Use \(X_j^p\) for the group monomial of \(p\in P_j\) and choose any character \(\chi_j\) of \(Q_j\).
Order \(A\oplus\bigoplus_{j\in J}P_j\) with \(A\) compared first and an arbitrary lexicographic order on the remaining coordinates.
The following well-ordered series belongs to the fraction field of the complex group ring of this larger free abelian group.
\[
       W_\chi=\sum_{h\in A} c_h h
          \prod_{j\in J}\left(1-
            \chi_j(\nu_j(h_j h^{-1})) X_j^{\lambda_j(h_j h^{-1})}
                          \right).                                   \tag{6}
\]
Each \(A\)-fiber is finite.

Assign to the variable at the site \(k d_j\), \(k\in A,\ j\in J\), the value
\[
                 m_{j,k d_j}
                    =\chi_j(\nu_j(k))X_j^{\lambda_j(k)} .
\]
The quotient ensures this is well defined.
For \(j\notin J,\ j\ne i\), assign the constants \(-1,1\) on the disjoint orbits of \(a_j,d_j\), respectively.
Assign \(1\) at all remaining sites.
Under this substitution the Laurent polynomial \(\alpha_l(F_h)\) from (5) has the same value for every \(l\in A\).
Indeed a shift multiplies both variables in each ratio on a common orbit by the same monomial with the same phase.
The value is \(2^{m-1-|J|}\) times the coefficient of \(h\) in (6), where \(m\) is the original list length.

To allow for a vanishing denominator, write \(b=\sum b_l(V)l\), \(p=\sum p_k(V)k\).
Use the coefficient identities
\[
                \sum_l b_l(V)\alpha_l(F_{l^{-1}k})(V)=p_k(V)
                          \qquad(k\in A).                            \tag{7}
\]
All terms are Laurent polynomials in the lamp variables by (5).
Replace each lamp variable \(v\) by its assigned monomial \(m_v\) times \(1+t w_v\), with independent indeterminates \(w_v\) and a formal parameter \(t\).
This substitution is injective on Laurent polynomials, since over the field of the \(X_j\) and \(t\) it is an invertible affine change of the independent variables.
Every term is regular at \(t=0\).
Take the least order \(d\) at \(t=0\) among the finitely many nonzero substituted \(b_l\).
At degree \(d\) in (7) only the constant terms of the shifted \(F\)'s contribute.
The degree \(d\) terms of \(b_l,p_k\) are polynomials in the \(w_v\) with Laurent polynomial coefficients in the \(X_j\).
Take a monomial in the \(w_v\) with nonzero coefficient in at least one of these degree \(d\) terms of \(b_l\).
Reading that same coefficient for every \(k\) shows that a nonzero Laurent polynomial times \(W_\chi\) is a Laurent polynomial.
This proves (6) without applying the original fraction at a singular specialization.

### Recovering the scalar coefficients

Split \(A\) into the finitely many fibers \(D\) of the homomorphism \((\nu_j)_{j\in J}\).
Restriction of (6) to one such fiber preserves rationality, by averaging twists by characters of this finite image with the weights from character orthogonality.
These twists multiply series coefficients by the corresponding characters and hence commute with expansion of fractions.
Now average the restricted series over all the independent \(\chi_j\).
On \(D\) a factor with \(\nu_j(h_j h^{-1})\ne0\) averages to one.
For the remaining indices, forming a set \(I_D\) independent of \(h\in D\), the result is
\[
          W_D=\sum_{h\in D} c_h h
                   \prod_{j\in I_D}
                       \left(1-X_j^{\lambda_j(h_j h^{-1})}\right).
                                                                        \tag{8}
\]
This series is rational.
The averaging step retains the actual stabilizers even for quotients with torsion.

For \(S\subseteq I_D\) put
\[
         \phi_S(h)=h\prod_{j\in S}X_j^{-\lambda_j(h)},\qquad
         x_S=\prod_{j\in S}X_j^{\lambda_j(h_j)} .
\]
Expanding the product in (8) expresses \(W_D\) as the sum with signs \((-1)^{|S|}\) of
\[
                   x_S\sum_{h\in D}c_h\phi_S(h) .
\]
Each inner sum is a series over the graph subgroup \(\phi_S(A)\), since the order compares \(A\) first.
Apply the [compatible linear retractions in C1419](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) over \(\mathbb C\) to the ambient free abelian group, the graph subgroups and their intersections, including the trivial group.
Use the order giving well-ordered supports, reversing the initial order in that construction if necessary.
The ambient retraction fixes \(W_D\) and sends each displayed term to \(x_S\) times a rational function on \(\phi_S(A)\).
Upon expansion this last term remains supported on \(x_S\phi_S(A)\).

Let \(r_D\in\operatorname{Frac}(\mathbb CA)\) be the term for \(S=\varnothing\) after retraction.
For \(h\in D\) with \(a_j\ne h d_j\) for every \(j\ne i\), every \(\lambda_j(h_j h^{-1})\), \(j\in I_D\), is nonzero.
Indeed the finite component is already zero for each such \(j\).
The label \((h,0)\) therefore belongs to none of the translated graph subgroups with \(S\ne\varnothing\).
Its coefficient in (8) is \(c_h\), so the coefficient of \(h\) in \(r_D\) is exactly \(c_h\).
Restrict the expansion of \(r_D\) to \(D\) by the same finite character averaging as before, and add these rational functions over all \(D\).
The result \(r\in\operatorname{Frac}(\mathbb CA)\) agrees with \(c_h\) at every required label.

### Finishing the induction

In the expansion (3), applying each map \(X\mapsto v_{j,a_j}Xv_{j,d_j}^{-1}\) multiplies the coefficient of \(h\) by \(v_{j,a_j}/v_{j,h d_j}\).
Thus (5) and the recovered coefficients give the exact identity
\[
                      \prod_{j\ne i}\delta_j(g_i r)
                             =\prod_{j\ne i}\delta_j u .
\]
Indeed after multiplication by \(g_i^{-1}\) both sides are fractions in the same Ore division ring, and their series agree, including at the labels killed by a factor.
Consequently \(u-g_i r\in E_G\) is killed by the product for the shorter list.
Induction from the empty list gives the inclusion in the last space of (1).
Each \(K_i\) lies in \(D_G\) by torus Fourier transformation on the finitely generated subgroup of each denominator.
Each \(g_iU_{H_i}\) is fixed by \(T_i\), as \(v_{i,H_i}\) commutes with the subgroup von Neumann algebra and its affiliated algebra.
These observations give the reverse inclusions and finish the proof.

### Scope of the descent step

The only use of soficity in the elimination is to obtain (2) for the isolated term, with the lamp families on the remaining list.
It suffices that (2) hold with \(H=H_i\) at each step of any one elimination order.
For another sufficient condition in place of soficity of the countable ambient group, assume the integral determinant bound with zero omitted for \(L\rtimes G\) and that each \(H_i\) embeds under some homomorphism of \(G\) to a sofic group, possibly different for each \(i\).
The bound passes to the extensions on shorter lists by subgroup inclusion.
Compose projection onto \(G\) with the chosen homomorphism.
The image of \(B\) is abelian and the intersection of \(B\) with the kernel is the abelian lamp group.
Hence [C728 (1)–(2)](Yin_C_A0728_v1.md#statement) gives (2) again.

There is a concrete obstruction if an output \(u\in R_G\) in the left side of (1) lies outside the last space for a finitely generated torsion-free \(G\).
At some step the isolated \(Z\) must then lie outside the Ore division ring, since all other steps of the induction still apply.
Write \(X=L'\rtimes G\) for the extension by the remaining lamps at that step and \(B=L'\rtimes H_i\).
The group \(X\) is torsion-free and finitely generated, using one lamp per remaining orbit and generators of \(G\).
We have \(Z\in R_X\cap U_B\), since the recursion subtracts only fractions and the isolation uses only finite operations.
At least one of the bounded elements \((1+Z^*Z)^{-1}\) and \(Z(1+Z^*Z)^{-1}\) in \(R_X\cap\mathcal N(B)\) lies outside \(D_B\), since division of the second by the first on the right recovers \(Z\).
Thus failure already gives a bounded obstruction to descent onto a split metabelian subgroup.

Even a single coset requires a subgroup comparison for this method.
For arbitrary finitely generated torsion-free groups the argument establishes neither (2) nor complete deletion.
The advantage of (1) in its stated range is that the hypotheses involve no supporting cosets for the other entries of a compatible linear system or the ranges of the finite-rank witnesses.

## Current assessment

[Selected decision](#decision-reviewed-output-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:15 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The equality (1) with arbitrary intersections and coefficients in the rank closure, the Fourier support consequence, the other sufficient hypothesis and the obstruction for general torsion-free groups. |
| argument | [Argument](#argument) | Sofic lamp extensions, descent, the Ore expansion, independent substitutions, leading terms, recovery on graphs, induction and the bounded obstruction. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of the unrestricted equation for affiliated outputs by the regular closure. |
| dependency | [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Subgroup descent (1) to an amenable subgroup of a sofic group, and finite partitions along the abelian subgroups. |
| dependency | [C460](Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | Finite-site permutation construction for the sofic extension, spelled out here for cyclic lamps. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Amenable kernel localization for a group-ring scalar and passage to arbitrary subgroups by finite supports. |
| dependency | [C1934](Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Fixed points of a lamp under conjugation give affiliation to the stabilizer group algebra when its family is otherwise absent. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible linear retractions within an ordered free abelian group, applied to graph subgroups and their intersections. |
| dependency | [C728](Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) | Comparison for the second sufficient hypothesis using a sofic image with abelian kernel on the selected subgroup. |
| support | [C2041](Yin_C_A2041_v1.md#isolating-one-summand) | The choice of independent infinite cyclic lamps and the space of abelian fractions. |
| support | [C763](Yin_C_A0763_v1.md#statement) | Comparison with a theorem on supports of the commutator witnesses. |

### Decision reviewed-output-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:23 |
| status | proved |
| reason | I accept the proof after independent review. The sofic hypothesis supplies descent to the indicated subgroup after each isolation. The graph retraction recovers precisely the coefficients still visible in the mixed difference. The last obstruction is conditional. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The equality (1) with arbitrary intersections and coefficients in the rank closure, the Fourier support consequence, the other sufficient hypothesis and the obstruction for general torsion-free groups. |
| argument | [Argument](#argument) | Sofic lamp extensions, descent, the Ore expansion, independent substitutions, leading terms, recovery on graphs, induction and the bounded obstruction. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of the unrestricted equation for affiliated outputs by the regular closure. |
| dependency | [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Subgroup descent (1) to an amenable subgroup of a sofic group, and finite partitions along the abelian subgroups. |
| dependency | [C460](Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | Finite-site permutation construction for the sofic extension, spelled out here for cyclic lamps. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Amenable kernel localization for a group-ring scalar and passage to arbitrary subgroups by finite supports. |
| dependency | [C1934](Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Fixed points of a lamp under conjugation give affiliation to the stabilizer group algebra when its family is otherwise absent. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible linear retractions within an ordered free abelian group, applied to graph subgroups and their intersections. |
| dependency | [C728](Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) | Comparison for the second sufficient hypothesis using a sofic image with abelian kernel on the selected subgroup. |
| support | [C2041](Yin_C_A2041_v1.md#isolating-one-summand) | The choice of independent infinite cyclic lamps and the space of abelian fractions. |
| support | [C763](Yin_C_A0763_v1.md#statement) | Comparison with a theorem on supports of the commutator witnesses. |
| review | [R2013](../audits/reviews/Yin_R_A2013_v1.md#finding) | Independent verification of the full statement and proof, including the use of C131 for the unrestricted equation, the other sufficient hypothesis and the bounded obstruction. |
