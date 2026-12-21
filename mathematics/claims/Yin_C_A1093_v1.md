---
author: Yin
---
# One integral matrix controlling the small singular values on a universal torsion-free group

This project deduction was developed for Yin by a delegated agent on 21 December 2026 UTC for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The question is what one can force inside a finitely presented group if that assertion fails.
A projection of trace \(1/2\) in the regular closure suffices for two constructions using independent random bits.
Using a system with auxiliary variables lets us keep the group recursively presented.
Solutions supported on auxiliary variables contribute an extra kernel, which we count separately.

## Statement

Let \(U\) be a finitely presented torsion-free group containing every countably generated recursively presented torsion-free group, as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Fix a finite generating list of \(U\).
A recursive presentation allows a computably enumerable list of relators.
Write \(\mathsf A_{\rm fp}\) for the complex strong Atiyah assertion on all finitely presented torsion-free groups.
Use the regular trace summed on matrix diagonals.
For a finite rectangular affiliated matrix \(X\) put
\[
 \nu(X)=\mathrm t\mathbf1_{\{0\}}(|X|),\qquad
 b_X(s)=\mathrm t\mathbf1_{(0,s]}(|X|),\qquad
 L(X)=\int_0^1 b_X(s)\,\frac{ds}{s}.
\]
Thus \(L\) integrates the negative part of the logarithm with zero omitted.
Write \(R(G)\) for the \(*\)-regular closure of \(\mathbb QG\) in \(\mathcal U_G=L^0(\mathcal N(G))\).

### From a regular expression to an integral matrix

For any group \(G\) and any \(X\) over \(R(G)\), there exist a rectangular integral matrix \(A\) over \(G\) and a coordinate map \(P\) selecting the original inputs among its columns.
Write \(B\) for the submatrix of \(A\) on the other columns.
The projection onto \(\ker X\) is the projection onto the visible solutions \(P\ker A\) on affiliated columns, and
\[
 \begin{split}
 \nu(X)&=\operatorname{rk}\binom{A}{P}-\operatorname{rk} A
           =\nu(A)-\nu(B),\\
 b_X(s)&\le b_A(s) \qquad(s>0).                                    \tag{1}
 \end{split}
\]
The same integral word matrix works for every evaluation of a fixed regular expression.
In particular \(L(X)\le L(A)\).
For \(Z=A^*A\) one has \(\nu(Z)=\nu(A)\), \(b_Z(s^2)=b_A(s)\) and \(L(Z)=2L(A)\).

### A half projection and two ways of combining matrices

Failure of \(\mathsf A_{\rm fp}\) is equivalent to existence of a scalar projection of trace \(1/2\) in \(R(U)\).
Under this failure the following assertions hold, with \(A,B,P\) as in (1) over \(U\) separately for each construction.

1. Let \((Q_j)_{j\ge0}\) be uniformly recursively presented torsion-free groups with a fixed number of marked generators.
   Take one square integral word matrix \(Y\) on these markings and write \(Y_j=Y(Q_j)\).
   Then
   \[
     \nu(A)-\nu(B)=\sum_{j\ge0}2^{-j-2}\nu(Y_j),\qquad
     b_A(s)\ge\sum_{j\ge0}2^{-j-2}b_{Y_j}(s).                         \tag{2}
   \]
   In particular every \(\sum_{j\in E}2^{-j-1}\) for a computably enumerable \(E\subseteq\mathbb N_0\) occurs as the trace of a scalar projection in \(R(U)\).

2. List \(2^\ell\) letters in \(\mathbb ZU\) including zero, both signs of the identity, the generators and their inverses, padding by repetitions.
   For an \(m\)-by-\(n\) index pattern \(\omega\) let \(X_\omega\) be the corresponding letter matrix and put \(w_{mn}=2^{-m-n-2-\ell mn}\).
   There is one choice of \(A,B,P\) for which
   \[
   \begin{split}
      \nu(A)-\nu(B)&=\sum_{m,n\ge1} w_{mn}\sum_\omega\nu(X_\omega),\\
      b_A(s)&\ge\sum_{m,n\ge1} w_{mn}\sum_\omega b_{X_\omega}(s)
                                   \qquad(s>0).                     \tag{3}
   \end{split}
   \]
   Each integral matrix \(X\) over \(U\) admits an effective expansion into one of these patterns of some size \(m,n\), with
   \[
         \nu(X)=\nu(X_\omega),\qquad
         b_X(s)\le w_{mn}^{-1}b_Z(s^2),\qquad
         L(X)\le \frac{L(Z)}{2w_{mn}},\quad Z=A^*A.                   \tag{4}
   \]
   Here the expansion uses words for the entries.
   The constant depends on this description.

