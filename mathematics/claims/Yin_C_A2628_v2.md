---
author: Yin
---

# Three families of right translates on the same tree

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) from the strategy delegate's calculation of the real resolvent.
The upper bounds on Gram matrices below hold even for the finite integral columns that detect a divergent logarithmic loss.
They isolate two different ways to see additional information.
One can add all three families before taking the Gram matrix or use general spectral weights on a single family.
In the latter case the lower bound survives every choice of weights.

## Statement

Take an injective \(A\in M_k(\mathbb ZG)\) over a discrete group.
Use the construction of [C2601](Yin_C_A2601_v1.md#statement), including identity padding \(X=A\oplus I_{K-k}\) to the smallest power of two \(K\ge k\).
Write
\[
  H=G\times\langle v\rangle,\qquad
  \Gamma=H*F_{3K},\qquad V=\operatorname{diag}_j\sum_{i=1}^3s_{ji},
  \qquad Z=\sqrt K XUV,
\]
with \(v\) infinite cyclic, \(s_{ji}\) the free generators, and \(U\) the unitary from C2601.
Use left convolution, regular trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and \(\mathcal P\) for the integral of the logarithm on the positive singular spectrum.
Put \(D=|XU|^2\) on \(\ell^2(H)^K\), \(M=Z^*Z\) on \(\ell^2(\Gamma)^K\) and \(d(f)=\mathrm t(f(M))/K\).

* At any positive real shift, the resolvent of \(M\) divided by its constant diagonal has the product formula (2).
  Any one or two of the three incoming families at the same output give the bounds in (3).
  On cyclic orbits the upper bound in (5) holds at small shifts.
  The lower bound is \(1/3\) on conjugates of \(H\) and on the nonexceptional cyclic orbits specified below.
  In the remaining cyclic case the exact lower endpoint (5a) tends to zero, refuting the corresponding assertion of [v1](Yin_C_A2628_v1.md#statement).
* The bounds with absolute constants persist up to absolute factors for the mixed Gram matrices of the finite integral columns in (6) and their outputs, at any two small shifts.
  The output estimates are two-sided on every cyclic orbit.
  The input lower bound on the exceptional orbit fails even at distinct shifts.
  The sum of the three families recovers the full original resolvent by (4).
* At a complex shift, (7) gives the entire compression, and (8) bounds the normalized scalar transform.
  For every bounded nonnegative Borel function \(f\), restriction of \(f(M)\) to any one or two incoming families at the same output is at least \(d(f)I/18\).
  In particular one may take the squared modulus of an arbitrary signed linear combination of the real inverse square roots.
  The upper estimate for general weights is a separate question.

## Argument

### The regular resolvent at the scale of the root
For \(u>0\) put
\[
 P=u(D+u)^{-1},\qquad Q=I-P,\qquad s=\mathrm t(P)/K,\qquad
 \lambda=\frac{1-s}{2+s},\qquad
 \beta=\frac{9Kus}{2+s},\qquad R_\beta=\beta(M+\beta)^{-1}.
\]
Each diagonal entry of \(P\) is \(s\) by [C2601 (2)](Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) and spectral integration.
Both \(s\) and \(\beta\) increase continuously and strictly with \(u\), from zero to one and from zero to infinity respectively.
For \(r(s)^2=2(1-s)/(2+s)\), [C2601 (15)](Yin_C_A2601_v1.md#fixing-one-scalar-input) gives
\[
           \chi(r(s))=9u\lambda,\qquad
           \beta=\frac{Ks}{1-s}\chi(r(s)).
\]
In particular [C2601 (12)](../claims/Yin_C_A2601_v1.md#integrating-the-root-cost) reads
\[
        \frac{2}{K}\mathcal P_G(A)
          =\int_0^1\log\frac{(2+s)\beta(s)}{9Ks}\,ds.                 \tag{1}
\]
Only the endpoint \(s=0\) can give an infinite negative part for a fixed input.

Use the forest of C2601 (3), with inputs \((j,g)\) and outputs the right cosets \(Hw\), each carrying \(\ell^2(Hw)^K\).
The three edges at \((j,g)\) deliver its value to \((j,s_{ji}g)\) in the corresponding cosets.
We claim that \(L=R_\beta/s\) has unit diagonal.
It vanishes between components.
Between two inputs in one tree its entry is the product along the unique path of the factors
\[
                  -Q_{f,e}/(2+s)                                   \tag{2}
\]
for a passage through an output from receiving coordinate \(e\) to receiving coordinate \(f\) in its copy of \(\ell^2(H)^K\).
In particular every factor has modulus at most \(\lambda\), since \(Q\ge0\) has constant diagonal \(1-s\).
For different coordinates there is also the bound \(s/(2+s)\), by positivity of \(P\).

Indeed root the tree at the starting input \(o\) with value one.
At each output give the children the values \(z=-T^*Qe\,a/(2+s)\) for parent amplitude \(a\), with \(TT^*=3I-ee^*\) as in C2601.
Then
\[
 \|z\|^2
 =\frac{3\|Qe\|^2-(1-s)^2}{(2+s)^2}|a|^2\le\lambda |a|^2,\qquad
 D(ea+Tz)=\frac{3u}{2+s}Qe\,a .
\]
For the first inequality use \(Q^2\le Q\).
For the second identity use \(ea+Tz=3Pe\,a/(2+s)\) and \(DP=uQ\).
The resulting column \(\xi\) is square summable since the root has three outputs and later inputs have two, with \(2\lambda<1\).
In \(V^*DV\xi\) each child output contributes \(3u\lambda\) times the input value.
The parent output at any nonroot input contributes \(-3u\) times that value by the formula for \(z\).
Since \(M=K V^*DV\) with \(D\) acting separately on the cosets and \(3Ku(1-2\lambda)=\beta\), we have
\((M+\beta)\xi=(\beta/s)\delta_o\).
This proves (2) for the regular operator without choosing a common orientation for translated roots.

### Two incoming families and the sum of three

Let \(E_i:\ell^2(H)^K\rightarrow\ell^2(\Gamma)^K\) send \(\delta_{j,h}\) to \(\delta_{j,s_{ji}^{-1}h}\), for \(1\le i\le3\).
These isometries have disjoint ranges and commute with the right action of \(H\).
Each receiving coordinate at the output \(H\) has one incoming member of each family.
For any \(m\) of these maps concatenate the columns into \(E_{[m]}\).
Writing \(J_m\) for the matrix of ones, (2) gives
\[
 E_{[m]}^* L E_{[m]}
               =\frac{3I-J_m\otimes Q}{2+s}.                       \tag{3}
\]
The diagonal is one because \(Q_{e,e}=1-s\).
All off-diagonal entries are exactly the single passage in (2).
The formula holds after any common right translation.
For \(m\le2\) it gives bounds \(I/3\) and \(3I/2\) on the full infinite family.
For \(E=(E_1+E_2+E_3)/\sqrt3\), however,
\[
 E^* L E=\frac{3P}{2+s},\qquad
 E^*(M+\beta)^{-1}E=\frac{1}{3K}(D+u)^{-1}.                          \tag{4}
\]
Thus \(\mathrm t\log(E^*(M+\beta)^{-1}E)=-K\log(3K)-\mathrm t\log(D+u)\).
As \(u\downarrow0\) the right side tends to \(-K\log(3K)-2\mathcal P_G(A)\), allowing \(+\infty\), by spectral integration and unitary conjugation.
Even for \(A=1\) the normalized compression \(E^*LE\) tends to zero, so a uniform positive lower bound there would already be too strong.

### Cyclic orbits and conjugates of the original group

Fix one input \(o=(j,e_\Gamma)\).
Consider the right translates \(og\) indexed by the **distinct elements** of a cyclic subgroup or a conjugate of \(H\).
For \(0<s\le1/4\) the compression of \(L\) to any such orbit, with inclusion \(J\), satisfies
\[
   \min(1/3,d_s) I\ \le\ J^*LJ\ \le\ 3I,\qquad
                   d_s=\frac{9s}{(2+s)(1+2s)} .                       \tag{5}
\]
The lower bound \(I/3\) holds outside the case of (5a).
On \(H\) itself the compression is exactly the identity, even allowing all types, since a nonempty reduced path between inputs has free letters.

First consider \(x^{-1}Hx\), taking \(x\) empty or beginning with a free letter by removing an initial \(H\)-syllable.
For \(h\ne1\) in \(H\), the normal form of \(x^{-1}hx\) has the displayed central syllable.
If any such displacement occurs from \(o\) to an input of the same type, it passes through \(Hx\) at that syllable.
Indeed every nonempty reduced path between inputs spells successive pairs \(s_{j'i'}^{-1}h' s_{ji}\) without cancellation of free letters, so the two halves at the central syllable are determined by \(x\).
Changing \(h\) to any other nonidentity member changes only the central passage and translates the returning half.
The receiving coordinates there have the form \((i,x),(i,hx)\) with the same \(i\).
More explicitly, a connected pair \(o,o(x^{-1}hx)\) has a unique path.
The output \(Hx\) on this path is fixed under right translation by \(x^{-1}hx\).
Thus the two pieces ending at that output are translates of each other and use identical edge types there.
By (2) the off-diagonal entries on this orbit are those of the \(i,i\) block of \(P\) multiplied by \(c=|a|^2/(2+s)\), where \(a\) is the product along the outward half before the central output.
Consequently the compression is \((1-cs)I+cP_{ii}\) with \(0\le c\le1/2\), or is the identity if no such path exists.
This proves (5) here and for all subgroups of these conjugates.

For a cyclic group of translates restrict first to its subgroup preserving the tree of \(o\).
The other blocks are right translates of this one with no entries between blocks.
If the stabilizing subgroup is nontrivial let \(w\) generate it.
If \(w\) fixes a vertex, that vertex must be an output since the action on inputs is free.
The stabilizer of an output is a conjugate of \(H\), already covered.
Otherwise take a vertex of least displacement \(2b>0\), even because the action preserves vertex types.
The successive translates of the segment to its image form a line.
Indeed a reversal at the join would reduce the displacement by two at the first interior neighbor of the starting vertex.
Without reversals the concatenation is geodesic in a tree.
If \(o\) has distance \(a\) from this line, the path to \(ow^n\) for \(n>0\) goes to the line, along it and back, with \(a+bn\) output passages.
Hence the Toeplitz coefficients \(c_n=L_{ow^n,o}\) satisfy \(|c_n|\le 2^{-a-bn}\).

The sum \(2\sum_{n\ge1}|c_n|\) is at most \(2/3\) when \(b\ge2\) or \(a\ge2\), proving (5) in those cases by the triangle inequality for the shifts.
When \(b=1,a=0\), the coefficients are \(c_1^n\) by (2), and \(|c_1|\le1/2\).
The entries are real since all initial coefficients are real.
The symbol \((1-c_1^2)/|1-c_1 e^{it}|^2\) lies between \(1/3\) and \(3\).
Bounds on the symbol give the same quadratic form bounds by integrating against the squared modulus of a finite Fourier sum.

It remains to consider \(b=1,a=1\).
If either of the two passages to \(ow\) changes receiving coordinate then \(|c_1|\le (1/2)s/(2+s)\le1/18\).
The remaining absolute row sum is at most \(2\sum_{n\ge2}2^{-1-n}=1/2\), proving (5).
Otherwise both passages preserve their receiving coordinate.
At each successive join the backtrack from the line to the translated input and back is removed.
The two incident passages then merge into one that still preserves the receiving coordinate, since the deleted edge delivered to that same coordinate on both sides.
Thus \(c_n=(-\lambda)^{n+1}\) for \(n\ge1\).
The symbol is
\[
  1+2\lambda^2\operatorname{Re}\frac{e^{it}}{1+\lambda e^{it}}
             =1+2\lambda^2 \frac{\cos t+\lambda}{1+2\lambda\cos t+\lambda^2} .
\]
The right side increases in \(\cos t\), since the numerator in the derivative of the fraction is \(1-\lambda^2>0\).
Its maximum is \(1+2\lambda^2/(1+\lambda)\le4/3\).
Its minimum is
\[
             d_s=1-\frac{2\lambda^2}{1-\lambda}
                 =\frac{9s}{(2+s)(1+2s)} .                           \tag{5a}
\]
This is the exceptional case in (5).

### The exceptional cyclic orbit

The following example was identified in independent review of the earlier version.
Write \(p=s_{j1}, q=s_{j2}, r=s_{j3}\) and take \(w=p^{-1}r q^{-1}p\).
Then \(w^n=p^{-1}(r q^{-1})^n p\) for \(n>0\) is reduced and the powers are distinct.
Reading the successive pairs of free letters from right to left gives \(n+1\) passages with the same receiving coordinate on the two edges of each passage.
There is no immediate reversal, so these are the factors on the unique path.
Hence \(L_{ow^n,o}=(-\lambda)^{n+1}\) for every input matrix under consideration.
The unit vectors \(\xi_N=N^{-1/2}\sum_{a=0}^{N-1}(-1)^a\delta_{ow^a}\) have
\[
      \langle \xi_N,L\xi_N\rangle
         =1-2\lambda^2\sum_{n=1}^{N-1}(1-n/N)\lambda^{n-1}
         \longrightarrow d_s .
\]
In particular at \(A=1,\ K=1,\ u=1/36\) one has \(s=1/37,\ \beta=1/300,\ \lambda=12/25\) and \(d_s=37/325<1/3\).
This disproves the cyclic lower bound in (5) of [v1](Yin_C_A2628_v1.md#cyclic-orbits-and-conjugates-of-the-original-group).
At every fixed input this minimum tends to zero as \(s\downarrow0\).
The upper bound is unaffected.

### Finite integral columns at different scales

For a positive function \(f\) of \(M\), let \(d(f)=\mathrm t(f(M))/K\).
Every input diagonal equals \(d(f)\) for continuous \(f\).
Indeed (2) gives equality of the diagonal resolvents for all \(\beta>0\), hence of the moments by the expansion at infinity and of continuous functions by polynomial approximation.
The same expansion shows that the compression to all types on \(H\) is \(d(f)I\).
For every compression in (3) with \(m\le2\) and every nonexceptional compression in (5), take \(0<\beta\le\beta(1/4)\).
The compression of \(f(M)\) lies between \(d(f)I/3\) and \(3d(f)I\) for both
\[
                    f(x)=(x+\beta)^{-1},\qquad f(x)=x/(x+\beta).
\]
For the second function use \(I-R_\beta\) and \(1-3s\ge(1-s)/3\).
In the exceptional case the upper bound holds for both functions and the lower bound for the second, since only the upper bound in (5) is needed to bound \(I-R_\beta\) below.
For any two parameters \(\beta,\gamma\) in this interval the same bounds hold for \(f(x)=f_\beta(x) f_\gamma(x)\) and \(xf(x)\), where \(f_\beta(x)=(x+\beta)^{-1/2}\).
This follows by integrating the preceding bounds using
\[
       f_\beta(x)f_\gamma(x)=\frac{2}{\pi}\int_0^{\pi/2}
             \frac{dt}{x+\beta\cos^2t+\gamma\sin^2t},
\]
as seen by substituting \(\tan t\).

Choose rational polynomials \(q_\beta\) within relative error \(\epsilon_\beta\le1/20\) of \(f_\beta\) throughout \([0,\|M\|]\), with \(\epsilon_\beta\rightarrow0\) as \(\beta\downarrow0\).
For integers \(d_\beta\) clearing the coefficients, put \(B_\beta=d_\beta q_\beta(M)\).
The columns of each \(B_\beta\) and \(ZB_\beta\) are finite and integral.
On the same index sets the mixed Gram matrices, namely the compressions of
\[
                 B_\beta^*B_\gamma,\qquad B_\beta^* M B_\gamma,
\]
have upper bound four times their constant diagonal times the identity, taking positive \(d_\beta\).
The lower bound with factor \(1/4\) holds as well, except for the first matrix in the exceptional cyclic case.
Indeed the scalar products of approximating functions change by factors between \((19/20)^2\) and \((21/20)^2\), and \(3(21/19)^2<4\).
On \(H\) the matrices are scalar exactly.
These are bounds for each pair of scales, also valid for positive sums of the displayed matrices.
The pairwise comparison by itself does not control signed combinations of scales.
Indeed entrywise comparison of the entries of two positive matrices need not give an order comparison of the forms, as the matrices of ones and of ones plus the identity show.

To check the exception take the explicit cyclic subgroup above and \(\gamma=2\beta\) in the allowed range.
The function \(g=d_\beta d_\gamma q_\beta q_\gamma\) for the first matrix satisfies
\[
    \frac{\langle\xi_N,g(M)\xi_N\rangle}{d(g)}
       \le \sqrt2(21/19)^2\,\langle \xi_N,L\xi_N\rangle ,
\]
using \(1/\sqrt2\le f_\gamma/f_\beta\le1\) and canceling the clearing factors.
Here \(L=(M+\beta)^{-1}/d(f_\beta^2)\).
For the scalar identity at \(u=1/36\), the larger shift is allowed since \(\beta(1/4)=1/3\).
The right side tends to \(\sqrt2(21/19)^2(37/325)<1/4\), disproving also the mixed input lower bound in [v1](Yin_C_A2628_v1.md#finite-integral-columns-at-different-scales).
For each input and sufficiently small shifts the limiting bound can be made arbitrarily small, by (5a).

Choose positive \(d_\beta\to\infty\) clearing the polynomial coefficients when \(\beta\downarrow0\).
For each coordinate inclusion \(\iota_j:\ell^2(\Gamma)\rightarrow\ell^2(\Gamma)^K\) let \(z=B_\beta\iota_j\) be the integral column.
Then
\[
 \liminf_{\beta\downarrow0}
    \big\{\tau\log(1+z^*z)-\log(1+\|Zz\|^2)\big\}
                     \ \ge\ -2\mathcal P_\Gamma(Z)/K .             \tag{6}
\]
Here the norm is the convolution operator norm, so the trace energy gives at least the same score.
Indeed \(\|Zz\|\le d_\beta(1+\epsilon_\beta)\), and after dropping the identity in the first logarithm the first trace is at least
\[
 2\log d_\beta+2\log(1-\epsilon_\beta)
               -K^{-1}\mathrm t\log(M+\beta).
\]
Use \(q_\beta(x)^2\ge(1-\epsilon_\beta)^2/(x+\beta)\), [logarithmic compression in C2558](Yin_C_A2558_v1.md#logarithmic-compression) for \(\iota_j\), and the equal diagonal laws.
Taking the limit proves (6).

### What the real estimates leave open

By [C2601 (1)](../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) the change in logarithm is bounded in terms of \(k\) and the new coefficient sum is bounded in terms of \(k,\|A\|_{\ell^1}\).
Start with the injective scalar of [C1114](Yin_C_A1114_v1.md#statement).
This gives one integral scalar with torsion for which (1) diverges negatively and (6) diverges positively while all the indicated Gram bounds with the cyclic exception hold simultaneously, since the tail in C1114 (1) is not integrable on the logarithmic axis.
In the torsion-free class any failure of either original bound would still yield that failure with these translate estimates, by the [injective reduction in C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions).
This is conditional in that class.
In particular the estimates alone cannot distinguish the two outcomes.

In comparison with the test by nearly parallel translates in [C2548](Yin_C_A2548_v1.md#statement), this calculation controls whole infinite families and cross terms at different scales.
The bounds for two families give no direct control of cancellation on summing all three.
Equation (4) recovers the entire initial resolvent there.
The trace norm bound in [C2549](Yin_C_A2549_v1.md#statement) applies to the integral columns on torsion-free groups.
Here \(\tau|z|\ge d_\beta(1-\epsilon_\beta)/\sqrt{\|M\|+\beta}\) by the same polynomial comparison, so the argument has no bounded trace norm to which to apply that result.
An argument using the three families would have to control the logarithmic loss in (4) uniformly as \(u\downarrow0\) from their actual integral equations, or realize its divergence on torsion-free labels.
The calculations give neither conclusion.

### Complex shifts and arbitrary spectral weights

For \(z\) in the upper half-plane or on the positive real axis use
\[
 m=\mathrm t((M+z)^{-1})/K,\qquad s=zm,\qquad
                      u=(z+2/m)/(9K).
\]
On the positive real axis these are the parameters above with \(\beta=z\) since the diagonal of \(R_\beta\) is \(s\).
Write \(\tau_D\) for the normalized trace \(\mathrm t/K\) on the coefficient algebra over \(H\).
For \(l=1,2,3\) and \(l\) distinct incoming families,
\[
 \begin{split}
       s&=\tau_D(u(D+u)^{-1}),\\
       E_{[l]}^*(M+z)^{-1}E_{[l]}
        &=\frac{(3I_l-J_l)\otimes (I/u)+J_l\otimes (D+u)^{-1}}{9K}.
 \end{split}                                                          \tag{7}
\]
Indeed these equalities hold at positive arguments by (3), using \(s/((2+s)z)=1/(9Ku)\).
For \(\Im z>0\), \(m\) has strictly negative imaginary part, so \(u\) is in the upper half-plane.
Thus the identities extend by analyticity, using scalar matrix elements and neighborhoods of the positive axis.

Write \(b=-\Im m,\ y=\Im z,\ h=-\Im(1/u)\) for positive \(y\).
Then
\[
       h=\frac{9K(2b+y|m|^2)}{|2+s|^2},\qquad
       |s|^2\le\tau_D|u(D+u)^{-1}|^2=\frac{9Kb}{h}-2
                                       \le\frac{|2+s|^2}{2}-2 .
\]
For the middle equality use \(9Km=2/u+\tau_D((D+u)^{-1})\), from the first line of (7), and take negative imaginary parts.
Consequently
\[
                       |s-2|\le2,\qquad h\ge Kb/2.                    \tag{8}
\]
On the negative imaginary part of the second line of (7) the last term is positive.
For \(l\le2\) the first term alone is at least \(hI/(9K)\ge bI/18\).

Take \(z=-x+iy\) with \(x\) real.
Multiply this operator comparison by a nonnegative continuous compactly supported function of \(x\), integrate in \(dx/\pi\) and let \(y\downarrow0\).
Indeed the scalar kernels \(y/(\pi((\lambda-x)^2+y^2))\) integrate to one and their mass outside every fixed neighborhood of \(\lambda\) tends to zero uniformly in \(\lambda\).
Uniform continuity gives convergence to the function of \(M\) in norm.
The resulting comparison of finite measures on the spectrum, tested on each vector, extends by regularity to all bounded nonnegative Borel functions.
This proves the last assertion on lower bounds.

## Current assessment

[Selected decision](#decision-reviewed-exceptional-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:23 |
| status | open |
| reason | The lower endpoint on the exceptional orbit invalidated (5) in v1. This version computes the endpoint and separates the scope of the surviving estimates for a new independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Real and complex resolvents on the tree, two families, cyclic and conjugate orbits with the exceptional symbol, finite integral tests at two scales and a lower bound for arbitrary spectral weights. |
| argument | [Argument](#argument) | The rooted column, normal forms, the exact exceptional cyclic orbit refuting the corresponding v1 assertions, mixed input and output comparisons, polynomial approximation and the complex transform bound. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | The construction, injectivity, determinant relation (1), equal diagonal law, forest, root cost and (12), (15). |
| dependency | [C2558](Yin_C_A2558_v1.md#logarithmic-compression) | Resolvent proof of logarithmic compression. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A single injective integral example with divergent logarithm in the class allowing torsion. |
| dependency | [C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Injective reduction of both torsion-free questions. |
| support | [C2548](Yin_C_A2548_v1.md#decision-reviewed-wreath-separation) | Comparison with the question about nearly parallel translates. |
| support | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The coefficient bound at bounded trace norm. |
| support | [R2609](../audits/reviews/Yin_R_A2609_v1.md#a-finite-test-on-the-cyclic-orbit) | Source of the exceptional cyclic example and the correction of the mixed input bound. The calculation is included in this argument. |

### Decision reviewed-exceptional-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:28 |
| status | proved |
| reason | The exceptional symbol has the smaller endpoint (5a). The full new review verifies the corrected real estimates, both counterexamples to v1 and the unchanged complex compression including the general lower bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Real and complex resolvents on the tree, two families, cyclic and conjugate orbits with the exceptional symbol, finite integral tests at two scales and a lower bound for arbitrary spectral weights. |
| argument | [Argument](#argument) | The rooted column, normal forms, the exact exceptional cyclic orbit refuting the corresponding v1 assertions, mixed input and output comparisons, polynomial approximation and the complex transform bound. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | The construction, injectivity, determinant relation (1), equal diagonal law, forest, root cost and (12), (15). |
| dependency | [C2558](Yin_C_A2558_v1.md#logarithmic-compression) | Resolvent proof of logarithmic compression. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A single injective integral example with divergent logarithm in the class allowing torsion. |
| dependency | [C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Injective reduction of both torsion-free questions. |
| support | [C2548](Yin_C_A2548_v1.md#decision-reviewed-wreath-separation) | Comparison with the question about nearly parallel translates. |
| support | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The coefficient bound at bounded trace norm. |
| support | [R2609](../audits/reviews/Yin_R_A2609_v1.md#a-finite-test-on-the-cyclic-orbit) | Source of the exceptional cyclic example and the correction of the mixed input bound. The calculation is included in this argument. |
| review | [R2610](../audits/reviews/Yin_R_A2610_v1.md#finding) | Fresh isolated independent review of all v2 mathematics, direct dependencies and the cyclic counterexample against v1. |
