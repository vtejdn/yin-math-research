---
author: Yin
---

# Tree percolation and the conditional expectation of a rational resolvent

We study [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) using a conditional expectation that retains the lamps of a wreath product and an independent cyclic coordinate.
For independent edge lamps the conditional expectation of a diagonal resolvent entry lies outside the regular closure over all bounded coefficients precisely at the critical probability \(1/3\).
Splitting vertices instead of deleting edges gives the same obstruction for every nontrivial lamp projection.
The [range theorem](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) permits a rational lamp of the prescribed trace if the universal conjecture fails.
The second construction gives a criterion on each fixed group using projections in its regular closure.
It remains open here whether a torsion-free input group has a nontrivial projection in the regular closure of its complex group ring.

## Statement

<a id="first-moment-test"></a>
### A first moment criterion for Laurent series with orthogonal coefficients

Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\), represented on \(L^2(M,\tau)\).
Write \(\tau_k:=\operatorname{Tr}_k\otimes\tau\) with the unnormalized matrix trace.
Set
\[
 \widetilde M:=M\bar\otimes\mathcal N(\mathbb Z),\qquad
 U:=L^0(\widetilde M),\qquad
 A:=M[z,z^{-1}],
\]
where \(z\) is the translating unitary of the second factor.
Give \(\widetilde M\) the product trace and use its unnormalized matrix extensions.
Affiliated sums and products mean the closures of the natural operations, with the [finite-trace matrix conventions](../audits/literature/MSY23/Yin_U004.md#msy23-u004).
Let \(\mathscr D(M)\) and \(\mathscr R(M)\) be the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) and [\(*\)-regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) of \(A\) in \(U\).
The former adjoins inverses of actual affiliated units, and the latter also adjoins relative inverses, which invert between supports and vanish on the orthogonal complement of the final support.

**Theorem.**
Let \(F\in M_{m,k}(\widetilde M)\) have Fourier expansion \(F=\sum_{i\in\mathbb Z} b_i z^i\) in trace \(L^2\), with \(b_i\in M_{m,k}(M)\).
Assume the projections \(P_i\) onto \((\ker b_i)^\perp\) are pairwise orthogonal and the projections onto \(\overline{\operatorname{ran} b_i}\) are pairwise orthogonal.
Neither family has to sum to the identity.
The following are equivalent.

1. All entries of \(F\) belong to \(\mathscr R(M)\).
2. There is a finite \(h\) such that, for every central projection \(e\in M\),
   \[
                \sum_i |i|\,\tau_k(eP_i)\le h\,\tau(e).                 \tag{1}
   \]
3. All entries of \(F\) belong to \(\mathscr D(M)\).

For a factor the test is just \(\sum_i |i|\tau_k(P_i)<\infty\).
In particular \(b_i\) may be a partial isometry multiplied by any nonzero scalar, subject to boundedness of \(F\).
The size of the multiplier does not enter (1).

<a id="tree-tests"></a>
### Two tests on a tree

Let \(H\) be a finitely generated discrete group and \(p\in\mathcal N(H)\) an orthogonal projection with trace \(\theta\).
Write \(\mathbb F:=\langle a,b\rangle\) for the free group on these two generators and \(S:=\{a,a^{-1},b,b^{-1}\}\).
For \(d=2,3\) set
\[
 B_d:=\bigoplus_{x\in\mathbb F}H^d,\qquad
 W_d:=B_d\rtimes\mathbb F,\qquad
 G_d:=W_d\times\langle z\rangle ,
\]
using the left translation action and an independent infinite cyclic generator \(z\).
Write \(E_d\) for the trace-preserving conditional expectation of \(\mathcal N(G_d)\) onto \(\mathcal N(B_d\times\langle z\rangle)\).
It keeps precisely the terms with trivial \(\mathbb F\) coordinate.
Fix \(r:=1/8\).
For the two unitary matrices \(c_d\in M_4(\mathcal N(W_d))\) specified below, put
\[
              X_d:=E_d\!\left(\left[(I-rz c_d)^{-1}\right]_{a,a}\right).
                                                                    \tag{2}
\]
The row and column labels are the four directions in \(S\).

