---
author: Yin
---

# Quadratic trace control for approximate triangle relations and an obstruction for Bernoulli multipliers

On 16 December 2026 UTC a delegated researcher for Yin investigated the [remaining unitary question of C759](Yin_C_A0759_v1.md#remaining-unitary-question) for [A0007](../tasks/Yin_T_A0007_v4.md#contract) along [S48](../strategies/Yin_S_A0048.md#the-free-kernel-and-the-labels).
I asked for a treatment of unbounded matrix sizes including changes by repeated direct sums.
The delegate obtained the estimates and the permutation and tensor product applications below.
The geometric calculation behind the estimates compares the two endpoint tuples on a single space of matrices.

## Statement

Use the following three-coordinate triangle system of [C759](Yin_C_A0759_v1.md#triangle-relations-and-restriction-of-the-indices).
For \(k=\mathbb F_q\), \(q\ge4096\), take the points \(z\in k^3\), directions \(d_t=(1,t,t^2)\), and lines \(i(z,t)=z+k d_t\).
Use three types of vertices indexed by \(z\), by rows \(u\in k\) and by columns \(v\in k\), respectively.
A tuple consists of the labels \(\lambda_{z,u},\rho_{z,v},\xi_{i,u}\) on the three types of edges and has triangle values
\[
             r(z,u,v)=\lambda_{z,u}\xi_{i(z,v-u),u}\rho_{z,v}^{-1}.
\]
An unmarked or retained position calls for \(r=I\).
The words at the marked or omitted positions are tested without imposing their relations.
For the incidence formulas use (1)–(8) in C759 and continue with (9) below.

1. For the sets with at most one omission on each edge specified below, the [quadratic estimate (9)](#changes-along-paths-of-arbitrary-unitary-tuples) holds with constants independent of matrix dimension.
   The [exact kernel and additive estimate](#the-exact-kernel-and-the-additive-test) hold on arbitrary Hilbert spaces with the indicated labels.
   A fixed marked trace change requires path length at least of order \(\varepsilon^{-1/2}\) for unmarked errors at most \(\varepsilon\), and at least of order \(\varepsilon^{-1}\) if a fixed finite-order relation on the marked word has error at most \(\varepsilon\) as well.
   This includes the stated stabilization and endpoint conditions, and excludes a uniformly Hölder interpolation of exponent greater than \(1/2\) for such trace changes.
2. In the following applications use one of three choices from C759.
   These are a subset of a matching \(v=u+t_*\) at a single point, the grid over a [degree-four extension of a field of size at least 4096](Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity), or the transitive characteristic two grid there.
   The [group with tree relations](#the-group-after-normalization-at-the-vertices) has property \((T)\) and the stated fixed point and column restrictions.
   Each marked word survives in that group but dies in every sofic image.
3. For those same three choices, every marked word is the identity for [the unitary operators (20)](#multipliers-over-independent-tensor-factors-and-finite-dimensional-invariant-algebras) satisfying the unmarked relations exactly.
   This includes the actual profinite and noncommutative tensor product cases described there.
   The [estimates (24)–(26)](#a-necessary-estimate-on-the-actual-finite-quotients) cover arbitrary near solutions under their specified restrictions on paths or coefficients.

The projective approximation restrictions of C759 are not assumed here.
The argument uses its nontriviality and finite group conclusions, which apply before the restrictions on projective models there.
Arbitrary sequences in growing dimensions still need not come from a single action with fixed multipliers.

## Changes along paths of arbitrary unitary tuples

The following argument is independent of the scalar restriction.
It applies to any \(q\ge4096\) and to any set of omissions with the following three properties.
At each \(z\) there is at most one omitted position in each row and each column, and for fixed \(i,u\) there is at most one omitted point on the line \(i\) at that row.
These conditions hold in the grid construction with \(v=u+b_0\) since the direction of a marked line gives the first coordinate of the mark and the point there is unique.

A tuple \(S=(\lambda,\rho,\xi)\) consists of arbitrary unitary matrices of the same size, with the three label sets above.
Give the space of tuples the distance \(d\) obtained by summing the **squares** of their normalized Hilbert–Schmidt distances over all edge labels and taking the square root.
Write
\[
 e(S)=\left(\sum_{\text{unmarked }(z,u,v)}
                    \|r_S(z,u,v)-I\|_2^2\right)^{1/2},\qquad
 \delta_q=2\sqrt{2/q}+3/q<1 .
\]
For two tuples \(S,S'\) of the same size and **every** marked triangle we have
\[
          |\operatorname{tr} r_{S'}-\operatorname{tr} r_S|
           \le C_q\big(d(S,S')^2+e(S)+e(S')\big).                    \tag{9}
\]
Here and throughout this argument the trace on the matrices is normalized.
Constants denoted \(C_q\) may increase from line to line and are independent of matrix size.
For rectifiable paths of length \(L\) along which \(e\le\varepsilon\), \(0<\varepsilon<1\), this gives a bound \(C_q(L+\sqrt\varepsilon)\sqrt\varepsilon\) on the endpoint trace difference.
Thus a fixed positive change in marked distance from the identity starting at a vanishing distance forces lengths at least on the scale \(\varepsilon^{-1/2}\).
Indeed \(\|r-I\|_2^2=2-2\operatorname{Re}\operatorname{tr}r\) for a unitary.
A uniform Hölder bound of exponent strictly greater than \(1/2\) on paths on \([0,1]\) also precludes such a change as the errors vanish.
We check the endpoint exponent separately.

### Linear maps for two tuples

Use the Hilbert space of matrices with inner product \(\langle X,Y\rangle=\operatorname{tr}(X^*Y)\).
Write \(U_{z,u},V_{z,v},W_{i,u}\) for the unitary operators
\[
             X\longmapsto\lambda'_{z,u}X\lambda_{z,u}^*,\qquad
             X\longmapsto\rho'_{z,v}X\rho_{z,v}^*,\qquad
             X\longmapsto\xi'_{i,u}X\xi_{i,u}^*
\]
formed from \(S',S\), respectively.
These actions also preserve operator norms.
We use ordinary Hilbert sums on the edges \(a=(x_{z,u},y_{z,v},w_{i,u})\) and on the unmarked triangles.
On vertex arrays \((f_z,g_u,k_v)\) give each \(z\) weight \(2q\), each \(u\) weight \(2q^3\) and each \(v\) weight \(2q^3\) in the squared norm.
These are the numbers of incident edges, since for fixed \(u\) there are \(q^3\) pairs \(i,u\), and for fixed \(v\) there are \(q^3\) pairs with \(u+t=v\), where \(t\) indexes the direction of \(i\).
On all arrays let \(\|\cdot\|_\infty\) be the maximum operator norm of their entries.

In formulas involving a triangle take \(i=i(z,v-u)\), and on the \(w\)-edge use \(v=u+t\) for the direction \(t\) of \(i\).
Define
\[
 \begin{split}
       (Da)_{z,u,v}&=x_{z,u}+U_{z,u}w_{i,u}-y_{z,v}
                               \quad\text{on unmarked triangles},\\
       L(f,g,k)&=(f_z-U_{z,u}g_u,\ f_z-V_{z,v}k_v,\ g_u-W_{i,u}k_v),\\
       P(f,g,k)&=(f_z+U_{z,u}g_u,\ -f_z-V_{z,v}k_v,\ g_u+W_{i,u}k_v).
 \end{split}                                                          \tag{10}
\]
When \(S'=S\), the map \(L\) gives the tangent directions from changing bases at vertices, with the edge derivative multiplied on the right by the inverse edge.
For example \(A_z\lambda_{z,u}B_u^{-1}\) gives the first entry of \(L\) at identity vertex changes, and the other edges transform as \(A_z\rho_{z,v}C_v^{-1}\) and \(B_u\xi_{i,u}C_v^{-1}\).
When the unmarked relations are exact for both tuples, \(DL=0\) since \(UW=V\) on these triangles.
For general tuples
\[
              (DL(f,g,k))_{z,u,v}=(V_{z,v}-U_{z,u}W_{i,u})k_v,
              \qquad UW(X)=r_{S'}V(X)r_S^* .
\]
Thus for \(\eta=e(S)+e(S')\) we have
\[
                    \|DL(f,g,k)\|_2\le\eta\|(f,g,k)\|_\infty .         \tag{11}
\]

### The estimate on the edge space

For exact unmarked relations and Hilbert adjoints with the indicated weights we have
\[
                q^{-1}D^*D+LL^*=I+PP^*+E,\qquad
                        \|E\|_{2\to2}\le\delta_q .                      \tag{12}
\]
We give the calculation also for use with general Hilbert spaces, and specify the adjustment needed for inexact relations in (13) below.
First fill all the triangles for purposes of the quadratic form.
At every triangle use the three squared norms of \(x,y,w\) and the cross terms
\[
       2\operatorname{Re}\big(
          -\langle x,y\rangle+\langle U_{z,u}^*x,w\rangle
                       -\langle V_{z,v}^*y,W_{i,u}^*w\rangle\big).
\]
On the unmarked triangles the displayed form including its diagonal is the form of \(D^*D\), since \(U_{z,u}W_{i,u}=V_{z,v}\) there.
No condition is needed at an omission.

After division by \(q\) the diagonal of the filled form is \(I\) since every edge lies on \(q\) full triangles.
For its cross terms, \(PP^*-LL^*\) gives exactly the \(x,y\) blocks, with entries \(-1/q\) between any \(x,y\) at the same \(z\).
At a fixed \(u\), after changing \(x\) to \(U_{z,u}^*x\), it gives the constant matrix with entries \(1/q^3\) from \(w\) to \(x\).
The filled form has instead the matrix of entries \(1/q\) when the point belongs to the line and zero otherwise.
For fixed \(v\) the same comparison with the opposite sign holds after changing \(y,w\) to \(V_{z,v}^*y,W_{i,u}^*w\).
Indeed the vertex weights divide the sums in the adjoints, and subtracting the two sign choices in (10) gives twice the reciprocal weight between the two kinds of edges and zero between edges of the same kind.

For the scalar incidence matrix \(T\) with entries \(1/q\) on incident pairs, there are \(q^3\) points and \(q^3\) lines, both of degree \(q\).
Thus the constant matrix just used is its constant part.
The operator \(TT^*\) is the mean over \(t\) of averaging along the directions \(d_t\).
For a nontrivial additive character of \(k^3\) at most two of these averages retain the character, since any three distinct \(d_t\) span by the Vandermonde determinant.
The others kill it by translation.
The character basis is obtained by taking the finite Fourier basis on each prime-field coordinate.
The difference of \(T\) from its constant part has norm at most \(\sqrt{2/q}\), also with Hilbert space entries by orthogonal expansion.
Each pair of adjoint cross blocks has this same norm bound.
Finally remove the filled contributions at all omitted positions.
The absolute value of each removed quadratic form is bounded by \(3(\|x\|_2^2+\|y\|_2^2+\|w\|_2^2)\), and no edge occurs twice there.
After the division by \(q\) this costs at most \(3/q\).
This gives the first bound of (12) in the exact case.

For general tuples let \(F\) have just the two \(y,w\) and \(w,y\) cross blocks making the replacement
\[
        -\langle y,U_{z,u}w\rangle
                    \longmapsto -\langle y,V_{z,v}W_{i,u}^*w\rangle
\]
on the unmarked triangles, including the factor \(1/q\) and the adjoint term.
In other words, the form of \(F\) is the new form minus the old form, with that factor.
The same filled calculation gives
\[
               q^{-1}D^*D+LL^*+F=I+PP^*+E,\qquad
                        \|E\|_{2\to2}\le\delta_q .                      \tag{13}
\]
For any edge array \(b\),
\[
                       \|Fb\|_2\le C_q \eta\|b\|_\infty .             \tag{14}
\]
In fact \(U-VW^*=(UW-V)W^*\) and
\[
           \|(UW-V)X\|_2\le(\|r_{S'}-I\|_2+\|r_S-I\|_2)
                                      \|X\|_{\mathrm{op}} .
\]
The same bound for the adjoint difference follows by multiplying on both sides by the inverse actions, which preserve the two norms.
Sum the finitely many bounds at the positions of \(F\).

### The exact kernel and the additive test

In the exact case (12) proves \(\mathcal L=q^{-1}D^*D+LL^*\ge(1-\delta_q)I\) and
\[
                               \ker D=\operatorname{ran}L .          \tag{15}
\]
Indeed \(DL=0\), and for any \(b\in\ker D\) write \(b=\mathcal L v\) by bounded invertibility.
The component \(q^{-1}D^*Dv\) is orthogonal to \(\ker D\), whereas \(LL^*v\in\ker D\).
Thus the first component is zero and \(b=LL^*v\).
In particular no closure of the space of changes of bases is needed, even for an infinite-dimensional Hilbert space.
The argument uses only unitary actions \(U,V,W\) with \(UW=V\) on unmarked triangles.
For skew-adjoint entries with conjugation actions the vertex vectors in this proof can be chosen skew-adjoint by taking those parts.

Apply this to any unitary representation of the [label group \(B\) of C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) on a Hilbert space, with \(U,V,W\) given by the three types of matrix labels (5)–(6) there.
These satisfy \(UW=V\) on **every** triangle.
Write \(D_{\rm om}\) for the corresponding linear formula of (10) at the omitted positions.
Then
\[
              \|D_{\rm om} b\|_2^2
                      \le \frac{3}{q(1-\delta_q)}\|Db\|_2^2 .       \tag{16}
\]
Indeed by (15) the orthogonal projection \(b_0\) of \(b\) onto \(\ker D\) is killed also by \(D_{\rm om}\).
On \(b-b_0\) one has \(L^*(b-b_0)=0\), so (12) bounds its squared norm by \(\|Db\|_2^2/(q(1-\delta_q))\).
Each edge occurs in at most one omitted position, giving the factor three.
This applies in particular to real permutation representations of the finite quotients of \(B\) by complexification.
It rules out detecting an omitted boundary by nearly satisfying the other additive equations in mean square over such a quotient.
For circle-valued equations it applies when the phases admit real lifts with vanishing real residuals in this norm.
Small distances **modulo** integers alone do not supply those lifts.

### Approximate intertwining at the vertices

The two-tuple form of (13) gives the quadratic dependence on distance in (9).
We have \(\|L\|_{2\to2}\le\sqrt2\), by the two-term squared norm bound on each edge and the vertex degrees.
The operator \(M=I-L^*L/2\) preserves the unit ball for \(\|\cdot\|_\infty\) on vertex arrays.
Indeed at a vertex it takes half of the original entry and half the average of all adjacent entries transported by the corresponding unitary action or its inverse.
This follows directly from (10) and the weights.

Write \(f\) for an entire vertex array in this paragraph.
If \(\|f\|_\infty\le1\), put \(a=Lf\) and note \(\|a\|_\infty\le2\).
Testing (13) against \(a\), dropping \(PP^*\) and using (11), (14), gives
\[
  \begin{split}
      \|L^*a\|_2^2
       &\ge (1-\delta_q)\|a\|_2^2-q^{-1}\eta^2-C_q\eta\|a\|_2\\
       &\ge (1-\delta_q)\|a\|_2^2/2-C_q\eta^2 .
  \end{split}
\]
Since \(LMf=a-LL^*a/2\) and \(\|LL^*a\|_2^2\le2\|L^*a\|_2^2\), we have
\[
          \|LMf\|_2^2
              \le\|a\|_2^2-\|L^*a\|_2^2/2
              \le \theta^2\|a\|_2^2+C_q\eta^2,\qquad
             \theta=\sqrt{1-(1-\delta_q)/4}<1 .                       \tag{17}
\]
Take \(f_0\) equal to the identity at every vertex and \(f_j=M^j f_0\).
Then \(\|Lf_0\|_2=h=d(S,S')\) exactly, since each discrepancy has the form \(I-\lambda'\lambda^*\) or its counterpart.
The maximum norms of all \(f_j\) are at most one.
Iteration and summation, using \(\|f_{j+1}-f_j\|_2\le\|Lf_j\|_2/\sqrt2\), give
\[
       \|Lf_j\|_2\le\theta^j h+C_q\eta,\qquad
       \|f_j-f_0\|_2\le C_q(h+j\eta).                                  \tag{18}
\]
When \(\eta>0\) take the least \(j\ge0\) with \(\theta^jh\le\eta\).
If \(h\le\eta\) this gives \(j=0\), and otherwise
\(j\eta\le \eta+\eta\log(h/\eta)/\log(1/\theta)\le C_q h\).
When \(\eta=0\) take the norm limit of the iterates, which exists by summability in (18).
In either case there is a vertex array \(f=(f_z,g_u,k_v)\) with
\[
                       \|Lf\|_2\le C_q\eta,\qquad
                       \|f-f_0\|_2\le C_q h .                       \tag{19}
\]

On any marked triangle put \(r=r_S,\ r'=r_{S'}\).
The three edges give
\[
            \|r'f_z r^*-f_z\|_2
             =\|UW V^* f_z-f_z\|_2
             \le\|f_z-V k_v\|_2+\|g_u-W k_v\|_2+\|f_z-Ug_u\|_2
             \le C_q\eta .
\]
This uses no relation at that triangle.
By trace cyclicity and Cauchy–Schwarz,
\[
  \begin{split}
       |\operatorname{tr}(r'-r)|
        &\le|\operatorname{tr}(r'f_z-f_z r)|
                  +|\operatorname{tr}((r'-r)(I-f_z))|\\
        &\le C_q\eta+\|r'-r\|_2\|I-f_z\|_2
         \le C_q(\eta+h^2).
  \end{split}
\]
In the last line \(\|r'-r\|_2\le\sqrt3 h\) by telescoping the three unitary factors.
This proves (9) on the actual finite matrices and requires no exchange of an ultralimit with a derivative.

### Subdivision and stabilization

A continuous rectifiable path can be divided into at most \(1+L/\sqrt\varepsilon\) steps with endpoint distances at most \(\sqrt\varepsilon\).
For instance start each new step at the first time the distance from the preceding starting point reaches \(\sqrt\varepsilon\), and stop with the remaining interval when no such time exists.
Each complete step costs at least that much length.
Each contributes at most \(3C_q\varepsilon\) to the trace difference by (9), proving the stated bound after summation.
For a uniform \(\alpha\)-Hölder bound on \([0,1]\), subdivision into \(n\) equal steps gives \(O_q(n^{1-2\alpha}+n\varepsilon)\), with the implicit constant also depending on the Hölder bound.
First send \(\varepsilon\) to zero at fixed \(n\), then take \(n\) large.

The argument applies without change after any repeated diagonal amplification, which preserves both errors and normalized traces.
Replacing successive copies by a second tuple and moving only one copy at a time gives paths with a uniform \(1/2\)-Hölder bound even between arbitrary tuples with small unmarked errors.
Indeed use \(N_0\) copies, give each moving copy an interval of length \(1/N_0\), and connect the edge unitaries there by exponential paths with selfadjoint logarithm angles in \([-\pi,\pi]\) for the relative unitaries.
With each interval rescaled to length one the speed for the tuple in one copy is bounded by \(\pi\) times the square root of the number of edges.
Thus for time difference at most \(1/N_0\) the amplified distance is \(O_q(\sqrt{N_0}\,|\Delta t|)\), and for longer intervals at most \(N_0|\Delta t|+2\) copies change, giving \(O_q(|\Delta t|^{1/2})\).
The unmarked error anywhere is at most the larger endpoint error plus \(O_q(N_0^{-1/2})\), since only one copy is moving.
The length estimate for this construction is \(O_q(\sqrt{N_0})\).
If the endpoints differ by a positive fixed distance it is also bounded below on this scale by summing the distances of the individual steps.
Thus this interpolation permits unbounded lengths and supplies no contradiction to (9).

### Paths that also keep a finite-order relation

If a marked word satisfies the additional approximate relation \(r^l=I\) for a fixed \(l\ge2\) all along a path, the length bound can match the preceding interpolation scale.
More precisely, suppose \(e(S)\le\varepsilon\) and \(\|r_S^l-I\|_2\le\varepsilon\) everywhere on the path.
Round each \(r_S\) spectrally to the nearest \(l\)-th roots of unity to form \(R_S\), breaking ties in a fixed order.
The distance from \(r_S\) is at most \(C_l\varepsilon\) in the normalized norm.
Indeed for angles within \(\pi/l\) of the chosen root the distance to the root is bounded by the angular distance, and the distance of the \(l\)-th power from one is at least \(2l/\pi\) times that angular distance.

Compare two tuples by (19) and take \(a=f_z\) at the marked vertex.
This is a contraction by the maximum-norm bound, with \(\|a-I\|_2\le C_q h\).
The three-edge estimate gives
\[
                        \|R_{S'}a-aR_S\|_2\le C_{q,l}\varepsilon .
\]
For a fixed root let \(\pi,\pi'\) be the spectral projections for that root of \(R_S,R_{S'}\).
Averaging their first \(l\) powers with the character weights and telescoping gives
\(\|\pi'a-a\pi\|_2\le C_{q,l}\varepsilon\).
Consequently \(\|\pi'-\pi\|_2\le C_{q,l}(h+\varepsilon)\).
For projections in a common finite matrix algebra,
\[
           |\operatorname{tr}(\pi'-\pi)|
                    \le \operatorname{tr}((\pi'-\pi)^2)
                    \le C_{q,l}(h^2+\varepsilon^2),
\]
since \(\operatorname{tr}(\pi'\pi)\) is at most either trace by compression.
Thus \(|\operatorname{tr}(R_{S'}-R_S)|\le C_{q,l}(h^2+\varepsilon^2)\).
Use steps of length at most \(\varepsilon\) and return to the original unitaries only at the two endpoints.
The marked trace changes by at most \(C_{q,l}(L+1)\varepsilon\).
If the endpoint trace difference stays positive in absolute value, the path length is at least a constant times \(\varepsilon^{-1}\).
The moving-copy construction has finite-order error at most the larger endpoint error plus \(2N_0^{-1/2}\).
Thus for any pair of endpoint sequences with the asserted separation and errors tending to zero, taking \(N_0\) on the scale of the inverse squared error bound gives paths after amplification attaining the order of this length lower bound.
This assertion is conditional on availability of the endpoint tuples.

## The group after normalization at the vertices

The following applications concern a subset of a matching \(v=u+t_*\) at a single point over a field of size at least \(4096\), or the hyperplane grid above.
Take a vertex for each \(z,u,v\), keeping the three types separate, and the edges from (10).
The finite graph is connected, since every \(z\) joins every \(u,v\).
Choose a spanning tree.
Let \(\Gamma\) be the group on the edge symbols with all unmarked relations and with every tree label set to one.
Any tuple in a group satisfying the unmarked relations can be normalized by the changes \(A_z\lambda B_u^{-1}, A_z\rho C_v^{-1}, B_u\xi C_v^{-1}\).
Choose one vertex multiplier to be one and solve successively along the tree.
Every \(r\) is conjugated by the corresponding \(A_z\), so detection of a marked value is unchanged.
The tuple in the semidirect product therefore shows that each marked word is nontrivial in \(\Gamma\).
By the diagonal comparison it dies in every sofic image.
The same reasoning applies to the transitive characteristic two grid.

The group \(\Gamma\) has property \((T)\).
In any unitary representation use the images of the edge labels as \(U,V,W\) on the representation space.
In (12) one has \(DL=0\).
Applying (12) to \(Lf\) gives \(\|L^*Lf\|_2^2\ge(1-\delta_q)\|Lf\|_2^2\).
Consequently the iteration \(f\mapsto f-L^*Lf/2\) in (17)–(18) converges to a member of \(\ker L\) within \(C_q\|Lf\|_2\) of the initial array, now using only the Hilbert norms.
A unit vector almost invariant on the finite marking, repeated at every vertex, has \(\|Lf\|_2\) as small as desired.
For sufficiently small displacement the resulting kernel vector is nonzero.
The equations on the tree make all its components identical and the remaining edges fix this common vector.
This is the [finite testing condition in C533](Yin_C_A0533_v1.md#statement) for the whole group.

Likewise, in any affine isometric action on a real Hilbert space the translation parts of the edges form a vector in \(\ker D\) for the linear parts, by the product rule for translations.
Equation (15) writes them as \(L(f,g,k)\).
Along the tree the vertex values coincide, so the common value is a fixed point.
For an action on a simplicial tree without inversions one can use signed edge indicators of paths from a base vertex to its translates as the translation parts.
Concatenating two paths cancels opposite steps, giving the affine action with the signed permutation of edges as linear part.
The squared norm of each translation is the distance moved by the base vertex.
A fixed Hilbert vector forces these distances to be bounded.
A bounded orbit in a tree has an invariant vertex or edge, by taking the midpoint of a pair of orbit points at maximal distance.
Indeed all points lie within half that diameter of the midpoint by the three paths meeting at their common branch point, and no other point can cover both endpoints with that radius.
The absence of inversions gives a fixed vertex in either case.

The graph and its presentation are finite, so the normalized group is finitely generated.
Because the column metric is bi-invariant, errors tending to zero on the fixed relators also tend to zero on each product of conjugates of relators and their inverses.
The [stronger column comparison of C708](Yin_C_A0708_v1.md#passing-to-a-vertex) now applies even to varying targets and vanishing column errors on the defining relations.
In particular the marked words cannot survive with coefficients in groups acting without inversions on trees with sofic vertex stabilizers.
For any chosen matching at a single point one may also impose that a chosen nontrivial marked word be central of prime order \(l\) by using just that omission and imposing the extra relations.
The [pushout in C759](Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) with \(A=\mathbb Z/l\mathbb Z\) and tree normalization prove that this word still has order \(l\).
The quotient inherits property \((T)\) by pulling back unitary representations, and its marked cyclic subgroup is finitely generated, normal and killed in every sofic image.
Thus the [normal subgroup conclusion of C708](Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel) applies to that quotient with \(A=C_l\) in the notation there.
The column test counts actual label equality, and does not imply the same for arbitrary unitary approximations in the Hilbert–Schmidt norm.

## Multipliers over independent tensor factors and finite-dimensional invariant algebras

Here is a separate restriction on constructing hyperlinear images.
Use the single-point matching over any field of size at least \(4096\), the hyperplane grid or the transitive grid, so every marked word dies in every finite group.
Let \(B\) and its three sets of labels \(L_{z,u},R_{z,v},X_{i,u}\) be the actual matrices of C753 with \(L_{z,u}X_{i,u}=R_{z,v}\) on **all** triangles.

Take finite von Neumann algebras with faithful normal tracial states, denoted by \(\tau\), and use tracial von Neumann tensor products.
Let \(\mathcal X\) be the infinite tensor product of identical such algebras on a countable set \(I\) of sites, with \(B\) permuting the sites and all orbits infinite.
Let \(B\) also act by trace-preserving automorphisms on \(\mathcal C\), preserving each algebra in an increasing sequence of finite-dimensional unital star subalgebras \(\mathcal C_j\) whose union is dense in \(L^2(\mathcal C,\tau)\).
Either tensor factor may be scalar.
Use the diagonal action \(\sigma\) on \(\mathcal A=\mathcal X\bar\otimes\mathcal C\), also acting unitarily on \(\mathcal H=L^2(\mathcal A,\tau)\).
For a unitary \(a_e\in\mathcal A\) at each edge, take the following operators on \(\mathcal H\)
\[
                     S_e f=a_e\,\sigma_{b_e}(f),                    \tag{20}
\]
where \(b_e\) is the corresponding label in \(B\).
Suppose the unmarked triangle equations hold.
Then **all** marked words are the identity.

This covers arbitrary measurable circle-valued cochains on the actual profinite completion given by the polynomial matrix quotients, by taking \(\mathcal C\) to be its algebra of functions with uniform probabilities on the finite levels.
More generally one can tensor such an algebra with any fixed hyperfinite tracial algebra with trivial action admitting the indicated increasing sequence, and include independent commutative or noncommutative sites through \(\mathcal X\).
This also tests the corresponding elements of a crossed product, since all triangle words have trivial \(B\)-component and hence act by left multiplication by the same coefficient in (20).
The assertion uses exact equations in the probability space or tensor product and does not assume continuity of the multipliers.

### Loop labels and independent coordinates

View the \(\lambda,\rho,\xi\) edges as carrying maps from \(u\) to \(z\), from \(v\) to \(z\), and from \(v\) to \(u\), respectively.
Let \(B_0\) be the subgroup of \(B\) of products along closed paths based at the vertex \(u=0\), using inverse labels for reversed edges.
It has finite index in \(B\).
Indeed the paths through the point \(z=0\) between any \(u,v\) have label one, so \(B_0\) contains each \(L_{z,u}^{-1}R_{z,v}\).
Thus for fixed \(z\) all \(L_{z,u}B_0,R_{z,v}B_0\) are the same coset.
The set of these cosets contains \(B_0\) and is invariant under left multiplication by the matrices
\[
                   I_4+cT\,N_u\otimes N_v \qquad(c,u,v\in k).
\]
In fact (6) of C753 sends the coset for \(z\) to the coset for \(z+c d_{v-u}\).
These matrices generate \(B\), since for each row and column three distinct directions span \(Z\) and the corresponding labels add under multiplication.
This proves \([B:B_0]\le q^3\).
Loop groups at other vertices are conjugate to \(B_0\) by the label of a connecting path.

We will use auxiliary independent coordinates, with their own product trace.
Their Hilbert space decomposes into orthogonal summands indexed by finite subsets of sites, with mean-zero factors on precisely that subset and constants elsewhere.
This follows first on any finite set by splitting off the constants in each variable and then by density of finite tensors.
Each nonempty finite subset has infinite orbit also under any finite-index subgroup of \(B\), since a finite orbit would give a finite invariant union of sites.
Suppose vertex vectors are transported along all edges by tensor products of the site permutations on the auxiliary coordinates with arbitrary unitaries on the remaining variables.
Then each vector is independent of the auxiliary coordinates.
Indeed, going around loops makes its component norms constant on the indicated orbits, and square summability gives zero on every infinite orbit.
This is the [support calculation in C533](Yin_C_A0533_v1.md#an-intertwiner-for-sparse-characters).

### Intertwining two independent copies

For \(m\ge2\) take two copies of \(\mathcal X\), one copy of \(\mathcal C\), and independent indicators at the sites with probability \(1/m\) of selection.
The indicators contribute a commutative tensor factor.
Let \(i_1\) be the first embedding of \(\mathcal A\), using the first copy and \(\mathcal C\).
At the selected sites interchange the two copies and write \(s\) for the resulting automorphism.
This is defined on finite tensors using the indicator projections.
It preserves the product trace and is an involution commuting with the action, which now also permutes the indicator coordinates.
The trace isometry on finite tensors extends to a unitary on the trace Hilbert space intertwining their left actions and hence defines the automorphism of the von Neumann algebra.
Write \(i_2=s i_1\).
For every \(a\in\mathcal A\) one has
\(\|i_2(a)-i_1(a)\|_2\rightarrow0\), first for finite tensors by the union bound on their sites and then by \(L^2\) approximation.

On the trace Hilbert space of this larger algebra take the unitary edge maps
\[
                T_e(F)=i_2(a_e)\sigma_{b_e}(F)i_1(a_e)^* .
\]
They obey all unmarked triangles.
Indeed multiplying (20) gives the coefficient identity \(a_\lambda\sigma_{b_\lambda}(a_\xi)=a_\rho\) there by evaluating on the identity vector, and both embeddings respect that identity and the action.
Apply the exact form of (17)–(18) to \(T_e\), starting with the identity vector at every vertex.
The initial discrepancy tends to zero by the preceding comparison for \(a_e\).
Thus the iteration gives an invariant vertex array \(F_\nu\) within \(o(1)\) of the identity in \(L^2\) as \(m\rightarrow\infty\), satisfying \(F_{\rm target}=T_e(F_{\rm source})\).
The entries are contractions, since the iterates are convex averages of contractions and the operator unit ball is \(L^2\)-closed.
For instance a uniformly bounded \(L^2\)-convergent sequence converges strongly in the trace representation by first testing right multiples by bounded elements.
The conjugate-linear isometry \(F\mapsto s(F^*)\) commutes with the transports and the iteration and fixes the initial vectors.
Therefore it fixes the limit.

Take the polar parts \(V_\nu\) of \(F_\nu\).
They have the same invariances by uniqueness with their support projections.
The initial projections \(V_\nu^*V_\nu\) are transported by \(i_1(a_e)\sigma_{b_e}(\,\cdot\,)i_1(a_e)^*\).
The second copies and the indicators are auxiliary independent coordinates in this equation.
The loop argument shows that \(V_\nu^*V_\nu=i_1(\pi_\nu)\) for a projection \(\pi_\nu\) of \(\mathcal A\).
Here independence in the trace Hilbert space identifies a bounded operator in the first subalgebra, as is also seen by taking the partial trace over the auxiliary factors.
Symmetry gives \(V_\nu V_\nu^*=i_2(\pi_\nu)\).
Moreover
\[
                          \|I-\pi_\nu\|_2\le\|I-F_\nu\|_2=o(1)
\]
by multiplying the difference on the right by the complement of the initial support.

Now assign independent uniform colors in \(\{1,\ldots,m\}\) to the sites in place of the indicators.
Use \(\iota_j\) for the embedding of \(\mathcal A\) using the second copy on sites with color at most \(j\) and the first elsewhere, with the same \(\mathcal C\) throughout.
For each step \(1\le j\le m\), substitute the event of color \(j\) for the old indicator and interchange the two copies on all earlier colors.
These substitutions give equivariant trace-preserving embeddings since the indicators have the prescribed joint law and the two copies have identical product trace.
The substituted \(V_\nu\)'s go from \(\iota_{j-1}(\pi_\nu)\) onto \(\iota_j(\pi_\nu)\).
Multiply the \(m\) partial isometries at each vertex in order of application.
Their supports match, and all intermediate edge multipliers cancel.
The resulting array \(G_\nu\) satisfies
\[
   \begin{split}
       G_{\rm target}&=\iota_m(a_e)\sigma_{b_e}(G_{\rm source})\iota_0(a_e)^*,\\
       G_\nu^*G_\nu&=\iota_0(\pi_\nu),\qquad
       G_\nu G_\nu^*=\iota_m(\pi_\nu).
   \end{split}                                                       \tag{21}
\]
The two endpoint embeddings are independent of the colors.
Thus the loop argument removes the color factor from \(G_\nu\).
We have obtained (21) in
\(\mathcal X\bar\otimes\mathcal X\bar\otimes\mathcal C\), with \(\iota_0,\iota_m\) now the two ordinary embeddings.
This uses the [combination by random colors in C533](Yin_C_A0533_v1.md#combining-the-characters-and-recovering-an-orbit) with the local interchange of full tensor factors.

### Compact operators from the finite-dimensional invariant algebras

Denote left multiplication by \(c\) on \(L^2(\mathcal C)\) by \(L_c\) and use the ordinary Hilbert–Schmidt norm \(\|\cdot\|_{\rm HS}\) on operators on a Hilbert space, with the usual trace.
There are finite-rank positive operators \(R_j\) on \(L^2(\mathcal C)\), commuting with the actions of \(B\), such that
\[
       \|L_c R_j\|_{\rm HS}=\|R_j L_c\|_{\rm HS}=\|c\|_2,\qquad
       \|L_c R_j-R_j L_c\|_{\rm HS}\rightarrow0
                    \quad(c\in\mathcal C).                             \tag{22}
\]
To see this write \(\mathcal C_j\) as a direct sum of matrix blocks \(M_{d_r}\) with units \(z_r\) of trace \(t_r\).
Use \(R_j=\sqrt{t_r}/d_r\) on the trace Hilbert space of that block and zero outside \(L^2(\mathcal C_j)\).
The action permutes the blocks preserving sizes and weights.
For matrix units \(e_{ab}\) of one block an orthonormal basis there consists of \(\sqrt{d_r/t_r}\,e_{ab}\).
The sum of these basis elements times their adjoints, weighted by \(t_r/d_r^2\), is \(z_r\).
Summing over the blocks gives the first equality in (22) by trace cyclicity, and the second norm follows by taking adjoints.
The operator commutes with \(L_c\) for \(c\in\mathcal C_j\), since each block and the complement reduce that action.
Approximation in \(L^2(\mathcal C)\) proves the limit.

For \(x,y\in\mathcal X\) let \(K_{x,y}\xi=\tau(x\xi)y\) on \(L^2(\mathcal X)\).
Map \(x\otimes y\otimes c\) to each of the two operators on \(\mathcal H\)
\[
            J_j(x\otimes y\otimes c)=K_{x,y}\otimes L_c R_j,\qquad
            J'_j(x\otimes y\otimes c)=K_{x,y}\otimes R_j L_c .
\]
These are linear isometries from the trace Hilbert space of the three tensor factors into the Hilbert–Schmidt operators, by the rank-one inner products and (22).
Indeed the functional in \(K_{x,y}\) has representing vector \(x^*\), and taking adjoints reverses the order in its inner product.
The difference \(J_j-J'_j\) tends to zero in Hilbert–Schmidt norm at each fixed vector, by (22) on finite tensors and density.
Both maps intertwine the diagonal action with conjugation by the unitary action on \(\mathcal H\).
The first map carries left multiplication by \(\iota_m(a)\) to left multiplication by \(L_a\) on operators.
The second carries right multiplication by \(\iota_0(a)\) to right multiplication by \(L_a\).
These statements follow on elementary tensors from \(K_{x,y}L_b=K_{xb,y}\) for \(b\in\mathcal X\) and from the indicated order of \(R_j\).
They extend to arbitrary \(a\in\mathcal A\) since the two multiplication actions are normal.
For clarity, multiplication on the left of Hilbert–Schmidt operators is a direct sum of the defining representation by expanding the columns in an orthonormal basis.
Right multiplication is the corresponding representation of the opposite algebra on rows.
Thus the intertwining equations extend from the algebraic tensor products by weak operator closure, or by comparing normal matrix coefficients.

Fix \(m\) for the moment.
Apply \(J_j\) to (21), using \(J'_j\) at the right multiplication and taking the resulting pointwise errors to zero.
This gives
\[
        \|J_j(G_{\rm target})-S_e J_j(G_{\rm source}) S_e^*\|_{\rm HS}
                              \longrightarrow0 .
\]
The maps \(T\mapsto S_e T S_e^*\) on the Hilbert–Schmidt operators are unitary and satisfy the unmarked relations exactly.
The exact iteration in (17)–(18) therefore gives a family of Hilbert–Schmidt operators \(H_{\nu,j}\) with
\[
         H_{{\rm target},j}=S_e H_{{\rm source},j} S_e^*,\qquad
               \|H_{\nu,j}-J_j(G_\nu)\|_{\rm HS}\rightarrow0 .          \tag{23}
\]

Every marked word at \(z\) acts identically on the range of \(H_{z,j}\).
Indeed the compact positive operators \(H_{\nu,j}H_{\nu,j}^*\) are intertwined along every edge.
Each positive eigenvalue gives finite-dimensional eigenspaces of the same dimension connected by all edge unitaries.
After choosing bases this is an actual finite-dimensional unitary tuple satisfying the unmarked relations.
Every marked word is the identity on those spaces by [Malcev's theorem](../audits/literature/Nic13/Yin_U001.md#nic13-u001) and the earlier finite group obstruction.
Their closed span contains the range of \(H_{z,j}\).
For the latter assertion the orthogonal complement of the positive eigenspaces reduces a positive compact operator and its restriction must vanish, since otherwise the positive norm of this restriction would be an eigenvalue.
Indeed a sequence of unit vectors with quadratic forms tending to the positive norm is an approximate eigenvector sequence there by expansion of the squared residual, so compactness produces an eigenvector.
Compactness also precludes an infinite orthonormal sequence in a nonzero eigenspace.

Write the given marked operator as \(L_r\) with \(r\in\mathcal A\).
By (23), the left multiplication rule and isometry,
\[
       \| \iota_m(r-I)G_z\|_2
            =\|(L_r-I)J_j(G_z)\|_{\rm HS}\longrightarrow0 .
\]
Hence \((r-I)\pi_z=0\) by (21).
Now let \(m\) tend to infinity and use \(\|I-\pi_z\|_2\rightarrow0\).
Thus \(r=I\), proving the assertion for (20).

## A necessary estimate on the actual finite quotients

We return to finite matrix tuples and the same three sets of omissions for which every finite group kills every marked word.
A consequence of (12)–(17) detects a restriction on local coefficients even without convergence to an exact measurable action.

First consider an arbitrary sequence of unitary tuples \(S_j\) and projections \(\pi_{\nu,j}\) at their vertices, all of the same rank \(r_j\) at coordinate \(j\), with \(1\le r_j\le R<\infty\).
Give the matrices here the norm \(|X|_j=\|X\|_{\rm HS}/\sqrt{r_j}\) and use the same sums on arrays as in (10), with this new norm.
Take \(U,V,W\) in (10) to be conjugation by the three types of edge operators of \(S_j\).
For a fixed path from a vertex \(\nu\) to \(z\), let \(T_j\) be the product of those edge operators, taking adjoints for reversed edges.
Assume that for every fixed such path and every unmarked triangle at \(z\),
\[
                  |(r_{S_j}-I)T_j\pi_{\nu,j}T_j^*|_j
                                   \longrightarrow0 .                \tag{24}
\]
Then for every marked triangle at \(z\),
\[
         \limsup_j |(r_{S_j}-I)\pi_{z,j}|_j
                      \le C_q\limsup_j |L\pi_j|_j .                  \tag{25}
\]
In particular the constant on the right is independent of \(R\).
The assumption (24) need only be checked along each fixed path.

To prove this iterate \(M\) from (17) starting with the projection array \(\pi_j\).
After \(t\) steps each entry is a convex combination of projections transported along paths of length at most \(t\).
At a fixed \(t\) all of (11) and (14) as used in (17) have errors \(o(1)\) in the new norms.
Indeed the changed terms in \(DL f\) or \(F Lf\) are differences of conjugations by \(UW\) and \(V\), or their inverses, applied to signed sums of the path projections.
Here \(UW=\operatorname{Ad}(r_{S_j})V\), and the difference on a projection transported to \(z\) is bounded by twice its error in (24).
For the inverse conjugations use \((UW)^*=V^*\operatorname{Ad}(r_{S_j}^*)\) and \(|(r_{S_j}^*-I)P|_j=|(r_{S_j}-I)P|_j\).
There are only finitely many paths at fixed \(t\) with the extra edges of these formulas.
The bound (12) on the filled form is unchanged by the common rescaling.
The same reasoning as in (17)–(18) gives, for fixed \(t\),
\[
          |LM^t\pi_j|_j\le \theta^t|L\pi_j|_j+o(1),\qquad
          |M^t\pi_j-\pi_j|_j\le C_q |L\pi_j|_j+o(1).
\]
Also \(|(r_{S_j}-I)(M^t\pi_j)_z|_j\rightarrow0\) at all unmarked triangles.
Choose \(t=t_j\rightarrow\infty\) sufficiently slowly that all three estimates hold with errors tending to zero, by choosing successively late tails for each integer \(t\).
Write \(G_j=M^{t_j}\pi_j\).
Since \(|L\pi_j|_j\) is bounded, \(|LG_j|_j\rightarrow0\).
At every vertex \(G_j\) is a positive contraction of ordinary trace \(r_j\).

Choose one spectral threshold \(s_j\in[1/3,2/3]\) at positive distance bounded below independently of \(j\) from the spectra of all \(G_{\nu,j}\).
Indeed there are at most \(4R\) eigenvalues at least \(1/4\) per vertex, counted with multiplicity, so the midpoint of a longest remaining interval works.
Write \(Q_{\nu,j}=\mathbf 1_{[s_j,1]}(G_{\nu,j})\).
Comparing the two spectral bases on each edge gives \(|LQ_j|_j=o(1)\).
In detail the squared Hilbert–Schmidt norm of a difference of selfadjoint matrices in two eigenbases is the sum of the squared eigenvalue differences weighted by squared overlaps of the basis vectors.
For spectral values on opposite sides the original difference is at least the fixed gap, bounding the corresponding indicator difference.
Moreover \(|Q_j-\pi_j|_j\le3|G_j-\pi_j|_j\), by restricting on the right to \(\pi_{\nu,j}\) and its complement separately and using \(1-s_j,s_j\ge1/3\).
For the unmarked triangles \(|(r_{S_j}-I)Q_{z,j}|_j=o(1)\), since \(G_{z,j}\) has inverse of norm at most three on this spectral range.

The \(Q_{\nu,j}\) have ranks at most \(3R\), and their ranks agree at every vertex for sufficiently large \(j\).
Indeed the rank difference on an edge is bounded by the squared ordinary Hilbert–Schmidt norm of the projection difference after transport, which tends to zero by \(r_j\le R\).
On any subsequence take a further subsequence where this common rank is fixed.
If the rank is positive, choose orthonormal bases of the ranges and compress each edge between the corresponding ranges.
The losses into their orthogonal complements tend to zero in ordinary Hilbert–Schmidt norm by the edge estimate, also on the reversed edges.
The compressed matrices thus have a subsequence converging to a unitary tuple of fixed size.
The unmarked relations hold in that tuple by telescoping the products and using the estimates on \(Q_{z,j}\).
Hence every marked word is the identity by the finite-dimensional obstruction.
Telescoping back to the original operators gives \(|(r_{S_j}-I)Q_{z,j}|_j\rightarrow0\) for each mark as well, also immediate at common rank zero.
Since this holds on a further subsequence of every subsequence, it holds on the sequence.
The loss in returning to \(\pi_{z,j}\) is at most \(2|Q_{z,j}-\pi_{z,j}|_j\), proving (25).

### Coefficients over a tower of finite groups

Take any tower \(B_j\) of finite quotient groups of \(B\), with the quotient maps from higher levels onto lower ones compatible with the maps from \(B\).
Use the finite models (20) for \(B\) acting by left translation on \(B_j\), with arbitrary coefficients \(a_{e,j}:B_j\rightarrow U(d)\) at fixed internal dimension \(d\).
Suppose the unmarked errors \(e(S_j)\) in the normalized Hilbert–Schmidt norm tend to zero.
For any fixed level \(k\), write \(E_k\) for averaging the entries over fibres of \(B_j\to B_k\), \(j\ge k\).
For a marked word \(r_{S_j}\) we have in the normalized norm
\[
  \limsup_j\|r_{S_j}-I\|_2
    \le C_q\limsup_j
                \left(\sum_e\|a_{e,j}-E_k a_{e,j}\|_2^2\right)^{1/2}. \tag{26}
\]
On coefficients the norm uses the uniform measure and normalized matrix trace.
The estimate holds also on every subsequence and after any vertex changes by matrix-valued multiplication unitaries.

Indeed take \(\pi_{\nu,j}\) at every vertex to be the projection onto functions constant on these fibres, of rank \(d|B_k|\).
Each diagonal block of this projection in the site basis is \((|B_k|/|B_j|)I_d\), and the same is true of every transport along a path since these unitaries permute the sites with internal unitaries.
Thus for any multiplication matrix its norm \(|\,\cdot\,|_j\) after multiplication on the right by any such transported projection is exactly its original normalized Hilbert–Schmidt norm, by trace cyclicity.
All triangle words are multiplication matrices by the full \(B\)-label identities.
This verifies (24) and gives the left side of (26).
The site translations and multiplication by \(E_k a_{e,j}\) commute with the initial projection.
The commutator with the remaining multiplier is bounded in \(|\,\cdot\,|_j\) by twice its normalized Hilbert–Schmidt norm, using the same trace calculation also for the adjoint.
This proves (26) by (25).
A vertex change by multiplication preserves the translation labels and conjugates each triangle word, proving the last assertion.

In particular, a marked distance bounded below by \(c>0\) would force a positive lower bound \(c/C_q\) on the liminf of the coefficient error in (26) for **every** fixed finite level, even after arbitrary such changes of bases.
Merely letting the tower grow and approximating fixed measurable coefficients cannot supply these models.
Arbitrary oscillation on growing levels, growing internal dimensions and general matrix models are still distinct possibilities.

## Sources and scope

The delegated researcher checked the following sources for the methods on 16 December 2026 UTC.

* For the spectral comparison, [Bekka, de la Harpe and Valette, draft of 23 February 2007, Chapter 5, p. 229](../literature/pdf/BHV08--draft-2007.pdf#page=235) attributes the local criterion to Żuk and Ballmann–Świątkowski following Garland.
  [Example 5.5.1 and Theorem 5.5.2, pp. 250–251](../literature/pdf/BHV08--draft-2007.pdf#page=256), and [Theorem 5.5.4, p. 254](../literature/pdf/BHV08--draft-2007.pdf#page=260), use the link walks and a lower bound greater than one half on the nonzero Laplace spectrum for the connected links.
  Our edge spaces include parallel edges, and we need the two-tuple estimate with errors.
  Equations (10)–(19) give the direct calculation independently of those criteria.
  The signed path construction and fixed point conclusion for trees are those of [Lemma 2.3.2 and Proposition 2.3.3, pp. 89–90](../literature/pdf/BHV08--draft-2007.pdf#page=95).
* For comparison of unitary cocycles the delegate checked [Popa, arXiv v8, Definition 4.1 and Lemma 4.2, pp. 32–33](../literature/pdf/Pop07--arxiv-v8.pdf#page=32) and the [weak mixing discussion on p. 21](../literature/pdf/Pop07--arxiv-v8.pdf#page=21).
  The use of a comparison representation and a polar part here also draws on [C533](Yin_C_A0533_v1.md#sources-and-scope).
  The independent colors, actual loop subgroup, compact operators and passage to the finite obstruction were checked for (20) above, without an invocation of a cocycle superrigidity theorem.
* The bounded public search for extensions with abelian kernel and sofic quotient, unitary cocycle rigidity on profinite actions, and the spectral criteria for property \((T)\) led to these comparisons.
  Hits about measurable cocycles with countable target were only search leads, since the finite tests would require uniform control of near solutions with matrix coefficients.
  The search did not supply a passage from arbitrary finite quotient models to fixed coefficients in (20), or a construction detecting a marked word in a hyperlinear image.
  The direct restrictions above use the local source checks at their linked statements or methods.
  We make no priority assertion.

## Current assessment

[Selected decision](#decision-reviewed-unitary-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T06:55 |
| status | open |
| reason | Check the comparison on different unitary tuples at the stated normalized scale, the two limits in the tensor argument and the fixed-level estimates without allowing the projection ranks to grow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the three choices of marks, constants, implications for near solutions and limitations for unrestricted approximations. |
| statement | [Tensor hypotheses](#multipliers-over-independent-tensor-factors-and-finite-dimensional-invariant-algebras) | The exact hypotheses for (20), including both choices of scalar factor. |
| statement | [Path restriction](#a-necessary-estimate-on-the-actual-finite-quotients) | Equations (24)–(25) for arbitrary near solutions with suitable bounded rank vertex projections. |
| statement | [Towers](#coefficients-over-a-tower-of-finite-groups) | Estimate (26) at every fixed level with the indicated vertex changes. |
| argument | [Spaces](#linear-maps-for-two-tuples) | All signs, weights, unitary actions and error norms in (10)–(11). |
| argument | [Spectrum](#the-estimate-on-the-edge-space) | Filled and omitted quadratic forms, Fourier estimate and inexact actions in (12)–(14). |
| argument | [Kernel](#the-exact-kernel-and-the-additive-test) | Closed range and the additive inequality (16) with its lifting restriction. |
| argument | [Iteration](#approximate-intertwining-at-the-vertices) | Dimension independent comparison, (17)–(19) and the quadratic bound (9). |
| argument | [Paths](#subdivision-and-stabilization) | Continuous and Hölder paths and the stabilized interpolation. |
| argument | [Order](#paths-that-also-keep-a-finite-order-relation) | Spectral rounding and the sharper path bound with a fixed order relation. |
| argument | [Fixed points](#the-group-after-normalization-at-the-vertices) | Tree normalization, property T, both fixed point tests, column restrictions and the central finite-order variant. |
| argument | [Loops](#loop-labels-and-independent-coordinates) | Finite index, tensor support and orbit argument. |
| argument | [Intertwiners](#intertwining-two-independent-copies) | The automorphisms, symmetric polar parts, supports, product over colors and independence in (21). |
| argument | [Compact operators](#compact-operators-from-the-finite-dimensional-invariant-algebras) | The two isometries, left and right multiplications in the indicated order, convergence, spectral subspaces and (20). |
| argument | [Low rank](#a-necessary-estimate-on-the-actual-finite-quotients) | Rescaling, paths, diagonal subsequence, common gap and the compactness argument for (25). |
| argument | [Application](#coefficients-over-a-tower-of-finite-groups) | Uniform diagonal of the transported projections, (26), its constants and necessity. |
| dependency | [C759 single point](Yin_C_A0759_v1.md#triangle-relations-and-restriction-of-the-indices) | Incidence notation and non-detection by sofic groups for the translated matching. |
| dependency | [C759 grids](Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) | Realization of marked values, transitive and hyperplane grids and the central pushout. |
| dependency | [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Realization of all triangle relations in B and common line increments. |
| dependency | [C708](Yin_C_A0708_v1.md#passing-to-a-vertex) | Property T and the tree restriction on column approximations. |
| dependency | [C708 normal case](Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel) | The application to a central subgroup of prime order killed by all sofic images. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Malcev residual finiteness for the finite dimensional unitary tuples. |
| support | [C533 support](Yin_C_A0533_v1.md#an-intertwiner-for-sparse-characters) | Removing auxiliary tensor coordinates. |
| support | [C533 colors](Yin_C_A0533_v1.md#combining-the-characters-and-recovering-an-orbit) | Joining independent copies via partial isometries. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=235) | Links and property T, Chapter 5 of the 2007 draft. |
| support | [Trees](../literature/pdf/BHV08--draft-2007.pdf#page=95) | Lemma 2.3.2 and Proposition 2.3.3 on the action on oriented paths. |
| support | [Pop07](../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | Comparison of cocycles and weak mixing. |
| support | [Sources](#sources-and-scope) | Scope and attribution of the methods. |

### Decision reviewed-unitary-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:10 |
| status | proved |
| reason | The weighted link calculation is uniform in the matrix dimension. The two support projections agree in the tensor argument after changing the assigned colors. In the tower comparison the column representation gives the stated ranks. The signed eigenvalue list of the earlier Wenger graph calculation supplies attribution for the scalar norm only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the three choices of marks, constants, implications for near solutions and limitations for unrestricted approximations. |
| statement | [Tensor hypotheses](#multipliers-over-independent-tensor-factors-and-finite-dimensional-invariant-algebras) | The exact hypotheses for (20), including both choices of scalar factor. |
| statement | [Path restriction](#a-necessary-estimate-on-the-actual-finite-quotients) | Equations (24)–(25) for arbitrary near solutions with suitable bounded rank vertex projections. |
| statement | [Towers](#coefficients-over-a-tower-of-finite-groups) | Estimate (26) at every fixed level with the indicated vertex changes. |
| argument | [Spaces](#linear-maps-for-two-tuples) | All signs, weights, unitary actions and error norms in (10)–(11). |
| argument | [Spectrum](#the-estimate-on-the-edge-space) | Filled and omitted quadratic forms, Fourier estimate and inexact actions in (12)–(14). |
| argument | [Kernel](#the-exact-kernel-and-the-additive-test) | Closed range and the additive inequality (16) with its lifting restriction. |
| argument | [Iteration](#approximate-intertwining-at-the-vertices) | Dimension independent comparison, (17)–(19) and the quadratic bound (9). |
| argument | [Paths](#subdivision-and-stabilization) | Continuous and Hölder paths and the stabilized interpolation. |
| argument | [Order](#paths-that-also-keep-a-finite-order-relation) | Spectral rounding and the sharper path bound with a fixed order relation. |
| argument | [Fixed points](#the-group-after-normalization-at-the-vertices) | Tree normalization, property T, both fixed point tests, column restrictions and the central finite-order variant. |
| argument | [Loops](#loop-labels-and-independent-coordinates) | Finite index, tensor support and orbit argument. |
| argument | [Intertwiners](#intertwining-two-independent-copies) | The automorphisms, symmetric polar parts, supports, product over colors and independence in (21). |
| argument | [Compact operators](#compact-operators-from-the-finite-dimensional-invariant-algebras) | The two isometries, left and right multiplications in the indicated order, convergence, spectral subspaces and (20). |
| argument | [Low rank](#a-necessary-estimate-on-the-actual-finite-quotients) | Rescaling, paths, diagonal subsequence, common gap and the compactness argument for (25). |
| argument | [Application](#coefficients-over-a-tower-of-finite-groups) | Uniform diagonal of the transported projections, (26), its constants and necessity. |
| dependency | [C759 single point](Yin_C_A0759_v1.md#triangle-relations-and-restriction-of-the-indices) | Incidence notation and non-detection by sofic groups for the translated matching. |
| dependency | [C759 grids](Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) | Realization of marked values, transitive and hyperplane grids and the central pushout. |
| dependency | [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Realization of all triangle relations in B and common line increments. |
| dependency | [C708](Yin_C_A0708_v1.md#passing-to-a-vertex) | Property T and the tree restriction on column approximations. |
| dependency | [C708 normal case](Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel) | The application to a central subgroup of prime order killed by all sofic images. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Malcev residual finiteness for the finite dimensional unitary tuples. |
| support | [C533 support](Yin_C_A0533_v1.md#an-intertwiner-for-sparse-characters) | Removing auxiliary tensor coordinates. |
| support | [C533 colors](Yin_C_A0533_v1.md#combining-the-characters-and-recovering-an-orbit) | Joining independent copies via partial isometries. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=235) | Links and property T, Chapter 5 of the 2007 draft. |
| support | [Trees](../literature/pdf/BHV08--draft-2007.pdf#page=95) | Lemma 2.3.2 and Proposition 2.3.3 on the action on oriented paths. |
| support | [Pop07](../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | Comparison of cocycles and weak mixing. |
| support | [Sources](#sources-and-scope) | Scope and attribution of the methods. |
| support | [Wenger graphs](../literature/pdf/CLL14--arxiv-v1.pdf#page=4) | Cioabă, Lazebnik and Li, Theorem 2.1 (2), for the same nontrivial incidence norm in the unpunctured graph with the two vertex types reversed. |
| review | [R712](../audits/reviews/Yin_R_A0712_v1.md#finding) | All three parts with the path, coefficient and order conditions in the proof, and the precise earlier spectral calculation. |
