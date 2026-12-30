---
author: Yin
---

# Failure of linear soficity for diffuse hyperbolic groups with stable finiteness over all stably finite coefficients

On 30 December 2026 UTC I tested the fixed supports of [C2484](Yin_C_A2484_v1.md#statement) under the geometric and ring hypotheses of [C755](Yin_C_A0755_v1.md#statement).
This concerns finite matrix approaches to [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
Two sets of directions give two high-girth projections.
The combined incidence graph can have short cycles, so the length argument uses **both** projected trees and the positions of their leaves.

## Statement

Fix a prime \(p\).
There are finitely presented diffuse torsion-free groups \(J,Q,H\) with the following simultaneous properties.

* \(J,Q\) are word-hyperbolic, each with a free normal subgroup and quotient a subgroup of \(\mathrm{GL}_4(\mathbb F_q[T])\) separated by finite \(p\)-group quotients for a power \(q\) of \(p\).
  The group \(Q\) is a quotient of \(J\), and \(H\) is a quotient of \(J\) and a central extension of \(Q\) by an infinite cyclic group \(\langle\zeta\rangle\).
* Every finite mixed product of these groups, with repetitions allowed, has stably finite group ring over **every** stably finite associative unital coefficient ring.
  Over a field these group rings are domains with only trivial units.
  The coefficients commute with group elements.
* Neither \(J\) nor \(H\) is linear sofic in the sense of [AP17, Definition 4.1](../literature/pdf/AP17.pdf#page=7).
  The finite estimates below apply over every field of characteristic zero or \(p\).
  The groups also admit injective square matrices over their integral group rings with strictly negative logarithm.

Here are parameters and stronger forms of the assertions.
Put
\[
  D=399,\quad q=p^e,\quad s=\lfloor q/(4D)\rfloor,\quad
  a=q s^D,\qquad b=3^{D-1}q^D,\qquad \beta=b/a .
\]
Choose \(q\ge8D\) so large that \(\beta\le1/64\).
This permits arbitrarily small \(\beta\) since \(s\ge q/(8D)\).
There are \(a\) distinct elements \(h_i\) of infinite order in \(J\) mapping to \(\zeta\) in \(H\).
For \(m\ge1\) set \(n_m=e m^D\).
Over \((\mathbb Z/p^m\mathbb Z)J\) we have
\[
   U_m V_m=\operatorname{diag}_{i=1}^{a}(1-h_i)\otimes I_{n_m},
    \qquad U_m\in M_{an_m,bn_m},\qquad V_m\in M_{bn_m,an_m}.          \tag{1}
\]
The two factors have entries supported on fixed finite sets \(S,T_0\subseteq J\), independent of \(m\).
In \(H\) the target becomes \((1-\zeta)I_{an_m}\).
On both groups the negative logarithm can be taken to be \(-m(a-b)n_m\log p\) at size \((a+b)n_m\), with the ordinary group trace summed on matrix diagonals.

Fix any field \(F\) as in the third assertion.
Write \(r\) for matrix rank divided by matrix size.
For at least \((1-16\beta)a\) of the \(h_i\), **every** assignment \(\phi\) of invertible matrices of a common finite size over \(F\) to \(S,T_0,ST_0,1\) and the \(h_j\), with \(\phi(1)=I\), satisfies
\[
     r(I-\phi(h_i))\ \le\ 16a\Delta(\phi),\qquad
     \Delta(\phi)=\sum_{g\in S,\ h\in T_0}r(\phi(g)\phi(h)-\phi(gh)).    \tag{2}
\]
In particular these \(h_i\) are killed by every homomorphism to a rank metric ultraproduct over \(F\).
In \(H\) one has the estimate of [C2485 (1)](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) with constant six for \(\zeta\) using the image support sets.
The proof gives no failure of integrality for regular rank, no claim of non-hyperlinearity, and no assertion about linear soficity of \(Q\).

## Argument

### Lines and faces

Use twice the point space and lines of [C755 (4)](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) over \(k=\mathbb F_q\).
In each copy a point is
\[
      P=I_2+\sum_{j=1}^{50}U^j P_j,\qquad P_j\in M_2(k),\quad U^{51}=0 .
\]
Use the first three affine coordinates
\(\pi(P)=((P_1)_{12},-(P_1)_{11},-(P_1)_{21})\), followed by the other entries.
Let \(w_u=(1,u)^{\mathsf T}\), \(N_u=w_u(-u,1)\) for \(u\in k\).
For fixed \(u\) the lines \(P(I_2+cU N_u)\), \(c\in k\), partition the points since \(N_u^2=0\).
The increments of the first three coordinates are \(c(1,u,u^2)\).
The point-line graph of all colors in one copy has girth greater than \(100\).
Indeed a simple cycle of length \(2j\le100\) gives a product of \(j\) such multipliers equal to \(I_2\), with all steps nonzero and successive colors distinct.
The coefficient of \(U^j\) is nonzero since each inner contraction in the product of successive \(N\)'s is a nonzero color difference.

Take pairs \(z=(P,P')\) with the **same first coordinate** \(t\), and write \(z=(t,x,y)\in k^D\) with \(199\) further coordinates from each copy.
For each \(u,v\in k\) use the lines
\[
        (P(I_2+cU N_u),\,P'(I_2+cU N_v)),\qquad c\in k .             \tag{3}
\]
These partition \(k^D\) for the given pair.
The first coordinate identifies a point on a fixed line.
In coordinates the line is \((t,x_0+t\alpha,y_0+t\gamma)\) as \(t\) varies.
At each point \(x_0,\alpha\) are determined by \(P,u\) alone, and \(y_0,\gamma\) by \(P',v\) alone.
For instance the increments in the first copy are linear in \(c\), and changing the base point on the line leaves the slope unchanged by \(N_u^2=0\).

Choose \(C\subset k\) of size \(s\) and put \(\mathcal D=C^D\).
Use vertices \(O_z,V_u,W_v\), all distinct, and edges
\[
       l_{z,u}:O_z\longrightarrow V_u,\quad
       r_{z,v}:O_z\longrightarrow W_v,\quad
       \xi_i:V_u\longrightarrow W_v ,
\]
where \(i\) indexes a line in (3) including its pair \(u,v\).
There is a triangle of boundary \(l_{z,u}\xi_i r_{z,v}^{-1}\) for each \(z,u,v\), with the unique appropriate \(i\) through \(z\).
The full complex gives \(Q\).
Omit the faces with \(z\in\mathcal D\) and \(u=v\) to obtain the complex for \(J\).
Take fundamental groups using one common spanning tree of the connected graph.
Write \(\lambda_{z,u},\rho_{z,v},\xi_i\) for the based edge elements, using the same letter for the last.
At the omissions set
\[
                         h_{z,u}=\xi_i^{-1}\lambda_{z,u}^{-1}\rho_{z,u}. \tag{4}
\]
For \(H\) add a central generator \(\zeta\) to the presentation of \(J\), imposing \(h_{z,u}=\zeta\) at every omission.
There is at least one omission, so \(\zeta\) lies in the image of \(J\) and the map to \(H\) is surjective.
Setting \(\zeta=1\) gives \(Q\).

### Two trees and a length bound

Give both complexes the right isosceles hyperbolic triangle metric of [Mghirbi and Douglas, §5.1](../literature/pdf/MD26b.pdf#page=12), with legs of length three meeting at \(O_z\).
Denote the hypotenuse length by \(A\) and a tip angle by \(\theta\).
Use the same length \(A\) even for an unused \(\xi_i\).
The link at \(O_z\) is simple bipartite because the two legs determine \(u,v\) and the line.
The link at \(V_u\) maps to the point-line graph of the **second** copy by sending \(l_{z,u}\) to \(P'\) and \(\xi_i\) to its projected line of color \(v\).
At a point this is locally injective since \(v\) distinguishes incident lines, and at a line it is locally injective since the coordinate \(t\) distinguishes points on the line.
Likewise at \(W_v\) use the first copy.
Every circuit at a tip therefore has more than \(100\) edges.
By [formula (5.1) and Lemma 5.1 there](../literature/pdf/MD26b.pdf#page=13),
\[
             \cosh A=\cosh^2 3,\qquad
             \sin\theta=(\cosh^2 3+1)^{-1/2}>1/12 .
\]
Thus all vertex links have angular girth at least \(2\pi\).
The remaining links and properness conditions are as in [C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links).
The closed faces are embedded, edge interior links consist of semicircles with the same endpoints or isolated directions, and there are finitely many shapes with locally finite lifts.
The same link condition and Cartan–Hadamard argument give a proper \(\mathrm{CAT}(-1)\) universal cover and free proper cocompact deck action.
The groups \(J,Q\) are torsion-free and word-hyperbolic.

We show that every essential loop has length at least **two**.
Suppose one has length less than two.
Use a finite concatenation of cell segments by joining a lift to its nontrivial translate, as in [C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links).
The open star of each tip contains its open ball of radius three by the distance to the opposite side in each incident face.
So the loop avoids the open balls of radius \(3/2\) about all tips, since otherwise the shorter arcs would place it in a contractible star.
At a crossing of a hypotenuse write \(\sigma\) for signed arclength from its midpoint, positive towards \(W\).
Then \(|\sigma|\le A/2-3/2\le3/2\).

With tips removed each block at \(O_z\), including its incident open hypotenuses, contracts to \(O_z\).
Distinct blocks meet only along open hypotenuses.
A path in an unused open edge alone cannot be essential.
Combine successive passages in one block and replace returns to the same edge by the segment on that edge, absorbing it into an adjacent passage.
As in C755 these replacements preserve the free homotopy class, do not increase length by geodesicity of lifted edge segments, and preserve the crossing bounds.
The reduced cyclic list consists of passages through blocks between distinct hypotenuses, with consecutive blocks distinct.
Each passage has length greater than \(79/1000\) by the single-block estimate in C755 using [MD26b (5.5)–(5.6)](../literature/pdf/MD26b.pdf#page=14).
Indeed each crossing direction in the apex link is at least the angle \(\eta\) of (5.5) from either endpoint of its link edge.
The two distinct edges thus give angle at least \(2\eta\), and the hinge comparison with both radii at least the altitude gives the stated bound.

The resulting cyclic walk of points \(z\) and lines \(i\) has length less than \(4/(79/1000)<100\).
Project this walk to each of the point-line graphs separately.
Both images are trees with edges, by the girth bound.
No line is a leaf of either tree since the distinct consecutive points on it have distinct \(t\)'s.
Choose a passage at each of two point leaves of the first tree.
It uses the same projected line on the way in and out, so \(u\) is unchanged and \(v\) must change since the two hypotenuses at this block are distinct.
For two leaves of the second tree \(v\) is unchanged and \(u\) must change.
These give **four distinct passages**.

Fold the whole complex onto one model triangle by vertex types.
This does not increase lengths.
Consequently any two crossing parameters differ by less than one, using the shorter arc of the loop and the distance between its folded endpoints.
A change of \(v\) inside a block requires meeting a leg from the apex to a \(V\)-tip, possibly at the apex itself.
Away from these legs and the deleted tips the \(W\)-index is locally constant.
The analogous assertion for a change of \(u\) uses the \(W\)-legs.
Writing \(f(x)=\operatorname{arsinh}(\sin\theta\,\sinh x)\) for \(x\ge0\), the two passage bounds for endpoints \(\sigma,\tau\) are
\[
  \begin{array}{ll}
      f(A/2+\sigma)+f(A/2+\tau) & \text{if }v\text{ changes},\\
      f(A/2-\sigma)+f(A/2-\tau) & \text{if }u\text{ changes}.
  \end{array}
\]
Indeed each term is the folded distance to the corresponding supporting geodesic by the hyperbolic right-triangle sine rule.

Pair each of the four positive-sign terms with a negative-sign term.
Their arguments average more than \(A/2-1/2\).
The function \(f\) is increasing and convex, since its second derivative is
\(\sin\theta\cos^2\theta\,\sinh x/(1+\sin^2\theta\,\sinh^2 x)^{3/2}\).
Thus the length is at least \(8 f(A/2-1/2)>2\).
For the strict bound \(A>5\) follows from \(\cosh 5<100<\cosh^2 3\), and \((\sinh 2)/12>\sinh(1/4)\) follows already from \(\sinh 2>10/3\) and \(\sinh(1/4)<0.26\) by the power series.
This contradiction proves the length claim.
All nontrivial translation lengths are at least \(2>\operatorname{arcosh}3\).
Apply the [midpoint criterion, MD26b Lemma 5.4](../literature/pdf/MD26b.pdf#page=14) to obtain diffuseness of \(J,Q\).

### The labeling and the omitted words

Here are the changes to the free group elimination of [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group).
Use an untruncated indeterminate \(T\) and
\[
   M(a_0,a_1,a_2)=
    \begin{pmatrix}-a_1&a_0\\-a_2&a_1\end{pmatrix},
 \qquad
   L_{z,u}=I_4+T N_u\otimes M(\pi(P')),\quad
   R_{z,v}=I_4+T M(\pi(P))\otimes N_v .
\]
Since \(N_u^2=N_v^2=0\) these are invertible over \(k[T]\).
On moving by \(c\) in (3) both are multiplied on the left by \(I_4+cT N_u\otimes N_v\), since \(M(1,t,t^2)=N_t\).
Thus \(X_i=L_{z,u}^{-1}R_{z,v}\) is constant on the line.
The group \(B\) generated by \(L,R\) is separated by finite \(p\)-group quotients by reduction modulo \(T^j\), using the successive additive matrix quotients from the identity constant term.

First impose only the face relations on the edge symbols, before setting tree edges to one.
Use \(K\) on symbols \(l(g,z,u),r(g,z,v),\xi(g,i)\), \(g\in B\), with words
\[
        l(g,z,u)\,\xi(gL_{z,u},i)\,r(g,z,v)^{-1}                     \tag{5}
\]
set to one at the retained faces.
Include all words, even at omissions, in the following assignment.
For the leading coefficient matrix \(D_g\ne0\) of \(g\), if \(D_g(w_u\otimes w_v)\ne0\), assign the middle generator of (5) to that word.
Any other word containing it has the same line and a different point on it, hence first index \(g'=g(I_4-cT N_u\otimes N_v)\) for \(c\ne0\).
Its degree is strictly greater, since \(D_g(N_u\otimes N_v)\ne0\).
In particular these assignments never coincide.

At fixed \(g,z\) the remaining pairs form a bipartite forest on rows \(u\) and columns \(v\).
A cycle would supply two rows each with two neighbors, killing a spanning set of \(k^4\) under \(D_g\).
Root each component and assign the leg generator farther from the root to each edge.
Order by increasing degree of \(g\), within a degree first the tree edges from roots outward and then the middle-generator cases.
Every assigned letter occurs just once in its word and all other letters there are unassigned or assigned earlier.
The degree levels are finite.
Solving recursively, with an independent new symbol on the right at each omission, gives inverse presentations as in C754.
Thus \(K\) is free with a basis containing every omitted word (5).

The left action of \(B\) translates the first index.
The map into \(K\rtimes B\) sends each edge generator to its symbol at index one paired with its label \(L,R,X\).
It takes face words to (5) at index one and has the left inverse forgetting indices and killing \(B\).
Use the [tree section of C754](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words), sending a based edge to the path to its tail, then the edge, then the inverse path from the base vertex to its head.
This embeds each of \(J,Q\) into the corresponding semidirect product, with free kernel over its matrix image by the subgroup property of free groups used in [C754](Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling).
The elements (4) are conjugates of inverses of omitted words.
In \(K_{\rm ab}\) their images are negatives of distinct basis elements, since conjugation in the semidirect product can only translate the first index of their basis classes.
This proves distinctness and infinite order.

Apply [the central identification in C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces).
In \(K_{\rm ab}\) identify all the omitted basis elements across all indices.
This quotient is \(B\)-equivariant, and the common class is fixed by \(B\) and has infinite order.
In the resulting semidirect product all \(h_{z,u}\) thus have the same central image of infinite order.
It follows that \(\zeta\) has infinite order in \(H\), and it generates the kernel over \(Q\).
The fiber argument of C756 gives diffuseness of \(H\).

For each stably finite coefficient ring the linear images have stably finite group rings by their finite quotients and [C753](Yin_C_A0753_v1.md#stable-finiteness-of-both-groups).
Apply [C744 v2](Yin_C_A0744_v2.md#separated-powers) to the free kernels and to the cyclic kernel over \(Q\).
Iterating with the preceding group ring as coefficients proves stable finiteness for the mixed products.
Diffuseness passes to products by first finding extremal points in a projection and then in its fibers.
Use the [two extremal points argument of C743](Yin_C_A0743_v1.md#the-base-matrix) for the field domain and unit statements.

### The fixed supports at every precision

Use the [coefficient ring and interpolation formula (5)–(6) of C2484](Yin_C_A2484_v1.md#interpolation-with-multiplicities).
Thus \(R\) is the degree \(e\) free lift of \(k\) over \(\mathbb Z/p^m\mathbb Z\), with a section denoted by hats.
Use a fresh variable \(T\) for truncation.
Take
\[
  \mathcal J=R[T,X_1,\ldots,X_{199},Y_1,\ldots,Y_{199}]
                  /(T^m,X_1^m,\ldots,X_{199}^m,Y_1^m,\ldots,Y_{199}^m).
\]
For \(t\in k\) divide by \(d_t(T)=\prod_{c\in k\setminus\{t\}}(\widehat t+T-\widehat c)^m\) and extract the coefficient of exponent \(m-1\) in **every** variable to define \(\Lambda_t\).
The multiplier is a unit.
The resulting pairing \(\Lambda_t(fg)\) on \(\mathcal J\) has invertible scalar matrix \(J_t\) by complementary monomials.

On the free module \(\mathcal F\) of polynomials in \(D\) variables of degree below \(sm\) in each variable use
\[
 E_{z,u,v} f =
       f\big(\widehat t+T,\
              \widehat{x_0}+(\widehat t+T)\widehat\alpha+X,\
              \widehat{y_0}+(\widehat t+T)\widehat\gamma+Y\big)
           \ \in\mathcal J.                                          \tag{6}
\]
The scalar matrix \(K_{z,u,v}\) of \(\Lambda_t((E_{z,u,v} f)(E_{z,u,v}g))\) sums to zero over each line.
Indeed replacing \(\widehat t+T\) by a variable in the product gives degree at most \(2D(sm-1)\le qm-2\) along the fixed lifted line.
Apply C2484 (6) over the truncated \(X,Y\) coefficient ring, then extract the specified \(X,Y\) coefficient.

The square stacked evaluation \(E_u=(E_{z,u,u})_{z\in\mathcal D}\) is invertible.
Here the slopes can depend on the grid point.
Reduce modulo \(p\) and suppose all evaluations vanish.
For each fixed \(t\in C\) write
\[
                 f(t+T,x,y)=\sum_{j=0}^{m-1} T^j f_j(x,y)\pmod{T^m}
\]
as a polynomial in the remaining variables.
If the earlier \(f_i\) vanish identically, the coefficient of \(T^j\) in (6) modulo \(p\) is precisely \(f_j(x+X,y+Y)\) at each grid point.
The terms \(T\alpha,T\gamma\) cannot affect it.
The separate one-variable interpolation isomorphisms on \(C\) with multiplicity \(m\) imply \(f_j=0\) identically, by the separate degree bounds.
Induction followed by the same interpolation in the first variable gives \(f=0\).
The square determinant therefore lifts to a unit in \(R\).

Form the group ring matrix with blocks
\[
                    A_{u,v}=\sum_z \lambda_{z,u}^{-1}\rho_{z,v} K_{z,u,v}.
\]
Subtract the constant label \(\xi_i\) from \(\lambda_{z,u}^{-1}\rho_{z,v}\) on each full line at zero cost.
All contributions vanish except at omissions, where the difference is \(\xi_i(h_{z,u}-1)\) by (4).
Thus only the diagonal blocks remain, with
\[
            A_{u,u}=E_u^{\mathsf T}
                \operatorname{diag}_{z\in\mathcal D}
                  \big(\xi_i(h_{z,u}-1)J_t\big) E_u .                 \tag{7}
\]
No restriction on the number of omissions per line is needed.

At each fixed \(z\), the entire matrix of \(K_{z,u,v}\) over all \(u,v\) factors through \(m(3m)^{D-1}\) scalar coordinates by the [separation in C2484](Yin_C_A2484_v1.md#the-dimension-at-a-point).
To see that the new slopes are allowed, write the last two vectors of arguments in (6) as \(\widehat x+D_u,\widehat y+D'_v\) at this point.
Each displacement component belongs to \((p,T,X_j)\) or \((p,T,Y_j)\) respectively and has \(3m\)-th power zero.
The first vector is independent of \(v\), the second of \(u\).
For monomials \(f=f_0f_x f_y,\ g=g_0g_xg_y\), expand \(g_x\) at \(\widehat x\) and \(f_y\) at \(\widehat y\), using coefficient arrays \(g_{x,i},f_{y,j}\) for multi-indices in \(\{0,\ldots,3m-1\}^{199}\).
After extraction in \(X,Y\), the factors paired in \(R[T]/(T^m)\) for each \(i,j\) are
\[
 \begin{split}
   &f_0(\widehat t+T) f_{y,j}
          [X^{\rm top}]\big(f_x(\widehat x+D_u)D_u^i\big),\\
   &g_0(\widehat t+T) g_{x,i}
          [Y^{\rm top}]\big(g_y(\widehat y+D'_v)(D'_v)^j\big).
 \end{split}
\]
Here top means exponent \(m-1\) in each indicated variable.
The pairing takes coefficient \(m-1\) in \(T\) after division by \(d_t\), so uses \(m\) coordinates.
Summing gives the asserted width.

Multiply the rows and columns by the leg labels in \(A\) and concatenate over \(q^D\) points.
In (7) remove \(E_u^{\mathsf T}\) on the left and \(E_u\) on the right, and multiply the diagonal blocks on the left by \(-\xi_i^{-1}J_t^{-1}\).
This uses only scalar operations and one inverse line label per term.
The supports remain in the finite sets of products \(\xi_i^{-1}\lambda_{z,u}^{-1}\) on the left and of \(\rho_{z,v}\) on the right, allowing all indicated indices.
Restriction to multiplication matrices on the free coefficient module of rank \(e\) gives (1).

For the logarithm put \(Y=\operatorname{diag}_i(1-h_i)\otimes I_{n_m}\) integrally and use any integral lifts \(U,V\) of (1).
The matrix
\[
             \begin{pmatrix}
                 p^m I_{bn_m} & V\\ U & (UV-Y)/p^m
             \end{pmatrix}
\]
has Schur complement \(-Y/p^m\).
Apply [the integral computation of C753](Yin_C_A0753_v1.md#the-integral-logarithm), with \(p^m\) in place of \(p\).
Every diagonal difference is injective with dense range and logarithm zero by infinite order, also after passing to \(H\).
The diagonal contributions sum to \(m(b-a)n_m\log p\).

### Simultaneous finite rank bounds

First we have
\[
                    \frac1a\sum_i r(I-\phi(h_i))
                                    \le \beta+\Delta(\phi).           \tag{8}
\]
Indeed use the [projection and counting argument of C2485 (3)–(4)](Yin_C_A2485_v1.md#a-fixed-model-at-increasing-precision) with fixed target \(\operatorname{diag}_i(1-h_i)\).
In characteristic zero restrict and specialize as there, preserving simultaneously the ranks of the \(a\) target blocks, the defects and their horizontal concatenation, normalized by the common new size \(d\).
Apply the integral quotient matrix \(L\) killing all defect images at each output, using a common denominator \(D_0\).
After permutations the fixed integral block
\(\operatorname{diag}_i(D_0^2 L(I-\phi(h_i)))\) repeats \(n_m\) times modulo \(p^m\), through width \(b n_m d\).
A nonsingular minor of order its full rank \(j>0\) and determinant \(c\) gives \((m-v_p(c))j n_m\le m bn_m d\) for all large \(m\).
Thus \(j\le bd\), including rank zero.
In characteristic \(p\) the quotient and the same bound hold directly by reduction modulo \(p\).
The projection loses at most \(d\Delta(\phi)\) per target block.
This proves (8).

Call an index bad if there exists **some** assignment violating (2) for it.
For each bad index choose such an assignment and double its size by padding with the identity representation.
The new value \(x=r(I-\phi(h_i))\) is in \((0,1/2]\) and its new defect sum is less than \(x/(16a)\).
If \(x\ge1/8\), keep this assignment.
Otherwise replace it by its tensor power of degree \(l=\lceil1/(4x)\rceil\).
The [fixed summand calculation of C2485](Yin_C_A2485_v1.md#removing-the-additive-error) gives new distance at least \(1/8\), and telescoping gives distance at most \(lx\le3/8\).
In both cases the new defect sum is less than \(1/(16a)\), and every eigenspace at this index over an algebraic closure has dimension at most \(7/8\) of the matrix size.
For eigenvalues different from one use that the fixed space has dimension at least half the size.

Tensor all the chosen assignments together, permuting tensor coordinates as needed.
For any invertible \(A,B\), the largest normalized eigenspace dimension of \(A\otimes B\) is at most that of \(A\).
Triangularize \(B\) over an algebraic closure and bound the kernel dimension of the block triangular difference from a scalar by the sum of those on the diagonal, where all multiples of \(A\) have nonzero multipliers.
Thus at each of the \(k_0>0\) bad indices the combined assignment has distance at least \(1/8\).
Its defect sum is less than \(k_0/(16a)\) by telescoping.
By (8),
\[
                     k_0/(8a)\le\beta+k_0/(16a).
\]
This gives \(k_0\le16a\beta\), also true when there is no bad index.
The conclusion for \(H\) follows directly from (1) by [C2485](Yin_C_A2485_v1.md#removing-the-additive-error), since \(\beta\le1/16\).
Taking representatives and ultralimits in the bounds proves both group assertions.

### Scope of the source checks

I checked [MD26b v1, §5](../literature/pdf/MD26b.pdf#page=12) again for the metric, link estimates, passage bounds and midpoint criterion.
The projected trees and the pairing of the four passages replace the use of one high-girth incidence graph in C755.
The finite matrix comparison uses the [group definition and source checks in C2485](Yin_C_A2485_v1.md#relation-to-linear-soficity).
The estimates above concern fixed characteristics, independently of any priority question.

## Current assessment

[Selected decision](#decision-reviewed-diffuse-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:07 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diffuse hyperbolic and central examples, stable finiteness over stably finite coefficients on products, uniform support at all precisions, logarithms and quantitative obstructions to linear soficity. |
| argument | [Argument](#argument) | Two projected trees, length pairing, simultaneous free elimination, lifted grid interpolation and tensoring separate witnesses. |
| dependency | [C755 incidence](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | The single-copy affine geometry and its girth. |
| dependency | [C755 metric](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Link and deck action argument, block reduction and the single-passage estimate. |
| dependency | [MD26b](../literature/pdf/MD26b.pdf#page=12) | Section 5, in particular Lemmas 5.1 and 5.4 and estimates (5.5)–(5.6) at the scope of C755. |
| dependency | [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Elimination, index action, free subgroup property and spanning tree section with the new line indices. |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Central quotient of the abelianized kernel, fiber argument and central extension. |
| dependency | [C753](Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Stability by finite quotients over arbitrary stably finite coefficients. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#separated-powers) | Stable finiteness for the free and cyclic kernels. |
| dependency | [C743](Yin_C_A0743_v1.md#the-base-matrix) | Domains and trivial units by extremal points. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Coefficient lift, interpolation, extraction pairing and separation at a point. |
| dependency | [C753 logarithm](Yin_C_A0753_v1.md#the-integral-logarithm) | Integral block elimination, cyclic logarithm and trace normalization. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Rank comparison at fixed tests, tensor amplification and interpretation in rank ultraproducts. |
| support | [Sources](#scope-of-the-source-checks) | Metric passages and AP17 comparison. |

### Decision reviewed-diffuse-rank

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:11 |
| status | proved |
| reason | I accept the proof after R2460. The leaves from the two projections give disjoint passages, and the interpolation remains invertible even with slopes varying on the grid. The estimates on simultaneous witnesses apply separately for each fixed field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diffuse hyperbolic and central examples, stable finiteness over stably finite coefficients on products, uniform support at all precisions, logarithms and quantitative obstructions to linear soficity. |
| argument | [Argument](#argument) | Two projected trees, length pairing, simultaneous free elimination, lifted grid interpolation and tensoring separate witnesses. |
| dependency | [C755 incidence](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | The single-copy affine geometry and its girth. |
| dependency | [C755 metric](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Link and deck action argument, block reduction and the single-passage estimate. |
| dependency | [MD26b](../literature/pdf/MD26b.pdf#page=12) | Section 5, in particular Lemmas 5.1 and 5.4 and estimates (5.5)–(5.6) at the scope of C755. |
| dependency | [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Elimination, index action, free subgroup property and spanning tree section with the new line indices. |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Central quotient of the abelianized kernel, fiber argument and central extension. |
| dependency | [C753](Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Stability by finite quotients over arbitrary stably finite coefficients. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#separated-powers) | Stable finiteness for the free and cyclic kernels. |
| dependency | [C743](Yin_C_A0743_v1.md#the-base-matrix) | Domains and trivial units by extremal points. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Coefficient lift, interpolation, extraction pairing and separation at a point. |
| dependency | [C753 logarithm](Yin_C_A0753_v1.md#the-integral-logarithm) | Integral block elimination, cyclic logarithm and trace normalization. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Rank comparison at fixed tests, tensor amplification and interpretation in rank ultraproducts. |
| support | [Sources](#scope-of-the-source-checks) | Metric passages and AP17 comparison. |
| review | [R2460](../audits/reviews/Yin_R_A2460_v1.md#finding) | Independent inspection of geometry, group and ring conclusions, fixed supports, determinant and finite matrix estimates with their cited interfaces. |
