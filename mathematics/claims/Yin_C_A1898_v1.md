---
author: Yin
---

# Paths with two terms at each step of a fixed convolution matrix

A delegated researcher for Yin developed this argument on 26 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I added the summed estimate over all inputs and outputs on the original group.

The [subdivided matrices of C1765 (3)](Yin_C_A1765_v1.md#losses-at-growing-sizes) give superlinear negative logarithms on torsion-free groups.
Could one realize their long paths using vectors that change direction at successive cosets of a fixed convolution matrix?
At an input we allow any vector on which only two terms act, and at an output we let two terms cancel.
The terms may have matrix coefficients of arbitrary rank.
Injectivity forces all sufficiently long paths of this kind to pass through a fixed square block with nonnegative logarithm.
The block has a uniform power bound on small singular values.
Both conclusions use the group action on the terms and hold without a rank conjecture.

## Statement

Fix \(k,r\ge1\) and matrices \(A_1,\ldots,A_r\in M_k(\mathbb Z)\).
Use the template
\[
             X(g)=\sum_{i=1}^r A_i g_i
\]
on \(\mathbb C^k\otimes\ell^2(G)\) for any torsion-free discrete group \(G\) and \(g_i\in G\), acting by left convolution.
Terms are indexed before collecting equal labels, so one can also start with a fixed decomposition into terms with repeated labels.
Assume the template has at least one injective evaluation.
The conclusions below concern every injective evaluation.
Write \(\mathrm t=\operatorname{Tr}_k\otimes\tau_G\), using the appropriate size in each occurrence, and set
\[
     b_T(s)=\mathrm t\mathbf1_{(0,s]}(|T|),\qquad
     \mathcal P_G(T)=\int_{(0,\infty)}\log s\,
                           d\mathrm t\mathbf1_{[0,s]}(|T|).
\]

Put \(F=\mathbb C^k\), let \(e_i:F\to F^r\) be the \(i\)-th inclusion and set
\[
              Au=(A_i u)_{i=1}^r,\qquad
              \beta((x_i)_i)=\sum_i x_i .
\]
A path has successive pairs \((i,x)\) with \(1\le i\le r\) and \(x\in F\).
Its steps alternate between the following two relations, each used in either direction and with \(i\ne j\).

* An input step from \((i,x)\) to \((j,y)\) requires \(Au=e_i x+e_j y\) for some \(u\in F\).
* An output step from \((i,x)\) to \((j,y)\) requires \(x+y=0\).

Zero values are allowed.
A path of radius \(a\) has positions \(-a,\ldots,a\) and center \(0\).
The step to the right of the center can always be taken to be an input step by reversing the path.

There is a construction over \(\mathbb Q\), depending only on the matrices \(A_i\), with the following conclusions.

1. For \(a=3rk+1\), every center of a path of radius \(a\) has the same index and value as the center of some doubly infinite path.
   If its value is nonzero, its possible doubly infinite index sequences, oriented as above, belong to a fixed finite set of periodic sequences of period at most \(rk\).
   The vectors themselves need not be periodic.
   The input step adjacent to the center uses \(u\) in a fixed rational subspace \(U\subset F\).
   Here and below a rational subspace means the complex span of a subspace defined over \(\mathbb Q\).
2. There is a rational subspace \(V\subset F\) with \(\dim V=\dim U\) and \(A_iU\subset V\) for every \(i\).
   In integral unimodular bases adapted to \(U,V\), the template is block upper triangular with a square restriction \(B:U\to V\) and a square quotient \(Y:F/U\to F/V\).
   Both diagonal blocks are injective at the evaluations in question.
   For \(m=\dim U>0\),
   \[
        \mathcal P_G(X)=\mathcal P_G(B)+\mathcal P_G(Y),\qquad
        0\le \mathcal P_G(B)<\infty,\qquad
        b_B(s)\le C s^{1/m}\quad(0<s\le1).                         \tag{1}
   \]
   The constant is independent of \(G,g\).
   An empty block contributes zero logarithm and zero spectral mass.
3. Repeat this construction on successive integral quotients as long as \(U\ne0\).
   The final quotient \(Z\), if nonempty, admits no path of its corresponding radius with nonzero center.
   On this quotient the norm of the center of any attempted path of that radius is at most a fixed constant times the Euclidean norm of all its equation errors, also after tensoring with any Hilbert space and allowing unitary translations along the path.
   The [error estimate](#errors-on-a-path) also gives the distance of the original central input to \(U\).
   The entire removed block of size \(m_*>0\) satisfies (1) with \(m_*\) in place of \(m\) and \(Z\) in place of \(Y\).

4. On the final nonempty quotient write \(Z=\sum_{i=1}^{r'} B_i g_i\) and for a list of vectors put
   \[
        d((y_i)_i)=\min_{|J|\le2}\sum_{i\notin J}\|y_i\|^2.
   \]
   For any square-summable input \(\xi\), also with an auxiliary Hilbert space, and \(y_{i,h}=B_i\xi(h)\), there is a uniform estimate
   \[
       \|\xi\|^2 \le C_Z\left(\|Z\xi\|^2+
             \sum_{h\in G} d((y_{i,h})_i)+
             \sum_{h\in G} d((y_{i,g_i^{-1}h})_i)\right).                     \tag{7}
   \]
   In particular a unit vector with small output must carry a definite total squared norm outside the two largest terms at the input or output sites.

All constants here are for fixed coefficients and fixed choices of bases.
If the quotient is empty, the sign and the power bound apply to \(X\) itself.
The sign in (1) is for the integral bases specified there.

## Argument

### Two decompositions of the coordinate spaces

Injectivity at one evaluation gives
\[
         A\ \text{injective},\qquad
         \dim L\le \dim \sum_i A_i L\quad(L\subset F).              \tag{2}
\]
Indeed \(X\) maps \(L\otimes\ell^2(G)\) into \((\sum_i A_i L)\otimes\ell^2(G)\), and its polar partial isometry on that domain equates its dimension to the dimension of the closed range.
A common kernel of the \(A_i\) would also contradict injectivity.

Let \(W_i(t)\) be the span of the values possible at index \(i\) at the center of paths of radius \(t\), with the span of an empty set taken to be zero.
These spaces are rational by solving the linear equations for each of the finitely many index sequences.
They decrease with \(t\), starting with \(W_i(0)=F\).
Choose \(0\le t\le rk\) with \(W_i(t)=W_i(t+1)\) for all \(i\), possible by counting the total dimension.
Write \(W_i=W_i(t)\), \(E_i=e_iW_i\), \(E=\bigoplus_i E_i\).
At this point no stabilization at later radii is assumed.

Use all paths of radius \(t+1\).
Each of the two steps adjacent to the center gives a vector \(e_i x+e_j y\) in \(E\), since both positions have radius at least \(t\).
Let \(D\) be the span of these vectors for the input steps and \(R\) their span for the output steps.
Each of \(D,R\) projects onto every \(E_i\), by the equality at \(t,t+1\).
Choose a basis of \(D\) among its displayed generators.
Each basis vector has at most two nonzero coordinate projections, and those projections span all \(E_i\).
Thus \(2\dim D\ge\dim E\), and the same holds for \(R\).

We have \(D\subset A(F)\cap E\) and \(R\subset\ker(\beta|_E)\).
Applying (2) to \(A^{-1}(A(F)\cap E)\) gives
\[
 \frac{\dim E}{2}\le\dim D\le\dim(A(F)\cap E)
 \le\dim\beta(E)\le\dim E-\dim R\le\frac{\dim E}{2}.               \tag{3}
\]
For the middle inequality each \(A_i\) takes the indicated input subspace into \(W_i\).
Consequently
\[
               D=A(F)\cap E,\qquad R=\ker(\beta|_E).
\]
In each chosen basis every vector has exactly two nonzero projections, and the projections in each \(E_i\) form a basis there.

Define \(P:E\to E\) by exchanging the two projections of each basis vector of \(D\), including their coefficients and signs.
Do the same for \(R\) to obtain \(Q\).
These are rational linear involutions with fixed spaces \(D\) and \(R\), respectively.
For rationality one may choose the original basis vectors from rational solutions of the path equations.
For any \(e_i x+e_j y\in D\) with \(i\ne j\), necessarily \(P e_i x=e_j y\).
Indeed the basis projections in every other coordinate are independent, so only basis vectors supported on \(\{i,j\}\) can enter its expansion.
The converse follows from \(P^2=I\) by adding the two vectors.
The same reasoning applies to \(Q,R\).
Thus every step whose endpoints lie in the prescribed coordinate spaces is exactly the corresponding involution, subject to the change of index.

### Stabilizing the possible index sequences

For an index sequence \(w=(i_j)_{-n\le j\le n}\) with adjacent indices distinct, let \(E_w\subset E\) consist of vectors at position zero satisfying the following conditions.
Starting with this vector, apply \(P,Q,P,Q,\ldots\) to the right and \(Q,P,Q,P,\ldots\) to the left.
At each \(j\), including zero, the resulting vector must lie in \(E_{i_j}\).
These are rational subspaces defined by linear inverse images.
They refer to the fixed space \(E\) of (3).

For a fixed \(n\), the sum of the \(E_w\) is direct.
Indeed, in a relation \(\sum_w v_w=0\) with \(v_w\in E_w\), apply the product of involutions taking position zero to a fixed \(j\).
It is the same invertible map for every word.
Project onto the individual \(E_i\) and invert the map to get a separate relation for each value of \(i_j\).
Repeat within these relations for all the other positions, leaving each summand zero.

Write \(\mathcal W_n=\{w:E_w\ne0\}\).
Each \(E_w\) contains the direct sum of the spaces for its extensions of radius \(n+1\).
The nonnegative integer
\[
             M_n=\sum_{w\in\mathcal W_n}(2\dim E_w-1)
\]
therefore decreases strictly unless every nonzero space has exactly one nonzero extension and that extension equals the whole space.
In fact, if a space of dimension \(d>0\) has \(h\) extensions of total dimension \(d'\), its decrease is \(2(d-d')+h-1\), positive also for \(h=0\).
Since \(M_0\le 2rk\), there is an \(n\le2rk\) with \(M_{n+1}=M_n\).

Fix this \(n\).
For \(w\in\mathcal W_n\), write \(\widehat w=(i_j)_{-n-1\le j\le n+1}\) for its unique nonzero extension.
Moving the center one step to the right and reversing the orientation gives
\[
        P E_w\subset E_{p(w)},\qquad p(w)=(i_{1-j})_{-n\le j\le n}.
\]
The reversal puts the input step on the right again.
This uses the extension at the far end, and the inclusion holds on the whole space because \(E_{\widehat w}=E_w\).
Moving left gives \(Q E_w\subset E_{q(w)}\) with \(q(w)=(i_{-1-j})_{-n\le j\le n}\).
Both new spaces are nonzero.
Applying \(P\) twice gives \(E_w\subset E_{p(p(w))}\), so directness forces \(p(p(w))=w\) and the original inclusion is equality.
The same reasoning applies to \(Q,q\).
Neither permutation fixes a word, since the center changes index.

In particular any nonzero vector in \(E_w\) extends to a doubly infinite path by iterating the involutions.
All prescribed steps satisfy the original equations by (3), and a vector determines its next index uniquely since the \(E_i\) are disjoint off zero.
The graph on \(\mathcal W_n\) pairing words by \(p\) and by \(q\) is a union of even cycles, allowing a cycle with two parallel edges.
Following alternating edges traverses a cycle, so the index sequence has period bounded by \(\#\mathcal W_n\le \dim E\le rk\).

In an original path of radius \(a\), all positions within radius \(n+1\) of the center have radius at least \(t\), hence lie in the prescribed coordinate spaces.
The center therefore lies in the appropriate \(E_w\).
If it vanishes, both of its adjacent values vanish by the involutions and the central input is zero by (2).
For \(r\ge2\) a doubly infinite path of zero values is always available, and for \(r=1\) there is no path of radius one.
For a nonzero center the extension just proved agrees with the original path throughout this central interval.
In any doubly infinite path every position already lies in the prescribed coordinate spaces, so this also proves the period assertion for all such paths with nonzero center.
For example \(2g_1+g_2\) is invertible by a geometric series after factoring out \(2g_1\).
The input step takes \(x\) at index one to \(x/2\) at index two, and the output step returns to index one with value \(-x/2\).
The indices repeat while the nonzero values do not.

### A square block from each cycle

Let \(E'=\bigoplus_{w\in\mathcal W_n}E_w\).
For a cycle \(c\) let \(E^c\) be the sum over its words, and define
\[
        U_c=A^{-1}(D\cap E^c),\qquad V_c=\beta(E^c).
\]
Within a cycle all word spaces have a common dimension \(d_c>0\).
If there are \(2l_c\) words, the fixed space of \(P\) on this cycle is the direct sum, over its \(p\)-edges, of the spaces of pairs \(z+Pz\) with \(z\) in one endpoint space.
Each has dimension \(d_c\).
By (3) and injectivity of \(A\), \(U_c\) has dimension \(l_cd_c\).
The kernel of \(\beta\) on \(E^c\) is the corresponding direct sum of fixed spaces for \(Q\) on the \(q\)-edges.
Thus \(V_c\) also has dimension \(l_cd_c\).
Moreover, \(\beta\) identifies each endpoint space of a \(q\)-edge isomorphically with the image of that edge.
The two restrictions are related by \(\beta Qz=-\beta z\) on either endpoint.
The images of the different \(q\)-edges are independent, even across cycles, since \(\ker(\beta|_{E'})\) is the direct sum of the individual edge kernels.

It follows that \(U=\bigoplus_c U_c\) and \(V=\bigoplus_c V_c\) have equal dimension.
Each \(E^c\) is invariant under the coordinate projections because each \(E_w\) is supported on just one coordinate.
For \(u\in U_c\), \(A_i u=\beta(e_i A_i u)\) therefore belongs to \(V_c\).
For the central input step above, \(Au\) is zero or a pair \(z+Pz\) on one cycle.
This proves the assertion about the central input.
The construction is nonempty whenever a path of the stated radius has nonzero center, and conversely each nonzero cycle supplies such a path.

Choose rational bases using the \(p\)-edges as input spaces and the images of the \(q\)-edges as output spaces.
For the restriction \(U_c\to V_c\) the resulting matrix has the following form.
Each word \(w\) is incident to one input and one output edge, giving an invertible constant \(d_c\)-square matrix times \(g_{i_0(w)}\) between them.
Indeed the projection of \(z+Pz\) to either endpoint is an isomorphism and \(\beta\) is an isomorphism there onto the indicated output.
If two words join the same input and output, their terms are added.
The bipartite graph of these incidences is again a cycle, now with the former edges as vertices.

#### Integer bases and triangular logarithms

Order the cycles.
Take the flags of partial sums of \(U_c\) and of \(V_c\) in this order.
For either flag its intersections with \(\mathbb Z^k\) are primitive lattices of the required ranks, since the spaces are rational and any integral vector with a positive multiple in a space belongs to that space.
A basis of each lattice extends to one of the next, including the final ambient lattice, since the quotient is finitely generated torsion-free abelian and hence free.
This gives integral unimodular input and output bases.
In these bases all coefficient matrices are block upper triangular, with an integral diagonal block \(B_c\) for each cycle and a final integral quotient \(Y\).
The block \(B_c\) is the map on successive flag quotients.
The rational direct sums identify it with the incidence matrix above up to fixed invertible rational changes of basis on the two sides.
The changes need not be unimodular.

At an injective evaluation the first diagonal block is injective.
The whole matrix has dense range by polar decomposition and finiteness of the summed trace on a square matrix.
Projecting the range onto the remaining output coordinates gives dense range for the remaining square quotient, so that quotient is injective as well.
Repeat to see that all diagonal blocks are injective.
We can thus use the ordinary logarithm throughout, allowing value \(-\infty\).
By [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) the initial unimodular changes contribute zero logarithm.
By [the triangular identity with the trace weights restored](../audits/literature/HS07/Yin_U001.md#block-trace-weights), the summed logarithm is the sum of the diagonal logarithms.
No inverse of an operator with small singular values is used.

### The sign on an integral cycle block

Work first in the rational incidence bases.
Delete one edge of the incidence cycle to obtain a spanning tree.
Choose a group element \(h_v\) at each vertex, starting with the identity at a root and imposing \(h_b=g_i h_a\) along every tree edge from an input \(a\) to an output \(b\) labelled \(g_i\).
Multiply each block row on the left by \(h_b^{-1}\) and each block column on the right by \(h_a\).
These operations are unitary and leave every tree label trivial.
The remaining edge has label \(w(g)=h_b^{-1}g_i h_a\), a fixed word in the formal labels.
The resulting matrix is \(L_c(w(g))\), where \(L_c(z)\) is a rational matrix polynomial with only this one \(d_c\)-square contribution carrying \(z\).
The determinant polynomial \(f_c(z)\) has degree at most \(d_c\) and \(f_c(0)\ne0\).
Indeed the remaining tree is a path on an even number of vertices, and eliminating a leaf with its unique neighbor uses an invertible constant block and leaves an even path.
This includes the two-edge cycle.

If \(w(g)=e\), the logarithm of \(L_c(w(g))\) is the same as for all labels trivial.
If \(w(g)\ne e\), it has infinite order, so the spectral law of the absolute value is obtained by integrating the finite singular laws of \(L_c(z)\) over the circle with normalized arc measure.
This follows by decomposing into right cosets of the cyclic subgroup and using Fourier series on that subgroup, as in [C1762](Yin_C_A1762_v1.md#finite-and-cyclic-representations).
The formal word \(w\) in the free group on \(r\) generators is then nontrivial and also of infinite order.
Consequently in this case the law agrees with that obtained by substituting the free generators.

Return to the integral block \(B_c\).
The two fixed basis changes between \(B_c\) and the rational incidence matrix contribute the same additive constant to the ordinary logarithm at either evaluation, namely the sum of the logarithms of the absolute determinants of the two change matrices in the chosen direction.
The comparison evaluation is injective by the equality of the laws in incidence bases.
Thus
\[
  \mathcal P_G(B_c(g))=
  \begin{cases}
     \mathcal P_{\{e\}}(B_c(e,\ldots,e)), & w(g)=e,\\
     \mathcal P_{F_r}(B_c(a_1,\ldots,a_r)), & w(g)\ne e,
  \end{cases}                                                       \tag{4}
\]
where \(a_i\) are the free generators.
The change matrices need not preserve singular laws in the integral bases.
It is essential to make the comparison for each integral diagonal block separately, since some loop words can be trivial while others survive.

The first value in (4) is nonnegative by the ordinary integral determinant.
For the second use the [finite permutation construction of C1574](Yin_C_A1574_v1.md#the-mass-estimate) and the [integral estimate of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
Specifically, extend the partial left translations on the radius \(N\) ball of the free group to permutations of the ball.
The regular action of the finite group generated by these permutations detects every nontrivial reduced word of length at most \(N\), since that word moves the center in the original permutation action.
After division by the group order, the finite singular laws converge weakly by moments of the Gram matrices and the common norm bound.
The product of the positive Gram eigenvalues is a positive integer by the characteristic polynomial.
Hence the finite logarithms omitting zero are nonnegative.
The kernel masses tend to zero by weak convergence and injectivity in the free group.
For \(0<\epsilon<1\), the integrals of \(\log\max(s,\epsilon)\) are bounded below by the kernel mass times \(\log\epsilon\).
Pass first to the weak limit and then let \(\epsilon\) decrease to zero by monotone convergence after subtracting from a common upper bound.
This proves the sign in (4).
Boundedness gives finiteness from above.

### Uniform small singular value bounds

In incidence bases the case \(w(g)=e\) uses just one constant invertible matrix whenever it occurs at an injective evaluation.
For the circle case write \(m_c=l_cd_c\) and let \(K_c\ge1\) bound the norm of \(L_c(z)\) on the circle.
A singular value at most \(s\) implies
\[
                    |f_c(z)|\le K_c^{m_c-1}s .
\]
As in [C1762](Yin_C_A1762_v1.md#positive-singular-mass), a nonconstant polynomial of degree \(h\le d_c\) with leading coefficient \(a_h\) then has a root within distance \((K_c^{m_c-1}s/|a_h|)^{1/h}\) of \(z\).
A disk of radius \(\delta\) meets the unit circle in normalized length \(O(\delta)\) by the chord bound.
A nonzero constant polynomial gives a gap directly.
Counting at most \(m_c\) singular values per point gives a bound \(C_c s^{1/d_c}\) for \(0<s\le1\).

Fixed invertible changes on the left and right affect only the constant.
In detail, for \(L'=S L T\) with \(S,T\) boundedly invertible, the image under \(T\) of the spectral subspace for \(|L'|\le s\) has the same dimension and on it \(L\) has norm at most \(\|S^{-1}\|\|T^{-1}\|s\).
The dimension is bounded by the mass of \(|L|\) up to that threshold, since intersection with the strictly higher spectral subspace is zero.
All matrices considered here are injective.
This proves \(b_{B_c}(s)\le C'_c s^{1/d_c}\), increasing the constant at thresholds above one if needed.

The same argument allows us to assemble all successively removed blocks in integral bases.
Call the resulting upper triangular matrix of size \(m_*>0\) \(B_*\), with diagonal blocks \(B_c\) indexed in order over all stages.
All off-diagonal operator norms have fixed bounds from their coefficients.
Put \(D_*=\sum_c d_c\le m_*\).
For \(0<v\le1\) restrict each input coordinate block to the spectral subspace of its own \(|B_c|\) above \(v^{d_c}\).
The direct sum of these subspaces has codimension at most \(C v\).
On it, for \(y=B_*x\), backward substitution gives
\[
       \|x_c\|\le v^{-d_c}
               \left(\|y_c\|+\sum_{j>c}\|(B_*)_{cj}\|\|x_j\|\right),
       \qquad \|x\|\le K v^{-D_*}\|y\|.
\]
The last estimate follows by induction from the last block, since each \(v^{-d_j}\) occurs at most once in each term.
The spectral subspace of \(|B_*|\) up to \(v^{D_*}/(2K)\) therefore has dimension at most \(Cv\).
Substituting \(v=(2Ks)^{1/D_*}\) for small \(s\) and using the size bound for larger \(s\) yields
\[
                    b_{B_*}(s)\le C' s^{1/D_*}\quad(0<s\le1).        \tag{5}
\]
This implies the asserted bound with \(m_*\), and applies already to the first removed block \(B\).
If all blocks are removed, the initial and subsequent integral changes of basis are fixed invertible matrices, so (5) transfers to \(X\).
The logarithms of the removed blocks add and each satisfies (4).

### Errors on a path

For one fixed index sequence of radius \(a\), allow arbitrary vectors \(x_j\in F\) at the positions and a vector \(u_j\in F\) on each input step from \(j\) to \(j+1\).
Let \(H\) be the linear map stacking the residuals
\[
  Au_j-e_{i_j}x_j-e_{i_{j+1}}x_{j+1}
       \quad\text{on input steps},\qquad
  x_j+x_{j+1}\quad\text{on output steps}.
\]
Write \(\xi\) for the full list of variables and \(u_0\) for the central input after orientation.
Let \(W_i'\subset W_i\) be the sum, in coordinate \(i\), of the spaces \(E_w\) with central index \(i\) used in \(E'\).
For \(\xi\in\ker H\) the central value lies in \(W_{i_0}'\) and \(u_0\in U\).
Thus the linear map \(J\) taking their two orthogonal projections onto the respective complements vanishes on \(\ker H\).
It factors through \(H\), for instance by \(J=JH^\dagger H\) with the finite-dimensional relative inverse.
Taking a maximum over the finitely many index sequences gives
\[
       \operatorname{dist}(x_0,W_{i_0}')^2+
       \operatorname{dist}(u_0,U)^2\le C^2\|H\xi\|^2.                \tag{6}
\]
If there are no index sequences the assertion is vacuous.
The same factorization tensored with the identity proves (6) for Hilbert space coefficients, with the subspaces tensored accordingly.

More explicitly, one may replace each output residual by
\[
             (I_F\otimes S_j)x_j+(I_F\otimes T_j)x_{j+1}
\]
with arbitrary unitaries on the auxiliary Hilbert space.
Choose unitaries \(R_j\) on that space starting at the left endpoint.
Set \(R_{j+1}=R_j\) across an input step, applying the common unitary also to \(u_j\).
Across an output step set \(R_{j+1}=R_j S_j^{-1}T_j\).
The new untwisted residual is then the old residual multiplied on the Hilbert space factor by \(R_j S_j^{-1}\).
This preserves all norms and both distances.
In particular, for a coset realization one may use the translations by \(u_{gc}^{-1}g u_c\) in [C1416 (2)](Yin_C_A1416_v1.md#the-realizations), with \(u_c\) there denoting a coset representative.
The argument follows the path even when a position is visited repeatedly, since separate occurrences can be treated as separate variables for an upper bound.

If \(U=0\), there are no nonzero cycle spaces and hence \(W_i'=0\) for every \(i\).
Otherwise pass to the integral quotient when it is nonempty and repeat with its own coefficient matrices and radius.
One may delete all zero coefficient matrices before each new stage.
The size decreases at every nonempty removal.
This gives (6) with zero target subspaces on the final nonempty quotient.

### Summing the cost of the other terms

We prove (7) for a nonempty final quotient.
For \(r'=1\), injectivity forces the sole constant coefficient to be invertible, giving the assertion directly.
Otherwise draw an edge \((i,h)\) from input \(h\) to output \(g_i h\), carrying the value \(y_{i,h}\).
At each vertex keep two incident edges with largest norms and pair them, allowing ties to be settled separately at each vertex.
The total squared norm of all discarded incidences is the sum of the two \(d\)-terms in (7).
Pairing on the input side and on the output side gives two partial involutions on edges.

Starting with each edge as center, follow these pairings alternately for the radius of the final quotient in both directions, taking the input step first on the right.
At an input pairing use the actual \(\xi(h)\) as the input variable.
The squared error there is the sum of the squared norms of the discarded terms at that input.
At an output pairing the squared error is bounded by
\[
             2\|(Z\xi)(h)\|^2+2(r'-2)d((y_{i,g_i^{-1}h})_i)
\]
because the paired sum equals the full output minus the discarded terms.
When the current incidence is unpaired, continue that half of the path with zero values and zero input variables, always choosing a different next index.
The first such step costs just the squared norm of the discarded incidence and the subsequent steps cost zero.

Apply (6) on each resulting path, whose center is estimated against the zero space.
For each fixed direction and step number, reaching a real edge from the center before the first failure is an injective partial map, being a composition of partial involutions.
Thus a vertex can be charged for its paired step at most twice at that step number, and an unpaired incidence at most once.
The radius is fixed.
Summation therefore bounds \(\sum_{i,h}\|y_{i,h}\|^2\) by a constant times the parenthesis in (7).
Finally \(\sum_i B_i^* B_i\) is strictly positive in the finite-dimensional input space by (2), so the left side controls \(\|\xi\|^2\).
This gives (7), independently of the size of the support of \(\xi\).
The estimate permits branching with substantial norm at regularly occurring sites and gives no spectral gap from (7) alone.

### Consequences and limits for the determinant questions

For an injective evaluation the resulting logarithm is the sum of a finite nonnegative term and the logarithm of the final quotient.
Consequently any divergence must persist on that quotient, as must unbounded negative values along a fixed template.
With bounded size and total integral coefficient sum there are only finitely many initial coefficient lists if one uses one term per distinct group label with nonzero coefficient.
One may fix the integral bases for each list throughout the construction.
Thus the sizes and coefficient sums of the resulting quotients remain bounded in terms of the initial bounds.

For the individual question, [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) reduces finiteness on the torsion-free class to injective positive integral Gram matrices.
For the uniform question, [C1397 (2)](Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question) supplies the reduction to injective square matrices at the level of existence of common finite bounds.
Together with the argument here, either question can therefore be tested on injective integral templates whose paths at the stated radius have zero central value.
Any bound on the full class applies to the test class by restriction.
The quotient need not be positive.
The comparison never applies the ordinary triangular logarithm identity to a singular evaluation with zero omitted.

The [coset obstruction of C1416](Yin_C_A1416_v1.md#recognizing-a-large-coefficient-within-a-large-class) uses local incidence bijections away from marked positions in realizations of specified sparse pencils.
Here the input directions can vary along a path and there is no assumption of a local bijection or a fixed choice of active terms.
On the other hand, (6) charges all the unused input components and the full two-term output residual.
It need not be small when other terms participate in cancellation.
A construction allowing three or more active terms at short intervals, or using the remaining quotient to cancel outputs from the removed block, is not excluded by the path estimate.
For example, in a scalar template with at least three nonzero terms the input equation already forces \(u=0\), so this argument removes no part of the template.
No lower bound for the general quotient has been obtained.

## Current assessment

[Selected decision](#decision-reviewed-two-term-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:21 |
| status | open |
| reason | The algebraic decomposition, analytic estimates and determinant applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Periodic index sequences, integral blocks, positive spectral estimates, the final quotient and the global bound on discarded terms. |
| argument | [Argument](#argument) | Space and word decompositions, integral flags, logarithms, power bounds, paths with errors, summation and consequences for both torsion-free questions. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary logarithms under fixed invertible basis changes on either side. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Block triangular logarithms with the summed trace, including a possible infinite loss. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic representations and polynomial sublevel estimates. |
| dependency | [C1574](Yin_C_A1574_v1.md#decision-reviewed-common-cut) | Finite permutation images of the free generators. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral finite matrices and weak limits for the free group comparison. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The individual finiteness reduction to injective Gram matrices. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | The conclusion after (2) for the uniform question on torsion-free groups. |
| dependency | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | The coset translations and the scope of the earlier incidence test. |
| dependency | [C1765](Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | The motivating long subdivisions in (3) at growing matrix sizes. |

### Decision reviewed-two-term-paths

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:24 |
| status | proved |
| reason | I accept all four parts with R1862 after checking the matching involutions, the change to integral flags, the comparison for each loop and the summation over partially paired edges. The remaining quotient admits more general cancellations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Periodic index sequences, integral blocks, positive spectral estimates, the final quotient and the global bound on discarded terms. |
| argument | [Argument](#argument) | Space and word decompositions, integral flags, logarithms, power bounds, paths with errors, summation and consequences for both torsion-free questions. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary logarithms under fixed invertible basis changes on either side. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Block triangular logarithms with the summed trace, including a possible infinite loss. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic representations and polynomial sublevel estimates. |
| dependency | [C1574](Yin_C_A1574_v1.md#decision-reviewed-common-cut) | Finite permutation images of the free generators. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral finite matrices and weak limits for the free group comparison. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The individual finiteness reduction to injective Gram matrices. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | The conclusion after (2) for the uniform question on torsion-free groups. |
| dependency | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | The coset translations and the scope of the earlier incidence test. |
| dependency | [C1765](Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | The motivating long subdivisions in (3) at growing matrix sizes. |
| review | [R1862](../audits/reviews/Yin_R_A1862_v1.md#finding) | Independent review of every assertion and argument, including (7), the integral sign and both reductions. |
