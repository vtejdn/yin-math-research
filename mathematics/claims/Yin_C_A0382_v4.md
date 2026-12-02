---
author: Yin
---

# Unbounded cyclic Schur descent through a common subgroup

## Statement

Let
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\quad
 b=I+3E_{12},\quad u=I+3E_{21},\quad
 H=\langle b\rangle,\quad T=\langle u\rangle,\quad R=\mathbb CV.
\]
All affiliated rings below have their canonical actual embeddings in U(V), and all group-ring coefficients are complex.
For a subgroup A, let \(R U(A)\) mean the space of finite sums of elements of R times elements of U(A) on the right, with no assertion that this space is a ring.

1. If \(A\le V\) satisfies
   \[
                      H\cap gAg^{-1}=\{1\}\qquad(g\in V),
   \]
   then, after choosing one representative for each double coset, the actual map
   \[
        \bigoplus_{HgA\in H\backslash V/A}U(H)\otimes_{\mathbb C}U(A)
          \longrightarrow U(V),\qquad x\otimes y\longmapsto xgy
   \]
   is injective on algebraic finite sums.
   Moreover, for every \(z_0\in V\) and \(f\in U(H)\),
   \[
                      fz_0\in R U(A)\quad\Longrightarrow\quad f\in\mathbb CH.
   \]
   In particular \(U(H)\cap R U(A)=\mathbb CH\).
   No division-ring, amenability or Ore assumption on A is required.

2. Put \(N=N_V(T)\).
   Let \(r\in U(T)\), \(a,B,C\in R\), and suppose \(f=a-BrC\in U(H)\).
   If \(C\in\mathbb C[N]w_0\) for some \(w_0\in V\), or if \(B\in w_0\mathbb C[N]\), then \(f\in\mathbb CH\).
   The restricted outer coefficient need not be a unit.
   In this V the normalizer N equals the centralizer of u.

3. The subgroup
   \[
                  P=\{p\in V:e_1^{\mathsf T}p=e_1^{\mathsf T}\}
   \]
   satisfies \(H\cap gPg^{-1}=\{1\}\) for every \(g\in V\), and
   \[
             w^{-1}Tw\subseteq P\quad\Longleftrightarrow\quad(w^{-1})_{12}=0.
   \]
   Under the hypotheses on f in assertion 2, either of the following conditions therefore suffices for \(f\in\mathbb CH\):
   \((w^{-1})_{12}=0\) for every \(w\in\operatorname{supp}C\), or
   \(w_{12}=0\) for every \(w\in\operatorname{supp}B\).
   The other outer coefficient and a remain arbitrary elements of R, and r may be unbounded or a zero divisor in U(T).

4. Set \(c=I+3E_{13}\), \(z=I+3E_{32}\),
   \(g_1=c^{-1}uc\), and \(g_2=(cz)^{-1}u(cz)\).
   The elements \(g_1,g_2\) lie in P and freely generate a free group of rank two.
   Consequently no subgroup of V containing both \(c^{-1}Tc\) and \((cz)^{-1}T(cz)\) has an Ore complex group algebra.
   Nevertheless \(C=c+cz\) meets the right-support condition in assertion 3.
   This C is not a unit of R, and its two labels do not lie in a single normalizer right coset.
   Thus assertion 3 applies with this C, any a and B, and every \(r\in U(T)\), including \((1-u)^{-1}\); one may take B equal to this same nonunit C.
   This is a conditional descent assertion, not an assertion that such a list supplies a nonzero f in U(H).

5. Separately, suppose \(r\in D(T)=\mathbb C(u)\), all subgroups \(w^{-1}Tw\), for \(w\in\operatorname{supp}C\), lie in \(A\le V\), and \(\mathbb CA\) is an actual Ore domain whose classical division ring is D(A).
   Then \(f=a-BrC\in U(H)\) implies \(f\in\mathbb C(b)\) by a common right scalar denominator.
   This implication does not require the conjugate-intersection hypothesis in assertion 1, but does not apply to arbitrary r in U(T).

No assertion establishes cyclic descent for arbitrary right labels or arbitrary noncyclic Schur denominators, the unrestricted rational intersection in the scaling HNN group, or its canonical matrix-rank integrality.
The complete proof is independently checked in the selected assessment below.