**Edge lamps.**
Index the copies of \(H\) in \(B_2\) by the unoriented edges of the tree with edges \([x,xs]\), \(s\in S\).
At \(x\) the two copies correspond to \([x,xa]\) and \([x,xb]\), so each edge occurs once.
Write \(p_{[x,xs]}\) for the corresponding copy of \(p\).
Define \(J_2\) by its only possibly nonzero entries in column \(s\),
\[
             (J_2)_{s,s}:=1-p_{[1,s]},\qquad
             (J_2)_{s^{-1},s}:=s^{-1}p_{[1,s]} .
\]
For a permutation \(\sigma\) of \(S\) let \(R_\sigma\) send the \(s\)-basis vector to the \(\sigma(s)\)-basis vector.
Use \(\alpha:=(a\,b\,a^{-1}\,b^{-1})\) and put \(c_2:=R_\alpha J_2\).

**Vertex lamps.**
Write \(p_j\), \(1\le j\le3\), for the three copies at the identity in \(B_3\) and define
\[
 d_j:=p_j\prod_{\substack{1\le l\le3\\ l\ne j}}(1-p_l),\qquad
 \beta:=(a\,a^{-1})(b\,b^{-1}).
\]
Let \((J_3)_{s^{-1},s}:=s^{-1}\) and all other entries be zero.
Put
\[
       c_3:=\big[(d_1+d_2)I+d_3R_\alpha+
                       (1-d_1-d_2-d_3)R_\beta\big]J_3 .
\]

**Theorem.**
The two tests have the exact outcomes
\[
 \begin{split}
 X_2\in\mathscr R(\mathcal N(W_2)) &\quad\Longleftrightarrow\quad
                              \theta\ne 1/3,\\
 X_3\in\mathscr R(\mathcal N(W_3)) &\quad\Longleftrightarrow\quad
                              \theta\in\{0,1\}.
 \end{split}                                                       \tag{3}
\]
Each equivalence remains valid with \(\mathscr D\) in place of \(\mathscr R\).

For a discrete group \(J\), let \(D_K(J)\) be the division closure of \(KJ\) in \(L^0(\mathcal N(J))\) for \(K=\mathbb Q,\mathbb C\), and \(R_{\mathbb C}(J)\) the \(*\)-regular closure of \(\mathbb CJ\) there.
If \(p\) belongs to \(D_{\mathbb Q}(H)\) or \(R_{\mathbb C}(H)\), the entries of the resolvent before expectation belong to the corresponding ring for \(G_d\).
For finitely generated torsion-free \(H\) the following conclusions hold.

* On **this fixed \(H\)**, integrality of all complex group-ring matrix nullities is equivalent to \(X_3\in\mathscr R(\mathcal N(W_3))\) for every projection \(p\in R_{\mathbb C}(H)\).
* **Universal** complex strong Atiyah is equivalent to \(X_2\in\mathscr R(\mathcal N(W_2))\) for every such \(H\) and every projection \(p\in D_{\mathbb Q}(H)\).
  The same universal equivalence holds using \(X_3\) and \(W_3\).
