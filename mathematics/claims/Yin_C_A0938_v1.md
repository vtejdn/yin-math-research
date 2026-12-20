---
author: Yin
---

# A planar resolvent criterion for similarity to a normal affiliated operator

The spectral theorem gives a planar bound of order \(t^{-2}\) for the trace of the part of a resolvent above height \(t\), integrated over its parameter.
The converse below allows two fixed weights, including weights with unbounded inverses.
A test along a sequence of heights suffices.
We obtain the spectral resolution directly from the inverse on the plane, using a second chart for an unbounded operator.

## Statement

### Two charts

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\), and let \(T\in U\).
Choose \(\lambda\in\mathbb C\) such that \(A=T-\lambda I\) is a unit of \(U\).
Only countably many scalars are excluded.
Use the two affiliated resolvents
\[
        R_0(z)=(zI-A)^{-1},\qquad R_1(w)=(wI-A^{-1})^{-1}.
\]
Ignore the countable exceptional sets where the indicated inverses fail.
Write \(dA_{\rm pl}\) for unnormalized area and
\[
       B_j(V,t)=\int_V\tau\big((|d R_j(z)e|-tI)_+\big)\,dA_{\rm pl}(z).
\]
Here \(d,e\) are bounded injective operators in \(M\), the same at every parameter.

The following conditions are equivalent.

1. For some \(S\in U^\times\), the operator \(S T S^{-1}\) is normal as an affiliated operator.
2. There are bounded injective \(d,e\) for which in both charts and every bounded open disk \(V\)
   \[
                  \liminf_{t\to\infty} t B_j(V,t)<\infty.           \tag{1}
   \]
3. There are bounded injective contractions \(d,e\) for which in each chart
   \[
       \int_{\mathbb C}
          \tau(1_{(t,\infty)}(|d R_j(z)e|))\,dA_{\rm pl}(z)
                         \le\frac{\pi}{t^2}\qquad(t>0).             \tag{2}
   \]
One choice of \(\lambda\) in condition 2 suffices.
Condition 1 gives weights in condition 3 working for **every** permitted \(\lambda\).

For **bounded** \(T\), condition 2 can be replaced by the single test
\[
        \liminf_{t\to\infty}
          t\int_{|z|<r}
                \tau\big((|d(zI-T)^{-1}e|-tI)_+\big)\,dA_{\rm pl}(z)
                      <\infty\qquad\text{for some }r>\|T\|.         \tag{3}
\]
Again one pair of bounded injective weights is allowed.
The normal representative is then bounded.

### Recovering the resolution

