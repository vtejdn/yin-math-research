---
author: Yin
---
# A determinant gap along abelian kernels from a nonintegral rank

A single projection of intermediate trace can record the distance to the next occurrence of an event.
A second family of lamps tests whether that distance is divisible by the period of the lamps.
A positive probability of divisibility, however small, makes the logarithmic determinant of a further cyclic pencil vanish.
With no period the logarithm is strictly positive.
Two fixed systems of linear equations preserve the exact difference on passing to integral matrices.

A delegated researcher for Yin developed this project deduction on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [complex rank question](../tasks/Yin_T_A0001_v1.md#contract).
The return map comes from [C529](Yin_C_A0529_v1.md#a-common-corner-and-first-returns) and the window calculation uses [C836](Yin_C_A0836_v1.md#exact-rank-increments).
For comparison, [C845](Yin_C_A0845_v1.md#statement) uses a transcendental coefficient and increasing kernels.
The [Heisenberg example](../ledger/Yin_L_F0062_v1.md#finite-quotient-counterexample) uses finite quotients.
Here all the quotients are infinite, and torsion freeness is preserved from the group carrying the projection.

## Statement

Use left convolution, the canonical trace \(\tau\) summed on matrix diagonals, and the singular measure \(\sigma_Y(E)=\tau\mathbf1_E(|Y|)\) for a bounded matrix \(Y\).
Write
\[
  r(Y)=\sigma_Y((0,\infty)),\qquad
  \mathcal P(Y)=\int_{(0,\infty)}\log t\,d\sigma_Y(t).
\]
Write \(D(G)\) for \(\mathcal P(Y)\ge0\) on all finite integral group-ring matrices over \(G\), and \(D_{\mathrm{pow}}(G)\) for \(D(G^j)\) for all integers \(j\ge1\).
Rectangular matrices are allowed by padding with zeros.

### A consequence of failure of complex strong Atiyah

Suppose a torsion-free discrete group \(G\) satisfying \(D_{\mathrm{pow}}(G)\) has a finite matrix over \(\mathbb CG\) of nonintegral rank.
Then there are a two-generator torsion-free group \(\Gamma\), a normal free abelian subgroup \(A\) and a strictly descending chain \(N_1>N_2>\cdots\) of normal subgroups of \(\Gamma\) in \(A\), with trivial intersection, having the following properties.

* The groups \(\Gamma_k=\Gamma/N_k\) and \(\Gamma_\infty=\Gamma\) are infinite, torsion-free and satisfy \(D_{\mathrm{pow}}\).
  The quotients converge to \(\Gamma\) with the induced markings.
* There is a fixed integral rectangular matrix \(B(M)=B_0+M B_1\) over \(\Gamma\), with \(B_0,B_1\) independent of the integer \(M\ge2\), and a finite constant \(C\ge0\) independent of both \(M\) and \(k\), such that
  \[
      \mathcal P_{\Gamma_k}(B(M))=C \quad(k<\infty),\qquad
      \mathcal P_\Gamma(B(M))=C+\log M .                             \tag{1}
  \]
  We use the same notation for the images of the matrix.
  The kernel projection is the image of one fixed projection over the von Neumann algebra of a common subgroup on which all the quotient maps are injective.
  The positive integral square matrix \(B(M)^*B(M)\) has twice these logarithms.
* If \(G\) is amenable, all groups in this conclusion can be taken amenable.
  If \(G\) is sofic, one can take all the groups sofic and \(B(M)\) **square and injective** at every level including the limit.
  These are separate choices.

In particular, for either the torsion-free \(D_{\mathrm{pow}}\) class or its amenable subclass, convergence on just these chains for positive integral Gram matrices with constant kernel projection as above would imply complex strong Atiyah in that class.
For torsion-free sofic groups the same implication holds with the convergence test restricted to injective positive integral Gram matrices.
For each fixed \(M\), (1) violates uniform integrability of the negative logarithm on the positive spectrum, while every fixed integral matrix in the markings has a uniform lower bound.

### Other scopes

There is an **unconditional** example satisfying (1) with \(B(M)\) square and injective and the same chain properties, allowing torsion in \(\Gamma_k\) and \(\Gamma\).
All groups here are solvable and all their elements of finite order lie in a normal elementary abelian \(2\)-subgroup of the respective group.

For the full torsion-free class suppose only that complex strong Atiyah fails.
Then either a two-generator torsion-free group has an injective positive integral Gram matrix of logarithm \(-\infty\), or (1) holds on a torsion-free chain as above with \(B(M)\) square and injective and with \(C\) finite.
In this last assertion we impose no \(D_{\mathrm{pow}}\) condition on the groups and no sign on \(C\).
Thus individual integral determinant class on torsion-free groups and convergence on these chains for injective positive integral Gram matrices together would imply complex strong Atiyah on all torsion-free groups.

The arguments give no nonintegral rank on a torsion-free group and leave open whether there is an unconditional torsion-free example of (1).

## Argument

### Obtaining the projection

In the affiliated algebra \(L^0(\mathcal N(K))\) use the actual [regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) \(R_{\mathbb Q}(K)\) of \(\mathbb QK\), using finite expressions with relative inverses.
The [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}(K)\) uses only inverses of actual affiliated units.
Both constructions are preserved under subgroup inclusion, with the same spectral laws, by [decomposition on right cosets](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The relative inverse also acts copy by copy in this decomposition.

We need a finitely generated group \(K\) with a scalar projection
\[
               \pi\in R_{\mathbb Q}(K),\qquad 0<p:=\tau(\pi)<1 .       \tag{2}
\]
Restrict the initial group to the subgroup generated by the supports of a witnessing matrix.
By [C96, part 2](Yin_C_A0096_v1.md#decision-alternating-coefficients) a finite direct power \(K\) of this subgroup has a rational matrix of nonintegral rank.
If (2) were impossible, every nonzero scalar in \(R_{\mathbb Q}(K)\) would have both supports equal to \(1\), since the supports belong to the ring by relative inversion.
Thus the ring would be a division ring, and row and column elimination would give integral rank, as the elementary matrices are affiliated units.
This proves (2).
Subgroups and finite powers preserve \(D_{\mathrm{pow}}\), amenability and torsion freeness.

For the square injective conclusion in the sofic and unrestricted torsion-free cases we use a possibly different finitely generated torsion-free \(K\) with \(\pi\in D_{\mathbb Q}(K)\) of trace \(1/2\).
Here we specify the group operations in [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) to keep track of soficity.
Starting at the finite power above, its [scalar and interval construction](Yin_C_A0248_v2.md#a-scalar-with-a-small-positive-kernel) uses two restricted wreath products by the infinite cyclic group and a direct product with the solvable group of (3) there.
Its [integral realizations](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) therefore give a matrix of nullity \(1/2\) within this class of groups.
[C248 (9) and (10)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) use a free product with an infinite cyclic group and two independent free factors for the complementary nullities, here both \(1/2\).
This gives the required projection in the division closure.
All these operations preserve soficity when the initial group is sofic.
For the wreath products see [C555](Yin_C_A0555_v1.md#two-generators-suffice), for free products see [C659](Yin_C_A0659_v1.md#free-products-and-amalgamation), and finite direct products use products of permutation models.
The extra solvable group is sofic by Følner sets.
Sofic groups satisfy \(D_{\mathrm{pow}}\) by the product assertion and [Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001).

For the unconditional example take \(K=\langle g\mid g^2=1\rangle\) with \(\pi=(1+g)/2\in\mathbb QK\).

### Two families of lamps

Let \(I_n=\mathbb Z/n\mathbb Z\) and \(I_\infty=\mathbb Z\).
For \(s=n\) or \(\infty\) use the groups
\[
 \begin{split}
 T&=K^{(\mathbb Z)}\rtimes\langle t\rangle,\\
 H_s&=\big(K^{(\mathbb Z)}\times\mathbb Z^{(I_s)}\big)\rtimes\langle t\rangle,\\
 J_s&=H_s^{(\mathbb Z)}\rtimes\langle u\rangle .
 \end{split}                                                         \tag{3}
\]
The superscript in parentheses denotes finite support.
Each infinite cyclic generator translates the positions of its base by one, and \(t\) translates both families in \(H_s\).
Use the generating list of \(K\) at zero, the generator \(h\) of the extra abelian lamp at zero and \(t\), all at the zero site for \(u\), together with \(u\).
The subgroup \(T\) at the outer origin is common to all groups.

Folding the extra abelian lamps modulo \(n\), by summing their entries in each residue class, induces \(J_\infty\rightarrow J_n\).
The maps factor through \(J_m\) when \(n\mid m\).
Their kernels are contained in the normal free abelian subgroup consisting of the extra lamps at all outer sites.
For every given element, only finitely many positions occur, so folding detects every nonidentity element for all sufficiently large \(n\).
For \(n=2^k\) the kernels decrease strictly, as seen on \(h^{-1}t^n h t^{-n}\).

Torsion freeness passes through (3) by projection to the infinite cyclic quotients and then to the coordinates of the bases.
For the case of \(K\) of order two, the copies of \(K\) form a normal elementary abelian \(2\)-subgroup with torsion-free quotient.
Amenability and solvability each pass through (3) when present, using the directed union of finite products for amenability and the common bound on derived length in each base for solvability.

For \(D_{\mathrm{pow}}\) use the [product and shift arguments of C555](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree).
In detail the property passes to subgroups of arbitrary powers of a single group with the property, and from \(L\) to \(L^{\mathbb Z}\rtimes\mathbb Z\) with the unrestricted base.
Take a nontrivial torsion-free \(K\) first, so that \(K\times\mathbb Z\) embeds in \(K^2\).
Then \(H_s\) embeds in the unrestricted shift extension of \(K\times\mathbb Z\) by repeating the extra lamps periodically for finite \(s\).
The outer extension is a subgroup of another unrestricted shift extension.
The same proof works for soficity by C555, also with \(K\) of order two since then \(K\times\mathbb Z\) is sofic directly.

### A bounded normal weight

Use the projection \(\pi\) at zero in \(T\), and set \(\pi_j=t^{-j}\pi t^j\).
These projections commute and are independent for the trace, by the product trace on distinct sites.
The return map of [C529 (4)](Yin_C_A0529_v1.md#a-common-corner-and-first-returns) takes the form
\[
   V=\pi t(1-(1-\pi)t)^{-1}\pi,\qquad
   f_d=\pi\left(\prod_{0<j<d}(1-\pi_j)\right)\pi_d,\quad d\ge1.
\]
The inverse is an actual affiliated inverse.
Indeed \(\xi=(1-\pi)t\xi\) gives \(\pi t\xi=0\) by equality of norms, so \(\xi=t\xi\), forcing \(\xi=0\) since \(t\) has infinite order.
The disjoint projections \(f_d\) have traces \(p^2(1-p)^{d-1}\) summing to \(p\), so their sum is \(\pi\).
On \(f_d\) the inverse acts by the finite sum \(1+t+\cdots+t^{d-1}\), as is checked by left multiplication by \(1-(1-\pi)t\).
Thus \(V f_d=t^d f_d\).
The final projections \(t^d f_d t^{-d}\) are disjoint, since they record the previous occurrence on the other side of zero at different distances.
Their sum is \(\pi\) by the same trace calculation.
The strong sum of these partial isometries agrees with \(V\), since the affiliated difference has kernel containing \(1-\pi\) and every \(f_d\).
In particular \(V\) is bounded and belongs to the same type of closure over \(T\) as \(\pi\).

Put \(h_d=t^{-d}h t^d\), and use the weight
\[
        W_s=1-\pi+h\pi-V^*hV
            =1-\pi+\sum_{d\ge1}(h-h_d) f_d\quad\text{in }\mathcal N(H_s).
                                                                    \tag{4}
\]
Indeed \(h\) commutes with the final projections, so all cross terms in the compression vanish.
The terms on the right belong to a commuting normal family and the sum converges strongly.
In particular \(\|W_s\|\le2\).
The extra lamps have independent circle Haar laws at distinct positions and are independent of all \(f_d\).
This follows from the trace of the direct product base in (3).
At a finite level the weight has a zero atom of mass
\[
              \delta_n=\sum_{l\ge1}p^2(1-p)^{ln-1}>0 ,
\]
since \(h=h_d\) precisely when \(n\mid d\), and otherwise \(h^{-1}h_d\) has circle Haar law.
At infinity there is no zero atom, and \(\log|W_\infty|\) has mean zero and finite second moment.
In fact the nonconstant contributions have the law of \(\log|1-z|\) for circle Haar \(z\).
The singularity is logarithmic in the angle, and the zero mean follows by integrating the real part of the power series for \(\log(1-rz)\) and taking \(r\) up to one.
For \(r\ge1/2\), the identity \(|1-rz|^2=(1-r)^2+r|1-z|^2\) gives an integrable majorant for the absolute logarithm.

### The logarithm on the outer shift

Consider
\[
                   X_s=1-M W_s u\quad \text{in }\mathcal N(J_s)
\]
with \(W_s\) placed at the outer origin.
The translates \(u^j W_s u^{-j}\) are independent commuting normal weights of the same law, and every nonzero power of \(u\) times a base element has trace zero.
Thus the [tracial extension and windows of C836 (1)](Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows) apply to the abelian von Neumann algebra of the translates.
The square window of length \(N\) is triangular with diagonal \(1\), so \(r(X_s)=1\) by [C836 (2)](Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows).
The full output window has in column \(j\), \(0\le j<N\), the entries \(-M w_j,1\) in rows \(j,j+1\), where \(w_j\) are the independent weights.
Deleting row \(l\) gives a maximal minor of modulus \(\prod_{0\le j<l}M|w_j|\).
As in [C855](Yin_C_A0855_v1.md#an-integrable-comparison), the Gram determinant is the sum of the squares of these moduli, including \(1\) for the empty product.
By [C836 (6)](Yin_C_A0836_v1.md#exact-rank-increments) for the injective \(X_s\),
\[
   \mathcal P(X_s)
      =\lim_{N\rightarrow\infty}
       \frac1{2N}\mathbb E\log\left(\sum_{l=0}^N
                    \prod_{0\le j<l} M^2|w_j|^2\right).               \tag{5}
\]

At a finite level \(n\) the number \(L\) of consecutive nonzero weights beginning at \(j=0\) has mean \((1-\delta_n)/\delta_n\).
The logarithm in (5) lies between zero and \(\log(N+1)+2L\log(2M)\).
Hence \(\mathcal P(X_n)=0\) for each \(n\).
At infinity write \(S_l=\sum_{0\le j<l}\log|w_j|\).
Half the logarithm in (5) lies between \(N\log M+S_N\) and
\[
             N\log M+\max_{l\le N}|S_l|+\tfrac12\log(N+1).
\]
Here \(\mathbb E\max_{l\le N}|S_l|=o(N)\).
For a fixed block length \(b\), bound the maximum by the sum of the absolute sums of the disjoint complete blocks plus \(b\max_{0\le j<N}|\log|w_j||\).
Dividing its expectation by \(N\) gives at most
\(\|\log|W_\infty|\|_2(b^{-1/2}+bN^{-1/2})\) by independence and centering.
First let \(N\) and then \(b\) tend to infinity.
This proves
\[
                   \mathcal P(X_\infty)=\log M .                       \tag{6}
\]

### Integral equations with fixed auxiliary kernels

Only the two bounded operators
\[
                  A_1=(\pi,V)^{\mathsf T},\qquad A_2=V^*
\]
need auxiliary equations, and both are over the fixed subgroup \(T\).
For \(i=1,2\) take fixed integral matrices \(D_i,d_i\) over \(T\) and coordinate selections \(j_i\) so that, on right affiliated columns, the equations
\[
              D_i z+d_i x=0,\qquad y=j_i z                            \tag{7}
\]
have a solution for every \(x\) and prescribe exactly \(y=A_i x\).
Write \(j_1=(j_\pi,j_V)^{\mathsf T}\).
These are the [graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails), with the input separated from all remaining coordinates and denominators cleared in the equations.
For example the relative inverse of \(a\) at \(x\) has output \(y\) given by \(y=a^*w\), \(a^*(ay-x)=0\), since these require \(y\) in the initial support and \(ay\) equal to the range projection applied to \(x\).
Introducing separate variables for each occurrence gives the equations over the original group ring.
The same graph identities hold in all the ambient affiliated rings by the same construction.
When (2) holds in the division closure, we can take \(D_i\) square with an affiliated inverse.
Indeed the [Schur realization of C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) writes \(A_i=D-C'L^{-1}B'\) with \(L\) a square affiliated unit.
The equations \(Lv=B'x,\ y+C'v=Dx\) have square invertible auxiliary block and a coordinate output \(y\).
Clearing denominators preserves that property.

Define the integral matrix \(B(M)\) by its action on \((x,z_1,z_2)\),
\[
 \begin{pmatrix}
  (1-Mu)x+M(1-h)j_\pi z_1+M j_2 z_2\\
  D_1 z_1+d_1 u x\\
  D_2 z_2+d_2 h j_V z_1
 \end{pmatrix}.                                                       \tag{8}
\]
Solving the last two rows equal to zero gives first row \(X_s x\), by (4).
Since \(X_s\) is injective, the kernel projection of (8) is
\(\operatorname{diag}(0,\kappa_1,\kappa_2)\) with \(\kappa_i\) the kernel projection of \(D_i\).
Indeed \(j_i\kappa_i=0\) by (7), so after \(x=0\) the last two rows give precisely the two independent kernels.
The calculation on affiliated columns computes Hilbert kernel projections by [the support description of C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate).

Suppose now that both \(\mathcal P_T(D_i)>-\infty\), as holds under \(D(T)\).
We prove the exact formula
\[
        \mathcal P_{J_s}(B(M))=\mathcal P_{J_s}(X_s)
                           +\mathcal P_T(D_1)+\mathcal P_T(D_2).       \tag{9}
\]

Write \(D_i=U_i|D_i|\) in polar form.
By solvability in (7), \(U_iU_i^*d_i=d_i\).
Multiplying the two lower row blocks of (8) on the left by \(U_i^*\) gives a square matrix with unchanged input Gram matrix.
All columns and rows on the auxiliary kernel coordinates \(\kappa_i\) vanish, since \(j_i\kappa_i=0\) and \(\kappa_i U_i^*=0\).
Adding the identity on those coordinates therefore leaves the omitted logarithm unchanged.
The resulting square matrix has the same first row block and lower rows
\[
       F_1 z_1+U_1^*d_1u x,\qquad F_2 z_2+U_2^*d_2 h j_V z_1,
       \qquad F_i=|D_i|+\kappa_i .
\]
Each \(F_i\) is injective with full logarithm \(\mathcal P_T(D_i)\).
In particular \(R_i=-F_i^{-1}U_i^*d_i\) has integrable positive logarithm by the [affiliated logarithmic ring of HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Indeed \(\kappa_iU_i^*=0\) gives \(\kappa_iR_i=0\), and hence \(D_iR_i=-U_iU_i^*d_i=-d_i\).
It follows from (7) that \(j_iR_i=A_i\).

Make the triangular change of variables
\[
             z_1=v_1+R_1 u x,\qquad
             z_2=v_2+R_2 h j_V z_1 .
\]
Its matrix is a product of two elementary block additions in that ring, each with full logarithm zero.
Indeed the inverse is obtained by changing the sign and is unitarily conjugate by a diagonal sign matrix.
Multiplicativity and finiteness of both logarithms give the assertion.
After this change the lower rows are \(F_i v_i\), and the top row becomes
\[
          X_s x+ M\big((1-h)j_\pi+V^*h j_V\big)v_1+M j_2 v_2 .
\]
All blocks are now bounded and the diagonal blocks are injective.
The [bounded triangular determinant formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), with the summed matrix trace, gives the sum of their full logarithms.
Multiplicativity for the change of variables proves (9), since the completed square matrix has trivial kernel.

This gives (1) on the groups \(J_s\) with \(C=\mathcal P_T(D_1)+\mathcal P_T(D_2)\).
Under \(D_{\mathrm{pow}}\) the constant is nonnegative.
In the unrestricted torsion-free case we took the division closure choice.
If either auxiliary logarithm is \(-\infty\), that \(D_i^*D_i\) on \(T\) is already a positive injective integral matrix of logarithm \(-\infty\).
Otherwise (9) holds with finite \(C\).

### Two generators and the normal chain

We spell out the effect on the kernels of the [two-generator substitution of C555 (5)](Yin_C_A0555_v1.md#two-generators-suffice).
For a group \(L\) let \(S(L)\) be the group of functions \(\mathbb Z\rightarrow L\) constant on the pieces of some finite partition into intervals.
The group operation is pointwise.
Form
\[
    E(L)=\big(S(L)\rtimes\langle v\rangle\big)^{(\mathbb Z)}
                                                  \rtimes\langle b\rangle
\]
using infinite cyclic translations by one in both steps.
For a generating list \(l_1,\ldots,l_m\) of \(L\), the function \(p_i\) is \(l_i\) on the nonnegative integers and the identity elsewhere.
Take \(a\) to have value \(v\) at position \(1\), value \(p_i\) at \(2^i\), and identity elsewhere.
Let \(\Gamma(L)=\langle a,b\rangle\le E(L)\).
With \([c,d]=cdc^{-1}d^{-1}\), the words
\[
                    [b^{1-2^i}a b^{2^i-1},a]
\]
give \(l_i\) in the same copy of \(L\) at inner site zero and outer site one.
Indeed a nonzero difference of two of the powers of two specifies the ordered pair uniquely by its largest power-of-two divisor, so the two functions meet only at \(1\).
There the commutator is \([p_i,v]\) as required.
This is an embedding of \(L\), compatible with every quotient carrying the indicated generating lists.

Both steps embed in the unrestricted shift extensions used above, giving \(D_{\mathrm{pow}}\) and soficity under the corresponding hypotheses.
Amenability passes since \(S(L)\) is a directed union of finite powers and the outer base is a restricted direct sum.
Torsion freeness and solvability pass as in (3).
If \(L\) has a normal elementary abelian \(2\)-subgroup with torsion-free quotient, the map to \(E\) of that quotient has elementary abelian \(2\)-kernel and torsion-free image, giving the same conclusion for \(\Gamma(L)\).

Take \(\Gamma=\Gamma(J_\infty)\), with \(N_k\) the kernel of the induced surjection to \(\Gamma(J_{2^k})\).
The subgroups decrease strictly by the embedded copy of \(J_\infty\), and the intersection is trivial by pointwise evaluation of the functions and the unchanged shift coordinates.
Each group is infinite since it contains the outer shift.
For the common normal free abelian subgroup take the kernel in \(\Gamma\) of the map induced by killing the extra lamps in \(J_\infty\).
Indeed if \(A_0\) denotes the group of all those lamps, the corresponding kernel in \(E(J_\infty)\) is \(S(A_0)^{(\mathbb Z)}\).
The leftmost value and the finitely many jumps identify \(S(A_0)\) with \(A_0\oplus A_0^{(\mathbb Z)}\), so this is free abelian.
Every subgroup here is free abelian, by intersecting with successive finite initial spans of a countable basis and splitting each new cyclic quotient.
The kernel projection for (8) and the matrix itself transport along the compatible embeddings, with their singular laws unchanged.
The same embedding for \(L=T\) handles the individual divergent Gram matrix if that case occurs.

### Loss on the positive spectrum

Fix \(M\ge2\) and denote the singular measures of the resulting \(B(M)\) by \(\sigma_k,\sigma_\infty\).
The norms are bounded by the fixed sum of absolute coefficients.
Every moment of the Gram matrix stabilizes since it involves finitely many word tests, so these measures converge weakly by polynomial approximation.
The zero masses agree.
For every \(0<c<1\) the integrals of \(\log\max(t,c)\) on the positive spectrum therefore converge by subtracting the equal contributions at zero.
Subtracting (1) gives
\[
      \lim_{k\rightarrow\infty}
        \int_{(0,c]}\log(c/t)\,d\sigma_k(t)
        =\log M+\int_{(0,c]}\log(c/t)\,d\sigma_\infty(t).
\]
The rightmost integral tends to zero as \(c\downarrow0\).
The integrands on the left are bounded above on their intervals by \(|\log t|\), proving the asserted failure of uniform integrability.
Taking the Gram matrix squares the singular values and doubles every omitted logarithm.

## Current assessment

[Selected decision](#decision-reviewed-abelian-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:18 |
| status | open |
| reason | This proposal derives an exact logarithmic gap from a nonintegral rank and gives an unconditional example with torsion. The transfers through the auxiliary kernels and the assertions about the group classes require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional torsion-free conclusions and the solvable example with torsion, including the scopes of the injectivity and determinant hypotheses. |
| argument | [Argument](#argument) | Construction of the projection, first returns, two shift extensions, exact determinant transfer, two generators and the positive spectral tail. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 2 for a rational rank failure on a finite power of the finitely generated subgroup. |
| dependency | [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The construction through (10) of a half-trace projection in a division closure for the sofic and unrestricted torsion-free conclusions. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, spectral laws and affiliated operations. |
| dependency | [C555](Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) | Product and cyclic extension arguments for the finite power bounds and soficity, and the two-generator substitution (5). |
| dependency | [C659](Yin_C_A0659_v1.md#free-products-and-amalgamation) | Soficity of free products in the division closure construction. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [C529](Yin_C_A0529_v1.md#a-common-corner-and-first-returns) | Formula (4) there for the first return to an independent event. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | The windows (1), ranks (2) and injective logarithm formula (6) on the outer cyclic extension. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Linear equations for relative inverses with unrestricted auxiliary kernels. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Square invertible auxiliary equations for the division closure case. |
| dependency | [C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate) | Affiliated column kernels and their Hilbert projections. |
| dependency | [HS07 logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion and multiplication with finite logarithms and the summed matrix trace. |
| dependency | [HS07 triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Factorization after the auxiliary variable changes in (9). |
| support | [C855](Yin_C_A0855_v1.md#an-integrable-comparison) | The maximal minor calculation for a two-term pencil. |
| support | [C845](Yin_C_A0845_v1.md#statement) | Comparison with increasing kernels and complex coefficients. |
| support | [Finite quotients](../ledger/Yin_L_F0062_v1.md#finite-quotient-counterexample) | Scope of the comparison with the Heisenberg example. |

### Decision reviewed-abelian-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:24 |
| status | proved |
| reason | I accept the first return construction, the exact logarithmic transfer through fixed auxiliary kernels and the passage to two generators. The torsion-free construction needs a nonintegral rank and the stated hypotheses for each group class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional torsion-free conclusions and the solvable example with torsion, including the scopes of the injectivity and determinant hypotheses. |
| argument | [Argument](#argument) | Construction of the projection, first returns, two shift extensions, exact determinant transfer, two generators and the positive spectral tail. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 2 for a rational rank failure on a finite power of the finitely generated subgroup. |
| dependency | [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The construction through (10) of a half-trace projection in a division closure for the sofic and unrestricted torsion-free conclusions. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, spectral laws and affiliated operations. |
| dependency | [C555](Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) | Product and cyclic extension arguments for the finite power bounds and soficity, and the two-generator substitution (5). |
| dependency | [C659](Yin_C_A0659_v1.md#free-products-and-amalgamation) | Soficity of free products in the division closure construction. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [C529](Yin_C_A0529_v1.md#a-common-corner-and-first-returns) | Formula (4) there for the first return to an independent event. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | The windows (1), ranks (2) and injective logarithm formula (6) on the outer cyclic extension. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Linear equations for relative inverses with unrestricted auxiliary kernels. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Square invertible auxiliary equations for the division closure case. |
| dependency | [C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate) | Affiliated column kernels and their Hilbert projections. |
| dependency | [HS07 logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion and multiplication with finite logarithms and the summed matrix trace. |
| dependency | [HS07 triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Factorization after the auxiliary variable changes in (9). |
| support | [C855](Yin_C_A0855_v1.md#an-integrable-comparison) | The maximal minor calculation for a two-term pencil. |
| support | [C845](Yin_C_A0845_v1.md#statement) | Comparison with increasing kernels and complex coefficients. |
| support | [Finite quotients](../ledger/Yin_L_F0062_v1.md#finite-quotient-counterexample) | Scope of the comparison with the Heisenberg example. |
| review | [R1162](../audits/reviews/Yin_R_A1162_v1.md#finding) | All conclusions and inputs, including the two choices of projection, fixed kernel projections and the individual divergence alternative. |
