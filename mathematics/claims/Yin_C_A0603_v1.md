---
author: Yin
---

# Computable rank bounds at a prime from finitely many direct powers

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
The [comparison of C602](Yin_C_A0602_v1.md#statement) uses arbitrarily many powers of the group and concludes that an analytic value is nonzero.
Here we retain the rank in the argument and bound the number of powers in terms of the numbers of terms visible at successive precisions.
The integer coefficients, the size of the pivot, the group and the prime may all vary.
For the finite search we use identities in formal variables for the unknown tails of the expressions.

## Statement

Let \(n(1),n(2),\ldots\) be nondecreasing positive integers with
\[
                  \sum_{j\ge1}\frac{1}{1+\log_2(1+n(j))}=\infty.       \tag{1}
\]
As in [C602](Yin_C_A0602_v1.md#statement), use \(D(G)\) for nonnegativity of the omitted-zero logarithmic determinant on integral square matrices over a discrete group \(G\), with left convolution and the regular trace summed on the diagonal.
Rank is the trace of the range projection.
For a prime \(p\), write \(R_p(G)\) for the ring of values \(BA^{-1}C\) in
\[
                  \mathcal B_p(G)=\varprojlim_j(\mathbb Z/p^j\mathbb Z)G ,
\]
where the integral group-ring matrix \(A\) is invertible modulo \(p\) and \(B,C\) are an integral row and column of compatible sizes.
Under \(D(G)\) write \(\theta_G x\) for the value in the affiliated algebra, well-defined by [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).

**There exist positive integers \(R,K\) and a positive rational \(\eta\), computable with oracle access to \(n\), with the following property.**
For every discrete group \(G\), every prime \(p\) and every \(x\in R_p(G)\),
\[
 \left.
 \begin{gathered}
     D(G^R),\qquad \bar x=x\bmod p\ne0,\\
     |\operatorname{supp}(x\bmod p^j)|\le n(j)\qquad(1\le j\le K)
 \end{gathered}
 \right\}
             \quad\Longrightarrow\quad
                      \operatorname{rk}_G(\theta_G x)\ge\eta .           \tag{2}
\]
Only a finite initial segment of the envelope is used, and one needs no rate of divergence in (1).
The algorithm is required to terminate on inputs satisfying the hypotheses.
For \(s=n(1)\) and \(p>(4s)^{4s}\) one can take \(R=K=1\) and \(\eta=1/(4s^2)\).

In particular, for each positive integer \(M\), computable \(R(M)\) and \(\eta(M)>0\) suffice for the following bordered rank test.
Under \(D(G^{R(M)})\), take
\[
               A=I_d-pZ,\qquad
               BC\not\equiv0\bmod p
\]
where \(B,C,Z\) are integral as above with at most \(M\) group labels in the union of their supports.
Then
\[
          \operatorname{rk}_G\begin{pmatrix}A&C\\ B&0\end{pmatrix}
                                  \ge d+\eta(M).                        \tag{3}
\]
The bound does not require coefficient heights or a bound on \(d\).
We make no claim of practical running time or of sufficiency of \(D(G)\) alone for all the small primes.

## Argument

### Large primes

Put \(m=\lfloor p^{1/(2s)}\rfloor\) and view the scalar multiples of \(\bar x\) as vectors of at most \(s\) coefficients in \(\{0,\ldots,p-1\}\).
There are \(p\) distinct such vectors.
Partition \([0,p)\) into \(m\) half-open intervals of equal length.
Two vectors lie in the same box, since \(m^s\le\sqrt p\).
Subtract them to get an integral lift \(H\) of \(\alpha\bar x\) for some integer \(\alpha\) prime to \(p\).
For \(p>(4s)^{4s}\) we have
\[
               \|H\|\le\|H\|_{\ell^1}\le sp/m
                         \le 2s p^{1-1/(2s)}
                         \le p^{1-1/(4s)} .
\]
Moreover
\[
        0<\|H\|_2^2\le\operatorname{rk}H\,\|H\|^2
                            \le\operatorname{rk}H\,s\|H\|_2^2,
\]
by the trace on the support and Cauchy–Schwarz on the coefficients.
Under \(D(G)\), [C598 (3)](Yin_C_A0598_v1.md#statement) applied to \(\alpha x\) and \(H\) gives
\[
    \operatorname{rk}(\theta_G x)\ge
              \operatorname{rk}H-\mathcal P_G(H)/\log p
           \ge\operatorname{rk}H/(4s)\ge1/(4s^2).
\]
Here \(\mathcal P\) denotes the omitted-zero logarithm.
We can now fix one prime \(p\) for the rest of the argument.

### Finite tests for a completed element

Take a group \(H\) and \(a\in\mathcal B_p(H)\) with nonzero reduction and support counts bounded by \(n(j)\) at every precision.
We impose neither a rational expression nor a determinant hypothesis on these two objects.
Let \(a_k\) be an integral lift of the reduction at precision \(k\ge1\) with coefficients in \(\{0,\ldots,p^k-1\}\), and write
\[
                 b_k=(a_{k+1}-a_k)/p^k\bmod p .
\]
For \(L=H^r\times J\) with \(r\ge1\) and \(J\) finite, use embeddings \(\Delta:H\to L\) copying the input to a nonempty subset of the \(r\) coordinates and putting identities elsewhere.
We describe data giving a strict inequality which can be certified by a finite piece of the group law and the reductions through \(k+1\).

Take a finite list of embeddings \(\Delta_i\), allowing repetitions, with a separate noncommuting variable \(y_i\) for each index.
Use a \(d\)-square matrix \(W(y)\) of polynomials of degree at most one in the variables over \(\mathbb Z_{(p)}L\).
Thus the variable terms are sums of left and right multiples of single variables, and \(\mathbb Z_{(p)}\) allows rational denominators prime to \(p\).
Take a row \(P\) of length \(d\) over \(\mathbb QL\) and a formal identity
\[
              P W(y)=
               \sum_{\beta=1}^z u_\beta
                  \big(\Delta_{i(\beta)}(a_k)+p^k y_{i(\beta)}\big)
                           v_\beta,                                    \tag{4}
\]
where \(u_\beta\) is scalar and \(v_\beta\) is a row of length \(d\), both over \(\mathbb QL\), and \(z\ge1\).
Zero terms are allowed.
The identity is to hold by collecting group coefficients of constants and of each \(g y_i h\), \(g,h\in L\).
In particular all uses of distributivity below that give (4) hold without imposing relations on the variables.

Take \(d\)-square integral matrices \(A,U,V\) over \(L\) such that
\[
                     \bar A=\bar U\,\bar W((\Delta_i b_k)_i)\,\bar V .
                                                                         \tag{5}
\]
Require for some rational \(\epsilon>0\) the strict inequality
\[
         \operatorname{rk}_L A +\operatorname{rk}_L P-d
                             -\mathcal P_L(A)/\log p>z\epsilon .          \tag{6}
\]
Allow \(\mathcal P_L(A)=-\infty\).

Suppose the finite data (4)–(6) hold after evaluating the labels in \(G\), with \(a_k,b_k\) representing \(x\in R_p(G)\) through precision \(k+1\).
Suppose \(D(G^r)\), which gives \(D(G^r\times J)\) by the [finite factor case of C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) and \(D(G)\) by inclusion.
The tail \(y=(x-a_k)/p^k\) belongs to \(R_p(G)\) by repeated [division in C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) and reduces to \(b_k\).
Substitute \(\Delta_i(y)\) in \(W\) in the completion and denote the result by \(W_x\).
The entries lie in \(R_p(G^r\times J)\), and evaluations are compatible with the embeddings.
For (4) use the analytic substitution in the affiliated algebra, which also allows the denominators of \(P,u_\beta,v_\beta\).
Each term on the right has rank at most \(\operatorname{rk}_G(\theta_G x)\) by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Writing \(\theta\) for the evaluation on the product, we obtain
\[
 \begin{split}
 \operatorname{rk}\theta(U W_x V)
  &\le\operatorname{rk}\theta(W_x)
   \le d-\operatorname{rk}P+\operatorname{rk}\big(P\theta(W_x)\big)\\
  &\le d-\operatorname{rk}P+z\operatorname{rk}_G(\theta_G x).
 \end{split}
\]
The middle inequality follows by taking the kernel of \(P\) on the image module.
Applying [C598 (3)](Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) using (5) now gives
\[
          z\operatorname{rk}_G(\theta_G x)\ \ge\
              \operatorname{rk} A+\operatorname{rk}P-d
                            -\mathcal P(A)/\log p>z\epsilon .             \tag{7}
\]
This inference is valid in any ambient group realizing the finite data, even when the labels used there generate a proper subgroup.

### Existence of a strict test before any determinant assumption

We prove existence for every \(H,a\) above, by retaining an explicit right side instead of the zero row in the proof of [C602](Yin_C_A0602_v1.md#statement).
This also explains why neither bounded integer coefficients nor homomorphisms from nearby groups onto quotients of \(H\) are needed.

Let \(N\) be the largest normal locally finite \(p\)-subgroup of \(H\).
Here it is taken in the entire group, without a restriction to the sofic radical.
The finite-product proof of existence in [C602](Yin_C_A0602_v1.md#subgroups-used-in-the-proof) applies unchanged to this choice.
Choose \(t\in H\) with \(a_t\) a unit, writing \(a_h\) with a group subscript for group coefficients in this paragraph.
Put \(b_f=a_{tf}\) on \(N\).
Its counts satisfy [C601 (1)](Yin_C_A0601_v1.md#statement) since \(n(j)\) bounds them and the logarithm base changes by a constant.
As \(b_1\ne0\), the purely algebraic result C601 (2) implies failure of \(P^*(N,b)\).
Thus for some \(k\ge1\), \(l\ge1\) and finite \(F\le N\) containing the support of \(b\bmod p^k\), the algebra generated by [C600 (2)](Yin_C_A0600_v1.md#the-simultaneous-bounds) on \(F^l\) is unbounded, using all diagonal embeddings containing coordinate zero.

Choose a finite cyclic group \(J_0\) of order prime to \(p\) at least \(2^{l-1}\), with distinct \(z_D\) for the indicated subsets \(D\) of the \(l\) coordinates.
In \(H_0=H^l\times J_0\) the largest normal locally finite \(p\)-subgroup is \(N_0=N^l\times\{1\}\) by projection and the order of \(J_0\).
Use the expression
\[
           w=\sum_D \Delta_D(t^{-1}a) z_D
\]
in the completion.
Here \(\Delta_D\) denotes the indicated diagonal embedding into \(H_0\).
At precision \(k\) collect \(w\) on distinct cosets \(N_0 s\) into an integral expression \(w_0=\sum_s h_s s\).
On \(N_0 z_D\) take representatives \(z_D\) and the corresponding copies of one integral lift of \(b\bmod p^k\) supported in \(F\), as in [C600](Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test).
Only the labels from \(N\) after translation by \(t^{-1}\) enter these cosets.
Enlarge \(F^l\) to a finite subgroup \(E\le N_0\) containing the supports of all the \(h_s\).
With \(T=\mathbb Z_{(p)}\), the powers of
\[
                        K=p^{-k}\sum_s TE h_s TE
\]
have unbounded coefficient denominators.
Indeed a common lower bound on valuations would persist on taking the \(\mathbb Z_p\)-span and then restricting to the original diagonal generators inside \(F^l\), a contradiction.

We explain the formal version of [C595 (6)–(7)](Yin_C_A0595_v1.md#a-row-from-consecutive-powers).
Introduce symbols \(y_D\) for the diagonal copies of the tail of \(a\).
In the formula
\[
 \widehat w=\sum_D\Delta_D(t^{-1})
                              (\Delta_D(a_k)+p^k y_D) z_D,\qquad
                   y'=(\widehat w-w_0)/p^k ,
\]
the constant coefficients of \(y'\) are integral by the choice of \(w_0\).
Its reduction on substituting \(y_D=\Delta_D(b_k)\) modulo \(p\) is the reduction of the tail of \(w\) relative to \(w_0\).

Apply the [idempotent and minor argument of C595](Yin_C_A0595_v1.md#a-consequence-of-unbounded-powers) to the unbounded powers just obtained, on the finite \(p\)-group \(E\).
It gives C595 (4) and hence the consecutive lattices (5) there.
For their concatenated row \(\lambda\ne0\) of length \(d_0\) over \(\mathbb Q E\), form the matrix \(X\) in the column construction of C595, using the present \(y'\) as its variable input.
Its entries are affine over \(T H_0\).
For a basis element \(\gamma h_s f\), \(f\in E\), the corresponding entry of \(\lambda X\) is precisely
\[
 \gamma h_s f+\sum_{v\ne s}\gamma h_v v s^{-1}f
                              +p^k\gamma y's^{-1}f
                         =\gamma\widehat w s^{-1}f .                    \tag{8}
\]
Indeed the construction expands each \(\gamma h_v\) in the same lattice basis, and \(p^k\gamma\) in the next block below or with coefficients in \(pT\) on returning to the first block.
In the reduction, the terms with \(v\ne s\) carry labels outside \(N_0\).
Thus the reduction of \(X\) after the prescribed substitution, restricted to \(N_0\), is lower triangular with diagonal one.
The identity (8) uses no evaluation of a variable and no claim that \(w\) vanishes analytically.

We now use the construction leading to [C602 (4)–(7)](Yin_C_A0602_v1.md#the-row-obstruction-on-the-locally-finite-subgroup), with the following precise choices.

* Use \(H_0,N_0,E,\lambda,X\) as group, normal subgroup, finite subgroup, row and matrix.
  List **all** the distinct labels of the substituted reduction outside \(N_0\), say \(g_1,\ldots,g_v\).
  Use the trivial projection and \(c=1\) in C602, with no auxiliary sofic factor.
  For each \(g_i\), the three [normal-closure alternatives there](Yin_C_A0602_v1.md#subgroups-used-in-the-proof) apply because \(N_0\) is now the largest normal locally finite \(p\)-subgroup in the entire group.
  The argument requires just normality of each closure and the exclusion \(g_i\notin N_0\).
* Work in \(L=H_0^{v+1}=H^{l(v+1)}\times J_0^{v+1}\).
  For each embedding \(\iota_U\) of \(H_0\) copying to coordinate zero and to the chosen other coordinates, apply it to the group coefficients of \(X\).
  Replace \(y_D\) by a variable \(y_{U,D}\) corresponding to the composed embedding \(\iota_U\Delta_D\) of \(H\).
  This is an allowed diagonal embedding, and it sends the prescribed tail reduction to the one needed for that copy.
* Form \(Y,Z_{ij,n'},W_{n'}\) as in C602, using \(n'\) for the sequence index in its second case.
  They are affine over the group ring with coefficients in \(T\), since the formulas take only sums and left and right multiples of the copies of \(X\) and add constants.
  Their stated reductions in C602 use just the substituted reductions.
  In particular after interchanging indices, \(W_{n'}\) has size \(d=m d_0\) and its reduction is block lower triangular with all diagonal blocks \(\bar h_{n'} I_m\) as there.

For clarity, the nonzero row \(P\) of C602, with the same permutation of indices, now gives (4) in place of exact annihilation.
For each copy of \(X\), multiplication on the left by \(\lambda^{(0)}\) times the initial averaging projection of C602 is exactly the same projection times the copy of \(\lambda X\), since \(\lambda\) uses only labels in \(E\).
By (8) this has the required right side.
Thus the alternating sum \(Y\) has such an identity.
For the new left multipliers \(k'\) the [larger averaging projection in C602 (5)](Yin_C_A0602_v1.md#keeping-the-annihilator-fixed) satisfies \(E' k' E_{\rm init}=E' k'\).
The entries of \(\lambda^{(0)}\) commute with these multipliers and the averages.
Hence the identity passes by left and right multiplication to every \(Z_{ij,n'}\).
The final row uses \(zE'=z\) in the notation of C602, and the added constant part of \(W_{n'}\) is killed exactly by \(zV^*=z\) there.
This proves (4) by distributivity with rational group coefficients.
The row \(P\) is fixed and nonzero throughout the sequence, by the fixed left labels and the disjoint coordinate calculation in C602.
Its positive rank is independent of \(n'\).
The number of terms in (4) can vary.

Take the integral block lower triangular lift \(B_{n'}\) of the prescribed reduction with the same diagonal blocks \(h_{n'}I_m\) as in [the singular comparison of C602](Yin_C_A0602_v1.md#the-singular-comparison).
Use \(U=V=h_{n'} I_d\) in (5) and \(A=U B_{n'} V\).
The direct computation there, before using any determinant bound, gives
\[
                \operatorname{rk} A\longrightarrow d,\qquad
                \mathcal P_L(A)=3d\,\mathcal P_L(h_{n'})\longrightarrow0 .
\]
This holds also for the constant construction with no elements of increasing order.
Choose one index for which the left side of (6) is positive.
There are then finitely many terms in (4), so a positive rational \(\epsilon\) satisfying (6) exists.
This completes the proof of existence without using \(D(H)\).

### Computing the bounds

For fixed \(p,n\), take a countable free group with \(n(j)\) marked letters reserved for each \(j\ge1\).
As in [C466](Yin_C_A0466_v1.md#effective-compactness-and-radicals), use bits for membership of every word in a normal subgroup, together with a finite alphabet of coefficients modulo \(p^j\) for the labels at level \(j\).
Allow unused labels of coefficient zero.
Impose the normal subgroup axioms, equality of consecutive reductions after collecting terms in the quotient and nonvanishing of the first reduction.
Each requirement is a computably enumerable collection of finite tests with oracle \(n\).
The resulting space is closed in a countable product of finite sets, hence compact by [product compactness](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces).
Every point gives an \(H,a\) as used in the existence argument, with \(H\) the marked quotient.

Search over the finite data (4)–(6) using words in the marks for group labels and multiplication tables for finite \(J\).
Only finitely many bits are needed to check (4) and (5).
For (4) one separately collects the constants and the coefficient pairs at each variable.
In (6) the ranks have increasing rational lower approximations by tracing
\(I-(I-B^*B/M)^j\) for \(B=A,P\), with \(M\ge1\) a rational bound on \(\|B\|^2\) from the sum of absolute coefficients.
This follows by spectral calculus, including the zero singular values.
The logarithm has decreasing rational upper approximations from [C466 (2)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation), also when it is \(-\infty\).
Rational intervals for the positive number \(\log p\) narrowing to it can be obtained from the same geometric series for \(-\log(1-(1-1/p))\).
Every finite approximation to these traces uses only finitely many bits on the group coordinates and the table of \(J\).
Hence the strict inequality can be certified by a finite test whenever true.
Each such certificate is valid on every group satisfying the queried bits.
All queries of equalities or inequalities between words are finite bit queries, independent of any algorithm for the group word problem.

Enumerate the cylinders certifying these data together with the cylinders violating a defining requirement of the closed space.
By existence these cover the entire product.
Test finite initial families for a cover by checking the finitely many coordinates mentioned.
Compactness guarantees that this search terminates.
Take the maximum \(R\) of the numbers \(r\) used, the minimum \(\eta\) of the positive \(\epsilon\)'s used and a level \(K\) at least all levels mentioned.
Include level one, the levels of all marked letters appearing in queries, and levels \(k,k+1\) of each certificate.
In enumerating the cylinders we include their finite defining tests and the data used to produce them, even for bits whose values did not affect the test.

For an actual \(G,x\) satisfying the hypotheses through \(K\), mark the required supports at those levels in \(G\).
Use arbitrary additional labels and coefficients at the higher levels, and honest group bits throughout.
The point need not satisfy the higher reduction conditions.
It avoids all the selected violation cylinders because they use only requirements through level \(K\).
Hence some selected certificate holds.
The tested group may be a subgroup of \(G\), but the trace computations agree in \(G\) by right-coset decomposition.
Since \(D(G^R)\) passes to each \(G^r\) with \(r\le R\) by the same decomposition, (7) proves (2).
Take maxima of \(R,K\) and a minimum of the bounds over the finitely many remaining primes and the large-prime case.
This gives one algorithm uniform in the indicated sense.

### The bordered consequence

For (3) use \(x=B(I_d-pZ)^{-1}C\).
At level \(j\) the geometric sum gives a representative
\[
                        \sum_{i=0}^{j-1}p^i B Z^i C .
\]
Each label is a product of length at most \(j+1\) from the same set of at most \(M\) elements.
Adjoin the identity for padding.
The bound \(n(j)=(1+M)^{j+1}\) satisfies (1) and works regardless of repeated labels, matrix size and coefficients.
The reduction is nonzero by hypothesis.
Finally the [affiliated elimination of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) gives rank \(d+\operatorname{rk}(\theta_G x)\).
Apply (2).

## Current assessment

[Selected decision](#decision-reviewed-computable-rank-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T12:10 |
| status | open |
| reason | The formal right sides keep track of the analytic rank through the row construction. The existence of the strict tests and the uniform finite search await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable finite powers, precision and rank bounds in (2), the explicit large-prime case and the bordered consequence (3). |
| argument | [Argument](#argument) | Whole proof including (4)–(8), the formal identities, largest locally finite subgroup in the whole group, and the finite cover with only a finite input promise. |
| dependency | [C602](Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) | Normal-closure alternatives, averaging and triangular comparison, with the entire group replacing the intersection of kernels and a formal right side replacing analytic annihilation. |
| dependency | [C601](Yin_C_A0601_v1.md#decision-reviewed-twisted-traces) | Purely algebraic (2) under the divergent sum for a locally finite p-group. |
| dependency | [C600](Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test) | Diagonal copies with distinct finite labels, collecting them on the specified cosets. |
| dependency | [C598](Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Part (3) for a single prime and a singular integral lift, used only in the rank inferences. |
| dependency | [C595](Yin_C_A0595_v1.md#a-row-from-consecutive-powers) | Finite-group unbounded powers argument through the column calculation in (7) there, keeping its right side as in (8) here. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, rational operations, division and the final border. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage to the product with the finite factor. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and ranks. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper approximations using the omitted-zero convention and finite Boolean tests. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22 for the finite subcover in a product of finite sets. |

### Decision reviewed-computable-rank-gap

| Field | Value |
| --- | --- |
| date | 2026-12-14T12:22 |
| status | proved |
| reason | The formal right sides survive the averaging identities before any determinant estimate. The strict trace inequality can be certified by finitely many bits. The finite subcover charges every precision used and gives one positive bound, with large primes controlled directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable finite powers, precision and rank bounds in (2), the explicit large-prime case and the bordered consequence (3). |
| argument | [Argument](#argument) | Whole proof including (4)–(8), the formal identities, largest locally finite subgroup in the whole group, and the finite cover with only a finite input promise. |
| dependency | [C602](Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) | Normal-closure alternatives, averaging and triangular comparison, with the entire group replacing the intersection of kernels and a formal right side replacing analytic annihilation. |
| dependency | [C601](Yin_C_A0601_v1.md#decision-reviewed-twisted-traces) | Purely algebraic (2) under the divergent sum for a locally finite p-group. |
| dependency | [C600](Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test) | Diagonal copies with distinct finite labels, collecting them on the specified cosets. |
| dependency | [C598](Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Part (3) for a single prime and a singular integral lift, used only in the rank inferences. |
| dependency | [C595](Yin_C_A0595_v1.md#a-row-from-consecutive-powers) | Finite-group unbounded powers argument through the column calculation in (7) there, keeping its right side as in (8) here. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, rational operations, division and the final border. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage to the product with the finite factor. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and ranks. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper approximations using the omitted-zero convention and finite Boolean tests. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22 for the finite subcover in a product of finite sets. |
| review | [Independent finding R552](../audits/reviews/Yin_R_A0552_v1.md#finding) | All of (1)–(8), the formal identities, finite precision promise, uniformity in the group and coefficients, and the two explicit applications. |
