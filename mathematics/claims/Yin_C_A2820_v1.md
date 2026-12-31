---
author: Yin
---

# A stationary coordinate with many independent sheet arrays at every table prime

On [S49](../strategies/Yin_S_A0049.md) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), augmentation folds all the sheets in [C2815](Yin_C_A2815_v1.md#at-a-single-table) together.
To measure which augmented kernel vectors lift over the modular group ring, we arrange a second specialization with much larger ranks.
The same group and the same character work for every table prime.

## Statement

In [C1108](Yin_C_A1108_v1.md#statement) with the original weights or [C2801](Yin_C_A2801_v1.md#statement) with all grid weights equal to one, one can retain all the assertions, including the circuit cost, with the following additional property.
Write \(H\) for the group, \(z=\zeta\) for its central generator and use the parameters
\[
  d=20,\quad s=\lfloor P^{1-10^{-9}}\rfloor,\quad R=\lfloor P^{10^{-6}}\rfloor,
       \qquad S=32PR+1,\qquad n_0=R S s^{d+1}.
\]
Take one copy, a chosen prime \(p\mid Q\) and its table \(g\).
Use \(U_g,V_g\) of [C1108 (10)–(13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), including the correction positions, before any common multiplier.

There is a homomorphism \(\chi:H\to\mathbb Z\) with \(\chi(z)=0\), common to every prime and copy, such that on applying \(h\mapsto x^{\chi(h)}\) and reducing modulo \(p\), over the rational function field \(\mathbb F_p(x)\) we have
\[
         \operatorname{rank} U_g,\ \operatorname{rank}V_g
              \ \ge\ \left\lfloor\frac{p}{2s-1}\right\rfloor S s^{d+1}. \tag{1}
\]
The bound holds at the main positions alone.
At augmentation before reduction the character specializes at \(x=1\).
Over \(\mathbb F_p\) those same main parts have rank at most \(S s^{d+1}\) by C2815.
The ratio of the two bounds tends to infinity.

## Argument

### Directions with first coordinate zero

Use \([a]=\{0,\ldots,a-1\}\).
In the [partitions of C1108 (5)](Yin_C_A1108_v1.md#partitions-and-their-incidence-graphs), every point \((t,y)\) has \(y\in[16P]^d\).
Set the first coordinate of each off-diagonal direction to zero by choosing all three dyadic parameters zero for that coordinate.
Use the original random choices in the other \(d-1\) coordinates.
On every line the first coordinate \(y_1\) is now fixed, also for the diagonal lines.

We check the cost of achieving the link conditions.
A simple cycle of length \(2j,\ j=2,3\) in either incidence graph has all its points at the same \(y_1\).
As in C1108, consecutive lines must have different colors so all \(j\) colors are distinct.
Each direction prescribed by two points on a line is unique at its prime since the two time coordinates differ and \(N<p\).
This holds for both choices of \(N\) by [C2801](Yin_C_A2801_v1.md#line-identities-and-integral-division).
For a fixed endpoint block, a fixed list of off-diagonal colors and specified points, the probability of satisfying the prescriptions is at most \(C P^{-(d-1)j}\) by the original three-prime bound, using independence across ordered pairs.
The point lists number at most \(C P^{1+dj}\), allowing \(O(P)\) choices for each time and each remaining spatial coordinate and one common \(y_1\).
With a diagonal color the bound on point lists gains \(P^{-(d-1)}\) since two remaining spatial vectors must agree, compensating for the missing direction test.
Thus, with \(h\) the prime count, the expected total number of cycles on both sides is at most
\[
           C P R \sum_{j=2}^3(1+hR)^j P^j
                       =O(P^{7+4\cdot10^{-6}})=o(P^8).
\]
Choose a realization by finite search and delete every off-diagonal line on any such cycle, just as in C1108.
There are \(O(P^8)\) deletions and the required graph conditions hold.

The [routing construction](Yin_C_A1108_v1.md#moving-rows-to-line-coordinates) has zero displacement in the first coordinate on every actual route.
Use only the routes with first wrap bit zero and omit translations in this coordinate.
This preserves all input and output positions for the assigned paths and keeps \(y_1\) unchanged at every step.
The bit formulas and offsets in the other coordinates, the box bounds and the separate computations for each step are unchanged.
All other estimates of C1108 or C2801 apply with the same \(d\), line length, coefficient sizes and bound on deleted lines.
In particular the change makes no increase in the number of routing roles or in the sizes of the scalar arrays.

### The character on the auxiliary edges

Put \(\tau(y_1)=\lfloor y_1/(2s-1)\rfloor\).
Give both kinds of point edges at block \(\rho\in[R]\) and point \((t,y)\) the value \(\rho\tau(y_1)\) independently of the sheet and the copy.
Give \(z\) value zero.
Every off-diagonal line edge from \(u\) to \(v\) has value \((v-u)\tau(y_1)\) and every diagonal edge has value zero.
These assignments satisfy [C1108 (6) and (7)](Yin_C_A1108_v1.md#triangles-and-interpolation).

In the [off-diagonal organization of C1108](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), each of the two positions paired in (19) or (20) includes the common index \(w\).
This index records the blocks and the spatial coordinate before the step in (19) or the intercept in (20).
In either case its first spatial coordinate is the one on the line by the stationary routing.
Each auxiliary vertex in [C1110 (1)](Yin_C_A1110_v1.md#statement) serves a single position across copies.
We can thus give the two kinds of auxiliary edges the values \(u\tau(y_1)\) and \(v\tau(y_1)\) at their respective positions.
For each assigned pair the difference is exactly the value of its line edge, verifying all the auxiliary face equations.
Unused positions require no equation.
These are all the relations besides centrality, so we have defined the homomorphism on the full group.
The matching and cost argument of C1110 uses only the position and link properties retained here.

### Separating the intervals

Reduce at \(p\) and apply \(\chi\) as in the statement.
Use only main positions.
For \(U_g\) undo the sheet permutation on the output at each block \(\rho\).
For \(V_g\) take the ordinary transpose after the field specialization and undo the corresponding output permutation.
By the sheet stacks in C1108 each resulting map is a direct sum over the \(S\) sheets.
For one fixed sheet the column at an active point \((t,y)\), in the array of outputs over \(\rho\), is respectively
\[
  \begin{split}
       &\big((Q_g/p)w_p x^{-\rho\tau(y_1)}
                                        A_{g,(t,y)}^{\mathsf T}\big)_\rho,\\
       &\big(x^{\rho\tau(y_1)}c_t A_{g,(t,y)}^{\mathsf T}\big)_\rho ,
  \end{split}
\]
where \(A_{g,(t,y)}\) is the grid row in C1108 (8).
Indeed the shift in either stacked map sends input sheet \(j\) to \(j+p\rho\), and the main point translations occur as \(a^{-1}\) and \(b\).
The mask on the first map is one at active points.
The scalar \((Q_g/p)w_p\) is a unit at \(p\) by [C1108 (3)](Yin_C_A1108_v1.md#parameters-and-the-split-weights).

Restrict \(t,y_2,\ldots,y_d\) to \([s]\).
The weighting \(c_t\) is then one in the equal-weight version or a signed binomial coefficient of order \(N-1<p\), nonzero modulo \(p\).
For \(y_1\) take each whole interval of length \(2s-1\) starting at a multiple of \(2s-1\) in \([p]\).
For fixed \(t,y_2,\ldots,y_d\), the entries in the varying grid direction are \(f(y_1-b_1)\) for \(b_1\in[s]\).
They are polynomials of degree at most \(2s-2\) by [C1108 (8)](Yin_C_A1108_v1.md#triangles-and-interpolation) and the factorials are units.
They are independent by their evaluations on \([s]\).
Evaluation on any one of these intervals is injective on the whole polynomial space of that degree because the residues are distinct.
The other grid coordinates are unit vector entries.
Hence each interval supplies the full span of dimension \(s^{d+1}\) in the grid, tensored with its vector \((x^{\pm\rho\tau})_\rho\).

There are \(\lfloor p/(2s-1)\rfloor\) such intervals, at most \(R\) eventually since \(P/s=O(P^{10^{-9}})\).
Their vectors are independent by the Vandermonde determinant at the distinct monomials \(x^{\pm\tau}\), with the same sign throughout each matrix.
The sheet sum now gives (1).

## Current assessment

[Selected decision](#decision-reviewed-stationary-coordinate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:23 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of both arithmetic constructions with a simultaneous lower bound on both specialized ranks at every prime. |
| argument | [Argument](#argument) | One stationary direction, the short cycle count, motion of coordinates, character and sheet separation. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | All unchanged construction estimates and the actual incidence, routing, auxiliary assignments and sheet formulas. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | New length, weights and matching estimates. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | One position per auxiliary label across copies and the use of the two translations. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | Augmentation comparison on the main arrays. |

### Decision reviewed-stationary-coordinate

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:26 |
| status | proved |
| reason | I accept the proof. Only one extra choice of the fixed coordinate occurs in a short cycle, and the same coordinate can be read from either auxiliary position. The Vandermonde separation applies to both arrays with opposite signs in the sheet exponents. Thus the enlarged ranks occur at the same primes and copies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of both arithmetic constructions with a simultaneous lower bound on both specialized ranks at every prime. |
| argument | [Argument](#argument) | One stationary direction, the short cycle count, motion of coordinates, character and sheet separation. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | All unchanged construction estimates and the actual incidence, routing, auxiliary assignments and sheet formulas. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | New length, weights and matching estimates. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | One position per auxiliary label across copies and the use of the two translations. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | Augmentation comparison on the main arrays. |
| review | [R2809](../audits/reviews/Yin_R_A2809_v1.md#finding) | Independent review of the preservation of the construction and costs, the character and the two rank estimates. |
