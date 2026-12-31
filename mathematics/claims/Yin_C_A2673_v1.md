---
author: Yin
---

# The exact number of right orbits from integral Gram matrices

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), [C2672](Yin_C_A2672_v1.md#statement) produces a finite-index subgroup from a matrix realization of an invariant ring.
We recover the number of coordinates in the induced representation when infinitely many group elements have pairwise differences of full orbit size.
Here coefficients must be integral or Gaussian integral.

## Statement

Let \(G,H\) be discrete groups with \(H\) torsion-free, and \(A\) a group of order \(L<\infty\) acting on \(G\).
Write \(S(g)=\sum_{\alpha\in A}\alpha(g)\), with repetitions.
Assume there is an infinite sequence \(u_n\in G\) such that
\[
                        |A\cdot(u_m^{-1}u_n)|=L\qquad (m\ne n).       \tag{1}
\]
Suppose the family \(F(g)\in M_s(\mathbb Z[i]H)\) has exactly the joint star moments of \(S(g)\), using the regular group traces and **normalized** matrix trace on the target.
Take the Hilbert space of [C2672 (1)](Yin_C_A2672_v1.md#the-hilbert-space-and-its-finite-spans) with generating vectors \(v(g,j,h)\) and its commuting left \(G\) and right \(H\) actions.

There is an orthonormal basis indexed by
\(\{1,\ldots,sL\}\times H\), with right translation on the second coordinate, on which every \(g\in G\) acts by a permutation with fourth roots of unity as phases.
These permutations commute with right translation, so the action is by monomial matrices of order \(sL\) with entries in \(\{1,-1,i,-i\}H\) at the nonzero positions.
For integral rather than Gaussian integral coefficients the phases can be taken to be signs.

Consequently \(G\) acts on \(sL\) points with a homomorphism from each point stabilizer to \(H\) having finite kernel.
If no nonidentity torsion element of \(G\) has finite conjugacy class, these homomorphisms are injective.
In that case no nonidentity torsion element fixes a point.

## Argument

### Dimensions and pairings

Use the construction in [C2672](Yin_C_A2672_v1.md#the-hilbert-space-and-its-finite-spans) with \(D=1\).
Every finite list of group elements gives a closed span \(E\) of the corresponding generators, including all columns and right translates.
Its right dimension \(\dim_H E\) is the summed trace of the range projection in the regular copies there, equal to the trace rank of the list Gram matrix.
We use this dimension also on closed right-invariant subspaces of such finite spans.
It is independent of the isometric realization, since the partial isometry between two realizations has the same summed trace for its initial and final projections.
Indeed the two sums of squares agree by interchanging input and output and inverting the group variable, as in [C2672](Yin_C_A2672_v1.md#from-a-discrete-set-of-pairings-to-finitely-many-orbits).
Consequently dimensions are additive on orthogonal right-invariant summands and respect inclusions.

Put \(v_{n,j}=v(u_n,j,1)\), and let \(P_n\) project onto the span for \(u_n\).
For each \(n\), the \(v_{n,j}h\) are mutually orthogonal of squared norm \(L\) since \(F(1)=L I_s\).
Condition (1) gives
\[
        L\sum_{j=1}^s\|P_m v_{n,j}\|^2
       =\sum_{j,k,h}|\langle v_{m,k}h,v_{n,j}\rangle|^2
       =sL\qquad(m\ne n) .                                            \tag{2}
\]
The last equality uses the squared trace norm \(\tau_G(S(u_m^{-1}u_n)^* S(u_m^{-1}u_n))=L\), multiplied by \(s\) for the summed trace.

The supremum of the dimensions of finite spans is \(sL\).
The upper bound is in C2672.
For the first \(N\) elements of the sequence the Gram matrix has trace \(NsL\) and trace of its square \(NsL^2+N(N-1)sL\) by (2).
Cauchy–Schwarz against the support projection gives rank at least \(sNL/(L+N-1)\).

### Separating translates in finitely many columns

On a common subsequence of \(n\) we will write
\[
                v_{n,j}=\sum_a w_{j,a} y_{n,j,a}+r_{n,j},
                         \qquad y_{n,j,a}\in H .                      \tag{3}
\]
For each \(j\) the sum is finite, and each \(w_{j,a}\ne0\) is the weak limit of \(v_{n,j}y_{n,j,a}^{-1}\).
For \(a\ne b\) the elements \(y_{n,j,a}y_{n,j,b}^{-1}\) leave every finite set.
Pairings of all such limits and their \(G,H\) translates with each other and the original generators are Gaussian integers, by two successive weak limits in the closed discrete coefficient set.
They are ordinary integers for integral input.
In particular \(d_{j,a}=\|w_{j,a}\|^2\) is a positive integer.

Start with empty sums.
After each extraction the current remainder in the column, shifted back by any of its selected \(y_{n,j,a}^{-1}\), tends weakly to zero.
This follows from the defining weak limit and vanishing of the right action coefficients at infinity for the other terms, as proved in C2672.
If some generator has nonzero pairing with right translates of the remainder for infinitely many \(n\), select such shifts \(y_n^{-1}\) and pass to a subsequence.
The shifted remainders are bounded and have a weakly convergent subsequence, by weak compactness on the separable closed span of the sequence.
The limit is nonzero by discreteness of the pairings.
Each \(y_{n,j,a}y_n^{-1}\) must leave every finite set, since a constant subsequence would give weak limit zero by the previous remainder property.
Thus the same limit is obtained from the shifted original vectors, so we add it to (3) with shift \(y_n\).

The squared remainder norm in this column has limit
\[
                             L-\sum_a d_{j,a} .                       \tag{4}
\]
Indeed the summands in (3) are asymptotically orthogonal by the right action, and each has pairing with \(v_{n,j}\) tending to its own squared norm.
Formula (4) holds after every stage.
At most \(sL\) additions are possible in all columns together, passing to further subsequences as needed.
Upon termination the remainders are eventually orthogonal to each fixed finite span \(E\).
For each label and column of the list, nonzero pairing with even one right translate at infinitely many \(n\) would allow another extraction.

### No loss of squared norm

Write \(P_E\) for the projection onto such an \(E\) and \(d=\dim_H E\).
Adjoin the label \(u_n\) to its list to obtain \(E'\).
The isometry from \(s\) regular copies sending the unit coordinates at the identity to \(v_{n,j}/\sqrt L\) intertwines right translations.
Projection to \(E'\ominus E\) gives a contraction into a space of dimension at most \(sL-d\).
Taking the summed trace on the two sides as above yields
\[
                       \sum_j\|(I-P_E)v_{n,j}\|^2\le L(sL-d).
\]
On the other hand \(P_E r_{n,j}=0\) eventually, so by (3)
\[
                     \limsup_n\sum_j\|P_E v_{n,j}\|^2
                            \le\sum_{j,a} d_{j,a}.
\]
Take \(d\) arbitrarily close to \(sL\).
The original sum of squared norms is \(sL\), so (4) implies
\[
                  \sum_{j,a}d_{j,a}=sL,\qquad
                  \|r_{n,j}\|\longrightarrow0.                       \tag{5}
\]

Now fix any \(m\).
By (2), (3) and (5), using that \(P_m\) commutes with the right translations and the projected summands in a column are asymptotically orthogonal, we have
\[
       sL=L\sum_{j,a}\|P_m w_{j,a}\|^2
          =\sum_{j,a,k,h}|\langle v_{m,k}h,w_{j,a}\rangle|^2.         \tag{6}
\]
This holds for every \(m\) before selecting one large \(m\) along the subsequence.
For such an \(m\) every pairing
\(\langle v_{m,j}y_{m,j,a}^{-1},w_{j,a}\rangle\)
is exactly \(d_{j,a}\), by the defining limits, finiteness of the list and discreteness.
Using these terms in (6) gives \(sL\ge\sum_{j,a} d_{j,a}^2\).
Comparison with (5) forces every \(d_{j,a}=1\).

### The basis and the stabilizers

All translates of these unit vectors by the two actions are orthogonal unless they differ by a unit scalar in the coefficient lattice, by the integral pairings.
Their closed linear span is invariant under both groups.
It contains \(v(1,j,1)\), by applying \(u_n^{-1}\) to (3) and using (5).
It therefore contains the total generating family.
Choose one unit vector among these translates on each resulting line, consistently under right translation.
This is possible since the stabilizer in \(H\) of a line is finite by vanishing of coefficients at infinity and hence trivial.
The choice gives an orthonormal basis with the asserted phases.

If there are \(q\) distinct right orbits of lines in a finite selection, their normalized basis vectors and all their right translates give an isometry from \(q\) regular copies.
Project it to finite spans \(E\) as in C2672.
The trace bound and strong convergence of \(P_E\) give \(q\le sL\).
Thus the total number of orbits is finite.
Conversely all finite spans fit inside that many regular copies, so their dimension supremum \(sL\) is a lower bound for the number.
This proves the exact count.

A stabilizer of an orbit maps to \(H\) by the unique right displacement of its representative line.
This is a homomorphism by commutation, with kernel the stabilizer of the line in \(G\), which is finite by vanishing of the left action coefficients at infinity.
It is normal in a finite-index subgroup, so all elements in that kernel have finite conjugacy class.
Under the additional assumption the kernel is trivial and the stabilizer is torsion-free, as claimed.

## Current assessment

[Selected decision](#decision-automorphism-scope)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:47 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact number of free right orbits of basis lines, a monomial representation with integral phases and a point stabilizer criterion. |
| argument | [Argument](#argument) | Separation by shifts, exhaustion of the squared norms by finite-span dimension, use of distinct-label correlations and construction of the basis. |
| dependency | [C2672](Yin_C_A2672_v1.md#decision-reviewed-finite-index) | Hilbert space of the orbit sums, dimensions on finite spans, vanishing of coefficients on both sides and the trace comparison for right-equivariant operators. |

### Decision automorphism-scope

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:52 |
| status | open |
| reason | The proof and review use the group automorphism hypothesis of C2672. R2655 supplies a counterexample for actions merely on the underlying set. To remove any ambiguity in the statement and add a conclusion on the basis vectors, reserve adoption for a version making the action explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact number of free right orbits of basis lines, a monomial representation with integral phases and a point stabilizer criterion. |
| argument | [Argument](#argument) | Separation by shifts, exhaustion of the squared norms by finite-span dimension, use of distinct-label correlations and construction of the basis. |
| dependency | [C2672](Yin_C_A2672_v1.md#decision-reviewed-finite-index) | Hilbert space of the orbit sums, dimensions on finite spans, vanishing of coefficients on both sides and the trace comparison for right-equivariant operators. |
| review | [R2655](../audits/reviews/Yin_R_A2655_v1.md#finding) | Independent review valid for automorphisms, with the failure under a broader reading exhibited explicitly. |
