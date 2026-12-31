---
author: Yin
---

# Small spectral mass from the least depth of a vector on a tree of cosets

For A0006 v2 on S49 and S110, a formula based on finite sets of coordinates must account for the difference between the size of the set and the number of independent columns tested on it.
We introduce a different quantity after adjoining free letters.
Each layer can have an arbitrary number of occupied sites.
The least number of layers needed to produce a prescribed small output detects the entire logarithmic loss.
We also estimate how many independent columns a fixed set of sites can supply.

## Statement

### A matrix of free translations

Take any discrete group \(H\) and a bounded matrix \(X\) over its group von Neumann algebra, with \(k\ge1\) columns, a positive finite number of rows and \(\|X\|\le1\).
Use left convolution, regular probability trace summed over matrix diagonals, denoted by \(\mathrm t\), and
\[
                        p(s)=\mathrm t\mathbf1_{[0,e^{-s}]}(|X|).
\]
Here zero is included.

Take an integer \(q\ge1\), let \(h\) be the least power of two at least \(k\), and set \(l=2kh\).
Use a sign matrix of order \(h\) with orthogonal columns, obtained from the matrix of order one with entry \(1\) by iterating
\[
                         V\longmapsto
                       \begin{pmatrix} V&V\\V&-V\end{pmatrix}.
\]
Take the diagonal signs from each row restricted to its first \(k\) entries, followed by each of the \(k\) cyclic coordinate shifts.
Use these \(kh\) signed permutations and their negatives as \(U_1,\ldots,U_l\).
Put \(U_0=I_k\), \(w_0=1,\ w_i=q\) for \(1\le i\le l\).
On
\[
                  G=H*\mathbb F(a_1,\ldots,a_l),\qquad a_0=1,
                  \qquad P=\sum_{i=0}^l w_i U_i a_i                   \tag{1}
\]
let \(X\) act by its subgroup inclusion, using the orthogonal sum on the right cosets of \(H\).
The integral matrix \(P\) has augmentation \(I_k\) and is congruent to it modulo \(q\).

Make a bipartite graph with sites \(g\in G\) and right cosets \(H u\).
Join \(g\) to \(H a_i g\) by an edge of type \(i\) for \(0\le i\le l\).
It is a tree.
Root it at the identity site, and call half the graph distance of a site from the root its depth.
This is the least number of moves \(g\mapsto a_j^{-1}b a_i g\) with \(b\in H\).
Let \(N(t)\) be the smallest integer \(n\ge0\) admitting a nonzero finitely supported column \(y\in\ell^2(G)^k\) on sites of depth at most \(n\) with
\[
                             \|XP y\|_2< e^{-t}\|y\|_2 .              \tag{2}
\]
Norms of columns here are Hilbert space norms.

### Bounds for depth and support

The minimum is finite, and with constants depending effectively only on \(k,q\) one has, for all sufficiently large \(t\),
\[
 \boxed{\quad
       c\, p(t+C)\ \le\ \min\{1,t/(1+N(t))\}\
                   \le C\big(p(t/2)+t e^{-t/4}\big),\qquad
                   N(t)\le C e^t .
       \quad}                                                         \tag{3}
\]
In particular finiteness of the integral of the middle quantity from one to infinity is equivalent to injectivity of \(X\) and finiteness of its negative logarithmic integral.
Bounds transfer with constants depending only on \(k,q\), allowing an additive constant.

Suppose \(p(t/2)\le c_0\) for a sufficiently small positive \(c_0=c_0(k,q)\) and \(t\) is sufficiently large.
If every nonzero vector in an ordinary complex subspace of dimension \(r\) on a finite set \(F\) of sites satisfies (2), then
\[
        r\ \le\ C k |F|\exp\!\left(
              -c\min\left\{e^{t/4},\frac{t}{p(t/2)}\right\}\right),    \tag{4}
\]
with the quotient read as infinity when its denominator is zero.
Thus for a **fixed injective** \(X\) the fraction \(r/(k|F|)\) decays faster than any prescribed exponential in \(t\), irrespective of how slowly \(p(t/2)\to0\).
The threshold for that last assertion may depend on \(X\).
The use of complex or real input vectors gives the same minimum when the matrix entries of the operator in the site basis are real, by separating real and imaginary parts.

## Argument

### The tree and its weights

