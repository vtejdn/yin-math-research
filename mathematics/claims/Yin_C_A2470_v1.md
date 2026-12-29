---
author: Yin
---

# Repeating one phase in a product of width at most three

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In place of independent relays I use the same scalar unitary on several coordinates.
For the difference \(Au-uB\) this gives a rank test by common eigenvalues and, when the two shifted ranks sum to at most one, a uniform comparison of the entire logarithmic singular distributions.
The rank argument specializes the local observations and lifts of [C1379](Yin_C_A1379_v1.md#grouping-observations-that-cannot-be-varied-separately).
Homogeneity separates the two coordinates of each lifted pair and makes an explicit maximum possible, even for actions with finite subgroups.

## Statement

### Intersection and product formulas

Use the group von Neumann algebra of a discrete group \(G\), its [affiliated algebra](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) and the canonical trace summed on matrix diagonals.
Use left convolution.
Write \(r,\nu\) for rank and kernel dimension and \(\dim_G\) for the trace of the orthogonal projection.
Images of affiliated matrices denote final supports, equivalently images on affiliated columns, and kernels denote the complementary initial supports.
In the regular wreath product
\[
           \Omega=\mathbb Z^{(G)}\rtimes G
\]
let \(u\) be the lamp generator at the identity.
Use the same notation \(u\) for \(uI_d\) in \(d\) coordinates.
We extend a subspace defined by a projection over \(G\) to \(\Omega\) by using the same projection there.

Fix \(1\le d\le3\).
For subspaces \(V,W\) defined by projections over \(G\) in \(d\) coordinates put
\[
       i=\dim_\Omega(V\cap uW),\qquad
       j=\dim_\Omega(V^\perp\cap uW^\perp)
         =i+d-\dim_G V-\dim_G W.
\]
For a finite subgroup \(H\le G\) of order \(h\) let \(D,E\le\ell^2(H)^d\) be complex subspaces invariant under right translation by \(H\).
Use bars for their extensions by orthogonal direct sum on the right cosets \(Hx\).
Let \(\rho_H(D,E)\) be the almost sure dimension of
\(D\cap Z E\), where \(Z\) acts by independent Haar circle variables on \(H\), each repeated in all \(d\) coordinates.
This dimension is constant almost surely by maximal minors and the nullity of the zero set of a nonzero polynomial on the torus, by successive one-variable tests.

Then
\[
 \boxed{
 i=\max_{H,D,E}
 \left(\dim_G(V\cap\bar D)+\dim_G(W\cap\bar E)
             -\frac{\dim D+\dim E-\rho_H(D,E)}{h}\right).}              \tag{1}
\]
When \(ij>0\) one can take \(h\le 1/\min(i,j)\).
Otherwise \(H=\{e\}\) suffices.
The right side always gives lower bounds for the intersection, in any width.

For torsion-free \(G\) the formula simplifies to
\[
 i=\max_{D\le\mathbb C^d}
      \{\dim_G(V\cap\bar D)+\dim_G(W\cap\bar D)-\dim D\}.
                                                                    \tag{2}
\]
Equivalently, for arbitrary affiliated matrices \(R,C\) over \(G\) with respectively \(d\) columns and \(d\) rows,
\[
 \boxed{\quad r(RuC)=
          \min_{D\le\mathbb C^d}
          \{r(RP_D)+r(P_{D^\perp} C)\}.\quad}                        \tag{3}
\]
Here \(P_D\) acts on the coordinate space.
It is also the maximum rank over all choices of a trace-preserving tracial extension and a single affiliated scalar in that extension repeated on the diagonal in place of \(u\).
The given wreath product attains the maximum.
No freeness between the coefficients is required.

### Two coefficients and their logarithms

For scalar affiliated \(A,B\) over torsion-free \(G\),
\[
 \nu(Au-uB)=
     \max_{\lambda\in\mathbb C}
        \big(\nu(A-\lambda)+\nu(B-\lambda)-1\big)_+ .                 \tag{4}
\]
If positive, there is just one maximizing \(\lambda\), and the kernel is
\(\ker(B-\lambda)\cap u^*\ker(A-\lambda)\).
Equation (4) can fail on a group of order five.

Over **any** \(G\), suppose some \(\lambda\in\mathbb C\) gives
\[
           X=A-\lambda,\qquad Y=B-\lambda,\qquad
           a=r(X)+r(Y)\le1 .
\]
Then \(T=Au-uB\) has rank \(a\), with the indicated kernel, and for
\(M=X\oplus Y\) and \(f\) the [logarithm of the decreasing singular function](Yin_C_A2452_v1.md#statement) on the positive rank interval,
\[
 \begin{split}
     -2\log 2\ \le\ &\int_0^a(f_T-f_M)\ \le 0,\\
                    &\int_0^a |f_T-f_M|\le 4\log 2 .                 \tag{5}
 \end{split}
\]
These comparisons hold even for logarithms divergent at both ends.
In particular, for finite positive logarithmic parts,
\[
 \mathcal P(X)+\mathcal P(Y)-2\log 2
             \ \le\ \mathcal P(T)\ \le\ \mathcal P(X)+\mathcal P(Y)
                                                                       \tag{6}
\]
with zero singular values omitted and \(-\infty\) allowed.
Both pointwise and uniform finiteness of the negative logarithmic parts transfer in both directions between \(T\) and the pair \(X,Y\).
For integral \(A,B\) and integer \(\lambda\) these comparisons involve only integral group-ring matrices.

## Argument

### The two local images

We may argue for countable \(G\) in proving existence of a maximizing choice and the analytic assertions.
The Fourier supports of the finitely many projections involved, or of bounded transforms of affiliated coefficients, generate a countable subgroup.
Fourier restriction puts the bounded operators in its von Neumann algebra, and [subgroup inclusion](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) preserves support calculations and traces, also for the induced wreath products.
For any proposed \(H,D,E\) include \(H\) too.

In [Fourier coordinates](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons) the lamp acts by independent Haar phases \(z_x\) at \(x\in G\), with a realization denoted by \(Z\).
Constant projections act by their original operators on \(\ell^2(G)^d\).
The joint law is invariant under right translation, and the trace of a projection field is the expected trace of its identity diagonal block.
The ranges of \(\bar D\) and \(Z\bar E\) split by coset.
The intersection in each coset has dimension \(\rho_H(D,E)\), and covariance under right translation by \(H\) makes the expected diagonal traces on \(H\) equal.
Hence the intersection has group dimension \(\rho_H(D,E)/h\).
Imposing membership in \(V\) and \(ZW\) costs at most
\(\dim D/h-\dim_G(V\cap\bar D)\) and
\(\dim E/h-\dim_G(W\cap\bar E)\) respectively.
This follows by projecting onto the two complementary subspaces within \(\bar D,Z\bar E\).
It proves the lower bounds in (1).

The dimensions of an intersection and of the closed sum add to the sum of the two dimensions by rank-nullity for the addition map.
This gives the formula for \(j\).
When \(i=0\) take both subspaces zero at the trivial subgroup.
When \(j=0\) take both full there.
Assume now \(ij>0\).

In the fiber let
\[
             I=V\cap ZW,\qquad J=V^\perp\cap ZW^\perp.
\]
Use \(I_F,J_F\) for the respective images on any finite set of sites \(F\), abbreviating a singleton by its site.
The orthogonal projections onto these images are rational functions of finitely many phases almost surely by [C1376 (4)](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel).
Indeed the two kernels are given respectively by the stacked equations with rows \(1-P_V,(1-P_W)Z^*\) and \(P_V,P_W Z^*\).
In particular all image dimensions are deterministic simultaneously, and the singleton dimensions are constant in space and both positive by covariance and \(ij>0\).

We have \(I_x\perp J_x\) almost surely.
Keep all phases but \(z_x\) fixed, and compare \(f\in I(Z)\) with \(g\in J(Z')\) for a new independent phase at \(x\).
Both \(\langle f,g\rangle\) and \(\langle Z^* f,(Z')^* g\rangle\) vanish.
Subtracting shows orthogonality at \(x\) when the two phases differ.
For almost every fixed exterior and original phase, the observation projections for the second space agree with their rational representatives almost everywhere in the replacement phase and at the original phase.
Take replacement phases tending to that point of continuity to obtain the assertion.

As \(d\le3\), one singleton dimension is one.
We first suppose this holds for \(I\).

### Finite cosets and separation of the two coordinates

Adapt the [partition and lift argument of C1379](Yin_C_A1379_v1.md#grouping-observations-that-cannot-be-varied-separately).
Group two sites together when the images of their coordinate spaces under the orthogonal projection \(P_I\) are the same line.
These are lines by taking the adjoints of the singleton observations.
Equality is determined by the two-site observation dimension being one.
Consequently this is a fixed equivalence relation preserved by right translations.
The class \(H\) of the identity is a subgroup, since \(x,y\in H\) give \(xy^{-1}\in H\), and the classes are \(Hx\).
For \(F\) a nonempty finite subset of one class, the sum of the diagonal traces of \(P_I\) on \(F\) is at most one since its compression is a positive contraction of rank one.
Thus \(|F|i\le1\) by expectation, proving \(h=|H|\le1/i\).

At each class \(K\), the observation line \(I_K\) depends only on the phases in \(K\).
Indeed if \(y\notin K\), the joint image on \(K,\{y\}\) has dimension two, and every observation on \(K\) has a lift vanishing at \(y\).
Such lifts still solve both equations if \(z_y\) is replaced.
The new line therefore agrees with the old one almost surely.
The projection is a function of finitely many variables, so independent replacement of all its exterior variables gives the assertion by conditioning.
Use the same measurable function \(L(t)\) on \(H\) and its translates on all classes, by covariance.
Its law together with the phases is covariant under right translation by \(H\).

Let \(D\) be the smallest fixed subspace containing \(L(t)\) almost surely for Haar \(t\in\mathbb T^H\), and \(E\) the corresponding subspace for \(Z_t^*L(t)\) with \(Z_t\) the diagonal of \(t\).
Such spaces are the ranges of the expected orthogonal projections.
They are invariant under right translation by \(H\).
The smallest fixed subspace containing the pairs
\[
                       (w,Z_t^*w),\qquad w\in L(t)                     \tag{7}
\]
almost surely is exactly \(D\oplus E\).
Indeed replacing every phase on \(G\) by its negative preserves \(I\) since \(W\) is complex linear.
Thus \(L(-t)=L(t)\) almost surely.
Taking sums and differences of the pairs at \(t,-t\) separates the two coordinates.
In particular the span of the pairs over any conull set where the containments hold is \(D\oplus E\).

Now use the map
\[
       (V\cap\bar D)\oplus(W\cap\bar E)
          \longrightarrow \ell^2(G)^d,\qquad
                  (f,g)\longmapsto f-Zg.                              \tag{8}
\]
Its kernel is the graph of \(Z^*\) on \(I\), since all class observations have the stated containments.
Thus the kernel dimension over \(\Omega\) is \(i\), using the isometry obtained by dividing the graph map by \(\sqrt2\).
The closed image equals the closed sum of \(\bar D\) and \(Z\bar E\).
To see this, fix a class and resample only its phases.
For almost every original field and almost every replacement \(t\), all the descriptions at every class apply to the replaced field, by Fubini.
Each pair (7), in the coordinates of the chosen class, then lifts to a pair in the fixed domain of (8) by taking a vector in the replaced intersection and its transform by the replaced diagonal adjoint.
The value under the original (8) vanishes everywhere off that class.
By taking linear combinations we prescribe any pair in \(D\oplus E\) there with the same vanishing elsewhere.
This gives every value in the local sum.
There are only countably many classes and finitely supported sums over classes are dense, proving the image assertion.

Its dimension is \((\dim D+\dim E-\rho_H(D,E))/h\), so rank-nullity proves equality in (1).
In fact here \(\rho_H(D,E)=1\), since the same lifts for pairs satisfying the original local matching equation show that the full local intersection equals the observation line.

If the singleton image for \(J\) has dimension one, apply the result to \(V^\perp,W^\perp\).
Replace the resulting \(D,E\) by their orthogonal complements in \(\ell^2(H)^d\).
Indeed
\[
 \rho_H(D^\perp,E^\perp)=dh-\dim D-\dim E+\rho_H(D,E),
\quad
 \dim_G(V\cap\bar D^\perp)=
   \dim_G(V^\perp\cap\bar D)+\dim_G V-\dim D/h,
\]
and similarly for \(W\).
This converts the equality for \(j\) into the required one for \(i\), now with \(h\le1/j\).

### Rank and atoms

At the trivial subgroup \(\rho_H(D,E)=\dim(D\cap E)\).
Replacing both subspaces by \(D\cap E\) loses at most their respective codimensions in the two positive terms of (1) and saves exactly their sum in the cost.
This gives (2).
For \(V=\ker R,\ W=\operatorname{im} C\), the rank of \(RuC\) is \(\dim_G W-i\), since \(C\) maps onto \(W\) on affiliated columns.
Also \(r(RP_D)=\dim D-\dim_G(V\cap\bar D)\) and \(r(P_{D^\perp}C)=\dim_G W-\dim_G(W\cap\bar D)\).
This gives (3), and taking \(R=1-P_V,C=P_W\) gives the converse.
For any scalar replacement in a tracial extension, split the middle coordinate space by \(P_D\).
The replacement commutes with the split and the ranks of the two terms are bounded by the two summands in (3).

Take \(R=[\,A\ \ -1\,]\) and \(C=\binom{1}{B}\).
The full and zero subspaces in (3) give cost one.
The vertical line gives cost two, and the line spanned by \((1,\lambda)\) gives \(r(A-\lambda)+r(B-\lambda)\).
This proves (4).
Eigenspaces for distinct eigenvalues have zero intersection, so the two nullities for one operator sum to at most one.
Hence at most one \(\lambda\) can give positive excess.
The displayed intersection of eigenspaces is contained in the kernel and has dimension at least that excess, which proves equality.

For a counterexample take \(G\) cyclic of order five with generator \(g\) and \(A=B=g+g^{-1}\).
The largest atom has mass \(2/5\) by the five characters.
In each fiber \(AZ-ZA\) is skew-symmetric of odd size and therefore singular.
Deleting the last row and column leaves a skew-symmetric path on four vertices with determinant \((z_2-z_1)^2(z_4-z_3)^2\) in cyclic order.
Thus the nullity is \(1/5\) by averaging the diagonal traces over the five sites.

### The two logarithmic losses

For projections \(p,q\) in the scalar algebra over any \(G\) with \(\tau p+\tau q\le1\), consider
\[
             L=[\,p\ \ u q\,]\colon p\oplus q\longrightarrow 1 .
\]
By [C2449 (4)](Yin_C_A2449_v1.md#two-projections),
\((1-p)u q\) has rank \(\tau q\) and logarithm at least \(-\log 2\).
Use its image and \(p\) as orthogonal output summands for \(L\).
The map is triangular with diagonal blocks the identity on \(p\) and this compression on \(q\).
Thus \(L\) is an isomorphism between its supports with source \(p\oplus q\), and
\[
     -\log 2\le\mathcal P(L)=\mathcal P((1-p)u q)\le0 .
\]
For clarity, multiplying the block diagonal on the right by a shear with upper entry \(puq\) gives \(L\).
The shear is bounded with bounded inverse and has zero logarithm since conjugation by a diagonal sign takes it to its inverse.
Use [C2452 (6)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) for additivity between supports, as also in the [triangular calculation of C675](Yin_C_A0675_v1.md#maps-between-subspaces).
Since \(\|L\|\le\sqrt2\) and the rank is at most one, \(L_+(L)\le(\log 2)/2\) and \(L_+(L)+L_-(L)\le 2\log 2\).
The same conclusions hold with a minus sign or \(u^*\) in place of \(u\), allowing also a unitary on the output or passage to the adjoint with the supports exchanged.

Use \(p_X,p_Y\) for the final and \(q_X,q_Y\) for the initial supports.
Then
\[
       T=[\,p_X\ \ -u p_Y\,]\,
          (X\oplus Y)
          \binom{q_X u}{q_Y}.
\]
The right factor equals \([\,q_X\ \ u q_Y\,]^*u\).
Both outer factors have the properties just proved and their inner supports are precisely the supports of \(M\).
The product has rank \(a\), and its kernel is the kernel of the right factor.
By C2452 (6), each multiplication changes the decreasing logarithms by an integrable function of integral equal to the logarithm of that outer factor and absolute integral at most \(2\log 2\).
This gives (5) and (6).
Taking negative parts is 1-Lipschitz and the negative integral for a direct sum adds, proving both finiteness assertions.

## Current assessment

[Selected decision](#decision-reviewed-one-phase)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:26 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact intersection and product ranks, the scalar difference formula, torsion example and logarithmic comparison. |
| argument | [Argument](#argument) | Singleton observations, finite cosets, homogeneous lifts, projection angles and factorization on the supports. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations and subgroup inclusions. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, covariance and (4) for the observation projections. |
| support | [C1379](Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Local partition and lift argument adapted here with finite subgroups. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Rank and uniform lower bound (4) between scalar projections. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Formula (6) for the signed and absolute losses under multiplication on matching supports. |
| support | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Triangular calculation between projections, used here with a bounded shear. |

### Decision reviewed-one-phase

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:30 |
| status | proved |
| reason | The one-dimensional observations occur on finite cosets. A change of sign separates the two coordinates and the lifts recover the whole local image. R2442 verifies the resulting maximum, including its scope over extensions, and the two logarithmic losses on matching supports. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact intersection and product ranks, the scalar difference formula, torsion example and logarithmic comparison. |
| argument | [Argument](#argument) | Singleton observations, finite cosets, homogeneous lifts, projection angles and factorization on the supports. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations and subgroup inclusions. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, covariance and (4) for the observation projections. |
| support | [C1379](Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Local partition and lift argument adapted here with finite subgroups. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Rank and uniform lower bound (4) between scalar projections. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Formula (6) for the signed and absolute losses under multiplication on matching supports. |
| support | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Triangular calculation between projections, used here with a bounded shear. |
| review | [R2442](../audits/reviews/Yin_R_A2442_v1.md#finding) | Independent review of the full statement and proof, including the clarification of the quantifier after (3) and the use of the cited inputs. |
