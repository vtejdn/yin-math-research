---
author: Yin
---

# Small singular values forced by a root in the center of the regular closure

Let an undistorted central group element have a central root with nonzero trace in the regular closure.
From **any** finite system describing the root I obtain one matrix on the original group whose positive singular mass divided by the scale tends to infinity.
The test works even when the solution space in the auxiliary coordinates has variable dimension.
In fact the total nullity can hide all changes of the root.
The argument compares the eigenvalues of a cyclic permutation with one group label.

I obtained the result for Yin on 26 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
In the [finite-index reduction of C1904](Yin_C_A1904_v1.md#the-central-element-and-relative-property-t) the root need not be a function of one central element.
I vary a character of the entire subgroup of elements with finite conjugacy class and average over conjugates.

## Statement

Let \(H\) be a finitely generated torsion-free discrete group, with a fixed word length \(|\cdot|\).
Use left convolution, \(M=\mathcal N(H)\), \(U=L^0(M)\), the actual star-regular closure \(R\) of \(\mathbb CH\) in \(U\), the group trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
For a bounded matrix \(T\) put \(b_T(s)=\mathrm t(\mathbf1_{(0,s]}(|T|))\).
Suppose \(g\in Z(H)\) has infinite order, \(|l|\le C |g^l|\) for \(l\in\mathbb Z\), and
\[
           y\in Z(R),\qquad y^m=g,\qquad
                   m\ge2,\qquad \tau(y)\ne0.                        \tag{1}
\]
The root is a central unitary, as explained below.
Take any finite homogeneous system with coefficients over \(\mathbb CH\) describing its graph on affiliated columns, thus
\[
       A x+B v+C_0 w=0\text{ for some } w\in U^d
                       \quad\Longleftrightarrow\quad v=y x,         \tag{2}
\]
for \(x,v\in U\).
Such systems exist by [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).

On \(m\) positions indexed from zero let \(W\) shift each position to the next, with multiplication by \(g\) on the return to zero.
Use position blocks and set
\[
      T=\left[\, I_m\otimes A+(I_m\otimes B) W
                           \quad I_m\otimes C_0 \,\right].
\]
The tensor notation here just repeats a matrix over the group ring.
Then
\[
        \boxed{\quad \mathrm t(\pi_{\ker T})
                      =1+m\,\mathrm t(\pi_{\ker C_0}),\qquad
                     \lim_{s\downarrow0}\frac{b_T(s)}{s}=\infty .
                     \quad}                                        \tag{3}
\]
A rational expression \(y=L P^{-1}D_0\) with injective square \(P\) and \(P,L,D_0\) over the group ring can use the equations \(P w=D_0 x,\ v=L w\).
The new matrix is then square of nullity one.
For any of these systems
\(\int_{(0,1]} v^{-1}\,d\mu_{|T|}(v)=\infty\), with the summed spectral measure.
The estimate does not give a divergent logarithm.

In the notation of [C1904](Yin_C_A1904_v1.md#statement), take a finitely generated base, any occupied Fourier label \(\delta\), and set \(g=h^m\delta^{-m}\), \(H=C_B(g)\) with \(B\) here the base group, \(y=u\delta^{-1}\).
If \(g\) is undistorted in the base, (3) applies in \(H\) and hence to the same matrix on the base.
This adds a test on the group-ring equations to the restrictions on finite-dimensional representations and relative property (T).
There is no assumption of a finite denominator, of a hyperbolic quotient or of an inclusion \(y\in U_{\langle g\rangle}\).
There is also no proof here that the root exists, or that all such matrices satisfy a contrary upper bound.

## Argument

### An additive height on the subgroup of finite conjugacy classes

Since \(y\) commutes with the group, its polar part and its spectral cuts for the modulus are central in \(M\).
It is a central measurable function and (1) makes its modulus one.
The Fourier coefficients of a central bounded operator are constant on conjugacy classes and square summable, so its support lies in
\[
                   F=\operatorname{FC}(H).
\]
The subgroup \(F\) is normal and torsion-free abelian by [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Thus \(y\) belongs to \(M_F\), and we use it as an invariant function on \(\widehat F\) with Haar probability \(d\omega\).

There is an additive character \(\chi:F\to\mathbb R\), invariant under conjugation by \(H\), satisfying
\[
                \chi(g)=1,\qquad |\chi(a)|\le C|a|\quad(a\in F).
\]
In \(F\otimes_{\mathbb Z}\mathbb R\) write the group law additively and use the seminorm
\[
              \|v\|_*=\inf_{v=\sum_i t_i a_i}\sum_i |t_i|\, |a_i|
                        \qquad(a_i\in F,\ t_i\in\mathbb R)
\]
with finite sums.
For \(v=g\) one may approximate every such coefficient list by rational ones satisfying the same equality.
Indeed the finitely generated subgroup of \(F\) involved is free abelian and the equations in a basis are rational.
This subgroup embeds after tensoring, as seen by extending a rational basis in the rational vector space of \(F\).
Clearing denominators and applying undistortion gives \(\|g\|_*\ge1/C\).
Extend the functional \(g\mapsto1\) from its real span by Hahn–Banach under the bound \(C\|\cdot\|_*\).
On \(F\) average the result over the finite conjugacy class of each input.
This preserves additivity because the uniform measure on the simultaneous orbit of two elements projects to uniform measure on each orbit and on the orbit of their product.
Each term of the average still has absolute value at most \(C|a|\), since for fixed \(b\in H\),
\[
             |b a^n b^{-1}|\le n|a|+2|b|
\]
and the functional is additive.
The value on \(g\) is unchanged.

Put
\[
              \varphi(b)=\inf_{a\in F}(\chi(a)+C |a^{-1}b|)
                      \qquad (b\in H).
\]
This lies between \(-C|b|\) and \(C|b|\).
It changes by \(\chi(a)\) under multiplication by \(a\in F\) on either side, by substitution and conjugation invariance.
Right multiplication by \(b'\) changes the value by at most \(C|b'|\) by the triangle inequality.
For left multiplication by \(b'\), replace the variable \(a\) by \(b'a(b')^{-1}\) and use the same length bound.
Choose representatives \(v_q\) of \(H/F\) with \(v_1=1\) and \(0\le\varphi(v_q)<1\), by adjusting by powers of \(g\).
In particular, writing
\[
            b v_q=v_{\bar b q}\,a(b,q),\qquad a(b,q)\in F
\]
with \(\bar b=bF\), we have
\[
                         |\chi(a(b,q))|\le C|b|+1 .                \tag{4}
\]

### A family on fixed Hilbert spaces

Use \(\omega_t(a)=\omega(a)e^{it\chi(a)}\) for \(t\in\mathbb R\).
By Fourier transformation in \(F\) on the right, \(\delta_{v_q a}\) becomes \(\omega(a)\delta_q\).
The group matrix of \(b\) acts at \(\omega\) by
\[
                    \delta_q\longmapsto
                           \omega(a(b,q))\delta_{\bar b q}.
\]
The diagonal expectation at the identity coset, integrated over \(d\omega\), gives the group trace.
These statements follow on the group basis and extend to spectral projections of finite matrices by bounded functional calculus and strong limits.
In these coordinates \(g\) acts by \(\omega(g)\) everywhere and \(y\) by the invariant function \(y(\omega)\) almost everywhere.
For the latter assertion, on the \(q\)-th coset an element of \(M_F\) acts by its function with the argument changed by conjugation by \(v_q\).
This follows first for group elements and then by the Fourier identification on that coset.

For tracial comparisons at one orbit use the compact group \(K\) given by the closure of the conjugation actions on \(F\) in the product of the finite permutation groups of its conjugacy classes.
Its elements preserve multiplication by pointwise convergence, and it acts on \(\widehat F\) by the induced changes of argument.
Use Haar probability \(d\kappa\) on \(K\).
The actions preserve \(d\omega\) and commute with \(\omega\mapsto\omega_t\).
For a matrix projection over \(M\), the sum of its diagonal readings at the identity coset, averaged over \(\kappa\omega\), gives its center-valued trace as a function of \(\omega\).
Indeed the center consists precisely of the invariant functions on \(\widehat F\), by Fourier support and conjugation.
Invariance in \(L^2\) under \(H\) implies invariance under \(K\) by approximation by finite Fourier sums.
Pairing the averaged function against each bounded invariant function gives the trace of the projection multiplied by that central element, by the coset coordinates and Haar invariance.
This proves the assertion and in particular gives equal averages almost everywhere for the two supports of any affiliated matrix by polar decomposition.

Choose the measurable root \(\lambda(\omega)=e^{i\arg(\omega(g))/m}\) with \(0\le\arg<2\pi\) and let \(\zeta=e^{2\pi i/m}\).
For \(j=0,\ldots,m-1\) form at \(\kappa\omega_t\) the matrix
\[
             D_j(t)=
              \left[\, A+\zeta^j\lambda(\omega)e^{it/m} B
                      \quad C_0\,\right] .                          \tag{5}
\]
The letters in (5) stand for their evaluated operators on \(\ell^2(H/F)\), with the appropriate numbers of copies.
For fixed \(\omega\) take the direct integral in \(\kappa\), with the same notation \(D_j(t)\) for that operator.
It is norm differentiable in \(t\), since (4) bounds all frequencies for each group letter uniformly over \(q,\omega,\kappa\).
Use the constant identity coset vectors, one in each input coordinate, to sum spectral readings of \(|D_j(t)|\).
Write \(\mu_{j,t}\) for the resulting measure, suppressing the fixed \(\omega\), and \(\nu_j(t)=\mu_{j,t}(\{0\})\).
Use \(\nu_*(t)\) for the analogous nullity of \(C_0\).
All these nullities are upper semicontinuous in \(t\) by continuous approximation of the atom from above.
The readings are measurable also in \(\omega\), by polynomial approximation and limits.

The matrix of \(W\) at \(\kappa\omega_t\) is an ordinary unitary with the \(m\) distinct eigenvalues \(\zeta^j\lambda(\omega)e^{it/m}\).
Thus for every fixed \(t\), summing over \(j\) and integrating over \(\omega\) gives the group spectral measure of \(|T|\), using unitary diagonalization on the position index and preservation of Haar probability.

For almost every \(\omega\), at almost every \(t\),
\[
       \nu_j(t)=\nu_*(t)+\mathbf1_{\{i(t)=j\}},\qquad
       y(\omega_t)=\zeta^{i(t)}\lambda(\omega)e^{it/m}.               \tag{6}
\]
To see this first fix \(t\).
As functions of \(\omega_t\) the roots used in (5) are bounded central elements, since \(\omega\) can be recovered by translation back by \(t\).
For any such root \(\lambda'\) the system with \(v=\lambda' x\) projects in the \(x\) coordinate onto the module of the central projection \(\mathbf1_{\{y=\lambda'\}}\) by (2).
Indeed multiplication by \(y-\lambda'\) has kernel exactly that module.
The kernel of this coordinate map on the solution space is the module for the kernel projection of \(C_0\).
Taking the polar decomposition of the coordinate map on the solution projection gives the sum of the two center-valued dimensions.
This is the [coordinate image argument of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
The averaging just proved gives (6) for fixed \(t\) almost everywhere in \(\omega\).
Fubini gives the stated order, and integration gives the nullity in (3).

### The first-order estimate with fixed vector readings

For each \(a\in\mathbb R\), \(\delta>0\) and \(j\) we have
\[
           \liminf_{t\to a,\ t\ne a}\mu_{j,t}([0,\delta |t-a|])
                       \ \ge\ \limsup_{t\to a,\ t\ne a}\nu_j(t).    \tag{7}
\]
This is the Hilbert space argument of [C1080 (1)](Yin_C_A1080_v1.md#first-order).
We include it since individual orbit readings need not be faithful traces.

Write \(D=D_j(a)\), \(Y=D_j'(a)\), let \(Q\) project onto \(\ker D^*\), and put \(Z=\ker D\cap\ker QY\).
Every weak operator subsequential limit of the kernel projections as \(t\to a,\ t\ne a\) is a positive contraction supported on \(Z\).
Indeed the ranges are killed by \(D_j(t)\) and by \(Q D_j(t)/(t-a)\), with the latter tending in norm to \(QY\).
Such subsequences exist by separability and boundedness.
Conversely for any \(\xi\in Z\) and \(\epsilon>0\) choose \(\eta\) with \(\|D\eta+Y\xi\|<\epsilon\) using \(Y\xi\in\overline{\operatorname{ran}D}\).
Then
\[
       \|D_j(t)(\xi+(t-a)\eta)\|\le |t-a|\epsilon+o(|t-a|).
\]
The distance from \(\xi\) to the spectral subspace for \([0,\delta|t-a|]\) thus has upper limit at most \(\epsilon/\delta\), hence zero.
Every weak subsequential limit of the latter projections dominates the projection onto \(Z\).
The fixed vector readings prove (7).

### Switching in the presence of the auxiliary kernel

Take \(I=(0,1)\).
A positive measure of \(\omega\) have \(i(t)\) not essentially constant there.
Otherwise (6) gives \(y(\omega_t)=d(\omega)e^{it/m}\) for almost every pair, with \(d\) bounded measurable, for instance by integrating after removal of the phase.
Integrating in \(\omega\) would give the nonzero constant \(\tau(y)\) as a constant times \(e^{it/m}\) almost everywhere on \(I\), which is impossible.
The set just found is measurable by the measures of the finitely many label sets in \(I\).

Fix such an \(\omega\) with (6).
Let \(S\) be the set of points of \(I\) with no neighborhood on which \(i\) is essentially constant.
It is relatively closed and nonempty by connectedness.
Every point of \(S\) sees at least two labels of positive measure in every neighborhood.
On each component of the complement there is just one label almost everywhere, by overlapping neighborhoods and second countability.

Define
\[
 m_*(a)=\lim_{\rho\downarrow0}\operatorname*{ess\,sup}_{|t-a|<\rho}
                                              \nu_*(t),\qquad
 m_0=\inf_{a\in S}m_*(a).
\]
Choose \(a\in S\) with \(M_0=m_*(a)<m_0+1/16\).
Define \(m_j(a)\) by the same essential upper limit using only the set \(i(t)=j\), with value \(-\infty\) for a label absent near \(a\) up to null sets.
Their maximum is \(M_0\).
By (6) the right side of (7) for any label occurring arbitrarily near \(a\) in positive measure is at least \(1+m_j(a)\).

First suppose two labels have \(m_j(a)\ge M_0-1/4\).
By (7), for every fixed \(\delta>0\) and all sufficiently near punctured points, both corresponding measures of \([0,\delta|t-a|]\) are at least \(M_0+5/8\).
Almost everywhere near \(a\) at least one of the two nullities equals \(\nu_*(t)\le M_0+1/8\).
Consequently
\[
              \sum_j \mu_{j,t}((0,\delta |t-a|])\ge 1/2             \tag{8}
\]
almost everywhere sufficiently near \(a\).

Otherwise one label \(i_0\) gives the maximum and we can take an open interval \(J\subset I\) about \(a\) on which
\[
          \nu_*(t)< M_0-1/4
                   \quad\text{almost everywhere on }\{i(t)\ne i_0\}.
\]
This follows from the strict inequalities for the other finitely many labels.
At every point \(c\in S\) upper semicontinuity gives \(\nu_*(c)\ge m_*(c)\ge m_0\).
Thus the other labels in \(J\), which occur on a set of positive measure, must occur off \(S\) up to a null set.
Pick a component there with a different label and take its endpoint \(a'\) towards \(a\).
It lies in \(J\cap S\).
At \(a'\) the essential upper limit of \(\nu_*\) is at least \(m_0\), so only \(i_0\) can give that limit in \(J\).
Hence (7) for \(i_0\) gives a lower limit at least \(1+m_0\) at \(a'\).
Inside the chosen component near that endpoint, \(\nu_{i_0}(t)=\nu_*(t)<M_0-1/4\) almost everywhere.
This gives (8) with \(a'\) in place of \(a\) on that side.
This argument needs no regularity of the measurable partition beyond (6) and upper semicontinuity of the auxiliary nullity.

In either case integrate (8) on a one-sided interval of length \(s/\delta\) from the indicated point, for all sufficiently small \(s>0\).
It follows that
\[
         \liminf_{s\downarrow0}\frac1s
                   \int_I\sum_j\mu_{j,t}((0,s])\,dt
                                     \ \ge\ \frac{1}{2\delta}.
\]
Since \(\delta>0\) was arbitrary this lower limit is infinite on a positive measure set of \(\omega\).
Fatou's lemma along any sequence decreasing to zero and the integrated spectral identity for (5) prove (3).
The inverse moment dominates \(b_T(s)/s\) for \(0<s\le1\).
In the rational example the auxiliary matrix contains the injective \(P\), so its nullity is zero and the stated sizes follow by counting the equations.

Finally [C1904](Yin_C_A1904_v1.md#the-central-element-and-relative-property-t) gives \(y\in R_H\) commuting with \(H\), \(y^m=g\), and \(\tau(y)\ne0\) by the choice of Fourier label.
The centralizer has finite index and is finitely generated.
Indeed a finite transversal permits rewriting the generators with representatives before and after each letter to give a finite generating set in the subgroup.
Undistortion in the base implies undistortion there since each subgroup generator has bounded base length.
The subgroup trace and the spectral measures of the same matrix on the base agree by the coset decomposition of its regular representation.

## Current assessment

[Selected decision](#decision-reviewed-root-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:10 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every finite graph for the root, the cyclic matrix on the original group, both assertions of (3), the rational case, inverse moment and finite-index application. |
| argument | [Argument](#argument) | Construction of the invariant character, orbit trace calculation, first-order limiting subspaces, switching argument and integration. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph systems, coordinate images over affiliated operators and support projections. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The subgroup of elements with finite conjugacy classes in a torsion-free group is abelian. |
| dependency | [C1904](Yin_C_A1904_v1.md#decision-reviewed-equivariant-roots) | The occupied label, finite-index centralizer and root there, used only in the application. |
| support | [C1080](Yin_C_A1080_v1.md#first-order) | Source of the first-order argument. The proof for fixed vector readings is given here. |

### Decision reviewed-root-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:17 |
| status | proved |
| reason | I accept (3) after R1923, including arbitrary auxiliary nullity and averaging over the conjugates of all finite-class labels. The occupied direction must be undistorted for this application. The estimate alone does not force logarithmic divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every finite graph for the root, the cyclic matrix on the original group, both assertions of (3), the rational case, inverse moment and finite-index application. |
| argument | [Argument](#argument) | Construction of the invariant character, orbit trace calculation, first-order limiting subspaces, switching argument and integration. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph systems, coordinate images over affiliated operators and support projections. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The subgroup of elements with finite conjugacy classes in a torsion-free group is abelian. |
| dependency | [C1904](Yin_C_A1904_v1.md#decision-reviewed-equivariant-roots) | The occupied label, finite-index centralizer and root there, used only in the application. |
| support | [C1080](Yin_C_A1080_v1.md#first-order) | Source of the first-order argument. The proof for fixed vector readings is given here. |
| review | [R1923](../audits/reviews/Yin_R_A1923_v1.md#finding) | Independent review of the orbit trace, the switching argument and the application on the centralizer. |
