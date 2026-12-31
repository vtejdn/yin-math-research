---
author: Yin
---

# Testing one group list with unbounded rational coefficients on its paths

The joint test of [C2784](Yin_C_A2784_v1.md#joint-tests) requires errors on many words with the same input.
For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), we return to the single output in [C1574](Yin_C_A1574_v1.md#setup).
We allow unbounded relative inverses in the individual paths, and no operator norm budget on their products.
One positive logarithm is needed on the full stack of products.
For the negative logarithms it suffices to test a bounded number of integral matrices on the coefficient group, with sizes growing at most linearly in the length of one path.

## Statement

### The list

Use countable discrete groups \(H,G,L,F_0\), a right invariant total order on \(F_0\), and
\[
           F=F_0*\langle x\rangle,\qquad
           B=H\times G\times L\times F,\qquad B_0=H\times G\times L_0\times F
\]
where \(x\) has infinite order and \(L_0\le L\).
Use the left regular group trace summed on matrix diagonals \(\mathrm t\), the trace square norm \(\|X\|_2^2=\mathrm t(X^*X)\), and \(U_H\) for the affiliated algebra over \(M_H=\mathcal N(H)\), likewise for the other groups.
Use closed operations and relative inverses \({}^\dagger\) between supports, zero on the kernel of the adjoint.
Let \(\mathcal R\subset U_H\) be a complex unital star-regular algebra containing the group algebra and closed under matrix relative inverses, with matrix ranks in \(d^{-1}\mathbb Z\), \(d\) a fixed positive integer.
For instance one can use the regular closure when the complex group-ring ranks have this denominator, by the graph kernel difference in [C1362 (6)](Yin_C_A1362_v1.md#integral-matrices-for-the-kernels-and-the-positive-tails), using complex coefficients without clearing denominators.

Take finite nonempty sets \(\mathcal U,\mathcal V\subset F_0\), \(N=|\mathcal U|\,|\mathcal V|\), and
\[
     P_u\in M_{k,s}(\mathcal R),\qquad Q_v\in M_{s,n}(\mathcal R),\qquad
     W_{uv}=P_u Q_v,\quad u\in\mathcal U,\quad v\in\mathcal V .
\]
Use \(P_u=0\) elsewhere.
Assume each \(W_{uv}\) is a product of length at most \(l\ge1\) of compatible matrices obtained by substitutions in a fixed finite set of rational expressions on \(H\).
Each factor uses group labels and fixed rational scalars, arithmetic, adjoints, blocks and relative inverses.
Allow the factors, substitutions and lengths to vary with the two indices.
All constants \(C\) below depend only on \(k,s,n,d\) and this finite set unless otherwise indicated.
Write
\[
          c=\mathrm t\log\left(I+\sum_{u,v}W_{uv}^* W_{uv}\right).
\]
Here \(c\) can be infinite.

Use any labels \(g_v\in L\), including repetitions, \(c_v=v x v^{-1}\), and the HNN extension \(J\) of \(B\) with stable letter \(h\) fixing \(H\) pointwise and conjugating \(c_v\) to \(g_v c_v\).
The associated subgroups are given by the two lists together with \(H\).
Write \(g_v=\lambda_v g'_v\) using fixed representatives for the left cosets of \(L_0\) and \(g'_v\in L_0\).
For \(Z\in M_{n,k}(U_{B_0})\), take the single output
\[
                         Y=\sum_{u,v} h u x v^{-1} h^{-1} W_{uv}Z.
\]
At the input allow an arbitrary \(k\)-square projection \(p\) over \(M_{B_0}\) and orthogonal projections \(\pi_\lambda\) of the same size there, indexed by the representatives and summing to the identity.
Take the target
\[
                          A=\sum_\lambda \lambda\,\pi_\lambda p .
\]
The sum makes sense in trace square norm, and we also allow its affiliated interpretation.
No commutation of \(p\) with the \(\pi_\lambda\) is imposed.

### The cost outside a fixed set of labels

There is a subset \(\Lambda\) of the representatives, of size at most \(ds(1+dn)\), and a list \(\mathcal T\) of at most \(C\) square integral matrices over \(H\).
The sizes and the sums of absolute coefficients of the matrices are at most \(C l\), and each scalar entry has total absolute coefficient sum at most \(C\).
All of these choices precede \(p,\pi_\lambda,Z\) and the accuracy.
Use
\[
   \begin{split}
       \Theta(a)&=\sup\left\{
        \left(\mathrm t p-\sum_{\lambda\in\Lambda}\mathrm t\pi_\lambda\right)_+:
                         \|Y-A\|_2\le e^{-a}\right\}\qquad(a\ge0),\\
       b_T(t)&=\mathrm t\mathbf1_{(0,t]}(|T|),\qquad
       L_-(T)=\int_0^1 b_T(t)\,\frac{dt}{t},\qquad
       J(T)=\mathrm t\log^+|T|.
   \end{split}
\]
The supremum varies all the displayed input and target data at the fixed list.
The logarithms omit zero.
Then
\[
       \boxed{\quad
       \int_0^\infty \Theta(a)\,da
                 \le C\left(1+\log N+c+\sum_{T\in\mathcal T}L_-(T)\right).
       \quad}                                                         \tag{1}
\]
The same bound holds for every \(a\Theta(a)\).

If the coefficient group \(H\) satisfies \(\mathcal P_H(T)\ge0\) for integral squares, in the omitted-zero convention of the Task, we can replace the sum in (1) by \(C l\).
This use of the sign requires no sign hypothesis on a direct product with a free group.

### Two sufficient bounds on the positive term

* Suppose every factor \(R\) used in every product satisfies
  \[
               \mathrm t\mathbf1_{(e^b,\infty)}(|R|)
                              \le A_1 e^{-\alpha b}\qquad(b\ge0),
                         \quad A_1\ge1,\quad\alpha>0 .
  \]
  Then \(c\le C_{A_1,\alpha} l\log(2+Nl)\).
  In particular the power tail hypothesis holds when the coefficient group has a torsion-free abelian subgroup of bounded index, at the fixed formats.
* Alternatively suppose all factors are represented by matrices of functions on the same probability space, with matrix fiber size for \(M_H\) bounded by \(b\) and with the integral of the normalized fiber traces equal to the group trace.
  At each of the \(l\) positions after identity padding suppose there are at most \(b\) possible factors, each with \(J\le b\).
  Then \(c\le C_b(l+\log N)\).

For example under the sign and either bound with fixed parameters, suppose \(l\) and \(\log N\) grow at most polynomially in \(\log P\).
An output error at most \(e^{-\epsilon P}\) with \(\mathrm t p\ge\epsilon P^{-1+\eta}\) and \(\sup_\lambda\mathrm t\pi_\lambda=o(P^{-1+\eta})\), for fixed \(\epsilon>0,\ 0<\eta<1\), is impossible at unbounded \(P\).
The input must be over the stated base subgroup.
This is no test of an arbitrary product of several nested HNN constructions.

## Argument

### Common right multiplication

Put
\[
             D=\left(I+\sum_{u,v}W_{uv}^*W_{uv}\right)^{-1}
                          \in M_n(\mathcal R).
\]
This is a positive contraction invertible in the affiliated algebra and \(J(D^{-1})=c\).
We may assume \(c<\infty\) for (1), since otherwise any empty lists suffice for that estimate.
Every \(W_{uv}D\) is a contraction by comparing its Gram to \(D-D^2\).
Use the bounded products \(\widehat W_{uv}=W_{uv}D\) and the affiliated input \(D^{-1}Z\).
They give the same output exactly.

Use [C1572](Yin_C_A1572_v1.md#recovering-the-coefficient-space) on these products.
We detail why no individual boundedness of \(P_u,Q_vD\) is needed here.
For \(w\ne1\) form the rows \(\sum_v (g_v c_v)\widehat W_{wv,v}\).
The letters are free by projection to \(F\) and the free product normal form, and commute with the tensor independent coefficient algebra of \(H\).
Write \(K_*\) for the common kernel projection of these rows, and \(E\) for the least projection over \(M_H\) carrying that kernel.
By [C883 (1)](Yin_C_A0883_v1.md#a-projection-in-the-coefficient-algebra) and its coefficient assertion, \(E\) belongs to the matrix ring over \(\mathcal R\), and the horizontal concatenation of the block columns \((\widehat W_{wv,v} E)_{w\ne1}\), indexed by \(v\), has rank \(\mathrm t E-\mathrm t K_*\le n\).
These applications are to finite matrices of bounded products, without using the two separate factors.

Call \(v\) active when \((\widehat W_{wv,v}E)_w\), now including \(w=1\), is nonzero.
For each active address take a nonzero column in this stack, with first nonzero block at \(w\).
There are at most \(dn\) first positions other than the identity.
Indeed from distinct ones take one column each and at each position a scalar row detecting that column.
The triangular submatrix on those rows and columns has rank at least \(1/d\) per position by the diagonal ranks and the successive coordinate projections, as in [C1572](Yin_C_A1572_v1.md#counting-by-positions).
Right translating the positions by \(v\) preserves the order and gives the stack \((P_u)_u Q_vD E\).
All such stacks together have rank at most \(s\) by this affiliated factorization.
Thus the same calculation allows at most \(ds\) first positions after translation.
The pair \((w,wv)\) specifies \(v\), giving at most \(ds(1+dn)\) active addresses.
Use their representatives \(\lambda_v\) for \(\Lambda\).

### One cut for the output

Stack the finitely many nonzero rows, with \(w\ne1\),
\[
                  S_{w,\lambda}
                    =\sum_{v:\lambda_v=\lambda}(g'_v c_v)\widehat W_{wv,v}.
\]
Write \(S\) for the stack, \(K'\) for its kernel projection.
Then \(K'\le K_*\) since left multiplication by the representatives and addition recovers the first rows.
All discarded products \(\widehat W_{uv}\) for inactive \(v\) therefore kill \(K'\).
The letters \(g'_v c_v\) still give free generators tensor independent of the coefficients.
The norm of \(S\) is at most \(N\) by addition of the individual contractions placed in their block rows.

Use the [coset separation of C1574 (7)](Yin_C_A1574_v1.md#cosets), also writing \(S_{1,\lambda}\) for the corresponding identity rows.
In fact
\[
             \|S D^{-1}Z\|_2^2+
             \sum_\lambda\|S_{1,\lambda}D^{-1}Z-\pi_\lambda p\|_2^2
                         =\|Y-A\|_2^2 .
\]
Distinct \(h w h^{-1}B\) separate the \(w\)'s by HNN normal form, and the \(\lambda B_0\) separate the representatives inside \(B\).
Use right spectral cutoffs on \(D^{-1}Z\) and normality as in that proof for affiliated inputs, with the target converging in trace square norm under the cutoffs.

At \(0<t\le1\) take the kernel projection \(q_0\) of
\(\mathbf1_{(0,t]}(|S|)D^{-1} Z\).
Its complement has trace at most \(b_S(t)\) by polar decomposition.
Spectral inversion above \(t\) bounds
\(\|(I-K')D^{-1}Z q_0\|_2\le t^{-1}e^{-a}\).
The vertical stack of the rows \(S_{1,\lambda}\) for \(\lambda\notin\Lambda\) kills \(K'\) and has norm at most \(N\).
Consequently
\[
    \mathrm t p-b_S(t)\le\mathrm t(q_0 p q_0)
       =\sum_\lambda\|\pi_\lambda p q_0\|_2^2
       \le\sum_{\lambda\in\Lambda}\mathrm t\pi_\lambda
                                   +(1+N/t)^2 e^{-2a}.
\]
Take \(t=e^{-a/2}\).
The nonincreasing \(\Theta\) is at most \(k\), and the last error is at most \(4N^2e^{-a}\).
Integrating the minimum of this error and \(k\) gives at most \(C(1+\log N)\).
Thus
\[
                   \int_0^\infty \Theta(a)\,da
                         \le C(1+\log N)+2L_-(S).                    \tag{2}
\]
The bound for \(a\Theta(a)\) follows by monotonicity.

### Selecting coefficients before returning to the group

If \(S=0\) use (2) directly.
Otherwise [C1573 (3)](Yin_C_A1573_v1.md#statement) selects at most \(dn\) scalar rows and at most \((dn+1)^2-1\) letters of this pencil, retaining **all** \(n\) columns, without changing rank or increasing the signed logarithm.
This last choice ensures the resulting pencil has the form \(S_0 D\), with \(S_0\) using only the selected rows of the original products, possibly unbounded.
For bounded pencils \(J\) and \(L_-\) give \(\mathcal P=J-L_-\), so
\[
 \begin{split}
           L_-(S)&\le n\log N+ L_-(S_0 D)\\
                  &\le n\log N+c+L_-(S_0).
 \end{split}                                                         \tag{3}
\]
Indeed for an affiliated matrix \(V\) and an affiliated unit \(R\) on its input,
\[
            (V R)^\dagger=((V R)^\dagger V R) R^{-1}V^\dagger .
\]
The final supports of \(V R,V\) agree since \(R\) maps onto the whole affiliated input module.
This proves the formula by multiplication, with first factor a projection.
Use \(L_-(V)=J(V^\dagger)\) by polar decomposition and the product inequality \(J(XY)\le J(X)+J(Y)\) of [C1312 (4)](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale).
In particular no signed logarithm of the unbounded \(S_0\) occurs.

Write \(S_0=\sum_\alpha U_\alpha B_\alpha\) with the selected free generators.
Normalize just these coefficients by
\[
                      R_0=(I+\sum_\alpha B_\alpha^*B_\alpha)^{-1}.
\]
Then \(L_-(S_0)\le L_-(S_0 R_0)\) by the same inverse formula applied to \(S_0 R_0\) and the unit \(R_0^{-1}\), since \(R_0\) is contractive.
All entries of \(B_\alpha R_0\) are bounded and in \(\mathcal R\).
Use [C1577 (3)](Yin_C_A1577_v1.md#statement) on \(S_0 R_0\) at infinite cutoff with \(\delta=1/d\).
The action is trivial and each nonidentity free word has zero expectation in the coefficient algebra.
The tested ranks lie in \(d^{-1}\mathbb Z\) by the hypothesis on \(\mathcal R\), so every positive tested difference is at least \(1/d\).
There are only boundedly many formats of the free pencil, since its numbers of rows, columns and letters are bounded.
The resulting bound on \(L_-(S_0 R_0)\) is a constant times one plus the sum of the negative logarithmic integrals of boundedly many matrices on \(H\).
Each uses a bounded number of arithmetic operations, adjoints and relative inverses on a bounded number of the original products \(W_{uv}\).
In particular the large normalization \(D\) is absent.

For each resulting matrix take the output test of [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), by the [graph equations](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
It gives an upper bound on the negative integral by that of an integral matrix on \(H\).
Each product of length \(l\) or less uses a chain of at most \(l\) fixed graph systems, one per factor.
Adjoints reverse that order and use the graphs for the adjoint factors.
Each outer relative inverse of \(X\) uses the equations \(y=X^*w,\ X^*(X y-v)=0\) with separate copies and intermediate variables.
The number of outer operations is bounded, so the possible duplication here costs only a bounded factor.
Use separate slots and equality equations for copied values throughout.
Denominators in each fixed rational system can be cleared on its own rows, and all selectors have entries zero or one.
Thus there are \(O(l)\) rows, columns and nonzero entries with bounded scalar coefficient sums per entry, as asserted.
Pad by zeros to get the square tests \(\mathcal T\).
This proves (1) by (2) and (3).

Under the sign, \(L_-(T)\le J(T)\le\mathrm t(T^*T)\) by the scalar bound on \(\log^+\).
The last trace is the sum of the squares of all scalar coefficients, at most \(C l\).
This proves the version using only the sign on \(H\).

### Estimating the full positive term

Put \(V=\operatorname{col}_{u,v}W_{uv}\).
We have
\[
                         c\le n\log2+2J(V).
\]
Under the first additional assumption, for \(z\ge0\) the upper tail of \(V\) at \(\sqrt N e^{lz}\) is at most
\(\min(n,Nl A_1 e^{-\alpha z})\).
In each product require at every factor that the previous output be in the low space through \(e^z\).
This costs at most the high trace of that factor by polar decomposition, with the input restricted by the previous tests.
Intersect over all paths and sum the squares of the output norms on the resulting subspace.
The comparison follows by intersection with the high spectral bands of \(V\).
Integrate at logarithmic height, paying \(n\log N/2\) up to the first threshold and at most
\(l\int_0^\infty\min(n,Nl A_1 e^{-\alpha z})\,dz\) thereafter.
This proves the claimed bound.
If \(H\) has a torsion-free abelian subgroup of bounded index, the large singular values of a fixed rational format are bounded by small positive singular counts of a fixed integral template by [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
The abelian power estimate used in [C1362](Yin_C_A1362_v1.md#uniform-powers-for-abelian-groups-and-bounded-indices) gives the hypothesis uniformly in the labels.

Under the second assumption, at each point the norm of the stack is at most \(\sqrt N\) times the product over the \(l\) positions of the maximum of one and all the norms at that position.
The integral of the positive logarithm of a factor norm is at most \(b J\) of that factor by the fiber trace bound.
Estimate the positive logarithm of each maximum by summing those of the choices.
The matrix input has total trace \(n\), giving the second bound on \(c\).
Finally at \(a=\epsilon P\) the spread assumption makes \(a\Theta(a)\) at least \(\epsilon^2 P^\eta/2\) eventually, whereas (1) under the indicated assumptions is at most polynomial in \(\log P\).

## Current assessment

[Selected decision](#decision-reviewed-path-normalization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T18:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) on an entire list output for arbitrary finite paths of rational factors. The extra bounds on the positive term and the spread exclusion use the stated separate hypotheses. |
| argument | [Argument](#argument) | Common normalization, counting by positions after allowing unbounded factors, one input cut, retaining every column in the selected pencil, return to the coefficient group and the two upper tail estimates. |
| dependency | [C1574](Yin_C_A1574_v1.md#decision-reviewed-common-cut) | The group-list model and (7), the coset separation and common spectral cut argument for bounded products. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-reviewed-active-count) | Rank identity and ordered count, with bounded products and separate affiliated factors justified here. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Free Haar rank formula (1) and the coefficient-algebra assertion at a rank grid. |
| dependency | [C1573](Yin_C_A1573_v1.md#decision-reviewed-pencil-selection) | Rank and signed logarithm selection (3) with all columns retained. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Product estimate immediately after (4) applied to relative inverses. |
| dependency | [C1577](Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) | Negative logarithm bound (3) by finitely many tests in the coefficient algebra. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed graph comparisons for both singular tails and graph construction for finite rational paths. |
| dependency | [C1362](Yin_C_A1362_v1.md#decision-reviewed-address-bound) | Dimension subtraction with the input and output selectors and the uniform power estimate for integral templates at bounded abelian index. |

### Decision reviewed-path-normalization

| Field | Value |
| --- | --- |
| date | 2026-12-31T18:08 |
| status | proved |
| reason | The order count uses only bounded products in the free pencil, and the selected pencil keeps every input column so the large normalization can be removed. R2772 verifies the single-cut comparison, the linear size of the integral coefficient tests and the two sufficient controls on the positive term. The input is still restricted to the indicated base. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) on an entire list output for arbitrary finite paths of rational factors. The extra bounds on the positive term and the spread exclusion use the stated separate hypotheses. |
| argument | [Argument](#argument) | Common normalization, counting by positions after allowing unbounded factors, one input cut, retaining every column in the selected pencil, return to the coefficient group and the two upper tail estimates. |
| dependency | [C1574](Yin_C_A1574_v1.md#decision-reviewed-common-cut) | The group-list model and (7), the coset separation and common spectral cut argument for bounded products. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-reviewed-active-count) | Rank identity and ordered count, with bounded products and separate affiliated factors justified here. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Free Haar rank formula (1) and the coefficient-algebra assertion at a rank grid. |
| dependency | [C1573](Yin_C_A1573_v1.md#decision-reviewed-pencil-selection) | Rank and signed logarithm selection (3) with all columns retained. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Product estimate immediately after (4) applied to relative inverses. |
| dependency | [C1577](Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) | Negative logarithm bound (3) by finitely many tests in the coefficient algebra. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed graph comparisons for both singular tails and graph construction for finite rational paths. |
| dependency | [C1362](Yin_C_A1362_v1.md#decision-reviewed-address-bound) | Dimension subtraction with the input and output selectors and the uniform power estimate for integral templates at bounded abelian index. |
| review | [R2772](../audits/reviews/Yin_R_A2772_v1.md#finding) | Isolated independent review of the full statement and argument and the applicability of the cited interfaces. |
