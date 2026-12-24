---
author: Yin
---

# Growth and determinant cost of contracting deterministic paths

## Finding

At 2026-12-24T17:22 UTC an isolated agent working for Yin independently checked the full statement and argument of [C1725 v1 through its initial decision](../../claims/Yin_C_A1725_v1.md#decision-initial).
The agent took no part in developing the proof and received the fixed proposal, its required mathematical inputs and the applicable standards.
No proposer discussion, defense or earlier assessment of this proposal was used.
The proof passes for group elements acting with the canonical group trace, summed over matrix coordinates.
The finding covers the equality cases, the determinant identities and inequalities and the boundary examples in the proof.
It makes no assessment of the motivating comparison with other examples or of Task completion.

### Growth and equality

The two letters specify distinct departures even when the corresponding edges are parallel.
For each word the possible starts index exactly the nonzero columns of its product in order of action, so counting paths changes the nonzero word count by a factor between one and \(N\).
The resulting sum of entries is the entrywise absolute sum norm of \(A^l\).
This norm is submultiplicative, which gives the asserted rate.
Strong connectivity and the existence of an edge give a cycle, hence \(\beta\ge1\).

For the resolvent sum \(w(t)\), boundedness along a sequence tending to \(1/\beta\) would bound all endpoint partial sums by entrywise monotonicity.
Then \((A/\beta)^j\mathbf1\to0\) would force every entry of \((A/\beta)^j\) to vanish in the limit, contradicting the existence of an eigenvalue of modulus one for \(A/\beta\).
Dividing \((I-tA)w(t)=\mathbf1\) by the diverging norm gives the eigenvector equation in the limit, and strong connectivity propagates a zero to every vertex.

With the outgoing row convention, summing \(Av=\beta v\) weights the indegrees.
There are \(N+k\) edges and each indegree is one or two.
Each edge \(i\to j\) gives \(v_j\le\beta v_i\), and the vertices preceding a vertex on a shortest path realize all smaller distances.
These facts give both bounds in the weighted excess estimate.
For equality with \(k>0\), strict increase of \(\beta^j\) forces one vertex at each distance and its weight to be exactly \(\beta^j\).
Only distance zero can absorb indegree excess, hence \(k=1\).
The successive edges of a longest shortest path exhaust the outgoing weight before its last vertex and fill every indegree away from the start.
Both final edges must return to the start.
Conversely the parallel pair gives one doubled transition on a spanning cycle, so \(A^N=2I\), including the two-loop case.

### Kernel volumes

For \(k>0\), a cycle among the \(m=N-k\) deterministic vertices would prevent its vertices from reaching a branch.
Thus \(D\) is unit triangular in a topological ordering, its inverse sums the finite internal paths, and the negative signs in \(B,C\) give the prescribed subtraction in \(A_0-BD^{-1}C\).
The last label multiplies on the left throughout.
Both shears are boundedly invertible, so the kernel is the image of \(\ker S\oplus0\) by the inverse right shear and has the same dimension by polar decomposition.

Each shear is unitarily conjugate to its inverse by a diagonal sign change, hence has logarithmic determinant zero.
Unit triangular \(D\) is a product of such shears.
For the right shear \(R\), the complementary volume identity of C347 gives \(H_{1-p_0}(R^*)=H_{p_0}(R^{-1})\) with \(p_0=p\oplus0\).
The right factor preserves the range, so the cost of the left shear \(L\) is \(H_{q\oplus0}(L^{-*})\).
The two restricted maps have second coordinates \(-F\xi\) and \(-H\xi\), respectively.
Their Gram operators are precisely the two corner arguments of (3).
All costs are finite even when the omitted-zero logarithm is \(-\infty\), and no subtraction of divergent quantities is needed.

Each deterministic start contributes one signed unitary to exactly one row of \(BD^{-1}\), giving \(H^*H\le mI\) with the stated diagonal counts.
Each of the \(mk\) entries of \(F\) has norm at most two because each departure can visit the specified vertex at most once.
Cauchy–Schwarz gives \(\|F\|^2\le4mk\).
Both Gram operators dominate their corner identities, and polar decomposition of \(S\) gives equal kernel and adjoint kernel traces.
The two logarithmic bounds therefore add to (2), also when \(m=0\) or the kernels vanish.

With one branch, shortest paths from it exhaust the remaining vertices.
At a shared vertex the common suffix is unitary and carries the row of \(-F\) to \(I-S\), which restricts to the identity on \(p\).
Each unshared row is already unitary up to sign.
Thus the two Gram operators are \(Np\) and \(Nq\), even for an immediate return or parallel departures, giving the asserted \(\nu(S)\log N\).

With no branch, strong connectivity forces a single cycle.
Cutting it leaves the same acyclic elimination and nonnegative costs.
For a return of order \(d\), the group trace gives equal weights \(1/d\) on the roots of unity by its moments.
Omitting the root one gives product \(d\) by differentiation, with empty product one when \(d=1\).
Infinite order gives Haar measure by the same moment test, and the logarithmic mean at \(c=1\) in C1713 vanishes.

### Sources and limits

I checked [Meckes, *Lecture notes on matrix analysis*, 27 April 2019, Corollary 4.27, p. 41](https://case.edu/artsci/math/mwmeckes/matrix-analysis.pdf#page=41) and its proof for the finite-dimensional spectral radius formula used above.
The positive eigenvector argument proves locally the existence part of [Theorem 8.22, p. 72](https://case.edu/artsci/math/mwmeckes/matrix-analysis.pdf#page=72) for this irreducible nonnegative matrix with a cycle.
The latter reference identifies the result and supplies no additional premise.

I checked the cited sections of C347 and C1713 against the scopes of [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains) and [R1673](Yin_R_A1673_v1.md#finding).
The metric argument uses [bounded multiplicativity in finite tracial corners](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), rescaling back to the inherited trace, and requires no integral determinant hypothesis.
The circle calculation needs only the logarithmic mean, whose radial limit is justified by an integrable bound of the form \(C+|\log|\theta||\) near zero.
These inputs suffice at the invoked scopes without a new audit of the original determinant paper or the broader theorems in the two Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1725 statement](../../claims/Yin_C_A1725_v1.md#statement) | All graph and label hypotheses, growth bound and equality, nullity, logarithmic bounds and exceptional cases. |
| [Finding](#finding) | [C1725 argument](../../claims/Yin_C_A1725_v1.md#argument) | Whole proof including (1)–(3), both shear restrictions, common suffixes and the cycle calculation. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Complementary volumes for bounded invertible left and right factors with nontrivial kernels and possible negative divergence. |
| [Finding](#finding) | [C1713 v1](../../claims/Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) | Haar logarithmic mean for the linear factor at the unit-circle boundary. |
