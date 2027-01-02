---
author: Yin
---

# Moving a group-ring row to independent copies in linearly many steps

On 2 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I combined the [common low spectral space of C2989](Yin_C_A2989_v1.md#testing-all-rows-on-the-same-subspace) with the [independent rows of C2992](Yin_C_A2992_v1.md#repeated-copies).
The test concerns scalar combinations in one subgroup.
For three positions it can be checked uniformly using only the orders of the pairwise differences.

## Statement

### Assumptions on the action and the row

Use the hypotheses and notation of [C2989](Yin_C_A2989_v1.md#a-single-matrix-of-differences), with \(m\ge2\) distinct occupied right cosets, \(A\) of size \(k\) by \(w\), \(X=AA^*\), \(Y=E_K X\), coefficient tuple stabilizer \(H\) of index \(b_0\) in \(\Gamma=\langle a,b\rangle\) and the [quadratic inequality for \(X\)](Yin_C_A2987_v1.md#original-forms-and-the-comparison) with \(d\ge0\).
Use the summed trace \(\mathrm t\).
Set
\[
             x_i=g_1 g_i^{-1},\qquad D=\langle x_1,\ldots,x_m\rangle .
\]
Thus \(x_1=e\) and the other labels are distinct and different from \(e\).

For every positive integer \(n\) suppose we can choose \(h_1,\ldots,h_n\) in \(H\), each represented by an inverse word of length at most \(\alpha n+b\) for fixed \(\alpha>0,\ b\ge0\), such that
\[
         D^n\longrightarrow G,\qquad
                   (y_1,\ldots,y_n)\longmapsto
                       h_1(y_1)\cdots h_n(y_n)                       \tag{1}
\]
is an injective homomorphism.
This requires commuting images and independence as a direct product jointly.
In particular it holds for disjoint translated supports in a direct sum if the stated length bound is available.
No assumption on ranks or determinant class on powers of \(D\) is imposed.

For \(\|v\|=1\) in \(\mathbb C^m\) consider the positive contraction
\[
                 B_v=m^{-1}\left|\sum_i v_i x_i\right|^2
\]
over \(D\) and write \(\mu_v\) for its probability trace law.
Put
\[
                          \rho=\max_v \mu_v(\{0\}).
\]

### A logarithmic moment estimate

Use the [normalized contraction \(P\) of C2989](Yin_C_A2989_v1.md#normalizing-using-only-the-actual-orbit), and \(Q\) the common kernel projection of \(X,Y\).
For \(q>0\) satisfying
\[
                                2^{\alpha q}\rho<1 ,                 \tag{2}
\]
\(P\) is injective and \(\mathrm t((-\log P)^q)<\infty\).
The \(q\)-th moments of the negative logarithms off zero of \(X,Y\) are finite together.
In particular if (2) holds at \(q=1\) then
\[
         2\mathcal P_G(A)=\mathcal P_K(Y)-\mathcal D,\qquad
                       0\le\mathcal D<\infty.                        \tag{3}
\]
For [the exact scaled identity of C2980 v2 (7)](Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors), including injectivity of \(X\), this last condition forces \(\eta=d\), excluding square product factors and factors with equal initial projections.

Here are explicit constants.
Choose \(u>0,\ H_0\ge\sup_v\mu_v([0,u])\) and \(\lambda,\delta>0\) so that
\[
                   R=e^{2\lambda\delta}(H_0+e^{-\lambda u})
                                                   <2^{-\alpha q}.
\]
Such choices exist under (2).
Put
\[
 \begin{split}
      \epsilon&=\exp\{-2^{b_0-1}(\log(m b_0)+2d)\},\qquad
                 C=\frac{e^{2d}}{m\epsilon},\\
      l&=\left\lceil(12m^2/\delta)^2\right\rceil,\qquad
          n_0=(m^2+1)l,\qquad
      t_0=2^{\alpha n_0+b}\max\{1,\log(C/\delta)\}.
 \end{split}
\]
Then
\[
    \mathrm t((I-Q)(-\log P)^q)
       \le t_0^q\left(k+4wm\,R^l
                    \frac{2^{\alpha q}-1}{1-2^{\alpha q}R}\right).    \tag{4}
\]
At \(q=1\) the right hand side bounds \(\mathcal D\).
In particular these bounds are uniform at the displayed data, including an explicit scalar cut estimate.
For a family of fixed size \(m\), in the existence of common \(u,H_0,\lambda,\delta\) one replaces \(\rho\) by the limit of the supremum of \(\mu_v([0,u])\) over the family and \(v\) as \(u\downarrow0\).

### Three positions

If \(m=3\) and all \(x_i^{-1}x_j\) with \(i\ne j\) have infinite order, for \(0\le y\le1/8\) one may use
\[
      \sup_v\mu_v([0,y^2/3])
                   \le\frac1\pi\arccos\left(\frac12-\frac{3\sqrt3}{2}y\right).
                                                                         \tag{5}
\]
Thus (4) holds with uniform choices of the scalar data for every
\[
                          q<\frac{\log 3}{\alpha\log2},\qquad q>0 .
\]
In particular \(\alpha=1\) permits the determinant comparison.
For general \(m\) one always has \(\mu_v([0,u])\le(1-1/m)/(1-u)\) for \(0<u<1\).

As an example take the last [semidirect product of C2989](Yin_C_A2989_v1.md#consequences), with any torsion-free lamps, all site orbits infinite and the additional group \(J\) acting by arbitrary automorphisms of the base subgroup commuting with the shifts.
If the three representatives \(g_i\) lie on a single common site, then \(b_0=1,\ \alpha=1,\ b=0\) work.
The extra action need not preserve site stabilizer classes.
If \(J\) is sofic and \(A\) is square integral, (3) gives a uniform lower bound by minus half of (4) at \(q=1\).
There is no bound required on the size of the three individual coefficients at fixed \(d,k\).

## Argument

### Passing to a product of the copies

In \(M_m(\mathcal N(D))\) use the positive contraction \(B=m^{-1}R_*^*R_*\) for the row \(R_*=(x_1,\ldots,x_m)\).
Its scalar compressions have exactly the stated laws.
Write \(F_n\) for the normalized lower tail of \(B[n]\) from [C2992](Yin_C_A2992_v1.md#repeated-copies).
On the projection
\[
                  E_t=(I-Q)\mathbf1_{[0,e^{-t}]}(P)
\]
use [C2989 (3)](Yin_C_A2989_v1.md#testing-all-rows-on-the-same-subspace) for each of the \(n\) words in (1).
The test there uses only the word length and fixation of the coefficient tuple.
It works for every such word and requires no rank or selection condition on a stack.
The original \(w\) columns per position give a map \(V\) of squared norm at least \(\epsilon\) on each unit vector of this projection.
The added kernel columns vanish on the tested complement.
Writing \(M\) for the stack of the rows \((h_j(x_i))_i\), we have on that subspace
\[
       \|(M\otimes I_w)V\xi\|^2
           \le n\,e^{2d}\exp(-2^{-\alpha n-b} t)\|\xi\|^2 .
\]
By (1) the law of \(M^*M/(mn)\) is precisely the law of \(B[n]\), using regular representations of the subgroup and then right coset decomposition.
Projection onto its lower subspace at \(C\exp(-2^{-\alpha n-b}t)\), on each of the \(w\) copies, is injective on the images by the strict inequality on the upper spectral space.
The resulting trace bound is
\[
              \mathrm t E_t\le wm\,F_n(C\exp(-2^{-\alpha n-b}t)).      \tag{6}
\]
Here \(m\) restores the summed trace from the normalized one of C2992.

### Choosing a finite threshold and integrating

For fixed \(B\) the laws \(\mu_v\) form a weakly compact family by continuity on the unit sphere.
Thus \(\sup_v\mu_v([0,u])\to\rho\) as \(u\downarrow0\) by [C2992's compactness argument](Yin_C_A2992_v1.md#families-at-zero).
First choose \(u,H_0\) with \(H_0<2^{-\alpha q}\), then \(\lambda\) large and \(\delta\) small to meet the condition on \(R\).
The same argument using the specified limit works uniformly over a family satisfying the strict inequality with that limit.

For \(n\ge n_0\) use [C2992 (1)](Yin_C_A2992_v1.md#repeated-copies) at threshold \(\delta\) with error \(\delta\).
Each scalar probability at \(2\delta\) on the remaining \(n-m^2 l\) factors is at most \(R^{n-m^2 l}\), by the exponential estimate there since
\[
           \tau_D(e^{-\lambda B_v})\le H_0+e^{-\lambda u}.
\]
It follows from (6) that for each integer \(j\ge0\),
\[
          t\ge 2^{\alpha j}t_0
                  \ \Longrightarrow\ \mathrm t E_t\le4wm\,R^{l+j},
\]
using \(n=n_0+j\).
The bound tends to zero.
On \(Q\), \(P\) acts by \(1/(m b_0)\), so \(P\) is injective.
Integrate with \(q t^{q-1}\), using \(k\) for the trace bound on the initial interval and the last display on every successive interval.
The latter integrals sum to
\[
           4wm\,R^l t_0^q(2^{\alpha q}-1)
                            \sum_{j\ge0}(2^{\alpha q}R)^j .
\]
This proves (4).
[C2986 (4)](Yin_C_A2986_v1.md#changing-the-normalizing-form) applies because \(Y_0=E_K P\ge\epsilon I\) in the normalization.
It proves the moment transfer.
At \(q=1\) use the [loss identity and cancellation of C2989](Yin_C_A2989_v1.md#normalizing-using-only-the-actual-orbit), giving (3) and \(\mathcal D\le\mathrm t((I-Q)(-\log P))\).
For the exact identity, injectivity and finite negative logarithm of \(P\) give \(t\,\mathrm t\mathbf1_{[0,e^{-t}]}(P)\to0\) by integration on \([t/2,t]\).
The [polar comparison in C2980 v2](Yin_C_A2980_v2.md#applying-the-estimate-to-7) and its (7a) force \(\eta=d\).

### A uniform cut for three scalar coefficients

We extend the [angle test of C9 v2](Yin_C_A0009_v2.md#finite-trace-isotropic-dimension) to one cut uniformly over the coefficients.
After permutation let \(a\ge b'\ge c\) be the three moduli, whose squares sum to one.
In this paragraph \(a\) is a number.
We have \(a\ge1/\sqrt3\).
On the lower spectral subspace defining the left side of (5) for one direction, the norm of the sum of the first two terms on a unit vector is at most \(c+y\).
Consequently its dimension is bounded by the mass for the first two terms with absolute value at most \(c+y\), by projection to that lower spectral subspace.
If the original subspace is nonzero, \(a\le b'+c+y\) by the reverse triangle inequality.
Thus \(b'\ge(a-y)/2\ge y\) on the specified interval, and \(b'>0\).

By the infinite order of the relative label and the circle law, that two-term mass is the fraction of the circle with
\[
            \cos\theta\ge
             \frac{a^2+(b')^2-(c+y)^2}{2ab'}
             \ge \frac12-\frac{3\sqrt3}{2}y .
\]
Here the scalar phases and a sign only rotate the circle.
The last inequality follows from \(a^2+(b')^2-c^2\ge a^2\), \(2cy+y^2\le3b'y\) and \(a\ge1/\sqrt3\).
This gives (5) including \(y=0\).
For arbitrary \(m\), \(\tau_D B_v=1/m\) by distinctness of the labels and \(\|B_v\|\le1\).
Bounding the expectation by \(u\mu_v([0,u])+1-\mu_v([0,u])\) gives the general estimate.

### Moving a single site

The coefficient tuple is over \(K=J\) and is fixed, as in C2989.
The representatives and hence the ratios \(x_i\) use only the indicated site.
The set of its images under inverse words of length at most \(j\) contains at least \(j+1\) points.
Otherwise the successive sets, starting at size one, must have stopped growing at some step.
The finite set there would be mapped into itself and therefore onto itself by each inverse letter.
That would give a finite orbit under \(\Gamma\), a contradiction.
For each \(n\) use \(n\) distinct such sites at length at most \(n-1\).
Their translated subgroups form a direct product by pointwise multiplication and disjointness of the supports.
The relative labels have infinite order by torsion-freeness of the lamps, hence (5) applies.
Use \(\alpha=1\), so \(q=1\) lies strictly inside the range.
For square integral \(A\), \(Y\) is integral over \(J\).
The [sofic determinant estimate of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) gives \(\mathcal P_J(Y)\ge0\), completing the claim.

## Current assessment

[Selected decision](#decision-reviewed-independent-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A moment and determinant bound from independent translates at linear word length, including the three-position result with arbitrary commuting extra actions. |
| argument | [Argument](#argument) | Use a shared spectral subspace on one stack, test the scalar directions on the remaining factors, integrate on geometric intervals, and extend the three-term angle argument to a uniform cut. |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Finite tensor sampling comparison and the uniform scalar cut criterion. |
| dependency | [C2989](Yin_C_A2989_v1.md#decision-reviewed-row-loss) | Common low spectral subspace and exact cancellation of the kernel columns. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Transfer of all the indicated moments under the second normalization. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact scaled identity and preservation of the polar loss. |
| support | [C9 v2](Yin_C_A0009_v2.md#finite-trace-isotropic-dimension) | Three-term angle argument with relative labels of infinite order. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative integral omitted logarithm on the sofic subgroup. |

### Decision reviewed-independent-words

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:58 |
| status | proved |
| reason | The inverse words test one subspace and share exactly the matrix indices. The strict condition on the scalar mass leaves geometric decay after integration. The three-term estimate supplies this margin uniformly at linear cost one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A moment and determinant bound from independent translates at linear word length, including the three-position result with arbitrary commuting extra actions. |
| argument | [Argument](#argument) | Use a shared spectral subspace on one stack, test the scalar directions on the remaining factors, integrate on geometric intervals, and extend the three-term angle argument to a uniform cut. |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Finite tensor sampling comparison and the uniform scalar cut criterion. |
| dependency | [C2989](Yin_C_A2989_v1.md#decision-reviewed-row-loss) | Common low spectral subspace and exact cancellation of the kernel columns. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Transfer of all the indicated moments under the second normalization. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact scaled identity and preservation of the polar loss. |
| support | [C9 v2](Yin_C_A0009_v2.md#finite-trace-isotropic-dimension) | Three-term angle argument with relative labels of infinite order. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative integral omitted logarithm on the sofic subgroup. |
| review | [R2986](../audits/reviews/Yin_R_A2986_v1.md#finding) | Independent check of all deductions, constants, the scalar cuts, and the hypotheses of the single-site and scaled applications. |
