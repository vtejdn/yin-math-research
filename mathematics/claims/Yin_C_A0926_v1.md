---
author: Yin
---

# The measure obtained from local ranks is the Brown distribution of the calculus

A homomorphism of functions into affiliated operators can lose the involution.
Assume its values have finite positive logarithm and the homomorphism is continuous into measure.
The Brown measure of every square matrix of functions can then be computed on the base space with the probability obtained from scalar ranks alone.
The same representation can still have larger ranks than point evaluation predicts.

## Statement

### Calculi with cutoffs

Use a nonempty compact metric space \(K\) and a unital complex function algebra \(D\subset C(K,\mathbb C)\) with cutoffs as in [C924](Yin_C_A0924_v1.md#central-functions).
Suppose \(D\) has a Fréchet algebra topology stronger than or equal to uniform convergence, with the following properties.

* For \(f\in D\) nonzero on a compact set \(C\), there is \(g\in D\) with \(g f=1\) on a neighborhood of \(C\).
* The pointwise exponential maps \(D\) continuously into \(D\). For each \(g\in D\), the logarithm series \(-\sum_{j\ge1} w^j g^j/j\) converges locally uniformly in \(D\) for complex \(w\) near zero.

These conditions hold in particular for smooth functions on a compact interval and on a compact cube.
Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\).
Use \(U=L^0(M)\) and \(M^\Delta=\{X\in U:\tau\log^+|X|<\infty\}\).
Suppose
\[
                     \Pi:D\to U
\]
is a unital complex algebra homomorphism continuous into measure, with \(\Pi(D)\subset M^\Delta\).
We require no continuity for a logarithmic norm and no preservation of the involution.
Let \(\rho\) be its Sylvester matrix rank and \(\mu\) the probability from (1) of C924.

