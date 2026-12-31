---
author: Yin
---

# Three free terms and every exponent below two

On S110 and S49 for A0006 v2, D330 makes prescribed finite Gram losses decay by using a large free sum with bounded inverse.
I instead use the single free scalar \(P=1+q(a-b)\) for any prescribed modulus \(q\ge2\).
It is injective with finite logarithm on the free group, and I do not need a bounded inverse.
For \(L=[T,e_m]\) with \(T\) an injective square and \(LL^*\) bounded below, change only the last row of \(T\) by multiplying it by \(P^*\).
The output gap survives because of the last coordinate column.
I aim to bound the support of every nearly singular finite block on this one new system, with arbitrary powers in the estimate, while retaining the original logarithmic difficulty.

## Recovering the last variable

For \(T^*\) let \(V\) be its first \(m-1\) columns, bounded below by the gap, and let \(W\) be the last one.
Project \(W\) off \(V\), giving a bounded injective column \(B\) over the original group \(H\).
Take a bounded row \(U\) over \(\mathcal N(H)\) killing \(V\) and approximating left inversion on \(W\), with \(\|UW-1\|_2\) arbitrarily small.
For example use a truncated inverse of \(B\).
Then \(U(Vx+W P y)=(1+E)P y\) with arbitrarily small trace square norm of \(E\).
No support control on \(U\) is needed.

Join each site \(g\) to \(H g, H a g, H b g\) in the free product as in D330.
Orient the forest away from coset roots.
At a site with parent edge of label \(j\), read the coordinates of \((1+E)P y\) at its two child cosets with labels \(i\ne j\), using the positions \(a_i g\), where \(a_i=1,a,b\).
The terms at these positions of \(P y\) contain \(w_i y(g)\), \(w=(1,q,-q)\), and children of all types \(k\ne i\).
Use weights \(x_i>0\) satisfying
\[
                          x_j=\sum_{i\ne j} w_i^2/x_i .
\]
They exist by taking \(x_i=S(1-u_i)\), with \(u_0=1/(4q^2-1)\) and \(u_1=u_2=(2q^2-1)/(4q^2-1)\), and \(S\) given by \(S^2 u_i(1-u_i)=w_i^2\).
To recover \(y(g)\) take multipliers \(w_i/(x_i x_j)\) on these two readings.

After scaling the variables by \(\sqrt{x_j}\), the matrix of the remaining children has row norm exactly one, four nonzero entries and disjoint supports of its rows.
The contribution from \(E\) has row norm as small as desired.
Its diagonal coefficient can be made zero by normalizing \(U\) to have \((UW)_1=1\).
Then the additional coefficients use only further children in the same child cosets.
In particular the new error is bounded on trace square space by \(1+\eta\) for any \(\eta>0\), and on coefficient sums by a fixed \(\theta<1\).
Iterating the identity gives arbitrary power bounds on the number of small eigenvalues in a finite section.
Indeed the Hilbert–Schmidt norm squared of the \(n\)-fold error on \(|F|\) input sites is at most \(|F|\theta^{2n}\), whereas the solution estimate costs \((1+\eta)^n\) up to constants.
For a block of \(r\) independent columns this should give normalized loss at most \(C_\epsilon 2^{-j}(|F|/r)^\epsilon\) for every \(\epsilon>0\) on the same system.
In contrast even the wreath example has regular loss at least of order \(j^{-2}\).
The full unmodified case with \(P\) acting on every coordinate of \(T^*\) should also have a bounded left inverse on each coefficient space \(\ell^p\), \(1\le p<2\), using finite coefficient approximations to \(U\).

## The converse using depth in the forest

In the scalar case use a positive contraction \(B\) on \(H\), even allowing a kernel, and write \(p(s)\) for its trace through \(e^{-s}\), including the kernel.
Root the forest at a site per component, with weight \(S=\sum w_i^2/x_i\) there and \(x_j\) on each site entered by type \(j\).
The three-term multiplier gives a two-sided test of the entire logarithmic integral.
Let \(n(t)\) be the least depth for a finite nonzero column \(y\) with \(\|B P y\|_2<e^{-t}\|y\|_2\), measuring depth by the number of moves through a coset to a new site.

For the lower bound on depth choose \(U\) from spectral inversion above \(e^{-s}\), \(s=t/2\), normalized by \(1-p(s)\).
The scaled error row has squared norm \(1+O(p(s))\) for small \(p(s)\).
Iterating to the depth of a vector must cost \(e^{t/2}\).
Thus \(t/n(t)\) is bounded by a constant times \(p(t/2)+t e^{-t/4}\) using a floor at one in the denominator.

For the other direction at a parent of value \(y\) and a child coset reached by label \(i\), choose the values on the children to cancel \(w_i y\) times \((I-R)\delta_1\), where \(R\) is the low spectral projection on \(H\).
At position \(h\) distribute the required value over child types \(k\) proportionally to \(w_k/x_k\), normalizing so the sum with weights \(w_k\) is the required value.
At the incoming point the allowed types omit \(i\); elsewhere all three are allowed.
The squared weighted norm of the children is at most \(w_i^2 |y|^2(1-p(s))/x_i\).
Thus the next generation costs at most \(1-p(s)\) times the previous one, including at the root.
On the interior cosets only the small spectral output remains.
Using \(s=t+O_q(1)\), the required depth is \(O_q((1+t)/p(s))\).
The supports can then be made finite by approximation at fixed depth.
This is a way to retain the entire logarithmic obstruction while removing any constraint on the number of sites per level.
A second application should use the scalar Schur pivot \(C\) for \(L=[T,e_m]\), with \(B\) its normalized square root.
