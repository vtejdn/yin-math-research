---
author: Yin
---

# A sharp logarithmic estimate for the height coefficients of a kernel projection

I obtained this result for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for the torsion-free bounds of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2203](Yin_C_A2203_v1.md#statement) gives the rank of the part of a kernel projection that crosses a cut between heights.
The same dimension formula controls the loss of norm when that part is shifted away from the cut.
This yields a sharp trace inequality even without an integral rank hypothesis.

## Statement

### A finite compression

Use any countable group \(J\), \(G=J\times\langle z\rangle\) with \(z\) infinite cyclic and the regular traces summed on matrix diagonals.
For operators on height spaces use the trace over \(J\), summing also on the indicated heights.
Write \(L_-(W)\) for the integral of \(\log^-\) on strictly positive singular values in the relevant trace.
For a positive contraction this equals \(-\mathcal P(W)\), with the [zero omission convention](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).

Let \(L\) be a rectangular complex group-ring matrix over \(G\) with \(k\) inputs and heights in \(0,\ldots,h\).
Write
\[
  P=\pi_{\ker L},\quad P_j=\mathbb E_J(z^{-j}P),\quad
  P^{[m]}=I_m P I_m,\quad I_m=\mathbf1_{\{0,\ldots,m-1\}},
  \qquad m\ge\max(1,h)
\]
where the compression acts on just these \(m\) heights.
Use \(\|\cdot\|_2\) for the norm from the sum trace over \(J\).
Let \(\Pi\) project onto nonnegative heights, set \(F=\Pi P(1-\Pi)\) and write \(E=\operatorname{rk}_J F\).
Then
\[
 \begin{aligned}
   \sum_{j\ge1}j\|P_j\|_2^2 &\le E/4,\qquad E\le hk,\\
   \boxed{\quad
   \mathcal H_m(P):=\sum_{l\ge1}\frac1l
             \sum_{j>ml}(j-ml)\|P_j\|_2^2
       \ \le\ \frac14 L_-(P^{[m]}).\quad}                               \tag{1}
 \end{aligned}
\]
The two factors \(1/4\) are optimal already over the trivial base in width one with integral data.
For \(m=1\) the coefficient of \(\|P_j\|_2^2\) in the second sum is
\(j\sum_{l=1}^{j-1}1/l-(j-1)\).
For every fixed \(m\) it grows as \(j\log j\).

### The integral questions

For either all torsion-free groups or all finitely presented torsion-free groups take \(J\) in that class.
The following three questions are equivalent, both for individual finiteness and for uniform finite bounds.

1. Is \(L_-(A)\) finite for square \(A\) over \(\mathbb ZJ\)?
2. Is \(\mathcal H_1(P)\) finite for integral \(L=L_0+z L_1\) on the product?
3. Is \(\sum_{j\ge1} j\log(1+j)\|P_j\|_2^2\) finite for every integral \(L\) of any finite height width on the product?

Uniformity in the first two questions is at fixed matrix dimensions and bounded total absolute coefficient sum, and in the third question one also fixes the height bound \(h\).
These equivalences preserve effective bounds.
For question 2 it suffices to test
\[
    L=[-(Dz+C),\ D+Cz],\qquad
    D=I+A^*A,\qquad C=I-A^*A.                                           \tag{2}
\]
In fact for every \(J\), even with torsion,
\[
  \boxed{\quad
   4\mathcal H_1(P)=L_-\!\left(\frac{4A^*A}{(I+A^*A)^2}\right)
   =-2\mathcal P(A)+2\mathrm t_J\log(I+A^*A)-r(A)\log4 ,\quad}          \tag{3}
\]
where \(r(A)\) denotes rank.
Both diagonal blocks of \(P\) in this test are \(I/2\).
For a single countable base satisfying integer rank for all its complex matrices, the three questions are also equivalent on that base alone.

## Argument

### The two spaces of initial segments

Let \(K=\ker L\), \(\nu=\mathrm t_G(P)\), \(K_+=K\cap\Pi\ell^2(G)^k\) and \(W=\overline{\Pi K}\).
Put \(V=W\ominus K_+\).
One has
\[
                      V=\overline{\operatorname{ran}F}.
\]
Indeed on the half-line \(C_+=\Pi P\Pi\) has support \(W\) and its eigenspace at one is \(K_+\) by equality of the two projection norms.
Now \(FF^*=C_+(I-C_+)\).
In particular \(FF^*\le\frac14\pi_V\).
The [rank formula of C2203](Yin_C_A2203_v1.md#restrictions-and-supported-solutions) and [C136](Yin_C_A0136_v1.md#statement) give
\[
          \dim_J V=E\le hk,\qquad
          \dim_J M=m\nu+E,\qquad M=\overline{I_m K}.
\]
The matrix of \(F\) has exactly \(j\) copies of the block \(P_j\) for each \(j>0\), proving the first estimate in (1).

The other initial space is \(M_+=\overline{I_m K_+}\), of dimension \(m\nu\).
Here is a direct proof.
The shift \(z\) maps \(K_+\) into itself.
For \(B=K_+\ominus zK_+\), one has \(K_+=\bigoplus_{i\ge0}z^i B\) by successive orthogonal differences, since the intersection of the shifted half-lines is zero.
The bilateral translates of \(B\) consequently sum orthogonally to \(K\).
Indeed the translates of \(K_+\) generate \(K\) by density of finite-height solutions in [C136](Yin_C_A0136_v1.md#statement).
Compressing the bilateral sum of the translated projections onto height zero and taking the trace gives
\[
                    \nu=\sum_{i\in\mathbb Z}
                          \mathrm t_J((\pi_B)_{ii})=\dim_J B .
\]
On \(K_+\) the kernel of \(I_m\) is \(z^m K_+\), which proves the dimension assertion by polar decomposition.

Write \(Q\) for the projection onto \(M\ominus M_+\), of trace \(E\).
It acts on the first \(m\) heights.
The backward unilateral shift preserves \(W\) since shifting \(\Pi\xi\) back on the half-line gives \(\Pi z^{-1}\xi\).
It also preserves the orthogonal complement of \(K_+\) on the half-line by forward invariance.
Write \(S\) for its restriction to \(V\), and set
\[
        T=S^m,\qquad D_V=I_V-T^*T=(I_m|_V)^*(I_m|_V).
\]
Since \(\Pi P\Pi\le\pi_W=\pi_{K_+}+\pi_V\) and \(Q\) kills \(I_m K_+\),
\[
                  Q P^{[m]} Q\ \le\ Q I_m\pi_V I_m Q.                 \tag{4}
\]
The left side has full support on \(Q\) because \(P^{[m]}\) has support \(M\).
The right side thus has rank \(E=\dim_J V\).
By polar decomposition its positive law agrees with that of \((Q I_m|_V)^*(Q I_m|_V)\), which is at most \(D_V\).
It follows that \(D_V\) has full support on \(V\) and
\[
                              L_-(D_V)\le L_-(P^{[m]}).               \tag{5}
\]
Indeed compression from \(M\) to \(Q\) cannot increase the dimension below a positive threshold when both are restricted to their indicated supports.
The subspace in \(Q\) with small compressed quadratic form has that same small form in \(M\), so use dimension comparison with the upper spectral space in \(M\).
All other comparisons in (4) are between positive forms on spaces of the same trace.

### Iterating the backward shift

For any contraction \(T\) on a space of finite trace \(E\), let \(y(s)\) be the decreasing rearrangement of \(T^*T\) on \((0,E)\).
For every projection \(e\) on that space,
\[
           \mathrm t(e T^l T^{*l})\le
                        \int_0^{\mathrm t(e)} y(s)^l\,ds
                           \qquad(l\ge0).                            \tag{6}
\]
For \(l=0\) the integrand is one.
In the next step move \(T^*eT\) to the front by cyclicity and write it as the integral of its upper spectral projections at \(0<t<1\).
Each such projection has trace at most
\(\min(\mathrm t(e),|\{s:y(s)>t\}|)\) by the rank bound and \(T^*eT\le T^*T\).
Apply the preceding case to these projections and integrate.
For \(s<\mathrm t(e)\) the extra factor is exactly \(y(s)\) almost everywhere by the decreasing rearrangement, proving (6).

Dropping the first \(ml\) output heights of \(F\) gives the squared norm
\[
  \sum_{j>ml}(j-ml)\|P_j\|_2^2
       =\mathrm t(T^l FF^* T^{*l})
       \le \tfrac14 \mathrm t(T^l T^{*l})
       \le \tfrac14 \mathrm t((T^*T)^l),
\]
where the trace is over \(J\), including heights.
Sum with weights \(1/l\).
Since \(I_V-T^*T\) has zero kernel, the scalar logarithm series and monotone convergence give \(\mathcal H_m(P)\le L_-(D_V)/4\).
This proves (1) by (5), also when \(V=0\).
The coefficient for \(j>m\) is \(j\sum_{l\le (j-1)/m}1/l-m\lfloor(j-1)/m\rfloor\), proving the growth assertion by integral comparison.

### An exact example for every square matrix

In (2) put \(T_0=C D^{-1}\), a selfadjoint contraction.
The kernel is the graph of the unitary
\[
                      U=(z+T_0)(I+z T_0)^{-1}.
\]
Indeed in joint spectral variables \(z,t\), the two scalar factors in the fraction have the same modulus and the denominator is nonzero almost everywhere in the Haar variable for each \(t\in[-1,1]\).
The projection onto this graph has diagonal blocks \(I/2\) and lower left block \(U/2\).
The nonzero height coefficients of \(U\) are supported at positive heights, with value \((I-T_0^2)(-T_0)^{j-1}\) at \(j\ge1\).
This follows by the scalar geometric series at \(|t|<1\), and at the endpoints the quotient is constant almost everywhere.
Therefore for \(l\ge0\),
\[
 \sum_{j>l}(j-l)\|P_j\|_2^2
    =\frac14\int_{|t|<1}\sum_{j>l}(j-l)(1-t^2)^2t^{2(j-1)}
                                       \,d\mu_{T_0}(t)
    =\frac14\int_{|t|<1}t^{2l}\,d\mu_{T_0}(t).
\]
Here \(\mu_{T_0}\) uses the sum trace on the original input size.
For \(l=0\) this gives \(r(A)/4\).
For \(l\ge1\) sum with weights \(1/l\) to get \(L_-(I-T_0^2)/4\), proving (3) by functional calculus even when the kernel is nonzero.
For scalar \(A=b\ge2\) an integer and \(J\) trivial, \(P^{[1]}\) has eigenvalues \((1\pm T_0)/2\).
Thus its rank is two, \(E=1\) by C2203 and
\[
                    L_-(P^{[1]})=4\mathcal H_1(P)+\log4 .
\]
The right side tends to infinity as \(b\to\infty\), proving both optimality assertions.

### Returning to integral coefficients on the base

If question 1 has a positive answer in either class, all ranks over the corresponding complex group rings are integers by [C1396](Yin_C_A1396_v1.md#statement) with trivial finite subgroup.
For a fixed base assume this integer rank property separately.
We only need it on \(J\).

Let \(a=hk+1\), and let \(P_a^{\rm sol}\) be the projection onto solutions supported on heights \(0,\ldots,a-1\).
On that interval this is the kernel projection of the finite integral system over \(J\) with all \(a+h\) output heights.
Its translates generate \(K\) by [C136](Yin_C_A0136_v1.md#statement).
Indeed the finite interval dimensions are integers, and \(a>h\,\operatorname{rk}_G L\).
Extend the finite projection by zero on other heights.
The average
\[
     Z_m=\frac1{a+m-1}
            \sum_{i=1-a}^{m-1} I_m z^i P_a^{\rm sol} z^{-i} I_m
\]
is at most \(P^{[m]}\) and has the same support \(M\), since all omitted translates have zero restriction to the first \(m\) heights.
Consequently
\[
                L_-(P^{[m]})\le L_-(Z_m).
\]
This is a fixed regular expression on \(J\) at fixed height and size, using \(I-C^\dagger C\) for the kernel projection of a finite system \(C\) and using rational constants.
By the [integral graph of C1093](Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) its cost is at most that of an integral matrix on \(J\).
Pad by zero rows or columns to make it square.
The graph has computably bounded size and coefficient sum in the indicated parameters, by enumerating signed input occurrences as distinct labels.
This proves finiteness and the uniform implication from question 1 to question 3 by (1), with \(m=\max(1,h)\).
For effectiveness the coefficient of \(\|P_j\|_2^2\) for \(j>m\) is at least \(j(\log(j/m)-1)\), and the first line of (1) handles all smaller indices.

The implication from question 3 to question 2 follows from the weights at \(m=1\).
For the converse to question 1 use (3), dropping the nonnegative trace logarithm when bounding \(-\mathcal P(A)\) above.
The size and coefficient sum in (2) have elementary computable bounds in the same data of \(A\).
Finally \(L_-(A)+\mathcal P(A)\), interpreted as the positive logarithmic integral in the finite case, is at most the size times \(\log\max(1,\|A\|_{\ell^1})\), and an infinite negative integral means \(\mathcal P(A)=-\infty\).
Thus these finiteness and uniform assertions are precisely the two lower-bound tests.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-crossing)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T15:08 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp crossing and logarithmic inequalities on every base, exact graph formula and the three lower-bound tests. |
| argument | [Argument](#argument) | Observation on the initial segment, shift powers, functional calculus, optimality and finite integral graph. |
| dependency | [C2203](Yin_C_A2203_v1.md#decision-reviewed-window-cost) | Hankel rank at the cut and dimension of the initial segment of the full kernel. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Density of finite-height solutions, bound on the sum of errors and capture on a fixed window under integrality. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Integer rank from individual finiteness on the relevant torsion-free class. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Uniform integral graph for the regular expression on the base, controlling the omitted negative logarithm. |

### Decision reviewed-logarithmic-crossing

| Field | Value |
| --- | --- |
| date | 2026-12-28T15:11 |
| status | proved |
| reason | The quotient of the two initial segment spaces detects the full rank across the cut. The backward shift estimate gives the sharp constant and the graph test gives the exact reverse formula. R2175 checked both lower-bound equivalences and the single-base hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp crossing and logarithmic inequalities on every base, exact graph formula and the three lower-bound tests. |
| argument | [Argument](#argument) | Observation on the initial segment, shift powers, functional calculus, optimality and finite integral graph. |
| dependency | [C2203](Yin_C_A2203_v1.md#decision-reviewed-window-cost) | Hankel rank at the cut and dimension of the initial segment of the full kernel. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Density of finite-height solutions, bound on the sum of errors and capture on a fixed window under integrality. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Integer rank from individual finiteness on the relevant torsion-free class. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Uniform integral graph for the regular expression on the base, controlling the omitted negative logarithm. |
| review | [R2175](../audits/reviews/Yin_R_A2175_v1.md#finding) | Independent inspection of the full statement and argument. In the graph calculation the constant term of the unitary is the indicated contraction and its positive heights give the series. |
