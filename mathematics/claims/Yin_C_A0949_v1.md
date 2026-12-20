---
author: Yin
---

# Polygonal martingales for the order of planar logarithmic potentials

The weak limit of eigenvalue probabilities can have a smaller logarithmic potential than the Brown probability.
We describe every such decrease by collapsing regular polygons.
The number of sides can grow much faster than the depth of the construction.
This feature will keep the relative rank cost small when the collapses are performed on matrices.

## Statement

### Two endpoint laws

Let \(\lambda,\mu\) be Borel probabilities on \(\mathbb C\) of finite second moment.
Write \(U_\gamma(z)=\int\log|z-w|\,d\gamma(w)\) and \(m_2(\gamma)=\int |w|^2\,d\gamma(w)\).
Use ordinary planar area \(dA\).
Then
\[
                            U_\lambda\le U_\mu
                              \quad\text{everywhere}               \tag{1}
\]
is equivalent to the following approximation.

Take finite mixtures of finite trees with a point of the plane at each vertex.
Within a tree of depth \(d\) choose a common integer \(k\ge3\).
Every vertex \(a\) before depth \(d\) has \(k\) children
\[
                          a+r e^{2\pi i j/k},\qquad 0\le j<k ,
\]
where the radius \(r\ge0\) can depend on the vertex.
Choose a tree with its mixture weight and a uniform child at each step.
There is a sequence of such mixtures for which the laws of the root and terminal point converge to \(\lambda\) and \(\mu\), respectively, both weakly and in second moment, and
\[
            \min_{\rm trees} k\longrightarrow\infty,\qquad
            \max_{\rm trees} d/k\longrightarrow0.                   \tag{2}
\]
Every mixture can have rational weights.
If \(\mu\) is supported on \(\{|z|\le R\}\) and (1) holds, so is \(\lambda\).
The trees can then be taken entirely inside \(\{|z|\le R+\epsilon\}\) for any given \(\epsilon>0\), even requiring each whole disk about a vertex of the corresponding radius to lie there.
One can let \(\epsilon\downarrow0\) in the approximation.

### Area cost and the distribution of the difference

In a finite mixture let \(\lambda',\mu'\) be the actual root and terminal probabilities and \(p_a\) the probability of visiting vertex \(a\), counting vertices with the same label separately.
Sums below are over the nonterminal vertices and \(r_a\) is their radius.
Set
\[
          G(z)=\frac2\pi\sum_a p_a\log^+(r_a/|z-a|),\qquad
                  E=\sum_a p_a r_a^2=m_2(\mu')-m_2(\lambda').
\]
A term of radius zero is zero.
For an absolute constant \(C\),
\[
 \int G\,dA=E,\qquad
 \left\|\frac2\pi(U_{\mu'}-U_{\lambda'})-G\right\|_{L^1(dA)}
                     \le \frac{C E}{(\min k)^2}.                   \tag{3}
\]
For every approximating sequence in (2), \(G\) tends in area \(L^1\) to \(D=(2/\pi)(U_\mu-U_\lambda)\), of mass \(m_2(\mu)-m_2(\lambda)\).
In particular there is a martingale coupling of \(\lambda,\mu\) with mean squared displacement equal to this mass.

## Argument

### Disk averages, polygons and the inverse implication

For \(a\in\mathbb C\) and \(r>0\), the logarithmic potential of the \(k\) children is
\[
                  k^{-1}\log|(z-a)^k-r^k|.
\]
For the circle it is \(\log\max(|z-a|,r)\), by [the circular mean formula](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means).
To compare them write \(t=|z-a|/r\).
Outside the null circle \(t=1\) their absolute difference is at most
\[
                 \frac1k\sum_{j\ge1}
                     \frac{\min(t,t^{-1})^{kj}}{j}
\]
by expanding the logarithm about one on either side.
Its integral is bounded by
\[
       \frac{2\pi r^2}k\sum_{j\ge1}\frac1j
                            \left(\frac1{kj+2}+\frac1{kj-2}\right)
                             \le C_0 r^2/k^2 ,
\]
since \(k\ge3\).
The circle potential less the starting potential is \(\log^+(r/|z-a|)\), whose area integral is \(\pi r^2/2\).
Averaging and telescoping gives (3).
The identity for \(E\) holds because the conditional mean of a child is its parent and the increment of the conditional second moment is \(r^2\).

