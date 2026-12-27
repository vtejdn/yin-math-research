---
author: Yin
---

# Which analytic functions of independent ranks occur on the same group?

For ranks modulo integers on one group, membership can be exactly the condition that all first partial derivatives be nonnegative.
This holds simultaneously on any prescribed countable family of analytic functions.
In particular, on a field algebraic over a purely transcendental extension of the real algebraic numbers, both signs occur just for the algebraic numbers.
The construction is conditional on the existence of **one** nonintegral complex group-ring rank on a torsion-free group.

A delegated researcher obtained the rational function criterion, the monotonicity and the direct construction of quotients for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I extended the criterion to analytic functions and to the relative algebraic closure, and included the kernel projection test using the two-generator embedding.
The result describes a possible obstruction to complete deletion.
The common assertion of [A0001](../tasks/Yin_T_A0001_v1.md#contract) and universal deletion is still open.

## Statement

Assume [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails.
Fix any countable collection \(\mathscr F\) of real analytic functions, each on an open set in some finite real coordinate space.
There is a two-generator torsion-free group \(J\) with no nontrivial finite-dimensional linear representation over any field and an algebraically independent sequence \(r_1,r_2,\ldots\) of ranks on \(J\) of positive integral group-ring matrices, with the following properties.
Use left convolution, regular trace summed on matrix diagonals, and
\[
      \mathcal S_J=\{[\operatorname{rk}B]:B\text{ a finite matrix over }\mathbb CJ\},
                  \qquad [x]=x+\mathbb Z .
\]
Let \(D_J\) be the actual division closure of \(\mathbb CJ\) in the affiliated algebra.

For every \(f\in\mathscr F\) and every tuple \(r\) of distinct members of the sequence in the domain of \(f\),
\[
 \boxed{
       [f(r)]\in\mathcal S_J
        \quad\Longleftrightarrow\quad
           \partial_i f(r)\ge0\quad\text{for all arguments }i .}      \tag{1}
\]
Equality to zero for a partial derivative entails local independence of that argument.
Both signs occur precisely when the function is locally constant at this tuple.
If a matrix over \(D_J\) has this residue, its kernel projection has entries in \(D_J\) precisely in the locally constant case.

In addition put
\[
     F=\{x\in\mathbb R:x\text{ is algebraic over }
                                      \mathbb Q(r_1,r_2,\ldots)\}.
\]
Use the derivations \(\partial_i\) on this field that send \(r_i\) to one and the other generators to zero and vanish on the real algebraic numbers.
Then
\[
 \boxed{
  \begin{split}
       [x]\in\mathcal S_J
             &\quad\Longleftrightarrow\quad
                      \partial_i x\ge0\quad\text{for every }i,\\
       [x],[-x]\in\mathcal S_J
             &\quad\Longleftrightarrow\quad x\text{ is algebraic over }\mathbb Q
                                  \qquad (x\in F).
  \end{split}}                                                       \tag{2}
\]
These assertions do not classify the ranks outside the indicated values.

## Argument

### Functions and groups fixed before the choice of parameters

Use the notation of [C2090 (2)–(8)](Yin_C_A2090_v1.md#argument), fixing a finitely generated torsion-free group \(H\) with a noninteger rank, \(P=W=H\wr\mathbb Z\), and the corresponding \(\delta,\beta\).
Use the **independent** centers there.
Write \(R(\xi)\) for the rank in (7) of that claim, with parameters \(0<\xi<1\).
Thus \(R\) is strictly increasing, continuous from the left everywhere and continuous at irrational points, by the finite initial comparisons with the rationals \(q_l\) and the geometric tail.

Enlarge \(\mathscr F\) to include rational polynomials, negatives, all partial derivatives and restrictions to rational open boxes in the original domains and to slices fixing some coordinates at rational points.
Include also all real analytic functions on rational open boxes given by simple branches of polynomial equations with rational coefficients.
There are countably many such branches.
Indeed on a fixed box a branch is determined by its value at a fixed rational point, by local uniqueness at a simple root and continuation along segments in the box.
The polynomial specialized there has only finitely many simple roots.
Repeat the countable closures as needed.

Choose the groups and trace set of [C2096 (1)](Yin_C_A2096_v1.md#statement) for this enlarged family, and include all rational traces in \([0,1]\).
Take a fixed finitely generated torsion-free \(T\) providing the projections by [C248 v2, part 2](Yin_C_A0248_v2.md#statement).
Let \(X\) be one oracle computing \(\delta\) and deciding the word problems of \(W,T\) and all these additional solvable groups.
Require also that \(X\) compute the analytic functions on every compact box of rational endpoints inside their respective domains, including their derivatives.
Such an oracle exists because the data are countable.
For the functions one can include rational grids with uniform error bounds at every requested precision, by continuity on each compact box.
For example one may record on each fine mesh of sufficiently small closed cubes rational approximations valid on each cube and a neighborhood of it inside the domain.
This permits evaluation at computable arguments in the interior without deciding equality to a rational endpoint.

### Independent choices

Choose binary rows \(\omega_i\), \(i\ge1\), so that the reals \(\xi_i=\sum_{l\ge0}4^{-l-1}\omega_i(l)\) have the following property.
The upper rational cut of \(\xi_i\) is not enumerable in the oracle \(X_i\) comprising \(X\) and all the other rows, supplied as a single array with the \(i\)-th row omitted.

Indeed impose one requirement for each row and each oracle program in turn, extending a finite assignment of bits at each step.
Choose two extensions of the current row giving different values and a rational strictly between those values.
If some completion of the other rows makes the program enumerate that rational, fix the finitely many bits used for the output and enough of the current row to give a value strictly above the rational.
Otherwise extend the current row to force a value strictly below it.
In both cases the program fails on every further completion.
Fill the unused positions arbitrarily.
All \(\xi_i\) are irrational in \((0,1)\), since a rational value would have computable upper cut.

Put \(\Gamma_i=\Gamma(\xi_i)\) and \(r_i=R(\xi_i)\) as in C2090 (7).
For fixed \(i\), \(X_i\) computes all the other \(r_j\) uniformly since comparison of each irrational \(\xi_j\) with a rational terminates, and the geometric tail in C2090 (7) is effective in \(\delta\).
But \(r_i\) is not \(X_i\)-computable.
Otherwise comparing it with \(R(s)\) for rational \(s\) would decide the upper cut by strict increase and irrationality of \(\xi_i\).
A real algebraic over a field of \(X_i\)-computable reals would be \(X_i\)-computable, using a minimal polynomial with this simple root and a fixed rational isolating interval with opposite endpoint signs.
For an irrational root bisection in that interval always tests nonzero values, and a rational root is computable anyway.
Thus every \(r_i\) is transcendental over the field of the others, proving algebraic independence.

In fact any member of the enlarged family that vanishes at a tuple of distinct \(r_i\) vanishes identically in a neighborhood of that tuple.
Induct on the number of arguments, starting with constants.
Fix a rational open box around the tuple with closure inside the domain.
In the first argument with all the others set at the remaining ranks, the function is computable on compact subintervals in the oracle \(X_i\) omitting that first rank's row.
If the root at \(r_i\) were isolated, choose a fixed closed rational interval containing it in the interior with no other zero.
An isolated zero there is computable in \(X_i\).
Indeed enumerate closed rational subintervals certified free of zeros by the uniform approximation data and search for an open rational interval of the requested small length covering the unexcluded part.
A finite set of certifications outside a small neighborhood of the root exists by compactness, and the algorithm can require the interiors of the certified sets together with the proposed open interval to cover the fixed interval, in its relative topology.
This contradicts the choice of \(r_i\).
Thus the analytic function of one variable vanishes identically on the interval of the box by its power series.
At each rational argument there, apply induction to the remaining variables and extend the vanishing to their whole box by analytic continuation along line segments.
Density proves the assertion.
Apply this also to any vanishing partial derivative, giving the local independence claimed above.

### Preserving the rank inequalities

Form a countable list of all finite constructions from \(T\), the fixed solvable groups and \(\Gamma_1,\Gamma_2,\ldots\) by finite direct products, free product with \(\mathbb Z\) and restricted wreath product by \(\mathbb Z\).
Take their restricted direct sum \(K\).
Let \(J\) be the two-generator overgroup of [C2095 v2 (1)](Yin_C_A2095_v2.md#an-embedding-preserving-the-monoid) with no nontrivial finite-dimensional linear images.
All the groups are torsion-free by extensions and free product normal form.
By that result the residue monoid on \(J\) is the union from the list, since every finite support in \(K\) lies in a finite subproduct, itself represented on the list.
The ranks \(r_i\) of the positive integral matrices pass to \(J\) unchanged by regular subgroup inclusion.

For each listed construction, varying \(\xi_i\) alone preserves the monotonicity in C2090 (3) on the resulting word matrices.
We allow coefficients in \(M_B=\mathcal N(B)\) for any fixed countable group \(B\) as an extra direct factor.
For an original \(\Gamma_i\), the coset argument of C2090 (4) applies unchanged to these bounded coefficients because the operators are still right-equivariant for the product group and the \(B\)-coordinates have zero propagation in the quotient.
Use [C12 v2](Yin_C_A0012_v2.md#statement) one circle at a time for the identity specialization with these coefficients.
Other starting groups stay fixed.

* For a direct product vary one factor at a time, keeping the other in the extra coefficient algebra.
  This permits repeated occurrences of the same \(\Gamma_i\).
* For a wreath product, compress to finite intervals of the shift quotient as in C2090 (4).
  Each such matrix uses a finite product of lamp groups, with the extra \(M_B\) coefficients unchanged, so the inequality passes to the limit.
* For a free product \(G*\mathbb Z\), use the amalgam \((G\times B)*_B(\mathbb Z\times B)\).
  Splitting the words as in [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) gives two stacked rows \(L_1,L_2\) of common width \(h\) over the respective vertices, each with \(M_B\) coefficients.
  The rank of the original matrix differs from the rank of the stack by a fixed integer.
  The rank of the stack is
  \[
       \min_p\left(h-\mathrm t(p)+
                     \operatorname{rk}(L_1p)+\operatorname{rk}(L_2p)\right)
  \]
  by [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel), with \(p\) ranging over the projections in \(M_h(M_B)\).
  At each fixed \(p\) the first rank is nondecreasing by induction and the second constant.
  The minimum therefore preserves the inequality, as does removal of the fixed added identities.

### A negative derivative precludes the residue

Work with a function in the enlarged family and a tuple of distinct \(r_i\).
Use the actual indices for its arguments.
Suppose \(\partial_i f(r)<0\).
On some open interval of parameters about \(\xi_i\), substitution of \(R(s)\) for \(r_i\) with all other ranks held fixed gives a strictly decreasing value \(g(s)\) of the function.
Indeed \(R\) is continuous at \(\xi_i\), so its values stay in a compact subinterval where the indicated partial derivative remains negative.
Take rational endpoints for the parameter interval.

If \([f(r)]\in\mathcal S_J\), a matrix template on one listed construction has
\(\operatorname{rk}B(z)-f(r)=k\) at some coefficients, with \(k\) integral.
On the chosen interval consider the coefficient sublevel
\[
             \{z:\operatorname{rk}B_s(z)-g(s)\le k\},
\]
where the subscript changes all occurrences of \(\Gamma_i\) in that construction.
The expression on the left is strictly increasing at each coefficient tuple by the preceding monotonicity.
The marked groups converge from the left because word tests in the three operations reduce to finitely many tests in the factors by their normal forms and the finite lamp supports.
Thus the left side converges from below by [C2093 (9)](Yin_C_A2093_v1.md#choosing-a-parameter-and-computing-ranks) and left continuity of \(R\).
At rational \(s\) the word problem and \(g(s)\) are computable in \(X_i\) uniformly on the chosen interval.

Here are the details of the upper cut test in this setting.
At each parameter the sublevel is Zariski closed by [C128](Yin_C_A0128_v1.md#statement), even though its numerical threshold varies.
Along any rational sequence increasing to \(\xi_i\) these sublevels decrease to the one at \(\xi_i\), and hence equal that set at one rational point of the sequence by [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
At this rational point the set is effectively closed in \(X_i\), since the trace approximations in C2093 (9) detect strict inequality from above the threshold on open boxes, using a common norm bound on each box.
It is nonempty by the hypothesized equality.
By [the chart argument in C446](Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement) it has a Zariski-dense sequence computable in \(X_i\), with finite chart choices fixed.
For rational \(s\) on the chosen interval, the existence of a sequence point violating the inequality can therefore be enumerated in \(X_i\).
This happens exactly for \(s>\xi_i\).
Indeed the sublevel then misses the original equality point and is properly smaller, whereas all the sequence points are retained for \(s\le\xi_i\).
Adjoining the rational upper endpoint and all larger rationals of \((0,1)\) enumerates the whole upper cut.
This contradicts the choice of the rows and proves necessity in (1).

### Realization and algebraic functions

If all the partials are nonnegative then the arguments with zero partial are locally dispensable as proved above.
Equation (1) of C2096, on the countable list used before the embedding, realizes \([f(r)]\).
Applying the criterion also to \(-f\) proves the assertion about both signs, and (1) of C2095 v2 gives the kernel projection conclusion.

For (2), any \(x\in F\) satisfies \(P(r,x)=0\) for a rational polynomial in finitely many of the generators and one additional variable with \(P_y(r,x)\ne0\).
Use the minimal polynomial, separable in characteristic zero, and clear the nonzero denominators.
There is a real analytic solution branch through this simple root on a small rational box around the tuple.
For instance set \(c=P_y(r,x)\) and iterate \(y\mapsto y-P(z,y)/c\) starting at \(x\).
On a sufficiently small complex disk about \(x\) and a sufficiently small complex polydisk about \(r\), the derivative in \(y\) has modulus below \(1/2\) and the image of the center moves by less than half the disk radius.
The map preserves the disk and the iterates converge uniformly to the unique solution there.
The limit is analytic by the Cauchy formula on smaller polydisks and is real on real inputs.
This gives one of the chosen branches.

On the rational function field in the independent generators use ordinary partial derivatives.
They extend uniquely to \(F\), since on adjoining one root of a monic minimal polynomial \(p\) one must and can prescribe
\(\partial x=-(\partial p)(x)/p'(x)\), differentiating just the coefficients in \(\partial p\).
Indeed the resulting derivation on the polynomial ring evaluated at \(x\) kills the ideal generated by \(p\), so descends to the simple extension.
This works successively on finite extensions and the extensions agree by uniqueness.
In particular they kill the real algebraic numbers.
The analytic partials at the tuple are exactly these derivatives by differentiating \(P(z,f(z))=0\).
Thus the first assertion of (2) follows from (1).
If both signs occur, the branch is locally constant and evaluating at a nearby rational tuple gives a simple root of a rational polynomial, hence an algebraic number.
Conversely all real algebraic constants have zero derivatives, proving (2).

### An alternative for rational functions alone

For the version of (1) with just rational functions over \(\mathbb Q\), the construction can omit the extra solvable groups from C2096 and require from \(T\) only the rational projection traces.
Use the same parameter choice and list construction with those omissions.
The argument for necessity and algebraic independence uses no realization of analytic functions.
Here is the direct sufficiency proof with fewer starting groups, in which rational entries still mean entries of the division closure.

Suppose first that \(f\) is a polynomial over \(\mathbb Q\) and the derivatives in (1) are nonnegative.
By algebraic independence each variable occurring nontrivially has strictly positive derivative at \(r\).
Rational constants are already possible using \(T\).
For degree \(d\ge1\) clear denominators by a positive integer \(m\), put \(b_i=\lfloor Nr_i\rfloor,\ u_i=Nr_i-b_i\), and use
\[
                 P_0(Z)=mN^d f((Z+b)/N).
\]
Its coefficients are integral.
For large \(N\) the linear coefficients on the variables used are at least \(cN^{d-1}\) with \(c>0\), while every higher coefficient is \(O_f(N^{d-2})\).
Thus \(P_0(Z)-P_0(0)\) is a sum of monomials and expressions
\(\sum_i\alpha_i Z_i-Z^\alpha\) of degree \(|\alpha|\ge2\), with nonnegative integer multiplicities.
Indeed each negative higher monomial can be supplied the displayed linear terms from the available linear coefficients.

Whenever a residue is available on the list, its representative in \([0,1)\) is the rank of a scalar in the division closure of a listed group, by taking a free cyclic extension as in [C2011](Yin_C_A2011_v1.md#a-finite-construction).
This applies in particular to \(u_i\).
Use the [tensor constructions of C2011](Yin_C_A2011_v1.md#using-at-most-the-total-degree-in-copies) on separate factors.
For a monomial multiply positive contractions of the specified ranks, and for the displayed difference sum the ranks of their elementary symmetric polynomials of orders \(1,\ldots,|\alpha|-1\).
At a joint spectral point with \(k\) positive factors these polynomials of orders up to \(|\alpha|-1\) are nonzero at exactly \(\min(k,|\alpha|-1)\) orders.
The product trace therefore gives \(\sum_i\alpha_i u_i-u^\alpha\).
Thus \(P_0(u)-P_0(0)\) occurs as the rank of a matrix over a listed division closure.
Tensor with a projection of trace \(1/(mN^d)\) on an independent \(T\) factor and add a projection with trace representing \([P_0(0)/(mN^d)]\).
[Schur realization in C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) now gives exactly \([f(r)]\), without multiplying the residue by any remaining denominator.

For nonconstant \(f\) with all partials nonnegative at \(r\), discard variables on which it is constant as a rational function.
All remaining partials are strictly positive, by algebraic independence and characteristic zero.
Write \(g=f-\lfloor f(r)\rfloor=p/q\) with rational polynomials and \(q(r)>0\).
Then \(0<g(r)<1\) by algebraic independence.
There is an affine polynomial \(a\) over \(\mathbb Q\) such that \(h=a q,\ v=a p\) satisfy at \(r\)
\[
     1/2<h<1,\quad 0<v<1,\quad
          \partial_i h<0,\quad\partial_i v>0
\]
for each remaining variable.
First prescribe \(h(r)=3/4\) and all its first partials equal to a sufficiently small negative number.
A real affine \(a\) has the required value and derivatives by division by \(q\) to first order at \(r\).
Then \(v=hg\) has positive partials by the product rule.
Approximate the affine coefficients by rationals, preserving all the strict inequalities.

The polynomial result and scalar realization provide bounded positive contractions of ranks \(v(r)\) and \(b=2(1-h(r))\).
Realize the latter contraction \(Y\) and an independent projection \(c\) of trace \(1/2\) in one lamp by taking a direct product with \(T\).
In the wreath product by the shift \(t\), form
\[
        Z=(1-c)(1-t cY)^{-1}\, t(1-c)t^{-1}.
\]
Here all lamp coefficients are at the origin.
As in [C2024, the vertical intervals](Yin_C_A2024_v1.md#a-variable-probability-of-closing-an-interval), the commutative observations at the sites give independent copies of the joint spectral law.
Edges with \(c=1\) are open.
Almost surely the intervals are finite, so \(1-t cY\) has an actual affiliated inverse by finite triangular inversion on each interval.
The right projection selects the left endpoint and the left projection selects the right endpoint.
The resulting entry is the product of the \(Y\)-values on the open edges, equal to one for an interval with no open edge.
It is nonzero with conditional probability \(b^l\) given \(l\) open edges.
Thus
\[
            \operatorname{rk}Z
                =\frac14\sum_{l\ge0}(b/2)^l
                =\frac{1}{4h(r)} .
\]
This is the rank of a scalar in the division closure on the list.
Take four copies of its tensor product with the independent contraction of rank \(v(r)\).
The resulting rank \(v(r)/h(r)=g(r)\) gives \([f(r)]\).
This construction uses finite tensor products for the polynomial part and one geometric series of actual interval ranks for the division.

## Current assessment

[Selected decision](#decision-reviewed-signs-of-derivatives)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:15 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact derivative criterion (1) on an arbitrary countable family fixed before the choice of parameters, algebraic criterion (2), rationality of the kernel projection and alternative construction for rational functions. |
| argument | [Argument](#argument) | Generic parameters and analytic zeros, rank inequalities with extra coefficients for every operation, changing thresholds and upper cuts, branches and derivations, and the polynomial and interval calculations in the alternative. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The independent central extensions, (3)–(7) with their fixed rank matrix, specialization comparison and coset estimate. |
| dependency | [C2096](Yin_C_A2096_v1.md#decision-reviewed-analytic-ranks) | Analytic realization on a countable list with auxiliary groups chosen independently of the input ranks. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Simultaneous rational projection realizations for a prescribed countable set of traces under failure. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Embedding preserving the rank monoid and detecting rationality of a kernel projection by the opposite residue. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximum rank of the central torus Laurent matrix with general tracial coefficients. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Fixed word splitting into a sum and stack over the two vertex algebras. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Minimum over projections for the two-row rank, including the maximizing expected support for the nullity. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Trace approximation (9) and the upper cut argument with the change to a variable analytic threshold checked here. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels at a fixed group and parameter-independent word lists are algebraic. |
| dependency | [F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Only Noetherianity from Stacks 00FM for a finite polynomial algebra over a field. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | The relatively computable dense sequence in a nonempty effectively closed affine algebraic set. |
| dependency | [C2011](Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Representatives by scalar ranks, scale before tensoring, and positive and negative higher coefficients for the rational function alternative. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational ranks modulo integers in the alternative. |
| dependency | [C2024](Yin_C_A2024_v1.md#decision-reviewed-many-changes) | Independent observations, triangular inversion on finite intervals and their trace in the alternative. |

### Decision reviewed-signs-of-derivatives

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:22 |
| status | proved |
| reason | I accept (1)–(2) and the rational function alternative after R2065. Given any initial failure, the groups are chosen for the prescribed countable analytic family before selecting the independent ranks. On the resulting group a negative derivative excludes the residue even as the complex coefficients vary. This is a conditional classification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact derivative criterion (1) on an arbitrary countable family fixed before the choice of parameters, algebraic criterion (2), rationality of the kernel projection and alternative construction for rational functions. |
| argument | [Argument](#argument) | Generic parameters and analytic zeros, rank inequalities with extra coefficients for every operation, changing thresholds and upper cuts, branches and derivations, and the polynomial and interval calculations in the alternative. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The independent central extensions, (3)–(7) with their fixed rank matrix, specialization comparison and coset estimate. |
| dependency | [C2096](Yin_C_A2096_v1.md#decision-reviewed-analytic-ranks) | Analytic realization on a countable list with auxiliary groups chosen independently of the input ranks. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Simultaneous rational projection realizations for a prescribed countable set of traces under failure. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Embedding preserving the rank monoid and detecting rationality of a kernel projection by the opposite residue. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximum rank of the central torus Laurent matrix with general tracial coefficients. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Fixed word splitting into a sum and stack over the two vertex algebras. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Minimum over projections for the two-row rank, including the maximizing expected support for the nullity. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Trace approximation (9) and the upper cut argument with the change to a variable analytic threshold checked here. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels at a fixed group and parameter-independent word lists are algebraic. |
| dependency | [F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Only Noetherianity from Stacks 00FM for a finite polynomial algebra over a field. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | The relatively computable dense sequence in a nonempty effectively closed affine algebraic set. |
| dependency | [C2011](Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Representatives by scalar ranks, scale before tensoring, and positive and negative higher coefficients for the rational function alternative. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational ranks modulo integers in the alternative. |
| dependency | [C2024](Yin_C_A2024_v1.md#decision-reviewed-many-changes) | Independent observations, triangular inversion on finite intervals and their trace in the alternative. |
| review | [R2065](../audits/reviews/Yin_R_A2065_v1.md#finding) | Independent review of the analytic zeros, monotonicity on all listed constructions, the upper cut test, both realization arguments, the algebraic extension and the precise dependency scopes. |
