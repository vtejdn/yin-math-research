---
author: Yin
---

# Summing the determinant contributions of conjugate convex jumps

The main agent for Yin developed this argument on 14 December 2026 UTC for the [integral determinant bounds of A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#locally-indicable-groups).
For a normal convex subgroup [C523](Yin_C_A0523_v1.md#statement) compares the leading coefficients in an invariant cyclic direction.
In a bi-order the convex subgroups need not be normal.
We work over the normalizer of one jump and count all its conjugates at once.
Only finitely many of the conjugates can contribute to a given determinant, even if the whole chain of convex subgroups is infinite.

## Statement

Let \(G\) be a bi-ordered group.
Convex subgroups are intervals in this order.
A jump \(N<H\) consists of two convex subgroups with no convex subgroup strictly between them.
Write \(J=N_G(H)\) for the normalizer of \(H\).
It normalizes \(N\) as well.
Consider the following condition on the jump.

* For every finite list of positive nonidentity elements of the ordered quotient \(H/N\), there is a homomorphism \(H/N\to\mathbb Z\) invariant under \(J\) and strictly positive on the list.

Equivalently, \(J\) acts trivially on \(H/N\) and homomorphisms from \(H/N\) to \(\mathbb Z\) separate points.
In particular the condition holds at every infinite cyclic jump.
It also allows dense orders, for instance when the ordered quotient is free abelian and the normalizer action is trivial.

Use [C517](Yin_C_A0517_v1.md#statement) for the ordered series, the rational division ring \(D_L=D_{\mathbb C}(L)\) of a subgroup \(L\) identified with its actual division closure, and the leading coefficient \(c\) of a scalar or a Dieudonné determinant.
Write \(\ell_L\) for the ordinary logarithmic Fuglede–Kadison determinant, using the regular trace summed on matrix diagonals.
It is finite on invertible matrices over \(D_L\) by [C513](Yin_C_A0513_v1.md#statement).

For \(0\ne x\in D_G\), let \(g\) be its least group element and put
\[
           x[L]=(g^{-1}x)|_L,\qquad
           d_{N,H}(x)=\ell_H(x[H])-\ell_N(x[N]),                     \tag{1}
\]
where the restriction keeps the indicated terms of the formal series.

1. For all convex \(L\), \(x[L]\in D_L^\times\).
   Only finitely many jumps have \(d_{N,H}(x)\ne0\), and
   \[
                \ell_G(x)-\log |c(x)|=\sum_{N<H}d_{N,H}(x).           \tag{2}
   \]
   The sum over any conjugacy orbit of jumps is a homomorphism on \(D_G^\times\).
2. Let \(A\) be a square matrix over \(\mathbb CG\) invertible over \(D_G\), with nonzero Gaussian pivots \(b_i\) as in C523.
   For the orbit \(\mathcal O\) of **one** jump satisfying the condition,
   \[
                       \sum_i\sum_{(N',H')\in\mathcal O}
                               d_{N',H'}(b_i)\ \ge\ 0 .               \tag{3}
   \]
   No assumption on other jumps is needed.
3. If all jumps satisfy the condition, then
   \[
                              \ell_G(A)\ge\log|c(A)| .                \tag{4}
   \]
   The same holds for limits of such ordered markings.
   In particular, if \(B\) is a rectangular or singular integral matrix of positive regular rank \(r\) on such a group and \(A\) any full \(r\)-square submatrix, then
   \[
        \mathcal P_G(B)\ge\log|c(A)|
                          \ge\sum_p(r-r_p(B))\log p\ge0 ,           \tag{5}
   \]
   with zero omitted and \(r_p\) the rank over \(\mathbb F_p((G))\) as in C517.
   The integral bound \(\mathcal P\ge0\) passes to all finite extensions of these groups.

Thus a failure of (4) for a bi-order requires a negative orbit in (2) for the determinant.
At such an orbit either the normalizer acts nontrivially on the jump quotient or that quotient is not separated by maps to \(\mathbb Z\).
The conclusion concerns the chosen order.
In particular, changing the order can change the right hand side of (4).

## Argument

### Finitely many jumps

The convex subgroups form a chain by comparing positive elements.
For \(a>e\), the union of the convex subgroups missing \(a\) and the intersection of those containing it give its unique jump.
The upper subgroup \(H\) consists of all elements bounded above and below by powers of \(a\), since that set is itself a convex subgroup by bi-invariance.
The lower subgroup \(N\) of any jump is invariant under every order-preserving automorphism of \(H\) by uniqueness of the maximal proper convex subgroup.
In particular \(N\) is normal in \(H\), and \(J\) preserves the jump.
The quotient \(H/N\) is ordered abelian and embeds as an ordered subgroup of the reals.
Indeed repeat [the power comparison of C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) on \(H\) with the bounding element \(a\in H\setminus N\), \(a>e\).
That argument for the nondecreasing real character uses only the bounds by powers and bi-invariance.
The character sends \(a\) to one and has proper convex kernel.
For \(x\in N\), every positive or negative power of \(x\) is strictly between \(a^{-1}\) and \(a\), so the kernel contains \(N\) and must equal it.

The condition implies separation by invariant homomorphisms, so the action on the quotient is trivial.
Conversely, suppose the action is trivial and the homomorphisms separate points.
On the free abelian subgroup generated by a given finite positive list, their restrictions span the whole rational dual.
If not, a nonzero integral vector annihilated by all restrictions would contradict separation.
A rational functional strictly positive on the list exists by rational perturbation of the real embedding, and an integer combination of the restrictions realizes a positive multiple.
Include a positive element if the list is empty.
We may always divide out the positive generator of the image to get a surjection.

By [C521, (1)](Yin_C_A0521_v1.md#statement), use a finite presentation
\[
                  g^{-1}x=u P^{-1}w,\qquad
                  P=I-\sum_{a\in S_0}M_a a,\qquad
                  a>e,\qquad uw=c(x)\ne0 .                         \tag{6}
\]
A product of these positive letters belongs to \(L\) precisely if each of its letters belongs to \(L\).
Indeed the product dominates each letter in the bi-order and \(L\) is convex.
Keeping only the letters in \(L\) in (6) therefore gives \(x[L]\), which has coefficient \(c(x)\) at the identity.
The only changes occur at the jumps of the finitely many letters.
Crossing these jumps in order adds their sets of letters, from the empty alphabet to the full alphabet.
Subgroup inclusion preserves logarithms and \(\ell_G(g)=0\), so the differences telescope to (2).

If the least group element of \(y\) is \(h\), then
\[
                (xy)[L]=h^{-1}x[hLh^{-1}]h\, y[L].
\]
Both normalized factors have nonnegative support, so a product inside \(L\) uses only terms in \(L\) just as above.
Conjugation preserves the regular trace between the two subgroups.
Equation (1) now adds with one conjugation of the jump, proving the homomorphism assertion for each orbit.

### A ring over the normalizer

Fix one jump \(N<H\).
For now suppose given a surjection \(\chi:H\to\mathbb Z\) invariant under \(J\), vanishing on \(N\).
Write \(K=\ker\chi\), \(F=D_H\), and \(S=D_K[t,t^{-1};\alpha]\) for a lift \(t\) of one as in [C523](Yin_C_A0523_v1.md#the-cyclic-coefficient-ring).
The homomorphism
\[
                   d_\chi(x)=\ell_H(x)-\ell_H(\operatorname{in}_\chi x),
                          \qquad x\in F^\times
\]
is \(J\)-invariant and vanishes on \(D_K^\times\) and group units.
The group \(\Gamma=J/H\) has a bi-order.
Use the division ring \(\mathcal F\) of series over \(\Gamma\) with coefficients in \(F\), and its subring \(R\) with coefficients in \(S\), using [C523, (3)](Yin_C_A0523_v1.md#coset-coefficients) with \(J\) in place of its ambient group.
Coefficients stand on the right of coset representatives.
Put \(\rho(f)=d_\chi(f_{\min})\) on nonzero elements of \(\mathcal F\) using the least occupied coset coefficient.
The [full series conclusion in the proof of C523](Yin_C_A0523_v1.md#removing-the-coset-denominators) gives
\[
              \rho(\operatorname{Det}_{\mathcal F} B)\ge0
     \quad\text{for every square } B\text{ over }R
                                \text{ invertible over }\mathcal F.   \tag{7}
\]
In particular this value vanishes for matrices invertible over \(R\), by applying (7) also to their inverses.

Every right ideal of \(R\) is principal.
In a nonzero ideal take \(a\ne0\) with the width of its first coefficient in \(S\) minimal, and right multiply by a group unit to put its first coset at \(e\).
This preserves width, since conjugation preserves the grading and any change of representative contributes a group unit.
For \(b\) in the ideal, if \(a^{-1}b\notin R\) take the least coset \(\eta\) where its coefficient is outside \(S\).
Subtract from \(b\) the product of \(a\) with the earlier truncation of \(a^{-1}b\).
The result has first coset \(\eta\).
Right multiply it by the inverse representative at \(\eta\).
Its constant in \(S\) now has the form \(a_e z\) with \(z\in F\setminus S\), since conjugation preserves \(S\).
Right division with remainder by \(a_e\) therefore gives a nonzero remainder of smaller width.
Indeed the [width reduction of C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) works on the right by solving the monomial coefficient using the inverse automorphism of the skew Laurent ring.
Subtracting the indicated right multiple of \(a\) contradicts minimality.
This proves the assertion.

Every right submodule of the column module \(R^n\) is free of rank at most \(n\), by projecting onto its first coordinate, lifting a generator of a nonzero projected ideal and splitting off that free summand.
Continue on the kernel of this projection.
Here \(R\) is a domain by its embedding.

### An additive size for quotients of modules

Use right modules and consider the class \(\mathcal T\) of modules isomorphic to
\[
                           R^n/B R^n
\]
with \(B\) as in (7), allowing the zero module.
Assign to such a quotient the nonnegative number \(\lambda=\rho(\operatorname{Det}_{\mathcal F}B)\).
To see independence of presentation, for presentations of sizes \(n,m\) of the same module take the submodule of \(R^n\oplus R^m\) of pairs with equal images.
It maps onto either summand and splits over it by lifting a basis.
A basis of this submodule from projection to \(R^m\) therefore has inclusion matrix block triangular with diagonal blocks \(B,I_m\).
The other projection gives the other presentation matrix and \(I_n\), up to permutations.
The bases differ by a matrix invertible over \(R\), proving independence by (7).

The class is closed under submodules, quotients and extensions, and the size adds in short exact sequences.
For an intermediate submodule \(B R^n\subseteq L\subseteq R^n\), a free basis of \(L\) has at most \(n\) elements and must span \(\mathcal F^n\) there because it contains the columns of \(B\) in its span.
Thus its inclusion matrix \(C\) is square and full over \(\mathcal F\).
Write \(B=CD\) for \(D\) over \(R\), necessarily also full.
Then \(C,D\) present \(R^n/L,L/B R^n\), respectively.
This gives the first two closures and additivity.
For an extension of two such modules, lift the generators of the quotient and adjoin the generators of the submodule.
Lift the relations of the quotient and correct their images by elements on the submodule generators.
Together with the original submodule relations these generate every relation, first projecting to the quotient and then subtracting the lifted relations.
The resulting square block triangular presentation is full over \(\mathcal F\), giving the remaining assertion.

For submodules \(V_1,V_2\) of a common right \(\mathcal F\)-space, call them commensurable here when their quotients by the intersection belong to \(\mathcal T\).
In that case define
\[
    i(V_1,V_2)=\lambda(V_1/(V_1\cap V_2))
                         -\lambda(V_2/(V_1\cap V_2)).
\]
One can replace the intersection by a smaller common submodule if the further quotient belongs to \(\mathcal T\), by additivity.
For two successive commensurable pairs use the triple intersection.
Each quotient by it belongs to \(\mathcal T\), since intersecting with the third module costs a submodule of a quotient already in \(\mathcal T\).
This proves transitivity and \(i(V_1,V_3)=i(V_1,V_2)+i(V_2,V_3)\).
Simultaneous right-module isomorphisms preserve \(i\).

### The orbit argument and its general hypotheses

For clarity, we prove the following more general implication for one jump \(N<H\).
Keep \(F=D_H\), \(J=N_G(H)\), \(\Gamma=J/H\) and \(\mathcal F\) as above.
The rest of the argument applies whenever the following data are given, without requiring the existence of \(\chi\).

* A subring \(S\subset F\) contains \(D_N\) and \(H\) and is invariant under conjugation by \(J\).
  Use the corresponding series subring \(R\subset\mathcal F\) with coefficients in \(S\).
* A homomorphism \(d:F^\times\to\mathbb R\) is invariant under \(J\) and vanishes on \(D_N^\times\) and \(H\).
  Use \(\rho(f)=d(f_{\min})\) on \(\mathcal F^\times\), which is a homomorphism by [the multiplication formula of C523](Yin_C_A0523_v1.md#coset-coefficients).
* There is a class \(\mathcal T\) of right \(R\)-modules closed under isomorphisms, submodules, quotients and extensions, with a nonnegative real size \(\lambda\) invariant under isomorphism and additive in short exact sequences.
  For every square \(B\) over \(R\) invertible over \(\mathcal F\), its cokernel on free right modules belongs to \(\mathcal T\) and has size \(\rho(\operatorname{Det}_{\mathcal F}B)\).

For these data and the pivots of \(A\) in part 2 we claim
\[
           \sum_i\sum_{sJ\in G/J}
                 d\big(s^{-1}b_i[sHs^{-1}]s\big)\ge0.               \tag{8}
\]
The inner sum has finite support by (6), since a nonzero summand requires a letter of the corresponding presentation in \(sHs^{-1}\setminus sNs^{-1}\).
Every such letter has a unique jump.
The conjugates of the jump are indexed exactly by the left cosets \(sJ\).
Changing the representative does not affect a summand by invariance.
In the preceding two sections we have verified the three hypotheses for the given cyclic character with \(d=d_\chi\).

### The modules on ordered cosets

Let \(\Omega=G/H\) be the ordered set of left cosets, with left action by \(G\).
It also has a free right action of \(\Gamma=J/H\) by multiplication.
Each action preserves order, by bi-invariance and the interval property.
For every \(\omega\in\Omega\) the map \(\gamma\mapsto\omega\gamma\) preserves the order on \(\Gamma\).
Choose representatives \(s_\omega\) of \(\omega\).

Let \(W\) be the series in \(\mathbb C((G))\) obtained by summing \(s_\omega f_\omega\) over a well-ordered set of cosets with \(f_\omega\in F\).
Use \(V\subset W\) for the corresponding sums with \(f_\omega\in S\).
They are right modules over \(\mathcal F,R\), respectively.
Indeed a product on the right by a term at \(\gamma\in\Gamma\) moves the coset \(\omega\) to \(\omega\gamma\), conjugating its coefficient by a representative in \(J\), multiplying by group units in \(H\) and by the new coefficient.
For two well-ordered supports the resulting cosets are well ordered and each has only finitely many contributing pairs.
An infinite sequence of distinct pairs has a subsequence nondecreasing in both entries, by successively taking a nondecreasing subsequence in each well order.
Its corresponding cosets increase strictly.
Here a nondecreasing subsequence is obtained by taking successive minima of remaining tails.
The same reasoning applies to a finite union of such products.
The module operations agree with ordered series multiplication, by grouping the finite coset contributions.
The definitions are independent of representatives since \(S\) contains \(H\).
Projections onto unions of right orbits are right-module maps.

Left multiplication by \(\mathbb CG\) preserves both modules, since a group element just permutes the cosets by an order-preserving map with coefficients in \(H\).
We next use matrices
\[
                      P=P_e+\sum_{a\in L}P_a a
\]
with \(L\) finite, \(a>e\) and \(P_e\) an invertible complex matrix.
They include the matrices in (6).
They are invertible over \(D_G\) by [C517 on an invertible constant term](Yin_C_A0517_v1.md#constant-matrices-and-row-operations).
A letter \(a>e\) sends a coset either to itself or strictly forward.
At \(\omega=sH\) the diagonal block in coordinates \(s\) is
\[
                 P(\omega)=P_e+
                      \sum_{\substack{a\in L\\s^{-1}as\in H}}
                                  P_a\,s^{-1}a s .                  \tag{9}
\]
It is invertible over \(F\) since all the additional group elements are strictly positive in \(H\).
Except on the finitely many right orbits \(sJ/H\) where some \(a\in L\) is in \(sHs^{-1}\setminus sNs^{-1}\), this block and its inverse are over \(D_N\).
Write \(E\) for that union of exceptional orbits and \(U=\Omega\setminus E\).

### Solving away the other cosets

The matrix \(P\) acts bijectively on \(W^l\) for its size \(l\), and the compression \(P_{UU}\) is bijective on \(W_U^l\) and \(V_U^l\).
Subscripts denote restrictions to the given cosets.
Indeed first invert the diagonal blocks in (9).
Afterwards the off-diagonal part takes only strictly forward steps in the finite set of letters \(L\), with weights that may depend on the site.
To invert the resulting identity plus these steps use the geometric series on paths, omitting steps out of the selected cosets.

Here this path operation is well defined even on a well-ordered infinite input support.
In any infinite list of distinct pairs of a starting coset and a path word, pass to a subsequence with nondecreasing starting cosets.
By [the subsequence lemma in C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums), an earlier word occurs as a subsequence of a later word.
All unmatched steps in the later path advance strictly at the coset where they occur.
Matched steps preserve strict inequalities, since left multiplication is an order automorphism.
Consequently the later endpoint is strictly larger, using also strictness of the starting comparison if the words agree.
This rules out a descending sequence of endpoints and infinitely many paths to a fixed endpoint.
Thus there are only finite sums at each site and the geometric cancellation works, in both products with the original matrix.
All operations use coefficients in \(F\), and on \(U\) they use only \(S\) for inputs in \(V_U^l\).
The inverses preserve right-linearity by bijectivity.
On \(W^l\) this inverse is the actual multiplication by the formal inverse over \(D_G\), by uniqueness inside ordered series.

In particular, on \(W\) every element of \(D_G\) acts by a right \(\mathcal F\)-linear map, by (6).
Nonzero elements act bijectively by the same reasoning for their inverses.
On \(V^l\) eliminate the invertible block \(P_{UU}\).
The resulting cokernel is the cokernel on \(V_E^l\) of
\[
                   B=P_{EE}-P_{EU}P_{UU}^{-1}P_{UE}.                \tag{10}
\]
For each of the finitely many right orbits in \(E\), choosing one coset \(sH\) in it identifies the series on that orbit with \(sR\) or \(s\mathcal F\), respectively.
Indeed multiplication by \(s\) carries the ordered quotient \(\Gamma\) onto the orbit, with possible changes of representatives in \(H\).
Thus (10) is a finite square matrix over \(R\), full over \(\mathcal F\) by the same elimination on \(W^l\).
When there are no exceptional orbits the cokernel is zero.

In the order of the individual cosets, (10) has the original blocks (9) on its diagonal and otherwise moves strictly forward.
The subtracted term uses at least one strict step and no backward step.
To calculate \(\rho\) of the determinant, eliminate the orbits one at a time over \(\mathcal F\).
The block from a single orbit to itself has only nonnegative \(\Gamma\)-degrees, and at its identity degree it has \(P(sH)\).
This constant is invertible over \(F\).
Its inverse has nonnegative degrees, and the determinant of the block has value \(d(\operatorname{Det}_F P(sH))\) under \(\rho\), by elimination of the invertible constant as in [C523](Yin_C_A0523_v1.md#removing-the-coset-denominators).
The next Schur complement has the same diagonal blocks at individual cosets as before, since a step between distinct orbits is strict and the pivot inverse never moves backward.
This reasoning applies even if the orbits are interleaved in the order of \(\Omega\).
Thus the third hypothesis gives
\[
       \lambda(V^l/PV^l)=\sum_{sJ\in G/J}d(\operatorname{Det}_F P(sH)).
                                                                    \tag{11}
\]
Outside \(E\) the contributions vanish by elimination over \(D_N\).

### The relative index of a full matrix

Every matrix \(X\) over \(D_G\) of shape \(l\)-by-\(k\) satisfies
\[
                (X V^k+V^l)/V^l\ \in\ \mathcal T .                   \tag{12}
\]
For a scalar (6), \(wV\subseteq V^l\) with \(l\) the size of \(P\).
The possible images modulo \(V\) after multiplication by \(g u P^{-1}\) are a subquotient of \(P^{-1}V^l/V^l\), which is isomorphic to \(V^l/P V^l\).
Indeed \(g u\) takes \(V^l\) into \(V\).
The latter quotient is in \(\mathcal T\) by (10).
Zero is immediate.
For matrices, the images are submodules of sums of the corresponding coordinate images, which belong to \(\mathcal T\) by closure under finite sums and quotients.

For \(X\in{\rm GL}_l(D_G)\), (12) applied to \(X\) and \(X^{-1}\) shows that \(V^l\) and \(XV^l\) are commensurable.
For one side use the isomorphism of \(XV^l/(V^l\cap XV^l)\) with (12), and for the other multiply the analogous quotient for \(X^{-1}\) by \(X\).
Consequently
\[
                            I(X)=i(V^l,XV^l)
\]
is additive under products by transitivity and invariance.
It adds on direct sums, vanishes on permutations and group units, and vanishes on elementary shears by conjugation to the inverse by a sign.
It is nonnegative on full matrices over \(\mathbb CG\), since they take \(V^l\) into itself.
For \(P\) as above it is the left hand side of (11).

To compute \(I(x)\) for (6) use also the polynomial matrix
\[
                          Q=\begin{pmatrix}P&w\\-u&0\end{pmatrix}.
\]
It has nonnegative support and invertible constant since \(uw\ne0\).
Schur elimination gives \(I(x)=I(Q)-I(P)\), since left multiplication by \(g\) contributes zero.
At every coset \(sH\), the same elimination on the two diagonal blocks (9) gives
\[
         d(\operatorname{Det}_F Q(sH))-d(\operatorname{Det}_F P(sH))
          =d(u P(sH)^{-1} w)
          =d\big(s^{-1}x[sHs^{-1}]s\big).
\]
In fact retaining in (6) just the letters in \(sHs^{-1}\) and conjugating gives this normalized series.
Apply (11) twice, then add on the pivots of \(A\).
The result is the left hand side of (8), equal to \(I(A)\ge0\).
This proves the orbit implication.

### Choosing the cyclic comparison

Under the stated condition on a jump, (8) applies with \(d_\chi\).
For a given \(A\) we may choose \(\chi\) after taking the finite presentations (6) of its pivots.
For each such presentation and each of the finitely many exceptional orbits choose a representative \(s\).
In the quotient \(H/N\) take as the finite positive list all nontrivial images of \(s^{-1}a s\in H\) for its retained letters.
Use the union of the lists and choose \(\chi\) as above.
Then every matrix in (9) for \(P\) and \(Q\) has nonnegative cyclic degrees, and the degree-zero matrices are precisely the restrictions retaining the letters conjugated into \(N\).
They are invertible over \(D_N\) by their ordinary ordered constants, as in (9).
In particular \(uP(sH)^{-1}w\) has least cyclic term at degree zero, equal to \(s^{-1}x[sNs^{-1}]s\).
Indeed taking the degree-zero coefficient commutes with the matrix inverse in this case, and the resulting scalar has nonzero ordered coefficient \(uw\) at the identity.
Thus (8) gives exactly (3).

Finally add (3) over the finitely many relevant orbits, using (2) on every pivot and multiplicativity of both determinants under elimination.
This proves (4).
The limit assertion follows by [C521, part 4](Yin_C_A0521_v1.md#statement).
For (5) use the [full minor comparison of C509](Yin_C_A0509_v1.md#stabilization-and-iteration) and the [divisibility of C517](Yin_C_A0517_v1.md#reduction-of-coefficients).
At rank zero the omitted-zero logarithm is zero.
Over a finite extension, write the operator on the finitely many cosets of the subgroup as in [C517](Yin_C_A0517_v1.md#eigenvalues).
Its larger integral matrix over the subgroup has the same operator, and the trace of each spectral projection is multiplied by the index since its diagonal trace is identical on each coset by right translation.
This preserves the bound of zero on the logarithm.

A bounded search on 14 December 2026 UTC for convex coset actions, ordered series with skew polynomial coefficients, relative indices and Dieudonné determinants was used to compare the argument with existing methods.
The series operations used here are those of C517 and C523, and the required module and index assertions are proved above.
No priority claim or conclusion for an arbitrary bi-order is made.

## Current assessment

[Selected decision](#decision-reviewed-convex-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:24 |
| status | open |
| reason | The orbit comparison and the passage to the integral lower bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the jump condition and the general orbit implication (8) with its three hypotheses. |
| argument | [Argument](#argument) | Whole proof including ordered cosets, right-module size, the two eliminations, telescoping and limit and subgroup arguments. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Finite and additive logarithms, subgroup inclusions and elimination over the actual division ring. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Ordered series, character construction, constant matrices, actual division ring comparison, modular divisibility and coset representation. |
| dependency | [C521](Yin_C_A0521_v1.md#statement) | Positive finite presentations, the subsequence argument in its proof and passage of the leading comparison to ordered limits. |
| dependency | [C523](Yin_C_A0523_v1.md#statement) | Coset series ring, cyclic grading, width reduction, and the full series inequality in [the final argument](Yin_C_A0523_v1.md#removing-the-coset-denominators) used in (7). |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Full submatrix of the same regular rank and omitted-zero determinant comparison. |

### Decision reviewed-convex-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:36 |
| status | proved |
| reason | A finite positive presentation sees only finitely many jumps. The series modules on ordered cosets isolate finitely many exceptional orbits and give a relative index. On each orbit admitting the stated cyclic comparisons the total is nonnegative, with no bound needed on the length of the convex chain. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the jump condition and the general orbit implication (8) with its three hypotheses. |
| argument | [Argument](#argument) | Whole proof including ordered cosets, right-module size, the two eliminations, telescoping and limit and subgroup arguments. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Finite and additive logarithms, subgroup inclusions and elimination over the actual division ring. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Ordered series, character construction, constant matrices, actual division ring comparison, modular divisibility and coset representation. |
| dependency | [C521](Yin_C_A0521_v1.md#statement) | Positive finite presentations, the subsequence argument in its proof and passage of the leading comparison to ordered limits. |
| dependency | [C523](Yin_C_A0523_v1.md#statement) | Coset series ring, cyclic grading, width reduction, and the full series inequality in [the final argument](Yin_C_A0523_v1.md#removing-the-coset-denominators) used in (7). |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Full submatrix of the same regular rank and omitted-zero determinant comparison. |
| review | [Independent finding R468](../audits/reviews/Yin_R_A0468_v1.md#finding) | All parts and the general orbit implication under its three hypotheses, including the module sizes, triangular inverses, two uses of Schur elimination and the limit assertion. |
