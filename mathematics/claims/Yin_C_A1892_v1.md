---
author: Yin
---

# One vertex and one graph reading for an arbitrary scalar kernel projection

For [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#route), a single vertex of a cubic cover can retain the entire obstruction to rationality of any prescribed scalar kernel projection.
The construction below uses [the bordered pencil](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) and [the cubic cover construction](Yin_C_A1486_v1.md#realizing-the-coordinates-in-the-original-group).
On these inputs one graph reading and one scalar mark suffice for the finite determination test.
Finding the mark for each input remains as hard as recovering the original kernel projection.

An assigned researcher developed the construction for Yin on 26 December 2026 UTC.
I checked the elimination and the distinction between the last variable and the other coordinates in the local test.

## Statement

Let \(G\) be a finitely generated discrete group with a fixed marking, \(A=\mathbb CG\), \(M=\mathcal N(G)\) with the group trace \(\tau\), \(U=L^0(M)\), \(D=\operatorname{Div}_U(A)\) and \(B_D=D\cap M\).
Fix \(0<\epsilon<1/2\), \(m\ge1\) integral and \(x\in D\).
Write \(p=p_{\ker x}\).
There is a graph as in [C1486](Yin_C_A1486_v1.md#statement) with biadjacency \(B\), a column vertex \(v\) and a positive scalar \(r<\epsilon\) such that
\[
 q=e_v^*p_{\ker B}e_v,\qquad
 0\le q-rI,\qquad \|q-rI\|<\epsilon r,\qquad
 1_{(r,\infty)}(q)=p .                                                \tag{1}
\]
Write \(C\) for the matrix obtained by deleting column \(v\) from \(B\).
Then \(p_{\ker C}\) has unnormalized trace \(\tau(p)\).
For this graph the following conditions are equivalent.

1. \(p\in D\).
2. The entries of \(p_{\ker C}\) belong to \(D\).
3. The entries of \(p_{\ker B}\) belong to \(D\).
4. \(q\in D\).
5. The first diagonal entry \(k=(1+q^2)^{-1}\) of the graph projection of \(q\) belongs to \(D\).
6. Some \(b\in B_D\) has the following property.
   Whenever two finitely supported unit vectors in \(\ell^2(G)\) agree on the expectation of \(b^*b\), they agree on the expectation of \(k\).

The vectors in condition 6 can be restricted to any prescribed open neighborhood of \(\delta_e\) in the unit sphere.
One may also allow a finite list of [observations over \(B_D\) in the sense of C1195](Yin_C_A1195_v1.md#the-two-group-closures) in place of the single scalar mark.
The biadjacency kernel has trace \(1+\tau(p)\), with the extra unit of trace coming from a scalar column satisfying \(Bf=0\) and \(f_v=1\).
The equivalence is for each \(x\) on its constructed graph.
It gives no one-reading assertion for an arbitrary graph in C1486.
By [the scalar kernel criterion](Yin_C_A0131_v1.md#which-rationality-is-detected), existence of the single mark for these inputs as \(x\) ranges over \(D\) is equivalent to complete deletion on \(G\).

## Argument

### Keeping track of one free column

Choose an [affine realization](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) \(x=\alpha L^{-1}\beta\) with \(L\) square and injective and with constant row and column \(\alpha,\beta\).
Use the square system
\[
 Lw+\beta z=0,\qquad \alpha w=0 .
\]
On affiliated columns this gives \(w=-L^{-1}\beta z\) and \(z\in pU\).
Retain \(z\) throughout.
Add a free input \(a\) with one zero row, more than \(1/\epsilon\) copies of \(a\) with their defining equations, and two more variables with definitions
\[
                        t=d z,\qquad y=a+t .
\]
Here \(d>0\) will be chosen small.
Use \(y\) as the observed column \(v\).

Follow [C1486](Yin_C_A1486_v1.md#realizing-the-coordinates-in-the-original-group), keeping the signed terms in \(y-a-t=0\) and the copy equations unchanged.
Represent \(d\) using \(2-e^{i\theta}-e^{-i\theta}\) with a fixed number of terms and phases within \(\epsilon\) of one for \(0\le d\le d_0\).
Use the same phase decomposition as in C1486 for the remaining coefficients.
Place the extra generator pairs in the first column of \(w\).
First give every added canceling pair its own variable with a defining equation making its value zero.
In the row \(y-a-t=0\), absorb these zero variables one at a time into the term \(y\) when reducing the row degree to three.
Each resulting new column has value \(y\).
Use [the signed paths and completion blocks](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) with identity labels in the completion blocks and [the final links](Yin_C_A1484_v1.md#short-explicit-edge-replacements) with the original phase and label at the old row.

The identity connections and generator paths are preserved exactly as in C1486.
For \(n_0\) columns before the last substitution and links of size \(l_g\), there are \(N=n_0(1+3l_g)\) vertices per side and at most \(3n_0\) edges with nontrivial label or phase.
Choose \(g>2m+2\) large enough for \(3n_0<\sqrt N\).
The graph is simple, connected, bipartite and cubic with connected regular \(G\)-cover, girth at least \(g\) and trivial labels and phases within distance \(m\) of \(v\).
Since \(l_g\le \exp(O(g))\), this permits girth at least proportional to \(\log N\) as \(g\) increases.

The lifts in these operations are unique over \(U\).
They yield a presentation of the affiliated kernel as
\[
                     f a+Wz,\qquad a\in U,\quad z\in pU,             \tag{2}
\]
where \(f\) is a complex column and \(W\) has entries in \(D\).
Indeed the lifts use group-ring operations on \(w,z,a\), and the only additional inverse here is \(L^{-1}\).
We verify a more precise description of the entries.
Each output coordinate is a scalar multiple of \(a\), a scalar multiple of \(y=a+dz\), or a member of \(D\) times \(z\).
The \(a\) and \(y\) coefficients in the first two classes are independent of \(d\).

Before the splits the only defining row joining the free and constrained inputs is \(y-a-t=0\).
By the specified splitting this row creates only copies of \(y\) in addition to zero variables.
The defining rows of the added zero variables each use just one old coordinate besides the zero variable.
Every other row uses only the \(a\) variables or only the constrained variables apart from zero terms.
Column splits make signed copies, and path columns are signed unitary multiples of their source coordinate.
Only identity labels and constant phases occur on terms carrying \(a\) or \(y\).
Each completion block lifts from its single input column since the other port gives zero correction.
Each final link also lifts from just its input column through a fixed scalar matrix.
This proves the description, with the three classes assigned by construction even when \(p=0\).

### The two orthogonal summands

Let \(A_0\) and \(A_1\) be the sums of squared moduli of the scalar coefficients on the \(a\) and \(y\) coordinates respectively.
They satisfy \(A_0>1/\epsilon\) and \(A_1\ge1\).
Thus \(f^*f=A_0+A_1\) and \(f^*W=dA_1\).
Put
\[
 r=(A_0+A_1)^{-1},\qquad V=W-frdA_1,\qquad
 \lambda=dA_0r,\qquad T=V^*V .
\]
Then \(f^*V=0\), \(e_v^*V=\lambda\) and the original \(z\) coordinate of \(V\) equals \(1\), so \(T\ge1\).
Replacing \(W\) by \(V\) in (2) leaves the module unchanged since the subtracted term is a multiple of the free column.
The orthogonal summands \(fU\) and \(VpU\) give
\[
 h=p(pTp+1-p)^{-1}p,\qquad
 p_{\ker B}=rff^*+VhV^*,\qquad q=r+\lambda^2 h .                      \tag{3}
\]
Indeed \(pTp\ge p\) on the corner, so \(0\le h\le p\), \(hTp=p=pTh\), and \(h\) has support \(p\).
Consequently \(VhV^*\) is a selfadjoint idempotent with image \(VpU\).
The computation is in affiliated matrices, where selfadjoint idempotents are bounded projections and the projection onto the affiliated kernel agrees with the Hilbert space kernel projection.
Taking \(0<d\le d_0\) with \(d^2<\epsilon r\) now proves (1), since \(0<\lambda\le d\) and \(r\) was independent of \(d\).
If \(p\in D\), (3) gives \(p_{\ker B}\) over \(D\) by scalar division closure.

The kernel after deleting \(v\) consists of the columns in (2) satisfying \(a=-dz\), with coordinate \(v\) omitted.
Write \(J\) for \(W-df\) with this coordinate omitted.
Then \(\ker_U C=JpU\) and the retained \(z\) coordinate of \(J\) equals \(1\).
The polar decomposition of \(Jp\) identifies the kernel projection with \(p\) up to Murray-von Neumann equivalence, proving the trace assertion.
As in (3),
\[
 p_{\ker C}=Jh_CJ^*,\qquad
 h_C=p(pJ^*Jp+1-p)^{-1}p .
\]
Hence \(p\in D\) implies \(p_{\ker C}\) has entries in \(D\).
Conversely its \(z\) diagonal is \(h_C\), with support \(p\).

### A single reading

For any positive \(H\in U\) with support \(p\),
\[
                         p=H(x^*x+H)^{-1}.                           \tag{4}
\]
Indeed \(x^*x\) has support \(1-p\), so the sum is invertible over \(U\) and \(p(x^*x+H)=H\).
This gives condition 1 from condition 2 using \(H=h_C\).
Conditions 3 through 5 follow successively from condition 1 by (3), compression and scalar inversion.
For the converse from condition 5 take
\[
                H=(1+r^2)^{-1}-k .
\]
By (1) and strict decrease of \(s\mapsto (1+s^2)^{-1}\) on the positive half-line, \(H\ge0\) has support \(p\).
Equation (4) uses the known element \(x\) and applies even when the positive spectrum of \(H\) accumulates at zero.

If \(q\in D\), the single scalar \(b=(1+iq)^{-1}\) belongs to \(B_D\) and \(b^*b=k\).
For the converse, a finite list of old readings has selfadjoint operators \(K_1,\ldots,K_s\in B_D\) by [C1195](Yin_C_A1195_v1.md#the-two-group-closures).
The list determines \(k\) precisely when
\[
                 k\in \operatorname{span}_{\mathbb R}
                            \{1,K_1,\ldots,K_s\}.                   \tag{5}
\]
Sufficiency follows by taking expectations.
Otherwise [finite trace interpolation](Yin_C_A1195_v1.md#separation-by-a-finite-list) gives a selfadjoint \(c\in A\) with \(\tau(c)=\tau(cK_i)=0\) for all \(i\) and \(\tau(ck)=1\).
The finitely supported unit vectors proportional to \(1\pm tc/2\) give equal readings on the list and different expectations of \(k\) for every small \(t>0\).
Both vectors tend to \(\delta_e\).
This proves (5) and the implication to condition 5.

### What the local equations force

For any of the graphs put \(S=B^*B\) and \(Y=e_v^*S^{[-1]}\), using the inverse between supports.
Then
\[
                 YS^2=e_v^*S,\qquad q=1-YSe_v .
\]
On enlarging the marking by the supports in \(S,S^2\), these identities on the span of \(1,q\) and the entries of \(Y\) force \(\phi(Y)S^2=0\) and \(\phi(q)=-\phi(Y)Se_v=0\) in [the local test of C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors).
Here \(\phi(Y)S=0\) follows since \(S\) and \(S^2\) have the same support.
The support argument alone gives no reason for \(\phi(Y)=0\).
The two displayed equations alone allow the homogeneous changes \(Y\mapsto Y+Z\) for every \(Z=Zp_{\ker B}\).
The [relation matrix in C137](Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector), like [the matrix of C131 v4](Yin_C_A0131_v4.md#the-relation-matrix-of-the-prescribed-subspace) on its prescribed space, uses all actual relations on a chosen basis.
Thus those homogeneous changes need not all define local maps.

The same difficulty is visible in just two unknowns with coefficients in \(D\).
Put \(s=x^*x\) and consider the right multiplication equations
\[
                u s=0,\qquad uT+\ell s=1 .                          \tag{6}
\]
Every solution in \(U\) has \(u=up\) by the support of \(s\), and \(uTp=p\) by multiplying the second equation on the right by \(p\).
Consequently \(u=u pTh=h\).
The full solution set is
\[
           u=h,\qquad \ell=(1-hT)(s+p)^{-1}+z p,\qquad z\in U .
\]
Indeed \((1-hT)p=0\), \((s+p)^{-1}s=1-p\), and the right multiplication kernel of \(s\) on rows consists of all \(zp\).
Thus (6) has a \(D\)-valued solution precisely when \(p\in D\), by (3) and (4).
Its homogeneous solutions are exactly \((0,zp)\).

These rational coefficients can be used in a finite local test with the original marking.
For each product \(a b\) in (6), where \(a\) is the corresponding solution coordinate and \(b\in D\), take an affine realization \(b=\gamma F^{-1}\delta\) as above.
Take the span of \(1,q\) and, for each such product, \(a,ab\) and the entries of \(\eta=a\gamma F^{-1}\).
For any local map of C137 the equation \(\eta F=a\gamma\) gives \(\phi(\eta)=\phi(a)\gamma F^{-1}\), so \(\phi(ab)=\phi(a)b\).
It follows from (6) that \(\phi(u)=0\), \(\phi(q)=0\) by (3), and \(\phi(\ell)=\phi(\ell)p\).
For this choice of space it suffices to test vanishing of the last component, since this also kills every auxiliary entry by the formula for \(\phi(\eta)\).
Additional actual relations can restrict this component further.

Even the full local test can fail on this space for a rational \(q\).
Take \(G=\mathbb Z^2\), \(x=0\) and \(L=1\), \(\alpha=\beta=0\).
Then \(s=0\), \(p=1\), \(q\in D\), and (6) permits every \(\ell\in U\).
Choose \(\ell\) to be the indicator of a half-circle in the first Fourier coordinate, outside \(D=\mathbb C(z_1,z_2)\) as in [L74](../ledger/Yin_L_A0074_v1.md#a-solution-with-a-nonrational-range-on-the-two-torus).
If all local maps killed \(\ell\), the same space would certify \(\ell\in D\) by [C137](Yin_C_A0137_v1.md#statement), a contradiction.
Thus some local map is nonzero on the space although every local map kills \(q\).
This example uses the freedom to choose the second coordinate of (6), and gives no such conclusion for the specific choice \(Y=e_v^*S^{[-1]}\).

There is already a rational solution \(f\) of \(Bf=0\) with \(f_v=1\).
The other solutions with this prescribed coordinate differ from \(f\) by the kernel of \(C\) inserted with zero at \(v\).
Thus invertibility of \(q\) does not give injectivity of \(C^*C\).
On the constructed graphs the rationality of the projection onto this remaining kernel is exactly condition 1.
For [the free group pencil in L76](../ledger/Yin_L_A0076_v1.md#a-bordered-pencil-over-a-free-group-without-a-finitely-supported-kernel-vector), \(x=0\) and \(p=1\), yet the original bordered system has no nonzero group-ring solution.
The kernel after deletion on the graph has dimension one and no nonzero finitely supported vector, since restriction to \(w,z\) recovers a group-ring solution and \(w=z=0\) forces \(a=0\) and all auxiliary columns to vanish.
Here the single old mark exists despite the failure of finite generation by such vectors.

With torsion allowed, [the binary lamplighter scalar in C173](Yin_C_A0173_v1.md#statement) gives \(p\notin D\).
For this graph the local equations still force the value at \(q\), while (5) fails for every finite old list and no whole-space test of C137 can succeed.
This separates the two inferences without using a different trace or a norm limit.
For torsion-free \(G\) the unresolved step is to obtain the exact real span in (5) for each input using information beyond those equations and the norm bound.

## Current assessment

[Selected decision](#decision-reviewed-one-vertex)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:46 |
| status | open |
| reason | The reduction and examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The constructed vertex, the two kernel dimensions and all six tests including local vector pairs. |
| argument | [Argument](#argument) | Separate lifts, orthogonalization, recovery by supports, scalar separation, the local equations and the limits illustrated by the examples. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of complete deletion by all scalar kernel projections. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine realizations of rational elements and inverses of injective matrices. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Local maps, full-space and one-vector vanishing. |
| dependency | [C1195](Yin_C_A1195_v1.md#decision-reviewed-first-variations) | Old observations and finite trace interpolation. |
| dependency | [C1486](Yin_C_A1486_v1.md#decision-reviewed-seven-diagonals) | Cubic graph realization, solution lifts, geometry, placement of phases and labels. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Row and column splitting, paths and completion. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Final high-girth links with scalar lifts. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Nonrational kernel on the group with torsion in the last example. |
| dependency | [L76](../ledger/Yin_L_A0076_v1.md#a-bordered-pencil-over-a-free-group-without-a-finitely-supported-kernel-vector) | The free group pencil with no nonzero finite solution. |
| support | [L74](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) | Earlier bordered kernel compression. |
| support | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Comparison with the test of all relations in the original witness space. |

### Decision reviewed-one-vertex

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:53 |
| status | proved |
| reason | I accept the pointwise construction after R1856 checked the lifts, the complementary supports in the recovery step and the examples limiting the local test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The constructed vertex, the two kernel dimensions and all six tests including local vector pairs. |
| argument | [Argument](#argument) | Separate lifts, orthogonalization, recovery by supports, scalar separation, the local equations and the limits illustrated by the examples. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of complete deletion by all scalar kernel projections. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine realizations of rational elements and inverses of injective matrices. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Local maps, full-space and one-vector vanishing. |
| dependency | [C1195](Yin_C_A1195_v1.md#decision-reviewed-first-variations) | Old observations and finite trace interpolation. |
| dependency | [C1486](Yin_C_A1486_v1.md#decision-reviewed-seven-diagonals) | Cubic graph realization, solution lifts, geometry, placement of phases and labels. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Row and column splitting, paths and completion. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Final high-girth links with scalar lifts. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Nonrational kernel on the group with torsion in the last example. |
| dependency | [L76](../ledger/Yin_L_A0076_v1.md#a-bordered-pencil-over-a-free-group-without-a-finitely-supported-kernel-vector) | The free group pencil with no nonzero finite solution. |
| support | [L74](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) | Earlier bordered kernel compression. |
| support | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Comparison with the test of all relations in the original witness space. |
| review | [R1856](../audits/reviews/Yin_R_A1856_v1.md#finding) | Independent review of the entire argument, both trace identities, all six tests and the three examples. |
