---
author: Yin
---

# A size obstruction to reproducing the singular law of cubic covers

A delegated researcher for Yin investigated this question on 26 December 2026 UTC on the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
To transfer the large negative logarithms of [C1222](../claims/Yin_C_A1222_v1.md#statement), one might use the cubic covers of [C1484](../claims/Yin_C_A1484_v1.md#prescribing-the-logarithms) and allow arbitrary unitary changes of coordinates in a finite tracial algebra.
This removes the graph identifications used for [C1978](../claims/Yin_C_A1978_v1.md#full-restrictions-and-windows) and the need for changes defined in every representation as in [C1621](../claims/Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test).
There is an obstruction on the singular law itself.
The first moment differing from that of the tree would have to satisfy a divisibility condition coming from torsion-freeness.
The obstruction tolerates errors much larger than the mass one wants to transfer.
I checked this calculation and strengthened the density-one estimate to a quantitative lower tail bound for the required size.

## Statement

Use regular traces and write \(\mu_X\) for the probability law of \(|X|\), including zero, with the summed matrix trace divided by the matrix size.
Put \(F_X(t)=\mu_X((t,\infty))\) for \(t\ge0\).
Use the actual last edge replacements in [C1484](../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements), with \(g=\lfloor\kappa\log L\rfloor\) as chosen there, and let \(B\) be the resulting biadjacency.
Fix \(K\ge1\).
There are absolute \(c,C>0\) with the following property.
For every sufficiently large integer \(J\) and \(1\le u\le\log J\), exclude at most \(CJ\exp(-c\sqrt u)\) integers \(g\) from \([J,2J]\).
For every remaining \(g\), if \(Y\in M_k(\mathbb ZG)\) for any torsion-free group \(G\), \(\|Y\|_{\ell^1}\le K\) in the total coefficient convention of the Task and
\[
  F_Y(t+\delta)\le F_B(t)+\delta,\qquad
  F_B(t+\delta)\le F_Y(t)+\delta\qquad(t\ge0),\qquad \delta=L^{-1/8},
                                                                  \tag{1}
\]
then \(k\ge c g e^{-u}\).
The exceptional sets depend only on \(J,u\) and the edge replacements, and the threshold for \(J\) may depend on \(K\).
In particular, for any prescribed \(\omega(g)\to\infty\), on a set of positive integers \(g\) of natural density one we have \(k\ge c g/\omega(g)\).
One can take \(\omega(g)=\log\log(e^e+g)\).
Exact equality of the singular laws forces the same bound without any \(K\).
The estimate is uniform over the original cubic multigraph and its labels for this last replacement.

For the indicator of the first unit interval in C1484 put \(p=\mu_B([0,e^{-L/2}])\).
Then \(Lp\rightarrow\infty\) but \(p=O(L^{-1/4})\).
Indeed the integral approximation of the decreasing list gives \(p=(1+o(1))D/N\), since a mismatch across height \(1/2\) costs at least \(1/2\) per unit of length.
The upper bound on \(N/(DL)\) in C1484 gives the first conclusion.
For the second, the [direct sum in C1222](../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together) uses \(hj\) blocks of size at least \(n\), with \(D=nj\) and \(h=\lceil L^{1/4}\rceil\).
Each block retains the \(n\) inputs and the graph construction only increases size.

Suppose two realizations preserving the normalized laws in a common finite tracial algebra differ, after arbitrary left and right unitaries, by the sum of an operator of normalized rank \(\rho\) and one of norm at most \(\epsilon\).
Then (1) holds whenever \(\max(\rho,\epsilon)\le\delta\).
Indeed intersect the spectral space of one modulus above \(t+\epsilon\) with the kernel of the rank error and the spectral space of the other modulus through \(t\).
The intersection vanishes by the norm bound, giving the two inequalities by dimension.
With \(Y\) injective, \(\rho\le p/2\) and \(\epsilon\le e^{-L/3}\), the same comparison would give at least \(p/2\) of positive singular mass on \(Y\) through \(2e^{-L/3}\).
Consequently \(\mathcal P_G(Y)/k\le\log^+ K-(p/2)(L/3-\log 2)\) would tend to minus infinity.
Thus (1) excludes this way of passing to fixed size even with a substantial margin for the errors.

The [single-sided test below](#a-test-using-only-the-low-space) instead allows the rest of the distribution to change.
Its sufficient condition (6) does not follow from the construction.

## Argument

### The first excess over the tree

Write \(\ell=2^m\) for the number of vertices on one side of the finite Cayley graph used in C1484, \(2s\) for its actual girth and \(b\) for the number of shortest simple cycles containing a given edge, counted without orientation.
Edge transitivity gives a common \(b\ge1\).
The ball of radius \(s-1\) is a tree, hence \(3\cdot 2^{s-1}-2\le2\ell\) and \(s\le m\) for large \(m\).
Also \(s>g/2\) and \(m=O(g)\).
We have \(b\le 2^s\).
Fix the initial directed edge of a cycle.
There are at most \(2^{s-1}\) first halves and at most two possible return halves for each midpoint and first half.
Indeed distinct length \(s\) paths without immediate reversals between these endpoints are internally disjoint by girth, and the degree is three.

For any \(Z\) put \(M_j(Z)=\int x^{2j}\,d\mu_Z(x)\).
Let \(T=1+a+b'\) for the generators \(a,b'\) of the free group of rank two.
Its bipartite graph is the cubic tree, by contracting the identity matching to get the free Cayley tree.
The [replacement in C1483](../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) gives
\[
     M_j(B)=M_j(T)\quad(1\le j<s),\qquad
     M_s(B)-M_s(T)=\frac{3b(3\ell-2s)}{1+3\ell}.                   \tag{2}
\]
Indeed each original edge is replaced by a copy with one edge deleted, attached by two new edges.
Crossing such a copy requires at least \(2s+1\) steps including the attachments.
A simple cycle of length at most \(2s\) stays inside one copy, where all labels are identities.
The original finite Cayley graph has \(3\ell b/(2s)\) shortest cycles by counting their edges, and deletion removes precisely \(b\).
For \(q\) old vertices per side there are \(3q\) copies and \(2q(1+3\ell)\) vertices in total including the old ones.
Each surviving cycle supplies \(4s\) rooted oriented walks.
All closed walks of length at most \(2s\) except these reduce by immediate reversals to the empty walk and contribute exactly the tree counts, as seen by lifting to the cubic tree.
This count applies in the group cover because each displayed cycle lifts closed and projections preserve nonbacktracking.
The normalized adjacency moment equals the indicated singular moment by taking its two diagonal blocks, proving (2).

If \(M_j(Y)=M_j(B)\) for \(1\le j\le s\), apply [C1894 (5)](../claims/Yin_C_A1894_v1.md#a-trace-restriction-from-torsion-freeness) to \(Y^*Y\) and \(k\) copies of \(T^*T\).
The quotient of the two integer series with constant term one has integer coefficients.
Its coefficient at degree \(s\) is \(-k(M_s(B)-M_s(T))/s\) by equality at the preceding degrees.
Thus, writing \(d=1+3\ell\),
\[
                  ds\mid 3kb(3\ell-2s).
\]
In particular
\[
       k\ \ge\ \frac{ds}{3b\,\gcd(d,2s+1)\,\gcd(s,3\ell)}.          \tag{3}
\]
Here \(\gcd(ds,3\ell-2s)\) is at most the product of the two displayed greatest common divisors.
This use of the formal determinant is where the group being torsion-free matters.

### A quantitative estimate on the denominator

Put \(z=m-s\) and
\[
        D_z(m)=\gcd(1+3\cdot 2^m,2s+1)\,\gcd(s,3\cdot 2^m).
\]
Since \(b\le2^s\), (3) gives \(k\ge c s 2^z /D_z(m)\).
For \(z\ge 2\log_2 m\), use \(D_z(m)\le(2s+1)s\) to obtain \(k\gg s\).
We claim that for \(M\le m\le 2M\), outside at most \(CM\exp(-c\sqrt u)\) integers \(m\), simultaneously
\[
          D_z(m)\le e^u 2^z,\qquad
                   0\le z\le 2\log_2(2M),\ z\in\mathbb Z .          \tag{4}
\]
Here \(1\le u\le 2\log M\).
In this range of \(z\) we use only large \(M\), so \(s=m-z>0\).

Fix \(z\) and put \(h=u+z\log 2\), \(A=\exp(4+\sqrt h)\).
Write \(n_A\) for the part of a positive integer \(n\) supported on primes at most \(A\), including their full exponents.
For \(\gamma=1/(2\log A)\) and every \(B\ge1\),
\[
 \frac1B\sum_{n\le B} n_A^\gamma
        \le \prod_{p\le A}\frac{1-p^{-1}}{1-p^{\gamma-1}}\le C .
\]
Indeed expand \(n_A^\gamma\) as a sum over its divisors with multiplicative weights \(w(1)=1\) and \(w(p^j)=p^{j\gamma}-p^{(j-1)\gamma}\).
The weights are positive, and each divisor \(b\) occurs at most \(B/b\) times, giving the product.
The logarithm of the product is at most \(C\gamma\sum_{p\le A}(\log p)/p\), since \(p^\gamma\le e^{1/2}\) and \(p^{\gamma-1}\) is uniformly below one.
The sum is at most \(2\log A\) by using \(\lfloor A/p\rfloor\ge A/(2p)\) and \(\sum_{p\le A}\lfloor A/p\rfloor\log p\le\log(\lfloor A\rfloor!)\).
Thus the count of \(m\) with either \(s_A\) or \((2s+1)_A\) exceeding \(e^{h/2}\) is at most \(CM\exp(-c\sqrt h)\) by the power estimate with \(B=4M+1\).

The second divisor in \(D_z(m)\) uses only \(2,3\).
For \(p>A\) prime put \(r_p=\operatorname{ord}_p(2)\).
Divisibility of \(1+3\cdot2^m\) by \(p\) restricts \(m\) to at most one class modulo \(r_p\).
Divisibility of \(2s+1\) by \(p\) restricts it to one class modulo \(p\), coprime to \(r_p\) since \(r_p\mid p-1\).
Thus both hold for at most \(M/(p r_p)+1\) integers \(m\) in the interval.
We have
\[
                           \sum_{p>A}\frac1{p r_p}\le C A^{-1/4}.
\]
For \(r_p\ge p^{1/4}\) compare with the sum of \(n^{-5/4}\) over all integers beyond \(A\).
For the other primes in \([P,2P)\) the sum of \(\log p\) is at most
\(\sum_{1\le i\le (2P)^{1/4}}\log(2^i-1)=O(P^{1/2})\).
Divide by \(P\) and sum over dyadic intervals starting at \(A\).
Consequently the number of exceptions from \(A<p\le M^{2/3}\) is at most \(CM\exp(-c\sqrt h)+M^{2/3}\).

For \(p>M^{2/3}\), put \(2s+1=ap\), so \(a=O(M^{1/3})\).
If this prime divides the first divisor then
\[
       9\cdot 2^{ap}=9\cdot2^{2m+1-2z}\equiv2^{1-2z}\pmod p.
\]
Powers with negative exponents here use the multiplicative group.
Thus \(p\) divides \(9\cdot 2^{a+2z}-2\) by Fermat's congruence.
This nonzero integer has \(O(a+z+1)\) distinct prime factors and each such \(p\) determines \(m\) for fixed \(a,z\).
Summing over \(a\) gives \(O(M^{2/3}+M^{1/3}(z+1))\) exceptions.

Outside the excluded sets \(D_z(m)\le s_A(2s+1)_A\le e^h\).
Sum the estimates over \(z\), using \(\sqrt{u+z\log2}\ge c(\sqrt u+\sqrt z)\).
The contributions polynomially smaller than \(M\) are absorbed uniformly for \(u\le2\log M\), proving (4).

The exponent \(m=m(g)\) is strictly increasing.
In the notation of C1484, denote the exponent of the modulus by \(v\), so \(2^v>5^g+1\) with \(v\) minimal.
It increases strictly with \(g\).
The product of two reflections \(S_1 S_2=I+J\) has
\[
       J=\begin{pmatrix}2&-2&6\\2&-2&2\\0&0&0\end{pmatrix},
       \qquad J^2=\begin{pmatrix}0&0&8\\0&0&8\\0&0&0\end{pmatrix},
       \qquad J^3=0 .
\]
For \(r=2^{v-1}\) the power \((I+J)^r=I+rJ+\binom r2 J^2\) is the identity modulo \(2^v\), but the upper left entry differs from one by \(2^v\).
Thus the reduction from the next modulus has nontrivial kernel.
As the groups are generated by reductions of the same three matrices, the reduction is surjective, proving strict growth.
Since \(g/2<s\le m=O(g)\), the interval \(J\le g\le2J\) uses only a bounded number of dyadic ranges \(M\le m\le 2M\) with \(M\asymp J\).
Strict increase transfers the count in (4), giving \(k\ge cge^{-u}\) outside at most \(CJ\exp(-c\sqrt u)\) exceptions.
For the density assertion take dyadic \(J\) and \(u\) the smaller of \(\log J\) and the infimum of \(\log\omega(g)\) over the interval.
It tends to infinity, so the exceptional count is \(o(J)\) and summing the dyadic bounds gives natural density zero.
This completes the proof for exact equality through degree \(s\).

### From approximation to exact moments

Assume \(k\le g\), since otherwise the size bound already holds.
For laws satisfying (1) and supported on \([0,R]\) with \(R\ge1\),
\[
          |M_j(Y)-M_j(B)|\le \delta (1+2j)R^{2j}.                  \tag{5}
\]
Indeed integrating the tails compares the \(2j\)-th moment of \((x-\delta)_+\) on either law with the moment of \(x\) on the other plus \(\delta R^{2j}\).
Removing the shift costs at most \(2j\delta R^{2j-1}\).

First take \(R=\max(K,3)\) and \(j=\lceil\log(2k)/\log(10/9)\rceil\).
Here \(j=O(1+\log g)<s\) and the right side is \(o(1/k)\) since \(K\) is fixed and \(g=O(\log L)\).
The first equality of (2) is integral and \(M_j(Y)\in k^{-1}\mathbb Z\), so \(M_j(Y)=M_j(T)\le9^j\).
The sum \(h\) of the squared integer coefficients in any column of \(Y\) satisfies \(h^j\le k M_j(Y)\), by Jensen's inequality for the spectral measure of \(Y^*Y\) at that column and the identity group vector.
The same holds for each row by using \(YY^*\).
Thus \(h<10\), and integrality bounds each absolute row and column sum by nine.
In particular \(\|Y\|\le9\) by Cauchy–Schwarz.

Now apply (5) with \(R=9\) through \(j=s\).
Since \(s\le m\), \(9^{2s}\le\ell^7\).
By the choice in [C1484](../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list), \(\ell\le L^{\eta/4}\) with \(\eta=10^{-10}\).
It follows that \(kd\delta(1+2s)9^{2s}=o(1)\).
At every tested degree the difference of the moments belongs to \((kd)^{-1}\mathbb Z\) by (2).
It vanishes, and (3) proves the stated obstruction.

### A test using only the low space

The first discrepancy (2) occurs also on the finite base of the cover, whose invertible integral biadjacency has nonnegative logarithm.
Thus this argument detects a failure of the proposed transfer and gives no upper bound for the small singular mass of an unrelated fixed template.
It leaves the exceptions in \(g\), changes to the replacement, the original pencils before replacement, and comparisons of only part of the spectrum open.
In particular it gives no conclusion against the infinite supports of [C1995](../claims/Yin_C_A1995_v1.md#the-shifts).

A different test would allow all singular values outside the desired small space to change.
For the same \(B\) on \(\Gamma\), seek a torsion-free overgroup \(G\), an injective scalar \(Y\in\mathbb ZG\) of bounded total coefficient sum and \(N\) representatives of distinct left cosets of \(\Gamma\).
Let \(W\) be the isometry mapping each coordinate over \(\Gamma\) to its coset by left translation.
Write \(Z=YW\) in the occupied output cosets, keeping all outputs.
Instead of matching \(B\) by this rectangular matrix, test its rows \(z_i\) by
\[
           \frac1N\sum_i \|z_i B^{-1}\|_{2,\Gamma}^2\le e^{L/4}.     \tag{6}
\]
Here the squared norm sums the group traces of squared moduli over the entries.
Each row with a short expression in the rows of \(B\) can be tested using the coefficients of that expression.
No output copy or sign pattern is prescribed, unlike the excluded [two-copy realization in C1947](../claims/Yin_C_A1947_v1.md#two-copies-of-each-output).

Indeed put \(P=\mathbf1_{[0,e^{-L/2}]}(|B|)\), \(Q=\mathbf1_{[0,e^{-L/4}]}(|Y|)\).
By (6) and \(\|BP\|\le e^{-L/2}\), the sum of the squared \(L^2\) norms of the entries of \(YWP=(ZB^{-1})BP\) in coset coordinates is at most \(Ne^{-3L/4}\).
Since \(|Y|^2\ge e^{-L/2}(1-Q)\), the summed trace of \(PW^*(1-Q)WP\) is at most \(Ne^{-L/4}\).
The summed trace of \(W^*QW\) is \(N\tau_G(Q)\) by right translation, and dominates that of \(PW^*QWP\).
It follows that \(\tau_G(Q)\ge p-e^{-L/4}\).
This would disprove uniformity, provided (6) held along an unbounded sequence with fixed coefficient bound.
The first unresolved step is to realize a simultaneous collection of rows of such low cost by a bounded number of translations, each acting on every input coset.
The moment obstruction concerns the whole normalized law and does not settle this one-sided test.

## Current assessment

[Selected decision](#decision-reviewed-first-excess)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:51 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation and exact obstruction including normalization and exceptional integer ranges, cost on the indicator and the separate sufficient transfer by (6). |
| argument | [Argument](#argument) | All arguments (1)–(6), shortest cycles, arithmetic distribution and transfer to the parameter g, moment estimates and projection comparisons. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Last finite Cayley graph, edge orientations and cutoff, size, invertibility and normalized list comparison. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The last edge substitution on the cubic graph and its labels. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The h times j direct summands, retained coordinates and trace units for the indicator function. |
| dependency | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | The integer formal determinant on torsion-free groups in (5), used at the first discrepancy. |
| support | [C1978](Yin_C_A1978_v1.md#full-restrictions-and-windows) | Earlier transfer by graph identification, for comparison. |
| support | [C1621](Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test) | Previous comparison imposing requirements beyond the regular trace. |
| support | [C1947](Yin_C_A1947_v1.md#two-copies-of-each-output) | Different test with specified doubled rows. |
| support | [C1995](Yin_C_A1995_v1.md#the-shifts) | Scope of comparison with the infinite support examples. |

### Decision reviewed-first-excess

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:00 |
| status | proved |
| reason | I accept the divisibility, exceptional set and stability arguments and the sufficient test in (6). The size estimate concerns the specified last replacements outside the exceptional parameters. It does not exclude retaining just their low singular spaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation and exact obstruction including normalization and exceptional integer ranges, cost on the indicator and the separate sufficient transfer by (6). |
| argument | [Argument](#argument) | All arguments (1)–(6), shortest cycles, arithmetic distribution and transfer to the parameter g, moment estimates and projection comparisons. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Last finite Cayley graph, edge orientations and cutoff, size, invertibility and normalized list comparison. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The last edge substitution on the cubic graph and its labels. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The h times j direct summands, retained coordinates and trace units for the indicator function. |
| dependency | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | The integer formal determinant on torsion-free groups in (5), used at the first discrepancy. |
| support | [C1978](Yin_C_A1978_v1.md#full-restrictions-and-windows) | Earlier transfer by graph identification, for comparison. |
| support | [C1621](Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test) | Previous comparison imposing requirements beyond the regular trace. |
| support | [C1947](Yin_C_A1947_v1.md#two-copies-of-each-output) | Different test with specified doubled rows. |
| support | [C1995](Yin_C_A1995_v1.md#the-shifts) | Scope of comparison with the infinite support examples. |
| review | [R1966](../audits/reviews/Yin_R_A1966_v1.md#finding) | Independent check of the full statement and argument, including the conditional transfer and direct inputs. |
