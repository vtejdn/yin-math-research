---
author: Yin
---

# The branch operator and the sharp mean-length bounds

## Finding

On 2026-12-24T20:46 UTC I independently verified the full statement and argument of [C1772 v1 as submitted](../../claims/Yin_C_A1772_v1.md#decision-initial), including both sharp constants.
I found no mathematical gap or outstanding source correction.
I reviewed the submission as an isolated agent outside proof development, then checked the cited mathematical inputs at their uses.
I received no development discussion, author defense or prior verdict on this submission.
This finding concerns C1772 alone.

### Elimination and the uniform remainder

Each component contains a branch, so the interior block consists of paths and has adjacency norm at most two.
The dilation has spectral top \(\|B\|\) by bipartite symmetry.
For \(x>2\), minimizing the form of \(xI\) minus the dilation over the interior coordinates gives the Schur complement on the branch coordinates.
The scalar path determinants \(p_0=1,\ p_1=x,\ p_j=xp_{j-1}-p_{j-2}\) give endpoint entries \(p_{m-2}/p_{m-1}\) and \(1/p_{m-1}\) for \(m\ge2\) after transporting the interior coordinates.
The last edge then carries the ordered product \(U_e\).
These entries give the stated diagonal and cross coefficients, with direct-edge values zero and one for \(m=1\).
Identifying the two ends of a loop adds both diagonal terms and the two adjoint cross terms, even when \(m=2\) and there is only one interior coordinate.
Summing the three incidences yields (1) with the indicated minus sign on \(D\).

For \(h=s^l\) and \(q=s+100h\), the consecutive ratio of \(mq^{m-1}\) is at most \((1+1/l)q<1\) eventually, and \(q^l=O(h)\).
Thus the mean value theorem gives \(|u^m-s^m|=O(lh^2)\) for every \(m\ge l\) when \(|\eta|\le10h\).
In (1) the weights of \(A\) differ from \(z_e\) by \(O(h^3)\) and those of \(D\) are \(O(h^2)\).
The incidence bound transfers these estimates to operator norm independently of the graph and Hilbert space.
Since \(du/dx=-1\) at \(\lambda\), the scalar difference in (1) is \(4\eta-s\Lambda(A((s^{l_e})_e))+O(lh^2)\).
The signs at \(\eta=\pm10h\) bracket the norm above two, and continuity forces equality at \(x=\|B\|\) even for continuous spectrum.
This proves (2).

### Tree average and equality

I checked the [fiber comparison](../../claims/Yin_C_A1768_v1.md#passing-a-tree-test-to-the-regular-representation) for the weighted lift.
For each oriented occurrence the source and target copies form a matching, including when both fibers coincide, since each preimage has at most one such outgoing and one such incoming incidence.
Cauchy–Schwarz then gives the required direction for nonnegative edge weights.
The potential is constant on each fiber, so its form is preserved for either sign.
The two predecessors of each oriented occurrence preserve uniformity even across disconnected components when the initial vertex is uniform.
Consequently the mean quotient at depth \(R\) is
\[
   \frac{3\sqrt2\,R w_0}{1+3R/2}-3v_0,
\]
which proves (5) in the limit.
For the [full norm comparison](../../claims/Yin_C_A1768_v1.md#the-full-norm-and-the-average-length), each occurrence contributes an absolute pairing bounded by the product of component norms.
The trivial representation attains the scalar norm and its constant branch test replaces \(2\sqrt2\) by \(3\).

The two sides of (3) reverse order between zero and \(s\) by their limiting values.
I checked the displayed second derivative and the increasing ratio in its sign test, whose maximum for \(z\le s^3\) is \(72\sqrt2/113<2\sqrt2/3\).
At any root of (3), strict convexity gives a negative spectral infimum for the Schur complement at unequal lengths and a nonpositive infimum in general.
If \(x>\|B\|_a\), minimization would preserve the lower bound \(x-\|B\|_a>0\) on the branch form, proving the claimed lower bound also in the zero-infimum case.
At every root the divided equation gives \(s-u=O(s^L)\), hence \(g_L(u)=a s^L+O(Ls^{2L})\).
The factor \(4\) in the scalar expansion gives \(3as/4\), namely \(1/2\) and \(3/(4\sqrt2)\).
For equal lengths the constant branch vector attains the full comparison.
Distinct free generators prevent any nonempty reduced walk from closing in the regular lift, including walks using loops or parallel edges.
The parent-child estimate gives coefficient \(3/\sqrt2\) at the root and \(2\sqrt2\) elsewhere, matching the limiting tree lower bound.
In both cases equality in the spectral comparison gives the reverse norm inequality by (1).

### Source scope

I verified Wang and Zhang, arXiv:2209.10883v1, [Theorem 1.5 (7)](../../literature/pdf/WZ22--arxiv-v1.pdf#page=3) and the [walk calculation on pages 5–7](../../literature/pdf/WZ22--arxiv-v1.pdf#page=5).
For a connected simple trivalent graph with positive weights and constant auxiliary function, (7) gives \(2\sqrt2\,w_0\cos(\pi/(r+2))\) for the lower bound on some unraveled ball.
This supports the stated comparison.
The submission proves its own estimate with potentials, multiplicities and group coordinates, so it requires no such extension from the source.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1772_v1.md#statement) | All graph and label hypotheses, (1)–(4), uniformity, strictness and attainment. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1772_v1.md#argument) | Whole proof including path reduction, operator perturbation, (5), convexity, constants and equality cases. |
| [Finding](#finding) | [C1768](../../claims/Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Squared mass on fibers and the trivial representation for positive coefficients. |
| [Finding](#finding) | [WZ22](../../literature/pdf/WZ22--arxiv-v1.pdf#page=3) | Theorem 1.5 (7) and the stationary walk comparison on pages 5–7 for positive weights without potentials. |
