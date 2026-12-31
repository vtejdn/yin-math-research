---
author: Yin
---
# DoS — How many families of right translates detect the scalar root cost?

On 30 December 2026 UTC a strategy delegate for Yin tested the translation question in [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
This is an exploratory obstruction with no independent review.
In the forest of [C2601](../claims/Yin_C_A2601_v1.md#statement), even the mixed Gram matrices at two different scales admit absolute bounds on every cyclic orbit and on any two of the three incoming families at an output.
The same bounds up to constants hold for finite integral columns detecting the full mean logarithmic loss in [C2559](../claims/Yin_C_A2559_v1.md#statement).
Taking all three families together recovers the original inverse on the group before the extension.
This identifies the missing interaction.

## The regular resolvent at the scale of the root

Take an injective \(A\in M_k(\mathbb ZG)\) over any discrete group.
Use \(X,K,H,\Gamma,U,V,Y=XUV,Z=\sqrt K\,Y\) and the letters \(s_{ji}\) of [C2601](../claims/Yin_C_A2601_v1.md#statement), with minimal padding.
Write \(D=|XU|^2\) on \(\ell^2(H)^K\), \(M=Z^*Z\) on \(\ell^2(\Gamma)^K\), and \(\mathrm t\) for the regular trace \(\tau\) summed on the diagonal.
Use left convolution throughout and let \(\mathcal P\) denote the summed logarithmic integral over positive singular values.
For \(u>0\) put
\[
 P=u(D+u)^{-1},\qquad Q=I-P,\qquad s=\mathrm t(P)/K,\qquad
 \lambda=\frac{1-s}{2+s},\qquad
 \beta=\frac{9Kus}{2+s},\qquad R_\beta=\beta(M+\beta)^{-1}.
\]
Each diagonal entry of \(P\) is \(s\) by [C2601 (2)](../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) and spectral integration.
Both \(s\) and \(\beta\) increase continuously and strictly with \(u\), from zero to one and from zero to infinity respectively.
For \(r(s)^2=2(1-s)/(2+s)\), [C2601 (15)](../claims/Yin_C_A2601_v1.md#fixing-one-scalar-input) gives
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

On the forest of [C2601 (3)](../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) the kernel \(L=R_\beta/s\) has unit diagonal.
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
The resulting column \(\xi\) is square summable since the root has three outputs and later inputs have two, with \(2\lambda<1\).
In \(V^*DV\xi\) each child output contributes \(3u\lambda\) times the input value.
The parent output at any nonroot input contributes \(-3u\) times that value by the formula for \(z\).
Since \(M=K V^*DV\) with \(D\) acting separately on the cosets and \(3Ku(1-2\lambda)=\beta\), we have
\((M+\beta)\xi=(\beta/s)\delta_o\).
This proves (2) for the regular operator without choosing a common orientation for translated roots.

## Two incoming families and the sum of three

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

## Cyclic orbits and conjugates of the original group

Fix one input \(o=(j,e_\Gamma)\).
Consider the right translates \(og\) indexed by the **distinct elements** of a cyclic subgroup or a conjugate of \(H\).
For \(0<s\le1/4\) the compression of \(L\) to any such orbit, with inclusion \(J\), satisfies
\[
                           I/3\ \le\ J^*LJ\ \le\ 3I .                 \tag{5}
\]
On \(H\) itself the compression is exactly the identity, even allowing all types, since a nonempty reduced path between inputs has free letters.

First consider \(x^{-1}Hx\), taking \(x\) empty or beginning with a free letter by removing an initial \(H\)-syllable.
For \(h\ne1\) in \(H\), the normal form of \(x^{-1}hx\) has the displayed central syllable.
If any such displacement occurs from \(o\) to an input of the same type, it passes through \(Hx\) at that syllable.
Indeed every nonempty reduced path between inputs spells successive pairs \(s_{j'i'}^{-1}h' s_{ji}\) without cancellation of free letters, so the two halves at the central syllable are determined by \(x\).
Changing \(h\) to any other nonidentity member changes only the central passage and translates the returning half.
The receiving coordinates there have the form \((i,x),(i,hx)\) with the same \(i\).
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
The symbol is \(1+2\lambda^2\operatorname{Re}(e^{it}/(1+\lambda e^{it}))\), between \(1-2\lambda^2/(1+\lambda)\) and \(1+2\lambda^2/(1-\lambda)\).
This finishes (5).

## Finite integral columns at different scales

For a positive function \(f\) of \(M\), let \(d(f)=\mathrm t(f(M))/K\).
Every input diagonal equals \(d(f)\) for continuous \(f\).
Indeed (2) gives equality of the diagonal resolvents for all \(\beta>0\), hence of the moments by the expansion at infinity and of continuous functions by polynomial approximation.
The same expansion shows that the compression to all types on \(H\) is \(d(f)I\).
For every compression in (3) with \(m\le2\) or (5), and \(0<\beta\le\beta(1/4)\), the compression of \(f(M)\) lies between \(d(f)I/3\) and \(3d(f)I\) for both
\[
                    f(x)=(x+\beta)^{-1},\qquad f(x)=x/(x+\beta).
\]
For the second function use \(I-R_\beta\) and \(1-3s\ge(1-s)/3\).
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
lie between \(1/4\) and \(4\) times their own constant diagonal times the identity, taking positive \(d_\beta\).
Indeed the scalar products of approximating functions change by factors between \((19/20)^2\) and \((21/20)^2\), and \(3(21/19)^2<4\).
On \(H\) the matrices are scalar exactly.
These are bounds for each pair of scales, also valid for positive sums of the displayed matrices.
They do not give a lower bound for an array indexed simultaneously by signed combinations of scales.

For each coordinate inclusion \(\iota_j:\ell^2(\Gamma)\rightarrow\ell^2(\Gamma)^K\) let \(z=B_\beta\iota_j\) be the integral column.
Taking \(d_\beta\rightarrow\infty\) through multiples of the denominators as \(\beta\downarrow0\) gives
\[
 \liminf_{\beta\downarrow0}
    \big\{\tau\log(1+z^*z)-\log(1+\|Zz\|^2)\big\}
                     \ \ge\ -2\mathcal P_\Gamma(Z)/K .             \tag{6}
\]
Here the norm is the convolution operator norm, so the trace energy gives at least the same score.
Indeed \(\|Zz\|\le d_\beta(1+\epsilon_\beta)\), and after dropping the identity in the first logarithm its trace is at least
\[
 2\log d_\beta+2\log(1-\epsilon_\beta)
               -K^{-1}\mathrm t\log(M+\beta).
\]
Use \(q_\beta(x)^2\ge(1-\epsilon_\beta)^2/(x+\beta)\), [logarithmic compression in C2558](../claims/Yin_C_A2558_v1.md#logarithmic-compression) for \(\iota_j\), and the equal diagonal laws.
Taking the limit proves (6).

## The obstruction

By [C2601 (1)](../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) the change in logarithm is bounded in terms of \(k\) and the new coefficient sum is bounded in terms of \(k,\|A\|_{\ell^1}\).
Starting with [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) gives one integral scalar with torsion for which (1) diverges negatively and (6) diverges positively while all the indicated Gram bounds hold simultaneously.
In the torsion-free class any failure of either original bound would still yield that failure with these translate estimates, by the [injective reduction](../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions).
This is conditional in that class.
In particular the estimates alone cannot distinguish the two outcomes.

Unlike the test by [nearly parallel translates in C2548](../claims/Yin_C_A2548_v1.md#statement), this test controls whole infinite families and cross terms at different scales.
The first missing estimate is on the sum of all three incoming families.
The individual bounds cannot be added to control its near cancellations, and (4) shows that the entire initial resolvent occurs there.
The [trace norm bound in C2549](../claims/Yin_C_A2549_v1.md#statement) applies to the integral columns on torsion-free groups.
Here \(\tau|z|\ge d_\beta(1-\epsilon_\beta)/\sqrt{\|M\|+\beta}\) by the same polynomial comparison, so the argument has no bounded trace norm to which to apply that result.
An argument using the three families would have to control the logarithmic loss in (4) uniformly as \(u\downarrow0\) from their actual integral equations, or realize its divergence on torsion-free labels.
The calculations give neither conclusion.
