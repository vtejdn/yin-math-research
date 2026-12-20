---
author: Yin
---

# All matrix ranks from the infinitesimal neighborhoods of the prime spectrum

The probability of [C1034](Yin_C_A1034_v1.md#a-spectral-measure) determines the ranks with no loss on squaring central functions.
For arbitrary ranks and a Noetherian parameter algebra we retain, at each point of positive mass, the ranks on all generalized kernels.
These are ranks on rings over Artinian local algebras and they recover the original rank.
This is a reduction to a family of local classification problems.
It does not presume a classification of representations over every Artinian ring.

## Statement

### The primary ranks

Use \(E,K,A,S=E\otimes_K A\), the rank space, \(X=\operatorname{Spec}A\) and its constructible topology as in [C1034](Yin_C_A1034_v1.md#statement).
Assume moreover that \(A\) is Noetherian.
For \(\mathfrak p\in X\) call a normalized Sylvester rank on \(S\) primary at \(\mathfrak p\) if its probability in C1034 is the point mass there.
Equivalently it has value one on \(a\in A\setminus\mathfrak p\) and satisfies \(\rho(a^i)\to0\) for \(a\in\mathfrak p\).

Every normalized Sylvester rank has a unique decomposition
\[
                        \rho=\sum_{\mathfrak p} c_{\mathfrak p}
                                            \rho_{\mathfrak p} ,    \tag{1}
\]
over at most countably many primes with \(c_{\mathfrak p}>0\), \(\sum c_{\mathfrak p}=1\), and \(\rho_{\mathfrak p}\) primary at \(\mathfrak p\).
The weights are the point masses of \(\mu_\rho\).
Extreme ranks are exactly the primary ranks which are extreme in their respective convex sets of primary ranks.

### Local data and their compatibility

Write \(\mathfrak m=\mathfrak p A_{\mathfrak p}\),
\[
         B=E\otimes_K A_{\mathfrak p},\qquad
                  B_j=E\otimes_K(A_{\mathfrak p}/\mathfrak m^j),
                              \quad j\ge1 .
\]
The following gives all primary ranks at \(\mathfrak p\).
Choose unnormalized Sylvester ranks \(\eta_j\) on \(B_j\).
On any left \(B\)-module \(N\) let
\[
                      W_j(N)=\{v:\mathfrak m^j v=0\}.
\]
It is a finite system of central equations, also on modules over any quotient.
In the following rules use the [dimensions of finite projected equations](Yin_C_A0982_v1.md#dimensions-of-projected-equations) at the indicated rank.
For every \(m\)-by-\(n\) matrix \(T\) over \(B\) write \(T_j\) for its reduction to \(B_j\).
Require
\[
   \eta_j(T_j)=d_{\eta_{j+1}}\big(T_{j+1} W_j^n\big),
   \qquad e_j:=\eta_j(I)\longrightarrow 1 .                         \tag{2}
\]
On the right use modules over \(B_{j+1}\) and \(I\) is the ring identity.
Then the primary ranks correspond bijectively and affinely to all such families.
The rank \(\rho_{\mathfrak p}\) extends uniquely by localization to \(B\), and the correspondence is
\[
 \begin{split}
      \eta_j(T_j)&=d_{\rho_{\mathfrak p}}\big(T W_j^n\big),\\
      \rho_{\mathfrak p}(T)&=\lim_j\eta_j(T_j),\\
               0&\le\rho_{\mathfrak p}(T)-\eta_j(T_j)
                                                    \le n(1-e_j).    \tag{3}
 \end{split}
\]
Thus all values on matrices of any bounded input width are recovered uniformly on each primary component.
Each local coefficient algebra \(A_{\mathfrak p}/\mathfrak m^j\) is Artinian, with residue field \(\kappa(\mathfrak p)\).
At level one \(\eta_1\) is just \(e_1\) times the unique residue rank.
Higher levels retain additional data in general.

## Argument

### Atoms and components of the rank

Every nonempty subset of \(X\) has an isolated point in the relative constructible topology.
Indeed choose a prime maximal under inclusion within that subset by the ascending chain condition.
The primes containing it form a clopen subset of \(X\) because the chosen ideal is finitely generated.
This clopen set isolates the chosen point within the subset.

Every regular probability on \(X\) is a countable sum of point masses.
The positive atoms at single points are at most countable.
After subtracting these masses there is a nonnegative regular measure, since compact inner and open outer approximation pass to a smaller finite measure by dominance of the errors.
If the remainder is nonzero its support is nonempty and has full measure.
Indeed the union of open sets of measure zero has measure zero by compact inner approximation and finite subcovers.
An isolated point of that support must have positive mass, a contradiction.

We lift this decomposition to the ranks themselves.
Use the commuting complementary operations \(P_a,Q_a\) of [C1034](Yin_C_A1034_v1.md#splitting-at-one-central-function).
For a finite set \(F_0\subseteq A\) and a point \(\mathfrak p\), form
\[
       u_{\mathfrak p,F_0}
           =\prod_{a\in F_0\setminus\mathfrak p}P_a
                 \prod_{a\in F_0\cap\mathfrak p}Q_a\ \rho .
\]
Its mass is the measure of the corresponding clopen cylinder by inclusion and exclusion, since \(P_aP_b=P_{ab}\).
As \(F_0\) increases these ranks decrease in cone order, meaning that the differences in the decreasing direction are unnormalized ranks.
They converge pointwise to a rank \(u_{\mathfrak p}\) of mass \(c_{\mathfrak p}=\mu_\rho(\{\mathfrak p\})\), by the closed rank axioms and outer regularity at that point.
The limiting rank is below each finite term in cone order.
For every fixed \(a\), once \(a\in F_0\) the complementary choice to the one at \(\mathfrak p\) annihilates this finite term and therefore the limiting rank, by positivity in cone order.
Thus \(u_{\mathfrak p}/c_{\mathfrak p}\) is primary when the mass is positive.

Any finite list of distinct points is separated by some finite \(F_0\).
The corresponding finite terms are different parts of a common splitting and their sum is bounded by \(\rho\) in cone order.
The sum of their limits has the same bound.
Summing over all the positive masses gives (1), because the remaining term has mass zero.
For uniqueness, a primary summand of any proposed decomposition with positive weight is annihilated by each complementary choice at its prime.
This follows from (1) of C1034 and the zero-mass criterion.
Its weighted rank therefore lies below the finite terms corresponding to that prime and hence below \(u_{\mathfrak p}\).
The weights must equal the atomic masses since the formula for the measure commutes with countable mixtures by bounded convergence at each central power.
Equal masses give equality in the cone comparison.
A decomposition of a primary rank is necessarily within its primary set by affinity and extremality of the point mass.
This proves the assertion about extreme points.

### Rank on one annihilator

Full central denominators give the unique extension of a primary rank to \(B\) by [the localization argument of C1020](Yin_C_A1020_v1.md#finite-matching-and-localization).
Even if a denominator is a zero divisor, equality after clearing may be tested after one more multiplication by such a denominator, which has full rank and preserves the matrix value.
The same reasoning applies to each power test of a function in \(\mathfrak m\) after clearing its denominator.

For a rank \(u\) on \(B\) define the rank on the submodule \(W_j\) by (4) of [C1034](Yin_C_A1034_v1.md#subquotients-of-systems-of-equations) with zero lower submodule.
Its matrix value is \(d_u(T W_j^n)\).
All entries of \(B\mathfrak m^j\) annihilate this submodule, so this is a well-defined rank on \(B_j\).
This construction can also start on \(B_l\) for any \(l\ge j\).

There is an exact transitivity property.
If \(i\le j\), passing first to \(W_j\) and then to \(W_i\) is the same as passing to \(W_i\) directly.
To check it, evaluate any projected equation over \(B_j\) by choosing lifts of its coefficients and restricting **all** its inputs and witnesses to \(W_j\).
The resulting formula has the dimension given by the rank on \(W_j\).
Indeed the dimension of the kernel on those columns is the full domain mass minus the dimension of the image there.
Subtract the kernel dimension with the visible coordinates set to zero.
Both differences are exactly the dimensions from [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) for the restricted rank.
Thus the dimension of the restricted image on \(W_i\) is computed on the original module by imposing both annihilator conditions.
But \(W_i\subseteq W_j\) since \(\mathfrak m^j\subseteq\mathfrak m^i\), giving the assertion, including when some of the ranks have zero mass.
This proves the first part of (2) in the forward direction.

Since \(A\) is Noetherian the localized maximal ideal is finitely generated.
Take generators \(a_1,\ldots,a_h\).
If \(h>0\), \(W_{hj}\) contains the intersection of the kernels of the \(a_i^j\).
The primary hypothesis therefore gives \(d_{\rho_{\mathfrak p}}(W_j)\to1\), as in the [simultaneous filtration of C1034](Yin_C_A1034_v1.md#finite-simultaneous-filtrations).
If \(h=0\) the first annihilator is already full.
Restricting the \(n\) inputs to \(W_j^n\) loses at most \(n(1-e_j)\) in image dimension by the projection and kernel identity.
This proves all of (3) and the mass assertion.

### From the compatible family back to the rank

Given (2), pull all ranks back to \(B\).
Their values increase pointwise because a restriction to a submodule cannot increase the dimension of an image.
They have a limit of mass one and the rank axioms pass to the limit.
For \(l\ge j\) the rank on \(W_j\) computed from the \(l\)-th term equals \(\eta_j\) by transitivity.
This comparison is valid on pulling back to \(B\) because the dimension formula uses only ranks of finite matrices on the displayed coefficients.
Those same finite differences are continuous in pointwise convergence, so the limiting rank has precisely the stated rank on \(W_j\).
This also proves the error bound in (3) by input restriction.

Every \(a\in A\setminus\mathfrak p\) is invertible in \(B\), and every \(a\in\mathfrak p\) has \(j\)-th power killing \(W_j\), hence of limiting rank at most \(1-e_j\).
Thus the restriction to \(S\) is primary and its localization is the given limit.
All constructions in (2)–(3) are affine by their dimension formulas and limits.

Finally the finite filtration by powers of \(\mathfrak m\) modulo \(\mathfrak m^j\) has finite-dimensional successive quotients over the residue field, since each ideal power is finitely generated.
This gives finite length and the Artinian assertion.
At level one use [C1023](Yin_C_A1023_v1.md#statement) after normalizing any nonzero mass.
For an example of higher information let \(E=K,\ A=K[x]\).
Use the normalized ranks on a single Jordan block of length two at zero and on the direct sum of blocks of lengths one and three at zero.
Both ranks are primary at \((x)\) with first mass \(1/2\), but their second masses are \(1\) and \(3/4\).

## Current assessment

[Selected decision](#decision-reviewed-primary)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:26 |
| status | open |
| reason | Check countable concentration, the compatibility at all nilpotent levels and the recovery of the original rank. Hypotheses include Noetherianity but no countability or tracial model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Primary decomposition for all ranks, extremality, the affine parametrization at every prime and the error bound in (3). |
| argument | [Argument](#argument) | Isolated points and regular probabilities, projection of rank summands in cone order, localization even at zero divisors, restriction of projected equations and passage through all finite levels. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Probability, commuting complementary operations, subquotient rank and monomial bound. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Dimensions on projected systems, in particular on all inputs and witnesses restricted to an annihilator. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Localization at central functions of full rank. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness over the residue field. |

### Decision reviewed-primary

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:34 |
| status | proved |
| reason | All weights lift uniquely by decreasing complementary parts of the rank. Restriction of every input and witness proves the compatibility and the converse, with uniform control for bounded widths. The attribution raised in the review is supplied by Semadeni at the scope below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Primary decomposition for all ranks, extremality, the affine parametrization at every prime and the error bound in (3). |
| argument | [Argument](#argument) | Isolated points and regular probabilities, projection of rank summands in cone order, localization even at zero divisors, restriction of projected equations and passage through all finite levels. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Probability, commuting complementary operations, subquotient rank and monomial bound. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Dimensions on projected systems, in particular on all inputs and witnesses restricted to an annihilator. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Localization at central functions of full rank. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness over the residue field. |
| support | [Sem63](../audits/literature/Sem63/readme.md#yin) | Attribution to Rudin of atomicity of regular measures on scattered compact spaces, also proved directly in the argument. |
| review | [R995](../audits/reviews/Yin_R_A0995_v1.md#finding) | All of the primary decomposition, restriction to annihilators and converse, including the quantitative estimate. |
