---
author: Yin
---

# Comparing two retention probabilities detects the logarithmic integral

For an invariant column operator take the mean projection onto the kernel after independent restriction.
At each finite order, regularize this mean at a power of the retention probability.
The limit detects exactly the closed span of the kernel vectors supported on at most that many sites.
The square distance between the regularized means at retention \(p\) and \(p^2\), integrated with measure \(dp/p\), tests a logarithmic determinant.
This comparison does not require the limiting rank or projection in its input.

I obtained the estimates on 26 December 2026 UTC for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The proof uses the [operator norm expansion in C1909](Yin_C_A1909_v1.md#statement).
For incidence operators the third order suffices.

## Statement

Let \(I=G\times\{1,\ldots,n\}\) for a countable discrete group \(G\).
Take a contraction \(Y:\ell^2(I)\to\mathcal H\) with \(Y^*Y\) commuting with simultaneous right translations.
For \(S\subset I\) let \(K_S\) be the orthogonal projection onto \(\ker Y\cap\ell^2(S)\), extended by zero.
Fix an integer \(m\ge1\) and \(0<\gamma\le1\) bounding below every positive singular value of the restrictions to at most \(m\) columns, as available in [C1909](Yin_C_A1909_v1.md#the-invariant-case).
Use the graph joining distinct sites where \(|(Y^*Y)_{ij}|>\gamma^2/(2m)\).
Set
\[
      A_m=\sum_{\substack{1\le |S|\le m\\S\ {\rm connected}}} K_S,
          \qquad
      P_m=\pi_{\overline{\operatorname{span}}\{\xi\in\ker Y:
                                       |\operatorname{supp}\xi|\le m\}} .
\]
This is a locally finite sum in \(M_n(\mathbb CG)\) with support projection \(P_m\).
Use the summed trace \(\mathrm t\), \(\|B\|_2^2=\mathrm t(B^*B)\), and let
\[
              \mathcal L(A)=\int_{(0,1]}-\log u\,d\mathrm t
                                       \mathbf1_{[0,u]}(|A|).
\]

Take \(D_p\) selecting sites independently with probability \(p\).
Use the deterministic operators and the nonnegative integral
\[
      F(p)=\mathbb E K_{D_p},\qquad
      R_m(p)=F(p)(F(p)+p^{m+1/2}I)^{-1},\qquad
      \mathcal E_m=\int_0^1\|R_m(p)-R_m(p^2)\|_2^2\,\frac{dp}p .
\]
Then
\[
 \boxed{\quad
     R_m(p)\ \longrightarrow\ P_m\ \text{ in }L^2
                         \quad(p\downarrow0),\qquad
     c\mathcal L(A_m)-Cn\le\mathcal E_m\le C\mathcal L(A_m)+Cn .
      \quad}                                                         \tag{1}
\]
Here \(c,C>0\) depend only on \(m,\gamma\), and may change between estimates.
The integral can be infinite.
The result holds unchanged for the assertions in (1) if \(F(p)\) also counts the selected positive singular values in any Borel choice of intervals \((0,t(p)]\), \(0\le t(p)\le\gamma/3\), as in [C1909 (2)](Yin_C_A1909_v1.md#statement).

For integral \(T\) over \(G\) with \(\|T\|\le R\), \(R\ge2\), use \(Y=T/R\) and \(\gamma=R^{-m}\).
A positive integer bounded in terms of just \(m,R\) clears the coefficients of \(A_m\).
The total absolute coefficient sum after this scaling is bounded in terms of \(n,m,R\).
The same assertions hold for the same \(\gamma\) with \(Y\) the projection onto the orthogonal complement of \(\ker T\).

### Where the three original tests occur

For \(m=1,2\), \(A_m\ge P_m\).
On any group \(P_m\) then has group-ring entries, and on a torsion-free group its trace is an integer.
In particular \(\mathcal E_m\le Cn\).

At \(m=3\) take just the edge incidence matrices of the [graphs in C1910](Yin_C_A1910_v1.md#statement), divided by eight.
There are at most \(24\) edges at any vertex and at most three triangles on each edge.
The allowed phases have product one around each triangle.
One may take the same absolute \(\gamma>0\) in all cases.
For these inputs \(F(p)=\mathbb E K_{D_p}\) is analytic in operator norm near zero, with
\[
               F(p)=\tfrac13 p^3 B B^*+O(p^4),
\]
where \(B\) is the triangle boundary matrix using all triangles in the graph.
The radius has an absolute positive lower bound and the error in norm has an absolute constant.
All coefficients of \(\mathrm t F(p)\) are integers on torsion-free groups.
Nevertheless the following are exact tests.

* For [A0001](../tasks/Yin_T_A0001_v1.md#contract) on a fixed torsion-free group, ask whether \(\lim_{p\downarrow0}\mathrm t R_3(p)\) is an integer on every such weighted graph.
* For complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) on a fixed finitely generated torsion-free group, ask whether the \(L^2\) limit of \(R_3(p)\) always has entries in the actual division closure of the complex group ring.
* For [A0006](../tasks/Yin_T_A0006_v2.md#contract) use only ordinary graphs with weights one, on the same groups under test.
  Individual determinant class is equivalent to finiteness of \(\mathcal E_3\) on every such graph.
  The uniform bound question is equivalent to uniform bounds on \(\mathcal E_3\) at each fixed number of edge orbits.
  There is an ordinary example on a finitely presented group with torsion for which \(\mathcal E_3=\infty\).

In the last test the integral may be restricted to an absolute neighborhood of zero where the expectation uses only almost surely finite connected components.
The integral compares the regularizations of the **means**, so each probability uses its own marginal law.
No coupling between two random samples is part of the test.

## Argument

### The two positive bounds

By [C1909](Yin_C_A1909_v1.md#a-graph-for-short-relations) each site is in at most \(M=M(m,\gamma)\) connected sets in the definition of \(A_m\), and each short kernel splits over graph components.
This proves the assertion on \(P_m\).
The graph and projections are equivariant, and at each root only finitely many columns of the sum can occur.
Thus \(A_m\) belongs to the group ring in the indicated size and \(A_m\le M I\).

For every realization the sum of those \(K_S\) with \(S\subset D_p\) is bounded by \(M K_{D_p}\).
Indeed it is supported in this projection and bounded by \(M I\).
Take expectations.
The probability for \(S\) is \(p^{|S|}\ge p^m\).
For the opposite estimate use the expansion of C1909 at order \(m\).
Every summand of each \(B_j\) is an alternating sum of projections on subsets of a connected set of size \(j\).
Each projection is dominated by that of the whole set.
Consequently
\[
                M^{-1} p^m A_m\le F(p)
                       \le C p A_m+C p^{m+1} I                       \tag{2}
\]
for \(0<p\le p_0(m,\gamma)\).
For the interval version the lower bound is preserved by adding positive spectral mass and the expansion still has the same coefficients.
The fields are measurable in \(p\) by using uniform variables at the sites and bounded Borel functional calculus.

If \(Y\) comes from an integral \(T\) as stated, take \(\gamma=R^{-m}\) for the asserted uniform construction.
For either operator the restricted kernel is that of \(T\) on the same finite set.
Its Gram matrix \(G_S\) for \(T\) is integral of norm at most \(R^2\).
Divide its characteristic polynomial by the full power of the variable at zero, obtaining \(q_S\).
Then \(K_S\) on the set equals \(q_S(G_S)/q_S(0)\) by spectral calculus, with the convention \(q_S=1\) for a zero matrix.
The integer \(|q_S(0)|\) lies between one and \(R^{2m}\).
Thus \(\lfloor R^{2m}\rfloor!\) clears all entries.
Every summand has entries bounded by one and each root receives at most \(m M\) such terms in its row.
This proves the coefficient bound.

### Recovery of the span and its small positive spectrum

Write \(P=P_m,\ A=A_m,\ R_p=R_m(p)\), and let \(b_A(v)=\mathrm t\mathbf1_{(0,v]}(A)\).
Inverting the shifted positive bounds in (2) gives
\[
      (I+C p^{1/2-m} A+C\sqrt p I)^{-1}
                  \le I-R_p\le (I+M^{-1}p^{-1/2} A)^{-1}.            \tag{3}
\]
The two summands in
\[
             d(p)=\|P-R_p\|_2^2
                  =\mathrm t(P(I-R_p)^2 P)
                         +\mathrm t((I-P)R_p^2(I-P))
\]
use orthogonal input spaces.
Since both \(R_p\) and \(I-R_p\) are positive contractions, (2)–(3) give
\[
      c\, b_A(p^{m-1/2})\le d(p)
          \le\mathrm t\big(P(I+M^{-1}p^{-1/2} A)^{-1}\big)+Cn\sqrt p .
                                                                        \tag{4}
\]
For the lower bound use the spectral subspace \(0<A\le p^{m-1/2}\).
The left side of (3) is bounded below there by a fixed positive scalar, so \(I-R_p\) has at least that norm on every unit vector there, even without commuting with \(A\).
For the last upper term compress \(R_p\le p^{-m-1/2} F(p)\) to the kernel of \(A\).
The upper bound tends to zero by dominated convergence on the positive spectrum and proves the \(L^2\) limit.

Integrating (4) gives
\[
      c\mathcal L(A)-Cn\le\int_0^1 d(p)\,\frac{dp}p
                                    \le C\mathcal L(A)+Cn .           \tag{5}
\]
Indeed the lower integral on \(p\le p_0\) uses \(v=p^{m-1/2}\) in \(\int_0^1 b_A(v)\,dv/v\).
The missing finite interval costs at most a constant times \(n\).
For an eigenvalue parameter \(v>0\) the first upper integrand gives \(2\log(1+M\sqrt{p_0}/v)\) after integration.
Use Tonelli and the trivial bound \(d(p)\le n\) for \(p\ge p_0\).

### Eliminating the unknown projection

Put \(h(t)=R_m(e^{-t})-P\) in the Hilbert space of the trace for \(t>0\).
The integral in (5) is its squared \(L^2(dt)\) norm.
The dilation \(h(t)\mapsto h(2t)\) on that space has norm \(2^{-1/2}\).
Consequently
\[
       (1-2^{-1/2})^2\int_0^1 d(p)\,\frac{dp}p
          \le\mathcal E_m
          \le(1+2^{-1/2})^2\int_0^1 d(p)\,\frac{dp}p .               \tag{6}
\]
For the left inequality when the integral of \(d\) is not known to be finite, assume \(\mathcal E_m<\infty\).
Sum the differences \(h(2^j t)-h(2^{j+1}t)\) over \(0\le j<l\).
Their \(L^2(dt)\) norms sum to at most \(\sqrt{\mathcal E_m}/(1-2^{-1/2})\), and the telescoping sum converges pointwise in the Hilbert norm \(\|\cdot\|_2\) to \(h(t)\) by the limit already proved.
Fatou proves the claim without any integrability hypothesis on \(h\).
This gives (1).

### One and two sites

For \(m=1\) only the zero columns contribute.
For \(m=2\) those still contribute by their singleton projections, and there are no graph edges incident to them.
Among nonzero columns only parallel pairs can contribute.
Each parallel class is a clique in the graph by the single-column lower bound, and has size at most \(\gamma^{-2}\) since \(Y\) is a contraction.
Write its columns as \(a_i v\) with \(\|v\|=1\).
On that class the two-site kernel is the line spanned by \(a_j\delta_i-a_i\delta_j\).
The sum of the outer products of these vectors over \(i<j\) is
\[
            \|a\|^2 I-\overline a a^{\mathsf T},
\]
as one sees on the diagonal and off it.
Each squared length is at most \(\|a\|^2\), so the sum of the line projections dominates the projection onto the kernel of the row \(a^{\mathsf T}\).
The latter is their joint span projection.
This proves \(A_2\ge P_2\).
There are only finitely many orbits of classes since they are disjoint, equivariant and each meets a root after translation.
The projection therefore has group-ring entries.
Each class stabilizer is finite and on a torsion-free group trivial, so the trace contributed by its orbit is the integer dimension of the class kernel.
The zero columns add one per orbit.
The asserted bound follows from (1).

### Three sites and cycle projections

For the incidence map \(8Y\), each column has two entries of modulus one and the row sums in absolute value are at most \(24\).
Thus its norm is at most \(\sqrt{48}\) by Cauchy–Schwarz.
On at most three edges the graph is a forest or a triangle with possibly additional isolated vertices.
On the forest all phases can be removed by vertex and edge unitary diagonals, assigning vertex phases successively along edges.
On the triangle the same assignment works on its last edge because the phase product is one.
Thus \(\gamma=8^{-3}\) works by the finite Gram calculation in C1909.

There is no one-site or two-site dependence.
A forest has none by removing leaves, and a triangle has just its one cycle relation since removing one edge leaves two independent columns.
Its squared length is three.
Consequently \(A_3=B_3=BB^*/3\), where \(B_3\) denotes the coefficient in [C1909 (1)](Yin_C_A1909_v1.md#statement).
This proves the displayed expansion using (2) there.
For the exact kernel version take as the graph on sites the graph joining edges sharing a vertex.
Its degree is at most \(46\).
For \(p\) sufficiently small there is almost surely no infinite selected component.
Indeed the probability of a connected selected set of size \(j\) at a root is bounded by \(p^j(4\cdot46)^{j-1}\), by the ordered tree count of C1909, and there are only countably many sites.
The incidence operator sends different components into disjoint coordinate spaces.
Hence the expectation equals the sum (4) of [C1909](Yin_C_A1909_v1.md#the-lower-estimate-from-small-components) now taken over **all** finite connected sets in this graph.
For \(|p|\le1/(32\cdot46)\) the same geometric estimate bounds the norm of the tail by a convergent geometric series in the size.
For each size the sum is an operator polynomial by grouping the finitely many possible boundary sizes.
This proves analyticity.
The Taylor coefficients of the trace are the integer coefficients of [C1909 (3)](Yin_C_A1909_v1.md#the-invariant-case) when the group is torsion-free.

Now \(P_3\) is the range projection of \(B\), and trace convergence follows from \(L^2\) convergence in the finite trace.
Apply [C1910 (1)–(2)](Yin_C_A1910_v1.md#allowing-three-triangles-per-edge) to obtain the first two tests.
For the third, dividing \(BB^*\) by three changes its negative logarithmic part by at most \(n\log3\).
A bound on edge orbits bounds the number of triangle orbits by counting incidences with multiplicity on the free orbits.
Indeed each triangle contributes three incidences and each edge at most three.
Thus the total coefficient sum of the ordinary \(BB^*\) is bounded in this regime, and so is the positive part of its logarithm.
Use (1) and the uniform transfer in C1910 in both directions.
The divergent example there gives the last assertion.
Restricting the integral to \(0<p<c_0\) for any absolute \(0<c_0<1\) changes it by at most \(n\log(1/c_0)\), since the difference of two positive contractions has norm at most one.

The analytic expansion of the mean alone leaves the small positive spectrum of its third coefficient uncontrolled.
In particular it gives no integrable rate of convergence in (1) for the unrestricted torsion-free tests.

## Current assessment

[Selected decision](#decision-reviewed-two-probabilities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The limits and logarithmic comparison, variants, uniform arithmetic parameters, thresholds at orders one and two, and the three tests at order three. |
| argument | [Argument](#argument) | Two positive bounds, inverse regularization, dilation and integrability, short relations, analyticity for the graphs and transfer to the tasks. |
| dependency | [C1909](Yin_C_A1909_v1.md#decision-reviewed-small-retention) | Finite gaps, norm expansion including positive thresholds, rooted connected sets and the trace coefficients. |
| dependency | [C1910](Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | All triangle matrices, the three equivalences on the original group and the divergent example on a group with torsion. |

### Decision reviewed-two-probabilities

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:28 |
| status | proved |
| reason | I accept (1) and the graph tests after R1876 checked the projection estimates, the dilation in both directions and the third-order specialization. The order is explicitly a positive integer as in C1909. The integral measures an unknown rate even though the limit always exists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The limits and logarithmic comparison, variants, uniform arithmetic parameters, thresholds at orders one and two, and the three tests at order three. |
| argument | [Argument](#argument) | Two positive bounds, inverse regularization, dilation and integrability, short relations, analyticity for the graphs and transfer to the tasks. |
| dependency | [C1909](Yin_C_A1909_v1.md#decision-reviewed-small-retention) | Finite gaps, norm expansion including positive thresholds, rooted connected sets and the trace coefficients. |
| dependency | [C1910](Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | All triangle matrices, the three equivalences on the original group and the divergent example on a group with torsion. |
| review | [R1876](../audits/reviews/Yin_R_A1876_v1.md#finding) | Independent review for positive integer orders, including arithmetic parameters and the equivalences at three sites. |
