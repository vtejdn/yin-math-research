---
author: Yin
---
# Uniform projection tests for twisted ranks on a hyperbolic graph

The size of a projection representing the rank of a matrix can be bounded without using the support of the matrix.
The projection can also be taken from a fixed spectral gap of a matrix whose group elements move a common vertex a bounded distance, separately for each direct summand.
The vertex can be far from the original orbit used to measure decay.
The bounds are uniform in the multiplier and in the quotient of the graph.

I developed these conclusions for Yin on 21 December 2026 UTC from [Bunina, Miasnikov and Muliarchyk](../audits/literature/BMM26/Yin_U001.md#bmm26-u001).
They choose an operator with a prescribed kernel and localize its range projection.
Here both the output positions and the centers for testing the adjoint range over the vertices of a graph on which the group acts.
Summation over the orbits of centers allows arbitrarily many orbits.
This compares [exact and tracial observations](Yin_C_A1078_v1.md#definition) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).

## Statement

Let \(H\) act on the right by graph automorphisms, freely on the vertices of a nonempty connected hyperbolic graph \(X\) of bounded valence.
We use \(X\) also for the vertex set.
Write \(d\) for the graph distance and fix \(o\in X\).
This is the graph description of \(\mathcal P_0\) in [Coulon and Osin, Proposition 3.3](../audits/literature/CO19/readme.md#yin).
The graph need not be a Cayley graph.
The action need not be cocompact.
The group may have torsion.

Let \(\sigma:H\times H\rightarrow\mathbb T\) be a normalized two-cocycle.
Thus
\[
  \sigma(a,b)\sigma(ab,c)=\sigma(a,bc)\sigma(b,c),
  \qquad \sigma(1,b)=\sigma(a,1)=1.
\]
Use the twisted group algebra with basis \(u_a\), multiplication \(u_a u_b=\sigma(a,b)u_{ab}\), and involution \(u_a^*=u_a^{-1}\).
We identify its elements with left convolutions on \(\ell^2(H)\), where the basis is orthonormal.
Denote by \(C^*_{r,\sigma}(H)\) the operator norm closure.
The von Neumann algebra of left convolutions is the commutant of right multiplication by the \(u_a\).
The trace is evaluation at the identity, summed over matrix diagonals.
Rank means the trace of the support of the absolute value.

Fix \(\eta>0\) and a finite rank bound \(b>0\).
Consider matrices \(B\) with finitely many columns and entries satisfying
\[
            \sum_{h\in H} e^{2\eta d(o,oh)} |B_{ij}(h)|^2<\infty .    \tag{1}
\]
Every such row acts boundedly.
One can also take any family of these rows, defining the rank as the codimension of their common kernel in von Neumann dimension.
Assume this rank is \(r\le b\).
For finite support one can take \(\eta=1\), and for \(k\) columns one can always take \(b=k\).

There are integers \(N,L\) and a finite set \(F\subset\mathbb Q(i)\) depending only on \(b,\eta\) and upper bounds on the valence and hyperbolicity constant, with the following properties.

* There is a direct sum of square matrices \(A_\nu\) over the twisted group algebra, of total size at most \(N\).
  Each coefficient belongs to \(F\), with zeros allowed.
  For each summand there is a vertex \(v_\nu\) such that every element in its support moves \(v_\nu\) by at most \(L\).
  Put \(A=\bigoplus_\nu A_\nu\) and \(Y=(A+A^*)/2\).
  Then
  \[
       \operatorname{spec}(Y)\subset[-1/8,1/8]\cup[7/8,9/8],
       \qquad
       r=\mathrm t\big(\mathbf 1_{(1/2,\infty)}(Y)\big).              \tag{2}
  \]
  The projection in (2) belongs to a matrix algebra over \(C^*_{r,\sigma}(H)\).
  It is equivalent to the complement of the common kernel by a rectangular partial isometry in the twisted von Neumann algebra.
* There is a uniform positive lower bound for a nonzero \(r\).
  In particular one can take a lower bound independent of the number of columns by using \(b=1\) for ranks at most one.
  For fixed \(\sigma\), if there are finitely many vertex orbits, only finitely many values of \(r\) occur.
  In that assertion one can take each \(v_\nu\) from a fixed transversal after conjugating the support and rounding coefficients in those coordinates.
  If every nonidentity element moves every vertex by more than \(L\), the rank is an integer for every \(\sigma\).
* Write \(\Delta=\sup_{a,c}|\sigma(a,c)-\sigma'(a,c)|\) for another normalized multiplier on \(H\).
  There are uniform \(C,\epsilon>0\) such that for \(\Delta<\epsilon\) the same list of coefficients, now used at \(\sigma'\), gives a selfadjoint matrix with spectrum in the \(1/4\)-neighborhood of \(\{0,1\}\).
  Its projection above \(1/2\) has trace \(r'\) with
  \[
                            |r-r'|\le C\Delta.                      \tag{3}
  \]
  This compares possible ranks to projection traces.
  It places no continuity condition on the kernel of \(B\) under perturbation.

We give the rapid decay estimate for the orbit length in the course of the proof.
For interpretation in terms of (1), changing \(o\) changes that length by a bounded amount.

## Argument

### Summing a kernel over orbits

Fix an integer \(\delta\ge1\) such that
\[
 (x|y)_z\ge\min\{(x|w)_z,(w|y)_z\}-\delta,\qquad
 (x|y)_z=(d(x,z)+d(y,z)-d(x,y))/2 .
\]
Write \(D(s)\) for a uniform bound on the size of a ball of radius \(s\).
For a scalar nonnegative kernel \(K\) invariant under simultaneous right translations write
\[
           |K|_2^2=\sum_{[(x,y)]\in (X\times X)/H} K(x,y)^2 .
\]
If one of \(d(x,y),d(x,z),d(y,z)\) is restricted to the value \(m\), then
\[
           \sum_{x,y} K(x,y) f(x)g(y)
                \le C_0(1+m)|K|_2\|f\|_2\|g\|_2                    \tag{4}
\]
for nonnegative functions \(f,g\), with the restriction imposed in the sum.

Indeed first fix all three distances \(n,l,j\), respectively.
Choose equivariant geodesics for ordered pairs by choosing one per orbit.
Split the geodesic from \(x\) to \(y\) at distance \(p=\lfloor(n+l-j)/2\rfloor\) from \(x\).
The splitting vertex is within \(4\delta+2\) of the vertices at distances \(p,n-p\) on the chosen geodesics from \(x,y\) to \(z\), respectively.
For the first comparison use the product inequality twice at \(x\), through \(y,z\), to get product at least \(p-2\delta\).
At \(y\) the corresponding product is at least \(n-p-1-2\delta\).
This is the triangle estimate used in [BMM26, Section 3.1](../literature/pdf/BMM26--arxiv-v1.pdf#page=6).

Fix a set \(V\) of orbit representatives.
For each \(c\in V\) form a matrix \(K_c(x',y')\) by keeping \(K(x',y')\) at pairs of distance \(n\) split at \(c\) and using zero elsewhere.
The sum of its squared Hilbert–Schmidt norms over \(c\) is at most \(|K|_2^2\).
Make a matrix \(U_c(x',h)\) with entry \(f(x'h)\) if \(d(x'h,z)=l\) and the split toward \(z\) lies within \(4\delta+2\) of \(ch\), and zero otherwise.
Define \(W_c(y',h)\) using \(g,j,n-p\) in the same way.
For fixed \(x=x'h\), the pair \(c,h\) is determined by the vertex \(ch\).
Hence
\[
                 \sum_c\|U_c\|_{\rm HS}^2\le D(4\delta+2)\|f\|_2^2
\]
and the same bound holds for \(W_c\) with \(g\).
The sum for the three fixed distances is at most
\(\sum_c\|K_c\|_{\rm HS}\|U_c\|_{\rm HS}\|W_c\|_{\rm HS}\),
by writing the split as \(ch\) and applying Cauchy–Schwarz to the matrix products.
Use the bounds just obtained with each factor restricted to its own distance.
For fixed \(m\) the other two distances differ by at most \(m\).
For each difference sum by Cauchy–Schwarz in the other two shell norms.
This proves (4).

Identify the input positions with \(oH\), extending kernels by zero when a position is missing.
For a block matrix \(T\) on positions with unitary phases of equivariance define
\[
 |T|_t^2=\sum_{[(x,y)]}e^{2t d(x,y)}\|T_{xy}\|_{\rm HS}^2.
\]
Here and below equivariance is for the same right projective action on input and output, using ordinary copies of the right action on \(\ell^2(H)\) for every orbit.
In particular block norms are invariant.
Applying (4) to the scalar majorant of a shell gives the operator norm estimate
\[
             \|T\|\le C_t |T|_t,\qquad
       C_t=C_0\Big(\sum_{m\ge0}(1+m)^2 e^{-2tm}\Big)^{1/2}
                  \quad(t>0).                                      \tag{5}
\]
For \(t=0\) one has the corresponding estimate with weight \((1+d)^2\) in place of \(e^{td}\) and constant \(C_0(\sum_{m\ge0}(1+m)^{-2})^{1/2}\).
On the orbit \(oH\) this gives rapid decay for \(d(o,oh)\), with or without a multiplier.
All inequalities here first apply to finite tests and then extend by boundedness or monotone convergence.

### Allowing every orbit in the variational problem

Write \(\mathcal K=\ell^2(H)^k\) for the input, \(N_0\) for the common kernel, and \(Q\) for the projection onto \(N_0^\perp\).
Thus \(\mathrm t(Q)=r\).
Assume \(r>0\), the zero case being immediate.
Use output \(\ell^2(X;\mathcal K)\).
In the coordinates \(ch\) with \(c\in V\) use the right translations \(R_a\) with phase \(\sigma(h,a)\).
Thus \(R_bR_a=\sigma(a,b)R_{ab}\), also on the input.
Intertwiners are the usual rectangular matrices over the twisted von Neumann algebra after separating the orbits.
For finite or countable multiplicities the summed trace of a positive operator is the sum of its diagonal entries at the representatives, including the label indices.
In particular \(\mathrm t(T^*T)=\mathrm t(TT^*)=|T|_0^2\) by summing the squared entries once per pair orbit.
This proves the dimension identity for partial isometries too.

Choose \(0<t\le\eta\) sufficiently small for the geometric estimate below, depending only on the indicated bounds.
For \(z\in X\) let \(D_z\) multiply the input by \(e^{t d(z,y)}\) at \(y\in oH\), on its natural domain.
Allow every equivariant \(T\) that kills \(N_0\) and satisfies \(a|T|_t^2\le1\), where \(a=\max(1,C_t^2)\).
Set
\[
                        \mathcal D=\{T^*T:T\text{ allowed}\}.
\]
It is nonempty, convex and norm compact, and lies in the interval \([0,Q]\).
Here are the details for an infinite orbit space.

At \(c\in V\) prescribe a row \(M_c:\mathcal K\rightarrow\mathcal K\) killing \(N_0\).
Its adjoint on an output vector in the copy at \(ch\) is \(R_h M_c^*\).
The projective law gives equivariance, and the bound is just
\[
             a\sum_{c\in V}\sum_{y\in oH}
                    e^{2t d(c,y)}\|M_c|_y\|_{\rm HS}^2\le1.        \tag{6}
\]
Here \(M_c|_y\) has the \(k\) input columns at \(y\).
Replacing \(M_c\) by \((M_c^*M_c)^{1/2}\) preserves the bound and the Gram operator of \(T\).
Positive square roots of convex combinations of row Grams prove convexity.
For compactness take these positive rows.
There are only finitely many pairs \(c,y\) with \(d(c,y)\le R\), since for \(y=oh\) the vertex \(ch^{-1}\in B(o,R)\) determines both.
For each fixed \(c\) the sum of the squared norms of the columns outside this cutoff is at most \(e^{-2tR}/a\), and positivity gives the same estimate on the output side.
Finite corners and a diagonal subsequence therefore give row limits in operator norm satisfying (6) by finite subsums.
On bounded distances the block convergence is in Hilbert–Schmidt norm since the input columns at each vertex are finite.
On larger distances use the tail of (5), uniformly small.
This gives norm convergence of the associated operators and proves compactness.

We recall the argument of [BMM26, Section 4](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4).
Choose \(A_0=T^*T\in\mathcal D\) so that
\[
      \mathrm t((A_0+\epsilon I)^{-1}D)\le r
                         \qquad(D\in\mathcal D,\ \epsilon>0).       \tag{7}
\]
Indeed minimize the trace of \(\sum_{j=1}^m(I-A_0)^j/j\).
The derivative toward \(D\) gives
\(\sum_{j=0}^{m-1}\mathrm t((I-A_0)^j D)\le\mathrm t(I-(I-A_0)^m)\le r\).
The closed sets satisfying the left bound by \(r\) for all \(D\) decrease with \(m\), since each traced term is nonnegative.
Pass to their intersection and expand the resolvent.

For any \(z\) and any nonzero \(u\in N_0^\perp\cap\operatorname{Dom}D_z\), use the Gram of the operator given by one scalar row at \(z\) with adjoint vector \(u/(\sqrt a\|D_z u\|)\), and its translates.
This is allowed even if \(z\) is not in \(V\), by translating back to its representative.
In (7) cycling the two factors with that row gives
\[
        \langle u,(A_0+\epsilon I)^{-1}u\rangle
                       \le ra\|D_z u\|^2 .
\]
Equivalently one can compute the trace of the squared row composed with \((A_0+\epsilon I)^{-1/2}\).
Cauchy–Schwarz and \(\epsilon\downarrow0\) give
\[
            |\langle u,w\rangle|\le\sqrt{ra}\|D_z u\|\|T w\|.
\]
Every original adjoint row at the identity satisfies the domain condition by (1), and so do its translates by the triangle inequality.
They span a dense subspace of \(N_0^\perp\), so \(\ker T=N_0\).
Write \(\pi\) for the projection onto \(\overline{\operatorname{im} T}\).
The trace identity applied to the polar isometry gives \(|\pi|_0^2=r\).
Using \(u=T^*\xi\) in the preceding inequality yields
\[
                 \|\pi\xi\|\le\sqrt{ra}\|D_z T^*\xi\|
                        \qquad (T^*\xi\in\operatorname{Dom}D_z).    \tag{8}
\]
The freedom to take any \(z\) in (8) is the reason for using the full graph for the outputs.

### Geodesic cuts with many centers

At each \(z\) we use the separators in [BMM26, Lemma 3.2](../literature/pdf/BMM26--arxiv-v1.pdf#page=7).
To check the uniformity, take \(\alpha>0\) with \(e^{2\alpha\delta}\le2\).
Use the path distance on the complete graph whose edges have lengths \(e^{-\alpha(x|y)_z}\) for \(x\ne y\).
It lies between one half of this number and the number itself.
Indeed for a chain of cost \(s\) split at the edge straddling its cost midpoint.
Induction bounds the direct edge lengths on the two subchains by \(s\), allowing zero for a repeated endpoint.
Two applications of the product inequality bound the full direct edge by \(2s\).
A ball of fixed graph radius about \(z\) gives a \(1/32\)-net by taking geodesic prefixes.
For each net point write \(h\) for distance to it in this new metric, and set
\[
            E=\{h\le1/32\},\qquad F_1=\{h\ge1/4\}.
\]
Take \(f\) zero through \(1/16\), one from \(1/8\) on and linear between these two levels of \(h\).
These rectangles cover all distinct pairs with \((x|y)_z=0\).
Also allow the reversed triple \((F_1,E,1-f)\).
In either orientation,
\[
 \begin{split}
 &0\le f\le1,\quad f|_E=0,\quad f|_{F_1}=1,\quad
          |f(w)-f(y)|\le16e^{-\alpha(w|y)_z},\\
 &X=Z_0\sqcup Z_1,\qquad E\subset Z_0,\qquad f|_{Z_0}=0,\\
 &(w|y)_z\le B_*\quad(w\in Z_0,\ f(y)\ne0),\qquad
   (x|w)_z\le B_*\quad(x\in E,\ w\in Z_1).
 \end{split}                                                       \tag{9}
\]
In the original coordinates take \(Z_0=\{h\le3/64\}\) in the first orientation and \(\{h\ge3/16\}\) in the second.
The separated sets are at distance at least \(1/64\), so \(B_*=\lceil\log(64)/\alpha\rceil\) works.
Choose \(2t\le\alpha\) above.

For fixed endpoints \(x,y\), there are at most \(D(2B_*+2\delta)\) centers with
\[
                 d(x,z)=m,\qquad(x|y)_z\le B_*.                   \tag{10}
\]
Indeed \((y|z)_x\ge m-B_*\), so two such centers are at distance at most \(2B_*+2\delta\).
The same bound holds with \(y\) at distance \(m\).
In particular if one sums over \(z\in V\) and all pairs \(x,y\) subject to (10), each pair orbit occurs with at most this multiplicity.
To see this translate the pair to its fixed representative and count the translates of the center.
The action on pairs is free.

Use \(v(s)=(1+\min(s,L_0))^p\), with finite \(L_0\) and \(p\ge0\), and put
\[
  Z^2=\sum_{[(x,y)]} v(d(x,y))^2\|\pi_{xy}\|_{\rm HS}^2,\qquad
                    V_z(x)=v(d(x,z)).
\]
Choose one triple at each representative center, using the same index in lists padded by empty rectangles if necessary.
All constants below are uniform in these choices and \(L_0\).
We prove
\[
        \sum_{z\in V}\|V_z\mathbf1_E\pi f\pi\|_{\rm HS}^2
                         \le C_p r(1+Z)^2.                        \tag{11}
\]
The norm inside this sum is the ordinary Hilbert–Schmidt norm over all vertices and labels, without quotienting by the action.
All sets and functions inside a summand refer to its center.

Truncate \(D_z\) at distance \(R\) by setting all farther entries to zero and call the result \(D_{z,R}\).
On the input use the restriction of \(f\) to \(oH\).
Put \(U=(fT-Tf)D_{z,R}\), so
\[
           V_z\mathbf1_E\pi f T D_{z,R}
                      =V_z\mathbf1_E(\pi-I)U .                       \tag{12}
\]
Indeed \(\pi T=T\) and \(\mathbf1_E f=0\).
For \(i=0,1\) let \(Q_{im}\) restrict to \(w\in Z_i\) at distance \(m\) from \(z\).
The four estimates are
\[
\begin{aligned}
 \Big(\sum_z\|Q_{0m}U\|_{\rm HS}^2\Big)^{1/2}
               &\le C e^{-tm}|T|_t,\\
 \|V_z\pi Q_{0m}\| &\le C(1+m)v(m)Z,\\
 \Big(\sum_z\|V_z\mathbf1_E\pi Q_{1m}\|_{\rm HS}^2\Big)^{1/2}
               &\le C_p Z,\\
 \|Q_{1m}U\|    &\le C(1+m)e^{-tm}|T|_t .
\end{aligned}                                                       \tag{13}
\]
The two sums are over \(V\), and the operator bounds are uniform over those centers.

For the first line a nonzero block at \(w,y\) has \(f(y)\ne0\) and \(d(z,y)\le d(w,y)-m+2B_*\).
Apply (10) to these endpoints.
For the second use \(v(d(x,z))\le v(d(x,w))v(m)\) and (4) with one vector on a sphere.
For the third line \(d(x,z)\le d(x,w)-m+2B_*\) when \(x\in E\) and \(w\in Z_1\) is on that sphere.
Apply (10) to \(x,w\) and use \(v(d(x,z))\le(1+2B_*)^p v(d(x,w))\).
Finally (9) gives for \(d(w,z)=m\)
\[
      |f(w)-f(y)|e^{t d(y,z)}
          \le16e^{-tm} e^{t d(w,y)}e^{-(\alpha-2t)(w|y)_z}.
\]
Test against a vector on the sphere and use (4) with kernel \(e^{t d(w,y)}\|T_{wy}\|_{\rm HS}\).
This proves all four lines.

In (12) insert the shell projections between \(\pi\) and \(U\).
For the term without \(\pi\) only the first line of (13) is needed with the extra factor \(v(m)\).
For the two products combine the first two or the last two lines.
The series of norms in the Hilbert space direct sum of Hilbert–Schmidt spaces converges by exponential decay in \(m\).
The sum agrees with (12) by strong convergence of the intermediate projections, and has norm at most \(C_p(1+Z)|T|_t\).
On taking squares this bounds the sum, over centers and output basis vectors at \(x\in E\), of
\[
                  v(d(x,z))^2 \|D_{z,R}T^* f\pi\delta_{x,j}\|^2
\]
where \(j\) indexes the output labels.
Let \(R\) tend to infinity by monotone convergence.
This verifies the domain condition in (8) for each vector \(f\pi\delta_{x,j}\) in this sum.
Applying (8), using \(a|T|_t^2\le1\) and summing proves (11).

Now use \(\pi=\pi f\pi+\pi(1-f)\pi\) on each rectangle and (11) in the two orientations, taking the adjoint for the second summand.
The number of rectangles at each center has a uniform bound.
We obtain
\[
 \sum_{z\in V}\ \sum_{\substack{x\ne y\\(x|y)_z=0}}
      v\big(\min(d(x,z),d(y,z))\big)^2\|\pi_{xy}\|_{\rm HS}^2
              \le C_p r(1+Z)^2 .                                   \tag{14}
\]
For each pair orbit at distance \(m\ge6\), take a representative and a geodesic between the two vertices.
The middle third supplies at least \(m/6\) centers.
Translate each center to \(V\), translating the pair with it.
The terms obtained in (14) are distinct since the ordered pair has trivial stabilizer.
The smaller endpoint distance is at least \(m/3\).
Consequently, if
\[
       B_p=\sum_{[(x,y)]}(1+d(x,y))^{2p}\|\pi_{xy}\|_{\rm HS}^2
\]
is finite, then \(Z^2\le B_p\), and letting \(L_0\) increase gives
\[
                   B_{p+1/2}\le C_p r(1+B_p).
\]
Here the short distances cost only a constant times \(r\).
Since \(B_0\) is \(r\), iteration gives \(B_2\le C(b) r\).
All constants allow the original uniform graph and exponent bounds.
In particular (5) with polynomial weight bounds \(\|\pi\|\) by a constant times \(\sqrt r\).
This gives the asserted minimum when \(r>0\).

### From a moment bound to finitely many coefficients

Cut \(\pi\) off beyond distance \(R_0\) so that the discarded part has norm below \(1/32\).
This is uniform by the shell estimate (4), since its norm is at most
\[
          C_0 B_2^{1/2}
             \Big(\sum_{m>R_0}(1+m)^{-2}\Big)^{1/2}.
\]
For each remaining pair orbit retain just the singular values of the block above \(\gamma>0\), equivariantly.
The reverse block is its adjoint, so the truncation is selfadjoint.
Each row or column of blocks has at most \(D(R_0)\) neighbors.
The norm of the second error is at most \(\gamma D(R_0)\) by the scalar Schur test.
Take this below \(1/32\).
Over all pair orbits the number of retained singular values with multiplicity is at most \(r/\gamma^2\).
At each vertex orbit use the span of the corresponding left and right singular vectors transported to its representative.
The sum of these label dimensions is at most \(2r/\gamma^2\).
The truncated operator vanishes off the resulting equivariant subspace and has range in it.

Join two of the remaining vertex orbits when there is a nonzero block between them.
Use one summand per connected component.
Starting at a chosen representative \(v\) of one orbit, lift a spanning tree to vertices of \(X\) with edges of length at most \(R_0\).
This is possible by translating each new pair to the already chosen parent.
Use the lifted vertices as representatives, with \(v\) chosen from the original transversal if desired.
On each such orbit identify the copy of the twisted regular space by mapping the vector at \(h\) to the right translate \(R_h\) of the chosen vector at the representative.
These identifications allow phases.
The resulting entries are finite twisted convolutions.
If \(u_g\) occurs between two representatives \(w_1,w_2\), then \(d(w_1 g,w_2)\le R_0\), whence
\[
               d(vg,v)\le (2N-1)R_0
\]
for any integer \(N\ge\max(1,2b/\gamma^2)\).
This gives \(L\).
The coefficient at \(g\) in each entry is bounded by the norm of the truncation and there are at most \(D(L)\) choices per entry.
Round real and imaginary parts on a sufficiently fine fixed rational grid so that the sum of all absolute coefficient errors is below \(1/32\).
This also bounds the operator error since the \(u_g\) are unitary.
Take the selfadjoint part to obtain \(Y\), extending by zero on the complement.

Thus \(\|\pi-Y\|<1/8\), which gives the spectral inclusion.
The projection in (2) is within \(1/4\) of \(\pi\), so the polar part of their product identifies them.
It is supported in the finite label subspace and there it belongs to the reduced algebra by continuous functional calculus on the separated spectrum.
Compose the identification with the polar part of \(T\) to obtain the asserted equivalence.
The rectangular partial isometry here has the complement of the kernel as its initial projection.
The finiteness assertion for finitely many vertex orbits follows immediately from the choices of \(v\), the ball bound and the grid.
When the displacement condition holds all entries are scalar, giving integer trace.

Finally the operators of left multiplication by the same basis element at \(\sigma,\sigma'\) differ on the common Hilbert space by at most \(\Delta\) in norm, by the weighted permutation formula.
The sum of the absolute coefficients of \(A\) is bounded uniformly.
Therefore the two selfadjoint matrices in this comparison differ by at most \(C'\Delta\).
For small enough \(\Delta\) the circle of radius \(1/2\) about \(1\) stays at distance at least \(1/4\) from both spectra.
The resolvent identity on this circle bounds the difference of the spectral projections by \(C''\Delta\).
Both traces use the same at most \(N\) identity vectors, proving (3).

The argument extends the projection construction of [BMM26, Sections 4–7](../audits/literature/BMM26/Yin_U001.md#bmm26-u001).
Only the input rank is prescribed.
No claim of a gap in the original matrix or of agreement of the original kernel projection with one over the reduced algebra is needed.

## Current assessment

[Selected decision](#decision-reviewed-projection-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:39 |
| status | open |
| reason | The extension to a general action and the bounds uniform in the multiplier await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit length, projection tests (1)–(3), uniform lower bound, finiteness and large displacement. |
| argument | [Argument](#argument) | Whole argument including (4)–(14), summing over the centers, finite label support, displacement and comparison. |
| support | [BMM26, Sections 2–7](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) | Original variational and localization method for untwisted subgroups. The proof here includes the required estimates. |
| dependency | [CO19, Proposition 3.3](../audits/literature/CO19/readme.md#yin) | Identification of the action class. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Rank and tracial observations. |

### Decision reviewed-projection-tests

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:49 |
| status | proved |
| reason | Independent inspection confirms the extension to actions free on vertices, with arbitrary normalized multipliers, uniform constants and the finite projection tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit length, projection tests (1)–(3), uniform lower bound, finiteness and large displacement. |
| argument | [Argument](#argument) | Whole argument including (4)–(14), summing over the centers, finite label support, displacement and comparison. |
| support | [BMM26, Sections 2–7](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) | Original variational and localization method for untwisted subgroups. The proof here includes the required estimates. |
| dependency | [CO19, Proposition 3.3](../audits/literature/CO19/readme.md#yin) | Identification of the action class. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Rank and tracial observations. |
| review | [R1114](../audits/reviews/Yin_R_A1114_v1.md#finding) | Whole argument, including orbit counting, the adjoint estimate at all vertices, the two truncations, changes of representatives and the source comparison. |
