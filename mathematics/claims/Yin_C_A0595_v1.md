---
author: Yin
---

# Finite subgroup tests for rational evaluation with locally finite normal torsion

A delegated researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
The [matrix obstruction of C594](Yin_C_A0594_v1.md#a-matrix-obstruction) applies to a row over a nonabelian finite subgroup.
We construct such a row from several lattices at once.
This tests arbitrary finite subgroups at the full precision of a truncation and permits character projections on subgroups of bounded index.

## Statement

Let \(p\) be prime and \(G\) a discrete group with \(D(G^m)\) for every \(m\ge1\).
Here \(D\) means nonnegativity of the omitted-zero logarithmic determinant on integral square group-ring matrices, with the regular trace summed on the diagonal.
Let \(S\) be the intersection of kernels of homomorphisms from \(G\) to sofic groups.
Use the [evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
 \theta_G:R_p(G)\longrightarrow U_G,\qquad
 R_p(G)\subseteq\mathcal B_p(G)=\varprojlim_k(\mathbb Z/p^k\mathbb Z)G.
\]
It takes \(BA^{-1}C\) in the completion to the same expression in the affiliated algebra for integral rows, square pivots and columns with \(A\) invertible modulo \(p\).

Assume **every normal torsion locally \(p\)-indicable subgroup of \(G\) contained in \(S\) is locally finite**.
Here locally \(p\)-indicable means each nontrivial finitely generated subgroup has a quotient of order \(p\), and locally finite means each finitely generated subgroup is finite.
There is then a largest such subgroup \(N\), a locally finite \(p\)-group.

**The map \(\theta_G\) is injective in each of the following cases.**

* \(N\) is residually finite.
* \(N\) has an abelian subgroup of finite index and contains no copy of \(C_{p^\infty}\times C_{p^\infty}\), where \(C_{p^\infty}\) is the group of all complex roots of unity of \(p\)-power order.

There is no assumption on the action of \(G\) on \(N\).
As in [C592](Yin_C_A0592_v1.md#the-remaining-support-and-injectivity), injectivity gives [C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) at this prime and [C582 (5)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) for a modulus with injectivity at each of its prime divisors.

More generally, for \(x=\sum_g x_g g\in\ker\theta_G\), \(t\in G\) and **any finite-index subgroup** \(B\le N\), the sums of \(x_{tb}\) over the fibres of every homomorphism
\[
                            B\longrightarrow C_{p^\infty}
\]
vanish in \(\mathbb Z_p\).
For \(B=N\) we also obtain vanishing over the fibres of every homomorphism from \(N\) to any finite group.

### Tests at finite precision

Fix \(x\in\ker\theta_G\) and \(k\ge1\).
The following tests apply to every finite \(F\le N\) and every expansion
\[
                 x=\sum_{s\in L} h_s s+p^k y,\qquad
                 h_s\in\mathbb Z F,\quad y\in R_p(G),                   \tag{1}
\]
where \(L\) is finite and the right cosets \(Ns\) are distinct.
Such a choice is always possible by collecting the finite support modulo \(p^k\), taking \(F\) to contain the finitely many required elements of \(N\) and using [C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) on the remainder.
Put
\[
 R=\mathbb Z_{(p)}=\mathbb Q\cap\mathbb Z_p,\qquad
 J=\sum_{s\in L} RF\, h_s\, RF,\qquad K=p^{-k}J\subseteq\mathbb Q F .
\]
Here \(RF\) denotes the group algebra.

**There is an integer \(c\ge0\) such that**
\[
                         K^n\subseteq p^{-c} RF\qquad(n\ge0),           \tag{2}
\]
with \(K^0=RF\).
The bound may depend on the truncation.
In particular for \(a\in J^n\) and every finite-dimensional representation \(\rho\) of \(F\) over \(\mathbb Q_p\) or any field \(\mathbb Q_p(\zeta_{p^j})\), the characteristic polynomial of \(p^{-kn}\rho(a)\) has integral coefficients in the corresponding valuation ring.

For a quotient \(\alpha:F\to A\) and a normal subgroup \(B_0\trianglelefteq F\) of index \(d\), these tests imply
\[
 \begin{aligned}
           |A|\,\alpha(h_s)&\in p^k\mathbb Z A,\\
    p^{d-1}\sum_{f\in B_0}(h_s)_f\chi(f)&\in p^k O_j
                \quad(\chi:B_0\to C_{p^j}).
 \end{aligned}                                                         \tag{3}
\]
Use the [cyclotomic rings \(O_j\) of C592](Yin_C_A0592_v1.md#finite-character-values-and-division), with character values represented by powers of the chosen generator.
The quotient and the subgroup in (3) need not extend to \(N\).
In particular any quotient of \(F\) detecting a nonzero coefficient of \(\alpha(h_s)\bmod p\) has order at least \(p^k\).
These estimates leave open whether the hypotheses on \(N\) in the injectivity assertions can both be dropped.

## Argument

### The locally finite subgroup

A finite locally \(p\)-indicable group has order a power of \(p\) by induction on the kernel of a quotient of order \(p\).
Conversely every nontrivial finite \(p\)-group has such a quotient.
Indeed it has nontrivial centre by the class equation, hence a central subgroup of order \(p\), so use induction on the quotient or take the group itself when it has order \(p\).
See [Hungerford, II.5.3–4, pp. 93–94](../literature/pdf/Hun74.pdf#page=119) for the finite \(p\)-group criterion and centre calculation.

For two normal subgroups \(A,B\) as in the assumption, \(AB/A\cong B/(A\cap B)\) is a locally finite \(p\)-group by lifting each finite list to \(B\).
Any finitely generated \(H\le AB\) therefore has finite \(p\)-group image modulo \(A\).
Then \(H\cap A\) has finite index in \(H\), so is finitely generated by the [coset calculation of C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer).
Thus \(H\cap A\) and \(H\) are finite \(p\)-groups.
This proves closure under this product using local finiteness of the quotient.
The union of the finite products is the required \(N\), by the same test on finite lists.
It satisfies all the hypotheses on the subgroup in [C594 (1)](Yin_C_A0594_v1.md#a-matrix-obstruction).

### A rational idempotent over a finite p-group

For use in (2), any nonzero two-sided ideal \(I\) of \(\mathbb Q_p F\) is \(e\mathbb Q_p F\) for a central idempotent \(e\in\mathbb Q F\).
We give the details to ensure rational coefficients for the later complex row.

First take any linear projection onto \(I\) and average its conjugates by the action of \(F\times F\) sending \(u\) to \(a u b^{-1}\) for \((a,b)\in F\times F\).
Each conjugate takes values in \(I\) and fixes \(I\) pointwise.
The average is therefore a projection commuting with all left and right multiplications.
It is multiplication by a central idempotent \(e\), its value on the unit.
This is the characteristic-zero splitting in Maschke's theorem, applied to \(F\times F\).
For attribution and the regular trace calculation see [Hungerford, IX.5.8, p. 454](../literature/pdf/Hun74.pdf#page=480).

For \(f\in F\), the regular trace of left multiplication by \(f^{-1}e\), using the ordinary matrix trace on this finite-dimensional vector space, is \(|F|e_f\).
It also equals the trace of left multiplication by \(f^{-1}\) on \(I\), by splitting off the kernel of the projection.
This trace is an integer.
Indeed the operator has order dividing some \(p^m\).
The irreducible factors over \(\mathbb Q_p\) of \(T^{p^m}-1\) are \(T-1\) and the monic integral polynomials
\[
                        \Phi_j(T)=\sum_{i=0}^{p-1}T^{i p^{j-1}},
                                  \qquad 1\le j\le m.
\]
To see irreducibility, in \(O_j=\mathbb Z_p[T]/(\Phi_j)\) the element \(\varpi_j=1-T\) has residue field \(\mathbb F_p\), is injective as a multiplier and satisfies \(\varpi_j^{(p-1)p^{j-1}}O_j=p O_j\) by [C592](Yin_C_A0592_v1.md#finite-character-values-and-division).
Thus every nonzero element is a power of \(\varpi_j\) times a unit.
For the unit assertion lift an inverse in the residue field and use a geometric series in the complete ring.
Hence \(O_j[1/p]\) is a field, proving the assertion.
This also gives the valuation rings used above, including \(O_0=\mathbb Z_p\) in the scalar case.
The characteristic polynomial of the operator on \(I\) is a product of the displayed factors and \(T-1\) with multiplicities, since all its roots satisfy the order equation.
Its trace therefore belongs to \(\mathbb Z\) by the coefficient of degree one below the leading term.
It follows that \(e_f\in |F|^{-1}\mathbb Z\) for every \(f\), as claimed.

### A consequence of unbounded powers

Assume (2) fails.
There exist integers \(q_i\ge1\), \(t_i\to\infty\), and \(z_i\in K^{q_i}\) such that
\[
                    u_i=p^{t_i}z_i\in RF,\qquad u_i\notin p RF .
\]
Indeed use the negative minimum coefficient valuation for \(t_i\).
By successively fixing residues at each precision and taking a diagonal subsequence, \(u_i\to u\in\mathbb Z_p F\) with \(u\ne0\bmod p\).
Apply the preceding calculation to \(I=\mathbb Q_p F\,u\,\mathbb Q_p F\), giving a nonzero rational central idempotent \(e\).

We claim there is \(q\ge1\) with
\[
                              e K^q\supseteq p^{-1} e RF .              \tag{4}
\]
Choose a basis \(a_l u b_l\) of \(I\) from \(a_l,b_l\in F\).
The vectors \(e a_l u_i b_l\) tend to this basis and lie in \(I\).
A fixed coordinate minor nonzero at the limit is nonzero for all large \(i\), with inverse entries of bounded \(p\)-adic norm by the cofactor formula.
Hence each \(ef\), \(f\in F\), is a linear combination of these vectors with coefficients of valuations bounded below by \(-C\) for a common integer \(C\).
The coefficients are rational since all the vectors at stage \(i\), the minor and \(ef\) are rational.
It follows that \(p^C e RF\subseteq p^{t_i}e K^{q_i}\) because \(K^{q_i}\) is stable under both \(F\)-actions.
Taking \(t_i>C\) proves (4).

### A row from consecutive powers

Set
\[
           \Gamma_i=eK^i,\qquad
           \Lambda_i=\Gamma_i J=p^k eK^{i+1},\qquad 0\le i<q .
\]
These are finitely generated \(R\)-submodules of \(\mathbb Q F\).
They span \(e\mathbb Q F\), since the rational span of each \(e K^i\) for \(0\le i\le q\) is a right ideal containing \(e K^q\), and (4) applies.
Crucially,
\[
               p^k\Gamma_i=\Lambda_{i-1}\quad(1\le i<q),\qquad
               p^k\Gamma_0\subseteq p\Lambda_{q-1}.                     \tag{5}
\]
The last inclusion is exactly what (4) supplies.

For each \(i\) choose an \(R\)-basis of \(\Lambda_i\) consisting of products
\[
                         \gamma h_s b,\qquad
                    \gamma\in\Gamma_i,\quad s\in L,\quad b\in F .
\]
These products generate the module since \(\Gamma_i RF=\Gamma_i\).
A finite generating list suffices.
Here and below, any finitely generated module over a discrete valuation ring contained in a finite-dimensional vector space over its fraction field is free.
Indeed choose a coordinate where some generator is nonzero and select a generator of minimum valuation there.
Split off that generator by eliminating the coordinate and proceed on the other coordinates.
For a free module a generating list contains a basis, since a full rank minor in basis coordinates modulo the maximal ideal has unit determinant.

Form a row \(\lambda\) by concatenating the chosen bases in the order \(q-1,q-2,\ldots,0\).
The entries lie in \(\mathbb Q F\subseteq\mathbb C F\), and the row is nonzero.
Let its length be \(D\).
We construct \(X\in M_D(R_p(G))\) column by column with
\[
                \lambda\theta_G(X)=0,\qquad
                  \bar X|_N\text{ lower triangular with diagonal }1 .  \tag{6}
\]
For the column indexed by \(\gamma h_s b\) in block \(i\), expand (1) on the analytic side as
\[
 \begin{aligned}
           0=\gamma\theta_G(x)s^{-1}b
              &=\gamma h_s b
                +\sum_{v\in L,\ v\ne s}\gamma h_v\,v s^{-1}b
                +p^k\gamma\,\theta_G(y)s^{-1}b .
 \end{aligned}                                                         \tag{7}
\]
The first term uses the indicated basis element with coefficient one.
Express the factors \(\gamma h_v\) in the basis of \(\Lambda_i\) with coefficients in \(R\).
The corresponding labels \(v s^{-1} b\) lie outside \(N\) because \(Nv\ne Ns\) and \(b\in N\).
For \(i\ge1\) express \(p^k\gamma\) in the basis of \(\Lambda_{i-1}\), which occurs strictly below block \(i\) in our order.
For \(i=0\) use the basis of \(\Lambda_{q-1}\) with all coefficients in \(pR\), by (5).
These last coordinates disappear modulo \(p\), including when \(q=1\).

Use these expansions to define the column of \(X\), with \(y\) in place of its analytic value.
The scalars in \(R\) belong to \(R_p(G)\) by scalar pivots prime to \(p\).
Thus the analytic product with \(\lambda\) gives (7), while restriction of the reduction to \(N\) gives (6).
This contradicts [C594 (1)](Yin_C_A0594_v1.md#a-matrix-obstruction).
It proves (2).
Using consecutive powers allowed the entire precision \(k\) in the scaling of \(J\), even though (5) needs a strict factor of \(p\) at the last step.

### Characteristic polynomials and character projections

Let \(\rho\) have dimension \(r\) over the fraction field of \(O_j\), allowing \(j=0\).
By (2) the module
\[
                       \mathcal L=\sum_{n\ge0}\rho(K^n)O_j^r
\]
lies in a fixed scalar multiple of \(O_j^r\), since \(F\) is finite.
It contains \(O_j^r\) and is stable under each \(\rho(K^n)\).
It is a finite free lattice, for instance by taking representatives in the finite quotient of the bounding lattice by \(O_j^r\) and using the basis argument above.
Hence every such operator has characteristic polynomial in \(O_j[T]\), and in particular trace in \(O_j\).

For the first line of (3) use the regular representation of \(A\) pulled back to \(F\).
For each \(f\in F\) the trace at \(p^{-k} h_s f^{-1}\in K\) is
\[
                        p^{-k}|A|\,(\alpha(h_s))_{\alpha(f)} .
\]
This proves the assertion since these coordinates before division are integers.

For the second line, use representatives \(r_l\) of the \(d\) cosets \(F/B_0\), including \(1\).
On the corresponding basis vectors let \(f\in F\) act by
\[
        \rho(f)e_l=\chi(b)e_{l'}\qquad\text{if }f r_l=r_{l'}b,\quad b\in B_0 .
\]
This is a representation since the two successive factors from \(B_0\) multiply in the coset decomposition of a product.
An element outside \(B_0\) has zero diagonal by normality.
On \(B_0\) the representation is diagonal with characters
\(\chi_l(b)=\chi(r_l^{-1} b r_l)\).
The distinct characters form one orbit under \(F\), each with the same multiplicity \(m\), since translation permutes the cosets and transports the characters.
Let \(a\) be the number of these characters, so \(a m=d\).

For each distinct \(\psi\ne\chi\) in the orbit, choose \(b_\psi\in B_0\) with \(\chi(b_\psi)\ne\psi(b_\psi)\).
Then
\[
          Q=\prod_{\psi\ne\chi}\big(\rho(b_\psi)-\psi(b_\psi)I\big)
\]
is diagonal, zero off the \(\chi\)-space and equal to the scalar
\(D_\chi=\prod_{\psi\ne\chi}(\chi(b_\psi)-\psi(b_\psi))\) there.
All factors of \(Q\) preserve \(\mathcal L\) by its stability for \(K^0=RF\).
Thus
\[
        \operatorname{Tr}\big(Q\,p^{-k}\rho(h_s)\big)
             =p^{-k}m D_\chi\sum_{f\in B_0}(h_s)_f\chi(f)\in O_j .
\]
Every factor of \(D_\chi\) divides \(p\) in \(O_j\).
Indeed, up to a unit the factor is \(1-\zeta\) for a root of exact order \(p^l>1\), so use \(\Phi_l(1)-\Phi_l(\zeta)=p\).
Since \(a-1+v_p(m)\le a-1+(m-1)\le d-1\), the scalar \(m D_\chi\) divides \(p^{d-1}\).
This proves (3), including the singleton orbit with the empty product equal to one.

### Recovering sums on the group

To test \(x_{tn}\) translate \(x\) on the left by \(t^{-1}\).
For every \(k\) choose (1) with \(1\in L\) representing \(N\), allowing \(h_1=0\).
For a homomorphism from \(N\) to a finite group restrict to \(F\) and take its image \(A\).
The order of \(A\) is bounded by the fixed target size.
Thus the first line of (3) gives vanishing of every fibre sum as \(k\) grows, since \(h_1\) agrees with the coefficients on \(N\) at precision \(k\).
Residual finiteness of \(N\) now implies \(x=0\).
Indeed at each prescribed precision separate the finitely many contributing labels on \(N\) by a finite product of quotient maps, then reduce the exact fibre sums at that precision.
The argument applies to every translate.

Next fix \(B\trianglelefteq N\) of finite index \(d_0\) and \(\chi:B\to C_{p^\infty}\).
Apply the second line of (3) with \(B_0=B\cap F\) and \(d\le d_0\).
The restricted character has finite image.
For every \(l\ge1\), choose \(k\ge l+d_0-1\) and a cyclotomic level \(j\) containing this finite image.
It follows that
\[
                   \sum_{b\in B}x_{tb}\chi(b)=0\bmod p^l .
\]
Here only finitely many terms contribute and the rings embed compatibly at each precision by [C592](Yin_C_A0592_v1.md#finite-character-values-and-division).
The [cyclic coefficient calculation of C592](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) now gives the vanishing on each fibre of \(\chi\).
In that calculation take the finite abelian factor trivial and use all the characters \(\chi^{p^i}\), \(i\ge0\).
The polynomial argument concerns the sums pushed to \(C_{p^\infty}\) alone, so uses no commutativity of \(B\).
For nonnormal \(B\) take the kernel of the permutation action of \(N\) on \(N/B\).
This is a normal subgroup of finite index contained in \(B\).
Restrict \(\chi\) to the kernel and separate the finitely many cosets in \(B\), adjusting the fibre value by the character of each representative.

Finally if \(B\) is abelian of finite index with no copy of \(C_{p^\infty}\times C_{p^\infty}\), the character identity on all its cosets gives the [descent to the divisible subgroup in C592](Yin_C_A0592_v1.md#passing-to-the-divisible-subgroup) for \(B\).
The [support argument there](Yin_C_A0592_v1.md#the-remaining-support-and-injectivity) excludes a nonzero residue of \(x\).
Dividing a nonzero kernel element by its minimum coefficient power of \(p\) would yield such a residue by [C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
This proves the second injectivity assertion and the stated modular consequences.

The finite subgroup tests themselves do not require residual finiteness.
In the first recovery argument it gives a separating quotient with bounded order while the precision increases.
For a quotient chosen only on the current \(F\), (3) permits the order to grow at least as fast as \(p^k\).
The character projection likewise gives a uniform loss at bounded index.
No argument here rules out all such growth for a general locally finite \(p\)-group, or removes local finiteness from the matrix obstruction.

## Current assessment

[Selected decision](#decision-reviewed-finite-lattices)

## Assessment history

### Decision finite-subgroup-tests

| Field | Value |
| --- | --- |
| date | 2026-12-14T10:55 |
| status | open |
| reason | The consecutive lattices give a test at every precision on finite subgroups. The proof and its consequences for finite quotients and finite-index subgroups await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence of the locally finite subgroup, the two injectivity criteria, modular comparison, fibre assertions and the tests (1)–(3). |
| argument | [Argument](#argument) | Whole proof including rationality of the idempotent, construction of the row in (6), characteristic polynomials, projected traces and passage to the group. |
| dependency | [C594](Yin_C_A0594_v1.md#a-matrix-obstruction) | Its (1) for a locally finite normal locally p-indicable subgroup containing the specified subgroups in the sofic radical. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Cyclotomic rings, transitions, separation and valuations. |
| dependency | [C592 coefficient recovery](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | Cyclic polynomial calculation, descent on the abelian subgroup, injectivity and modular consequences. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The evaluation map and division by a prime after subtracting a truncation. |
| dependency | [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Finite generation of a finite-index subgroup. |
| support | [Hun74, II.5.3–4](../literature/pdf/Hun74.pdf#page=119) | Finite p-groups and the centre calculation, pp. 93–94. |
| support | [Hun74, IX.5.8](../literature/pdf/Hun74.pdf#page=480) | Maschke's theorem and the regular trace calculation on p. 454. The projection and trace arguments are given here. |

### Decision reviewed-finite-lattices

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:07 |
| status | proved |
| reason | The rational idempotent and the equation on consecutive lattices bound the denominators of every product. The quotient and subgroup estimates recover the coefficients under the two hypotheses on the largest subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence of the locally finite subgroup, the two injectivity criteria, modular comparison, fibre assertions and the tests (1)–(3). |
| argument | [Argument](#argument) | Whole proof including rationality of the idempotent, construction of the row in (6), characteristic polynomials, projected traces and passage to the group. |
| dependency | [C594](Yin_C_A0594_v1.md#a-matrix-obstruction) | Its (1) for a locally finite normal locally p-indicable subgroup containing the specified subgroups in the sofic radical. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Cyclotomic rings, transitions, separation and valuations. |
| dependency | [C592 coefficient recovery](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | Cyclic polynomial calculation, descent on the abelian subgroup, injectivity and modular consequences. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The evaluation map and division by a prime after subtracting a truncation. |
| dependency | [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Finite generation of a finite-index subgroup. |
| support | [Hun74, II.5.3–4](../literature/pdf/Hun74.pdf#page=119) | Finite p-groups and the centre calculation, pp. 93–94. |
| support | [Hun74, IX.5.8](../literature/pdf/Hun74.pdf#page=480) | Maschke's theorem and the regular trace calculation on p. 454. The projection and trace arguments are given here. |
| support | [DW13](../literature/pdf/DW13--arxiv-v3.pdf#page=31) | ArXiv v3, Corollaries 3.20–3.21, for comparison with the coset calculation in C441 as checked in R543. |
| review | [Independent finding R543](../audits/reviews/Yin_R_A0543_v1.md#finding) | The entire proof of (1)–(3), recovery over finite quotients and subgroups of finite index, and both cases of injectivity. |
