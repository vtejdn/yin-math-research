---
author: Yin
---

# All prime power trace congruences and integer ranks in a subring with divergent logarithm

I developed this obstruction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The power test of [C2207](Yin_C_A2207_v1.md#statement) suggests using the congruences that return traces satisfy at every prime.
Here even their simultaneous validity on an entire ring of integral matrices, closed under extracting all integral elements of its generated von Neumann algebra, does not force finiteness of the logarithm.
We can include permutations of independent copies and retain the ranks of an actual torsion-free comparison group.
The example uses [C2179](Yin_C_A2179_v1.md#statement) and still has torsion in the ambient group.

## Statement

### The integral elements

Fix a prime \(p\) and a real \(K>1\).
There are a finitely generated group \(\Gamma\) whose nontrivial torsion elements all have order \(p\), a power \(d\) of \(p\) and a positive injective \(X\in M_d(\mathbb Z\Gamma)\) with
\[
                               \mathcal P(X)=-\infty                 \tag{1}
\]
for the [omitted-zero logarithmic integral](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
The law of \(X\) is equivalent to Lebesgue measure on a compact interval \([0,R]\) of positive length.

Take any \(l\ge1\) and any countable torsion-free group \(H\) acting by permutations of \(1,\ldots,l\).
Use the corresponding action on copies in
\[
          \Lambda=\Gamma^l\rtimes H,\quad
          \mathcal M=M_{d^l}(\mathcal N(\Lambda)),\quad
          \tau=d^{-l}\operatorname{Tr}_{d^l}\otimes\tau_\Lambda .
\]
This trace is normalized on the displayed matrix factor.
On matrices over \(\mathcal M\) use the sum of \(\tau\) on their diagonals, denoted by \(\mathrm t\).
In \(\mathcal M\) let \(X_i\) act on the \(i\)-th matrix factor and the \(i\)-th group copy.
Write \(u_h\) for the permutation of matrix factors multiplied by the group element \(h\) in \(\Lambda\), so \(u_h X_i u_h^*=X_{hi}\).
Put
\[
           \mathcal A=W^*(X_1,\ldots,X_l,u_h\ (h\in H)).
\]
Then
\[
 \boxed{
 \mathcal A\cap M_{d^l}(\mathbb Z\Lambda)
       =\left\{\sum_h f_h(X_1,\ldots,X_l)u_h:
              f_h\in\mathbb Z[x_1,\ldots,x_l],\quad
              \text{finite sum}\right\}.}                              \tag{2}
\]
The representation of this polynomial crossed product is faithful.
The same assertion holds with complex coefficients.
Call the integral ring in (2) \(D\).
Each of its elements outside the copy of \(\mathbb ZH\) has \(\tau(Y^*Y)>K\).
In particular its unitaries are just the signed \(u_h\).
Nevertheless \(X_1\) has divergent logarithm also for \(\tau\).

### The simultaneous tests

For every square matrix \(Y\) over \(D\), the numbers \(a_n=\mathrm t(Y^n)\) are integers, and for **every** prime \(q\) and positive integer \(n\),
\[
                  a_{qn}\equiv a_n\pmod{q^{1+v_q(n)}}.              \tag{3}
\]
This includes \(q=p\) and uses the normalized inner matrix trace even when \(p\mid d^l\).
In particular
\[
             \exp\left(\pm\sum_{n\ge1}a_n t^n/n\right)
                                \in 1+t\mathbb Z[[t]].                \tag{4}
\]
All these conclusions hold simultaneously for all \(l,H\) and actions as above, with \(X\) unchanged.

For every rectangular matrix over the complex version of (2) its rank in \(\mathrm t\) is exactly the ordinary regular rank after the substitutions
\[
        X_i\longmapsto z_i+z_i^{-1},\qquad u_h\longmapsto h
           \qquad\text{in }\mathbb C[\mathbb Z^l\rtimes H],            \tag{5}
\]
where the \(z_i\) are the standard generators and the permutation action is the same.
Thus these ranks agree with ranks on torsion-free groups even with the *integral* substitution in (5).
In particular all are integers when \(H\) is trivial or infinite cyclic, with any permutation in the latter case.
Even with \(H\) trivial, (2) tests all integral elements obtained by allowing bounded measurable functions of all the independent variables.

This does not give a torsion-free counterexample.
In particular the elements of small squared norm coming from the group part do not generate \(D\) as a ring.

## Argument

### The two blocks and the common factors

Take the injective positive integral matrix \(B\) of size \(k\) in [C2179](Yin_C_A2179_v1.md#statement) at the chosen prime and the first marking, on its group \(\Gamma_0\).
It has \(\mathcal P(B)=-\infty\), and every nonidentity element of finite order in \(\Gamma_0\) has order \(p\).
Choose \(d=p^b>k\) with \(b\ge1\).
Use distinct independent infinite cyclic letters for all variables below, by taking a direct product of \(\Gamma_0\) with a finite-rank free abelian group to form \(\Gamma\).
Such letters are independent Haar phases in the regular trace by the traces of all monomials.

Take an integer \(M>2\) with \(4(M+2)>\|B\|\), and an integer \(s\) divisible by \(p\) so large that
\[
                             \frac{d-k}{d}\,2s>K .
\]
Define
\[
\begin{aligned}
    E&=(2+y+y^{-1})(M+w+w^{-1}),\\
    F_j&=4s+\sum_{a=1}^s(v_{ja}+v_{ja}^{-1})\qquad(1\le j\le b+1),\\
    Z&=\operatorname{diag}(B,E I_{d-k}),\qquad
    X=\left(\prod_{j=1}^{b+1} F_j\right) Z .                          \tag{6}
\end{aligned}
\]
All \(F_j\) lie between \(2s\) and \(6s\).
Their laws are absolutely continuous by conditioning on just one of the phases in each.
The same holds for \(2+y+y^{-1}\), with law equivalent to Lebesgue measure on \([0,4]\) by the cosine parametrization.
This proves positivity and injectivity.
The first block gives (1) since the log of the common factor is bounded.
Its law is absolutely continuous, by conditioning on a positive spectral value of \(B\) and all but one factor.
In the scalar block fix all phases other than \(y\).
The conditional law is equivalent to Lebesgue measure on the interval from zero to \(4(M+w+w^{-1})\prod_j F_j\).
Its right endpoint has essential supremum
\[
                          R=4(M+2)(6s)^{b+1}.
\]
Thus the scalar block has law equivalent to Lebesgue measure throughout \([0,R]\), which contains the whole support from the first block.

### Recovering all polynomial coefficients

Let \(\mu\) be the normalized law of \(X\).
The \(X_i\) commute with joint law \(\mu^l\).
In \(\mathcal A\), extracting the coefficient at \(h\) means multiplying by \(u_h^*\) on the right and applying the entrywise group expectation onto \(\Gamma^l\).
This coefficient lies in \(W^*(X_i:1\le i\le l)\), by the formula on finite polynomial sums and normality of extraction.
Indeed those sums form a unital star algebra with weak operator closure \(\mathcal A\), equivalently with ultraweak closure \(\mathcal A\).
All coefficients determine the element by the group Fourier expansion.
If the original element is an integral matrix on \(\Lambda\), only finitely many coefficients occur and all are integral matrices on \(\Gamma^l\), since the accompanying permutations have integral entries.
The same reasoning works over \(\mathbb C\).

Suppose therefore that a bounded measurable \(f(X_1,\ldots,X_l)\) is a finite complex group-ring matrix.
Look at the diagonal position using one scalar slot from (6) in every copy.
The entry depends only on the abelian letters, so it is a Laurent polynomial in them by uniqueness of Fourier coefficients.
It is invariant under inversion of each \(y_i\) separately, where subscript \(i\) denotes the copy.
Hence it is a polynomial in the \(y_i+y_i^{-1}\) with Laurent polynomial coefficients in the remaining letters.
For this use the two-term recursion for \(y^n+y^{-n}\) from multiplication by \(y+y^{-1}\).

Fix almost any choice of those remaining phases.
The conditional ranges of the scalar slots give a box of intervals starting at zero, with the conditional law equivalent to Lebesgue measure there.
On that box \(f\) agrees almost everywhere with an ordinary polynomial since each variable is an invertible affine function of \(y_i+y_i^{-1}\) at these phases.
The polynomials for any two good choices coincide, since the boxes overlap in a set with interior and the polynomials agree almost everywhere there.
By independence one can choose countably many good boxes with every endpoint tending to \(R\).
This proves that \(f\) is one polynomial almost everywhere for \(\mu^l\).
It also gives uniqueness since that law has a density positive almost everywhere on the full box.

For an integral entry, take any monomial \(x^\alpha\) of maximal total degree in this polynomial.
In every scalar slot with \(\alpha_i>0\), take the Laurent monomial
\[
           \left(y_i w_i\prod_{j=1}^{b+1}v_{ij1}\right)^{\alpha_i}
\]
and take one on all other copies.
Its coefficient in the joint entry is precisely the coefficient of \(x^\alpha\).
Indeed the \(y_i\) exponents force a contributing degree at least \(\alpha_i\) in each active variable, exhausting the total degree.
At the indicated powers the individual leading coefficients are one.
Subtract the recovered integral multiple of \(X^\alpha\) and repeat, ending with the constant term.
This proves (2) and the assertions over \(\mathbb C\), with faithfulness also following from coefficient extraction.

To check the norm assertion, choose a coefficient at \(h\) with positive maximal degree and such a monomial.
Use the scalar slots only on the active copies, whose number is \(r\ge1\).
In each, the power of \(v_{i11}\) above may instead be the corresponding power of any of the \(2s\) signed directions \(v_{i1a}^{\pm1}\).
Each choice still singles out the same nonzero integer coefficient and acts by that coefficient times the identity on the inactive copies.
Orthogonality of group elements in trace and the scalar slot proportions give a squared norm at least
\[
                        \left(\frac{d-k}{d}\,2s\right)^r>K .
\]
Distinct \(h\)'s contribute orthogonally as well.
Inside \(\mathbb ZH\) squared norm one is possible only for a signed group element.

### Prime powers for the two blocks

First use the unnormalized sum trace on a square integral group-ring matrix \(C\).
Its \(n\)-th trace is a sum over based closed walks of length \(n\) on the matrix indices, with edges distinguished by group terms.
Each carries a product of integer coefficients and contributes when its ordered group product is one.
Group walks by cyclic rotation of the edge lists, writing a repeated list uniquely as a power of a primitive list up to rotation.
For each primitive cycle of length \(m\), coefficient product \(c\) and group product \(g\) in one rotation, the contribution is
\[
            m\, c^{n/m}\mathbf 1_{\{g^{n/m}=1\}}\qquad(m\mid n)
\]
and otherwise zero.
There are \(m\) rotations and changing the initial edge conjugates the product.
If the group is torsion-free this proves (3) for the trace sequence.
A length dividing \(qn\) but not \(n\) contributes a multiple of \(q^{1+v_q(n)}\).
For \(m\mid n\) use the integer congruence
\[
                 c^{qa}-c^a\in q^{1+v_q(a)}\mathbb Z
                       \qquad(a=n/m),
\]
which follows from reduction modulo \(q\) and successive raising to the \(q\)-th power by the binomial theorem.

If all nonidentity torsion elements have order \(p\), the same proof at \(q\ne p\) works because the two indicators still agree.
At \(q=p\) the indicators can change only when \(p\nmid n/m\), in which case \(m\) is divisible by \(p^{v_p(n)}\).
Thus the congruence for the unnormalized trace of \(Z^n\) loses at most one power of \(p\) at \(p\) and none elsewhere.

Let \(f_n\) be the scalar trace of \(F_1^n\) and \(c_n\) the unnormalized matrix trace of \(Z^n\) using the group trace.
Every \(f_n\), \(n\ge1\), is divisible by \(p\).
Terms using the constant summand are divisible by \(p\), and the rest of the returning words admit a free action of order \(p\) permuting the variable indices in disjoint cycles of length \(p\).
Also \(f_n\) satisfies (3) at every prime by the torsion-free calculation on the abelian variables.
Independence gives the normalized moments
\[
                    b_n=\int x^n\,d\mu(x)=p^{-b}f_n^{b+1}c_n .
\]
They are integers and satisfy (3) at every prime other than \(p\).
At \(p\) the difference \(f_{pn}^{b+1}-f_n^{b+1}\) is divisible by \(p^{b+1+v_p(n)}\) by factoring out the first difference.
The other term \(f_n^{b+1}(c_{pn}-c_n)\) is divisible by the same power.
This proves (3) for the \(b_n\), with the full exponent after division by \(p^b\).
Use \(b_0=1\).

### All matrices and the two formal series

Run the walk calculation now for \(Y\) over (2), distinguishing individual terms \(c X^\alpha u_h\) in every entry.
A primitive cycle of length \(m\) has product \(c X^\beta u_h\) in one rotation, since the action merely permutes variables.
If \(h\ne1\) every positive power has trace zero by torsion-freeness of \(H\).
Otherwise its \(a\)-th power has trace
\[
                           c^a\prod_i b_{a\beta_i}.
\]
All cyclic rotations give the same trace by traciality.
This integer sequence in \(a\) satisfies (3), by multiplication of congruences, since \(v_q(a\beta_i)\ge v_q(a)\) at each positive \(\beta_i\).
The same length and rotation count as before proves (3) for \(Y\).

For (4) let \(\mu_{\rm ar}\) be the arithmetic Möbius function and put
\[
                   e_n=\frac1n\sum_{m\mid n}\mu_{\rm ar}(n/m)a_m .
\]
For \(q\mid n\), pair the terms with \(q\)-adic exponents \(v_q(n)\) and \(v_q(n)-1\) in \(m\), using (3).
All remaining terms vanish.
Thus the numerator is divisible by \(n\).
The product \(\prod_{n\ge1}(1-t^n)^{-e_n}\) is integral with constant term one, and its formal logarithm is \(\sum a_n t^n/n\) by divisor inversion.
Inversion of the product proves the other sign.

### Why the full matrix ranks agree

Let \(H_0\) be the kernel of the permutation action and \(a=[H:H_0]\).
Over the polynomial algebra in the \(l\) variables with coefficients in \(\mathbb C H_0\), the complex crossed product acts by left multiplication on a free right module of rank \(a\).
Use coset representatives as basis, taking the identity for the trivial coset.
The resulting matrix substitution respects adjoints since group elements act by monomial unitary matrices and real variables act by diagonal permutations of themselves.

For any square input the trace after this substitution, integrating the real variables against \(\mu^l\) and dividing the matrix trace by \(a\) on the coset coordinates, gives the original trace.
Indeed the group trace on the diagonal entries sees only \(h=1\), and permutations preserve the joint law.
Therefore ranks of rectangular inputs are the corresponding averages of ranks over \(H_0\).
To see this directly, apply trace agreement to polynomials in the Gram matrix and approximate its zero projection by \((I-C/L)^n\) for the Gram matrix \(C\) and a common upper bound \(L>0\) for its norm over the compact box and the original evaluation.
Use bounded convergence.

The same calculation works in (5) with the joint law of \(z_i+z_i^{-1}\), again a product of absolutely continuous laws.
For the given rectangular matrix on the coset basis, the rank over \(H_0\) is constant off a countable union of proper complex algebraic sets by [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
Indeed take the rank sublevels at rational numbers strictly below the supremum over complex variables.
Each proper algebraic set has real Lebesgue measure zero on the real slice by induction on the number of variables and the finite root bound in one variable.
The two averages thus agree, proving (5).
The comparison group is torsion-free by projection to \(H\).
For trivial \(H\) the generic rank over the trivial group is an integer.
For infinite cyclic \(H\) the comparison group has free abelian kernel and infinite cyclic quotient.
The finite interval kernel dimensions over the kernel are integers by the same polynomial rank calculation on a torus, or by Laurent minors.
The [interval increments in C136](Yin_C_A0136_v1.md#statement) converge to the full nullity, proving integrality in this case too.

## Current assessment

[Selected decision](#decision-reviewed-prime-congruences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:54 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All integral elements, the normalized congruences, rank comparison, prescribed norm threshold and a divergent logarithm in the same ring. |
| argument | [Argument](#argument) | Independent factors, measurable functions, coefficient extraction, cyclic counts and finite coset reduction. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Injective positive integral input with divergent logarithm and torsion of exponent \(p\) on finite subgroups. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Zariski closed polynomial rank sublevels over the kernel of the permutation action. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Convergence of increments over an infinite cyclic quotient. |
| support | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Motivation for testing restrictions on sequences of power traces. |

### Decision reviewed-prime-congruences

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:59 |
| status | proved |
| reason | The common factors offset both the trace normalization and the possible loss at the torsion prime. R2173 verifies the exact intersection, simultaneous congruences, rank substitution and divergence with the stated restriction on ambient torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All integral elements, the normalized congruences, rank comparison, prescribed norm threshold and a divergent logarithm in the same ring. |
| argument | [Argument](#argument) | Independent factors, measurable functions, coefficient extraction, cyclic counts and finite coset reduction. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Injective positive integral input with divergent logarithm and torsion of exponent \(p\) on finite subgroups. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Zariski closed polynomial rank sublevels over the kernel of the permutation action. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Convergence of increments over an infinite cyclic quotient. |
| support | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Motivation for testing restrictions on sequences of power traces. |
| support | [BGW21](../audits/literature/BGW21/readme.md#the-dold-congruence-and-the-exponential) | Attribution for the implication (3) to (4), proved directly here. See arXiv v4, Proposition 4.2, Theorem 2.5 and Lemma 2.6. |
| review | [R2173](../audits/reviews/Yin_R_A2173_v1.md#finding) | Independent check of the full statement and proof, including the elementary proof of (4). The BGW21 attribution was checked separately. |
