---
author: Yin
---

# Independent review of the simultaneous comparison on a finite table

## Finding

At 2027-01-02T02:36 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the full statement and argument of C3006 v1 against the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The initial inputs were the fixed mathematics and the cited interfaces below, without proposer discussions, defenses or prior findings on the proof.
I find the simultaneous estimates (1)–(2), the conditional bound (3), the prescribed model transfer and (4) valid.
The cubic application holds for every permitted table in the evaluation group of C2957.
The distinction between that group and an arbitrary overgroup matters for the phrase “any list and table as above”.

### The group in the cubic application

For either orientation \(Z\) in [C2957](../../claims/Yin_C_A2957_v1.md#two-templates), the [square selection of C2956 (4)](../../claims/Yin_C_A2956_v1.md#the-changed-graph) applies to \(Z,Zs^{e_j-e_i}\) when \(s^{e_j-e_i}\) belongs to the evaluation group \(\Delta\).
It is nonidentity by infinite order and distinct exponents.
Right multiplication of both blocks by \(s^{e_i}\) conjugates the sum of their Grams and preserves its trace logarithm.
The selected square is injective, so its Gram has \(v=\mathcal P/k\ge0\) in the size convention of C3006.
The full Gram dominates it.
Replacing \(X\) by \(g(X)\) increases the sum in order, and division by two costs \((\log 2)/2\).
This proves (3) and the cubic constant since \(R\le10\).

If “any list and table” includes arbitrary \(s\) outside \(\Delta\) after extending the coefficient group, the cubic conclusion in that reading is false.
Use the [injective divergent evaluation of C2957](../../claims/Yin_C_A2957_v1.md#transfer-to-the-original-questions) in \(\Gamma=\Delta\times\mathbb Z\), with \(s\) generating the second factor and \(H=\langle s\rangle\).
The regular law is unchanged by the right coset decomposition.
Sending \(s\) to rotation through an irrational multiple of \(2\pi\) gives \(q=\infty\), so use exponents \(0,1\) and the singleton family \(\{g\}\).
Now \(s\) commutes with \(X\), so \(v(2X)=-\infty\) and
\[
 D=\tfrac12\log R-v(\max(X,\kappa I))\longrightarrow+\infty
 \qquad(\kappa\downarrow0).
\]
Injectivity ensures that the limit counts exactly the original infinite loss.
Thus I certify the application with the C2957 group understood, excluding this wider quantifier.
The two torsion-free reductions and the single divergent example remain available in their stated groups by using the free generator \(a\) and tables inside its cyclic subgroup.

### Simultaneous construction and lattice indices

On \(d/k\) copies the [real projections in C2870 v2](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) have summed trace one, hence probability \(1/d\).
They reduce every \(f(X)\) even at a split atom, so the off-diagonal compressions vanish and the diagonal identity coefficients are the indicated cell means.
The [full approximation in C2919](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) applies in the free product for \(d\ge5\).
Taking identity coefficients contracts the normalized square norm, giving a simultaneous error at most \(2R\) times the word error as in [C2967](../../claims/Yin_C_A2967_v1.md#balanced-selections-approximating-a-sorted-diagonal).

The [phase laws of C2967](../../claims/Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label) are invariant under the eigenvalues of \(P\), including the finite case by \(P^q=I\).
For fixed arcs with null boundaries the unmatched proportion tends to zero, contributing at most four times that proportion to the squared norm.
The [matching in C2972](../../claims/Yin_C_A2972_v1.md#stability-and-the-prescribed-table) therefore works with one conjugation of the whole table.
Realification doubles both real targets, and \(P_a^{e_i}\) cancels against its inverse on the identity factor.
Repetition and a common permutation preserve the [balanced identity selections](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes).
Right composition by the final dyadic powers and left group shifts implement (1) exactly.
The additional conjugation error is at most \(2R|e_i|\) times the error on \(L\), also for negative powers.

Fix the real tuple and operator tolerance before applying [C2962 (2)](../../claims/Yin_C_A2962_v1.md#simultaneous-approximation).
Every defect in [C2966](../../claims/Yin_C_A2966_v1.md#the-two-differences) has length at most three, so the same amplification controls the individual binary index differences through \(l,N_0\) and their finite defect sum.
Only those differences have this bound.
The transfer itself allows repeated residues.

### Mixtures and tensor powers

For \(r\ge1/2\) the [pair derivative of C3005](../../claims/Yin_C_A3005_v1.md#bounding-the-regular-volume) is nonpositive by inverse order against \(K_j\), retaining that same maximal letter on both sides.
The endpoint \(r=1\) is exact.
For \(r\le1/2\) the antipodal coupling gives distinct labels almost surely.
Both lower bounds use \(K_i\ge G_i\), and only the \(G_i\) need equal laws for \(D_*\le D\).

The [cycle of C3005](../../claims/Yin_C_A3005_v1.md#anticommuting-matrices-on-a-cycle) gives multiplicity \(h2^{h-1}\) per cell.
Different residues give anticommuting involutions even when the two means of \(f_j\) reverse order.
The squared coefficient of the selected involution is \(r^2(A-B)^2/4\), and all others contribute at most \(ru w^2\).
The stated lower product bound follows since \(w^2\le\min(z^2,(1-z)^2)\le2z^2(1-z)\) and \(C\ge z\).
The quarter logarithm accounts for equal multiplicities and the half trace logarithm.
The model width \(D_{*,d}\) is at most \(D_*\) by concavity of log on each cell of the normalized opposite-pair average.
The two volume intervals thus have a common limiting upper endpoint and widths at most \(D\), costing \(D\) once.
Finite uniform nets, the common lower bound, [sorting in C1192](../../claims/Yin_C_A1192_v1.md#area-between-tails) and C2972 give uniform list convergence without ordering the functions.
The single-letter error is bounded by that list error for every reference letter.
Product probabilities give sums of volumes by tensor factorization.

For (4), the inverse sandwiched by \(I\otimes T_i^{1/2}\) has norm at most \(1/\kappa\) even for singular \(T_i\), by interchanging the two products of a factor and its adjoint.
The invertible total ensures differentiability throughout the segment as in [C2961 (8)](../../claims/Yin_C_A2961_v1.md#shifted-real-volumes).
Grouping by one position gives total coefficient at least \(\kappa^{N-1}I\).
Division by \(N\) cancels the number of replacements for any path distribution, comparing the finite model to the transferred tuple only.

Finally the maximum \(M_B\) ignores zero weights and bounds the constant-path term below by retaining one summand.
The centered logarithms meet the [spectral tail estimate of C3005](../../claims/Yin_C_A3005_v1.md#removing-a-constant-choice-in-all-tensor-positions) separately.
Passing from their uniform average to the sum costs \((\log m)/(2N)\).
The two maxima differ by at most the single-letter error, and the two residuals lie in the same interval starting at zero.
This yields one copy of the displayed remainder for all \(N\ge1\), including the constant case \(\kappa=R\).
The [functions of C2951 (4)](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) have a common positive floor on each finite list.
No uniform floor as precision increases or conclusion on the original lower bounds follows.

I found no missing direct source for these deductions within the indicated scope.
I checked the cited project results for applicability, taking their upstream mathematics as given without independently auditing their source proofs or the entire Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3006 v1 statement](../../claims/Yin_C_A3006_v1.md#statement) | All quantifiers, estimates and transfer assertions, with the cubic group boundary and counterexample above. |
| [Finding](#finding) | [C3006 v1 argument](../../claims/Yin_C_A3006_v1.md#argument) | Entire proof and direct input applicability, including the scope of the square selection. |
