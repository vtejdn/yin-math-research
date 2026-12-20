---
author: Yin
---

# Which labels must carry a random coefficient in a rank-one boundary?

A complementary rank-one boundary gives a right inverse of a divergence row with a finite tensor constraint.
We show that a possible counterexample to strong Atiyah can be tested where every such inverse requires large tails on a set of labels generating a finite-index subgroup.
On a particular marking this means every label.
The test uses the same finite tensors on every orbit, and an exact finite-support property for deterministic entries.

## Statement

### A restriction on the random labels

Use the setting and hypotheses of [C941](Yin_C_A0941_v1.md#a-projection-and-its-translates).
In addition suppose \(G\) is finitely generated and
\[
                        \langle g:p(g,e)\ne0\rangle=G.             \tag{1}
\]
On a fixed finite marking \(S\) consider, in the same Gaussian algebra over \(G\), the equations
\[
       \sum_{s\in S}(\lambda_{s^{-1}}-I) Z_s=I,\qquad
             Z_s F\in\mathcal D(H\otimes_{\mathbb C}H),\qquad
             Z_s\in L^0(\mathcal Q),\qquad F=\mathcal D(a\otimes b).
                                                                      \tag{2}
\]
Here \(H=\ell^2(G)\), \(\mathcal D\) uses the linear Gaussian rows of [C936](Yin_C_A0936_v1.md#two-gaussian-fields), and the tensor product required in (2) is algebraic.
Write \(M=\mathcal N(G)\).
Given any solution, let \(S_*\) consist of those \(s\) for which
\[
       \liminf_{t\to\infty}
           t\,\tau_{\mathcal Q}\big((|d Z_s e|-tI)_+\big)>0
                     \quad\text{for every } d,e\in L^0(M)^\times . \tag{3}
\]
The value may be infinite.
Then
\[
               S_*=\{s:Z_s\notin L^0(M)\}
                   =\{s:Z_s\notin\mathbb C G\},\qquad
                            [G:\langle S_*\rangle]<\infty .           \tag{4}
\]
In particular a component in \(S_*\) cannot be made square integrable by a pair of fixed deterministic injective weights.

More generally if \(A\) is any finite matrix over \(\mathbb C G\) with columns indexed by \(S\) and \(A Z\) is deterministic, then \(k=A Z\) is a group-ring column and
\[
        k\,\ell^1_0(G)\ \subseteq\
                    \overline{A\,\ell^1(G)^S}^{\,\ell^1}.             \tag{5}
\]
Here \(\ell^1_0(G)\) is the space of absolutely summable functions of sum zero, all products are left convolution by the indicated coefficients, and closure is in the finite sum of the output spaces.

### Conditional implication for the two torsion-free questions

Consider either [all torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) or [finitely presented torsion-free groups](../tasks/Yin_T_A0004_v2.md#contract).
If the complex strong Atiyah assertion in the chosen class fails, the following holds for every integer \(l\ge2\).

There is a finitely generated torsion-free group \(G=G_0*F_l\) in the same class and a projection as above in the actual star-regular closure of \(\mathbb CG\) satisfying (1).
Here \(F_l\) has free basis \(u_1,\ldots,u_l\), with \(u_l\) the last letter used in C941.
For an inclusion-minimal finite generating set \(S_0\) of \(G_0\), use the marking
\[
                        S=S_0\cup\{u_1,\ldots,u_l\}.
\]
There are positive bounded \(\zeta,\gamma\) on the complementary supports in C941 for which (2) has a solution.
For these data **every** solution satisfies (3) on all of \(S\).
Moreover every nonzero scalar combination
\[
                               \sum_{j=1}^l c_j Z_{u_j}
\]
satisfies (3) in place of \(Z_s\), for arbitrary complex coefficients not all zero.

Conversely, existence of (2) for any such data in the chosen class would contradict complex strong Atiyah.
We do not establish existence, or exclusion of solutions with the required large tails.

## Argument

### All orbits in the same space of summable functions

For a finite tensor \(w'\in H\otimes_{\mathbb C}H\) and a pair \(j,k\in G\) form
\[
                    R_{j,k}(w')(g)=w'(g j,g k).
\]
This is in \(\ell^1(G)\) by Cauchy–Schwarz on the simple summands.
It intertwines the simultaneous left shifts with left convolution.
Write \(w=a\otimes b\).
We claim
\[
           \overline{\operatorname{span}}\{R_{j,k}(w):j,k\in G\}
                              =\ell^1_0(G)                          \tag{6}
\]
in the \(\ell^1\) norm.
Indeed \(a\) has right cyclic space \(pH\) and \(b\) has right cyclic space \(qH\).
Inverting indices takes right multiplication by \(p\) on the trace Hilbert space to left multiplication by the transpose of \(p\), which is \(p\) by reality and self-adjointness.
Use [C157](Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) for the left cyclic spaces of the two positive operators.
The same reasoning for \(q\) and complex conjugation on the second vector gives the other space, since \(q\) too is real.
Thus the two spaces are bilinearly orthogonal.
Every \(R_{j,k}(w)\) has sum zero.

A bounded function \(h\) annihilating the displayed span under the bilinear pairing must satisfy
\[
                     \sum_g h(g)x(g)y(g)=0
                               \quad(x\in pH,\ y\in qH)
\]
by density of the two translation spans and continuity of the pairing.
Thus \(q M_h p=0\) for diagonal multiplication \(M_h\).
Transposition gives \(pM_h q=0\), so \(M_h\) commutes with \(p\).
Consequently \(h\) is constant by (1), comparing matrix entries along the generators as in [C935](Yin_C_A0935_v1.md#coordinate-blocks).
The annihilator criterion for closed subspaces of \(\ell^1\) proves (6).

### Combining rows of the solution

For a solution write \(Z_s F=\mathcal D(w_s)\).
By [C941 (2)–(3)](Yin_C_A0941_v1.md#equality-in-the-deterministic-algebra) and [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail), deterministic entries are precisely those in \(\mathbb CG\), and every other entry satisfies (3).
The algebraic image in (2) is stable under left group-ring multiplication by [C936 (2)](Yin_C_A0936_v1.md#the-two-isometries).
Hence any deterministic \(k=A Z\) has group-ring entries by C941.
By injectivity and the same equivariance, restricting the resulting tensor equality to each orbit gives
\[
             k R_{j,k'}(w)=A\big(R_{j,k'}(w_s)\big)_{s\in S}
                                                     \quad(j,k'\in G).
\]
The coefficient matrices are independent of the orbit.
Equation (6) and continuity of convolution imply (5).

Take \(L=\langle S_*\rangle\).
Use for \(A\) the divergence row on \(S_*\), with zero columns elsewhere.
Then
\[
               k=I-\sum_{s\notin S_*}(\lambda_{s^{-1}}-I) Z_s
                            \in\mathbb CG
\]
has augmentation one.
The map from \(\ell^1(G)\) to \(\ell^1(L\backslash G)\) summing along each \(Lg\) kills the entire right side of (5).
Applying it to \(k(\delta_g-\delta_e)\) therefore shows that the coset sums of \(k\) are invariant under every right translation.
They sum to one.
Thus there can be only finitely many cosets and every coset sum is \(1/[G:L]\).
This proves (4).

### Forcing full Fourier support as a generating set

Assume a failure in one of the two classes.
By [C779, test 3](Yin_C_A0779_v1.md#three-equivalent-tests), with torsion bound one, there is a finitely generated group \(G_0\) in that class and a nonzero noninjective scalar in the actual division closure of \(\mathbb Q G_0\).
Its kernel projection \(p_*\) is nonzero and proper by faithfulness and belongs to the actual complex star-regular closure by the relative inverse formula.
It has real entries.
Indeed complex conjugation on the group basis preserves the affiliated operations and fixes the rational group algebra.
It fixes every inverse of a fixed unit, hence the whole rational division closure pointwise, and preserves the kernel.

Choose the generating set \(S_0\) as in the statement and set \(K=G_0*F_{l-1}\).
We first arrange a real projection \(p_0\) on \(K\) whose identity column support generates \(K\).
Let \(h\in G_0\setminus\{e\}\) have \(p_*(h,e)\ne0\).
Use the finite list
\[
                   \mathcal L=\{u_i:1\le i<l\}
                                  \cup\{s u_1:s\in S_0\}.
\]
For \(v\in\mathcal L\) put \(B_v=v-v^{-1}\), and for real \(\epsilon\) set
\[
        U(\epsilon)=\prod_{v\in\mathcal L}
                         (I+\epsilon B_v)(I-\epsilon B_v)^{-1}
\]
in any fixed order.
These factors are real unitaries, norm analytic near zero, since \(B_v\) is skew-adjoint.
They lie in the division closure, and \(p_0=U(\epsilon)p_*U(\epsilon)^*\) is a real regular-closure projection by [the subgroup inclusion and regularity](Yin_C_A0417_v1.md#operations-and-limits).

For each \(v\) the coefficient at \(v h\) has derivative \(2p_*(h,e)\) at zero.
Indeed the derivative of the conjugation is twice the commutator of \(\sum_v B_v\) with \(p_*\).
A term with an inverse free letter has the wrong free syllable.
A positive free letter on the right of a \(G_0\) coefficient cannot end in \(h\) after that letter.
In the remaining terms the prefix and free letter determine \(v\) uniquely.
The original coefficient at \(h\) persists by continuity.
For a common sufficiently small nonzero \(\epsilon\), the support thus generates every \(v\) and \(h\), hence \(K\).
One can choose \(\epsilon\) rational.

Now apply [C941 (5)](Yin_C_A0941_v1.md#a-norm-identity-and-a-spectral-gap) with \(u=u_l\), for example with \(t=1/2\).
Every nonidentity label of \(p_0\) with nonzero coefficient still occurs, as does its left multiple by \(u_l\).
This gives (1).
The projection \(p\) belongs to the actual regular closure, since the conjugating unitary uses the inverse of \(I-tu_l\).
Free products with the indicated free groups preserve finite generation, finite presentability when required, and torsion-freeness by normal forms.

By [C157](Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking), applied to the projection \(q=I-p\), positive bounded vectors with the first support \(p\) and second support \(q\) occur in a rank-one boundary on this marking.
By [C936 (7)](Yin_C_A0936_v1.md#finite-rank-boundaries) there is a solution of (2).
No proper subset of the marking generates a subgroup of finite index.
If a free letter is missing, use its exponent map to \(\mathbb Z\).
If all free letters are present but an original generator is missing, the subgroup is \(G'_0*F_l\) with \(G'_0<G_0\) by minimality.
For \(h'\in G_0\setminus G'_0\), the cosets of the distinct powers of \(h'u_1\) are different by normal form.
Hence every solution requires (3) at each label.

### Taking derivatives along the free characters

Fix a solution.
Suppose \(\sum_i c_i Z_{u_i}\) is deterministic.
It belongs to \(\mathbb C G\) by the earlier argument.
Applying the orbit identity for this row and summing coefficients yields
\[
               \sum_i c_i\sum_g R_{j,k}(w_{u_i})(g)=0
                                                    \quad(j,k\in G), \tag{7}
\]
by (6).
Let \(n_i:G\to\mathbb Z\) be the exponent of \(u_i\), zero on \(G_0\) and on the other free letters, and \(D_i(t)\) multiplication by \(\exp(it n_i(g))\) on the group basis.
Apply the corresponding character to the orbit equation of (2) to get
\[
   \sum_g e^{it n_i(g)} a(gj)b(gk)
           =(e^{-it}-1)\sum_g e^{it n_i(g)} R_{j,k}(w_{u_i})(g).
                                                                      \tag{8}
\]
The right series is continuous by absolute summability, so its difference factor determines the derivative at zero.
There is no moment assumption on the orbit sequences.

On the left, the expression is the bilinear pairing of \(D_i(t)x\) with \(y\) for the corresponding translates \(x\in pH,\ y\in qH\).
Put
\[
                     p_i(t)=D_i(t)pD_i(t)^*,\qquad C_i=p_i'(0).
\]
The derivative exists in operator norm.
Indeed \(p_*\) on \(G_0\) is fixed by all these characters and the remaining factors of \(p\) involve only finite products, sums, adjoints and bounded norm inverses of norm differentiable functions.
Now \(qD_i(t)p=q(p_i(t)-p)D_i(t)\), which after division by \(t\) tends strongly to \(q C_i\), by strong continuity of \(D_i\).
Thus the derivative of the left side in (8) is the bilinear pairing of \(q C_i p x\) with \(y\), since \(q\) is a real orthogonal projection.
By (7) and density,
\[
                            q\Big(\sum_i c_i C_i\Big)p=0.
\]
The matrices \(C_i\) have vanishing diagonal corners by differentiating \(p_i(t)^2=p_i(t)\).
Also \(p_i(t)^{\mathsf T}=p_i(-t)\), so \(C_i^{\mathsf T}=-C_i\).
The **complex linear** transpose gives vanishing of the other corner too.
Hence \(\sum_i c_i C_i=0\).
The coefficient at \((g,e)\) is
\[
                       \mathrm i\,p(g,e)\sum_i c_i n_i(g)
\]
where the factor before \(p(g,e)\) is the imaginary unit.
By (1) the additive function \(\sum_i c_i n_i\) is zero on all of \(G\).
Its values on the free basis give \(c_i=0\) for every \(i\).
This contradiction for a nonzero combination proves the additional tail assertion, since the finite tensor condition is linear and C941 applies again.

Conversely, (2) gives the finite-rank boundary of [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) and hence failure of the complex assertion by [C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one).
The use of the larger group in the forward direction preserves membership in the chosen class.
It does not produce the stipulated projection or the required large tails on every original marking.

## Current assessment

[Selected decision](#decision-reviewed-random-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:16 |
| status | open |
| reason | Check what a common finite-rank solution of the orbit equations must do outside the deterministic algebra. Test every marking at a fully generating real projection, then choose a marking after a class-preserving enlargement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Group-ring closure of deterministic rows, the augmentation ideal inclusion, the finite-index constraint, the two class-level implications and the tail obstruction in every free direction. |
| argument | [Argument](#argument) | Orbit restrictions in the summable norm, the real transpose, coset sums, rational scalar, two unitary changes, irredundant marking, norm derivatives and the converse by the fixed boundary test. |
| dependency | [C941](Yin_C_A0941_v1.md#statement) | Finite-tensor detection in the diagonal orbit, deterministic characterization, coefficients after the last conjugation and tail alternative. |
| dependency | [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | The deterministic test at the critical liminf for every row of the given form. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Equivariance and the fixed-marking criterion in paired Gaussian rows. |
| dependency | [C935](Yin_C_A0935_v1.md#coordinate-blocks) | Commutation of a diagonal operator with a group projection. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Class-level reduction to a nonzero noninjective scalar in the rational division closure. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Actual subgroup inclusions and stability of the regular closure. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | Left cyclic spaces, complementary construction and equivalence to failure of the division-ring property. |

### Decision reviewed-random-labels

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:21 |
| status | proved |
| reason | All orbit restrictions together span the augmentation ideal after norm closure. Coset summation forces finite index, and character differentiation prevents scalar cancellation among the new free directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Group-ring closure of deterministic rows, the augmentation ideal inclusion, the finite-index constraint, the two class-level implications and the tail obstruction in every free direction. |
| argument | [Argument](#argument) | Orbit restrictions in the summable norm, the real transpose, coset sums, rational scalar, two unitary changes, irredundant marking, norm derivatives and the converse by the fixed boundary test. |
| dependency | [C941](Yin_C_A0941_v1.md#statement) | Finite-tensor detection in the diagonal orbit, deterministic characterization, coefficients after the last conjugation and tail alternative. |
| dependency | [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | The deterministic test at the critical liminf for every row of the given form. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Equivariance and the fixed-marking criterion in paired Gaussian rows. |
| dependency | [C935](Yin_C_A0935_v1.md#coordinate-blocks) | Commutation of a diagonal operator with a group projection. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Class-level reduction to a nonzero noninjective scalar in the rational division closure. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Actual subgroup inclusions and stability of the regular closure. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | Left cyclic spaces, complementary construction and equivalence to failure of the division-ring property. |
| review | [R900](../audits/reviews/Yin_R_A0900_v1.md#finding) | Both directions at the class level, including the enlargement, each fixed pair of weights, every solution, and the difference between general and constructed markings. |
