---
author: Yin
---

# Stability of the endpoint determinants just above the critical norm

The two-ray calculation with strict norm continues a short distance above the threshold.
One pair of contacts on a geodesic has to be tested separately.
The other borderline pair would force orthogonality at one terminal and so preclude the two required nonzero determinants.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [the line calculation of C1778](Yin_C_A1778_v1.md#argument) and [the successive layer tests of C1779](Yin_C_A1779_v1.md#argument).

## Statement

Let \(K\) be a finite connected simple signed bipartite graph on \(n\ge3\) vertices with no cut vertex.
Use distinct terminals \(u,v\) and the two absolute determinants \(d_+,d_-\) of [C1779](Yin_C_A1779_v1.md#statement), with \(d_+d_->0\).
Let \(A\) be the adjacency after attaching one infinite ray to each terminal.
Write \(s=2^{-1/2}\), \(\lambda=3s\).

There is an absolute \(\epsilon_0>0\) with the following property.
Suppose
\[
                            \|A\|\le\lambda+\epsilon_0\,2^{-n/2}.  \tag{1}
\]
Choose a shortest path \(P_0,\ldots,P_m\) from \(u\) to \(v\).
Assume there are no two vertices off this path meeting it just at \(P_i\) and just at \(P_{i+2}\), respectively, for the same \(i\).
Then \(K\) satisfies the shape conclusion of [C1778](Yin_C_A1778_v1.md#statement), the terminals are opposite and
\[
                    (d_+,d_-)\in\{(2,1),(3,1)\}.                  \tag{2}
\]
The bound does not specify a numerical \(\epsilon_0\).

## Argument

Take a sequence satisfying all the other hypotheses with
\[
          \|A\|\le\lambda+\epsilon,\quad \epsilon>0,\quad
                              2^{n/2}\epsilon\longrightarrow0 .
\]
It suffices to prove the conclusions eventually on every such sequence.
We have \(2m\le n\), since each intermediate distance layer from \(u\) must have at least two vertices to avoid separating the terminals.
We use uniform constants below, permitting bounded as well as increasing sizes.

### Contacts at equality

Use [the line and notation of C1778](Yin_C_A1778_v1.md#eliminating-a-line), extending the chosen path by the two rays and switching the signs on the line to positive.
Its matrix \(Q\) after eliminating the line at \(\lambda\) now satisfies
\[
                               Q\ge-C\epsilon I .                   \tag{3}
\]
Indeed use the minimizing extension of the remaining coordinates to the line for \((\lambda I-A)/s\).
The extension has uniformly bounded norm since \(\lambda>2\) and the coupling is bounded by \(\|A\|\).
This proves (3) even if the whole operator at \(\lambda\) is indefinite.

All diagonal tests and all direct-edge restrictions of C1778 persist except possibly the exclusion at span \(L=2\).
Indeed the excluded wrong signs, duplicates and incorrect choices at spans one and three violate the bound by a fixed positive amount.
The two single contacts at distance two are excluded by hypothesis.
It remains to exclude \(A_i,B_{i+1}\) in the notation for contacts, and its reversal.

Switch the signs so both contacts have positive incidence at \(P_i\).
Take the vector equal to \(3s\) at \(P_i\), continuing to the left on the line with value \(3s^{j+1}\) at \(P_{i-j}\), \(j\ge1\).
Give value one to \(P_{i+1}\) and the two contacts, zero everywhere else.
The three vertices of value one have just the one neighbor \(P_i\) within this support, and at \(P_i\) the sum is \(3+3/2\).
Thus the eigenvalue equation at \(\lambda\) holds throughout the support.
Its squared norm is bounded independently of the size.
Consequently the image under \(A\) on the complement has norm \(O(\sqrt\epsilon)\), by the norm bound on \(A\).

An extra neighbor of any \(P_{i-j}\) with \(1\le j\le i\) would give an outside coordinate of modulus at least \(c s^m\) for an absolute \(c>0\).
Indeed the earlier line values in that coordinate consist of one term or two spaced two apart.
Their signed sum has modulus \(3s^{k+1}\) or \(9s^{k+1}\) for some \(1\le k\le m\), using the deeper distance when there are two.
The remaining contributions are integers, since \(P_i\) already has its four neighbors, the degree bound given by testing a vertex.
These displayed numbers are never integers, by irrationality or the odd numerator, and once below one half their distance to the integers equals the number itself.
The finitely many larger cases give the same estimate with a smaller constant.
But \(\sqrt\epsilon=o(s^m)\).
Hence \(i=0\) by minimum degree two at \(u\) in \(K\).

At \(i=0\) every other row, putting \(u\) on the row side, is orthogonal to its row in the finite graph.
Indeed its product with that row is precisely its image coordinate from the three unit values, an integer which must vanish.
If \(v\) is on the same side, the state deleting \(u\) has all other rows, and its nonsingular square cannot have this nonzero orthogonal vector.
If \(v\) is opposite it is not adjacent to \(u\), since the double contact requires \(m\ge2\).
The state deleting both terminals again has a nonzero vector, the row of \(u\) with its zero entry at \(v\) removed, orthogonal to all its rows.
The same reasoning applies from the other end, since exchanging the two terminals preserves the nonvanishing hypothesis.
This contradiction proves all the contact restrictions.

### Paths beyond the contacts

Let \(U\) consist of the vertices of \(K\) neither on the line nor contacts.
Every vertex at distance \(k\) from the contact set in \(U\) together with the contacts has \(k\le n/2+1\).
Indeed the distance to the finite line segment is \(k+1\), and every intermediate positive distance layer in \(K\) must have at least two vertices.
Otherwise its single vertex separates the given vertex from that segment.

As in [C1778](Yin_C_A1778_v1.md#paths-beyond-the-contacts), the contacts have diagonal one, the vertices of \(U\) diagonal three.
Use a shortest path from the contacts to a vertex at distance \(k\), allowing \(k=0\) for the initial test on a contact.
We prove by induction on \(k\) that there is at most one neighbor in \(U\) besides the predecessor, with no predecessor counted when \(k=0\).
Any such further neighbor has no edge to an earlier path vertex.
Indeed the shortest path is induced and each earlier vertex has already used its one forward neighbor by induction.

If there are two such neighbors, use the principal matrix on the path and these two independent vertices.
Switch signs along this tree to give negative off-diagonal entries.
In the form \(Q\), eliminating the path up to but excluding its last point gives unit pivots by \(3-2=1\).
Give the last point value one and its two successors value \(\sqrt2/3\), and take the minimizing earlier values.
The form is then \(1-4/3\), whereas the squared norm is \(O(2^k)\), since the minimizing values multiply by \(\sqrt2\) at each backward step.
This contradicts (3) and \(\epsilon 2^k=o(1)\).
This proves the induction and gives precisely the path components and endpoint contacts in C1778.

Use two distinct contacts \(x,y\) meeting the same path component, at separation \(l\) through it, allowing two contacts at the same endpoint.
With \(a_l,b_l\) from C1778, the estimate on their off-diagonal becomes
\[
  \frac{s^l}{1+s^l}-O(\epsilon)\ \le\ |Q_{xy}|\ \le\
                           \frac{s^l}{1-s^l}+O(\epsilon).           \tag{4}
\]
Indeed the minimizing extension through the interior at \(\lambda\) has bounded norm by the geometric interpolation, so the two-by-two form after elimination is bounded below by \(-C'\epsilon I\).
As \(l\le n\), we have \(s^l\ge2^{-n/2}\), and a zero entry is still impossible.
An additional direct edge would again need \(l\ge3\), giving a fixed contradiction in the upper bound.
Hence \(|Q_{xy}|=2s^L\), \(3\le L\le m\).
If \(L\le l\) the gap from the upper bound without the error is at least
\[
                         (2-1/(1-s^3))s^L ,
\]
too large by (4).
Thus \(L=l+2\) as before.

The exclusion of a third contact on a component now follows verbatim from the three span equations of C1778.
For an intervening contact the two entries to the ends, after the interior is eliminated, are unchanged.
By (3) their moduli are at most
\[
                  \sqrt{(a_l+C'\epsilon)(1+C'\epsilon)}<s^{l-1}
\]
eventually, since \(l<m\), \(a_l\le (4/3)s^{2l}\) and \(\epsilon=o(2^{-m})\).
The strict comparison with \(s^{l-1}\), the direct-contact restrictions and the equality \(L=l+2\) are the spectral inputs in [the remaining exclusions](Yin_C_A1778_v1.md#where-another-contact-can-lie).
Thus the same exclusions and [layer count](Yin_C_A1778_v1.md#counting-the-layers) give the asserted shape.

### Positive tests at the successive layers

For the square the conclusion is immediate.
Otherwise parity and balance still force odd \(m\), opposite terminals and the determinant calculation [C1779 (2)](Yin_C_A1779_v1.md#a-single-block).
We justify using the discrete restrictions from its pivot argument with the norm error in (1).

Eliminate the rays now at \(\lambda+2\epsilon\) in the form divided by \(s\).
The interior diagonal is \(3+O(\epsilon)\), the two terminal diagonals \(2+O(\epsilon)\), with changes nonnegative by the decreasing ray resolvent.
The latter estimate follows from the resolvent identity since \(\lambda>2\).
All pivots in [C1779 (3)](Yin_C_A1779_v1.md#positivity-from-the-two-rays) are then positive definite, with these diagonal changes.
We need only estimates up to the first step of mixed type with the second eigenvalue at most \(7/3\) in the unperturbed calculation, followed by a bounded number of steps.

After normalizing signed permutations as there, the unperturbed forms with eigenvalues \(1,h\), \(2<h\le3\), stay within \(o(1)\) of the actual forms throughout these permutation runs.
Indeed the initial error is \(O(\epsilon)\).
For a permutation step the positive semidefinite error increases in norm to at most twice its old norm plus \(O(\epsilon)\), since both inverses have norm at most one.
The possible initial mixed step at \(h=3\) gives \(O(\epsilon)\) error at its output by the same inverse comparison with a bounded matrix multiplier.
Thereafter the geometric sum of errors is \(O(2^m\epsilon)=o(1)\).
This comparison applies inductively along the actual discrete choices.

At these steps a double row proportional to \(a=(1,1)^{\mathsf T}\) still fails by a fixed margin.
Two other double rows at \(h\le7/3\) fail since \(3-8/h\le-3/7\), and at the first step are excluded by the required nonzero odd determinant.
Thus the only other possibility remains the mixed matrix \(K_0\) or \(K_0J\) there.
For such a step at \(h\le7/3\) the resulting matrix is at most \(D(7/3)+o(1)I\) in order.
All impossibilities in [the continuation calculation](Yin_C_A1779_v1.md#why-there-can-be-no-further-layer) at \(D(7/3)\) hold by strict margins, and similarly at the sole next candidate \(E\).
Both comparison matrices are positive definite.
By continuity after enlarging them by \(o(1)I\), and monotonicity of the tests in the starting pivot, the same exclusions therefore hold with the perturbed diagonals.
No further layer is possible after this mixed step.
The terminal \(w=\pm a\) also fails by a fixed margin at either kind of final test.
Consequently the discrete factors in (2) of C1779 satisfy the same restrictions as there, irrespective of how close the test for the other terminal signs is to equality.
Its [determinant calculation](Yin_C_A1779_v1.md#the-two-determinants) yields (2).

## Current assessment

[Selected decision](#decision-reviewed-stable-pairs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:02 |
| status | open |
| reason | The scale of stability, the treatment of the one-ended equality and the layer tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable two-ray classification and exact nonzero endpoint determinants within a constant times two to the negative half-size, excluding a specified pair of contacts. |
| argument | [Argument](#argument) | An exact one-ended vector, path tests at controlled distances and stability of the two-dimensional pivot inequalities. |
| dependency | [C1778](Yin_C_A1778_v1.md#decision-reviewed-two-layers) | The line matrix, the interior path formula and the counting argument using the recovered restrictions. |
| dependency | [C1779](Yin_C_A1779_v1.md#decision-reviewed-two-primes) | Layer elimination, strict exclusions at the comparison matrices and evaluation of the two determinants. |

### Decision reviewed-stable-pairs

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:06 |
| status | proved |
| reason | I accept the proof after checking the single-ended test, the size bounds for paths and the uniform errors in the successive pivots against R1742. The separated pair of single contacts is still excluded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable two-ray classification and exact nonzero endpoint determinants within a constant times two to the negative half-size, excluding a specified pair of contacts. |
| argument | [Argument](#argument) | An exact one-ended vector, path tests at controlled distances and stability of the two-dimensional pivot inequalities. |
| dependency | [C1778](Yin_C_A1778_v1.md#decision-reviewed-two-layers) | The line matrix, the interior path formula and the counting argument using the recovered restrictions. |
| dependency | [C1779](Yin_C_A1779_v1.md#decision-reviewed-two-primes) | Layer elimination, strict exclusions at the comparison matrices and evaluation of the two determinants. |
| review | [R1742](../audits/reviews/Yin_R_A1742_v1.md#finding) | Independent inspection of the full statement and proof, including the C1778 and C1779 arguments at the invoked steps. |
