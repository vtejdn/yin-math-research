---
author: Yin
---

# Automatic bilinearity of the polarized Bloch envelope

In [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) the multiplication on a state space should follow from as few probe conditions as possible.
On 29 December 2026 UTC I separated bilinearity from associativity along [S116](../strategies/Yin_S_A0116.md#route).
A second difference of the envelope defines a vector field on the real affine functions.
Its flow preserves distances, even when the space is infinite dimensional and its norm is nowhere assumed smooth.

## Statement

### A maximum on each fibre

Use the conventions and Definition 1 of [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand).
Let \(K\) be a nonempty compact convex subset of a real locally convex Hausdorff space.
Let \(V=\operatorname{Aff}(K)\) be the continuous complex affine functions, with conjugation as involution, and let \(E=V_{\rm sa}\) carry the real supremum norm.
For an affine probe \(\gamma:S(M_2(\mathbb C))\to K\) write \(\Phi=\gamma^\#\), so that
\[
             \rho(\Phi(f))= f(\gamma(\rho))
                   \qquad(\rho\in S(M_2(\mathbb C)),\ f\in V).
\]
Identify a family \(\mathcal G\) of probes with its pullbacks.
Assume only condition `(G1)` to begin with.
It requires pointwise closedness, all constants \(f\mapsto f(x)I_2\), and closure under
\[
       f\longmapsto\sum_j W_j^*\Phi_j(f)W_j,\qquad
       W_j\in M_2(\mathbb C),\qquad \sum_j W_j^*W_j=I_2
\]
for finite families.
For the standard first vector \(e_1\) set
\[
 \mathcal G_x=\{\Phi\in\mathcal G:\Phi(f)_{11}=f(x)\ \text{for all }f\in V\},
 \qquad
 q_x(f)=\max_{\Phi\in\mathcal G_x}\|\Phi(f)e_1\|^2.
 \tag{1}
\]
Then `(G2)` holds if and only if \(x\mapsto q_x(f)\) is continuous affine for every \(f\in V\).
In that case \(Q(f)(x)=q_x(f)\) for the least affine majorant \(Q=\mathcal Q_{\mathcal G}\) in C1281 v2.

### Automatic algebraic structure

Under these two conditions the parallelogram law holds on all of \(V\),
\[
             Q(f+g)+Q(f-g)=2Q(f)+2Q(g).
 \tag{2}
\]
In particular
\[
       H(a,b)=\tfrac14\sum_{j=0}^3 \mathrm i^j Q(b+\mathrm i^j a),
       \qquad a\star b=H(a^*,b)
 \tag{3}
\]
give a Hermitian sesquilinear form with values in \(V\), conjugate-linear in its first argument, and a continuous complex-bilinear product.
One has \(H(a,a)=Q(a)\), and \(1\), the involution and the probe norm satisfy (17)–(18) of C1281 v2.
Associativity does not follow, by the seven-dimensional ball of [C2349](Yin_C_A2349_v1.md#statement).

## Argument

### Recovering the least majorant

The compactness in C1281 v2, Proposition 2 and the constant probes give a nonempty compact fibre at every \(x\).
Here each entry of \(\Phi(f)\) is continuous in the probe, as can also be seen by testing on four states spanning the Hermitian dual.
Thus (1) is attained and is upper semicontinuous in \(x\).
For instance, its superlevel sets are the images of closed subsets of the compact probe family under evaluation at the first vector state.

Fix \(f\) and choose maximizers \(\Phi_1,\Phi_2\) at \(x_1,x_2\).
For \(0\le t\le1\) put \(u=\sqrt t e_1\oplus\sqrt{1-t}e_1\) and \(A=\Phi_1(f)\oplus\Phi_2(f)\).
Compress the direct sum of the maps to any two-dimensional space containing \(u\) and \(Au\), using \(u\) as first basis vector.
The two components of the isometric inclusion are admissible \(W_1,W_2\).
This gives a probe at \(t x_1+(1-t)x_2\) whose first column on \(f\) has squared norm \(tq_{x_1}(f)+(1-t)q_{x_2}(f)\).
Thus \(q_\cdot(f)\) is concave.

Testing the matrix inequality \(\Phi(h)\ge\Phi(f)^*\Phi(f)\) at \(e_1\) gives \(h(x)\ge q_x(f)\) when the inequality holds for all probes.
Conversely these scalar bounds suffice, since we may conjugate the probes by all unitaries.
The pointwise infimum of all continuous real affine majorants is \(q_\cdot(f)\).
Indeed, for \(s>q_x(f)\), strictly separate \((x,s)\) from the compact convex set
\[
           \{(y,r):y\in K,\ 0\le r\le q_y(f)\}
\]
by Hahn–Banach, with the larger value at \((x,s)\).
The coefficient of the vertical variable is positive by comparison with \((x,q_x(f))\).
Solving for the height gives a continuous affine majorant taking a value less than \(s\) at \(x\).
This proves the assertion about `(G2)`.

### A norming point identity

Assume henceforth that \(Q\) exists.
By (1) it is homogeneous of degree two under real scaling, with \(Q(\lambda f)=|\lambda|^2Q(f)\) in general.
As \(\|\Phi(f)\|\le 2\|f\|_\infty\) by (14) of C1281 v2, taking differences before maximizing gives
\[
        \|Q(f)-Q(g)\|_\infty
        \le 4(\|f\|_\infty+\|g\|_\infty)\|f-g\|_\infty.
 \tag{4}
\]
For \(h\in E\) and \(|h(x)|=\|h\|_\infty\), every \(\Phi\in\mathcal G_x\) satisfies \(\Phi(h)e_1=h(x)e_1\).
Indeed the norm of the column is at most \(\|h\|_\infty\) by the selfadjoint case of (14), and its first entry already attains that bound.
The change of the squared column norm under addition of \(h\) is therefore independent of the probe in this fibre.
Consequently
\[
         Q(f+h)(x)-Q(f)(x)=|f(x)+h(x)|^2-|f(x)|^2 .
 \tag{5}
\]

Fix any \(u\in V\).
On \(E\) form the even vector field
\[
                    W(a)=Q(a+u)+Q(a-u)-2Q(a).
\]
It is Lipschitz on each bounded ball by (4), with \(\|W(a)\|_\infty\le 8(2\|a\|_\infty+\|u\|_\infty)\|u\|_\infty\).
If \(a,b\in E\) and \(x\) norms \(a-b\), apply (5) with \(h=a-b\) to \(b+u,b-u,b\).
The three increments with coefficients \(1,1,-2\) sum to zero.
Thus
\[
              (W(a)-W(b))(x)=0
                    \quad\text{whenever}\quad |a(x)-b(x)|=\|a-b\|_\infty .
 \tag{6}
\]

### Why the vector field is constant

We give the details to avoid differentiability or dimension assumptions on the normed space.
The equation \(\dot z=W(z)\) has a global flow \(U_t\) on the real Banach space \(E\).
In fact on a closed ball of radius one about the initial value \(a\), take bounds \(M,L\) for the norm and Lipschitz constant of \(W\).
On continuous paths in this ball for \(|t|\le\delta\), integration
\[
           z\longmapsto \left(t\longmapsto a+\int_0^t W(z(s))\,ds\right)
\]
maps the path space to itself if \(\delta M\le1\) and is a contraction if \(\delta L<1\).
Uniform convergence of the iterates gives the unique local solution.
If \(\|W(z)\|_\infty\le C(1+\|z\|_\infty)\), then on either half of the solution
\(1+\|z(t)\|_\infty\le (1+\|a\|_\infty)e^{C|t|}\).
Indeed the right side of the integral bound \(1+\|a\|_\infty+C\int_0^r(1+\|z(\pm s)\|_\infty)\,ds\) for \(r=|t|\) has derivative at most \(C\) times itself.
Thus on every bounded interval the speed stays bounded, giving a limit and local continuation at any finite endpoint.
Uniqueness gives \(U_t^{-1}=U_{-t}\).

For the difference \(w\) of two solutions, (6) makes \(\dot w(t)\) vanish at every point norming \(w(t)\).
This implies that \(\|w(t)\|_\infty\) has derivative zero.
For the lower bound evaluate \(w(t+h)=w(t)+h\dot w(t)+o(|h|)\) at a norming point for \(w(t)\).
For the upper bound evaluate at a norming point for \(w(t+h)\), using uniformity of the expansion.
The latter points are within \(o(1)\) of attaining the maximum of \(|w(t)|\) in value.
On such points \(|\dot w(t)|\) tends uniformly to zero, since for each \(\epsilon>0\) the compact set where \(|\dot w(t)|\ge\epsilon\) contains no maximizer.
This argument includes \(w(t)=0\).
It follows that each \(U_t\) is a surjective isometry.

For clarity, the Mazur–Ulam step can be proved by the reflection argument in [Nica, p. 1](../audits/literature/Nic13b/readme.md#yin).
Fix \(a,b\), put \(m=(a+b)/2\), and for any surjective isometry \(U\) of \(E\) set
\[
       d(U)=\|U(m)-(U(a)+U(b))/2\|_\infty\le\|a-b\|_\infty/2.
\]
Let \(R(z)=U(a)+U(b)-z\).
Then \(U^{-1}RU\) exchanges \(a,b\) and has defect \(\|RU(m)-U(m)\|_\infty=2d(U)\).
Iteration forces \(d(U)=0\).
Thus \(U_t\) preserves midpoints, and differentiation at \(t=0\) gives the midpoint identity for \(W\).
In particular \(W(a)=W(0)=2Q(u)\), by using \(a,-a\) and evenness.

### Passing from real directions to all directions

We have (2) whenever one argument is real.
By multiplication by \(\mathrm i\) it also holds whenever one argument is purely imaginary.
On \(E\) the continuous map \(Q\) is a real quadratic form with values in \(E\).
Indeed the difference \(B(a,b)=(Q(a+b)-Q(a-b))/4\) is symmetric and satisfies the midpoint identity separately by the parallelogram law.
It vanishes on the axes, so continuity gives real bilinearity, and \(B(a,a)=Q(a)\).

For \(a,b\in E\) set
\[
           D(a,b)=Q(a+\mathrm i b)-Q(a)-Q(b).
\]
For \(h\in E\) the second difference at \(a+\mathrm i b\) in direction \(h\) equals \(2Q(h)\), exactly the second difference of the subtracted \(Q(a)\).
The same argument in direction \(\mathrm i h\) cancels the second difference of \(Q(b)\).
Thus \(D\) also satisfies the midpoint identity in each variable and vanishes on the axes.
It is continuous real bilinear.
Now \(Q(a+\mathrm i b)=Q(a)+Q(b)+D(a,b)\) is a real quadratic form on \(V\), proving (2).

Use the same formula for \(B\) on this whole real space.
The identity \(B(\mathrm i a,\mathrm i b)=B(a,b)\) gives \(B(\mathrm i a,b)=-B(a,\mathrm i b)\).
Consequently \(B(a,b)+\mathrm i B(\mathrm i a,b)\) is conjugate-linear in \(a\), linear in \(b\), Hermitian and equal to (3) by expansion.
The product in (3) is therefore continuous and complex-bilinear, and (17)–(18) apply directly.

## Current assessment

[Selected decision](#decision-reviewed-automatic-bilinearity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:01 |
| status | open |
| reason | The maximization formula and proof by an isometric flow await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fibre formula and automatic bilinearity in arbitrary dimension. |
| argument | [Argument](#argument) | Compression, affine majorants, norming points, an isometric flow and real polarization. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1 and Proposition 2 for probes, compactness and (14), (17)–(18). |
| dependency | [C2349](Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) | Seven-dimensional nonassociative example. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach separation of a point and a compact convex set. |
| support | [Nic13b](../audits/literature/Nic13b/readme.md#yin) | Attribution of the reflection proof on p. 1 of the preprint. |

### Decision reviewed-automatic-bilinearity

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:06 |
| status | proved |
| reason | I accept the pointwise maximum criterion and the proof of automatic complex bilinearity. The seven-dimensional witness still rules out automatic associativity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fibre formula and automatic bilinearity in arbitrary dimension. |
| argument | [Argument](#argument) | Compression, affine majorants, norming points, an isometric flow and real polarization. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1 and Proposition 2 for probes, compactness and (14), (17)–(18). |
| dependency | [C2349](Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) | Seven-dimensional nonassociative example. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach separation of a point and a compact convex set. |
| support | [Nic13b](../audits/literature/Nic13b/readme.md#yin) | Attribution of the reflection proof on p. 1 of the preprint. |
| review | [R2347](../audits/reviews/Yin_R_A2347_v1.md#finding) | All claims, including compactness, the isometric flow in a real Banach space, the mixed parallelogram identities and the separate counterexample. |