Connectivity follows because the moves include left multiplication by elements of \(H\) and by each \(a_i^{\pm1}\).
Contract the edges of type zero.
These form disjoint stars.
In the contracted graph the edge \((i,g)\), \(i\ge1\), goes from \(H g\) to \(H a_i g\).
A closed trail of positive length would give a product of the letters \(a_i^{\pm1}\) interspersed with elements of \(H\), lying in \(H\).
Indeed each step changes the representative by an element of \(H\) on the left and then multiplies by the indicated letter.
By the normal form of the free product a reduction must start with two consecutive inverse letters separated by the identity of \(H\).
This retraces the very same edge, impossible for a trail.
A cycle before contraction would give such a trail since the contracted edges are a forest.
In particular each coset has one parent site.
At a site \(g\) other than the root let \(j\) denote the type used by its parent coset.
Its child cosets are \(H a_i g\) with \(i\ne j\).
At the root use all \(i\).
For a child coset reached by \(i\) the child sites there are
\[
                       a_b^{-1} v a_i g,\qquad v\in H,\quad
                       0\le b\le l,\quad (v,b)\ne(1,i).              \tag{5}
\]
Each has type \(b\) at its parent coset.
These lists are disjoint over all sites and all their child cosets.

Use positive weights
\[
          x_i=x\ (i\ge1),\qquad
          x^2=\frac{l(l-1)q^4}{lq^2-1},\qquad x_0=\frac{lq^2}{x},
          \qquad x_*=\sum_{i=0}^l\frac{w_i^2}{x_i}.
\]
They satisfy \(x_j=\sum_{i\ne j} w_i^2/x_i\), directly by substitution.
Put \(x(g)=x_j\) on a site entered by type \(j\), and \(x(g)=x_*\) at the root.
If \(I(g)\) is its set of child types, we thus have
\[
                        \sum_{i\in I(g)} w_i^2/x_i=x(g).             \tag{6}
\]
Let \(x_-=\min_i x_i\) and use the scaling \(S y(g)=\sqrt{x(g)}\,y(g)\).
In particular \(x_- I\le S^2\le x_* I\).

### Producing a small output

Let \(R=\mathbf1_{[0,e^{-s}]}(|X|)\) on \(H\), and \(R_1\) its numerical coefficient at the identity.
It is positive with ordinary trace \(p=p(s)\).
For a numerical matrix \(B\), summing the conjugates by the first \(kh\) signed permutations gives \(h\operatorname{Tr}(B)I\).
Indeed the diagonal signs cancel the off-diagonal entries by column orthogonality and the cyclic shifts sum all diagonal entries at every coordinate.
Deleting one term from the list with both signs still leaves at least one of each pair.
In particular
\[
             \sum_{i\in I(g)}\frac{w_i^2}{x_i}U_i^* R_1 U_i
                                    \ge (q^2h/x)p I .                 \tag{7}
\]

Start at the root with a unit vector.
Given \(y(g)\), in the child coset indexed by \(i\) use the coordinates \(v a_i g\), \(v\in H\).
The contribution of \(g\) to \(P y\) there is the vector \(z=w_i U_i y(g)\delta_1\).
We want the total on the coset to be \(Rz\).
At position \(v\) prescribe on the sites (5)
\[
 \begin{split}
       d_{i,v}&=\sum_{b:\,(v,b)\ne(1,i)} w_b^2/x_b,\\
       y(a_b^{-1} v a_i g)&=
        -\frac{w_b U_b^*}{x_b d_{i,v}}\,((I-R)z)(v).
 \end{split}                                                          \tag{8}
\]
The other contributions to \(P y\) then sum to \(-(I-R)z\) as required.
The squared weighted norm of these children on the coset is
\[
       \sum_v\frac{\|((I-R)z)(v)\|^2}{d_{i,v}}
          \le \frac{w_i^2}{x_i}
           \left(\|y(g)\|^2-\langle U_i y(g), R_1 U_i y(g)\rangle\right)
\]
since \(d_{i,1}=x_i\) and \(d_{i,v}=x_*\) elsewhere.
By (6) and (7), the squared weighted norm of a generation is at most \(1-\lambda p\) times the preceding one, with \(\lambda=q^2 h/(x x_*)\).
This factor is nonnegative by (6)–(7) and \(R_1\le I\).

