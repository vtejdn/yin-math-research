---
author: Yin
---

# Independent review of successive commuting differences at the weak trace endpoint

## Finding

On 2026-12-29T14:34 UTC an isolated agent for Yin reviewed the entire [initial proposal of C2348 v1](../../claims/Yin_C_A2348_v1.md#decision-initial).
The reviewer had no part in developing the proof and read the fixed statement and argument followed by the necessary dependency texts, without prior findings, development discussion or author defenses.
The proof establishes (4), (5), the coefficient and direction bounds, and the finite word tests under the stated hypotheses.

### Recovering finite solutions

For each list the union of positions with a finite orbit under some member is invariant under every member, by commutation.
On the complement, each successive difference can be inverted on a finite support bound by summing along infinite orbits.
Transport makes the tails constant and finite support or square summability forces both constants to vanish.
The bound after each inversion depends only on the preceding bound and the orbits.
At each remaining position (3) leaves at most one missing component, determined by the sum row.
This proves uniqueness and explains why the same integer operator \(R_S\) works before and after a compatible change of fibers.

The character argument of C2251 applies to any finite rank free abelian \(K\), since a matrix group sum on a finite vector has only finitely many monomial transitions.
Continuity gives the regular bound at the trivial character, so the gap persists and \(B_D\) acts as a bounded left inverse on cosets when \(r>0\).
Each block of \(P\) between right orbits is a norm limit of group sums on \(N\).
In particular \(PD=0\) holds on finite columns of affiliated coefficients by finite block multiplication.
For a finite remainder with zero output the Hilbert space solution thus exists and the preceding recovery makes it finite.
This also gives the zero output assertion at rank zero.

### Passing to the critical quotient

Collecting all rows and positions together bounds each entry's sheet order by \(m=Ms\).
By C2330 a positive maximum has \(M\ge1\), and only groups of rank at most \(p\) contribute at order \(m\).
The finite-index choice of \(A\) forces \(\operatorname{rank}(A\cap B)<s\) for every omitted group.
For each retained group the image of \(W_B\) in \(J/A\) lifts in \(J\) to \(A W_B\), whose preimage in \(C'\) lies in \(\widetilde B\).
Thus the new rank bound is \(p-s\) and the orbit hypotheses persist, including for \(K'\).
For (9) a transition within an old orbit survives between the specified new orbits exactly when its label belongs to \(J\).
Compression and then the contractive quotient representation therefore give the required block also after norm approximation.

For each individual output \(U\), the rank cost in (10) divided by \(\mu\) is at most \(c_I^{-1}h\,\eta^{-s/m}t^{s/m-1}\), which tends to zero since \(s\le m\) and \(h/\eta\to0\).
The other part has Hilbert norm at most \(\eta\sqrt\mu\).
For an omitted group the exponent in the normalized squared norm from C2332 is \(s-t_l>0\) at \((a,\beta)=(1/M,m)\), leaving room for both strict cutoff inequalities.
These estimates apply on the right by adjunction and bounded left multiplication.

The common subprojection \(Q\) loses at most \(n\delta\) in normalized trace even when the cutoffs do not commute with each other.
On the right kernel of the small rank part the Hilbert estimate applies, and uniform boundedness controls the complement.
Since \(Z_\epsilon=Z_\epsilon E\) and \(E\) is central in \(\mathcal N(J)\), the expectation \(\mathbb E_J(Z_\epsilon)\) lies in the corner with unit \(E\).
The identity \(\mathbb E_J(Z_\epsilon Q)=\mathbb E_J(Z_\epsilon)Q\) transfers the Hilbert estimate to the restriction of this operator to \(Q\).
The moment calculation of C2332 applies there after norm approximation of the expected blocks.
Finite Fourier inversion supplies the \(bA\) factors in (11), and \(A\cap W_B=\{1\}\) preserves the Hilbert errors for tangential polynomial approximations in both traces.
Only words in \(A\) survive the corner trace, with phase tending uniformly to one.
Weak convergence bounds the mean rank of (11) by \(n\delta\), and the common right cutoff for each sum over \(b\) costs at most another \(n\delta\) on removal.
Summable cutoff losses give (8) almost everywhere.
Each coordinate may use its own sequence in (10) because (8) is independent of the sequence and there are only countably many coordinates after restriction to the generated subgroup.

### Descent and transfer

Commensurability of two top complements in the quotient would lift to commensurability of their original groups.
After collecting by position and taking adjoints, C2332 (3) with trivial coefficient subgroup therefore separates the selected complement modulo the lower rank span.
For \(p=s\) this is ordinary equality at individual positions.
Changing an origin by \(lw\in L W\) shifts the finite Fourier index by \(l\) and multiplies by the monomial of \(w\).
Thus one application of \(R_S\) to the entire original column lifts the solution in these quotient fibers for almost every angle.
The subtraction cannot raise any pole order.
If the triple stays unchanged, the selected translate remains maximal and its residual leading term lies in the lower rank span by Fourier inversion.
C2330 then strictly decreases the triple up to smaller ranks, contradicting minimality of the decreasing list.

In the second descent uniqueness in (13) identifies the recovered column with the auxiliary solution modulo smaller ranks.
Finite-index splitting, \(R_S\) and \(D\) preserve integer operations on the given weights.
C2333 (1) keeps each branch within powers of one original term and its length bound.
Only the auxiliary residual solution needs unrestricted coefficients.
For zero output the last finite remainder is recovered by the same integer operations.
After conjugating denominators, C2333 (4) with trivial fixed subgroup applies to each row of \(X=DZ\).
All new labels have words in the initial ones and every new denominator has its infinite order guaranteed by the original promises and power identities.
No target gap or orbit assumption enters the transfer.

Finally the contraction \(P\) transfers the tail bound from the last row to the column by spectral truncation.
Only the finite remainder contributes to \(T\), so the \(r=0\) case of (5) gives (4).
For \(r=1\) the sum row supplies the gap and the orbit condition is automatic.
The single inverse has tail \(2\arcsin(1/(2t))/\pi\) for large \(t\), giving the stated endpoint constant.

The cited project inputs cover the uses checked here.
C2338 supplies a cyclic precedent only.
This review found no missing direct source input and does not re-audit the dependency proofs, external literature or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2348 statement](../../claims/Yin_C_A2348_v1.md#statement) | All hypotheses and conclusions, including the endpoint, finite solution, coefficients, lengths and exact transfer. |
| [Finding](#finding) | [C2348 argument](../../claims/Yin_C_A2348_v1.md#argument) | Whole proof from orbit recovery through the quotient, both descents and spectral conclusion. |
| [Finding](#finding) | [C2330](../../claims/Yin_C_A2330_v1.md#decision-reviewed-critical-poles) | Critical exponent, angular leading terms and strict reduction of the residual vector. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated calculus, normalization, overlap, corner moments and separation after adjunction. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral rewriting with retained powers and lengths, torsion reduction and word tests. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Character argument extended to free abelian coset stabilizers. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Cyclic column and sum row as a comparison. |
