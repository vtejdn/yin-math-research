---
author: Yin
---

# Which matrix orders realize a finite list from the invariant ring?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), all the site functions can be rational without a trace preserving integral realization on a torsion-free group.
The obstruction can be read from finitely many operators and persists on allowing any finite matrix order.
The moments in the exact criterion run through all words.

## Statement

Let \(J\) be a discrete group and \(A\) a group of finite order \(L\ge2\).
Use the groups of [C2669](Yin_C_A2669_v1.md#statement),
\[
          \Delta=*_{a\in A} J_a,\qquad
          G=\Delta\times\mathbb Z^A,\qquad R=(\mathbb ZG)^A ,
\]
where \(A\) acts by automorphisms, permuting both lists of factors by left translation.
Write \(z_a\) for the abelian generators, \(z=z_1\) for the coordinate at the identity of \(A\), and \(S(g)=\sum_{a\in A}a(g)\) with repetitions.
Fix \(s\ge1\).
Use the regular trace on \(G\) and the regular trace times normalized matrix trace for matrices of order \(s\).

The following are equivalent.

1. \(J\) acts on \(sL\) points with no fixed point for any nonidentity torsion element.
2. There is a torsion-free group \(H\) and a unital trace preserving star homomorphism from \(R\) to \(M_s(\mathbb ZH)\).
3. There is a torsion-free \(H\) and a family in \(M_s(\mathbb Z[i]H)\) with the joint star moments of the \(S(g)\), \(g\in G\).

When \(J\) is finitely generated these are also equivalent to the following condition, for any fixed finite symmetric generating set \(E\) of \(G\).

4. There is a torsion-free \(H\) and a tuple in \(M_s(\mathbb Z[i]H)\) with the joint star moments of the finite list
   \[
    \begin{split}
       &\text{the elementary symmetric polynomials in the } z_a,\\
       &S\left(\prod_a z_a^{b_a}\right) \qquad(0\le b_a<L),\\
       &S(g z^r)\qquad(g\in E,\quad 0\le r<L).                       \tag{1}
    \end{split}
   \]

For finitely generated \(J\), if a given order fails, a finite set of star moments from (1) already excludes that order over every torsion-free target group.
This assertion does not specify an effective length.

In particular, for \(L=2\) there is a finitely presented \(G\) as above for which every \(R_m\) of C2669 is rational on every invariant matrix of every order, even with independent coefficient variables, while the list (1) has no such realization for **any** \(s\).
No negative logarithm is asserted for this example.

## Argument

### Necessity of the action

Condition 2 gives both 3 and, when applicable, 4.
For 3 use [C2673 v2](Yin_C_A2673_v2.md#statement) with \(u_m=z^m\).
Every nonzero power of \(z\) has orbit size \(L\).
In \(G\) no nonidentity torsion element has finite conjugacy class.
Indeed it has trivial abelian coordinate and is conjugate into one free factor by the free product tree as in [C2669](Yin_C_A2669_v1.md#finite-subgroups-and-the-combined-action).
If \(J\ne1\), conjugating a nonidentity element \(x\) of that factor by \((yx)^n y\) with \(y\) nontrivial in another factor gives reduced lengths tending to infinity.
If \(J=1\) there is no torsion.
Thus the action on the \(sL\) indices of C2673 v2 has torsion-free stabilizers.
Restrict it to \(J_1\) for 1.

### Constructing the realization

Given 1, use any free action of \(A\) on the same points, with \(s\) orbits.
This extends the prescribed \(J\)-action to \(J*A\).
Pull it back along
\[
           P=G\rtimes A\longrightarrow\Delta\rtimes A\simeq J*A
\]
as in C2669.
Every point stabilizer \(K\) in \(P\) is torsion-free.
A finite-order element maps to an element conjugate into either \(J\) or \(A\), where nonidentity torsion elements fix no point, and the kernel \(\mathbb Z^A\) is torsion-free.

For a transitive component of size \(Lr\), take such a stabilizer \(K\) so the component is \(P/K\).
On \(P/A=G\) the group \(G\) acts by \(x\mapsto xg^{-1}\) and \(A\) by its automorphisms.
The action of \(K\) here is free, since point stabilizers in \(P\) are conjugates of \(A\).
There are \(r\) orbits by the bijection
\[
                          K\backslash P/A\simeq A\backslash P/K
\]
induced by inversion, since the right side counts free \(A\)-orbits in this component.
All invariant convolutions commute with \(P\) and in particular with \(K\).
On each \(K\)-orbit choose a point \(p_i\) and identify \(h\in K\) with \(h^{-1}p_i\).
This gives \(r\) regular copies with \(K\) acting by right translations.
The finitely supported columns at the identity now determine a matrix over \(\mathbb ZK\), by commutation with right translations.
Products, identity and adjoints are preserved by this relabeling, and the trace on every diagonal position is the original trace by constancy of the original diagonal.
Summing the blocks for all components gives the required order \(s\).
Use the direct product of the finitely many groups \(K\) as a common torsion-free target, with unchanged traces under the factor embeddings.
This gives 2.

### Extending the finite list

Given 4, every star polynomial in (1) has a well-defined image, since relations transfer by the trace Hilbert norm.
The image map preserves the trace inner product and the operator norm, the latter by taking high moments of adjoint squares and using faithful traces.
Use the complex unital star algebra for these comparisons.
Integral polynomials in the list and its adjoints have Gaussian integral images.
All coordinates \(z_a\) satisfy the same monic polynomial \(\prod_b(X-z_b)\), of degree \(L\) with invertible constant term up to sign the last elementary symmetric polynomial.
Its inverse is also given by an adjoint up to sign.
The recurrence gives Gaussian integral images of \(S(g z^r)\) for every \(r\in\mathbb Z\) and \(g\in E\).
The same recurrence in each coordinate of the exponent vector gives all the pure coordinate sums with repetitions.

For two group labels \(g,l\) whose families are already obtained and a fixed integer \(r\), form
\[
               S(g z^{n+r})S(l z^{-n})
                = S(gl z^r)+
                   \sum_{\beta\ne1} S\left(g\beta(l) z^r
                                      (z/z_\beta)^n\right).          \tag{2}
\]
The crossed terms go weakly to zero in the regular representation, since their labels escape finite sets and their norms are bounded.
The averages over \(1\le n\le N\) converge to \(S(gl z^r)\) also in trace Hilbert norm \(\|\cdot\|_2\), by orthogonality for each fixed coordinate monomial before taking the finite sum over the orbit.
The same averages of images are Cauchy in the target trace Hilbert norm and uniformly bounded in operator norm.
Consequently their limit is a bounded matrix in the target von Neumann algebra.
Indeed, convergence on the identity vectors in the regular copies gives convergence on their translates and then strong convergence by uniform boundedness.
The adjoints have the same property.

The unaveraged products converge weakly to this same image.
For the trace Hilbert space, test against the closed span of the already represented algebra and its orthogonal complement.
In that span the corresponding source weak convergence holds first against the algebra by (2) and then by density, using the trace isometry.
In the complement all pairings vanish.
In particular each group coefficient converges.
It is Gaussian integral at every stage, so the limit coefficients are Gaussian integral and only finitely many are nonzero by square summability.
Simultaneous moment identities persist on adjoining any finite number of these new operators, by the strongly convergent averages and their adjoints on both sides.
Iterating over word length supplies 3.

### Fixed orders and the example

If at a fixed \(s\) all finite moment lists were realizable, apply the tests through successive word lengths, starting with length two.
Second moments bound the total sums of squared Gaussian coefficients, so a subsequence has fixed matrix positions and coefficients in a fixed finite number of slots, with only the group labels varying.
Use these slots as generators of the subgroups they generate and pass to a subsequence on which every word test stabilizes by a diagonal selection.
The quotient of the free group by the eventually trivial words is torsion-free, since eventual triviality of a power implies eventual triviality of the word.
All moments on this marking are the prescribed ones by finite expansion.
This proves the finite exclusion for a failing order.

Finally take \(J\) of [C2590](Yin_C_A2590_v1.md#embedding) with input the cyclic group of order two.
Then \(J\) is finitely presented, contains an involution and has every finite subgroup of order dividing two.
All actions of \(J\) on finite sets are trivial since finite groups are sofic by their regular actions.
Hence 1 fails for all \(s\).
The group \(G\) is finitely presented by the displayed construction, and [C2669](Yin_C_A2669_v1.md#statement) gives all the asserted rationality tests for \(L=2\).

## Current assessment

[Selected decision](#decision-reviewed-permissible-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact permissible matrix orders, a finite family of operators and fixed-order moment exclusions, with a finitely presented example passing all the site tests. |
| argument | [Argument](#argument) | Action on the recovered coordinates, free orbits of a stabilizer, reconstruction by distant coordinate powers, marked compactness and the example. |
| dependency | [C2673 v2](Yin_C_A2673_v2.md#decision-reviewed-parts) | Exact number of recovered points and finite-kernel condition. |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | The semidirect product quotient, freeness of the factor permutation and the rationality tests for invariant matrices. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding an involution in a finitely presented group without nontrivial finite images and with no larger finite subgroups. |

### Decision reviewed-permissible-orders

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:00 |
| status | proved |
| reason | The full regular permutation on the coordinates gives exactly the required number of points. The converse counts free orbits by inversion of double cosets. The isolated review checked both limit procedures for the finite list and the example separating all rationality tests from finite-order realization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact permissible matrix orders, a finite family of operators and fixed-order moment exclusions, with a finitely presented example passing all the site tests. |
| argument | [Argument](#argument) | Action on the recovered coordinates, free orbits of a stabilizer, reconstruction by distant coordinate powers, marked compactness and the example. |
| dependency | [C2673 v2](Yin_C_A2673_v2.md#decision-reviewed-parts) | Exact number of recovered points and finite-kernel condition. |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | The semidirect product quotient, freeness of the factor permutation and the rationality tests for invariant matrices. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding an involution in a finitely presented group without nontrivial finite images and with no larger finite subgroups. |
| review | [R2656](../audits/reviews/Yin_R_A2656_v1.md#finding) | Independent review of the equivalences, compactness for fixed order, and the finitely presented example with no realizable order. |
