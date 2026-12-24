---
author: Yin
---

# Independent review of the norm bound forcing proximity to every geodesic line

## Finding

At 2026-12-24T20:10 UTC I found the full [statement](../../claims/Yin_C_A1761_v1.md#statement) proved by the [argument](../../claims/Yin_C_A1761_v1.md#argument) in the version through the [initial decision](../../claims/Yin_C_A1761_v1.md#decision-initial) of 2026-12-24T20:09 UTC.
I reviewed the proposal as an isolated agent who had no part in its development.
I read the fixed proposal and checked its cited comparison against the original, without proposer discussions, defenses, prior findings or other versions.
This finding covers the claim alone and makes no assessment of either Task.

**The induced tree.**
The squared column norm bounds the degree by \(9/2+2^{-16}<5\), so finite balls and finitely many possible midpoints give the stated subsequence of centered geodesics.
For any chosen line, bipartiteness and geodesicity force two distinct contacts of \(x_1\) to be exactly two indices apart.
After replacing the middle point, every finite subpath lies in a path of unchanged length between unchanged endpoints.
The new first branch vertex \(x_2\) cannot meet any unchanged line vertex since its old distance was two.
The remaining distances follow from the minimizing path, which also excludes chords.
Thus even in the replacement case the assumed distance \(R+1\) supplies all three induced arms of length \(R\).

**The strict inequality.**
Hermitian symmetry allows the phases to be fixed recursively on this tree, irrespective of weights outside it.
The largest possible deficit at each tip is \((\lambda^2-2)2^{-R}=(5/2)2^{-R}\), within the allowance in (3).
The lifted orbit path has length at most \(d-1\), possibly zero.
Its first departure or its endpoint of degree at least three supplies the required off-line edge at \(6\le i\le 2d+6\).
Its other endpoint \(z\) cannot be a branch vertex since the only branch contact is at zero.
An edge to the branch would force \(i\le4\).
All line contacts lie between \(4\) and \(2d+8<R\), and their weights to \(z\) have squared modulus at most \(5/2+2^{-16}<64/25\).
With two contacts the farther contribution is at most \(4/5\) of the nearer one since \(s^2=1/2\).
Hence the additional squared coordinate is at least \(2^{-2d-6}/25\) even for arbitrary phases.
After the loss in (3) and division by four, the resulting lower bound for \(\|S\|^2-\lambda^2\) equals \((799/400)2^{-2d-14}\), contradicting even the inclusive bound in (1).
The contradiction used no restriction on the initial line.

**The group action.**
For every nearest-index choice, (4) follows by moving the two vertices to the line at cost at most \(2R\).
Escape with bounded jumps fixes the sign at the positive end.
In the distance difference the two projected distances cost at most \(4R\) together, and before applying the automorphism only \(v\) needs moving, giving (5).
Applying (5) successively to \(kP_j\) and \(P_j\) gives leading term \(\sigma_h\sigma_k j\) for \(\pi(hkP_j)\) with bounded remainder, proving multiplicativity.
The kernel therefore has at most \(2d\) orbits.
Subtracting the two estimates at the selected earlier point and an arbitrary vertex costs at most \(10R\), leaving an increase of at least \(4R+10\).
The two directions of iteration force every cyclic orbit across zero and imply infinite order.
The band lies in \(W+1\) balls of size at most \(2\cdot3^R-1\).
Under freeness, identifying a group orbit with the group identifies the cyclic orbits there with right cosets, proving the index bound.

**Sources.**
In Kumar, Mohar, Pragada and Zhan, arXiv:2303.10488v1, [Theorem 3](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) with \(G=K_{1,3}\) and \(k=1\) and [Lemma 15](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=10) with three arms give the stated finite unweighted limit.
I verified the statements and attribution for comparison only.
The proof uses no external estimate and requires no invariance of \(S\) under the action.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1761_v1.md#statement) | All graph, action and operator hypotheses, the inclusive threshold, every line and projection, cyclic orbits and the free-action index. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1761_v1.md#argument) | Whole proof including the replacement, phase and truncation estimates, lifted orbit path, extra coordinate, sign homomorphism and all constants. |
| [Finding](#finding) | [Theorem 3](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) | Top eigenvalue limit for full subdivisions of the finite unweighted three-arm star. |
| [Finding](#finding) | [Lemma 15](../../literature/pdf/KMPZ25--arxiv-v1.pdf#page=10) | The same limit in the stated star case, solely for comparison. |
