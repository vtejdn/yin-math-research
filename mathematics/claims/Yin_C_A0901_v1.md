---
author: Yin
---

# Recovering division closure by discreteness on each finite set of coefficients

A finite denominator for integral ranks can suffice to settle the deletion test with complex coefficients.
The approximation by group polynomials in [C412](Yin_C_A0412_v1.md#statement) needs discreteness only for the chosen input and one fixed algebra of approximants.
The matrix sizes of the simple rings containing these data may depend on the input.

## Statement

### A finite center of projections

Use the group trace on the left regular representation of a discrete group \(G\), summed on matrices, and the notation \(D_k,R_k,d_k\) of [C900](Yin_C_A0900_v1.md#central-zero-sets-and-the-larger-ring).
Assume \(d_k<\infty\) for some conjugation-stable subfield \(k\subseteq\mathbb C\), possibly \(\mathbb Q\).
Write \(D=D_{\mathbb C}\), \(R=R_{\mathbb C}\).
Suppose \(R\) has only finitely many central projections.
Let \(e_i\) be their atoms and set \(r_i(X)=\operatorname{rk}(e_i X)/\tau(e_i)\).

Then the following conditions are equivalent.

1. \(D=R\).
2. Every \(e_i\) belongs to \(D\).
3. There are no distinct probability vectors \(a,b\) on the atoms with \(\sum_i a_i r_i(X)\le\sum_i b_i r_i(X)\) for every finite matrix \(X\) over \(\mathbb C G\).
4. For each \(i\) some finite matrix over \(\mathbb C G\) has its strict minimum block rank at \(i\), that is, \(r_i(X)<r_j(X)\) for all \(j\ne i\).

In particular for every ICC group the sole assumption \(d_{\mathbb Q}(G)<\infty\) implies \(D=R\).
This does not presume \(d_{\mathbb C}(G)<\infty\) or any bound on the nilpotence index of \(R\).

### The integral test on direct powers

Let \(G\) be countable and torsion-free.
If
\[
           \liminf_{j\to\infty}
            \frac{\log_2 d_{\mathbb Q}(G^j)}{j^2}<1,                \tag{1}
\]
then \(D=R\) and this ring is a directed union of simple Artinian rings with the same unit.
Here infinite denominators give infinite logarithms.
The test (1) uses only matrices over the integers, by clearing denominators.
For finitely generated \(G\) satisfying either sufficient condition above, solvability of [equation (1) of A0003](../tasks/Yin_T_A0003_v3.md#contract) with its stated quantifiers is equivalent to membership in \(D\) for every affiliated input.
We do not claim a uniform bound on the matrix sizes of the stages under (1).

## Argument

### Discrete ranks for an input and the approximations

By [C900, (1)](Yin_C_A0900_v1.md#decision-reviewed-central-extension), any finite list of matrices over \(R\) lies in a single finite product of simple matrix rings, one stage for each atom \(e_i\).
Enlarge the finitely generated field used at each stage to include the image of the scalar \(i=\sqrt{-1}\) and the conjugates of all its field generators.
The center fields are stable under adjoints, and each enlarged stage is the division closure of its coefficient field together with its original compressed block of \(R_k\), hence stable under adjoints.
It is regular by the matrix description and contains the orthogonal supports of its matrices by the same idempotent and kernel formula as in C900.
The product of the stages contains the whole group ring over \(\mathbb Q+i\mathbb Q\).
The \(e_i\)-normalized ranks in these stages have some fixed denominators \(b_i\) depending on the list.

In particular for \(A\in M_{m,n}(R)\) and \(l\ge1\) there is a matrix \(V\in M_{n,l}(\mathbb C G)\) satisfying
\[
                   r_i(AV)=\min(r_i(A),l) \quad\text{for all }i.     \tag{2}
\]
Use the [compression argument of C412](Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers) in the product just chosen for \(A\).
With \(P\) its initial projection choose a matrix in that product with image in \(P\) of the stated ranks, by linear algebra separately over the division rings.
Take the polar partial isometry \(V_0\) with the same initial and final projections as this choice.
Approximate \(V_0\) in the tracial Hilbert norm by matrices \(V_j\) over \((\mathbb Q+i\mathbb Q)G\) using finitely supported vectors at the identity.
On the intersection of its initial space with \(\ker(PV_j)\), the operator \(V_0-PV_j\) acts isometrically.
Hence on each atom the trace dimension inequality gives
\[
    0\le \tau(e_i)(\min(r_i(A),l)-r_i(AV_j))
                                \le\|V_0-PV_j\|_2^2\longrightarrow0.
\]
Here \(AV_j\) and \(PV_j\) have identical column kernels.
A positive difference on the left is at least \(\tau(e_i)/b_i\) since all \(V_j\) belong to the same stages as \(A\).
This proves (2).
Taking adjoints gives its row version.

### Isolating the projections

Condition 1 implies 2.
The [Schur realization and separation argument of C412](Yin_C_A0412_v1.md#from-comparison-to-a-strict-minimum) is independent of the rank denominators.
An inequality in condition 3 passes to all matrices over \(D\) by subtracting the common pivot size from the two bordered ranks.
Testing at each \(e_i\) under condition 2 forces \(a_i\le b_i\), hence equality.
If a strict minimum at \(i\) is impossible, separation of the cone generated by \((r_j(X)-r_i(X))_{j\ne i}\) and the negative coordinate directions from the strictly positive orthant yields a convex combination of the other ranks bounded by \(r_i\).
A strictly positive combination could be made rational in its coefficients by perturbation and implemented by direct sums.
This proves \(2\Rightarrow3\Rightarrow4\), including the vacuous strict minimum for a single atom.

For \(4\Rightarrow2\) take the finite witness list and clear the **normalized** ranks by direct sums, using their rationality in the chosen stages.
Now apply [C412 on isolation](Yin_C_A0412_v1.md#isolating-the-summands-and-recovering-kernels), replacing its formula (6) by (2).
Specifically, truncate each witness at its minimal rank plus one by a column multiplier.
The resulting rank vector is constant minus the coordinate vector at its minimizing atom.
Summing those for indices other than \(i\) gives a vector \(a\mathbf 1+\mathbf e_i\) with integral \(a\ge0\) when there are at least two atoms.
Removing \(a\) full rows by (2) and the Gram projection leaves the vector \(\mathbf e_i\).
Compress on both sides to a scalar \(t_i\in D\) of that rank vector.
The support of \(t_i t_i^*\) is \(e_i\), so
\[
                     e_i=t_i t_i^*\left(\sum_j t_j t_j^*\right)^{-1}
                               \in D .
\]
For a single atom the unit already works.

Finally under condition 2 take \(x\in D\) and an atom with \(r_i(x)>0\).
Choose \(q\ge1\) so \(p=q r_i(x)\) is an integer.
For \(A=I_q\otimes e_i x\) take \(W=AV\) with \(p\) columns as in (2).
Its left support equals that of \(A\), since inclusion holds and the ranks agree.
The formula
\[
              W\big(W^*W+(I-e_i)I_p\big)^{-1}W^*
\]
gives that support over \(D\), by [positive pivot inversion](Yin_C_A0132_v1.md#argument) in the full matrix size.
A diagonal entry gives the left support of \(e_i x\).
The other atoms of positive rank are treated with their own \(p,q\).
Summation and application to \(x^*\) give the kernel projection of \(x\).
Adding this projection to \(x^*x\), inverting and multiplying by \(x^*\) recovers the inverse on supports in \(D\), proving condition 1.
For an ICC group the central projections in \(R\) are scalar by C900, so condition 2 is automatic.

### Direct powers without a nilpotence hypothesis

Under (1), \(d_{\mathbb Q}(G)\) is finite by subgroup restriction to a coordinate of any power of finite denominator.
By [C799, (5)](Yin_C_A0799_v1.md#consequences-for-group-rings) there is no nontrivial central projection in \(R_{\mathbb Q}(G^m)\) for any \(m\ge1\).
Thus the smaller ring on \(G\) has one simple block.
Apply the [alternating determinant in C789](Yin_C_A0789_v1.md#passing-to-the-smaller-center) to its center \(F\).
That argument from the display (3) there uses no bound on the larger ring.
For a nonzero element \(z=\sum_{i=1}^m c_i u_i\) in the actual complex span of \(F\), take the \(u_i\in F\) linearly independent over \(\mathbb C\).
The determinant of their coordinate copies is nonzero and central in \(R_{\mathbb Q}(G^m)\).
If \(z\) had nonzero kernel projection \(P\), that determinant would vanish on \(P^{\otimes m}\) by the same scalar dependence, giving a proper nonzero central kernel projection in the smaller ring on the power.
This is excluded.
Thus every nonzero element of that span is a unit.
The Boolean algebra in C900 has just the trivial projections, proving the conclusion by (1) there and condition 2 above.

For the commutator conclusion [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) identifies solvability exactly with \(R\).
This gives the assertion for \(D\) by the proved equality.

## Current assessment

[Selected decision](#decision-reviewed-local-deletion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:09 |
| status | open |
| reason | Check the replacement of the common complex denominator by finite stages and the consequent deletion test on integral powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite smaller denominator and finite center of projections, equivalent criteria, ICC case, quadratic logarithmic growth threshold on torsion-free groups and the exact equation of A0003. |
| argument | [Argument](#argument) | Discrete block ranks for a fixed list and all its rational complex approximants, block isolation and the alternation argument on powers. |
| dependency | [C900](Yin_C_A0900_v1.md#decision-reviewed-central-extension) | The actual directed stages on each atom, involution and trace normalization. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Compression, comparison, Schur realization and block isolation with the changed denominator argument. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Positive affiliated matrix inversion over the division closure. |
| dependency | [C789](Yin_C_A0789_v1.md#passing-to-the-smaller-center) | Nonzero central alternation on a power after establishing simplicity over the smaller field. |
| dependency | [C799](Yin_C_A0799_v1.md#decision-reviewed-resonance) | Lower bound (5) for any nontrivial central projection on a power of a countable torsion-free group. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The finite-rank equation for the regular closure. |

### Decision reviewed-local-deletion

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:14 |
| status | proved |
| reason | A finite set of inputs and all approximants over the rational complex group ring lie in the same product of simple matrix rings. This gives the discrete comparison needed to isolate the central projections and yields the integral growth criterion by alternation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite smaller denominator and finite center of projections, equivalent criteria, ICC case, quadratic logarithmic growth threshold on torsion-free groups and the exact equation of A0003. |
| argument | [Argument](#argument) | Discrete block ranks for a fixed list and all its rational complex approximants, block isolation and the alternation argument on powers. |
| dependency | [C900](Yin_C_A0900_v1.md#decision-reviewed-central-extension) | The actual directed stages on each atom, involution and trace normalization. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Compression, comparison, Schur realization and block isolation with the changed denominator argument. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Positive affiliated matrix inversion over the division closure. |
| dependency | [C789](Yin_C_A0789_v1.md#passing-to-the-smaller-center) | Nonzero central alternation on a power after establishing simplicity over the smaller field. |
| dependency | [C799](Yin_C_A0799_v1.md#decision-reviewed-resonance) | Lower bound (5) for any nontrivial central projection on a power of a countable torsion-free group. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The finite-rank equation for the regular closure. |
| review | [R858](../audits/reviews/Yin_R_A0858_v1.md#finding) | Independent verification of finite stage compression, rank vectors and both directions, the unconditional resonance count and equality with the solution set of the finite-rank equation. |
