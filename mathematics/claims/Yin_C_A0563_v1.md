---
author: Yin
---

# Linear logarithmic bounds for finite sections, powers and angles in a cyclic extension

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
For an injective square pencil, [C534, (5)](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero) bounds the two limiting projection costs from a linear lower bound on finite sections.
Here a single integral matrix can test an arbitrary sequence of section lengths with a trace factor of order the reciprocal length, apart from the weights used to combine the sequence.
In particular, even failure of the second angle test alone would disprove individual determinant class on the corresponding class of groups.
A bounded search that day on Fuglede–Kadison determinants, lamplighter groups, singular Toeplitz sections and logarithmic bounds for powers supplied no external result used for this deduction.

## Statement

Use left convolution, the group trace and its sum \(\operatorname{tr}\) on matrix diagonals.
For a discrete group \(H\), write \(R_{\mathbb Q}(H)\) for the [actual regular closure](Yin_C_A0516_v1.md#statement) of \(\mathbb QH\) in the group affiliated algebra, with finite operations including relative inversion.
For a finite rectangular affiliated matrix \(Z\) put
\[
 b_Z(u)=\operatorname{tr}\mathbf1_{(0,u]}(|Z|),\qquad
 L(Z)=\int_0^1 b_Z(u)\,\frac{du}{u}.
\]
Thus \(L\) is the integral of the negative part of the logarithm on the positive singular values.
For bounded matrices use the [omitted-zero logarithm](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) \(\mathcal P\), with \(\mathcal P(0)=0\).
Determinant class means \(L<\infty\), equivalently \(\mathcal P>-\infty\) in the bounded case.

Fix \(m,k\ge1,\ w\ge0\) and a list \(C=(C_0,\ldots,C_w)\) of \(m\)-by-\(k\) matrices over \(\mathbb ZH\).
Use \(C_i=0\) at all other indices and the lower triangular block Toeplitz sections
\[
               F_N(C)=(C_{i-j})_{0\le i,j<N}\qquad(N\ge1).
\]
The estimates below also cover the skew sections
\[
       \big(\alpha^{-i}(A_{i-j})\big)_{0\le i,j<N}
          \quad\text{over }K,\qquad
       H=K\rtimes_\alpha\langle t\rangle,\qquad C_l=A_l t^l,         \tag{1}
\]
where \(t\) has infinite order, \(txt^{-1}=\alpha(x)\) for \(x\in K\) and the \(A_l\) are integral over \(K\).
In the central case use \(H=K\) and \(C_l=A_l\) directly.

### Sampling prescribed lengths

Let \(P\) be a finitely generated group carrying a scalar projection \(p\in R_{\mathbb Q}(P)\) with \(0<a=\tau_P(p)<1\).
Put \(\lambda_j=(1-a)^2a^j\) for \(j\ge0\).
Choose a rational \(0<c<\min((1-a)^2,a/2)\).

* For every sequence of positive integers \((N_j)_{j\ge0}\) there are a finitely generated group \(V\) and a single square integral matrix \(W\) over \(H\times V\) with
  \[
                 b_W(u)\ \ge\ \frac{c}{4}
                     \sum_{j\ge0}\frac{\lambda_j}{N_j}
                                      b_{F_{N_j}(C)}(u)
                         \qquad (u>0).                              \tag{2}
  \]
  The group \(V\) uses \(P\) and tables depending on the sequence.
* For a single \(N\ge1\) there is a square integral matrix \(W_N\) over \(H\times V_0\) with
  \[
                       b_{W_N}(u)\ \ge\ \frac{c}{4N} b_{F_N(C)}(u)
                         \qquad (u>0).                              \tag{3}
  \]
  Here \(V_0\) is fixed just by \(P\).
  Two variable group labels suffice to account for all dependence on \(N\).

In both assertions a fixed integral word template for \(C\) and a fixed expression for \(p\) give a fixed integral word template for the output, separately for (2) and (3).
In particular its size and sum of absolute coefficients are bounded independently of the lengths.
Both inequalities hold with \(L\) in place of \(b(u)\).
The groups \(V,V_0\) are torsion-free for torsion-free \(P\), and elementary amenable for elementary amenable \(P\).
Allowing torsion, take \(P=C_2\) with its averaging projection.
Then \(V,V_0\) are solvable of derived lengths at most four and three, respectively.

### Consequences on products

If
\[
                        \sup_{N\ge1}\frac{L(F_N(C))}{N}=\infty,      \tag{4}
\]
then there is an integral matrix with infinite \(L\) over \(H\times V\) as in (2) for the choice \(P=C_2\).
If \(H\) is torsion-free, an integral matrix with infinite \(L\) exists on \(H\) itself or on a torsion-free product \(H\times V\) as in (2) with \(P\) a finitely generated subgroup of \(H\).
In (1), if \(K\) has individual determinant class for every integral matrix, one can take this \(P\) inside \(K\).
These conclusions on torsion-free groups need no prior failure of an Atiyah conjecture.
For finitely generated \(H\) the group carrying the divergence can be taken to have the very same Turing degree of the word problem as \(H\).

For fixed countable \(H\) and a choice of \(P,p\) as above, one group \(V\) suffices for all lists \(C\) satisfying (4) simultaneously, allowing the matrix to vary.
For finitely generated \(H\), when the word problem of \(P\) and the real \(a\) are computable in the word problem of \(H\), this simultaneous choice can be made with word problem computable in the jump of the word problem of \(H\).
The same-degree assertion above concerns one list.

### Tests for individual and uniform bounds

Let \(\mathcal G\) be either all discrete groups or all torsion-free discrete groups.
The following are equivalent, with every group in the respective tests ranging over \(\mathcal G\).

1. All square integral matrices are of determinant class.
2. For every fixed \(H,C\), one has \(\sup_{N\ge1} L(F_N(C))/N<\infty\).
   This includes singular rectangular inputs.
3. For every fixed square integral \(U\) over \(H\), one has \(\sup_{N\ge1} L(U^N)/N<\infty\).
4. For every square injective integral pencil \(A+Bt\) over \(K\rtimes_\alpha\langle t\rangle\), both logarithms \(a_*,b_*\) below are finite.
   It even suffices to test just \(b_*\) on central pencils with bounded inverse of norm at most one.

In tests 2 and 3 one can equally allow arbitrary matrices over \(R_{\mathbb Q}(H)\), including unbounded affiliated matrices.
The constants can depend on their finite expressions.
In particular the bound on powers of a singular matrix allows the kernel of every power to be larger than the preceding one.

For test 4 use the [projections of C534](Yin_C_A0534_v1.md#statement).
Write \(K_D=\pi_{\ker D}\), let \(\operatorname{lp}\) denote projection onto the closure of the range, and put
\[
 \begin{split}
 X_0=Y_0&=0,\quad X_{n+1}=K_{(I-Y_n)A},\quad
      Y_{n+1}=\operatorname{lp}(B\alpha(X_{n+1})),\\
 X&=\bigvee_n X_n,\qquad Y=\bigvee_n Y_n,\\
 a_*&=\mathcal P((I-\alpha(X))K_B),\qquad b_*=\mathcal P(YK_{A^*}).
 \end{split}                                                       \tag{5}
\]
In particular a single infinite loss in (5) for a square injective pencil implies (4) for its sections.
The divergence conclusion may concern a different matrix even when the pencil itself has a bounded inverse.

There is a second equivalence with **uniform bounds**.
Use just integral inputs throughout.
In 1 ask that \(L\) be bounded for fixed size and bounded coefficient norm, the sum of absolute coefficients over all entries and labels.
In 2 and 3 ask that the bounds for \(L/N\) be uniform for fixed sizes, fixed \(w\) where applicable and bounded coefficient norm summed over the input list.
In 4 ask for uniform lower bounds on \(a_*,b_*\) for fixed size and bounded coefficient norm, again with the same restricted test using only \(b_*\).
These four uniform assertions are equivalent.
For integral inputs the uniform assertions can equally use one bound per fixed formal word template.
These equivalences give no unconditional bound for the full group classes and no example satisfying (4).

## Argument

### Reading lengths and moving a marker

We use two modifications of the [length calculation of C499, (6)](Yin_C_A0499_v1.md#a-fixed-expression-for-the-length-test).
The first lets a length control a group translation.
The second compares lengths read on two independent lines, so that the probability of a selected position can vary with a common index.

For a positive integer \(h\) and any \(f:\mathbb Z^h\to\mathbb Z\), let \(D_f\) be the following variant of the [group in C248 v2, (3)–(4)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths).
On \(M=\mathbb Z^{(\mathbb Z^h)}\) define the bilinear form
\[
                       \beta(v,w)=\sum_{i,j}v_i w_j f(i-j).
\]
On \(M\times M\times\mathbb Z\) multiply by adding the entries and adding \(\beta(v,w')\) in the third coordinate for left input \((v,w,s)\) and right input \((v',w',s')\).
Bilinearity gives associativity, the zero triple is the identity and the inverse of \((v,w,s)\) is \((-v,-w,-s+\beta(v,w))\).
The last coordinate is central with free abelian quotient.
Extend by \(\mathbb Z^h\) shifting the two copies of \(M\) simultaneously, which preserves \(\beta\).
This gives a torsion-free solvable group of derived length at most three.
Write \(u^i\) for the shift by \(i\), \(y,z\) for the two origin basis elements and \(d\) for the last coordinate generator.
These generate the group using just the \(h\) basic shifts, and \(d\) is central of infinite order with
\[
                   [u^i y u^{-i},z]=d^{f(i)},\qquad
                       [x,z]=xzx^{-1}z^{-1}.                        \tag{6}
\]
Its word problem is decidable given the table of \(f\), by the displayed operations on finite supports.

On a line of independent copies of \(P\) use the projection \(S\) given by \(p\) at the origin and the shift \(s\) of the line.
As in the [independent lamp representation in C248 v2](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions), \(S\) at row \(i\) records an open edge from \(i\) to \(i+1\) with probability \(a\), and \(s\) sends input \(i\) to row \(i+1\).
These laws follow from the product trace of projections on disjoint factors and zero trace for nonzero net shift.
Take a group unitary \(v\) commuting with the line group including \(s\), and set
\[
 \begin{split}
 E&=1-sSs^{-1},\qquad F=1-S,\\
 R(v)&=F(1-sSv)^{-1}E,\qquad
 T(v)=1-E+R(1)^* R(v).
 \end{split}                                                       \tag{7}
\]
Almost surely the intervals of open edges are finite.
On each such interval \(sSv\) advances until the last site and is nilpotent there.
Thus \(1-sSv\) and its adjoint have zero kernel and the affiliated inverse is given by the block geometric sums.
On an interval of \(l\) edges \(R(v)\) takes the first site to the last by \(v^l\) and vanishes on the other inputs.
In particular \(R(v)\) is bounded.
If \(q_l\) selects first sites of intervals of \(l\) edges, then
\[
              \sum_{l\ge0}q_l=E,\qquad \tau(q_l)=\lambda_l,\qquad
                     T(v)=1-E+\sum_{l\ge0}q_l v^l .                 \tag{8}
\]
The two closed edges and \(l\) open edges give the stated probability, including \(l=0\).
The sums converge strongly on the orthogonal pieces and \(T(v)\) is unitary.
The finite expression (7) realizes it in the actual rational regular closure.
We use (7) only with \(v\) in an independent direct factor, which keeps the product trace in the line representation.

### An exact block of the prescribed length

Given \(N_j\), choose \(l_j\ge0\) with
\[
           \frac{c}{N_j}<p_j:=\lambda_{l_j}<\frac1{2N_j}.           \tag{9}
\]
Indeed take the first index at which the upper inequality holds.
If it is positive, the preceding probability was at least \(1/(2N_j)\), and if it is zero use \(c<(1-a)^2\).

Take the tables
\[
          f(j)=N_j,\qquad g(j,l)=\mathbf1_{\{l=l_j\}}
                     \quad(j\ge0,\ l\in\mathbb Z),
\]
using zero for negative \(j\).
Use \(u,y,z,d\) for the labels of \(D_f\), and \(u_1,u_2,y',z',d'\) for those of \(D_g\).
Form
\[
 V=(P\wr\mathbb Z)\ \times\
    \big(P^{(D_f\times\mathbb Z)}\rtimes(D_f\times\mathbb Z)\big)
                   \ \times\ D_g ,                                 \tag{10}
\]
using restricted direct sums and the left translation actions.
Each of the two lamp groups needs just the generators of one copy at the origin and the finitely many acting generators.
Torsion-freeness passes through direct sums, products and extensions, as does elementary amenability since the restricted sums are directed unions of finite products.
For \(P=C_2\) the second factor has abelian base and quotient of derived length at most three, giving the assertion on \(V\).

Use (7) on the first factor, denoting the operators there by \(E_1,T_1(v)\) and the events by \(q_j\).
This is the line choosing a common index.
Use it also on the vertical line \(\{1\}\times\mathbb Z\) of the second factor, with the shift in its \(\mathbb Z\) direction.
Write \(E_2,T_2(v),e_l\) for this use.
The horizontal shift is \(d\) in the second factor.
It translates the vertical line to disjoint parallel lines under its distinct powers.
In particular the translates of any one \(e_l\) by these powers give independent projections with the same trace.

Define a unitary \(D\) and a projection \(\Pi\) by
\[
 \begin{split}
 D&=[T_1(u)y T_1(u)^*,z],\\
 J&=T_1(u_1)T_2(u_2),\\
 \Pi&=E_1 E_2(d'-1)^{-1}\big([J y' J^*,z']-1\big).
 \end{split}                                                       \tag{11}
\]
The inverse exists in the affiliated algebra since \(d'\) has infinite order, so its translation has no fixed vectors on any coset of its cyclic subgroup.
On \(q_j\), \(D=d^{N_j}\) by (6) and (8).
For \(J\), the two line operations commute because their shifts \(u_1,u_2\) commute in the independent factor \(D_g\).
On \(q_j e_l\) they give \(u_1^j u_2^l\) in product.
Consequently the commutator in the last line acts there by \((d')^{g(j,l)}\).
Cutting by \(E_1E_2\) and canceling \(d'-1\) on the selected events gives
\[
                             \Pi=\sum_{j\ge0}q_j e_{l_j}.
\]
Indeed multiplying this sum by \(d'-1\) gives \(E_1E_2([J y' J^*,z']-1)\) on every \(q_j e_l\) and on their common complement.
Thus \(D\Pi D^*\) and \(\Pi\) are commuting projections, both supported on \(E_1\).
All of (11) consists of finite regular operations.

On \(H\times V\) put
\[
         U_0=(1-\Pi)(1-D\Pi D^*)d,\qquad
                   Z=\sum_{l=0}^w C_l U_0^l .                       \tag{12}
\]
Here \(U_0^0=1\) and \(U_0\) commutes with the coefficients.
The projections \(q_j\) commute with (12).
Conditional on \(q_j\), read the events \(e_{l_j}\) along the horizontal shift as independent marks at the integer sites of probability \(p_j\).
Then \(U_0\) advances one site, suppressing the step into \(i\) when there is a mark at \(i\) or at \(i-N_j\).
This convention follows from \((d\xi)_i=\xi_{i-1}\), so conjugating the event by \(d^{N_j}\) reads it \(N_j\) sites earlier.
The trace is the expected diagonal trace at the origin.
Indeed after restriction to \(q_j\) only the translated vertical events, the shift \(d\) and the \(H\)-coefficients occur.
The event traces multiply on distinct lines, and the trace of every product with nonzero net shift vanishes by the quotient \(D_f\times\mathbb Z\) of the second factor in (10).
This gives the trace rule on words, hence on the singular spectral measures by applying it to Gram moments on the common bounded spectral interval.

The cuts give finite blocks almost surely on \(q_j\), since even the unshifted marks alone separate the line into finite intervals.
A block of \(N\) sites carries \(F_N(C)\), because each power in (12) advances exactly its exponent unless a cut intervenes.
If site zero is marked and there is no other mark of distance strictly less than \(N_j\), there is a cut before zero and another before \(N_j\) with no cut between them.
This event has probability
\[
            p_j(1-p_j)^{2N_j-2}\ \ge\ \frac{c}{4N_j}.              \tag{13}
\]
In fact \((1-p_j)^{N_j}\ge1-N_jp_j>1/2\), and for \(N_j=1\) the exponent in (13) is zero.
For each of the \(N_j\) possible offsets of the origin in such a block the corresponding start event has this same probability.
The events are disjoint since two such starts cannot be closer than \(N_j\).
Summing their diagonal spectral traces counts the **unnormalized** trace of the whole block once.
The remaining events, including the complement of \(E_1\), contribute nonnegatively to \(b_Z(u)\).
Multiplication by the respective \(\lambda_j\) and summation therefore give (2) for \(Z\).

Apply the [finite graph comparison of C516, (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) to (12) over \(R_{\mathbb Q}(H\times V)\).
It gives an integral matrix \(W\) with
\[
                   b_Z(u)\le b_W(u/\sqrt{1+u^2})\le b_W(u).
\]
Here zero padding to a square preserves all positive counts.
The construction uses equations for the given finite expression, clears scalar denominators and appends the output coordinate rows.
It does not choose pivots or expand a table of group relations.
Thus (2) has the claimed fixed template.
Integration against \(du/u\) on \((0,1]\) gives the same inequality for \(L\) by nonnegative summation.

### Two labels for a single length

Fix \(P,p\) and use
\[
              V_0=(P^{(\mathbb Z^2)}\rtimes\mathbb Z^2)
                                  \times D_\delta,\qquad
                         \delta(l)=\mathbf1_{\{l=0\}} .
\]
This has the stated group properties by the same arguments as for (10).
Use the vertical line and shift as before, call the horizontal shift \(d\), and denote the generators of \(D_\delta\) by \(u',y',z',d'\).
For the chosen \(N\) take \(l\) as in (9) with \(N\) in place of \(N_j\).
Use the two labels \(d^N\) and \(y_l=(u')^{-l} y' (u')^l\).
In (12) take \(D=d^N\) and
\[
              \Pi=E_2(d'-1)^{-1}
                    \big([T_2(u')y_l T_2(u')^*,z']-1\big).
\]
At the first site of a vertical interval with \(r\) edges the commutator is \((d')^{\delta(r-l)}\).
Thus \(\Pi=e_l\), and (13) and the same graph comparison give (3) without a weight for choosing the length.

### Stabilization and a projection in the coefficient group

We next give a linear bound that requires no auxiliary group when the increments of the section ranks stabilize.
Put \(F_n=F_n(C)\), \(\rho_n=\operatorname{rk} F_n,\ \rho_0=0\), and write
\[
       F_n=\binom{D_n}{B_n},\qquad
       J_n=B_n K_{D_n},\qquad H_n=J_n J_n^*,
\]
separating the last block row, with \(D_1\) empty.
By [C509, (1)](Yin_C_A0509_v1.md#ranks-on-the-interval) in the central case,
\[
           H_n\le H_{n+1},\qquad \operatorname{rk} J_n
                       =\rho_n-\rho_{n-1}\uparrow r,\qquad
           \sum_{n\ge1}\big(r-\operatorname{rk}J_n\big)\le wr,
                                                                    \tag{14}
\]
where \(r\le\min(m,k)\) is the rank of the polynomial in an independent central cyclic unitary.
The starting index is immaterial since the blocks are constant along each diagonal.
We claim that
\[
       \mathcal P(F_n)\ \ge\ \mathcal P(F_{n-1})+\mathcal P(J_n),
                         \qquad \mathcal P(F_0)=0.                  \tag{15}
\]
Indeed project the last output to \(\operatorname{lp}J_n\).
This preserves the kernel, because on \(K_{D_n}\) the last output is already in that projection.
The Gram operator decreases on the common initial support, so the omitted-zero logarithm cannot increase by the [positive comparison of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
On the input support split off the initial spaces of \(D_n\) and \(J_n\), which are orthogonal and sum to that support by the kernel description.
On the outputs take the respective range projections.
The projected operator is lower triangular with diagonal maps \(D_n,J_n\) on their supports.
Both are injective with dense range there.
The [triangular formula used in C534](Yin_C_A0534_v1.md#the-triangular-decomposition) gives the sum of their logarithms, including possible negative infinity.
Deleting the last zero input block of \(D_n\) gives \(F_{n-1}\), proving (15).

If the increments in (14) are constant from \(n_0\) onwards, the supports of \(H_n\) are equal from then on by faithfulness.
Thus \(\mathcal P(J_n)\ge\mathcal P(J_{n_0})\) for \(n\ge n_0\) by positive comparison.
With \(M=\max(1,\sum_i\|C_i\|)\), [C509, (2)](Yin_C_A0509_v1.md#comparing-positive-singular-values) gives
\[
        \mathcal P(J_n)\ge\mathcal P(F_n)-\rho_{n-1}\log M .
\]
If each initial section through \(n_0\) has finite logarithm, put
\[
           B=\max_{1\le i\le n_0}
                          \big(L(F_i)+\rho_{i-1}\log M\big).
\]
Then \(\mathcal P(J_n)\ge-B\) for all \(n\), so (15) gives \(\mathcal P(F_n)\ge-nB\).
Since \(\|F_n\|\le M\) by the shift formula, we get \(L(F_n)/n\le B+k\log M\).
If the \(\rho_n\) lie in \(b^{-1}\mathbb Z\) for one positive integer \(b\), their increments reach \(r\) for \(n>b w\min(m,k)\) by (14).
Under such a common denominator the linear bound is uniform given uniform lower bounds for the finitely many initial section logarithms through this first sufficient index and a common bound for \(M\).

In (1) multiply \(F_N(C)\) from the left by the diagonal of \(t^{-i}\) and from the right by the diagonal of \(t^j\), with the corresponding row and column block sizes.
Each nonzero block becomes \(t^{-i} A_{i-j} t^i\), proving (1) with identical singular measures.
Inclusions of subgroups preserve the traces and measures by decomposition into right cosets.
In particular a section in (1) with noninteger rank gives an actual integral matrix of noninteger rank over \(K\).

Suppose now that (4) holds.
Given \(P,p\), choose the \(N_j\) with \(L(F_{N_j})/N_j\ge\lambda_j^{-1}\).
Then (2) gives \(L(W)=\infty\), hence \(\mathcal P(W)=-\infty\) since \(W\) is bounded.
This applies unconditionally with \(P=C_2\).

For torsion-free \(H\), an individual section with infinite \(L\) gives the result already on \(H\).
Otherwise (14)–(15) imply that some integral section has noninteger rank.
Take \(P\) to be the subgroup generated by its finitely many labels, using the skew form over \(K\) in (1).
The kernel projection \(Q\) of this section over \(P\) has noninteger trace and entries in \(R_{\mathbb Q}(P)\) by the [matrix regularity used in C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms).
As in [C545, (4)](Yin_C_A0545_v1.md#scalar-projections-with-the-same-summed-fourier-coefficients), its trace is a sum of traces of scalar projections over the same ring.
Indeed starting at \(Q\), take the row of the first coordinate applied to the current projection, retain its left support and subtract its right support from the current projection.
Continue through the coordinates.
The remaining space after each subtraction is the part with the additional coordinate zero, so at the end it is zero.
The two supports at each step have equal trace by polar decomposition and are obtained by relative inversion.
Thus some retained scalar projection has trace strictly between zero and one.
Use it as \(p\) in (2).
If \(K\) has individual determinant class in (1), every section has finite logarithm and this argument always applies with \(P\le K\).

### Word problems and one simultaneous product

For finitely generated \(H\) write \(B_H\) for its marked word problem.
In the case allowing torsion, \(P,p\) with \(a=1/2\) above require no oracle.
In the torsion-free case of (4), if \(H\) already fails individual determinant class the same-degree assertion holds on \(H\).
For the product construction we may therefore assume that \(H\) has individual determinant class, or just that \(K\) does in (1) with \(P\le K\).
In either case \(P\) has individual determinant class by subgroup inclusion.
Its word problem is computable in \(B_H\) by writing its finitely many generators as words in the marking of \(H\).
Also \(a\) is individually computable in \(B_H\).

Here are details of the last assertion.
The image rank of the fixed expression \(p\) is the nullity of its integral graph system minus the nullity with the additional equations setting its output to zero.
This follows from the [affiliated image description in C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) and [trace dimension on affiliated columns](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
For each of those two fixed matrices \(T\) an integer bound \(B\ge L(T)\) exists.
With \(D>1\) an integer larger than \(\|T\|^2\), the [moments in C447, (3)](Yin_C_A0447_v1.md#word-tests-and-traces) are computable by finite word tests.
For \(0<v<1\) and \(k'\) input coordinates their error satisfies
\[
 0\le \operatorname{tr}\big((I-T^*T/D)^r\big)-\operatorname{tr}K_T
            \le B/\log(1/v)+k'(1-v^2/D)^r.
\]
Indeed split the positive singular values at \(v\).
Taking \(v\) small and then \(r\) large gives the individual algorithm, allowing the two finite constants in it.
There is no uniform procedure asserted here for finding such constants.

To choose lengths, fix an integer \(D>1\) larger than the common squared norm bound from the coefficient sum.
On \(x\in[0,D]\) use the rational polynomials
\[
             h_s(x)=\tfrac12\big(1-(1-x/D)^s\big)
                        \sum_{i=1}^s\frac{(1-x/D)^i}{i}.
\]
They vanish at zero and increase at \(x>0\) to \(\log(\sqrt D/\sqrt x)\) by the logarithm series.
Consequently
\[
 \sup_s\operatorname{tr}h_s(F_N^*F_N)
              =\rho_N\log\sqrt D-\mathcal P(F_N)
              \ \in\ [L(F_N),\, L(F_N)+kN\log\sqrt D].
                                                                    \tag{16}
\]
Choose an integer \(R>1/a\).
Given \(j\), search over \(N,s\) for
\(\operatorname{tr}h_s(F_N^*F_N)>N R^j\).
Each test is computable in \(B_H\) and the search terminates by (4).
The \(N_j\) so obtained satisfy
\(\lambda_j L(F_{N_j})/N_j\ge\lambda_j(R^j-k\log\sqrt D)\), which tends to infinity.
The strict tests (9) allow a search for \(l_j\) using approximations to \(a\).
Both tables are now computable in \(B_H\).
The word problem of (10) is computable in that oracle, since (6) uses only finite supports and the semidirect products require just the acting group word problems to identify lamp positions and the lamp word problem at each occupied position.
The reverse reduction uses the inclusion of \(H\) into the product.

For countable \(H\) assign disjoint infinite subsets of the indices \(j\) to the countably many lists of integral matrices.
On indices assigned to a list satisfying (4), choose \(N_j\) to meet the preceding moment threshold for that list with its own \(D\).
Other indices can take any positive length.
This uses a single pair of tables in (10), and the sum in (2) diverges for each required list already on its own indices.
For the asserted jump bound when \(H\) is finitely generated, use an effective enumeration of all formal lists on its marking with infinitely many occurrences of each.
The jump of \(B_H\) decides whether the search at a specified \(j\) terminates.
Use its returned \(N_j\) if so and \(N_j=1\) otherwise.
Every unbounded list meets all its assigned thresholds, and (9) and the group word algorithms again apply.

### Sections and powers in the actual regular closure

Test 1 implies test 2 for integral coefficients by (4) and its product consequences.
Conversely \(F_1(C)=C_0\) tests every integral matrix.

For a fixed list over \(R_{\mathbb Q}(H)\) we reduce the sections to sections of a fixed integral list.
At each input position \(i\) use the [graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) with fresh auxiliary variables to require \(y_{i,l}=C_l x_i\) for \(0\le l\le w\).
Designate an additional output coordinate \(v_i\) and impose
\[
                      v_i=\sum_{l=0}^{\min(i,w)} y_{i-l,l}.
\]
Thus on \(N\) positions the projection of the affiliated solution module to \(x,v\) is exactly the graph of \(F_N(C)\).
Clear the scalar denominators in the equations and append the rows selecting \(v_i\).
Ordering all columns and rows by site gives \(F_N(\widetilde C)\) for a fixed integral list \(\widetilde C\).
Indeed only the equations for the final outputs use several sites, with fixed lower diagonals and negative input positions omitted.
The same graph comparison gives
\[
                 b_{F_N(C)}(u)\le b_{F_N(\widetilde C)}(u).
\]
It needs only the indicated graph image, allowing free auxiliary variables.
This proves the extension of test 2.

For a square \(U\) over that ring take \(C=(U,-I)\).
The affiliated column \(V_N=(U^{N-1},\ldots,U,I)^{\mathsf T}\), interpreted as \(I\) for \(N=1\), has
\[
                     F_N(C)V_N=(U^N,0,\ldots,0)^{\mathsf T}.
\]
The remaining rows of \(F_N(C)\) force exactly this graph form in its kernel.
In particular its nullity is the nullity of \(U^N\).
For \(e=\mathbf1_{[0,u]}(|U^N|)\), the column \(V_N e\) has initial projection \(e\) and relative inverse of norm at most one since its last coordinate is \(e\).
Thus \(F_N(C)\operatorname{lp}(V_N e)\) is bounded by \(u\) by multiplying the displayed identity on the right by \(e(V_N e)^\dagger\).
This is an affiliated product, and the bound holds on the whole indicated subspace by closedness of \(F_N(C)\).
Indeed the composition with the bounded projection is closed and its bounded closure is everywhere defined.
The [dimension comparison of C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applies since this subspace meets the spectral space strictly above \(u\) trivially.
After subtracting the equal nullities we obtain
\[
                         b_{U^N}(u)\le b_{F_N(C)}(u).               \tag{17}
\]
This proves test 3 from test 2.
Taking \(N=1\) recovers test 1.

### The two angle tests

For a square injective integral pencil of size \(k\), take (1) with \(A_0=A,\ A_1=B\).
By [C534, (3) and (5)](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero), with \(M=\max(1,\|A\|,\|B\|)\),
\[
            \limsup_N \frac{\mathcal P(F_N(C))}{N}
                            \le k\log M + a_*+b_* .                \tag{18}
\]
The ranks of the two diagonal maps there sum to \(k\) by injectivity.
Both logarithms in (5) are nonpositive since they are logarithms of products of projections with zero omitted.
Thus test 2 implies test 4, and either infinite loss implies (4).

For the converse take **any** square integral matrix \(U\) of size \(k\) over \(K\), possibly singular.
Use an independent central cyclic unitary \(t\), and put
\[
 \begin{split}
      Z&=U^*U,\qquad M=2(1+\|U\|_{\ell^1}^2),\\
      A&=\begin{pmatrix}0&0\\0&I_k\end{pmatrix},
      \qquad B=M\begin{pmatrix}Z&I_k\\ I_k&0\end{pmatrix}.
 \end{split}
\]
The inverse of \(B\) is \(M^{-1}\left(\begin{smallmatrix}0&I_k\\I_k&-Z\end{smallmatrix}\right)\), of norm at most \((1+\|Z\|)/M\le1/2\).
Factoring out \(Bt\) shows that \(A+Bt\) has bounded inverse of norm at most one.
Here \(a_*=0\).
For \(b_*\) one has the exact formula
\[
                  b_*=2\mathcal P(U)-\tfrac12
                                      \operatorname{tr}\log(I_k+Z^2).
                                                                    \tag{19}
\]
To see this use spectral calculus in \(Z\).
At a spectral value \(x>0\), \(X_1\) is the first coordinate axis and \(Y_1\) is the line spanned by \((x,1)^{\mathsf T}\).
The inverse image of that line by \(A\) is the first axis again, hence the two projections stabilize there.
Projection of the first axis \(K_{A^*}\) onto the line has singular value \(x/\sqrt{1+x^2}\).
At \(x=0\) the first output line is the second axis, so \(X_2,Y_2\) are the full plane and the one positive singular value of the product is one.
Integration against the spectral measure of \(Z\) with the summed \(k\)-coordinate trace proves (19), since \(\mathcal P(Z)=2\mathcal P(U)\).
The subtracted term is finite and nonnegative.
Finiteness in the restricted test therefore suffices for test 1.

### Uniformity

For fixed dimensions and bounded coefficient norm, the positive logarithmic integral of each input is uniformly bounded by its number of columns times the logarithm of the maximum of one and its norm bound.
Thus uniform bounds on \(L\) and uniform lower bounds on \(\mathcal P\) are equivalent for those inputs.
There are only finitely many necessary formal templates at fixed integral coefficient norm and dimensions, by giving every signed term a separate letter and allowing identity or repeated labels.
Conversely evaluation of each fixed word template has a common coefficient bound.

Suppose uniform test 1 holds.
If some group of the class admits a scalar projection as in (2), fix such \(P,p\), restricting to a finitely generated subgroup containing the labels of its finite expression.
Then (3) and uniform test 1 give uniform test 2, using \(H\times V_0\) in the same class and the fixed output templates for the finitely many formal lists of the prescribed complexity.
If there is no such projection, the scalar decomposition after (15) forces every integral matrix over every group of the class to have integer rank.
Now (14)–(15) with integer ranks use only the initial lengths through \(w\min(m,k)+1\).
Their dimensions and coefficient norms are uniformly bounded, so uniform test 1 again gives uniform test 2.
In (1) multiplication by \(t^l\) preserves the coefficient norm of each block.
Thus (17) and (18) give the two remaining uniform tests.
For uniform test 2 take the section of length one to recover uniform test 1.
The converse for powers follows at \(N=1\), and for the second angle from (19), where the size and coefficient norm of \(A,B\) are bounded in terms of those of \(U\).
This finishes the two equivalences.

## Current assessment

[Selected decision](#decision-reviewed-sampling-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T05:50 |
| status | open |
| reason | The prescribed lengths, both transfer arguments, word problem claims and equivalences await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both spectral bounds, products and degrees, individual and uniform tests, regular expressions and the restricted central pencils. |
| argument | [Argument](#argument) | Whole argument including (1)–(19), the two commutator tables, probabilities, rank increments, graph systems, skew sections and both implications for the angles. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Bilinear group construction and trace of independent lamps with a shift, modified in (6)–(11) for integer tables and two independent lines. |
| dependency | [C499](Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Endpoint maps in the finite length test, adapted in (7)–(8) to return by the untwisted transport. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph comparison with auxiliary kernels, positive comparison on fixed supports, and matrix relative inverses in the actual rational regular closure. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Last output ranks, increasing Gram operators, total deficit and comparison with the full section in (14)–(15). |
| dependency | [C534](Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) | Triangular factorization on support corners in (15) and upper bounds (3) and (5) there for the square injective pencils in (18). |
| dependency | [C545](Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Coordinate decomposition of the trace of a projection, using only operations over the rational regular closure here. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated column modules, images and trace dimensions for graph calculations and (17). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral comparison by dimension, with the bounded restriction checked in (17). |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Finite word tests for the moments used to compute each of two given kernel traces. |

### Decision reviewed-sampling-sections

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:10 |
| status | proved |
| reason | Disjoint positions sum the full section trace with one reciprocal length in the probability. The integer rank alternative avoids the need for a prior counterexample on torsion-free groups. The section, power and restricted angle tests thus characterize both lower bounds with the stated quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both spectral bounds, products and degrees, individual and uniform tests, regular expressions and the restricted central pencils. |
| argument | [Argument](#argument) | Whole argument including (1)–(19), the two commutator tables, probabilities, rank increments, graph systems, skew sections and both implications for the angles. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Bilinear group construction and trace of independent lamps with a shift, modified in (6)–(11) for integer tables and two independent lines. |
| dependency | [C499](Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Endpoint maps in the finite length test, adapted in (7)–(8) to return by the untwisted transport. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph comparison with auxiliary kernels, positive comparison on fixed supports, and matrix relative inverses in the actual rational regular closure. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Last output ranks, increasing Gram operators, total deficit and comparison with the full section in (14)–(15). |
| dependency | [C534](Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) | Triangular factorization on support corners in (15) and upper bounds (3) and (5) there for the square injective pencils in (18). |
| dependency | [C545](Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Coordinate decomposition of the trace of a projection, using only operations over the rational regular closure here. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated column modules, images and trace dimensions for graph calculations and (17). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral comparison by dimension, with the bounded restriction checked in (17). |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Finite word tests for the moments used to compute each of two given kernel traces. |
| review | [Independent finding R508](../audits/reviews/Yin_R_A0508_v1.md#finding) | All spectral and product conclusions, including the degrees, both equivalences, singular powers, the affiliation domain and the zero fibre of the angle formula. |