Consequently, under \(\neg\mathsf A_{\rm fp}\), finiteness of \(L(Z)\) for the single integral Gram matrix in (4) is equivalent to finiteness for every integral matrix on every finitely presented torsion-free group.
The same equivalence holds with all \(R(G)\)-matrices on all countably generated recursively presented torsion-free groups.

With the word problem of \(U\) as oracle, computability of \(\nu(Z)\) is equivalent both to individual computability and to uniform computability of integral matrix nullities on \(U\).
If this fails, \(L(Z)=\infty\) and the kernel projection of \(Z\) lies outside the complex division closure even in every finitely generated torsion-free overgroup of \(U\) whose word problem is computable in the given oracle.
The computability assertions also assume \(\neg\mathsf A_{\rm fp}\).
No decision of this hypothesis or of determinant class is made.

## Argument

### Preserving the positive spectrum through a system

Use the [systems on affiliated columns in C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The graph \(y=Xx\) is described by \(S(x,z)=0\), where \(z\) contains the output \(y\) and auxiliary variables.
The projection of the solution module onto \((x,y)\) is the whole graph.
Indeed sums and compositions introduce intermediate variables, and \(y=F^\dagger x\) for a relative inverse uses
\[
                 y=F^*w,\qquad F^*(Fy-x)=0.
\]
The first constraint puts \(y\) on the initial support and the second specifies \(Fy\) there.
One can push adjoints inward and iterate.
Clear rational denominators in \(S\) alone.
With \(C(x,z)=y\) and \(P(x,z)=x\), put \(A=\binom{S}{C}\).
The last rows retain coefficient one.
If the expression has \(n\) inputs and the graph construction introduces \(a\) coordinates in \(z\), the Gram matrix has size \(k=n+a\).
This size is computable from the expression, with no numerical bound here on the size of a first fractional witness.
By [C1076, (1)–(2)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows), the projection onto \(P\ker A=\ker X\) is
\[
          \lim_{u\to\infty,\ v\downarrow0}
                 P(vI+uA^*A+P^*P)^{-1}P^*
\]
in trace norm with independent parameters, and its dimension is the rank difference in (1).
The solutions killed by \(P\) are exactly \((0,\ker B)\), giving the second equality.

Fix \(s>0\), let \(E=\mathbf1_{[0,s]}(|X|)\), and let \(q\) be the kernel projection of \(\binom{S}{(1-E)P}\).
On affiliated columns \(Pq\) has image the full summand \(E\), by existence for every input.
The kernel of \(P\) on \(q\) is again \((0,\ker B)\), since zero input forces zero output even before imposing \(C=0\).
Thus the same dimension formula gives
\[
          \mathrm t(q)=\nu(B)+\mathrm t(E),\qquad
          Aq=\binom{0}{XEPq}.
\]
The latter equality of affiliated matrices is one of bounded operators since \(\|XE\|\le s\).
It follows that \(\|Aq\|\le s\).
By [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), the dimension of \(\mathbf1_{[0,s]}(|A|)\) is at least \(\mathrm t(q)\).
Subtract \(\nu(A)=\nu(B)+\nu(X)\) to obtain the punctured estimate.
This argument uses no bound on a choice of witnesses \(z\).
The Gram formulas follow by spectral calculus.

### Producing the half projection

Inclusion of a subgroup preserves the tracial spectral measures by decomposition into right cosets.
It preserves the affiliated operations and relative inverses by the same decomposition and polar calculus.
If \(R(U)\) has a projection of trace \(1/2\), apply (1) to that projection.
The two integral nullities cannot both be integers, proving failure on \(U\).

Conversely, [C779, the integral test](Yin_C_A0779_v1.md#three-equivalent-tests), supplies a fractional integral matrix nullity on a finitely presented torsion-free group under \(\neg\mathsf A_{\rm fp}\).
Embed in \(U\).
We use the [free rows of C248, (8)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar).
For any bounded matrix \(T\) on \(h\) inputs, appending \(V=(1,w,\ldots,w^{h-1})\) over a free product with a fresh infinite cyclic group reduces nullity by one, down to a minimum of zero.
In particular, when \(\nu(T)\le1\), the map \(V\) on \(\ker T\) is injective.
For \(T\) over the regular closure the scalar range projection of \(V(1-T^\dagger T)\) is in the enlarged regular closure and has trace \(\nu(T)\).
Here we use [matrix closure under relative inverses](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Thus successive free rows remove the integer part and give a scalar projection \(e\) of trace \(0<\delta<1\).

Take \(r\) independent copies in a direct power, where
\[
           r=\left\lceil\frac{\log(1/2)}
                               {\log\max(\delta,1-\delta)}\right\rceil .
\]
The \(2^r\) products \(q_i\) choosing \(e\) or \(1-e\) at each site partition the identity, with traces \(t_i\le1/2\).
Use [C429, (1)–(2)](Yin_C_A0429_v1.md#halving-an-unknown-nullity) on the bounded inputs \(x_i=1-q_i\) of nullities \(t_i\).
In a common free cyclic extension followed by the restricted wreath product by \(\mathbb Z\), this gives bounded \(Z_i\) of nullity \(t_i/2\).
That calculation only uses the bounded input and its nullity bound.
Its operations on the input are sums, products, adjoints, conjugations and inversion of an affiliated unit, so every \(Z_i\) belongs to the regular closure.
We need no independence between these outputs.
The diagonal sum has nullity \(\sum_i t_i/2=1/2\).
The scalar projection construction with a fresh \(V\) now gives the required projection \(p\).

All groups in this paragraph remain torsion-free by normal form, direct products and projection to the shift group.
The presentations remain recursive, since one can list the relations of each lamp and the commutators of generators at distinct sites, together with the shift action.
Hence the resulting group embeds in \(U\).
Fix \(p\) there and fix a finite regular expression for it.
The choice of the fractional witness, its integer part and \(r\) need not be computable from a presentation.
The argument leaves open whether \(p\) belongs to the division closure.

### The random operators and their traces

For both constructions put copies of \(U\) at lamp sites and take the translates of \(p\) as independent fair bits.
The line shifts or plane shifts act by translations.
A separate direct factor carries the matrix coefficients.
For a bounded finite sum of shifts with local bit coefficients and group-ring coefficients in that factor, use its random realization on the lattice with the regular representation of the factor at each site.
A word with nonzero net shift has trace zero, while a word of net shift zero has the product trace of its lamp coefficients and the coefficient trace in the separate factor.
This is exactly the expected diagonal trace at the origin.
It proves equality of all moments for the squared absolute values.
The random operators are uniformly bounded, and the matrix coefficients of their polynomials are measurable functions of the bits.
Continuous approximation followed by bounded pointwise limits for interval indicators therefore gives measurable spectral projections in the weak operator sense and the same trace identity for \([0,s]\), \(\{0\}\) and \((0,s]\).

Each line of cuts below has almost surely a closed edge on both sides of each vertex.
For a fixed vertex and direction the chance of \(l\) consecutive open edges is \(2^{-l}\), and there are only countably many vertices and directions.
This excludes infinite intervals and infinite sides of rectangles almost surely.
The described blocks have disjoint input and output coordinates, allowing zero rows, so squared absolute values and their spectral projections split on the input blocks.
For a given shape and index pattern, sum the diagonal trace at the origin over its possible positions in the block.
Stationarity assigns each such position the same probability for the prescribed lower left corner or starting point translated into place.
Their diagonal traces sum to the full unnormalized block trace.
Nonnegative summation justifies the countable average, including the atom at zero.

### Intervals with prescribed markings

Use [C447, the construction at prescribed distances](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
It gives a torsion-free group \(H\) with elements \(b,v,y'\) such that fixed words on \(b,v^j y'v^{-j}\) realize the markings of \(Q_j\).
This use needs only a recursive presentation.
Indeed the two-generator extensions of \(Q_j\) have uniformly enumerable relations by the displayed HNN presentations there and substitution for the original generators.
List their relations on every pair of sites at distance \(2j+1\), together with the relations implementing the shift.
The normal form argument of C447 gives the embeddings independently of any algorithm for deciding word equality.
Linearizing the fixed substituted words gives
\[
                M_j=D_0+bD_1+v^j y'v^{-j}D_2
\]
of one size \(h\) with fixed integral coefficient matrices.
As in [C448, the interval operator](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables), each new variable is prescribed by a triangular equation with unit pivot.
Thus \(\nu(M_j)=\nu(Y_j)\) and \(b_{M_j}(s)\ge b_{Y_j}(s)\) by the graph of this substitution, whose input norm dominates the original norm.

Over \((U\wr\mathbb Z)\times H\) use the bounded matrix \(T\) of [C448, (6)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) with our regular lamp \(p\).
For bit \(\varepsilon_i\) on the edge from \(i\) to \(i+1\), its two outputs on \(h\)-columns \(\xi,\eta\) are
\[
 \begin{split}
 \varepsilon_i(\xi_{i+1}-v\xi_i)
      +(1-\varepsilon_i)((D_0+bD_1)\xi_i+D_2\eta_i),\\
 \varepsilon_i(\eta_{i+1}-v\eta_i)
      +(1-\varepsilon_i)(\eta_{i+1}-y'\xi_{i+1}).
 \end{split}
\]
A zero bit assigns the first output to the interval on its left and the second to the interval on its right.
On \([i,i+j]\) the propagation equations and the left boundary prescribe
\[
       \xi_{i+l}=v^{l-j}a,\qquad
       \eta_{i+l}=v^l y' v^{-j}a,\qquad 0\le l\le j,
\]
with \(a=\xi_{i+j}\).
Only the right boundary \(M_j a\) remains, also for \(j=0\).
The lift has norm \(\sqrt{2(j+1)}\,\|a\|\).
Consequently the block kernel has dimension \(\nu(M_j)\), and lifting the spectral subspace for \([0,s]\) then subtracting this kernel gives positive mass at least \(b_{M_j}(s)\).
The probability of this interval at a prescribed start is \(2^{-j-2}\).
Apply the trace calculation and (1) to \(T\), embedding the recursively presented torsion-free group into \(U\), to obtain (2).

For a computably enumerable \(E\), use one generator \(g_j\) and impose \(g_j=1\) just when \(j\) enters \(E\).
These groups are trivial or infinite cyclic.
With \(Y=1-g\) the nullities are exactly \(\mathbf1_E(j)\).
The bounded regular matrix \(T\oplus T\) then has nullity \(\sum_{j\in E}2^{-j-1}\).
The free row construction and embedding back into \(U\) give the asserted scalar projection.

### Rectangles for all matrix sizes

Adapt the [array of C461, (4)–(5)](Yin_C_A0461_v1.md#a-single-sample-containing-all-matrix-sizes) to
\[
  U\times\left(
  \big(U^{(\mathbb Z)}\times U^{(\mathbb Z)}
                 \times (U^\ell)^{(\mathbb Z^2)}\big)\rtimes\mathbb Z^2
             \right).
\]
The two shifts translate the respective lamp lines and jointly translate the plane.
This again gives a recursively presented torsion-free group.
Use bits \(c_i,d_j\) on the two lines and \(\ell\) plane bits at \((i,j)\) to choose a uniform letter \(\alpha_{ij}\) from the list, retaining repetitions.
On variables \(u_{ij},v_{ij}\) take the three outputs
\[
       d_j(u_{i,j+1}-u_{ij}),\qquad
       v_{ij}-c_{i-1}v_{i-1,j}-\alpha_{ij}u_{ij},\qquad
       (1-c_i)v_{ij}.
\]
These form a fixed bounded three-by-two matrix over the regular closure, since letter indicators are products of bits and complements.
Zero bits on the lines delimit rectangles.
For width \(n\), height \(m\) and fixed index pattern \(\omega\), number columns and rows starting at one.
Lift \(x=(x_1,\ldots,x_n)\) by setting
\[
        u_{ij}=x_i,\qquad v_{ij}=\sum_{h=1}^i\alpha_{hj}x_h .
\]
The first two equations force precisely these values and the last outputs give \(X_\omega x\) at the right boundary.
For this block the lift is bounded and its image of \(x\) has norm at least \(\|x\|\).
The lift identifies the kernels, so the block has the same nullity as \(X_\omega\) and at least its positive singular mass up to every \(s\), by the same spectral subspace comparison.
At a prescribed corner the two pairs of closed edges and the open interior edges have probability \(2^{-m-n-2}\), and the pattern contributes \(2^{-\ell mn}\) independently.
The trace calculation and (1) after embedding give (3).

For a general integral word matrix, split each entry as a sum of signed words including multiplicities.
For every summand introduce a fresh copy of the input and fresh variables for successive multiplications by letters, including its sign.
Set the sum of the distinct final variables in each row equal to zero.
Each coefficient used is a listed letter.
The equations lift every input by adjoining prescribed variables, leaving just the original output.
The graph again has norm at least the input norm, proving the comparison and equality of nullities for this expansion.
One may pad with zero rows and with a variable forced to zero to ensure positive sizes.
Now (4) follows from (3).
The finiteness equivalences follow by subgroup inclusion and (1), since \(Z\) itself is integral over \(U\).

### Recovering all nullities from one

With the word problem as oracle, \(\nu(F)\) has uniform upper approximations for every integral word matrix \(F\).
Use the traces of \((I-F^*F/M)^l\) with \(M>\|F\|^2\) taken from the formal sum of absolute coefficients.
They decrease to the nullity and are computed by finite word tests.
Given \(\nu(Z)=\nu(A)\), subtract \(\nu(B)\) and all but one term of the right side of (3) by upper approximations.
The omitted tail of the upper sums can be bounded effectively using
\[
                  \sum_{m,n\ge1} n\,2^{-m-n-2},
\]
since there are \(2^{\ell mn}\) patterns per shape.
More explicitly, on a growing finite box use the upper approximations for the other patterns, and outside it use the corresponding geometric tail, keeping the desired pattern inside the box.
Division by its known positive weight gives arbitrarily close lower bounds for the desired nullity.
Together with the upper bounds and the expansion this gives one algorithm for all integral matrices on \(U\).
It may contain fixed words for \(A,B\) in \(U\).
The converse implications follow by specializing to \(Z\).

If \(L(Z)<\infty\), fix an integer \(D>L(Z)\).
Then \(b_Z(s)\le D/|\log s|\) for \(0<s<1\).
In the upper moment approximation just given the excess over \(\nu(Z)\) is at most \(b_Z(s)+k(1-s^2/M)^l\), where \(k\) is the size of \(Z\).
This gives a word-problem computation using the fixed \(D\).
Finally, [C446, part 2](Yin_C_A0446_v1.md#statement) makes the trace of any projection over the complex division closure computable in an oracle deciding the ambient word problem.
This proves the exclusion in the noncomputable case.
The argument supplies no uniform control independent of the word descriptions in (4), and no passage to arbitrary markings in the closure of the recursive ones.

## Current assessment

[Selected decision](#decision-reviewed-universal-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:34 |
| status | open |
| reason | The argument gives a candidate comparison through the full solution system and two applications inside the universal group, pending review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regular expressions, the half projection, interval and rectangle bounds, determinant class and oracle consequences. |
| argument | [Argument](#argument) | Affiliated graph, free rows and halving, random block traces, embeddings and effective estimates. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Matrix closure under relative inverses and graph systems on affiliated columns. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Visible solutions, their dimensions and the trace norm limit. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison and the bounded interval system before Schur realization. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented torsion-free group universal for countably generated recursively presented torsion-free groups. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral detection of failure on the finitely presented torsion-free class. |
| dependency | [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The free row dimension calculation for bounded inputs. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving any bounded scalar nullity at most one half. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Marked embeddings indexed by odd distances and fixed linearization. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The array equations and the effective expansion and subtraction constructions. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Oracle computability of projection traces in the complex division closure. |

### Decision reviewed-universal-tails

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:53 |
| status | proved |
| reason | The graph system retains the lift of the entire small spectral space, including its invisible kernel. A fractional witness supplies the half projection needed to place all the positive tails on the universal group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regular expressions, the half projection, interval and rectangle bounds, determinant class and oracle consequences. |
| argument | [Argument](#argument) | Affiliated graph, free rows and halving, random block traces, embeddings and effective estimates. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Matrix closure under relative inverses and graph systems on affiliated columns. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Visible solutions, their dimensions and the trace norm limit. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison and the bounded interval system before Schur realization. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented torsion-free group universal for countably generated recursively presented torsion-free groups. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral detection of failure on the finitely presented torsion-free class. |
| dependency | [C248](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The free row dimension calculation for bounded inputs. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving any bounded scalar nullity at most one half. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Marked embeddings indexed by odd distances and fixed linearization. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The array equations and the effective expansion and subtraction constructions. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Oracle computability of projection traces in the complex division closure. |
| review | [R1050](../audits/reviews/Yin_R_A1050_v1.md#finding) | Independent inspection of the full statement, all six proof sections, the scope of the oracle and determinant conclusions and ten inputs. |
