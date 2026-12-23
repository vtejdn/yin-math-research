---
author: Yin
---
# Seven diagonal measurements on a cubic cover of the original group

## Finding

At 2026-12-23T21:48 UTC I found the full statement and argument of [C1486 v1](../../claims/Yin_C_A1486_v1.md#decision-initial) correct, including the scalar case and the single-vertex criterion.
I reviewed the proposal through its initial decision as a separate agent with no role in its development.
I received the fixed proposal and checked its mathematical prerequisites at the uses below, with no proposer discussion, defense or earlier review of this submission.

The relation for \(u^*\) has the required order of multiplication.
The adjoint of \(x-v^*t\) annihilates both \(e_1\) and \(K_0\), hence annihilates \(\gamma\) by C137.
Thus \(z=ut\) on every affiliated solution, and \(v^*\) realizes \(t=1\).
For a scalar, including zero, the single coordinate with \(\gamma=\overline u\) gives both properties even for an empty marking.
Padding keeps these solutions and all seven distinguished coordinates.

The two phase identities supply arbitrarily small real and imaginary summands of either sign.
For \(d=2-2\cos\theta\) the phase distance from one is \(\sqrt d\), so a fixed list of terms works down to zero.
Splitting a column by the adjoint construction forces equality of the two values.
The paths recover the signed terms by parity, including their phases.
I checked that the degree block sends \(e_1\) under inversion to \((0,0,-2/3,2/3,1/3)^{\mathsf T}\), so using only identity attachments gives zero correction.
The last link sends the input to the opposite port with coefficient \(-1/2\) after solving the new equations.
In each step these pivots retain the old columns and determine all new columns from them, equally over \(U\).

The defining rows of the added identity pairs still connect their original endpoints by identity labels.
Generator pairs use \(x_1\), and their defining rows connect to the old rows through their new variables.
The remaining replacements preserve a spanning identity subgraph, so each generator gives a closed walk acting by that generator on a fiber.
This proves connectivity over \(G\) itself.
In C1484 growth of the maximum coordinate detects a nonempty reduced word over the integers, and the bound \(5^g+1<2^k\) preserves the distinction from the identity through length \(g\).
The two-group action on a hypothetical nonzero kernel modulo two would fix a nonzero constant vector there, impossible in degree three.
Edge transitivity gives inverse entry \(1/3\), hence \(1/2\) after deletion.
Separate links remove parallel edges and force every crossing cycle to traverse at least \(g+1\) edges.
Only the old-row attachments can be exceptional, at distance at least \(g\) from any old column.
As \(l_g\) grows unboundedly, \(3n_0\le\sqrt N\) eventually, and the exponential upper bound gives \(\log N\le ag+\log(4n_0)\).

At zero the order of splitting matters.
Each added pair has its own zero output before terms from different coordinates can be combined.
The remaining rows involving \(a\) use only scalar copies of it and vanishing coordinates.
All path columns over these copies carry scalar coefficients, and each later block lift uses a single old column.
Thus the free \(a\) summand is orthogonal to the other lifted inputs and contributes exactly \(rI\) on each observed diagonal, where \(r^{-1}\) is the sum of its squared coefficient moduli.
The extra copies force \(r<\epsilon\).
The input coordinates are retained, so \(pF_d^*F_dp+1-p\ge I\) and the displayed projection is norm continuous with fixed \(p\).
This permits a common positive \(d\) for the seven inequalities separately for each graph.

On the column side the zero spectral projection is \(p_{\ker B}\).
It fixes the lifted affiliated solution \(w\) by the support identity, so \(X(w/d)=1\) and \(XX^*\) has full support.
Expanding the squared rows gives \(H=XX^*\) and \(\Delta_i=2i(YX^*-XY^*)\).
The indicated combination isolates \(4YX^*=4uH\), which allows right division in \(U\) even for an unbounded inverse.
Matrix regularity puts every measured diagonal in \(R\).
If each allowed individual diagonal belongs to \(D\), the same right division is available in \(D\) and gives \(R\subseteq D\).
The reverse inclusion always holds, and equality suffices for the measurement condition.
C131 identifies equality with deletion for the existential fractions in the contract.
This leaves the universal torsion-free question open.

I found no missing source input at the inspected interfaces.
In C131 the two outer denominators clear only finitely many affiliated factors, and negating the finite-rank witnesses gives the sign in the contract.
For the equalizer in C131 and the matrix inverse in C137 I checked applicability of the recorded [epimorphism and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and [regular closure facts](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
I used those established results at their recorded scope without a fresh review of the original article.
The graph argument uses the explicit pivots and link construction, with no appeal to a spectral gap or to a free extension of \(G\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1486_v1.md#statement) | All quantifiers, recovery and converse, simultaneous norm bounds, graph conditions and single-vertex criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1486_v1.md#argument) | Whole proof including scalar inputs, graph lifts, separation at zero, continuity, full support and polarization. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor characterization, existential finite-rank criterion and equality of closures. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Single-vector relations, support identities and matrix relative inverses. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Signed splits and paths, degree and edge pivots, connectivity and placement of labels. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Reflection graphs, size and girth, invertibility and deleted-edge ports. |
| [Finding](#finding) | [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) | Meaning of complete deletion for a fixed group only. |
