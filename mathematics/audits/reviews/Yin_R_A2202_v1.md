---
author: Yin
---

# Trace norm distance and the cost of filling cycles after adjoining a free direct factor

## Finding

On 2026-12-29T03:40 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2237 v1](../../claims/Yin_C_A2237_v1.md#decision-initial) as proposed at 03:36 UTC.
The reviewer had no part in development and received the fixed proposal and its necessary inputs without the development discussion, author defenses or prior review findings.
The proof passes at the stated scope.

### Finite paths and the lower bound

With the right action in C841, the positive occurrence sends the input tensor \(v\otimes w^{\rm op}\) to \(vu\otimes (zw)^{\rm op}\) for the word \(usz\).
In C1056 this gives exactly the forward edge after multiplication by \(\rho_s\) on the right, and the negative occurrence gives the reverse edge with opposite sign.
Arbitrary starting pairs give every finite closed path, including loops and parallel edges.
The product and inverse rules for a product of conjugates leave only translated defining rows with signs, since each conjugated relator evaluates to one.
C841 gives the reverse inclusion, so the distance used to choose the approximants is exactly \(\delta(T)\), even for an empty list of relators.

The cutoff argument uses the ordinary dual pairing \(\operatorname{Tr}(A_sT_s)\).
Testing arbitrary finite matrices forces the sum of the transposed terms \(\rho_z A_s\rho_u\), with the indicated inverse terms, to vanish as an operator.
Free translations commute with the lifted tests.
With the cutoff inserted on the right, only commutators across the prefixes survive.
Each base row costs at most \(L\cdot L/(nL^2)=1/n\), and each mixed row costs at most \(1/n\).
The rank of a commutator is at most twice the cutoff rank, so summing a fixed number of terms preserves the bound \(C'(n+1)B^n\) from the two ball counts.
All trace rearrangements with a compact filling have a finite-rank test.
In (5) the absolute coefficients have maximum at most one and sum at most \(N\) for a rank-\(N\) contraction, and the partial isometry matching singular vectors attains the bound.
Consequently one may bound the test by \(D_{N_n}(K)/n\) and use \(\log N_{n+1}/n\to\log B\) on every intervening interval.
The target converges in the pairing by strong convergence on finite-rank approximants and uniform boundedness.
Separation now gives the lower bound for every compact filling.

### Attainment and the two trace class tests

The positive generator convention assigns each unoriented edge to exactly one block.
The signed mixed term contributes \(U_0\) at the root and \((U_j-U_{j-1})/b_j\) away from it because there are \(2d\) children at the root and \(b\) thereafter.
The base correction cancels the latter difference and restores \(T\) at the root.
The free columns vanish by the cycle identity on each block.
Right multiplication by the free unitary preserves singular values, so the mixed blocks can be counted by the shallower endpoint irrespective of orientation.
Each level costs \(\sum_s\|U_{j,s}\|_1+\sum_r\|V_{j,r}\|_1\), tending to \(\delta(T)\) by convexity, the distance lower bound and the small increments.
The block norms beyond level \(m-1\) are \(O(b^{-m})\), proving compactness and giving only \(O(1)\) in the partial sums at \(m=\lceil\log_b N\rceil\).
The bounds therefore coincide for the same filling when \(B=b\).

For each fixed singular value \(\sigma\), the contributing sphere multiplicities in a stage sum to at most a constant times \(\sigma/t\) by geometric growth.
The subspace intersection at threshold \(t/2\) applies to both endpoint tuples even for noncommuting blocks.
The stage estimate is uniform in its length.
The common block bound \(C_0b^{-m_i}\) uses only bounded endpoint trace norms and the prescribed increment bounds.
Lengthening stage \(i-1\) leaves the trace class sum through stage \(i-2\) fixed, so its count times \(t\) can be made at most \(2^{-i}\) below the new cutoff.
For \(C_0b^{-m_{i+1}}<t\le C_0b^{-m_i}\) all stages from \(i+1\) on contribute zero.
This leaves just two adjacent stages, giving a bounded total \(t n(t)\) and convergence to zero when \(\delta(T)=0\).
The reverse implication follows by summing \(o(1/j)\) and applying (2), which also handles the zero lower limit criterion for every \(d\ge2\).
For ordinary trace class the partial trace converges absolutely by the rank-one estimate, intertwines both base actions and kills the mixed commutators against all \(A\otimes I\).
Tensoring a base solution with \(P_e\) proves sufficiency.

### Compressed derivatives, gap and application

The rows in C923 (3) use finite sums of elementary tensors even though its factorization over affiliated operators need not do so.
Their boundary is zero by \(QA=AP=0\).
The derivation test on \(v\otimes w^{\rm op}\) uses C1056's bilinear pairing \(\tau(v\,(\partial(s)w))\).
The ordinary trace pairing used in the cutoff argument gives \(\tau(w\,(A_s v))\) on the same tensor.
The two independent translations preserve finite support, the cycle equation and trace norm.
For translations \(h,k\) on the first and second factors, respectively, the product rule gives the entry at row \(h^{-1}\), column \(k\) of \((Q\partial(A)P)_{ij}\).
Thus vanishing on the translated rows gives the full operator identity required by C1056 (5), without a uniform bound on the derivation or any continuity assumption on scalar differentials.

The mixed off-diagonal entry \(-D_a^*D_s\) cancels \(D_sD_a^*\) by commutation, leaving the opposite factor's sum of squares in each diagonal block plus a positive operator.
Each free pair acts in copies of the regular representation through the diagonal subgroup.
The tree estimate has nonroot coefficient \(2\sqrt3\) and root coefficient \(4/\sqrt3\le2\sqrt3\), giving exactly the asserted lower bound.
C413 supplies the finitely presented torsion-free group containing every countably generated recursively presentable torsion-free group, hence also the required free pair.
Adding defining marks and taking the product preserve the stated group properties.
The base coset contains the trace vector and carries the original matrix action, so the kernel projection has unchanged group trace.

### Sources and limits

The cited inputs suffice at the interfaces checked here.
In the published Fack–Kosaki article, [p. 288](../../literature/pdf/FK86.pdf#page=21) defines the integral and [Theorem 4.4(ii), p. 289](../../literature/pdf/FK86.pdf#page=22) gives its subadditivity.
For ordinary trace the decreasing singular value function of a compact operator equals \(s_j\) on \([j-1,j)\) up to endpoints, so the integer case agrees with the independently verified local estimate.
This checks attribution and applicability only.
The review accepts the stated project inputs at their indicated scopes and does not re-audit their proofs, the external proof or any Task completion.
The criterion leaves open whether every finite-rank cycle has zero distance in general.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2237 statement](../../claims/Yin_C_A2237_v1.md#statement) | All hypotheses, estimates, attainment range, equivalences, gap and universal application. |
| [Finding](#finding) | [C2237 argument](../../claims/Yin_C_A2237_v1.md#argument) | Entire proof from finite paths through the product gap and preservation of nullities. |
| [Finding](#finding) | [C841](../../claims/Yin_C_A0841_v1.md#decision-reviewed-conormal) | Right actions, inverse letters, relation rows and boundary identity. |
| [Finding](#finding) | [C1056](../../claims/Yin_C_A1056_v1.md#decision-reviewed-orbit-cycles) | Finite paths, the trace class dual, derivation pairing and equivalence (5). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence and universality of the base group in the application. |
| [Finding](#finding) | [C923](../../claims/Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Formula (3), projection order and scope of the affiliated factorization. |
| [Finding](#finding) | [FK86](../../literature/pdf/FK86.pdf#page=22) | Published Theorem 4.4(ii) for the attribution of subadditivity, with the definition on the preceding page. |
