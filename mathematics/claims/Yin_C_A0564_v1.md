---
author: Yin
---

# Modular factorizations with a fixed number of columns and short cycles in the product graphs

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#route).
The main agent suggested allowing arbitrarily many rows in the [modular inverse criterion of L102](../ledger/Yin_L_A0102_v1.md#what-would-give-a-fixed-size-estimate).
It suffices for the target to increase the regular rank when appended to the right factor.
We give restrictions on this increase using the actual supports of both factors.
In particular, under the cycle exclusions below, a modular factorization through a bounded number of coordinates already gives a rational factorization when the modulus is sufficiently large.

## Statement

### A determinant from an increase in rank

Let \(G\) be any discrete group and take positive integers \(a,b,d\) and an integer \(q\ge2\).
Suppose
\[
 V\in M_{b,d}(\mathbb ZG),\qquad Y\in M_{a,d}(\mathbb ZG),\qquad
 M\in M_{a,b}((\mathbb Z/q\mathbb Z)G),\qquad Y\equiv M V\pmod q .       \tag{1}
\]
Use left convolution, the group trace summed on matrix diagonals and the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#contract) \(\mathcal P\).
Write \(\operatorname{rk}\) for the trace of the projection onto the closure of the range.
Set
\[
 A:=\binom{V}{Y},\quad r:=\operatorname{rk} V,\quad
 \delta:=\operatorname{rk} A-r,\quad
 m:=\sum_{i,j}|\operatorname{supp}M_{ij}|,\quad
 S:=2+\|V\|_{\ell^1}+\|Y\|_{\ell^1},\quad D:=(1+m)S .
\]
The norm sums absolute coefficients over all entries and group labels.
All supports are taken after collecting equal labels in the respective coefficient rings.

For a lift \(\widetilde M\) with coefficients of absolute value at most \(q/2\), put
\[
 T:=\begin{pmatrix} V\\ (Y-\widetilde M V)/q\end{pmatrix},
 \qquad B:=T^*T\in M_d(\mathbb ZG).
\]
Then \(\ker B=\ker A\) and
\[
 \|B\|_{\ell^1}\le D^2,\qquad
 \mathcal P(B)\le 2r\log D+2\delta\log(S/q).                          \tag{2}
\]
If \(a+b=d\) and \(A\) is injective, \(T\) itself is square and injective with
\[
                \mathcal P(T)=\mathcal P(A)-a\log q .                 \tag{3}
\]

Consequently a family with fixed \(d\), \(q\rightarrow\infty\), \(\log D=o(\log q)\) and \(\inf\delta>0\) would satisfy
\[
           \frac{\mathcal P(B)}{\log(2+\|B\|_{\ell^1})}
                                   \longrightarrow-\infty .
\]
Both \(a\) and \(b\) may grow.
A sequence of such examples can be put on one group, torsion-free if all the groups are torsion-free.

### Graphs of the products

For \(1\le i\le a\), \(1\le j\le b\), \(1\le v\le d\), use all pairs
\[
           g\in\operatorname{supp}M_{ij},\qquad
           h\in\operatorname{supp}V_{jv},\qquad z:=gh .
\]
Include a pair even if its coefficient vanishes modulo \(q\).
Call \(j\) the class of this pair and of its two terms.
The **row graph** at \(i\) joins the left term \((j,g)\) to the product \((v,z)\).
The **column graph** at \(v\) joins the right term \((j,h)\) to the product \((i,z)\).
These are bipartite graphs with one edge for each such pair.
There are no parallel edges, since a product and either term determine the other term.

### Restrictions from four-cycles

Suppose none of these graphs has a four-cycle.
Take \(\kappa:=1\), or \(\kappa:=1/2\) if all the graphs also have no six-cycle.
Write
\[
 c:=1-\frac{1}{8b^2},\qquad
 n_0:=\lceil16ab^3\log(1+m)\rceil,\qquad
 t_{jv}:=|\operatorname{supp}V_{jv}| .
\]
If \(q>(4S)^{n_0+1}\), there are an integer \(u\ne0\), an integral matrix \(F\) of the shape of \(M\), and nonnegative integers \(h_{ij}\le|\operatorname{supp}M_{ij}|\) such that, for
\[
              Z:=uY-FV,\qquad K_{iv}:=\sum_j h_{ij}t_{jv},
\]
one has \(Z_{iv}=0\) wherever \(K_{iv}=0\).
The following bounds hold.

* For any nonnegative row and column weights \(\lambda_i,\mu_v\), set \(D_{iv}':=\lambda_i K_{iv}\mu_v\).
  Let \(R,C\) be its largest row and column sums and let \(b'\) count the \(j\) for which both \(\sum_i\lambda_i h_{ij}\) and \(\sum_v\mu_v t_{jv}\) are positive.
  Then
  \[
               c\sum_{i,v}D_{iv}'\le\kappa b'\sqrt{RC}.             \tag{4}
  \]
* The maximum number of positive entries of \(K\) in distinct rows and columns is at most \(\kappa b\).
  In particular
  \[
                        \delta\le\lfloor\kappa b\rfloor .             \tag{5}
  \]
  In every \(l\)-by-\(s\) submatrix with all entries positive one has \(ls\le(\kappa b')^2\), counting the intermediate indices used on that submatrix.

For example, (5) rules out an injective \(A\) with \(d>r+\lfloor\kappa b\rfloor\).
If every entry of \(V\) is nonzero and each row of \(Y\) individually increases the rank of \(V\), then \(ad\le(\kappa b)^2\).
In particular, with \(a=b=1\) and \(d=2\), regular rank two of \(A\) requires
\[
                   \log q=O\big(\log(2+m)\log S\big) .              \tag{6}
\]
This allows arbitrary integer weights in \(V,Y\), arbitrary coefficients in \(M\), and arbitrarily many product labels in the target.

### Rational factorization when eight-cycles are excluded

Assume the same absence of four-cycles and suppose in addition that **either** every row graph **or** every column graph has no eight-cycle.
Six-cycles are allowed.
Put
\[
 H:=4b(64b^2)^2,\qquad P:=bH,\qquad
 L:=b\lceil\log_2(1+m)\rceil .
\]
Then
\[
 q>S^{(P+1)(L+1)}
   \quad\Longrightarrow\quad
 Y=M'V\quad\text{for some }M'\in M_{a,b}(\mathbb QG)
 \text{ with }\operatorname{supp}M'_{ij}\subseteq\operatorname{supp}M_{ij}.
                                                                        \tag{7}
\]
In particular \(\delta=0\) in this range.
The threshold in (7) is independent of \(a,d\) apart from the sizes of the input supports and coefficients.
For \(\log q\ge N/2\) and \(m,S\le N^{O(1)}\), a positive \(\delta\) under these cycle hypotheses requires \(b\ge c_0(N/\log^2 N)^{1/7}\) for large \(N\), with \(c_0>0\) depending only on the polynomial bounds.

## Argument

### Singular values on the kernel of the right factor

Equation (1) gives integrality of \(T\).
The coefficient norm is submultiplicative by summing absolute values before collecting products, so
\[
  \|T\|_{\ell^1}
   \le (1+m/2)\|V\|_{\ell^1}+q^{-1}\|Y\|_{\ell^1}\le D .
\]
It follows that \(\|B\|_{\ell^1}\le D^2\).
The first block of \(T\) forces any kernel vector into \(\ker V\), where the second block acts by \(Y/q\).
Hence \(\ker B=\ker T=\ker A\).

The space \(E:=\ker V\ominus\ker A\) has dimension \(\delta\) by polar decomposition.
On \(E\) the norm of the restriction of \(T\) is at most \(S/q\).
The spectral projection of \(|T|\) for \((0,S/q]\) is injective on \(E\).
Indeed a vector \(\xi\) it kills in \(E\) belongs to the spectral space for \((S/q,\infty)\).
There every nonzero vector satisfies \(\|T\xi\|>(S/q)\|\xi\|\).
Thus the projection has trace at least \(\delta\), again by polar decomposition of the restriction.
The whole positive spectral measure has mass \(r+\delta\), and \(\|T\|\le\|T\|_{\ell^1}\le D\).
Integration of \(2\log t\) gives (2), allowing \(-\infty\).

In the square injective case
\[
 T=\operatorname{diag}(I_b,q^{-1}I_a)
       \begin{pmatrix} I_b&0\\ -\widetilde M&I_a\end{pmatrix} A .
\]
Every factor is injective, so [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies to the ordinary determinant, even if it is zero.
The [triangular determinant formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives logarithm zero for the shear, proving (3) after restoring the summed trace.

The asymptotic conclusion follows from \(r\le d\) and (2).
Embedding each group as one coordinate of their restricted direct product preserves all the calculations by decomposition into right cosets.
An element of finite order in that product has finite order in every coordinate, so this construction preserves torsion-freeness.

### Choosing a common multiplier of the residues

For an integer or residue \(x\) let \(|x|_q\) denote the least absolute value of an integer representative modulo \(q\).
Start with \(u:=1\) and \(n:=0\).
Call a left term of coefficient \(\alpha\) active when \(|u\alpha|_q>(4S)^n\), and write \(h_{ij}\) for the number of active terms in entry \(i,j\).
If for some \(h_{ij}>0\) and some nonzero integer coefficient \(\beta\) of \(V\) at most \(c h_{ij}\) terms in that entry satisfy
\[
                         |\beta u\alpha|_q>(4S)^{n+1},               \tag{8}
\]
replace \(u\) by \(\beta u\) and increase \(n\) by one.
This operation needs no modular inverse.
All inactive terms stay inactive since \(|\beta|\le S\).

At each step the ratio of the new product \(\prod_{i,j}(1+h_{ij})\) to the old one is at most \(1-1/(16b^2)\).
Indeed the selected factor has ratio at most \((1+c h_{ij})/(1+h_{ij})\) and \(h_{ij}\ge1\).
The product starts at most \((1+m)^{ab}\) and stays at least one.
Thus the procedure stops with \(n\le n_0\) and \(1\le |u|\le S^n\).
Use the resulting counts in \(K\).
Let \(F\) have the centered lifts of \(u\alpha\) on the inactive terms and zero elsewhere.

Each coefficient of \(Z=uY-FV\) has absolute value at most \(S(4S)^n\).
In a fixed product coefficient every right term determines at most one left term, so the estimate uses only the norm of \(V\) and the maximum inactive coefficient, with \(|u|\|Y\|_{\ell^1}\) for the other summand.
Modulo \(q\) the coefficients of \(Z\) are the contributions from the active terms.
If \(K_{iv}=0\) these contributions vanish, and the bound on \(q\) forces \(Z_{iv}=0\) over the integers.

At each \(i,v\), group the \(K_{iv}\) pairs using active left terms by their product \(z\).
An incidence satisfying (8) cannot be alone at its product since the residue of the corresponding coefficient of \(Z\) has absolute value at most \(S(4S)^n\).
At termination, each right term in class \(j\) gives more than \(c h_{ij}\) incidences satisfying (8) if \(h_{ij}>0\).
Therefore at least \(c K_{iv}\) incidences belong to products of multiplicity at least two.

### Coupling the two counts

For each product of multiplicity \(l\ge2\) in this active list, give every ordered pair of distinct incidences at that product weight \(1/(l-1)\), as in the [count in L102](../ledger/Yin_L_A0102_v1.md#a-common-right-factor-for-the-marked-line-blocks).
Their total weight at \(i,v\) is at least \(c K_{iv}\) when summed over the products.
Each ordered pair uses distinct left terms and distinct right terms.

At any row, regard these weights as a symmetric matrix \(W\) on the active left terms with zero diagonal.
A pair of terms occurs together at most once by absence of four-cycles.
Thus every entry is at most one.
The same is true at each column on the right terms.
For either matrix and any nonnegative weights \(x_f\) on its terms,
\[
                 \sum_{f,f'} W_{ff'}x_f x_{f'}
                         \le\kappa\Big(\sum_f x_f\Big)^2 .           \tag{9}
\]
For \(\kappa=1\) this follows entrywise.
If six-cycles are also absent, use the [nonadjacent-coordinate argument of C442](Yin_C_A0442_v1.md#a-quadratic-inequality-on-the-blocks-of-a-row), adapted there from Motzkin and Straus.
For two positive coordinates with no edge the form is affine when their sum is redistributed.
Move their total to a suitable endpoint without decreasing the form and repeat until the positive support is a clique.
In a clique of size at least two all pairs use the same product vertex.
A third term adjacent to the first two through different vertices would give a four-cycle or a six-cycle in the bipartite graph.
If that product has multiplicity \(l\), the clique has size at most \(l\) and the form is at most
\[
        \frac{(\sum_f x_f)^2-\sum_f x_f^2}{l-1}
                           \le\frac{1}{l}\Big(\sum_f x_f\Big)^2 .
\]
For at most one positive coordinate the form is zero.
This proves (9).

To obtain (4), restrict to the rows and columns of positive weight and retain the \(b'\) intermediate indices used there.
For them put
\[
      p_j:=\sum_i\lambda_i h_{ij},\qquad
      s_j:=\sum_v\mu_v t_{jv},\qquad \xi_j:=\sqrt{s_j/p_j}.
\]
Omitted rows and columns remove whole product vertices, so no weight at a retained product changes.
If \(b'=0\), (4) holds directly.
For a pair in classes \(j,k\) at \(i,v\) split \(\lambda_i\mu_v\) into the factors \(\lambda_i\sqrt{\xi_j\xi_k}\) and \(\mu_v/\sqrt{\xi_j\xi_k}\).
Cauchy–Schwarz with the pair weights followed by (9) on both sides gives
\[
 \begin{split}
 c\sum_{i,v}D_{iv}'
 &\le \kappa
  \left[\sum_i\lambda_i^2\Big(\sum_j h_{ij}\xi_j\Big)^2\right]^{1/2}
  \left[\sum_v\mu_v^2\Big(\sum_j t_{jv}/\xi_j\Big)^2\right]^{1/2}.
 \end{split}
\]
As in [C442, (8)](Yin_C_A0442_v1.md#coupling-the-two-inequalities), the square of the first bracketed factor is bounded by
\[
 \sum_i\lambda_i^2\Big(\sum_j h_{ij}s_j\Big)
                       \Big(\sum_j h_{ij}/p_j\Big)
 \le R\sum_j\frac{\sum_i\lambda_i h_{ij}}{p_j}=Rb'.
\]
Here \(\lambda_i\sum_j h_{ij}s_j\) is the corresponding row sum of \(D'\).
The column calculation exchanges \(p_j,s_j\) and gives \(Cb'\), proving (4).

Restrict to a square submatrix on the rows and columns of a matching of size \(l\) in the positive entries of \(K\).
The [approximate diagonal scaling of C442](Yin_C_A0442_v1.md#approximate-diagonal-scaling) applies to any nonnegative square array with a positive perfect matching.
Along those scalings the row and column sums tend to one, so \(cl\le\kappa b\).
For a positive \(l\)-by-\(s\) submatrix, repeat each row \(s\) times and each column \(l\) times.
The resulting square array has positive entries.
Sum its scaling weights over the copies of each row and column to obtain weights on the original submatrix.
The scaled row sums tend to \(s\) and the column sums to \(l\).
Thus \(cls\le\kappa b'\sqrt{ls}\).
Since \((c^{-2}-1)b^2<1/2\), the bound \(ls\le(\kappa b'/c)^2\) for integer \(ls\) gives \(ls\le(\kappa b')^2\) for both allowed values of \(\kappa\).
Applying the same rounding to \(l^2\) in the matching calculation gives \(l\le\kappa b\).

By the [finite covering argument in C512](Yin_C_A0512_v1.md#two-finite-matching-facts), the regular rank of \(Z\) is at most the matching number, since its nonzero positions lie in the support of \(K\).
Appending \(Z\) to \(V\) gives the same kernel as appending \(Y\), since \(u\ne0\).
Hence \(\delta\le\operatorname{rk} Z\), giving (5).
When every row of \(Y\) increases the rank of \(V\), each row of \(Z\) is nonzero.
If every entry of \(V\) is nonzero then every \(t_{jv}>0\), so \(K\) is positive throughout and the rectangle estimate applies.
For (6), assume \(q>(4S)^{n_0+1}\) and regular rank two.
If \(V\) has fewer than two nonzero columns, the congruence and \(q>S\) force \(Y\) to vanish on the same zero columns, a contradiction.
With both columns nonzero, the single row of \(Y\) increases the rank of \(V\), contradicting the rectangle estimate.

### Many equations containing just one remaining variable

We prove (7) one row \(i\) at a time.
Write \(x_{jg}\) for the unknown coefficient at a left term and expand \(Y_{iv}=\sum_j M'_{ij}V_{jv}\) into integer linear equations indexed by \((v,z)\).
Here \(M'_{ij}:=\sum_g x_{jg}g\) uses only the prescribed left support.
Take the union of all product positions and all positions in the support of \(Y\) in this row.
The sum of absolute coefficients in each equation, including the constant term, is at most \(S\), since each right term determines at most one left term there.
The given residues solve the system modulo \(q\).
If the \(j\)-th row of \(V\) vanishes, set the corresponding unknowns to zero and discard them.

Consider any remaining subset of the variables, treating all others as already assigned or expressed in parameters.
Use \(u_j\) for the number remaining in class \(j\) and \(v_j:=\sum_v t_{jv}\) for the number of right terms in that class.
Suppose the remaining set is nonempty and every positive \(u_j\) exceeds \(H\).
Choose \(j\) maximizing \(u_j v_j\).

**More than half of the \(u_j v_j\) incidences in class \(j\) occur at equations with only one remaining variable.**
To prove this, suppose at least half occur at equations with two or more remaining variables.
At each such equation, pair distinct incidences disjointly so as to cover at least half its incidences from class \(j\).
One can first pair within the class, using another class for an unpaired singleton if needed.
All pairs use distinct left terms and distinct right terms.
Count a pair within \(j\) in both directions.
At least \(u_jv_j/4\) ordered pairs start in \(j\), so for some class \(k\) the number \(e\) of ordered pairs from \(j\) to \(k\) satisfies
\[
             e\ge\frac{u_jv_j}{4b},\qquad
             e\le u_j u_k,\qquad e\le v_j v_k .                    \tag{10}
\]
The two upper bounds use the four-cycle exclusions at the row and at the columns, respectively.
For the latter bound, use the disjoint union of the column graphs.
Since \(u_j v_j\ge u_k v_k\), these bounds imply \(v_k\ge u_j/(4b)\) and \(v_j\ge u_k/(4b)\).
In particular all four cardinalities in (10) exceed \((64b^2)^2\).

On either side join the terms of each selected pair by an undirected edge.
This graph is simple by the four-cycle exclusion on that side.
If the corresponding bipartite graphs also lack eight-cycles, the new graph has no four-cycle.
Indeed consecutive edges in such a cycle must come from distinct products by disjointness of the pairing at each product.
If opposite edges came from the same product, that product and the product on an intervening edge would have two common terms, giving a forbidden four-cycle in the bipartite graph.
Four distinct products would give an eight-cycle there.

We use the elementary \(K_{2,2}\) case of the Kővári–Sós–Turán bound, as stated in [Ver18, Theorem 1, p. 1](../literature/pdf/Ver18.pdf#page=1).
For term classes of sizes \(w,w'\) on the side just considered, the number of ordered edges from the first class to the second is at most \(w+\sqrt w\,w'\).
Indeed if the degrees into the second class are \(d_f\), every pair of distinct neighbors has at most one common predecessor.
Thus \(\sum_f d_f(d_f-1)\le w'(w'-1)\).
Cauchy–Schwarz gives \(e^2/w-e\le(w')^2\) for the ordered edge count \(e\), giving the bound, also when the classes coincide.
With \(w,w'>(64b^2)^2\), the bound is strictly less than \(ww'/(16b^2)\).
Use it on the row side with \(w=u_j,w'=u_k\) or on the column side with \(w=v_j,w'=v_k\), according to the eight-cycle hypothesis.
Keeping the other bound from (10) gives
\[
                e^2<\frac{u_j u_k v_j v_k}{16b^2}
                             \le\frac{(u_j v_j)^2}{16b^2},
\]
contradicting (10).
This proves the assertion.

Averaging over the \(v_j\) right terms now gives one right term whose products with more than half of the remaining left terms in class \(j\) each determine an equation with just that remaining variable.
These equations are distinct, and the coefficient of the selected variable in all of them is the same nonzero integer \(\beta\).
This common coefficient is what allows us to eliminate them together with a single denominator.

### Keeping the denominators small

Whenever \(0<u_j\le H\), remove the remaining variables of class \(j\) from consideration and retain them as free parameters.
No class adds parameters twice, so there are at most \(P\) parameters.
If variables remain and every positive \(u_j\) exceeds \(H\), use the preceding simultaneous elimination.
Each such step more than halves one count \(u_j\).
Hence at most \(L\) steps suffice, apart from the removals as parameters.

After \(l\) simultaneous eliminations maintain a common nonzero integer \(w\) and integral affine forms \(f_e\) in the parameters \(\zeta\) for the eliminated variables \(x_e\), satisfying
\[
     |w|\le S^l,\qquad \|f_e\|_1\le S^l,\qquad
                           w x_e\equiv f_e(\zeta)\pmod q             \tag{11}
\]
at the given modular solution.
Here the norm includes the constant coefficient.
Initially \(w:=1\) and there are no forms.
For a newly selected variable \(x\) the equation has the form
\[
             \beta x+\sum_f a_f\zeta_f+\sum_e b_e x_e=y,
\]
with \(e\) ranging over earlier eliminations.
Replace the common denominator by \(\beta w\), multiply each earlier form by \(\beta\), and use
\[
                 w y-w\sum_f a_f\zeta_f-\sum_e b_e f_e(\zeta)
\]
for the new form with the old \(w,f_e\) on the right.
The row bound \(S\) gives (11) at step \(l+1\).
This calculation makes no division in the residue ring.

At the end, multiply every original equation by the final \(w\) and substitute the forms.
The resulting integer linear system in at most \(P\) variables has row norms, including right sides, at most \(S^{L+1}\) and is consistent modulo \(q\).
If it were inconsistent over \(\mathbb Q\), writing \(p\) for the rational rank of its coefficient matrix, there would be a nonzero augmented minor of order \(p+1\).
Modulo \(q\) its final column is a linear combination of coefficient columns, all of whose minors of this order vanish over \(\mathbb Z\).
Thus \(q\) divides the minor.
The determinant expansion bounds its absolute value by the product of the row norms, at most \(S^{(P+1)(L+1)}\), a contradiction.

Take a rational solution and substitute \(x_e:=f_e(\zeta)/w\).
All original equations hold since the final system imposed them after multiplication by the nonzero integer \(w\).
The resulting rows give (7).
It follows that \(\ker V=\ker A\).
Finally \((P+1)(L+1)=O(b^7\log(2+m))\), giving the stated lower bound on \(b\) by contraposition.

### Relation to simultaneous prime factorizations

For distinct primes \(p\) with product \(q\), it suffices to have \(Y\equiv M_pV\bmod p\) with the same integral \(V,Y\).
Taking the residues of each left coefficient simultaneously gives (1) with \(m\) at most the sum of the support counts of the \(M_p\).
For the primes \(\sqrt N<p\le N\) and large even \(N\), the [binomial estimate in C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes) gives \(\log q\ge N/2\).
Polynomial bounds in \(N\) on these counts and on \(S\) thus meet the size test in (2).
For \(Y=I_d\), (2) uses \(\delta=d-\operatorname{rk}V\), giving a positive matrix of size \(d\) under the premise of [L102](../ledger/Yin_L_A0102_v1.md#what-would-give-a-fixed-size-estimate) and allowing rectangular \(V\).
For general \(Y\), no invariance of \(\ker V\) under \(Y\) is needed.

The [earlier count in L102](../ledger/Yin_L_A0102_v1.md#a-common-right-factor-for-the-marked-line-blocks) concerns common lists repeated at the tips with the specified label identifications and one surviving label.
It applies directly to that cancellation problem without a size comparison to \(q\).
Here the counts allow different lists, many surviving labels and arbitrary integral weights, with an explicit size comparison.
The cycle hypotheses must hold for the actual combined supports in (1), including across prime contributions.
They do not follow just from the geometry of the individual line blocks in [C479](Yin_C_A0479_v1.md#the-group-and-the-line-matrices).
The [augmentation bound of C506](Yin_C_A0506_v1.md#statement) concerns stable integral elimination in a specified block matrix.
Our restrictions concern the original modular product, without such an elimination or an augmentation hypothesis.
They leave open the existence of the rank increase required in (2) for unrestricted support graphs.

## Current assessment

[Selected decision](#decision-reviewed-modular-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:01 |
| status | open |
| reason | The rank criterion, the two weighted counts and the rational lifting argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed-column determinant estimate, matching and rectangle bounds, and rational factorization under the cycle exclusions. |
| argument | [Argument](#argument) | Whole argument including (1)–(11), composite moduli, bounds for the supports and denominators, and applications to simultaneous primes. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary determinants of bounded operators in (3), including a possible zero determinant. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Logarithm zero of the triangular shear in (3). |
| dependency | [C442](Yin_C_A0442_v1.md#approximate-diagonal-scaling) | Approximate scaling of a nonnegative square array with a positive perfect matching for (4) and its rectangular consequence. |
| dependency | [C512](Yin_C_A0512_v1.md#two-finite-matching-facts) | Upper rank bound from a finite bipartite graph covering all nonzero positions in (5). |
| dependency | [C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes) | Binomial bound for the product of primes in the indicated interval. |
| support | [L102](../ledger/Yin_L_A0102_v1.md#what-would-give-a-fixed-size-estimate) | Earlier inverse criterion with a square right factor and identity target. |
| support | [L102](../ledger/Yin_L_A0102_v1.md#a-common-right-factor-for-the-marked-line-blocks) | Weights on repeated products for the more restricted common lists. |
| support | [C442](Yin_C_A0442_v1.md#a-quadratic-inequality-on-the-blocks-of-a-row) | The Motzkin–Straus argument and reciprocal weights used in (9) and the proof of (4). |
| support | [Ver18](../literature/pdf/Ver18.pdf#page=1) | Attribution for the two-class four-cycle estimate at Theorem 1 with both forbidden side sizes two, proved directly after (10). |
| support | [C479](Yin_C_A0479_v1.md#the-group-and-the-line-matrices) | Comparison with the links before scalar interpolation and changes of labels. |
| support | [C506](Yin_C_A0506_v1.md#statement) | Scope of the obstruction for stable integral elimination. |

### Decision reviewed-modular-products

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:10 |
| status | proved |
| reason | The compression on the kernel of the upper matrix gives the negative term for the rank increase. Pair counting and elimination with a common denominator give the stated matching and support restrictions and the rational lift for large modulus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed-column determinant estimate, matching and rectangle bounds, and rational factorization under the cycle exclusions. |
| argument | [Argument](#argument) | Whole argument including (1)–(11), composite moduli, bounds for the supports and denominators, and applications to simultaneous primes. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary determinants of bounded operators in (3), including a possible zero determinant. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Logarithm zero of the triangular shear in (3). |
| dependency | [C442](Yin_C_A0442_v1.md#approximate-diagonal-scaling) | Approximate scaling of a nonnegative square array with a positive perfect matching for (4) and its rectangular consequence. |
| dependency | [C512](Yin_C_A0512_v1.md#two-finite-matching-facts) | Upper rank bound from a finite bipartite graph covering all nonzero positions in (5). |
| dependency | [C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes) | Binomial bound for the product of primes in the indicated interval. |
| support | [L102](../ledger/Yin_L_A0102_v1.md#what-would-give-a-fixed-size-estimate) | Earlier inverse criterion with a square right factor and identity target. |
| support | [L102](../ledger/Yin_L_A0102_v1.md#a-common-right-factor-for-the-marked-line-blocks) | Weights on repeated products for the more restricted common lists. |
| support | [C442](Yin_C_A0442_v1.md#a-quadratic-inequality-on-the-blocks-of-a-row) | The Motzkin–Straus argument and reciprocal weights used in (9) and the proof of (4). |
| support | [Ver18](../literature/pdf/Ver18.pdf#page=1) | Attribution for the two-class four-cycle estimate at Theorem 1 with both forbidden side sizes two, proved directly after (10). |
| support | [C479](Yin_C_A0479_v1.md#the-group-and-the-line-matrices) | Comparison with the links before scalar interpolation and changes of labels. |
| support | [C506](Yin_C_A0506_v1.md#statement) | Scope of the obstruction for stable integral elimination. |
| review | [Independent finding R509](../audits/reviews/Yin_R_A0509_v1.md#finding) | All estimates, graph hypotheses, integral lifting for composite moduli, asymptotic exponent and the independent counting proof, including the distinction from a source misprint. |
