---
author: Yin
---

# A finite implication at one translation for the two complex strong Atiyah problems

Use signed walks on a free extension of a group with two marked elements.
If one sum through a specified finite time exceeds \(1/3\), must the other walk at the same translation fall below an explicit rational threshold at some finite time?
The question is equivalent to complex strong Atiyah in each of two scopes.
A positive answer forces exponential decay after such a sum, even though no rate is requested.
In the unrestricted torsion-free case the required implications are equivalent to totality of a search on finite tables without a group word oracle.

I obtained this project deduction for Yin on 29 December 2026 UTC for [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract) along [S110](../strategies/Yin_S_A0110.md#route) and [S111](../strategies/Yin_S_A0111.md#route).
It uses [C781](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) for the supply of sparse tests and the [two marked walks](Yin_C_A2254_v2.md#group-coefficients-and-the-two-walks) to measure their actual ranges.

## Statement

### Tests

Use either row.
All ranks and nullities use the regular group trace summed on matrix diagonals.

| Assertion | Permitted marked inputs \((G,s_1,s_2)\) |
| --- | --- |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), integral rank for all complex matrices on all discrete torsion-free groups | Any ordered pair in any torsion-free group, or just \((J_1,x_1,y_1)\) of [C781](Yin_C_A0781_v1.md#statement). |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract), the same assertion on finitely presented torsion-free groups | Any ordered pair in any finitely presented torsion-free group, or just \((U,b_0,s^{-h} b_0 s^h)\) for positive odd \(h\) as in [C781](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice). |

Use any \(n\ge1\) and any \(n\)-square matrix \(B\) whose entries are sums of signed terms \(1,s_1,s_2\), with at most three terms per row and per column, counting terms before evaluation.
For each equivalence with a complex assertion below one can even restrict the templates to the monomial determinant pencils in [C781 (1)](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice).
There are no analytic conditions for admission.

Take
\[
  T=(B\oplus B\oplus B)/3,\qquad
  m=\min\{2^d:2^d\ge12n\},\qquad j=3n-2,\qquad N=3n-1 .
\]
Use the [rational columns](Yin_C_A2254_v2.md#a-rational-choice-of-columns) on \(\Gamma=G*\mathbb F(\alpha,\beta)\), with \(x\) at position \(0\) and \(Y\) the columns numbered \(1,\ldots,j\).
Set \(Z=[Y\ x]\).
At the **one** translation \(g=\beta\), take [C2257 (1)–(2)](Yin_C_A2257_v1.md#a-finite-system-and-one-coefficient), in particular
\[
 \begin{split}
 v_l&=\big(x^*(I-YY^*)^l x\big)_g,\qquad
 a_l=-\big(e^*(I-Z^*Z)^{l+1}e\big)_g,\qquad u_l=v_l a_l,\\
 S_L&=\sum_{l=0}^L v_l,\qquad
 \epsilon_n=\frac1{9m^2N},\qquad
 \theta_K=\mathrm t\big(I-(I-T^*T)^K\big).
 \end{split}                                                       \tag{1}
\]
Here \(e\) is the last coordinate of size \(N\), \(\mathrm t\) denotes the summed trace, \(l,L\ge0\) and \(K\ge1\) are integers.
All numbers in (1) are nonnegative rationals.
A finite evaluation needs just arithmetic and finitely many word tests in the original pair.
This statement does not assume a decidable word problem.

### Equivalent assertions

For either row and either choice of permitted inputs, each assertion below, required on **every** test, is equivalent to the corresponding complex assertion.

1. At every \(L\) one has the implication
   \[
             \boxed{\quad S_L>1/3\quad\Longrightarrow\quad
                      \exists l\ge0\quad a_l<\epsilon_n .\quad}     \tag{2}
   \]
   Equivalently, one can require instead that some \(\theta_K>N+1/2\) whenever \(S_L>1/3\).
2. For each test,
   \[
          xx^*\le6NYY^*
          \quad\text{or}\quad
          Z^*Z\ge\gamma I\quad\text{for some }\gamma>0.              \tag{3}
   \]
   The first alternative can be tested on finitely supported vectors with rational real and imaginary parts.
   If a finite vector violates that bound, one can equivalently require a finite witness \(\theta_K>N+1/2\).
3. The finite equation \(F H=V\) of [C2257 (2)](Yin_C_A2257_v1.md#a-finite-system-and-one-coefficient) admits a bounded convolution solution.
   Even approximate solvability for \(f=V\delta_{(1,1)}\) suffices as a test over the whole family.
4. The series \(\sum_{l\ge0} u_l\) converges.
   Requiring just \(\liminf_l u_l=0\) has the same force.
   In operator form the equivalent condition is \(\sum_l\|L_l\|_{\ell^1(\Gamma)}<\infty\) for the [Laplacians](Yin_C_A2254_v2.md#group-coefficients-and-the-two-walks).
   Even \(\liminf_l\varphi_l(L_l)=0\) for some choice of states of \(C_r^*(\Gamma)\) for each test suffices.

If the complex assertion fails, **one** test from the more restrictive input and template lists satisfies
\[
 \begin{gathered}
   S_L\rightarrow\infty,\qquad a_l>\epsilon_n\quad(l\ge0),\qquad
   \lim_l u_l>0,\qquad
   L_l\ge cI\quad(l\ge0)
 \end{gathered}                                                     \tag{4}
\]
in the regular representation, for some \(c>0\) depending on the test.
In that test both alternatives of (3) fail and \(f\) has positive distance from the range of \(F\).
Conversely, an integral input rank alone suffices for (2)–(3), bounded convolution solvability and absolute summability, with no bound assumed on any positive logarithmic integral.

### Verification and quantitative loss

Independently of either complex assertion, a finite witness \(\theta_K>N+1/2\) guarantees
\[
           Z^*Z\ge(768 n m^2 K)^{-1} I,\qquad
           a_l\le \exp\big(-(l+1)/(768 n m^2 K)\big).               \tag{5}
\]
For \(S_L>1/3\) and any \(a_{k-1}\ge\epsilon_n\), \(k\ge1\), one has either
\[
  0<\nu(B)<1
 \quad\text{or}\quad
  \nu(B)=0\ \ \text{and}\ \
  \mathcal J(T)\ge\frac34\log^+\left(\frac{k}{64m^2\log(2/\epsilon_n)}\right).
                                                                    \tag{6}
\]
Here \(\nu\) is nullity, \(\log^+ z=\max(0,\log z)\), and \(\mathcal J(T)\) is the negative logarithmic integral of \(T^*T\) on the **positive** spectrum.
For instance if the positive singular values of \(B\) have nonnegative log integral, (6) certifies nonintegrality at any such
\(k>64m^2\log(2/\epsilon_n)\,3^{8n}\).

For A0001 on all ordered pairs there is a specific algorithm with inputs \(n,L\) and no oracle.
If it halts it returns a common \(K\) in the implication \(S_L>1/3\Rightarrow\theta_K>N+1/2\) for all templates of that size and all torsion-free markings.
It halts exactly when that implication with a possibly input-dependent \(K\) holds throughout this fixed \(n,L\) class.
Thus A0001 is equivalent to totality of this search.
No such compactness assertion is made for finitely presented markings alone.

### Role of the two choices

The [ungraded example of C2254 v2](Yin_C_A2254_v2.md#what-is-lost-without-the-grading) separates the operator measurement even with the abstract integral and tracial data.
Within the present tests, retaining freeness of the change of basis while losing its placement relative to the named translations can erase both readings at both addresses even for a nonzero input.
Omitting the change of basis altogether can give an integral input with unbounded accumulated Laplacian and a right side in the closure of the range but outside the range.

## Argument

### Avoiding both transition ranks

Each signed term acts unitarily.
Cauchy-Schwarz over the at most three terms of each row, then the column bound, gives \(\|B\|\le3\).
Thus \(T\) is a contraction.
If \(B\ne0\), its integral coefficients give
\(\mu=\mathrm t(T^*T)/m\ge1/(3m)\).
The free product and the direct product in the test preserve torsion-freeness by normal forms and coordinate projection, respectively.
They also preserve finite presentability in the second row, using finite presentations together with the cross commutations for direct products.
Membership of a word in the identity class in the free product reduces to equality tests in the original group by reducing alternating blocks.
This proves the finite evaluation assertion by [C2254 v2 (3)](Yin_C_A2254_v2.md#a-rational-choice-of-columns) and positivity of the finite trace in (1).

Put \(r=\operatorname{rk}T=3(n-\nu(B))\).
If \(B\) has integral rank, there are only two possibilities.

* If \(r\le j-1=3n-3\), [C2257 (4)](Yin_C_A2257_v1.md#quantitative-bounds) gives
  \[
                 S_L\le\frac{3n-3}{9n+3}<\frac13 .
  \]
  The same bound on \(r\) gives the first inequality in (3) by C2257 (7).
* Otherwise \(r=3n=N+1\).
  Then \(\theta_K\uparrow r\) by the scalar spectral theorem, giving the required witness and hence (5), proved below.
  In particular the second alternative of (3) holds and the demanded drop in (2) occurs.

Both cases avoid the **closed** interval \([j,N]\).
Thus [C2257, first row](Yin_C_A2257_v1.md#three-alternatives) gives the bounded lift and summability in assertion 4, including every state test.
For fixed constants the inequalities in (3) on finitely supported vectors and on arbitrary vectors agree by density, even when the finite vectors have rational real and imaginary parts.
The existence of a finite violation implies in the integral case that only \(r=3n\) remains, and hence implies a finite \(\theta_K\) witness.
This proves the forward implications.
The zero matrix has \(S_L=0\) and a zero right side.

### A simultaneous obstruction

If one of the complex assertions is false, [C781, tests 1 and 2](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) applied in that row with the interval \((4/9,5/9)\) supplies a single permitted \(B\), even under both restrictions, with
\[
           4/9<\nu(B)<5/9,\qquad j+1/3<r<N-1/3 .                  \tag{7}
\]
The finitely presented assertion in that result is exactly the complex assertion here, regardless of the earlier Task version linked there.
This is the only use of a passage from complex to integral inputs.
In particular we do not need a group-by-group passage on a prescribed original group.

Now \(S_L\rightarrow\infty\) by C2257 (4), while (5) **of C2257** gives
\(a_l\ge(\mu/m)(N-r)/N>\epsilon_n\) at every time.
No \(\theta_K\) can exceed \(r\).
Since \(r>j\), the best \(w\) in C2257 (6) is one, so there is no finite domination of \(xx^*\) by \(YY^*\).
The summed rank of \(Z\) is \(r<N\), so there is no lower bound for \(Z^*Z\).
By the last row of C2257 the distance is positive and \(u_l\) has strictly positive limit.
In fact the two decreasing traces \(p_l,b_l\) have positive limits, so [C2254 v2 (5)](Yin_C_A2254_v2.md#a-rational-choice-of-columns) gives the positive lower bound in (4) for all \(l\).
This disproves even the weakest requirements on the whole family.

### A spectral cutoff from finite data

Write \(H=T^*T\) on the original \(3n\) columns.
Suppose \(\mathrm t\mathbf1_{[s,1]}(H)\ge N+1/4\) for \(0<s\le1\).
After zero padding and conjugation by \(W\) this projection has normalized trace \(q\ge N/m+1/(4m)\).
It is free from the projection onto the \(N\) columns, of trace \(b=N/m\).
By the [free projection law used in C2257](Yin_C_A2257_v1.md#rank-spectral-gap-and-domination), its compression to those columns has no kernel and is bounded below by
\[
       (\sqrt{q(1-b)}-\sqrt{b(1-q)})^2
       \ge (q-b)^2/4\ge1/(64m^2).
\]
Here \(b<q\le3n/m\le1/4\).
Consequently
\[
         Z^*Z\ge s I/(64m^2),\qquad
         a_{k-1}\le\|Q\|^k\le e^{-ks/(64m^2)}.                    \tag{8}
\]
Take \(s=1/(12nK)\).
Below \(s\) the function \(1-(1-\lambda)^K\) is at most \(Ks\), so this part contributes at most \(1/4\) to \(\theta_K\).
Above or at \(s\) the function is at most one.
Thus \(\theta_K>N+1/2\) gives the required mass and (8) proves (5).

For (6) the bound on \(S_L\) in the first case above holds whenever \(r\le j-1\), without integrality.
Hence \(\nu(B)<1\).
If it vanishes, \(r=N+1\).
Put \(s=64m^2\log(2/\epsilon_n)/k\).
For \(s\ge1\) the desired bound is zero.
Otherwise \(a_{k-1}\ge\epsilon_n\) and (8) force the mass on \([s,1]\) to be less than \(N+1/4\).
The positive mass below \(s\) is therefore greater than \(3/4\).
This proves (6).
When \(\nu(B)=0\), the three copies and the square in \(H\) give
\(\mathcal J(T)=6n\log3-6\mathrm t\log |B|\).
The cost bound for the stated \(k\) exceeds \(6n\log3\), proving the last certification assertion.

### Search on finite tables

Here the class is all ordered pairs in torsion-free groups.
Use the word table method of [C781](Yin_C_A0781_v1.md#closed-conditions-on-marked-groups).
For clarity the entire search is as follows.

At stage \(h\) assign truth values to membership in a prospective normal subgroup for each reduced word of length at most \(h\) on two generators.
Keep tables giving the identity value true and satisfying the following closure rules whenever all tested words and arguments are in the ball.
Require inverses, products and conjugation to preserve membership, and \(w^k\) in the subgroup to imply membership of \(w\) for \(1\le k\le h\).
Conjugation can use just generators and their inverses.
Products and powers are freely reduced before testing length.
Every true torsion-free marking supplies such a table by taking the kernel of the map from the free group.
Conversely an assignment satisfying all stages defines a normal subgroup with torsion-free quotient.

There are finitely many templates at fixed \(n\), and the monomial condition, if imposed, is a finite polynomial check.
For each template the computation of \(S_L\) uses only a finite ball.
For example one may expand the finite formal products before grouping, and use the largest total count of original letters in a term as a bound for all the original group queries in free product reduction.
Use a fixed reduction order even for tables which do not extend.
The same applies separately to each \(\theta_K\).
Ignore stages too short for the \(S_L\) computations.
At each subsequent stage check every surviving table and every template.
Whenever \(S_L>1/3\), require at least one \(1\le K\le h\) for which the computation fits and \(\theta_K>N+1/2\).
At the first stage passing all these checks return \(h\).
This is a common witness for true markings since there \(\theta_K\) is nondecreasing.

If the procedure never stops, choose failing tables at unbounded stages.
Pass to a subsequence with the same template, then to a diagonal subsequence eventually constant on each finite word ball.
Its limit is a torsion-free marking, still with \(S_L>1/3\).
Every fixed \(K\) eventually fits, so the limiting marking fails every \(\theta_K\) test.
This proves the claimed exact halting condition.
It uses no decision procedure for extendibility of a finite table and supplies no advance bound on the search time.
For the unrestricted family, applying the equivalences to all \(n,L\) proves the totality assertion.

### Removing the placement or the free change of basis

For the placement test, conjugate the whole auxiliary free factor by \(\alpha^2\), fixing \(G\).
This is an automorphism preserving joint tracial laws, all orders and freeness.
The words used for the lists in (2) of C2254 v2 now lie in the subgroup freely generated by \(\alpha^k\beta\alpha^{-k}\) with \(k\ge2\).
The subgroup generated by those letters and \(G\) misses both original words by free reduction.
Thus the coefficients at the two **unchanged** addresses vanish at all times.
Before moving the lists, every nonzero \(B\) has \(v_0=\mu/m>0,\ a_0\ge\mu/m\) there.
Transporting the addresses along with the data preserves the measurements.

For the other test, take \(G=\langle b\rangle\cong\mathbb Z\), \(s_1=b\), \(n=1\) and \(B=1-b\) in the larger template list.
It has rank one, since a square-summable vector fixed by translation by \(b\) vanishes.
Use the identity instead of \(W\) in the construction, keeping the column indices.
The two selected columns are copies on orthogonal output coordinates, so \(Y^*x=0\) and
\[
        B_l=a=(2-b-b^{-1})/9,\qquad
        R_l=q^l,\qquad q=(7+b+b^{-1})/9.
\]
Write \(p_l=\tau(q^l)\).
On the circle, \(q(\theta)=1-(2-2\cos\theta)/9\) lies in \([0,1]\) and equals one only at zero modulo \(2\pi\).
Hence \(p_l\rightarrow0\), while \(\sum p_l=\infty\) by integrating \(1/(1-q)\) near zero.
Since coefficients of \(q\) are nonnegative, \((q^{l+1})_b\ge p_l/9\).
It follows that \(\sum_l w_l(b)=\infty\) for the actual weights of (1) in C2254 v2, so the Laplacian partial sums have unbounded trace.
Also \(p_l b_l=(2/9)p_l\) tends to zero with divergent sum.
The comparison of \(FF^*\) and \(I-M\) in [C2257](Yin_C_A2257_v1.md#reading-the-range) uses only the contraction bounds.
It therefore gives approximate solvability without a square-summable solution in this example.
Thus the free mixing is needed for the asserted exclusion of this middle case at integral rank.

### Scope of the reduction

The rank test uses the same fixed input at all times.
There is no need to identify an injective auxiliary matrix, find an invertible leading block, search over group translations, assume determinant class or supply a lower bound for the positive spectrum of \(B^*B\).
Compare the hypotheses on leading blocks and injective tests in [C1697](Yin_C_A1697_v1.md#statement) and [C1760](Yin_C_A1760_v1.md#statement).
The substantive steps here are the exclusion of approximate-only solvability at every integral rank, the bounded lift or gap in (3), and the finite implication with a uniform effective search in the unrestricted case.
The procedure assigns a common gap to tests with a specified finite witness when it halts.
The implication for every torsion-free marking and its analogue for the fixed finitely presented group remain open.

## Current assessment

[Selected decision](#decision-reviewed-finite-implication)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:37 |
| status | open |
| reason | The two complex equivalences, quantitative certificates, uniform search and necessity examples await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both complex strong Atiyah equivalences, individual witnesses, common finite tests, delayed decay and both omission examples. |
| argument | [Argument](#argument) | Three copies, interval witnesses, quantitative free compression, search on finite word tables, placement change and cyclic countermodel. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Marked finite words, uniform lower bound for the Laplacian and the grading distinction. |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Exact range alternatives, coefficient thresholds, operator domination and endpoint exclusions. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Tests 1 and 2 give a sparse integral input in the specified nullity interval under failure of either complex assertion. |
| dependency | [CK14 U001](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Lower edge and absence of a kernel on the smaller projection in the quantitative cutoff. |
| support | [C781 finite tables](Yin_C_A0781_v1.md#closed-conditions-on-marked-groups) | Method of testing consistent finite word data. The search for common gap witnesses is proved here. |

### Decision reviewed-finite-implication

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:47 |
| status | proved |
| reason | I accept both equivalences and the quantitative bounds. Three copies avoid both endpoint ranks at every integral input, while the sparse interval witness violates even the approximate range test. The uniform search makes no assumption that words are decidable in a specified group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both complex strong Atiyah equivalences, individual witnesses, common finite tests, delayed decay and both omission examples. |
| argument | [Argument](#argument) | Three copies, interval witnesses, quantitative free compression, search on finite word tables, placement change and cyclic countermodel. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Marked finite words, uniform lower bound for the Laplacian and the grading distinction. |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Exact range alternatives, coefficient thresholds, operator domination and endpoint exclusions. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Tests 1 and 2 give a sparse integral input in the specified nullity interval under failure of either complex assertion. |
| dependency | [CK14 U001](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Lower edge and absence of a kernel on the smaller projection in the quantitative cutoff. |
| support | [C781 finite tables](Yin_C_A0781_v1.md#closed-conditions-on-marked-groups) | Method of testing consistent finite word data. The search for common gap witnesses is proved here. |
| review | [R2225](../audits/reviews/Yin_R_A2225_v1.md#claim-finding) | Independent full argument, two scopes, simultaneous countermodel under failure, finite criteria, constants and both omission examples. |
