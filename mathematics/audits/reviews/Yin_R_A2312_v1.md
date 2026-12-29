---
author: Yin
---

# Independent review of separation without a common normalizing power

## Finding

At 2026-12-29T14:08 UTC I independently checked the whole statement and argument of [C2343 v1](../../claims/Yin_C_A2343_v1.md#decision-initial) for Yin.
I had no role in developing the proof and received the proposal and its declared inputs in isolation, without prior findings or proposer discussion.
I flagged a local sign slip after (5) and a possible ambiguity in choosing \(F\).
I checked both edits in the author's text before recording this finding.
The argument establishes the stated conclusions under the indicated hypotheses.

After absorbing returns to \(H\), each remaining cyclic subgroup meets \(H\) trivially.
Taking common powers within a class preserves (2), so every commensurating element in \(H\) belongs to some \(R_m\), with consistent sign along multiples.
The stage representations need only the signed action on \(J_m\).
The cosets \(k^a M_m\) are distinct for \(0\le a<m\), and summing the coefficients of \(S_m^d\) modulo \(m\) counts \(m^{d-1}\) tuples per residue.
This gives precisely the factor \(m^{d-1/2}\) in the circle test.

For a fixed copy the aligned coefficient at one comes from the two sign cosets, whose Fourier projections are uniformly bounded on the given bounded coefficients.
A lower bound on the normalized vector gives a scaled lower bound independent of \(m\), with continuity needed only after \(m\) is fixed.
The scaled loss on removing trace \(t\) from the test projection is at most \(C\sqrt{mt/\epsilon}\).
Cutting the original error terms costs trace \(O(\delta\epsilon/m)\), and orthogonality with \(H\) bounds their remaining scaled norms by \(C\delta^{1/2-e}(\epsilon/m)^{d-e}\|\theta\|_2\).
Thus one can choose \(\delta\) first, then control the shrinking \(R_*\setminus R_m\) tails and the approximation errors.
Only after the finite sums are fixed does one choose the second cutoff.
Their conjugated cyclic subgroups meet \(J_m\) trivially, giving the extra \(\sqrt{\tau(p)}\) and decay as \(\epsilon\) decreases.
The isometries on individual terms and uniform operator bounds control the copies omitted by a fixed finite approximation in \(\ell^2(H)\), proving (4) in norm.

For \(w\in K_s\) and \(s\mid m\), the \(R_m\) factor in (5) must lie in \(K_s\cap H\).
The expression \(k^{-si}(k^{sl}r)k^{sj}\) has exponent \(s(l-i+\sigma(r)j)\) before \(r\).
The earlier extra factor \(\sigma(w)\) gave incorrect pairs when \(r\) inverts \(k^s\).
For example, take \(G=\langle k\rangle\rtimes\langle r\rangle\) with both factors infinite cyclic, \(rkr^{-1}=k^{-1}\) and \(H=\langle r\rangle\).
For \(w=r\), \(s=1\), \(m=6\) and \(a=b=1\), the earlier congruence holds but \(k^{-1}rk=k^{-2}r\notin J_6R_6\).
The slip did not affect the count used in the proof.
For either sign each \(j\) gives one \(i\) modulo \(m/s\) and the same fiber map, so the normalized inner product stabilizes exactly.
Off \(K_*\) there is no contribution.
This proves positivity of the limit and passes the regular norm bound to finite sums, hence to \(DB-I\) by norm approximation.

On infinite orbits square summability kills both polynomial tails.
On the finite orbits missing the right side, invariance reduces to the action of a return \(w\) on the base fiber.
For each finite combination one stage contains its endpoints and all powers of \(w\).
If no nonzero power of \(w\) belongs to \(J_1\), every relevant orbit in \(K_s/J_s\) is infinite by normality of \(J_s\) there.
The length \(l\) averages have norm \(l^{-1/2}\) on coordinate vectors, and contractivity extends convergence to the completed fiber.
At a common coset two exceptional indices would have nonidentity powers in the same conjugate cyclic subgroup.
Separation excludes this, and the sum row forces the remaining unsupported components to vanish.

The finite choice of \(F\) now explicitly includes all terms before cancellation, as the original containment allowed.
Thus the stage isometry carries \(b\) to the entire \(b_s\).
The transitions and their inverses preserve the chosen smaller spaces for \(D_E\) and its adjoint.
The inherited lower bound permits polynomial approximation of the inverse on the source, placing the solution in those spaces and giving (7) exactly.
At this stage C2338 gives finite support over \(G/M_s\) by disjointness of finite orbits over \(G/J_s\).
The blocks of \(\Pi_s(B)\) are norm limits of group sums on \(R_s\), so the lifts have bounded coefficients.
Laurent division uses just the signed identifications in \(M_s\) and decreases the order in that class.
The final repeated first directions commute within each term as required by C2333.
Reversal needs only the recorded finite identities and the original infinite orders.

For uniformity, (2) is an intersection of closed word inequalities and passes to a smaller coefficient subgroup.
This suffices for the compactness and arithmetic arguments of C2338.
In C2340 only the separated nonamenable pair needs the new positive word test at its center.
The clearing cases and the subsequent rank and divisibility deductions are unchanged, including the row restriction after multiplication by \(P\).
For trivial \(H\) the effective tests already apply.
In the example, projection to the free group excludes any nonzero translation in a commensurator and gives the free pair of first directions.
Each finite lamp support has a common orbit period, whereas unbounded cycle lengths preclude one period for all sites.

I found no missing direct source input in the extension.
I checked the three cited results at their uses and undertook no separate audit of their underlying sources or of Task completion.
The proof gives no transfer for a remaining second direction admitting unequal absolute exponents.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2343 statement](../../claims/Yin_C_A2343_v1.md#statement) | Transfer, uniform and arithmetic conclusions, and the two-direction extension under (2). |
| [Finding](#finding) | [C2343 argument](../../claims/Yin_C_A2343_v1.md#argument) | Whole proof including the corrected sign after (5), finite realization and example. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Normalization, stage representations, circle estimates, lifting and uniform conclusions at their uses. |
| [Finding](#finding) | [C2340](../../claims/Yin_C_A2340_v1.md#decision-reviewed-small-rank-divisibility) | Clearing, transfer at the separated pair, rank patterns and arithmetic consequences. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Positive word tests for the final first differences with fixed right coefficients. |
