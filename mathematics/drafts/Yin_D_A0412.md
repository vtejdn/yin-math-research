---
author: Yin
---

# Can a faithful trace agreeing with the regular law to high order detect the product obstruction?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on S49, combine [C2851](../claims/Yin_C_A2851_v1.md#statement) and [C2852](../claims/Yin_C_A2852_v1.md#statement).
After similarity write \(C_i\) for the three bounded letters.
All matrices over the generated star algebra should have finite logarithms off zero, including both tails in its affiliated regular closure by the graph proof in C516.
The three letters are algebraically free with their adjoints by the tree paths and the free product injection.
There are still fractional ranks on single letters.
The fixed group pencil is injective of logarithm minus infinity while all ordinary substitutions have finite inverse moments.

To reach an integral matrix introduce five free generators \(u_0,u_1,u_2,v,w\) in the coefficient group.
On two internal coordinates put \(K_i=\left(\begin{smallmatrix}0&C_i\\-C_i^*&0\end{smallmatrix}\right)\), use \(u_i=(I-K_i)(I+K_i)^{-1}\), \(v=\operatorname{diag}(-1,1)\), and let \(w\) exchange coordinates.
Then \(E=(1-v)/2\) selects the first coordinate and \(E K_i w E\) has entry \(C_i\) there.
Use a block of size four with first entry \(4\), first row off the diagonal \(-(1-v)(1-u_i)g_i\), first column \(-w(1-v)\) and remaining diagonal \(1+u_i\).
The Schur complement is four times the desired pencil on the first coordinate and four times the identity on the second.
The other diagonal blocks are boundedly invertible in this representation.
At full augmentation the matrix is nonsingular.
In the regular representation, common phase rotation of \(w\) kills the first column below the diagonal at phase parameter zero in the disk.
The full logarithm is bounded below by the value there, since each \(u_i\) has Haar spectral law and bounded tracial polynomial logarithms satisfy the disk mean inequality.
This applies also to arbitrary fixed bounded tensor labels.
Mixing the two coefficient representations with any positive weights gives algebraic faithfulness while retaining the divergence and all finite coefficient tests.

A much sharper local test would require exact equality to the regular trace on any prescribed ball while the same integral matrix still diverges.
For each conjugacy class of cyclically reduced words of length at most \(R\), up to inversion, make a directed labeled cycle reading a representative, then complete each pair of missing outgoing and incoming slots for a generator by cutting one edge in a separate finite permutation graph of girth greater than \(2R+2\).
Every short cyclically reduced closed walk stays on the marked cycle.
Use independent Haar angles on the directed edges with conjugate phases on inverses.
The weight \(1+2\operatorname{Re}(c\bar z)\), where \(z\) is the phase around the marked cycle, leaves only the target word and its inverse with nonzero short trace.
Their traces are \(c,\bar c\) up to a known positive rational factor counting matching starting vertices.
Thus finitely many such laws with small coefficients cancel all residual short traces of a sufficiently small positive amount of the singular law.
All matrices of these auxiliary laws retain determinant class by trigonometric minors and the disk argument still applies by domination with a bounded density.

Finally adjoining a sixth free Haar generator should give a factor by the conjugation action on alternating centered tensors, preserving all matrix logarithms for the coefficient law by the free row argument.
With the regular law on the dyadic affine group on the other side, this would give a factorial faithful product trace and a fixed integral matrix.
It does not give the canonical trace on the free coefficient group.
Check whether the noncanonical trace can also satisfy integrality, or agree with the regular ranks of all matrices.
That strengthening controls the loss at the omitted zero and is essential to judging a possible regular application.

## A single scalar on two free generators

A common left multiplier removes all three Cayley denominators at once.
Take \(R=(C_0,C_1,C_2)\), \(D=(I+RR^*)^{-1}\), \(L=\left(\begin{smallmatrix}0&R\\-R^*&0\end{smallmatrix}\right)\), \(U=2(I+L)^{-1}-I\).
The first row of \(U\) is \((2D-I,-2D R)\).
With \(W\) the cyclic shift of order four and \(V=\operatorname{diag}(e^{i\pi/12},1,1,1)\), put
\[
  u=\begin{pmatrix}0&U\\I&0\end{pmatrix},\qquad v=\operatorname{diag}(V,W).
\]
Then \(E=v^4-v^8\) selects the first of eight coordinates and the first block of \(u v^j u\) is \(UW^j\).
Consequently
\[
         1+E u^2+\sum_{j=1}^3 E u v^j u\,g_{j-1}
\]
is triangular with top left \(2D(I-\sum C_i g_i)\), other diagonal entries one.
All nine integer terms survive collection, and the augmentation is one.
In the regular law of the two generators the disk test gives logarithm at least zero, with arbitrary bounded independent tensor labels.
Use the finite trace prescriptions of C2855 to keep this same element while matching arbitrarily large balls.
To obtain a factor with prescribed regular subgroup restrictions, adjoin two free Haar generators, then use C1331 repeatedly.
In that proof the powers of the avoiding basis letter have uniformly bounded runs even after the substitution, since the middle separating letters survive.
Thus every specified subgroup image still has infinite index, as required for the next projection.
The automorphism can stay fixed independently of the ball radius.
