---
author: Yin
---
# Six neighboring variables are necessary for a new rank defect at width four

Consider a single independent circle variable at every group element, repeated four times between two fixed convolution matrices.
The kernel seen at one position is a subspace of \(\mathbb C^4\).
If all matrix ranks on the acting group are integers, a fractional rank requires this subspace to vary with at least six other variables.
If only two neighbors in one cyclic direction affect this observation, the rank can always be recovered from a matrix on the acting group, even in the presence of the two-coset dependences in [C1383](Yin_C_A1383_v1.md#one-term-of-width-four).

I developed this project deduction as a delegated researcher for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S114](../strategies/Yin_S_A0114.md#route).
We compare a solution and an adjoint solution at **different** configurations.
Their pairing first identifies which positions can affect one another.
In the absence of triangles and four-cycles, the pairing gives a common scalar coordinate on each edge with a normalization determined locally at both ends.
With two pairs of neighbors, the equations for these coordinates either exhibit a scalar rank defect on the acting group or contradict the geometry of the adjoint kernel.

## Statement

Let \(\Gamma\) be a countable torsion-free discrete group and put
\[
  W=\mathbb Z^{(\Gamma)}\rtimes\Gamma,\qquad
  T=A+B(uI_4)C ,
\]
where \(\Gamma\) acts by left translation, \(u\) is the generator at the identity, and \(A,B,C\) are matrices over \(\mathbb C\Gamma\) of sizes \(m\times n,m\times4,4\times n\).
Use left convolution and the group trace summed on matrix diagonals for ranks.
In the [Fourier coordinates of C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons), \(u\) acts on \(\ell^2(\Gamma)\) by the independent Haar circle variables \(x_i\) at \(i\in\Gamma\).
Write
\[
 \begin{aligned}
    K(x)&=\ker T(x), & c_i\xi&=(C\xi)(i), & V_i(x)&=c_i K(x),\\
    K'(x)&=\ker T(x)^*, & b_i w&= B(w\delta_i),
           & V'_i(x)&=\overline{b_i^* K'(x)} .
 \end{aligned}
\]
The bar denotes entrywise conjugation, so we pair \(v\in V_i\) and \(p\in V'_i\) by \(p^{\mathsf T}v\).
Let \(D\) consist of those \(s\ne e\) for which independently replacing \(x_s\) changes \(V_e\) with positive probability.

Assume that there is no matrix \(M\) over \(\mathbb C\Gamma\) and integer \(j\ge0\) with
\[
                      \operatorname{rk}_W T=\operatorname{rk}_\Gamma M-j .
                                                                    \tag{1}
\]
Write
\[
  \alpha=\operatorname{rk}_\Gamma\binom{A}{C}-\operatorname{rk}_W T,\qquad
  \beta=\operatorname{rk}_\Gamma[\,A\ B\,]-\operatorname{rk}_W T .
\]
Then the following conclusions hold.

1. \(V_i\) and \(V'_i\) are mutually annihilating planes, both depending just on the variables at \(N_i=Di\).
   The set \(D\) is finite and inverse closed, \(d=|D|\ge4\), and \(0<\alpha,\beta<1/2\).
2. If \(D=\{s,s^{-1},t,t^{-1}\}\) has size four, there is a nonzero \(b\in\mathbb C\Gamma\) supported in \(\{e,s,t,ts\}\) with
   \[
        0<\max(\alpha,\beta)<\dim_\Gamma\ker b<\tfrac12 .
   \]
   Thus if nonzero scalars over the acting group are injective, failure of (1) requires \(d\ge6\).

Here is a further test for larger \(d\).
Use the undirected graph with neighbor sets \(N_i\).
For any two inverse pairs of labels, the subgraph on those labels has no triangles or simple cycles of length four.
The subgroup they generate cannot be both right-orderable and amenable, where amenability here means admitting a Følner sequence.
If the full graph has neither triangles nor simple cycles of length four, there exist complex matrices \(R,S\) of size \((d-2)\times d\) with the following properties.
Index columns by \(D\), choosing one element from each inverse pair to form \(D_+\).
For a generic diagonal matrix \(Z\), deleting any inverse pair of columns of \(R+SZ\) leaves an invertible matrix.
For every \(\lambda\in\mathbb T\), the convolution matrix
\[
     (R+\lambda S)J,\qquad
      (J a)_s=a_s,\quad (J a)_{s^{-1}}=\lambda_s a_s
                        \quad(s\in D_+)                               \tag{2}
\]
has regular kernel of von Neumann dimension greater than \(\alpha\), where \(\lambda_s\) denotes left translation by \(s\).
If nonzero scalars over the acting group are injective, then \(R+\lambda S\) has rank less than \(d-2\) for every \(\lambda\in\mathbb C\).
The same conclusions hold with another pair \(R,S\) and with \(\beta\) replacing \(\alpha\).

The matrix test also allows simple four-cycles in a triangle-free graph under the following condition.
At each corner \(j,i,k\) of each such cycle, require that
\[
  H_i\cap H_j\ne H_i\cap H_k
        \quad\text{or}\quad H'_i\cap H'_j\ne H'_i\cap H'_k
\]
almost surely, with \(H_i,H'_i\) defined at the start of the argument.

## Argument

### Comparing two configurations

By [C1383, the short dependence argument](Yin_C_A1383_v1.md#the-short-dependence), the spaces
\[
        H_i=\operatorname{ran}(\pi_K c_i^*),\qquad
        H'_i=\operatorname{ran}(\pi_{K'} b_i)
\]
are planes, as are \(V_i,V'_i\).
The number \(\alpha\) is the von Neumann dimension of the closed image of \(C\) on the kernel of \(T\).
Indeed the rank increment on appending \(C\) equals that dimension by polar decomposition on the kernel, and the added rows eliminate the variable by subtraction.
Similarly \(\beta\) is the corresponding dimension for \(B^*\) on the kernel of \(T^*\).
Both numbers are positive since the observed images are planes.
On either side distinct indices give distinct planes in the kernel.
Whenever \(s\ne e\) and \(H_i\cap H_{si}\) is nonzero, its line and all the corresponding lines along \(\langle s\rangle i\) are independent in every finite list without repetition.
In particular \(H_i\cap H_{s^2i}=0\), since each plane is the sum of its two consecutive intersection lines.
The same is true on the adjoint side.
We will also use this last geometric argument for a different matrix once its observed spaces are known to be planes.
As proved there, it uses only the plane dimensions, deterministic incidences, covariance, weak decay of the observation columns and torsion-freeness.

All assertions about fibers are almost sure.
The projections onto any finite joint images are rational functions of finitely many variables by [C1376 (4)](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel), also after conjugation on the torus.
Thus incidence tests by finite linear algebra are deterministic as in C1383.
We may choose bases and nonzero functionals by selecting independent columns and solving finite systems.
Whenever replacements are used, sample the indicated variables independently, keeping the others fixed.
Fubini applies to both configurations, and we may use the resulting assertions for countably many choices of positions.

If \(x,y\) differ on a finite set and \(\xi\in K(x),\ \eta\in K'(y)\), put \(v_i=c_i\xi,\ p_i=\overline{b_i^*\eta}\).
Subtracting the two operators gives
\[
                \sum_i (x_i-y_i)p_i^{\mathsf T}v_i=0.               \tag{3}
\]
By [C1379 (10)](Yin_C_A1379_v1.md#why-two-columns-and-two-rows-suffice) and the dimensions, \(V'_i(x)\) is the exact annihilator of \(V_i(x)\).
Applying (3) at a single changed position shows that both planes are independent of their own variable.
Rationality gives finiteness of \(D\), and discarding each inessential variable by independent replacement leaves dependence only on \(N_i\).
A change with positive probability occurs almost surely by the nonvanishing test for rational functions.
If \(D\) were empty, [the singleton partition of C1379](Yin_C_A1379_v1.md#a-criterion-for-blocks-of-arbitrary-size) would give (1).

Suppose \(j\in N_i\).
Replace \(x_i,x_j\) together.
The \(i\)-pairing in (3) is nonzero as a bilinear form, since \(V_i(x)\ne V_i(y)\).
The \(j\)-pairing must be nonzero too, proving \(i\in N_j\).
Hence \(D=D^{-1}\), of even cardinality by torsion-freeness.
The nonzero form given by either term in (3) factors through either endpoint on each side.
In particular, for fixed \(\eta\) its functional on \(K(x)\) is represented both in \(H_i(x)\) and in \(H_j(x)\).
Varying \(\eta\) gives exactly the intersection line, since the planes are distinct.
The same reasoning applies to \(K'(y)\).
Thus each pairing has rank one, with the functional at either endpoint representing the shared line up to nonzero scale.
For the adjoint this statement uses conjugated solution coordinates.

### A consequence of two intersecting directions

For \(s,t\in D\) in different inverse pairs, the graph on just those two pairs has no triangles or simple cycles of length four.
Indeed neither generator is a power of the other by the independent lines along one coset.
This already excludes a triangle.
We give details excluding a square, since the normalization below uses independence of variables at distance two.

Write \(L_i=H_i\cap H_{si}\).
The intersection \(H_i\cap H_{ti}\) gives a dependence among the lines indexed by
\[
                         e,\ s^{-1},\ t,\ s^{-1}t
\]
right multiplied by \(i\), using \(H_i=L_{s^{-1}i}+L_i\) and the analogous expression for \(H_{ti}\).
These indices are distinct.
Choose a minimal dependent subset \(F\) of the four at \(e\).
All its translates have the same property by deterministic incidence and covariance.

The subgroup \(U=\langle s,t\rangle\) cannot have both a right-invariant total order and finite nonempty sets \(E_l\subset U\) with
\(|hE_l\mathbin{\triangle} E_l|/|E_l|\rightarrow0\) for every \(h\in U\).
Otherwise for every \(i\) with \(Fi\subset E_l\), the line at the largest element of \(Fi\) is spanned by earlier ones.
These largest elements are distinct as \(i\) varies.
There are \((1-o(1))|E_l|\) such \(i\), by intersecting the finitely many \(h^{-1}E_l,\ h\in F\).
Consequently the dimension of \(Q_l=\sum_{i\in E_l}L_i\) is \(o(|E_l|)\).
On the other hand
\[
    \sum_{i\in E_l}\|c_i|_{L_i}\|^2
       \le \sum_{i\in\Gamma}\|c_i\pi_{Q_l}\|_{\rm HS}^2
       \le \|C\|^2\dim Q_l .
\]
This follows by summing on an orthonormal basis of \(Q_l\).
The terms on the left have a common strictly positive expectation, since \(c_i\) is injective on \(H_i\).
Taking expectations gives a contradiction.

A square gives a cyclically reduced relation of length four.
Three occurrences of one generator up to inversion would make the other generator a power, and a single generator cannot give a relation.
With two occurrences each, adjacent equal generators give \(s^2=t^2\) after inversions and cyclic permutation.
In this case \(s\) conjugates \(s^{-1}t\) to its inverse.
In the alternating case, equal signs for both pairs give a square of a word of length two, excluded by torsion-freeness.
The other sign choices give commutation or conjugation of one generator to its inverse.
In the commuting case \(U\) is \(\mathbb Z\) or \(\mathbb Z^2\), by torsion-freeness and elementary integer elimination.
Use lexicographic order and intervals or boxes.
In the inversion case take generators \(r,v\) with \(rvr^{-1}=v^{-1}\) and \(v\ne e\).
The normal forms \(v^b r^a\) are unique, since any equality of powers of \(v\) and \(r\) forces the power of \(v\) to equal its inverse by conjugation.
The product law on \((a,b)\) is \((a,b)(c,f)=(a+c,b+(-1)^a f)\).
Lexicographic order is right invariant, and the boxes \(|a|,|b|\le l\) have the required property by the product law.
This proves the exclusion.

### A half-rank bound without cycle exclusions

For any two inverse pairs as above we have \(\alpha<1/2\).
We prove this even when the full graph has short cycles.
The idea is to use the [two-coset compression of C19](Yin_C_A0019_v1.md#compression-to-the-occupied-cosets) with variable coefficients.

Represent \(L_i\) by a nonzero scalar functional \(\ell_i\) on \(V_i\) pulled back to \(K\).
One can choose \(\ell_i\) covariantly with norm one, using the single relation on \(V_i\oplus V_{si}\) that kills the joint image.
The relation exists and is unique up to scale since the joint dimension is three.
Its components are nonzero and the pullbacks represent the common line.
Rational finite joint projections allow such choices by finite linear algebra followed by normalization.
Then \(a(i)=\ell_i c_i\xi\) defines a bounded map from the kernel into the scalar copy, over \(\mathcal N(W)\), since the measurable coefficients depend on finitely many lamps.
Its rank is \(\alpha\).
Indeed \(a(i),a(s^{-1}i)\) determine \(c_i\xi\) by the two independent lines, so its kernel is the kernel of the restricted observation \(C\).

The analogous relation for \(i,ti\), expressed in these coordinates at both ends, gives
\[
          d_1(i)a(i)+d_2(i)a(s^{-1}i)
               +d_3(i)a(ti)+d_4(i)a(s^{-1}ti)=0 .
\]
At least one coefficient in each of the pairs \((d_1,d_2)\) and \((d_3,d_4)\) is nonzero.
Use the rational finite joint images to compute the relation and the changes of coordinates.
After normalizing the row, the four coefficients are bounded covariant functions of finitely many variables.
Each is either zero almost surely or nonzero almost surely, since the nonzero normalizations only rescale rows and individual coordinates obtained from rational operations.
Let \(Q\) be this scalar operator over \(\mathcal N(W)\) and \(\Pi\) its range projection.
Then \(\alpha\le 1-\operatorname{rk}_W Q\).

Write \(H=\langle s\rangle,\ Y=H\cup t^{-1}H\).
On each fiber the columns of \(Q\) indexed by \(H\) are supported in \(Y\).
Their compression to the rows in \(H\) has trivial kernel almost surely.
Indeed the first two terms give a recurrence on \(H\) with nonzero extreme coefficients, so the kernel has dimension at most one on each fiber.
Its projection has the same expected diagonal at every element of \(H\) by covariance, which forces every expected diagonal to be zero.
This reasoning applies to any covariant recurrence of fixed finite width on an infinite cyclic group with nonvanishing extreme coefficients, since solving in both directions gives a uniform finite dimension bound.

The closed span of those columns has projection \(E\) with
\[
       \mathbb E\big(E_{e,e}+E_{t^{-1},t^{-1}}\big)=1 .
\]
Indeed the polar isometry of the column restriction has initial projection the identity on \(\ell^2(H)\) by injectivity.
For each of the two row representatives \(r\), sum the expected squared moduli of its entries from \(h\in H\).
Covariance gives the sum of the expected squared moduli from \(e\) to \(rh^{-1}\), which gives the formula after summing over \(r\).
Since \(E\) is dominated by the compression of \(\Pi\) to \(Y\), we have \(2\operatorname{rk}_W Q\ge1\).
Equality would make this compression equal to \(E\), by positivity and covariance on \(Y\).
As \(E\) is a projection, the off-diagonal blocks of \(\Pi\) between \(Y\) and its complement would vanish by \(\Pi^2=\Pi\).
The same would hold for every right translate of \(Y\).

In that case \(\Pi_{g,h}\) can be nonzero only if \(g,h\) belong to exactly the same right translates of \(Y\).
Equivalently \(Y^{-1}g=Y^{-1}h\), or \(gh^{-1}\in L\) for the stabilizer \(L=\{u:uY=Y\}\).
By [the stabilizer calculation of C19](Yin_C_A0019_v1.md#the-stabilizer), this subgroup is cyclic, possibly trivial.
The projection \(\Pi\) would therefore preserve each \(\ell^2(Lr)\).
Choose a nonzero entry of the column \(Q\delta_e\) at some \(r\).
The columns indexed by \(h\in r^{-1}Lr\), restricted to rows \(Lr\), still lie in the range of \(\Pi\).
Under the identification of rows \(rh\) with \(h\) they form a finite sum of shifts on \(r^{-1}Lr\) with nonvanishing coefficients on a fixed nonempty support.
Indeed the column at \(h\) has the support of the column at \(e\) translated on the right by \(h\).
These restricted columns have dense span there.
For trivial \(L\) this follows from the chosen entry, and otherwise apply the preceding finite recurrence argument to the adjoint, using covariance under \(r^{-1}Lr\).
Thus the expected diagonal of \(\Pi\) at \(r\) would equal one, contradicting rank \(1/2\).
This proves \(\alpha<1/2\).
The same proof for the adjoint gives \(\beta<1/2\).

### Normalizing the common coordinate locally

Assume now that the graph has no triangles, and impose the stated condition on corners of any simple four-cycles.
This is automatic for \(d=2,4\) by the preceding argument and torsion-freeness.
Write \(z=(x_j)_{j\in N_i}\) in the order of the labels in \(D\).
We seek functionals \(f_{ij}(z)\) on \(V_i(z)\) and \(f'_{ij}(z)\) on \(V'_i(z)\) for \(j\in N_i\).
For a solution at one configuration the scalar values should satisfy
\[
           f_{ij}v_i=f_{ji}v_j,\qquad
           f'_{ij}p_i=-f'_{ji}p_j .                                \tag{4}
\]
We will arrange, for independent neighbor lists \(z,w\), that
\[
      p^{\mathsf T}v=
       \sum_{j\in N_i}(z_j-w_j)
                  (f_{ij}(z)v)(f'_{ij}(w)p)
            \qquad(v\in V_i(z),\ p\in V'_i(w)).                     \tag{5}
\]
The assertions for the two solutions in (4) are separate, each using its own configuration.

First hold all variables outside \(\{i,j\}\) fixed.
Use \(a=(x_k)_{k\in N_i\setminus\{j\}}\) and \(b=(x_k)_{k\in N_j\setminus\{i\}}\), and write \(u=x_j,\ u'=y_j\).
There are nonzero local functionals \(r_{ij},r'_{ij}\) such that
\[
    \frac{p^{\mathsf T}v}{u-u'}
         =(r_{ij}(a,u)v)(r'_{ij}(a,u')p)
         \quad(v\in V_i(a,u),\ p\in V'_i(a,u')).                    \tag{6}
\]
For the separation in \(u,u'\), freeze generic distinct values of \(x_i,y_i\).
By (3) the left side, pulled back to the two solution spaces, equals the negative of the pairing at \(j\) divided by \(x_i-y_i\).
That latter pairing is a fixed rank-one form because the planes at \(j\) do not depend on \(u,u'\).
Write it as a product of two functionals.
The first, pulled back by observation at \(j\), vanishes on the kernel of observation at \(i\), by the equality and the nonzero second functional.
It therefore descends to \(V_i(a,u)\), depending only on \(u\) with the other data frozen.
The second descends in the same way with \(u'\).
This gives separation for almost every \(a\).
To make the factors local, write the left side of (6) in rational frames of the two planes.
A separated matrix function is recovered by taking a column at a fixed \(u'_0\) and a row at a fixed \(u_0\), dividing one factor by their common nonzero entry at \((u_0,u'_0)\).
Generic fixed choices and a nonzero entry exist by rationality and Fubini.
This gives measurable rational factors using only the displayed variables.
Make the same choices on translates.

For one configuration the two endpoint functionals on solutions represent the same line.
Hence
\[
        r_{ij} v_i=\gamma_{ij}(x) r_{ji} v_j,\qquad
        r'_{ij}p_i=\gamma'_{ij}(x) r'_{ji}p_j
\]
with nonzero scalars, measurable by the finite joint images.
Replacing both endpoints and using (3), (6) gives
\(\gamma_{ij}(x)\gamma'_{ij}(y)=-1\).
Thus the two ratios are independent of the endpoint variables and are negative reciprocals.
If a third position outside \(\{i,j\}\cup N_i\cup N_j\) is replaced at the same time, its term in (3) vanishes by symmetry of adjacency and independence of its own variable.
The same equality follows with that third variable resampled.
Each ratio therefore depends only on \(a,b\), by rationality in finitely many variables of the joint images.
Write \(\gamma_{ij}(a,b)\) for the first.

Now replace \(x_i\) and **all** its neighbors together.
At each \(j\in N_i\), only the \(i\)-coordinate changes among its neighbors.
Apply (6) at \(j\) and substitute the two ratios in (3).
After division by \(x_i-y_i\) this gives
\[
 p^{\mathsf T}v=
 \sum_{j\in N_i}(z_j-w_j)
     \frac{\gamma_{ij}(w_{\ne j},b_j)}{\gamma_{ij}(z_{\ne j},b_j)}
           (r_{ij}(z)v)(r'_{ij}(w)p),                               \tag{7}
\]
where \(b_j\) is the outside list at \(j\) denoted by \(b\) above.
The equality holds on the full product \(V_i(z)\times V'_i(w)\) by separate surjectivity of the observations.
In the absence of four-cycles the \(b_j\) are disjoint from one another and from the changed variables.
Varying just \(b_j\) in (7) proves that the ratio in its summand is independent of \(b_j\), since the accompanying bilinear form is nonzero.

If four-cycles are present, replace only \(x_i,x_j,x_k\) for distinct neighbors \(j,k\) of \(i\).
The same proof gives (7) with just the terms \(j,k\) and \(z,w\) agreeing off these two coordinates.
When \(b_j,b_k\) are disjoint the preceding comparison still works.
Otherwise \(j,i,k\) is a corner of a four-cycle.
The two bilinear forms in (7) are then linearly independent, since their first factors are independent on \(V_i(z)\) or their second factors are independent on \(V'_i(w)\) by the corner hypothesis and the representing lines.
Hence each coefficient is determined by \(z,w\) alone, including when the outside lists overlap.
This proves independence of \(b_j\) for the ratio in the \(j\)-term when the two arguments \(w_{\ne j},z_{\ne j}\) differ only at \(k\).
Varying \(k\) and taking products along successive single replacements proves it for general arguments.
Consequently
\(\gamma_{ij}(a,b)=g_{ij}(a)/g_{ji}(b)\) for nonvanishing functions, by fixing one generic reference list for \(a\) and one for \(b\).
Choose this factorization once per translation orbit of unoriented edges, using the reciprocal for the reverse direction.
There is no orientation reversal by translation, since that would require an involution.
Now take \(f_{ij}=r_{ij}/g_{ij}\) and \(f'_{ij}=g_{ij}r'_{ij}\).
This proves (4) and (5).

### Fixed equations on the incident edges

For \(v\in V_i(z)\) write \(f=(f_{ij}(z)v)_{j\in N_i}\), and use \(f'\) similarly.
On either side the map to the two coordinates in any inverse pair is an isomorphism.
Indeed their representing lines are the two distinct consecutive lines along that direction.
Write \(Z=\operatorname{diag}(z)\).
In \(\mathbb C^4\oplus\mathbb C^d\oplus\mathbb C^d\) take the smallest fixed subspace \(L\) containing
\[
                           (v,f,Zf)                                 \tag{8}
\]
for almost every list and every \(v\) as above.
Use \(L'\) for the analogous space from \(p,f'\).
These spaces are the spans over any conull sets on which the inclusions hold, as seen by integrating the projections onto the tuple spaces.
By (5) they annihilate each other for the nondegenerate pairing
\[
          ((v,f,h),(p,f',h'))\longmapsto
                 p^{\mathsf T}v-(f')^{\mathsf T}h+(h')^{\mathsf T}f .
\]
Indeed (5) holds on almost every pair of lists, which suffices by taking spans first on one side and then on the other.

For almost every \(z\), the map \(L\rightarrow\mathbb C^d,\ (v,f,h)\mapsto h-Z f\) is onto.
Changing just \(z_j\) in (8) realizes a nonzero multiple of the \(j\)-th basis vector since \(f_{ij}\) is nonzero.
Its kernel contains the two-dimensional space (8) at \(z\).
The same facts hold for \(L'\).
The dimension bound from the pairing therefore forces both dimensions to be \(d+2\), with the two kernels exactly the indicated tuple spaces.

Projection of \(L\) to \((f,h)\) is injective.
A vector with \(f=h=0\) would belong to (8), where \(f\) determines \(v\).
The projection is thus given by \(d-2\) independent equations \(Rf+Sh=0\).
In particular
\[
      \{(f_{ij}(z)v)_{j\in N_i}:v\in V_i(z)\}
        =\ker(R+SZ),\qquad \operatorname{rank}[R\ S]=d-2.
                                                                    \tag{9}
\]
The kernel has dimension two and projects bijectively to any inverse pair, proving the column deletion assertion.
The same calculation applies to \(L'\).

### One inverse pair

For \(d=2\) the projection to \((f,h)\) is onto as well, so \(v=U f+V h\) for fixed matrices \(U,V\).
An edge from \(i\) to \(j=si\) contributes its common scalar in (4) times
\[
                      (U_s+x_j V_s,\ U_{s^{-1}}+x_i V_{s^{-1}}),
\]
where subscripts denote columns.
At either endpoint the two incident contributions are independent since (8) parametrizes a plane by the two entries of \(f\).
The displayed tuple line depends only on the two endpoint variables, and (4) gives compatibility for every solution.
It is contained in the joint observed image since the three successive edge lines at the two endpoints are independent.
Indeed we can prescribe the central functional and set the two other functionals to zero on a solution by their linear independence on the kernel.
Thus the pairs satisfy [the overlapping set formula of C1383](Yin_C_A1383_v1.md#overlapping-sets), contradicting failure of (1).
This proves \(d\ge4\), so the half-rank bound above applies.

### Specializing the equations

Assume \(d\ge4\), still under the graph hypotheses for the matrix test.
Use one variable \(a_s(i)\) per edge from \(i\) to \(si,\ s\in D_+\).
By (4) the tuple \(f\) at \(i\) is \((Ja)(i)\) for the operator \(J\) in (2), since the incoming value is \(a_s(s^{-1}i)\).
Equation (9) yields kernel dimension at least \(\alpha\) for the matrix over \(\mathbb CW\) given by
\[
            (P(x)a)(i)=(R+S Z_i)(Ja)(i),\qquad
                   Z_i=\operatorname{diag}(x_{si}:s\in D).           \tag{10}
\]
Indeed each shifted variable is a conjugate of the origin lamp.
For clarity, the coordinate maps giving \(f\) need not be uniformly bounded.
Extend them by zero off the observed plane and let \(E_l\) be the event at a vertex that the tuple map has norm greater than \(l\).
In the original kernel require \(c_i\xi=0\) at every vertex where this event occurs.
As in [the cutoff in C1383](Yin_C_A1383_v1.md#lifts-when-the-component-projections-are-unbounded), the loss in von Neumann dimension is at most four times the probability of the event at \(e\), by composing \(C\) with the diagonal event projection.
The diagonal event projection lies over \(\mathcal N(W)\) by finite variable dependence.
The loss tends to zero, so the increasing kernels have dense union in the original kernel.
On each restricted kernel the map to \(a\) is bounded by \(l\|C\|\).
It is given by bounded diagonal coefficients over \(\mathcal N(W)\) after setting the tuple maps to zero on the event.
Its kernel agrees with that of the restricted observation \(C\), since the outgoing coordinates determine the incoming ones everywhere by (4) and the tuple determines \(v\).
Thus its rank equals the rank of the restricted observation.
These ranks increase to \(\alpha\) by density and normality of the trace, proving the assertion about (10).
One can repeat the entire construction for \(T^*\) with the conjugated variables, which have the same joint law.
Its dependence graph is the same by the exact annihilator property.
This gives the version with \(\beta\) and symmetric edge values for that orientation.

[The kernel comparison of C468](Yin_C_A0468_v1.md#passing-to-the-spectrum-at-zero) for the regular orbit and the invariant point mass at the constant field \(\lambda\in\mathbb T\) gives a lower bound of \(\alpha\) on the kernel dimension in (2).
For the rectangular matrix use \(P^*P\), which has the same kernel before and after the specialization.
Equality would imply (1), since it would give
\[
   \operatorname{rk}_W T=\operatorname{rk}_\Gamma\binom{A}{C}
           +\operatorname{rk}_\Gamma((R+\lambda S)J)-d/2
\]
and the two ranks add on a block diagonal.
This proves the strict bound.

Suppose \(R+\lambda S\) has full row rank for generic \(\lambda\).
Choose such a point on the circle where also no inverse pair has both columns zero.
This is possible since no column vanishes identically, by deletion of a different pair in (9).
Take a nonzero solution \(a\) of (2).
For each nonzero \(a_s\) the two vectors \(a_s,\lambda_s a_s\) are linearly independent over \(\mathbb C\), since a bilateral shift on infinite cosets has no eigenvectors.
Thus at least two components \(a_s,a_t\) are nonzero.
All the entries of \(Ja\) span at most a two-dimensional complex space by the fixed scalar equations of full row rank.
Writing
\[
       a_t=(z_0+z_1\lambda_s)a_s,\qquad
       \lambda_t a_t=(z_2+z_3\lambda_s)a_s
\]
gives the nonzero scalar
\[
                       t(z_0+z_1 s)-(z_2+z_3 s)          \tag{11}
\]
annihilating \(a_s\).
Indeed the four group elements are distinct.
The coordinate map to \(a_s\) is injective on the entire specialized kernel.
To see this, the scalar kernel of \(R+\lambda S\) has dimension two, and its projection to the two \(s\)-coordinates is onto by the independent vectors \(a_s,\lambda_s a_s\) of the chosen solution.
More explicitly, a nonzero scalar linear form killing that projection would give a linear dependence between these vectors by applying it to \(Ja\) at each group element.
The projection is therefore an isomorphism, so the linear expressions for the \(t\)-coordinates apply to every solution.
This proves that the kernel dimension of (11) exceeds \(\alpha\) by polar decomposition.
Its support is in the two left cosets \(\langle s\rangle,t\langle s\rangle\), so its kernel dimension is less than \(1/2\) by [C19](Yin_C_A0019_v1.md#consequences-for-group-ring-products).
For \(d=4\) use the prescribed representatives \(s,t\) in the orientation with the larger of \(\alpha,\beta\), subject to the exclusion below.
For arbitrary \(d\) this proves the asserted rank drop under scalar injectivity, since any nonzero maximal minor polynomial is nonzero generically.

### Ruling out a singular pencil on four edges

It remains to show that for \(d=4\) the \(2\times4\) matrix \(R+\lambda S\) cannot have rank at most one identically.
Otherwise both \(R\) and \(S\) have rank one, with independent image lines by (9).
Their row factors must be proportional, since independent row factors would give rank two to the sum.
By an invertible change of equations (10) becomes
\[
              \sum_{j\in N_i} u_{j i^{-1}} f_{ij}=0,\qquad
              \sum_{j\in N_i} u_{j i^{-1}} x_j f_{ij}=0,            \tag{12}
\]
where \(f_{ij}\) here denotes the edge value, and \(u_h\) are the four coefficients of a row.
None is zero by the column deletion assertion.

Denote this square operator on the two edge inputs by \(P_0\).
The observed image of its kernel at \(i\), reading the four incident edge values, is exactly the plane in (12).
For almost every fiber the original solutions give the full plane by (9) and the cutoff argument for (10).
Indeed the increasing kernel projections in that argument converge to the original kernel projection also on almost every fiber, by taking the fiberwise increasing limit.
Their images under \(c_i\) then exhaust the finite-dimensional image.
The opposite inclusion follows from the equations.
This plane changes with each neighbor variable, since a vector with the corresponding entry nonzero fails the changed second equation.

Regard \(P_0\) itself as a single lamp pencil of width four.
The four observations at \(i\) are the incident edge values.
The column for the edge to \(hi\) sends its output to the second equation at \(hi\) with multiplier \(u_{h^{-1}}\) after multiplication by \(x_i\).
This gives exactly (12).
The adjoint kernel is nonzero by squareness and the nonzero kernel of (10).
Write its elements as \((p,q)\) in the order of the equations.
The observation of this kernel at \(i\) reads, up to conjugation and nonzero factors, the four \(q(hi)\) for \(h\in D\).
The coordinate \(q\) cannot vanish on this kernel.
Indeed the first row alone has dense range, since one of its entries is \(u_s+u_{s^{-1}}\lambda_s\) with injective adjoint.
By deterministic dimensions and covariance the functional \(q(i)\) is nonzero on almost every fiber for every \(i\).

Let \(G_i\) be the subspace of the adjoint kernel representing the four observed functionals, as for \(H'_i\).
It has dimension at most two by [C1379 (10)](Yin_C_A1379_v1.md#why-two-columns-and-two-rows-suffice).
Both \(G_i\) and \(G_{s^2i}\) contain the line representing \(q(si)\).
Dimension one would give equal lines at these indices and then along infinitely many powers of \(s^2\), impossible by [the weak decay argument of C1379](Yin_C_A1379_v1.md#grouping-observations-that-cannot-be-varied-separately).
Thus these spaces are planes.
Now (3) and its two-position consequence apply to \(P_0\), since the two observed dimensions sum to four.
The variation of (12) with \(x_{si}\) forces \(G_i\cap G_{si}\ne0\).
The plane geometry at the start of the proof gives \(G_i\cap G_{s^2i}=0\), contradicting the common functional.
This proves the remaining assertion.

The argument leaves open the case of at least three inverse pairs.
With no short cycles the local equations would have to lose row rank when all their diagonal variables coincide if the acting group has scalar injectivity.
Triangles and four-cycles with coincident lines in both orientations can prevent the separation of terms used in (7).

## Current assessment

[Selected decision](#decision-reviewed-neighbor-planes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:38 |
| status | open |
| reason | The two-configuration comparison, normalization on neighboring edges and rank obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Half-rank bounds, varying neighbors, two-generator exclusions, scalar obstruction for four and matrix test for triangle-free graphs with the stated restriction on four-cycles. |
| argument | [Argument](#argument) | Endpoint pairings, cycle exclusions, two-coset compression, local factors, fixed equations, specialization and the adjoint of the two-row system. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates and rational finite joint images for both kernels of the pencils, including (12). |
| dependency | [C1379](Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Orthogonality, singleton elimination and weak decay of repeated lines. |
| dependency | [C1383](Yin_C_A1383_v1.md#decision-reviewed-overlapping-sets) | Plane geometry and its proof for deterministic incidences, the overlap formula and the cutoff for unbounded projections. |
| dependency | [C19](Yin_C_A0019_v1.md#decision-cyclic-cosets) | Two-coset compression, cyclicity of the stabilizer for the variable-coefficient bound and strict half-rank lower bound applied to (11). |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Kernel comparison for an invariant constant configuration applied to the square Gram matrix of (10). |

### Decision reviewed-neighbor-planes

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:45 |
| status | proved |
| reason | The comparison between different configurations normalizes the shared edge coordinates. The two orientations then exclude a single direction and force a scalar defect with four neighbors. The more general pencil test retains the stated cycle hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Half-rank bounds, varying neighbors, two-generator exclusions, scalar obstruction for four and matrix test for triangle-free graphs with the stated restriction on four-cycles. |
| argument | [Argument](#argument) | Endpoint pairings, cycle exclusions, two-coset compression, local factors, fixed equations, specialization and the adjoint of the two-row system. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates and rational finite joint images for both kernels of the pencils, including (12). |
| dependency | [C1379](Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Orthogonality, singleton elimination and weak decay of repeated lines. |
| dependency | [C1383](Yin_C_A1383_v1.md#decision-reviewed-overlapping-sets) | Plane geometry and its proof for deterministic incidences, the overlap formula and the cutoff for unbounded projections. |
| dependency | [C19](Yin_C_A0019_v1.md#decision-cyclic-cosets) | Two-coset compression, cyclicity of the stabilizer for the variable-coefficient bound and strict half-rank lower bound applied to (11). |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Kernel comparison for an invariant constant configuration applied to the square Gram matrix of (10). |
| review | [R1353](../audits/reviews/Yin_R_A1353_v1.md#finding) | Independent inspection of both orientations, all graph variants, the scalar obstruction and the mathematical inputs. |
