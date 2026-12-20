---
author: Yin
---

# From finite tests to one large projection in a tracial algebra

The [finite-list criterion for groups](Yin_C_A0873_v1.md#two-criteria-for-a-group) comes from an invariant metric.
Here we obtain a common compression even without a group, an algebra, or a moment assumption on the individual elements.
The argument uses a conditional expectation at a positive weight chosen to keep a fixed fraction of every subspace in the smaller algebra.

## Statement

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Fix \(0<q<\infty\), and use \(\|a\|_q^q=\tau(|a|^q)\), allowing infinity.
For any nonempty family \(\mathcal F\subseteq L^0(\mathcal M)\) the following conditions are equivalent.

1. For every \(\epsilon>0\) some \(K_\epsilon<\infty\) works for every finite \(F\subseteq\mathcal F\).
   This means there is a projection \(p_F\in\mathcal M\) with
   \[
        \tau(I-p_F)<\epsilon,\qquad
           \|p_F a p_F\|_q\le K_\epsilon\qquad (a\in F).
   \]
2. The same holds with one projection for all of \(\mathcal F\) at each \(\epsilon\).
3. There is a positive contraction \(w\in\mathcal M\) with zero kernel such that
   \[
                     \sup_{a\in\mathcal F}\|w a w\|_q<\infty .
   \]

These conditions pass in both directions along every unital normal trace-preserving inclusion into another such algebra.
In fact if \(\mathcal M\subseteq\mathcal B\) is such an inclusion and \(v\) is a positive contraction in \(\mathcal B\) with zero kernel, there is a positive contraction \(w\in\mathcal M\) with zero kernel such that
\[
           \|w a w\|_q^q\le 2\cdot4^q \|v a v\|_q^q
                          \quad(a\in L^0(\mathcal M)).              \tag{1}
\]
The right hand side uses the trace of \(\mathcal B\).
There is no uniformity requirement on the weights for different \(q\).

## Argument

### Truncation and weights

Write \(N_z(s)=\tau(1_{(s,\infty)}(|z|))\), using the trace of the algebra in question.
If \(z\) is the sum of an operator of norm at most \(s\) and an error of rank at most \(\rho\), then \(N_z(s)\le\rho\).
This follows by intersecting the high singular subspace with the kernel of the error, or by the [rank splitting estimate](Yin_C_A0869_v1.md#root-distributions-under-changes-of-coordinates).
Conversely such a decomposition exists with error rank \(N_z(s)\) by spectral truncation.
Thus multiplying on either side by contractions cannot increase \(N_z(s)\).
The same is true of the \(q\)-th moment by integration of \(q s^{q-1} N_z(s)\).
We also have \(N_{x+y}(s+t)\le N_x(s)+N_y(t)\).

Clearly 2 implies 1, and 3 implies 2 by taking the spectral cut \(p=1_{[\alpha,1]}(w)\), since \(p w^{-1}\) has norm at most \(1/\alpha\).
For 2 implies 3, take projections \(e_n\) as in 2 with \(\epsilon=2^{-n}\), \(n\ge1\), and bounds \(K_n\).
Then \(p_n=\bigwedge_{j\ge n}e_j\) increase to \(I\) by subadditivity of dimension on joins, and
\(\|p_n a p_m\|_q\le K_{\max(n,m)}\) for the entire family since both projections are below \(e_{\max(n,m)}\).
Let \(d_n=4^{-n}/(1+K_n)\), \(w=\sum_n d_n p_n\).
The sum is a positive contraction with zero kernel.
In the double sum for \(w a w\), each term \(z_{nm}=d_n d_m p_n a p_m\) satisfies \(\|z_{nm}\|_q\le4^{-n-m}\).
For finite partial sums the tail at \(s\) is at most \(\sum_{n,m} N_{z_{nm}}(2^{-n-m}s)\), since the threshold fractions sum to one.
Integration bounds their \(q\)-th moments by \(\sum_{n,m}2^{-(n+m)q}<\infty\).
Square partial sums converge in measure by continuity of multiplication.
The same bound passes to the limit by using \(N_z(s+\delta)\le N_{z-z_j}(\delta)+N_{z_j}(s)\), Fatou's lemma and monotone convergence as \(\delta\downarrow0\).
This is the weight construction of [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) with an estimate also valid below exponent one.

### A conditional resolvent

Write \(E:\mathcal B\to\mathcal M\) for the trace-preserving conditional expectation of [AP18, Theorem 9.1.2](../literature/pdf/AP18.pdf#page=146), and use \(\tau\) also for the ambient trace.
Set \(X=v^2\) and \(\gamma=1/(2\cdot4^{q+1})\).
We first construct a positive contraction \(H\) with zero kernel in \(\mathcal M\) such that
\[
              E((I+H^{-1/2}XH^{-1/2})^{-1})=\gamma I.              \tag{2}
\]
Define \(H_0=I\) and \(H_{n+1}=\gamma(E((H_n+X)^{-1}))^{-1}\).
Every step stays boundedly invertible, the map is order preserving by the two inversions, and \(H_1\le 2\gamma I\).
The decreasing sequence converges strongly and in measure to some \(H\ge0\) in \(\mathcal M\).
Writing \(R_K(X)=(I+K^{-1/2}XK^{-1/2})^{-1}\) gives
\[
            E R_{H_n}(X)=\gamma H_n^{1/2}H_{n+1}^{-1}H_n^{1/2}
                               \ge\gamma I .
\]
For \(b>0\) replace \(X\) by \(\max(X,b I)\) in this resolvent.
Its value changes by a difference of contractions of trace norm at most \(\tau(1_{[0,b)}(X))\), by the rank bound from the inverse identity.
The new value is bounded above by \(H_n/b\).
Pairing with the kernel projection \(e\) of \(H\) gives
\[
           \gamma\tau(e)\le b^{-1}\tau(e H_n)+\tau(1_{[0,b)}(X)).
\]
Let \(n\to\infty\) and then \(b\downarrow0\).
Since \(X\) has zero kernel, so does \(H\).
Now the two sides of the resolvent identity for \(H_n\) have limits in measure (on the left first take the limit inside \(E\)), by continuity of products, inverse at a unit and square root as in [C872](Yin_C_A0872_v1.md#tail-control-and-covariance).
On uniformly bounded sets this is also \(L^2\) convergence by spectral truncation, so \(E\) passes to the limit on the left.
The right side tends to \(\gamma I\), proving (2).

### Transferring a moment bound

Set \(w=H^{1/2}\) and \(T=I-R_H(X)\).
Then \(T\) is an injective positive contraction and \(E(I-T)=\gamma I\).
By \(u/(1+u)\le u\) applied to \(w^{-1}Xw^{-1}\), we have \(w T w\le X\).
Thus \(L=T^{1/2} w v^{-1}\) satisfies \(L^*L\le I\) in the affiliated algebra and is a contraction.
For \(z=w a w\) it follows that
\[
         T^{1/2} z T^{1/2}= L (v a v) L^* .
\]

For any \(z\in L^0(\mathcal M)\) and \(s>0\) write \(r=1_{(s,\infty)}(|z|)\), \(Z=z r\), and let \(l\) be the left support of \(Z\).
Both \(r,l\) are in \(\mathcal M\) and have trace \(N_z(s)\).
The products \(T^{1/2}l\) and \(T^{1/2}r\) have initial supports \(l,r\) respectively.
By their polar decompositions \(T^{1/2} Z T^{1/2}\) has the same positive singular tails as
\[
                 B=(l T l)^{1/2} Z (r T r)^{1/2}.
\]
Inside \(l,r\) let \(l',r'\) be the spectral projections of the respective compressions of \(T\) for \([1/2,1]\).
The trace removed on each side is at most \(2\gamma N_z(s)\) since \(\tau(l(I-T))=\gamma\tau(l)\), and likewise for \(r\).
Consequently \(Z-l' Z r'\) has rank at most \(4\gamma N_z(s)\).
The retained part is \(B\) multiplied on the two sides by truncated inverse square roots of norms at most \(\sqrt 2\).
It follows that
\[
 \begin{split}
        N_z(4s)=N_Z(4s)
              &\le N_B(2s)+4\gamma N_z(s)\\
              &\le N_{T^{1/2}zT^{1/2}}(s)+4\gamma N_z(s).           \tag{3}
 \end{split}
\]
The last step uses \(\|z-Z\|\le s\).

Integrate (3) against \(q s^{q-1}\) up to \(R<\infty\).
With \(J(R)=\tau(\min(|z|^q,R^q I))\) this gives
\[
       4^{-q} J(R)\le4^{-q}J(4R)\le
                      \|T^{1/2}zT^{1/2}\|_q^q+4\gamma J(R).
\]
Our choice makes \(4\gamma=4^{-q}/2\).
Absorb the last term before letting \(R\to\infty\).
Applying this to \(z=w a w\) proves (1), even when there was no prior moment bound on \(z\).
The forward passage of condition 3 to an extension is immediate from preservation of the spectral measure.
The reverse passage follows from (1).

### Finite tests

Suppose 1 holds and take an ultrafilter on the directed set of finite subsets \(F\) containing each tail.
On the bounded product of the copies of \(\mathcal M\) take the state given by the ultralimit of their traces.
In its tracial GNS representation take the von Neumann algebra \(\mathcal B\) generated by the image.
The trace vector gives a faithful normal tracial state since bounded right multiplication commutes with the image and is cyclic, and the trace identity extends by separate weak continuity, as in [C844](Yin_C_A0844_v1.md#which-germs-occur).
The constant inclusion is faithful, trace preserving and normal by comparing traces of increasing projection suprema.
It extends by spectral truncation to the affiliated algebras with the same measure topology.

For any \(\epsilon>0\) use the projections of 1 at \(\epsilon/2\).
The image \(p\) of their bounded family indexed by \(F\) has complement trace at most \(\epsilon/2\).
For each fixed \(a\in\mathcal F\) it satisfies \(\|p a p\|_q\le K_{\epsilon/2}\).
Indeed replace \(a\) by a bounded truncation \(a_L\) differing by rank \(N_a(L)\).
For \(f_R(t)=\min(t^q,R)\), \(t\ge0\), the traces of \(f_R\) of the compressions' moduli change by at most \(R N_a(L)\) by integration of the tail comparison for rank perturbations.
For every \(F\) containing \(a\) the trace for \(p_F a_L p_F\) is thus at most \(K_{\epsilon/2}^q+R N_a(L)\).
Bounded continuous calculus on the common bounded interval passes through the representation of the product, giving this estimate in \(\mathcal B\).
Replacing \(a_L\) by \(a\) there costs at most another \(R N_a(L)\).
Let \(L\) go to infinity for fixed \(R\), then let \(R\) increase to infinity, as in [C873](Yin_C_A0873_v1.md#from-finite-lists-to-the-group).

We have proved 2 in \(\mathcal B\) with one projection at each tolerance.
Use 2 implies 3 there, (1) to return to \(\mathcal M\), and 3 implies 2 in the original algebra.
This proves all assertions.

## Current assessment

[Selected decision](#decision-reviewed-weight-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:03 |
| status | open |
| reason | Check conditional descent on unbounded members and the finite-list criterion without closure assumptions on the family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All positive finite moment exponents, arbitrary affiliated families, a common projection or weight and transport under tracial inclusions. |
| argument | [Argument](#argument) | Rank truncation, conditional resolvent at a prescribed value, absorption on truncated moments and tracial GNS realization of simultaneous tests. |
| dependency | [C869](Yin_C_A0869_v1.md#root-distributions-under-changes-of-coordinates) | Upper tails by a norm bound and rank error. |
| dependency | [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Measure operations and nested cutoffs, with the exponent estimate given here. |
| dependency | [C872](Yin_C_A0872_v1.md#tail-control-and-covariance) | Inversion and continuous calculus in measure. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 for the trace-preserving conditional expectation. |
| dependency | [C844](Yin_C_A0844_v1.md#which-germs-occur) | Tracial GNS representation of a bounded product with an ultralimit state. |
| support | [C873](Yin_C_A0873_v1.md#from-finite-lists-to-the-group) | Earlier transfer by truncation for a countable group. |

### Decision reviewed-weight-descent

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:07 |
| status | proved |
| reason | A small conditional resolvent average bounds the traces lost on both singular subspaces. Integrating before removing a finite cutoff permits absorption even with no prior moment of the input. One weight in the larger algebra then controls one weight in the original algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All positive finite moment exponents, arbitrary affiliated families, a common projection or weight and transport under tracial inclusions. |
| argument | [Argument](#argument) | Rank truncation, conditional resolvent at a prescribed value, absorption on truncated moments and tracial GNS realization of simultaneous tests. |
| dependency | [C869](Yin_C_A0869_v1.md#root-distributions-under-changes-of-coordinates) | Upper tails by a norm bound and rank error. |
| dependency | [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Measure operations and nested cutoffs, with the exponent estimate given here. |
| dependency | [C872](Yin_C_A0872_v1.md#tail-control-and-covariance) | Inversion and continuous calculus in measure. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 for the trace-preserving conditional expectation. |
| dependency | [C844](Yin_C_A0844_v1.md#which-germs-occur) | Tracial GNS representation of a bounded product with an ultralimit state. |
| support | [C873](Yin_C_A0873_v1.md#from-finite-lists-to-the-group) | Earlier transfer by truncation for a countable group. |
| review | [R832](../audits/reviews/Yin_R_A0832_v1.md#finding) | Independent check of all three criteria, arbitrary exponents and index sets, the conditional equation, singular tail transfer, absorption and both directions under tracial inclusions. |
