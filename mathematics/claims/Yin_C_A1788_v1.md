---
author: Yin
---

# Four ordered terms on an infinite metabelian quotient reduce to two inverse pairs

On every cyclic marking except four, the two row and circulation arguments give an explicit lower bound.
At each remaining marking two exceptional blocks survive.
Their two choices of determinant give opposite powers of the same group element.
After elimination the four terms involve just two elements and their inverses, and the cyclic order divides the upper bound for nullity.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C1785](Yin_C_A1785_v1.md#statement), [C1786](Yin_C_A1786_v1.md#statement) and [C1787](Yin_C_A1787_v1.md#statement).

## Statement

Let \(G=\langle a,b\rangle\) be torsion-free with \(1,a,b,ab\) distinct and \(G/G''\) infinite.
Use the regular nullity \(\nu\) and ordinary logarithm \(\ell=\tau\log|\,\cdot\,|\) counting a nonzero kernel as \(-\infty\), with summed traces on matrices.
Set
\[
           T=u+va+wb+zab,\qquad D=uz-vw,\qquad
           \eta=\min(|u|,|v|,|w|,|z|,\sqrt{|D|})
\]
with \(u,v,w,z,D\) nonzero complex numbers.
For \(D=0\) use the binomial factorization of [C1785](Yin_C_A1785_v1.md#statement) instead.

Take any character as in C1785, which exists there, with cyclic quotient \(q:G\to\mathbb Z/d\).
Put \(k=\gcd(q(a),d)\), \(g=\gcd(q(b),d)\), arranging \(k\le g\) by using the adjoint with labels \(b^{-1},a^{-1}\) if necessary.
Unless
\[
                 (d,k,g)=(6,1,2),\ (12,3,4),\ (30,5,6),\ (30,3,10),
\]
we have \(\ell(T)\ge\log\eta\).

In these four cases put
\[
             h=d/g,\quad t=(h-1)/2,\quad L=gt,\quad r=g-1.
\]
Use a unit multiple of \(q\) and, if necessary, replace \(T\) by \(a^{-1}T\) and \(a\) by \(a^{-1}\), exchanging the coefficient rows, to obtain \(q(a)=r,\ q(b)=L\).
All formulas below use these adjusted labels and coefficients.
Define
\[
  B=b^h,\qquad A=a b^{-(h-2)},\qquad P=b^{-1}A^{g/2},\qquad Q=P B ,
\]
and
\[
 \begin{split}
        \alpha&=z^{L-r}w^{d-L-r},\qquad
        \beta=\alpha\,\frac{u^{t+1}v^t}{w^{t+1}z^t},\\
        \gamma&=u^{L-r}v^{d-L-r},\qquad
        \delta=\gamma\,\frac{w^t z^{t+1}}{u^t v^{t+1}},\\
        R&=\alpha P^{-1}+\beta Q^{-1}-\gamma P-\delta Q.
 \end{split}
\]
Then
\[
        \boxed{\quad d\,\nu(T)\le\nu(R),\qquad
                   d\,\ell(T)\ge r\log|D|+\ell(R).\quad}               \tag{1}
\]
All four new coefficients before the signs are monomials with nonnegative exponents, and \(\beta\delta/(\alpha\gamma)=uz/(vw)\).
The two elements \(P,Q\) are distinct, both of residue \(d/2\), and \(R\ne0\) even if \(Q=P^{-1}\).
In particular \(\nu(T)<1/d\) in these four cases and \(\nu(T)<1/6\) in the full statement.

For Gaussian integer coefficients, failure of injectivity or a negative ordinary logarithm requires one of the four cases and a corresponding failure on \(R\).
Moreover, for such a failure the subgroup
\[
                        J=\langle P^2,QP,Q^{-1}P\rangle
\]
must have finite abelianization.
Here \(J\) has index two in \(\langle P,Q\rangle\).
The assertions remain true for the indicated operators in any ambient group.

## Argument

### Using the characters

The character and its unit multiples are available by [C1785](Yin_C_A1785_v1.md#the-score-for-a-row).
The odd orders, zero residues and even \(d/g\) are settled there.
At even \(d\) with \(d/g\) odd and both residues nonzero, [C1787](Yin_C_A1787_v1.md#statement) gives the two optimal circulations after a unit multiplier outside the four listed triples.
The cocycle in C1785 has the normalization needed in [C1786](Yin_C_A1786_v1.md#statement), giving \(\ell(T)\ge\log\eta\).
Adjoints and translations preserve the singular law and these coefficient changes preserve \(\eta\) and \(|D|\).

For an exception first normalize \(q(b)=L\) since \(\gcd(L,d)=g\).
In the last three cases \(k=h\) and \(g-1\) is a multiple of \(h\) prime to \(g\).
The [multiplier calculation of C1787](Yin_C_A1787_v1.md#which-multipliers-work) therefore permits \(q(a)=g-1\) simultaneously.
For \(d=6\) one has \(q(a)=\pm1\), so use the indicated inversion if needed.

### The two row choices

Induce to a \(d\)-square matrix over \(\ker q\) as in C1785.
A choice \(f_j=1\) assigns row \(j+r\) to slot \(j\) using \(a,ab\), while \(f_j=0\) assigns it to slot \(j+r\) using \(1,b\).
Give the former choice the scores centered at \((L-1)/2\) of [C1787](Yin_C_A1787_v1.md#an-interval-with-a-unique-completion), and the latter choice score zero.
By [the slot counts of C1785](Yin_C_A1785_v1.md#the-cycles-of-the-second-generator) the size of \(f\) is divisible by \(g\).
As in C1787 the only maximizing sets among these sizes are
\[
                F_0=[0,L),\qquad F_1=[-g/2,L+g/2)
\]
modulo \(d\).
Both are feasible.
Indeed for \(F_0\) the double slots are \([0,r)\) and the empty slots are \([L,L+r)\).
For \(F_1\) these intervals become \([-g/2,-g/2+r)\) and \([L+g/2,L+g/2+r)\).
Each class modulo \(g\) contains either one of each or neither since both lengths of the selected sets are multiples of \(g\) and \(r=g-1\).
The slots in a class form one cycle of step \(L\).
The matching calculation in C1785 applies in every class.

Retain the union \(M\) of the optimal matchings.
By the score comparison in C1785,
\[
                 d\,\ell(T)\ge\ell(M),\qquad d\,\nu(T)\le\nu(M).
\]
For the rank assertion divide the same inequality for \(\log(1+yT^*T)\) by \(\log y\) and let \(y\) increase to infinity, using bounded convergence for the fixed matrices.
We may compute \(M\) over \(G\) by subgroup inclusion.
Remove the representatives by row and column unitaries, so that a row at slot \(j\) now uses \(u,w b\) or \(a v,a z b\) on columns \(j,j-L\), subject to retention.

### Two determinants per class

Index the classes by \(c\in\mathbb Z/g\).
A changed row corresponds to \(j\in F_1\setminus F_0\) with \(j\equiv c\bmod g\).
There is exactly one for each \(c\) since the two added intervals of length \(g/2\) occupy complementary classes.
This row uses class \(c-1\) for \(F_0\) and class \(c\) for \(F_1\).
Thus each class has \(h-1\) fixed rows and two alternative final rows.

Remove the left factors \(a\) from fixed rows of the second kind.
In class \(c\) take the ordinary determinants \(U_c,V_c\) of the fixed rows followed by the alternative last row for \(F_0,F_1\) respectively, on its \(h\) columns, also taking out the left factor \(a\) of the last row for \(F_1\).
These determinants are over \(\mathbb C[b^{\pm1}]\).
Every local matching for either assignment extends to an optimal matching, so we may compute each determinant using all entries for that assignment.

For \(F_0\) the only class with no double slot is \(i=g-1\).
For \(F_1\) it is \(l=g/2-1\).
In every other class for each choice the double contributes \(D b\) up to sign.
The single rows are forced, using \(b\) throughout for \(F_0\) and never for \(F_1\).
Indeed the empty slot is one step after the double for \(F_0\), and one step before it for \(F_1\).
Thus \(U_c\) for \(c\ne i\) and \(V_c\) for \(c\ne l\) are nonzero constants times \(b^{h-1}\) and \(b\) respectively.

In class \(i\) for \(F_0\) there are \(t\) rows of the second kind and \(t+1\) of the first.
For class \(l\) under \(F_1\) there are \(t+1\) of the second kind and \(t\) of the first.
Each of these classes allows both constant directions of its cycle with the same determinant sign since \(h\) is odd.
Writing \(U_c=u_c b^{h-1}\) and \(V_c=v_c b\) away from these exceptions, we have
\[
          U_i=u_i b^h(1+(\beta/\alpha)B^{-1}),\qquad
          V_l=v_l(1+(\delta/\gamma)B).
\]
Here \(u_c,v_c\) include the determinant signs.
There are \(r\) double slots in either choice, using \(r\) rows of each kind.
Counting the remaining rows of each kind gives
\[
               \prod_c u_c=\epsilon_0 D^r\alpha,\qquad
               \prod_c v_c=\epsilon_1 D^r\gamma
\]
for signs \(\epsilon_j\).

In fact \(\epsilon_0=\epsilon_1\).
For the sign check treat the letters as commuting indeterminates, so each matching gives the sign of its column-to-row permutation.
At every double take the diagonal contribution \(uz\), assigning the own column to the first kind.
For \(F_0\) also choose the \(b\) direction in class \(i\).
The permutation fixes \([0,r)\) and rotates \([r,d)\) by \(L\) positions, since a column \(j\ge r\) goes to slot \(j+L\) and on wrapping around it uses the second kind.
This sign is positive since \(L\) is even.
For \(F_1\) choose the own-column direction in class \(l\) and translate the indices so the selected interval becomes \([0,d-L)\).
The permutation rotates \([r,d-L+r)\) by \(r\) positions and fixes the rest.
Indeed columns from \(r\) up to \(d-L-1\) use the second kind at their own slot and the next \(r\) columns wrap to the doubles.
This sign is negative since \(d-L\) is even and \(r\) odd.
When the classes are grouped, fixed rows have the same ordering for both choices.
The alternative rows differ by a cyclic permutation on \(g\) rows of sign \(-1\), accounting for precisely the sign difference.
This proves the asserted equality.

### Elimination and the two inverse pairs

In each class one of the two determinants is a nonzero monomial since \(i\ne l\).
Take the corresponding \(h\)-square matrix with the last factor \(a\) removed as above, and let \(m_c\) be its determinant.
Multiply the columns by its inverse followed by \(\operatorname{diag}(1,\ldots,1,m_c)\).
This is a bounded invertible operation with logarithm zero by elimination over the commuting circle algebra, or by integrating its pointwise determinant one.
The fixed rows are identity pivots and each alternative has last coordinate its own determinant, by expansion in the last row.
In the actual changed row the second alternative has the left factor \(a\).
Removing the fixed pivots by shears leaves
\[
                    U_{c-1}x_{c-1}+a V_c x_c,\qquad c\bmod g .
\]
Put \(y_c=b^{h-1}x_c\).
The first coefficients are now \(u_{c-1}\), except \(u_i b(1+(\beta/\alpha)B^{-1})\) when \(c-1=i\).
The second coefficients are \(v_c A\), except \(v_l A b^{-1}(1+(\delta/\gamma)B)\) when \(c=l\).

Eliminate \(y_0,\ldots,y_{g-2}\) with the first coefficients of rows \(1,\ldots,g-1\), which are nonzero scalars.
Including their product in the remaining scalar preserves the ordinary logarithm and nullity.
Since \(g\) is even, row zero gives
\[
       \left(\prod_c u_c\right)b(1+(\beta/\alpha)B^{-1})
       -\left(\prod_c v_c\right) A^{g/2}b^{-1}(1+(\delta/\gamma)B)A^{g/2}.
\]
Multiply on the left by \(b^{-1}\) and on the right by \(P^{-1}\).
This gives \(\epsilon_0 D^r R\).
All uses of shears and multiplicativity follow from [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Invertible operations preserve rank because the corresponding maps on kernels or ranges are bounded isomorphisms, with the same trace dimension by polar decomposition.
This proves (1).

### Possible coincidences and the normalized subgroup

The exponents in the four coefficients are nonnegative by the single row counts, and their product ratio follows by cancellation.
Since \(q(A)=r+2L=-1\bmod d\), we have \(q(P)=q(Q)=d/2\).
They are distinct since \(B\ne1\) and each has infinite order.
The only possible overlap is \(Q=P^{-1}\).
In that case cancellation of both coefficients would require \(\alpha=\delta,\ \beta=\gamma\), contrary to \(D\ne0\).
Thus \(R\) has strictly positive rank, proving the nullity bounds.

The normalized support labels of \(RP\) are \(1,Q^{-1}P,P^2,QP\) before combining any terms.
They generate \(J\), the kernel of the order-two quotient on \(\langle P,Q\rangle\) obtained from the residues.
Indeed rewriting with representatives \(1,P\) gives the generators \(QP^{-1},P^2,PQ\), all lying in \(J\) since \(QP^{-1}=(QP)P^{-2}\) and \(PQ=P^2(Q^{-1}P)^{-1}\).
In the overlap case \(R\) is a nonzero monomial or binomial after combining, so has nonnegative logarithm for Gaussian integer coefficients by [C1491 v2](Yin_C_A1491_v2.md#extreme-products).
Otherwise if \(J\) has infinite abelianization, take a nonzero real character there.
At least two distinct heights occur on the four labels, so one of the two extremes contains at most two labels.
As in [C1785](Yin_C_A1785_v1.md#the-score-for-a-row), reversing the character if needed and retaining that extreme gives the nonnegative lower bound.
This rules out both failures in these cases by (1).

## Current assessment

[Selected decision](#decision-reviewed-inverse-pairs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:29 |
| status | open |
| reason | The four exception calculations, signs, rank comparison and subgroup restrictions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithm and nullity bounds on an infinite metabelian quotient including an explicit reduction at four exceptions. |
| argument | [Argument](#argument) | Two choices per cyclic class, the relative signs, monomial pivots, a cycle with two binomial coefficients and the normalized subgroup. |
| dependency | [C1785](Yin_C_A1785_v1.md#decision-reviewed-cyclic-rows) | Character existence and scores, the first parity cases, slot counts, cycle matchings and extremal comparison. |
| dependency | [C1786](Yin_C_A1786_v1.md#decision-reviewed-half-turn) | Ordinary logarithm lower bound for two optimal circulations under half-turn exchange. |
| dependency | [C1787](Yin_C_A1787_v1.md#decision-reviewed-four-markings) | Multiplier choices and optimal circulations outside the four triples. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and shears. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | The binomial logarithm calculation. |

### Decision reviewed-inverse-pairs

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:33 |
| status | proved |
| reason | I accept the proof. In particular the row regrouping cancels the relative permutation sign, and the two exceptional classes give opposite exponents on the surviving cycle. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithm and nullity bounds on an infinite metabelian quotient including an explicit reduction at four exceptions. |
| argument | [Argument](#argument) | Two choices per cyclic class, the relative signs, monomial pivots, a cycle with two binomial coefficients and the normalized subgroup. |
| dependency | [C1785](Yin_C_A1785_v1.md#decision-reviewed-cyclic-rows) | Character existence and scores, the first parity cases, slot counts, cycle matchings and extremal comparison. |
| dependency | [C1786](Yin_C_A1786_v1.md#decision-reviewed-half-turn) | Ordinary logarithm lower bound for two optimal circulations under half-turn exchange. |
| dependency | [C1787](Yin_C_A1787_v1.md#decision-reviewed-four-markings) | Multiplier choices and optimal circulations outside the four triples. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and shears. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | The binomial logarithm calculation. |
| review | [R1750](../audits/reviews/Yin_R_A1750_v1.md#finding) | Independent inspection of the full statement, four exceptions, local determinants, multiplication order, nullity and logarithms. |
