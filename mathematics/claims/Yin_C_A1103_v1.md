---
author: Yin
---
# Short integral circuits for both factors of a simultaneous modular compression

This project deduction was developed for Yin by a delegated researcher on 21 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In the many-prime construction of [C787](Yin_C_A0787_v1.md#the-loss-before-linearization), computing even a single block of the factors takes at least the order of the entire logarithmic loss by [C791](Yin_C_A0791_v1.md#the-grid-in-the-original-matrix).
Here each prime acts by a cyclic shift on a sheet index.
The two point labels on a diagonal entry coincide up to a central power, while each unordered pair of different blocks has its own partition into lines.
This permits simultaneous computation on the two sides of the factorization using a small number of lists of primes.
The remaining cost is the integral quotient after multiplying the factors.

## Statement

Write \(\mathcal P\) for the integral of the logarithm over the positive singular values in left convolution with the regular trace summed on matrix diagonals.
Use the [circuits of C482](Yin_C_A0482_v1.md#statement).
Every gate adds at most two signed left translates by arbitrary group elements of inputs or earlier values.
A gate may output zero and final outputs select inputs or gate values.

For every sufficiently large power of two \(P\), one can effectively construct an odd squarefree \(Q\), dimensions \(m,n\) polynomially bounded in \(P\), a finitely presented torsion-free group \(G\) with an infinite central generator \(\zeta\), and matrices
\[
 U\in M_{n,m}(\mathbb ZG),\qquad V\in M_{m,n}(\mathbb ZG),
 \qquad
 \log Q\asymp P,\qquad m/n=O(P^{-1/200}).
\]
There are \(R\asymp P^{1/50}\) equal outer blocks.
With \(\epsilon=10^{-6}\), the total cost of computing \(U,V,QI_m\) separately is
\[
                         O(nP^{1-\epsilon}).                      \tag{1}
\]
Use either of the following settings.

1. In \(G\), take \(D\) block lower triangular with diagonal \((\zeta-1)I\) and strictly lower part the strictly lower blocks of \(UV\).
2. In \(G_2=G/\langle\zeta^2\rangle\), where \(\zeta\) has order two, use the images of both factors and \(D=(\zeta-1)I_n\).

In **each** setting,
\[
                 UV=D+QZ,\qquad Z\text{ integral}.                 \tag{2}
\]
In the first setting the congruence with the scalar diagonal is required only on and above the block diagonal.
In the second, the same \(D\) with a single scalar on the full diagonal works without a lower block correction.
In particular the bounded label hypothesis in [C792 (2)](Yin_C_A0792_v1.md#statement) cannot just be removed with the two multipliers on the right replaced by absolute constants.
Here the second \(D\) has regular rank \(n/2\) and its scalar substitutions there have norm at most two.

Put \(Z'=Z\) in the first setting and \(Z'=Z-(1+\zeta)I_n\) in the second.
The matrices
\[
                 K=\begin{pmatrix}QI_m& V\\ U& Z'\end{pmatrix}
\]
are injective, boundedly invertible in the second setting, with
\[
 \mathcal P(K)=
 \begin{cases}
       (m-n)\log Q &\text{in }G,\\
       (m-n/2)\log Q+n\log 2 &\text{in }G_2 .
 \end{cases}                                                       \tag{3}
\]
Thus (1) costs a vanishing fraction of the loss.

More precisely let \(s_P\) be the least number of gates for \(Z\) in the respective setting.
In the second setting, individual determinant class for all integral matrices over all groups would imply
\[
           s_P\ \gg\ \frac{nP}{(\log P)^2\log\log P}.              \tag{4}
\]
In the first, individual determinant class on all torsion-free groups together with failure of complex strong Atiyah on the torsion-free class would imply
\[
           s_P\ \gg\ \frac{nP}{(\log P)^2(\log\log P)^4}.          \tag{5}
\]
The same estimate (5) holds if both hypotheses are restricted to finitely presented torsion-free groups.
More generally, under these restricted hypotheses consider a computably enumerable list of circuits for square integral matrices \(X\) over torsion-free groups with finite generating sets and recursively enumerable relators, given as in [C1099](Yin_C_A1099_v1.md#summation-over-descriptions).
Include with each circuit any nonnegative rational lower bound \(b\) for the integral \(L(X)\) of the negative part of the logarithm on the positive singular values.
The lower bounds are assumed correct, with no algorithm required to verify them.
Then
\[
           b\ \ll\ H(N),\qquad
           H(N)=N(d_N+1)^2(1+\log(d_N+1))^4,\qquad
           d_N=\max(1,\lceil\log_2 N\rceil),                       \tag{6}
\]
where \(N=2k+3s_0\) for size \(k\ge1\) and \(s_0\) gates.
The constant may depend on the enumeration.
No upper bound for \(s_P\) of order \(nP^{1-c}\) with \(c>0\) is established here.
The determinant-class question remains open.

## Argument

### Lines shared by the two orientations

Use
\[
 d=40,\quad \delta=1/4000,\quad \eta=1/8000,\quad
 s=\lfloor P^{1-\delta}\rfloor,\quad
 R=\lfloor P^{1/50}\rfloor,\quad r=\lfloor P^\eta\rfloor .
\]
Write \([a]=\{0,\ldots,a-1\}\).
Take \(h=\lfloor P/\log_2 P\rfloor\) distinct primes in \((P,16P]\) and take their product \(Q\).
There are enough by [the prime count in C608](Yin_C_A0608_v1.md#primes-and-the-two-targets), with upper endpoint \(16P\).
Split the primes into \(r\) lists as equal in size as possible, with products \(Q_g\), so \(\log Q_g\asymp P/r\).

Use the point set \(B=[16P]^d\), the grid \(B_0=[s]^d\) and the set of blocks \([R]\).
For a prime \(p\) and an unordered pair \(e=\{u,v\}\) of distinct blocks, partition \([p]^d\), viewed as \(\mathbb F_p^d\), into affine lines.
Call \((p,e)\) a color.
A line carries its color even if other colors use its same set of points.
For a fixed \(u\) form the bipartite graph on points and lines for all colors incident to \(u\), using ordinary incidence.
One can remove \(O(P^{12})\) colored lines **in total** from the partitions so that every one of these graphs has girth at least twelve.

Here are the choices and the count.
Independently for each color choose a uniform \(20\)-dimensional subspace \(W\) in \(\mathbb F_p^{40}\).
Independently on each coset of \(W\) choose a uniform one-dimensional subspace of \(W\) and partition the coset into lines of that direction.
For any two fixed distinct active points the chance of lying on the same line is \(O(P^{-39})\), since the direction at one point is uniform among all directions in the full space.
A fixed nonzero vector belongs to \(W\) with probability \((p^{20}-1)/(p^{40}-1)=O(P^{-20})\).
Two independent vectors both belong with probability
\[
             \frac{(p^{20}-1)(p^{20}-p)}
                  {(p^{40}-1)(p^{40}-p)}=O(P^{-40}).
\]
These counts follow from transitivity on nonzero vectors and ordered independent pairs.

Consider a simple cycle of length \(2j\) for \(2\le j\le5\).
After choosing its points and colors in cyclic order we need a line of the indicated color joining each pair of successive points.
Inactive points in a required pair give probability zero.
Consecutive colors must be different, hence no color occurs more than twice and at most two colors repeat.
For a repeated color the two pairs have disjoint endpoints and must use distinct lines.

If the two differences for the repeated color are independent, the probability for this color is \(O(P^{-78})\).
Both differences must be in \(W\), then the two directions have to be chosen in different cosets, at cost \(O(P^{-19})\) each.
For parallel differences, the probability for the color is at most \(O(P^{-58})\).
Indeed in different cosets one pays \(O(P^{-20})\) for the common direction to lie in \(W\) and \(O(P^{-38})\) for the choices.
In one coset, displacement between the pairs must be independent of that direction, since the lines are distinct.
The resulting bound is \(O(P^{-40}P^{-19})\).

There are \(O(P^{40j})\) point lists.
If any repeated color has parallel differences this drops to \(O(P^{40j-39})\) by choosing its last point on a line after the other three, with a bounded choice of the witness.
The probability for the whole list is at most \(O(P^{-39j+40})\) in this case and \(O(P^{-39j})\) otherwise, by independence across colors.
For fixed \(u\) there are at most \((hR)^j\) color lists.
Consequently the expected total number of these cycles is at most
\[
          O\left(R\sum_{j=2}^5(hR)^j P^{j+1}\right)=o(P^{12}).
\]
Choose partitions giving at most \(P^{12}\) cycles by finite search, and remove every line of every such cycle at either endpoint.

### The group and the central element

Take \(S=32PR+1\), using sheet indices \(k,\sigma\in\mathbb Z/S\).
Use vertices \(O,T_u\) with edges \(a_{z,u,k}:O\rightarrow T_u\) for every \(z\in B\), block \(u\) and sheet \(k\).
For a retained line \(i\) of color \((p,\{u,v\})\), \(u<v\), use an edge \(b_{i,k}:T_u\rightarrow T_v\) for every \(k\).
For each \(z\in i\) attach a triangle using this edge and the two edges from \(O\) indexed as in (7).
The group presentation uses all these edges as generators and a central generator \(\zeta\).
For \(\delta_z=\mathbf 1_{B_0}(z)\), impose the face relations
\[
       a_{z,u,k}^{-1}a_{z,v,k+p(v-u)}
                       = \zeta^{-\delta_z} b_{i,k}.                 \tag{7}
\]
All repeated edges with the same endpoints are distinct symbols unless they have the same indices.

At \(O\) the link is simple.
A pair of vertices in the link determines \(z,u,v,k\) in increasing block order, then \(p\) by the sheet difference since \(0<p(v-u)<S\), then the line.
The link at \(T_u\) consists of separate copies of the retained incidence graph there, one per local sheet.
On the larger endpoint of a pair the local sheet is \(k+p(v-u)\), which simply reindexes the copies for that line.
Give each triangle the Euclidean metric with two unit sides meeting at \(O\) at angle \(2\pi/3\).
The remaining angles are \(\pi/6\).
Hence every link circuit has length at least \(2\pi\), using simplicity at the apex and the girth just obtained at the other vertices.

Apply [the covering and central extension argument of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) after this change of angles.
In detail the triangle closures are embedded, subdivision by chains of faces preserves the angular lengths of the old links, and the new links consist of semicircles with common endpoints, a full circle, or isolated directions on unused edges.
There are finitely many flat shapes.
As in that proof, [Osajda and Przytycki, §1 and Theorem E](../literature/pdf/OP22.pdf#page=2), completeness, [Theorem 2.1](../literature/pdf/OP22.pdf#page=3) and the finite-orbit center give a contractible \(\mathrm{CAT}(0)\) universal cover and torsion-free fundamental group.
Indeed a finite subgroup of deck transformations fixes the unique center of a finite orbit, and only the identity fixes a point.

Choose paths \(q_A\) in a spanning tree from \(O\) to each vertex \(A\).
Change generators from edges \(e:A\to A'\) to the nonempty tree paths and the based loops \(q_A e q_{A'}^{-1}\) for nontree edges.
The tree edges have trivial based loops, and the change is invertible by solving for each original edge.
The face relations involve only the loops and \(\zeta\) after conjugation.
Killing \(\zeta\) now gives the free product of the fundamental group and a free group on tree paths.

Let \(F_0\) be the free group on the nontree loops and \(N_0\) its kernel in the map onto the fundamental group.
Each word in \(N_0\) gives a closed lifted path from a specified base lift.
Its cellular one-cycle bounds a unique finite integral two-chain because the universal cover is contractible with dimension two, using the cellular computation in C787.
Multiply the coefficient of each lifted face by the weight \(\delta_z\) of the underlying face and sum to get \(\theta:N_0\to\mathbb Z\).
Concatenation adds the cycles and thus the unique fillings, while free cancellation does not change a cycle.
This makes \(\theta\) a homomorphism, invariant under conjugation by \(F_0\) since conjugation translates the cycle by a deck transformation and the extra paths cancel.
For the oriented boundary \(a_{z,u,k} b_{i,k} a_{z,v,k+p(v-u)}^{-1}\) its value is \(\delta_z\).
The subgroup \(\{(x,-\theta(x)):x\in N_0\}\) is normal in \(F_0\times\mathbb Z\) and meets the second factor trivially.
The quotient obeys all based face relations with \(\zeta\) the image of the generator of the second factor.
Sending the tree paths to the identity therefore proves that \(\zeta\) has infinite order in \(G\).
Its cyclic subgroup is the full kernel of killing \(\zeta\) by centrality.
Since the free product obtained above is torsion-free, \(G\) is torsion-free, and in \(G_2\) the central generator has order exactly two.

### The modular matrices before batching

Put \(n_0=R S s^d\), \(m_0=S(16P)^d\).
The outer rows are indexed by \((u,b,\sigma)\), \(b\in B_0\), and the main inner positions by \((z,\sigma)\), \(z\in B\).
For \(a\in[s]\) let \(f_a(x)\) be the Lagrange polynomial on \([s]\) equal to one at \(a\) and zero at the other nodes.
It takes integer values on the nonnegative integers by the identity
\[
        f_a(x)=\binom xa\binom{s-1-x}{s-1-a},
\]
using generalized binomials.
For \(b\in B_0\) set \(f_b(z)=\prod_{\ell=1}^d f_{b_\ell}(z_\ell)\).
Let \(F\) have rows indexed by \(B\), columns indexed by \(B_0\), and entries \(f_b(z)\).
These reduce to the same interpolation formulas at every chosen prime.
For every line in any partition one has
\[
                 \sum_{z\in i} f_b(z) f_c(z)=0\bmod p.             \tag{8}
\]
Indeed the total degree \(2d(s-1)\) bounds the degree in an affine line parameter and is below \(p-1\) for large \(P\).
The field sum is zero for the constant and for each positive power below \(p-1\), as in [C786](Yin_C_A0786_v1.md#interpolation-and-the-identity).

At a prime \(p\) use the matrix \(A_{p,u}\) on \(B\) and sheets, diagonal with entries
\[
                     a_{z,u,\sigma+pu}.
\]
Write \(M_p\) for the diagonal scalar selector of \(z\in[p]^d\), and \(J\) for the diagonal with entries \(\zeta^{\delta_z}\).
Suppress the identity on the sheet index for \(F\) and the selectors.
Take a block column and a block row with respective blocks
\[
           F^{\mathsf T}A_{p,u}^{-1} M_p,\qquad
                   A_{p,v}J F.                                    \tag{9}
\]
Their product is block diagonal in the sheet variable.
In block \(u,u\), the part from replacing \(J\) by the identity vanishes by (8), using any partition before removing lines.
The rest is \((\zeta-1)I\) by interpolation on \(B_0\).
For \(u<v\), on a retained line the group label in the product equals \(b_{i,\sigma+pu}\) by (7), independently of the point.
Thus (8) kills that line.
For the reversed block the label is \(\zeta^{2\delta_z} b_{i,\sigma+pu}^{-1}\), which suffices in \(G_2\).

For each removed line, each point on it and each sheet, cancel its contribution in the given pair of distinct blocks by adding two inner positions, one per orientation.
For the orientation from \(u\) to \(v\) the extra column in the \(u\)-block on that sheet and extra row in the \(v\)-block on the same sheet have entries
\[
          -f_b(z)a_{z,u,\sigma+pu}^{-1},\qquad
                     a_{z,v,\sigma+pv}\zeta^{\delta_z} f_c(z).
\]
Use zeros elsewhere.
These positions are specific to their prime, and the total number over all primes is \(O(SP^{13})\).
Their integral lifts below will give the displayed products at their own primes and zero at the others.

It remains to lift (9) on just \(r m_0\) main positions, one copy of the inner space per list.
We first give the arithmetic estimates including the cost of the necessary integer combinations.

### Simultaneous integer operations

The following three facts will be used with polynomially many copies of each computation.
In the bounds per copy we divide the number of gates by the number of copies.
No individual copy is claimed to attain that bound in isolation.

* If \(H\ge 2\), the products of a single input by a list of at most \(H^{1/13}\) integers of bit size at most \(H\) cost \(O(H)\) gates per copy.
  This is the [digit calculation in C1099](Yin_C_A1099_v1.md#computing-the-polynomial-on-many-inputs) before evaluating monomials.
  To see the dimensions, take \(q\) the least power of two at least \(H^{1/13}\), \(D_*=q^7\), \(M=q^6\).
  Pad the coefficient list with zeros to length \(q\) and write its signed binary digits in blocks with indices \(Mi+j\) for \(0\le i<D_*\), \(0\le j<M\).
  The digit matrix indexed by (coefficient, \(j\)) and \(i\) is \(D_*\)-square.
  For \(D_*\) independent inputs \(v_l\), form \((2^{Mi}v_l)_{i,l}\) by \(O(D_* H)\) doublings, then multiply by the digit matrix.
  The [seven products in C488](Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form) cost \(O(D_*^{\log_2 7}\log(2D_*))=O(D_* H)\) gates, since \(7^7<2^{20}\).
  Recombine over \(j\) by \(O(D_*^2)\) doublings and additions.
  This proves the bound when the number of copies is a multiple of \(D_*\).

* For fixed dimension \(a\) and \(\nu>0\), convolve a variable array on \([l]^a\), \(l\) polynomially bounded in \(P\), with each of \(b\) fixed integer arrays of the same size.
  Suppose \(b\le H^{1/13}\), \(H\ge \log_2(2P)\) and the entries have at most \(H\) bits.
  Up to a common positive integer factor of size \(P^{O(1)}\) whose prime divisors are bounded independently of \(P\), all the outputs cost
  \[
                          O(l^{a(1+\nu)} H)                       \tag{10}
  \]
  per copy.
  Indeed use [the fixed-arity polynomial multiplication of C786](Yin_C_A0786_v1.md#a-linear-change-of-coordinates-on-a-line), now over the rationals with cleared interpolation.
  Choose a fixed arity \(b_0\) with \(\log_{b_0}(2b_0-1)<1+\nu\) and pad the side to a power of \(b_0\).
  On a single axis split into \(b_0\) consecutive blocks and evaluate the polynomial in the block variable at \(0,\ldots,2b_0-2\).
  The product has block degree at most \(2b_0-2\).
  Recover its block coefficients with the integer adjugate of the corresponding Vandermonde matrix and then add the overlaps.
  This multiplies the product by the positive Vandermonde determinant at each level.
  Process all axes, giving a total of \(a\lceil\log_{b_0}l\rceil\) levels and the stated common factor.
  The number of scalar positions is \(O(l^{a(1+\nu)})\), including internal levels by the geometric size ratio \((2b_0-1)/b_0>1\).
  Indeed each level replaces one axis of length \(l'\) by \(2b_0-1\) children of length \(l'/b_0\), and products to be interpolated have at most \(2^a\) times the corresponding input volume.
  The work per position uses bounded integer coefficients.
  Evaluate the variable array once for the whole list.
  The fixed leaf coefficients have \(O(H+\log P)=O(H)\) bits because the fixed evaluation matrices increase their maximum by at most a fixed factor per level.
  Use the preceding digit calculation on the \(b\) multipliers of each variable leaf with one common bit bound.
  The \(b\) output interpolations fit in (10) as well.
  Circular convolution in one variable follows by adding coefficients with the same index modulo \(l\).

* A scalar integer matrix realized by such a circuit with \(A\) inputs, \(B'\) outputs and \(s_0\) gates has a transpose circuit of cost \(O(A+B'+s_0)\).
  Start at the selected outputs with the new inputs and pass contributions along all incident incoming wires in reverse computation order, keeping the signs.
  Sum all contributions at each visited coordinate.
  Their total number is at most \(B'+2s_0\), and the resulting linear forms at the original inputs are the entries of the transpose applied to the new input.
  This applies to the whole list of copies, preserving the common scalar multiplier.

### Computing the grid transforms

Take \(\nu=10^{-7}\) in (10).
Both \(F\) and its transpose, multiplied by one common integer \(D_F\) of size \(P^{O(1)}\) with bounded prime divisors, cost
\[
                   O\big(s^{d(1+\nu)}s\log P\big)                 \tag{11}
\]
per copy.
To check this, in one variable let \(y_i=\sum_{b\in[s]} f_b(i)x_b\).
As a polynomial sequence of degree less than \(s\) it has zero \(s\)-th differences, so
\[
       \sum_{i\ge0} y_i t^i
       =\frac{\big((1-t)^s\sum_{b<s}x_b t^b\big)\bmod t^s}
                    {(1-t)^s}.
\]
Use this in all \(d\) variables.
The numerator is one ordinary convolution truncated to the \(s\)-box, using the product of the binomial coefficient arrays of the factors \((1-t)^s\) through index \(s-1\).
The output next requires convolution with the box on \([16P]^d\) of coefficients of the product of the series \((1-t)^{-s}\) in the separate variables.
Split this latter box into
\[
             \lceil 16P/s\rceil^d=O(P^{d\delta})
\]
boxes of side \(s\), padding by zeros.
Apply (10) to these simultaneous convolutions with the same numerator array, and add their translated outputs.
All fixed entries have \(O(s\log P)\) bits by the binomial formula.
With \(H\) a sufficiently large integer multiple of \(\lceil s\log_2 P\rceil\), the list size is at most \(H^{1/13}\) since \(d\delta=1/100<(1-\delta)/13\).
Adding the overlaps costs \(O(s^d P^{d\delta})\), within (11).
The product of the two clearing factors is \(D_F\).
This also proves the transpose assertion.

### Lifting and computing both factors

Use circulant matrices \(C_{g,u}\) on the sheets.
Choose their kernel coefficients in \([Q_g]\) by the Chinese remainder theorem so that for each \(p\) in list \(g\)
\[
                 (C_{g,u}x)_\sigma=x_{\sigma+pu}\pmod p.
\]
Let \(M_g\) be a scalar diagonal on \(B\) with entries in \([Q_g]\) giving \(M_p\) at each such prime.
Use \(A_{0,u}\) for the diagonal with entries \(a_{z,u,\sigma}\).
Write
\[
          \widehat C_{g,u}=D_C C_{g,u},\qquad \widehat F=D_F F ,
\]
where \(D_C\) is the common factor from (10) in dimension one for length \(S\).
It is the same for transposed circulants by using the reversed kernels.
For large \(P\), both \(D_C,D_F\) are units modulo \(Q\).
Let \(c_g\in [Q_g]\) invert \((Q/Q_g)D_C^4 D_F^2\) modulo \(Q_g\).

Use the following main blocks on the \(r m_0\) positions, with each sheet or point operation extended identically in the other variable.
\[
 \begin{split}
 U_{u,g}&=\widehat C_{g,u}\widehat F^{\mathsf T}
            A_{0,u}^{-1}\widehat C_{g,u}^{\mathsf T}
                       M_g (Q/Q_g)c_g,\\
 V_{g,v}&=\widehat C_{g,v} A_{0,v} J\widehat F
                          \widehat C_{g,v}^{\mathsf T}.
 \end{split}                                                       \tag{12}
\]
At \(p\) in list \(g\) all other lists contribute zero to the product because of \(Q/Q_{g'}\) for \(g'\ne g\).
Commuting the sheet shifts past the point operations, the unscaled conjugations take \(A_{0,u}\) to \(A_{p,u}\) modulo \(p\).
The scalar \(c_g\) cancels the remaining multipliers of the product.
Thus (12) gives exactly the product in (9) at this prime.
For the removed lines use the extra columns and rows already described, multiplying each by \(D_F\).
Multiply each such column also by an element of \([Q]\) equal to \(D_F^{-2}\) at its prime and zero at all others.
This proves the required congruences simultaneously.
All matrices and word expressions are effective.
For (2) one can compute a representative of \(Z\) without a word algorithm by enumerating consequences of the presentation until the coefficients in each entry of \(UV-D\), grouped by proved equalities, are multiples of \(Q\).
The finite support ensures termination since it suffices to find all true equalities among those words.

We now count the gates per copy.
Choose one integer bit bound \(H_C\asymp P/r\) for the kernels of all the circulants.
Both \(R\) and \(r\) are at most \(H_C^{1/13}\) for large \(P\).
For (10) with \(H_C\), and for both convolutions with the bound in (11), take the common number \(T\) of copies to be the largest required digit batch size \(D_*\), calculated with the corresponding bound at the leaves.
These sizes are powers of two polynomially bounded in \(P\), so this is a multiple of all of them.

For \(U\), the diagonal scalar multipliers before the first sheet transform in (12) cost \(O(r m_0 P)\) by binary expansion.
At each \(g,z\), apply all the transposed inner circulants for the different \(u\) to the same input by (10).
This costs
\[
                 O(r(16P)^d S^{1+\nu}H_C)=O(m_0 S^\nu P).
\]
The outer circulants must be summed over \(g\) on different inputs for each fixed \(u,b\).
This is the transpose of the simultaneous application of the transposed circulants over \(g\) on one input, so it costs
\[
                  O(R s^d S^{1+\nu}H_C)=O(n_0 S^\nu P/r).
\]
The extra input and output sizes of transposition fit these bounds since \(r,R\le H_C\).
For \(V\), apply all transposed outer circulants for a given \(v,b\) to one input and sum the inner circulants over \(v\) by transposition for fixed \(g,z\).
This gives the same two bounds.
The translations in (12) cost \(O(rR m_0)\), and \(O(rRS)\) grid transforms cost
\[
                         O(rn_0 s^{d\nu}s\log P).
\]

For the extra positions, in computing \(U\), multiply each input by its signed scalar and group label, add into slots indexed by \(u,z,\sigma\), then apply \(\widehat F^{\mathsf T}\) once per block and sheet.
For \(V\) apply \(\widehat F\) once per block and sheet, and translate the selected entries.
This costs
\[
                 O(SP^{14}+R m_0+n_0 s^{d\nu}s\log P)
\]
including zeros and adding into the main output.
In particular one need not compute a separate interpolation at each removed point.

The inner width per copy is \(m_1=r m_0+O(SP^{13})\), and multiplication by \(Q\) on these inputs costs \(O(m_1 P)\).
Take the direct sums over the \(T\) copies, grouping the outer indices first by block, so \(m=T m_1\) and \(n=T n_0\).
Since \(m_0/n_0=O(P^{-1/50+d\delta})=O(P^{-1/100})\), we have \(m/n=O(P^{-1/200})\).
Use \(S^\nu=O(P^{2\nu})\) and \(s^{d\nu}\le P^{40\nu}\).
After division by \(n_0 P\), the two terms from the outer circulants and the grid transforms are
\[
                 O(P^{-\eta+2\nu}+P^{\eta-\delta+40\nu}\log P).
\]
Both are \(O(P^{-\epsilon})\), and all other terms give at least the same saving.
This proves (1).

### Logarithms and the cost of the quotient

Eliminating \(QI_m\) gives the diagonal blocks \(QI_m\) and
\[
               Z'-UV/Q=
              \begin{cases}
                    -D/Q &\text{in }G,\\
                    -D/Q-(1+\zeta)I_n &\text{in }G_2 .
              \end{cases}
\]
This uses bounded unit triangular shears.
In \(G\) the second block is lower triangular with diagonal \((1-\zeta)/Q\).
As \(\zeta\) has infinite order, \(1-\zeta\) is injective with logarithmic integral zero by [the circle calculation of C791](Yin_C_A0791_v1.md#the-grid-in-the-original-matrix).
Thus the lower triangular block is injective by forward substitution.
In \(G_2\), the projections \((1\pm\zeta)/2\) each have trace \(1/2\), and the second block has scalar values \(-2,2/Q\) on their respective ranges.
This proves the asserted injectivity and bounded invertibility where claimed.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [the triangular formula with trace weights](../audits/literature/HS07/Yin_U001.md#block-trace-weights), the shears contribute zero logarithm and one adds the diagonal integrals with the summed trace.
This gives (3).

To see the consequence for C792 use \(G_2\).
The label counts \(a,b\) of [that claim](Yin_C_A0792_v1.md#statement) are polynomially bounded in \(P\).
Indeed the full formulas for the factors only use single point labels or their inverses, possibly times \(\zeta\), in addition to scalar matrices.
One has \(L_D\le 2\) and \(\operatorname{rk}_{G_2}D=n/2\) by the two projections.
Thus the left side in C792 (2) is at least
\[
                 (n/4-m/2)\big(\log Q-O(\log P)\big)\gg nP .
\]
On the other hand C792 (5) gives \(H(U)+H(V)=O(nP^{1-\epsilon})\) in its notation for height, since the charge of a gate is bounded.
This proves the assertion concerning absolute multipliers.

By (3), \(L(K)\ge-\mathcal P(K)\gg nP\).
The matrix \(K\) has a circuit with
\[
                    s_P+O(nP^{1-\epsilon})
\]
gates by combining the four blocks.
If \(s_P\ge nP\) then (4) and (5) are immediate.
Otherwise the circuit size parameter \(N\) is polynomially bounded in \(P\).
Under the respective hypotheses apply [C482 (3)](Yin_C_A0482_v1.md#statement) or [C491, part 2](Yin_C_A0491_v1.md#statement).
This gives
\[
          nP\ \ll\ (s_P+nP^{1-\epsilon})
                   (\log P)^2(\log\log P)^a
\]
with \(a=1\) or \(4\), respectively.
Absorbing the smaller term gives (4) and (5).

For (6), the determinant-class hypothesis covers the finitely presented universal group of [C1099](Yin_C_A1099_v1.md#summation-over-descriptions).
If the ratios \(b/H(N)\) in (6) were unbounded, a partial computable map on the strings \(1^j\), \(j\ge1\), could find an entry of ratio greater than \(4^j\) for every \(j\).
Use dovetailing and rational interval bounds on the computable real \(H(N)\), so equality cannot delay a strict witness elsewhere.
Return the presentation data and circuit of that entry.
Its term in C1099 (1) with exponent \(3+1\) would exceed \(2^j/(1+j)^4\), contradicting summability.

For our matrices in \(G\), enumerate \(P\) above a sufficiently large fixed threshold, with all possible circuits for \(Z\) and proofs of their equality to it in the presented group ring.
This is computably enumerable by the equality search used for (2).
It includes circuits realizing the minimum \(s_P\) for each \(P\).
Combine each with the specified circuits for the other blocks and include the rational lower bound \(b=nP/4\), valid by (3) and \(\log Q\ge h\log P\).
Now (6) gives (5) by the same absorption.
This leaves the question of an efficient integral computation of \(Z\) unresolved.

## Current assessment

[Selected decision](#decision-reviewed-short-factors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T14:54 |
| status | open |
| reason | The shared line construction, weighted face relations, circuits for both factors, determinant and conditional lower bounds await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both groups, cost, simultaneous congruences, logarithmic losses, consequence for label bounds and conditional lower estimates including (6). |
| argument | [Argument](#argument) | Line partitions and girth, links and central extension, interpolation, arithmetic on repeated copies, integral lifts, costs, determinants and effective search. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Number of primes in the required interval. |
| dependency | [C786](Yin_C_A0786_v1.md#decision-reviewed-many-primes) | Field sums on lines and the recursive convolution method. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Subdivision, center argument, tree generators and unique cellular fillings for the central extension, with new angles and links checked here. |
| dependency | [Osajda and Przytycki](../literature/pdf/OP22.pdf#page=2) | Flat link criterion, completeness and [Theorem 2.1](../literature/pdf/OP22.pdf#page=3) in the same scope as C787. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Seven products for a known matrix acting on many right sides. |
| dependency | [C1099](Yin_C_A1099_v1.md#decision-reviewed-program-weights) | Digit dimensions and weighted summation over descriptions in (1). |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Original cost obstruction and logarithmic integral on the infinite cyclic group. |
| dependency | [C792](Yin_C_A0792_v1.md#decision-reviewed-label-cost) | Height and label inequalities (2) and (5). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products with bounded shears. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Logarithms of bounded triangular matrices with summed trace. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition and uniform bound over all groups under individual determinant class. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Uniform bound over torsion-free groups under the hypotheses of (5). |

### Decision reviewed-short-factors

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:04 |
| status | proved |
| reason | The incidence construction and simultaneous integer transforms give the stated gate savings on both sides. The independent finding supports both group cases and all conditional estimates while leaving the integral quotient cost unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both groups, cost, simultaneous congruences, logarithmic losses, consequence for label bounds and conditional lower estimates including (6). |
| argument | [Argument](#argument) | Line partitions and girth, links and central extension, interpolation, arithmetic on repeated copies, integral lifts, costs, determinants and effective search. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Number of primes in the required interval. |
| dependency | [C786](Yin_C_A0786_v1.md#decision-reviewed-many-primes) | Field sums on lines and the recursive convolution method. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Subdivision, center argument, tree generators and unique cellular fillings for the central extension, with new angles and links checked here. |
| dependency | [Osajda and Przytycki](../literature/pdf/OP22.pdf#page=2) | Flat link criterion, completeness and [Theorem 2.1](../literature/pdf/OP22.pdf#page=3) in the same scope as C787. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Seven products for a known matrix acting on many right sides. |
| dependency | [C1099](Yin_C_A1099_v1.md#decision-reviewed-program-weights) | Digit dimensions and weighted summation over descriptions in (1). |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Original cost obstruction and logarithmic integral on the infinite cyclic group. |
| dependency | [C792](Yin_C_A0792_v1.md#decision-reviewed-label-cost) | Height and label inequalities (2) and (5). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products with bounded shears. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Logarithms of bounded triangular matrices with summed trace. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition and uniform bound over all groups under individual determinant class. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Uniform bound over torsion-free groups under the hypotheses of (5). |
| review | [R1059](../audits/reviews/Yin_R_A1059_v1.md#finding) | Entire claim, group and link checks, both orientations of the transforms, cost, logarithmic losses, effective search and all recorded inputs. |
