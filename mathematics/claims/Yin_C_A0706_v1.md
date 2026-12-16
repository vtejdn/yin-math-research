---
author: Yin
---

# Rectangular monomials on a finite rotation of a measurable graph

The main researcher for Yin suggested using the concentration of the graph of a measurable circle function to test a rectangular array of monomials.
The delegated researcher developed the independence and quantitative estimates below on 15 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The graph may have no regularity as a function of its base point.
We use many more powers of the base coordinate than of the function.
The [last section](#conditional-descent-for-torsion-free-abelian-subgroups) applies the estimates together with the [short word and coefficient reductions](Yin_C_A0705_v1.md#statement), subject to an extra hypothesis on the cost of the interval projection.

## Statement

Use left convolution, the group von Neumann algebra \(M_G\), its trace summed on matrix diagonals as \(\operatorname{tr}\), and \(\operatorname{rk}\) for the trace of the range projection.
Use the affiliated algebra \(U_G\), the actual regular closure \(R_K(G)\) and its rank closure \(E_K(G)\) over a conjugation-stable coefficient field \(K\) as in [C699](Yin_C_A0699_v1.md#statement).
Let \(G\) be a discrete group with \(h\) of infinite order and \(H=\langle h\rangle\).
View \(U_H\) as measurable functions on the circle with Haar probability, finite almost everywhere and identified up to null sets.
Suppose that \(E_{\mathbb C}(J)\cap U_H\) is a field for each countable amalgam of copies of \(G\) over \(\langle h^{q_i}\rangle\) used below and for the amalgam of all these groups over their common first \(G\).
For this hypothesis one can use [C694, (8)](Yin_C_A0694_v1.md#statement) for all groups, or just for torsion-free groups if \(G\) is torsion-free.
Only free products with amalgamation are needed for the field hypothesis.

Let \(f(h)\in E_{\mathbb C}(G)\cap U_H\) be unitary and transcendental over \(\mathbb C(h)\).
Take a sequence of positive periods \(q_i\to\infty\), each dividing the next, together with positive integers \(n_i,d_i\) satisfying eventually
\[
 \begin{split}
     & n_i d_i\ge c q_i,\qquad
       n_i d_{i+1}+n_{i+1} d_i<q_i,\qquad 0<c<1,\\
     &\log q_i=o(d_i),\qquad d_i=o(n_i).
 \end{split}                                                         \tag{1}
\]
For example take \(q_i=2^i\), \(d_i=2^{\lfloor i/3\rfloor}\), \(n_i=q_i/(8d_i)\) for \(i\ge6\).
For \(q=q_i,\ n=n_i,\ d=d_i\), use the matrix
\[
      W(\lambda)_{\xi,(a,b)}
             =q^{-1/2}\xi^a f(\xi)^b,\quad
      \xi^q=\lambda,\quad 0\le a<n,\quad 0\le b<d                     \tag{2}
\]
with \(\lambda\) on the unit circle.
On a single infinite subsequence the following assertions hold.

1. For almost every \(\lambda\) all \(nd\) columns are linearly independent.
2. For every fixed \(A>0\) and all sufficiently late indices on the subsequence, the average number of singular values in \((0,\exp(-A d)]\) is at least \(c q/100\), with Haar probability for the average over \(\lambda\).

The dependence on \(A\) is only in how late one must start.
Thus the average sum of negative logarithms of the positive singular values below one, divided by \(q d\), tends to infinity on this subsequence.
The cost of realizing the long interval of \(n\) powers in (2) is addressed separately below.

A further conclusion concerns the class of **all** discrete groups.
If every integral square group matrix on every group is of determinant class with zero omitted and the [additional interval hypothesis (6)–(7)](#cost-of-the-interval-projection) holds for a sequence as in (1), then the [two equalities in (9)](#conditional-descent-for-torsion-free-abelian-subgroups) and equality of the complex rank-closure filtrations hold for every torsion-free abelian subgroup.
The interval hypothesis is open.
It is not used for assertions 1 and 2.

## Argument

### Independence along a subsequence

We first put all the rotated functions in one field.
For any of the periods \(q\), [C548, the extraction before (11)](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) gives
\[
                       f(h)=\sum_{a=0}^{q-1}h^a u_a(h^q)
\]
with \(u_a(h^q)\) in the complex rank closure of the countable amalgam of copies of \(G\) over \(\langle h^q\rangle\).
Indeed the join of copies of the right support of the row \((1,h,\ldots,h^{q-1},f)\) is its expected support over that subgroup.
The complementary projection gives the unique relation after normalization of its last coordinate.
This construction uses just the field conclusion in the indicated amalgam.
In particular \(f(\omega h)=\sum_a \omega^a h^a u_a(h^q)\) belongs to that same rank closure whenever \(\omega^q=1\).

Take the amalgam of the resulting groups over the common initial \(G\).
Subgroup inclusions preserve traces and the rank closure operations, and these amalgams preserve torsion-freeness by normal form.
Inside the single field on \(H\) of this last extension let \(F\) be the subfield generated over \(\mathbb C(h)\) by all the \(f(\omega h)\) just obtained.
The groups \(\mu_{q_i}\) of roots of unity are nested.
Thus \(F\) is preserved by the rotations in their union, since rotation permutes the listed generators and sends \(h\) to a scalar multiple of \(h\).
Let \(F_i\) be the subfield fixed by \(\mu_{q_i}\).
The powers \(1,h,\ldots,h^{q_i-1}\) form a basis of \(F\) over \(F_i\).
In fact the coefficient of index \(a\) of \(v\in F\) is
\[
               \frac{h^{-a}}{q_i}\sum_{\omega\in\mu_{q_i}}\omega^{-a} v(\omega h)
                   \in F_i ,
\]
by Fourier inversion on the finite cyclic group.
The coefficients are functions of \(h^{q_i}\), since invariance means being constant on each of almost all the corresponding finite fibers.

Consequently independence of the monomials \(h^a f(h)^b\) over \(F_i\) implies independence in (2) for almost every \(\lambda\).
The coordinate matrix in this basis has a nonzero maximal column minor over \(F_i\), hence that minor is nonzero almost everywhere because \(F_i\) is a field of measurable functions.
The change to (2) on each fiber is an invertible Fourier matrix.

Suppose that for every sufficiently late \(i\) there is dependence over \(F_i\).
Choose an irreducible relation \(P_i(X,Y)\in F_i[X,Y]\) of degrees less than \(n_i,d_i\) in the respective variables, with \(P_i(h,f(h))=0\).
Indeed one factor of any nonzero relation must vanish in \(F\).
Its \(Y\)-degree is positive since \(n_i\le q_i\) and the indicated powers of \(h\) are independent.
Normalize one leading coefficient to one for a fixed order on the monomials.

We claim that \(P_i\) divides \(P_{i+1}\) in \(F_i[X,Y]\).
The coefficients of \(P_{i+1}\) belong to \(F_{i+1}\subseteq F_i\).
If there were no such divisibility, the polynomials would be coprime over \(F_i(X)\) in \(Y\), by primitivity and irreducibility of \(P_i\), using [Gauss's lemma as in C703](Yin_C_A0703_v1.md#a-finitely-generated-subgroup-for-testing-factorization).
Their resultant in \(Y\) would be a nonzero polynomial in \(X\) of degree at most \(n_i d_{i+1}+n_{i+1}d_i<q_i\) vanishing at \(h\).
For detail, use the square matrix of the map
\[
                   (B,C)\longmapsto B P_i+C P_{i+1}
\]
in powers of \(Y\), with degrees of \(B,C\) below the \(Y\)-degrees of \(P_{i+1},P_i\), respectively.
Coprimality makes the map injective over the fraction field, the columns bound the degree of its determinant as asserted, and evaluation at \(Y=f(h)\) annihilates its image after \(X=h\).
This contradiction proves divisibility.

Fix one such sufficiently late index \(j\).
Then \(P_j\) divides every later \(P_i\) over \(F_j[X,Y]\).
For each \(i\ge j\), every rotation from \(\mu_{q_i}\) acts on \(F_j\) and fixes the coefficients of \(P_i\).
Thus all the translates of \(P_j\) by this group, acting on coefficients only, divide \(P_i\).
They remain irreducible over \(F_j\) and distinct normalized translates are nonassociate.
Their number is at most \(\deg_Y P_i<d_i\).
Hence the subgroup fixing all the coefficients of \(P_j\) has order at least \(q_i/d_i\), tending to infinity.
An invariant measurable coefficient must be constant, since its bounded injective transform \(z\mapsto z/(1+|z|)\) has Fourier support only at multiples of each such order.
Now \(P_j\in\mathbb C[X,Y]\) contradicts transcendence.
This proves part 1.

### Singular values from concentration of the graph

For this step fix \(A>0\), put \(B=10(A+2)\), and use a representative with \(|f|=1\).
Choose finitely many disjoint compact sets \(K_j\) of positive measures \(b_j\) with \(\sum_j b_j\ge3/4\) and points \(c_j\) on the circle such that
\[
                          |f(x)-c_j|\le e^{-B}\quad(x\in K_j).
\]
Use a finite partition of the target circle into small arcs, then inner regularity on their preimages.
As in [C698](Yin_C_A0698_v1.md#small-singular-values-on-many-directions), choose disjoint open neighborhoods \(O_j\supset K_j\) with \(\sum_j |O_j\setminus K_j|<c/1000\), and trigonometric polynomials \(P_j\) with absolute exponents at most a fixed \(D\ge1\) satisfying
\[
          |P_j|\le1,\quad |P_j|\ge3/4\text{ on }K_j,\quad
                            |P_j|\le1/4\text{ off }O_j .
\]
These may be obtained by convolving indicators of intermediate neighborhoods with the [Fejér kernels of C698](../audits/reviews/Yin_R_A0649_v1.md#source-coverage) \(N^{-1}|1+x+\cdots+x^{N-1}|^2\), which have mass one and tend uniformly to zero away from one.

Write
\[
       L=\lfloor n/4\rfloor,\quad p=\lfloor n/(8D)\rfloor,\quad r=\lfloor d/2\rfloor .
\]
Use the coefficient norm of polynomials in \(X,Y\), equal to their Haar probability norm on the two-torus.
For each \(j\) take the polynomials \(v_j\) of degree below \(L\) in \(X\) and below \(d-r\) in \(Y\) in a subspace of dimension at least \(b_j L(d-r)/2\) satisfying
\[
                    \int_{K_j\times\mathbb T}|v_j|^2
                                     \ge (b_j/2)\|v_j\|_2^2 .
\]
Indeed the form on the left is a positive contraction of trace \(b_j L(d-r)\), so the spectral space at and above \(b_j/2\) has the requisite dimension.
Set
\[
                 w_j=X^L P_j(X)^p v_j,\qquad
                 u_j=(Y-c_j)^r w_j,\qquad u=\sum_j u_j .
\]
All exponents of \(u\) lie in the rectangle of (2) for large \(n\).
We have
\[
            \|w_j\|_2\ge(3/4)^p\sqrt{b_j/2}\,\|v_j\|_2,\qquad
                           \|w_j\|_2\le 2^{2d}\|u_j\|_2.              \tag{3}
\]
For the second inequality divide by \((Y-c_j)^r\) using the formal inverse through degree \(d-1\).
The sum of absolute coefficients in that truncation is \(\sum_{a<d}\binom{r+a-1}{a}=\binom{r+d-1}{d-1}\le2^{2d}\) for \(r\ge1\), and multiplication by each monomial followed by truncation is contractive.

For \(x\notin O_j,\ |y|=1\), the pointwise coefficient estimate on \(v_j\) and (3) give
\[
                   |u_j(x,y)|
                    \le \sqrt{2nd/b_j}\,2^{3d}3^{-p}\|u_j\|_2 .      \tag{4}
\]
By (1) this factor is at most \(e^{-2A d}\) eventually, since \(p/d\to\infty\) and \(\log(nd)=o(d)\).
Thus the restrictions of the \(u_j\) to the disjoint sets \(O_j\times\mathbb T\) are orthogonal with a vanishing relative norm error.
Consequently \(\|u\|_2\ge\tfrac12(\sum_j\|u_j\|_2^2)^{1/2}\) eventually.
The map to \(u\) is injective and its image has dimension at least \(3nd/80\) for large \(n\), since \(L\ge n/5\) and \(d-r\ge d/2\).

For \(x\in K_j\), (3) and the pointwise coefficient estimate on \(w_j\) instead give
\[
                   |u_j(x,f(x))|
                    \le \sqrt{nd}\,e^{-B r}2^{2d}\|u_j\|_2
                    \le e^{-2A d}\|u_j\|_2                           \tag{5}
\]
eventually.
The expected fraction of the \(q\) roots lying in \(\bigcup_j(O_j\setminus K_j)\) is below \(c/1000\).
On a set of \(\lambda\) of measure at least \(1/2\), at most \(cq/100\) roots lie there.
Impose \(u(\xi,f(\xi))=0\) at each such root, leaving at least \(cq/50\) dimensions.
On all other roots sum (4) and (5) with the preceding lower bound for \(\|u\|_2\).
The fixed number of summands is absorbed for large \(d\), giving
\[
                    \|W(\lambda)u\|_2\le e^{-A d}\|u\|_2
\]
on the remaining subspace.
Part 1 excludes a kernel almost everywhere on the subsequence, so ordinary singular value comparison and integration prove part 2.

### Cost of the interval projection

Here is a sufficient interval construction in the class allowing torsion.
Let \(k=\overline{\mathbb Q}\).
For each period in (1) require a group \(J_i\) with an infinite-order element \(h\) and a projection \(P_0\in M_{J_i}\).
Write \(P_j=h^j P_0 h^{-j}\).
Assume
\[
           P_0,\ldots,P_{q-1}\text{ are pairwise orthogonal},\qquad
           P_q=P_0,\qquad q\operatorname{tr}P_0\ge\alpha>0,\qquad
           \operatorname{tr}(h^j P_0)=0\quad(j\ne0) .                 \tag{6}
\]
Put \(Q=\sum_{0\le j<n}P_j\).
It suffices that there be a fixed finite regular expression over \(k\), with varying group labels in \(J_i\), giving a projection \(Q'\) with
\[
                       \operatorname{rk}(Q'-Q)\le\alpha c/(400d).
                                                                        \tag{7}
\]
Neither \(P_0\) nor the individual translates need finite expressions.
If (6) and (7) hold along a sequence as in (1), then individual determinant class throughout all groups implies
\[
                       E_k(G)\cap U_H\subseteq\mathbb C(h)
                             \quad(H=\langle h\rangle)
                                                                        \tag{8}
\]
for every infinite-order \(h\) in every group \(G\).

To prove the implication suppose a nonrational element lies in the indicated intersection.
One of its real and imaginary parts must be nonrational.
For that real part or imaginary part \(v\), the Cayley transform \((v-i)(v+i)^{-1}\) gives a nonrational unitary \(f\) in the same intersection.
By [C698, part 1](Yin_C_A0698_v1.md#statement) this \(f\) is transcendental over \(\mathbb C(h)\).
By [C699, (3)](Yin_C_A0699_v1.md#statement) it belongs to \(R_k\) of the threefold amalgam over \(H\).
Keep one fixed expression for this exact \(f\) throughout.
Amalgamate its group with \(J_i\) over \(H\), preserving traces and all the indicated operators.

Consider the single row with \(d\) inputs
\[
                     T=[\,Q,\ f(h)Q,\ldots,f(h)^{d-1}Q\,] .
\]
On the sum of the \(P_j\), \(0\le j<q\), the model for \(h\) is the cyclic shift with Haar wrap, by the mixed moments in (6) as in [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions).
With \(Q\) on each input the coefficient vectors correspond to polynomials in \(h\) of degree below \(n\).
The unitary change to the roots of the wrap coordinate is exactly the normalized evaluation giving (2).
For \(b_T(u)=\operatorname{tr}\mathbf1_{(0,u]}(|T|)\), part 2 gives \(b_T(e^{-A d})\ge\alpha c/100\) eventually on the subsequence for every \(A>0\).
Replacing \(Q\) by \(Q'\) gives a row \(T'\) with rank change at most \(d\operatorname{rk}(Q'-Q)\).
The [rank perturbation estimate of C698](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) loses at most twice that in the positive count.
Hence \(b_{T'}(e^{-A d})\ge\alpha c/200\).

A fixed expression realizes this row with a factor \(1/(2d)\) in trace if \(d\) is a power of two, and at least \(1/(4d)\) in general.
Use a direct factor as in [C599, (5)](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) with the least power \(m\) of two at least \(d\).
Take cyclic generators \(Z,\zeta\) of order \(m\) in direct product, extended by a cyclic shift \(S\) of order \(m\) with \(S^{-1}ZS=\zeta Z\) fixing \(\zeta\).
On \(e=(1-\zeta^{m/2})/2\), the projections \(E_j=S^j E_0 S^{-j}\) with \(E_0=e\,\pi_{\ker(Z-1)}\) partition \(e\) for \(0\le j<m\).
They each have trace \(1/(2m)\) since \(\zeta\) has primitive eigenvalues there.
Set
\[
                  N=(e-E_{d-1})S^{-1}f(h),\qquad
                  T_*=E_0(e-N)^\dagger e Q' .
\]
Here \({}^\dagger\) denotes the relative inverse.
The downshift dies at the deleted row so \(N^m=0\) on \(e\).
Only the inputs from \(E_0,\ldots,E_{d-1}\) reach \(E_0\) in its geometric sum, giving
\[
                         T_*=\sum_{b=0}^{d-1}E_0 S^{-b} f(h)^b Q' .
\]
The cross terms in \(T_* T_*^*\) vanish since \(E_0 S^l E_0=0\) for \(0<|l|<m\).
Thus \(T_* T_*^*=E_0 T' T'^*\), giving the asserted trace factor by polar decomposition and independence of the direct factor.
All powers of group elements used in the definition of \(T_*\) count as single group labels.
In particular \(E_{d-1}=S^{d-1}E_0 S^{-(d-1)}\) has fixed expression size.

The negative logarithmic integral of \(T_*\) is consequently at least \(\alpha c A/800\) eventually for every \(A>0\).
But \(T_*\) uses a fixed regular expression with fixed algebraic coefficients.
The [graph and number field comparison of C698, (13)](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) gives integral matrices of bounded size and total absolute coefficient sum, with only a fixed dilation of the singular threshold.
Their negative logarithmic integrals are uniformly bounded by [C482, (3)](Yin_C_A0482_v1.md#statement) under individual determinant class.
The fixed threshold dilation costs at most its positive logarithm times the bounded rank, a contradiction.
This proves the implication.

The power construction uses the finite cyclic direct factor even when the input group has no torsion.
The independence and concentration assertions themselves do not require that factor.

### Conditional descent for torsion-free abelian subgroups

Assume again (6) and (7) for a sequence as in (1), and individual determinant class throughout all groups.
We show that for every torsion-free abelian subgroup \(A\le G\), writing \(C_A=\operatorname{Frac}(\mathbb C A)\), one has
\[
             E_{\mathbb C}(G)\cap U_A=C_A,\qquad
                       E_k(G)\cap U_A=\operatorname{Frac}(kA).        \tag{9}
\]
The [criterion by copies of C417](Yin_C_A0417_v1.md#conclusions) then gives equality of the filtrations in the complex rank closures at every such subgroup, since the argument also applies in the countable amalgam over \(A\).
Here \(E_{\mathbb C}(A)=C_A\) by [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).

By the [short word and coefficient reductions](Yin_C_A0705_v1.md#a-uniform-support-bound), it suffices to show \(R_k(G)\cap U_A\subseteq C_A\) for finitely generated free abelian subgroups.
Take \(f\in R_k(G)\cap U_A\).
We may assume \(f\) unitary by applying Cayley transforms to the real and imaginary parts as in the proof of (8).
The trivial subgroup is immediate, so suppose the rank of \(A\) is positive.
Fix a primitive homomorphism \(A\to\mathbb Z\) and write \(A=N\times\langle h\rangle\) with \(N\) its kernel and \(h\) mapping to one.
The aim is the [directional conclusion of C552, (7)](Yin_C_A0552_v1.md#directional-rationality).
For almost every \(\theta\in\widehat N\), the slice \(f(\,\cdot\,,\theta)\) should be rational in \(h\), with a degree bound independent of \(\theta\).

In the independence proof for (2) replace \(H,\langle h^{q_i}\rangle\) by \(A,N\times\langle h^{q_i}\rangle\).
The field and coefficient extraction steps work by [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) and [C552](Yin_C_A0552_v1.md#directional-rationality).
In particular all the indicated rotations in the \(h\) coordinate still act on the single field \(F\) generated by \(C_A\) and those rotations of \(f\).
Invariance under subgroups of rotations of orders tending to infinity now puts a coefficient in \(U_N\) by Fourier support.
Thus there are two alternatives.

* There is an infinite subsequence on which (2) has full column rank for almost every pair \((\lambda,\theta)\).
* There is a nonzero polynomial relation in \(h,f\) over \(F\cap U_N\), of positive degree in \(f\).

In the first case, for almost every fixed \(\theta\) the small singular value argument applies along this entire subsequence.
For every \(A_0>0\) the positive counts up to \(\exp(-A_0 d)\), averaged over \(\lambda\) and divided by \(q\), are eventually at least \(c/100\) for such \(\theta\).
Fatou's lemma therefore gives at least \(3c/400\) eventually after also integrating over \(\theta\).
Use \(G*_{A}(J_i\times N)\) in place of the cyclic amalgam for (6).
The orbit calculation now has the extra independent Haar factor \(\theta\), and (7) is unchanged.
Then the rank perturbation in (7) still leaves at least \(\alpha c/400\) positive count for \(T'\).
The same fixed expression for \(T_*\) contradicts individual determinant class as before.

In the second case take a minimal polynomial of \(f\) over \((F\cap U_N)(h)\) and clear the denominators in \(h\).
It is separable, so its discriminant and leading coefficient, as polynomials in \(h\), are nonzero.
They remain nonzero for almost every \(\theta\), since a nonzero coefficient in \(F\cap U_N\) has full support.
Consequently almost every slice is a measurable selection of holomorphic branches off a finite exceptional set of the circle.

We give the last step to ensure a common degree bound even if different slices choose different branches.
Use the periods \(Q=2^{2^j}-1\) of the unrestricted construction of [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions), independently of the earlier sequence in (1).
By [the rational equation of C552](Yin_C_A0552_v1.md#directional-rationality), on almost every fiber over \(N\times\langle h^Q\rangle\) there is the same reduced degree \(d_Q\) for the representation of \(f\) over that subgroup.
If the sum of the degrees for two successive periods is below the smaller period eventually, cross multiplication there shows that the normalized representations agree on a tail.
The coefficients then belong to \(U_N\) by Fourier support, giving the desired directional conclusion.
Otherwise [C698, (3) and the following interval choice](Yin_C_A0698_v1.md#a-function-in-the-cyclic-intersection) give a subsequence of periods with intervals of length at least \(\sqrt Q/4\) and total selected proportion at least \(1/4\).
The off-diagonal compression of \(f\) from the selected positions is injective there for almost every pair of the wrap coordinate and \(\theta\), by the same separated polynomial identities.

For almost every fixed \(\theta\), [C698, (5)](Yin_C_A0698_v1.md#small-singular-values-on-many-directions) applies to these intervals with \(b\ge1/2\) by the holomorphic branches.
Hence for every \(M>0\) the normalized positive count up to \(\exp(-M\log Q)\) averaged in the wrap coordinate is eventually at least \(1/320\).
Fatou's lemma gives at least \(1/640\) eventually after averaging over \(\theta\) as well.
Take the direct product of the orbit group in C698 with \(N\) before amalgamating it with \(G\) over \(A\).
The unrestricted list and auxiliary cyclic factor in that proof allow exactly these intervals, losing a factor only \(O(\log Q)\) in trace with a fixed expression.
Use the exact \(f\) in place of the approximation in [C698, (12)–(13)](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank).
The resulting integral matrices have uniformly bounded negative logarithmic integrals while the lower bounds are at least a fixed positive multiple of \(M\) for large \(Q\), impossible.
This proves the common degree bound.

We have thus obtained the directional conclusion for every primitive integer homomorphism of the finitely generated free abelian subgroup.
The [finite-dimensional interpolation argument of C552](Yin_C_A0552_v1.md#directional-rationality) now gives \(f\in C_A\), using the coordinate directions of a basis.
This completes the conditional proof of (9) for all torsion-free abelian subgroups.
The fixed interval hypothesis (6)–(7) remains an extra input.

## Current assessment

[Selected decision](#decision-reviewed-rectangular-monomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:19 |
| status | open |
| reason | The argument separates the singular value calculation on a measurable graph from the cost of realizing the restriction to intervals. The latter is an additional hypothesis for the deduction on groups. Both parts await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independence on an infinite subsequence and concentration for every fixed exponential rate, followed by a separate conditional descent under (6)–(7). |
| argument | [Argument](#argument) | Rotations in a common field, resultants, independence and concentration for measurable functions. |
| argument | [Cost](#cost-of-the-interval-projection) | The extra hypothesis, cyclic model, positive counts and trace cost of implementing a long row. |
| argument | [Descent](#conditional-descent-for-torsion-free-abelian-subgroups) | Both alternatives on the extra torus, the uniform directional degree argument, scalar fields and filtrations. |
| dependency | [C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Extraction of the rotated functions under the field hypotheses. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Sufficient trace hypothesis for fields on cyclic subgroups. |
| dependency | [C699](Yin_C_A0699_v1.md#statement) | Fields over torsion-free abelian subgroups and exact recovery in three copies. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=188) | III, Lemmas 6.11–6.13 and Theorem 6.14, for polynomial rings over the rotation fields. |
| dependency | [C698](Yin_C_A0698_v1.md#statement) | Relative algebraic closure, spectral estimates on selected intervals including the analytic case, graph system cost and the positive count comparison. |
| dependency | [C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | The power formula on the first cyclic coordinate. |
| dependency | [C482](Yin_C_A0482_v1.md#statement) | Individual determinant class implies uniform negative integral bounds at fixed complexity. |
| dependency | [C552](Yin_C_A0552_v1.md#directional-rationality) | Directional rational equations, degree comparison and interpolation on a finite torus. |
| dependency | [C705](Yin_C_A0705_v1.md#statement) | The short word and field reductions for passing to all torsion-free abelian subgroups, only for (9). |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Intersections in the countable amalgam and equality of filtrations. |
| support | [C703](Yin_C_A0703_v1.md#a-finitely-generated-subgroup-for-testing-factorization) | Factorization reference for Gauss's lemma. |
| support | [R649](../audits/reviews/Yin_R_A0649_v1.md#source-coverage) | Attribution for the Fejér kernel argument. |

### Decision reviewed-rectangular-monomials

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:43 |
| status | proved |
| reason | The independence proof uses the field and the successive period inequalities. The small singular values reflect concentration on a measurable graph. On groups the conditional deduction requires the extra projection hypothesis (6)–(7) and individual determinant class throughout all groups. Neither is proved here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independence on an infinite subsequence and concentration for every fixed exponential rate, followed by a separate conditional descent under (6)–(7). |
| argument | [Argument](#argument) | Rotations in a common field, resultants, independence and concentration for measurable functions. |
| argument | [Cost](#cost-of-the-interval-projection) | The extra hypothesis, cyclic model, positive counts and trace cost of implementing a long row. |
| argument | [Descent](#conditional-descent-for-torsion-free-abelian-subgroups) | Both alternatives on the extra torus, the uniform directional degree argument, scalar fields and filtrations. |
| dependency | [C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Extraction of the rotated functions under the field hypotheses. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Sufficient trace hypothesis for fields on cyclic subgroups. |
| dependency | [C699](Yin_C_A0699_v1.md#statement) | Fields over torsion-free abelian subgroups and exact recovery in three copies. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=188) | III, Lemmas 6.11–6.13 and Theorem 6.14, for polynomial rings over the rotation fields. |
| dependency | [C698](Yin_C_A0698_v1.md#statement) | Relative algebraic closure, spectral estimates on selected intervals including the analytic case, graph system cost and the positive count comparison. |
| dependency | [C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | The power formula on the first cyclic coordinate. |
| dependency | [C482](Yin_C_A0482_v1.md#statement) | Individual determinant class implies uniform negative integral bounds at fixed complexity. |
| dependency | [C552](Yin_C_A0552_v1.md#directional-rationality) | Directional rational equations, degree comparison and interpolation on a finite torus. |
| dependency | [C705](Yin_C_A0705_v1.md#statement) | The short word and field reductions for passing to all torsion-free abelian subgroups, only for (9). |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Intersections in the countable amalgam and equality of filtrations. |
| support | [C703](Yin_C_A0703_v1.md#a-finitely-generated-subgroup-for-testing-factorization) | Factorization reference for Gauss's lemma. |
| support | [R649](../audits/reviews/Yin_R_A0649_v1.md#source-coverage) | Attribution for the Fejér kernel argument. |
| support | [Coste](../literature/pdf/Cos00--october-2002.pdf#page=22) | Proposition 1.19 with index zero for comparison with the directly proved determinant criterion. |
| support | [Tao on Fourier series](../literature/pdf/Tao09/fourier-transform-20090406.html) | Exercise 26 on the Fejér kernel. |
| dependency | [Tao on integration](../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47 for the lower limits, [Theorem 1.7.15 and Corollary 1.7.17](../literature/pdf/Tao11--author-preliminary.pdf#page=216) for nonnegative functions and null slices. |
| review | [R657](../audits/reviews/Yin_R_A0657_v1.md#finding) | Independent check of (1)–(9), the common subsequence, both integrated counts and the conditional deduction on groups. |