* In each of these tests one can instead ask that \(X_d\in D_{\mathbb Q}(G_d)\).
  Failure of the universal conjecture would yield examples with rational resolvent entries before expectation for which \(X_d\notin R_{\mathbb C}(G_d)\).
  Such an \(X_d\) would also fail the unrestricted finite-rank equation of [A0003](../tasks/Yin_T_A0003_v3.md#contract).

Without torsion-freeness the first obstruction occurs already for \(H=C_3\) and its averaging projection, with \(c_2\) over the rational group ring and both the resolvent and \(X_2\) absolutely summable.
For \(H=\mathbb Z\) an arc projection of measure \(1/3\) gives the obstruction on a torsion-free group with bounded lamp coefficients.
For arcs of any measure \(0<\theta<1\), one has \(X_2\notin\mathscr R(\mathcal N(B_2))\) when the coefficients are confined to the lamp algebra.

## Argument

### Necessity from a system with auxiliary variables

We extend the [height estimate for a rational unitary](../claims/Yin_C_A0395_v1.md#scalar-multipliers-and-finite-windows) to regular closure by retaining all auxiliary coordinates of a finite system.
Suppose condition 1 of the [first moment criterion](#first-moment-test) holds.
By the [graph construction](../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) there is a matrix \(D\) over \(A\), with \(s\) columns, such that in right \(U\)-modules
\[
       y=Fx\quad\Longleftrightarrow\quad
       D\begin{pmatrix}x\\y\\v\end{pmatrix}=0\ \text{for some }v.        \tag{4}
\]
Here \(x\) has \(k\) entries and \(y\) has \(m\).
Indeed the construction works over any unital \(*\)-subring of \(U\).
One starts with \(y=bx\) for \(b\in A\), takes sums and compositions using auxiliary variables, and develops each adjoint at the same time.
For \(y=b^{[-1]}x\) impose \(y=b^*t\) and \(b^*(by-x)=0\).
The first condition places \(y\) in the initial support module of \(b\), since that module equals \(b^*U\).
The second fixes \(by\) as the final support projection applied to \(x\).
These conditions give the relative inverse exactly in \(U\), including for unbounded intermediate entries.
One combines finitely many scalar systems to obtain (4).

Let \(K\) be the Hilbert kernel of \(D\) and let \(K^0\) be its intersection with \(x=0\).
The coordinate map \(J:(x,y,v)\mapsto x\) on \(K\) has dense range, and every vector of \(K\) satisfies \(y=Fx\).
In fact, for the Hilbert kernel projection \(\pi\), the affiliated kernel is \(\pi U^s\), by the relative inverse of \(D\).
Thus \(J\pi U^s=U^k\) by (4), and the left support of \(J\pi\) is the identity.
The row selecting \(y-Fx\) annihilates \(\pi\) in \(U\), hence as a bounded operator.
This passage makes no assertion that every Hilbert input admits a Hilbert lift.
By polar decomposition, with dimension given by the trace of the corresponding projection,
\[
       \dim_{\widetilde M}K-\dim_{\widetilde M}K^0=k.                    \tag{5}
\]

Take an interval of integers \([a,b]\) containing all powers of \(z\) in \(D\), put \(w:=b-a\), and write \(\rho\) for the trace of the projection onto \(\overline{\operatorname{ran}D}\).
Restrict all input coordinates to heights \(0,\ldots,N-1\), imposing every output equation, and write \(K_N,K_N^0\) for the resulting subspaces of \(K,K^0\).
The argument of the [interval trace estimate](../claims/Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) gives
\[
 \dim_M K_N\ge N\dim_{\widetilde M}K-w\rho,\qquad
 \dim_M K_N^0\le N\dim_{\widetilde M}K^0 .
\]
Indeed, for any projection over \(\widetilde M\), its compression to \(l\) heights has trace \(l\) times the global trace since each diagonal height block is its constant Fourier coefficient.
This compression dominates the projection onto any submodule of its original range supported on those heights.
The restricted image of \(D\) has closure supported on \([a,N-1+b]\), so its \(M\)-dimension is at most \((N+w)\rho\).
Subtract from \(Ns\) and use \(\dim_{\widetilde M}K=s-\rho\) for the first bound.
Apply the compression directly to \(K^0\) for the second bound.
The kernel of \(J\) on \(K_N\) is \(K_N^0\).
Together with (5), polar decomposition gives
\[
                 \dim_M\overline{JK_N}\ge Nk-w\rho .                  \tag{6}
\]

For any \(x\in JK_N\), both \(x\) and \(Fx=y\) are supported in the window.
Write \(x_\ell\) for the input at height \(\ell\).
At a height outside the window the sum of the \(b_i x_\ell\) with \(\ell+i\) equal to that height vanishes.
The final ranges are orthogonal, so this is equivalent to \(P_i x_\ell=0\) whenever \(\ell+i\notin[0,N-1]\).
The initial ranges are orthogonal, so for each \(\ell\) the excluded dimension is the sum of the corresponding \(\tau_k(P_i)\).
There are \(\min(N,|i|)\) excluded input heights for each \(i\).
These are closed conditions, so (6) gives
\[
                 \sum_i \min(N,|i|)\tau_k(P_i)\le w\rho .
\]
For any nonzero central projection \(e\) restrict the same equations to \(eM\) with normalized trace \(\tau(e\,\cdot\,)/\tau(e)\).
Equation (4) restricts by central multiplication.
The height interval is unchanged and the new range dimension is at most \(s\).
Monotone convergence now gives (1) with \(h=ws\) for every \(e\).

### Sufficiency by realizing all the shifts in one finite matrix

Increase \(h\) in (1) to a positive integer.
For every \(i\ne0\) take \(|i|\) copies of \(P_i\).
We can choose \(V_{ij}\in M_{h,k}(M)\), \(1\le j\le |i|\), with
\[
             V_{ij}^*V_{ij}=P_i,\qquad
             V_{ij}V_{ij}^*\ \text{pairwise orthogonal}.
\]
To see this, enumerate the copies and at each step let \(Q\) be the unused projection in \(M_h(M)\).
By (1), \(\tau_k(eP_i)\le\tau_h(eQ)\) on every central projection \(e\), after subtracting the traces of the earlier copies.
Apply the [comparison theorem of Anantharaman and Popa](../literature/pdf/AP18.pdf#page=44), Theorem 2.4.8, to the two projections in disjoint diagonal corners of \(M_{h+k}(M)\).
All central projections of this matrix algebra are diagonal repetitions of central projections of \(M\).
On one central summand \(P_i\) is subequivalent to \(Q\).
On the other \(Q\) is subequivalent to \(P_i\), and the trace inequality there makes the unused part of \(P_i\) zero by faithfulness.
Combining the two partial isometries gives the required rectangular matrix.

Write \(\epsilon_i:=\operatorname{sign}(i)\) and put
\[
 \begin{split}
 B(z)&:=\sum_{i\ne0}z^{\epsilon_i}V_{i1},\\
 T(z)&:=\sum_{i\ne0}\sum_{1\le j<|i|}
                z^{\epsilon_i}V_{i,j+1}V_{ij}^*,\\
 C&:=\sum_{i\ne0} b_i V_{i,|i|}^* .
 \end{split}
\]
After grouping by sign these are matrices over \(A\).
Indeed each coefficient sum converges strongly by orthogonality of both initial and final spaces of its summands and the uniform bound \(\|b_i\|\le\|F\|\).
On the copy indexed by \((i,j)\), \(T(z)\) advances to the next copy with the indicated shift and kills the last copy.
It also kills the unused space.
Thus \(I-T(z)\) is injective, since on each finite chain it is unit triangular.
It is a unit over \(U\) by finiteness of the trace.
Its inverse has entries in \(\mathscr D(M)\) by [scalar Gram elimination](../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), which only uses closure under adjoints and inverses of affiliated units.
The inverse need not be bounded.
Nevertheless
\[
                 F=b_0+C(I-T(z))^{-1}B(z)                            \tag{7}
\]
in affiliated matrices.
On the input projection \(P_i\), \(i\ne0\), one has the finite identity
\[
           (I-T(z))^{-1}B(z)P_i
                   =\sum_{j=1}^{|i|}z^{j\epsilon_i}V_{ij},
\]
as follows by multiplication by \(I-T(z)\).
Applying \(C\) leaves exactly \(b_i z^i\).
On the complement of the sum of these projections \(B(z)\) vanishes and \(F=b_0\).
These equalities determine the affiliated operator, since the kernel of the difference contains an orthogonal family of projections summing strongly to one.
This proves 3, which implies 1 by the definition of the two closures.

### Half-edges and the return to the identity

The edge lamps are modeled on [Lehner, Neuhauser and Woess, Section 3.B, (3.3)–Corollary 3.5](../literature/pdf/LNW08/arxiv-v2.html#S3.SS2).
There the average over a finite lamp group gives bond percolation with parameter the reciprocal of its order, and the conclusion concerns a symmetric random walk.
Here we need an operator-valued return of a permutation of half-edges.

Use the decomposition
\[
                \ell^2(W_d)=\bigoplus_{x\in\mathbb F} x^{-1}\ell^2(B_d).
\]
On the summand indexed by \(x\), a lamp operator \(q\) acts as \(xqx^{-1}\) and left multiplication by \(s^{-1}\) moves the component unchanged to \(xs\).
In particular \(p_{[1,s]}\) acts there as \(p_{[x,xs]}\), including for \(s=a^{-1},b^{-1}\).
The lamp copies of \(p\) commute and their joint trace is the product Bernoulli law of parameter \(\theta\).
Indeed a finite set of distinct lamp factors has the tensor product group trace.
As in the [coset representation for a general lamp](../ledger/Yin_L_A0078_v1.md#the-lamp-and-its-finite-paths), decompose \(\ell^2(B_d)\) over the abelian von Neumann algebra of these projections.
Faithfulness identifies its measure class with this product law, and the remaining multiplicity space is left unchanged.

In each configuration the basis labels are half-edges \((x,s)\), pointing from \(x\) to \(xs\).
For \(d=2\), \(J_2\) transposes \((x,s)\) and \((xs,s^{-1})\) when the edge is open and fixes both when it is closed.
For \(d=3\), \(J_3\) transposes the two half-edges on every edge.
Write \(J\) for the corresponding involution.
The local permutation \(R\) applied after \(J\) is \(\alpha\) at every vertex for \(d=2\).
For \(d=3\) its value at \(x\) is given by the three bits there according to the displayed formula for \(c_3\).
Thus \(c_d\) acts as \(RJ\) on the labels and is unitary.

At each original vertex make one new vertex for each cycle of its local permutation.
Assign each half-edge to the cycle containing it and keep just the edges whose two halves are transposed by \(J\).
The resulting graph is a forest.
In fact, a simple path uses distinct edges of the original tree, so its projection cannot revisit an original vertex.
Hence each component meets at most one new vertex above any original vertex.

On a finite component all its half-edges, including the fixed points of \(J\), form one cycle of \(RJ\).
On an infinite component \(RJ\) has no finite orbit.
Indeed, follow any finite orbit for one period and record the successive vertices.
Whenever the walk crosses an edge it has to cross back, since deleting that edge disconnects the tree.
The two crossings use the two half-edges of that same edge as inputs to \(J\).
Thus the orbit is closed under \(J\), including at the fixed points, and consequently under \(R=(RJ)J\).
It contains every cycle of \(R\) it meets and propagates across all incident transposed pairs.
This exhausts the component and gives both assertions.
For an involution without fixed points on a finite tree this is the usual face traversal in the permutation representation of a plane tree.
Compare [Chapuy, Definition 1 and the discussion on pp. 3–4](../literature/pdf/Cha11--arxiv-v1.pdf#page=3), with face permutation \(JR\), conjugate to \(RJ\) by \(J\).

Let \(L\) be the length of the orbit of \((1,a)\), with \(L=\infty\) for a nonperiodic orbit.
Let \(\pi_l:=\mathbf1_{\{L=l\}}\) and \(\pi_\infty:=\mathbf1_{\{L=\infty\}}\) in the abelian lamp algebra.
The events are measurable, since any fixed number of steps reads only finitely many lamps.
For \(n\ge1\) the identity-coset block of \((c_d^n)_{a,a}\) is exactly \(\sum_{l\mid n}\pi_l\).
This block gives the expectation onto \(\mathcal N(B_d)\), as is seen on the group elements and then by normality.
The norm-convergent resolvent series therefore gives
\[
 \begin{split}
      X_d&=\pi_\infty+\sum_{l\ge1}\pi_l(1-(rz)^l)^{-1},\\
      V_d&:=1-X_d^{-1}=\sum_{l\ge1} r^l\pi_l z^l .
 \end{split}                                                       \tag{8}
\]
The first sum converges strongly by orthogonality and the bound \((1-r)^{-1}\) on the scalar resolvents.
The second converges in norm with \(\|V_d\|\le r\).
Multiplication on each of the orthogonal summands gives \(X_d^{-1}=1-V_d\), including the value \(1\) on \(\pi_\infty\).
Thus membership of \(X_d\) in either closure is equivalent to membership of \(V_d\) there.

The algebra \(\mathcal N(W_d)\) is a factor.
Indeed a nonidentity free-group coordinate has infinitely many conjugates in \(\mathbb F\).
For a nonempty reduced word choose a letter which cancels neither end in conjugation and conjugate by its positive powers to obtain distinct lengths.
A nontrivial element of \(B_d\) has infinitely many translates of its finite nonempty support.
Consequently a central element has square-summable coefficients constant on infinite conjugacy classes away from the identity, so only its constant term can survive.
The [first moment criterion](#first-moment-test) applied to (8) now gives
\[
       X_d\in\mathscr R(\mathcal N(W_d))
       \quad\Longleftrightarrow\quad
       \sum_{l\ge1}l\,\mathbb P(L=l)<\infty                         \tag{9}
\]
and the same for \(\mathscr D\).
Only finite orbits count in (9).

### The critical probability for edge lamps

Let \(C\) be the component of the identity among open edges.
When \(C\) is finite the orbit length is \(L=4|C|\), since all four labels at each vertex are retained.
The root has four potential children and each later vertex has three.
They occur independently with probability \(\theta\).
Thus generation \(n\ge1\) has mean \(4\theta(3\theta)^{n-1}\).
For \(\theta<1/3\) the expected size is finite.
For \(\theta=1/3\) it is infinite.

To separate finite and infinite clusters, consider a branch begun at one nonroot vertex and excluding its parent.
Its extinction probability \(q\) is the smallest fixed point in \([0,1]\) of \(f(s):=(1-\theta+\theta s)^3\).
Indeed iteration starting at zero gives the probabilities that successive generations are empty.
At \(\theta=1/3\), strict convexity and \(f'(1)=1\) give \(f(s)>s\) for \(0\le s<1\).
Thus \(q=1\), so the entire root cluster is finite almost surely.
The sum in (9) is infinite at this parameter.

For \(1/3<\theta<1\), \(f(0)>0\) while \(f(s)<s\) just to the left of \(1\).
Strict convexity implies \(0<q<1\) and \(f'(q)<1\).
Conditional on extinction of a branch, the probability of \(j\) children is its original probability times \(q^j/q\), because all \(j\) independent branches must die out.
Their conditional laws are again independent with this same conditioning.
The new mean is \(f'(q)\), so the conditional expected total size is \(1/(1-f'(q))\) by summing the generation means.
This is the extinction calculation of [Grimmett, Holroyd and Kozma, proof of Theorem 5.1 through (5.2), pp. 11–12](../literature/pdf/GHK14--arxiv-v2.pdf#page=11) for branching number three.
Our original root has one extra potential child.
Conditioning its cluster to be finite gives at most four such conditioned branches, so its conditional expected size is finite as well.
At \(\theta=1\) the root cluster is almost surely infinite.
This proves the first assertion of (3) for every \(\theta\).

### A critical process for every nontrivial vertex lamp

For \(d=3\), set \(t:=\theta(1-\theta)^2\).
At each vertex the three events selected by the translates of \(d_j\) are disjoint and each has probability \(t\).
For any specified arriving direction the cycle containing that direction has length \(1,4,2\) with probabilities \(2t,t,1-3t\), respectively.
The number of children of the corresponding new vertex away from the parent is therefore \(0,3,1\) with these probabilities.
The choices are independent down the tree because the component meets distinct original vertices, the direction of arrival is determined before reading the new vertex, and the law is the same in every direction.
The root cycle containing \(a\) has the same length law and all its incident edges lead to children.

For \(0<\theta<1\) the nonroot offspring generating function satisfies
\[
       f(s):=2t+(1-3t)s+ts^3,\qquad
       f(s)-s=t(1-s)^2(s+2),\qquad f'(1)=1 .
\]
The iteration argument gives extinction almost surely.
The root has mean two children, so every positive generation has mean two.
The expected number of edges is therefore infinite.
Since every edge is paired, \(L\) equals twice the number of edges of this finite component, proving divergence in (9).
If \(\theta=0\) or \(1\), every vertex uses \(\beta\).
Every new vertex then has degree two and the component is an infinite path, so \(X_3=1\).
This proves the second assertion of (3).

### The two scopes of the integrality tests

The groups \(W_d\) are generated by \(a,b\) and a finite generating set in the identity lamp \(H^d\), so \(G_d\) is finitely generated.
When \(H\) is torsion-free, so are \(B_d\), \(W_d\) and \(G_d\), by projection to the free and cyclic factors.
[Right-coset replication](../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves traces, supports and actual affiliated inverses, hence also relative inverses.
Thus each of the two proposed coefficient rings on \(H\) maps to the corresponding ring on \(G_d\).
In either case \(I-rzc_d\) has entries there and is boundedly invertible since \(r<1\).
The scalar Gram argument used for (7) keeps the entries of the inverse in that ring as well.

On a fixed \(H\), integrality is equivalent to \(R_{\mathbb C}(H)\) having only the projections \(0,1\).
Indeed a projection \(p\) in that ring has a system (4) over \(\mathbb CH\) encoding \(y=px\), by the same graph construction.
Its trace is the nullity of that system minus the nullity after imposing \(y=0\).
To see this, project the Hilbert kernel to \(y\) and take the dimension of the closed image by polar decomposition.
The image of the corresponding affiliated module is exactly \(pL^0(\mathcal N(H))\), so its Hilbert support is \(p\).
Integrality therefore forces \(\tau_H(p)\in\{0,1\}\), which implies \(p\in\{0,1\}\) by faithfulness.
Conversely, if there are no other projections, both supports of each nonzero element of \(R_{\mathbb C}(H)\) equal one, so its relative inverse is a two-sided inverse.
Gaussian elimination over this division ring reduces any matrix over \(\mathbb CH\) to an identity block and zeros.
The invertible row and column transformations preserve affiliated rank by [rank calculus](../audits/literature/MSY23/Yin_U004.md#msy23-u004), giving integer nullity.
The second assertion of (3) now proves the fixed-group test.

Under universal integrality \(D_{\mathbb Q}(H)\subset R_{\mathbb C}(H)\) has only the same two projections.
For \(p=0\), \(X_2=(1-(rz)^4)^{-1}\), and for \(p=1\), \(X_2=1\).
Both cases have \(X_3=1\).
All these values belong to \(D_{\mathbb Q}(G_d)\).
Conversely, if integrality fails anywhere, the [finite-support reduction](../tasks/Yin_T_A0001_v1.md#reduction-to-finitely-generated-groups) and the [range theorem, part 2](../claims/Yin_C_A0248_v2.md#statement) with the singleton set \(\{1/3\}\) supply a finitely generated torsion-free \(H\) and an orthogonal projection \(p\in D_{\mathbb Q}(H)\) of trace \(1/3\).
The group supplied by the theorem may differ from the original group.
By (3) both expectations then lie outside the respective regular closures over bounded coefficients.
For the fixed-group test any projection other than \(0,1\) already makes the second test fail.
Since
\[
        D_{\mathbb Q}(G_d)\subseteq D_{\mathbb C}(G_d)
        \subseteq R_{\mathbb C}(G_d)
        \subseteq \mathscr R(\mathcal N(W_d)),
\]
the failures persist for all these smaller rings.
The [finite-rank criterion](../claims/Yin_C_A0131_v1.md#statement) identifies solvability of the unrestricted equation with membership in \(R_{\mathbb C}(G_d)\).
Hence these examples cannot disprove the proposed deletion in A0003, which requires a solution outside the division closure.

### Examples and coefficient restrictions

For \(H=C_3=\langle u\rangle\) take \(p:=(1+u+u^2)/3\).
It is a projection of trace \(1/3\) and \(c_2\) is over \(\mathbb Q W_2\).
Use the maximum column sum of entrywise \(\ell^1\)-norms, a submultiplicative matrix norm.
In each column of \(c_2\) the two terms have norms \(\|1-p\|_1=4/3\) and \(\|p\|_1=1\).
Thus \(rzc_2\) has norm \(7/24<1\) and the resolvent series converges absolutely in this matrix norm.
Discarding coefficients outside \(B_2\times\langle z\rangle\) is contractive in \(\ell^1\).
This gives an absolutely summable \(X_2\) outside even \(\mathscr R(\mathcal N(W_2))\).

For \(H=\mathbb Z\), take \(p\) to be the indicator of an arc of normalized length \(1/3\) under Fourier transform, as in [Lehner, Neuhauser and Woess, Section 4.A](../literature/pdf/LNW08/arxiv-v2.html#S4.SS1) and the [torsion-free path model](../claims/Yin_C_A0005_v2.md#torsion-free-realization-in-the-von-neumann-algebra).
Now \(W_2\) is torsion-free and \(c_2\) has only finitely many free-group coordinates.
The initial lamp projection lies outside \(R_{\mathbb C}(\mathbb Z)\), since this closure is the field of rational functions on the circle up to almost-everywhere equality.
Indeed every nonzero Laurent polynomial vanishes on only a null set and the field of fractions is already \(*\)-regular.
Thus the arc does not supply the required rational lamp in a torsion-free group.

Here the choice of ambient coefficient algebra matters even off the critical probability.
For every arc of measure \(0<\theta<1\) the finite orbit lengths have unbounded support, since each prescribed finite path starting at the root has positive probability of being its entire open component.
For the abelian algebra \(\mathcal N(B_2)\), each nonzero \(\pi_l\) is central.
Testing (1) on \(e=\pi_l\) would give \(l\le h\).
Therefore \(X_2\notin\mathscr R(\mathcal N(B_2))\) for all these arcs, even when (3) places it in \(\mathscr D(\mathcal N(W_2))\).

### Provenance and source scope

This is a project deduction for Yin on 2026-12-12 UTC.
A strategy delegate proposed the critical edge-lamp resolvent and a research delegate developed the first moment criterion, the two probability regimes away from criticality and the construction using three lamps at each vertex.
The earlier [window obstruction](../claims/Yin_C_A0395_v1.md#matrix-realizations-in-the-height-test) concerned rational unitaries.
The proof here allows auxiliary variables without unique lifts and gives a converse over all bounded coefficients.

We accept the comparison theorem for the matrix algebra used above.
In the [338-page author draft](../audits/literature/AP18/readme.md#yin-edition) the statement and proof of Theorem 2.4.8 on printed page 38 were inspected with Lemmas 2.4.6–2.4.7 on pp. 37–38.
The proof matches equivalent subprojections maximally and separates the two unmatched remainders by their disjoint central supports.
The factor case alone, recorded in [the earlier comparison note](../audits/literature/AP18/Yin_U004.md#statement-and-use), would not justify (1) with arbitrary center.
The inspected passages of Lehner, Neuhauser and Woess, Chapuy, and Grimmett, Holroyd and Kozma cited above supply the models and attribution for the elementary arguments given here.
We use no conclusion on random-walk spectra, map enumeration or percolation of the complement of an infinite cluster.

## Assessment history

### Decision tree-tests

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:07 |
| status | open |
| reason | The proposed criterion with central projections and both tree constructions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First moment criterion, both tree tests, fixed and universal integrality equivalences, coefficient examples and the finite-rank limitation. |
| argument | [Argument](#argument) | Equations (4)–(9), the finite matrix realization, traversal of the trees, branching laws and the arithmetic consequences. |
| dependency | [Affiliated rank](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Support, affiliated inversion and invariance of matrix rank under invertible transformations in a finite tracial algebra. |
| dependency | [Relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the regular closure by adjoining relative inverses with the inherited involution. |
| dependency | [Auxiliary equations](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | The graph construction on right affiliated modules, applied over the Laurent algebra and over the group ring. |
| dependency | [Interval compression](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | The finite-height trace argument, extended here to arbitrary bounded coefficients. |
| dependency | [Orthogonal coefficients](Yin_C_A0395_v1.md#scalar-multipliers-and-finite-windows) | The window exclusion argument for the initial and final ranges, extended here to rectangular matrices and auxiliary kernels. |
| dependency | [Projection comparison](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 on central summands of the matrix algebra to place all copies of the input supports. |
| dependency | [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Inversion of an injective bounded square matrix over an adjoint-closed subring by scalar affiliated inverses. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of traces, supports and inverses when passing to lamp groups and wreath products. |
| dependency | [Range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 supplies a projection of trace one third in the rational division closure of a possibly different finitely generated torsion-free group. |
| dependency | [Finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation detects complex regular closure in the finitely generated group under consideration. |

### Decision reviewed-tree-tests

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:16 |
| status | proved |
| reason | Independent review confirms the exact first moment bound on all central cuts, its realization, both tree computations and the separate fixed and universal tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First moment criterion, both tree tests, fixed and universal integrality equivalences, coefficient examples and the finite-rank limitation. |
| argument | [Argument](#argument) | Equations (4)–(9), the finite matrix realization, traversal of the trees, branching laws and the arithmetic consequences. |
| dependency | [Affiliated rank](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Support, affiliated inversion and invariance of matrix rank under invertible transformations in a finite tracial algebra. |
| dependency | [Relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the regular closure by adjoining relative inverses with the inherited involution. |
| dependency | [Auxiliary equations](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | The graph construction on right affiliated modules, applied over the Laurent algebra and over the group ring. |
| dependency | [Interval compression](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | The finite-height trace argument, extended here to arbitrary bounded coefficients. |
| dependency | [Orthogonal coefficients](Yin_C_A0395_v1.md#scalar-multipliers-and-finite-windows) | The window exclusion argument for the initial and final ranges, extended here to rectangular matrices and auxiliary kernels. |
| dependency | [Projection comparison](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 on central summands of the matrix algebra to place all copies of the input supports. |
| dependency | [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Inversion of an injective bounded square matrix over an adjoint-closed subring by scalar affiliated inverses. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of traces, supports and inverses when passing to lamp groups and wreath products. |
| dependency | [Range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 supplies a projection of trace one third in the rational division closure of a possibly different finitely generated torsion-free group. |
| dependency | [Finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation detects complex regular closure in the finitely generated group under consideration. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0344_v1.md#tree-tests) | Whole first moment criterion and both conditional expectation tests, with source checks, endpoints and the scope of the torsion-free implications. |

## Current assessment

[Selected decision](#decision-reviewed-tree-tests)
