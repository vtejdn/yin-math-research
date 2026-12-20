---
author: Yin
---

# All limits of the spectral measure at a rank given by its measure

Specialization of prime ideals gives a necessary order on limits of the measure in [C1034](Yin_C_A1034_v1.md#a-spectral-measure).
We realize every permitted change by a sequence with exactly constant spectral measure.
The construction uses finite length at the more special prime and the rank of a field at the more general one.

## Statement

### Lifting length

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank, \(K=Z(E)\).
For a commutative Artinian local \(K\)-algebra \(B\) and a nonzero finite \(B\)-module \(M\), the rank on matrices over \(B\) given by
\[
          V\ \longmapsto\
          \frac{\ell_B(\operatorname{im}(V:M^n\to M^m))}{\ell_B(M)}
                                                                    \tag{1}
\]
extends to a normalized Sylvester matrix rank on \(E\otimes_K B\).
Here \(V\) has size \(m\)-by-\(n\), and \(\ell_B\) denotes composition length.
There is no assumption of separability or finite generation of the residue field over \(K\).

### The graph at the closed face

Let \(A\) be any nonzero Noetherian commutative \(K\)-algebra, \(S=E\otimes_K A\).
Give the normalized ranks on \(S\) the topology of pointwise convergence on all matrices.
Use the probability \(\mu_\rho\) of [C1034](Yin_C_A1034_v1.md#statement) on the constructible spectrum \(X=\operatorname{Spec}A\), the residue ranks \(r_{\mathfrak p}\) and
\[
                       \mathscr S\rho=\int r_{\mathfrak p}\,d\mu_\rho.
\]
Let \(\theta,\eta\) be fixed by \(\mathscr S\), equivalently satisfying the square identities on \(A\).
The following are equivalent.

1. \((\theta,\eta)\) is in the closure of the graph of \(\mathscr S\).
2. \(\eta\le\theta\) on every matrix.
3. There is a regular coupling of \(\mu_\theta,\mu_\eta\) giving full mass to pairs \((\mathfrak p,\mathfrak q)\) with \(\mathfrak p\subseteq\mathfrak q\).
4. There is a sequence of ranks \(\rho_i\to\theta\) with \(\mathscr S\rho_i=\eta\) for **every** \(i\).

Viewed on the **whole** rank space, \(\mathscr S\) is continuous at such a \(\theta\) if and only if every point of positive \(\mu_\theta\)-mass is a maximal ideal.
The same mass condition is sufficient at any rank.
Thus \(\mathscr S\) is continuous everywhere if and only if \(A\) has Krull dimension zero.

## Argument

### Length with a prescribed ground field

Let \(L=B/\mathfrak b\) for the maximal ideal \(\mathfrak b\) of \(B\).
Use the [Cohen structure theorem](../audits/literature/The26b/readme.md#yin-on-artinian-quotients).
The ring is complete because \(\mathfrak b\) is nilpotent, and contains a field.
Choose a coefficient field inside \(B\) identified with \(L\) by reduction.
It need not contain the given image of \(K\).
Both \(B\) and \(M\) have finite length, and lengths of their subquotients are exactly dimensions over this coefficient field since the simple factor is \(L\).

Fix \(L\)-bases of \(B\) and \(M\), the former given by the unit followed by a basis of \(\mathfrak b\).
Let \(k_*\) be the prime field.
For any subfield \(k\subseteq K\) finitely generated over \(k_*\), take a subfield \(L_0\subseteq L\) finitely generated over \(k_*\) containing the structure constants for multiplication and module action and the coordinates in \(B\) of a finite field generating set of \(k\).
One can include any other finite list of elements of \(L\).
The spans of the bases over \(L_0\) give a local algebra \(B_0\subseteq B\) and a module \(M_0\subseteq M\).
Indeed the span of the basis of \(\mathfrak b\) is a nilpotent ideal of \(B_0\) with quotient \(L_0\).
Every element of \(B_0\) invertible in \(B\) is invertible in \(B_0\), by the finite geometric series.
Thus \(B_0\) contains the actual image of \(k\).
Its reduction identifies \(k\) with a subfield \(\bar k\) in \(L_0\).

Choose a finite transcendence basis \(t\) of \(L_0/\bar k\) and use its lifts through the chosen coefficient field.
They are algebraically independent over the given copy of \(k\), and every nonzero polynomial in them over \(k\) is a unit in \(B_0\) by reduction.
They give a field \(H=k(t)\) in \(B_0\) with residue field image \(\bar k(t)\).
Write \(b=[L_0:\bar k(t)]<\infty\), using finite generation.
For every finite \(B_0\)-module the \(H\)-dimension is \(b\) times the \(L_0\)-dimension.
Both are additive on a composition series, with dimensions \(b\) and one on the simple factor, irrespective of how \(k\) was embedded.

Represent \(B_0\) by its action on the \(H\)-space \(M_0\) of dimension \(d=b\dim_L M\).
With an independent tuple of indeterminates \(z\) of the same size as \(t\), send \(H\) into \(K(z)\) by the given inclusion on \(k\) and \(t\mapsto z\).
In particular this map need not preserve any further relations with the rest of \(K\).
There is a unital map
\[
                   E\otimes_k B_0\longrightarrow M_d(E\otimes_K K(z))
\]
sending \(E\) to constant diagonal matrices and using that representation on \(B_0\).
The two actions commute and agree on \(k\).
Use the rank of [C1023](Yin_C_A1023_v1.md#statement) on the coefficient extension, dividing the rank of expanded matrices by \(d\).
This gives a normalized rank.
For a matrix with entries in \(B_0\) its value is (1).
Indeed the expanded matrix has scalar entries in the embedded field \(H\), so its rank there is the ordinary field rank by elimination.
The factor \(b\) cancels between image and domain scale, and extension from \(L_0\) to \(L\) recovers the action on \(M\) with the same image dimension.

To pass to the full tensor product, work first over \(k_*\).
For the directed pairs \((k,L_0)\) ordered by inclusion, pull each rank back to \(E\otimes_{k_*} B_0\), a subring of \(E\otimes_{k_*} B\).
These subrings exhaust the latter ring.
Fill unused matrix coordinates by zero and take a cluster limit along the directed tails in the product of the compact rank intervals.
Each rank axiom involves only finitely many matrices, so holds eventually and hence at the limit.
The value (1) is also eventually exact on each \(B\)-matrix.
For every \(c\in K\) the difference between its two copies has rank zero eventually, by taking \(k\) to contain \(c\).
Thus the limiting rank kills the entire ideal of these differences by the product bounds and subadditivity.
It descends to \(E\otimes_K B\) because changing entries by rank-zero elements leaves the matrix rank unchanged.
This proves the first assertion.

### Realizing one specialization

Fix \(\mathfrak p\subseteq\mathfrak q\).
Use the Noetherian local domain
\[
       T=(A/\mathfrak p)_{\mathfrak q/\mathfrak p},
        \qquad \mathfrak m=(\mathfrak q/\mathfrak p)T,
        \qquad h(n)=\ell_T(T/\mathfrak m^n)\quad(n\ge1).
\]
For \(B=M=T/\mathfrak m^n\) take a rank from (1) and pull it back to \(S\), calling it \(\sigma_n\).
Every \(a\in\mathfrak q\) has \(n\)-th power zero there and each \(a\notin\mathfrak q\) acts by a unit.
Thus \(\mathscr S\sigma_n=r_{\mathfrak q}\) exactly.

The positive nondecreasing function \(h\) is polynomially bounded.
If \(\mathfrak m\) has \(d_0\) generators, each successive quotient is spanned over the residue field by monomials of the corresponding degree, giving at most the number of monomials of degrees below \(n\) in \(d_0\) variables in total.
Choose strictly increasing \(n_i>i\), \(i\ge2\), with
\[
                        h(n_i-i)>(1-1/i)h(n_i).
\]
For each fixed \(i\), failure for all sufficiently large \(n\) would force exponential growth in steps of length \(i\).
The same sequence therefore has \(h(n_i-c)/h(n_i)\to1\) for **every** fixed nonnegative integer \(c\).

An element \(a\in A\setminus\mathfrak p\) has nonzero image \(x\) in \(T\).
By [Artin–Rees](../audits/literature/The26b/readme.md#yin-on-artinian-quotients) for \(xT\subseteq T\) there is a fixed \(c\) with
\[
             xT\cap\mathfrak m^n\subseteq x\mathfrak m^{n-c}
                                      \quad(n\ge c).
\]
Cancellation of \(x\) in the domain puts the multiplication kernel modulo \(\mathfrak m^n\) inside \(\mathfrak m^{n-c}/\mathfrak m^n\).
Thus \(\sigma_n(a)\ge h(n-c)/h(n)\) for \(n>c\), by (1).
Every element of \(\mathfrak p\) acts by zero.
Each cluster rank of \(\sigma_{n_i}\) consequently has the zero and one values on \(A\) that force \(r_{\mathfrak p}\) by [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face).
Compactness gives convergence on **all** matrices to \(r_{\mathfrak p}\), with no countability condition on the rings.

### Couplings and continuity

The graph lies in the closed order relation by C1034, giving 1 to 2.
The equivalence of 2 and 3 is [C1035, (1)](Yin_C_A1035_v1.md#statement) with \(\theta\) here as its first marginal rank.
By [C1036](Yin_C_A1036_v1.md#the-primary-ranks) both measures are concentrated on countable sets.
A coupling as in 3 therefore gives countably many ordered pairs with positive masses summing to one.
For each pair choose the sequence just constructed.
Their termwise mixture with those masses gives \(\rho_i\).
The uniform size bound on the values of any fixed matrix permits passage to the limit in this countable mixture.
The same bound for the powers of a single element permits (1) of C1034 to pass through the mixture.
This gives 4, which immediately gives 1.

At an arbitrary rank \(\rho\), every cluster point of \(\mathscr S\rho_i\) for a net \(\rho_i\to\rho\) is in the closed face and bounded by \(\mathscr S\rho\) by [C1035](Yin_C_A1035_v1.md#the-noncommutative-tests).
If all the mass is at maximal ideals, any coupling from \(\mu_\rho\) supported on the order relation stays on the diagonal up to a null set.
The only possible cluster point is then \(\mathscr S\rho\).
Conversely at a fixed point \(\theta\), move a positive mass at a nonmaximal prime to a strictly larger maximal ideal, leaving all other mass in place.
This gives 3 with \(\eta\ne\theta\), as detected by an element of the larger ideal outside the smaller one.
By 4 the map is discontinuous there.
Applied to unit masses, this also proves the dimension criterion.

## Current assessment

[Selected decision](#decision-reviewed-graph-closure)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:36 |
| status | open |
| reason | Check the length extension with both copies of the scalar field and the exact sequential realization of a prescribed coupling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Length for any finite nonzero module over an Artinian local parameter algebra, all four conditions for graph closure and both continuity criteria. |
| argument | [Argument](#argument) | A coefficient field, restriction to finitely generated subfields, scalar balancing by compactness, the length estimates at a specialization and countable couplings. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Rank on the purely transcendental extension of the noncommutative ring. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | The measure, square face and uniqueness at prescribed zero and one values. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Ordered coupling and greatest lower rank satisfying the square identities. |
| dependency | [C1036](Yin_C_A1036_v1.md#the-primary-ranks) | Countable concentration for Noetherian algebras. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-artinian-quotients) | Cohen structure theorem and Artin–Rees at the indicated modules. |

### Decision reviewed-graph-closure

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:40 |
| status | proved |
| reason | The two scalar actions have the same normalized lengths on a cofinal family of finite models. Artin–Rees then realizes each specialization along a single sequence, and countable couplings preserve the exact image at every term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Length for any finite nonzero module over an Artinian local parameter algebra, all four conditions for graph closure and both continuity criteria. |
| argument | [Argument](#argument) | A coefficient field, restriction to finitely generated subfields, scalar balancing by compactness, the length estimates at a specialization and countable couplings. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Rank on the purely transcendental extension of the noncommutative ring. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | The measure, square face and uniqueness at prescribed zero and one values. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Ordered coupling and greatest lower rank satisfying the square identities. |
| dependency | [C1036](Yin_C_A1036_v1.md#the-primary-ranks) | Countable concentration for Noetherian algebras. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-artinian-quotients) | Cohen structure theorem and Artin–Rees at the indicated modules. |
| review | [R996](../audits/reviews/Yin_R_A0996_v1.md#finding) | All finite modules, the coefficient fields, quotient by the balancing ideal, convergence and continuity at the stated points. |
