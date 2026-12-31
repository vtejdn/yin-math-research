---
author: Yin
---

# Conditional expectations of integral kernel projections over arbitrary subgroups

For A0006 v2 on S49, [C1079](Yin_C_A1079_v1.md#statement) exhibits divergence after taking a subgroup expectation on a group with torsion.
[C2210](Yin_C_A2210_v1.md#the-integral-questions) uses finite intervals and the Fourier coefficients in a central cyclic direction.
Here one can test the expectation itself for **any subgroup** in the torsion-free question.
The size of the integral comparison matrices depends on the number of output rows, with no bound needed on displacements or on the subgroup presentation.

## Statement

### A finite comparison

Let \(H\le G\) be discrete groups.
Use left convolution, regular probability trace \(\tau\) summed over matrix diagonals as \(\mathrm t\), and the trace preserving expectation \(E_H\) deleting Fourier coefficients off \(H\).
Use \(E_H\) also on matrices.
For a matrix \(X\) write
\[
  \nu(X)=\mathrm t\mathbf1_{\{0\}}(|X|),\qquad
  b_X(u)=\mathrm t\mathbf1_{(0,u]}(|X|),\qquad
  L_-(X)=\int_0^1 b_X(u)\frac{du}{u}.
\]
Thus zero is omitted in both \(L_-\) and the logarithmic integral \(\mathcal P\).
Take
\[
       A\in M_{m,n}(\mathbb ZG),\quad J\in M_{k,n}(\mathbb ZG),
          \qquad P=\pi_{\ker A},\qquad B=E_H(J P J^*)
\]
with positive finite dimensions.
For \(l\ge1\) use the free product of \(l\) copies of \(G\) over the common \(H\), with subscripts for the copies.
Set
\[
         T_l=
           \begin{bmatrix}
             \operatorname{diag}(A_1,\ldots,A_l)\\
             J_1\ \cdots\ J_l
           \end{bmatrix},
            \qquad S_l=\sum_{i=1}^l J_i P_i J_i^*.                     \tag{1}
\]
The top row of blocks has \(lm\) rows.
Let \(s\) denote support of a positive operator.

Suppose that \(\nu(A)\) and \(\nu(T_l)\) for \(1\le l\le k+1\) are integers.
Then
\[
 \begin{split}
      s(B)&=s(S_k),\qquad
       \mathrm t(s(B))=k\nu(A)-\nu(T_k),\\
      b_B(u)&\le2 b_{T_k}(\sqrt{2k u})\quad(u>0),\\
      L_-(B)&\le \mathrm t(s(B))\log k+2 L_-(T_k).
 \end{split}                                                         \tag{2}
\]
The projections are identified in the amalgam.
In particular one can take \(J=I_n\) for the expectation of the original kernel projection.

### The torsion-free questions

For all torsion-free \(G\) each of the following assertions is equivalent to the corresponding assertion of A0006 over this class.

* Individual finiteness of \(L_-(B)\) for all these choices.
* A uniform finite upper bound on \(L_-(B)\) in terms only of \(m,n,k\) and the sum of absolute coefficients of \(A,J\) across their entries.

The equivalences preserve effective bounds and require **no additional assumption of integer ranks**.
They hold also on restricting both sides to finitely presented torsion-free groups and using finitely generated \(H\) in the expectation tests.
In the uniform version on finitely presented groups one can still take all \(H\).
For the direction recovering A0006, in every case it suffices to take kernel projections themselves, on the direct product with one extra infinite cyclic factor, projecting back to the original group.

## Argument

### Recovering the support in \(k\) copies

Use the amalgams with \(1\le l\le k+1\), embedded in the one with \(k+1\) copies.
We use the normal form from [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).
In particular, for a finite set of copies the intersection of all subamalgams formed by deleting one copy at a time is \(H\), using \(H\) for the group of an empty list.
Indeed a word reduced over \(H\) outside \(H\) has at least one syllable from a particular copy outside the edge group.
It cannot belong to the subamalgam omitting that copy, by the normal form in the splitting into that copy and the remaining amalgam.
The same intersection statement holds for group von Neumann algebras by Fourier coefficients, entrywise for matrices.
Subgroup inclusions preserve the functional calculus and traces by right coset decomposition.

Write \(F_l=\operatorname{diag}(P_1,\ldots,P_l)\) and \(D_l=[J_1\ \cdots\ J_l]\).
On the range of \(F_l\), \(T_l\) has exactly the action of \(D_l\) in the last rows and zero elsewhere.
Its kernel already lies in this subspace.
Since \(S_l=D_l F_l D_l^*\), polar decomposition gives
\[
           \mathrm t(s(S_l))=l\nu(A)-\nu(T_l),\qquad
           b_{\sqrt{S_l}}(v)\le b_{T_l}(v)\quad (v>0).                \tag{3}
\]
For the inequality use the spectral subspace through \(v\) of the absolute value of the restriction to \(F_l\).
It gives a subspace on which \(T_l\) has norm at most \(v\).
Apply [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and subtract the common kernel dimension to obtain (3).

The support \(s(S_l)\) is the join of the first \(l\) individual supports, since the kernel of a sum of positive operators is the intersection of their kernels.
With \(S_0=0\), these ranks increase weakly from zero and are bounded by \(k\).
By the integrality assumption, for some \(0\le j\le k\) the ranks at \(j,j+1\) agree.
The support projections agree as well by faithfulness of the trace.
Every permutation of the first \(j+1\) copies fixes \(S_{j+1}\) and carries the join of the first \(j\) supports to the corresponding join omitting any one copy.
Thus their common support lies over \(H\), by the intersection statement.
This includes the zero support case.

Now \(s(B)\) is the least projection over \(H\) dominating \(s(J_i P_i J_i^*)\) for any specified \(i\).
Indeed the trace against the complementary projection over \(H\) is the same before and after expectation, and for a positive operator this trace vanishes exactly for such domination.
Hence \(s(S_{j+1})=s(B)\).
All the individual supports are under \(s(B)\), so \(s(S_k)=s(B)\), also for \(j=k\) by the equality at \(j,j+1\).
This gives the first line of (2).

### Low values after expectation

Work on the common support \(p=s(B)\), where \(X=S_k/k\) and \(B\) have no kernel.
The zero support case is immediate.
There \(E_H(X)=B\).
For \(s>0\),
\[
                      \mathrm t((s p-B)_+)
                              \le \mathrm t((s p-X)_+) .                 \tag{4}
\]
Here the positive part is taken before the trace.
Indeed the left side is \(\mathrm t(e(s p-B))\) for the positive spectral projection \(e\le p\) of \(s p-B\) in the corner.
This equals \(\mathrm t(e(s p-X))\), at most the right side by dropping the negative part.
Taking \(s=2u\), the left side is at least \(u b_B(u)\) and the right side is at most \(2u b_X(2u)\).
The second line of (2) follows by (3).

Use the scalar identity for \(x>0\)
\[
                     \log^- x=(1-x)_+
                               +\int_0^1 (s-x)_+\,\frac{ds}{s^2}.
\]
It follows by elementary integration, including the zero value of both sides for \(x\ge1\).
By Tonelli and (4) in the corner, \(L_-(B)\le L_-(X)\).
Thus
\[
             L_-(B)\le\mathrm t(p)\log k+2 L_-(\sqrt{S_k})
                      \le\mathrm t(p)\log k+2 L_-(T_k).
\]
Using the same support for both operators was essential since the scalar identity would give infinity at zero.

### Implications from determinant class

A torsion-free vertex group gives a torsion-free amalgam, since cyclic reduction puts a finite-order element in a conjugate of a vertex group.
For finitely presented \(G\) and finitely generated \(H\) the amalgams also have finite presentations.
One adds the identifications on just the generators of \(H\).
In either of these classes a positive answer to individual finiteness forces integer ranks of all the integral matrices used here by [C1396](Yin_C_A1396_v1.md#statement) with trivial finite subgroup.
Indeed a failure gives an injective positive integral matrix of divergent negative logarithm in the same class.
Thus (2) applies, giving individual finiteness for \(B\).

For uniformity, \(T_k\) has dimensions \((km+k)\)-by-\(kn\) and total absolute coefficient sum \(k(\|A\|_1+\|J\|_1)\), using \(\|\cdot\|_1\) for the group coefficient sum.
One can pad by zero rows or columns to square size without changing positive singular values in the summed trace.
On a square of order \(d\) and cost \(C\) the positive logarithmic integral is at most \(d\log\max(1,C)\).
Thus (2) converts a lower bound for \(\mathcal P\) to an upper bound for \(L_-(B)\) with the claimed parameters.

In the finitely presented uniform case exhaust any subgroup \(H\) by increasing finitely generated subgroups \(H_i\).
This is possible since the ambient group is countable.
Inside the same matrix algebra over \(G\) the expectations \(B_i=E_{H_i}(J P J^*)\) converge to \(B\) in trace square norm by Fourier truncation.
They are bounded in operator norm by \(\|J\|^2\), so their trace laws converge weakly by moments.
The function \(\log^- x\) for \(x>0\) with value zero at zero is nonnegative lower semicontinuous on the common bounded interval.
Therefore \(L_-(B)\le\liminf_i L_-(B_i)\), as needed for a uniform bound.

### Recovering the original logarithm

Given a square integral matrix \(C\) of order \(d\) over a torsion-free group \(H\), take \(G=H\times\langle z\rangle\) with the second factor infinite cyclic.
Use \(A=[-z C,\ I_d]\), \(J=I_{2d}\), so \(P\) is the projection onto the graph of \(z C\).
Writing \(D=(I_d+C^* C)^{-1}\), this projection is
\[
                        \binom{I_d}{z C}\,D\,[I_d,\ C^* z^{-1}]
\]
by normalizing the graph column.
Consequently
\[
                   B=\operatorname{diag}(D,\ C D C^*) .
\]
This is a positive contraction.
On the input support use the spectral variable \(s>0\) for \(|C|\).
The two blocks contribute the logarithms of \(1/(1+s^2)\) and \(s^2/(1+s^2)\) there by polar decomposition.
The first block is the identity on the kernel of \(C\), and the zero spectrum of the second block is omitted.
We obtain
\[
              -L_-(B)=2\mathcal P(C)-2\,\mathrm t\log(I_d+C^*C),
\]
also for a divergent logarithm.
This proves the reverse implication.
Here \(A\) has dimensions \(d\)-by-\(2d\) and cost \(\|C\|_1+d\), and \(J\) has cost \(2d\).
Direct product with the integers preserves finite presentation, and \(H\) itself is finitely generated in that case.
This verifies the claimed scopes.

## Current assessment

[Selected decision](#decision-reviewed-amalgam-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:55 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A comparison for arbitrary subgroups with integer rank tests and two equivalences for torsion-free groups, including the finite presentation qualifications. |
| argument | [Argument](#argument) | Rank stabilization in finite amalgams, identification of supports, trace comparison in the support corner, the conditional limit and the central graph projection. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Amalgam normal forms and conjugacy of torsion into vertices. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Singular thresholds by trace dimension. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Individual divergence if an integral matrix has noninteger rank, including the finite presentation case. |
| support | [C1079](Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Divergent examples with torsion for comparison. |
| support | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Central finite-height tests and kernel projection estimates for comparison. |

### Decision reviewed-amalgam-support

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:00 |
| status | proved |
| reason | The ranks for the indicated first k+1 copies force a common support over the edge subgroup. Comparison on that support controls the omitted-zero logarithm, and the graph projection gives the reverse formula. The first sentence of the argument now explicitly states the same finite range checked in R2695. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A comparison for arbitrary subgroups with integer rank tests and two equivalences for torsion-free groups, including the finite presentation qualifications. |
| argument | [Argument](#argument) | Rank stabilization in finite amalgams, identification of supports, trace comparison in the support corner, the conditional limit and the central graph projection. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Amalgam normal forms and conjugacy of torsion into vertices. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Singular thresholds by trace dimension. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Individual divergence if an integral matrix has noninteger rank, including the finite presentation case. |
| support | [C1079](Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Divergent examples with torsion for comparison. |
| support | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Central finite-height tests and kernel projection estimates for comparison. |
| review | [R2695](../audits/reviews/Yin_R_A2695_v1.md#finding) | Independent review of (2) and both equivalences, including the range of copies, torsion-free and finite presentation qualifications and effective bounds. A reference displayed from a dependency supplied no prior conclusion on this work. |
