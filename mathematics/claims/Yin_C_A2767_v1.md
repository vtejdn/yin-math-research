---
author: Yin
---

# Comparing regular dyadic losses with finite Gram determinants

On [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) we tested a possible estimate of the full logarithmic loss in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The proposed comparison uses changes of ordinary Gram determinants on disjoint intervals of the same regularization parameter.
It fails even if the intervals can overlap a bounded number of times, the indices can be reordered and the tested columns can depend on the occurrence.
We quantify the required support per independent column.
The obstruction concerns determinants formed after restricting the row variables.

## Statement

### Two measurements of a single pencil

Use left convolution over a discrete group \(H\), group probability trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
Let \(L=[T\ \ E]\) have \(m\ge1\) rows and \(m+1\) columns over \(\mathbb ZH\), with \(T\) square injective, \(Z=LL^*\ge\delta I\) for some \(\delta>0\), and \(\|L\|_{\ell^1}\le K\) for an integer \(K\ge1\).
Use the total absolute coefficient sum and write
\[
 D=1-E^*Z^{-1}E,\qquad M(c)=Z+cTT^*,\qquad
 f_j(t)=\log\frac{2(1+2^jt)}{1+2^{j+1}t},\qquad j\ge0.
\]
The regular loss over one interval of the pencil in [L169, Proposition 1](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) is
\[
 b_j=m\log 2+\mathrm t\log M(2^j)-\mathrm t\log M(2^{j+1})
     =\tau f_j(D)+(m-1)f_j(1).                                      \tag{1}
\]
The positive contraction \(D\) is the last diagonal of the kernel projection of \(L\) and is injective.
Telescoping and monotone convergence give
\[
 \sum_{j\ge0}b_j=\tau\log(1+D^{-1})+(m-1)\log 2                         \tag{2}
\]
in the extended reals.
The first term lies between \(-\tau\log D\) and \(-\tau\log D+\log 2\).

For any such system write \(V\) for a block of \(r>0\) integral columns of height \(m\), independent as coefficient vectors.
Let \(F\) be the union of their group supports.
Set
\[
 X_V=[V^*TT^*V]_e,\quad Z_V=[V^*ZV]_e,\quad
 Q_{V,j}=Z_V+2^j X_V,\qquad
 b_{V,j}=\log\frac{\det(2Q_{V,j})}{\det Q_{V,j+1}}.                    \tag{3}
\]
The coefficient at \(e\) gives the ordinary Gram matrix of columns on the actual group.
In particular \(Q_{V,j}\) uses \(L^*V\) and \(2^j\) copies of \(T^*V\).
With \(t_i\) the generalized eigenvalues of \(X_V\) relative to \(Z_V\), one has \(0<t_i\le1\) and \(b_{V,j}=\sum_i f_j(t_i)\).
For any nonempty finite collection of blocks at index \(j\) use the normalized sum and the support ratio
\[
            a_j=m\frac{\sum_V b_{V,j}}{\sum_V r_V},\qquad
            \rho_j=\frac{\sum_V|F_V|}{\sum_V r_V}.                    \tag{4}
\]
No relation between the blocks is needed.

### Two changes of equations

Fix any integer modulus \(q\ge2\).
Every input has the following two transformations on free products of \(H\) with finitely generated free groups.
They preserve torsion-freeness if present and satisfy the same hypotheses with their own sizes, coefficient bounds and gaps.