Stop the procedure at depth \(n\), keeping the sites there but adding no further children.
On the interior cosets \(\|X Rz\|\le e^{-s}\|z\|\), while at the last outgoing cosets the norm is at most \(\|z\|\).
These estimates can be squared and added, since \(X\) preserves the coset spaces.
With \(W=\sum_i w_i^2\) we obtain
\[
                 \|XP y\|^2\le W e^{-2s}\|y\|^2+
                                 W(x_*/x_-)e^{-\lambda p n}.
\]
The constructed column is square summable, with norm at least one.
Take \(s=t+\log(4\sqrt W)\).
For \(p>0\), taking
\[
                      n=\left\lceil
               \frac{2t+\log(16W x_*/x_-)}{\lambda p}
                              \right\rceil
\]
gives (2) with room for finite support approximation of the column within the same depth.
Thus the left inequality in (3) follows, enlarging the common \(C\) and using monotonicity of \(p(s)\).
For \(p=0\) that inequality is automatic.

For the universal upper bound on \(N(t)\) apply (8) with \(R=0\).
Only the incoming point \(v=1\) is used, and equality of successive squared weighted norms holds since \(d_{i,1}=x_i\).
Keep the first \(n+1\) generations multiplying generation \(j\) by \(1-j/(n+1)\), starting at zero.
Each coset then receives just \(z/(n+1)\) at its incoming point, using \(z\) from the unweighted recursion before this taper.
Indeed the two consecutive multipliers differ by \(1/(n+1)\), including the step to zero.
Each generation before taper has squared weighted norm \(x_*\), so the output squared norm is at most \(W x_*/(x_-(n+1))\).
The squared input norm is at least \(\sum_{j=0}^n(1-j/(n+1))^2\ge(n+1)/3\).
Finite support holds automatically at each finite depth.
This proves finiteness of the minimum and \(N(t)\le C e^t\) for \(t\ge1\).

### Reading a parent from the output

We give the calculation for a bounded matrix \(U\) over the group von Neumann algebra of \(H\) such that
\[
           UX=I+E,\qquad E_1=0,\qquad
                  e^2=\mathrm t(E^*E)=\sum_{v\in H}\|E_v\|_{\rm HS}^2 .
\]
Here \(E_v\) denotes the coefficient at \(v\), and \(\mathrm{HS}\) is the numerical Hilbert–Schmidt norm.
In all norm bounds on maps of columns below use the ordinary Hilbert norm unless indicated otherwise.
On \(k\)-component columns on \(G\) define the bounded linear map
\[
                (D z)(g)=\sum_{i\in I(g)}
                        \frac{w_i U_i^*}{x_i\sqrt{x(g)}} z(a_i g).
\]
The readings use distinct sites on distinct child cosets.
By (6) the sum of the squares of the scalar multipliers in each row is at most \(1/x_-\).
Consequently \(\|D\|\le x_-^{-1/2}\).

We have
\[
                           D U X P S^{-1}= I+J .                      \tag{9}
\]
Here \(J\) uses only the child sites of (5) at each output \(g\).
Indeed the parent coefficient from \(I\) in \(UX\) is the identity by (6), and \(E_1=0\) prevents a second contribution there.
The children from \(I\) have \(v=1,\ b\ne i\), with blocks
\[
                   \frac{w_i w_b}{x_i\sqrt{x(g)x_b}} U_i^* U_b .
\]
The sum of their squared operator norms at that output is exactly
\[
               \sum_{i\in I(g)}\frac{w_i^2}{x_i^2 x(g)}
                         \sum_{b\ne i} w_b^2/x_b=1 .
\]
Let \(\theta_0\) be the largest of the displayed block norms over the finitely many possible types of the parent and children.
Then \(\theta_0<1\), since even at a nonroot site there are at least four nonzero blocks.

The contributions from \(E\) have \(v\ne1\) and blocks
\[
                    \frac{w_i w_b}{x_i\sqrt{x(g)x_b}}\,
                           U_i^* E_{v^{-1}} U_b .
\]
These exhaust the terms because left convolution at \(a_i g\) reads from \(v a_i g\) with coefficient at \(v^{-1}\).
The sum of their squared operator norms at each output is at most \(x_* e^2/x_-\) by (6).
The formulas hold first on finitely supported inputs, then by boundedness.
With
\[
               \rho=(1+x_*e^2/x_-)^{1/2},\qquad
               \theta=\max\{\theta_0,\sqrt{x_*/x_-}\, e\}
\]
we obtain
\[
              \|J\|_{2\to2}\le\rho,\qquad
               \|J\|_{1\to1}\le\theta .                              \tag{10}
\]
The second norm uses the sum of the Euclidean norms at sites.
Both inequalities use that the input sites for different rows are disjoint, by the tree.
The first follows from Cauchy–Schwarz and the second from the bound on each individual block.

