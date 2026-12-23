---
author: Yin
---
# Simultaneous sign equations over the ring of integers of a number field

The divisibility in [C1377](Yin_C_A1377_v1.md#decision-initial) gives solutions to sign equations at each place above two.
We construct a single solution with coefficients in the ring of integers of the original number field.
When the group is infinite, one can prescribe all values except the fixed value at the identity on a set whose finitely many right translates cover the group.
In the half-rank case we also give the sharp lower bound for the norm of the odd part of any square-summable solution.

A delegated researcher for Yin developed this project deduction on 23 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#route).

## Statement

### A common integral solution

Let \(H\) be a countable discrete group without elements of order two, let \(\chi:H\rightarrow\{1,-1\}\) be a character and let \(K\) be a number field with ring of integers \(\mathcal O\).
Write \(b^\chi_g=\chi(g)b_g\) and \(\tau(b)=b_1\) for the sign twist and the identity coefficient.
Use convolution, allowing one arbitrary function on \(H\) in a product of finitely many factors when all other factors have finite support.
Each output coefficient then uses only finitely many terms.

For any families \(x_i,y_j\in K[H]\) satisfying \(y_j^\chi x_i=0\) for every \(i,j\), put
\[
 \begin{split}
 U&=\{b\in K[H]: y_j^\chi b=0\text{ for every }j\},\\
 M&=\{W\in U: W^\chi b=0\text{ for every }b\in U\}.
 \end{split}
\]
There is one \(f:H\rightarrow\mathcal O\) satisfying
\[
       f_1=0,\qquad \tau(fW)=W_1/2\quad(W\in M).                   \tag{1}
\]
In particular
\[
                     y_j f x_i=y_j x_i/2\quad(i,j\text{ arbitrary}). \tag{2}
\]
Thus \(c=1-2f\), with \(1\) the identity point mass, satisfies \(c_1=1\) and \(y_j c x_i=0\).
For every finite \(F\subset H\) the matrix \((c_{s t^{-1}})_{s,t\in F}\) is nonsingular over \(K\).

### Prescribed coefficients

Let \(1\in E\subseteq H\), let \(a:E^{-1}\rightarrow\mathcal O\) satisfy \(a_1=0\), and let \(0\ne d\in\mathcal O\).
We seek (1) with
\[
                f|_{E^{-1}}=a,\qquad f(H)\subseteq d^{-1}\mathcal O .
                                                                    \tag{3}
\]
For finite \(E\) the exact criterion is
\[
 W\in M,\quad W_g\in\mathcal O\ (g\notin E)
 \quad\Longrightarrow\quad
 d\left(W_1/2-\sum_{g\in E} a_{g^{-1}}W_g\right)\in\mathcal O .      \tag{4}
\]
Some such denominator \(d\) exists precisely when
\[
                 W_1/2=\sum_{g\in E}a_{g^{-1}} W_g
                  \qquad(W\in M\cap K[E]),                         \tag{5}
\]
where \(K[E]\) denotes the space of finite sums supported in \(E\).

The following choice permits infinite \(E\).
Fix a nonzero \(y_j\), write \(z=y_j^\chi\), \(D=\operatorname{supp}z\), and take a finite \(B\subset H\) containing \(1\).
Assume left multiplication by \(z\) is injective on \(K[B]\).
Choose \(\Gamma\subseteq H\) containing \(1\) with the sets \(D B h\), \(h\in\Gamma\), pairwise disjoint and put
\[
                         E=\bigcup_{h\in\Gamma} B h .
\]
Then (4) is again exact.
A denominator valid for **every** \(a\) as above is any nonzero minor of size \(|B|\) of the matrix
\[
     K[B]\longrightarrow K[DB],\qquad b\longmapsto q z b,
     \qquad 0\ne q\in\mathcal O,\quad q z\in\mathcal O[H].           \tag{6}
\]
One can take \(d=1\) if, at every nonzero prime of \(\mathcal O\), scaling \(z\) locally to minimum coefficient valuation zero and reducing gives an injective map on the same columns over the residue field.
This holds whenever \(B\) lies in an infinite cyclic subgroup, and also for \(B=\{1\}\).

For a maximal choice of \(\Gamma\) we have
\[
                       H=E^{-1}(DB)^{-1}DB .                        \tag{7}
\]
In particular one can prescribe zero throughout a set whose finitely many right translates cover the group.

If \(H\) is infinite, one can choose a **single** set \(E\) with \(1\in E\) and \(H=E^{-1}D^{-1}D\) on which the following holds.
For every finite \(B\) containing \(1\) and satisfying the condition on normalized reductions, \(E\) contains a right translate of \(B\).
Every assignment \(a\) on \(E^{-1}\) as in (3) is possible with \(d=1\).
In particular one integral solution can vanish on a left translate of every finite subset of every infinite cyclic subgroup.

### The half-rank application

Take \(x\) of least support size \(m\) among nonzero elements with a nonzero right annihilator in the complex group ring of a torsion-free amenable group.
Normalize \(x_1=1\), let \(H=\langle\operatorname{supp}x\rangle\) and suppose \((x^\chi)^* x=0\) for a sign character of \(H\).
Use the number field \(K\subset\mathbb C\) of [C1377](Yin_C_A1377_v1.md#the-half-rank-case), containing the coefficients of \(x\) and stable under conjugation.
Let \(\pi\) be the orthogonal projection onto \(A=\overline{x\mathbb C[H]}\) in \(\ell^2(H)\), using left convolution.
For the single pair \(x_i=x,\ y_j=x^*\), the spaces above are
\[
       U=A\cap K[H],\qquad
       M=\{W\in K[H]:\pi W\pi=W\}.                                 \tag{8}
\]
Every solution of (1) satisfies
\[
             b^* f a'= b^*a'/2\qquad(a',b\in A\cap\mathbb C[H]).     \tag{9}
\]
The interpolation result (6) applies to every \(B\) containing \(1\) with \(|B|<m\).
The cyclic case permits arbitrarily large finite \(B\) with \(d=1\).

Write \(u=2\pi-1\) and identify a bounded convolution operator with its column at \(1\) when taking vector norms.
For any complex \(f\in\ell^2(H)\) with \(f_1=0\) and \(x^* f x=x^*x/2\), the odd part \(f_-=(f-f^\chi)/2\) satisfies
\[
                   \tau(u f_-)=1/2,\qquad \|f_-\|_2\ge 1/2 .         \tag{10}
\]
Here the first product is the bounded operator \(u\) applied to a vector.
Equality in the norm bound holds exactly when \(f_-=u/2\), and \(f=u/2\) is a solution.
In particular an even solution with zero identity coefficient cannot be square-summable.
For any infinite-support solution with the denominator bound in (3), some embedding \(\sigma:K\rightarrow\mathbb C\) has \(|\sigma(d f_g)|\ge1\) for infinitely many \(g\).

## Argument

### Divisibility for the whole space

We use the ring of integers facts in [C472](Yin_C_A0472_v1.md#the-affine-chart-and-the-denominator-ideal).
The Stacks Project, [Tag 032L](https://stacks.math.columbia.edu/tag/032L), applies to the finite separable extension \(K/\mathbb Q\) over the Noetherian normal domain \(\mathbb Z\).
Hence \(\mathcal O\) is finite over \(\mathbb Z\), Noetherian and normal.
Every nonzero prime contains a nonzero rational integer by a minimal polynomial and has finite residue field.
The local rings at these primes are discrete valuation rings by [Tag 034X](https://stacks.math.columbia.edu/tag/034X).
We accept both cited lemmas here after checking their statements and hypotheses against this application, without a new review of their proofs.
We may test membership in a fractional ideal at these rings, since for a failed membership the ideal of multipliers giving membership is proper and lies in a maximal ideal.

For \(W\in M\) we have \(W^\chi W=0\), since \(W\in U\).
We claim
\[
                    W_1/2\in\sum_{g\ne1}\mathcal O W_g .             \tag{11}
\]
If \(W\ne0\), the minimum coefficient valuation at each nonzero prime occurs away from \(1\).
Otherwise local scaling and reduction would give a nonzero scalar whose square is zero.
At primes over two, [C1377, (1)](Yin_C_A1377_v1.md#divisibility-at-two) gives the bound on \(W_1/2\) by this minimum, including the full valuation of two.
Its determinant argument applies directly in the local ring, using characteristic zero, discrete valuation, residue characteristic two and the absence of involutions.
At every other prime two is a unit.
This proves (11), including the trivial case \(W=0\).

The space \(U\) is a right ideal containing all \(x_i\).
If every \(y_j\) is zero, \(U=K[H]\) and \(M=0\), so any integral function vanishing at \(1\) works.
For \(r\in K[H]\), \(x_i r y_j\) belongs to \(U\) and its twist kills \(U\), so it belongs to \(M\).
Taking \(r=g^{-1}\) in (1) gives the coefficient at \(g\) in (2) by cyclically permuting the finite factors past \(f\) in the identity coefficient.
The matrix for \(c\) reduces to the identity at every prime above two.
Its determinant is therefore nonzero.

### Extending an integral functional

Write \(R=\mathcal O[H]\).
We first show that if \(P\subset K[H]\) is the common kernel of any family of linear equations each involving only finitely many coordinates, then \(P\cap R\) is a direct summand of \(R\) as an \(\mathcal O\)-module.
Clear denominators separately in each equation to obtain a map \(S:R\rightarrow\mathcal O^I\) with kernel \(P\cap R\), where \(I\) indexes the equations.

The image \(N=S(R)\) has a finite or countable list of generators \(n_1,n_2,\ldots\) from the group basis.
Put \(N_0=0\) and
\[
             N_j=N\cap\operatorname{span}_K(n_1,\ldots,n_j)
                   \subset K^I .
\]
Each indicated span embeds in a finite coordinate space by restricting to finitely many coordinates, since the coordinate functionals separate points of that finite-dimensional space.
Thus \(N_j\) embeds in a finite free \(\mathcal O\)-module and is finitely generated.
The quotient \(N_j/N_{j-1}\) embeds in the quotient of the two consecutive spans.
Its dimension there is at most one over \(K\) after taking the span.
So this module is zero or isomorphic to a nonzero fractional ideal \(J\) of \(\mathcal O\).

Every surjection onto \(J\) has an \(\mathcal O\)-linear section.
Indeed \(J^{-1}=\{b\in K:bJ\subseteq\mathcal O\}\) satisfies \(J J^{-1}=\mathcal O\).
This follows locally from principality, since the finitely many conditions defining \(J^{-1}\) using generators of \(J\) commute with localization.
Write \(1=\sum_l a_l b_l\) with \(a_l\in J,\ b_l\in J^{-1}\).
For lifts \(v_l\) of \(a_l\), the map \(w\mapsto\sum_l(w b_l)v_l\) is a section.

Apply this to \(S^{-1}(N_j)\rightarrow N_j/N_{j-1}\) at every nonzero step.
The images under \(S\) of the chosen lifts of the quotient form a complement to \(N_{j-1}\) in \(N_j\).
This extends a section on \(N_{j-1}\) to one on \(N_j\).
Their union gives a section \(s:N\rightarrow R\), and \(\mathrm{id}-sS\) retracts \(R\) onto \(P\cap R\).
Composing with this retraction extends every \(\mathcal O\)-linear functional on \(P\cap R\) to \(R\).

### The interpolation criterion

Take \(T:K[H]\rightarrow K^I\) to list all coefficient equations \(y_j^\chi W=0\) and \(W^\chi b=0\) for \(b\in U\), so \(\ker T=M\).
Each row involves finitely many coordinates.
In particular \(T(1)\ne0\), since \(1\in M\) would force \(1^\chi 1=0\).
For finite \(E\), \(P=M+K[E]\) is again defined by equations of this type.
Indeed project \(K^I\) onto \(T(K[E])\) using finitely many coordinates that are injective together on this finite-dimensional subspace.
One can invert the restriction there and extend the inverse linearly on the finite coordinate space.
Subtracting this projection from the identity and composing with \(T\) gives the required kernel.
For \(E=\{1\}\) one can use any single coordinate nonzero on \(T(1)\).

Whenever \(P=M+K[E]\) admits such equations, (4) suffices.
Write
\[
           \varphi(W+b)=d W_1/2+d\sum_{g\in E}a_{g^{-1}} b_g
                 \qquad(W\in M,\ b\in K[E]).
\]
For \(W\in M\cap K[E]\), (4) applies also to every \(K\)-multiple of \(W\), forcing (5).
Thus the functional is well defined.
If \(W+b\in R\), then \(W\) is integral off \(E\), and (4) shows that \(\varphi(W+b)\in\mathcal O\) by adding \(d\sum_{g\in E}a_{g^{-1}}(W+b)_g\) to the expression in (4).
Extend its restriction to \(P\cap R\) to \(\widetilde\varphi:R\rightarrow\mathcal O\) by the preceding argument.
Set \(f_{g^{-1}}=\widetilde\varphi(g)/d\).
Clearing a common denominator for each finite sum in \(P\) gives (1) and (3).
Conversely these equations imply (4) by summing \(d f_{g^{-1}} W_g\) off \(E\).
For \(E=\{1\}\) and \(d=1\), (11) gives (4), proving the common integral assertion.

For finite \(E\), (5) means that the functional \(W\mapsto W_1/2-\sum_{g\in E}a_{g^{-1}}W_g\) restricted to \(K[E]\) is a linear combination of finitely many rows of \(T\) there.
Subtract those same rows with those multipliers on \(K[H]\).
The resulting functional has finite support off \(E\) and agrees with the original on \(M\).
Clearing its denominators gives (4).

### Disjoint translates

For \(E=\bigcup_{h\in\Gamma} Bh\) in the statement, choose a left inverse over \(K\) of the matrix of multiplication by \(z\) on \(K[B]\) with output in \(K[DB]\).
Define \(Q:K[H]\rightarrow K[E]\) on the coordinates \(B h\) by applying this inverse to the \(DBh\) coordinates of \(z W\), identifying both sets by right translation.
The sets \(DBh\) are disjoint, so only finitely many of the outputs are nonzero for each \(W\), and each individual row uses finitely many coordinates.
Also \(Q|_{K[E]}=\mathrm{id}\) and \(Q(M)=0\).
Consequently \(T(\mathrm{id}-Q)\) has kernel \(M+K[E]\) and its rows still involve only finitely many coordinates.
This proves the criterion here as well.

Suppose \(W\in M\) is integral off \(E\).
On \(DBh\), the contribution of \(W|_{Bh}\) to \(q z W=0\) is integral because every other contribution comes from outside \(E\).
Solving on the rows of a nonzero minor in (6) by the adjugate gives \(dW|_{Bh}\) integral for its determinant \(d\).
Thus \(dW\in R\), and (11) for \(dW\) gives (4).
If the normalized reductions are injective, the same computation at each prime uses a unit minor of the locally scaled matrix.
It gives \(W\in R\) and permits \(d=1\).

Over any field, multiplication by a nonzero group sum is injective on the group ring of an infinite cyclic subgroup.
Decompose the sum into terms on distinct left cosets of that subgroup.
On each coset with a nonzero term the calculation reduces to multiplication by a nonzero Laurent polynomial.
This works for the locally scaled reductions as well.
A maximal \(\Gamma\) containing \(1\) can be obtained by considering the elements of \(H\) in order.
Each \(DBg\) meets some \(DBh\) with \(h\in\Gamma\), whence \(H=(DB)^{-1}DB\Gamma\).
Taking inverses and using \(\Gamma\subseteq E\) yields (7).

For the single set in the infinite group, the construction of \(Q\) and the unit minor argument work unchanged with different finite sets \(B_h\) at different translates.
They require pairwise disjoint \(D B_h h\) and injectivity of each normalized reduction on each \(B_h\).
Start with \(B_1=\{1\}\) and enumerate all eligible finite sets, which form a countable family.
At each finite stage choose a new translate for the next set, avoiding the finitely many \(h\) that would give an intersection with earlier output sets.
Then use an enumeration of \(H\) to add singleton sets wherever disjointness permits.
For \(E=\bigcup_h B_h h\), every \(Dg\) now meets \(DE\), proving \(H=D^{-1}DE\) and hence \(H=E^{-1}D^{-1}D\).
For any finite subset of an infinite cyclic subgroup, its inverse together with \(1\) is among the eligible sets.
Thus prescribing \(a=0\) on \(E^{-1}\) gives the asserted vanishing on left translates.

### The corner and the norm bound

By [C1092, (4)](Yin_C_A1092_v1.md#consequences-of-least-support), \(\tau(\pi)=1/2\) and \(\pi^\chi=1-\pi\).
The algebraicity argument of [C1377](Yin_C_A1377_v1.md#application-to-finite-vectors) gives the stated \(K\).
The closure of the range of \(x^\chi\) is \(A^\perp\).
Thus \((x^\chi)^* b=0\) for a finite vector \(b\) exactly when \(b\in A\).
All its right translates then also lie in \(A\), so this is equivalent to \(\pi b=b\) as operators.
For \(W\in M\), \(W^\chi x=0\) implies \(W x^\chi=0\), hence \(W(1-\pi)=0\).
Conversely \(W=W\pi\) gives \(W^\chi\pi=0\), so \(W^\chi\) kills \(U\).
This proves (8).
In this case the two equations \((x^\chi)^*W=0\) and \(W x^\chi=0\) alone define \(M\).

For \(a',b\in U\), every \(a' r b^*\) with \(r\in K[H]\) belongs to \(M\) by (8).
As in (2), this gives (9) over \(K\).
On each fixed finite support the equation \((x^\chi)^* b=0\) has coefficients in \(K\) and only finitely many possible output coordinates.
Elimination therefore spans its complex solution space by vectors over \(K\).
Sesquilinearity gives (9) in full.
By [C1357](Yin_C_A1357_v1.md#finite-vectors-and-restrictions), each nonzero finite vector in \(A\) has support size at least \(m\).
Thus \(z=(x^\chi)^*\) is injective on the columns indexed by any \(B\) of size less than \(m\), as needed for (6).

For (10) let \(v=f-1/2\), subtracting half the identity point mass.
The equation \(x^* v x=0\) gives \(\pi(v x)=0\) since the kernel of \(x^*\) is \(A^\perp\).
Left multiplication by \(\pi\) commutes with right multiplication by \(x\).
Thus \((\pi v)x=0\).
The isometric involution \(w\mapsto w^*\) on \(\ell^2(H)\), given by conjugating and inverting coordinates, sends this right multiplication to left multiplication by \(x^*\).
It follows that \((\pi v)\pi=0\), using right multiplication by \(\pi\) defined by the same involution.
Hence \(\pi f\pi=\pi/2\) in \(\ell^2(H)\).
Approximating \(f\) by finite vectors gives \(\tau(\pi f)=\tau(\pi f\pi)=1/4\) by traciality and continuity of the identity coordinate.
Since \(f_1=0\) and \(u\) is odd, this yields \(\tau(u f_-)=1/2\).
The vector \(u\) has norm one and is selfadjoint.
Cauchy–Schwarz gives (10) with the claimed equality condition.
The example \(u/2\) has zero identity coordinate and satisfies the equation since \(u x=x\).

Finally the product of the absolute values over all embeddings of a nonzero algebraic integer is at least one, by its nonzero integral norm.
Apply this to \(d f_g\) at each nonzero coordinate and use the finiteness of the set of embeddings.

## Scope for the zero-divisor question

Equation (1) imposes one integral choice over all primes on every finite element of the corner in (8).
The splitting argument avoids a compactness assumption on the ring of integers, and (7) permits infinitely many prescribed zeros.
These facts leave the size of the remaining coefficients uncontrolled.
In particular (10) excludes an even square-summable solution, while (1) alone requires neither evenness nor square summability.
Nonsingularity of the finite matrices for \(c\) gives no positivity statement about their forms.
The construction supplies no contradiction to the half-rank sign case and leaves the general zero-divisor question open.

## Current assessment

[Selected decision](#decision-reviewed-integral-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:33 |
| status | open |
| reason | The integral extension, interpolation criterion, disjoint translates and half-rank consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common algebraic integer solution, prescribed values with denominators, finite corner and sharp odd norm bound. |
| argument | [Argument](#argument) | Local divisibility, splitting by finitely generated submodules, extension, interpolation and the half-rank calculation. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Support, positivity and lack of an obstruction to general formal solutions. |
| dependency | [C1377, initial argument](Yin_C_A1377_v1.md#decision-initial) | Scalar divisibility at primes over two and the algebraic coefficient field in the sign application. |
| support | [C1377, reviewed assessment](Yin_C_A1377_v1.md#decision-reviewed-sign-divisibility) | Review of the same divisibility and sign application. |
| dependency | [Ring of integers](#divisibility-for-the-whole-space) | The Stacks Project, Tags 032L and 034X, for finiteness over the integers and the local discrete valuation rings. |
| support | [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Prior use of the ring of integers facts and local inversion of a fractional ideal. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The sign twist exchanges complementary projections of trace one half. |
| dependency | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Minimum size of a nonzero finite vector in the range space. |

### Decision reviewed-integral-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:41 |
| status | proved |
| reason | The valuation bound extends the half-trace functional over the ring of integers by splitting the countably generated image. Disjoint translates allow infinite prescriptions. The Hilbert space estimate applies separately to square-summable solutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common algebraic integer solution, prescribed values with denominators, finite corner and sharp odd norm bound. |
| argument | [Argument](#argument) | Local divisibility, splitting by finitely generated submodules, extension, interpolation and the half-rank calculation. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Support, positivity and lack of an obstruction to general formal solutions. |
| dependency | [C1377](Yin_C_A1377_v1.md#decision-reviewed-sign-divisibility) | Scalar divisibility at primes over two and the algebraic coefficient field in the sign application. |
| dependency | [Ring of integers](#divisibility-for-the-whole-space) | The Stacks Project, Tags 032L and 034X, for finiteness over the integers and the local discrete valuation rings. |
| support | [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Prior use of the ring of integers facts and local inversion of a fractional ideal. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The sign twist exchanges complementary projections of trace one half. |
| dependency | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Minimum size of a nonzero finite vector in the range space. |
| support | [BI01](../audits/literature/BI01/readme.md#yin) | Blass and Irwin attribute freeness for countable subgroups of a countable product of copies of the integers to Baer. The proof here handles the ring of integers directly. |
| review | [R1336](../audits/reviews/Yin_R_A1336_v1.md#finding) | Independent review of the full proof, all coefficient and support conditions, the norm bound and source completeness. |
