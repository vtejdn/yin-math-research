---
author: Yin
---
# Four observations of a rational function at an atom

For a single selfadjoint operator, adding a value at one point can either split a mass into two independent parts or force the mass to be read from the original law.
The distinction is whether the reciprocal off that point is also adjoined.
Exact matrix ranks can put weight at a point with multiplicity greater than one.
A tracial law cannot, and a logarithmic observation imposes a further restriction on the accumulation of its simple weights.

I developed this comparison for Yin on 22 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It complements [the state calculation of C1198](Yin_C_A1198_v1.md#statement).
Here the four observations are exact rank, the tracial law with no moment requirement, the logarithmic potential and a state evaluated on the marked systems.

## Statement

### Two pairs of algebras

Take \(x=x^*\) of infinite compact spectrum \(K\subset\mathbb R\) and let \(F\) be the atoms of its faithful trace law.
Write \(I\) for the isolated points of \(K\), so \(I\subseteq F\).
Use the algebras \(D,R,B_D,B_R\) of [C1198](Yin_C_A1198_v1.md#algebras-and-states).
Treat the following two pairs \((A,C)\) together.

| Pair | \(S\) | \(J\) |
| --- | --- | --- |
| \(D\subseteq R\) | \(F\) | \(F\) |
| \(B_D\subseteq B_R\) | \(K\) | \(I\) |

Thus \(A\) is the ring of complex rational functions without poles on \(S\).
Passing to \(C\) adjoins \(p_a=\mathbf1_{\{a\}}(x)\) for \(a\in F\), and \((x-a)^\dagger\) for \(a\in J\), where a relative inverse has value zero at its pole.

### Exact matrix ranks

Use normalized Sylvester matrix ranks without a requirement on the involution.
A rank \(r\) on \(A\) has weights \(w_{a,j}\ge0\), \(a\in S,\ j\ge1\), on the normalized complex matrix ranks obtained from
\[
                        \mathbb C[t]/(t-a)^j ,
\]
using multiplication on this space of dimension \(j\).
Their sum is at most one with countably many nonzero terms.
The remaining weight is on the rank over \(\mathbb C(t)\).
All such weights occur and are unique.
In particular
\[
                   w_{a,1}=1-2r(x-a)+r((x-a)^2).
\]
The complete test and parameters for an extension \(\widetilde r\) to \(C\) are
\[
 \boxed{
 \begin{aligned}
    &r(x-a)=r((x-a)^2)\qquad(a\in J),\\
    &s_a=\widetilde r(p_a)=w_{a,1}\qquad(a\in J),\\
    &0\le s_a=\widetilde r(p_a)\le w_{a,1}\qquad(a\in F\setminus J).
 \end{aligned}}                                                     \tag{1}
\]
The last parameters are arbitrary and independent.
Together \(r\) and the \(s_a\) give the full pointwise topology on extensions, allowing the base rank to vary.
Thus for \(D\subseteq R\) this is a closed face with unique extension.
For the bounded pair the image is again a closed face, but the fibers can be nontrivial.

### Tracial laws and logarithmic potentials

Use [quadratic points with the normalization of C1078](Yin_C_A1078_v1.md#what-the-points-are), with no moment hypothesis.
The laws on \(A\) are the probabilities \(\nu\) on \(\mathbb R\) whose **atoms** all belong to \(S\), without a restriction on the diffuse part.
Every one extends.
The data for the extension to \(C\) are the traces \(s_a\) of the \(p_a\), with
\[
             s_a=\nu(\{a\})\quad(a\in J),\qquad
             0\le s_a\le\nu(\{a\})\quad(a\in F\setminus J).          \tag{2}
\]
The topology on \(A\) is weak convergence of probabilities.
On \(C\) add convergence of every \(s_a\), **including** the forced ones.

Now use instead [zero-scale-continuous tracial valuations](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), that is, the potential
\(\mathrm t\log(I+M^*M)/\log 2\) of the represented matrices.
Put
\[
         L_\infty(\nu)=\int\log(1+t^2)\,d\nu(t),\qquad
         L_a(\nu)=\int_{t\ne a}\log(1+|t-a|^{-2})\,d\nu(t).
\]
On \(A\) additionally require
\[
               L_\infty(\nu)<\infty,\qquad
               L_a(\nu)<\infty\quad(a\in\mathbb R\setminus S).
\]
On \(C\) require in addition
\[
                            L_a(\nu)<\infty\quad(a\in J).            \tag{3}
\]
The topology in each case adds convergence of every required integral.
If \(J\ne\varnothing\) the image of restriction on these potentials is a proper dense face.

An exact rank above is induced by a tracial affiliated law precisely when \(w_{a,j}=0\) for every \(j>1\).
Then it can be induced by such a law with the indicated finite logarithmic potentials precisely when the required integrals are finite for the subprobability
\[
                               \sum_{a\in S}w_{a,1}\delta_a .        \tag{4}
\]
For \(C\) this assertion uses a rank already satisfying (1) with the specified values \(s_a\).
For the full pair the positive weights in (4) of any rank induced by a law with these potentials form a scattered set.
Conversely any countable scattered subset of \(F\) can be the set of positive weights for such a law, using suitably chosen masses.
For the bounded pair every subprobability (4) meets its required logarithmic tests.

### Marked states

For the bounded pair the quadratic bilateral valuations on \(B_D\) are probabilities on \(K\).
On \(B_R\) add precisely (2), and use the same weak and coordinate topologies as above.
For the full pair \(D\subseteq R\) the marked states instead obey [the inverse power tests of C1198](Yin_C_A1198_v1.md#algebras-and-states).

In particular, take \(K=\{0\}\cup[1,2]\) with an atom at zero and the rest of the original probability diffuse with full support on \([1,2]\).
For the bounded pair the marked state spaces are identified by an affine homeomorphism.
The exact image excludes even the normalized rank of a Jordan block of size two at zero.
Every tracial law without moment assumptions has a unique extension, but the inverse of restriction is not continuous.
The logarithmic image excludes some tracial laws already having finite logarithmic observations on the smaller algebra.

## Argument

### Reading the exact ranks

The generating description of \(C\) follows from [C1198](Yin_C_A1198_v1.md#algebras-and-states) by partial fractions.
Each rational pole at an allowed exceptional point uses powers of its relative inverse plus the prescribed finite correction.
The scalar specialization of [C1016 (1)–(5)](Yin_C_A1016_v1.md#decision-reviewed-weighted-realization) over the coefficient field \(\mathbb C\) gives the weights on \(\mathbb C[t]\).
Its irreducibles are \(t-a\) with \(a\in\mathbb C\).
The generic term there is the field rank since a complex polynomial matrix attains that rank outside a finite set and the auxiliary circle law is diffuse.
The local term is multiplication on the indicated quotient, equivalently a Jordan block up to similarity.
All possible weights also give ranks directly by taking sums of the corresponding normalized ranks.

Restriction from \(A\) to polynomials determines the rank because one can clear a common denominator by an invertible scalar matrix.
A factor \(x-a\) with \(a\notin S\) must have rank one, forcing zero weights at that point.
Conversely all remaining representations extend since their denominators are invertible.
At \(a\in S\) the defect of the \(k\)-th power of \(x-a\) from rank one is
\[
                         \sum_j w_{a,j}\frac{\min(k,j)}{j}.
\]
This gives the formula for \(w_{a,1}\) and shows that equality of the first two ranks means vanishing of the weights with \(j>1\) at that point.

For a finite set \(E\subseteq F\) the central idempotents \(p_a\) for \(a\in E\) and \(q=1-\sum_{a\in E}p_a\) split every matrix rank into the sum of the ranks on these components.
For example for complementary idempotents \(p,q\), the block scalar matrix with diagonal \(p,p\) and off-diagonal \(q,q\) is its own inverse and conjugates \(\operatorname{diag}(M,0)\) into \(\operatorname{diag}(pM,qM)\), using the two appropriate sizes for rectangular \(M\).
The part on \(p_a\) is \(s_a\) times evaluation rank since the corner is just \(\mathbb C p_a\), by ordinary elimination.
Thus \(s_a\le w_{a,1}\), by the nonnegative weight left on the complement, normalizing that part if it is nonzero.
For \(a\in J\), \(x-a\) is invertible on \(1-p_a\).
This gives equality in the first two lines of (1).

Conversely keep the generic weight by discarding finite exceptional values in rational functions.
For each remaining weight at \(a\in S\setminus J\) one may use the rational part in the local quotient of length \(j\), since that part has no pole there.
For a length-one weight at \(a\in F\setminus J\), split off the prescribed amount \(s_a\) to use actual evaluation in place of evaluation of the rational part.
At \(a\in J\) put all the weight, necessarily of length one, on actual evaluation.
These are ring homomorphisms since the rational part is uniquely determined by the infinite original support, even after finite exceptions.
They give the desired extension.

For uniqueness, write a matrix \(M\) over \(C\) by its rational part \(H/d\) with polynomial matrix \(H\) and a common polynomial denominator \(d\).
Choose a finite \(E\subset F\) including all corrections and all zeros of \(d\) in \(S\), the latter chosen to lie only in \(J\).
Then \(qd\) is a unit in the \(q\) corner.
Consequently
\[
           \widetilde r(M)= r(H)+\sum_{a\in E}s_a
                    \big(\operatorname{rk}_{\mathbb C} M(a)
                                  -\operatorname{rk}_{\mathbb C} H(a)\big).
\]
This proves uniqueness given the stated data and proves the topology.
The image is a closed face since the first equalities of (1) saturate the rank inequalities for products.

### Measures and the split at a point

By [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) we may work with affiliated tracial laws.
On \(A\) the image of \(x\) is selfadjoint.
All rational evaluations are forced by spectral calculus, and an inverse of \(x-a\) exists precisely when the spectral law has no mass at the real pole \(a\).
This gives exactly the laws specified for \(A\).

The projection \(p_a\) is dominated by the spectral projection at \(a\), by multiplication by \(x-a\).
For \(a\in J\) it equals that projection by the relative inverse equations.
All the generators commute, including their adjoints.
More explicitly, on the \(a\)-eigenspace with \(a\in F\setminus J\), the action of any element is by its actual value on \(p_a\) and its rational part on the complement in that eigenspace.
There are no other choices since all elements use just finitely many of the generators and corrections.
This proves (2).
It also realizes the laws on a scalar measure space by splitting each such atom into masses \(s_a,\nu(\{a\})-s_a\) with these two evaluations and using ordinary functional calculus elsewhere.
This construction works for any prescribed choices of those numbers.

For the topology, convergence of the quadratic observations implies weak convergence of the law of \(x\) by [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms), and convergence of the traces of the \(p_a\) by testing those projections.
Conversely an observation involves a fixed finite set of rational functions and corrections.
The scalar matrix expression for that observation is uniformly bounded in value, by the trace bound on the positive contraction in the [quadratic formula](Yin_C_A1078_v1.md#what-the-points-are).
The evaluation on the rational part is continuous outside its finite set of real poles, including at the regular points where a correction was specified.
The corrections at these regular points are accounted for by the converging \(s_a\).
At a pole in \(J\), remove the whole point mass from each measure, since its weight is \(s_a\), and add back the actual evaluation there.
At a pole outside \(S\) all measures have zero mass.
The remaining measures converge weakly and the finite discontinuity set is null for their limit.
Hence the integrals converge, by cutting out small intervals around those finitely many points with continuous cutoffs and then shrinking them.
This uses no condition on atoms varying outside the fixed list.

### Finiteness and topology for logarithms

By [C1186 v2, item 3](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), the zero-scale-continuous potentials require finite positive logarithmic moment on every algebra element.
Apply this first to \(x\), ordinary inverses at the allowed real poles and relative inverses at the exceptional ones.
These give exactly the listed tests.
Conversely \(x\), these inverses, the bounded nonreal resolvents and the projections generate the two algebras as applicable.
At every scalar evaluation,
\[
  \log\det(I+M^*M)
       \le C_M\left(1+\log(1+t^2)
                  +\sum_{a\in E}\log(1+|(t-a)^\dagger|^2)\right)   \tag{5}
\]
for the fixed finite real pole list \(E\) of an expression, where the inverse at zero is taken to be zero.
Indeed the entries are sums of products of the generators, the positive matrix norm is bounded by the sum of squared entry moduli for \(M^*M\), and all exceptional assignments are finite.
This gives sufficiency.

Convergence of potentials implies convergence of the indicated integrals by their generator evaluations.
It also implies convergence of the preceding quadratic laws.
For an explicit argument the function of \(u>0\) given by
\[
                        \mathrm t\log(I+u M^*M)
\]
is concave and differentiable with derivative \(\mathrm t M^*M(I+u M^*M)^{-1}\), by the scalar derivative bounded by \(1/u\) at that argument and local domination.
Pointwise convergence to a potential gives convergence of these derivatives at every positive \(u\) by the upper and lower secant inequalities.
At \(u=1\) these give the empty-background quadratic observations.
They imply convergence of the quadratic laws by [C1078](Yin_C_A1078_v1.md#what-the-points-are).

Conversely assume convergence of those laws and all the required integrals.
For every summand of the majorant (5) its bounded truncations have convergent integrals, by the same weak convergence and atom argument as above.
Subtracting the truncated integral from the converging whole integral gives arbitrarily small limiting upper bounds on the integral excess at high truncation levels.
Since there are finitely many summands, the same holds for the left side, using
\((\sum_i h_i-nL)^+\le\sum_i(h_i-L)^+\) for \(n\) nonnegative summands.
Bounded truncations on the left again have convergent integrals.
This proves convergence of the potentials.

The image defined by (3) is a face by nonnegativity.
For density let \(\sigma\) be normalized Lebesgue measure on \([0,1]\), which has finite values in all the displayed tests.
Let \(h(t)\) be the sum of any **finite** list of the newly required integrands, with their values zero at the respective omitted points.
Truncate \(\nu\) to \(h\le N\) and replace the removed mass by the same mass of \(\sigma\).
For the full, possibly countable list \(J\), one must make all tests finite simultaneously.
Enumerate its integrands \(h_i\) and choose positive constants \(\alpha_i\) with
\[
                            \nu\{\alpha_i h_i>2^{-i}\}<2^{-i}.
\]
This is possible since every \(h_i\) is finite pointwise.
By the tail sum bound, \(h=\sum_i\alpha_i h_i\) is finite almost everywhere.
Use this \(h\) in the truncation just described, also using a finite sum when \(J\) is finite.
The resulting laws satisfy every test, and converge on every integrable required function of the base law by dominated convergence on the retained part and the fixed finite integrals of \(\sigma\).
Their weak convergence follows in the same way.

For properness take \(a\in J\).
Mix uniform probabilities on
\([a+e^{-2^j},a+2e^{-2^j}]\), \(j\ge1\), with weights \(2^{-j}\).
There are no atoms.
Every logarithmic pole away from \(a\) has finite integral, since all but finitely many intervals stay at a positive distance from such a fixed pole and an individual interval has integrable logarithmic singularities.
But \(L_a\) is infinite.
This proves properness.

### Ranks seen by laws and the marked comparisons

Every affiliated law gives just the length-one weights of its atoms on \(S\).
Indeed the rank of \(x-a\) equals that of every positive power, and its defect is the mass of the atom.
For the converse use (4) and assign any remaining probability to \(\sigma\).
This gives the required ranks, also on \(C\) after the prescribed splitting.
It proves both necessity and sufficiency of the logarithmic tests on (4) for a realization with the indicated potentials.

For the full pair, to see scatteredness, suppose a nonempty subset of positive weights has no isolated point.
Its closure is a perfect compact set.
For every positive integer \(n\) the union of the relatively open intervals
\[
                 |t-a|<\exp(-n/w_{a,1})
\]
over that subset is dense there.
There is a common point of these unions outside the countable set \(F\), by the nested ball argument of [C1198](Yin_C_A1198_v1.md#possible-positive-weights).
For this argument to contradict **a required** logarithmic test, the point must be among its allowed poles.
Here \(S=F\), so the point has a required pole test even on \(D\).
The selected weights force arbitrarily large individual contributions to this logarithmic integral, a contradiction.
Conversely the construction of weights for a nonempty scattered set in C1198 gives all the inverse power tests, hence all the required logarithmic ones.
For the empty set use \(\sigma\).
For the bounded pair each required pole is either at positive distance from \(K\) or isolated in \(K\), so (4) always passes.

On \(B_D\) states extend to the norm closure by [C1194](Yin_C_A1194_v1.md#automatic-boundedness), hence are probabilities on \(K\) by continuous functional calculus, polynomial density and the representation of positive linear functionals on \(C(K)\).
The same boundedness applies to \(B_R\), which is inverse-closed since every ambient bounded inverse is its affiliated inverse.
The spectral and splitting argument above now works in the bounded representation of the commutative algebra.
Conversely the two evaluations at split points and the ordinary values on \(K\) are all bounded by the original operator norm on every individual element.
For the extra evaluation at a nonisolated atom, approach it by support points avoiding the finite corrections.
This bounds the rational part there as well.
Integrating the two kinds of values thus gives the states with the specified splittings.
The topology follows by the same atom argument or by compactness of the state space and the continuous coordinate maps to the stated Hausdorff space.
The quadratic bilateral correspondence follows from C1194.

Finally in the example \(F=I=\{0\}\).
For marked states the mass at zero varies continuously on measures on \(K\) because zero is isolated there.
For unmarked laws take diffuse probabilities uniform on \([1/n,2/n]\) tending weakly to the point mass at zero.
All are permitted on \(B_D\), also for \(n>2\), but their unique extensions have \(s_0=0\) instead of the limiting point law's \(s_0=1\).
The exact and logarithmic assertions follow respectively from (1) at \(a=0\) and the properness construction.

## Current assessment

[Selected decision](#decision-reviewed-observations-at-atoms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:52 |
| status | open |
| reason | I submit the classifications of extensions, their pointwise topologies and the tests for which exact points can also be represented by laws with finite logarithmic potentials. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both inclusions, all four observations, extensions, topology and example. |
| argument | [Argument](#argument) | Length weights, splitting of atoms, logarithmic integrals, rank realizability and bounded states. |
| dependency | [C1198](Yin_C_A1198_v1.md#statement) | One-variable algebras, full marked state tests and construction of weights on a scattered set. |
| dependency | [C1016](Yin_C_A1016_v1.md#decision-reviewed-weighted-realization) | Polynomial rank decomposition over the complex scalar field. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Affiliated tracial laws, normalization of observations and topology from the empty background. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Weak convergence of the scalar law. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Zero-scale-continuous tracial valuations and finite positive logarithms. |
| dependency | [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | State extension to the norm closure and correspondence for bounded states. |

### Decision reviewed-observations-at-atoms

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:57 |
| status | proved |
| reason | Length-one weights bound each possible split. Adjoining the reciprocal forces the whole mass and the exact rank test, while the logarithmic comparison requires an additional inverse logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both inclusions, all four observations, extensions, topology and example. |
| argument | [Argument](#argument) | Length weights, splitting of atoms, logarithmic integrals, rank realizability and bounded states. |
| dependency | [C1198](Yin_C_A1198_v1.md#statement) | One-variable algebras, full marked state tests and construction of weights on a scattered set. |
| dependency | [C1016](Yin_C_A1016_v1.md#decision-reviewed-weighted-realization) | Polynomial rank decomposition over the complex scalar field. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Affiliated tracial laws, normalization of observations and topology from the empty background. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Weak convergence of the scalar law. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Zero-scale-continuous tracial valuations and finite positive logarithms. |
| dependency | [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | State extension to the norm closure and correspondence for bounded states. |
| review | [R1150](../audits/reviews/Yin_R_A1150_v1.md#finding) | All four observations on both pairs, extension tests and their topologies, realizability and examples with the six direct inputs. |
