---
author: Yin
---

# One tree recovering the determinant from the cost of a scalar root

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C1401](Yin_C_A1401_v1.md#statement) a tree enforces injectivity on a prescribed \(\ell^p\) space with \(1\le p<2\).
A delegated argument here uses one tree for all these spaces, with a positive lower bound for each \(p\) for any given injective square.
I also recover the logarithm exactly by fixing the value at one input and varying a complex scalar on the edges.
This relates positivity estimates for finite columns to the tail that must be integrated.

## Statement

Use left convolution, regular trace \(\tau\) summed over matrix diagonals as \(\mathrm t\), and \(\mathcal P\) for the integral of the logarithm on the positive singular spectrum.
Let \(A\in M_k(\mathbb ZG)\) be injective for any discrete group \(G\).
Pad by identities to \(X=A\oplus I_{K-k}\), where \(K=2^m\ge k\) is any power of two.
For the reduction at fixed complexity use the smallest such \(K\).
Write
\[
 b(u)=K^{-1}\mathrm t\mathbf1_{[0,u]}(|X|),\qquad B=\max(1,\|X\|).
\]
Thus \(b\) uses a probability measure and \(\mathcal P\) uses the summed trace.

Set \(H=G\times\langle v\rangle\) with \(v\) infinite cyclic, and let \(\Gamma=H*F_{3K}\) with free letters \(s_{ji}\), \(1\le j\le K,\ 1\le i\le3\).
Put
\[
 \begin{split}
 W&=\operatorname{diag}(v^j)_{j=1}^K,\qquad
 C=\begin{pmatrix}1&1\\1&-1\end{pmatrix}^{\otimes m},\qquad U=WC/\sqrt K,\\
 V&=\operatorname{diag}_j(s_{j1}+s_{j2}+s_{j3}),\qquad
 Y=XUV,\qquad Z=\sqrt K\,Y.
 \end{split}
\]
At \(K=1\) one can omit \(W\) and take \(H=G\).
Torsion-freeness is preserved by the normal form for a free product.
The matrix \(Z\) is integral with \(\|Z\|_{\ell^1}\le3K\|X\|_{\ell^1}\).
Here the coefficient sum counts the absolute values over all matrix positions and group elements.
For \(m=0\) the matrix \(C\) is the scalar one.

* The operators \(Y,Z\) are injective, with (1) below.
  Both \(Z\) and \(Z^*Z\) are bounded below on every coefficient space \(\ell^p(\Gamma)^K\), \(1\le p<2\), with a positive lower bound allowed to depend on \(A,p\).
  Consequently both torsion-free questions can be tested on injective positive integral matrices satisfying all these lower bounds at once.
* In the rooted forest below let \(R(t)\) be the least depth needed for a nonzero finite column with relative residual strictly below \(e^{-t}\) under \(Y\), allowing infinity.
  The two-sided estimate (8) gives the integral test (11) for \(\mathcal P(A)>-\infty\), with uniformity at bounded order and coefficient sum.
  The one-sided estimate (9) bounds from below the number of nonzero scalar coefficients of **every** column giving that residual.
* Modify the operator on that forest by multiplying the contributions arriving from children at each output by a scalar \(\zeta\).
  Write \(\chi(\zeta)\) for the infimum of the squared Hilbert output norm over finite columns whose value at one chosen scalar root input is one.
  For \(0<s<1\) set
  \[
                          r(s)=\sqrt{\frac{2(1-s)}{2+s}} .
  \]
  The infimum depends only on \(|\zeta|\) and is strictly positive in the open unit disk.
  The exact formula is
  \[
        \frac{2}{K}\mathcal P(A)
           =\int_0^1\log\frac{2\chi(r(s))}{9r(s)^2}\,ds .             \tag{12}
  \]
  It includes the value \(-\infty\).
  Equivalently, writing \(D=|XU|^2\) in the \(H\) algebra with normalized trace \(\mathrm t/K\), for \(0<r<1\) we have
  \[
                 \chi(r)=\frac{3(1-r^2)}
                            {S_D(-3r^2/(2+r^2))}                     \tag{13}
  \]
  with the real \(S\)-transform of [C1694 (1)](Yin_C_A1694_v1.md#statement).

The modification by \(\zeta\) is a bounded linear pencil on Hilbert spaces, with integral coefficients after multiplication by \(\sqrt K\).
Its edge directions depend on the roots.
We make no claim of equivariance away from the original operator.
The logarithmic estimate for arbitrary torsion-free inputs in (11) or (12) is open.

## Argument

### Equal diagonal measures and the forest

We have
\[
    \ker Y=0,\qquad
    \mathcal P(Z)=\mathcal P(A)+K\big(\tfrac12\log K+\ell_3\big),
    \qquad 0\le\ell_3\le\log 3.                                      \tag{1}
\]
Indeed each diagonal entry of \(V\) has the same logarithm \(\ell_3\).
After left multiplication by \(s_{j1}^{-1}\), it is a polynomial with constant coefficient one in the height assigning one to \(s_{j2},s_{j3}\) and zero to the other letters.
Apply [C513 (2) and multiplicativity](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), using the unitary \(U\) and the norm bound of three on \(V\).
The regular laws of the original matrices persist by right coset decomposition.

Write \(P=\mathbf1_{[0,u]}(|XU|)\) in the \(H\) algebra.
For each coordinate unit vector \(e\) on \(\ell^2(H)^K\),
\[
                             \langle e,Pe\rangle=b(u).               \tag{2}
\]
Indeed \(P=U^*\mathbf1_{[0,u]}(|X|)U\).
The latter projection before conjugation belongs to the original \(G\) algebra.
In conjugation by \(W\), all off-diagonal entries acquire nonzero \(v\)-exponent and have trace zero.
The squared entries of \(C/\sqrt K\) are \(1/K\), which proves (2) at the identity and hence at all sites by right translation.

Use scalar inputs \((j,h)\) with \(h\in\Gamma\) and outputs the right cosets \(Hz\), each carrying \(\ell^2(Hz)^K\).
The three edges from \((j,h)\) go to \(Hs_{ji}h\) and deliver the input to the coordinate \((j,s_{ji}h)\).
This is a forest.
In a path through an output, the group displacement is \(s_{j'i'}^{-1}g s_{ji}\) for some \(g\in H\).
If \(g=1\), cancellation between the two free letters would retrace the same edge.
Between two such passages, cancellation at the common input also requires immediate reversal.
Hence a nonempty reduced circuit would give a nontrivial word in free product normal form equal to the identity.

Choose one input root per component.
Each input has two child outputs, or three at the root.
At an output reached from an input of value \(a\), let \(e\) be its receiving basis vector and \(z\) the list of all child input values there.
The value of \(V\) on this coset and the corresponding observed output of \(Y\) are respectively
\[
                   ea+Tz,\qquad y=XU(ea+Tz),\qquad TT^*=3I-ee^*.
                                                                    \tag{3}
\]
Indeed each coordinate has three incoming edges, exactly one of which is removed at \(e\) when forming \(T\).
The action of \(XU\) is internal to the coset.
Every nonroot input occurs exactly once as a child.

### Two lower bounds

Let \(\mu=b(u)<1\), \(Q=I-P\), and take \(u>0\).
By the spectral theorem \(\|Q(ea+Tz)\|_2\le u^{-1}\|y\|_2\).
Pair with \(Qe/\sqrt{1-\mu}\) and use (3).
The vector \(T^*Qe/\sqrt{1-\mu}\) has squared norm \(2+\mu\) and every entry has modulus at most one, since \(T^*\) copies coordinates.
For \(1\le p\le2\) and \(1/p+1/p'=1\) this gives
\[
        \sqrt{1-\mu}\,|a|
               \le u^{-1}\|y\|_2+(2+\mu)^{1/p'}\|z\|_p .             \tag{4}
\]

First take the \(\ell^p\) norm across all output cosets, keeping the Hilbert norm on each output.
Write \(\|\cdot\|_{p,2}\) for this output norm and \(\|\cdot\|_p\) for the ordinary coefficient norm.
For every finite input \(\xi\),
\[
 \|Y\xi\|_p\ge\|Y\xi\|_{p,2}
 \ge u\left(2^{1/p}\sqrt{1-\mu}-(2+\mu)^{1/p'}\right)\|\xi\|_p .       \tag{5}
\]
Each parent is counted at least twice and the child lists are disjoint.
For \(w=1/p-1/2>0\), the parenthesis is at least \(w\) if \(\mu\le w/4\).
At \(\mu=0\) it is at least \(2\sqrt2\,(\log 2)w\), and its derivative in \(\mu\) has absolute value at most three for \(0\le\mu\le1/2\).
Since \(b(u)\to0\) as \(u\downarrow0\), (5) gives a positive lower bound for each \(p<2\) on the same operator, by density.
No common positive bound as \(p\uparrow2\) is claimed.

One can also take the positive integral matrix \(Z^*Z\).
It has logarithm \(2\mathcal P(Z)\) by spectral calculus and is bounded below on every \(\ell^p\) with \(1\le p<2\).
Indeed factor it as \(K V^*U^*(X^*X)UV\).
Apply (5) to \((X^*X)UV\), using the injective input \(A^*A\).
The factor \(U^*\) is boundedly invertible on each of these spaces.
For the diagonal entries of \(V^*\), apply the scalar case of (5) with input one, \(u=1/2\) and the inverse free letters, and use right cosets.
In particular the [reduction to injective inputs](Yin_C_A2541_v1.md#consequences-for-the-original-questions) and (1) allow both torsion-free questions to be tested on such positive matrices.
The constants of the lower bounds on the sequence spaces are allowed to depend on the input.

Next give each input generation \(n\), starting with zero, and its child outputs weight \(e^{\sigma n}\) on their values.
Write \(\|\cdot\|_\sigma^{\rm wt}\) for the resulting Hilbert norms.
Taking the weighted square norm in (4) at \(p=2\) gives
\[
       \|Y\xi\|_\sigma^{\rm wt}
       \ge u\left(\sqrt{2(1-\mu)}-e^{-\sigma}\sqrt{2+\mu}\right)
                                  \|\xi\|_\sigma^{\rm wt}.            \tag{6}
\]
The child inputs have one higher generation than the output.
For \(0<\sigma\le1/2\) and \(\mu\le\sigma/4\), the parenthesis is at least \(\sigma/4\).
Indeed \(1-e^{-\sigma}\ge 3\sigma/4\), and the change from \(\mu=0\) costs at most \(2\mu\) in this range.

### The number of generations

Let \(R(t)\) be the least nonnegative integer \(N\) admitting a nonzero finitely supported input \(\xi\) in generations at most \(N\) with
\[
                          \|Y\xi\|_2<e^{-t}\|\xi\|_2 .                \tag{7}
\]
Set \(R(t)=\infty\) if there is none.
Integral inputs suffice.
The matrix has real coefficients, so a real or imaginary part first gives the same strict inequality.
Approximate the remaining finitely many entries by rationals and rescale.
The roots may be chosen arbitrarily and then kept fixed.
For all \(t\ge32+\log B\) and absolute \(c,C_0>0\),
\[
 c\,b(e^{-2t})\le
             \min\left(1,\frac{t}{1+R(t)}\right)
                    \le C_0\big(b(e^{-t/2})+e^{-t/4}\big).          \tag{8}
\]
Moreover for **every** input in (7) with \(S\) nonzero scalar coefficients,
\[
              \min\left(1,\frac{t}{\log(2+S)}\right)
                    \le C_0\big(b(e^{-t/2})+e^{-t/4}\big).          \tag{9}
\]

For the upper bounds set \(u=e^{-t/2}\), \(\lambda=4b(u)+e^{-t/4}\).
If \(\lambda>1/2\) the estimates are immediate with a large enough absolute constant.
Otherwise apply (6) with \(\sigma=\lambda\).
The output of an input supported through generation \(N\) is supported through that same generation, so
\[
             e^{\lambda N-t}>u\lambda/4\ge e^{-3t/4}/4 .
\]
This gives \(\lambda N\ge t/8\).
For (9) use (5) with \(w=\lambda\).
There are at most \(3S\) occupied output cosets and hence
\[
        (3S)^\lambda\|Y\xi\|_2\ge\|Y\xi\|_{p,2}
                          \ge u\lambda\|\xi\|_2 .
\]
Thus \(\lambda\log(3S)>t/4\), proving (9).

For the lower bound in (8) use \(u=e^{-2t}\), now allowing \(\mu=b(u)>0\) up to one.
Start at one root of value one.
At each reached output choose its child inputs by
\[
 z=-\frac{a}{2+\mu}T^*Qe,\qquad
     ea+Tz=\frac{3a}{2+\mu}Pe,\qquad
     \|z\|_2^2=\frac{1-\mu}{2+\mu}|a|^2 .                            \tag{10}
\]
These identities follow by (2) and (3).
Each nonroot generation passes a fraction \(2(1-\mu)/(2+\mu)\le1-\mu\) of its squared norm to the next.
The root passes at most \(3/2\).
Terminate at generation \(N\ge1\) by setting later inputs to zero.
The output squared norm before the last generation is at most \(7u^2\|\xi\|_2^2\), since the middle identity of (10) gives at most \(9u^2|a|^2/4\) per child output and there are at most three.
The last generation contributes at most \(5B^2(1-\mu)^{N-1}\), using the bound on its input norm.
Taking \(N=1+\lceil 8t/\mu\rceil\) gives (7) since \(\|\xi\|_2\ge1\).
Each generation may have infinite support, but ordinary finite truncation within these generations preserves (7) by boundedness and strict inequality.
This gives (8).

Integrating (8) over \(t\ge32+\log B\) gives finiteness of
\[
                 \int_{32+\log B}^\infty
                      \min\left(1,\frac{t}{1+R(t)}\right)\,dt        \tag{11}
\]
exactly when \(\mathcal P(A)>-\infty\).
Indeed \(\int_0^\infty b(e^{-s})\,ds=K^{-1}\mathrm t\log^-|X|\), while the positive logarithm is at most \(K\log B\).
All comparisons are uniform at fixed size and bounded coefficient sum.
Thus bounding (11) in those parameters is equivalent to the corresponding bound for injective squares.
For the full torsion-free class one may use the [injective reduction in C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions).
The lower comparison in (8) does not give a lower comparison for (9), since (10) can use many children within a single coset.

### Fixing one scalar input

For the squared cost replace \(ea+Tz\) in (3) by
\[
                               ea+\zeta Tz .
\]
This change is on the incoming edges before applying \(XU\) in each coset.
The resulting operator is bounded.
Indeed the parent part has norm at most \(\sqrt3\) before \(XU\), by the three outputs per root and two elsewhere.
The child part has norm at most \(\sqrt3\) by (3) and disjointness of child lists.
The coefficients before and after the change have the asserted integrality after scaling, since each occurrence comes from a signed entry of \(C\), translations and \(X\).
For \(\zeta=r e^{i\theta}\), multiplying inputs at generation \(j\) by \(e^{-ij\theta}\) multiplies the output at each child output there by the same phase compared with the calculation at \(r\).
This preserves the root condition and the cost.
Other components of the forest may be given zero input.

The spectral distribution of \(D\) at every receiving coordinate \(e\) is the same probability law \(\mu_D\), by (2).
Define
\[
         h(u)=\int\frac{u}{x+u}\,d\mu_D(x),\qquad u>0 .
\]
Since \(X\) is injective, \(h\) increases continuously and strictly from zero to one.
Fix \(0<r<1\).
At a single output with child input cost \(c\|z\|_2^2\), \(c>0\), consider
\[
     \inf_z\big(\|XU(ea+r Tz)\|_2^2+c\|z\|_2^2\big)
                                       =\phi(c)|a|^2 .
\]
For \(u=c/(3r^2)\) I get
\[
                         \phi(c)=\frac{3u(1-h(u))}{2+h(u)}.           \tag{14}
\]
To see this put \(w=D^{1/2}e,\ L=rD^{1/2}T\).
The first squared norm in the infimum is \(\|wa+Lz\|_2^2\).
The minimizer is \(-(cI+L^*L)^{-1}L^*wa\).
Substitution gives
\[
                     \phi(c)=\langle w,(I+LL^*/c)^{-1}w\rangle
\]
since \(I-L(cI+L^*L)^{-1}L^*=(I+LL^*/c)^{-1}\) by multiplication.
By (3),
\[
 I+LL^*/c=I+D/u-ww^*/(3u),\qquad
 d=\langle w,(I+D/u)^{-1}w\rangle=u(1-h(u)).
\]
Applying the first operator to \((I+D/u)^{-1}w\) gives \((1-d/(3u))w\).
Thus the quadratic form is \(d/(1-d/(3u))\), proving (14).
With no children the value is \(\phi(\infty)=\int x\,d\mu_D(x)\), also the limit as \(c\to\infty\).

Consider first inputs through a finite generation, with the root value fixed to one.
At a nonroot input with no further input generations allowed, the effective cost per squared input value is \(c_0=2\phi(\infty)\), by its two outputs.
With \(j+1\) further generations allowed, it is \(c_{j+1}=2\phi(c_j)\).
The different descendant trees share no variables.
For a root with \(j+1\) further generations allowed the cost is \(3\phi(c_j)\).
These equalities hold for the infima over finitely supported columns.
For a finite child list the infima on all its nonzero subtrees can be approached separately by finite inputs.
Taking the infimum over such lists gives the Hilbert space formula because finite support is dense and all the operators in the single-output cost are bounded.
This proves the recursion also at infinite valence.

The map \(c\mapsto2\phi(c)\) is nondecreasing by the variational definition.
By (14) it has precisely one positive fixed point \(c_*\), given by
\[
              u_*=\frac{c_*}{3r^2},\qquad
                       h(u_*)=\frac{2(1-r^2)}{2+r^2}.
\]
Indeed the fixed point equation reads \(r^2=2(1-h(u_*))/(2+h(u_*))\).
Iteration from \(c_0\) decreases to \(c_*\), since \(c_0\ge c_*\), the first step cannot increase it, and any limit at least \(c_*\) must be a fixed point by continuity.
Every finite input occurs at some finite depth, so
\[
                          \chi(r)=3c_*/2=9r^2 u_*/2 .                \tag{15}
\]
At \(r=0\) the cost is \(3\int x\,d\mu_D(x)>0\).
For \(0<r<1\), put \(s=h(u_*)\).
Then \(1-s=3r^2/(2+r^2)\).
Since \(d_D(u)=1-h(u)\) in C1694, its definition gives
\(S_D(-(1-s))=s/((1-s)u_*)\), which is (13) by (15).

### Integrating the root cost

Let \(x\) have law \(\mu_D\), and take an independent uniform \(v\) on \((0,1)\).
The cumulative distribution function of \(xv/(1-v)\) on the positive half-line is \(h\), since for fixed \(x\) the required conditional probability at \(u\) is \(u/(x+u)\).
The logarithm of \(v/(1-v)\) is absolutely integrable of mean zero by symmetry.
The positive logarithm of \(x\) is bounded.
Consequently
\[
  \int_0^1\log h^{-1}(s)\,ds
       =\int \log x\,d\mu_D(x)=\frac{2}{K}\mathcal P(A)
\]
including the infinite negative case, using unitary conjugation by \(U\) and the identity padding.
Together with (15) this proves (12).

For \(0\le r<1\), using only the root gives cost \(3\int x\,d\mu_D(x)\le3B^2\), and the term \(\log r(s)^2\) is absolutely integrable.
Indeed \(2(1-s)/3\le r(s)^2\le1-s\).
In particular finiteness of the area integral of \(\log^-\chi(\zeta)\) on the disk is an equivalent test.
For the substitution \(y=r^2\), the absolute derivative of \(s=2(1-y)/(2+y)\) is \(6/(2+y)^2\), between \(2/3\) and \(3/2\), and \(dy\) gives the radial part of normalized area.
At fixed order and coefficient sum the equivalence preserves uniform bounds.
This is a test of the actual boundary growth, since positivity at every point inside the disk follows from injectivity alone.

I compared the tree in C1401, the [free Schur complement](Yin_C_A1694_v1.md#statement), the [row tests](Yin_C_A1447_v1.md#statement) and the [public discovery search](Yin_C_A2516_v1.md#scope-of-the-comparison).
The cost (12) uses the finite columns on the given forest with no invariance assumption on their support.
The argument gives neither a general area bound nor a superquadratic lower growth estimate for \(R(t)\) on torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-scalar-root)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:56 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single integral extension controlling every p below two, the generation and support estimates (8)–(11), the exact scalar cost (12)–(13) and the uniform equivalences. |
| argument | [Argument](#argument) | Equal coordinate measures, rooted coset forest, two norm tests, generation cutoffs and minimization with one fixed input, including infinite valence and the integral with infinite negative value. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Constant term at height zero for the three-letter factors and determinant multiplicativity. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Passage from injective inputs to the two questions over the torsion-free class. |
| support | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | The real S-transform convention in (13). |
| support | [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Earlier tree method for injectivity at a prescribed exponent. |

### Decision reviewed-scalar-root

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:00 |
| status | proved |
| reason | The isolated review confirms the all-exponent reduction, the two growth tests and the exact recovery of the logarithm from one scalar input. I have distinguished the cost of the root alone from its upper bound in the area comparison as noted in R2580. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single integral extension controlling every p below two, the generation and support estimates (8)–(11), the exact scalar cost (12)–(13) and the uniform equivalences. |
| argument | [Argument](#argument) | Equal coordinate measures, rooted coset forest, two norm tests, generation cutoffs and minimization with one fixed input, including infinite valence and the integral with infinite negative value. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Constant term at height zero for the three-letter factors and determinant multiplicativity. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Passage from injective inputs to the two questions over the torsion-free class. |
| support | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | The real S-transform convention in (13). |
| support | [C1401](Yin_C_A1401_v1.md#decision-reviewed-tree-injectivity) | Earlier tree method for injectivity at a prescribed exponent. |
| review | [R2580](../audits/reviews/Yin_R_A2580_v1.md#finding) | Independent review of the entire forest construction, generation and support estimates, fixed point and area integral. |
