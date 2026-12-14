---
author: Yin
---

# Interpolation with an abelian normal subgroup and arbitrary conjugation

A delegated researcher for Yin developed this extension of [C592](Yin_C_A0592_v1.md#statement) on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
A finite subgroup used to test a character may have infinitely many conjugates.
We use its character on the left and replace the scalar character values by integral matrices with triangular reductions.
In the other coordinates, two finite averages allow the same row to annihilate the rational expressions and a suitable integral matrix.

## Statement

Let \(p\) be prime and \(G\) a discrete group with \(D(G^m)\) for every \(m\ge1\).
Use [the notation of C591 v2](Yin_C_A0591_v2.md#a-bound-for-one-group), including \(D\) for nonnegativity of the omitted-zero logarithmic determinant on integral square group-ring matrices, with the regular trace summed on the diagonal.
Let \(S\) be the intersection of kernels of homomorphisms from \(G\) to sofic groups.
Use [C587's evaluation](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
 \theta_G:R_p(G)\longrightarrow U_G,\qquad
 R_p(G)\subseteq\mathcal B_p(G)=\varprojlim_a(\mathbb Z/p^a\mathbb Z)G.
\]
It takes \(BA^{-1}C\) in the completion to the same expression in the affiliated algebra for integral rows, square pivots and columns with \(A\) invertible modulo \(p\).
A group is locally \(p\)-indicable when every nontrivial finitely generated subgroup has a quotient of order \(p\).

Assume **every normal torsion locally \(p\)-indicable subgroup of \(G\) contained in \(S\) is abelian**.
In particular they may all lie in the centre of \(S\).
There is then a largest such subgroup \(N\), which is an abelian \(p\)-group.
The conjugation action on \(N\) may have infinite orbits.

**If \(N\) contains no copy of \(C_{p^\infty}\times C_{p^\infty}\), then \(\theta_G\) is injective**, where \(C_{p^\infty}\) is the group of complex roots of unity of \(p\)-power order.
In particular the [bordered test of C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) holds at \(p\), and [C582 (5)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) holds when these hypotheses apply at every prime divisor of the modulus.

Even allowing the indicated direct product, [C592 (1)](Yin_C_A0592_v1.md#statement) and its two coset conclusions hold for this \(N\).
Specifically, for \(x=\sum_g x_g g\in\ker\theta_G\) and \(t\in G\), the sums of \(x_{tn}\) on every fibre of every homomorphism
\[
                        N\longrightarrow A\times C_{p^\infty}
\]
vanish in \(\mathbb Z_p\) for every finite abelian \(p\)-group \(A\).
For \(W\) equal to the finite residual or the largest divisible subgroup of \(N\), the sums on \(tW\) vanish on each fibre of every character \(W\to C_{p^\infty}\).
Each \(W\)-coset meeting the support of \(x\bmod p\) contains at least \(p+2\) elements of that support.

We also give the matrix obstruction (1) below for a more general locally finite normal subgroup.
The character argument leaves open general nonabelian normal torsion and the case of two independent Prüfer groups.
These implications concern a conditional determinant bound on direct powers and leave the general lower bounds of A0006 open.

## Argument

### A matrix obstruction

For this step take any normal subgroup \(N\le S\) of \(G\) which is locally finite and contains every normal torsion locally \(p\)-indicable subgroup of \(G\) in \(S\).
Here locally finite means that every finitely generated subgroup is finite.
Assume also that \(N\) is locally \(p\)-indicable.
A bar denotes reduction modulo \(p\), and restriction to \(N\) means retaining just the coefficients with labels in \(N\).

Let \(F\le N\) be finite, \(\lambda\in M_{1,d}(\mathbb C F)\) a nonzero row and \(X\in M_d(R_p(G))\).
We claim
\[
     \lambda\theta_G(X)=0
     \quad\Longrightarrow\quad
     \bar X|_N\text{ cannot be lower triangular with all diagonal entries }1.
                                                                       \tag{1}
\]
The diagonal condition is an equality in \(\mathbb F_p N\).
We do not assume that \(F\) is normal or that the entries of \(\lambda\) are central.

Suppose such \(X,\lambda\) exist.
Write \(B\) for the union of the supports of the entries of \(\bar X\), and list \(B\cap(S\setminus N)=\{g_1,\ldots,g_r\}\), allowing \(r=0\).
Use the [sofic projection construction of C591 v2](Yin_C_A0591_v2.md#intersecting-with-the-sofic-radical).
There is a homomorphism \(\pi:G\to J\) to a sofic group killing \(S\), together with a nonzero projection \(P\in\mathbb Q J\) with denominators prime to \(p\) such that \(P\pi(s)P=0\) for \(s\in B\setminus S\).
Indeed take the product of finitely many separating maps and then the finite cyclic wreath product of lamp order prime to \(p\) over their image.
Average the lamp at the identity and multiply by the complementary averages at the distinct images of \(B\setminus S\).
Choose an integer \(c\equiv1\bmod p\) clearing the denominators of \(P\), and set \(P_0=cP\).

Put \(L=G^{r+1}\times J\), with the copies of \(G\) numbered \(0,\ldots,r\).
Then \(D(L)\) holds by the [sofic product argument of C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
For \(U\subseteq\{1,\ldots,r\}\) embed \(G\) in \(L\) by
\[
             \iota_U(s)=s^{(0)}\prod_{i\in U}s^{(i)}\,\pi(s),
\]
using superscripts for the coordinates.
These embeddings preserve the two evaluations, by the induced maps on the completions and [affiliated inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
For a finite subgroup \(D\) let \(e_D\) be its averaging projection.
Set \(E=\prod_{i=1}^r e_F^{(i)}\).
For \(z\in F\) one has \(E\iota_U(z)=z^{(0)}E\), since \(\pi(z)=1\).
Thus \(\lambda^{(0)} E\) annihilates \(\theta_L(\iota_U(X))\) on the left by the assumed equation.

Consider
\[
     Y=\sum_U P_0\,\iota_U(X)\,P_0\prod_{i\notin U}(-g_i^{(i)})
              \quad\text{in } M_d(R_p(L)).
\]
Here and below complements of \(U\) are in \(\{1,\ldots,r\}\).
The outer factors \(P_0\) commute with \(\lambda^{(0)}E\), so
\[
                   \lambda^{(0)}E\,\theta_L(Y)=0 .
\]
In \(\bar Y\) each label \(s\notin S\) disappears by the projection.
For \(s\in S\) the contribution is
\[
                  \bar P\,(\bar X)_s\,s^{(0)}
                               \prod_{i=1}^r(s^{(i)}-g_i^{(i)}).
\]
This vanishes for \(s=g_i\).
The remaining labels belong to \(N\), hence \(\bar Y\) is lower triangular with every diagonal entry equal to
\[
                      \bar P\prod_{i=1}^r(1-g_i^{(i)}).                 \tag{2}
\]

### Changing differences and retaining an annihilating row

Let \(K_i\) be the normal closure in \(G\) of \(g_i\).
Since \(K_i\le S\) and \(g_i\notin N\), it cannot be torsion locally \(p\)-indicable.
For each \(K_i\) containing an element \(v_i\) of infinite order choose one and use the product over these coordinates
\[
                            h=\prod_i(1-v_i^{(i)}).
\]
It is a weak isomorphism of logarithmic determinant zero by [the circle integral and product calculation of C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates).

For each remaining \(i\) choose a nontrivial finitely generated \(B_i\le K_i\) with no quotient of order \(p\).
It is not contained in \(N\) by local \(p\)-indicability.
Choose finitely many generators including one outside \(N\) and let \(y_i\) be the column of the differences \(1-b\) of these generators.
By [C591 v2 (9)](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates), there is an integral matrix \(V_i\) over \(B_i\) with \(V_i y_i=y_i\) and all entries of \(\bar V_i\) in the augmentation ideal.
Take \(V,y\) to be the tensor products over these remaining coordinates, of size and length \(m\).
Thus \(y^*V^*=y^*\).
Empty products are one, also when \(m=1\) comes from an empty tensor product.

Form a matrix \(Z\) of \(m\)-by-\(m\) blocks \(Z_{uv}\) of size \(d\) over \(R_p(L)\) with the following properties.
Each \(\bar Z_{uv}\) is lower triangular with all diagonal entries equal to
\[
                          \bar P\,(\overline{V^*})_{uv}\bar h .          \tag{3}
\]
Moreover there are finite subgroups \(F_i\le N\), \(1\le i\le r\), such that
\[
             \lambda^{(0)} E'\theta_L(Z_{uv})=0\quad\text{for all }u,v,
                \qquad E'=\prod_{i=1}^r e_{F_i}^{(i)} .                \tag{4}
\]

To construct these blocks, in each coordinate expand the differences \(1-v_i\) and the entries of \(\overline{V_i^*}\) as sums of two-sided multiples of \(1-g_i\) in \(\mathbb F_pG\).
This is possible since the latter entries have augmentation zero over \(B_i\le K_i\), and every \(1-v\) with \(v\in K_i\) belongs to that ideal by [the product and conjugation identities of C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates).
Expand across the separate coordinates.
Each (3) is now a sum of scalar multiples of (2) with group elements on its left and right in coordinates \(1,\ldots,r\).
Use exactly these multiples of \(Y\), with integral lifts of scalar coefficients, to form \(Z_{uv}\).
This gives the required triangular reductions.

For each \(i\), choose \(F_i\le N\) containing \(F\) and every \(k_i F k_i^{-1}\) for the finitely many left multipliers \(k=\prod_i k_i^{(i)}\) used anywhere in these expansions.
Normality and local finiteness of \(N\) allow this choice.
Since \(k_i^{-1}F_i k_i\) contains \(F\), the averaging projections give \(E' k E=E' k\).
The row \(\lambda^{(0)}\) commutes entrywise with \(k,E,E'\).
Thus each multiple of \(Y\) satisfies (4), with the right multipliers unrestricted in those coordinates.

For each \(i\) used in \(V\), take a finite \(D_i\le N\) containing \(F_i\) and all \(b^{-1}F_i b\) for the chosen generators \(b\) of \(B_i\).
This uses normality and local finiteness again.
Then
\[
               e_{D_i}(1-b^{-1})e_{F_i}=e_{D_i}(1-b^{-1}),
\]
since \(b^{-1} e_{F_i}=e_{b^{-1} F_i b}\, b^{-1}\).
At least one such difference survives left averaging because \(b\notin N\) for one generator.
For the coordinates used in \(h\) put \(D_i=F_i\).
Define the row \(z=(\prod_{i=1}^r e_{D_i}^{(i)}) y^*\).
The independent coordinates and the preceding identities give
\[
                      z\ne0,\qquad z E'=z,\qquad z V^*=z .              \tag{5}
\]
The last equality just left multiplies \(y^* V^*=y^*\).
No averaging projection has been moved through \(V^*\).

### The triangular lift

Use the integral \(m\)-square matrix \(T=(cI_m-P_0 V^*)h\) and the \(md\)-square matrix
\[
                       W=(T_{uv} I_d+Z_{uv})_{u,v=1}^m .
\]
The nonzero row of \(m\) blocks \(z_u P_0 \lambda^{(0)}\) annihilates \(\theta_L(W)\).
For the \(Z\) terms this follows from \(z_u E'=z_u\) and (4).
For the \(T\) terms, \(z P_0(c I_m-P_0 V^*)=0\) by (5) and \(P_0^2=cP_0\), and \(\lambda^{(0)}\) uses only coordinate zero.
The row is nonzero since its three factors use disjoint coordinates.

On interchanging the two matrix indices simultaneously in rows and columns, \(\bar W\) becomes lower block triangular with all \(d\) diagonal blocks equal to \(\bar h I_m\), by (3) and \(\bar c=1\).
Lift the strictly lower blocks arbitrarily to integral matrices and use \(h I_m\) on the diagonal.
This is a weak isomorphism of logarithmic determinant zero by triangular elimination in the [logarithmic ring of HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), as in [C591 v2 (6)](Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction).
Indeed the inverse of \(h\) has integrable positive logarithm and the shears have determinant one.
Now [C591 v2 (3)](Yin_C_A0591_v2.md#a-bound-for-one-group) gives full rank of \(\theta_L(W)\), contradicting the nonzero annihilating row.
This includes \(r=0\), when \(E=E'=h=V=y=z=1\).
It proves (1).

### The abelian subgroup

Now assume the hypothesis in the statement on the normal torsion locally \(p\)-indicable subgroups of \(G\) in \(S\).
They have only elements of \(p\)-power order, since cyclic subgroups of any different prime order are excluded.
For any two such groups \(A,B\), the quotient \(AB/A\cong B/(A\cap B)\) is an abelian \(p\)-group because \(B\) is abelian.
It is locally \(p\)-indicable since any nontrivial finitely generated subgroup is a finite abelian \(p\)-group with a maximal proper subgroup of index \(p\).
The product \(AB\) is torsion by taking powers first in the quotient and then in \(A\).
It is locally \(p\)-indicable since a nontrivial finitely generated subgroup has nontrivial image in the quotient or lies in \(A\).
Thus \(AB\) belongs to the same class and is abelian by hypothesis.
The directed union of finite products is the required \(N\), since every finite list belongs to one such product.
This argument uses the abelian quotient explicitly, avoiding a general quotient closure assumption.
In particular \(N\) is locally finite, so (1) applies.

### Character values with the subgroup on the left

We prove [C592 (4)](Yin_C_A0592_v1.md#testing-one-character-at-a-time) for the present \(N\), without passing to any centralizer.
Let \(x\in\ker\theta_G\), \(t\in G\), \(\xi:N\to C_{p^\infty}\) a character and \(a\ge1\).
We must show
\[
                      \sum_{n\in N}x_{tn}\xi(n)=0\bmod p^a .           \tag{6}
\]
Use the [rings and compatible generators of C592](Yin_C_A0592_v1.md#finite-character-values-and-division).
At this precision only finitely many values occur, so they can be evaluated in \(O_j/p^a O_j\) for any sufficiently large \(j\).
Translate \(x\) on the left by \(t^{-1}\) and assume (6) fails for \(t=1\).

Write \(B_a\) for the support of \(x\bmod p^a\).
Take the finite subgroup \(F\le N\) generated by
\[
                     N\cap(B_a\cup\{1\})(B_a\cup\{1\})^{-1}.
\]
Thus two labels in \(B_a\cup\{1\}\) lie in the same \(N s\) exactly when they lie in the same \(F s\).
Write
\[
              x=\sum_{s\in B_0}\sum_{f\in F} a_{f,s} f s + p^a y,
                          \qquad y\in R_p(G),
\]
where \(B_0\) consists of representatives of the occupied \(F s\), using \(1\) for \(F\) itself, and \(a_{f,s}\) are integral lifts with zero for missing labels.
This is possible by [division in C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) after subtracting the finite lift.
In particular the representatives are distinct modulo \(N\).
We keep the elements of \(F\) on the left in each term.

Let \(\chi=\xi|_F\) have image of order \(p^j\).
For \(j\ge1\) put
\[
   \Phi(T)=\sum_{i=0}^{p-1} T^{i p^{j-1}},\quad
   \mathcal O=\mathbb Z[T]/(\Phi(T)),\quad
   \varpi=1-T,\quad d=(p-1)p^{j-1}.
\]
For \(j=0\) use \(\mathcal O=\mathbb Z,\ \varpi=p,\ d=1\).
The ring embeds in \(O_j\) by the monic free bases.
Write \([\,\chi(f)\,]\in\mathcal O\) for the corresponding power of \(T\), or \(1\) in the trivial case.
Use \(\sigma:\mathcal O\to\mathbb C\) given by the chosen complex generator, or the scalar inclusion.
Then \(\sigma(\varpi)\ne0\).

Set \(u_s=\sum_{f\in F}a_{f,s}[\,\chi(f)\,]\).
By the failure of (6), \(u_1\) is nonzero modulo \(p^a O_j\).
Let \(b\) be the largest integer with all \(u_s\) in \(\varpi^b O_j\), so \(0\le b<ad\) since \(p^a O_j=\varpi^{ad}O_j\) by [C592](Yin_C_A0592_v1.md#finite-character-values-and-division).
There are \(v_s,v_*\in\mathcal O\) with
\[
                       u_s=\varpi^b v_s,\qquad p^a=\varpi^b v_*.
\]
Indeed an integer polynomial divisible by \(\varpi\) in \(O_j\) takes a value divisible by \(p\) at one.
Subtract the constant value there and use \(p=\Phi(1)-\Phi(T)\) in \(\mathcal O\) to divide by \(1-T\) in \(\mathcal O\) itself.
Iterate using injectivity of multiplication by \(\varpi\) in \(O_j\).
For \(j=0\) use ordinary integer division.
Thus at least one \(v_s\) is nonzero modulo \(\varpi\), while \(v_*\) is zero modulo \(\varpi\).

### Replacing the character by integral matrices

For \(v\in\mathcal O\), let \(R(v)\in M_d(\mathbb Z)\) represent multiplication by \(v\) on the ordered basis \(1,\varpi,\ldots,\varpi^{d-1}\), using columns of coefficients.
This is an integral basis by the triangular change from the powers of \(T\) for \(j\ge1\).
Modulo \(p\) the ring is \(\mathbb F_p[\varpi]/(\varpi^d)\) by the defining relation, also with \(d=1\) in the trivial case.
Thus \(\overline{R(v)}\) is lower triangular with every diagonal entry equal to the residue of \(v\) modulo \(\varpi\).
For the complex row
\[
                  l=(1,\sigma(\varpi),\ldots,\sigma(\varpi)^{d-1})
\]
we have \(lR(v)=\sigma(v)l\) by evaluation on that basis.

Put
\[
 e_\chi=|F|^{-1}\sum_{f\in F}\chi(f)^{-1}f,\qquad
 \lambda=e_\chi l,\qquad
 X=\sum_{s\in B_0}R(v_s)s+R(v_*)y\in M_d(R_p(G)).
\]
The row \(\lambda\) is nonzero with entries in \(\mathbb C F\).
Since \(e_\chi f=\chi(f)e_\chi\) for \(f\in F\), the expansion of \(x\) gives
\[
                    \sigma(\varpi)^b\lambda\theta_G(X)
                               =\lambda\theta_G(x)=0 .
\]
On the right the scalar operator acts on each entry of the row by right multiplication.
No commutation of \(e_\chi\) with \(s\) or with \(\theta_G(y)\) is required.

The matrix \(\bar X\) is lower triangular with every diagonal entry equal to \(\sum_s c_s s\), where \(c_s\) is the residue of \(v_s\) modulo \(\varpi\).
The term \(R(v_*)y\) has zero diagonal after reduction.
Choose \(s_0\) with \(c_{s_0}\ne0\).
Right multiply \(X\) by \(s_0^{-1}\) and scale by an integer lifting \(c_{s_0}^{-1}\).
The left annihilating row is unchanged.
On restricting the new reduction to \(N\) only the distinguished diagonal label survives, since the representatives are distinct modulo \(N\).
This contradicts (1) and proves (6).

Apply [the character fibre calculation of C592](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) and [its passage to the divisible subgroup](Yin_C_A0592_v1.md#passing-to-the-divisible-subgroup) to (6).
Those steps use only the abelian \(p\)-group, vanishing on all its cosets at each precision and finite support at each precision.
The [support and injectivity argument](Yin_C_A0592_v1.md#the-remaining-support-and-injectivity) therefore gives all the assertions, including the comparison for an allowed modulus.
The finite-conjugacy assumption of C592 was used there to obtain the character identity, which (6) supplies here.

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-action)

## Assessment history

### Decision abelian-normal-subgroup

| Field | Value |
| --- | --- |
| date | 2026-12-14T10:45 |
| status | open |
| reason | The annihilating row and triangular reduction allow arbitrary conjugation on the abelian normal subgroup. The matrix obstruction, character identity and consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity under the abelian hypothesis and exclusion of a Prüfer square, the modular comparison, the fibre and support conclusions, and (1) with its stated locally finite hypotheses. |
| argument | [Argument](#argument) | Whole proof including the two finite averages, matrix orientation, characteristic-zero lift, existence of the abelian subgroup and character division. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Finite cyclotomic bases, changes of level and powers of the uniformizer. |
| dependency | [C592 character sums](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | The deductions from its (4) through the finite residual, the divisible subgroup, the support bound, injectivity and modular comparison. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | The weak isomorphism comparison (3), the infinite-order differences, the augmentation calculation (9) and the sofic projection. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, normalization and division by powers of a prime. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings under group inclusions and preservation of ranks and logarithms. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | The determinant bound on a product with a sofic group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for the lower block triangular lift. |

### Decision reviewed-arbitrary-action

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:07 |
| status | proved |
| reason | The two averages preserve the row obstruction without requiring the finite subgroup to be normal. Applying it on the divided character component removes the finite conjugacy hypothesis for the abelian conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity under the abelian hypothesis and exclusion of a Prüfer square, the modular comparison, the fibre and support conclusions, and (1) with its stated locally finite hypotheses. |
| argument | [Argument](#argument) | Whole proof including the two finite averages, matrix orientation, characteristic-zero lift, existence of the abelian subgroup and character division. |
| dependency | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Finite cyclotomic bases, changes of level and powers of the uniformizer. |
| dependency | [C592 character sums](Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | The deductions from its (4) through the finite residual, the divisible subgroup, the support bound, injectivity and modular comparison. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | The weak isomorphism comparison (3), the infinite-order differences, the augmentation calculation (9) and the sofic projection. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, normalization and division by powers of a prime. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings under group inclusions and preservation of ranks and logarithms. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | The determinant bound on a product with a sofic group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for the lower block triangular lift. |
| review | [Independent finding R542](../audits/reviews/Yin_R_A0542_v1.md#finding) | The full statement and proof, including (1) for the indicated locally finite subgroup, the hypotheses of the character argument and the support conclusions. |
