---
author: Yin
---

# Polynomial control of a change of representation

A change of representation may fail to preserve the involution.
Suppose it preserves the trace and has a polynomial bound in tracial square norm after cutting down by a common pair of large projections.
On each self-adjoint matrix this gives a smooth calculus.
The degree of the bound limits the orders carried by the atoms.
In the linear case the change preserves every rectangular rank and extends through all relative inverses.

## Statement

### A filtered algebra

Let \(M,N\) be von Neumann algebras with faithful normal tracial states \(\tau,\sigma\).
Use increasing complex linear spaces \(D_j\subset M\), \(j\ge0\), containing the identity and closed under the adjoint, with \(D_j D_k\subset D_{j+k}\).
Set \(D=\bigcup_j D_j\).
Let \(\Phi:D\to L^0(N)\) be a unital complex algebra homomorphism with
\[
            \Phi(D)\subset L^1(N),\qquad \sigma\Phi(x)=\tau(x).
\]
No continuity or star condition is imposed.
Assume that for an integer \(r\ge1\) and for each \(\epsilon>0\) there are projections \(p,q\in N\) and \(C_\epsilon<\infty\) such that
\[
 \sigma(I-p)+\sigma(I-q)<\epsilon,\qquad
 \|p\Phi(x)q\|_2\le C_\epsilon(1+j)^r \|x\|_{2,\tau}
                        \quad(j\ge0,\ x\in D_j).                   \tag{1}
\]
The two projections must work on the entire filtered algebra at this tolerance.

