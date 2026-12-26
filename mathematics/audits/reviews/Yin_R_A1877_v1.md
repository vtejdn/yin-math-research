---
author: Yin
---

# Independent review of the three projected coordinates in C1912

## Finding

At 2026-12-26T05:43 UTC I found the full [statement](../../claims/Yin_C_A1912_v1.md#statement) and [argument](../../claims/Yin_C_A1912_v1.md#argument) of [C1912 v1](../../claims/Yin_C_A1912_v1.md#decision-initial), dated 2026-12-26T05:41 UTC, mathematically sound.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the five mathematical inputs before checking their selected decisions and review coverage.
I received no development discussion, author defense or prior verdict on C1912.
This review covers (1)–(11), sharpness and the stated applications, without a completion assessment for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Translations and the area bound

Left convolution sends the input site \(g^{-1}\) to the identity under \(g\).
Since \(P\) commutes with simultaneous right translation, the signed sum in row \(b\) is \(PX^*\delta_{(b,1)}\).
The sum of its squared norms over all rows is \(\|XP\|_{2,\mathrm t}^2\) by traciality.
For \(s=k_b^{-1}g h_i\), the identity \(x_i h_i s^{-1}=x_i g^{-1} k_b\) gives the common right translation in that row.
Each tree edge sets one new representative by \(k_b=g h_i\).
A simple tree path between columns has at most \(n-1\) row crossings.
The rank-one projection metric thus bounds both column distances to the root by \(n\theta\).
Comparing a further occurrence with a tree edge of its row and translating one of the two paths by \(s^{-1}\) gives (6), also for parallel edges.
Isolated columns impose no condition.

For \(z=x_i h_i/\sqrt{a_i}\), one has \(\sqrt{a_i}\langle z,zs^j\rangle=\langle z,\delta_{(i,h_i s^j)}\rangle\) since \(Pz=z\).
For \(s\ne1\) in the torsion-free case Bessel's inequality bounds the sum of squared correlations by \(1/a_i\).
With \(N=\lceil2/a_i\rceil\), a one-step distance at most \(1/(\sqrt2 N)\) would give at least \(1/2\) per squared correlation for \(0\le j\le N\), exceeding this bound.
Since \(a_i\le1\), this proves (7) with \(1/(3\sqrt2)\) and verifies the use of the powers argument of C1661 for a matrix projection.

Write \(L=\beta^{n-1}/\sqrt n\).
The length selection starts with a length at least \(\sqrt{a/n}\) and stops before any zero, giving \(l\ge L\sqrt a\).
Taking \((2n+1)c_2<L^2/(3\sqrt2)\) therefore forces every changed label to be trivial if all tested distances are at most \(c_2 a\).
For the resulting integral matrix at each site, the product of the positive squared singular values is the absolute value of the lowest nonzero coefficient of its Gram characteristic polynomial.
This gives the lower bound \(R^{1-n}=\kappa\) on the positive singular values.
The kernel is spanned densely by single-site solutions before undoing the changes.
Extension by zero and the inverse changes preserve finite support, so \(E_JP\) has range orthogonal to the restricted kernel, even if the restricted matrix vanishes.
Now \(\|E_JP\|_{2,\mathrm t}^2=\sum_{i\in J}a_i\ge l^2\), while the omitted columns cost at most \(R\sqrt n\,\beta l\le\kappa l/4\).
The bound \(c_0a^{3/2}\le c_0 n l/L\) gives a contradiction for \(c_0<\kappa L/(4n)\).

The resulting pair has area at least \(c_2 L^2 a^2\).
Wedging either member with the signed row sum costs at most \(c_0a^2\), excluding a two-term row and retaining half the lower bound for both other pairs if \(c_0<c_2 L^2/2\).
Dividing the Gram determinant by the larger eigenvalue, at most \(2a\), gives the cubic bound.
For the cyclic example the larger singular value is between \(1\) and \(1+|1-u|\), and the smaller lies between \(|1-u|^2/3\) and \(|1-u|^2\).
Thus the kernel vanishes in circle measure and the cutoff has rank one on a set of normalized measure \(a\asymp\sqrt h\), giving \(h\sqrt a=o(a^{3/2})\).
The first pair sums to \((1-u^{-1})x_1\) in circle coordinates, of norm \(O(\sqrt h\sqrt a)\).
Wedging with one member and testing the Gram form on \((1,1)/\sqrt2\) give the matching upper bounds for the only eligible row.

### Expansion and the truncated logarithm

For unit vectors with absolute inner product \(t\), the squared distance after optimal phase adjustment is \(2(1-t)\le2(1-t^2)\).
Taking squared moduli and summing over types costs a factor at most two in passing from the vector distance to the probability distance in \(\ell^1\).
This bound is unchanged on inverting the translation.
For the positive superlevel sets \(F_u\) of the probability, \(\int |F_u|\,du=1\) and
\[
 \alpha_S\le\int |F_u S\setminus F_u|\,du
       \le\sum_{s\in S}\int |F_u s\mathbin{\triangle} F_u|\,du .
\]
Each integral in the sum equals the corresponding translation error, so the bound on the number of labels gives (8).

In C1474 the physical sites for rows \(f\in F\) are \(f^{-1}\), hence the incident columns have sites \((fs)^{-1}\) for \(s\in S\).
Writing \(E,H\) for the corresponding row and column projections gives \(EY=EYH\), even after cancellations.
The section rank is at least \(l r\) because the compression of the range projection of \(Y\) to \(E\) has trace \(l r\) and maps into the finite-dimensional range of \(EY\).
The range of \(Y^*E\) lies in both \(\operatorname{ran} H\) and \((\ker Y)^\perp\), giving the upper bound \(k r\) by the same diagonal trace count.
The section has integral entries, so its full positive log sum is nonnegative by the Gram product argument.
The decreasing rearrangement has at least this average on the top mass \(l r>0\), splitting an atom when necessary.
In C1477 (1) the upper comparison at that mass gives
\[
          0\le P_{lr}(EY|_H)\le k P_{lr/k}(Y).
\]
Indeed \(Y^*EY\le Y^*Y\), and the section weight of mass \(lr\) in \(H\) gives a measure bounded by \(k\) times the global law in the shifted log comparison.
Decreasing the shift to zero is valid even at full mass by monotone convergence after subtracting from a finite upper bound.
On the top mass the negative part therefore costs at most \(r\log R\).
The omitted positive mass costs at most \(V r(1-l/k)\le V r(k-l)/l\) after truncation.
Integration in depth gives exactly this truncated negative part by Tonelli, so the infimum proves (9), trivially also at \(r=0\).

### Integrating over the selected depths

For a selected pair with a missing or too short third term, projecting its sum perpendicular to one member gives distance at most \((e^{-v}+e^{-\eta v/2})e^{\eta v/4}\le2e^{-\eta v/4}\).
The remaining pairs satisfy (2), proving (10).
Write \(B=U E_I P_v\), where \(E_I\) restricts to the input columns of one component and \(U\) changes their representatives to the coordinates of \(Y\).
Then \(BB^*\le I\) and its range is orthogonal to \(\ker Y\), since a restricted solution extends by zero to a full solution before the changes.
Splitting the trace at \(t=e^{-\eta v/8}\) gives
\[
       \mathrm t(BB^*)\le b_Y(t)+t^{-2}\|YB\|_{2,\mathrm t}^2 .
\]
This needs no commutation of \(BB^*\) with the spectral projections.
The squared output norms add over disjoint rows and sum to at most \(2n e^{-2v}+2R^2 n e^{-\eta v/2}\).
Multiplication by \(t^{-2}\) and inclusion of the omitted input mass \(n e^{-\eta v/2}\) give (11), including the empty selection.

All tests are measurable by spectral calculus and the finite list of occurrences.
Fixing a tree per component for each column subset gives at most \(n2^n\) matrices.
On the set in (3), (10) gives \((1+v)\alpha_S\le K(n,R,\eta,A)\).
For a component with \(\alpha_S>0\), integrating up to \(K/\alpha_S\) and using (9) with \(w=\eta v/8\) costs at most \(8r\log R/\eta+rK\).
For \(\alpha_S=0\), monotone convergence in (9) gives the first term alone on all depths.
This proves (3) uniformly.
For a fixed matrix, taking the right side of (10) below the least positive expansion on the finite list excludes every such component at large depths on \(D(v)\le\delta\) for sufficiently small \(\delta>0\).
If the list has no positive expansion the full-depth bound applies throughout, proving (4) in both cases.

### Three lengths and scope of the inputs

For a row in (2), put \(q=\max(0,\sigma)+e^{-v/2}\).
The row error divided by \(l_1\) is at most \(e^{-v/2}\), hence \(-e^{-v/2}\le\sigma\le1\).
The difference of squares in the triangle defect gives \(\|\widehat x-\widehat y\|\le2\sqrt q\), since the denominator is at most \(4l_2\).
Dividing the estimate for \(z+l_3\widehat y\) by \(l_3\) gives \(\|\widehat z+\widehat y\|\le 2q+2\sqrt q\).
As \(q\le2\), all three projective distances are at most \(7\sqrt q\), regardless of which pair attained the maximum.
Thus \(D(v)>1/(1+v)\) implies (5) with \(c=1/98\) once \(e^{-v/2}\le1/(98(1+v)^2)\).
The analogous threshold for \(D(v)>\delta\) gives slack at least \(\delta^2/98\) at sufficiently large depth.
Bounded initial intervals cost at most \(n\) times their length.
Tonelli identifies the depth integral with the negative log integral off zero, and a finite union of passing row sets forces one to carry divergent total mass in the divergent case.
This yields no such conclusion for each individual diagonal.

I checked the selected decisions and the corresponding finding scopes in [R1621](Yin_R_A1621_v1.md#finding), [R1431](Yin_R_A1431_v1.md#finding), [R1434](Yin_R_A1434_v1.md#finding), [R1862](Yin_R_A1862_v1.md#finding) and [R1875](Yin_R_A1875_v1.md#finding).
C1898 (7) has discarded squared masses on both sides of its final nonempty quotient for injective evaluations and serves only as a comparison.
In C1910 each ordinary edge row has one signed occurrence per incident triangle, allowing repeated orbit types and choosing the ordinary column phases.
With no triangles the positive spectral mass is zero.
The boundary \(B\) in the example with torsion in C1910 satisfies \(b_B(e^{-v})\ge c v^{-1+10^{-10}}\) for large \(v\), whose integral diverges, so the tests (3)–(5) apply without using (1).
I used the reviewed example at that scope without repeating the underlying group construction.
I found no missing substantive source for the argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1912_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T05:41 UTC and the five selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1912_v1.md#statement) | All assumptions, (1)–(5), Gram bound, sharpness, uniform and fixed-matrix quantifiers and divergent total mass. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1912_v1.md#argument) | Whole argument including (6)–(11), the cyclic example, finite sections, variable column selections, both integrations and all three distances. |
| [Finding](#finding) | [C1661](../../claims/Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Powers of a nonidentity element and the Bessel estimate for one column type of a matrix projection. |
| [Finding](#finding) | [C1474](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Trivial subgroup, inverted physical sites, whole row section and summed trace. |
| [Finding](#finding) | [C1477](../../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Rank sandwich and upper estimate in (1) at the predicted mass including fractional and full mass. |
| [Finding](#finding) | [C1898](../../claims/Yin_C_A1898_v1.md#decision-reviewed-two-term-paths) | Comparison with the input and output sums in (7) on the final quotient. |
| [Finding](#finding) | [C1910](../../claims/Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | Ordinary boundary incidence, signed row presentation and application to the divergent example with torsion. |
