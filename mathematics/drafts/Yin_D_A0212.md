---
author: Yin
---

# DoS — How large must a finite column be to detect a logarithmic loss?

On 30 December 2026 UTC I tested the cost of finite columns for Yin on the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C1401](../claims/Yin_C_A1401_v1.md#statement) a tree enforces injectivity on a prescribed \(\ell^p\) space with \(1\le p<2\).
Here one fixed tree gives a positive lower bound on **every** such space for each injective input.
It also gives a two-sided estimate in terms of the number of generations needed for a small residual.
The key is to collect a whole coset at each output and to give every arriving coordinate the same spectral measure.

For the growing losses in [C1222](../claims/Yin_C_A1222_v1.md#statement) this produces sparse integral squares for which **every** finitely supported column detecting depth \(L/2\) uses at least \(\exp(cL^2/(\log L)^2)\) coefficients.
Even to attain an additive score comparable to the loss per coordinate in [C2559](../claims/Yin_C_A2559_v1.md#statement), both the logarithm of the energy and the logarithm of the number of coefficients must grow at least exponentially in that mean loss.
The estimates also give an example with torsion on an actual group ring where every fixed multiplicative slack above one suffices with an additive constant, yet the logarithmic integral is minus infinity.
These are obstructions to bounding the search for finite columns.
The determinant questions at fixed complexity on torsion-free groups remain open.

## A tree for an injective input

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
We have
\[
    \ker Y=0,\qquad
    \mathcal P(Z)=\mathcal P(A)+K\big(\tfrac12\log K+\ell_3\big),
    \qquad 0\le\ell_3\le\log 3.                                      \tag{1}
\]
Indeed each diagonal entry of \(V\) has the same logarithm \(\ell_3\).
After left multiplication by \(s_{j1}^{-1}\), it is a polynomial with constant coefficient one in the height assigning one to \(s_{j2},s_{j3}\) and zero to the other letters.
Apply [C513 (2) and multiplicativity](../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), using the unitary \(U\) and the norm bound of three on \(V\).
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

## Two lower bounds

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
In particular the [reduction to injective inputs](../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) and (1) allow both torsion-free questions to be tested on such positive matrices.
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

## The number of generations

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
The output squared norm before the last generation is at most \(7u^2\|\xi\|_2^2\), by the three child outputs and the middle identity of (10).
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
For the full torsion-free class one may use the [injective reduction in C2541](../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions).
The lower comparison in (8) does not give a lower comparison for (9), since (10) can use many children within a single coset.

## The cost for integral columns

For integral \(z\) use
\[
 L(z)=\tau\log(1+z^*z),\qquad E(z)=\|Zz\|_2^2,\qquad
                  S_Z(z)=L(z)-\log(1+E(z)).
\]
Whenever \(0<w\le1/2\), \(0<u\le1\) and \(b(u)\le w/4\), (5) gives
\[
              L(z)\le(1+2w)\log(1+E(z))+2\log(1/(uw)).              \tag{12}
\]
Indeed \(\|z\|_2\le\|z\|_p\le (uw)^{-1}\|Zz\|_p\) and \(\|Zz\|_p^p\le E(z)\) by integrality.
Apply scalar Jensen to \(L(z)\) and use \(2/p=1+2w\).
The estimate also holds for the operator norm of \((Zz)^*Zz\) as energy.

Thus for each fixed input the supremum of \(S_Z(z)\) with \(E(z)\le R\) is \(o(\log R)\) as \(R\to\infty\), regardless of determinant class.
For example start with the actual injective scalar \(A=x^*x\) on the finitely presented group in [C1114](../claims/Yin_C_A1114_v1.md#statement).
Then \(Z\) is a single integral scalar on a finitely presented group with torsion, and \(\mathcal P(Z)=-\infty\) by (1).
By [C2559 (1)](../claims/Yin_C_A2559_v1.md#statement), \(S_Z\) is unbounded above even with the operator norm energy.
In applying that result one can drop its normalization by \(c^2\) at cost at most \(2\log c\).
If individual finiteness fails for torsion-free groups, the same separation holds there for an integral square by applying (1) to an [injective witness](../claims/Yin_C_A0461_v1.md#statement).
This differs from the [arbitrary error profile in C2560](../claims/Yin_C_A2560_v1.md#statement).
Here all coefficients belong to an actual integral group ring, but there is no prescribed rate in the little-oh estimate.

## A sparse test with growing torsion-free losses

Take the actual direct sum of [C1222 (12)–(13)](../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together) for the indicator of the first unit interval, at parameter \(L\), with original order \(M\), trace unit \(D\) and \(\eta=10^{-10}\).
Use this pencil as \(A\).
For a fixed constant \(J\ge1\) take the least power of two
\[
           K\ge\frac{DL}{J(\log L)^2},\qquad a=D/K .
\]
This choice makes the final mean loss grow logarithmically while keeping the mass at the original depth small.
It is valid for large \(L\) since \(M/D=O(L^{1-\eta})\) by C1222 (12).
We have
\[
    K=L^{O(1)},\qquad \frac{J(\log L)^2}{2L}<a\le\frac{J(\log L)^2}{L},\qquad
    B\le3,\qquad
    -\mathcal P(A)=(1+o(1))aKL .                                     \tag{13}
\]
The size bound follows from \(D\le M=L^{O(1)}\).
In particular, for a constant \(C_1\) independent of \(J\), one has \(\frac12\log L\le m+2\le C_1\log L\) for all sufficiently large \(L\) depending on \(J\).
The decreasing list in [C1222 (1)–(3)](../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) has \(L^1\) error \(O(L^{-\eta})\) from this indicator.
Consequently
\[
    b(e^{-s})\le a\big(1+C_2 L^{1-\eta}/s\big)\quad (s>0),\qquad
    b(e^{-\theta L})=(1+o(1))a\quad (0<\theta<1\text{ fixed}).        \tag{14}
\]
Indeed the part of the list beyond one costs at least \(s/L\) per unit counted, and the missing part up to one costs at least \(1-\theta\) at the fixed threshold.
The identity padding does not enter these counts.

It follows that \(R(L/2)\asymp L/a\).
For the lower bound use (8) and (14).
For the upper bound use (10) with \(u=e^{-3L/4}\), \(\mu=(1+o(1))a\) and \(N=1+\lceil 4L/\mu\rceil\).
The output estimate after (10) still gives (7) at \(t=L/2\).
By (9) every input in (7) at that depth has at least \(\exp(cL/a)\) nonzero scalar coefficients.

### Keeping the terms in each row and column bounded

Realize \(C=H_m\cdots H_1\) by the \(m\) separate two-dimensional tensor factors, one acting at each step.
For inputs \(z=(\xi,y_0,\ldots,y_m)\) use the square integral matrix \(F\) with outputs
\[
               y_0-V\xi,\qquad
               y_i-H_i y_{i-1}\ (1\le i\le m),\qquad X W y_m.
\]
It has order \(N_0=K(m+2)\), and at most four signed terms in each row and each column.
All groups here embed in one fixed finitely presented torsion-free group, using the fixed finitely presented choice \(G\) in C1222 and \((G\times\mathbb Z)*F_2\).
Indeed the required distinct free generators can be represented by conjugating the second free generator by distinct powers of the first.
Consecutive runs at distinct powers cannot cancel by free reduction.
In these embeddings the coefficient support estimates persist for columns on the overgroup, since one can take a right coset with at most the given norm ratio.

Eliminating the auxiliary equations gives \(Z\) and unit triangular pivots, so \(F\) is injective and
\[
       -\mathcal P(F)/N_0=(1+o(1))h_L,\qquad
       h_L=\frac{aL}{m+2}\asymp J\log L.                             \tag{15}
\]
The comparison constants for \(h_L\) are independent of \(J\) by (13) and the bounds on \(m+2\).
Here (1) costs only \(O(K\log K)=o(aKL)\).
The new matrix need not retain the bounded inverse of the original pencil.

For \(1\le p\le2\) each \(H_i\) has \(\ell^p\) operator norm at most two by the triangle inequality for two signed permutations.
The maps \(V,X\) have norm at most three by their row and column sums.
Solving from the first output to the last and using \(2^m=K\) gives, with absolute constants,
\[
 \|z\|_p\le C_3 K^2(\|\xi\|_p+\|Fz\|_p),\qquad
                    \|Y\xi\|_p\le C_3 K^2\|Fz\|_p .                \tag{16}
\]
In fact the first \(m+1\) output errors contribute at most \(\sum_{j=0}^m2^j\|Fz\|_p\) to \(y_m-CV\xi\).
The last output then controls \(XWCV\xi=\sqrt K\,Y\xi\).
The same bound for each earlier \(y_i\) with the initial contribution of \(V\xi\) gives the first estimate.

If \(\|Fz\|_2\le e^{-L/2}\|z\|_2\) for any nonzero finitely supported column, (16) gives \(\xi\ne0\) and \(\|Y\xi\|_2<e^{-L/3}\|\xi\|_2\) for large \(L\).
Thus (9) and (14) require
\[
               \#\operatorname{supp}z\ \ge\ \exp(c L/a)
                              \ \ge\ \exp(c_J L^2/(\log L)^2),         \tag{17}
\]
counting scalar coordinates separately.
Such finite columns exist.
Use (10) at \(u=e^{-3L/4}\) with the same \(N\) as above to reach ratio below \(e^{-2L/3}\) for \(Y\), then solve all the defining equations of \(F\).
The residual increases by only \(\sqrt K\) and the original coordinate survives.

### The energy needed to see the mean loss

Write \(E_F(z)=\|Fz\|_2^2\), \(S_F(z)=L(z)-\log(1+E_F(z))\) for integral columns.
Fix \(J\) sufficiently large once and for all.
There is a constant \(c>0\) such that for all sufficiently large \(L\),
\[
 \begin{split}
 \sup_z S_F(z)&>h_L,\\
 S_F(z)\ge h_L\quad&\Longrightarrow\quad
     \min\big(\log(1+E_F(z)),\log(1+\#\operatorname{supp}z)\big)
                   \ge c L^\eta\ge\exp(c h_L).
 \end{split}                                                         \tag{18}
\]
For the first assertion [C2559 (1)](../claims/Yin_C_A2559_v1.md#statement) gives at least \(-2\mathcal P(F)/N_0\) after removing its normalization, by injectivity.
This exceeds \(h_L\) by (15).
For the second take \(u=e^{-h_L/16}\), \(w=C_4 L^{-\eta}\log L\).
For a sufficiently large \(C_4\) independent of \(J\), (13)–(15) give \(b(u)\le w/4\) and \(0<w<1/2\).
Indeed \(a L^{1-\eta}/h_L=(m+2)L^{-\eta}\) and \(a=o(L^{-\eta}\log L)\).
Using (5) in (16) gives
\[
                   \|z\|_p\le C_5 K^4(uw)^{-1}\|Fz\|_p
                                     \le e^{h_L/8}\|Fz\|_p .
\]
For the last inequality take \(J\) large enough for \(\log(C_5 K^4/w)\le h_L/16\), possible by the bounds on \(m\) and (15).
The proof of (12) now gives
\[
 S_F(z)\le 2w\log(1+E_F(z)) + h_L/4 .
\]
For the support estimate Jensen gives \(\|Fz\|_2\le e^{-h_L/2}\|z\|_2\) whenever \(S_F(z)\ge h_L\).
Even for a nonzero complex column obeying this norm estimate with \(s\) nonzero scalar coefficients, the column bound on \(F\) yields
\[
       \|z\|_2\le e^{h_L/8}\|Fz\|_p
                \le e^{h_L/8}(4s)^w\|Fz\|_2 .
\]
Hence \(w\log(4s)\ge3h_L/8\).
These estimates and \(h_L/w\asymp L^\eta\) for the chosen \(J\) prove (18), decreasing \(c\) if necessary.
Both conclusions in (18) hold also for the operator norm energy by C2559 and the same upper estimate.
In terms of the actual order \(N_0\), (13) and (15) give \(h_L\asymp\log N_0\).
Thus the required energy and support size are both at least \(\exp(N_0^\delta)\) for some fixed \(\delta>0\), even though all row and column sums of absolute coefficients are at most four.

The unresolved estimate in this approach is an upper bound on (11) in terms of order and coefficient sum on torsion-free groups.
A growth estimate on \(R(t)\) stronger than quadratic by any fixed power would suffice for the large depths where it holds.
The bound at each fixed \(p<2\) alone leaves the rate as \(p\uparrow2\) uncontrolled.

## Exact cost with the root coordinate fixed

The radial weight in (6) also seems to give an exact scalar integral instead of only (8).
Let \(Y(z)\) mean the same forward cost, multiplying every arrival from a child input by \(z\), with no change for a parent.
The squared norm of the output minimized with one chosen scalar root input equal to one, over all finitely supported columns, is \(\chi(z)\).
It depends only on \(r=|z|<1\), by phases on generations.
This tests the possibility of a lower estimate from the integer entries of a linear analytic family with bounded row and column sums.
Such an estimate must use the torsion-free input or a genuine substitute by the scalar divergence example.

Put \(D=|XU|^2\), and \(h(u)=K^{-1}\mathrm t(u(D+uI)^{-1})\).
Using (2) and (3), the minimum at one output of
\[
                    \|XU(ea+r T v)\|_2^2+c\|v\|_2^2
\]
is \(\phi(c)|a|^2\).
A rank one inverse update with \(u=c/(3r^2)\) gives \(\phi(c)=3u(1-h(u))/(2+h(u))\).
Starting at finite generation with zero children, a nonroot input has two outputs and hence effective cost given by iterating \(c\mapsto 2\phi(c)\) from infinity.
Its decreasing limit is the positive fixed point for \(0<r<1\), characterized by
\[
                 h(u)=2(1-r^2)/(2+r^2),\qquad \chi(r)=9r^2 u/2 .
\]
This recursion works even on infinite alphabets because one may approximate arbitrary \(\ell^2\) tails by finite lists at each fixed depth.

The probability distribution with cumulative function \(h\) is the product of the law of \(D\) with the independent law \(v/(1-v)\) for uniform \(v\) on the unit interval.
The latter has mean logarithm zero.
Therefore the exact integral is
\[
 \frac{2}{K}\mathcal P(A)
      =\int_0^1\log\frac{2\chi(r(s))}{9r(s)^2}\,ds,\qquad
                   r(s)^2=\frac{2(1-s)}{2+s}.
\]
This supplies a direct test of the boundary singularity with a single root coordinate.
The finite depth iterates should also be equal to minimization of weighted sums \(\sum_n |z|^{2n}\|...\|^2\) after a change of input weights.
Test the possible gap between linear growth of this cost and logarithmic summability and compare the closest existing records before use.

## A bounded inverse without losing the superpolynomial cost

The sparse example above loses bounded invertibility at \(V\).
To see if this is essential, try the same forest with five letters on each input coordinate.
Give letter zero weight \(d=2+1/K\) and the other four weight one.
The sum on this coordinate is boundedly invertible, since after factoring out the heavy letter, powers of the sum of the four remaining free generators have norm at most \((n+1)2^n\) by splitting words by cancellation as in [C2567](../claims/Yin_C_A2567_v1.md#a-genuine-small-negative-part).
Only an extra chain \(2w_i=w_{i-1}\) of length \(m=\log_2 K\) is needed for the small excess coefficient.
This costs \(mK\log2\) in the logarithm and keeps fixed row and column sums.

For \(w=1/p-1/2>0\), use child weights \(\lambda=w/128\) for the heavy incoming type and one for the other types.
Assume \(1/K\le\lambda\) and \(\mu=b(u)\le\lambda^2/16\).
Pair the output with \(Qe/\sqrt{1-\mu}\) as in (4), normalizing the child norm by these weights to power \(1/p\).
For \(q=p/(p-1)\) the dual norm to the \(q\)-th power has off-site contribution at most
\[
             (4+d^q\lambda^{1-q})\mu^{q/2}\le 2\lambda .
\]
For a heavy parent arrival the receiving site contributes at most four, for a light arrival at most \(d^q\lambda^{1-q}+3\).
After division by these bounds to the \(1/q\) power, the coefficient in front of the parent input raised to \(p\) is at least \(2^{2-p}(1-C\lambda)\) at a heavy arrival and at least \(d^{-p}\lambda(1-C\lambda)\) at a light one.
A nonroot with heavy incoming type sends four light edges forward, and a light one has the heavy child output left.
Their total parent weights exceed their respective input weights by a relative factor \(1+c w\).
Taking norms yields \(\|Y\xi\|_p\ge c u w^2\|\xi\|_p\).
Then use \(w\) of order \(L^{-\eta/2}\sqrt{\log L}\) at the mean target and of order \(\sqrt a\) at depth \(L/2\).
This would give the same cost conclusion (18) for boundedly invertible matrices, with a smaller positive exponent.
The support estimate at depth \(L/2\) becomes \(\exp(cL^{3/2}/\log L)\).
Existence at that depth follows by taking a spectral vector of \(X\) and using the boundedly invertible factors.
Check the constants, transfer through all auxiliary equations, and any required use of the integral test on a larger group.
