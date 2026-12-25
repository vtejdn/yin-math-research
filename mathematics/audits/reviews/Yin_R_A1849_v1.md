---
author: Yin
---

# Independent review of the logarithmic return bound for directed walks

## Finding

At 2026-12-25T06:25 UTC I found the full statement of C1886 v1 proved, including the divergence criterion and the assertions on restrictions.
I reviewed the proposal through its [initial decision](../../claims/Yin_C_A1886_v1.md#decision-initial) as an isolated agent who had no part in developing the proof.
I read the statement and argument, then checked the cited conventions and comparison in C1883 v1.
I received no proposer discussion, defenses or prior findings on the submission.

Right translations identify the diagonal return sums at all sites of a type.
Thus (1) gives convergence at every site for \(0<u<1\), and appending a fixed return path gives convergence between mutually reachable sites.
This also controls the diagonal blocks of every finite induced graph, whose scaled walk matrices therefore have spectral radius below one.
For a finite component, translating one site to another of the same type stabilizes the component because the two components intersect.
The stabilizer order \(d\) is consequently the multiplicity of each type, confirming both the \(1/d\) trace factor and the diagonal term in the determinant formula.
At \(u=1\) a nonzero integral determinant has modulus at least one, while a zero forces divergence by monotonicity of the return sums.

I checked that inducing on a type set cannot create a finite critical component inside a larger component.
An internal eigenvalue one forces at least one entry of the internal geometric series to diverge at one, since the powers fix an eigenvector.
Positivity and an internal return path then give a divergent diagonal entry.
In a larger component one can join that site internally to the start and end of an excursion with exactly one exit and one reentry.
The exit positions recover the boundaries of the fixed excursions, even for empty intervening returns.
This makes the product of the sums of piece weights a lower bound for the full diagonal series for each number of pieces, contradicting convergence once the single-piece sum exceeds one.

For (4), the logarithm of the diagonal cofactor quotient cancels exactly the rooted walks avoiding \(x\) in the graph with \(y\) deleted.
Finite exhaustion suffices since each remaining walk lies in the countable reachable set of \(x\).
Its root coordinate determines its translating element uniquely, even if several translations yield the same support.
Appending the chosen edge to a return avoiding \(y\) gives a distinct first visit for each such return, proving (3).
The bounds \(F(x,y)\le G_{zx}/G_{zy}\) telescope with a common terminal site \(z\) because all Green entries on the chosen component are finite and positive.
The two simple paths use no self-loops.
On each path the departures of a fixed type give distinct translating elements, of which at most \(|S_L|\) can place the endpoint in the support.
Every other element contributes an exit, and the two paths use disjoint edge positions even when they overlap in the graph.
This validates (5) with multiplicities.
The cost bound uses \(w_e\ge1\) and counts each arrival denominator as often as its type occurs among departures.

The subsequence of normalized departure counts can be chosen independently of \(u\).
For any finite collection of walks the lower bound in (5) survives normalization and passage to the limit, giving the maximum visited frequency separately for each walk.
Taking \(u\uparrow1\) and then the supremum over finite collections verifies (6) without a uniform support estimate.
The proper level sets include a walk for a set of levels of length exactly one minus this maximum, so induction accounts for its entire remaining weight, including at frequencies zero and one.
The union of infinite component orbits retains every site of each such component and hence the same argument applies there.

The summed trace and left action agree with C1883, including the arrival denominator \(d_j\).
Only the return series is compared there.
The operator spectral radius hypothesis and logarithmic determinant identity of that comparison are unnecessary here.
I found no missing substantive source input and made no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1886_v1.md#statement) | Growth condition, integral weights and denominators, finite critical exception, orbit decomposition and principal restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1886_v1.md#argument) | Whole proof from the finite component calculation through first visits, exit counting, passage to the limit and induction. |
| [Finding](#finding) | [Walk conventions](../../claims/Yin_C_A1883_v1.md#statement) | Finite multigraph, label action, matrix orientation and summed trace. |
| [Finding](#finding) | [Return series](../../claims/Yin_C_A1883_v1.md#disjoint-cycles) | Identification of the power trace series only. |
