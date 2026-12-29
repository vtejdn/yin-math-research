---
author: Yin
---

# A lower bound for the logarithmic determinant in terms of the two nullities

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
The determinant sign, when available, pays for the heights of the kernel and image.
To turn this into a gap for torsion-free groups, I bound a Fourier coefficient of a projection by its height.
The proof tests a contraction by an integral polynomial and successive derivatives on its kernels.
A single space of trajectories suffices for all of the tests.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), meaning
\[
           \mathcal P(A)=\int_{(0,\infty)}\log s\,
                       d\mu_{|A|}(s)\ \ge0
                   \quad\text{for all square matrices over }\mathbb ZG .
\]
Here and below use left convolution, regular probability trace \(\tau\), matrix trace \(\mathrm t\) summed over coordinates and spectral measure in this trace.
Zero singular values are omitted, including for rectangular matrices.
No determinant sign is presumed on torsion-free groups in general.

### The two nullities

Suppose \(G\) is torsion-free and \(A\) is a rectangular matrix over \(\mathbb ZG\).
Delete the zero rows and columns first, calling the result \(A\) again.
Write \(\nu(A)=\mathrm t(\pi_{\ker A})\) and let \(H_r,H_c\) be the largest sums of absolute coefficients in any row and in any column, respectively.
Use one for both bounds in the empty case.
For some absolute \(c>0\),
\[
 \boxed{\quad \mathcal P(A)\ \ge\
 c\left(\frac{\nu(A)}{H_r^2\log(2H_r)}
           +\frac{\nu(A^*)}{H_c^2\log(2H_c)}\right).\quad}            \tag{1}
\]
In particular a matrix of logarithm zero becomes square and invertible in the affiliated algebra after deletion, allowing size zero.
The group-ring invertibility criterion in [C2396](Yin_C_A2396_v1.md#strict-determinant-inequality) uses different hypotheses including a spectral condition.

### Heights and coefficients

For the rest of the statement allow torsion unless specified.
Write \(R\) for the actual star-regular closure of \(\mathbb QG\) in the affiliated algebra.
Use any height \(h\) of [C676, condition 2](Yin_C_A0676_v1.md#statement), on the subspaces given by projections over \(R\).
Write \(h(P)\) for the height of the range of a projection and \(d(P)=\mathrm t(P)\).
For a scalar projection \(P\in R\) and an infinite-order \(g\in G\),
\[
       \boxed{\quad |\tau(Pg)|\le C
              \sqrt{d(P)h(P)\log(2+d(P)/h(P))}.\quad}               \tag{2}
\]
Here and below \(C\) is absolute and the right side is zero at height zero.
One may replace \(d(P)\) by \(\min(d(P),1-d(P))\).
For torsion-free \(G\), the subspaces of height zero in all matrix sizes are exactly the coordinate subspaces.

### A bound for contractions

For any rectangular matrix \(T\) over \(R\), use
\[
       b(T)=\tfrac12\mathrm t\log(I+T^*T),\qquad
       q(T)=h(\operatorname{graph} T)-b(T).
\]
The following estimates hold for compatible matrices over \(R\).
\[
 \begin{split}
  &q(T)\ge0,\quad q(T^*)=q(T),\quad q(A)=0\quad(A\text{ over }\mathbb ZG),\\
  &q(S+T),\ q(ST)\ \le q(S)+q(T) \quad\text{for the respective operations},\\
  &h(\ker T)+h(\operatorname{im}T)\le q(T)+\mathcal P(T),\\
  &q(T^\dagger)\le 2\big(q(T)+\mathcal P(T)\big).                     \tag{3}
 \end{split}
\]
The image uses closure and \(T^\dagger\) is the inverse between the supports extended by zero.
In particular matrices built by iterating sums, products, blocks, adjoints and generalized inverses, starting with integral group-ring matrices and taking inverses only at logarithm zero, have \(q=0\) and \(\mathcal P\ge0\).
Over a torsion-free group, zero logarithm in this construction again implies coordinate kernel and image.

Let \(X\) be a square matrix over \(R\), bounded of norm at most one.
Assume it has no root of unity as an eigenvalue.
If \(V\) is any \(X\)-invariant subspace defined by a projection over \(R\), put \(d=\mathrm t(P_V)\).
For every sufficiently large integer \(L\) with an absolute lower threshold,
\[
  |\mathrm t(XP_V)|\le
        \frac{h(V)}{L}+C\left(\frac{d\log L}{L}+L q(X)\right).       \tag{4}
\]
In particular \(q(X)=0\) forces this trace to vanish.
All positive moments on \(V\) then vanish as well, by applying (4) to the powers.

## Argument

### Adding a graph to a system

Use [C837](Yin_C_A0837_v1.md#the-algebraic-operations) for operations on subspaces by their modules of affiliated columns.
All graphs and kernel and image projections here for rational operations are over \(R\).
Both singular logarithms of matrices over \(R\) are finite by [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
Use [C675](Yin_C_A0675_v1.md#maps-between-subspaces) for additive logarithms of isomorphisms between subspaces and triangular matrices with isomorphisms on the diagonal.
Call these logarithms \(\ell\).
Use the height inequality for integral observations \(B\) from a subspace \(W\),
\[
         h(\ker B|_W)+h(BW)\le h(W)+\mathcal P(BP_W),                \tag{5}
\]
as well as submodularity, complement symmetry and signed coordinate invariance from C676.

For \(\Gamma=\operatorname{graph}T\) the projection to the input coordinates has logarithm \(-b(T)\) by the Gram matrix of its inverse.
Thus (5) gives \(q(T)\ge0\), with equality for integral \(T\) by using also the inverse map in (5).
The orthogonal complement of \(\Gamma\) is the graph of \(-T^*\) with blocks interchanged, and \(b(T^*)=b(T)\) by polar decomposition.
This proves adjoint invariance.

Here is a rule for adjoining one computation to the variables \(x\) of any \(W\).
Take an integral matrix \(B\) with the output size equal to the input size of \(T\), and add the coordinates \(Bx,TBx\).
Write
\[
           Jx=(x,Bx,TBx),\qquad
           \Psi:W\oplus\Gamma\longrightarrow H,\quad
                       (x,(y,z))\longmapsto y-Bx ,
\]
where \(H\) is the full input space of \(T\).
The map \((\operatorname{pr}_W,\Psi)\) onto \(W\oplus H\) is triangular with logarithm \(-b(T)\).
On splitting the source into \(\ker\Psi=JW\) and its orthogonal complement this same logarithm is \(-\ell(J)+\mathcal P(\Psi)\).
Indeed the first block is \(J^{-1}\), and \(\Psi\) on the other summand is an isomorphism onto \(H\).
Here \(\mathcal P(\Psi)\) is for the indicated restriction.
Applying (5) to \(\Psi\) gives
\[
                     h(JW)\le h(W)+q(T)+\ell(J).                     \tag{6}
\]
In particular one can append or discard coordinates by integral maps which are injective on the current subspace, adding only their logarithms by (5).
The logarithms telescope to the logarithm of the resulting embedding of the original variables.

Starting with the full input space, compute both summands on it or compute the factors in order by (6).
Retain only the input and final output, an injective integral observation on the augmented subspace.
The final embedding has logarithm \(b(S+T)\) or \(b(ST)\).
This proves the two subadditivity estimates.
The same reasoning allows blocks by integral selections and additions.

To check the last two estimates of (3), write \(K=\ker T,\ I_T=\operatorname{im}T\) and apply (5) to the output projection on \(\Gamma\).
Its kernel is \(K\) padded by zero.
Its logarithm omitting zero is \(\mathcal P(T)-b(T)\), since the singular values on the support change from \(s\) to \(s/\sqrt{1+s^2}\).
For the generalized inverse intersect \(\Gamma\) with the condition that the input be in \(K^\perp\), swap coordinates and adjoin \(I_T^\perp\) in the new input with zero output.
By submodularity and complement symmetry the resulting height is at most \(h(\Gamma)+h(K)+h(I_T)\).
The reciprocal singular law gives \(b(T^\dagger)=b(T)-\mathcal P(T)\).
These facts give (3), including the iteration assertion concerning \(q,\mathcal P\).
In particular \(q(P)\le2h(P)\) for any rational regular projection \(P\).
Indeed an integral map \((v,w)\mapsto(v+w,v)\) from its range and orthogonal complement in separate coordinates to its graph has logarithm \(b(P)\).

### Algebraic eigenvalues of a contraction

We need the bound
\[
       \sup_{a\ge1}\nu((X-\lambda I)^a)\le q(X)/\log 2               \tag{7}
\]
for every nonzero algebraic \(\lambda\), under the hypotheses of (4).
We give the details to keep the bound independent of the degree and the length of a Jordan chain.

For a subspace \(D\) over \(R\), let
\[
        W_n(D)=\{(x,Xx,\ldots,X^nx):x\in D\}.
\]
Applying (6) at each step and dropping the duplicated coordinate gives
\[
          h(W_n(D))\le h(D)+n q(X)+\tfrac12 d(D)\log(n+1).           \tag{8}
\]
Indeed \(d(D)=\mathrm t(P_D)\) and the Gram matrix of the full trajectory embedding on \(D\) lies between the identity and \(n+1\) times the identity since \(X\) is contractive.

Let \(p\) be the primitive irreducible polynomial of \(\lambda\), of degree \(l\) with positive leading coefficient \(a_0\).
Suppose the left side in (7) is positive.
All conjugates have the same nullities for every power by [C476, part 2](Yin_C_A0476_v1.md#statement).
For clarity, the graph of \(X\) is a coordinate image of the solution space of a rational group-ring system by C837.
Impose this system for successive inputs and set each next input to the output minus \(\lambda\) times the input, with last result zero.
The first-input dimension is a difference of two ordinary group-ring nullities by C837.
Only \(\lambda\) changes with the embedding.
This avoids any assumption about conjugating orthogonal projections under a field embedding.

All roots thus have modulus at most one.
We use Kronecker's unit disk argument, as in [Damianou, proof of Theorem 1, pp. 1–2](../literature/pdf/Dam01--arxiv-v1.pdf#page=1).
If \(a_0=1\), the nonzero integer constant coefficient forces every modulus to be one.
The monic polynomials on the lists of \(k\)-th powers of the roots then have bounded integer coefficients, by symmetry and the modulus bound.
Their finitely many possibilities imply that \(\lambda\) has only finitely many powers, contrary to the hypothesis.
So \(a_0\ge2\).

For fixed \(a\ge1\) set \(D=\ker p(X)^a\).
The lower bound for trajectories [at the end of the rational graph argument in C2294](Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) gives
\[
               \liminf_{n\to\infty} n^{-1}h(W_n(D))
                           \ge d(D)\,\frac{\log a_0}{l}.
\]
This is its estimate after (7) for a single irreducible polynomial and fixed power, since the absolute height has no positive archimedean terms here.
The relatively prime factors over \(\mathbb C\) split the kernel on affiliated columns, so \(d(D)=l\,\nu((X-\lambda I)^a)\).
Combining with (8) and then taking the supremum proves (7).

### An integral polynomial on the disk

For a large integer \(L\) put \(N=\lceil L^2/\log L\rceil\).
Given \(\sigma\in\{1,-1\}\), there is an integral polynomial \(f\) of degree \(m\le N\) with \(f(0)\ne0\) such that
\[
           |f(z)|\le \exp\big(\sigma L\operatorname{Re}z+C\log L\big)
                                          \qquad(|z|=1).             \tag{9}
\]
Here and below constants \(C\) may increase by absolute factors.
Use the [weighted polynomial estimate of C711](Yin_C_A0711_v1.md#a-volume-estimate) in real coefficients, with its weight \(w(z)=\exp(-\sigma L z)\) and the present degree.
We recall the calculation because the ratio of \(N\) to \(L^2\) is used in the bound.

Map coefficient vectors of length \(N+1\) to all coefficients of \(wf\) by \(B\), with first \(N+1\) rows \(B_0\).
The latter is triangular of determinant one.
Multiplication on the circle gives \(\|B\|,\|B_0^{-1}\|\le e^L\), the inverse using the truncated reciprocal.
In \(B B_0^{-1}\) the first block is the identity, the next \(20L\) rows have norm at most \(e^{2L}\), and the rest have norm at most \(e^{-9L}\).
Indeed only powers of order greater than \(20L\) in \(w\) contribute to that tail, whose coefficient sum in absolute value is at most \(e^{-10L}\) by the factorial bound in C711.
It follows by the Gram matrix estimate there that
\[
       \log\det(B^*B)\le (N+1)\log(1+e^{-18L})
                              +20L\log(1+e^{4L})=O(L^2).
\]
Thus the lattice on applying \((B^*B)^{1/2}\) to the integer vectors has covolume to the power \(1/(N+1)\) at most \(L^C\).
A cube of side twice this root of the covolume contains two distinct points equivalent modulo the lattice by integration over a fundamental region.
Their difference gives a nonzero integral polynomial with \(\|wf\|_2\le L^C\).
The first \(N+1+20L\) coefficients have absolute sum at most \(\sqrt{N+1+20L}\|wf\|_2\).
The rest have sum at most \(e^{-10L}\sqrt{N+1}\|f\|_2\), and \(\|f\|_2\le e^L\|wf\|_2\).
This gives (9), after removing any initial power of \(z\).

Use the integral polynomials \(f_j(z)=[v^j]f(z+v)\), for \(0\le j\le m\).
For every contraction \(X\),
\[
         \big\|f_j(X)e^{-\sigma L X}\big\|
                        \le (N+1)L^C N^j .                            \tag{10}
\]
In fact (9) holds inside the disk by the maximum principle applied to \(wf\).
For \(1\le |z|\le1+2/N\) apply the same bound to the reversed polynomial \(z^m f(1/z)\) at \(1/z\), since its circle modulus agrees with that of \(f\) by real coefficients.
The extra factors \(|z|^m\) and \(\exp(\sigma L\operatorname{Re}(1/z-z))\) are absolutely bounded in this annulus.
On \(|z|\le1+1/N\) extract the \(j\)-th coefficient in \(v\) using \(|v|=1/N\).
The change of exponential weight costs at most \(e^{L/N}\), giving \(|f_j(z)w(z)|\le L^C N^j\).
Cauchy's bound for the coefficients in \(z\) and the geometric sum at radius \(1+1/N\) give (10) directly.

### Testing successive kernels

Put \(V_0=V\) and
\[
       V_{j+1}=V_j\cap\ker f_j(X),\qquad D_j=V_j\ominus V_{j+1}
                             \qquad(0\le j\le m).
\]
All \(V_j\) are invariant under \(X\), and \(V_{m+1}=0\) since \(f_m\) is a nonzero constant.
We have
\[
       \sum_{j=0}^m j\,d(D_j)=\sum_{j=1}^m d(V_j)
                          \le N q(X)/\log 2.                          \tag{11}
\]
Indeed the common kernel before test \(j\) is contained in the kernel of the greatest common divisor of \(f_0,\ldots,f_{j-1}\) evaluated at \(X\), by the polynomial Bezout identity.
A root of \(f\) of multiplicity \(a\) remains only for \(j\le a\), by Taylor expansion.
All roots are algebraic and nonzero.
Splitting into relatively prime powers and applying (7) for each root bounds the sum by the total multiplicity times \(q(X)/\log 2\).

Use the integral row of coefficients of \(f_j\), padded to \(N+1\) blocks, on \(W_N(V_j)\).
Its kernel there is \(W_N(V_{j+1})\).
The logarithm omitting zero is at most \(\mathcal P(f_j(X)P_{V_j})\).
Indeed the row restriction is \(f_j(X)P_{V_j}\) composed with the first-coordinate contraction from this trajectory space onto \(V_j\).
This preserves rank and can only decrease each upper singular count by the preimage argument.
Apply (5) and sum over all tests to obtain
\[
             -h(W_N(V))\le\sum_{j=0}^m
                                    \mathcal P(f_j(X)P_{V_j}).         \tag{12}
\]
In particular the height cost of the trajectory occurs only once.

Let \(X_j=P_{D_j}X|_{D_j}\).
On \(V_j\) the map \(f_j(X)\) kills \(V_{j+1}\), which is invariant under the exponential of \(X\).
Thus on \(D_j\)
\[
     f_j(X)e^{-\sigma L X}|_{D_j}
                          =(f_j(X)|_{D_j})\,e^{-\sigma L X_j}.
\]
The rightmost exponential comes from the quotient \(V_j/V_{j+1}\).
The restriction of \(f_j(X)\) to \(D_j\) is injective with the same image as on \(V_j\).
By multiplicativity and (10),
\[
       \mathcal P(f_j(X)P_{V_j})
          \le \sigma L\operatorname{Re}\mathrm t(XP_{D_j})
                     + C(1+j)\log L\,d(D_j).                          \tag{13}
\]
Here the logarithm of \(e^Y\) for a bounded operator \(Y\) on a corner is \(\operatorname{Re}\mathrm t(Y)\).
Indeed use [multiplicativity on the corner as in C675](Yin_C_A0675_v1.md#maps-between-subspaces) on the \(k\)-th power of \(e^{Y/k}\), then use \(\tfrac12\log((e^{Y/k})^*e^{Y/k})=(Y^*+Y)/(2k)+O(k^{-2})\) in norm.
All trace factors use the original summed trace.

The trace of \(XP_V\) is real since the rational regular closure is fixed by entrywise conjugation in the group basis, which preserves the defining arithmetic and relative inverses.
Choose \(\sigma\) to make its signed value nonpositive.
Sum (13), use (11), (12) and (8), and use \(N\log L=O(L^2)\).
This proves (4).
The same hypotheses hold for a positive power, since a root of unity for the power would give a kernel for one of the corresponding linear factors of \(X\).

### From trace to nullity

Apply (4) to \(X=Pg\) and \(V=\operatorname{im}P\).
A vector with eigenvalue of modulus one would have \(\|Pgx\|=\|gx\|\), hence \(gx=Pgx\), impossible by the circle law of \(g\).
Also \(q(X)\le2h(P)\) by (3) and the graph bound on projections, and \(\mathrm t(XP)=\tau(Pg)\).
At height zero let \(L\) go to infinity.
For \(d(P)>0\) and sufficiently small \(v=h(P)/d(P)>0\) choose
\[
                    L=\left\lceil\sqrt{\log(2+1/v)/v}\right\rceil .
\]
This gives (2) since \(\log L=O(\log(2+1/v))\).
For \(v\) bounded below use the trivial bound \(d(P)\).
The complementary projection has the same height and opposite trace pairing.

Now assume \(G\) torsion-free.
For any subspace \(W\) in \(k\) coordinates as above, let \(W_i\) be its part with the first \(i-1\) entries zero, so \(W_1=W,\ W_{k+1}=0\).
Let \(P_i\) be the scalar projection onto the closed image of coordinate \(i\) on \(W_i\).
Write \(d_i=d(P_i)\), \(h_i=h(P_i)\) and let \(a_i\) be minus the logarithm of this coordinate map omitting zero.
All \(a_i\ge0\) by contractivity.
Dimension and (5) give
\[
            \sum_i d_i=d(W),\qquad \sum_i(h_i+a_i)\le h(W).          \tag{14}
\]
If \(h(W)=0\), (2) makes each \(P_i\) scalar by Fourier uniqueness, hence zero or one.
Since \(a_i=0\) the coordinate map on \(W_i\ominus W_{i+1}\) is isometric, as the logarithm of its absolute value is nonpositive with zero integral.
Thus this difference lies entirely in coordinate \(i\).
This proves the coordinate characterization, with the converse by additivity.

For (1) take \(W=\ker A\).
Let \(J_i\) be the isometric inclusion into coordinate \(i\), and \(U_i\) the polar partial isometry of the coordinate map on \(W_i\), extended by zero.
Its initial space is \(W_i\ominus W_{i+1}\) and final projection \(P_i\).
With the Hilbert norm from the summed trace,
\[
                 \|J_iP_i-U_i^*\|_2^2\le 2a_i.
\]
Indeed the two squared norms are \(d_i\), and the cross trace is the trace of the absolute value of the coordinate map.
Use \(1-s\le-\log s\) on its positive spectrum.

Choose a row \(B\) of \(A\) whose entry \(b_i\) in column \(i\) is nonzero.
Since \(BU_i^*=0\), we have
\[
                 \|b_i P_i\|_2\le H_r\sqrt{2a_i}.
\]
Take any nonzero coefficient at \(x\) in \(b_i\).
Pair \(b_i P_i\) with \(xP_i\) in trace inner product.
The term at \(x\) has absolute value at least \(d_i\), and all other terms use infinite-order elements in (2).
It follows that
\[
           d_i\le H_r\sqrt{2a_i d_i}
                       +C H_r\sqrt{d_i h_i\log(2+d_i/h_i)}.           \tag{15}
\]
For \(d_i>0\) this implies \(a_i+h_i\ge c d_i/(H_r^2\log(2H_r))\).
Indeed if the first term is at least half the left side, use its square.
Otherwise \(z=h_i/d_i\) has \(z\log(2+1/z)\ge1/(4C^2 H_r^2)\).
The function is increasing on \(z>0\) and at \(z=c/(H_r^2\log(2H_r))\) its value is bounded by \(C'c(1+|\log c|)/H_r^2\) for \(0<c<1,\ H_r\ge1\).
Take \(c\) sufficiently small.

Sum using (14) and apply the same proof to \(A^*\), with \(H_c\) in place of \(H_r\).
Since \(h(\ker A^*)=h(\operatorname{im}A)\), (3) for the integral matrix \(A\) gives (1).
Deleting zero coordinates has not changed its positive singular law.
If both nullities vanish, equality of the support dimensions makes the matrix square and the inverse between the supports is its affiliated inverse.

## Current assessment

[Selected decision](#decision-reviewed-two-nullities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:08 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two nullities, heights of subspaces, graph estimates, trace bound and their consequences. |
| argument | [Argument](#argument) | Adding graphs, algebraic multiplicities, integral polynomial and successive kernel tests, coordinate estimates. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence and properties of heights, in particular condition 2 and submodularity. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Subspaces, arithmetic on affiliated columns, rational systems and rank differences. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness of both singular logarithms. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Multiplicativity on corners and isomorphisms of subspaces, triangular additivity. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 2 for algebraic embeddings of ordinary group-ring systems. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Lower trajectory estimate following (7) for a fixed irreducible polynomial and power. |
| dependency | [C711](Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Weighted polynomial volume and lattice argument with a changed degree, detailed here. |
| support | [C2396](Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Comparison to the integral inverse conclusion under a spectral assumption in sofic groups. |

### Decision reviewed-two-nullities

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:13 |
| status | proved |
| reason | The common trajectory bounds the cost of the derivative tests and the leading coefficient of each noncyclotomic eigenvalue bounds its generalized multiplicity. Applying the contraction estimate to a projection times a translation gives (2). The coordinate losses add on both sides of the matrix. R2373 verifies the whole proof and the added attribution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two nullities, heights of subspaces, graph estimates, trace bound and their consequences. |
| argument | [Argument](#argument) | Adding graphs, algebraic multiplicities, integral polynomial and successive kernel tests, coordinate estimates. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence and properties of heights, in particular condition 2 and submodularity. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Subspaces, arithmetic on affiliated columns, rational systems and rank differences. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness of both singular logarithms. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Multiplicativity on corners and isomorphisms of subspaces, triangular additivity. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 2 for algebraic embeddings of ordinary group-ring systems. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Lower trajectory estimate following (7) for a fixed irreducible polynomial and power. |
| dependency | [C711](Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Weighted polynomial volume and lattice argument with a changed degree, detailed here. |
| support | [C2396](Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Comparison to the integral inverse conclusion under a spectral assumption in sofic groups. |
| support | [Dam01](../literature/pdf/Dam01--arxiv-v1.pdf#page=1) | Attribution for the Kronecker argument proved here. I checked the proof of Theorem 1 on pp. 1–2 and R2373 verified this addition. |
| review | [R2373](../audits/reviews/Yin_R_A2373_v1.md#finding) | Independent inspection of (1)–(4) and all their consequences, including the input interfaces and attribution for the unit disk argument. |