Weak convergence of endpoint laws with bounded second moments gives local area \(L^1\) convergence of their potentials by [C947](Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero).
Hence (3) and (2) give \(G\to D\) in local area \(L^1\) and \(D\ge0\) almost everywhere.
Disk averages yield (1) everywhere, including at a possible minus infinity, as in C947.
For any pair satisfying (1), the circular mean computation in [C946](Yin_C_A0946_v1.md#the-brown-term-and-the-positive-scales) gives
\[
              \int D\,dA=m_2(\mu)-m_2(\lambda),\qquad
                              \Delta D=4(\mu-\lambda).             \tag{4}
\]
Indeed subtract the two integrated circular means after removing the common \(\log|z|\) term, then exhaust the plane.
Thus the masses of \(G\) converge to that of \(D\), giving global \(L^1\) convergence by positivity.
If \(\mu\) is supported on the disk of radius \(R\), then for every \(b>R\) the circular mean difference at radius \(b\) is
\(-\int\log^+(|w|/b)\,d\lambda(w)\).
It must be nonnegative by (1), so \(\lambda\) is supported there too and \(D=0\) almost everywhere outside radius \(R\).

The endpoint couplings of an approximating sequence have a weakly convergent subsequence by tightness.
They are martingale couplings by the conditional means.
For every bounded continuous \(f\), the identity \(\int f(x)(y-x)\,d\pi(x,y)=0\) passes to a weak limit by uniform integrability of first moments from the second moment bounds.
This identity gives the conditional mean assertion for the limit by uniqueness of the associated finite measures.
Expansion of \(|y-x|^2\) now gives the displacement formula, by truncating the linear test using finite second moments.

### The spherical mean argument with a bound on the depth cost

Assume (1).
We use the method of [Ghoussoub, Kim and Lim, Definition 3.6 and Lemmas 3.7–3.8](../literature/pdf/GKL20--arxiv-v1.pdf#page=21).
The envelope there iterates infima of spherical averages and a separating functional tests the terminal law.
Here we separate a **pair** of endpoint laws, include their second moments and discretize while retaining an arbitrarily small depth divided by the number of sides.
We give details to control these changes.

Fix \(\delta>0\) and require \(k\ge\max(3,1/\delta)\), \(d/k\le\delta\) in each tree.
Work either on the plane or on the closed disk \(K\) of radius \(R+\epsilon\) in the bounded case.
Every chosen radius must keep the entire disk about its center inside the working set.
Take the convex hull of endpoint pairs of these trees.
On the plane test probabilities by continuous compactly supported functions, constants and the function \(|z|^2\).
On \(K\) use continuous functions.
If \((\lambda,\mu)\) is outside the closure there are real test functions \(f,g\) in the respective linear spans with
\[
      \int f\,d\lambda+\int g\,d\mu
        <\inf_{\rm trees}\{f(a_0)+\mathbb E g(a_d)\},              \tag{5}
\]
where \(a_j\) is the point at depth \(j\).
Indeed a finite list already separates in the topology on pairs, so one can separate in finite-dimensional Euclidean space.
For the plane write \(g=b|z|^2+h\) with \(h\) bounded continuous.
If \(b<0\), one step with arbitrarily large radius makes the right side minus infinity.
Thus \(b\ge0\).

Set \(g_0=g\) and recursively minimize over the permitted radii, including zero,
\[
           g_{j+1}(x)=\inf_r\int_0^{2\pi}
                       g_j(x+r e^{i\theta})\,\frac{d\theta}{2\pi}.
\]
The sequence decreases.
On the plane \(g_j(x)-b|x|^2\) lies between the infimum and supremum of \(h\), by the mean square identity.
On \(K\) the bounds by the infimum and supremum of \(g\) suffice.
The functions are upper semicontinuous by induction.
For any sequence \(x_i\to x\) approach a permissible radius at \(x\) by permissible radii at \(x_i\), taking the minimum with the available distance to the boundary in the disk case.
Reverse Fatou on the resulting bounded region gives the upper limit inequality and then one takes the infimum.
The limit \(g_\infty\) is upper semicontinuous and subharmonic on the interior, since at each fixed radius the inequality with the circle average passes to the limit by bounded convergence.

For this function (4) gives
\[
                  \int g_\infty\,d\lambda
                          \le\int g_\infty\,d\mu\le\int g\,d\mu .   \tag{6}
\]
To see the first inequality on \(K\), smooth \(g_\infty\) by convolution with a nonnegative smooth radial probability supported on a small disk.
The results are subharmonic on a neighborhood of the radius \(R\) disk and converge pointwise there by upper semicontinuity and the submean inequality.
Use a smooth cutoff equal to one on a neighborhood of that disk in the test against (4).
Since \(D\ge0\) and vanishes off the smaller disk, the result follows by bounded convergence.
On the plane a fixed such smoothing \(q\) is subharmonic, grows at most quadratically and has gradient \(O(1+|z|)\) and bounded second derivatives.
Indeed \(g_\infty-b|z|^2\) is bounded.
Use \(q\chi(z/L)\) with a smooth cutoff \(\chi\) equal to one about the origin.
The Laplacians are uniformly bounded for \(L\ge1\).
Let \(L\to\infty\) using \(D\in L^1\) and finite second moments, then let the smoothing radius decrease to zero by the same quadratic bound.
This proves (6).

### Keeping the branching number large

For fixed \(d\) and a fixed starting point \(x\), let \(g_{d,k}(x)\) be the infimum of the terminal cost for \(k\)-ary trees of this depth.
It is obtained by the same recursion with the discrete uniform angles, since after the first choice one can choose each of the finitely many subtrees independently within an arbitrary tolerance of its infimum.
The bounds on the functions above apply here as well.
For every \(x_k\to x\) one has
\[
                        \limsup_{k\to\infty} g_{d,k}(x_k)\le g_d(x).
\]
For \(d=0\) this is continuity.
For the induction step fix a permissible radius at \(x\) and take admissible radii converging to it at \(x_k\).
Use the same uniform angle rounded down to the nearest grid angle on each grid.
The resulting child positions converge for every angle.
Apply the induction hypothesis there and reverse Fatou using the common upper bound on the region reached in this one step, then minimize over the radius.
All angle tests at the discrete stages are simple functions.

In particular the right side of (5) is at most \(f(x)+g_d(x)\) for every \(d\) and \(x\), by letting \(k\) increase with \(d\) fixed.
The constraints involving \(\delta\) all hold eventually.
Decrease to \(f(x)+g_\infty(x)\) and integrate in \(x\) against \(\lambda\).
Equation (6) contradicts (5), proving the closure assertion.
Rational weights give the same closure by approximating the finitely many weights in any one convex combination.
Choose \(\delta\downarrow0\) and successively approximate the second moment tests and a countable dense list of compactly supported continuous tests on exhausting disks, using the bounded restrictions in the disk case.
The moment bound gives tightness on the plane.
This proves the forward approximation, also with a prescribed sequence of enlarged disks decreasing to the original one.

## Current assessment

[Selected decision](#decision-reviewed-polygon-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:07 |
| status | open |
| reason | Construct an inverse to the potential inequality with finite polygons, controlling the depth relative to the number of children for subsequent matrix compressions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for probabilities of finite second moment, rational mixtures with the depth restrictions, disk control, strong convergence of the area densities with the stated error, and the martingale coupling. |
| argument | [Argument](#argument) | The integrated polygon error, second moments, subharmonic testing with growth at infinity, finite-dimensional separation, upper semicontinuity of the decreasing envelope and approximation at fixed depth. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Local convergence of logarithmic potentials by the truncation argument and passage from area order to order everywhere. |
| dependency | [C946](Yin_C_A0946_v1.md#the-brown-term-and-the-positive-scales) | Angular means and integrated second moments for any probability with finite second moment. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means of scalar logarithmic kernels. |
| support | [GKL20](../audits/literature/GKL20/readme.md#yin) | Spherical martingales and the envelope and separation method in Section 3, with the discrete and quantitative statements proved here. |

### Decision reviewed-polygon-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:12 |
| status | proved |
| reason | Separation of the two endpoint laws permits arbitrarily large common branching at any fixed depth. The integrated error on one polygon is summable with the second moment costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for probabilities of finite second moment, rational mixtures with the depth restrictions, disk control, strong convergence of the area densities with the stated error, and the martingale coupling. |
| argument | [Argument](#argument) | The integrated polygon error, second moments, subharmonic testing with growth at infinity, finite-dimensional separation, upper semicontinuity of the decreasing envelope and approximation at fixed depth. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Local convergence of logarithmic potentials by the truncation argument and passage from area order to order everywhere. |
| dependency | [C946](Yin_C_A0946_v1.md#the-brown-term-and-the-positive-scales) | Angular means and integrated second moments for any probability with finite second moment. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means of scalar logarithmic kernels. |
| support | [GKL20](../audits/literature/GKL20/readme.md#yin) | Spherical martingales and the envelope and separation method in Section 3, with the discrete and quantitative statements proved here. |
| review | [R907](../audits/reviews/Yin_R_A0907_v1.md#finding) | Finite second moments, all depth and disk restrictions, strong convergence in area, martingale coupling and source distinction. |
