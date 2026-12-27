---
author: Yin
---

# Opposite rank residues and approximations with many changes

## Finding

At 2026-12-27T05:00 UTC I completed an independent review for Yin of the full [C2024 v1 candidate](../../claims/Yin_C_A2024_v1.md#decision-initial) dated 2026-12-27T04:57 UTC.
I was an isolated reviewing agent with no role in developing the argument.
I formed my mathematical judgment from the fixed statement and proof, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs, without drafts, development discussion, strategy records or previous verdicts on this candidate.
I then checked the selected decisions and review coverage of the seven direct dependencies.

The proof establishes (2), its consequences for kernel projections and the weighted rank test, and the strict extension of \(E\) at the stated change bound.
The example separates fields before adjoining \(F_0\).
The result leaves open whether the actual weighted rank satisfies the sufficient condition and whether complete deletion holds for arbitrary finitely generated torsion-free groups.

### The marked groups and the interval calculation

The HNN lists of C447 are free after projection to the two free generators, including for the trivial marking.
Solving the conjugation relations expresses each marked element by the same word for every input group of the given marking length.
Killing either endpoint and the marking leaves the other endpoint infinite cyclic.
For a new vertex the amalgam of its incident groups therefore retracts onto the free group on its neighbors by killing the new generator.
In the old graph the same neighbors belong to one vertex family, which generates a free retract by killing the opposite family.
These two injections justify the next amalgamation even in the presence of cycles in the bipartite graph.
An isolated vertex simply supplies a free factor.
Normal forms preserve all earlier pair groups, and finite cyclic subgroups fix vertices of the amalgam trees, excluding torsion.

Left translation preserves \(s^{-1}t\), and positivity of its reduced word, including the empty word, is decidable.
Hence the free group acts on the union by automorphisms, with recursively enumerable relations for the extension.
Torsion projects trivially to the acting group and is already excluded in the union.
Conjugating \(y_1\) by \(v_w\) gives \(y_{v_w}\), so the pair \(b_1,y_{v_w}\) carries the prescribed marking.
For a letter \(x^{-1}\) the equation \(x u_{\rm new}=u_{\rm old}\) supplies an invertible pivot just as for \(x\).
The graph lift and its coordinate inverse are bounded equivariant maps on kernels.
This proves (5) with integral coefficients and a fixed size, since inclusion preserves the group trace by right coset decomposition.

The two shifts preserve the product bit law, with the horizontal shift fixing the vertical line bits.
Distinct plane sites and the line use separate lamp factors.
The coefficient group commutes with these and with the lattice shifts.
Nonzero net shifts have trace zero, so the trace on polynomials agrees with the expected origin trace as in C1093.
To check the affiliated inverse, decompose by the projections onto sites in vertical intervals of height \(j\).
They sum to the identity since \(\sum_{j\ge1}j2^{-j-1}=1\), and they reduce \(A S c\) because no open edge crosses an interval boundary.
On the \(j\)-th projection the \(j\)-th power of \(A S c\) vanishes.
The finite inverse sums thus give a two-sided affiliated inverse, with no uniform norm requirement.
Between bottom and top only the term of degree \(j-1\) survives, with one good-site test at each site, also for \(j=1\).
Consequently \(R\) is a direct sum of partial isometries of norm at most one.
The resulting \(Q\) is the top indicator of the all-good event, obtained also by bounded truncations in \(j\).
This justifies applying the trace representation to the bounded horizontal system and its kernel projection.

Given a top of height \(j\), different columns close independently with probability \(p_j=2^{-kj}>0\).
This gives finite horizontal intervals almost surely for each \(j\), hence simultaneously on the countably many rows.
For an interval starting at \(a\) with \(l\) open edges set \(P=V_{a+l-1}\cdots V_a\), with \(P\) the identity for \(l=0\).
The second output at the left cut sets \(\zeta_a=y\xi_a\).
With \(u=\xi_{a+l}\), propagation gives \(\xi_a=P^{-1}u\) and \(\zeta_{a+l}=PyP^{-1}u\).
The first output at the right cut now gives precisely the pencil of (5).
The lift has norm \(\sqrt{2(l+1)}\,\|u\|\), so the kernel dimensions agree even for a singleton.
Each closed edge assigns its two outputs to different adjacent blocks, while the other rows force zero inputs.

The reversed word is still uniform, independently of the cuts.
Each possible start relative to the origin has probability \(2^{-j-1}p_j^2(1-p_j)^l2^{-l}\) for the specified height and word.
Summing the origin diagonals over those starts gives the full block trace once.
Indeed \(\sum_l(l+1)2^l\omega_l=\sum_j2^{-j-1}=1/2\), the total top probability.
Nonnegative summation proves (6).
For the unweighted block count the inner geometric sum instead gives \(p_j\), yielding total mass \(M=1/[2(2^{k+1}-1)]\).

### The two signs and the allocation of words

The cyclic generator has no fixed vector before it is killed.
In C465 (4) the annihilating row has rank one and the upper left entry of the matrix is injective, so the \(2\times2\) matrix has nullity one.
Killing both generators gives \(4I_2\), with nullity zero.
Both families require only the enumeration of \(I\).
For input sizes \(N_1,N_2\) the resulting ranks are \(N_1-z_I\) and \(N_2-M+z_I\), respectively.
The lamp groups, shifts and coefficient groups admit recursive presentations by enumeration of site relations, commutations and shift actions, and remain torsion-free by projection to the acting group.
C413 therefore permits a separate embedding into \(U\) for each construction.
The bit law fixes each numerical rank independently of the auxiliary projection and the initial nonintegral rank.
For fixed \(k,Y\) the number of occurrences in C2016 (6) is bounded independently of \(i\), since the entire vertical inverse uses one fixed expression.
The derivative of the bordered rank there is \(\partial b+c\eta_i\partial r\).
Thus (4) applies and gives membership in \(F\) and the two bounds in (7), with opposite signs because \(M\) is rational.

Expanding the binomial in (3) gives a finite rational combination of geometric sums of ratios \(2^{-1-k(2+h)}\) for \(0\le h\le l\).
For \(l\ge1\) the chosen \(p_j\) is at least \(2^{-k}/(1+l)\) and \((1-p_j)^l\ge (1+1/l)^{-l}\ge e^{-1}\).
The corresponding term proves the lower bound in (8), and every summand for length \(l+1\) is at least a quarter of its predecessor.

The eventual rounding error satisfies \(|a_n-2^nx|\le2\), so \(|d_n|\le 2+4=6\).
Clamping preserves this limit and each change costs at most twelve unit steps.
The initialization and both adjacent precisions are covered by \(b_n\) after enlarging \(C'\), since \(\delta<\epsilon\).
The two sign counts are separately enumerable and \(\sum_n b_n2^{-n-1}<\infty\).
Telescoping \(2^{-n-1}d_n=2^{-n-1}a_{n+1}-2^{-n}a_n\) gives (9), since \(2^{-n}a_n\to x\).

Write \(\alpha=2+1/k\).
The first greedy quotient is bounded because \(2^{l_n-n}\le 2(1+n)^{-\alpha}\) and \(l_n\le n\).
Every later digit is at most three by the strict remainder inequality and (8).
The remainder goes to zero.
For sufficiently large \(n_0\) each eligible \(n\) satisfies \(n/2\le l_n\le l\), hence \(n\le l+\alpha\log_2(1+2l)\).
Below \(l/2\) the demand is \(O(2^{l/2}+l)\).
Above that cutoff it is bounded by a constant times
\[
     l+2^l(1+2l)^\alpha l^{-2-\delta}=o(2^l)
\]
since \(1/k<\delta\).
These bounds are uniform on further increasing \(n_0\), so all lengths can be accommodated.
Integer power comparisons compute the cutoffs, and each word's allocation requires only finitely many rational calculations.
Enumerating occupied slots and their assigned words gives two enumerable sets, allowing independent reuse across signs.
The finite constants, including \(a_{n_0}\), may be fixed for the individual real without an algorithm for finding stabilization times.

### Derivations and strict inclusion

For each fixed nonintegral \(r\), (7) and (9) give the asserted bound for every \(x\in\mathcal B\) with the same sequence \(\eta_i\).
Taking real limits gives vanishing for real admissible derivations.
In an ordered target nonnegativity kills both ranks in each integral sum and hence kills \(F_0\).
For a nonintegral \(r\) as in (2), the minimal polynomial has nonzero derivative at \(r\).
Its coefficients involve only finitely many \(x_\alpha\) over \(F_0\), so the quotient rule gives the stated finite linear combination.
Using this same \(r\) for the estimates gives \(0\le\partial r\le\lambda\partial r\) with one scalar \(\lambda=\eta_i\sum_\alpha |a_\alpha|C_{x_\alpha}<1\).
This forces zero in the ordered space by a finite comparison.
Each \((U*\mathbb Z)^m\) embeds in \(U\), as required in C2011 (3), so its ordered criterion gives (2).
Integral ranks have opposite residue zero directly.
The cyclic factor has only integral ranks, so C1985 (4) gives the projection assertion on the free product.
If some rank is nonintegral and \(g\) is algebraic over the indicated field, separability forces all real admissible derivations to vanish at \(g\).
C2016 would supply one taking value one there if the monoid failed to be a subgroup.
In the all-integral case the monoid is already trivial.
The subgroup criterion of C1985 gives deletion on \(U*\mathbb Z\).

C2016 obtains the linear change bound from finitely many truncated enumerable digit lists and a simple root in an isolating interval.
The derivative there stays bounded away from zero under sufficiently small perturbations, so a fixed number of extra digit positions suffices at every precision.
In particular \(E\subseteq\mathcal B\).
For each capped program in C2024 there are at most \(C_e(n_e+1)+1\) constant stretches including initialization.
An increment leaves the sum more than \(2\cdot2^{-n_e}\) above that output, so later increases cannot trigger another increment on the same stretch.
The total contribution is at most \(4n_e^2 2^{-n_e}\le2^{-e-2}\).
If the limit were strictly within the trigger distance of the final output, the rule would eventually require another increment.
Every linear-change approximation occurs with enough allowance even for its first move from zero.
Thus the limit avoids every real algebraic over \(E\).

Keeping the contributions with \(n_e\le2n\) from the full stage simulation gives at most \(\sum_{l\le2n}l^2=O(n^3)\) changes.
The omitted tail is \(O(n^2 2^{-2n})\), eventually below \(2^{-n}\).
Fixed rational values at the finitely many remaining precisions suffice, and the polynomial change bound meets (1).
The computable increasing rational sums have infinitely many strict increases since their limit is transcendental over \(E\).

### Source coverage

I found the sources adequate for these uses.
I checked the direct decisions below against the relevant arguments and independent findings [R355](Yin_R_A0355_v1.md#conjugacy-orbit), [R1983](Yin_R_A1983_v1.md#finding), [R389](Yin_R_A0389_v1.md#rank-jumps), [R1050](Yin_R_A1050_v1.md#finding), [R407](Yin_R_A0407_v1.md#finding), [R1978](Yin_R_A1978_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding).
In particular I used R355's check of Chiodo, arXiv v4, Theorem 3.9, p. 6, for the countably generated scope.
I relied on the recorded checks of the underlying sources without a fresh audit of their entire proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2024 v1 candidate](../../claims/Yin_C_A2024_v1.md#decision-initial) | The input selection dated 2026-12-27T04:57 UTC and the uses of its seven direct dependencies. |
| [Finding](#finding) | [C2024 v1 statement](../../claims/Yin_C_A2024_v1.md#statement) | All hypotheses and conclusions, including (1)–(2), real constants, the weighted rank test, projection and deletion consequences and strict enlargement over E. |
| [Finding](#finding) | [C2024 v1 argument](../../claims/Yin_C_A2024_v1.md#argument) | Whole proof through (3)–(9), both group encodings, the affiliated inverse and stationary trace, allocation, ordered comparison and the increasing diagonal example. |
| [Finding](#finding) | [C413 v1](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for countably generated recursively presented torsion-free groups, applied separately to the auxiliary groups and finite powers. |
| [Finding](#finding) | [C2016 v1](../../claims/Yin_C_A2016_v1.md#decision-reviewed-real-derivations) | Admissibility, uniform fair projection cost (4)–(6), the normalized real test at g and linear change count for algebraic elements over E. |
| [Finding](#finding) | [C447 v1](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Uniform two-generator embeddings, endpoint retractions and amalgams, and the triangular pencil (5) including inverse letters. |
| [Finding](#finding) | [C1093 v1](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Product bit and shift representation, interval output assignments, plane lamps and the unnormalized stationary block trace. |
| [Finding](#finding) | [C465 v1](../../claims/Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Torsion-free Promislow group and (4) only, with rank one before augmentation and rank two afterwards. |
| [Finding](#finding) | [C2011 v1](../../claims/Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Powers hypothesis (3) and ordered derivation criterion (4) for the negative residue of a specified rank. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Free product rank monoid and (4), rational kernel projection and the subgroup criterion for complete deletion on the free cyclic extension. |
