---
author: Yin
---

# First occurrences of cyclic pole sequences in all powers

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The graph in [C2475](Yin_C_A2475_v1.md#statement) tests the two poles that can survive in a square.
Here I include transitions first seen at any power.
Their first occurrence times determine the first occurrence of every longer sequence.
At a persistent phase with a nonzero multiplier for \(P\), a comparison at a denominator prime puts all the corresponding rows of powers of \(Q\) in the closure of the rows for \(P\).
This gives restrictions on actual supports, including interior group labels.

## Statement

### A single fraction

Let \(G\) be countable discrete with \(H=\langle g\rangle\) malnormal infinite cyclic and let \(R=\mathbb C G\).
Use the formal ring adjoining the inverse of \(1-g^l\) for \(l\ge1\) and its simple basis in [C2303 (5)](Yin_C_A2303_v1.md#keeping-the-pole-sets-separate).
Use fixed representatives for \(G/H,H\backslash G/H,H\backslash G\), with \(1\) for the trivial cosets.
A word with \(m\ge1\) inverses has the form
\[
           z_0 E_{\xi_1} z_1\cdots E_{\xi_m} z_m,\qquad
                  E_\xi=(g-\xi)^{-1},\qquad \xi^l=1 ,
\]
where a trivial interior label requires its two phases to agree.
The ordered list \((\xi_1,\ldots,\xi_m)\) will be called its phase list.

Consider
\[
              Z=Z_0+\sum_{\alpha\in I}y E_\alpha r_\alpha,             \tag{1}
\]
where \(Z_0\in R\), \(I\) is a set of \(l\)-th roots of unity, \(y\) is a fixed first representative and each nonzero \(r_\alpha\) is a finite linear combination of final representatives.
Use the phases with nonzero rows for \(I\).
For \(\alpha,\beta\in I\) put
\[
 d_Z(\alpha,\beta)=\min\{n-1:\text{some basis word in }Z^n
                       \text{ has phase list exactly }(\alpha,\beta)\},
                                                                    \tag{2}
\]
with \(n\ge1\), requiring a nonzero coefficient and taking the empty minimum to be \(+\infty\).
Use a directed edge for every finite value, including loops.

1. For a nonempty list in \(I\) the first exponent at which that exact list occurs is
   \[
                    1+\sum_{j=1}^{m-1} d_Z(\xi_j,\xi_{j+1}).         \tag{3}
   \]
   No other phases can occur.
   The same rule holds with specified interior representatives \(z_j\) if each minimum in (2) also requires that particular interior representative for its pair.
   At the first occurrence in this version one can specify any nonzero terminal coordinate of \(r_{\xi_m}\) and the first label \(y\).
   In particular the levels of \(Z^n\) are bounded uniformly in \(n\) exactly when the graph has no directed cycle.
2. There are rows \(U^Z_{\alpha,i}\), \(i\ge0\), of finite basis coordinates all with first label \(1\) and first phase \(\alpha\).
   Here a row denotes the corresponding formal element as well.
   At \(i=0\) the row is \(E_\alpha r_\alpha\).
   In the positive levels the space \(R+\sum_{j=1}^n R Z^j\) is the direct sum over first cosets and phases of the ordinary scalar spans of
   \[
                           z_0 U^Z_{\alpha,i},\qquad 0\le i<n         \tag{4}
   \]
   at that first coset \(z_0H\) and phase \(\alpha\).
   We give the construction below.
   In particular this assertion does not require independent columns within each span.

### Two scaling fractions

Use (1) of [C2475](Yin_C_A2475_v1.md#statement) with \(\lambda=s/t,\ t>1\) in reduced form, including \(1/64\), in the order \(P Q=\lambda Q P\).
Thus \(h=xgx^{-1}\), \(x\notin H\), \(\langle g,h\rangle\) is torsion-free, and \(P=a(g)^{-1}b,\ Q=c(h)^{-1}d\) are affiliated units with simple poles at roots of unity and \(b,d\in R\).
Use actual poles, the formal lift, one common \(l\) and first labels \(1,x\), respectively.
Both members have form (1).
Use the paired phases, unpaired multipliers \(u_\alpha,v_\alpha\) of the product \(S=P Q\) and classes \(w_{n,\alpha},y_{n,\alpha}\) modulo the earlier left span \(T_{n-1}\) as in C2475 (3).
Persistence means that the indicated class is nonzero for every \(n\).

The following hold in the graphs (2).

* No paired phase has an outgoing edge in either graph.
  For an edge to an unpaired phase we have
  \[
               u_\beta=\lambda^{d_P(\alpha,\beta)}u_\alpha
                       \quad\text{for }P,\qquad
               v_\beta=\lambda^{-d_Q(\alpha,\beta)}v_\alpha
                       \quad\text{for }Q.                            \tag{5}
  \]
  These conclusions use only \(0<|\lambda|\ne1\) after the formal lift.
* Suppose \(u_\alpha\ne0\) and \(w_{n,\alpha}\) is persistent.
  Then \(\alpha\) is shared and unpaired by C2475.
  At each prime \(p\mid t\) use the field and the weighted norm of [C2475](Yin_C_A2475_v1.md#a-norm-on-the-formal-ring).
  In the coordinates with first label \(1\) and phase \(\alpha\),
  \[
       \operatorname{span}_K\{U^Q_{\alpha,i}:i\ge0\}
              \ \subseteq\
       \overline{\operatorname{span}_K\{U^P_{\alpha,i}:i\ge0\}} .     \tag{6}
  \]
  In particular every list starting at \(\alpha\) occurring for \(Q\) occurs for \(P\), even with the same interior representatives.
  No directed cycle is reachable from \(\alpha\) in either graph.

Thus in the graph for \(Q\) restricted to unpaired phases there must be a vertex with **no outgoing transition at any order**.
Indeed if any \(v_\alpha\ne0\), follow its successors among unpaired phases using (5) and finiteness.
Otherwise C2475 supplies \(u_\alpha\ne0\) with persistent \(w_{n,\alpha}\), so use (6) and (5).
For a vertex with no outgoing transition to an unpaired phase, all the words starting there in all powers of \(Q\) have at most two inverses, and a second one must be paired.

An edge can be certified at a finite power.
The construction does not give a general finite stopping rule for the absence of an edge.
The scaling problem in the remaining cases and the determinant bounds stay open.

## Argument

### Reduction of the matrix between two simple inverses

Use a central variable \(z\) and formal power series.
Put \(D=\operatorname{diag}(g-\alpha)_{\alpha\in I}\), let \(F\) be the row with every entry \(y\), and let \(B\) be the column with entries \(r_\alpha\).
Write \(O=(1-z Z_0)^{-1}\).
We have
\[
           (1-z Z)^{-1}
                  =O+z O F(D-z B O F)^{-1}B O .                     \tag{7}
\]
This follows by multiplication using \(Z=Z_0+F D^{-1}B\).
When \(I\) is empty the assertions about (1) are immediate.

In each entry \((\alpha,\beta)\) take a complement in \(R\) to
\[
                         (g-\alpha)R+R(g-\beta).
\]
Use the span of the interior representatives, omitting \(1\) for unequal phases.
Indeed in a nontrivial double coset malnormality gives unique exponents \(i,j\) about its representative \(r\), and the quotient reads \(g^i r g^j\) as \(\alpha^i\beta^j r\).
On \(H\) itself use ordinary Laurent division.
Consequently there is a factorization over \(R[[z]]\)
\[
                 D-z B O F=L(D-W)M,\qquad
                 L(0)=M(0)=1,\qquad W(0)=0,                         \tag{8}
\]
where every coefficient of \(W_{\alpha\beta}\) belongs to this complement.
At positive order \(i\), after fixing the preceding coefficients, the new unknowns enter by \(L_i D+D M_i-W_i\).
The displayed sum and complement solve each entry.
Choose any such lifts, all coefficientwise finite.
No convergence or bounds on the labels are needed.

Write \(C=L^{-1}B O\).
By the same recursion on orders there is a column \(X\) over \(R[[z]]\) such that
\[
               B'=C-(D-W)X
\]
is supported entrywise on the final representatives.
At each order use \(R=(g-\alpha)R\oplus\operatorname{span}_{\mathbb C}(H\backslash G)\), with the chosen lifts, and take \(X(0)=0\), so \(B'(0)=B\).
All steps can be carried out over the field of the data and the phases.
Set
\[
       U=(D-W)^{-1}B',\qquad F'=O F M^{-1},\qquad
       (1-z Z)^{-1}=O+z F' X+z F' U .                               \tag{9}
\]
In particular \(F'(0)=F\).
Take \(U^Z_{\alpha,i}\) to be the entry at \(\alpha\) of the coefficient of order \(i\) of \(U\).

### Reading a list from the coefficients

Expanding \(U\) gives the sums of
\[
       E_{\xi_1} W_{\xi_1\xi_2} E_{\xi_2}
                \cdots W_{\xi_{m-1}\xi_m}E_{\xi_m}B'_{\xi_m}          \tag{10}
\]
for lists starting at the specified phase.
Every summand is already in basis form coefficient by coefficient.
Each transition uses at least one order, so only finitely many contribute at each order.
For specified interior labels the coefficient in (10) is the product of their scalar series entries and the chosen terminal coordinate series.
The least possible order is the sum of the orders at the specified labels, attained at any nonzero terminal coordinate at zero.
It is infinite if any of the required series is zero.
The word determines all its labels in (10), so no other list can cancel this product.

Left translation of a basis word can change its first coset and delete an initial segment of the list.
It cannot change the interior representatives between surviving inverses.
Indeed moving the power at the first coset through an inverse either preserves that inverse with a scalar or removes it in the ordinary correction, continuing from the new first position.
Thus in (9) no longer list can produce the specified word as a suffix at its first possible order, since every extra edge costs positive order.
Also any positive order in \(F'\) costs extra.
At the first order only \(F\) and the indicated term of (10) contribute.
The extra \(z\) in (9) gives exactly (2)–(3), both with and without specified interior labels.
This also proves the bounded level criterion since a finite directed graph has arbitrarily long paths exactly when it contains a cycle.

### The left spans and their coordinates

Let \(B_n^Z=R+\sum_{j=1}^n R Z^j\).
The identity \((D-W)U=B'\) gives
\[
           (g-\alpha) U^Z_{\alpha,i}
                        \in R+\sum_{j<i,\,\beta\in I}R U^Z_{\beta,j}. \tag{11}
\]
We show by induction that \(B_n^Z\) is the space in (4) together with \(R\).
Assuming the result through \(n-1\), equation (9) gives
\[
                     Z^n\equiv\sum_\alpha y U^Z_{\alpha,n-1}
                                           \pmod{B_{n-1}^Z}.
\]
Applying the selector in \(y g y^{-1}\) and then \(y^{-1}\) on the left picks out \(U^Z_{\alpha,n-1}\) modulo the earlier space by (11).
Thus these entries generate the new part.
By (11) a left translate of any one of them equals a scalar times its translate by a chosen coset representative modulo earlier terms.
The latter translate already has that first label in the basis and no other first label.
This proves the induction and the direct sum assertion.

In particular \(T_n=B_n^P+B_n^Q\) splits in the same coordinates.
Also projecting \(B_n^P\) onto one first coset and phase preserves \(B_n^P\), and similarly for \(Q\).
In the weighted maximum norm these projections are contractive.

### Comparing the first occurrence of two consecutive phases

Work first with \(P\).
The proof of [C2475 (6)](Yin_C_A2475_v1.md#the-two-spaces-of-leading-powers) gives the more specific identity for \(n\ge2\)
\[
                 P^n Q\in\lambda^{n-1}u P^n+B_{n-1}^P+R Q ,          \tag{12}
\]
where \(u=u(g)\) interpolates the row multipliers, taken zero at paired phases.
In fact \(S=u P+V Q+L_0\) for \(V,L_0\in R\).
Writing \(P^n Q=\lambda^{n-1}S P^{n-1}\) leaves a multiple of \(Q P^{n-1}=\lambda^{1-n}P^{n-1}Q\) besides the indicated power terms.
This proves (12) by induction from the formula for \(S\).

Take an edge from \(\alpha\) to \(\beta\) and \(n=1+d_P(\alpha,\beta)\).
The earlier space \(B_{n-1}^P\) has no word containing this pair consecutively.
This follows from (3) and left translation.
In \(P^n\), the part with exactly this list has first label \(1\), terminal row \(r_\beta\) of \(P\), and a nonzero interior vector, by (9)–(10).
There can be no longer word containing this pair at the same order.

If \(\alpha\) were paired, \(P_\alpha\in R+R Q\) would give \(P_\alpha P^{n-1}\in B_{n-1}^P+R Q\) by (12) or the formula for \(S\).
But the selector at \(\alpha\) keeps the indicated part of \(P^n\), a contradiction.
Now assume \(\beta\) is unpaired.
In (12) the part with this list equals \(\lambda^{n-1}u_\alpha\) times that of \(P^n\).
Compare \(P^n Q=P^{n-1} S\).
For this list the final inverse has to come from \(S\).
Indeed if its inverse is absent or deleted, right multiplication can only retain a prefix of the earlier list.
When the new inverse survives, its terminal row is unchanged, as the reductions occur to its left.
Thus at \(\beta\) only the two rows of \(S\), with multipliers \(u_\beta,v_\beta\), can contribute.
The contribution with the \(P\) row is \(u_\beta\) times the indicated part of \(P^n\), by the same reasoning with last factor \(P\).
The other row, if present, is independent of it.
This proves the first equality of (5).
Interchanging the pair replaces \(\lambda\) by \(\lambda^{-1}\), uses \(x\) as initial label and scales the multipliers by \(\lambda^{-1}\), giving the second equality and the assertion about paired phases for \(Q\).

### Closure at a denominator prime

Use the fixed coefficient embedding, weight and quotient conventions of C2475.
Fix \(u_\alpha\ne0\) with \(w_{n,\alpha}\) persistent.
For the remainder of the proof use \(K\) as coefficient field.
Put \(p_n=U^P_{\alpha,n-1},\ q_n=U^Q_{\alpha,n-1}\) for \(n\ge1\).
The latter phase exists by C2475.
Let \(\pi\) be the coordinate projection to first label \(1\) and first phase \(\alpha\).

By (4), \(p_n\) represents \(w_{n,\alpha}\) modulo \(T_{n-1}\), and it represents \(e_\alpha(g)P^n\) even modulo \(B_{n-1}^P\).
In particular its distance \(a_n\) to \(B_{n-1}^P\) is positive.
This also follows directly by projecting to \(\pi\), where (4) gives just a finite dimensional subspace, and using the finite linear system argument of C2475.
Take a representative of norm at most \(2a_n\) modulo \(B_{n-1}^P\) and multiply by \(Q\) on the right.
By (12) and \(B_{n-1}^P Q\subset B_{n-1}^P+R Q\), projection by \(\pi\) gives
\[
            \|\lambda^{n-1}u_\alpha p_n+b_n+c_n q_1\|
                             \le 2\|Q\| a_n\qquad (n\ge2),            \tag{13}
\]
where \(b_n\in\pi B_{n-1}^P\) and \(c_n\in K\).
Here \(u(g)\) acts by \(u_\alpha\) on the selected class by (11).
In the quotient by \(B_{n-1}^P\) the norm of the first term is \(|\lambda|_p^{n-1}|u_\alpha|_p a_n\).
For large \(n\) it exceeds the bound in (13).
Consequently \(c_n\ne0\) and \(|c_n|_p\|q_1\|\ge|\lambda|_p^{n-1}|u_\alpha|_p a_n\).
Dividing (13) by \(c_n\) gives
\[
    \operatorname{dist}(q_1,\pi B_n^P)
               \le \frac{2\|Q\|\|q_1\|}{|\lambda|_p^{n-1}|u_\alpha|_p}.
\]
Thus \(q_1\) belongs to the closed space on the right of (6).

The bounded linear operator \(X\mapsto\pi(X Q)\) preserves this closed space by (12) and the inclusion just proved.
Applied to \(q_n\), it gives \(q_{n+1}\) modulo \(\pi B_n^Q\).
Indeed \(q_n\) represents \(x^{-1}f_\alpha(h) Q^n\) modulo \(B_{n-1}^Q\) by (11) and the selector calculation.
Induction now proves (6).

Every coordinate functional is continuous.
Consequently any nonzero coordinate in a row of \(Q\) in (6) must occur in some row of \(P\) there.
For a phase list from \(\alpha\) in a power of \(Q\), with its interior labels, (9)–(10) give such a coordinate at its first possible order in \(U^Q\).
Occurrence in \(U^P\) makes the corresponding series entries of \(P\) nonzero, giving the list with those labels in a power of \(P\) by (3).
No cycle is reachable from \(\alpha\) for \(P\) by (5), since a nonzero multiplier stays nonzero along unpaired successors, paired phases terminate and \(|\lambda|\ne1\).
The list inclusion excludes every reachable cycle for \(Q\) as well.

## Current assessment

[Selected decision](#decision-reviewed-all-pole-sequences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:05 |
| status | open |
| reason | Independent verification is pending for the matrix reduction, exact first exponents, the pole relations and the closure argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary first occurrences, decomposition of the power spans, scaling restrictions and support inclusion. |
| argument | [Argument](#argument) | Coefficientwise factorization, absence of cancellations at first occurrences, selectors and closure at a prime. |
| dependency | [C2303](Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis, normalization and malnormal double cosets. |
| dependency | [C2475](Yin_C_A2475_v1.md#decision-reviewed-prime-power-comparison) | Formal setting, product and selector data, persistence, the coefficient field and the norm at a denominator prime. |

### Decision reviewed-all-pole-sequences

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:08 |
| status | proved |
| reason | The first occurrence formula and the closed span inclusion give restrictions at every power. Independent review confirms the comparison and its scope for specified interior labels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary first occurrences, decomposition of the power spans, scaling restrictions and support inclusion. |
| argument | [Argument](#argument) | Coefficientwise factorization, absence of cancellations at first occurrences, selectors and closure at a prime. |
| dependency | [C2303](Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis, normalization and malnormal double cosets. |
| dependency | [C2475](Yin_C_A2475_v1.md#decision-reviewed-prime-power-comparison) | Formal setting, product and selector data, persistence, the coefficient field and the norm at a denominator prime. |
| review | [R2449](../audits/reviews/Yin_R_A2449_v1.md#finding) | Both settings, the first occurrences, the power spaces and the prime comparison with its graph consequences. |