For each \(k\)-by-\(k\) matrix \(B\) over \(D\), with summed matrix trace on the left,
\[
 \begin{split}
      \mu_{\Pi(B)}^{\rm Brown}
               &=\int_K\sum_{j=1}^k\delta_{\lambda_j(B(x))}\,d\mu(x),\\
      \log\Delta_k(\Pi(B)-zI)
               &=\int_K\log|\det(B(x)-z I)|\,d\mu(x)
                                             \qquad(z\in\mathbb C).
 \end{split}                                                       \tag{1}
\]
The Brown measure has mass \(k\), eigenvalues on the right count algebraic multiplicity, and the full logarithms allow \(-\infty\).
For a scalar function \(f\) the Brown measure is \(f_*\mu\).
If each value of \(\Pi\) belongs to tracial \(L^2\), one has in addition
\[
                              \tau\Pi(f)=\int_K f\,d\mu .           \tag{2}
\]
The rank conclusion is the [inequality and scalar test in C924](Yin_C_A0924_v1.md#the-commutative-test).
For instance on the smooth interval the unital map \(f\mapsto f(x)I_2+f'(x)e_{12}\) with normalized matrix trace has base and coordinate Brown probability \(\delta_x\).
It gives \(z_0-x\) rank \(1/2\) for the real coordinate \(z_0\).
The full classification on this interval is given by [C925](Yin_C_A0925_v1.md#rank-data).

### A compact set as an invariant projection

For compact \(C\subseteq K\) put
\[
       p_C=\bigwedge_{f=0\text{ near }C}\pi_{\ker\Pi(f)} .
\]
Then \(\tau(p_C)=\mu(C)\).
Its range on affiliated columns is invariant for all \(\Pi(f)\).
For \(\mu(C)>0\) the compressed homomorphism into \(p_C U p_C\) has base measure \(\mu|_C/\mu(C)\).
More generally for any rectangular \(B\) with \(n\) columns,
\[
           \operatorname{rk}(\Pi(B)(I_n\otimes p_C))=\mu_B(C) .     \tag{3}
\]
The matrix measure \(\mu_B\) uses the **original** rank.
These projection identities require only the algebra homomorphism and the cutoffs, with no logarithmic or continuity assumptions.
The projections need not commute with the calculus.

## Argument

### Locality on the base

If \(f\) vanishes near \(C\), then \(\Pi(f)p_C=0\), so commuting the represented functions through this equation gives invariance.
This uses the identification of the kernel on affiliated columns with the kernel projection summand by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Any cutoff \(h\) equal to one near \(C\) satisfies \(\Pi(h)p_C=p_C\).
For every open \(O\supset C\) take such a cutoff supported in \(O\).
It follows from (1) of C924 that \(\tau(p_C)\le\mu(C)\).
The complementary projection is the join of the output supports of the \(\Pi(f)^*\) for \(f\) vanishing near \(C\).
For every finite list choose a common cutoff \(g\) supported outside \(C\) equal to one on all their supports.
Since each \(f=fg\), these output supports lie under that of \(\Pi(g)^*\).
Its trace is at most \(\mu(K\setminus C)\).
Normality proves equality for \(\tau(p_C)\).

The same first cutoff gives the upper bound in (3).
For the opposite inequality, at tolerance \(\epsilon>0\) take \(g\) supported outside \(C\) with \(\rho(g)>\mu(K\setminus C)-\epsilon\) and choose \(h\) equal to one near \(\operatorname{supp}g\) and supported outside \(C\).
Then \(\Pi(1-h)\) has rank at most \(1-\rho(g)<\mu(C)+\epsilon\) by the product with \(\Pi(g)\), and its range contains \(p_C U\).
Now split \(B=hB+(1-h)B\).
The first image has rank at most \(\mu_B(K\setminus C)\).
For the second, beyond the contribution from \(p_C\) the input image of the diagonal copies of \(\Pi(1-h)\) has dimension at most \(n\epsilon\).
Indeed remove \(p_C\) from its range projection and bound the rank on the remaining summand by the dimension of that summand.
Subtract the first measure from the total and send \(\epsilon\) to zero to get (3).

Invariance makes compression an algebra homomorphism since \(p_C\Pi(f)p_C=\Pi(f)p_C\).
For every open set its base mass multiplied by \(\mu(C)\) is at most the original mass by (1) of C924 and compression.
The cut base probability vanishes outside \(C\), since every test supported there vanishes near \(C\).
Domination on all Borel sets and equality of the total mass on \(C\) give the asserted normalized restriction.

### Exponentials with logarithmic moments

Write \(\log\Delta\) for the full logarithmic determinant with normalized trace here.
We use the [logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Brown measure theorem and invariant-corner formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) of Haagerup and Schultz, including for the nonzero corners with their normalized traces.
Values of compressed maps still belong to the logarithmic ring by multiplication by bounded projections, and compression is continuous into measure.

For \(\Psi\) equal to the original map or any of the nonzero compressed maps, the function
\[
                     \ell(f)=\log\Delta(\Psi(\exp f))
\]
is real valued and additive by multiplicativity, since the inverse is the image of \(\exp(-f)\) and both have finite positive logarithm.
In fact \(\ell\) is continuous and real linear.
To see this use the closed sets on which both
\(\tau'\log^+|\Psi(\exp(\pm f))|\) are at most \(n\), with \(\tau'\) the appropriate normalized trace.
The positive logarithm integral is lower semicontinuous in measure.
For instance use the tail formula integrating the strict tail above \(s\) against \(ds/s\) from one to infinity.
Each strict tail is lower semicontinuous, by the sum inequality at a slightly increased threshold for the limit and then right continuity.
Fatou's lemma proves the assertion.
The closed sets cover \(D\), so by Baire one has nonempty interior.
The negative part of the logarithm of an invertible image equals the positive part of the inverse in trace by polar decomposition.
Thus \(\ell\) is bounded on an open set and additivity bounds it on a neighborhood of zero.
Dividing by integers proves continuity at zero, and rational homogeneity extends to real homogeneity.

### Scalar Brown measures

Fix a nonzero compact cut \(p_C\), put \(\Psi(f)=p_C\Pi(f)p_C\), and take \(z\notin f(C)\).
Choose \(g\in D\) with \(g(f-z)=1\) near \(C\).
Then \(\Psi(g)\) is the inverse of \(\Psi(f)-zp_C\).
For complex \(w\) near zero,
\[
    \log\Delta(\Psi(f)-(z+w)p_C)
       =\log\Delta(\Psi(f)-zp_C)
              +\ell\left(-\sum_{j\ge1} w^j g^j/j\right).
\]
The series is available in \(D\) and its exponential is \(1-wg\).
The last function of \(w\) is harmonic.
Indeed every partial sum after application of the real linear functional is harmonic and convergence is locally uniform by continuity.
Thus the Brown probability in this corner is supported on \(f(C)\), since it is the distributional Laplacian divided by \(2\pi\).

By the invariant-corner formula the full Brown probability assigns \(f(C)\) mass at least \(\tau(p_C)=\mu(C)\).
For every closed set \(F\) of the plane take \(C=f^{-1}(F)\).
The full Brown probability assigns \(F\) at least \(\mu(f^{-1}(F))\), also when the cut is zero.
Regularity and equality of total masses prove \(\mu_{\Pi(f)}^{\rm Brown}=f_*\mu\).
The full potential identity at every point follows from the same Brown measure theorem.

### All matrix sizes

For each leading principal minor \(d_j(z)\) of \(B-zI\), including \(d_0=1\), the scalar identity gives
\[
             \log\Delta(\Pi(d_j(z)))
                             =\int_K\log|d_j(z)(x)|\,d\mu(x).
\]
The right sides are finite for planar almost every \(z\).
Indeed the scalar roots are the eigenvalues of bounded complex matrices on a compact base, and are uniformly bounded.
The sum of a continuous function over the roots with multiplicities is continuous in the coefficients, by compactness of the roots and passage to the limit in the product polynomial.
Thus the averaged eigenvalue measures are well defined and compactly supported.
Their logarithmic potentials are locally integrable by integration of the absolute logarithm over bounded planar disks and Fubini's theorem.

For a common parameter with all leading logarithms finite, all their images are units of \(M^\Delta\) by [HS07, Lemma 2.3](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
The entries of \(\Pi(B)-zI\) commute with each other and with the inverses of those minors.
Ordinary elimination in this commutative subring therefore gives pivots
\(\Pi(d_j(z))\Pi(d_{j-1}(z))^{-1}\).
This follows inductively by eliminating the first column with its unit pivot and using the product of that pivot and each subsequent leading determinant of the Schur complement.
The unit triangular factors have determinant one by repeated [invariant-corner factorization](../audits/literature/HS07/Yin_U002.md#invariant-corners).
With summed trace the pivot logarithms telescope to the logarithm of the last minor.
Thus the matrix potential equals that of the averaged eigenvalue measure almost everywhere.
Taking distributional Laplacians gives equality of the measures.
By the full potential formula in HS07 this gives equality at **every** \(z\), also for singular pivots or a divergent negative logarithm.

### Identifying the trace

Suppose the values of \(\Pi\) lie in tracial \(L^2\), as in particular when \(\Pi\) is continuous into that space.
Use the logarithm series in \(D\) with \(g=f\) to obtain the expansion
\[
                       \log(1+t f)=t f+O(t^2)
\]
in the sense of each seminorm on \(D\).
In particular \(\ell(\log(1+t f))=t\ell(f)+O(t^2)\).
Here for a real parameter the latter also follows by applying the continuous real linear functional directly to the series.
For real \(t\) near zero Jensen's inequality for the tracial spectral measure gives
\[
              \ell(\log(1+t f))=\log\Delta(I+t\Pi(f))
                       \le \tfrac12\log\tau(|I+t\Pi(f)|^2)
                       =t\,\Re\tau\Pi(f)+O(t^2).
\]
Taking both signs yields \(\ell(f)=\Re\tau\Pi(f)\).
But the scalar Brown formula applied to \(\exp f\) at zero gives \(\ell(f)=\int\Re f\,d\mu\).
Applying the same argument to \(if\) proves (2).

For the stated smooth examples the cutoff condition follows from ordinary smooth bumps, and multiplying a local reciprocal by a cutoff gives the required extension.
The exponential is continuous by the chain rule.
The derivatives of a fixed order \(r\) of \(g^j\) are bounded by \(C_r (1+j)^r \max(1,\|g\|_\infty)^j\), with constants depending on the derivatives of \(g\) up to that order.
This follows by distributing the \(r\) differentiations among the factors.
The required series thus converges locally uniformly near zero for all seminorms on the same disk.
In the two-by-two example the product rule gives a unital homomorphism, and every cutoff equal to one near \(x\) maps to the identity.
Functions supported away from \(x\) map to zero.
This identifies the base measure and the two ranks directly.

## Current assessment

[Selected decision](#decision-reviewed-local-brown)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:39 |
| status | open |
| reason | Test whether the probability obtained from scalar ranks already determines all Brown measures of a smooth calculus, including unbounded images with pointwise positive logarithmic moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compact metric base with cutoffs, local inverse and series hypotheses, measure-continuous homomorphisms into the logarithmic ring, all square matrices, compact cut ranks without continuity and the extra trace equality for square-integrable values. |
| argument | [Argument](#argument) | Compact support projections, the Baire estimate for full logarithms of exponential images, harmonicity off the cut, the invariant-corner measure, elimination away from exceptional parameters, and Jensen at the identity. |
| dependency | [C924](Yin_C_A0924_v1.md#decision-reviewed-central-disintegration) | Matrix measures determined by local cutoffs, regularity and the test for the rank formula. |
| dependency | [C925](Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Scope of the stronger interval classification and Taylor example. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Algebraic kernels, ranges and their dimensions in the affiliated ring. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring, units with positive determinants and multiplicativity on all matrix sizes. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Affiliated Brown potential, uniqueness and the invariant-corner identity in normalized and summed traces. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Tracial tail estimates and rank cuts. |
| support | [C857](Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) | Comparison with bounded holomorphic evaluation and elimination at the leading minors. |

### Decision reviewed-local-brown

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:46 |
| status | proved |
| reason | The invariant projection of a compact set has precisely its local rank mass. The real logarithm of each exponential determinant is a continuous additive functional. The resulting local Brown support and the leading minors determine the full logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compact metric base with cutoffs, local inverse and series hypotheses, measure-continuous homomorphisms into the logarithmic ring, all square matrices, compact cut ranks without continuity and the extra trace equality for square-integrable values. |
| argument | [Argument](#argument) | Compact support projections, the Baire estimate for full logarithms of exponential images, harmonicity off the cut, the invariant-corner measure, elimination away from exceptional parameters, and Jensen at the identity. |
| dependency | [C924](Yin_C_A0924_v1.md#decision-reviewed-central-disintegration) | Matrix measures determined by local cutoffs, regularity and the test for the rank formula. |
| dependency | [C925](Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Scope of the stronger interval classification and Taylor example. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Algebraic kernels, ranges and their dimensions in the affiliated ring. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring, units with positive determinants and multiplicativity on all matrix sizes. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Affiliated Brown potential, uniqueness and the invariant-corner identity in normalized and summed traces. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Tracial tail estimates and rank cuts. |
| support | [C857](Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) | Comparison with bounded holomorphic evaluation and elimination at the leading minors. |
| review | [R884](../audits/reviews/Yin_R_A0884_v1.md#finding) | Independent check of the projection identities, Baire and logarithm arguments, affiliated invariant corners, all matrix parameters and the square-integrable trace conclusion. |
