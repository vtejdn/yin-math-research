---
author: Yin
---

# Independent review of the logarithmic bound for sparse products in C2043 v1

## Finding

At 2026-12-27T07:03 UTC I found the full statement and argument of [C2043 v1, initial decision](../../claims/Yin_C_A2043_v1.md#decision-initial) correct under both alternatives.
I reviewed for Yin in a separate context and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, drafts or prior verdict on C2043.
The estimate is uniform for a prescribed \(b\) under the stated hypotheses.
It supplies neither such a multiplier nor a bound for \(b\) on arbitrary templates.

### Selecting the progression

In the square commuting case, injectivity gives the expansion in C2040 (2) for the first power of \(A\).
In either case, refining a progression by a common multiple \(L\) of the collision exponents replaces \(g_i^n S_i\) at \(n=t+Lu\) by \((g_i^L)^u g_i^t S_i\).
One residue still has infinitely many selected times.
Equal new directions can be merged, and equal positive powers of any two remaining ones would already have forced a merger.
Two matches of the same pair of right labels at different times would give equal powers by multiplying the later equality by the inverse of the earlier one.
This also separates the finite enlargements in (5), permitting comparison after right multiplication by \(X^p\) without commuting \(A\) past \(X\).
There are finitely many support patterns, so one occurs infinitely often and disjointness gives (6) for the whole matrix.

### The common step and the dimension

Each constraint on the iterates is rational linear on the finite row space.
Their defining functionals span a finite-dimensional space, so intersection commutes with complexification.
The forward orbit from the start of (5) lies in the first intersection and eventually reaches its stable image.
There the direct sum acts invertibly and a single reduction modulo an odd prime gives a common \(q\), independent of every row, coordinate and starting time.

For a complex initial vector the rationally independent scalars in its coordinate expansion separate the rational sequences at every zero.
For each such sequence, after clearing denominators the \(j\)-th summand of \(F_N\) has all coefficient orders at least \(j-j/(P-1)\ge j/2\).
A nonzero value of order \(c\) at an integer bounds the minimum coefficient order from above by \(c\) once that value is interpolated.
All terms added beyond \(2c+2\) leave the normalized reduction unchanged.
If its degree is \(e\), then \(e+1\) distinct integer zeros in one sufficiently long truncation give a monic divisor of degree \(e+1\) over the local ring by monic division.
Reduction preserves that degree even for repeated residues, a contradiction.
Thus the infinitely repeated pattern forces all excluded coordinates to vanish along the same progression, regardless of gaps.

The second intersection is invariant under the injective \(T_i^q\), hence its restriction is bijective.
Its dimension is at most \(k|B_i|\) because it consists of rows on \(B_i\), irrespective of the number of rows of \(A\).
Its full integral lattice is mapped into itself, giving nonsingular integral blocks, with no surjectivity on the lattice required.
Taking adjoints sends the row action to left multiplication by \((X^*)^d\) followed by a right unitary translation.
The coefficient Hilbert norm therefore bounds all eigenvalue moduli by \(M^d\), independently of the chosen lattice basis.

### The two traces and the logarithm

Iterating (7) gives \(Z^jD=DX^{dj}\), so every power kernel lies in \(\ker D\).
In the other direction the complex row spans imply \(D\xi=0\Rightarrow AX^{r+pa}\xi=0\) at one fixed late time.
Injectivity gives a common stabilization exponent and the stable kernel carries a nilpotent restriction.
The two support projections of \(D\) have equal summed trace \(h\le m\).
C1504 applies to the bounded rectangular intertwiner without a closed-range assumption.
Consequently the complementary compression of \(X^d\) has Brown measure of mass \(h\) dominated by that of \(Z\).

Constant unitary triangularization leaves diagonal blocks \(\lambda g_i^q\), each with spectral law of mass one on radius \(|\lambda|\).
For these normal blocks the spectral law satisfies the Brown potential formula directly by functional calculus.
Invariant-corner additivity counts each diagonal occurrence, including repetitions.
There is no zero mass on this side, and the nilpotent corner contributes exactly \((k-h)\delta_0\) by the power formula.
The missing radial measure is positive of mass \(m-h\), with logarithmic integral at most \(d(m-h)\log M\).
Subtracting it from \(\log|\det Q|\) and dividing by \(d\) gives (3).
For \(m>0\), bounding the other \(m-1\) factors in the determinant gives the lower radius \(M^{1-m}\ge M^{1-kb}\) after taking roots.
There are at most \(m\) positive radii.
The empty stack forces nilpotence and both sides of the first estimate in (3) vanish.

When the first two kernels agree, the stable kernel is already \(\ker X\).
On its orthogonal complement the Gram operator of \(X\) exceeds that of the compression by the positive Gram of the off-diagonal block.
The regularized trace comparison in C2040 (4) applies here independently of its multiplier hypothesis.
Decreasing the regularization to zero gives the omitted-zero logarithm on the left and the full logarithm of the compression on the right, with a common upper bound for the logarithms.
For injective \(X\) the off-diagonal block disappears and \(h=k\), yielding (4).
The entrywise coefficient sum bounds the operator norm and all loss coefficients are nonnegative, also when \(M=1\).

### Source scope

I checked the invoked arguments and the coverage in [R2007](Yin_R_A2007_v1.md#review-bindings) and [R1463](Yin_R_A1463_v1.md#review-bindings), reusing their independent checks of the unchanged inputs.
I used HS07 U002 at its recorded scope for Theorem 2.7 and Propositions 2.15 and 2.24 with normalized corner measures rescaled by their traces.
I did not re-audit the original HS07 proofs.

The recurrence argument is a form of the Skolem–Mahler–Lech theorem.
For attribution I checked the theorem on p. 417 and the progression argument in §2 on p. 418 of Christer Lech, [*A note on recurring series*](https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/6892-11512_2007_Article_BF02590997.pdf#page=1), Arkiv för Matematik 2 (1953), 417–421.
The scalar coordinates satisfy a characteristic-zero recurrence by the characteristic polynomial.
Lech states eventual periodicity of the zero set and discusses the vanishing of a whole progression in the algebraic case.
C2043 proves its uniform choice of step and the complex-vector extension locally.
This attribution supplements the text and adds no mathematical premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2043 v1 statement](../../claims/Yin_C_A2043_v1.md#statement) | Both alternatives, stabilization, zero mass, radial domination with multiplicities, radius bounds and the logarithmic estimates (3) and (4). |
| [Finding](#finding) | [C2043 v1 argument](../../claims/Yin_C_A2043_v1.md#argument) | Whole proof including (5)–(7), the simultaneous progression, rational spaces, lattice, rectangular supports, missing mass and singular logarithm. |
| [Finding](#finding) | [C2040 v1](../../claims/Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | Expansion for the single commuting injective multiplier and the regularized Gram comparison under equality of the first two kernels. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Rectangular support compressions, equality of Brown measures, their mass and domination by the target measure. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential including zeros, power pushforward and invariant-corner additivity with inherited trace weights. |
