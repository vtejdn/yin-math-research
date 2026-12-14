---
author: Yin
---

# An identity augmentation with the same nullity and the same determinant class

The main agent for Yin developed this construction on 14 December 2026 UTC for [S30](../strategies/Yin_S_A0030.md#mechanism).
It combines the [lifted triangle presentation of Milnor](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) with the [relator calculation of C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity).
The tensor factor has full augmentation and regular rank one.
It need not be a projection.

## Statement

Let \(\Gamma\) be the torsion-free full lift of the hyperbolic triangle group of parameters \(2,3,7\) and \(t=2^m\) with \(m\ge1\).
For a discrete group \(G\), \(k\ge1\) and \(A\in M_k(\mathbb CG)\) set
\[
           J=G\times\Gamma^m,\qquad L=k+\|A\|_{\ell^1}.
\]
The coefficient norm is the sum of absolute coefficients over all entries and labels.
Write \(\nu\) for kernel dimension and \(\mathcal P\) for the integral of the logarithm over positive singular values in left convolution with the trace summed on matrix diagonals.
Use \(\varepsilon\) for augmentation.

There is an explicit matrix \(T=T(A,t)\in M_{kt}(\mathbb CJ)\) with the following properties.
It is positive in every unitary representation and integral for integral \(A\).
It becomes the identity on **killing just \(\Gamma^m\)**.
In particular \(\varepsilon T=I_{kt}\).
We have
\[
 \begin{split}
        \nu_J(T)&=(t-1)\nu_G(A),\qquad
             \|T\|_{\ell^1}\le 8t^{64}L^2,\\
        \mathcal P_J(T)&=2(t-1)\mathcal P_G(A)+e(A,t),\\
              |e(A,t)|&\le C k\log(2t L)
 \end{split}                                                       \tag{1}
\]
with \(C=80\).
The second equality means a sum in \([-\infty,\infty)\) with a separately defined finite real term.
A reducing part of \(T\) has exactly \(t-1\) times the spectral measure of \(A^*A\).
If \(A\) has a bounded regular inverse, then so does \(T\).

At \(t=2\) one has the very same nullity and the same determinant-class status, including for singular inputs.
Torsion-freeness is preserved, and more generally the least common multiple of the finite subgroup orders is unchanged.
Consequently the following tests suffice in the respective classes of groups.

* For [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract), it suffices to test positive square complex matrices with identity augmentation for the respective nullity lattices.
* For [A0006](../tasks/Yin_T_A0006_v2.md#contract), the individual and the size and coefficient lower-bound questions are each equivalent to their restrictions to positive integral matrices of identity augmentation.
  This holds for all groups and separately for torsion-free groups.
  The assertion also holds for uniform lower bounds on fixed templates and for the corresponding tests restricted to injective inputs.
* For the lower bound \(\mathcal P\ge0\) in either class, the same restriction suffices if all sizes are tested.

The equivalences are over group classes, allowing the indicated enlargement.
They make no assumption on [the half projection in C500](Yin_C_A0500_v1.md#statement) or on the validity of any of the lattice or lower-bound conjectures.

## Argument

### A relator matrix with unimodular augmentation

Use generators \(a,b,z_0\) of \(\Gamma\) with
\[
                        a^2=b^3=z_0^7=abz_0=c .
\]
This is the [presentation and central generator in Mil75, Lemma 3.1](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation).
Here \(1/2+1/3+1/7<1\).
The common value \(c\) generates the infinite cyclic covering kernel.
The group is torsion-free by the line action in [C194](Yin_C_A0194_v1.md#an-explicit-perfect-marking), recalled here at these parameters.
Indeed lift the boundary circle action along paths of orientation-preserving hyperbolic isometries starting at the identity.
Path lifting and homotopy invariance give a homomorphism of the universal cover into increasing homeomorphisms of the line.
The projected action on the circle is faithful, since a Möbius map fixing the boundary is identity.
The generator of the covering kernel acts by a full translation, by lifting the path of rotations through one turn.
The lifted action is therefore faithful, and an increasing homeomorphism of finite order cannot move any point in either direction.

We have \(z_0=b^{-1}a\), so \(z=ab^{-1}\) is conjugate to \(z_0\) and \(z^7=c\).
Put \(P_j(g)=\sum_{i=0}^{j-1}g^i\) and form
\[
 W_0=\begin{pmatrix}
          P_2(a)&-P_3(b)\\
          -P_7(z)&P_3(b)+P_7(z)z
     \end{pmatrix},\qquad
 C_0=\varepsilon W_0=\begin{pmatrix}2&-3\\-7&10\end{pmatrix}.
\]
This is the relator row construction for the differences \(a^2-b^3\) and \(b^3-z^7\).
Indeed \(z-1=(a-1)-z(b-1)\), whence
\[
                      W_0\binom{a-1}{b-1}=0 .
\]
Since \(a\) has infinite order, \(a-1\) is injective by Fourier transformation on its cyclic subgroup and right-coset decomposition.
Thus this column has regular rank one and \(W_0\) has rank at most one.
The first entry \(1+a\) is also injective by the same argument, so the rank is one.
The determinant of \(C_0\) is \(-1\).
In particular \(\Gamma\) is perfect, since \(a,b\) generate and these two exponent rows span \(\mathbb Z^2\).

Let
\[
                  W=C_0^{-1}W_0,\qquad S=W^*W .
\]
Then \(\varepsilon S=I_2\) and \(\operatorname{rk} S=1\).
The inverse matrix \(C_0^{-1}\) has rows \((-10,-3)\), \((-7,-2)\).
The two rows of \(W_0\) have coefficient sums in absolute values at most five and seventeen, respectively, so
\[
                 \|W\|_{\ell^1}\le170,\qquad
                 \|S\|_{\ell^1}\le 2^{16}.                         \tag{2}
\]
Also \(\mathcal P(S)>-\infty\).
Indeed the logarithm of \(|1+a|\) is integrable since its circle function has just one simple zero.
By the [equal-rank submatrix comparison in C509](Yin_C_A0509_v1.md#stabilization-and-iteration) this suffices for \(W_0\).
The comparison uses just the inclusion of the selected input and restriction of the output, with rank one on both sides.
Multiplication by the invertible constant \(C_0^{-1}\) decreases positive singular values by at most the factor \(\|C_0\|\), by comparison of the Gram forms.
In fact the integral of \(\log|1+e^{i\theta}|\) against normalized circle measure is zero.
Indeed the integrals of \(\log|1-z|\) and \(\log|1+z|\) are equal by rotation and their sum is the integral of \(\log|1-z^2|\), which equals the former by invariance of Haar measure under squaring.
Since \(\|C_0\|\le22\), squaring the singular values gives \(\mathcal P(S)\ge-2\log22\).

On \(\Gamma^m\) take \(S_t=S^{\otimes m}\) with independent group coordinates.
The support \(p_t\) of \(S_t\) is the tensor product of the supports and has trace one.
The trace is not divided by \(t\).
On \(p_t\) the spectral measure is the product of the positive spectral measures pushed forward by multiplication, by the spectral theorem and the product trace.
Thus
\[
       \varepsilon S_t=I_t,\qquad \|S_t\|_{\ell^1}\le t^{16},
       \qquad \mathcal P(S_t)=m\mathcal P(S).                       \tag{3}
\]

### The reducing summands

Set
\[
 \begin{split}
       F &= A\otimes(I_t-S_t)+I_k\otimes S_t,\\
       T &= F^*F + I_k\otimes S_t^2(I_t-S_t)^2.                     \tag{4}
 \end{split}
\]
These are group-ring expressions on the direct product.
The added term is a square of a selfadjoint matrix, giving the positivity, and (3) gives the specialization to the identity.
We have
\[
   \|F\|_{\ell^1}\le 2L t^{16},\qquad
   \|T\|_{\ell^1}\le 4L^2 t^{32}+4k t^{64}
                                   \le8t^{64}L^2 .
\]
On \(I_k\otimes(1-p_t)\), (4) acts as \(A^*A\) tensored with the identity of that corner.
This proves the spectral measure assertion.

The other summand is described by the positive spectral parameter \(\lambda\) of \(S_t\).
There its matrix function is
\[
           T_\lambda=((1-\lambda)A+\lambda I_k)^*
                         ((1-\lambda)A+\lambda I_k)
                       +\lambda^2(1-\lambda)^2 I_k .
\]
If \(|1-\lambda|<1/(2L)\), then the first factor before taking the Gram matrix differs from the identity by at most \(1/2\) in operator norm.
Consequently \(T_\lambda\ge I_k/4\) there and \(\lambda\le3/2\).
Outside that interval the last term is at least \(\lambda^2/(4L^2)\).
In both cases
\[
             \frac{\lambda^2}{9L^2}I_k\ \le\ T_\lambda\
                         \le 8t^{64}L^2 I_k                         \tag{5}
\]
on the spectrum.
Thus the second summand has zero kernel.
If \(A\) has a bounded inverse, the first term of \(T_\lambda\) is bounded below uniformly also on a neighborhood of \(\lambda=0\) by norm continuity.
This and (5) prove the assertion about bounded inverses.

Define \(e(A,t)\) to be the logarithmic trace on that second summand.
The trace there is integration against the positive spectral measure of \(S_t\) of mass one, with the original \(k\)-coordinate group trace on the other factor.
For example this follows first for polynomial tests by the tensor product trace and then for bounded Borel tests by the spectral theorem.
Truncating the logarithm below and using (5) and (3) gives
\[
  2k m\mathcal P(S)-k\log(9L^2)
      \ \le\ e(A,t)\ \le\ k\log(8t^{64}L^2).
\]
Since \(m=\log_2 t\) and \(\mathcal P(S)\ge-2\log22\), these imply (1) with \(C=80\).
The logarithmic trace on the first summand equals \(2(t-1)\mathcal P_G(A)\), with zero omitted.
In particular no cancellation of two infinite logarithms is used.

### Consequences for testing lower bounds and ranks

Each finite subgroup of \(J\) projects trivially to the torsion-free factor.
Its order therefore occurs already in \(G\), and the reverse inclusion is immediate.
Given a rectangular complex matrix one may pad to a square with zero rows or columns, changing the nullity by just an integer.
At \(t=2\) equation (1) preserves that square nullity exactly.
This proves the two claims about the rank lattices.

For individual finiteness of the integral logarithm, (1) is an equivalence even with the requirement of injectivity.
If on the restricted matrices a nonnegative function \(F(n,b)\) bounds \(-\mathcal P\) for size \(n\) and coefficient norm at most \(b\), then on the original class
\[
   -\mathcal P_G(A)\le
         \tfrac12 F(2k,8\cdot 2^{64} L^2)+40 k\log(4L) .          \tag{6}
\]
A bound in the exact norm can first be maximized over smaller integer norms.
For group-dependent bounds use the bound for \(G\times\Gamma\) on the right, which is one fixed group for all \(A\) on \(G\).
For a fixed word template on the left, (4) at \(t=2\) is one fixed word template in two extra letters with the same specialization for all \(G\).
Even if the template is tested on arbitrary new markings, the sum of squares in (4) remains positive and its augmentation is still the identity.
An input that is injective gives an injective specialization on each required product group.
The converse implications are restrictions of the tests.
Finally if \(\mathcal P_G(A)<0\), take \(t\) through the powers of two.
The negative first term of (1) dominates the logarithmic error for large \(t\), including the case \(-\infty\).
This gives the assertion on nonnegativity.

This operation changes the matrix and the group.
It is not a reduction by the stable integral changes of basis tested in [C506](Yin_C_A0506_v1.md#statement).
In particular no fixed-size compression of a growing family follows from (6).

## Current assessment

[Selected decision](#decision-reviewed-identity-augmentation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:51 |
| status | open |
| reason | The rank-one correction, complement estimate and all tests of the conjectures await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity specialization, quantitative nullity and logarithm formulas, inverse, group classes and equivalent tests. |
| argument | [Argument](#argument) | Whole proof including (1)–(6), elementary relator rows, spectral measures, the two lower bounds and the template quantifiers. |
| dependency | [Mil75](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Full lifted triangle presentation, central generator and the given parameters. |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank submatrix argument for the first entry of the relator matrix. |
| support | [C194](Yin_C_A0194_v1.md#an-explicit-perfect-marking) | Faithful lifted circle action for the same covering group, here applied to a different third parameter. |
| support | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Precedent for using the relations to obtain small regular rank and large augmentation rank. |
| support | [C506](Yin_C_A0506_v1.md#statement) | Scope of the earlier elimination obstruction. |

### Decision reviewed-identity-augmentation

| Field | Value |
| --- | --- |
| date | 2026-12-14T05:25 |
| status | proved |
| reason | The unimodular relator rows give regular rank one. On the complementary tensor summand the logarithm is bounded on both sides by the estimate for the positive spectral parameter. The estimates preserve nullity at size multiplier two and detect divergence, injectivity and the stated lower-bound tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Identity specialization, quantitative nullity and logarithm formulas, inverse, group classes and equivalent tests. |
| argument | [Argument](#argument) | Whole proof including (1)–(6), elementary relator rows, spectral measures, the two lower bounds and the template quantifiers. |
| dependency | [Mil75](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Full lifted triangle presentation, central generator and the given parameters. |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank submatrix argument for the first entry of the relator matrix. |
| support | [C194](Yin_C_A0194_v1.md#an-explicit-perfect-marking) | Faithful lifted circle action for the same covering group, here applied to a different third parameter. |
| support | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Precedent for using the relations to obtain small regular rank and large augmentation rank. |
| support | [C506](Yin_C_A0506_v1.md#statement) | Scope of the earlier elimination obstruction. |
| review | [Independent finding R505](../audits/reviews/Yin_R_A0505_v1.md#finding) | All constructions, constants, singular spectra, group classes and implications, including injectivity on the required product tuples. |
