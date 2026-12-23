---
author: Yin
---
# Local orthogonality and small nonzero products on finite supports

In the sign case of [the amenable zero-divisor question](../tasks/Yin_T_A0002_v2.md#contract), finite vectors \(v,w\) in the range space satisfy \((v^\chi)^*w=0\).
Each coefficient of this product tests orthogonality on one overlap of supports.
How much of the obstruction can one recover from the local dimensions, the large multiplicities of differences and orthogonality on a growing collection of overlaps?

We construct finite spaces in torsion-free virtually abelian groups where every coefficient on a growing word ball vanishes, and even the sum of the absolute values of all coefficients tends uniformly to zero on pairs of unit vectors.
The remaining product is nonzero for every nonzero pair.
The spaces have the local dimension pattern of a minimum below \(m-2\) in [C1357](Yin_C_A1357_v1.md#the-half-rank-sign-case), and their difference tables admit no weight varying within a parity as in [C1361](Yin_C_A1361_v1.md#a-weight-and-the-exterior-rank).

This project deduction was developed by a delegated researcher for Yin on 23 December 2026 UTC.

## Statement

Fix an integer \(d\ge2\) and a real number \(0<\delta<1\).
There exist an infinite finitely generated torsion-free virtually abelian group \(K\) of finite abelianization, a sign character \(\sigma:K\rightarrow\{1,-1\}\) and a finite set \(B\subset K\) containing the identity \(1\), with equally many points of each sign.
Fix a finite symmetric generating set of \(K\) as in the construction.
For every \(n\ge3\) with \(2^n\ge4d\), put
\[
 \begin{split}
 H&:=K^n,\qquad \chi(g):=\prod_{j=1}^n\sigma(g_j),\\
 F&:=B^n,\qquad b:=|B|,\qquad N:=b^n,\qquad m:=N-d+1 .
 \end{split}
\]
Use the generating set of \(H\) acting in one coordinate at a time, and write \((a^\chi)_g:=\chi(g)a_g\) for the sign twist of a finite group sum \(a\).
Products are convolutions.
There is a \(d\)-dimensional complex subspace \(W\subset\mathbb C[F]\) with an orthonormal basis having algebraic coefficients, where the inner product is from \(\ell^2(H)\).
It has all the following properties.

### Products and overlaps

For all nonzero \(v,w\in W\),
\[
 \begin{split}
   ((v^\chi)^*w)_g&=0
             \qquad\text{if some coordinate of }g\text{ is }1,\\
     0<\|(v^\chi)^*w\|_1&\le d\,\delta^n\|v\|_2\|w\|_2 .
 \end{split}                                                       \tag{1}
\]
The norm on the left sums absolute values of coefficients, so it also bounds the operator norm in every unitary representation.
The vanishing includes the word ball of radius \(n-1\).
The fraction of ordered pairs in \(F^2\) whose differences have an identity coordinate is \(1-(1-1/b)^n\).
Every other difference has at most \((b-1)^n\) representations.

### Dimensions on subsets of the support

Restriction of \(W\) to \(I\subseteq F\) has rank \(\min(d,|I|)\).
The minimum support size in \(W\setminus\{0\}\) is \(m\), attained on each subset of that size.
For \(E\subseteq F\) put \(W[E]:=W\cap\mathbb C[E]\) and define
\[
   \lambda_W(E):=|E|-\dim W[E]-\dim W^\chi[E].
\]
The two spaces in the subtraction are orthogonal by (1).
Among sets \(E\subseteq F\) with \(W[E]\ne0\), the minimum is attained only at \(F\), with
\[
                \ell:=\lambda_W(F)=N-2d=m-d-1<m-2.                \tag{2}
\]
These definitions use only the two finite spaces on \(F\).
No invariant range projection or convolution rank is assumed in (2).

### Deletions, subgroups and weights

For \(1\ne g\in F^{-1}F\),
\[
                      2^n\le |F\cap Fg|\le N-b^{n-1}\le\ell .     \tag{3}
\]
Let \(Y\) be obtained by deleting at most \(d-1\) arbitrary points of \(F\), and put \(Y_\pm:=\{f\in Y:\chi(f)=\pm1\}\).
Then
\[
 \begin{split}
   &Y^{-1}Y=F^{-1}F,\qquad
   |Y\cap Yg|\ge2d\quad(g\in F^{-1}F),\\
   &\langle YY^{-1}\rangle=H,\qquad
   \langle Y_\pm Y_\pm^{-1}\rangle=\ker\chi .
 \end{split}                                                       \tag{4}
\]
In particular the intersection of the parity subgroups over all these deletions is normal and contains a copy of \(\mathbb Z^2\).
For every \(L\le H\), the set \(Y\) meets at least \(\min(2d+1,[H:L])\) left \(L\)-cosets.
If \(L\) admits a left-invariant total order and \(Y^{-1}Y\cap L\ne\{1\}\), at least \(2d\) such cosets contain two or more elements of \(Y\).

Every \(\omega:Y\rightarrow\mathbb R\) satisfying
\[
       \omega(t)-\chi(s^{-1}t)\omega(s)
               \quad\text{depends only on }s^{-1}t
               \quad(s,t\in Y)                                    \tag{5}
\]
is constant separately on \(Y_+\) and \(Y_-\).

## Argument

### The group and the sets

Use the group \(K=(P\times P)\rtimes P\) and the set \(B_0\) constructed in [C1133](Yin_C_A1133_v1.md#an-example-without-real-characters).
Here \(P\) is the torsion-free virtually abelian group in [C776 (6) and (7)](Yin_C_A0776_v1.md#the-fourteen-labels).
The last factor acts by swapping the first two factors according to the sign sending the generators \(b,c\) in that presentation to \(-1,1\), respectively.
Use the pullback of this sign for \(\sigma\), write \(t\) for the generator with negative sign in the acting copy and take the generators of the three copies and their inverses.
The cited construction gives the group properties in the statement, \(1\in B_0\), and at least two representations of every element of \(B_0^{-1}B_0\) as a difference from \(B_0\).
In particular \(t\) has infinite order.

Choose an integer \(M>12d\) coprime to \(3\) and so large that \(8\pi/\sqrt M<\delta\).
Let \(U\) be a finite word ball in \(K\) containing \(t^j\) for \(1\le j<2M\) and containing \(d\) pairwise disjoint left translates of the ball of radius \(2d\).
Such centers can be chosen successively outside the finitely many balls of radius \(4d\) around earlier centers since \(K\) is infinite.
Choose an odd power \(h\) of \(t\) outside \((B_0U)^{-1}(B_0U)\), and put
\[
                       B:=B_0U\ \cup\ B_0Uh .
\]
The two parts are disjoint and right multiplication by \(h\) reverses sign, giving the balance in the statement.
Every difference of \(B\) has at least two representations.
Indeed fix the two right multipliers in \(U\cup Uh\) and vary the pair from \(B_0\) without changing its difference.
For a nonidentity difference the number of representations is at most \(b-1\), since a nonempty finite set cannot be invariant under right multiplication by an element of infinite order.
The counts multiply in \(F=B^n\), giving (3) and the bound \((b-1)^n\) when no coordinate is the identity.
Here \(b\ge 2M\), so \(b^{n-1}\ge2d\).
Two independent uniform points of \(B\) agree with probability \(1/b\), giving the asserted fraction of pairs by independence over the coordinates.
For any difference, deleting \(d-1\) sites destroys at most \(2(d-1)\) of its representations because either endpoint determines the other.
This proves the first line of (4), including the identity since \(N\ge2^n\).

### The subgroup conclusions

Write \(U_j\) for the word ball of radius \(j\) in \(H\).
The \(d\) translates used in the choice of \(U\), with centers placed in the first coordinate, give disjoint left translates of \(U_{2d}\) in \(F\).
Thus \(Y\) contains \(aU_{2d}\) for some \(a\in H\).
Taking differences shows that \(\langle YY^{-1}\rangle\) contains the conjugates by \(a\) of all the generators, so equals \(H\).
The images of the successive balls in \(H/L\) grow by at least one coset at each step until they fill \(H/L\), since otherwise their images are invariant under the generating set.
Left translation by \(a\) preserves the count, proving the coset bound.

The even elements of \(U_3\) generate \(\ker\chi\).
Indeed, for a word \(s_1\cdots s_l\) of positive sign let \(h_i\) be \(1\) or a fixed odd generator \(h_*\) according to the sign of the prefix of length \(i\), with \(h_0=h_l=1\).
The factors \(h_{i-1}s_i h_i^{-1}\) are even, have length at most three and multiply to that word.
Both the set of even elements of \(U_3\) and its right translate by \(h_*\) lie in \(U_{2d}\).
Their separate left differences generate \(\ker\chi\), since the former set contains \(1\) and the right translate has the same left differences.
After left multiplication by \(a\), the two sets still have opposite parities and the difference subgroups are unchanged by normality.
This proves the second line of (4).
The two copies of \(t^2\) in the first and second coordinates generate the stated \(\mathbb Z^2\).

For a left-invariant order on \(L\), choose the greatest element \(g\) of \(Y^{-1}Y\cap L\) when this set is nontrivial.
Then \(g>1\) by inversion symmetry.
In every representation \(f^{-1}f'=g\) in \(Y\), the endpoint \(f'\) is the largest point of \(Y\) in that left coset for the transported order, since a larger point would give a larger difference from \(f\).
These endpoints therefore give at least \(2d\) distinct cosets by (4).

### No weight varies within a parity

For every two distinct coordinate indices, a full copy of \(B^2\) obtained by fixing all the other coordinates survives in \(Y\), since \(b^{n-2}>d-1\).
On one such copy let \(f(x,y)\) be the value of \(\omega\) minus its value at \((1,1)\).
Comparing moves in each coordinate separately by (5) gives
\[
   f(x,y)=\sigma(x)f(1,y)+f(x,1)
         =\sigma(y)f(x,1)+f(1,y).
\]
Since \(B\) contains both signs, \(f(x,1)\) and \(f(1,y)\) are a common constant times \(1-\sigma(x)\) and \(1-\sigma(y)\), respectively.
Thus \(f(x,y)\) is that constant times \(1-\sigma(x)\sigma(y)\).

In particular for moves in either of the two coordinates, the value of the expression in (5) is zero for a positive difference and a single constant for all negative differences.
These values apply to the same moves anywhere in \(Y\), since changing the other fixed coordinates preserves the group difference.
Every two indices share such a copy, and there is a negative move in each index.
Thus the constant \(c\) for negative moves is common to all indices.
The function \(\chi(s)(\omega(s)-c/2)\) is unchanged by each move in one coordinate.
Any two points of \(Y\) can be joined by these moves.
First set the first coordinate to a value unused there by the deleted points, then change all other coordinates to the target values, and finally set the first coordinate to its target.
This proves the assertion about (5).

### A family on one cyclic subgroup

We first choose coefficients on the powers of \(t\), and then extend them to all of \(B\).
Write \(\eta:=e^{\mathrm i\pi/M}\), \(\beta:=\pi/(2M)\) and
\[
           p(z):=M^{-1/2}\sum_{l=1}^{2M-1}\sin(\beta l)z^l,
       \qquad a_r:=p(\eta^{3r}t)\quad(0\le r<d).
\]
On each parity the restrictions of the \(a_r\) are orthogonal with squared norm \(1/2\).
Indeed the coefficient weights are
\[
    \gamma_l:=M^{-1}\sin^2(\beta l)
               =\frac{2-\eta^l-\eta^{-l}}{4M}\qquad(0\le l<2M).
\]
They sum to one and their Fourier sums \(\sum_l\gamma_l\eta^{kl}\) vanish unless \(k\equiv0,\pm1\pmod{2M}\), by the geometric sum.
Splitting into parities takes half the sum or difference of the Fourier sums at \(k\) and \(k+M\).
For \(k=3(s-r)\) with \(0\le r,s<d\), the choice \(M>12d\) leaves only the contribution at \(k=0\) when \(r=s\).

For every \(r,s\) we claim
\[
                          \|(a_r^\sigma)^*a_s\|_1<\delta .          \tag{6}
\]
On the unit circle one has \(|p(z)|\le2\sqrt M\).
The sine recurrence gives the polynomial identity
\[
  (1-2\cos(\beta)z+z^2)p(z)
               =M^{-1/2}\sin(\beta)(z+z^{2M+1}).
\]
For \(|z|=1\) and \(|1-z|\ge1\) the quadratic factor has modulus at least \(1-2(1-\cos\beta)>1/2\), by comparison with \((1-z)^2\).
Thus \(|p(z)|\le 2\pi M^{-3/2}\) there.
For every \(|z|=1\) the two points \(-\eta^{3r}z,\eta^{3s}z\) have angular separation at least \(\pi-3\pi(d-1)/M>2\pi/3\).
At least one is at distance at least one from \(1\).
Consequently
\[
        \sup_{|z|=1}|\overline{p(-\eta^{3r}z)}p(\eta^{3s}z)|
                          \le 4\pi/M .
\]
This Laurent polynomial has fewer than \(4M\) possible exponents and its coefficients are precisely the convolution coefficients in (6), since \(t\) has infinite order and negative sign.
Integrating the squared modulus against normalized circle measure gives the sum of their squared moduli.
Cauchy–Schwarz bounds the sum of their moduli by \(8\pi/\sqrt M<\delta\), proving (6).

### Extending to the full support

For each coordinate \(j=1,\ldots,n\) we shall choose strictly positive algebraic weights \(\gamma_{j,x}\) and roots of unity \(z_{j,x}\) for \(x\in B\) such that
\[
 \begin{split}
    \sum_{\substack{x\in B\\\sigma(x)=\epsilon}}
            \gamma_{j,x} z_{j,x}^k
         &=\tfrac12\mathbf 1_{\{k=0\}}
                 \qquad(\epsilon=\pm1,\ 0\le k<d),\\
    a_{j,r}&:=\sum_{x\in B}\sqrt{\gamma_{j,x}}\,z_{j,x}^r x,
        \qquad \|(a_{j,r}^\sigma)^*a_{j,s}\|_1<\delta
                    \quad(0\le r,s<d).
 \end{split}                                                       \tag{7}
\]
The products \(\prod_j z_{j,f_j}\) will be distinct for distinct \(f\in F\).

To start, use the weights \(\gamma_l\) and nodes \(\eta^{3l}\) at \(x=t^l\) for \(1\le l<2M\), with weight zero and arbitrary unit nodes elsewhere.
The parity calculation gives the moment equations, and (6) gives the strict inequalities.
The initial nodes on the powers are distinct since \(3\) is coprime to \(2M\).
In each parity select \(2d-1\) of those powers, possible since each has at least \(M-1\) of them.
For the moment equations of this parity take the real equation for \(k=0\) and real and imaginary parts for \(1\le k<d\).
The square matrix of these equations in the selected weights is invertible.
Indeed a real linear dependence of its rows would give a trigonometric polynomial of degree at most \(d-1\) vanishing on the selected nodes.
Multiplication by \(z^{d-1}\) gives a polynomial of degree at most \(2d-2\) with \(2d-1\) distinct zeros, forcing all coefficients to vanish.

We can therefore move the nodes slightly and replace the zero weights by sufficiently small positive rational numbers, solving separately for the selected weights in each parity and keeping the remaining positive weights fixed.
By continuity the solved weights remain positive and the finitely many strict bounds in (7) persist.
For each \(j\) use distinct roots of unity of order dividing a sufficiently large prime \(p_j\), with the primes pairwise distinct.
Such choices are arbitrarily close to all the prescribed nodes since each fixed open arc contains arbitrarily many \(p_j\)-th roots as \(p_j\) increases.
All the solved weights are real algebraic by the linear equations.
If two products of nodes were equal, their coordinatewise ratios would have product one and have orders dividing distinct primes.
Raising to the product of all primes except \(p_j\) shows the ratio in coordinate \(j\) is one, proving distinctness.

### The finite space and the nonzero products

Set
\[
             w_r:=\bigotimes_{j=1}^n a_{j,r}\in\mathbb C[H]
             \quad(0\le r<d),\qquad W:=\operatorname{span}\{w_r:0\le r<d\}.
\]
The moment equations and their conjugates give orthonormality in each coordinate, hence on the product.
Each vector in \(W\) evaluates a polynomial of degree less than \(d\) at the distinct nodes \(\prod_j z_{j,f_j}\), with each value multiplied by the positive number \(\prod_j\sqrt{\gamma_{j,f_j}}\).
Interpolation gives the asserted restriction ranks.
A nonzero polynomial has at most \(d-1\) roots, and one can prescribe any \(d-1\) of the nodes as its roots by multiplying the corresponding linear factors.
Thus every deletion of exactly \(d-1\) sites is attained, and
\[
                 \dim W[E]=\dim W^\chi[E]=\max(0,d-N+|E|).
\]
For positive dimension this gives \(\lambda_W(E)=\ell+N-|E|\) with \(\ell=N-2d\), proving (2).

The identity coefficient of \((a_{j,r}^\sigma)^*a_{j,s}\) vanishes by subtracting the two parity moment identities.
The convolution \((w_r^\chi)^*w_s\) is the tensor product of these \(n\) mixed products, so it vanishes at every \(g\) with an identity coordinate.
Such \(g\) include the word ball in the statement, since each letter can change only one coordinate.
The coefficient \(\ell^1\) norm of this convolution is the product of the corresponding norms, less than \(\delta^n\) by (7).
For \(v=\sum_r c_r w_r,\ w=\sum_s e_s w_s\), summing these bounds gives
\[
               \|(v^\chi)^*w\|_1
                 \le\delta^n\sum_r|c_r|\sum_s|e_s|
                 \le d\,\delta^n\|v\|_2\|w\|_2 .
\]
For any unitary representation the triangle inequality gives the same upper bound for the operator norm.
Finally \(H\) is torsion-free and virtually abelian, hence elementary amenable.
Its complex group algebra is a domain by [Kropholler, Linnell and Moody, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001).
I use the statement checked there over a division ring, here \(\mathbb C\), without auditing the original proof.
Thus the product is nonzero for every nonzero pair, proving (1).

## Scope

For fixed \(d,\delta\) the set \(B\) stays fixed as \(n\) grows.
The number of group generators in the displayed construction grows with \(n\), and the minimum support \(m\) grows with \(N\).
The distinction between (1) and exact orthogonality occurs even for vectors with the smallest support in \(W\).
In particular, the local dimension calculation (2), the overlap and subgroup conditions, and arbitrarily small errors outside the prescribed vanishing region do not force a weight varying within a parity or a minimum at least \(m-2\) for the finite dimension formula.
The closed span of all translates of \(W\) cannot be exchanged with its orthogonal complement by the sign twist, since that would force \((v^\chi)^*w=0\) on every group element.
The example leaves open the exterior rank for an actual half-rank sign projection.

## Current assessment

[Selected decision](#decision-reviewed-local-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:17 |
| status | open |
| reason | The construction and the distinction between local vanishing and exact translated orthogonality await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Torsion-free virtually abelian examples, mixed products, dimensions, deletions, subgroups and weights. |
| argument | [Argument](#argument) | Construction of the sets, all coset and weight assertions, cyclic estimates, exact moments, interpolation and tensor products. |
| argument | [Scope](#scope) | Growing groups and supports and the missing orthogonality condition. |
| dependency | [C1133](Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber) | The group with the swapping action and its finite subset with repeated differences. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | The three group copies, their generators and the finite product counts used in C1133. |
| dependency | [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Nonvanishing of every mixed product of nonzero vectors over the torsion-free elementary amenable group. |
| support | [C1357](Yin_C_A1357_v1.md#the-half-rank-sign-case) | Comparison with necessary finite conditions in the presence of exact orthogonality. |
| support | [C1361](Yin_C_A1361_v1.md#a-weight-and-the-exterior-rank) | The weight condition whose nonconstant case is absent in this family. |

### Decision reviewed-local-products

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:40 |
| status | proved |
| reason | I accept the exact moment and overlap calculations and the nonvanishing argument. These examples separate local tests from orthogonality to all translates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Torsion-free virtually abelian examples, mixed products, dimensions, deletions, subgroups and weights. |
| argument | [Argument](#argument) | Construction of the sets, all coset and weight assertions, cyclic estimates, exact moments, interpolation and tensor products. |
| argument | [Scope](#scope) | Growing groups and supports and the missing orthogonality condition. |
| dependency | [C1133](Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber) | The group with the swapping action and its finite subset with repeated differences. |
| dependency | [C776](Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | The three group copies, their generators and the finite product counts used in C1133. |
| dependency | [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Nonvanishing of every mixed product of nonzero vectors over the torsion-free elementary amenable group. |
| support | [C1357](Yin_C_A1357_v1.md#the-half-rank-sign-case) | Comparison with necessary finite conditions in the presence of exact orthogonality. |
| support | [C1361](Yin_C_A1361_v1.md#a-weight-and-the-exterior-rank) | The weight condition whose nonconstant case is absent in this family. |
| review | [R1321](../audits/reviews/Yin_R_A1321_v1.md#finding) | Finite sets, deletion and subgroup properties, weights, interpolation and nonzero products. |
