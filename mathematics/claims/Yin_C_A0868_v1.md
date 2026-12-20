---
author: Yin
---

# Unitarization in the affiliated algebra by common compressions

The [integration problem in measure](../tasks/Yin_T_A0009_v1.md#flexible-milestones) calls for a similarity without integrability assumptions.
We give simultaneous compression tests for groups and algebra homomorphisms.
The fixed point is obtained by minimizing a bounded trace function on a convex set which need not be compact in measure.

## Statement

### A group criterion

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(\mathcal U=L^0(\mathcal M)\), and let \(\Gamma\subseteq\mathcal U^\times\) be any subgroup.
A set \(\mathcal F\subseteq\mathcal U\) is bounded in measure if
\[
             \lim_{t\to\infty}\sup_{x\in\mathcal F}
                            \tau(1_{(t,\infty)}(|x|))=0 .
\]
The following conditions are equivalent.

1. Some \(S\in\mathcal U^\times\) makes \(S\Gamma S^{-1}\) unitary.
2. For every \(\epsilon>0\) there is a projection \(e\in\mathcal M\) with \(\tau(I-e)<\epsilon\) and \(\sup_{g\in\Gamma}\|e g e\|_\infty<\infty\).
3. The same condition holds with the tracial \(L^2\) norm.
4. There exist positive contractions \(a,b\) with zero kernels such that
   \[
                         \sup_{g\in\Gamma}\|a g b\|_2<\infty .
   \]
5. For some positive affiliated unit \(A\), the ordinary convex hull of
   \(\{g^*A g:g\in\Gamma\}\) is bounded in measure.

The projection in 2 or 3 may depend on the tolerance but must work for the entire group.
In 4 one may require \(a=b\).
In 5 the closure of this convex hull in measure contains a positive affiliated unit \(H\) with \(g^*H g=H\) for every \(g\).
One can then use \(S=H^{1/2}\).
No moment assumption on \(S\), on its inverse or on the logarithms of group elements occurs in these tests.

### An algebra criterion

Let \(\mathcal A_0\) be a unital star subalgebra dense in a unital \(C^*\)-algebra \(\mathcal A\), with the same unit.
For a unital complex algebra homomorphism \(\phi:\mathcal A_0\to\mathcal U\), the following are equivalent.

- Some affiliated similarity \(S\phi(\cdot)S^{-1}\) extends to a star representation of \(\mathcal A\) in \(\mathcal M\).
- Condition 2 holds for the image of the norm unit ball of \(\mathcal A_0\) in place of the group.
- Condition 3 holds for that image.
- Condition 4 holds for that image.

When these conditions hold, \(\phi\) extends uniquely by norm-to-measure continuity to an algebra homomorphism on \(\mathcal A\).
The resulting bounded star representations after similarity are unique up to unitary conjugacy in \(\mathcal M\).

## Argument

### Common cutoffs and weights

Use the [finite trace measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface), and the [boundedness calculation of C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) at one fixed algebra.
At every tolerance a bounded family in measure decomposes into uniformly norm-bounded parts and errors of rank below that tolerance.
Cut the absolute values on the right to see this.
Conversely the singular subspace above the norm bound has dimension at most the error rank by restriction to the kernel of the error.
Consequently products of bounded families in measure stay bounded in measure.
Multiplication on either side by such varying factors takes a sequence tending to zero in measure to another such sequence.
These statements use the expansion \(XY-X_0Y_0=(X-X_0)Y+X_0(Y-Y_0)\), subadditivity of rank and the fact that multiplication cannot increase rank.
Adjoint preserves the estimates by polar decomposition.

In 1 replace \(S\) by its positive part using polar decomposition.
Cut \(S\) to a spectral interval \([1/m,m]\) by \(e\).
Then \(e g e=(e S^{-1})(S g S^{-1})(S e)\) has norm at most \(m^2\) uniformly, proving 2.
The trace is normalized, giving 3.

For 3 choose projections \(e_n\) with complement traces below \(2^{-n}\), \(n\ge1\), and uniform \(L^2\) bounds \(K_n\) on their compressions.
Set \(p_n=\bigwedge_{j\ge n}e_j\).
These increase to \(I\) since the complement trace is at most \(\sum_{j\ge n}2^{-j}\) by the dimension bound for joins.
One has
\[
                    \|p_n g p_m\|_2\le K_{\max(n,m)}
\]
since both projections lie below \(e_{\max(n,m)}\).
Use \(d_n=2^{-n}/(1+K_n)\) and \(a=b=\sum_n d_n p_n\).
This is a norm-convergent positive contraction with zero kernel.
The double series for \(a g a\) converges absolutely in \(L^2\) with a uniform bound since
\(d_n d_m K_{\max(n,m)}\le2^{-n-m}\).
Its value is the required product by continuity in measure.
This proves 4, using only the compression hypothesis for the given family.

From 4 take \(A=a^2\).
Every convex combination \(X\) of \(g^* A g\) satisfies \(\tau(b X b)\le\sup_g\|a g b\|_2^2\).
Positivity gives uniform boundedness of \(b X b\) in measure by the scalar trace tail bound.
Multiplication by the fixed \(b^{-1}\) on both sides gives 5.

### A closed convex set of positive units

Assume 5.
Let \(\mathcal K\) be the closure of the convex hull in measure.
It is convex, positive, and bounded in measure.
For the last two facts one may use the weak convergence of spectral probabilities for self-adjoint elements converging in measure, by [BHL21, Proposition 5.7](../literature/pdf/BHL21--arxiv-v2.pdf#page=37) with the [sequential scope check](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications).
The topology is metrizable for a finite trace, and a uniform bound on the mass of an open tail persists in a weak limit.
The action \(X\mapsto g^*Xg\) permutes \(\mathcal K\) by continuity and the inverse action.

The group is bounded in measure since the squares of the moduli of \(A^{1/2}g\) belong to \(\mathcal K\).
Multiply by the fixed \(A^{-1/2}\).
This applies to the inverses as well, so the family \((g^*A g)^{-1}=g^{-1} A^{-1}(g^{-1})^*\) is bounded in measure.
We check that taking the closed convex hull introduces no kernel.

For positive \(X\) define the bounded scalar function
\[
                       F_\delta(X)=\tau(\delta(\delta I+X)^{-1})
                                   \qquad(\delta>0).
\]
It is continuous in measure by weak convergence of the scalar probabilities.
It is also convex, with the following estimate.
For \(X,Y\ge0\), write \(K=(X+Y)/2,\ B=\delta I+K\), and
\[
                   D=B^{-1/2}(X-Y)B^{-1/2}/2 .
\]
Then \(I\pm D\) are positive affiliated units by congruence with \(\delta I+X,\delta I+Y\).
In particular \(D\) is a bounded self-adjoint contraction.
Inverting both congruences and averaging gives
\[
 \begin{split}
 \tfrac12(F_\delta(X)+F_\delta(Y))-F_\delta(K)
    &=\delta\,\tau\left(B^{-1/2}\big((I-D^2)^{-1}-I\big)B^{-1/2}\right)\\
    &\ge\delta\,\|D B^{-1/2}\|_2^2 .                                \tag{1}
 \end{split}
\]
The identities take place in \(\mathcal U\).
The positive difference under the trace is bounded by the average of the two bounded resolvents before multiplication by \(\delta\), and the inequality follows by scalar calculus in \(D\).
Midpoint convexity and continuity along segments give convexity.

For the original orbit, boundedness of the inverses in measure implies
\[
                    \sup_g F_\delta(g^*A g)\longrightarrow0
                                      \quad(\delta\downarrow0).
\]
Indeed on inverse values at most \(m\) the integrand is at most \(m\delta\), and the complement has uniformly small mass for large \(m\).
Convexity and continuity give the same bound on all of \(\mathcal K\).
Since \(F_\delta(X)\) dominates the trace of the kernel projection, every \(X\in\mathcal K\) is an affiliated unit.

### Minimization in the topology of convergence in measure

For \(X\in\mathcal K\) put \(r(X)=\sup_{g\in\Gamma} F_1(g^*Xg)\).
This is bounded, invariant and lower semicontinuous in measure.
Write \(m=\inf_{\mathcal K}r\) and take any two minimizing sequences \(X_n,Y_n\).
At their midpoint choose \(g_n\) attaining the supremum within \(1/n\).
Apply (1) with \(\delta=1\) to \(X'_n=g_n^*X_n g_n,\ Y'_n=g_n^*Y_n g_n\).
The corresponding \(B_n,D_n\) satisfy
\[
             \|D_n B_n^{-1/2}\|_2^2
               \le \tfrac12(r(X_n)+r(Y_n))-m+1/n\longrightarrow0 .
\]
The family \(B_n\) is bounded in measure since \(X'_n,Y'_n\) belong to \(\mathcal K\).
The same holds for \(B_n^{1/2}\) by scalar calculus.
Therefore
\[
                 X'_n-Y'_n=2 B_n^{1/2}(D_n B_n^{-1/2})B_n
                              \longrightarrow0
\]
in measure.
Using boundedness in measure of \(g_n^{-1}\) and its adjoint on the two sides gives \(X_n-Y_n\to0\) in measure.

Taking pairs of subsequences shows that every minimizing sequence is Cauchy in measure.
The [completeness of the affiliated algebra](../audits/literature/FK86/Yin_U001.md#measure-topology-interface), closedness of \(\mathcal K\) and lower semicontinuity give a minimizer \(H\).
Taking constant sequences at two minimizers proves uniqueness.
Invariance gives \(g^*H g=H\) for all \(g\), and \(H\) has zero kernel as proved above.
Thus \(H^{1/2}g H^{-1/2}\) is unitary.
This proves 1.

### Algebra homomorphisms

A conjugated star representation is contractive, so the same spectral cutoffs of the positive part of its conjugating operator imply 2 on the image of the unit ball.
The arguments from 2 through 4 were valid for arbitrary families.
Condition 4 makes this image bounded in measure, using the fixed inverses of \(a,b\).
By linearity this gives continuity at zero from norm to measure.
Completeness and continuity of multiplication give a unique continuous unital algebra extension \(\widetilde\phi:\mathcal A\to\mathcal U\).
Every member of the closed unit ball can be approximated in norm by members of the unit ball of \(\mathcal A_0\), using scalar rescaling if necessary.
Condition 4 persists with the same weights and bound by lower semicontinuity of the \(L^2\) norm in measure, as in [C864 (5)](Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant).

Apply the group implication to \(\widetilde\phi\) on the unitary group of \(\mathcal A\).
After conjugation this group has unitary images.
For a self-adjoint contraction \(x\) in \(\mathcal A\), \(x+i(I-x^2)^{1/2}\) is unitary with real part \(x\).
The image of its inverse is the adjoint of the image, so \(x\) has bounded self-adjoint image.
By scaling and linear combinations we obtain a star representation in \(\mathcal M\).
Any two such realizations agree on the extension up to their relative affiliated intertwiner, since both conjugated maps pulled back are norm-to-measure continuous.
Intertwining the unitary group and its inverses implies that the squared modulus of this intertwiner commutes with the first unitary image.
The bounded resolvent of that squared modulus recovers all its spectral projections, so truncation gives the same commutation for the modulus.
The polar unitary alone intertwines the two images on the unitary group and hence on all of \(\mathcal A\).

## Current assessment

[Selected decision](#decision-reviewed-common-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T05:12 |
| status | open |
| reason | Check necessity and sufficiency with no moment hypothesis, closure in measure for singular positive variables and the algebra extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An arbitrary subgroup of the affiliated units, the common projection and weight tests, the bounded convex hull criterion and algebra version. |
| argument | [Argument](#argument) | Nested cutoffs, two-sided multiplication of bounded families in measure, strict midpoint estimate for shifted inverses, and minimization without local compactness. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and two-sided products of families bounded in measure, used in a fixed algebra. |
| dependency | [C864](Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant) | Lower semicontinuity of the tracial Hilbert norm under measure convergence. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness of the tracial measure topology and continuity of the algebra operations. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Proposition 5.7 on scalar spectral convergence for each sequence in measure. |
| support | [C863](Yin_C_A0863_v1.md#two-means-and-the-stability-estimate) | Inversion of the two congruences in the bounded tracial cost problem. |
| support | [Mig14](../audits/literature/Mig14/readme.md#yin) | Uniform operator norm criterion in the bounded setting, compared with common large projections here. |

### Decision reviewed-common-compression

| Field | Value |
| --- | --- |
| date | 2026-12-20T05:16 |
| status | proved |
| reason | Convexity of the shifted inverse keeps the closed orbit hull injective and forces any two minimizing sequences to approach each other in measure. One sequence of large projections gives a common weight, valid also on the completion of a dense algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An arbitrary subgroup of the affiliated units, the common projection and weight tests, the bounded convex hull criterion and algebra version. |
| argument | [Argument](#argument) | Nested cutoffs, two-sided multiplication of bounded families in measure, strict midpoint estimate for shifted inverses, and minimization without local compactness. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and two-sided products of families bounded in measure, used in a fixed algebra. |
| dependency | [C864](Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant) | Lower semicontinuity of the tracial Hilbert norm under measure convergence. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness of the tracial measure topology and continuity of the algebra operations. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Proposition 5.7 on scalar spectral convergence for each sequence in measure. |
| support | [C863](Yin_C_A0863_v1.md#two-means-and-the-stability-estimate) | Inversion of the two congruences in the bounded tracial cost problem. |
| support | [Mig14](../audits/literature/Mig14/readme.md#yin) | Uniform operator norm criterion in the bounded setting, compared with common large projections here. |
| review | [R824](../audits/reviews/Yin_R_A0824_v1.md#finding) | Independent full check of the group and algebra criteria, positive fixed point, sequential spectral inputs, extension and unitary uniqueness. |
