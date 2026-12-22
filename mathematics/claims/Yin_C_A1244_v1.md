---
author: Yin
---
# A test by a shift and a positive form at arbitrary finite order

The algebraic and the logarithmic spectra give different answers even at a character of a free group.
Every finite module supported there passes the [comparison by squares of C1213](Yin_C_A1213_v1.md#finite-orders-at-the-trivial-character).
To test a logarithmic realization we first ask whether the layers are translates of one another by a single module endomorphism.
A second test asks for positivity on just one layer.
Together the tests are complete under an assumption of complete reducibility on that layer.

I obtained the result for Yin on 22 December 2026 UTC, applying the spectral observations of [C1078](Yin_C_A1078_v1.md#what-the-points-are) to the rank and precision questions of [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The proof uses the variable scalars of [C1225](Yin_C_A1225_v1.md#scalars-that-depend-on-the-observation-scale) on systems of equations and on their adjoints.
It extends the [three-layer test of C1221](Yin_C_A1221_v1.md#three-layers-with-a-definite-pairing).
This is a result on varying representations and does not infer a determinant bound for the regular representation.

## Statement

Let \(A=\mathbb C F_d\) with free generators \(u_1,\ldots,u_d\), \(1\le d<\infty\), involution \(u_i^*=u_i^{-1}\), augmentation ideal \(J\) and \(h_i=(u_i-u_i^{-1})/(2\mathrm i)\).
For a nonzero finite-dimensional left module \(M\), write \(N=\dim M,\ E=\operatorname{End}_A M\).
Let \(r_M(X)\) be complex rank on columns from \(M\), divided by \(N\).
Write \(\mathcal L\) for the pointwise limits on all rectangular matrices over \(A\) of
\[
           B_L(X(U))=\int(1-L^{-1}\log^-s)_+\,d\sigma_{|X(U)|}(s)
\]
along nets with \(L\rightarrow\infty\) and unitary tuples in finite von Neumann algebras with faithful normal tracial states.
Use the summed trace on the input diagonal, \(\log^-s=(-\log s)_+\) and \(\log^-0=\infty\), as in [C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits).
Let \(\mathcal C=\overline{\operatorname{conv}}\mathcal L\) for the pointwise topology.

### Necessary conditions on layers and on their subspaces

Suppose \(J^q M=0\) for an integer \(q\ge2\) and \(r_M\in\mathcal C\).
Then
\[
                 \dim J^{q-1}M\ \le\ N/q\ \le\ \dim M/JM.          \tag{1}
\]
Suppose in addition that **either equality** holds or that \(J^{q-1}M=\{v:Jv=0\}\).
Both equalities then hold.
For \(0\le j<q\), put \(W_j=J^jM/J^{j+1}M\).
We have
\[
 \begin{split}
       &\dim W_j=p=N/q,\qquad J^jM=\{v:J^{q-j}v=0\},\\
       & M/J^{q-j}M\simeq J^j M\quad\text{as }A\text{-modules}.      \tag{2}
 \end{split}
\]
There is a nonsingular Hermitian form \(G\) on \(M\) with
\(G(av,w)=G(v,a^* w)\) for \(a\in A\).
Forms are conjugate linear in the first variable.
For every such \(G\) there is a \(G\)-selfadjoint \(\theta\in E\) with \(\theta M=JM\).
In particular \(\theta^j M=J^jM\) simultaneously.

Here is a further necessary condition, valid for every such \(G\).
Put
\[
                   m=\lfloor(q-1)/2\rfloor,\qquad b=q-1-2m\in\{0,1\}.
\]
For \(n\ge1\) and any \(E\)-invariant subspace \(P\subset(J^mM)^n\), use \(G\) on the direct sum for orthogonality.
Then
\[
        P\cap(J^{m+b}M)^n\subset P^\perp
       \quad\Longrightarrow\quad
       \text{the image of }P\text{ in } W_m^n
          \text{ contains no nonzero }E\text{-direct summand of }W_m^n.    \tag{3}
\]
Here and throughout \(E\) acts diagonally on a power.

### A complete test

Suppose \(J^q M=0\), and assume either equality in (1) or \(J^{q-1}M=\{v:Jv=0\}\).
Assume also that \(W_m\) is completely reducible over \(E\), that is, a sum of simple modules.
This holds, for example, if every endomorphism acts by a scalar on \(W_m\).
Then the following are equivalent.

1. \(r_M\in\mathcal C\).
2. There are a nonsingular invariant Hermitian form \(G\) as above and a \(G\)-selfadjoint \(\theta\in E\) with \(\theta M=JM\), all \(\dim W_j=N/q\), and the form
   \[
                   (v,w)\longmapsto G(v,\theta^b w)
                         \quad\text{on } W_m                         \tag{4}
   \]
   is positive definite.
   The formula uses lifts in \(J^mM\).
3. There is an identification with \((\mathbb C[t]/t^q)^p\), \(p=N/q\), in which the \(h_i\) act by multiplication by
   \[
                    H_i(t)=\sum_{j=1}^{q-1}t^j H_{ij},
                       \qquad H_{ij}=H_{ij}^*\in M_p(\mathbb C).    \tag{5}
   \]
4. \(r_M\in\mathcal L\) via unitary matrices of size \(p=N/q\) tending to the identity for the full range \(L\rightarrow\infty\).

The implications \(2\Rightarrow3\Rightarrow4\Rightarrow1\) do not need complete reducibility.
In testing 2 one can first solve linear intertwining equations and test for nonsingularity.
With an invariant nonsingular \(G_0\) and one shift \(T\in E,\ TM=JM\) available and the dimensions as in 2, the remaining test is feasibility of a **strict linear matrix inequality**.
Specifically put \(I=\{R\in E:RM\subset JM\}\), \(I^0=E\), \(I^1=I\).
Seek \(R\in I^b\) selfadjoint for \(G_0\) with
\[
                       G_0(v,Rv)>0\qquad (0\ne [v]\in W_m).    \tag{6}
\]

The hypothesis on \(E\) matters for necessity of (5).
For \(q=3\) the module \(\mathbb C[s]/s^6\) with \(h_1=s^2,\ h_2=s^3\) in [C1221](Yin_C_A1221_v1.md#dimensions-without-definiteness) is realizable by a scalar arc.
It has \(J^2M=\{v:Jv=0\}\), while \(h_2^2=0\) and \(h_1 h_2\ne0\) rule out (5).

## Argument

### Passing to an algebra with a variable scalar

We use the dimension of a positive primitive formula, abbreviated pp, as in [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
For an abstract left module \(V\) and a normalized Sylvester rank \(r\), use
\[
 P=\{x\in V^n:\exists y,\ Bx+Cy=0\},\qquad d(P)=n-r(B\ \ C)+r(C).
\]
Inclusions of formulas on all modules imply monotonicity.
Projection and its kernel give additivity, so in particular dimensions satisfy the modular identity for sums and intersections.
We identify subgroups in dimension when their sum modulo their intersection has dimension zero.
This convention preserves dimensions of images, inverse images, sums and intersections by the same additivity.
For instance changing an input by an inclusion of dimension difference zero changes a projected image by at most that difference.
For an inverse image, first intersect with the range and then add the common kernel dimension.
Use differences for nested quotients.
All these calculations use formulas over the ring in question, including when coefficients have been mapped to a larger ring carrying an extension of the rank.

We explain why one can work with finitely many logarithmic limits.
The set \(\mathcal L\) is compact, as the intersection over \(a>0\) of the closures of all observation tuples with \(L\ge a\) in the product of their compact coordinate intervals.
All its points are normalized Sylvester ranks by C1212.
Using [C990, items 1–3](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices), sum the continuous weights of the finitely many distinct indecomposable types occurring in \(M\).
The sum is at most one, and equals one at \(r_M\).
Its maximizing set in the rank space consists of the convex combinations of just those module ranks.
The point \(r_M\) lies in the convex hull of the points of \(\mathcal L\) maximizing this sum.
Indeed compactness gives a maximizer there.
In any net of convex combinations tending to \(r_M\), the total coefficient outside any neighborhood of the maximizers tends to zero by the strict gap on the compact complement.
On each finite list of coordinates approximate the points inside a sufficiently small neighborhood by maximizers, with arbitrarily small error.
This gives closed convex hull membership, and the convex hull of the compact set of maximizers is compact since it lies in a finite-dimensional space.
For the last fact, in dimension \(l\) eliminate affine dependencies among more than \(l+1\) terms by varying their coefficients until one vanishes.
Thus take a **finite** combination with positive weights giving \(r_M\).

For each limit in this combination use a realizing net with lengths \(L_i\).
Take the star algebra of families \(X_i\) in the respective finite von Neumann algebras with
\[
             \tau_i\mathbf1_{(e^{\epsilon L_i},\infty)}(|X_i|)
                         \rightarrow0\qquad(\epsilon>0).
\]
This condition is closed under the algebra operations.
Indeed replacing each of finitely many factors by its truncation at \(e^{\epsilon L_i}\) costs vanishing rank, and a product of length \(l\) then has norm at most \(e^{l\epsilon L_i}\).
One can start with arbitrarily small \(\epsilon\), and adjoints have the same counts away from zero.
This also gives the matrix version.
Pass to a subnet with limits of \(B_{L_i}\) on all matrices over this algebra by product compactness.
By [C1212, (3)–(4)](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits) the limits give a Sylvester rank.
Write \(z^a\) for the central scalar family \(e^{-aL_i/q}\) for each real \(a\ge0\), with \(z=z^1\).
We may quotient by the ideal generated by \(z^q\), since it has rank zero by the product bound and subadditivity.
Use the finite product of these quotient rings with the same convex combination \(r\) of the extended ranks.
The map from \(A\) uses the realizing tuples, and \(r\) pulls back to \(r_M\).
Every pp dimension over \(A\) is consequently the usual dimension on \(M\) divided by \(N\).
On \(V\) over the product ring we have
\[
              d(z^a V)=(1-a/q)_+,\qquad
              \ker z^a=z^{q-a}V\quad(0\le a\le q)                 \tag{7}
\]
in dimension, by inclusion and equality of dimensions in the second assertion.

### The extremal dimensions force translations

Put \(g_i=u_i-1,\ D=(g_1\ \cdots\ g_d)\).
Its image on \(M\) is \(JM\) by telescoping words, using \(u_i^{-1}-1=-g_i u_i^{-1}\).
Likewise the row of all words of length \(j\) in the \(g_i\) has image \(J^j M\), by iteration on each \(J^k M\).
In a realizing tuple put \(\Delta=(DD^*)^{1/2}\).
If \(q\) is even then \(\Delta^q\) is the value of an element of \(J^q\).
If \(q\) is odd it is the modulus of \(D^*(DD^*)^{(q-1)/2}\) with entries in \(J^q\).
In both cases the corresponding rank vanishes on \(M\), hence in every limit of our combination.
Writing \(x=L_i^{-1}\log^-\Delta\) in functional calculus, we have
\[
                       \int (1-qx)_+\longrightarrow0
\]
for each net, with trace understood.
Thus \(z^{-1}g_j\), defined coordinatewise before the quotient, belongs to the family algebra.
Indeed the upper counts of \(|g_j^*|\) are bounded by those of \(\Delta\) by \(g_jg_j^*\le DD^*\), and \(x<1/q-\epsilon\) has vanishing measure.
It follows that each \(g_j\) is divisible by \(z\) in our ring.

Denote the images on \(V\) of the word rows by \(U_j\), with \(U_0=V\).
We have
\[
                U_j\subset z^j V,\qquad U_{j+1}\subset z U_j,
               \qquad d(U_j)=\dim J^j M/N.                          \tag{8}
\]
These give (1).
If the left equality holds, then \(U_{q-1}=z^{q-1}V\) in dimension.
For \(q>2\) one must still show that \(U_1\) fills \(zV\).
Since \(U_{q-1}\subset z^{q-2}U_1\subset z^{q-1}V\), we have \(r(z^{q-2}D)=1/q\).
The same conclusion holds directly when \(q=2\).
The nonzero singular values of \(D\) have the counts of \(\Delta\).
Because \(\|\Delta\|\le2\sqrt d\), the corresponding observations of \(z^{q-2}D\) differ from
\(\int(2/q-x)_+\) by \(O(1/L_i)\).
The earlier bound on \(x<1/q-\epsilon\) shows that each upper limit is at most \(1/q\).
Equality in the combination forces \(x\rightarrow1/q\) in measure on each net, as any mass bounded away above \(1/q\) would give a strict deficit.
Hence \(r(D)=1-1/q\), the right equality.

Also \(r_M(X)=r_M(X^*)\) by C1212.
The conjugate dual action has the same ranks, so C990 gives a module isomorphism by equality of the multiplicities of all indecomposable summands.
In coordinates this gives an invertible intertwiner \(G_1\) from the representation to its conjugate dual.
The same is true of \(G_1^*\), and a Hermitian combination \(\zeta G_1+\bar\zeta G_1^*\) is invertible for all but finitely many phases, by the leading coefficient of \(\det(xG_1+G_1^*)\).
This gives \(G\).
In particular \(\{v:Jv=0\}=(JM)^\perp\) has dimension \(\dim M/JM\), explaining why the socle assumption also forces the equalities.

Under the right equality, \(U_1=zV\) in dimension.
Applying the row repeatedly and using centrality gives \(U_j=z^j V\) in dimension for every \(j\).
This proves all dimensions in (2), including the other equality in (1).
For an invariant nonsingular \(G\), \(\{v:J^{q-j}v=0\}=(J^{q-j}M)^\perp\) contains \(J^jM\) and now has the same dimension.
This proves the annihilator identity.

Let \(X\) be any \(a\)-by-\(l\) matrix over \(A\).
In dimension,
\[
       d(X U_j^l)=d(z^j X V^l)
                =d(XV^l+U_{q-j}^a)-d(U_{q-j}^a)
\]
by (7).
On \(M\) this identifies the ordinary matrix ranks on \(J^jM\) and on \(M/J^{q-j}M\).
Once again C990 gives the isomorphism in (2).
For \(j=1\), composing with projection and inclusion gives \(T\in E,\ TM=JM,\ \ker T=J^{q-1}M\).
Its \(G\)-adjoint \(T^\#\) belongs to \(E\) and has the same image and kernel by orthogonality.
Take \(\theta=\zeta T+\bar\zeta T^\#\).
For a generic phase this is still an isomorphism from \(M/J^{q-1}M\) onto \(JM\), by the same determinant argument in these spaces.
It is selfadjoint for \(G\), and \(\theta^j M=J^jM\) follows by commutation with \(A\).

### An obstruction from orthogonality

Every \(E\)-invariant subspace in \(M^n\) occurs on \(M\) as a pp formula over \(A\).
Indeed for a tuple \(v\in M^n\), the image \(Ev\) consists of the evaluations at \(v\) of maps \(M\rightarrow M\) of \(A\)-modules.
Use a finite presentation of \(M\), obtained by writing the actions of the finitely many generators and their inverses on a basis.
The possible evaluations are given by the resulting equations on the images of the basis vectors and projection onto the values at \(v\).
Take the sum of these formulas for a basis of the subspace.

Choose such a formula \(P\) as in (3), with matrices \(B,C\) as above, and let \(H=(B\ \ C)\) have width \(l\).
On \(M\), the orthogonal complement of \(P\) is
\[
                        Q=\{B^*w:C^*w=0\}.
\]
Indeed orthogonality of \(x\) to \(P\) means orthogonality of \((x,0)\) to the kernel of \(H\), whose complement is the image of \(H^*\) by nondegeneracy and invariance.
Use both formulas over the product ring.
All inclusions on \(M\) between formulas over \(A\) hold there in dimension, since the intersection and the smaller space have equal dimensions.
Also \(z^b P\subset P\) by centrality.
Hence the hypothesis of (3) implies
\[
                 P\subset (z^m V)^n,\qquad z^b P\subset Q            \tag{9}
\]
in dimension, using \(U_{m+b}=z^{m+b}V\).

There is an image description of \(P\) in dimension.
Before quotienting, let \(K=\min(1,z^q/|H|)\) in functional calculus with value one at zero, and let \(Y\) be its first \(n\) rows.
The coefficients of \(K\) are bounded and \(HK\) is divisible by \(z^q\), since its norm is at most \(e^{-L_i}\) in each coordinate.
Further \(r(K)=l-r(H)\), as the two scalar functions in the observations add to one on the singular values of \(H\).
Thus the image of \(K\) equals the kernel of \(H\) in dimension, giving \(P=Y V^l\) in dimension.
Since \(K^*H^*=0\) in the quotient ring, \(Y^* Q=0\).
It follows from (9) that
\[
                          r(z^bY^*Y)=0 .
\]
As \(\|Y\|\le1\), the observation of \(z^{(q+b)/2}Y\) is exactly half that of \(z^bY^*Y\), by the scalar formula for the singular values.
By (7) we get
\[
                P\subset (z^{(q-b)/2} V)^n,\qquad
                z^{1/2}P\subset(z^{m+1}V)^n                         \tag{10}
\]
in dimension.

On the layer \(U_m^n/U_{m+1}^n\), the image and the kernel of \(z^{1/2}\) coincide in dimension.
In fact both are \((z^{m+1/2}V)^n/(z^{m+1}V)^n\) in dimension by (7).
For the kernel, take the inverse image of \(z^{m+1}V\) under \(z^{1/2}\), which is \(z^{m+1/2}V+\ker z^{1/2}\), and use \(m+1\le q\).
This equality of image and kernel passes to any direct summand in dimension given by pp formulas over \(A\).
To see this, both summands are stable by centrality, and the sum of their image dimensions equals half the total layer dimension.
On each summand the image lies in the kernel, so equality must hold separately.
The computation uses only sums, intersections, images and inverse images before taking the quotient.

If the image of \(P\) on \(M\) contained a nonzero \(E\)-direct summand of \(W_m^n\), take pp formulas for the preimages in \((J^m M)^n\) of this summand and a complement.
They give a direct sum in dimension on the layer over the product ring, and the first summand has strictly positive dimension.
Yet (10) kills that summand under \(z^{1/2}\).
This contradiction proves (3).

### Obtaining positivity on one layer

Fix an invariant nonsingular \(G_0\) and denote its adjoint by \(\#\).
Under (2), \(I\) is stable by \(\#\).
Indeed \(R\in I\) kills \(J^{q-1}M\), so \(R^\#\) maps to \((J^{q-1}M)^\perp=JM\).
Also the kernel of the action of \(E\) on any \(W_j\) is exactly \(I\).
For if \(RJ^jM\subset J^{j+1}M\), multiplication by \(J^{q-1-j}\) gives \(J^{q-1}RM=0\), whence \(RM\subset JM\).
The converse follows by commutation.
The forms of (6) on \(W_m\) are well defined since \(2m+b=q-1\) and \((J^i M)^\perp=J^{q-i}M\).
They form a real linear space of Hermitian matrices in any basis of \(W_m\).

Suppose this space contains no positive definite matrix.
Separating it from the open cone of positive definite matrices in finite real dimension gives a nonzero positive semidefinite matrix orthogonal to the space for the trace pairing.
Indeed the separating functional vanishes on the space by linearity and has one weak sign on the whole closed positive cone by scaling and closure.
Testing on rank-one matrices gives semidefiniteness.
Factor the separating matrix as a sum of outer products of vectors and lift those vectors to \(v_1,\ldots,v_n\in J^m M\).
Writing \(v=(v_i)\), with nonzero class \(\bar v\in W_m^n\), gives
\[
                         G_0(v,Rv)=0\qquad (R\in I^b),              \tag{11}
\]
using both Hermitian parts for arbitrary \(R\).

We shall choose lifts so that \(P=Ev\) satisfies the hypothesis of (3).
For \(b=0\) the given lifts work since (11) gives \(P\subset P^\perp\) by applying it to \(S^\#T\) for \(S,T\in E\).

For \(b=1\), let \(D\) be the image of \(E\) on \(W_m\).
As a left \(E\)-module \(D\) embeds in a finite power of \(W_m\) by evaluating at a basis.
Complete reducibility implies that every submodule of such a power has a complement, also within any intermediate submodule.
Indeed in a finite sum of simple modules, add simple summands disjoint from the current sum until it is the whole, and intersect the resulting complement with the intermediate submodule.
Thus the left ideal \(L=\{a\in D:a\bar v=0\}\) splits in \(D\).
The left linear projection onto \(L\) is right multiplication by its value \(f\) at the identity.
Take \(e\in E\) lifting \(1-f\), and use \(ev\) in place of \(v\), with the same class \(\bar v\).
If \(T\in E\) satisfies \(Tev\in(J^{m+1}M)^n\), its image belongs to \(L\), so \(Te\) acts by zero on \(W_m\).
Hence \(Te\in I\) and for each \(S\in E\),
\[
                       G_0(Sev,Tev)=G_0(v,e^\#S^\#Tev)=0
\]
by (11).
This gives (3)'s hypothesis for \(P=Eev\).

In both cases the nonzero image \(E\bar v\) splits in \(W_m^n\) by complete reducibility, a contradiction to (3).
Hence (6) is feasible.

### Realizing the positive form

The following argument also justifies the feasibility test independently of a logarithmic realization.
Suppose the dimensions in item 2 hold and we have \(G_0,T\) as in the test.
As \(T^jM=J^jM\), \(\ker T=J^{q-1}M\) by dimension.
The annihilator identity of (2) follows by orthogonality and dimension as before.
Thus we have a \(G_0\)-selfadjoint shift by the phase argument, and (6) is defined.
If item 2 holds, write \(G(v,w)=G_0(v,Fw)\) with \(F\) an invertible element of \(E\).
Then \(F\theta^b\) belongs to \(I^b\), is \(G_0\)-selfadjoint and works in (6).

Conversely, for \(b=0\) we may perturb a solution of (6) by a small real multiple of the identity to make it invertible, retaining positivity.
Use \(G(v,w)=G_0(v,Rw)\) for that perturbed \(R\).
The phase argument gives a selfadjoint shift for this \(G\).
For \(b=1\), keep \(G=G_0\) and perturb \(R\) by a small real multiple of the previously obtained selfadjoint shift.
The induced map from \(M/J^{q-1}M\) onto \(JM\) is invertible except at finitely many parameters, by its leading determinant coefficient.
Keep positivity in (6) and use the perturbed \(R\) for \(\theta\).
This finishes the test and proves \(1\Rightarrow2\).

Let \(t\) act by \(\theta\).
A lift of a basis of \(M/JM\) generates over \(\mathbb C[t]/t^q\) since \(\theta M=JM\) and \(\theta^q M=0\).
It is a free basis by dimension.
Call the lifted vectors \(a_i\), and form a Hermitian polynomial matrix \(D(t)\) modulo \(t^q\) with entries
\[
             D_{ij}(t)=\sum_{l=0}^{q-1} G(a_i,t^{q-1-l}a_j)t^l,
                          \qquad t^*=t .
\]
Then \(G(x,y)\) is the coefficient of \(t^{q-1}\) in \(x^*D(t)y\), by selfadjointness of the shift.
The matrix \(D(0)\) is positive definite by (4) applied to the basis \(t^m a_i\) of \(W_m\).
Make it the identity by constant congruence.
Successively remove each coefficient \(D_j\) of degree \(j=1,\ldots,q-1\) by congruence with \(1-t^jD_j/2\), using the current coefficient.
Now \(G\) reads the last coefficient of \(x^*y\).
The \(h_i\) are linear over this polynomial quotient and act by zero on \(M/JM\).
Invariance makes their matrices Hermitian coefficientwise, by testing all shifts of the basis vectors.
This proves (5).

Finally the \(h_i\) are free selfadjoint coordinates through degree \(q-1\) by [C1213](Yin_C_A1213_v1.md#a-formal-unitary-identification), since the sine series is invertible under composition at zero.
Use the analytic unitaries
\[
             U_i(t)=(1-H_i(t)^2)^{1/2}+\mathrm i H_i(t)
\]
for small real \(t\), with the positive square root.
They induce the given module modulo \(t^q\).
Applying the [analytic elimination after (15) in C1221](Yin_C_A1221_v1.md#realization-on-equal-layers) with \(t=e^{-L/q}\) gives precisely \(r_M\) on every matrix.
Indeed each nonzero analytic pivot of order \(j\) contributes \((q-j)_+\) to the complex rank on the quotient and \((1-j/q)_+/p\) to the limit.
The last implication follows by inclusion.

## Current assessment

[Selected decision](#decision-reviewed-positive-layer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:15 |
| status | open |
| reason | The proposed test uses scalar images on projected equation systems at the middle layer. It awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds, equality cases, isomorphisms, selfadjoint shift, (3), the equivalence, the feasibility test and its limitation. |
| argument | [Argument](#argument) | Convex reduction, scalar extension, saturation, orthogonality, separation and analytic realization. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations, additivity and pullback. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite indecomposable weights and isomorphism from equal ranks and dimensions. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester rank limits for families with subexponential growth in measure, and adjoint symmetry. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free formal coordinates and the comparison by squares for the introductory contrast. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Analytic elimination after (15) and the scalar example at length six. |

### Decision reviewed-positive-layer

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:21 |
| status | proved |
| reason | Extremal dimensions identify all powers of the augmentation ideal with scalar images in dimension. Orthogonality on the middle layer then gives the strict positivity test under complete reducibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds, equality cases, isomorphisms, selfadjoint shift, (3), the equivalence, the feasibility test and its limitation. |
| argument | [Argument](#argument) | Convex reduction, scalar extension, saturation, orthogonality, separation and analytic realization. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations, additivity and pullback. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite indecomposable weights and isomorphism from equal ranks and dimensions. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester rank limits for families with subexponential growth in measure, and adjoint symmetry. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free formal coordinates and the comparison by squares for the introductory contrast. |
| dependency | [C1221](Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Analytic elimination after (15) and the scalar example at length six. |
| review | [R1195](../audits/reviews/Yin_R_A1195_v1.md#finding) | All statements and proofs, including the closed convex hull, the even-layer lift in the separation argument, the realization and the restriction on the test. |
