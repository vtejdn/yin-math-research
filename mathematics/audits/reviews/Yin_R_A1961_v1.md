---
author: Yin
---

# Independent review of the Fourier threshold and periodic examples

## Finding

At 2026-12-26T19:07 UTC I found the full statement of [C1994 v1](../../claims/Yin_C_A1994_v1.md#decision-initial) correct, including the two different choices of coefficients, both conclusions for the column and the assertion about the generated group.
I reviewed the fixed mathematics as an isolated agent who had no part in its development.
I formed my findings from the statement, argument, [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and necessary mathematical inputs before checking the selected dependency decisions and their review coverage.
I had no development discussion, drafts, defenses or prior verdict on C1994.
The infinite supports in the examples leave the integral group-ring questions of the Task open for the torsion-free class.

### The endpoint

The Fourier estimates in C1393 allow changes of the lattice coordinates and passage to a common finitely generated subgroup.
At exponent one the derivative ratios used there have divergent reciprocal sum, so a nonzero minor cannot be flat even at a single point.
On a box about a zero, choose the nonvanishing directional derivative of order \(r\) of one real component.
After \(r\) exclusions of length at most \(2L/(3r)\) each, positive length remains in a sublevel set of length \(L>0\).
Thus the divided difference at the selected \(r+1\) points is bounded below by the derivative lower bound divided by \(r!\) and above by \(C_r s/L^r\).
A finite cover gives integrability on putting \(s=e^{-t}\).
For a maximal nonzero minor \(m\) of size \(k\), the rank is \(k\) almost everywhere and the sum of negative logarithms there is at most \(k\log^+\|Z\|-\log|m|\) by the exterior power bound.
The zero matrix has no positive singular mass.

In a cyclic step conjugation preserves the predecessor ring since it sends each lattice carrying a coefficient isomorphically onto another finitely generated subgroup of \(A\).
C509 (1)–(3) allow arbitrary bounded coefficient matrices.
The interval ranks are integral by induction, so their increasing increments stabilize at the global rank and (3) gives a finite lower bound even for a singular rectangular matrix.
Each finite set of quotient labels generates a free abelian subgroup of finite rank, and its preimage suffices by right coset decomposition.

The graph construction of C516 applies to finite expressions over any bounded unital star ring here.
The two equations for the inverse put the output in the initial support and specify its image as the range projection applied to the input.
Hence the kernel of \(D\) on affiliated columns maps onto the graph.
The difference of nullities for \(D\) and its stack with \(J_y\) counts the output dimension even when the auxiliary variables are nonunique.
For the two logarithms the respective stack thresholds at \(e^{-t}\) and \(e^t\) are both \((1+e^{2t})^{-1/2}\le e^{-t}\).
This proves (2) with the input trace.
Dividing the trace by the positive square size preserves finiteness, contradicting C1328 (3) for a commuting pair up to the stated scalar since each truncated cost of a unit is \(o(t)\).

### Return sets, commutation and tails

The shear sends a character label \((m,n)\) to \((m-n,n)\), giving one central generator and the integral Heisenberg relation in each independent factor.
Keeping the old set on the exceptional parameters costs at most \(N^{-2}\) and preserves visits even on short periodic orbits.
Elsewhere no two points in one interval can conflict, and every discarded point has a retained neighbor at distance at most \(N\) along the orbit.
Adding the previous visit bound gives \(2N\).
The disjoint translates bound the good part by \(1/(N+1)\).
Earlier endpoint grids divide the final grid, and the total possible change in slope is at most \(\sum_{M\le N}4M^4=O(N^4)\) over dyadic scales.
Thus even the union of the boundary strips costs only \(O(N^7 N^4 N^{-20})\).
The convolution radii ensure that the earlier cutoff is one throughout the next support.

The centered visit bound kills the last product for \(h_N\), giving the recursion and the nonnegative \(F_N\) of integral one.
In the difference of the two logarithmic increments the mixed terms \(dF_{2N}(x)F_N(y)\) cancel with opposite signs.
The remaining difference telescopes from \(F_1=1\) to zero almost everywhere by summability of the support measures, also after the required translations.
This yields \(f+R_x g=d+g+R_y f\), with the correct sign for left convolution.
The two exponentials are contractions and positive almost everywhere, and the loss of the product dominates \(f\) in the indicated realization.

The support and supremum bounds in (9) force mass at least \(c/N\) above \(cN\) for \(F_N\), by splitting its integral there.
This also works at \(2N\) with adjusted constants.
The sum below scale \(N\) is at most \(C_d N A_N\) by monotonicity and the geometric sum, while the union from scale \(N\) on has measure \(O(1/N)\).
For linear heights the bounding scales are constant multiples of \(\sqrt t\).
For the other heights, \(L A_{L/2}=o(t)\) follows from \(\log A_{L/2}=o(\log t)\) and \(\log L=o(\log t)\), whereas at \(N\ge L\) one has \(N A_N\ge Lt\).
The two dyadic intervals in the proof therefore give (4) without an assumption of bounded successive height ratios.
Both tail orders have divergent integrals.

### Uniform derivatives

For \(r=(1-s^2)^{-1}\), \(w=\exp(\exp r)\) and \(\delta=\min(1,j/w)\), the chosen disk changes \(r\) by \(O(c\delta e^{-r})\), hence \(W\) by \(O(cw\delta)=O(cj)\).
The Cauchy estimate thus retains \(e^{-w}\) at a cost exponential in \(j\).
For \(w\le2\ell(B)\) use \(L(w)\le C_\gamma(1+w)^{\gamma-1}\).
Otherwise \(Be^{-w}\le e^{-w/2}\), and \(\ell(w)\le\ell(j)+\ell(w/j)\) lets \(e^{-w/(2j)}\) absorb the growth in \(w/j\) after taking the \(j\)-th root.
For the density the sum of the two heights works because the common radius is no larger than either individual radius.
The rescaled support area cancels the inverse area for the constant in (12).

Ordered differentiations cost \(N^{20j}\) for the cutoff, at most \((CN)^j\) each for the shear and assignments, and just one \(j!\) for all factorials.
The normalized parenthesis is bounded below by twelve, so \(A_N\psi_M\le s_N/(12d)\) for the relevant cutoff at \(M=N\) or \(2N\).
The two extra powers in \(N^{24j}\) cover the leading size of \(1+R_0 h_M\) and the number of scales.
For \(p\) blocks the ordered sizes give \(j!\binom{j-1}{p-1}/p!\), and \(e^{-S_N/2}(1+S_N)^p\le e^{1/2}2^p p!\).
This verifies (13) with no extra factorial.

On the new support the preceding term uses \(F_N(x)\ge1\) for \(f\) and \(F_{N/2}(y)\ge1\) for \(g\).
Thus each adjacent difference gains \(e^{-6dH}\) with \(H=A_{N/2}\), proving convergence in every fixed derivative norm for either sequence.
For the first sequence the logarithm of \(N^{24}\ell(A_N)^\gamma/\ell(H)^\beta\) is \(-(\beta-\gamma)(\log N)^2+O_{\beta,\gamma}(\log N+1)\).
This controls both height comparisons for any fixed \(1<\gamma<\beta\).
One half of the decay absorbs the remaining \(\ell(H)^\beta\) in the derivative base by the comparison with \(H/j\), leaving a summable factor independent of \(j\).
Only the constants change with \(\beta\).
Consequently one pair works simultaneously for every \(\beta>1\), and smoothness alone gives summable rapid decay for the second pair.

### Periods and length

The reversed row products are \((PQ)^{-1}QP=e^d\) and \(PQ Q^{-1}P^{-1}=1\).
Cyclic conjugation preserves both scalars, giving (6) at the original scale.
The denominator and numerator are affiliated units and the permutations commute, so \(R^6=\mathrm{id}\).
The tensor operations preserve (1) for the first choice.
For the second, subadditivity on the nonnegative losses gives \(J_t(U)=O(\sqrt t)\).
The column dominates \(U\) in squared modulus and C1987 (4) supplies the lower bound for the column with the same input trace.
As a check, in the second position of the first row the entries of \(U,R(U)\) are \(Q,PQ\), respectively.
Both tensors thus have the same right factor \(Q\) in this position with contractive left factors, so the column squared modulus is at most twice the copy of \(Q^*Q\) there.
This agrees with the lower tail order.
For each operator, taking \(L\) large enough that the lower constant times \(\sqrt L\) exceeds the upper constant gives the required lower bound from \(J_{Lt}-J_t\).
The upper bound follows from monotonicity, also for the closed endpoint by replacing \(t\) by \(t/2\).

Doubling commutes with the shears and the dyadic extension is torsion-free and solvable.
Conjugating a partial vector by the doubling letters and adding a signed digit costs bounded length per binary place.
On the original coset the logarithm of the weight in (8) is therefore \(O((e+r)^{1/2})\) for small \(c\).
The intrinsic decay \(\exp(-c_0r/\ell(r)^2)\) for some \(c_0>0\) absorbs both this weight and the polynomial shell count.
For each listed letter \(g\), only \(g\) in its row orbit can send an original label to \(gh\), by projection to the doubling coordinates.
The corresponding coefficient polynomial has a nonzero linear term, and the coefficient at \(h\) stays unchanged.
Avoiding the finitely many zero sets in a small ball gives every generator as \((gh)h^{-1}\).
The invertible left multiplier cancels in the ratio by invariance under \(\alpha\), and finite translation and scalar rescaling preserve (8) after decreasing \(c\).

### Source scope

The six selected decisions below have independent coverage of the relevant statements and arguments in R1348, R452, R459, R1281, R1927 and R1954, respectively.
I checked those bindings and the mathematical uses here.
The disk method, telescoping idea and tensor layout also serve as construction precedents.
Their adaptations are verified above without assuming the earlier examples had the required regular trace or Fourier bounds.
I found no missing substantive source at these interfaces and did not repeat the underlying literature audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1994 v1 statement](../../claims/Yin_C_A1994_v1.md#statement) | All hypotheses and conclusions (1)–(8), including the simultaneous exponent quantifier, distinct second pair, both tails and generation by the support. |
| [Finding](#finding) | [C1994 v1 argument](../../claims/Yin_C_A1994_v1.md#argument) | Whole proof including (9)–(13), the extension and graph steps, visits on all fibers, both logarithmic laws, uniform derivatives, tensor and word length arguments. |
| [Finding](#finding) | [C1393 v1](../../claims/Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Fourier equivalence, stability and absence of flat points at exponent one. The disk method motivates the separate height estimate. |
| [Finding](#finding) | [C509 v1](../../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Rank increments and the stabilized omitted-zero bound for finite intervals with bounded coefficients. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated graph, auxiliary kernel and two stack inequalities with the bounded initial ring substituted. |
| [Finding](#finding) | [C1328 v1](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Equation (3) for normalized traces excludes the relation at the endpoint. The discrete telescoping argument motivates the new shear construction. |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Six-position ratio and cyclic scalar products with bounded injective entries in place of integral numerators and denominators. |
| [Finding](#finding) | [C1987 v1](../../claims/Yin_C_A1987_v1.md#decision-reviewed-adjacent-columns) | Equation (4) for a bounded injective numerator and its next translate on the torsion-free direct power. |
