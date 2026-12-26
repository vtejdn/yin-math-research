---
author: Yin
---

# All inverse moments of diagonal products from finite group-ring equations

The linear bound in [C1893](Yin_C_A1893_v1.md#statement) is sharp for arbitrary scalar projections.
For the whole kernel of a group-ring matrix with noninteger nullity the same diagonal product has finite inverse moments of every order.
The estimates are uniform for a fixed complex matrix in the marked letters whenever the fractional part of the nullity stays away from zero.
There is no lower bound required on the distance to the next larger integer.

The argument also restricts where a logarithmic loss on the positive spectrum can occur.
At fixed integral size and coefficient sum, the scales on which these products have a large inverse moment have bounded total logarithmic cost, even if the original logarithm diverges.

I obtained these results for Yin on 26 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S72](../strategies/Yin_S_A0072.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
They use the coefficient deletions of [C1599](Yin_C_A1599_v1.md#restricting-the-arrows).

## Statement

Let \(G\) be torsion-free and discrete.
Use the group trace \(\tau\) on \(M=\mathcal N(G)\) and its unnormalized sum \(\mathrm t\) on matrices.
Let \(B\in M_n(\mathbb CG)\) be positive.
Its full kernel projection is \(P_0\) and its nullity is \(\nu=\mathrm t(P_0)\).
For \(v\ge0\) use the positive part
\[
           F_v=\mathbf1_{(0,e^{-v}]}(B),\qquad q_v=\mathrm t(F_v).
\]
Thus \(P_0\) never contributes to \(q_v\).

For a projection \(P\in M_n(M)\), allow any positive contraction \(Q\in M_n(M)\) satisfying \(\mathrm t(P)+\mathrm t(Q)\ge n\).
Use \(K(P,Q)=V^*(P\otimes\overline Q)V\) of [C1893](Yin_C_A1893_v1.md#statement).
In particular \(K(P,I-P)\) is the group Laplacian with coefficients \(\|P_g\|_{\rm HS}^2\) in (1) there.
For every \(p>0\) write
\[
            J_p(P,Q)=\left(\tau(K(P,Q)^{-p})\right)^{1/p},
\]
counting a kernel as infinite.

### The full kernel

Fix a finite list of positions and complex coefficients of \(B\), varying the labels arbitrarily, allowing collisions and retaining the evaluations that are positive.
For each \(0<a<1\) and \(p>0\) there is a uniform finite \(C\) such that
\[
       \nu-\lfloor\nu\rfloor\ge a
            \quad\Longrightarrow\quad J_p(P_0,Q)\le C                \tag{1}
\]
for every admissible \(Q\).
In particular this applies to \(P_0=I-A^\dagger A\) for any rectangular group-ring matrix \(A\), using \(B=A^*A\) and the affiliated relative inverse.

### Small positive singular values

Take integral \(B\) with total absolute coefficient sum at most \(R\ge2\).
For each \(0<\eta\le1\) there is a measurable set \(E\subset[0,\infty)\) depending on \(B,\eta\) such that
\[
 \begin{split}
      \int_E q_v\,dv
       &\le \frac{2}{\eta}\left(2^R n\log R+n+R\right),\\
      J_p(F_v,Q)&\le C_p R^2 e^{2\eta v}
                 \qquad(v\notin E,\ p>0) .                          \tag{2}
 \end{split}
\]
Here \(C_p\) depends only on \(p\).
The same set works for all \(p\) and all choices of \(Q\) at each depth.
No choice needs to be measurable.
There is no assumption on \(\nu\).

Consequently for each fixed \(\eta\) both torsion-free determinant questions can be tested using only \(\int_{[0,\infty)\setminus E}q_v\,dv\) on these positive integral matrices, with \(E\) as in the proof.
For individual finiteness test every matrix, and for uniform bounds keep \(n,R\) bounded.
The remaining scales can have infinite total cost as far as (2) alone is concerned.

## Argument

### Finite sets of coefficients

Let \(S\) be the occupied triples \(e=(i,g,j)\) of the positive matrix and let \(B_e\) and \(P_e\) denote the corresponding scalar Fourier coefficients.
For \(h>0\) put
\[
      U(P,h)=\{g:\text{some }(i,g,j)\in S
                   \text{ has }-\operatorname{Re}(P_e\overline{B_e})>h\},
       \qquad H(P,h)=\langle U(P,h)\rangle .
\]
This test uses the original labels even if the associated edges are in different rows.
For any subgroup \(H\) let \(B_H\) keep all terms labelled in \(H\), and let \(P_H\) denote its kernel projection.
The subgroup case of [C1599 (6)](Yin_C_A1599_v1.md#restricting-the-arrows) gives
\[
    B_H\ge0,\quad P_H\le P_0,\qquad
    \mathrm t(P B_H)\le \mathrm t(PB)+|S|h
                      \qquad(H=H(P,h)).                             \tag{3}
\]
Indeed expectation onto \(M_n(\mathcal N(H))\) preserves the trace and gives \(\mathrm t(P_H B)=0\), so positivity gives the projection inequality.
The last difference is a sum of omitted negative pairings, each at most \(h\).
Traces computed over \(H\) agree with the ambient ones by right coset decomposition.

First suppose \(H(P,h)\) is not virtually nilpotent.
Write \(L=\max(1,\sum_{e\in S}|B_e|)\).
I claim that
\[
                      J_p(P,Q)\le C_p(L/h)^2                       \tag{4}
\]
with absolute constants at each \(p>0\).
To see this take a nonzero spectral projection \(R'\) of \(K(P,Q)\) for \([0,u]\), of trace \(b>0\).
Use the displacement \(d(g)=\sqrt{1-|\tau(R'g)/b|^2}\) in [C1893 (5)–(6)](Yin_C_A1893_v1.md#a-displacement-measured-by-one-projection).
It satisfies
\[
     \sum_g\|P_g\|_{\rm HS}^2d(g)^2\le2u,\qquad
     |\{g:d(g)\le1/2\}|\le 2/b .
\]
Every \(g\in U(P,h)\) has \(\|P_g\|_{\rm HS}\ge h/L\).
Since \(d\) is symmetric and subadditive, the ball of radius \(\lfloor h/(2L\sqrt{2u})\rfloor\) in the corresponding symmetric generators has size at most \(2/b\) for \(u>0\).

The subgroup is finitely generated.
By [Gromov's theorem as recorded for C813](../audits/literature/Loh17/readme.md#yin), it does not have polynomial growth.
Thus for every integer \(d_0\ge1\) and radius \(j\ge1\), its ball has more than \(\epsilon_{d_0}j^{d_0+1}\) elements by [Tessera and Tointon, Theorem 1.12(ii)](../audits/literature/TT20/readme.md#growth-at-one-scale).
Indeed a smaller ball would give polynomial growth at all larger radii on the connected locally finite vertex-transitive Cayley graph.
I accept these two previously identified theorem statements for this application without auditing the source proofs.
We conclude
\[
         \tau\mathbf1_{[0,u]}(K(P,Q))
                 \le C_{d_0}\min\big(1,(L^2u/h^2)^{(d_0+1)/2}\big)
                                                               \tag{5}
\]
after increasing the constant for radii below two.
This excludes a kernel.
Integrating the distribution for \(L^2 K/h^2\) against \(p u^{-p-1}\,du\) on \((0,1)\) with \((d_0+1)/2>p\), and bounding the rest by one, proves (4).

### Small positive mass on subgroups of polynomial growth

For each fixed complex word matrix \(Y\) the positive singular mass
\[
                b_Y(r)=\mathrm t\mathbf1_{(0,r]}(|Y|)
\]
tends to zero uniformly over all finitely generated groups of polynomial growth with any fixed marking length.
Here the matrix is fixed as an expression in the marked letters.
We detail the passage to complex coefficients.

For integral \(Y\), size \(m\) by \(n\), on such a group,
\[
                  \mathcal P(Y)\ge0,\qquad
                  b_Y(r)\le n\log L_Y/\log(1/r)
                   \quad(0<r<1),                                   \tag{6}
\]
where \(L_Y\ge1\) bounds the coefficient sum.
Indeed balls in the word metric have a subsequence with the ratio of sizes at radii \(j+l,j\) tending to one for any fixed \(l\), since a uniform factor strictly above one would give exponential growth.
Use \(l\) bounding the displacements.
Apply [C1477 (3)](Yin_C_A1477_v1.md#the-limit-at-the-predicted-rank) to these sections over the trivial subgroup.
The logarithm omitting zero of each whole section is nonnegative, by the nonzero integral product of the positive eigenvalues of its integral Gram matrix.
The integral on the largest mass prescribed in C1477 is also nonnegative since its average is at least the average over the whole positive spectrum when the mass is positive.
Rank zero gives zero directly.
Taking the limit and bounding the positive logarithms proves (6).

Given a converging sequence of markings of polynomial growth groups with limit \(J\), the integral nullities converge since the moments converge, the spectra have a common bound and (6) holds uniformly.
Explicitly, test a continuous cutoff supported below \(r\) and equal to one at zero, with values between zero and one.
The errors at the approximants are bounded by (6), and the cutoff integrates to the nullity in the limit as \(r\downarrow0\).
The same reasoning applies on the products of any fixed number of the approximating groups with any fixed number of infinite cyclic factors.
In particular for products of one moving group with fixed copies of \(J\), approximate each fixed copy by the same polynomial growth sequence.
These products are themselves marked limits of polynomial growth groups.
They satisfy (6) for the open interval \((0,r)\) by weak convergence and the lower bound on the limit inferior of the masses of open sets.
Using slightly larger thresholds gives the closed upper endpoint as well.
Hence the integral nullities converge on every product required in [C449 (1)](Yin_C_A0449_v1.md#statement).

C449 gives convergence for every fixed complex matrix on the original sequence.
If the asserted uniform decay failed we could take a sequence of positive thresholds tending to zero with a fixed amount of positive singular mass.
After a subsequence the markings converge, by diagonal selection on word equalities.
Convergence of nullities and weak convergence of the singular measures then preclude this mass, by the same continuous cutoffs.
This proves the assertion without a bound on the growth degree.

### Forcing nonpolynomial growth from the full kernel

Take \(P=P_0\) in (3).
Suppose \(H=H(P,h)\) is virtually nilpotent.
It is elementary amenable and torsion-free, so \(\mathrm t(P_H)\) is integral by [Schick, Corollary 3.2](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) applied to the trivial normal subgroup and coefficient field \(\mathbb C\).
I use the accepted statement with the inspection limits recorded there.
Thus \(\mathrm t(P-P_H)\ge a\) in (1).
The matrix \(B_H\) has labels among the original ones in \(H\).
Its spectral measure may be computed over the subgroup of \(H\) they generate.
This subgroup is finitely generated and virtually nilpotent, hence of polynomial growth by the [same growth theorem](../audits/literature/Loh17/readme.md#yin).
At fixed input there are only finitely many possible formal word matrices after collection, deletion and marking these remaining labels separately.
Choose \(0<r<1\) with \(b_{B_H}(r)\le a/2\) for all these possibilities by the preceding uniform assertion.
Testing the positive spectrum with \(P-P_H\) now gives
\[
          |S|h\ge\mathrm t(PB_H)
             =\mathrm t((P-P_H)B_H)\ge ra/2.
\]
Indeed this trace weight has no mass at zero, has mass at least \(a\), and its mass up to \(r\) is at most \(a/2\).
Choose \(h=ra/(4s_0)\), with \(s_0\ge1\) bounding the number of input terms, to contradict the inequality.
Consequently \(H(P,h)\) cannot be virtually nilpotent and (4) proves (1).

This is where using the whole kernel matters.
For example \(B=0\) on \(\mathbb Z\) admits the interval projection of C1893 as a subprojection of its kernel, and the first inverse moment of (1) in C1893 then diverges.
The rank comparison with the kernel of \(B_H\) fails for that subprojection.

### The exceptional scales

For the second assertion put \(h=e^{-\eta v}\), \(P=F_v\), and take \(E\) to be the set where \(H(P,h)\) is virtually nilpotent.
There are only finitely many subsets of the support and each tested coefficient is measurable in \(v\) by spectral calculus.
Thus \(E\) is measurable without any algorithm deciding the subgroup property.
Off this set (4) gives the second line of (2).

On \(E\) we have \(P\perp P_H\) since \(P_H\le P_0\), and (3) gives
\[
                    \mathrm t(P B_H)\le(n+R)e^{-\eta v}.
\]
The trace mass weighted by \(P\) above \(e^{-\eta v/2}\) is at most \((n+R)e^{-\eta v/2}\).
Bounding the remaining positive part by its whole mass gives
\[
          q_v\le (n+R)e^{-\eta v/2}
                  +\sum_{Y} b_Y(e^{-\eta v/2}),
\]
where the list contains at most \(2^{|S|}\le 2^R\) actual restrictions \(B_H\) occurring on \(E\).
Every such \(Y\) is positive integral over a virtually nilpotent group and has norm at most \(R\).
By (6) the integral of \(\log^-\) off zero is at most \(n\log R\) for each one.
Integration proves the first line of (2), allowing also \(B=0\).

Finally \(\int_0^\infty q_v\,dv\) is exactly the negative logarithmic integral off zero for \(B\).
The positive logarithm is bounded by \(n\log R\).
For a general square integral input \(A\), taking \(B=A^*A\) doubles both logarithmic parts, preserves size and at most squares the coefficient sum.
Conversely positive integral matrices are among the original tests.
This proves the asserted equivalence without transferring any inverse-moment bound from \(K\) to \(B\).

## Current assessment

[Selected decision](#decision-reviewed-inverse-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:03 |
| status | open |
| reason | Independent inspection is pending for both uses of the subgroup argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform inverse moments for a fractional full kernel and a common measurable exceptional set for small positive scales with both logarithmic applications. |
| argument | [Argument](#argument) | Short labels and displacement, volume, uniform positive quantiles for complex coefficients, integrality after restriction and integrated exceptions. |
| dependency | [C1599](Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) | Positivity, kernel comparison and omitted pairings for restriction to a subgroup. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Displacement triangle inequality and equations (5) and (6) for the diagonal product. |
| dependency | [TT20](../audits/literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(ii) for each fixed growth exponent. |
| dependency | [Gromov's theorem](../audits/literature/Loh17/readme.md#yin) | Theorem 6.3.1 for finitely generated groups, in the identified author draft. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Logarithmic limit at the predicted positive rank for whole row sections over the trivial subgroup. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Complex nullity convergence from integral convergence along products with the marked limit. |
| dependency | [Sch00](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corollary 3.2 at trivial kernel and torsion-free virtually nilpotent quotient. |

### Decision reviewed-inverse-moments

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:11 |
| status | proved |
| reason | I accept both estimates after checking the displacement bound, the mixed marked limits, the kernel gap on the restricted subgroup and the integration of the errors, with the independent review in R1859. The integral on the other scales remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform inverse moments for a fractional full kernel and a common measurable exceptional set for small positive scales with both logarithmic applications. |
| argument | [Argument](#argument) | Short labels and displacement, volume, uniform positive quantiles for complex coefficients, integrality after restriction and integrated exceptions. |
| dependency | [C1599](Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) | Positivity, kernel comparison and omitted pairings for restriction to a subgroup. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Displacement triangle inequality and equations (5) and (6) for the diagonal product. |
| dependency | [TT20](../audits/literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(ii) for each fixed growth exponent. |
| dependency | [Gromov's theorem](../audits/literature/Loh17/readme.md#yin) | Theorem 6.3.1 for finitely generated groups, in the identified author draft. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Logarithmic limit at the predicted positive rank for whole row sections over the trivial subgroup. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Complex nullity convergence from integral convergence along products with the marked limit. |
| dependency | [Sch00](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corollary 3.2 at trivial kernel and torsion-free virtually nilpotent quotient. |
| review | [R1859](../audits/reviews/Yin_R_A1859_v1.md#finding) | Independent verification of the full statement and argument, including the precise uses of the volume and nullity theorems. |
