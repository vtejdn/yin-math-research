---
author: Yin
---
# Reducing the number of coordinates in simultaneous prime factorizations

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) the [torsion-free construction](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) disproves a bound linear in the size and logarithmic in the coefficient norm.
It leaves the analogous question in fixed size open.
The main agent and the delegates investigating prime compression and triangular elimination considered the following tests for [S25](../strategies/Yin_S_A0025.md#route) on 13 December 2026 UTC.
These are exploratory deductions, without independent review.
Use the group trace summed on the diagonal and omit zero singular values in \(\mathcal P\).

## A triangular choice of the desired output

For the common cyclic target in [C479](../claims/Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) take sufficiently large even \(N\) and \(\mathcal S=\{p\text{ prime}:\sqrt N<p\le N\}\).
Identify the infinite cyclic subgroups of the factors by successive amalgamation over the designated generators.
Equivalently, start with the direct product and use one HNN stable letter for each \(p\) to conjugate the designated generator to a single new infinite-order generator \(s\).
In the latter construction also take the direct product with \(\langle s\rangle\) before adjoining the letters.
Use the conjugated factors.
The [normal form argument in C480](../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) keeps the resulting group torsion-free.
Centrality is unnecessary in what follows.

Put \(q=\prod_{p\in\mathcal S}p\) and \(y=1-s\).
Take the largest output size \(t\), repeat and restrict the factorization at each prime, and multiply the first factor by \((q/p)^{-1}\) modulo \(p\).
For integral representatives \(L_p,R_p\) this gives
\[
             (q/p)L_pR_p\equiv y I_t\bmod p,\qquad
             b_p\le2t/p^4,\qquad b=\sum_p b_p\le 2t/N,
\]
where \(b_p\) is the intermediate size.
Take representatives between zero and \(p-1\) for the coefficients.
The total norm of the factors is polynomial in \(N\) by C479.
As in [the prime pivots in C478](../claims/Yin_C_A0478_v1.md#combining-the-congruences), concatenate \(L_p\) into \(L\) horizontally, stack \(R_p\) into \(R\), and set
\[
                 J=\bigoplus_p pI_{b_p},\qquad
                 W=LJ^{-1}R-q^{-1}yI_t .
\]
Then \(W\) is integral by reduction at each prime.

Replace the strictly upper part of \(W\) by ones on the superdiagonal and zeros above it, giving \(W'\).
The Schur complement of \(J\) in
\[
                         A=\begin{pmatrix}J&R\\ L&W'\end{pmatrix}
\]
is upper triangular with diagonal \(-y/q\).
Each diagonal is injective with logarithmic determinant \(-\log q\) by the circle formula for the infinite-order element.
Back substitution and the [triangular determinant formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) give
\[
                \mathcal P(A)=\sum_p b_p\log p-t\log q .
\]
Ordinary multiplicativity applies to the shears since the operator is injective.
The first \(t-1\) rows and last \(t-1\) columns of \(W'\) form a lower triangular matrix with identity diagonal.
Its inverse is a sum of the first \(t-1\) powers of the negative of its strictly lower part.
All these operations are integral.
Eliminating that minor gives a square integral matrix \(A'\) of size \(b+1\) with the same logarithm.
Permutations and shears have ordinary determinant one.
The coefficient norm on all entries is submultiplicative and the original norm is at most \(N^{C_0}\) for some absolute \(C_0\).
The inverse formula and the Schur expression therefore give
\[
           \log(2+\|A'\|_{\ell^1})=O(t\log N),\qquad
                  -\mathcal P(A')\ge tN/3
\]
for large \(N\), by the prime product bound in C478.
Thus this elimination spends an acceptable amount on the norm for a *fixed-size* goal.
Its remaining dimension is uncontrolled at that scale.

## A limitation of triangular submatrices

The delegate testing this elimination found a lower bound independent of the chosen strictly upper part.
Consider any block matrix with the same \(J,L,R\) and arbitrary lower right block.
Let \(n=t+b\), and suppose some submatrix of size \(n-k\) can be made lower triangular with all diagonal entries nonzero by independent row and column permutations.
Then
\[
                k\ge\min\left\{|\mathcal S|-1,\
                                    \frac{t|\mathcal S|}{t+b}\right\}. \tag{1}
\]
This test does not require the nonzero entries to be invertible.

Index the original rows and columns by the same set of \(n\) indices.
There is a pair of nonzero entries in opposite positions between every target index \(i\) and at least one pivot index in each prime block.
Indeed \((L_pR_p)_{ii}\) is nonzero modulo \(p\), so some product in that entry has two nonzero factors.
These pairs give at least \(t|\mathcal S|\) distinct undirected edges.
For an index \(v\) let \(c_v\) be its new column position or zero if omitted, and \(r_v\) its new row position or \(n-k+1\) if omitted.
A nonzero entry at \(i,j\) implies \(c_j\le r_i\).
Every pivot has \(c_v\le r_v\) by its nonzero old diagonal.

If some \(c_i>r_i\), take such an index minimizing \(r_i=j\).
It must be a target.
Of the \(k+j\) indices with \(c_v\le j\), exactly \(j-1\) have rows ending earlier than \(j\), using minimality.
Each neighbor \(\alpha\) of \(i\) satisfies \(c_\alpha\le j<c_i\le r_\alpha\), so there are at most \(k+1\) neighbors.
This proves the first bound in this case.
Otherwise all intervals \([c_v,r_v]\) are nonempty.
At every position at most \(k+1\) intervals meet, by counting how many columns have started and how many rows have ended.
The two endpoints of any edge have intersecting intervals.
Assign the edge to its endpoint with later starting position, breaking ties in a fixed order.
The other endpoint contains that starting position.
An index receives at most \(k\) edges, proving the second bound.
This proves (1), which tends to infinity since \(\log q\ge N/2\) and no prime exceeds \(N\).
The obstruction concerns taking a triangular submatrix in the displayed basis.
It leaves general integral row and column operations open.

## A common right factor for the marked-line blocks

Another proposed reduction was to specialize the [sums of line matrices in C479](../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra) to one line, sharing the right factor across several rectangles before specializing.
The delegate testing a fixed output size found the following counting obstruction.
It applies when the left and right lists are actual germs of the triangle complex with the indicated identifications.

Consider \(R\) tip rows and \(R\) tip columns.
Partition the selected rectangles into \(r\) nonempty classes with a common right list of length \(T_j\) in each class at each column tip and disjoint left lists of total length \(s_j\) at each row tip.
Use the full product of each left and right list, so the total number of incidences at a fixed pair of tips is \(E=\sum_j s_j T_j\).
Suppose the incidence labels and class membership are the same across tip pairs, with the permutations of list positions allowed in (4) of C479.
Assume the link graphs at all tips have no parallel edges and no four-cycles.
Use nonzero weights on every selected rectangle.
To isolate one label by cancellation of the others, each label occurring once must be the selected one.
In this test each label occurs at most once in any rectangle.
If the multiplicity of a label is \(d_i\ge2\), assign weight \(1/(d_i-1)\) to each ordered pair of distinct incidences with that label.
Let \(M_{jh}\) sum these weights for pairs from classes \(j,h\).
The total is at least \(E-1\).

At a fixed row tip, these ordered pairs, repeated over the \(R\) column tips, give ordered pairs of left germs.
The two members of a pair are distinct because parallel edges are forbidden.
No ordered pair can recur through another middle germ of a line, by the four-cycle condition.
The same middle germ cannot give a second occurrence by the absence of parallel edges.
Since weights are at most one this gives \(R M_{jh}\le s_j s_h\).
Doing the same at a fixed column tip gives \(R M_{jh}\le T_j T_h\).
Consequently
\[
         R(E-1)\le\sum_{j,h}\sqrt{s_j T_j s_h T_h}\le rE .
\]
For \(R\ge2\) and side lengths at least \(R\), \(E\ge R^2\) forces \(r\ge R\).
Thus the proposed sharing cannot yield the desired compression while those link conditions are maintained.
More general linear dependencies between right lists are outside this count.

## What would give a fixed-size estimate

A different sufficient input would be a fixed square size \(k\) and integral matrices \(V_N\) of regular rank at most \(k-\delta\) for some fixed \(\delta>0\), with left inverses modulo every \(p\in\mathcal S\).
Assume polynomial bounds on the coefficient norm of \(V_N\) and on the total support of each modular left inverse, with arbitrary group labels.
For representatives \(U_p\) of the inverse multiplied by \((q/p)^{-1}\), set
\[
                      B_N=q^{-1}I_k-\sum_p p^{-1}U_p V_N .
\]
The same congruences make \(B_N\) integral and its coefficient norm is polynomial in \(N\).
It acts by \(q^{-1}\) on \(E_N=\ker V_N\).
The [kernel calculation in C469](../claims/Yin_C_A0469_v1.md#an-integral-test-confined-to-a-kernel) on the block matrix with diagonal \(V_N^*V_N\) and upper right block \(B_N\) gives the omitted-zero logarithm
\[
             2\mathcal P(V_N^*V_N)-\dim_G(E_N)\log q
                  \le O_k(\log N)-\delta N/2 .
\]
The identity there uses only the bounded triangular calculation, independently of its later application assuming the determinant bound.
The matrices have size \(2k\).
The existence of a single \(V_N\) working simultaneously at those primes is the unproved part.
