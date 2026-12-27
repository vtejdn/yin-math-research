---
author: Yin
---

# Real derivations and the weighted sum of matrix ranks

## Finding

At 2026-12-27T04:04 UTC I completed an independent mathematical check for Yin of the entire [C2016 v1 candidate](../../claims/Yin_C_A2016_v1.md#decision-initial) dated 2026-12-27T04:02 UTC.
I was a separate review agent with no role in developing the argument.
I formed my findings from the fixed statement and proof, the relevant [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical inputs, without development dialogue, drafts, strategy material or prior verdicts on this candidate.
I then checked the selected decisions and review coverage of the inputs.

The argument establishes the four assertions, the derivative estimate and both additional tests at their stated scopes.
In particular the real criterion detects failure of the subgroup condition without a finite transcendence degree hypothesis.
It leaves open the existence of a nonzero admissible derivation, the extra kernel condition on a general factor and complete deletion for arbitrary finitely generated torsion-free groups.

### The signs and the size of the graph correction

All auxiliary groups through (11) use recursive presentations with torsion-free factors.
In the shift constructions torsion would lie in the restricted direct sum, and the relations of its sites, their commutations and the shift actions can be enumerated.
The prescribed-distance construction in C1093 needs only enumeration of the relations of each marking.
Universality applies to each resulting group separately, including every power of \(U*\mathbb Z\) needed for C2011 (3).
Right coset decomposition preserves the trace, affiliated inverses and kernel dimensions in these embeddings.
In particular the Schur border of a division-closure matrix realizes its rank plus an integer as a group-ring rank on \(U\).

For \(r\) nonintegral and \(n\) inputs, removing \(\lfloor n-r\rfloor\) dimensions leaves \(a=\lceil r\rceil-r\) strictly between zero and one.
The free row in C248 v2 (9) is then injective on the remaining kernel, so the Gram matrix of the stack is an affiliated unit and the compression is a bounded positive scalar.
The block congruences use no restriction on the complex coefficients.
An independent sum of \(k\) positive copies has kernel the tensor product of the kernels, giving \(t_0=a^k\le1/4\) for suitable \(k\).
C429 (1)–(2) applies at every subsequent step, including to a bounded scalar without a positivity assumption.
Multiplication on two independent factors squares the complementary trace after halving.
Thus \(t_{j+1}=t_j(1-t_j/4)\) decreases to zero and
\[
  \frac{dt_j}{dt_0}=\prod_{i<j}(1-t_i/2)
       \le\prod_{i<j}(1-t_i/4)^2=(t_j/t_0)^2 .
\]
Minimality gives \(1-(1-t_j)^{h_j-1}<1/3\), whence \(s_j\le1/3+2t_j/3\le1/2\).
The inequality \(1-t_j\le e^{-t_j}\) gives the claimed upper bound on \(h_j\).
Consequently \(\eta_j>0\) is \(O(t_j)\) for fixed \(r,k\), with the minus sign in (4) coming from \(a\).
The derivative here uses the polynomial with the integer choices fixed.

Each of the four tensor pieces has trace at most \((2/3)^2\).
Applying C429 to its complement therefore gives four nullities summing to \(1/2\).
The free compression and the free conjugate in C248 v2 (9)–(10) give the half projection by actual inverses after the occurrences of \(e_j\).
The number of these occurrences is bounded independently of the size of the expression for \(x_j\).
For each occurrence the affiliated image of \(x_j^*\) is exactly the complement of the kernel module of \(x_j\).
Hence the two equations in C2016 determine \(y\) uniquely, and the remaining freedom is a translate of \(\ker x_j^*\) of dimension \(s_j\).
In an inverse equation \(Ly=u\) the value of \(y\) is unique even when \(L\) itself contains projections expanded by further graph equations.
The auxiliary variables for distinct occurrences are separate.
Projecting the zero-output system to its original inputs thus has image \(\ker T\) and kernel of dimension \(c s_j\).
This proves (6), so the nonnegative derivative of the bordered rank is \(\partial b+c\eta_j\partial r\).
Only for real values does taking \(j\) to infinity immediately imply \(\partial b\ge0\).

### Constants and the ordered comparison

For the first recursive family \(1-a\) changes from injective to zero on killing \(a\).
For the second, the row \((a-1,b-1)\) annihilates \(W\) and has rank one, while \(W_{11}\) is injective by the two infinite-order factors in C465 (4).
Thus the original nullity is one and augmentation to \(4I_2\) makes it zero.
Both families require exactly the positive enumeration of \(I\).
The interval weights sum to \(1/2\), giving nullities \(z_I/2\) and \((1-z_I)/2\).
Their rank derivatives are respectively \(-\partial z_I/2\) and \(+\partial z_I/2\).
Together with (6) this gives membership in \(F\) and (7) for a common fixed bound on the two occurrence counts after doubling.

Opposite ranks sum to an integer, so nonnegativity forces both derivatives to vanish and kills \(F_0\).
For any nonintegral rank algebraic over \(EF_0\), separability and the quotient rule reduce its derivative to a finite linear combination of derivatives of the \(z_I\).
Taking that same rank as the input to (4) gives \(0\le\partial r\le\lambda\partial r\) with one scalar \(\lambda<1\) by choosing \(j\) after all the coefficients.
This forces zero in every ordered target and suffices for the fixed-rank test of C2011 (4).
Integral ranks have opposite residue zero directly.
Comparison with dyadic rationals supplies the digits of a computable irrational.
In the coding on even positions the tail after position \(2i\) is at most \(2^{-2i-1}/3\), so the membership of \(i\) can be recovered after subtracting the earlier digits.
Nondecidable enumerable sets thus give noncomputable generators.

### A single positive value and a single Gram matrix

On a rectangle the first equation copies the \(n\) inputs along the columns and the second gives the prefix sums along each row.
The final values on the right edge are exactly the rows of \(X_\omega\) applied to these inputs.
Thus deactivating that entire edge adds \(\operatorname{rk}X_\omega\) to the block nullity.
Summing origin contributions over the corner positions counts the full matrix trace of each block once, with the two closed endpoints included in each \(P_u\).
Since \(\sum_n nP_u(n)=1\) and \(\sum_m P_v(m)=1-v\), subtracting this averaged nullity from two gives (9), also for a selection correlated with the letters.
For one specified pattern a finite test of the boundaries and the letters for every possible row position removes precisely its weight in (1).
Applying (5) with this pattern's nonintegral rank gives (10) by one finite choice of \(j\).
C1093 supplies an integral matrix of nonintegral rank under the nonintegrality hypothesis on complex ranks, since \(U\) itself is finitely presented and torsion-free.
The letter expansion preserves nullity and changes rank by an integer, so some pattern yields \(\partial g\ge0\), which also handles all integral numerical ranks in (10).

C502 with initial family \(\{U\}\) expresses every rank as a finite rational combination of integral nullities on groups embedding in \(U\).
It follows from (10) that a nonzero admissible derivation has \(h=\partial g>0\).
For each fixed field expression the product and quotient rules give an absolute bound by a finite scalar multiple of \(h\), hence by an integer multiple since \(F\subset\mathbb R\).
These bounds are independent of the derivation for each fixed expression.
The rational cut defining \(L\) is finite on this subspace.
Rational lower and upper multiples of \(h\) with arbitrarily small coefficient gap enclose each input even in a non-Archimedean target.
Sums of the bounds prove additivity, and multiplication by a fixed positive scalar followed by rational enclosure proves \(F\)-linearity.
This positive map takes \(h\) to one, so C2011 yields the normalized real derivation in the required direction.
Conversely a subgroup forces all rank derivatives to vanish, including the case \(F=\mathbb Q\) of integral ranks.

For (3) the integral witness allows rational coefficients throughout the graph after replacing every \(e_j\) by its equations.
The Schur border, clearing denominators and passing to the Gram matrix preserve the derivative of the rank, which is \(h+c\eta_j\partial r>0\) for any nonzero admissible derivation.
Thus the same fixed \(Z\) works for all such derivations.
The cyclic factor has only integral ranks, so C1985 (4) identifies the opposite of this rank on \(U\) with rationality of the kernel projection on \(U*\mathbb Z\).
C1985 (3) retains the integer-rank kernel condition on \(U\) in general.
Taking \(U\) itself to be a free cyclic extension preserves universality and allows the whole free product criterion directly.
The real test also excludes a nonzero derivation when \(g\) is algebraic over \(E\), by separability and (7).

### The derivative of the infinite sum

The random representation in C1093 preserves the trace on the algebra generated by the shifts and the local bits.
Indeed products reduce to a net shift and a diagonal function, with the origin trace zero for nonzero shift and the independent bit expectation otherwise.
The corresponding trace inner products therefore agree on the generated algebra, giving the same tracial representation on its completion and the same affiliated inverse on a square injective matrix.
In particular one can check the inverse and the resulting bounded terminal projection in this representation.

On the interval from a closed site up to the site immediately preceding the next closed one, \(V\) moves forward and cannot cross the next cut.
These blocks are finite almost surely, so \(1-V\) has zero kernel and its inverse is the finite geometric sum on each block without a uniform norm requirement.
The final \(S\) in \(B\) moves the state from the last site to the next closed site.
The projection onto state \(N\) thus accepts exactly the words of length at least \(N\) with every later open symbol good, including all words of length exactly \(N\).
Each accepted input has a distinct terminal site.
Consequently \(BB^*\) is a bounded diagonal projection, constant in the vertical direction, and \(Q_0-BB^*\) selects the complementary right edges.

For \(n>N\) the two closed symbols and the \(n-1\) open symbols give
\[
  (1/4)^2(3/4)^N(1/2)^{n-1-N}
     =\tfrac14(3/2)^N P_{1/2}(n).
\]
The vertical and letter laws stay unchanged.
For each fixed \(N\), (5) applied first to the fair width tail and then to this biased complement gives (11) after letting \(j\) tend to infinity.
Adjoints interchange the two fair tails with multiplicities preserved.
The intersection and union have nonnegative derivatives by finite boundary tests, so the derivative of the part outside the \(N\)-square lies between zero and \(8(2/3)^N\partial g(3/4,1/2)\).
The bound on the derivative of this fixed field element is uniform after normalization.
Finite additivity and the vanishing remainder now give (2) with no assumed continuity of \(\partial\).

### Feasibility, computability and sources

The letter expansion and C502 give countably many generators and hence a countable field despite arbitrary complex coefficients.
Equation (2) bounds each normalized coordinate by its reciprocal weight.
The chosen rational expressions have nonzero denominators at the fixed inputs, so all conditions are closed in finitely many coordinates.
A diagonal subsequence of solutions to increasing finite subsystems gives a simultaneous solution, and the equations for sums and products make the resulting map a derivation with value one at \(g\).
This is an existence test with the actual field relations.

The moment bounds give simultaneous lower approximations to the integral ranks.
Subtracting those for all other terms from upper bounds on \(g\) recovers any one pattern uniformly, since the nonnegative sums of the other terms increase to their total.
In the reverse direction the majorant \(n2^{-m-n-2}\) after summing each shape has a computable tail.
Under the subgroup hypothesis C446 yields increasing lower approximations to a rank and an opposite rank whose limits sum to a fixed integer.
These are individual computations, and C1093 supplies the separate passage to uniform integral computations under the nonintegrality hypothesis.

Finite presentation gives the upper Turing bound \(0'\), and the prescribed-distance words test the halting set after one fixed embedding, giving the lower bound.
For algebraicity over \(E\), clearing denominators at a simple root preserves nonvanishing of the derivative there.
On a sufficiently short rational isolating interval the derivative has a positive absolute lower bound stable under small changes of the parameters.
The resulting root displacement is bounded by a fixed multiple of the parameter error, so the stated truncation and bisection suffice.
The finitely many digit vectors change only linearly often in \(n+1\), including a possible initial change from zero after increasing the constant.
The halting oracle finds the last change of every capped program.
At stage \(i\) the excluded interval has length \(4^{-i}/8\), strictly less than the gap \(4^{-i}/2\) between the extreme quarters.
The nested choice therefore separates a \(0'\)-computable real from every real algebraic over \(E\), without asserting it is a rank.
Finally the multiplication law of C248 v2 is computable with the halting oracle for this \(I\), whereas its commutator would enumerate the complement of \(I\) under an embedding into any finitely presented group.
The word problem comparisons in C429, C446 and C503 consequently supply no such embedding from the degree bound alone.

I found no missing substantive source for these uses.
I checked the selected decisions against the statement and argument coverage of [R355](Yin_R_A0355_v1.md#conjugacy-orbit), [R1978](Yin_R_A1978_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R371](Yin_R_A0371_v1.md#recovery-in-overgroups), [R201 v2](Yin_R_A0201_v2.md#all-real-nullities), [R1050](Yin_R_A1050_v1.md#finding), [R407](Yin_R_A0407_v1.md#finding), [R445](Yin_R_A0445_v1.md#finding) and [R388](Yin_R_A0388_v1.md#computable-traces).
In particular R355 checks Chiodo's Theorem 3.9 for countably generated recursive presentations, and R1050 checks the integral detection input.
I reused those source checks and checked [R446](Yin_R_A0446_v1.md#finding) for the comparison with C503.
This review covers the applications of the fixed inputs, without a fresh audit of their entire underlying literature or a completion review of A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2016 v1 candidate](../../claims/Yin_C_A2016_v1.md#decision-initial) | Fixed input selection dated 2026-12-27T04:02 UTC and the roles of the nine dependencies and one comparison. |
| [Finding](#finding) | [C2016 v1 statement](../../claims/Yin_C_A2016_v1.md#statement) | All four assertions, (1)–(3), scope of deletion, tail estimate, finite systems and computability implications. |
| [Finding](#finding) | [C2016 v1 argument](../../claims/Yin_C_A2016_v1.md#argument) | Whole proof through (4)–(11), real normalization, the two limit arguments, all finite and oracle tests and the separation examples. |
| [Finding](#finding) | [C413 v1](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence and full recursive scope of the torsion-free universal group. |
| [Finding](#finding) | [C2011 v1](../../claims/Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Powers via separate embeddings, ordered derivation criterion and (4) at an individual rank. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur rank increments, (3)–(4), cyclic factor, kernel projections and the extra condition on a general factor. |
| [Finding](#finding) | [C429 v1](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving bounded inputs of nullity at most one half by actual inverses and shifts, and the individual overgroup comparison. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | (8)–(10) for free rows, scalar compression and the projection, and (3)–(4) for the final commutator. |
| [Finding](#finding) | [C1093 v1](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral detection, affiliated graph dimensions, recursive markings, random traces, rectangles, letter expansion, moments and individual to uniform computability. |
| [Finding](#finding) | [C465 v1](../../claims/Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Only the torsion-free Promislow group and (4) with rank one and augmentation of rank two. |
| [Finding](#finding) | [C502 v1](../../claims/Yin_C_A0502_v1.md#decision-reviewed-integral-list) | Exact rational span using integral nullities on finite products and free cyclic extensions. |
| [Finding](#finding) | [C446 v1](../../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Individual lower semicomputability with arbitrary complex coefficients and scope of overgroup recovery. |
| [Finding](#finding) | [C503 v1 statement](../../claims/Yin_C_A0503_v1.md#statement) | Comparison only with the word problem bounds for supplementary groups and the distinction from descent. |
