---
author: Yin
---

# Four ordered terms on a cyclic cover with a unique choice of rows

The ordered product as fourth term permits a choice of two kinds of rows on a cyclic cover.
After this choice, the determinant calculation uses cycles in just one generator.
Equal row counts modulo the number of cycles restrict the possible choices, even when the scores have a tie at the level of individual edges.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It concerns in particular the [two coefficient tables in C1784](Yin_C_A1784_v1.md#statement).
I use the [cyclic cocycle from C1492](Yin_C_A1492_v1.md#passing-to-a-cyclic-character) and the [selection argument from C1493](Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings).

## Statement

Let \(G=\langle a,b\rangle\) be torsion-free with \(1,a,b,ab\) distinct, and take nonzero complex coefficients in
\[
        T=u+va+wb+zab,\qquad D=uz-vw .
\]
Use the ordinary logarithm \(\ell=\tau\log|\,\cdot\,|\) for regular convolution, assigning \(-\infty\) to a nonzero kernel, and sum the traces on matrix diagonals.
If \(D=0\) the operator is a product of binomials and has logarithm \(\log\max(|u|,|v|,|w|,|z|)\).
For \(D\ne0\) put
\[
        \eta=\min(|u|,|v|,|w|,|z|,\sqrt{|D|}).
\]

Suppose there is a normal \(N\) with \(G/N\) finite abelian and a character \(\lambda\) of \(G/N\) of order \(d\) such that some nonzero additive \(\chi:N\to\mathbb C\) satisfies
\[
                 \chi(g^{-1}ng)=\lambda(g)\chi(n) .
\]
Write \(\lambda(t)=e^{2\pi i q(t)/d}\).
If either generator has residue zero, or \(d\) is odd, then
\[
                            \ell(T)\ \ge\ \log\eta .                  \tag{1}
\]
For \(d\) even and both residues nonzero, set
\[
                 k=\gcd(q(a),d),\qquad g=\gcd(q(b),d) .
\]
Interchange the generators by taking the adjoint and inverting both labels if needed, so that \(k\le g\).
If \(h=d/g\) is even then (1) holds as well.
In particular it holds if the orders of both images are even.

For Gaussian integer coefficients all these cases give injectivity and nonnegative logarithm.
The assertions apply unchanged in any ambient group.
In particular an infinite abelianization gives the conclusion by taking \(N=G\).
When \(G/G''\) is infinite, some such character exists by [C1495](Yin_C_A1495_v1.md#reduction-to-one-marking).
For (1) it remains to test the cases in which all available characters have even order, both residues are nonzero and the generator with larger greatest common divisor has odd order in the image.

## Argument

### The score for a row

The binomial logarithm is the logarithm of the larger coefficient magnitude by [C1491 v2](Yin_C_A1491_v2.md#extreme-products).
For \(D=0\) use \((u+va)(1+(w/u)b)\) and [ordinary multiplicativity](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Subgroup inclusion preserves the law and taking adjoints preserves the singular law by the trace.
Suppose \(D\ne0\).
For \(d=1\) take a nonzero real component of the additive extension in [C1492 (4)](Yin_C_A1492_v1.md#passing-to-a-cyclic-character).
The terms of greatest value under that homomorphism are a monomial or a translate of a binomial since at least one of \(a,b\) has nonzero value.
The [equal-level inequality](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels), with row levels given by the homomorphism and column levels by the maximum over their incident rows, gives (1).
Here and below the inequality for ordinary logarithms follows by subtracting the dimension times \(\log t\) in the inequality for \(\log(1+tT^*T)\), letting \(t\) increase to infinity by decreasing convergence and dividing by two.

Now \(d>1\).
Arrange \(s=q(b)\ne0\), interchanging the generators as in the statement if necessary.
Write \(r=q(a)\) and \(\zeta=e^{2\pi i/d}\).
The cocycle construction and field automorphisms of [C1492](Yin_C_A1492_v1.md#passing-to-a-cyclic-character) permit a common unit multiplier on \(r,s\).
We can use a cocycle \(V\) with
\[
        V(xy)=\lambda(y)V(x)+V(y),\qquad V(a)=1,\qquad V(b)=0 .
\]
Indeed subtract a multiple of \(\lambda-1\) to kill the value on \(b\).
The remaining value on \(a\) is nonzero since the restriction to \(N\) is still nonzero.
Rescale to get the assertion.

Induce to a \(d\)-square matrix over \(H=\ker q\) with representatives \(t_j\) of the residues, using indices modulo \(d\).
An edge from column \(j\) labeled by \(x\) ends at \(i=j+q(x)\) with group entry \(t_i^{-1}xt_j\).
This multiplies the ordinary logarithm by \(d\), by the trace calculation in [C1492](Yin_C_A1492_v1.md#realizing-prescribed-scores).
Give the edge score \(\operatorname{Re}(\gamma V(x)\zeta^j)\) for any complex \(\gamma\).
The matrix retaining the union of maximum-score perfect matchings has ordinary logarithm at most \(d\ell(T)\).
Indeed the row levels \(\operatorname{Re}(\gamma V(y))\) at group sites \(y\) give the scores up to a common summand in each column.
Right translation by \(H\) adds the same constant to all levels.
The [finite row adjustments of C1493](Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings) retain precisely the optimal edges by the equal-level inequality.
That argument uses only the finite graph with a perfect matching, here supplied by the constant term.
It allows parallel edges since replacing an edge by a better parallel edge improves a matching and equal parallel edges are interchangeable.

At row \(i\) the choices are of two kinds.
The terms \(1,b\) have score zero, while \(a,ab\) have the common score \(\operatorname{Re}(\gamma\zeta^{i-r})\).
Use \(f_j=1\) when row \(j+r\) uses the latter pair, and \(f_j=0\) otherwise.
The matching score is
\[
                    \sum_{j=0}^{d-1} f_j\operatorname{Re}(\gamma\zeta^j).
\]

### The cycles of the second generator

Fix the row choices.
At slot \(j\) there is a row of the first kind if \(f_{j-r}=0\), and a row of the second kind if \(f_j=1\).
Each uses columns \(j,j-s\).
After removing the common left group factor \(t_{j+r}^{-1}a t_j\) in the second kind, the possible rows on those columns are
\[
           (u,w B_j),\qquad (v,z B_j),\qquad B_j=t_j^{-1}b t_{j-s}.
\]
Thus the slots form cycles of length \(h=d/g\), one per class modulo \(g=\gcd(s,d)\).
There are \(1+f_j-f_{j-r}\) rows at slot \(j\).
A necessary condition for a perfect matching is an equal count of ones of \(f\) in each class modulo \(g\).
Indeed the row count in each cycle must equal \(h\) and addition by \(r\) permutes the classes transitively since \(r,s\) generate modulo \(d\).

We use choices for which each cycle has one row at each slot, or has one empty slot, one double slot and one row elsewhere.
Each has a perfect matching and gives an ordinary logarithm at least \(h\log\eta\) on the union of all matchings for the fixed choices.
For a cycle of single rows, both constant choices of direction are possible and exhaust the matchings.
Factor out the diagonal coefficients and eliminate around the cycle by shears.
The remaining binomial uses the product of the \(B_j\) in order of action, conjugate to the nonidentity \(b^h\).
Its logarithm after including the pivots is the logarithm of the larger of the two absolute matching products.
For a double slot, its two rows take the two incident columns in either order.
All other choices are then forced along the two paths toward the empty slot.
In detail, in cyclic order by \(+s\), the slots strictly between the double and the empty one take their own columns, and those between the empty and the double one take their preceding columns.
The double slot contributes \(\log|D|\), after removing the group factor in its second column.
Each single slot contributes at least \(\log\eta\).
This gives the assertion also for \(h=2\).
Consequently it suffices to find a **unique** optimizing \(f\) with cycles as above, since all matchings for it have equal score.

### An interval of maximizing slots

When \(r=0\) choose \(\gamma\) with no zero scores for the second kind and take precisely its positive scores.
All slots have one row.
Otherwise arrange \(0<k=\gcd(r,d)\le g\) as in the statement, also doing this at odd order.
A unit multiplier gives \(r=k\).
Indeed invert \(r/k\) modulo \(d/k\) and choose a lift prime to the remaining primes of \(d\) by the Chinese remainder theorem.

For odd \(d\) put \(L=g(h-1)/2\).
For even \(h\) put \(L=d/2\).
Both \(L\) and \(d-L\) are at least \(g\).
Choose \(\gamma=e^{-2\pi i (L-1)/(2d)}\) and put \(f=1\) on \([0,L)\) and zero elsewhere.
The double slots are \([0,k)\) and the empty slots are \([L,L+k)\).
Since \(g\mid L\) and \(k\le g\), each cycle is of one of the two allowed forms.

At even \(h\) these are exactly the positive scores with no zeros, giving uniqueness.
At odd \(d\), any feasible choice has size a multiple of \(g\).
Among subsets of size \(j\) the maximum sum of scores is at most
\[
                           \frac{\sin(\pi j/d)}{\sin(\pi/d)} .
\]
Indeed the \(j\) largest scores occur on a consecutive interval, whose complex sum before taking the real part has that modulus.
At sizes divisible by \(g\) only \(L\) and \(d-L\) maximize the bound.
Our interval attains it and is the unique set of its size attaining it since the first excluded scores are strictly smaller.
The other size has opposite parity.
An interval of that length has center differing from \((L-1)/2\) by a half-integer and cannot attain the bound.
This proves uniqueness and (1).

## Current assessment

[Selected decision](#decision-reviewed-cyclic-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:20 |
| status | open |
| reason | The interval selection, elimination and character hypotheses await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform logarithm bound for ordered quadrinomials under a condition on the two cyclic orders. |
| argument | [Argument](#argument) | A cocycle scores row choices, equal counts force an interval, and cycles of a binomial give the bound. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Extension, unit multiples, matrix induction and scores. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite adjustment of the row levels in the proof of (1). |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level inequality in the proof. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | The binomial logarithm calculation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and the logarithm of a shear. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Existence of a character for infinite metabelianization from the reduction to one marking. |

### Decision reviewed-cyclic-rows

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:23 |
| status | proved |
| reason | I accept the proof after checking the cycle counts, strict optimality at odd order and the matching entries left in each block. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform logarithm bound for ordered quadrinomials under a condition on the two cyclic orders. |
| argument | [Argument](#argument) | A cocycle scores row choices, equal counts force an interval, and cycles of a binomial give the bound. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Extension, unit multiples, matrix induction and scores. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite adjustment of the row levels in the proof of (1). |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level inequality in the proof. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | The binomial logarithm calculation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and the logarithm of a shear. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Existence of a character for infinite metabelianization from the reduction to one marking. |
| review | [R1747](../audits/reviews/Yin_R_A1747_v1.md#finding) | Independent inspection of the row selection, both kinds of blocks, all character cases and the prerequisite interfaces. |
