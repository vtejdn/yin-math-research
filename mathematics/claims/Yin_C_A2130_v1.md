---
author: Yin
---

# Uniform finite subsystems for equations with unrestricted nested powers

Fix the number of variables and the number of operations per equation, allowing an integer power of arbitrary exponent as one operation.
On a free group there is a uniform bound on the number of equations needed to define any simultaneous solution set.
The coefficients in the group can be different in every equation.
The same bound works on all fully residually free groups and eventually on all the selected matching groups.
We then obtain a **single lift of an arbitrary tuple** on which all calculations with the given operation bound have the right equality tests, simultaneously over every choice of integer exponents.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
A finite subsystem on each fixed family, as in [C2125](Yin_C_A2125_v1.md#statement), gives no such cardinal bound by itself.
The proof uses [analytic cell decomposition for sets in the real exponential field](../audits/literature/Loi95/Yin_U001.md#loi95-u001).
We need analytic cells even though each individual equation uses just integer powers.

## Statement

A calculation takes variables and constants from a group as inputs and uses at most \(k\) operations, each a multiplication, inversion or power with any specified integer exponent.
Outputs of earlier operations can be used repeatedly.
The output can also be a single input.
An equation requires the output to equal the identity.
Use only inputs involved in the output, so that apart from the \(d\) variables each equation needs at most \(2k+1\) constant occurrences as inputs to operations or as the output.
There is no common bound on the number of constants across a system.

### Uniform bound

For every \(d,k\ge0\) there is a finite \(N(d,k)\) with both properties below.

1. In a group \(H\) in which every finitely generated subgroup is fully residually free, take any sequence of equations of this form in the same \(d\) variables with constants in \(H\).
   The solution sets in \(H^d\), formed by imposing the equations successively starting from all of \(H^d\), decrease strictly at most \(N(d,k)\) times.
   In particular every system, even infinite, has a subsystem of at most this size with the same solutions.
2. Use the original matching law and events of [C2128](Yin_C_A2128_v1.md#statement), of probability tending to one.
   Eventually throughout those events, the very same assertions hold with \(H=G\) the sampled group.
   The systems, length of the sequence, exponents, coefficients and tested tuples may all be chosen after sampling.

Fully residually free means that each prescribed finite set of distinct elements stays distinct under some homomorphism to a free group.
We will prove the bound first on nonabelian free groups.
We do not claim a numerical estimate on it.

### A simultaneous lift for every exponent

Use the quotient \(\pi:F\to G\) at size \(n\), on the same events.
Fix the number of arbitrary inputs \(g\) in \(G\).
Also allow a fixed number of inputs \(\pi c\) as in [C2129](Yin_C_A2129_v1.md#statement), where the corresponding elements \(c\) in \(F\) have been prescribed.
These can include the original basis letters, words of length at most \(l_n=o(L)\) with \(L\) the girth parameter, and entries computed from them by bounded calculations with arbitrary integer powers.
We can require a given fixed system \(E(g,\pi c)=1\) of ordinary equations, even infinite, provided it holds on the given data.

Eventually for every choice of these data there is a tuple \(u\) with \(\pi u=g\), \(E(u,c)=1\), and
\[
             P(g,\pi c)=1\quad\Longleftrightarrow\quad
                              P(u,c)=1                               \tag{1}
\]
for **all** calculations \(P\) of at most \(k\) operations from these inputs alone, with every choice of integer exponents simultaneously.
The bound \(k\) may even grow sufficiently slowly to infinity.
The restriction to the given inputs in (1) is important since separately prescribed lifts of arbitrary elements need not satisfy their identities.

Take in addition any fixed number of entries obtained from the inputs by any fixed bounded number of operations with arbitrary integer exponents.
For all such resulting markings together, the same \(u\) can be used in the [matrix comparisons (1)–(5) of C2126](Yin_C_A2126_v1.md#statement).
This means uniformity over every choice of the operations, indices and exponents at the given bounds, as well as over all allowed scalar coefficients in each fixed form.
On the free side use exactly the same calculations on \((u,c)\).
The ordinary rank comparison is one-sided for word matrices and defined rational expressions, with the same rationality and ceiling conclusions, and the logarithmic assertion keeps the same integral coefficient budget.
No estimate on the final omitted-zero logarithm follows here.

## Argument

### Integer equations inside real families

We first work with any finitely generated free group, represented faithfully by matrices of determinant one in dimension two over \(\mathbb R\), all nonidentity elements having absolute trace greater than two.
Here is one construction.
Choose distinct pairs of lines in the real projective line, with all lines distinct, and around the two lines for each free generator choose pairwise disjoint nondegenerate closed intervals, leaving part of the projective line uncovered.
Use the matrices diagonal in the corresponding line bases with eigenvalues \(a,a^{-1}\), \(a>1\).
For \(a\) large each signed generator maps the complement of the interior of its repelling interval into the interior of its attracting interval.
This follows in the eigenline coordinates by uniform contraction on a compact set avoiding the repelling line, for the map and its inverse.
A nonempty cyclically reduced word maps the attracting interval of its first letter strictly into its interior, by applying the letters from the right.
Its inverse does the same on the disjoint attracting interval of the inverse last letter.
There are therefore two distinct fixed lines, by the intermediate value theorem on each interval, and the projective map is not the identity.
Its two real eigenvalues of product one have unequal absolute values, giving the strict trace bound.
Cyclic reduction proves the representation assertions.

Treat the \(d\) input matrices as \(4d\) real coordinates \(x\).
Put all slots for the individual constant matrices of one equation and for its exponents into a real parameter tuple \(p\).
There are only finitely many calculation patterns, since each exponent occupies one slot.
We will use two facts for a fixed pattern.

* For each fixed specialization to actual group constants and integer exponents, the equation on group inputs is the vanishing of a list of polynomials in \(x\).
  Use the adjugate for inverse, including for negative powers, and subtract the identity matrix at the end.
  The degrees may be unbounded.
* There is a fixed family \(S\) of pairs \((p,x)\) of the class in [Loi, Definition 1.1 and Theorem 1.5(I)](../audits/literature/Loi95/Yin_U001.md#loi95-u001), allowing finitely many choices of parity.
  For actual parameters, membership on group inputs is exactly the equation.
  Moreover for such a parameter and **every** \(x\) in the corresponding fiber, the polynomial list just described vanishes.

For the second fact, require determinant one on inputs and constant matrices, and impose the graph of each operation with extra real coordinates.
Use ordinary products and adjugates.
At a power with exponent slot \(t\), make a finite choice of the parity in advance.
For base \(M=I\) use output \(I\).
For \(|\operatorname{Tr} M|>2\) take \(\eta=\operatorname{sign}(\operatorname{Tr} M)\) and solve
\[
  \lambda>1,\qquad
  \lambda+\lambda^{-1}=\eta\operatorname{Tr} M,\qquad
  e^z=\lambda,\qquad
  Q=\frac{\eta M-\lambda^{-1}I}{\lambda-\lambda^{-1}} .
\]
Use the output
\[
                 \eta^{\,t\bmod 2}
                       \big(e^{tz}Q+e^{-tz}(I-Q)\big),              \tag{2}
\]
where the displayed remainder denotes just the preselected zero or one.
No other base is allowed at this step.
When \(t\) is the intended integer this is exactly \(M^t\) wherever allowed, by the two eigenprojections of \(\eta M\).
This also explains the second fact for inputs outside the chosen group.
No actual group input is lost by the exclusions.
The same reasoning applies to a power of an earlier power or product.
To see that these are sets of the asserted class, use extra coordinates for all intermediate expressions, including \(tz,-tz\), and impose the final identity.
Products, inverse of nonzero real numbers, sign conditions, exponentials and finite choices are all given by projections of zero sets of polynomials in coordinates and their exponentials.
For example \(u>0\) means \(uv^2=1\) for some real \(v\).
Use sums of squares and products for finite intersections and unions, with separate auxiliary coordinates.
In particular no condition saying that the exponent parameters be integers is imposed in the real families.

### Counting the strict decreases

Start with the single connected real analytic manifold \(\mathbb R^{4d}\) containing the group tuples.
For each equation process each remaining piece \(U\), always a connected real analytic submanifold given as one fiber of a recorded family in the above class.
Use the following two rules.

* If the polynomial list vanishes on the whole piece, keep it unchanged.
  Every actual group tuple there satisfies the equation.
* Otherwise replace the piece by connected analytic pieces partitioning
  \(U\cap S_p\), where \(S_p\) is the fiber for this equation.
  Each such piece has strictly smaller dimension than \(U\).

Indeed in the second case one of the polynomials is not identically zero on \(U\).
A submanifold of the same dimension inside \(U\) would be relatively open, forcing the polynomial to vanish identically by analytic continuation.
For a zero dimensional piece the replacement is then empty.
The group tuples covered after each step are exactly the solutions so far.
Keeping a piece unchanged never requires all its points to satisfy the newer real parameter conditions outside the group.

There is a uniform finite bound on branching at each possible replacement depth.
Inductively there are only finitely many recorded families at the preceding depth, initially one family.
For each such family and each new pattern with parity choices, intersect the two sets with all the old and new parameter coordinates first, followed by \(x\).
These sets are still in the indicated class by the auxiliary variable description.
Apply the [analytic cell decomposition of Loi95, Theorem 1.5(I)](../literature/pdf/Loi95.pdf#page=4) once to each such family of intersections.
Each cell after fixing all parameters gives at most one nonempty connected analytic piece, by the graph and open interval definition in that source and the [fiber argument](../audits/literature/Loi95/Yin_U001.md#loi95-u001).
Record the individual cells in the family space for the next depth.
They too are of the required class, since their graph functions have graphs in that class and inequalities and projection suffice to describe the regions between graphs.
This gives a finite list for the next step, depending on \(d,k\) and depth, with no dependence on the actual parameters.
Here depth counts only replacements on the branch concerned.
There is nothing to record for an unchanged piece.

Each branch has at most \(4d+1\) replacements including disappearance.
Thus there is a uniform finite bound \(N(d,k)\) on the total number of replacements, by using the largest branching bound through those depths in a rooted tree.
If there are no coordinates the same argument starts at a single point.
Whenever the group solution set decreases strictly, some covered group tuple is lost and hence some piece is replaced.
This proves the assertion for finitely generated free groups.
The only decomposition theorem used is the set assertion, accepted at [the stated scope](../audits/literature/Loi95/Yin_U001.md#loi95-u001).

### Witnesses to consecutive strict decreases

A violation gives \(N(d,k)+1\) equations \(P_i=1\) and tuples \(x_i\) satisfying
\[
                        P_j(x_i)=1\ (j<i),\qquad
                        P_i(x_i)\ne1 .                              \tag{3}
\]
Indeed keep just the strictly decreasing steps, with witnesses lost at those steps.
All constants across this finite list and all entries of the witnesses use only one finitely generated subgroup.
If that subgroup is fully residually free, take a homomorphism to a free group preserving the nonidentities in (3) by separating them from the identity.
Its finitely many relevant images use only finitely many free letters.
This contradicts the proved bound, also covering the trivial group.
For an arbitrary system choose successively an equation cutting down the current solutions strictly whenever they do not yet solve the system.
By the bound this stops after at most \(N(d,k)\) choices and gives the desired subsystem.

For sampled groups we need to transfer (3) with its arbitrary integer exponents.
Here and below we use the following observation.
Any **bounded number** of calculations of bounded size on a given tuple at a site may be encoded by a bounded number of ordinary group equations with additional variables.
Use one variable for each computed output, retain the input variables, and write the usual equations for product and inverse.
For the power \(y=v^t\) impose just commutation of \(v,y\) if the given value of \(v\) at the site is nontrivial, and \(v=y=1\) otherwise.
Prescribe all the additional variables at the site by actual computation.
In any free lift of this enlarged tuple solving the ordinary equations, each output again has exactly its computed value on the lifted inputs.
In the nontrivial case the centralizer of the lifted base is cyclic and projects injectively since its image contains an infinite-order element.
The other case is immediate.
This is the [power argument of C2129](Yin_C_A2129_v1.md#calculations-with-powers), now determining values from arbitrary lifted inputs.
The finite set of abstract equation patterns is independent of every exponent.

Apply this observation to (3), treating its group constants as additional variables, using the same variables across the evaluations of each equation.
Include the required equalities of (3).
By C2125 every such fixed finite pattern lifts eventually, uniformly over the finitely many patterns here.
All nonidentities survive projection in the sense that their lifts cannot be identities.
Thus (3) would hold with some constants in \(F\), which is impossible.
This proves part 2 and its subsystem consequence.

### One lift for unboundedly many equations

For the fixed inputs \(g,\pi c\), form the system of all calculations of size at most \(k\) on their slots giving the identity at this tuple.
In this system treat every slot as a variable.
Select a subsystem of size at most \(N(d',k)\) **equivalent over \(F\)**, where \(d'\) is the combined tuple length.
This is possible by part 1, applied to the system so selected even though it depends on the sample.
We need the bound over \(F\) since the desired lift must satisfy the entire system there.

Encode the selected calculations by the preceding observation.
Impose that each selected output is the identity.
Use [C2129 (1)](Yin_C_A2129_v1.md#statement) for these ordinary equations together with the fixed \(E\), keeping the specified coefficients \(c\) in the lift.
Only finitely many possible ordinary systems occur because \(E\) is fixed and only a bounded number of equations and variables have been added.
Thus the lifting assertion applies eventually to every choice.
It gives \(u\) satisfying the selected power equations on \((u,c)\), hence all the true equations by the choice over \(F\).
The converse follows by projection.
This proves (1), and increasing thresholds give a slowly growing operation bound \(k_n\to\infty\).

Take any fixed number of calculated entries of bounded complexity, with arbitrary changes of exponents and pattern at each index.
Any fixed word on this new marking can be computed on the initial tuple within some fixed operation bound.
Thus taking the lifts just obtained for \(k_n\), the two new markings agree on each fixed word identity eventually.
If the uniform matrix assertion failed for these lifts, take a sequence of violations at one positive tolerance and pass to a subsequence on which the projected new markings have a marked limit.
The new free markings then have the same limit and still project to the given ones.
The [convergence and upper bound in C2126 (6)–(9)](Yin_C_A2126_v1.md#the-algebraic-upper-bound-and-equality) apply to **any** such pair of sequences.
The [uniform comparison and cutoff arguments there](Yin_C_A2126_v1.md#uniform-comparison) give the required estimates, a contradiction.
This uses no restriction on the coefficients at a fixed matrix form beyond those stated in C2126 for the respective tests.

In particular the number of powers in an individual word need not bound the number of words one compares.
The bounds here still concern the lengths of the calculations before expansion and the number of distinct input slots.
They do not give a common section on the entire sampled group.

## Current assessment

[Selected decision](#decision-reviewed-uniform-subsystems)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:17 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound for strict decreases and finite subsystems with unrestricted coefficients, eventual transfer, simultaneous (1) with all exponents, and applications to matrix comparisons. |
| argument | [Argument](#argument) | The real representations and families, analytic decomposition with parameters, dimension and uniform branching, (3), power encoding, selection over the free group and common marked limits. |
| dependency | [Loi95 U001](../audits/literature/Loi95/Yin_U001.md#loi95-u001) | Loi, printed Definitions 1.1 and 1.4 and Theorem 1.5(I) with the parameters ordered first. The function assertion in part II is not used. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Lifting fixed systems on the original events for all sufficiently late indices. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Choice of simultaneous events for the prescribed coefficients. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Prescribed lifts of the given entries, torsion-free targets and the encoding of individual power operations. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Comparisons for two sequences with a common marked limit where the free tuples project to the given ones. |

### Decision reviewed-uniform-subsystems

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:21 |
| status | proved |
| reason | I accept the bounds on strict decreases, the uniform finite subsystems and the simultaneous lift, with the matrix comparisons at their stated scopes. The independent reviewer used the primary 1995 statement and the selected decisions for the inputs. I checked the direct coverage in R2094, R2097, R2098 and R2095 for the four claim inputs respectively. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound for strict decreases and finite subsystems with unrestricted coefficients, eventual transfer, simultaneous (1) with all exponents, and applications to matrix comparisons. |
| argument | [Argument](#argument) | The real representations and families, analytic decomposition with parameters, dimension and uniform branching, (3), power encoding, selection over the free group and common marked limits. |
| dependency | [Loi95 U001](../audits/literature/Loi95/Yin_U001.md#loi95-u001) | Loi, printed Definitions 1.1 and 1.4 and Theorem 1.5(I) with the parameters ordered first. The function assertion in part II is not used. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Lifting fixed systems on the original events for all sufficiently late indices. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Choice of simultaneous events for the prescribed coefficients. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Prescribed lifts of the given entries, torsion-free targets and the encoding of individual power operations. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Comparisons for two sequences with a common marked limit where the free tuples project to the given ones. |
| review | [R2099](../audits/reviews/Yin_R_A2099_v1.md#finding) | Independent verification of the full proof including analytic cells, bounds independent of degrees and coefficients and the single lift for all integer exponents. |