For a self-adjoint \(H\in M_m(D)\), let \(\nu_H\) be its spectral probability for normalized matrix trace.
For any \(R>\|H\|\), the homomorphism \(a\mapsto\Phi(a(H))\) on scalar polynomials has a unique extension
\[
                 \Pi_H:C^\infty([-R,R])\longrightarrow L^0(M_m(N))
\]
continuous from the smooth topology to measure.
Its base probability of [C924](Yin_C_A0924_v1.md#central-functions) is \(\nu_H\), and its Taylor lengths at the atoms in [C925](Yin_C_A0925_v1.md#rank-data) are at most \(r\).
In particular with \(\Phi(H)\) evaluated entrywise,
\[
 \begin{split}
           \mu_{\Phi(H)}^{\rm Brown}&=\nu_H,\\
      \operatorname{rk}_N(\Phi(H)^j)&=\operatorname{rk}_M(H)
                                                 \quad(j\ge r),\\
      \operatorname{rk}_N(\Phi(H))&\ge\operatorname{rk}_M(H).
 \end{split}                                                       \tag{2}
\]
The Brown measure in this display uses probability trace.
The ranks here and below use summed diagonal trace.
The same assertions hold for every real shift by applying them to \(H-aI\).

### Rectangular matrices and the linear case

For \(B\in M_{m,n}(D)\) put \(X=\Phi(B),\,Y=\Phi(B^*)\) and \(s=\operatorname{rk}_M B\).
Then
\[
 \begin{split}
            \operatorname{rk}_N X,\ \operatorname{rk}_N Y&\ge s,\\
            \operatorname{rk}_N((XY)^j)
                =\operatorname{rk}_N((YX)^j)&=s
                                   &&(2j\ge r,\ j\ge1),\\
            \operatorname{rk}_N\big(X(YX)^j\big)
                =\operatorname{rk}_N\big(Y(XY)^j\big)&=s
                                   &&(2j+1\ge r,\ j\ge0).
 \end{split}                                                       \tag{3}
\]
The ranks on the last two lines mean the ranks of the entire products.
For \(r=1\) the original ranks are preserved at all sizes.
Consequently \(\Phi\) extends uniquely as a rank-preserving algebra homomorphism on the actual star-regular closure of \(D\) in \(L^0(M)\).
For \(r>1\) we make no assertion of equality for the original ranks.

### Twisting a regular representation

In this group application the source is the group von Neumann algebra on each finitely generated subgroup.
Let \(G\) be any discrete group and \(\theta:G\to L^0(N)^\times\) a group homomorphism with \(\theta(g)\in L^1(N)\) for every \(g\).
For every finitely generated subgroup with a finite generating set and each \(\epsilon>0\), suppose there are \(p,q\) as in (1) with
\[
                   \|p\,\theta(g)\,q\|_2\le C_\epsilon(1+|g|)^r
                                                                       \tag{4}
\]
on the subgroup.
The choices may depend on the subgroup and generating set.
Then (2) and (3) apply to
\[
              \Phi(g)=\lambda_G(g)\otimes\theta(g)
                \quad\text{in }L^0(\mathcal N(G)\bar\otimes N).
\]
In particular for \(r=1\) all ranks are preserved, with no restriction on the group.
For a representation by \(d\)-by-\(d\) complex matrices use normalized trace on \(M_d(\mathbb C)\).
In summed trace on the ordinary enlarged matrix this means multiplication of the group rank by \(d\).
Compare [Boschheidgen and Jaikin-Zapirain, Conjecture 2 and Theorem 1.1](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) for the finite-dimensional twisted rank question and their result on sofic groups.
Here the hypothesis is on the representation.

## Argument

### Polynomial completion

Use normalized traces on the \(m\)-by-\(m\) matrices until converting ranks.
Choose \(a\ge1\) with \(H\in M_m(D_a)\).
For a polynomial \(f\) of degree at most \(n\), (1) applied entrywise and summed gives, with \(P=I_m\otimes p,\ Q=I_m\otimes q\),
\[
             \|P\Phi(f(H))Q\|_2
                  \le C_\epsilon(1+an)^r\|f\|_{L^2(\nu_H)} .       \tag{5}
\]
Both outside cuts together cost less than \(\epsilon\) in normalized rank.

Take \(T_j(\cos\alpha)=\cos(j\alpha)\) and for smooth \(f\) use the cosine series of \(f(R\cos\alpha)\), say
\[
                         f(x)=\sum_{j\ge0} b_j T_j(x/R)
                            \qquad(-R\le x\le R).
\]
Composition gives a smooth even periodic function, using the one-sided derivatives at its turning points.
Repeated integration by parts gives \(|b_j|\le C_{R,h}(1+j)^{-h}\|f\|_{C^h}\) for each \(h\ge1\).
The uniformly absolutely convergent series for \(h\ge2\) equals the original function by Fourier uniqueness, or by density of polynomials in the cosine in the continuous even functions.
For a polynomial the coefficients vanish beyond its degree.
Since \(\|T_j(\cdot/R)\|_{L^2(\nu_H)}\le1\), summing (5) for its terms bounds the cut square norm by \(C'_\epsilon\|f\|_{C^{r+2}}\) for every polynomial.
The dimension loss and the spectral tail bound by the second moment prove continuity from this norm to measure.

Polynomials are dense in \(C^{r+2}\) on this interval by uniform approximation of the last derivative followed by repeated integration with the original initial data.
Use [completeness and continuous products in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) to extend the algebra map and restrict it to \(C^\infty\).
Polynomials are also dense for the Fréchet topology by using approximations of increasing orders.
This gives uniqueness in the stated class.

### Identifying the probability

Let \(\mu\) be the base probability of the rank induced by \(\Pi_H\).
For a polynomial \(f\), \(T=\Pi_H(f)\) belongs to \(L^1\) by hypothesis, also in matrix sizes by the finite sum of entries.
It has finite positive logarithm.
By [C927](Yin_C_A0927_v1.md#statement) its Brown probability is \(f_*\mu\), since the smooth extension satisfies the power test.
In particular that probability is compactly supported.

Here the first Brown moment is the normalized trace even with only \(T\in L^1\).
We give the detail since [the ordinary bounded version](../audits/literature/HK19/readme.md#yin) would not suffice.
Write \(\sigma_m\) for the normalized trace.
At small complex \(v\), the compact Brown support and the full logarithmic formula give
\[
  -\Re\left(v\int z\,d\mu_T^{\rm Brown}(z)\right)+O(|v|^2)
      =\log\Delta(I-vT)\le\log\|I-vT\|_1 .
\]
Use the scalar expansion on the compact support for the equality and Jensen on the singular law for the inequality.
The last expression is \(-\Re(v\sigma_m(T))+o(|v|)\).
For a bounded truncation \(T_j\) this follows by the norm expansion of the positive square root at \(I\) applied to \((I-vT_j)^*(I-vT_j)\).
For the difference in the two trace norms the cost is at most \(|v|\|T-T_j\|_1\) by the triangle inequality.
Take \(v\) to zero before removing the truncation.
Both signs of real and imaginary \(v\) now prove the moment identity.

Trace preservation on polynomials gives
\[
                \int f\,d\mu=\sigma_m(\Phi(f(H)))=\int f\,d\nu_H .
\]
Uniform polynomial density on the interval proves equality of the probabilities, and the coordinate function gives the Brown assertion in (2).

### Limiting the order of every atom

We use [C925](Yin_C_A0925_v1.md#realization) for the continuous homomorphism \(\Pi_H\), so infinite Taylor lengths are absent.
The polynomial estimate (5) holds after cuts.
The localized polynomials of [C925](Yin_C_A0925_v1.md#an-order-bound-from-polynomial-growth) still suffice.
At a fixed atom \(x\) of \(\mu\) take the polynomials \(f_j\) there with leading term \((z-x)^r\), degree \(O(j)\), and \(j^r f_j\to0\) pointwise with a uniform bound on the interval.
For each fixed pair of cuts in (5), \(\|P\Pi_H(f_j)Q\|_2\to0\) by bounded convergence.
The ranks lost to the cuts are at most \(\epsilon\), so \(\Pi_H(f_j)\to0\) in measure by taking arbitrary tolerances.
Put \(f=(z-x)^r\) and denote by \(a_i\) the rank of the \(i\)-th coordinate power at the germ \(x\).
Since \(f-f_j\) vanishes there to order at least \(r+1\),
\[
  1-\mu(\{x\})+\mu(\{x\})a_r
             =\rho(f)\le\liminf_j\rho(f-f_j)
             \le 1-\mu(\{x\})+\mu(\{x\})a_{r+1}.
\]
Here \(\rho\) is the induced rank on the interval, lower semicontinuity in measure gives the first inequality and the [atomic rank formula](Yin_C_A0925_v1.md#a-single-atom) gives the second.
Thus \(a_r=a_{r+1}\) and all the Taylor lengths are at most \(r\).

For the power \(z^j\) of the real coordinate, \(j\ge r\), every germ away from zero gives rank one and every remaining Taylor length at zero gives rank zero.
At \(j=1\) the rank can only be larger than or equal to this value.
Multiplying by \(m\) gives the remaining assertions of (2).

### Recovering the two separate ranks

Use (2) on
\[
                  H=\begin{pmatrix}0&B\\B^*&0\end{pmatrix}
\]
and separately on \(B B^*\), \(B^*B\).
Then \(\Phi(H)=\begin{pmatrix}0&X\\Y&0\end{pmatrix}\).
Each positive power of \(XY=\Phi(B B^*)\) and \(YX=\Phi(B^*B)\) has rank at least \(s\) by the spectral calculation, since all nonzero spectral points contribute full scalar rank.
Consequently \(X(YX)^j\) has rank at least \(s\) by multiplying on the right by \(Y\) to get \((XY)^{j+1}\).
Likewise \(Y(XY)^j\) has rank at least \(s\).
The rank of \(H\) is \(2s\).
Each even power of \(\Phi(H)\) contributes the sum of the two even ranks in (3), and each odd power contributes the sum of the two odd ones.
As soon as the exponent is at least \(r\), this sum equals \(2s\), proving (3).
For \(r=1\) apply [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) to obtain the asserted extension, with no expectation that target adjoints give the transported source adjoints.

### The group estimate

It suffices for each matrix to take the subgroup generated by its finitely many labels.
Use that subgroup's word balls for the filtration.
The ordinary and twisted ranks and tracial laws agree with those computed in the larger algebra by the subgroup inclusion and the tensor identity on the coefficient algebra.
The twisting map is an algebra homomorphism, trace preserving since every nonidentity regular coefficient has trace zero and \(\theta(e)=I\).
Its values are in \(L^1\) by the individual assumption.
For \(x=\sum_{|g|\le j}x_g g\),
\[
      \|(I\otimes p)\Phi(x)(I\otimes q)\|_2^2
               =\sum_g |x_g|^2\,\|p\theta(g)q\|_2^2
               \le C_\epsilon^2(1+j)^{2r}\|x\|_2^2
\]
by orthogonality of the regular basis.
This is exactly (1).
When the ranks agree on each group-ring matrix the extension theorem applies on the full group algebra regardless of the number of generators.
For a matrix representation, passing from normalized internal trace to summed trace multiplies every value by \(d\), as claimed.

## Current assessment

[Selected decision](#decision-reviewed-filtered-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:50 |
| status | open |
| reason | Test a change of representation by extending its polynomial evaluations to a smooth interval and eliminate the larger Taylor lengths using an estimate after two common rank cuts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All filtered unital star algebras as specified, integrable trace-preserving images with common cut square estimates, smooth extension, generalized ranks and exact ranks at linear growth, and every indicated discrete group twist. |
| argument | [Argument](#argument) | Cosine expansion, large common cuts, compact Brown support and an integrable trace derivative, localized Taylor powers and separate lower bounds on both alternating products. |
| dependency | [C924](Yin_C_A0924_v1.md#decision-reviewed-central-disintegration) | Base probability for the represented interval. |
| dependency | [C925](Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Taylor lengths and localized polynomials of linear degree. |
| dependency | [C927](Yin_C_A0927_v1.md#statement) | Brown image for each polynomial separately under continuity to measure. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Full logarithmic potential including for each integrable polynomial image. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial completeness and continuity of multiplication. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and lower semicontinuity in measure. |
| dependency | [C836](Yin_C_A0836_v1.md#inclusions) | Subgroup inclusion, spectral laws and affiliated operations. |
| dependency | [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Unique extension from all original ranks. |
| support | [HK19](../audits/literature/HK19/readme.md#yin) | Bounded first moments, with the integrable case for compact Brown support proved locally. |
| support | [BJZ24](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) | Conjecture 2 and Theorem 1.1 on pp. 1–2, matrix convention and comparison only with sofic groups. |

### Decision reviewed-filtered-transport

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:59 |
| status | proved |
| reason | Common cuts give a continuous smooth calculus, and the localized polynomial bound limits the length at each atom. The first power suffices at linear growth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All filtered unital star algebras as specified, integrable trace-preserving images with common cut square estimates, smooth extension, generalized ranks and exact ranks at linear growth, and every indicated discrete group twist. |
| argument | [Argument](#argument) | Cosine expansion, large common cuts, compact Brown support and an integrable trace derivative, localized Taylor powers and separate lower bounds on both alternating products. |
| dependency | [C924](Yin_C_A0924_v1.md#decision-reviewed-central-disintegration) | Base probability for the represented interval. |
| dependency | [C925](Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Taylor lengths and localized polynomials of linear degree. |
| dependency | [C927](Yin_C_A0927_v1.md#statement) | Brown image for each polynomial separately under continuity to measure. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Full logarithmic potential including for each integrable polynomial image. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial completeness and continuity of multiplication. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and lower semicontinuity in measure. |
| dependency | [C836](Yin_C_A0836_v1.md#inclusions) | Subgroup inclusion, spectral laws and affiliated operations. |
| dependency | [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Unique extension from all original ranks. |
| support | [HK19](../audits/literature/HK19/readme.md#yin) | Bounded first moments, with the integrable case for compact Brown support proved locally. |
| support | [BJZ24](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) | Conjecture 2 and Theorem 1.1 on pp. 1–2, matrix convention and comparison only with sofic groups. |
| support | [HK19 normalization](../audits/literature/HK19/readme.md#normalization-on-page-8) | The prefactor following (2.9) in arXiv v1 is inconsistent with (2.10). The local proof and HS07 use Brown probability. |
| review | [R886](../audits/reviews/Yin_R_A0886_v1.md#finding) | Full statement and argument including the integrable moment proof, alternating products and normalized versus internal matrix traces. |
