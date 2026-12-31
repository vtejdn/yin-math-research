---
author: Yin
---

# A computable test of the Gram matrices in a scaled interchange

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), a word interchange can be obstructed by the order between two Gram matrices even when the automorphisms do not commute.
The argument uses the order in actual convolution representations after varying the coefficients, extending the arithmetic comparison in [C2341](Yin_C_A2341_v1.md#finite-arithmetic-under-repeated-squaring).
It does not assume that injectivity survives any specialization.

## Statement

### A scaled intertwining

On any discrete group \(K\), let \(X,Y,Z\) be square matrices of a common order \(k\ge1\) over \(\mathbb C K\), acting by left convolution.
Write \(T_n=Y^n(Y^n)^*\), \(S_n=Z^n(Z^n)^*\), \(\nu\) for the kernel dimension and \(\operatorname{rk}\) for the trace rank, using the summed group trace \(\mathrm t\).
Assume
\[
          XY=\lambda ZX,\qquad 0<|\lambda|<1,\qquad
                   X^n Y^n\ne0\quad(n\ge1).                         \tag{1}
\]
In particular the nonvanishing holds when \(X,Y\) are injective.

1. For a fixed real \(t>|\lambda|\), the identities
   \[
                         T_n-t^{2n}S_n=D_nD_n^*                      \tag{2}
   \]
   are impossible on an unbounded set of \(n\) if all coefficients of the \(D_n\) together lie in a single finitely generated field over \(\mathbb Q\).
   The \(D_n\) may have any finite number of columns and arbitrary finite supports, even in varying overgroups of \(K\) with the identities read there.
   In particular \(T_n=S_n\) for at most finitely many \(n\).
2. If \(X,Y\) have algebraic coefficients, any comparison \(S_n\le C_n T_n\), \(C_n\ge0\), requires
   \[
                              C_n\ge c|\lambda|^{-2n}                 \tag{3}
   \]
   with \(c>0\) independent of \(n\).
   The same conclusion holds for arbitrary coefficients when \(Y\) is injective and for some \(r,\epsilon>0\)
   \[
                   \mathrm t\mathbf 1_{(r^m,\infty)}(|X^m|)
                        >\epsilon\quad\text{for unbounded }m .
   \]

### Uniformity at fixed numbers of terms

Given \(k,b\ge1\), one can compute a positive integer \(N\) and a positive rational \(\delta\) so that for **any** \(X,Y,Z\) with at most \(b\) terms each over all entries, and any \(0<|\lambda|<1\), one has
\[
 \max\left\{ \nu(X)+\nu(Y),\
             \operatorname{rk}(XY-\lambda ZX),\
             \max_{1\le n\le N}\operatorname{rk}(T_n-S_n)\right\}
                                      \ge\delta .                     \tag{4}
\]
There are no restrictions on the group or on the sizes of the complex coefficients, and no requested separation of \(|\lambda|\) from one.

There is also a computable horizon for (2) with \(D_n\) over \(\mathbb Z[i]K\) if in addition an integer \(B\ge1\) bounds \(\|Y\|_{\ell^1}\), the sum of absolute coefficients over all entries.
Precisely, with \(N'\) computed from \(k,b,B\), even the equation and scalar restriction in (1), nonvanishing through \(N'\), and (2) for \(1\le n\le N'\) at a common real \(t>|\lambda|\) are incompatible.
The group and \(t\) may vary between instances.

### Noncommuting automorphisms

Let \(P,Q\) be injective matrices of order \(k\) over the complex group ring of a discrete group \(G\), with at most \(b\) terms each.
Let \(a,b_0\) implement the two group automorphisms \(\varphi,\psi\) in the semidirect product \(K=G\rtimes\langle \varphi,\psi\rangle\), also denoting their diagonal scalar matrices by \(a,b_0\).
Suppose
\[
              P Q=\lambda\varphi(Q)\psi(P),\qquad 0<|\lambda|\ne1 .
\]
Set
\[
       c_0=a^{-1}b_0 a b_0^{-1},\qquad V=b_0 Q .
\]
With \(N,\delta\) as in (4), for some \(1\le j\le N\) one has the respective bound
\[
 \begin{array}{ll}
  \operatorname{rk}\big(c_0 V^j(V^j)^* - V^j(V^j)^* c_0\big)
           \ge\delta/N, & |\lambda|<1,\\
  \operatorname{rk}\big(c_0 (V^j)^*V^j - (V^j)^*V^j c_0\big)
           \ge\delta/N, & |\lambda|>1 .
 \end{array}                                                         \tag{5}
\]
In particular the automorphisms cannot commute.
No such interchange with nonunit modulus is constructed here.

## Argument

### Iterating the positive comparison

For every \(m,n\ge1\) the matrix \(X^mY^n\) is nonzero, since we can multiply on the left and right to obtain \(X^j Y^j\) for \(j=\max(m,n)\).
From \(XY^n=\lambda^n Z^n X\), if \(S_n\le C_n T_n\) then
\[
        X T_n X^* \ \le\ |\lambda|^{2n}\|X\|^2 S_n
                      \ \le\ |\lambda|^{2n}\|X\|^2 C_n T_n.
\]
Conjugate repeatedly by \(X\) to obtain
\[
              \|X^m Y^n\|
                  \le (|\lambda|^n\|X\|\sqrt{C_n})^m \|Y\|^n .        \tag{6}
\]
The norm argument needs no nonvanishing hypothesis.
If \(X,Y\) have algebraic coefficients, the coefficient estimate of [C2341](Yin_C_A2341_v1.md#finite-arithmetic-under-repeated-squaring) gives a nonzero coefficient of modulus at least \(e^{-C(m+n)}\), where \(C\) is fixed.
Every coefficient is bounded above in modulus by the operator norm.
For fixed \(n\), take \(m\)-th roots and let \(m\to\infty\), giving (3) with \(c=e^{-2C}/\|X\|^2\).

Under the alternative hypothesis choose \(a_n>0\) so that the input subspace \(|Y^n|\ge a_n\) has trace greater than \(k-\epsilon\), possible by injectivity.
Its image under \(Y^n\) is closed and has the same dimension by the lower bound and polar decomposition.
It therefore meets the indicated high singular subspace of \(X^m\) nontrivially for unbounded \(m\), since projection onto the orthogonal complement of that subspace cannot be injective on the image.
Taking a preimage in the input subspace gives \(\|X^mY^n\|\ge a_n r^m\).
Use the same limit to get \(c=r^2/\|X\|^2\).

### Keeping the order after specializing

Assume (2) holds for an unbounded set of \(n\) with the stated field condition.
Use one finite list of real numbers consisting of the real and imaginary parts of the coefficients of \(X,Y,Z,\lambda\), the number \(t\), and the real and imaginary parts of generators of the coefficient field for all the \(D_n\).
Let \(F\) be the field generated by this list over \(\mathbb Q\).
Use a maximal independent sublist \(\xi\) as transcendence basis.
Take the other real generators successively algebraic over the previous field, with their monic minimal polynomials, and adjoin \(i\) last.
Use the successive power bases for the finite extension \(F(i)/\mathbb Q(\xi)\), as in C2341.

Take a small closed real box of positive side lengths around \(\xi\), using a point if there are no independent slots.
On this box the finitely many monic equations admit continuous real branches through the given values, one after another, by simplicity of the chosen roots.
Shrink the box to keep the finitely many denominators in these equations and the multiplication matrices of the fixed input data nonzero.
Keep the ratio \(|\lambda|/t\le q<1\), \(t>0\), on the whole box.
With algebraically independent new coordinates the evaluation gives a field embedding preserving conjugation, since the base rational function field embeds, the successive irreducible equations are carried to irreducible equations over its successive images and the chosen roots are real before adjoining \(i\).
Such choices are dense by avoiding the countably many nonzero rational polynomial zero sets.
In particular at all these choices every certificate (2) still holds, with no need for bounds on its denominators, degree or support.
This follows by applying the field embedding to the coefficient equalities at all labels.
Positivity in the overgroup gives \(S_n\le t^{-2n} T_n\) on the original subgroup as well by restriction.
The specialized norms of \(X,Y\) are bounded above by a fixed constant \(M\ge1\) by their fixed supports and continuity.
Thus (6) at \(m=n\) bounds every specialized coefficient of \(X^nY^n\) by \(M^{2n}q^{n^2}\).

### A polynomial lower estimate on a real box

For each such \(n\) choose a nonzero coefficient \(x_n\) of the original \(X^nY^n\).
Represent multiplication by \(x_n\) in the power basis and clear a fixed common nonzero polynomial denominator \(d(\xi)\in\mathbb Z[\xi]\) for multiplication by the coefficients of \(X,Y\), using the power \(d^{2n}\).
The resulting square matrix has fixed order and integer polynomial entries of degree \(O(n)\).
Its determinant is a nonzero integer polynomial because multiplication by \(x_n\) is invertible in the field.
All entries on the box are bounded by \(e^{O(n)}\), by the path count for a product of length \(2n\) with fixed term counts, including the fixed size of the multiplication matrices.
This uses no growth estimate on the \(D_n\).
Compare the use of fixed denominators on a power basis in [C2475](Yin_C_A2475_v1.md#argument).

At every independent choice, evaluation of the power basis on the chosen branch is a nonzero left eigenvector with eigenvalue the specialized \(d^{2n}x_n\).
This eigenvalue is bounded in modulus by \(e^{O(n)}q^{n^2}\), and all other eigenvalues by \(e^{O(n)}\) from the matrix norm.
Consequently the determinant is bounded by \(e^{O(n)}q^{n^2}\) in absolute value on the dense set, hence on the entire box.

Its degree is at most \(C n\) for some fixed integer \(C\).
In each interval of the box choose \(Cn+1\) different rationals with one common positive denominator \(O(n)\) for all coordinates.
At some point of their product grid the determinant is nonzero by successive one-variable interpolation.
There its modulus is at least \(e^{-O(n\log(n+1))}\) by clearing that denominator to power \(Cn\).
With no independent parameters its modulus is at least one.
This is a contradiction for unbounded \(n\), proving part 1.

### A finite search without a separation assumption

First seek a horizon for \(T_j=S_j\), \(1\le j\le N\), with the first two conditions of (1) and nonvanishing only through \(N\).
This is (2) with \(t=1\) and zero certificates.
In the search for \(N'\) use instead the stated integral certificates.
In this second search, each certificate at \(j\) has
\[
                \mathrm t(D_jD_j^*)\le \mathrm t T_j
                                           \le k B^{2j}.
\]
Thus it has at most \(k B^{2j}\) nonzero terms and each squared coefficient modulus is at most that number.
After discarding zero columns this gives finite choices of sizes, positions and Gaussian integer coefficients.
The group labels may still vary.

Use one abstract generator for every term slot, including the slots of the certificates as needed.
Pad by zeros, allowing repeated labels.
Assign Boolean values to the words in the countable free group for membership in a normal subgroup, as in [C2341](Yin_C_A2341_v1.md#the-tree-calculation-and-effectivity).
Enumerate the finite constraints for a normal subgroup, requiring the identity, closure under products and inverses and invariance under conjugation.
At stage \(N\) impose the first \(N\) such constraints and all the tests through \(N\).
A group-ring identity is tested by making the sums of coefficients over the class of each occurring term zero, using word differences to test equality.
Require consistency of the finite equality partitions in use.
Nonvanishing is witnessed by some nonzero collected coefficient.
Only finitely many Boolean values and discrete choices are needed at each stage.
On fixing them the conditions on real and imaginary parts of the fixed input coefficients, \(\lambda\) and any \(t\) are finite real polynomial tests over \(\mathbb Q\), including strict inequalities.
The additional norm bound, when used, can be imposed using nonnegative square roots of sums of squares.
Use [Coste, Theorem 1.9 and the following remark, with the reduction to general systems](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) at the recorded scope of effective real elimination with rational coefficients.
The feasibility at a stage is decidable, without any prior bound on the real variables.

Suppose every stage feasible and choose witnesses along the increasing stages.
Stabilize along a subsequence each of the countably many discrete answers and also the **zero or nonzero** answer for each rational polynomial in the fixed real input slots, by diagonal selection.
The stabilized word answers define an actual group by the normal subgroup constraints.
The ideal of polynomials eventually zero along this subsequence is prime, since the product of two eventually nonzero values is eventually nonzero.
Take the fraction field of the resulting domain, with the slots represented by their classes.

Here is why one can realize the infinite list over the reals despite possible approach to a boundary.
Choose a maximal algebraically independent set of slot classes, and a monic minimal polynomial of each successive remaining slot over the preceding field, with coefficients expressed as rational functions of earlier slots.
The field has characteristic zero, so the derivative at each chosen root is nonzero.
There are only finitely many of these equations and denominator and derivative tests.
After clearing denominators the required zeros and nonzeros hold at every sufficiently late real witness by their stabilized answers.
Choose one such witness.
It satisfies the strict scalar restrictions of the search.
Perturb the independent real coordinates to algebraically independent ones, keeping each successive simple real root nearby and retaining the strict scalar restrictions.
With no independent coordinates just keep the indicated simple roots.
This defines an embedding of the entire fraction field into \(\mathbb R\) by the same successive irreducibility argument as above.
It preserves all stabilized polynomial zeros **and nonzeros**, including those needed for every nonvanishing test.
The auxiliary upper bound on the norm of \(Y\) need not survive the perturbation.
It was used only to bound the number of certificate slots in the search.
Thus we obtain (1) and infinitely many identities (2) with Gaussian integer or zero certificates, contradicting part 1.
Both searches therefore halt at a finite infeasible stage, giving the respective horizons.

### Ranks and the two automorphisms

Take the equality horizon \(N\) and set
\[
                        \delta=\min\{k/N,1/(2b^{2N})\}.
\]
A nonzero matrix \(W\) with at most \(d\) terms over all entries has trace rank at least \(1/d\).
Indeed \(\|W\|^2\le\|W\|_{\ell^1}^2\le d\,\mathrm t(W^*W)\) after collecting terms, and \(\mathrm t(W^*W)\le\operatorname{rk}(W)\|W\|^2\).
All differences in (4) have at most \(2b^{2N}\) terms.
If (4) failed, all of them would vanish.
Also the rank of \(X^jY^j\) is at least \(k-j(\nu(X)+\nu(Y))>0\) through \(N\), by the loss of at most the kernel dimension at each multiplication.
This contradicts the choice of \(N\).

In the semidirect product put \(X=a^{-1}b_0 P b_0^{-1}\), \(Y=V\), \(Z=c_0 V\).
These matrices are injective by subgroup restriction and multiplication by group elements, with unchanged term bounds.
Since \(c_0 b_0=a^{-1}b_0 a\), the displayed interchange gives
\[
                 X Y=a^{-1}b_0 P Q=\lambda c_0 Y X .
\]
For \(|\lambda|<1\), apply (4) directly.
Writing \(T_0=S_0=I\) for the initial Grams in this recursion, we have
\[
      S_j-T_j=
        c_0 V(S_{j-1}-T_{j-1})V^*c_0^{-1}
                   +c_0 T_j c_0^{-1}-T_j .
\]
The rank at index \(j\) is thus at most the sum of the first \(j\) commutator ranks in the first case of (5).
At some \(j\le N\) it is at least \(\delta\), proving the claim.

For \(|\lambda|>1\) use the equation \(X^* Z^*=\bar\lambda^{-1}Y^*X^*\) with the triple \(X^*, Z^*,Y^*\) in (4).
Let \(A_j=(Z^j)^*Z^j,\ B_j=(Y^j)^*Y^j\), with \(A_0=B_0=I\).
Then
\[
      A_j-B_j= V^* c_0^{-1}(A_{j-1}-B_{j-1})c_0 V
                         + V^*(c_0^{-1}B_{j-1} c_0-B_{j-1})V .
\]
The initial commutator vanishes, and the same rank sum argument gives the second case of (5).
These tests require a genuine convolution identity, and (2) additionally requires one field for all the certificates.

## Current assessment

[Selected decision](#decision-reviewed-computable-horizon)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An obstruction to Gram comparisons with certificates over a common finitely generated field, lower bounds on order distortion, computable Gram tests and the rank form for noncommuting automorphisms. |
| argument | [Argument](#argument) | Iteration of the order inequality, a cleared multiplication determinant on real branches, finite word and real tests and two recursions for ranks. |
| dependency | [C2341](Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) | Algebraic coefficient estimate for products and the real parameter and finitely many word tests used in the adapted argument. |
| dependency | [Cos00, first elimination theorem](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective real elimination over rational coefficients as accepted there. The stage tests are finite polynomial conditions. |
| support | [C2475](Yin_C_A2475_v1.md#decision-reviewed-prime-power-comparison) | Comparison with a denominator estimate on the coordinates of a quotient. |

### Decision reviewed-computable-horizon

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:25 |
| status | proved |
| reason | Conjugation by the first factor iterates the operator inequality. Preserving the coefficient identities on real branches and testing a cleared multiplication determinant on a rational grid eliminates arbitrarily late comparisons. The isolated review checked both terminating searches and the ranks for each orientation of the commutator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An obstruction to Gram comparisons with certificates over a common finitely generated field, lower bounds on order distortion, computable Gram tests and the rank form for noncommuting automorphisms. |
| argument | [Argument](#argument) | Iteration of the order inequality, a cleared multiplication determinant on real branches, finite word and real tests and two recursions for ranks. |
| dependency | [C2341](Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) | Algebraic coefficient estimate for products and the real parameter and finitely many word tests used in the adapted argument. |
| dependency | [Cos00, first elimination theorem](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective real elimination over rational coefficients as accepted there. The stage tests are finite polynomial conditions. |
| support | [C2475](Yin_C_A2475_v1.md#decision-reviewed-prime-power-comparison) | Comparison with a denominator estimate on the coordinates of a quotient. |
| review | [R2662](../audits/reviews/Yin_R_A2662_v1.md#finding) | Independent review of the order comparison, joint coefficient field, effective finite search with strict scalar conditions and both rank recursions, including the Cos00 elimination input. |
