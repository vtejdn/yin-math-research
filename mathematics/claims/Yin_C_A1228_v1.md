---
author: Yin
---
# Prescribing logarithmic tails in an elementary amenable group

One positive integral group ring element can have any prescribed critical logarithmic moment strictly between one and two.
At the critical order one can prescribe convergence or divergence, even within a single finitely generated elementary amenable group for a countable list of examples.
The only finite subgroups needed are elementary abelian \(2\)-groups.

This is my deduction for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
It uses [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) and [C1226](Yin_C_A1226_v1.md#statement).
A random interval implements the sum in C1223 by two triangular inverses.
A commutator tests which positions in that interval have been selected.
When the test fails, the square of the commutator gives an exponentially small upper bound on the unwanted spectral mass.
This lets the group relations determine the tail even when all coefficients and the formal word are fixed.

## Statement

Let \(\tau\) denote the group trace.
For a positive injective element \(B\) put
\[
        F_B(t):=\tau(\mathbf 1_{(0,e^{-t})}(B)),\qquad
        D_p(B):=\tau((\log^- B)^p)\quad(p>0),
\]
where \(\log^- x=\max(0,-\log x)\).
Use \(\asymp\) for two-sided bounds by fixed positive multiples for all sufficiently large arguments.

Fix \(1<p<2\).
Let \(h:[0,\infty)\rightarrow(0,\infty)\) be measurable and satisfy
\[
             |\log h(u)-\log h(v)|\le C(1+|u-v|)
                         \quad(u,v\ge0).                              \tag{1}
\]
There are a finitely generated elementary amenable group \(G\) and a single \(x\in\mathbb ZG\) such that \(B=x^*x\) is injective and
\[
               F_B(t)\asymp t^{-p} h(\sqrt{\log t}).                   \tag{2}
\]
Every finite subgroup of \(G\) is elementary abelian of exponent dividing two.
In particular \(D_r(B)\) is finite for \(0<r<p\) and infinite for \(r>p\), while
\[
             D_p(B)<\infty
                 \quad\Longleftrightarrow\quad
                    \int_1^\infty u h(u)\,du<\infty .                \tag{3}
\]
Examples include \(t^{-p}(\log t)^b\) for any real \(b\), with finiteness at equality precisely for \(b<-1\).

For \(p\) in any fixed compact subinterval of \((1,2)\), one fixed integral word \(x\) works by varying the marking of the groups.
Here an integral word means an element of the integral group ring of a free group on a fixed finite set.
All the quantities on the right of (2) may also be prescribed for a countable list of pairs \((p,h)\), with a single \(G\) and one element for each pair, allowing \(p\) to range over the entire open interval.
One can take \(G\) with decidable word problem for the list of all rational \(p\in(1,2)\) and rational powers \(b\) of \(\log t\).
For a general list we make no effectiveness assertion.

## Argument

### The weights of the depths

Put \(a=p-1\).
Use \(Y_N,F_N,G_a,\Lambda,I,\kappa,\beta,a_*\) of [C1226 (1)](Yin_C_A1226_v1.md#statement), in particular
\[
  \Lambda(a)=\log(\pi a/\sin(\pi a)),\quad
  v=\Lambda'(a)>0,\quad q=e^{-\Lambda(a)},\quad
  \kappa(a)+\beta(a)=1/2.
\]
We first show that for positive weights satisfying
\[
       w_N\asymp q^N (N+1)^{-\kappa(a)} h(\sqrt{vN}),
\]
one has
\[
           \sum_{N\ge0} w_N F_N(t)\asymp t^{-p}h(\sqrt{\log t}).        \tag{4}
\]
The same conclusion holds when finitely many of the weights vanish.
It is enough to prove this for \(t=e^s\), \(s\) large.

For \(b\in(0,1)\), [C1223 (12)](Yin_C_A1223_v1.md#upper-estimates-by-powers) gives
\[
            F_N(e^s)\le 2e^{-s} R_N(e^s/2)
                         \le C_b e^{-(1+b)s+N\Lambda(b)} .
\]
Use \(b>a\) for \(N<s/(2v)\) and \(b<a\) for \(N>2s/v\), with both sufficiently close to \(a\).
In both ranges
\[
      (a-b)s+N(\Lambda(b)-\Lambda(a))\le -c(s+N)
\]
for some \(c>0\), by the derivative at \(a\).
The factors from (1) cost at most \(\exp(O(1+\sqrt N+\sqrt s))\).
The contribution of these two ranges divided by the right side of (4) tends to zero.

In the middle range let \(z=s/N\in[v/2,2v]\) and \(d=|N-s/v|\).
The function \(I(z)-az+\Lambda(a)\) and its first derivative vanish at \(v\), and its second derivative is \(1/\Lambda''(a_*(z))\), bounded above and below by positive constants there.
Thus \(N(I(z)-az+\Lambda(a))\asymp d^2/s\), with zero on both sides at equality.
The smooth function \(\beta(a_*(z))\) differs from \(\beta(a)\) by \(O(d/s)\).
Also \(|\sqrt{vN}-\sqrt s|=O(d/\sqrt s)\).
By [C1226 (1)](Yin_C_A1226_v1.md#statement), each summand of (4), divided by the claimed order, is bounded above by
\[
       C s^{-1/2}\exp(-c d^2/s+C d/\sqrt s + C d\log(s)/s).
\]
For \(d\le\sqrt s\) it is bounded below by \(c' s^{-1/2}\).
These estimates prove (4) by summing first over this central range and then over bands of width \(\sqrt s\) in the upper bound.

### Choosing the allowed positions

Choose a dyadic number \(q_0\in(q,1)\) and an integer \(k\ge1\) such that \(q_0 2^{-k}<q\).
Uniform choices exist on each indicated compact interval of \(p\)'s.
We can prescribe integers \(m(0)=0\), \(0\le m(n+1)-m(n)\le k\), so that
\[
       q_0^n 2^{-m(n)}\asymp q^n n^{-\kappa(a)}h(\sqrt{vn})
                   \qquad(n\ge1).                                    \tag{5}
\]
Indeed replace \(\log h\) by the linear interpolant of its values at the integers.
By (1) this changes the function by a bounded amount and gives a Lipschitz function \(H\).
Use the integer part of
\[
        \frac{n\log(q_0/q)+\kappa(a)\log n-H(\sqrt{vn})}{\log 2}.
                                                                        \tag{6}
\]
Successive real differences tend to a number in \((0,k)\).
For a sufficiently large starting index \(n_0\) the integer value is between zero and \(kn_0\) and all subsequent increments are allowed.
Interpolate the finite initial segment by allowed integer increments.
At position \(j\ge0\), forbid the first \(m(j+1)-m(j)\) of the \(k\) independent fair bits.
With \(n\) positions the probability that all forbidden bits are zero is exactly \(2^{-m(n)}\).

### One group for the tests

Index the list of examples by \(r=1,2,\ldots\), allowing a single example.
Let \(\mathcal D\subset\mathbb Z^3\) consist of all triples \((j,r,i)\) such that bit \(i\) at position \(j\) is forbidden in example \(r\).
Use symbols \(a_u,b_u\) for \(u\in\mathbb Z^3\).
Require the \(a\)'s to commute among themselves and the \(b\)'s likewise.
For \(w-u\in\mathcal D\) require \([a_u,b_w]=a_u b_w a_u^{-1}b_w^{-1}\) to be an independent central generator \(z_{u,w}\).
All remaining pairs commute.

Explicitly take the direct sum of the free abelian groups on the three sets of symbols, with multiplication
\[
  (A,B,Z)(A',B',Z')
    =(A+A',B+B',Z+Z'+(A_u B'_w)_{w-u\in\mathcal D}).
\]
Bilinearity gives associativity, and inversion is obtained by solving the three triangular equations.
This two-step nilpotent group is torsion-free by projection to its first two coordinates and then restriction to the third.
Translation of the indices defines an action of \(\mathbb Z^3\), since the condition uses only the difference.
Take the semidirect product \(J\) by this action.
It is torsion-free solvable and generated by \(a_0,b_0\) and three translations, since all the central coordinates are commutators.
Let \(d\) denote translation by \((1,0,0)\).

In example \(r\) write
\[
        A=a_{(0,-r,0)},\qquad B_i=b_{(0,0,i)}\quad(1\le i\le k).
\]
For \(n\) successive vectors of bits \(\omega_l=(\omega_{l,i})_{i=1}^k\) consider the group elements
\[
       C_n=\left(\prod_i B_i^{\omega_{n,i}}\right)d
             \cdots\left(\prod_i B_i^{\omega_{1,i}}\right)d,\qquad
       P_n=C_n d^{-n},                                                \tag{7}
\]
with \(C_0=1\).
In \(P_n\) the vector \(\omega_{n-j}\) contributes at position \(j\).
Consequently \([A,P_n]\) is the identity exactly when all the forbidden bits are zero.
Otherwise it has infinite order, since its nonzero central coordinates are distinct.
For independent fair bits the success probability is \(2^{-m(n)}\).
Set
\[
                         D_n=A P_n-P_n A.
\]
At success \(D_n=0\).
At failure \(|D_n|\) has the law of \(|1-z|\) for Haar probability on the unit circle.
Indeed multiplication by the unitary \(P_n A\) preserves the singular law and every nonzero power of the commutator has trace zero.
In particular the probability of \(|D_n|^2<e^{-t}\) is at most \(C e^{-t/2}\) for \(t\ge0\), uniformly in the failure and the length.

### Intervals with independent bits

Take the direct product of \(J\), the two-generator torsion-free elementary amenable group \(K\) of [C1223 (1)](Yin_C_A1223_v1.md#realization-in-two-generators), and \(C_2\wr\mathbb Z^2\).
Use \(S\) for the first coordinate shift in this last factor.
The lamps in different rows of the second coordinate supply independent bits at each height along \(S\).
Explicitly the lamp \(c\) gives the projection \((1+c)/2\) of trace \(1/2\).
Products of specified bit projections at distinct sites have trace \(2^{-m}\) for \(m\) specifications, by expansion at the identity.
Take a projection \(e\) for a start, of probability \(1-q_0\), formed as a sum of disjoint bit patterns on finitely many rows at height zero.
Use disjoint additional rows for \(k\) fair bits.
All these projections have rational coefficients.

One can calculate the trace on a line with site variables given by these independent bits, \(S\) shifting from height \(i\) to \(i+1\), and the \(K,J\) coefficients acting in their group algebras.
Choose the indexing of the lamp samples so conjugation by \(S\) translates the site functions accordingly.
Indeed the expected diagonal at height zero, with the product group trace on the other factors, gives the group trace on every word.
A nonzero final height contributes zero, and at height zero the bit expansion just verified applies.
For bounded matrices of such operators equality of the measures of the squared moduli follows by polynomial approximation on a common compact interval.

Almost surely the line splits into finite intervals from one start up to but excluding the next.
On each such interval write the sites as \(0,\ldots,n\), and set
\[
                 L=(1-e)S,\qquad f=1-L^*L .
\]
Then \(L\) is the forward shift killed at the last site and \(f\) marks the last site.
Only the bit projections, \(L,L^*\), and coefficients on \(K,J\) will occur after this step.
For any spectral count of a matrix preserving the intervals, the trace is the sum of the expected **summed** counts on these intervals, weighted by
\[
                            (1-q_0)^2 q_0^n,\qquad n\ge0 .             \tag{8}
\]
For each possible position of the origin in \(0,\ldots,n\), the corresponding two starts and \(n\) nonstarts have this probability.
Summing the origin diagonals over those positions gives the stated trace.
The other rows retain their independent fair bits.
In particular \(\sum_{n\ge0}(n+1)(1-q_0)^2q_0^n=1\).

### The three transfers

If \(U\) is a diagonal field of unitaries given by a fixed function of the additional bits and the other group labels, \(1-U L\) is unit triangular on each interval.
Its inverse there is the sum of powers through degree \(n\), of norm at most \(n+1\).
Thus \(f(1-U L)^{-1}e\) transports a vector from first to last site by the product of the \(n\) corresponding unitaries, the last on the left.
Return to the first site with \(E=e(1-L^*)^{-1}f\).
Every inverse in these transfer formulas is taken on finite intervals.
It will be eliminated from the final group ring element.

First, taking \(U\) to be the indicated product of \(B_i\)'s followed by \(d\) in (7) gives \(C_n\) after return by \(E\).
Second, taking \(U=d^{-1}\) gives \(d^{-n}\).
These two transfers, with multiplication in that order on the start corner, give \(P_n\), hence also \(D_n\).
Third, using the generators \(v_0,s\) of \(K\), take
\[
               T=E f(1-sL)^{-1}(1+v_0sL)^{-1}e .
\]
Its start entry is
\[
             T_n=\sum_{i=0}^n s^{n-i}(-v_0s)^i
                 =\begin{cases}
                    1 & n=0,\\
                    Y_{n-1}s^n & n\ge1
                   \end{cases}
\]
by [C1223 (1)](Yin_C_A1223_v1.md#statement).
In particular \(T_n\) is injective.
Let \(D\) in the next formula denote the start-corner operator with entries \(D_n\).
Our desired operator on the interval is
\[
                        W=1-e+T^*T+D^*D.                             \tag{9}
\]
At the start it is \(T_n^*T_n+D_n^*D_n\).
Elsewhere it is the identity.
At success and \(n\ge1\) the count below \(e^{-t}\) for positive \(t\) is \(F_{n-1}(t/2)\).
At failure it is at most \(C e^{-t/2}\), since the two positive terms act on separate factors.
There is no kernel in either case.

### Elimination and the price in singular values

There is a single square matrix \(M\) over the rational group ring, of size independent of the interval and the sample, whose singular counts on an interval agree with those of (9) up to shifts of \(O(\log(n+2))\) in the negative logarithm at large depth.
Here and below matrix traces are summed.
To see this, expand (9) as a fixed sum of words in bounded group ring entries and inverses of \(1-U L\) or their adjoints.
For each word, introduce a register for each successive partial result starting at the right, with a common input.
For a bounded factor \(b\) require the new register to equal \(b\) times the preceding one.
For an inverse \(Q^{-1}\) require \(Q\) times the new register to equal the preceding one.
Take the residuals as outputs, followed by the sum of the completed words.
Order the unknowns with the input last.
This gives a block matrix
\[
                M=\begin{pmatrix} R & H_1\\ H_2 & H_3\end{pmatrix},
                \qquad H_3-H_2R^{-1}H_1=W                            \tag{10}
\]
on every interval.
The triangular \(R\) has bounded entries and its diagonal inverses have norm at most \(n+1\).
There are fixed numbers of rows and operations, so \(\|R^{-1}\|\), the norms of the two shears reducing \(M\) to \(R\oplus W\), and their inverse norms are bounded by \(C(n+2)^C\).

For clarity, multiplication of a bounded matrix by invertible matrices of norms and inverse norms at most \(K_0\ge1\) on the two sides shifts the comparison thresholds in the negative logarithm by at most \(2\log K_0\) in each direction.
The image of a spectral subspace under the inverse right factor has the same trace dimension by polar decomposition.
Each nonzero vector on it has norm ratio strictly below the old threshold times \(K_0^2\).
Projection to the new subspace below this larger threshold is therefore injective there, giving the trace comparison by polar decomposition again.
Use the inverse factors for the other direction.
This proves the assertion after discarding \(R\), which contributes no count at depths above \(C'\log(n+2)\).
The same calculation proves injectivity on every interval, hence also for the matrix by the trace identity.

Write \(F_M(t)\) for the corresponding count of \(|M|\).
In (8) the intervals with \(n>t\) contribute \(O(e^{-ct})\) by their total dimension.
For \(n\le t\), at sufficiently large \(t\), use the comparison with (9) at arguments \(t\pm C'\log(t+2)\).
The failure contribution to the upper bound is \(O(e^{-c't})\).
Putting \(N=n-1\) for \(n\ge1\), the success weights are
\[
                w_N=(1-q_0)^2 q_0^{N+1} 2^{-m(N+1)} .
\]
They have the order used in (4), by (5) and (1).
The \(n=0\) interval has \(W=1\).
Restoring the discarded lengths to the lower comparison costs at most an exponentially small error.
Apply (4) at \((t\pm C'\log(t+2))/2\).
The right side of (4) at either argument is comparable to that at \(t\) by (1), and dominates the error since \(h(\sqrt s)\ge\exp(-C''(1+\sqrt s))\).
This gives (2) for the singular count of \(M\).

### One integral group ring element

Adjoin a direct factor \(C_2\wr\mathbb Z\) with shift \(u\).
If \(M\) has size \(l\), take a lamp projection \(P\) for a one followed by \(l-1\) zeros at consecutive sites.
It has trace \(2^{-l}\), and its first \(l\) translates starting at zero are pairwise orthogonal by the conflicting specifications.
Hence the rational group ring contains matrix units
\[
       P_{ij}=u^i P u^{-j}\quad(0\le i,j<l),\qquad Q=\sum_i P_{ii}.
\]
Indeed \(P u^m P=0\) for \(0<|m|<l\).
The trace of each off-diagonal unit is zero.
Thus
\[
           x=b_*\left(1-Q+\sum_{i,j} M_{ij} P_{ij}\right)             \tag{11}
\]
is integral for a fixed positive integer \(b_*\) clearing the coefficients, where the entries are numbered starting at zero.
This formula uses commuting direct factors.
On \(Q\), polynomial tests of the squared modulus have the summed matrix trace multiplied by \(2^{-l}\) and the scale \(b_*^2\).
The complementary corner is scalar.
This proves injectivity and gives \(F_{x^*x}(t)=2^{-l}F_M(t/2+\log b_*)\) for \(t>0\).
It proves (2) since fixed positive multiples and bounded shifts of \(t\) preserve its order.
Integrating the tail against \(r t^{r-1}dt\) and putting \(u=\sqrt{\log t}\) gives (3) and both strict cases by (1).

The group is a direct product of the four finitely generated elementary amenable groups used above.
Every finite subgroup projects trivially to the torsion-free factors and to both shift groups, so is contained in the product of the two elementary abelian lamp groups.
For a single example at fixed \(q_0,k\) take \(r=1\).
The relations in \(J\) alone depend on the target.
The lamp patterns, the words representing \(A,B_i,d\), all the operations of (10), and the integer in (11) can be fixed in advance.
For countably many targets use all the rows in the definition of \(\mathcal D\) simultaneously, with each element using only finitely many labels and lamp rows.
These choices do not enlarge the generating set.

### The word problem for the rational examples

For rational \(p,b\) take \(h(u)=(1+u^2)^b\).
In (6) use \(H=\log h\) itself.
The integer \(m(n)\) only has to stay within bounded distance of the real target in (6).
Here is a uniform algorithm avoiding equality tests on real numbers.
Write \(\lambda=\log(q_0/q)/\log 2\).
Search by strict comparisons for \(q_0,k\) as above and rational \(\epsilon>0\) with \(4\epsilon<\lambda<k-4\epsilon\) and \(\epsilon<1/8\).
The correction to the linear term in (6) has derivative bounded in absolute value by \((1/2+|b|)/(n\log 2)\) for \(n\ge1\).
Choose \(n_0\) so this bound is below \(\epsilon\) and the real target at \(n_0\) lies strictly between \(2\epsilon\) and \(kn_0-2\epsilon\).
Strict inequalities can be certified by refining rational enclosures, searching over the indices in parallel.
For \(n\ge n_0\) take the floor of a rational approximation with error less than \(\epsilon\), and interpolate below \(n_0\) as before.
The approximate values still have successive differences strictly between zero and \(k\).

All constants here are computable uniformly.
For the only gamma derivatives used in \(\kappa(a)\), the defining integral and its first two derivatives at \(1+a\) use the factors \(x^a e^{-x}(\log x)^i\), \(0\le i\le2\).
At zero and infinity one can bound the tails by integrating \(1+|\log x|^2\) near zero and \(2x^3e^{-x}\) beyond two.
On compact positive intervals rational quadrature with bounds on the first derivative suffices.
The remaining elementary functions and their derivatives admit ordinary power series evaluation with remainder bounds.

Take a computable enumeration of all the rational pairs, with the preceding choices fixed by that algorithm.
Membership in the set of forbidden triples is then decidable, so the displayed finite-coordinate group operations decide the word problem of \(J\).
The lamp products are computed with finite lists.
For \(K\), move all powers of \(s\) to the right and test the total exponent.
When it is zero, conjugate the remaining finite list by a common power of \(s\) to make all indices nonnegative.
By the injective system of [C1223](Yin_C_A1223_v1.md#realization-in-two-generators), this word can be tested at the largest index by the finitely iterated wreath product operations, recursively down to \(\mathbb Z\).
This finishes the simultaneous construction.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:40 |
| status | open |
| reason | The moving range of depths, the simultaneous choice of relations, the two tails after elimination and the computability assertion require inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prescribed tails and critical moments (1)–(3), a fixed word on each compact interval, the simultaneous group and the decidable examples. |
| argument | [Argument](#argument) | Weighted depth estimates, central coordinates, independent intervals, the three transfers, elimination, matrix units and the effective choice of increments. |
| dependency | [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | The common torsion-free group, the sum (1), injectivity, the bound (12) and the smooth strictly convex function on positive slopes. |
| dependency | [C1226](Yin_C_A1226_v1.md#statement) | The two-sided estimate (1) uniform on compact slope ranges and the exponents in that estimate. |

### Decision reviewed-prescribed-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:45 |
| status | proved |
| reason | The direct transfer realizes the weights by independent bit tests with one commutator. Failed tests have an exponentially small contribution and the losses from elimination are logarithmic in the length. The marked family, simultaneous group and effective subfamily all follow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Prescribed tails and critical moments (1)–(3), a fixed word on each compact interval, the simultaneous group and the decidable examples. |
| argument | [Argument](#argument) | Weighted depth estimates, central coordinates, independent intervals, the three transfers, elimination, matrix units and the effective choice of increments. |
| dependency | [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | The common torsion-free group, the sum (1), injectivity, the bound (12) and the smooth strictly convex function on positive slopes. |
| dependency | [C1226](Yin_C_A1226_v1.md#statement) | The two-sided estimate (1) uniform on compact slope ranges and the exponents in that estimate. |
| review | [R1178](../audits/reviews/Yin_R_A1178_v1.md#finding) | All assertions, including the weighted estimate, effective construction, trace normalization on intervals and matrix units, and both depth inputs. |