### Lower bound on depth

Use now \(s=t/2\), \(R,p,R_1\) at this \(s\), and assume \(p\le1/2\).
The inverse on the spectral interval \((e^{-s},1]\) of \(|X|\), composed on the right with the adjoint polar isometry of \(X\), gives a bounded matrix \(U_{\rm cut}\) with \(U_{\rm cut} X=I-R\).
Set \(U=(I-R_1)^{-1} U_{\rm cut}\).
Since \(0\le R_1\le p I\), this gives \(\|U\|\le2 e^s,\ E_1=0,\ e^2\le4p\).
For \(K_0=\max(1,2/x_-,2x_*/x_-)\) we have \(\rho\le\exp(K_0 p)\).
On a column satisfying (2), iterating (9) with \(z=Sy\) gives
\[
                \|z-(-J)^n z\|
                    \le K_0 n \exp(K_0 n p-t/2)\|z\|,
                                             \qquad n\ge1.            \tag{11}
\]
Indeed express the difference as the sum of the first \(n\) powers of \(-J\) applied to \(D U X P y\), and use \(\|y\|\le x_-^{-1/2}\|z\|\).

For \(t\ge8\log(2K_0)\), if
\[
                 n\le M_t=\min\{e^{t/4},t/(8K_0 p)\},
\]
the right side of (11) is at most \(\|z\|/2\).
If \(y\) has depth at most \(N\), then \(J^{N+1}z=0\) since every step reads children one generation farther away.
Thus \(1+N>M_t\), proving the upper bound on the capped ratio in (3).
For \(p>1/2\) it follows from the cap alone.
Integrating the two inequalities gives the assertion on the logarithm by the spectral theorem and the bound \(p\le k\) on the initial interval.

### A fixed number of sites

Take \(\theta_1=(1+\theta_0)/2\) and \(c_0=\min(1/2,\theta_1^2 x_-/(4x_*))\).
For \(p\le c_0\) the choice just made gives \(\theta\le\theta_1<1\).
Set \(n=\lfloor M_t\rfloor\).
On multiplying the given \(r\)-dimensional subspace by \(S\), each vector \(z\) in the result satisfies \(\|J^n z\|\ge\|z\|/2\) by (11), also true when \(n=0\).
On the other hand each unit coordinate column at a site has image of Hilbert norm at most \(\theta_1^n\) under \(J^n\), by the second bound of (10).
The squared Hilbert–Schmidt norm of \(J^n\) restricted to the \(k|F|\) coordinates is thus at most \(k|F|\theta_1^{2n}\), and at least \(r/4\) by the subspace bound.
This proves (4), with effective constants as in (3).
For an injective \(X\), \(M_t/t\to\infty\), proving the last decay assertion.

## Current assessment

[Selected decision](#decision-reviewed-depth-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The depth comparison (3) and supported dimension bound (4) for arbitrary bounded contractions on a discrete group, with kernels counted. |
| argument | [Argument](#argument) | Coset tree and weighted redistribution with numerical signed permutations, the parent reconstruction (9), iteration and the Hilbert–Schmidt estimate. |

### Decision reviewed-depth-test

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:15 |
| status | proved |
| reason | The independent review verifies the tree, the dimension estimates and both directions with the stated constants. I renamed the truncated inverse \(U_{\rm cut}\) to distinguish it from the permutation \(U_0\). This result counts zero in the spectral mass. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The depth comparison (3) and supported dimension bound (4) for arbitrary bounded contractions on a discrete group, with kernels counted. |
| argument | [Argument](#argument) | Coset tree and weighted redistribution with numerical signed permutations, the parent reconstruction (9), iteration and the Hilbert–Schmidt estimate. |
| review | [R2747](../audits/reviews/Yin_R_A2747_v1.md#finding) | Full independent verification of (3) and (4), including the parent reconstruction, kernel convention and effective constants. |
