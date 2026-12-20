---
author: Yin
---

# A power test for Brown spectral mapping

The local rank formula for Brown measures remains valid if only the matrix being evaluated belongs to the logarithmic ring.
For the other functions we use the powers of functions with uniform norm strictly below one.
We do not assume any continuity of the homomorphism in this test.

## Statement

Let \(K\) be compact metric and \(D\subset C(K,\mathbb C)\) a unital algebra with the cutoffs of [C924](Yin_C_A0924_v1.md#central-functions).
Assume a reciprocal in \(D\) is available near every compact set on which a given function in \(D\) is nonzero.
Let \(M\) be a von Neumann algebra with a faithful normal tracial state, write \(U=L^0(M)\) and let \(\Pi:D\to U\) be a unital complex algebra homomorphism.
Assume
\[
           \|g\|_\infty<1\quad\Longrightarrow\quad
         \Pi(g)^{n_j}\longrightarrow0\ \text{in measure for some }
                                      n_j\to\infty .                \tag{1}
\]
The sequence may depend on \(g\).
Let \(\mu\) be the base probability of the induced Sylvester rank.

For every square matrix \(B\) over \(D\) such that \(\Pi(B)\) belongs to the logarithmic ring of its matrix algebra, the Brown measure and full logarithmic identities of [C926 (1)](Yin_C_A0926_v1.md#calculi-with-cutoffs) hold, with summed matrix trace.
The only integrability here is finiteness of the positive logarithm integral of \(|\Pi(B)|\).
For a scalar \(f\) with **bounded** \(\Pi(f)\),
\[
                         \tau\Pi(f)=\int_K f\,d\mu .                \tag{2}
\]
In particular a homomorphism of smooth functions on a compact cube continuous into measure obeys (1) on the entire domain, whether or not its values have any moments.

## Argument

### What a single power sequence can force

Use [Haagerup and Schultz on the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and [the Brown formula](../audits/literature/HS07/Yin_U002.md#hs07-u002), including in normalized nonzero corners.
For \(S\in M^\Delta\) write \(H(S)=\tau\log^+|S|\).
We use
\[
                          H(XY)\le H(X)+H(Y).                       \tag{3}
\]
This is also the positive logarithm case of [Fack and Kosaki, Theorem 4.2 (iii), p. 286](../literature/pdf/FK86.pdf#page=19), using that \(s\mapsto\log^+(\exp s)\) is convex and taking the full trace interval.
Here is a direct proof in finite trace.
Write
\[
       D=\max(I,|X|),\qquad E=\max(I,|Y^*|).
\]
In this calculation only, \(D\) denotes the positive operator.
Then \(X D^{-1}\) and \(E^{-1}Y\) are contractions by polar decomposition.
Left or right multiplication by a contraction cannot increase \(H\), by spectral truncation and the rank bound on the remainder.
The inverse of \(DE\) is a contraction, so \(|DE|\ge I\).
Now multiplicativity and equality of the singular laws of \(Y,Y^*\) give
\[
                 H(XY)\le H(DE)=\log\Delta(DE)=H(X)+H(Y).
\]

Suppose \(S^{n_j}\to0\) in measure.
For \(R>1\) and \(n=n_j\),
\[
 \frac{H(S^n)}n\le(\log R)\,\tau(1_{(1,\infty)}(|S^n|))
                     +\frac{H((S/R)^n)}n
       \le(\log R)\,\tau(1_{(1,\infty)}(|S^n|))+H(S/R).
\]
Let \(j\to\infty\) before \(R\to\infty\).
The upper bound tends to zero by integrability of the positive logarithm of \(|S|\).
The Brown measure of \(S^n\) is the pushforward by the \(n\)-th power.
Indeed factor \(S^n-zI\) into the \(n\) linear factors and use multiplicativity including at determinant zero, then the uniqueness of the logarithmic potential.
By [HS07, Lemma 2.20](../literature/pdf/HS07--author.pdf#page=19),
\[
             n\int\log^+|w|\,d\mu_S(w)\le H(S^n).
\]
One may also use the circular average of the potential in [Theorem 2.7 (iii)](../literature/pdf/HS07--author.pdf#page=8).
For each \(|z|=1\) the bound
\(\log\Delta(S^n-zI)\le\log 2+H(S^n)\) follows from the singular tail shift by one, adding only \((\log 2)/n\) after division.
Thus the Brown measure of \(S\) is supported on the closed unit disk.
The boundary cannot generally be removed, as shown by [C882](Yin_C_A0882_v1.md#one-side).

### Reciprocal functions away from a compact set

Fix \(f\in D\) with \(\Pi(f)\in M^\Delta\).
Take the nonzero projection \(p_C\) for a compact set \(C\) in [C926](Yin_C_A0926_v1.md#a-compact-set-as-an-invariant-projection).
The compressed homomorphism \(\Psi\) satisfies (1) since \(\Psi(g)^n=p_C\Pi(g)^n p_C\).
Write \(T=\Psi(f)\) with normalized trace on the corner, and denote its unit by \(I\) for this calculation.
Then \(T\) belongs to the logarithmic ring.

For almost every \(z\) in the plane, \(\log\Delta(T-zI)>-\infty\) by local integrability of the Brown potential.
For any such \(z\notin f(C)\) put \(d=\operatorname{dist}(z,f(C))>0\).
Take \(g\in D\) equal to \(1/(f-z)\) near \(C\).
It follows that \(\Psi(g)=(T-zI)^{-1}\), which belongs to the logarithmic ring by the finite logarithm.
For each \(0<r<d\), use a cutoff equal to one near \(C\) and supported where \(|r g|<1\).
Multiplying \(r g\) by that cutoff leaves its compression unchanged and makes its uniform norm strictly below one by compactness.
Thus \(r(T-zI)^{-1}\) satisfies the preceding single power test and has Brown measure in the closed unit disk.

For clarity, the Brown measure of \((T-zI)^{-1}\) is the image of \(\mu_T\) under \(w\mapsto(w-z)^{-1}\).
There is no mass at \(z\), and the negative logarithm there is integrable.
For \(\lambda\ne0\) factor the difference from \(\lambda I\) as
\[
       (T-zI)^{-1}(-\lambda I)\big(T-(z+\lambda^{-1})I\big).
\]
At \(\lambda=0\) use the logarithm of the inverse.
Both computations give the asserted image by the full potential formula, and scaling follows by scalar factorization.
It follows that \(\mu_T\) vanishes in the open disk of radius \(d\) about \(z\) by sending \(r\uparrow d\).
The good \(z\)'s have full planar measure, so these disks cover the entire complement of \(f(C)\).
Indeed near any point of this complement choose a good center closer than one third of the original distance to \(f(C)\).
Thus the corner Brown measure is supported on \(f(C)\).

As in [the compact cut argument of C926](Yin_C_A0926_v1.md#scalar-brown-measures), the invariant-corner identity now gives \(\mu_{\Pi(f)}=f_*\mu\) by testing inverse images of all closed sets.
This step uses only the algebraic projection construction of C926 and the logarithmic ring for the particular image \(\Pi(f)\).

### Matrices and bounded traces

If \(\Pi(B)\) is in the logarithmic ring, all its entries are there by matrix-unit compression.
Hence so are the images of every leading minor of \(B-zI\) by the ring property.
The [leading-minor argument in C926](Yin_C_A0926_v1.md#all-matrix-sizes) applies using the scalar conclusion just proved, since no other images enter it.
This proves both matrix formulas.

For bounded \(T=\Pi(f)\), the first complex moment of the Brown probability equals \(\tau(T)\).
To see this take a small complex \(v\).
The scalar formula gives
\[
           \log\Delta(I-vT)=\int\log|1-v f|\,d\mu .
\]
Indeed this follows from the affine scalar change in the Brown formula for \(T\).
The left hand side has expansion \(-\Re(v\tau(T))+O(|v|^2)\) by the norm power series for the logarithm of \((I-vT)^*(I-vT)\).
The corresponding uniform scalar expansion on \(K\) proves (2) by testing real and imaginary \(v\).

Finally if \(g\) is smooth on a compact cube and \(\|g\|_\infty<1\), the Leibniz rule bounds each derivative of fixed order \(r\) of \(g^n\), \(n>r\), by \(C_r(1+n)^r \|g\|_\infty^{n-r}\).
The powers tend to zero in the smooth topology.
Continuity into measure gives (1) for the whole sequence.

## Current assessment

[Selected decision](#decision-reviewed-power-locality)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:43 |
| status | open |
| reason | Remove the assumption of positive logarithmic moments for a whole smooth calculus while retaining a Brown law for each matrix in the logarithmic ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Central cutoff algebra with compact-set reciprocals, individual subsequences for strict uniform contractions, no continuity requirement, and the particular matrix satisfying the logarithmic integrability condition. |
| argument | [Argument](#argument) | Product bound by two positive factors, tails of large powers, reciprocal test off each closed image, invariant corners and transfer to all matrix sizes. |
| dependency | [C926](Yin_C_A0926_v1.md#argument) | Purely algebraic localization, closed-set Brown comparison, and the leading minors in all matrix sizes. |
| dependency | [C924](Yin_C_A0924_v1.md#central-functions) | Local matrix and base measures from arbitrary ranks. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and determinant identities, and inverse with finite positive logarithm. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and both invariant corners. |
| dependency | [HS07, Theorem 2.7 (iii)](../literature/pdf/HS07--author.pdf#page=8) | The circle average for the positive logarithm of the Brown measure, applied to each fixed power. |
| support | [HS07, Lemma 2.20](../literature/pdf/HS07--author.pdf#page=19) | Sharper direct comparison of positive logarithms, unnecessary for the argument via the circle average. |
| support | [FK86, Theorem 4.2 (iii)](../literature/pdf/FK86.pdf#page=19) | General singular number bound giving (3), which is proved directly here. |
| support | [C882](Yin_C_A0882_v1.md#one-side) | Example retaining the boundary under convergence of powers in measure. |

### Decision reviewed-power-locality

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:49 |
| status | proved |
| reason | A logarithmic product estimate bounds the Brown radius under a single null subsequence. Applying this to local reciprocals removes the assumption on the full image algebra. The direct factorizations and bounded moment are also attributed below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Central cutoff algebra with compact-set reciprocals, individual subsequences for strict uniform contractions, no continuity requirement, and the particular matrix satisfying the logarithmic integrability condition. |
| argument | [Argument](#argument) | Product bound by two positive factors, tails of large powers, reciprocal test off each closed image, invariant corners and transfer to all matrix sizes. |
| dependency | [C926](Yin_C_A0926_v1.md#argument) | Purely algebraic localization, closed-set Brown comparison, and the leading minors in all matrix sizes. |
| dependency | [C924](Yin_C_A0924_v1.md#central-functions) | Local matrix and base measures from arbitrary ranks. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and determinant identities, and inverse with finite positive logarithm. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and both invariant corners. |
| dependency | [HS07, Theorem 2.7 (iii)](../literature/pdf/HS07--author.pdf#page=8) | The circle average for the positive logarithm of the Brown measure, applied to each fixed power. |
| support | [HS07, Lemma 2.20](../literature/pdf/HS07--author.pdf#page=19) | Sharper direct comparison of positive logarithms, unnecessary for the argument via the circle average. |
| support | [FK86, Theorem 4.2 (iii)](../literature/pdf/FK86.pdf#page=19) | General singular number bound giving (3), which is proved directly here. |
| support | [C882](Yin_C_A0882_v1.md#one-side) | Example retaining the boundary under convergence of powers in measure. |
| support | [HS07, Propositions 2.14–2.16](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) | Positive scaling, translation, powers and reciprocals with the stated logarithmic condition. |
| support | [Hall and Kemp, Proposition 2.4 (3)](../audits/literature/HK19/readme.md#yin) | Established bounded first moment also proved directly in the argument. |
| review | [R885](../audits/reviews/Yin_R_A0885_v1.md#finding) | Independent review of every power and local reciprocal hypothesis, the logarithmic estimates, exceptional shifts, corner supports, full matrix laws and bounded scalar trace. |
