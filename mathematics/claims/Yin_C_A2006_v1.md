---
author: Yin
---

# Exact divisibility forced by transfer of the small singular space

The divisibility test for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) was developed by a delegated researcher for Yin on 26 December 2026 UTC.
I checked the estimate on the free tree and the use of the arithmetic circuits.
I also obtained the two-sided logarithmic estimate (12) by applying the sparse support bound only at the last stages of the division.
It concerns the full scalar test in [C1999 (6)](../claims/Yin_C_A1999_v1.md#a-test-using-only-the-low-space).
The argument converts the analytic estimate into simultaneous exact equations in a cyclic module and restricts the translations in each connected component of those equations.
For the displayed arithmetic circuits, the divisibility alone would suffice to disprove uniformity in the Task.
I have no construction or contradiction for the remaining simultaneous equations.

## Statement

Take the indicator of the first unit interval and the actual construction of [C1484](../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) from the circuits of [C1222](../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together).
Use \(B\) for the \(N\)-square biadjacency over \(\Gamma=V_* * F(u,v)\).
All operators use left convolution, regular traces and the sum over matrix diagonals.
Let \(G\supseteq\Gamma\) be torsion-free, let \(Y=\sum_s Y_s s\in\mathbb ZG\) be injective with \(\sum_s|Y_s|\le K\), and take \(N\) representatives \(w_i\) of distinct left cosets of \(\Gamma\).
Only \(K\) is fixed across the choices of \(G,Y,w_i\) as \(L\) grows.
Let \(W\) put input \(i\) into \(w_i\Gamma\) by left translation.
Suppose that, in all the output cosets,
\[
                  \|YW B^{-1}\|_{2,\Gamma}^2\le N e^{L/4}.             \tag{1}
\]

Write \(P\asymp\sqrt L\), \(\ell=\log Q\asymp P\), \(r=\lceil L/(2\ell)\rceil\), \(j=\lceil L\rceil\) and \(D=nj\) as in C1222.
Exactly \(j\) summands of its initial direct sum have depth parameter \(r\).
In the embedded copy of the group of [C1222 (7)](../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) write
\[
               \Lambda=\langle \zeta_1,\zeta_2\rangle,\qquad
               h=2-\zeta_1-\zeta_2,\qquad
               R=\mathbb QG,\qquad R_0=\mathbb Q\Gamma .
\]
The two letters generate a free group of rank two and \(h\) has bounded inverse with \(\|h^{-1}\|\le(2-\sqrt3)^{-1}\).
The triangle group lift \(\Delta\) used in that construction commutes with \(\Lambda\) and intersects it trivially.

Fix \(0<\theta<3/4\) and put \(m=\lfloor\theta r\rfloor\).
For all sufficiently large \(L\) the \(D\) specified inputs below give rows \(X,E\in M_{1,D}(R)\) with
\[
                YX=E h^m,\qquad
                \|E\|_{2,G}\le \exp(-3L/8+o(L)).                    \tag{2}
\]
Here \(h^m\) multiplies each entry on the right.
The row \(X\) is prescribed by the circuit and the \(w_i\) alone.
There is an injection of right \(R_0\)-modules
\[
        (R_0/h^m R_0)^D\longrightarrow R/YR,\qquad
                           [f]\longmapsto[Ef].                       \tag{3}
\]
In addition, put \(S=\operatorname{supp}Y\) and \(H=\langle S^{-1}S\rangle\).
For every left coset \(x\Lambda\) where an entry of \(X\) is nonzero modulo \(x\mathbb Q\Lambda h^m\),
\[
                 [\Lambda:\Lambda\cap x^{-1}Hx]<\infty .             \tag{4}
\]
In fact only the closed paths in the [finite graph below](#closed-paths-in-the-actual-translation-graph) are needed in (4), even after splitting outputs at separate vanishing subsums.

Conversely, for the displayed arithmetic circuits, assume only that \(YX\in (R h^m)^D\) with the same prescribed \(X\) and fixed \(\theta>0\) as above.
One can discard both (1) and the norm estimate on \(E\).
Then
\[
               \|YX\|_{2,G}\le \exp(-\theta L/2+o(L)).             \tag{5}
\]
Thus realizing just this exact divisibility along an unbounded sequence with fixed \(K\) and injective \(Y\) would give \(\mathcal P_G(Y)\to-\infty\).
More precisely (12) below computes the negative logarithm of each nonzero output norm up to \(o(L)\) from the largest exponent of right divisibility alone.
The converse concerns the original determinant question and leaves open whether the bound (1) on the full inverse would hold.
In every [simultaneous splitting of the output equations](#the-same-translations-at-all-the-original-inputs), closed paths from all but \(o(D)\) of the distinguished inputs must generate nonsofic subgroups of \(\Gamma\).
Every distinguished input has [at least \(c_\theta\sqrt L/\log L\) different cosets](#gaps-between-occupied-stages) in its \(H\)-orbit.
In particular \(H\) must have proper nonsofic subgroups of growing index, allowing infinite index.

## Argument

### The finite input columns

For each coordinate of \(x_0\) in each of the \(j\) long summands take a separate column.
Start with that coordinate equal to the identity and the others zero.
In [the successive equations of C1222](../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) use
\[
        x_i=(D_0 C h/Q)^i x_0,\qquad
        y_{i+1}=-B_0^{-1}V_0x_i,\qquad 0\le i<r ,
\]
where \(C\) is diagonal over the ordinary integers and \(D_0\) is a positive integer.
Fill all gate and copy variables by their defining equations.
The only residual for the sparse matrix \(A_r\) is the last output \((D_0 C h/Q)^r x_0\), of norm at most \(\exp(-L/2+o(L))\) by C1222 (8).
The same operator norm bound holds on the whole array of the \(D\) columns.

At [the augmentation step](../claims/Yin_C_A0560_v1.md#the-reducing-summands) tensor each column with \(d=(a-1,b-1)^{\mathsf T}\), using the two generators of \(\Delta\).
The [relator identity](../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) gives \(S_2d=0\) in the notation of C560.
Thus the new output on this array is \(A_r^*A_r\) applied to the old array and tensored with \(d\).
The norm bound persists since \(\|A_r\|\le3\) and \(d\) has bounded norm.
Use the given embeddings and fill the balanced word variables by the indicated copies, steps and sums.
The unfilled summands have zero input and zero output.
Lift through [C1483](../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) by solving the auxiliary rows, including the degree completion blocks and the final link blocks.
The original coordinates survive these operations.
The old output is preserved up to signs, permutations and the final factor \(-1/2\), by the Schur complements there.
Denote the resulting \(N\)-by-\(D\) input by \(V\), so that
\[
                   \|BV\|\le \exp(-L/2+o(L)).
\]
For each column there is a separate original coordinate with entry \(a-1\) and zeros in all the other columns.

Put \(X=\sum_i w_i V_{i,\bullet}\).
The rows in coset coordinates of \(YWV\) collect to \(YX\), and the sum of their squared norms is unchanged by the collection into \(G\).
Multiplication of \(YW B^{-1}\) on the right by \(BV\) therefore gives
\[
               \|YX\|_{2,G}\le \sqrt N e^{L/8}\|BV\|
                            \le \exp(-3L/8+o(L)).                   \tag{6}
\]
Only this one-sided norm comparison has been used.

Each entry of \(YX\) can be written as a sum of \(L^{O(1)}\) terms
\[
              \frac{c}{d_L Q^{i+1}}\, g h^i,\qquad
             c\in\mathbb Z,\quad g\in G,\quad 0\le i<r,              \tag{7}
\]
where \(\log d_L=o(L)\).
The implication from (1) to (2) requires no bound on \(c\) or on the word lengths of \(g\) in an ambient marking.
Indeed \(D_0\) cancels from \(B_0^{-1}V_0\) and the remaining diagonal denominators \(Q_g\) divide \(Q\).
All gates are integral and the triangle entries commute with \(h\).
For the last two kinds of blocks one may take \(d_L=9|\det D_g|\) using [the link bound of C1484](../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements).
The blocks of each kind are solved in parallel.

For the term count one keeps \(h^i\) together.
In the displayed circuit of [C1108](../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) a path in one stage passes through a bounded number of group translations.
The outer maps, stacks, middle matrix and shifts of scalar digits are scalar circuits.
The factors with point labels and their transposes use a diagonal translation on each side.
The [diagonal lines](../claims/Yin_C_A1108_v1.md#computing-the-diagonal-lines) use one line translation and the [off-diagonal recovery](../claims/Yin_C_A1110_v1.md#statement) uses two diagonal translations around a scalar matrix.
The summands for the different routing steps are added, as in [C1108, final assembly](../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences).
The additional output translations of C1222 and the formula for \(y_{i+1}\) add only a bounded number on a path.
Consequently each gate uses a polynomial number of distinct products of labels from the polynomial size lists, regardless of the number of scalar addition paths.
The balanced words add prefixes of prescribed words to individual terms and the final sums have bounded arity per row of \(T_r\), since the absolute row sums of \(T_r\) are bounded.
The splittings have boundedly many rounds, and the remaining block operations have polynomial size and scalar internal entries.
The final translations by \(Y\) cost at most \(K\) terms per input.
These observations prove (7) for the indicated constructions.
In each row of \(V\) the union of the stage indices occurring across all its columns has bounded size, uniformly in the row and in \(L\).
Indeed each initial gate belongs to one stage with the possible extra term \(-x_{i+1}\) in a connecting equation.
Copies preserve the stage index, and the later steps just described combine only boundedly many such rows at a time through boundedly many rounds.
Even the last link of growing size takes its input from just one old column.

### Exact division in the free group

Work on one entry of \(YX\).
Form clusters of terms (7) by joining two of them if their translated sets \(g\{1,\zeta_1,\zeta_2\}^i\) meet and taking connected components.
The supports in different clusters are disjoint, so (6) holds on each cluster.
In a cluster remove one common left translate to write every term over \(\mathbb Q\Lambda\).
The centers of two meeting sets differ on the right by a word of length at most \(2r\).
Thus all the words of the translated cluster have length at most \(M=L^{O(1)}\), where we take \(M\ge2\).
This argument allows arbitrary unknown gaps between cosets or between centers.

For \(f\in\mathbb Q\Lambda\) on this ball use the unique decomposition
\[
      f=\varepsilon(f)+D_1(f)(1-\zeta_1)+D_2(f)(1-\zeta_2)
       =\varepsilon(f)+(D_1-D_2)(f)(1-\zeta_1)+D_2(f)h .             \tag{8}
\]
Here \(\varepsilon\) is augmentation.
Telescope a reduced word along its prefixes, using \(1-s^{-1}=-s^{-1}(1-s)\) for either generator \(s\).
Uniqueness follows since any finitely supported edge flow of zero boundary on the free Cayley tree is zero, by taking a leaf of the finite support forest.
Both coefficient maps preserve integral coefficients, keep the same ball and have norm at most \(M\) on coefficient \(\ell^1\).
In particular \(D_2(fh)=f\) and the other two components \(\varepsilon(fh)\), \((D_1-D_2)(fh)\) vanish.

Write \(z\) for the sum in the translated cluster.
For \(0\le b<m\), take
\[
             \varepsilon(D_2^b z),\qquad (D_1-D_2)(D_2^b z).
\]
Every term with \(i>b\) contributes zero.
Hence every coefficient belongs to \((d_L Q^{b+1})^{-1}\mathbb Z\).
The number of group elements supporting \(z\) is at most \(L^{O(1)}3^r\) by (7).
By Cauchy–Schwarz and (6) its coefficient \(\ell^1\) norm is at most \(\exp(-3L/8+o(L))\).
The coefficient \(\ell^1\) operator norms of the two tests are at most \(2M^{b+1}=\exp(o(L))\).
Since
\[
      \log(d_L Q^{b+1})\le o(L)+m\ell\le\theta L/2+o(L)<3L/8
\]
with a fixed linear margin, all tested coefficients are zero.
Iterating (8) gives \(z=(D_2^m z)h^m\).
Undo the translations and sum to obtain the exact identity (2).
The bound on \(E\) follows from (6) by right multiplication by \(h^{-m}\), of norm \(\exp(O(r))\).

### The right module

Equation (2) gives \(E h^m g=YXg\in YR\) for \(g\in R_0^D\), so (3) is well defined.
Suppose \(Ef=Yv\) with \(v\in R\) and a column \(f\in R_0^D\).
Then \(Y X h^{-m} f=Yv\), where we use the scalar diagonal action of \(h^{-m}\) on the column.
Injectivity on \(\ell^2(G)\) gives \(X h^{-m} f=v\).
On the retained coordinate for column \(k\) the distinct left cosets \(w_i\Gamma\) therefore give
\[
                        (a-1)h^{-m} f_k\in R_0 .
\]
The vector \(h^{-m}f_k\) is supported on finitely many right cosets \(\Lambda g\).
Left translation by \(a\) permutes these cosets in infinite orbits, since \(a\) commutes with \(\Lambda\) and \(a^q\notin\Lambda\) for \(q\ne0\).
Along each orbit start outside the finite list and solve the last difference equation successively.
Every coset part is then a finite rational sum.
Thus \(h^{-m} f_k\in R_0\) for every \(k\), proving (3).

### Closed paths in the actual translation graph

Fix one entry \(X_k\) of \(X\).
Write it in left cosets \(x\Lambda\) as \(x v_x\), with \(v_x\in\mathbb Q\Lambda\), keeping only the parts nonzero modulo \(\mathbb Q\Lambda h^m\).
In particular the two terms at a retained coordinate lie in different cosets, and each survives by augmentation.
From every kept input draw all the edges of colors \(s\in S\) to \(s x\Lambda\).
The edge at output representative \(y\) has label \(y^{-1}s x\in\Lambda\) and coefficient \(Y_s\).
By (2) each output sum of the coefficients times the labels times \(v_x\) vanishes modulo \(\mathbb Q\Lambda h^m\).
One may split each output into any batches for which these separate sums vanish modulo the same left ideal.

In a connected component choose a base input representative \(x\) and transport it along a spanning tree by the colors, using inverse colors backwards.
This changes representatives by right multiplication in \(\Lambda\) and puts the tree labels at the identity.
Let \(L_0\le\Lambda\) be generated by the remaining edge labels.
These are \(x^{-1}s(P)x\) for closed paths based at that input, where \(s(P)\) is the left product of colors and inverse colors.
Thus \(L_0\le x^{-1}Hx\).
The resulting finite matrix \(A_0\) with entries in \(\mathbb ZL_0\) is injective on the regular space over \(L_0\).
Indeed a kernel vector extends by zero to the other components over \(\Lambda\), and summing the split rows with their changes of representatives undone gives a kernel vector of \(Y\) in the actual input cosets.
All colors at every input and all outputs are essential here.
We have
\[
                     A_0 v=z h^m,\qquad v,z\text{ over }\mathbb Q\Lambda .
\]

I claim that \(L_0\) has finite index in \(\Lambda\).
Compare [C655](../claims/Yin_C_A0655_v1.md#restrictions-of-the-inducing-module) for a restriction theorem using simple modules.
The following argument for this particular \(h\) uses only absolute summability and the free tree.

Suppose the index is infinite.
It suffices first to prove that \(A_0 v=z' h\) forces \(v=v'h\) over \(\mathbb Q\Lambda\).
Write each entry on right cosets \(L_0 g\) with coefficients on the left in \(\mathbb Q L_0\).
Let \(T\) be the finite set of cosets in \(z'\).
Take the matrix \(R_T\) of right multiplication by \(h\) from these row positions into a finite list containing \(T\), its two sets of successors and the supports of \(v\).
Its square block at \(T\) is \(2(I-P_T)\) for the two equal positive walk weights with group labels, killed upon exit.
From every vertex of \(T\) some positive word exits \(T\).
Otherwise its finite forward orbit is preserved by both permutations and their inverses, contrary to transitivity on the infinite coset space.
For \(T\ne\varnothing\) there is therefore a common length \(b\ge1\) for which the maximum sum of coefficient \(\ell^1\) norms along any row of \(P_T^b\) is at most \(1-2^{-b}\).
Hence the square block has inverse over \(\ell^1(L_0)\) by the geometric series.
Extending this inverse by zero gives a right inverse \(J\) of \(R_T\).
The empty case follows directly from injectivity.

In these coordinates \(A_0 v(I-JR_T)=0\).
The entries of \(v(I-JR_T)\) belong to \(\ell^1(L_0)\subseteq\ell^2(L_0)\), so injectivity gives \(v=(vJ)R_T\).
Returning to \(\Lambda\), each entry \(f\) of \(v\) is \(p h\) for some \(p\in\ell^1(\Lambda)\).
In fact \(p\in\mathbb Q\Lambda\).
For the proof put \(T_*=(\zeta_1+\zeta_2)/2\) and use
\[
                           p=\tfrac12\sum_{n\ge0} f T_*^n .
\]
The series converges on vectors in \(\ell^2\), since \(\|T_*^n\|_2=2^{-n/2}\) in the group trace and \(f\) has finite support.
Multiplication on the right by \(h\) verifies this inverse formula.
At each word the sum is finite and rational.
Beyond the ball containing \(f\), a nonzero coefficient must end in a positive letter.
For any such word \(w\), the two successors \(w\zeta_1,w\zeta_2\) each have coefficient \(p(w)/2\), since the other predecessor ends in a negative letter beyond that ball.
Iteration would give the same positive absolute mass at every descendant level, contradicting summability.
This proves finite support and gives \(v=v'h\).
Cancel \(h\) on the right and repeat \(m\) times to conclude \(v\in(\mathbb Q\Lambda h^m)^{\#\text{inputs}}\), contradicting the choice of the vertices.
This proves the claim and (4).

### A bound for sparse parts of multiples of \(h^m\)

The following estimate on the free group gives the converse to the extent needed for the determinant.
Fix \(C>0\).
Suppose \(f\in\mathbb C\Lambda h^m\) has support of size at most \(\exp(Cm)\), with no restriction on the lengths of its words.
For every subset \(F\) of its support with \(|F|\le 2^{m/20}\), and all sufficiently large \(m\),
\[
        \|\mathbf1_F f\|_1
           \le \exp(O_C(m\log m))\,\|\mathbf1_{F^c} f\|_1 .          \tag{9}
\]
Here the norms sum absolute values of group coefficients.
The idea is to test any one coefficient on \(F\) by a function whose \(m\)-th forward difference under the two-letter average vanishes.
The test is zero on the other sites of \(F\) at the same or higher level and exponentially small at lower levels.

#### A harmonic function on the oriented tree

Fix \(x\in F\) and put \(k(y)=\chi(x^{-1}y)\) for the homomorphism \(\chi\) sending both generators to one.
Use
\[
            d=\lfloor m/10\rfloor,\qquad
            b=d+3+\lceil\log_2(1+|\operatorname{supp} f|)\rceil .
\]
There is a function \(u\) on \(\Lambda\) such that
\[
 \begin{split}
     2u(y)&=u(y\zeta_1)+u(y\zeta_2),\\
     u(y)&=\mathbf1_{\{x\}}(y)\quad(k(y)=0),\\
     u(y)&=0\quad(y\in F,\ k(y)\ge d),\\
     u(y)&=0\quad(y\in\operatorname{supp} f,\ k(y)\ge b),\\
     |u(y)|&\le 2^{\min(k(y),b)} .
 \end{split}                                                       \tag{10}
\]

To see this use a site for each \(y\) and a center for each triple \(y,y\zeta_1,y\zeta_2\), joined to its three sites.
This is a tree, since contracting the edges from the centers to their first sites gives the free Cayley tree and those edges are disjoint.
Keep only centers with first site at level \(k\ge0\) and the sites of nonnegative level.
On the components outside that of \(x\) use the zero function.
For each \(y\) of the third line of (10) in the component of \(x\), mark the first site at level \(d\) on the path from \(x\) to \(y\).
Do likewise at level \(b\) for the fourth line.
Such sites exist because consecutive sites along a path change level by at most one.

Close the marks downwards by marking a site if both successors are marked.
The marks starting at \(b\) alone cannot reach \(d+1\), since a mark at that level would require all its \(2^{b-d-1}\) distinct positive descendants at level \(b\).
Likewise the marks at \(d\) cannot reach level one since \(2^{d-1}>|F|\) for large \(m\).
Thus levels zero and one are unmarked.
At each center either none, one or all three sites are marked.
Indeed every added mark was forced by both successors, while the initial marks have neither successor marked.

Propagate values from \(x\), starting with one there and setting marks and all other level-zero sites to zero.
At each new center one site has already been reached and the other two are fresh by the tree property.
Below level \(b\) for the first site, use the scaled values \(v(y)=2^{-k(y)}u(y)\).
The desired equation becomes \(v(y)=v(y\zeta_1)+v(y\zeta_2)\).
If the first value has been reached, pass it to an available successor, putting zero on the other.
If a successor has been reached, pass its value to the first site if available, and otherwise its negative to the other successor.
Set the unused value to zero.
The only forced zeros are at marked sites or at other level-zero sites.
Two forced zeros in a triple imply the third is zero as well, since level one has no marks.
Consequently these choices always work, with \(|v|\le1\).
For first sites at or above \(b\), use the same unscaled value on all three sites when none is marked.
If the first site is marked, use zero there and opposite successor values, both zero if the first site was reached first.
These rules maintain \(|u|\le2^b\) above the cutoff and \(|v|\le1\) at the cutoff.
Whenever the reached value is zero the other values are zero, so every path through a marked site carries only zeros from there on.
This gives the required vanishings.
At negative levels use successive forward averages starting from level zero.
At depth \(t\) below zero at most one of the \(2^t\) positive paths reaches \(x\), giving the final bound of (10).

#### A polynomial for the negative levels

Set \(q=2/3\), \(n=m-d\).
Define a polynomial \(p_0\) of degree at most \(n-1\) by
\[
      \sum_{t\ge0}p_0(t)z^t
       =\frac{1-((q^2-z)/(1-z))^n}{1-q^{2n}} .
\]
The numerator over the denominator \((1-z)^n\) has degree less than \(n\), since the top powers cancel.
The coefficients of \(z^j/(1-z)^n\) for \(0\le j<n\) are the polynomial \(\binom{t-j+n-1}{n-1}\), including the initial zeros.
We have \(p_0(0)=1\).
On \(|z|=q\) the fraction \((q^2-z)/(1-z)\) has modulus \(q\).
For \(t\ge1\) the coefficient bound on the circle applied to its \(n\)-th power therefore gives
\[
                    |p_0(t)|\le q^{n-t}/(1-q^{2n}).
\]
Use
\[
                    p(k)=p_0(-k)\prod_{i=1}^{d}(1-k/i).
\]
This polynomial has degree less than \(m\), satisfies \(p(0)=1\) and vanishes at levels one through \(d\).
For all \(t\ge1\),
\[
   2^{-t}|p(-t)|
       \le \frac{q^n}{1-q^{2n}}\binom{t+d}{d}(3/4)^t
       \le \frac{q^n4^{d+1}}{1-q^{2n}}\le e^{-m/5}
\]
for large \(m\), by summing the binomial series.
For \(0\le k\le b=O_C(m)\), the bound \(|p(k)|\le\exp(O_C(m\log m))\) follows by interpolating \(p_0\) at \(0,\ldots,n-1\), where its values are bounded.
Each numerator factor of the interpolation formula at \(-k\) is \(O_C(m)\) and each denominator has modulus at least one.

Pair the coefficients of \(f\) with \(u(y)p(k(y))\).
The pairing is zero since right multiplication by \(h\) on a finite sum replaces the test polynomial by \(2(p(k)-p(k+1))\) by (10), and the \(m\)-fold difference vanishes.
The coefficient at \(x\) has weight one.
At every other site of \(F\) the weight is zero or has modulus at most \(e^{-m/5}\).
At all other sites of the support it is bounded by \(\exp(O_C(m\log m))\) by the cutoff at \(b\).
Sum the resulting bound for \(|f(x)|\) over \(x\in F\) and absorb \(|F|e^{-m/5}=o(1)\) to obtain (9).

### Why exact divisibility is sufficient for the determinant

For this direction we use one more property of the displayed arithmetic circuits.
In (7) the part with a given \(i\) has coefficient \(\ell^1\) norm at most
\[
                              Q^{-i}\exp(o(L))                      \tag{11}
\]
uniformly in \(i\) and the input column.
Here one keeps the factor \(Q^{-i}\) from \(x_i\).
Indeed \(r\log\|D_0 C\|=O(rP^{1-10^{-9}})=o(L)\) and \(4^r=\exp(o(L))\) bounds the cost of the powers of \(h\).
The formula for \(y_{i+1}\) uses a diagonal inverse with entries bounded by one and the factors \(V_g\) of C1108, with polynomial sizes and \(O(P)\)-bit entries before collecting their group labels.

We give details on intermediate gates since a polynomial bound on the total number of gates alone would be insufficient.
Count all paths between scalar input and output positions, keeping repeated uses with multiplicity and ignoring signs.
The same bounds apply to subpaths ending at any gate and to the transposed circuits by reversing the paths, since each partial sum of the reverse additions uses a subset of the outgoing paths.
In [the fixed formulas of C1107](../claims/Yin_C_A1107_v1.md#fixed-rational-formulas-and-integer-additions) the \(O(\log P)\) levels of fixed linear maps have only polynomially many paths between positions.
Padding, tiling and adding overlaps use polynomial lists of sums.
The binary multiplications at leaves with \(O(P)\)-bit fixed coefficients give at most \(\exp(O(P))\) paths.
The same bound holds for the shifted inputs and bit recombinations in the [ordinary convolution lists](../claims/Yin_C_A1107_v1.md#a-list-of-ordinary-convolutions).
In [the retained digit products](../claims/Yin_C_A1107_v1.md#cost-of-the-retained-terms) the shifts use \(O(P^{0.9}\log P)\) bits and there are a fixed number of successive product and correction stages.
In the [middle recurrence of C1108](../claims/Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix) each path enters through one digit stack, passes through at most \(O(P^{0.9}\log P)\) doublings and exits through one digit stack.
The other routing contributions are sums of independent branches.
The [diagonal digit shifts](../claims/Yin_C_A1108_v1.md#computing-the-diagonal-lines) have the same bit bound.
The [box maps of C1110](../claims/Yin_C_A1110_v1.md#circuits-on-the-four-cyclic-coordinates) use \(O(\log P)\) levels of fixed subset sums around the bounded-bit convolution calculation.
Thus each single stage loses at most \(\exp(O(P))\) on these path counts.
When filling the gates, each stage is evaluated directly from \(x_i,y_{i+1}\), so there is no product of such bounds across the \(r\) stages.
The word lifts, splittings and remaining blocks cost at most a polynomial times \(\exp(O(l_g))\) by [C1484](../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list).
This proves (11).

### Recovering the logarithm from the exponent

We give a more precise estimate for any nonzero \(f=\sum_{i=0}^{r-1}v_i h^i\) of the stated form (7) with
\[
            \sum_{i<r} Q^i\|v_i\|_{\ell^1}\le\exp(o(L)).
\]
It applies equally in \(\Gamma\) or any overgroup and also to any subsum of the displayed circuit terms in an output.
Indeed the unsigned estimates for (11) already give the required bound on the coefficients **before** multiplying by \(h^i\).
Put
\[
                  m_f=\max\{j\ge0:f\in R h^j\}.
\]
This is finite and \(m_f\le r+O(\log L)\).
In fact if a nonzero finite sum on \(\Lambda\) is multiplied on the right by \(h^j\), \(j\ge1\), pick a longest reduced word with nonzero coefficient in that sum.
Appending one of the at least \(2^{j-1}\) positive words of length \(j\) without cancellation gives a nonzero coefficient of the product.
The maximal length of the result forces the prefix and all \(j\) steps uniquely.
Apply this to a nonzero left coset part of the multiplier.
On the other hand (7) gives at most \(L^{O(1)}2^r\) sites in the support of \(f\).

We claim
\[
        -\log\|f\|_{2,G}=m_f\ell+o(L),\qquad
        -\log\|f\|_{\ell^1}=m_f\ell+o(L).                            \tag{12}
\]
To bound the logarithms from above use the clusters and the two tests after (8) through \(b=m_f\).
At least one test on some cluster is nonzero, since vanishing of all the tests would imply divisibility by \(h^{m_f+1}\) in every cluster.
Its nonzero coefficient has modulus at least \(1/(d_L Q^{m_f+1})\), and the test increases the coefficient norm by at most \(2M^{m_f+1}=\exp(o(L))\).
Since \(\ell=o(L)\), the bound follows for the coefficient norm and also for the trace Hilbert norm by the support count.

For the other direction set \(v_i=0\) for \(i\ge r\), and define finite sums \(t_b\) by
\[
       t_0=0,\qquad t_{b+1}h=t_b+v_b,\qquad
           t_b h^b=\sum_{i<b}v_i h^i \quad (0\le b\le m_f),          \tag{13}
\]
where the recurrence stops just before \(b=m_f\).
Existence follows by subtracting the terms of degree at least \(b\) from \(f\) and using right divisibility by \(h^b\).
Uniqueness and cancellation hold since \(h\) has bounded inverse.

Right multiplication by \(h\) cannot decrease support size.
Indeed, on each left coset of \(\Lambda\) take the centers of the tree in (10) corresponding to the nonzero input coefficients and all their incident edges.
If there are \(p>0\) centers and \(u\) components, the finite forest has \(2p+u\) sites by counting edges.
At least \(p+2u\) sites have degree one since the sum of the site degrees is \(3p\).
No cancellation occurs at them.
Thus (13) bounds the number of sites of each \(t_b\) by the total support size of the \(v_i\), at most \(L^{C_0}\) for some fixed \(C_0\ge1\).

Take \(j=\lceil 21 C_0\log_2 L\rceil\).
If \(m_f<j\) the upper bound \(\|f\|_{\ell^1}\le\exp(o(L))\) suffices since \(j\ell=o(L)\).
Otherwise set \(b=m_f-j\) and use only the last \(j\) steps in (13):
\[
                t_{m_f}h^j=t_b+\sum_{i=b}^{m_f-1}v_i h^{i-b}.
\]
The rightmost sum has norm at most \(Q^{-b}\exp(o(L))\).
The whole right side has support size at most \(\exp(O(j))\), while \(t_b\) uses at most \(2^{j/20}\) sites.
On each left coset use (9) with exponent \(j\) and \(F\) the intersection of the actual support there with the support of \(t_b\).
Summing gives \(\|t_{m_f}h^j\|_{\ell^1}\le Q^{-b}\exp(o(L))\), since \(j\log j=o(L)\).
Multiply by \(h^b\), costing at most \(4^b=\exp(o(L))\), and restore the terms with \(i\ge m_f\), of norm at most \(Q^{-m_f}\exp(o(L))\).
As \(j\ell=o(L)\), this gives \(\|f\|_{\ell^1}\le Q^{-m_f}\exp(o(L))\), proving (12).

If \(YX\in (R h^m)^D\), apply the upper norm estimate in (12) entrywise, with zero entries automatic.
Since \(D\) is polynomial in \(L\) and \(m\ell=\theta L/2+o(L)\), this gives (5).
All estimates are uniform with common polynomial support and unsigned coefficient bounds.

Finally let \(\pi\) be the diagonal projection on the \(D\) inputs with entry \(\mathbf1_{[1,\infty)}(|a-1|)\).
It has summed trace \(2D/3\) since \(a\) has infinite order, so its regular law is Haar on the circle.
The retained coordinates give \(\pi V^*V\pi\ge\pi\).
Hence \(U=V\pi(\pi V^*V\pi)^{-1/2}\), taking the inverse in the corner, is a partial isometry with initial projection \(\pi\) and \(\|YWU\|_{2,\Gamma}\le\|YX\|_{2,G}\).
For \(Q_Y=\mathbf1_{[0,\exp(-\theta L/4)]}(|Y|)\), spectral calculus bounds \(\|(1-Q_Y)WU\|_{2,\Gamma}^2\) by \(\exp(\theta L/2)\|YX\|_{2,G}^2=o(1)\).
As in [C1999](../claims/Yin_C_A1999_v1.md#a-test-using-only-the-low-space), the trace of \(W^*Q_Y W\) is \(N\tau_G(Q_Y)\), and it dominates the trace of \(U^* W^* Q_Y W U\).
Thus \(N\tau_G(Q_Y)\ge 2D/3-o(1)\).
Injectivity excludes an atom at zero and the total coefficient bound gives \(\mathcal P_G(Y)\le\log K-(\theta L/4)\tau_G(Q_Y)\to-\infty\), since \(LD/N\to\infty\).

### The same translations at all the original inputs

We can isolate a cost that every arrangement of the translating elements must pay within the original coefficient group.
Continue to assume just \(YX\in (R h^m)^D\) with the prescribed data.
Keep the inputs \(i\) for which at least one entry of \(V_{i,\bullet}\) survives modulo \(R_0 h^m\).
Among these distinguish the \(D\) original coordinates with entries \(a-1\).
They survive since \(a-1\) has nonzero augmentation separately in two left cosets of \(\Lambda\).
From each kept input draw all the edges of colors \(s\in S\) to \(sw_i\Gamma\), retaining every output.
For each output \(y\Gamma\) partition these edges in any manner satisfying
\[
          \sum_{(s,i)\text{ in a part}} Y_s y^{-1} s w_i V_{i,\bullet}
                              \in (R_0 h^m)^D                       \tag{14}
\]
for every part, with the same partition for all \(D\) columns.
The single part always works by divisibility and the definition of the kept inputs.
Give separate parts separate output vertices.

Let a connected component have \(n_c\) inputs and \(d_c\) distinguished inputs.
Its matrix \(A_c\) over \(\mathbb Z\Gamma\) has the entries of the edge sums in (14) before multiplication by the rows of \(V\).
It is injective by the same extension by zero and recombination as in the graph on \(\Lambda\)-cosets.
Each color occurs once per input and at most once per output, giving \(\|A_c\|\le K\).
Transporting representatives on a spanning tree puts this matrix over the subgroup \(L_c\le\Gamma\) generated by \(w_i^{-1}s(P)w_i\) for closed paths based at any chosen input \(i\) of the component.
The logarithmic integral is unchanged by these two unitary changes of basis and by restriction to \(L_c\), by decomposition into right cosets.

For \(d_c>0\), work in the original representatives and restrict \(V\) to the component's inputs and the \(d_c\) corresponding columns, writing \(V_c\).
The proof of (5) applies row by row to \(A_c V_c\).
Each row uses a subset of the terms of a translated output, so the support count and the unsigned path bounds giving (11) persist.
The number of rows is at most \(KN\), polynomial in \(L\).
Equation (14) supplies exactly the divisibility needed for (9).
We get \(\|A_c V_c\|_{2,\Gamma}\le\exp(-\theta L/2+o(L))\), uniformly in the splitting.
Using the \(d_c\) retained coordinates in the same partial isometry argument, the summed trace through \(\exp(-\theta L/4)\) for \(|A_c|\) is at least \(2d_c/3-o(1)\).
Consequently, for the transported matrix and all large \(L\),
\[
                \mathcal P_{L_c}(A_c)
                   \le n_c\log K-\frac{\theta}{8}L d_c .         \tag{15}
\]
Here we integrate the logarithm on the input side of the rectangular matrix.

Set \(\delta=\sqrt{N/(DL)}\to0\).
Components with \(d_c/n_c<\delta D/N\) contain at most \(\delta D\) distinguished inputs altogether, since \(\sum_c n_c\le N\).
For all remaining components (15) gives
\[
                 \frac{\mathcal P_{L_c}(A_c)}{n_c}
                      \le \log K-\frac{\theta}{8}\sqrt{DL/N}.
\]
In particular \(L_c\) cannot be sofic, by [the integral determinant bound in C451](../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) applied to \(A_c^*A_c\), whose logarithmic integral is twice that of \(A_c\).
This holds separately for every partition (14), with a uniform bound on the number of exceptions.

At any distinguished base input \(i\), \(L_c\cap\Lambda\) also has finite index in \(\Lambda\).
Use the column with \(a-1\) there and refine the calculation to the \(\Lambda\)-cosets of that column.
Each part in (14) still vanishes modulo \(\mathbb Q\Lambda h^m\) separately on each left coset of \(\Lambda\) after removing its representative.
Discarding zero classes there thus gives an allowed splitting in the earlier graph.
The input \(w_i\Lambda\) survives and all its closed paths project to closed paths of the component, proving the assertion by the finite index argument.

#### Gaps between occupied stages

Every component with a distinguished input contains at least \(c_\theta\sqrt L/\log L\) distinct inputs, for a positive constant that may also depend on the fixed coefficient bound and the circuit choices.
To prove this fix such a component and one corresponding column.
Before transport of representatives write the column restricted to the component as \(\sum_{q=0}^{r-1} v_q h^q\), grouping by the stage index of (7) and keeping the rational coefficients in \(v_q\).
The distinguished entry is \(a-1\) at stage zero and has no later terms.
The total number of nonzero group coefficients before expanding the powers of \(h\) is polynomial in \(L\).

By (14) we can successively define columns \(t_b\) of finite sums over \(\mathbb Q\Gamma\) by
\[
          t_0=0,\qquad t_{b+1}h=t_b+A_c v_b\quad(0\le b<m).
\]
Indeed subtract the terms of degree at least \(b+1\) from the divisible sum and cancel \(h^b\) on the right, using
\[
            t_b h^b=A_c\sum_{q<b} v_q h^q .
\]
This identity also proves \(t_b\ne0\) for \(1\le b\le m\), since the displayed input includes the distinguished entry and \(A_c\) is injective.

The support estimate after (13) bounds the total number of sites of each \(t_b\), summed over the rows, by the total support size of the \(A_c v_q\) for \(q<b\), hence by \(L^{C_0}\) for some fixed \(C_0\).

If \(v_b,\ldots,v_{b+l-1}\) vanish for \(1\le b<b+l\le m\), then \(t_b=t_{b+l}h^l\).
The longest word argument before (12) forces \(2^{l-1}\le L^{C_0}\), since \(t_{b+l}\ne0\).
There are thus at least a constant times \(m/\log L\) occupied stages before \(m\).
The bounded number of stages in each row of \(V\) proves the stated size bound.

All the component's inputs are in the orbit of \(w_i\Gamma\) under \(H\), since each two-edge move acts by a member of \(S^{-1}S\).
Consequently
\[
       [H:H\cap w_i\Gamma w_i^{-1}]\ge n_c\ge c_\theta\sqrt L/\log L .
\]
For all but \(o(D)\) of the distinguished inputs the intersection contains the nonsofic subgroup \(w_i L_c w_i^{-1}\) found above.
Thus, for example, a support group in which every proper subgroup is sofic cannot realize the test even if it is itself nonsofic.

### Remaining obstruction

The prescribed rows of \(B\) alone already have cost one per row in (1), so a contradiction based solely on a row being inexpensive cannot work.
Also the [inexpensive single output of C1947](../claims/Yin_C_A1947_v1.md#a-preimage-on-one-of-the-inserted-blocks) would here give its image under \(YW B^{-1}\).
The norm bound on this matrix does not prescribe a pair of group elements at that output.
The path restrictions use every occurrence of the same translating elements.
They still allow components in which the closed paths generate a nonsofic subgroup of \(\Gamma\) containing \(\Lambda\).
The injection in (3) is over the subgroup ring, so cyclicity over \(R\) gives no direct bound on \(D\).
What remains is to realize \(YX\in (R h^m)^D\) with the prescribed columns, a fixed number of translations and bounded integral coefficients, or to preclude such an arrangement.
Realization with injective \(Y\) would have the determinant consequence of (5), even though (1) has not been deduced from this divisibility.

## Current assessment

[Selected decision](#decision-reviewed-free-divisibility)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:52 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessity for the specified inverse estimate, right module map and finite index, sufficiency for logarithmic divergence, precise exponent and restrictions on all simultaneous splittings. |
| argument | [Argument](#argument) | All calculations (1)–(15), circuit lifts, numerator growth and denominator bounds, both free tree arguments, estimates on subsums, module injection, coset graphs, logarithms and gaps. |
| dependency | [C1999](Yin_C_A1999_v1.md#decision-reviewed-first-excess) | Scalar test (6) in the original overgroup, distinct input cosets and comparison of traces after the low space restriction. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Choice and parameters of the link blocks, norm and determinant bounds, final matrix size, indicator and normalizations. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Row and column splitting, positive paths, degree completion and the final link substitution. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The group, branches and circuits (5)–(12), free letters, embeddings, direct sum for the indicator and exact retained inputs. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Triangle lift and vanishing of the relator matrix on the two-coordinate column in the tensor construction. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Actual gates, pivot factors, path counts, bit bounds, group translations and assembly for (7) and (11). |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Scalar convolution circuits, fixed maps and bit lengths controlling unsigned intermediate coefficients. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Off-diagonal circuits and box maps with their two group translations and scalar operations. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | The determinant bound for integral matrices over a sofic group. |
| support | [C655](Yin_C_A0655_v1.md#restrictions-of-the-inducing-module) | Comparison of subgroup restrictions, with the particular tree argument proved here. |
| support | [C1947](Yin_C_A1947_v1.md#a-preimage-on-one-of-the-inserted-blocks) | Earlier specified output argument for comparison. |

### Decision reviewed-free-divisibility

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:57 |
| status | proved |
| reason | I accept the proof, including both sides of the exponent formula and the restrictions on simultaneous splittings. Realizing the divisibility on an unbounded sequence would refute uniformity, but existence and the reverse implication to the full inverse test are unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessity for the specified inverse estimate, right module map and finite index, sufficiency for logarithmic divergence, precise exponent and restrictions on all simultaneous splittings. |
| argument | [Argument](#argument) | All calculations (1)–(15), circuit lifts, numerator growth and denominator bounds, both free tree arguments, estimates on subsums, module injection, coset graphs, logarithms and gaps. |
| dependency | [C1999](Yin_C_A1999_v1.md#decision-reviewed-first-excess) | Scalar test (6) in the original overgroup, distinct input cosets and comparison of traces after the low space restriction. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Choice and parameters of the link blocks, norm and determinant bounds, final matrix size, indicator and normalizations. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Row and column splitting, positive paths, degree completion and the final link substitution. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The group, branches and circuits (5)–(12), free letters, embeddings, direct sum for the indicator and exact retained inputs. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Triangle lift and vanishing of the relator matrix on the two-coordinate column in the tensor construction. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Actual gates, pivot factors, path counts, bit bounds, group translations and assembly for (7) and (11). |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Scalar convolution circuits, fixed maps and bit lengths controlling unsigned intermediate coefficients. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Off-diagonal circuits and box maps with their two group translations and scalar operations. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | The determinant bound for integral matrices over a sofic group. |
| support | [C655](Yin_C_A0655_v1.md#restrictions-of-the-inducing-module) | Comparison of subgroup restrictions, with the particular tree argument proved here. |
| support | [C1947](Yin_C_A1947_v1.md#a-preimage-on-one-of-the-inserted-blocks) | Earlier specified output argument for comparison. |
| review | [R1973](../audits/reviews/Yin_R_A1973_v1.md#finding) | Independent verification through (15), the circuit estimates before expansion, both tree estimates, all traces and splittings and the nine direct dependencies. |