1. For a prescribed real \(s\ge1\) there is a system \(L'=P^* L\) of the same size, with \(P\) an invertible scalar in the group von Neumann algebra acting on each row.
   The scalar \(P\) has integral coefficients, augmentation one and \(P\equiv1\bmod q\).
   The coefficient sum of \(L'\) is bounded in terms of \(m,K,q,s\), and \(L'L'^*\ge\delta I\).
   Its **whole kernel projection** is unchanged, so \(b'_j=b_j\) for every \(j\).
   For every block and every collection over the enlarged group,
   \[
        \sum_i(t'_i)^{-s}\le C_s|F|,\qquad
                 a'_j\le m\,2^{-j}(C_s\rho_j)^{1/s},                 \tag{5}
   \]
   where \(C_s=m(1+2(1+6\sqrt2 K^m)^{2s})\).
2. On \(H*\mathbb F(a,b)\) take
   \[
           P=1+q(a-b),\qquad
           \widehat T=\begin{pmatrix}T&E\\0&P^*\end{pmatrix},
               \qquad \widehat E=e_{m+1},\qquad
               \widehat L=[\widehat T\ \ \widehat E].
   \]
   This one system satisfies (5) with hats for **every** \(s\ge1\), replacing \(m\) in (4) and the multiplier in (5) by \(m+1\), with finite constants now allowed to depend on \(L,q,s\).
   Put \(R=1+2q,\ Y=P^*DP\).
   Then
   \[
      \widehat D=\frac{Y}{1+Y},\qquad
      \widehat b_j\ge\tau f_j(R^2 D)+m f_j(1),\qquad
      \sum_{j\ge0}|\widehat b_j-b_j|
                  \le\log\!\big(4 R^6(1+R^2)\big).                   \tag{6}
   \]
   This holds even if the two regular series diverge.

Consequently either change permits testing the individual and uniform lower bounds over torsion-free groups using just the transformed systems and the regular sum in (2).
For uniform bounds the gap is allowed to vary.
The second test allows all the finite inverse moments simultaneously.

### An obstruction on a torsion-free group

Start with the wreath input of [C2170 v2](Yin_C_A2170_v2.md#statement),
\[
            H=\mathbb Z\wr\mathbb Z,\qquad L=[1-(1-x_0)U\ \ 1]
\]
with shift \(U\) and lamp \(x_0\).
For both transformations the regular loss is at least \(c/(1+j)^2\) for a constant \(c>0\).
For the first transformation allow \(\rho_l\le C\,2^{\gamma l}\) with any prescribed \(\gamma\ge0\), choosing \(s>\gamma\) with \(s\ge1\).
For the second allow
\[
                              \rho_l\le C\exp(\eta l^3)               \tag{7}
\]
for some fixed \(\eta>0\) depending on the transformed system.
Here \(C\) is any finite positive constant.
In either case there is no estimate on that transformed system of the form
\[
                       b_j^{\rm new}
                         \le K_1\sum_{l\in I_j} a_l^{\rm new}          \tag{8}
\]
for all large \(j\), with \(K_1<\infty\) and sets of nonnegative indices \(I_j\) of bounded overlap.
The collections in (4) may be chosen separately for every occurrence of \(l\) subject to the same indicated bound.
This includes the complete signed difference of prime contributions in (3).
It does not cover separate redistribution of individual prime terms or the compression of an inverse computed before restricting the variables.

## Argument

### Regular and finite losses

Since \(Z\) is invertible, \(I-L^*Z^{-1}L\) is the projection onto \(\ker L\).
Writing \(W=Z^{-1/2}E\), the congruence by \(Z^{1/2}\) in \(M(c)=Z^{1/2}(I+c(I-WW^*))Z^{1/2}\) contributes the same \(\mathrm t\log Z\) at both endpoints by determinant multiplicativity as in [C513](Yin_C_A0513_v1.md#argument).
The traces of positive powers of \(WW^*\) and \(W^*W\) agree by cyclicity, so continuous functional calculus gives the stated correction at \(1\).
Here \(T^*\) is injective by polar decomposition and equality of the two support traces, hence so is \(I-WW^*=Z^{-1/2}TT^*Z^{-1/2}\).
The eigenspaces of \(WW^*\) and \(W^*W\) at \(1\) correspond under \(W^*\) and \(W\), giving injectivity of \(D\).
For \(t\ge0\),
\[
       \frac1{2(1+2^jt)}\le f_j(t)\le\frac1{1+2^jt},\qquad
       \sum_{j=0}^N f_j(t)=\log(1+t)-\log(t+2^{-N-1}).                \tag{9}
\]
Indeed \(f_j(t)=-\log(1-1/(2+2^{j+1}t))\).
Use monotone convergence to obtain (2).

The Grams \(X_V,Z_V\) are positive definite by injectivity and independence, with \(X_V\le Z_V\).
Diagonalizing \(Z_V^{-1/2}X_V Z_V^{-1/2}\) proves the stated formula in terms of \(t_i\).
For an integral positive definite matrix \(Q\), its logarithmic determinant is \(\sum_p\log p\sum_{a\ge1}\ell_{p,a}(Q)\) with [the rank losses of C1203](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes), since each Smith factor contributes once for each prime power dividing it.
Thus (3) uses the complete signed difference of these finite sums.
Moreover \(b_{V,j}\ge r/(2(1+2^j))\) by (9).
For a full coordinate window \(V=(e_i g)_{1\le i\le m,\,g\in F}\), the translates give \(VV^*=|F|I\) in the group ring.
The sum over any disjoint intervals is at most
\[
 \sum_{j\ge0}b_{V,j}=\log\frac{\det(Z_V+X_V)}{\det X_V}
             \le m|F|\log(2K^2),
\]
because \(\det X_V\) is a positive integer and the coordinate inclusion is isometric.
This supplies a finite total cost per site.

### A prescribed inverse moment with unchanged projection

To construct \(P\), set \(C=1+6\sqrt2 K^m\) and take \(d\) the square of an even integer with \(d>8C^{2s}\).
Use the least such \(d\).
Let \(G=H*\mathbb F(a_1,\ldots,a_d)\).
For torsion-free \(H\) this group is torsion-free since a cyclically reduced word of free product length at least two has powers of unbounded length and both factors are torsion-free.
Choose signs with \(\sum_i\epsilon_i=3\sqrt d\), possible by parity and size, and take
\[
             P=1+3q\sqrt d-q\sum_{i=1}^d\epsilon_i a_i.
\]
The norm of the signed sum is at most \(2\sqrt d\).
For each \(i\) split the input according to whether its reduced word begins with \(a_i^{-1}\).
The first parts belong to mutually orthogonal input spaces, so the sum of their translated norms is at most \(\sqrt d\) times the input norm.
The other parts have mutually orthogonal translated ranges, among the words beginning with \(a_i\), giving the same bound on the norm of their translated sum.
Consequently \(P\) is invertible by a geometric series, \(\|P^{-1}\|\le(1+q\sqrt d)^{-1}\), and \(\|P\|\le6q\sqrt d\).
Passing from \(H\) to \(G\) preserves the regular laws of the original matrices by decomposition into right cosets.
On this space \(P^*ZP\ge\delta P^*P\ge\delta I\), \(\ker(P^*L)=\ker L\), and \(P^*T\) stays injective.
The signs give the stated augmentation, all nonconstant coefficients are multiples of \(q\), and \(\|L'\|_{\ell^1}\le (1+3q\sqrt d+qd)K\).
Thus (1) gives equality of the losses for \(M'(c)=P^*M(c)P\) and \(M(c)\).

Write \(B=T^*P\), \(R=6q\sqrt d K\), and \(A=\sqrt2 K^{m-1}/(q\sqrt d)\), so that
\(\|B\|\le\|L^*P\|\le R\) and \(1+RA=C\).
At a single site \(g\) the map \(v\mapsto T^*(v\delta_g)\) has least singular value at least \(K^{1-m}\).
Its ordinary Gram matrix is integral and positive definite by injectivity, with determinant at least one and all eigenvalues at most \(K^2\).

For a finite nonempty set \(S\subset G\), join each site \(g\in S\) to the \(d+1\) right cosets
\[
                      Hg,\ Ha_1g,\ldots,Ha_dg .
\]
This bipartite graph is a forest.
Indeed, contract each edge from \(g\) to \(Hg\).
In the resulting graph the edge labelled \((i,g)\) runs from \(Hg\) to \(Ha_i g\).
Along a closed path each step multiplies a representative on the left first by an element of \(H\) and then by \(a_i^{\pm1}\).
For the product to lie in \(H\), free product reduction must start with cancellation of consecutive inverse free letters separated by the identity of \(H\).
This retraces the very same edge, excluding a reduced cycle.
The contracted edges themselves form disjoint stars, so a cycle before contraction would give a closed trail of distinct remaining edges.

For \(N=|S|\) and \(p\) components, there are \(dN+p\) coset vertices, counting just those incident to \(S\).
Hence the sum of the degrees of the cosets of degree at least two is at most \(2(N-p)\), since each such degree is at most twice its excess over one.
Delete the sites incident to at least \(d/2\) leaf cosets and call the remaining set \(S'\).
Then \(|S'|\le 4N/d\).
For \(y\) supported on \(S\), each leaf coset of a deleted site \(g\) receives in \(By\) just one term, a multiple of \(T^*(y(g)\delta_h)\) with \(h=g\) or \(a_i g\) and coefficient of modulus at least \(q\).
These output cosets are disjoint, giving \(\|By\|^2\ge(d/2)q^2 K^{2-2m}\sum_{g\in S\setminus S'}\|y(g)\|^2\).
Writing \(\chi\) for coordinate restriction extended by zero and using the triangle inequality for \(By-B\chi_{S\setminus S'}y\), we obtain
\[
       \|\chi_{S\setminus S'}y\|\le A\|By\|,\qquad
       \|B\chi_{S'}y\|\le C\|By\|.                                    \tag{10}
\]

Iterate with \(F_0=F\) and \(F_{n+1}=F_n'\), keeping the empty set empty.
For \(y\) supported in \(F\) and vanishing on \(F_n\), \(n\ge1\), (10) gives
\[
 \|y\|\le A\sum_{i=0}^{n-1} C^i\|By\|\le C^n R^{-1}\|By\|.
\]
It follows that \(\|By\|^2/\|L^*Py\|^2\ge C^{-2n}\) for nonzero such \(y\).
Inside the span of \(V\), vanishing on \(F_n\) imposes at most \(m|F_n|\) linear conditions.
The generalized eigenvalues \(t'_i\) in (3) for \(L'\) therefore satisfy
\[
 \#\{i:t'_i<C^{-2n}\}\le m|F|(4/d)^n\qquad(n\ge0),
\]
by intersecting the strict lower spectral subspace with these conditions, with \(n=0\) immediate.
Summing on successive intervals gives
\[
     \sum_i(t'_i)^{-s}
       \le r + m|F|\sum_{n\ge0} C^{2s(n+1)}(4/d)^n
       \le m(1+2C^{2s})|F|.
\]
Apply (9) and the power mean inequality to the entire list of generalized eigenvalues from all the blocks.
This proves (5).

### One change for all exponents

Now use the second transformation and the new meanings of \(P,R\) in (6).
As in [C2764](Yin_C_A2764_v1.md#regular-logarithms-and-finite-inverse-moments), \(P\) is injective with \(0\le\mathcal P(P)\le\log R\) by [C513 (2)](Yin_C_A0513_v1.md#argument) at height one for both free letters.
The matrix \(\widehat T\) is injective by triangularity since \(P^*\) is also injective.
We have \(\|\widehat L\|_{\ell^1}\le K+R+1\) and
\[
           \widehat L^*(x,y)=(L^* x+e_{m+1}P y,\ y).
\]
Its norm controls \(\|y\|\) and then \(\sqrt\delta\|x\|\le\|L^*x\|\), by the triangle inequality and \(\|P\|\le R\).
This gives a positive output gap.

Let \(B=(I-L^*Z^{-1}L)e_{m+1}\) over \(H\).
Then \(B^*B=D\).
For fixed \(y\) the minimum in \(x\) of \(\|\widehat L^*(x,y)\|^2\) is
\(\|BP y\|^2+\|y\|^2\), by orthogonal projection off the closed range of \(L^*\).
The corresponding Schur complement of \(\widehat L\widehat L^*\) is \(1+Y\), hence its last inverse diagonal is \((1+Y)^{-1}\) by block elimination.
This proves the formula for \(\widehat D\).

The trace of \(f_j\) decreases under positive operator order, since
\[
                  f_j(t)=\int_{2^{-j-1}}^{2^{-j}}\frac{du}{t+u}
\]
and inversion reverses positive definite order.
Use \(\widehat D\le Y\) and the identical tracial laws of \(Y\) and \(D^{1/2}P P^*D^{1/2}\le R^2 D\) by polar decomposition.
This proves the lower estimate of (6).
By (9) and scalar comparison at \(D\) the sum of the negative parts of \(\widehat b_j-b_j\) is at most \(2\log R\).
Indeed the difference between the partial sums of \(f_j(t)\) and \(f_j(R^2t)\) is at most \(2\log R\), uniformly in \(t\ge0\).

For every \(\epsilon>0\),
\[
 \begin{split}
 \tau\log(\widehat D+\epsilon)
   &\ge\tau\log(Y+\epsilon)-\log(1+R^2)\\
   &\ge\tau\log(D+\epsilon/R^2)+2\mathcal P(P)-\log(1+R^2)\\
   &\ge\tau\log(D+\epsilon)-2\log R-\log(1+R^2).
 \end{split}
\]
Use \(\widehat D\ge Y/(1+R^2)\), \(Y+\epsilon\ge P^*(D+\epsilon/R^2)P\), logarithm order and multiplicativity.
Order for a possibly ungapped positive operator follows by adding a positive scalar and taking monotone limits of the tracial logarithms.
Thus (9) bounds each signed partial sum of \(\widehat b_j-b_j\) above by \(2\log2+2\log R+\log(1+R^2)\), using at most \(\log2\) for the change in the initial term and \(\log2\) for the extra row.
Adding twice the negative part bound proves (6).

In a block of row variables for the new system take the subspace for generalized eigenvalues strictly below \(0<u\le1/2\).
Every nonzero \((x,y)\) there satisfies
\[
             \|BP y\|^2\le\|\widehat T^*(x,y)\|^2
                        <\frac{u}{1-u}\|y\|^2 .
\]
Thus projection to \(y\) is injective into columns supported on \(F\).
Use [C2761 (4)](Yin_C_A2761_v1.md#bounds-for-depth-and-support) with the injective contraction \(B\), one input and \(t=\frac12\log(1/(2u))\).
Since \(p(t/2)=\tau\mathbf1_{[0,e^{-t/2}]}(|B|)\to0\), for each \(d>0\) the number of these generalized eigenvalues is at most \(C_d |F|u^d\), enlarging the constant away from zero.
For \(s\ge1\) apply this with \(d=s+1\) on dyadic intervals below one to obtain the first bound of (5) with a system-dependent constant.
The power mean inequality gives the second as before.

### Relation to the lower bounds

In (1) the positive operators \(I-WW^*\) and \(D\) have logarithms of equal trace, by continuous approximation from above and the correction at one, which vanishes for the logarithm.
Thus
\[
                 \tau\log D=2\mathcal P_H(T)-\mathrm t\log Z
\]
by multiplicativity.
Since \(\mathrm t\log Z\le2m\log K\), either original lower bound implies its corresponding estimate on the regular sum in (2), allowing the additive term \(m\log 2\).
Conversely a bound on either transformed family transfers to all original systems by (1), (2) and (6), fixing \(s=1\) in the first case and \(q=2\) in both.
In particular it applies to the injective tests of [C1697 (1)](Yin_C_A1697_v1.md#statement).
Those imply the corresponding lower bounds even for singular integral squares, with explicit uniform bounds transferring when supplied.
All changes in size and total absolute coefficient sum here are effective independently of the gap.

### Failure under bounded overlap

The wreath group is torsion-free by projection to the shift and then inspection of the lamp coordinates.
The square part is injective by C2170 v2, and the last column gives gap one.
For this system C2170 v2 (4) gives
\[
               \tau(1+e^s D)^{-1}\asymp(1+s)^{-2}
                              \qquad(s\ge0).
\]
Thus (1), (6) and (9) give the asserted lower bounds on the regular losses of both systems.
The first system has \(a'_l\le C'2^{-(1-\gamma/s)l}\) by (5).

For the second system, since \(|B|^2=D\),
\[
             p(t/2)\le2\tau(1+e^t D)^{-1}=O((1+t)^{-2}).
\]
C2761 (4) with \(u=2^{-l/2}\) in the preceding projection argument therefore bounds the count strictly below \(u\) by \(C_1|F|\exp(-c_1 l^3)\) for some \(c_1>0\) at all large \(l\).
On the other generalized eigenvalues \(f_l\le2^{-l/2}\).
Bounding \(f_l\) by \(\log 2\) on the first part gives
\[
           \widehat a_l\le(m+1)
             \big(2^{-l/2}+C_1(\log2)\rho_l\exp(-c_1 l^3)\big).
\]
Take \(\eta=c_1/2\) in (7).
In either transformation every allowed occurrence of the local loss has an upper bound \(C_2 2^{-\lambda l}\) with \(\lambda>0\), increasing the constant at the finitely many initial levels.

If the overlap is at most an integer \(h\ge1\), among \(J\le j<2J\) at most \(J/2\) sets meet the first \(\lfloor J/(2h)\rfloor\) local indices.
The remaining indices require a total at least a constant times \(1/J\) on the left of (8).
Their right sides have total at most
\[
       K_1 h C_2\,2^{-\lambda\lfloor J/(2h)\rfloor}/(1-2^{-\lambda}).
\]
This is impossible for large \(J\).
The original wreath sum and the two transformed regular sums are finite.
The failed estimate therefore does not disprove determinant class.

## Current assessment

[Selected decision](#decision-reviewed-finite-gram-losses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The regular and finite losses (1)–(4), moment estimates (5), absolute comparison (6) and failure of (8) even with (7). |
| argument | [Argument](#argument) | Finite leaf bounds, stabilization with a free scalar, all inverse moments on one pencil, regular logarithms including the divergent case and the wreath obstruction. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | Estimate (4) for the dimension of subspaces on a finite support, with one input. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height bound (2) for the free scalar and multiplicativity for the regular logarithms. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Reduction from the general torsion-free lower bounds to injective coordinate tests. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Injective wreath example and estimate (4) for its regular resolvent. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prime power ranks in (6) for the finite Gram determinants. |
| support | [C2764](Yin_C_A2764_v1.md#decision-reviewed-left-inverses) | Height application for the three-term scalar. |

### Decision reviewed-finite-gram-losses

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:48 |
| status | proved |
| reason | The two transformations have different invariance properties. The one preserving the kernel works at a prescribed order, while the other has all orders on one fixed input and an absolutely summable change of regular loss. The bounded-overlap obstruction uses a determinant-class example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The regular and finite losses (1)–(4), moment estimates (5), absolute comparison (6) and failure of (8) even with (7). |
| argument | [Argument](#argument) | Finite leaf bounds, stabilization with a free scalar, all inverse moments on one pencil, regular logarithms including the divergent case and the wreath obstruction. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | Estimate (4) for the dimension of subspaces on a finite support, with one input. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height bound (2) for the free scalar and multiplicativity for the regular logarithms. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Reduction from the general torsion-free lower bounds to injective coordinate tests. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Injective wreath example and estimate (4) for its regular resolvent. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prime power ranks in (6) for the finite Gram determinants. |
| support | [C2764](Yin_C_A2764_v1.md#decision-reviewed-left-inverses) | Height application for the three-term scalar. |
| review | [R2753](../audits/reviews/Yin_R_A2753_v1.md#finding) | Independent verification of the full statement and argument, including the prescribed support growth and the bound even for divergent sums. |