Under (1), the following formula for smooth compactly supported functions extends to a unital algebra map from bounded Borel functions on \(\mathbb C\) into \(U\), continuous into measure on bounded pointwise convergent sequences:
\[
         \Phi(\phi)=d^{-1}
           \left(-\frac1\pi\int_{\mathbb C}
                    \bar\partial\phi(z)\, d R_0(z)e\ dA_{\rm pl}(z)
           \right)e^{-1}.                                         \tag{4}
\]
The inner integral converges in trace norm.
With any choice in condition 1 this extension is
\[
                          \Phi(h)=S^{-1}h(S A S^{-1})S .            \tag{5}
\]
In particular it is independent of the weights giving (1).
Indicators give the spectral idempotents of \(A\).
For a bounded \(T\), translated back by \(\lambda\), these are the idempotents in [C869](Yin_C_A0869_v1.md#a-measure-with-values-in-the-affiliated-algebra) and their ranks give its Brown probability.
We do not require a logarithmic moment of a general unbounded \(T\).

## Argument

### Exceptional points, continuity and necessity

An affiliated element in finite trace is a unit exactly when its kernel vanishes, by polar decomposition and the [support inverse](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Any finite set of distinct scalar eigenvalues of \(T\) gives independent kernel summands on affiliated columns, by applying the scalar interpolation polynomials of \(T\) to a relation among them.
Thus the sum of their traces is at most one.
This proves the countability assertions.
On the set of units inversion is continuous in measure.
For instance if \(X_n\to I\) in measure and all are units, then the inverses are bounded in measure by the [small-norm and small-rank decomposition](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
Indeed on a large initial subspace \(X_n\) differs from the identity by norm at most \(1/2\), so the inverse is bounded by two on its image of the same dimension.
Use \(X_n^{-1}-I=X_n^{-1}(I-X_n)\) and reduce the general case by multiplying by the fixed inverse.

All the functions in (1)–(4) are measurable in their indicated senses.
For detail, the resolvents, away from the exceptional sets, have separable image and are continuous in the measure topology by the preceding argument.
Tracial norms and singular tails are measurable by truncation.
For a direct verification of strong measurability in trace norm where that norm is finite, use the bounded approximants \(Y(I+Y^*Y/k)^{-1}\) for each weighted resolvent \(Y\).
They are continuous in measure there, have a uniform operator bound for fixed \(k\), and hence are continuous in trace norm by splitting at a small singular threshold.
They converge in trace norm at each trace-integrable value by spectral integration.
The trace norm itself is the increasing limit of the norms of these approximants.
The same reasoning with the positive-part function gives the integrands in (1), and the tails are increasing limits of those of the approximants by spectral calculus.
For each bounded approximant the tail is obtained by right differentiation of its finite positive-part trace, whose continuity in trace norm follows from [C937 (6)](Yin_C_A0937_v1.md#the-two-scales) and the variational formula there.
In particular (1) implies local Bochner integrability, since \(s\le t+(s-t)_+\).

If \(N=S A S^{-1}\) is normal, choose \(d,e\) so that \(d S^{-1}\) and \(S e\) are contractions, for instance
\[
         d=(I+S^{-1}(S^{-1})^*)^{-1/2},\qquad
         e=(I+S^*S)^{-1/2}.
\]
Each weighted resolvent is the corresponding normal resolvent between those contractions.
Such multiplication cannot increase any singular tail, by splitting at the stated threshold into a bounded part and an error of the given rank.
For a normal operator the area integral in (2) before the contractions equals \(\pi/t^2\), by spectral calculus and integration of the disks of radius \(1/t\) around each spectral value.
This applies also to the normal inverse in the other chart.
The choices of \(d,e\) use \(S\) alone.
Integrating the tail over thresholds from \(t\) to infinity gives \(B_j(V,t)\le\pi/t\).

### The distribution on the sphere

Assume (1) and write \(Y_j=d R_j e\).
On the first chart one has
\[
              Y_0(z)(zI-e^{-1}A e)=de,\qquad
              (zI-d A d^{-1})Y_0(z)=de .
\]
On the other chart use \(A^{-1}\) in place of \(A\).
Thus the two moment identities and the measure bound of [C937](Yin_C_A0937_v1.md#statement) apply in both charts.
Use the distributions \(\Lambda_j=\bar\partial Y_j/\pi\) there.
For \(\phi\) in the first chart, \(\Phi(\phi)=d^{-1}\Lambda_0(\phi)e^{-1}\) satisfies
\[
                \Phi(z^k\phi)=\Phi(\phi)A^k=A^k\Phi(\phi).           \tag{6}
\]
Similarly use the powers of \(A^{-1}\) in the second chart.

On the overlap \(w=1/z\) we have
\[
                Y_1(w)=w^{-1}de-w^{-2} Y_0(1/w).
\]
Consequently the two distributions agree under the change of coordinates, acting on test **functions**.
Indeed the first term is holomorphic away from zero.
For the other term the Jacobian of inversion and the antiholomorphic derivative of the transformed test function give exactly the coefficient \(-w^{-2}\) in the changed integral.
This can be checked by the substitution \(z=1/w\), whose area factor is \(|w|^{-4}\), using
\(\bar\partial_w\phi(1/w)=-\bar w^{-2}(\bar\partial_z\phi)(1/w)\).

Take a smooth real cutoff \(\chi(z)\) equal to one for \(|z|\le1\) and zero for \(|z|\ge2\), with values in \([0,1]\).
Set \(\psi(w)=1-\chi(1/w)\), extended by one near zero.
For a smooth function on the sphere take the sum of the two distribution values with the corresponding cutoffs \(\chi,\psi\).
The overlap identity gives independence of the partition and recovers each local distribution for tests inside its chart.
Denote the combined map by \(\Lambda\) and set \(\Phi=d^{-1}\Lambda e^{-1}\).
We have
\[
                           \Lambda(I)=de .                          \tag{7}
\]
Here \(I\) denotes the constant function of value one.
In fact the derivative-of-cutoff terms involving \(Y_0\) cancel on the overlap, leaving
\(-\pi^{-1}\int \bar\partial\psi(w)\,de/w\,dA_{\rm pl}(w)=de\)
by the scalar Cauchy formula, or by integrating outside a disk shrinking to zero.

Apply [C937 (5)](Yin_C_A0937_v1.md#a-bound-in-trace-norm) on compact disks containing the respective cutoff supports in their interiors.
Their controlling measures, multiplied by the cutoffs and transported to the sphere, sum to a finite positive Borel measure \(\sigma\).
Thus
\[
                  \|\Lambda(h)\|_1\le\int |h|\,d\sigma.
\]
By density this defines a bounded linear extension on \(L^1(\sigma)\).
For the density, approximate Borel indicators by continuous cutoffs between compact and open sets using regularity, and then use smooth approximation in the two charts.
For a compact subset of a chart the approximants can be chosen supported inside any given surrounding open set in that chart.
The map \(\Phi\) is continuous from this space into measure by [continuity of affiliated multiplication](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
Consequently (6) and its second-chart counterpart hold on bounded Borel functions supported in compact subsets of their respective charts by using approximations with a common compact support there.
In particular \(\Phi(1_{\{\infty\}})A^{-1}=0\) by the second chart, so \(\Phi(1_{\{\infty\}})=0\).
The same holds for the first-chart origin since \(A\) is a unit.

### Multiplication of the recovered operators

Let \(f,g\) be bounded Borel functions supported in disjoint closed disks of the finite chart.
Write \(X=\Phi(f),Y=\Phi(g)\).
For every polynomial \(p\) in the coordinate, (6) gives
\[
                        \Phi(p f)Y=X\Phi(p g).
\]
Choose bounded affiliated units \(a,b\) so that
\[
                 a d^{-1},\quad a X d^{-1},\quad
                     e^{-1}Y b,\quad e^{-1} b
\]
are bounded.
For the first two use the inverse square root of the identity plus the row times its adjoint on the left, and for the last two use a column on the right.
Thus both sides after multiplication by \(a,b\) are continuous in trace norm as functions of \(p\) for the uniform norm on the two disks.
For \(\zeta\) outside these disks substitute the scalar function \(p(z)=1/(\zeta-z)\) on the disks.
The two expressions are holomorphic there as \(L^1(M)\)-valued functions.
They agree near infinity by the convergent expansion and therefore everywhere outside the disks by connectedness.
Integrating on a slightly larger circle containing only the first disk gives \(aXYb=0\) by the scalar Cauchy formula and continuity.
It follows that \(XY=0\).

The same holds for functions supported on any two disjoint compact sets in the finite chart.
Partition each into finitely many Borel pieces contained in disks small enough that every disk from the first family is disjoint from every disk from the second.
For disjoint Borel sets approximate their indicators in \(L^1(\sigma)\) from inside by compact sets, first discarding the point at infinity since its image is zero.
By continuity of multiplication in measure, products of their images vanish in either order.
Now (7) makes each indicator image an idempotent.
A common disjoint refinement proves multiplicativity on simple functions, and uniform approximation gives it on all bounded Borel functions.
This construction avoids interchanging a product of two \(L^1(M)\)-valued integrals with a double integral.

### The spectral integral

On the continuous functions of the sphere the unital algebra map \(\Phi\) is norm to measure continuous.
Apply [C896, case 1](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) to obtain an affiliated unit \(S\) making it a star representation into \(M\).
The same is true on bounded Borel functions.
Indeed approximate the indicator of each Borel set in \(L^1(\sigma)\) by continuous functions between zero and one.
The conjugated images are positive contractions converging in measure to the indicator image after conjugation.
Hence that idempotent is an orthogonal projection in \(M\), by adjoint continuity and closedness of the operator unit ball in measure.
For the latter, a part of the limiting modulus strictly above one would contradict the norm bound on a common large subspace, by [the rank cutoff estimate](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
The images of the indicators are countably additive since for disjoint sets the increasing sums of orthogonal projections converge both strongly and in measure and the scalar indicators converge in \(L^1(\sigma)\).
This gives a projection-valued measure with no mass at infinity.
Simple functions and uniform approximation identify the conjugated bounded Borel map with its spectral integral.

Let \(N\) be the possibly unbounded normal integral of the coordinate \(z\).
On \(D_n=\{|z|\le n\}\), (6) gives
\[
         (S A S^{-1})\,S\Phi(1_{D_n})S^{-1}
                  = S\Phi(z1_{D_n})S^{-1}
                  = N\,S\Phi(1_{D_n})S^{-1}.
\]
The right projections increase to the identity.
Their complements have trace tending to zero, so the two affiliated operators coincide.
Adding the scalar \(\lambda\) proves condition 1 and (5) for this choice of similarity.

For independence of the similarity, let \(N_1,N_2\) be two normal affiliated representatives of \(A\), intertwined by \(D\in U^\times\) with \(N_1D=DN_2\).
For \(a\in\mathbb C\), \(0<r<R\), let
\[
          p=1_{\{|z-a|\le r\}}(N_1),\qquad
          q=1_{\{|z-a|\ge R\}}(N_2).
\]
Then \(p D q=(N_1-aI)^k p D q (N_2-aI)^{-k}\), with the last power taken only in the \(q\) corner and zero elsewhere.
Insert the scale \(r^{-k}\) in the first factor and \(r^k\) in the last.
The first is bounded by one and the last tends to zero in norm.
The fixed middle factor can be truncated at arbitrarily small rank cost.
Thus \(pDq=0\).
The corresponding other off-diagonal term for a separated outer part of \(N_1\) and inner part of \(N_2\) follows by using the inverse powers on the left.
Pass to the complement of a closed disk by decreasing the separation to zero.
The two vanishing assertions intertwine the closed disk projections, hence all Borel projections by intersections and monotone limits, using measure continuity throughout.
This proves (5) for every choice and its independence of the weights.
The extension is unique under the stated sequential continuity by bounded pointwise approximation of continuous functions by smooth compactly supported ones on the plane, followed by approximation of open set indicators by continuous functions and the monotone class argument.

### The bounded input

Suppose \(T\in M\) and (3) holds.
For \(|z|\ge r\) the ordinary inverse is uniformly bounded by \(1/(r-\|T\|)\).
Thus (3) gives the finite-chart condition on every bounded disk after translation by any \(\lambda\) with \(|\lambda|>\|T\|\).
In the other chart \(R_1\) is bounded near zero by the ordinary Neumann series for \((wA-I)^{-1}A\).
On each remaining bounded annulus separated from zero use
\(Y_1(w)=w^{-1}de-w^{-2}Y_0(1/w)\).
The first term is uniformly bounded and the multiplier in the second and the area Jacobian are bounded on the corresponding annuli.
If the two norm bounds are \(C_1,C_2>0\), the integrated positive-part tail above \(C_1+C_2 t\) is at most \(C_2\) times the one for \(Y_0\) above \(t\), up to the Jacobian bound.
This follows by clipping the latter modulus at \(t\) and using the trace norm of the remainder as in [C937 (6)](Yin_C_A0937_v1.md#the-two-scales).
Use a sequence realizing the finite liminf in (3).
This proves (1) on the other chart.
Necessity of (3) follows from the same contraction argument as (2).

For the [boundedness property of C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded), in the separated-disk calculation use \(T\) on the inside with \(a=0\) and \(r>\|T\|\).
The vanishing for the complementary normal projection gives the norm bound by invertibility of the intertwiner.
Finally [C869 (3)](Yin_C_A0869_v1.md#intertwiners-and-corners) identifies the idempotents and Brown probability after conjugation, which for a normal operator are the ordinary spectral projections and their traces.

## Current assessment

[Selected decision](#decision-reviewed-planar-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:56 |
| status | open |
| reason | Test if the critical area estimate with a fixed pair of weights suffices for similarity to a normal operator, including the point at infinity for an unbounded input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the two-chart and one-disk criteria at their respective scopes, recovery and uniqueness of the spectral idempotents and the bounded Brown law. |
| argument | [Argument](#argument) | Spectral cut estimates, weighted distribution on the sphere, cancellation on overlaps, disjoint supports, conjugation of the algebra map, affiliated intertwiners and the bounded specialization. |
| dependency | [C937](Yin_C_A0937_v1.md#statement) | Both moment identities, trace norm domination and the clipping estimate on compact disks. |
| dependency | [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Similarity of a unital norm to measure continuous algebra map on the continuous functions to a star representation. |
| dependency | [C869](Yin_C_A0869_v1.md#intertwiners-and-corners) | Agreement with the Brown law and spectral idempotents for bounded inputs. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses and independence of summands in an affiliated ring. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts, tail comparison and continuity on bounded families. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial completeness and continuity of the algebra operations. |
| support | [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) | Earlier boundedness conclusion for an affiliated normal image. |

### Decision reviewed-planar-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:01 |
| status | proved |
| reason | Weighted moment identities give a single resolution on the sphere. The separated supports multiply to zero, giving a continuous algebra map and a normal representative. A bounded input needs only one disk. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the two-chart and one-disk criteria at their respective scopes, recovery and uniqueness of the spectral idempotents and the bounded Brown law. |
| argument | [Argument](#argument) | Spectral cut estimates, weighted distribution on the sphere, cancellation on overlaps, disjoint supports, conjugation of the algebra map, affiliated intertwiners and the bounded specialization. |
| dependency | [C937](Yin_C_A0937_v1.md#statement) | Both moment identities, trace norm domination and the clipping estimate on compact disks. |
| dependency | [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Similarity of a unital norm to measure continuous algebra map on the continuous functions to a star representation. |
| dependency | [C869](Yin_C_A0869_v1.md#intertwiners-and-corners) | Agreement with the Brown law and spectral idempotents for bounded inputs. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses and independence of summands in an affiliated ring. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts, tail comparison and continuity on bounded families. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial completeness and continuity of the algebra operations. |
| support | [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) | Earlier boundedness conclusion for an affiliated normal image. |
| review | [R896](../audits/reviews/Yin_R_A0896_v1.md#finding) | Full equivalence and Borel uniqueness, including measurability, independent subsequences on the two charts, affiliation and the bounded Brown conclusion. |