## Inputs

The [accepted opposite-root result](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) supplies the cyclic conjugate-intersection case and its actual ordered-cutoff model, without providing the new common-P conclusion automatically.
The [actual common cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) apply to finite lists in each actual affiliated coefficient algebra, including the noncommutative U(P).
The [earlier vertex proof](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) supplies the actual division ring D(V), scalar-fraction criterion, free-pair ideal mechanism and the retained Heisenberg Ore example used at their exact interfaces below.
The common-subgroup extraction, entry conditions, concrete free images and all new implications are proved here.
No affiliated conditional expectation or measure-limit passage is used to establish them.

## Argument

### Scope and retained inputs

Keep the actual arithmetic setting
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\quad
 b=I+3E_{12},\quad u=I+3E_{21},\quad
 H=\langle b\rangle,\quad T=\langle u\rangle,\quad R=\mathbb CV.
\]
All affiliated rings use their canonical actual embeddings in U(V).
The [opposite-root result](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) supplies the completed cyclic conjugate-intersection and bounded-expectation statements and the exact scope of its one-right-subgroup-leg injection.
The current argument explicitly extends the same cutoff mechanism to one possibly nonabelian common right subgroup.
It uses [C373's actual left and right cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings), rather than applying a conditional expectation to an unbounded product.
The new assembly and concrete common-subgroup application are covered by the independent finding selected below.

The conclusions concern arbitrary \(r\in U(T)\), \(a,B,C\in R\), and
\[
                              f=a-BrC\in U(H).               \tag{1}
\]
No boundedness, rationality or invertibility of r is assumed unless specified later.
The intended output under the stated support hypotheses is the stronger assertion \(f\in\mathbb CH\).
For the original Schur problem, one takes \(r=d^{-1}\) with nonzero \(d\in\mathbb CT\), including the unbounded inverse \((1-u)^{-1}\).
General noncyclic denominators and arbitrary right support remain outside the conclusions below.

### A common-subgroup injection and finite coefficient extraction

Let A be a subgroup of V such that
\[
                         H\cap gAg^{-1}=\{1\}
                              \qquad(g\in V).                \tag{2}
\]
Then multiplication is injective on the actual algebraic direct sum
\[
 \bigoplus_{HgA\in H\backslash V/A}
                U(H)\otimes_{\mathbb C}U(A)
        \longrightarrow U(V),\qquad x\otimes y\longmapsto xgy,
                                                               \tag{3}
\]
with one chosen representative for each double coset.
All sums are finite.
No division-ring, amenability or Ore hypothesis on A is required.

Here is the complete adaptation of the ordered-cutoff proof.
For all coefficients in one proposed finite relation, choose
\[
 \alpha=\left(1+\sum_i x_i x_i^*\right)^{-1/2}\in N_H,
 \qquad
 \beta=\left(1+\sum_i y_i^*y_i\right)^{-1/2}\in N_A.
\]
These are bounded positive affiliated units and make each \(\alpha x_i\) and \(y_i\beta\) bounded, by the actual finite-tracial cutoff construction.
The bounded terms for different double cosets have orthogonal Fourier supports in HgA.
Thus multiplication by \(\alpha\) on the left and \(\beta\) on the right separates the relation into its individual double-coset components.
The cutoffs are not commuted across g.

Condition (2) makes \((h,k)\mapsto hgk\) a bijection from \(H\times A\) to HgA.
The induced Hilbert-space unitary
\(\ell^2(H)\bar\otimes\ell^2(A)\to\ell^2(HgA)\)
sends the tensor of two bounded subgroup coefficients to their actual product vector.
This holds first for finite group-ring coefficients and then by L2 approximation and the bounded product estimate.
Represent the original tensor in a fixed component with its finitely many left factors complex-linearly independent.
Multiplication by the affiliated unit \(\alpha\) preserves their independence.
The corresponding Hilbert tensor identity therefore forces all right coefficients \(y_i\beta\) to vanish, hence all y_i vanish after cancellation of \(\beta\).
This proves (3), including noncommutative A and unbounded coefficient lists.

Write \(R U(A)\) for finite sums of group-ring elements times actual A-affiliates on the right; it is only a linear space here, not an asserted ring.
For every \(z\in V\) and \(f\in U(H)\),
\[
                         fz\in R U(A)
                              \quad\Longrightarrow\quad f\in\mathbb CH.
                                                               \tag{4}
\]
To see this, expand a supplied finite expression as \(fz=\sum_j q_j r_j\), where \(q_j\in V\) and \(r_j\in U(A)\), absorbing complex scalar coefficients into the r_j.
Choose decompositions
\[
 z=h_0g_0k_0,\qquad q_j=h_jg_jk_j,
 \qquad h_0,h_j\in H,\quad k_0,k_j\in A,
\]
using the chosen double-coset representatives.
Injectivity of (3) turns the actual relation in its g_0 component into the algebraic tensor identity
\[
                (fh_0)\otimes k_0
                    =\sum_{j:g_j=g_0}h_j\otimes k_jr_j.
                                                               \tag{5}
\]
The nonzero vector k_0 can be included in a basis of the finite-dimensional complex span of k_0 and the right factors on this line.
Choose a complex-linear functional on that span with value one at k_0.
Applying it to the second tensor factor gives \(fh_0\) as a finite complex linear combination of the h_j, so \(f\in\mathbb CH\).
This is finite algebraic coefficient extraction, not a trace or an expectation of the unbounded r_j.
In particular,
\[
                          U(H)\cap R U(A)=\mathbb CH.         \tag{6}
\]
The reverse inclusion in (6) is immediate from the constant right coefficient.

### One normalizer coset on either outer side

Let \(N=N_V(T)\), and suppose \(C\in\mathbb C[N]w_0\) for a single \(w_0\in V\).
Write \(C=\sum_j\gamma_j n_jw_0\), with \(n_j\in N\).
Actual conjugation gives
\[
 r n_j=n_j(n_j^{-1}rn_j),\qquad n_j^{-1}rn_j\in U(T).
\]
For cyclic T this is the measurable substitution \(r(u)\mapsto r(u^{\varepsilon_j})\), where \(\varepsilon_j\in\{1,-1\}\); no coefficient is moved without this conjugation.
Equation (1) consequently gives the exact ordered relation
\[
 f w_0^{-1}
    =a w_0^{-1}-\sum_j\gamma_j Bn_j(n_j^{-1}rn_j)
                         \in R U(T).                        \tag{7}
\]
The known opposite-root intersection allows A=T in (4), with z=w_0^{-1}, and proves \(f\in\mathbb CH\).
Neither C nor any sum of its coefficients is assumed to be a group-ring unit.

Symmetrically, if \(B\in w_0\mathbb C[N]\), take adjoints in (1).
Then \(B^*\in\mathbb C[N]w_0^{-1}\), \(r^*\in U(T)\), and
\(f^*=a^*-C^*r^*B^*\in U(H)\).
The right-coset result just proved puts \(f^*\), and hence f, in \(\mathbb CH\).
All inverses and adjoints here are actual affiliated operations.

In this particular V, N equals the centralizer of u.
An element normalizing the infinite cyclic T conjugates u to \(u^{\pm1}\), and reduction of \(nE_{21}n^{-1}=\pm E_{21}\) modulo three excludes the minus sign because \(n\equiv I\pmod3\).
Thus every n in N commutes with the whole U(T).
For rational \(r=d^{-1}\), \(0\ne d\in\mathbb CT\), the right-coset case was already sufficient for scalar group-ring clearing:
if \(C=C_0w_0\), then
\[
                       f(w_0^{-1}d)=a w_0^{-1}d-BC_0\in R.
\]
The [earlier scalar-fraction criterion](Yin_C_A0382_v1.md#the-exact-first-possible-two-term-failure) therefore already gives \(f\in\mathbb C(b)\) in that rational case.
The present conclusion is the stronger polynomial membership and also permits every r in U(T), for which no group-ring denominator is assumed.

### A concrete common subgroup larger than the normalizer

Consider
\[
        P=\{p\in V:e_1^{\mathsf T}p=e_1^{\mathsf T}\}.
                                                               \tag{8}
\]
It is a subgroup, since the row condition is preserved by products and inverses.
For every \(g\in V\),
\[
                             H\cap gPg^{-1}=\{1\}.           \tag{9}
\]
Indeed let \(p\ne I\) lie in P, and write
\(p-I=3^kM\), where k is the minimum three-adic valuation of its nonzero integer entries.
This finite k is at least one, M is an integer matrix nonzero modulo three, and its entire first row is zero.
Since \(g,g^{-1}\equiv I\pmod3\), the leading matrix of
\(gpg^{-1}-I=3^k gMg^{-1}\)
reduces to M modulo three and is still nonzero there.
If this were \(b^\ell-I=3\ell E_{12}\) for \(\ell\ne0\), equality of the minimum valuations would force \(k=1+v_3(\ell)\).
After dividing the integer equality by \(3^k\), the right side reduces to a nonzero multiple of \(E_{12}\), whereas M has zero first row.
This is impossible, proving (9).
The division by the common integer power occurs before reduction; it is not division by a zero residue.

For a group element \(w\in V\),
\[
                w^{-1}Tw\subseteq P
                         \quad\Longleftrightarrow\quad (w^{-1})_{12}=0.
                                                               \tag{10}
\]
In fact \(u-I=3e_2 e_1^{\mathsf T}\), so the first row of
\(w^{-1}(u-I)w=3(w^{-1}e_2)(e_1^{\mathsf T}w)\)
is zero exactly when \((w^{-1})_{12}=0\), since \(e_1^{\mathsf T}w\ne0\).
Membership of the conjugate generator suffices for its whole cyclic subgroup.

Suppose every \(w\in\operatorname{supp}C\) satisfies (10).
Writing \(C=\sum_w\gamma_w w\), one has
\[
      BrC=\sum_w\gamma_w Bw(w^{-1}rw),
                 \qquad w^{-1}rw\in U(P).
\]
Thus (1) belongs to \(R U(P)\), and (6),(9) prove
\[
 \begin{split}
 &a,B,C\in R,\quad r\in U(T),\quad a-BrC\in U(H),\quad
   (w^{-1})_{12}=0\ (w\in\operatorname{supp}C)\\
 &\hspace{45mm}\Longrightarrow\quad a-BrC\in\mathbb CH.
 \end{split}                                                \tag{11}
\]
The outer a and B remain unrestricted in R, and r may be unbounded or a zero divisor in U(T).
Taking adjoints gives the symmetric sufficient condition
\(w_{12}=0\) for every \(w\in\operatorname{supp}B\), with arbitrary C.
Neither version assumes that the restricted outer coefficient is a unit.

### An actual two-subgroup case beyond Ore containment

Put \(c=I+3E_{13}\), \(z=I+3E_{32}\), and use right labels c and cz.
Both satisfy (10), as direct inversion gives
\((c^{-1})_{12}=((cz)^{-1})_{12}=0\).
Let
\[
      g_1=c^{-1}uc=u(I+9E_{23}),\qquad
      g_2=(cz)^{-1}u(cz)=z^{-1}g_1z.
\]
They belong to P and are not the same cyclic subgroup.
The bottom-right block map \(\pi:P\to SL_2(\mathbb Z)\) is a homomorphism, since matrices in P have block form \(\begin{smallmatrix}1&0\\v&A\end{smallmatrix}\).
Writing
\[
          X=\begin{pmatrix}1&3\\0&1\end{pmatrix},\qquad
          Z=\begin{pmatrix}1&0\\3&1\end{pmatrix},
\]
one gets
\[
                         \pi(g_1)=X^3,\qquad
                         \pi(g_2)=Z^{-1}X^3Z.                \tag{12}
\]
The pair X,Z freely generates by the explicit two-dimensional ping-pong proof retained in [C382 v1](Yin_C_A0382_v1.md#a-bounded-coefficient-list-that-cannot-be-cleared), with the coordinate block changed from 12 to 23.
In that free group, X cubed and its conjugate by Z freely generate: after adjacent equal-type powers are combined, expanding a reduced word leaves nonzero X blocks separated by uncancellable Z letters.
Therefore the two images in (12), and hence g_1,g_2 themselves, form a free pair.

If a subgroup A of V contains both \(c^{-1}Tc\) and \((cz)^{-1}T(cz)\), its group algebra cannot satisfy the Ore condition.
The [weighted free-pair left-ideal mechanism retained in C382 v1](Yin_C_A0382_v1.md#a-bounded-coefficient-list-that-cannot-be-cleared) gives
\[
                  \mathbb CA(2-g_1)\cap\mathbb CA(2-g_2)=0.
\]
The calculation in the free subgroup extends to A by left-coset decomposition, since multiplication on the right by either binomial stays within each such coset.
These are nonzero elements of the domain \(\mathbb CA\subset D(V)\), so the zero intersection contradicts left Ore; taking adjoints also excludes right Ore.
Thus there is no group-ring Ore subgroup of V containing both cyclic coefficient subgroups in this example.
Nevertheless P contains both and (11) applies to their arbitrary affiliated coefficients.
This is a concrete gain of the common-subgroup cutoff over scalar group-ring denominator clearing.

For instance \(C=c+cz=c(1+z)\) is permitted in (11).
It is not a unit of R: the Haar cyclic functional calculus makes the actual inverse of \(1+z\) unbounded at the point minus one, whereas every group-ring element is bounded, so no inverse in R can exist.
Multiplication by the group unit c cannot change this conclusion.
Its two labels cannot lie in one normalizer right coset, since their conjugate cyclic subgroups are distinct, as follows also from their free images in (12).
Taking B equal to this same C gives an explicit support class with neither outer coefficient a group-ring unit, while retaining every \(r\in U(T)\), including \((1-u)^{-1}\).
This is a conditional descent statement for all a; no existence of a nonzero Schur complement in U(H) is asserted merely by listing these coefficients.

### What actual Ore containment would give

There is a separate, weaker route when r is rational.
Suppose \(r\in D(T)=\mathbb C(u)\), the finitely many subgroups \(w^{-1}Tw\), for \(w\in\operatorname{supp}C\), all lie in a subgroup A of V, and \(\mathbb CA\) is an actual Ore domain with its classical division ring equal to D(A).
The actual subgroup inclusions put every \(w^{-1}rw\) in D(A).
A common right Ore denominator \(0\ne q\in\mathbb CA\) then makes all \((w^{-1}rw)q\) belong to \(\mathbb CA\), and
\[
                             (a-BrC)q\in R.
\]
If (1) holds, C382 v1's scalar-fraction result yields \(f\in\mathbb C(b)\).
This implication does not require the conjugate-intersection condition (2), but it does require the actual Ore and rational-coefficient hypotheses.
It cannot be applied to arbitrary r in U(T).

For comparison, the subgroup
\[
              A_0=\langle u,I+3E_{23},I+3E_{31}\rangle
\]
is the coordinate-swapped version of the Heisenberg centralizer in [C382 v1](Yin_C_A0382_v1.md#an-actual-arithmetic-rational-coefficient-family).
Conjugating by the integer matrix interchanging coordinates one and two normalizes V and carries that retained subgroup onto A_0.
Thus its nilpotent structure and its actual two-sided Ore localization are the same already established example under this automorphism, with no new Ore theorem assumed.
The right labels \(1,c,z\) have conjugate T subgroups in A_0, since
\[
             c^{-1}uc=u(I+3E_{23})^3,\qquad
             z^{-1}uz=u(I+3E_{31})^{-3}.
\]
Here the Ore argument applies to rational r; the stronger cutoff argument applies to every r because \(A_0\subset P\) and (9) holds.
The two-label example (12) is different: no Ore group-ring overgroup can cover those two right subgroups.

## Remaining interface and stopping boundary

The single normalizer-coset cases on either side are closed at the polynomial level, with exact finite-basis extraction and no unit assumption on the outer sum.
Multiple conjugate subgroups are also covered when they lie in one actual subgroup satisfying (2); the explicit entry condition (10) provides such a class through a non-Ore P.
For rational coefficients, separately verified Ore containment gives the already known scalar-fraction rationality route, with its precise denominator order.

For two unrestricted right labels \(w_1,w_2\), their individual conjugates of T each satisfy the cyclic intersection property from C382 v3.
That fact alone is not being promoted to condition (2) for the group they generate.
Outside the common-P or another verified common-subgroup condition, and without an actual Ore denominator, the needed independence and coefficient extraction for the two different right affiliated coefficient algebras remain unproved here.
No larger word search or unconditional matrix-denominator descent has been undertaken.
For the original HNN tensor problem, a proposed nonrational \(f(b)\) still needs \(f(b^2)\in D(V)\); this investigation produces no such example and no nonintegral canonical rank.

## Assessment history

### Decision common-subgroup-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:05 |
| status | open |
| reason | The common-subgroup injection and coefficient extraction, two normalizer-coset applications, actual parabolic entry conditions, non-Ore two-label control and separate rational Ore implication await independent whole-chain inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions with their actual subgroup hypotheses, arbitrary affiliated cyclic r, unrestricted permitted outer coefficients, explicit entry tests, non-Ore control and rational-only Ore comparison. |
| argument | [Argument](#argument) | Whole two-cutoff injection, finite tensor-coordinate extraction, ordered normalizer rewrites and adjoints, leading integer valuation proof, conjugate-generator entry calculation, actual free images, coset ideal extension, nonunit control and right Ore denominator. |
| dependency | [Accepted opposite-root input](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | Cyclic conjugate-intersection separation and the one-right-subgroup-leg cutoff mechanism, with the new common subgroup proof supplied here; no unbounded two-sided conclusion is inherited. |
| dependency | [Actual left and right cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | Correct finite-list bounded cutoff orders, actual inverse cancellation and subgroup affiliated operations, including noncommutative A. |
| dependency | [Actual vertex and scalar-fraction input](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) | Known actual D(V) division property and scalar group-ring denominator criterion only. |
| dependency | [Free-pair proof mechanism](Yin_C_A0382_v1.md#a-bounded-coefficient-list-that-cannot-be-cleared) | Explicit two-dimensional ping-pong and the weighted free-pair zero left-ideal intersection, transported to the new block and extended to every relevant overgroup by the proof here. |
| dependency | [Existing actual Ore example](Yin_C_A0382_v1.md#an-actual-arithmetic-rational-coefficient-family) | Only the retained Heisenberg centralizer and actual two-sided Ore fraction description, carried to A_0 by the explicit coordinate-swap automorphism. |

### Decision reviewed-common-subgroup-descent

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:22 |
| status | proved |
| reason | Independent whole-proof review verifies the common-subgroup extraction, arbitrary affiliated cyclic coefficient under the stated outer-support conditions, concrete non-Ore comparison and separate rational Ore implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions with their actual subgroup hypotheses, arbitrary affiliated cyclic r, unrestricted permitted outer coefficients, explicit entry tests, non-Ore control and rational-only Ore comparison. |
| argument | [Argument](#argument) | Whole two-cutoff injection, finite tensor-coordinate extraction, ordered normalizer rewrites and adjoints, leading integer valuation proof, conjugate-generator entry calculation, actual free images, coset ideal extension, nonunit control and right Ore denominator. |
| dependency | [Accepted opposite-root input](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | Cyclic conjugate-intersection separation and the one-right-subgroup-leg cutoff mechanism, with the new common subgroup proof supplied here; no unbounded two-sided conclusion is inherited. |
| dependency | [Actual left and right cutoffs](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | Correct finite-list bounded cutoff orders, actual inverse cancellation and subgroup affiliated operations, including noncommutative A. |
| dependency | [Actual vertex and scalar-fraction input](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) | Known actual D(V) division property and scalar group-ring denominator criterion only. |
| dependency | [Free-pair proof mechanism](Yin_C_A0382_v1.md#a-bounded-coefficient-list-that-cannot-be-cleared) | Explicit two-dimensional ping-pong and the weighted free-pair zero left-ideal intersection, transported to the new block and extended to every relevant overgroup by the proof here. |
| dependency | [Existing actual Ore example](Yin_C_A0382_v1.md#an-actual-arithmetic-rational-coefficient-family) | Only the retained Heisenberg centralizer and actual two-sided Ore fraction description, carried to A_0 by the explicit coordinate-swap automorphism. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0327_v1.md#whole-common-subgroup-finding) | All five assertions, every argument and dependency interface, both outer-side conditions, concrete examples and exact remaining boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-common-subgroup-descent)
