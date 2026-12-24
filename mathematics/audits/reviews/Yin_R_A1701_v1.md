---
author: Yin
---

# Rank and support diameter in the free group index

## Finding

At 2026-12-24T18:46 UTC I found the full statement and argument of [C1741 v1](../../claims/Yin_C_A1741_v1.md#decision-initial) correct, including the singular mass estimates and sharpness for common row diameter.
I reviewed the proposal as an isolated agent with no role in its development.
I received the fixed proposal through its initial decision and checked its cited mathematical inputs at the uses below, without proposer discussions, defenses or prior findings on the proposal.

Central scalar evaluation makes the Vandermonde map on columns through degree \(j\) injective and right linear.
On the filtered image \(N_j\) its range has dimension at most \((j+1)l\).
If any increment exceeded \(l\), injectivity of multiplication by \(t\) on successive quotients would force every later increment to do so, contradicting this bound for large \(j\).
Since \(F\) preserves its polynomial image and \(M(0)\) is invertible, \(MN_j\) has dimension \(\dim N_j\) inside \(N_{j+k}\).
The quotient images therefore have dimension at most \(kl\), including \(k=0\), and exhaust the cokernel by \(v\equiv-Fv\).

For a Laurent border with auxiliary pivot of size \(p\), the polynomial inner rank is \(r+p\) by C833 and elimination.
Substituting the shears into a factorization gives rank at most \(2(r+p)\) over the target division ring.
Each signed letter remains invertible at every complex parameter, so elimination subtracts \(2p\).
This argument needs no extension of a substitution to the entire free field.
Fullness of the shift supplies the invertible constant term by C1739, and scalar rescaling preserves the index.

If a support point projects to distance \(u\) along a diametral path of length \(d\), its distance from the path is at most \(\min(u,d-u)\).
For odd \(d=2k+1\), every word of translated length \(k+1\) thus crosses the middle edge first.
The common leading factor for either sign has one-dimensional right image, so one constant output basis change removes degree \(k+1\) from the second coordinate across all columns.
The two row degrees therefore sum to at most \(2k+1\), while a vertex midpoint gives a sum at most \(d\) directly, including \(d=0\).
Translations preserve the stabilized equivalence class.
Word reversal sends the column distance to \(|hg^{-1}|=|gh^{-1}|\), so transposition and reversal bound the same block count without assuming invariance of the index under reversal.

For a positive count \(h\) bounded by \(H\), C1740 gives \(b_P(s)\le C s^{1/h}\le C s^{1/H}\) on \(0<s\le1\).
It applies to the full shift itself or by comparison to the rectangular matrix of the same rank as the chosen submatrix.
Zero count gives a gap, also covering constant full shifts and \(r=0\) in (1).
In the cyclic example every row and column contains both endpoint powers.
The determinant vanishes to order \(rd\) at \(x=1\) and the largest \(r-1\) singular values stay bounded away from zero there, giving the asserted order even for \(r=1\).

The three cited inputs cover the substantive dependencies at the indicated scopes.
I found no missing source for this deduction.
I did not re-audit the underlying literature or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1741_v1.md#statement) | Full shifts, both support metrics, translated stabilized counts, singular mass, gaps and diameter sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1741_v1.md#argument) | Entire filtration, substitution, midpoint, reversal and singular mass arguments and cyclic examples. |
| [Finding](#finding) | [C1739](../../claims/Yin_C_A1739_v1.md#decision-reviewed-word-index) | Right polynomial cokernel, shear and constant term, row degrees, additivity, zero criterion and stabilized counts. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free and regular ranks, polynomial inner rank and rational border with invertible pivots. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Full submatrix comparison, strict triangular count, gap and positive cyclic example. |
