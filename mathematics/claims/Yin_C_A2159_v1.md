---
author: Yin
---

# Fourier multipliers on unions of double cosets at every singular threshold

For a fixed pair of subgroups, assign one scalar of modulus at most one to each of any number of double cosets.
A coloring of the incidence graph gives bounds on each singular count of the resulting multiplier on operators supported by the union.
This includes the rank, the measure topology and \(L^p\) for \(0<p<1\).
The graph also characterizes a dimension-independent bound by two conditional square norms.
One can change the ambient group while preserving the two group actions on the set of labels.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
Use the simultaneous cuts of [C2156](Yin_C_A2156_v1.md#simultaneous-cuts).
Here the graph need not be a forest, and a single bound suffices for all the double cosets together.

## Statement

Let \(G\) be a discrete group with subgroups \(H,K\).
Let \(\Omega\subseteq G\) be a union of double cosets \(H g K\).
Use the bipartite graph on right cosets \(H x,K y\) with an edge exactly when \(x y^{-1}\in\Omega\).
Let \(d\ge1\) be an integer for which the edges can be colored red and blue with at most \(d\) red edges at each \(H\)-vertex and at most \(d\) blue edges at each \(K\)-vertex.
A finite union of \(b\) double cosets for which each pair \(H,gKg^{-1}\) admits [C2156 (1)](Yin_C_A2156_v1.md#statement) with bound \(d_0\) admits \(d=b d_0\) if nonempty.
Indeed for one coset use the edges from \(H x\) to \(K g^{-1}x\), indexed by \((H\cap gKg^{-1})x\), and then combine the colorings.

Use finite rectangular matrices over \(M_G=\mathcal N(G)\) with left convolution, trace \(\mathrm t\) summed over coordinates, operator norm \(\|\cdot\|\) and subgroup expectations \(E_H,E_K\) given by Fourier restriction.
Give every double coset in \(\Omega\) a weight \(c\) of modulus at most one, zero outside.
Let \(P_c\) multiply the Fourier coefficients by these weights.

### Conditional norms and the converse

On **arbitrary** bounded input matrices one has
\[
  \|P_c T\|\le\sqrt d\left(\|E_H(T T^*)\|^{1/2}
                                  +\|E_K(T^*T)\|^{1/2}\right).      \tag{1}
\]
It follows also that \(\|P_c T\|_p\le 2\sqrt d\,\|T\|_p\) for \(1\le p\le\infty\), where the \(p\)-th power of the finite \(p\) norm is \(\mathrm t |T|^p\).
Conversely if (1) with constant \(C\) in place of \(\sqrt d\) holds just for \(P_c T=T\) on all group-ring matrices supported in \(\Omega\), with all weights one there and all sizes allowed, there is such a coloring with \(d\le\max(1,\lfloor4 C^2\rfloor)\).

### Bounds on the given support

Put \(F_T(t)=\mathrm t\mathbf1_{(t,\infty)}(|T|)\).
On inputs supported in \(\Omega\),
\[
         \boxed{\quad F_{P_c T}(8\sqrt d\, t)
                                \le32d\, F_T(t)\quad(t>0).\quad}     \tag{2}
\]
In particular the rank is at most \(32d\) times the original rank.
This also gives bounds for all positive moments, including \(0<p<1\), and for all moments of \(\log(1+|T|)\).
For unit-modulus weights on the union all these comparisons work in both directions.

The inequality extends by continuity to the closure of the supported bounded matrices in measure among affiliated operators.
This includes all finite sums of products \(X g Y\) with compatible matrices over the affiliated rings of \(H\) and \(K\) and \(g\in\Omega\), using \(g\) diagonally.
The action on these sums weights each summand by its assigned scalar even when the sum is unbounded.
For a relative inverse represented by such a sum, the negative logarithmic integral of the original bounded operator is finite exactly when every separate double coset contribution to that inverse has integrable positive logarithm.
This last assertion concerns a **finite sum**.
It does not assert that relative inverses of supported matrices remain on that support.

### A different ambient group

Use also subgroups identified with \(H,K\) in \(G'\) and a bijection \(\phi:\Omega\to\Omega'\) satisfying
\[
                         \phi(h x k)=h\phi(x)k .
\]
Let \(T'\) be given by sending every label \(x\) to \(\phi(x)\) with its coefficient unchanged, initially for finite group sums supported in \(\Omega\).
If the second graph has a coloring of bound \(d'\), then
\[
                      F_{T'}(8\sqrt{d'}\,t)\le32d\, F_T(t).         \tag{3}
\]
Thus the map gives a linear isomorphism of the two supported closures in measure, continuous in both directions, agreeing with the label change on square summable coefficients.
Even without a coloring in \(G'\), one has for finite sums and all \(t>0\)
\[
      \mathrm t\min(I,|T'|^2/t^2)\le32d\,\mathrm t\min(I,|T|^2/t^2).
                                                                    \tag{4}
\]

## Argument

### Matrix blocks

View \(T\) as an operator from the orthogonal sum on the cosets \(K y\) to that on \(H x\), keeping matrix coordinates at each site.
On the block indexed by these two cosets all coefficients of \(P_c T\) are multiplied by the single scalar assigned to \(H x y^{-1}K\).
Write the column summands of a vector as \(\xi_j\), and \(T_{ij}\) for the corresponding blocks.
For the red part,
\[
   \sum_i\left\|\sum_{j\ {\rm red\ at}\ i} c_{ij}T_{ij}\xi_j\right\|^2
       \le d\sum_j\sum_i\|T_{ij}\xi_j\|^2
       \le d\,\|E_K(T^*T)\|\sum_j\|\xi_j\|^2 .
\]
Indeed the compression of \(T^*T\) to each \(K\)-coset is a copy of the subgroup expectation.
Apply the adjoint estimate on the blue part and add.
This proves boundedness, first on finite sums of vector components.
The full weighted matrix commutes with the right translations, since a block weight depends only on the double coset of the output label times the inverse input label.
Thus it is the asserted convolution, regardless of equivariance of the colors.

The multiplier has trace adjoint \(P_{\bar c}\) for the trace Hilbert pairing by Fourier orthogonality.
Using the trace pairing with the operator norm unit ball gives the same bound \(2\sqrt d\) in trace norm.
Explicitly the pairing is bounded by the trace norm by polar decomposition and the trace Cauchy–Schwarz inequality on the two square roots of the absolute value, and the polar partial isometry attains it.
For \(1<p<\infty\) split \(T=A+B\) at level \(t\), clipping its absolute value at \(t\) for \(B\) and leaving \(\|A\|_1=\mathrm t(|T|-t)_+\).
Then
\[
             \mathrm t\big(|P_c T|-2\sqrt d\, t\big)_+
                               \le2\sqrt d\,\mathrm t(|T|-t)_+ .
\]
Indeed a perturbation of norm \(2\sqrt d\, t\) increases singular values by at most that amount, by [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).
Integrating against \(t^{p-2}\,dt\) proves the stated bound since \(\int_0^x(x-t)t^{p-2}dt=x^p/(p(p-1))\).

### Forcing the coloring

In any finite subgraph with positive minimum degree \(b\), use representatives \(x_i,y_j\) on its two sides with respective degrees \(s_i,t_j\).
On its edges take the group matrix
\[
                           T_{ij}=(s_i t_j)^{-1/2} x_i y_j^{-1}
\]
and take zeros elsewhere.
It has norm at least one, since the column of entries \(\sqrt{t_j}y_j\xi\) goes to that of \(\sqrt{s_i}x_i\xi\), of equal norm.
Restriction of \(T T^*\) to \(H\) discards all off-diagonal entries by distinctness of the \(H x_i\), and the \(i\)-th diagonal is at most \(1/b\).
Likewise the other expectation has norm at most \(1/b\).
Thus the assumed inequality gives \(b\le4C^2\).

Successively delete a vertex of degree at most \(\lfloor4C^2\rfloor\) in each remaining finite graph, charging all its remaining edges to that vertex.
This gives a coloring on every finite subgraph by assigning red when the charge is to the \(H\) side.
For the whole graph use compactness of the product of the two-point color sets over its edges.
Each forbidden assignment of too many edges to a single vertex is excluded by a closed condition on finitely many coordinates, and every finite family is satisfiable by the finite construction.
This proves the converse.

### Weights at all thresholds

Fix \(s>0\).
For a supported bounded \(T\) use the positive normal maps
\[
           \Phi(B)=E_H(T B T^*),\qquad \Psi(A)=E_K(T^* A T)
\]
on the indicated square matrix spaces over \(K,H\), respectively.
As in [C2156 (7)–(8)](Yin_C_A2156_v1.md#simultaneous-cuts), take a solution
\[
            A=(I+s^{-2}\Phi(B))^{-1},\qquad
            B=(I+s^{-2}\Psi(A))^{-1}
\]
by starting at \(A=0\) and iterating the two order-reversing maps.
The proof of existence uses just positivity and normality.
With \(S=A^{1/2}T B^{1/2}\) it gives
\[
          E_H(S S^*)=s^2(I-A),\qquad E_K(S^* S)=s^2(I-B).           \tag{5}
\]
Multiplication on the left over \(H\) and on the right over \(K\) preserves the blocks of cosets, so \(S\) has the same support restriction and \(P_c S=A^{1/2}(P_c T)B^{1/2}\).
By (1) both \(S\) and \(P_c S\) have norms at most \(2\sqrt d\,s\).

Take \(p=\mathbf1_{[0,1/2)}(A), q=\mathbf1_{[0,1/2)}(B)\).
Then
\[
    \tfrac12 s^2\mathrm t(p)\le\|pS\|_2^2
       \le \tfrac14s^2\mathrm t(p)+4d s^2 F_T(s/2)
\]
by (5), the rank of the cut and contraction of singular values.
The adjoint gives the same bound on \(q\).
Thus the two traces sum to at most \(32d F_T(s/2)\).
Off these cuts the inverses of the two square roots cost at most \(\sqrt2\) each.
Consequently \((I-p)(P_c T)(I-q)\) has norm at most \(4\sqrt d\,s\), proving (2) by the discarded rank at \(t=s/2\).

### Transport

Sending the basis vectors of \(\ell^2(\Omega)\) to the corresponding ones of \(\ell^2(\Omega')\) gives a unitary commuting with the two actions, and hence intertwining their bounded von Neumann algebra actions by strong closure.
For finite \(T\), both maps \(\Phi,\Psi\) are the same in these two settings.
Indeed for bounded \(A,B\) the trace pairing
\[
             \mathrm t(A T B T^*)=\langle A T B,T\rangle_2
\]
is preserved, using the trace Hilbert inner product linear in the first entry.
Here each entry of the matrix of vectors in the pairing belongs to the supported trace Hilbert space, and the same value also pairs \(B\) with the second map by cyclicity.
Trace duality gives equality of the two maps on the respective algebras.

Thus \(A,B,p,q\) may be chosen identically.
With a coloring in the second graph, (5) there and (1) give \(\|A^{1/2}T' B^{1/2}\|\le2\sqrt{d'}\,s\).
The same discarded ranks prove (3).
Without the second coloring put \(a=\mathrm t(I-A)=\mathrm t(I-B)\), so the two scaled matrices have squared trace Hilbert norm \(s^2 a\).
Since \(\|S\|\le2\sqrt d\,s\), the input truncated second moment at \(s\) is at least \(a/(4d)\).
In the other realization the two cuts cost rank at most \(4a\), and the rest of \(T'\) after the cuts has squared trace Hilbert norm at most \(4s^2 a\).
The rank perturbation estimate for the truncated second moment in [C2156 (9) and the next paragraph](Yin_C_A2156_v1.md#simultaneous-cuts) now gives (4).

### Closure in measure

Use the [finite trace measure topology of FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface), using zero padding for rectangular spaces.
The strict counts above every fixed positive level tend to zero exactly for convergence to zero in measure, by the spectral cut comparison of C1867.
Bounded supported matrices are approximated in trace Hilbert norm by finite group sums on the same set, hence in measure.
The bounds (2) and (3) on differences therefore give the indicated unique extensions by completeness.
For (3) use the inverse bijection as well.
On square summable coefficients trace Hilbert convergence gives the asserted identification.
The inequalities pass to the limits also at atoms.
Indeed for \(Z_j\to Z\) in measure and fixed \(b,\epsilon>0\),
\[
      F_Z(b+\epsilon)\le\liminf_j F_{Z_j}(b),\qquad
      \limsup_j F_{Z_j}(b+\epsilon)\le F_Z(b).
\]
Use the decomposition into the sum and the difference as in C1867.
Apply both inequalities with a small increase of the input threshold and another increase of the output threshold, then let both decrease to zero by right continuity.
This proves the extensions.

For \(X g Y\) truncate each affiliated factor in its own algebra to bounded inputs.
Their product lies on \(H g K\) by trace Hilbert approximation one bounded factor at a time.
The products converge in measure by continuity of multiplication, so each assigned weight passes to the affiliated term, also in a finite sum.
Taking one supported double coset at a time in (2) controls its positive logarithmic moments by those of the whole operator.
Conversely for a sum of \(l\) such terms, the count above \(l t\) is at most the sum of their counts above \(t\), by spectral truncation and rank subadditivity.
Integration gives the stated equivalence, since \(\log^+\) integrability is equivalent to that of \(\log(1+x)\) at finite trace, and the relative inverse has reciprocal positive singular law by polar decomposition.

## Current assessment

[Selected decision](#decision-reviewed-double-coset-multipliers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:08 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional norm estimate with its converse, multiplier bounds for all thresholds on the designated support, transport preserving both subgroup actions, and the extension to affiliated operators. |
| argument | [Argument](#argument) | Bipartite matrix blocks, trace duality, the normalized finite subgraph test, two cuts, preservation of the moment maps, and passage to the closure in measure. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Coset colors, simultaneous cuts (7)–(8), and change of the truncated second moment by rank. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm perturbations for singular counts and spectral truncation. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of multiplication for the finite trace measure topology, at the retained statement scope. |

### Decision reviewed-double-coset-multipliers

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:12 |
| status | proved |
| reason | I accept the bounds on the full union at every singular threshold, the characterization by a coloring, and the change of group and closure statements. For the negative logarithm the assumed finite sum represents the relative inverse itself. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional norm estimate with its converse, multiplier bounds for all thresholds on the designated support, transport preserving both subgroup actions, and the extension to affiliated operators. |
| argument | [Argument](#argument) | Bipartite matrix blocks, trace duality, the normalized finite subgraph test, two cuts, preservation of the moment maps, and passage to the closure in measure. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Coset colors, simultaneous cuts (7)–(8), and change of the truncated second moment by rank. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm perturbations for singular counts and spectral truncation. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of multiplication for the finite trace measure topology, at the retained statement scope. |
| review | [R2128](../audits/reviews/Yin_R_A2128_v1.md#finding) | Independent review of the full statement and argument, all direct dependencies and the extension at atoms to the measure closure. |
