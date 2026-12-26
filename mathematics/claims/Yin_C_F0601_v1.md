---
author: Yin
---

# Linear constraints at a small border of a sparse affine pencil

The [sparse graph argument](Yin_C_F0598_v1.md#statement) for a strict block leaves no constant linear relation on a generic kernel vector.
When a few sites have very low degree, placing them outside the graph leaves genuine linear constraints on the remaining coordinates.
We determine those relations here for use in the [denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="statement"></a>
## The regular sites and the border

Fix a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) \(D,B_1,\ldots,B_g\) of order \(q\), with \(g\ge1\) and every \(B_j\ne0\).
On \(n\) regular sites use the affine matrix
\[
 M(t)_{il}=N_{il}+\sum_{j:\{i,l\}\in E_j}\alpha_{il,j}t_{\{i,l\},j}B_j,
 \qquad N_{il}=\mathbf1_{\{i=l\}}D+\sum_j y_{il,j}B_j .
\]
The offsets are arbitrary complex scalars, the multipliers are nonzero and the variables are independent indeterminates, one per unordered edge and color of the simple graphs \(E_j\).
On an edge put \(\rho_{il,j}=\alpha_{li,j}/\alpha_{il,j}\).
Use transpose pairings, including for perpendicular spaces.
Adjoin \(s\) rows and columns, \(0\le s\le n^{1/3}\), in
\[
                 \mathcal M(t)=\begin{pmatrix}M(t)&F\\ G&H\end{pmatrix},
               \qquad H\in\mathbb C^{s\times s}.                       \tag{1}
\]
The three border blocks are constant and unrestricted except for the following hypotheses.

* There is a set \(P_0\) of at most \(n^{1/3}\) regular sites such that \(\binom {F_{P_0}}H\) has full column rank and \([G_{P_0}\ H]\) has full row rank.
  Here \(F_{P_0}\) retains the rows at these sites and \(G_{P_0}\) retains the columns.
* Use the [two graph properties](Yin_C_F0598_v1.md#graph) with \(h=gq(q+1)/2\), \(L=20(h+gq+q+1)\), fixed positive \(\tau,\beta,\delta\), \(\beta<\tau/100\) and \(k=\lceil\delta n\rceil\).
  Require the stronger inequality \(q(2q^2+q+g+4)k+q^2<\beta n/4\) for large \(n\).
  Thus the off-diagonal support of any matrix of rank at most \(q\) vanishing on both orientations of one color has size less than \(k^2\).
  Each part of the partition \(R_b,P_b\) for \(1\le b\le q\) has at least \(\tau n\) sites.
  For every nonempty \(U\) of size at most \(\beta n\), in every color and every part, at least \(L|U|\) neighbors of \(U\) are in that part **outside \(U\cup P_0\)**.
  Require also maximum degree at most \(n^{1/8}\) in each color.

Put
\[
      X=\{x:Gx\in\operatorname{im}H\},\qquad f=\dim\ker H .
\]
Then \(\operatorname{codim}X=f\).
The conclusions below are uniform for all these data at all sufficiently large \(n\) depending only on the fixed graph constants and \(q,g\).

Suppose \(\det\mathcal M(t)\equiv0\).
Then its generic nullity is one.
In a generic kernel vector \((x,y)\), with a free scalar coordinate, the **only** constant linear relations on \(x\) are \(x\in X\).
At any one or two sites the coordinates of \(x\) are algebraically independent whenever the projection of \(X\) there is onto.

Suppose in addition that at least one of the following holds.

1. \(X\) projects onto every one or two sites.
2. There is already a nonzero complex block diagonal \(S_*=\operatorname{diag}(S_{*,i})\) satisfying
\[
 S_{*,i}B_j+\rho_{il,j}(S_{*,l}B_j)^{\mathsf T}=0
          \quad(\{i,l\}\in E_j),\qquad
 \operatorname{rank}(S_*N+N^{\mathsf T}S_*^{\mathsf T})\le n^{2/3}.      \tag{2}
\]

Then a nonzero complex block diagonal \(S=\operatorname{diag}(S_i)\) satisfies the edge equations of (2) and
\[
        x_1^{\mathsf T}S(Nx_2+Fy_2)+x_2^{\mathsf T}S(Nx_1+Fy_1)=0
                   \quad\text{if }Gx_i+Hy_i=0\quad(i=1,2).             \tag{3}
\]
In particular
\[
                     \operatorname{rank}(SN+N^{\mathsf T}S^{\mathsf T})
                                   \le2s.                              \tag{4}
\]
The family is unique up to scalar even under just (2), and \(S_iB_j\ne0\) at every site and color.
No invertibility of every \(S_i\) is assumed in (2) or concluded from a small positive rank bound.
The identity (3) also holds with \(M(t)\) in place of \(N\) by the edge equations.

<a id="argument"></a>
## Eliminating the constant pivots

Write \(H^-\) for any inverse on its image into a complement of its kernel, extended by zero on a complement of its image.
Choose a basis matrix \(J\) for \(\ker H\) and a matrix \(L_0\) with \(f\) rows and kernel \(\operatorname{im}H\).
Set
\[
 N'=N-FH^-G,\qquad M'=M-FH^-G,\qquad F_0=FJ,\qquad G_0=L_0 G.
\]
Then \(F_0\) has full column rank and \(G_0\) has full row rank, both even on \(P_0\) alone, and \(X=\ker G_0\).
Eliminating \(y=-H^-Gx+Ju\) identifies the kernel with that of
\[
                     \begin{pmatrix}M'&F_0\\G_0&0\end{pmatrix}.        \tag{5}
\]
Projection to \(x\) is injective on the latter kernel, and projection to the first group on the transpose kernel is likewise injective.

Let \(r\ge1\) be the nullity over the rational function field in the edge variables.
Use \(r\) independent free entries of \(x\) to form a generic \((x,u)\) by elimination.
Take all differentials in the edge variables and these free coordinates, over their joint rational function field.
Use
\[
 \begin{gathered}
 A_x\,dt=(dM)x,\qquad \mathcal Z=\ker A_x^{\mathsf T},\qquad
 \mathcal Z'=\mathcal Z\cap\ker F_0^{\mathsf T},\\
 c=\dim\mathcal Z,\qquad c'=\dim\mathcal Z',\qquad
                  a=qn-\operatorname{rank}dx .
 \end{gathered}
\]
The relation \(M'\,dx+F_0\,du=-A_x\,dt\) and surjectivity of \(dt\) imply that modulo \(\operatorname{im}F_0\) the image of \(M'\,dx\) has dimension \(qn-f-c'\).
Indeed its annihilator in the dual of this quotient is \(\mathcal Z'\).
The kernel of \(M'\) modulo \(\operatorname{im}F_0\) on \(\operatorname{im}dx\subset X\) has dimension \(r\), since the free coordinates give the entire projected kernel of (5).
Thus
\[
                      a=f+c'-r,\qquad a-f\ge0.                         \tag{6}
\]
The first projection \(z\) of each left kernel vector \((z,w)\) of (5) lies in \(\mathcal Z'\), by the differentiated equation.
The equations of \(\mathcal Z\) are
\[
                  z_i^{\mathsf T} B_j x_l+
                    \rho_{il,j} z_l^{\mathsf T} B_j x_i=0
                                      \quad(\{i,l\}\in E_j).           \tag{7}
\]

<a id="first"></a>
## The deficit beyond the given constraints

We give the changes to the [first differential count](Yin_C_F0598_v1.md#first).
All the rank and expansion hypotheses extend to our field by specialization.
As there, discard successive collections of disjoint bases until the surviving sites \(I\) have vectors of zero span or contain \(k\) disjoint bases of their span \(U\).
A drop removes at most \(qk\) sites, so at most \(q^2k\) are lost.

In the zero-span case the support \(T\) of \(x\) has size at most \(q^2k\) and is nonempty.
The noises have trivial common kernel by [strict expansion and duality](Yin_C_F0424_v1.md#pairs).
One color acts nontrivially at at least \(|T|/g\) of these sites, yielding more than \(q|T|\) distinct neighbors outside \(T\cup P_0\) by expansion.
The corresponding crossing columns of \(A_x\) are nonzero and supported at those distinct neighbors.
They remain independent modulo \(\operatorname{im} F_0\), since \(F_0\) restricted to \(P_0\) has full column rank.
But \(\operatorname{rank}dx\le q|T|\), impossible by the equality of images modulo \(\operatorname{im}F_0\).

Now let \(d=\dim U\ge1,\ V=\sum_j B_j U,\ e=\dim V\), and \(d'=\dim\pi DU\) for the quotient map \(\pi\) modulo \(V\).
The internal edge columns on \(I\) give a subspace of \(V^n\) of dimension at least \(e(|I|-dk-gk)\) as in the first count.
Indeed the \(k\) disjoint bases leave fewer than \(k\) deficient sites per color outside them by the rank test, and the annihilator is determined by those sites and the bases.
Also \(\operatorname{im}dx\subset U^n+Y\) with \(\dim Y\le qd+q(n-|I|)\) by differentiating a common basis expansion.
The projection of \(M(U^n)\) modulo \(V^n\) has dimension \(nd'\) because it uses only the \(n\) copies of the drift.
Since
\(\operatorname{im} A_x\subset M\operatorname{im}dx+\operatorname{im}F\),
the only additional cost in the intersection with \(V^n\) is at most \(s\).
It follows that
\[
             e(|I|-dk-gk)\le n(d-d')+qd+q(n-|I|)+s .
\]
If \(d<q\), then \(e+d'\ge d+1\), forcing \(n\le q(2q^2+q+g)k+q^2+s\), a contradiction.
Hence \(d=e=q\) and \(c\le q(q^2+q+g)k<\beta n/4\).

Write \(a_0=a-f=c'-r\).
Since \(G_0\) has full row rank on \(P_0\), \(X\) projects onto all coordinates outside \(P_0\) jointly.
The differential rows there therefore have deficit at most \(a_0\).
Choose a basis of them and let \(J_1\) be the sites outside \(P_0\) with every row included.
At most \(a_0\) sites outside \(P_0\) are omitted.
The coordinates on \(J_1\) are algebraically independent by the [least-degree argument](Yin_C_F0598_v1.md#bounded).

Apply the [component count](Yin_C_F0598_v1.md#graph) on the parts with \(P_0\) removed, deleting the at most \(a_0\) other missing sites.
Each part still has size at least \(\tau n-o(n)\), the rank test passes to the induced graphs by extension by zero and the expansion counts already exclude \(P_0\).
Thus the class specialization in the [bounded deficit proof](Yin_C_F0598_v1.md#bounded) gives dimension at most \(h(1+2a_0/(L-1))\) for the restriction of \(\mathcal Z\) to \(J_1\).
A solution vanishing there vanishes also at every other site with at least \(q\) neighbors of each color in \(J_1\).
For a given color the set of \(l\) remaining sites with fewer such neighbors has size at most \(|P_0|+a_0<\beta n\), and expansion excluding \(P_0\) gives \(Ll\le a_0+(q-1)l\).
Consequently
\[
     c\le h+\left(\frac{2h}{L-1}+\frac{qg}{L-q+1}\right)a_0
        \le h+a_0/2,\qquad 0\le a_0\le c\le2h .                        \tag{8}
\]

<a id="reference"></a>
## Solving the edge equations on the independent sites

First solve (7) just inside \(J_1\).
The [reference construction](Yin_C_F0598_v1.md#reference) applies with the reference sites \(R=J_1\cap\bigcup_b R_b\).
Every site outside \(R\) has at least \(L-2h\) neighbors there per color by expansion into a single reference part.
The internal system on \(R\) has nullity at most \(h\) by specialization since at most \(2h\) sites beyond \(P_0\) were lost.
For each outside site \(i\), a basis of columns \(B_jx_l\) from reference neighbors in (7) prescribes \(z_i\) as a matrix times \(x_i\), linear in the at most \(h\) reference parameters over \(\mathbb C(x_R)\).
Use at most \(h\) independent remaining equations internal to \(J_1\) and include their at most \(2h\) nonreference sites in a set together with \(R\), denoted \(E_1\).

A basis of solutions inside \(J_1\) now has entries at \(E_1\) in \(\mathbb C(x_{E_1})\) and has
\(z_i=S_i^{\mathsf T}x_i\) at \(i\in J_1\setminus E_1\), with matrices in this same field.
The independence of **all** the coordinates on \(J_1\) permits comparison of coefficients in (7) for this basis.
As in the reference calculation, for each solution, also after arbitrary linear combinations over the working field, we have
\[
 \begin{aligned}
     S_iB_j+\rho_{il,j}(S_lB_j)^{\mathsf T}&=0
                         &&(i,l\in J_1\setminus E_1),\\
     S_iB_j x_l+\rho_{il,j}B_j^{\mathsf T}z_l&=0
                         &&(i\in J_1\setminus E_1,\ l\in J_1)
 \end{aligned}                                                         \tag{9}
\]
on the corresponding edges.

Extend this basis to sites outside \(J_1\) by the same selected equations into \(R\), and impose the remaining equations using at most \(h\) independent rows.
Include the at most \(2h\) new endpoints in \(J_1\) of these rows, all sites outside \(J_1\) and \(E_1\) in \(E\).
Put \(W=[n]\setminus E\).
The set \(W\) consists of the union of the \(P_b\) parts outside \(P_0\), less at most \(6h\) sites.
Each color there is connected and nonbipartite by the component and cut tests, and every site outside \(W\) has at least \(L-6h\) neighbors there per color.
A basis \(z^\nu\), \(1\le\nu\le c\), of \(\mathcal Z\) has entries on \(E\) rational in \(x_E\), and on \(W\) has the form
\[
          z_i^\nu=(S_i^\nu)^{\mathsf T}x_i,\qquad
                   S_i^\nu\ \text{over }\mathbb C(x_E).
\]
In this assertion the rows outside \(J_1\) have been imposed only **after** (9).
No independence over \(\mathbb C(x_E)\) is needed in (9).

Write \(z(v)=\sum_\nu v_\nu z^\nu\) and \(S_W(v)=\operatorname{diag}_{i\in W}\sum_\nu v_\nu S_i^\nu\).
The latter linear map is injective.
Indeed if it vanishes then \(z(v)\) vanishes on \(W\), and any \(q\) neighbors of a given color in \(W\) give a basis of site vectors.
Equation (7) then makes every \(B_j^{\mathsf T}z_l(v)\) zero at each outside site \(l\), whence \(z_l(v)=0\) by the full noise image span.

<a id="gradient"></a>
## Gradients of the constrained equations

Take rational expressions in \(x\) for the \(z^\nu\) from this construction, with denominators nonzero at the generic vector.
Write \(D_x z^\nu\) for the formal Jacobian of those expressions, treating all the arguments as free when forming that Jacobian.
The chain rule \(dz^\nu=(D_x z^\nu)dx\) holds even if some arguments are dependent.
Put
\[
 b=N'x+F_0u,\qquad
       K_\nu=(N')^{\mathsf T}z^\nu+(D_x z^\nu)^{\mathsf T}b ,
\]
and write \(K\) for the matrix of these columns.
Since \((z^\nu)^{\mathsf T}(M-N)x=0\) by (7), we have \((z^\nu)^{\mathsf T} b=0\).
Differentiation gives
\[
                   K_\nu^{\mathsf T} dx+(z^\nu)^{\mathsf T}F_0\,du=0 .
\]
Thus for \(v\) with \(z(v)\in\mathcal Z'\) the column \(Kv\) annihilates \(\operatorname{im}dx\).
The annihilator contains \(\operatorname{im}G_0^{\mathsf T}\), and modulo this subspace it has dimension \(a-f=c'-r\).

We use the following rank bound, also for variable \(v\).
If \(Kv=G_0^{\mathsf T}d+e_0\) with \(e_0\) supported on a fixed set \(T\) of sites, then
\[
 \operatorname{rank}\big(S_W(v)N_{WW}+
                     N_{WW}^{\mathsf T}S_W(v)^{\mathsf T}\big)
                    \le a+c+2f+2s+q|T|.                              \tag{10}
\]
Indeed on \(W\) the Jacobian term in \(Kv\) is just \(S_W(v)b_W\), since the entries at \(E\) and the site matrices depend only on \(x_E\).
Differentiate this equality for \((Kv)_W\) along the common kernel of \(dx_E,dv,du,dd\), ignoring the rows on \(T\).
The right side \(G_0^{\mathsf T}d+e_0\) gives zero there.
The left side has derivative
\[
       \big(S_W(v)N'_{WW}+(N'_{WW})^{\mathsf T}S_W(v)^{\mathsf T}\big)
                 dx_W .
\]
The image of \(dx_W\) on \(\ker dx_E\) has codimension at most \(a\), by projecting \(\operatorname{im}dx\) to \(E\).
The three additional restrictions cost at most \(c+2f\) dimensions.
Restoring the ignored rows costs at most \(q|T|\), and changing \(N'\) to \(N\) costs at most \(2s\).
This proves (10).

We spell out the uniformity of the [small-rank uniqueness argument](Yin_C_F0598_v1.md#uniqueness).
On \(W\), or on the full regular graph, the variable equations and a symmetric part of rank at most \(d_n=o(n)\) permit at most one nonzero family up to scalar.
The connected nonbipartite walks transport each product \(S_iB_j\) by fixed nonzero scalars and give a common transpose sign whenever that product is nonzero.
A nonzero family has no zero site by full noise image span.
In the proof with the span of the noise products, the at most \(q^2\) annihilating functionals leave at most \(q^3d_n\) exceptional diagonal blocks, since each scalar matrix has rank at most \(q d_n\).
Off these sites a shift of the drift makes its product alternating, so strict expansion gives invertibility there.
In particular **every** noise product is nonzero at every site by transport.
For a second family comparison at one invertible site and the even walks give a common left multiplier.
The difference used in that proof is block diagonal of rank at most \(2d_n\).
There is a site avoiding the exceptional sets, since \(W\) has size at least \(q\tau n-o(n)\).
At this site the multiplier intertwines the full tuple, hence is scalar by the [endomorphism calculation](Yin_C_F0424_v1.md#pairs).
These conclusions work over the working field, and a nonzero family of the stated rank can be specialized to a complex one by preserving a nonzero entry and all upper rank minors.
In particular they apply with \(d_n=n^{2/3}\).
They also apply to any restriction on a positive proportion of the sites with each color connected and nonbipartite, using the same offsets and its induced edges.

<a id="relations"></a>
## All constant relations and the left kernel

Map \(\{v:z(v)\in\mathcal Z'\}\) to the annihilator of \(\operatorname{im}dx\) modulo \(\operatorname{im}G_0^{\mathsf T}\) by \(v\mapsto[Kv]\).
Its kernel has dimension at least \(r\).
By (10) with \(T=\varnothing\), the variable equations (9), injectivity of \(S_W\) and uniqueness, this dimension is at most one.
Hence \(r=1\) and the map is onto.
Moreover if \(Kv\) is constant modulo \(\operatorname{im}G_0^{\mathsf T}\), the proof of (10) with a constant added column still works with \(T=\varnothing\), since the extra derivative vanishes.
The family is thus proportional to the one from the kernel and injectivity forces \([Kv]=0\).
This proves that every constant column annihilating \(\operatorname{im}dx\) belongs to \(\operatorname{im}G_0^{\mathsf T}\).
For a constant column, membership over the working field is equivalent to membership over \(\mathbb C\).
In particular differentiating a constant linear relation on \(x\) gives the claimed assertion on \(X\).

Even a column over the working field in this annihilator supported on any one or two sites belongs to \(\operatorname{im}G_0^{\mathsf T}\).
Indeed use surjectivity and (10) with these sites as \(T\), then the same comparison.
If \(X\) projects onto those sites no nonzero such column exists.
The differential rows there are independent, proving the asserted algebraic independence.

Now take a nonzero left kernel vector \((z(v),w)\) of (5).
For \(i\in W\) with no neighbor in \([n]\setminus J_1\) in any color, (9) yields
\[
       ((M-N)^{\mathsf T}z(v))_i
                =-S_i(v)((M-N)x)_i=S_i(v)b_i ,
\]
where \(S_i(v)\) is its block in \(S_W(v)\).
Consequently \((Kv)_i=-(G_0^{\mathsf T}w)_i\) at those sites.
For (10) we may ignore **all** the other rows in \(W\), since their number is at most
\(g n^{1/8}(n^{1/3}+2h)\).
More precisely the proof of (10) only uses the asserted equality on \(W\setminus T\).
The resulting bound is less than \(n^{2/3}\) for large \(n\).
Thus the nonzero \(S_W(v)\) is proportional to a complex family, and rescaling the left kernel vector we may assume its blocks \(S_i\) on \(W\) are complex constants.

<a id="restore"></a>
## Recovering the constraints at every site

In case 2 of the statement the restriction of \(S_*\) to \(W\) has the same variable equations and rank bound and has no zero site.
Rescale so that \(S_W(v)\) is this restriction.
For \(l\notin W\), the value \(S_{*,l}^{\mathsf T}x_l\) solves all crossing equations with the already fixed values on \(W\).
These equations determine \(z_l(v)\) since \(q\) neighbors per color in \(W\) give bases.
Thus \(z(v)=S_*^{\mathsf T}x\) on the full graph without a projection assumption.

In case 1 we recover such a family directly.
For a fixed color write \(S_iB_j=\lambda_i C_j\) on \(W\), with nonzero complex scalars \(\lambda_i\) and a nonzero complex matrix \(C_j\), using the even walks.
At a site \(l\notin W\) take the at least \(L-6h\ge2q\) neighbors of that color in \(W\).
For these neighbors (7) reads
\[
                x_i^{\mathsf T}(C_j x_l+\eta_i B_j^{\mathsf T}z_l(v))=0,
                    \qquad \eta_i=\rho_{il,j}/\lambda_i .
\]
If one value of \(\eta_i\) occurs at least \(q\) times, the corresponding parenthesis vanishes.
Otherwise take \(2q\) neighbors, order equal values consecutively and pair each of the first \(q\) with its partner \(q\) places later.
The two values in every pair differ.
The rows \((x_i^{\mathsf T},\eta_i x_i^{\mathsf T})\) have rank \(2q\), as is seen by specializing both vectors of each pair to the corresponding coordinate vector and using algebraic independence on \(W\).
This would force \(C_j x_l=0\), impossible since \(X\) projects onto site \(l\) and \(C_j\ne0\).
Thus \(B_j^{\mathsf T}z_l(v)\) is a constant matrix times \(x_l\) for each color.
Using a left inverse of the joint transpose noise map gives \(z_l(v)=S_l^{\mathsf T}x_l\) with \(S_l\) complex.
Independence at every pair now gives all the variable equations by (7).

In both cases \(z(v)=S^{\mathsf T}x\) with a nonzero complex \(S\) satisfying the edge equations.
The right and left equations in (5) imply
\[
    F_0^{\mathsf T}S^{\mathsf T}x=0,\qquad
    \big(SN'+(N')^{\mathsf T}S^{\mathsf T}\big)x
                       =-SF_0u-G_0^{\mathsf T}w .                     \tag{11}
\]
The first identity and the constant relation assertion give \(\operatorname{im}SF_0\subset X^\perp\).
Pair the second with any constant vector in \(X\).
The right side vanishes and the left side is a constant linear form on \(x\), hence vanishes on \(X\).
Using \(y_i=-H^-Gx_i+Ju_i\) gives exactly (3).
In particular \(SN+N^{\mathsf T}S^{\mathsf T}\) vanishes as a bilinear form on \(\ker G\times\ker G\).
That subspace has codimension at most \(s\), proving (4) by using a basis adapted to the subspace.
The small-rank comparison already proved gives the remaining assertions.

## Current assessment

[Selected decision](#decision-border-reviewed)

## Assessment history

### Decision border-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:44 |
| status | open |
| reason | Eliminating the constant pivots gives a deficit relative to a prescribed subspace. Independent inspection of the gradient modulo its annihilator and restoration of the crossing equations is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Border constraints](#statement) | All graph, pivot and size conditions, nullity, kernel relations, two alternative hypotheses and the constrained alternating identity. |
| argument | [Elimination](#argument) | Whole proof starting from the constant pivots and the exact projected differential count. |
| support | [Deficit](#first) | Disjoint bases, quotient image bound and independent coordinates outside the pivot sites. |
| support | [References](#reference) | Successive solution of the edge equations and the order of coefficient comparison. |
| support | [Gradient](#gradient) | Rank bound with the border and the uniform uniqueness assertion on induced graphs. |
| support | [Relations](#relations) | Quotient by the prescribed constraints, projections and the left kernel family. |
| support | [Restoration](#restore) | Both alternatives for the full edge equations and recovery of the symmetric part on the constrained domain. |
| dependency | [sparse graph argument](Yin_C_F0598_v1.md#statement) | Unbordered affine comparison. |
| support | [denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator motivation. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Definition of strict expansion. |
| dependency | [component count](Yin_C_F0598_v1.md#graph) | Graph hypotheses and component estimates. |
| dependency | [first differential count](Yin_C_F0598_v1.md#first) | Span selection and dimension arguments on the quotient. |
| dependency | [endomorphism calculation](Yin_C_F0424_v1.md#pairs) | Noise coverage, strict duality and scalar endomorphisms. |
| dependency | [bounded deficit proof](Yin_C_F0598_v1.md#bounded) | Specialization at a basis and expansion with lost sites. |
| dependency | [reference construction](Yin_C_F0598_v1.md#reference) | Independent interior and solution over a reference field. |
| dependency | [small-rank uniqueness argument](Yin_C_F0598_v1.md#uniqueness) | Rank comparison, transpose signs and propagation on connected nonbipartite colors. |

### Decision border-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:51 |
| status | proved |
| reason | The independent check verifies the differential quotient, the order of the coefficient comparisons and the gradient bound uniformly in the stated border range. It confirms both routes to the constrained identity and the generic nullity and relation conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Border constraints](#statement) | All graph, pivot and size conditions, nullity, kernel relations, two alternative hypotheses and the constrained alternating identity. |
| argument | [Elimination](#argument) | Whole proof starting from the constant pivots and the exact projected differential count. |
| support | [Deficit](#first) | Disjoint bases, quotient image bound and independent coordinates outside the pivot sites. |
| support | [References](#reference) | Successive solution of the edge equations and the order of coefficient comparison. |
| support | [Gradient](#gradient) | Rank bound with the border and the uniform uniqueness assertion on induced graphs. |
| support | [Relations](#relations) | Quotient by the prescribed constraints, projections and the left kernel family. |
| support | [Restoration](#restore) | Both alternatives for the full edge equations and recovery of the symmetric part on the constrained domain. |
| dependency | [sparse graph argument](Yin_C_F0598_v1.md#statement) | Unbordered affine comparison. |
| support | [denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator motivation. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Definition of strict expansion. |
| dependency | [component count](Yin_C_F0598_v1.md#graph) | Graph hypotheses and component estimates. |
| dependency | [first differential count](Yin_C_F0598_v1.md#first) | Span selection and dimension arguments on the quotient. |
| dependency | [endomorphism calculation](Yin_C_F0424_v1.md#pairs) | Noise coverage, strict duality and scalar endomorphisms. |
| dependency | [bounded deficit proof](Yin_C_F0598_v1.md#bounded) | Specialization at a basis and expansion with lost sites. |
| dependency | [reference construction](Yin_C_F0598_v1.md#reference) | Independent interior and solution over a reference field. |
| dependency | [small-rank uniqueness argument](Yin_C_F0598_v1.md#uniqueness) | Rank comparison, transpose signs and propagation on connected nonbipartite colors. |
| review | [Independent review](../audits/reviews/Yin_R_F0605_v1.md#finding) | Affine pencils with a growing border, exact constant relations on the kernel and constrained alternation. |
