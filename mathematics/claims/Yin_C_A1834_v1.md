---
author: Yin
---

# Zero variance and bounded sums in every finite moment

For a fixed ergodic abelian automorphism with torsion-free character group, each minimal relation of bounded length between translates of frequencies in a fixed box has time span logarithmic in the box radius.
This gives exponentially summable cumulants under power approximation at each moment order.
If the asymptotic variance is zero, a moment induction bounds all finite moments of the partial sums, uniformly in their length.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the rational module reduction of C1791](Yin_C_A1791_v1.md#reducing-the-orbit-count-to-a-rational-matrix) and [the connected relations in C1829](Yin_C_A1829_v1.md#connected-sets-of-indices).
Here the group, automorphism and labels are fixed, so the constants can depend on the actual time differences between labels.
For toral actions compare [Cohen and Conze, Theorem 2.31](../audits/literature/CC13/readme.md#yin), which obtains continuous transfer functions under Fourier coefficient decay with exponent above the dimension.
Here the observable itself can have logarithmic singularities.

## Statement

Let \(\alpha\) be an automorphism of a discrete torsion-free abelian group \(H\) with no periodic element other than zero.
Fix finitely many labels and write \(B_R\) for the box of their integer combinations with coefficients of modulus at most \(R\ge1\).
For each \(k\ge2\) there is a constant \(C_k\) such that whenever
\[
  \sum_{i=1}^s\alpha^{t_i}x_i=0,\qquad
       x_i\in B_R,\quad t_i\in\mathbb Z,\quad 2\le s\le k ,
\]
with no nonempty proper vanishing subsum, we have
\[
          \max_i t_i-\min_i t_i\le C_k (1+\log R).                   \tag{1}
\]
Let \(g\) be a centered real observable on the compact dual with Haar measure and transformation \(T\), satisfying [C1829 (1)](Yin_C_A1829_v1.md#statement) for these labels at every integer order \(k\ge2\).
Use \(g_j=g\circ T^j,\ S_n g=\sum_{j=0}^{n-1}g_j\).
Then for each \(k\ge2\) there is \(\eta_k>0\) with
\[
  \sum_{j_2,\ldots,j_k\in\mathbb Z} e^{\eta_k\max_i|j_i|}
         |\kappa(g_0,g_{j_2},\ldots,g_{j_k})|<\infty,\qquad j_1=0.    \tag{2}
\]
The bound and exponent can be taken uniformly when the approximation data at \(k\) are common for the fixed system and labels.
In particular
\[
 \begin{split}
   V(g)=\sum_j\mathbb E(g_0 g_j)=0
     &\quad\Longleftrightarrow\quad
      \sup_n\|S_n g\|_q<\infty\quad\text{for every }1\le q<\infty\\
     &\quad\Longleftrightarrow\quad
     g=b-b\circ T\quad\text{for some }b\in\bigcap_{q<\infty,\ q\ge1}L^q .
 \end{split}                                                         \tag{3}
\]

## Argument

### Scalar relations with fixed algebraic coefficients

First take an algebraic number \(\lambda\ne0\) of infinite multiplicative order.
In a relation
\[
                 \sum_{i=1}^s\lambda^{t_i} P_i(\lambda)=0,
                 \qquad 0\ne P_i(\lambda),
\]
suppose the \(P_i\) are integer polynomials of fixed bounded degree and coefficients of modulus at most \(R\).
We show that two times differ by at most \(C(1+\log R)\), allowing coincidences, with \(s\le k\).

If \(\lambda\) is an algebraic unit, some conjugate \(\lambda'\) has modulus greater than one by the bounded powers argument in [C1791](Yin_C_A1791_v1.md#powers-away-from-roots-of-unity).
At that conjugate each coefficient \(P_i(\lambda')\) is bounded above in modulus by \(C R\) and below by \(c R^{1-d}\), with \(d\) the degree of \(\lambda\).
Indeed the product over conjugates is a nonzero integer.
In the conjugate relation the largest power must be bounded by the sum of the others after weighting.
This gives the required bound on the gap between the last two times.

Otherwise replace \(\lambda\) by its inverse and reverse the times if necessary, so the primitive minimal polynomial \(f\) has \(|f(0)|=a\ge2\).
In doing this multiply through by a fixed power of the new base to keep polynomial coefficients of bounded degree.
Translate the times to minimum zero.
If that time occurs just once, say at index one, and the next time is \(l\), then
\[
           P_1(\lambda)\in\lambda^l S,\qquad
                  S=\mathbb Z[\lambda]\simeq\mathbb Z[X]/(f).
\]
The identification follows from primitive polynomial divisibility by clearing denominators and reducing modulo each prime, since the product of primitive polynomials is primitive.
There is a nonzero integer \(N\) of modulus at most \(C R^C\) in \(P_1(\lambda)S\).
Indeed use the rational matrix of multiplication by \(P_1(\lambda)\) on the power basis of \(\mathbb Q(\lambda)\).
Its entries are \(O(R)\) with a fixed common denominator.
Clear that denominator and apply the adjugate to the first basis vector to obtain such an integer using the determinant.

The additive group \(G=S/\lambda^l S\) has order \(a^l\) by successive quotients, since \(S\) is a domain and \(S/\lambda S=\mathbb Z/(f(0))\).
But \(N G=0\) and for every prime \(p\),
\[
     G/pG\simeq \mathbb F_p[X]/(f\bmod p,X^l)
\]
has dimension at most \(d=\deg f\), since \(f\) is primitive.
Multiply \(G\) successively by the prime factors of \(|N|\) with multiplicity.
Each quotient is an image of the corresponding \(G/pG\).
Hence \(a^l\le |N|^d\), proving the scalar estimate.

### Merging at bounded gaps

In \(\mathbb Q\otimes H\) take the module generated by the labels over \(S_0=\mathbb Q[T,T^{-1}]\) with \(T=\alpha\).
As in C1791 the kernel of localization is a finite-dimensional rational vector space \(K\).
The module is a direct sum of \(K\) and a finite rank free module.
Indeed the image under localization lies in a finite-dimensional vector space over \(\mathbb Q(T)\), and a common denominator puts it in a finite free module.
Submodules of the latter are free by induction on the number of coordinates.
Project to the first coordinate, lift a generator of its image ideal if nonzero, and take the direct sum of its span with the kernel of this projection.
The ring is principal by ordinary polynomial division and localization.
Lifting a basis of the localized image of the original module, taken over \(S_0\), gives the splitting.

The action on \(K\) is a fixed invertible rational matrix \(A\) in some basis.
It has no root of unity among its eigenvalues.
Otherwise \(A^m-I\) would be singular for some \(m\ge1\), giving a nonzero rational periodic vector, which can be multiplied into \(H\).
For a vanishing sum of translates of nonzero vectors in \(K\) of integral coordinates of size at most \(R\), there is a gap between two times of size at most \(C(1+\log R)\).
To see this take a nonzero left eigenvector on \(K\), with entries in \(\mathbb Q(\lambda)\) for its eigenvalue \(\lambda\).
Replace \(K\) by its rational subspace in the kernel and iterate, choosing each time a rational basis and a left eigenvector for the restricted action.
The subspaces are invariant and strictly decrease until zero.
Apply the first map nonzero on any of the input vectors, dropping those it kills.
All vectors are in its domain and at least two survive.
After clearing a fixed common denominator the surviving images are \(P_i(\lambda)\) with bounded degrees and coefficients \(O(R)\), since all these linear maps and rational coordinate changes are fixed.
The scalar estimate applies.

Start with each summand of the original minimal relation as a cluster.
Represent a cluster by the sum of its terms with the earliest time in that cluster shifted to zero, translating the result back by that time in the relation.
No cluster vanishes until all are united.
Suppose the clusters have spans at most \(L\), initially zero.
In the free summand their Laurent supports lie in a fixed interval enlarged on the right by \(L\).
If some free projection survives, at least two such supports after translation must overlap for cancellation.
The earliest times of these two clusters differ by at most \(C+L\).
Otherwise all cluster vectors are in \(K\).
Their coordinates there are sums of at most \(k\) translates by powers \(A^i,\ 0\le i\le L\), applied to the projections of original box vectors.
After one common multiplication to clear denominators they have integral coordinates of modulus at most \(C R e^{C L}\), since both the labels and \(A\) are fixed.
Use the finite-dimensional case to get two earliest times differing by at most \(C(1+\log R+L)\).
Merging the two clusters in either case gives a new span bound of this last form after enlarging \(C\).
At most \(k-1\) mergers prove (1).

### Exponentially weighted summation

Use the graph proof of C1829 for a tuple of polynomials supported in \(B_R\).
For a nonzero cumulant all time differences must have modulus at most \(C_k'(1+\log R)\), by (1) on the minimal parts and paths of length at most \(k-1\).
Thus the bound in C1829 (5) with the weight from (2) costs at most an extra factor
\(\exp(\eta_k C_k'(1+\log R))\).
For the dyadic differences there, the scale is \(R=2^{\max_i m_i}\) and the norm product is bounded by a constant times \(2^{-c_k\sum_i m_i}\) with \(c_k>0\) the approximation exponent.
Taking \(\eta_k C_k'<c_k\) still gives a summable series, proving (2) with the stated uniformity.

### A moment induction

Write \(Z_n=S_n g\).
By (2) and stationarity the cumulant of order \(k\ge2\) is
\[
           \kappa_k(Z_n)=n a_k+O_k(1),\qquad
           a_k=\sum_{j_2,\ldots,j_k}\kappa(g_0,g_{j_2},\ldots,g_{j_k}).
\]
Indeed the multiplicity of each tuple of differences is \(n\) minus an error bounded by the span of the times, which is summable against the absolute cumulants.
Here \(a_2=V(g)\).

Suppose \(a_2=0\).
The second moments are bounded and first cumulants vanish.
Assume inductively that all cumulants and moments through order \(2m-2\) are bounded for \(m\ge2\).
The partition expansion gives \(\mathbb E Z_n^{2m}=O(n)\), since a part of size \(2m-1\) leaves a singleton.
By Cauchy–Schwarz between orders \(2m-2\) and \(2m\), the absolute moment of order \(2m-1\) is \(O(\sqrt n)\).
Hence the cumulant of order \(2m-1\) is \(o(n)\), so its coefficient \(a_{2m-1}\) vanishes and it is bounded.
Now \(\mathbb E Z_n^{2m+2}=O(n)\) since at most one part can have size at least \(2m\).
Cauchy–Schwarz between orders \(2m-2\) and \(2m+2\) gives \(\mathbb E Z_n^{2m}=O(\sqrt n)\).
Thus \(a_{2m}=0\) as well.
This closes the induction and proves all finite moment bounds.

If the sums have those bounds, take the averages \(b_N=N^{-1}\sum_{n=1}^N Z_n\).
They have the same bounds and
\[
           b_N-b_N\circ T =g-N^{-1}(S_Ng)\circ T \to g
               \quad\text{in } L^2.
\]
Take a weakly convergent subsequence in the Hilbert space \(L^2\), for instance by a diagonal extraction on an orthonormal basis of the separable closed span of the \(b_N\), using the uniform norm bound.
Its limit \(b\) satisfies \(b-b\circ T=g\) since composition by \(T\) is unitary.
The uniform \(L^q\) bounds pass to \(b\) for \(q>2\) by testing against bounded functions and Hölder, in particular against \(\operatorname{sgn}(b)|b|^{q-1}\mathbf1_{\{|b|\le L\}}\) before letting \(L\) increase to infinity.
Conversely such a representation bounds the sums in \(L^2\) by telescoping and hence forces \(a_2=0\).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-zero-variance)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:19 |
| status | open |
| reason | The finite quotient estimate, module argument and all-moment equivalence await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed-label span bound, exponential cumulant summation and zero variance characterization with all finite moments. |
| argument | [Argument](#argument) | Scalar gap at units and nonunits, merging in a split module, exponential weights and moment induction. |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Finite-dimensional rational kernel and bounded powers argument for a fixed unit. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Graph of minimal relations, estimates on whole polynomials, partitions and dyadic expansion. |
| support | [CC13](../audits/literature/CC13/readme.md#yin) | Comparison with Theorem 2.31 on toral actions. |

### Decision reviewed-zero-variance

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:22 |
| status | proved |
| reason | I accept the proof. The finite quotients force a logarithmic span at fixed labels. Exponential summation gives bounded remainders for the linear cumulant laws, making the odd and even steps of the moment induction valid. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed-label span bound, exponential cumulant summation and zero variance characterization with all finite moments. |
| argument | [Argument](#argument) | Scalar gap at units and nonunits, merging in a split module, exponential weights and moment induction. |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Finite-dimensional rational kernel and bounded powers argument for a fixed unit. |
| dependency | [C1829](Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Graph of minimal relations, estimates on whole polynomials, partitions and dyadic expansion. |
| support | [CC13](../audits/literature/CC13/readme.md#yin) | Comparison with Theorem 2.31 on toral actions. |
| review | [R1797](../audits/reviews/Yin_R_A1797_v1.md#finding) | Independent inspection of span bounds, summability, induction, transfer function and comparisons. |
