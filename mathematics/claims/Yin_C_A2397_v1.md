---
author: Yin
---

# Repeated words up to half the girth in the lift of a translation graph

Two paths to the same coset need not give the same translation.
Counting coincidences of the actual translations gives a bound for the **summed** small spectral mass.
This leaves open very small subspaces, but the columns prescribed in [C2006](Yin_C_A2006_v1.md#statement) have a lower bound in precisely these trace units.

## Statement

### A path estimate with group labels

Use a finite properly colored bipartite graph with \(n\ge1\) columns, arbitrary rows and colors \(1,\ldots,l\), all present at every column.
On an edge \(e\) of color \(i\) use the term \(a_i U_e\) from its column to its row.
Here the complex coefficients are nonzero with \(w_i=|a_i|^2,\ \sum_i w_i=1\), and the \(U_e\) are group elements acting by left translation on a discrete group \(J\).
Add these terms to obtain \(Y\).
Use the group trace \(\tau\) summed over matrix coordinates as \(\mathrm t\).
Write
\[
                            p(s)=\mathrm t\mathbf1_{[0,s]}(|Y|).
\]

A path starts at a column and never immediately reverses an edge, but can revisit vertices.
Use all the edges, including any parallel ones.
The transport of a path is its product of translations in order of action, using inverses backwards.
The lift has a copy of \(J\) at each vertex and edges acting by the given translations.
Write \(g\) for the girth of this lift, infinite for a forest.
Equivalently \(g\) is the shortest positive length of a reduced closed walk with identity transport, with the same convention.

Choose \(q_i\) as in the [one-step weights of C1735](Yin_C_A1735_v1.md#weights-for-one-step).
If some \(w_i\ge1/2\), concentrate the probability \(q\) on one such \(i\).
Otherwise take all \(0<q_i<1\) summing to one with \(q_i(1-q_i)=c w_i\) for a common \(c>0\).
Put \(h_i=1-q_i\).

For a word \(v\) without consecutive repeats write \(N_v\) for its number of readings, and use \(h(v)\) equal to \(h_i\) for its last color \(i\), with \(h(\varnothing)=1\).
Define coefficients on even words starting at \(\alpha_\varnothing=1\) by
\[
            \alpha_{v i b}=-\alpha_v\frac{q_i a_b}{h(v)a_i},
       \qquad
            M_j=\sum_{|v|=2j}|\alpha_v|^2 N_v,\qquad M_0=n .          \tag{1}
\]
Assign coefficient zero to all extensions of a word with zero coefficient.
At every even word with nonzero coefficient \(h(v)>0\).
For \(r\ge1\) count just the following paths of length at most \(2r\).

* For an even word \(v\), count paths with \(\alpha_v\ne0\).
* For an odd word \(vi\), count paths with \(\alpha_v q_i\ne0\).

Let \(B\ge1\) bound the number of counted paths in this whole range with specified ordered endpoints **and** specified transport.
In particular \(4r<g\) permits \(B=1\), since two readings with the given data lift from the same vertex to the same vertex over their common end.
Then
\[
       \boxed{\quad
       p(s)\le B\left[
         \left(\sum_{j=0}^r M_j^{-1}\right)^{-1/2}
                      +s\sqrt{2rn}\right]^2,\qquad s\ge0 .
                  \quad}                                               \tag{2}
\]
Use \(1/0=+\infty\) and a zero first term for an infinite sum.
The coefficient of the first term is sharp even for \(B=1\).

### Consequences for a circuit with exact divisibility

Use the hypotheses and notation of [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility), requiring just its exact divisibility \(YX\in (R h^m)^D\) with the prescribed \(X\), fixed \(0<\theta<3/4\) and fixed coefficient bound \(K\).
Here this \(Y\) is the scalar in that test.
Take **any** of the simultaneous splittings (14) there and **any** component containing distinguished inputs.
Denote by \(n,d\) the numbers of inputs and distinguished inputs in the component.
The edge labels are over \(\Gamma\), before changing representatives.
The lift uses these translations, so closed walks with identity transport are tested in the group, not just on cosets.

One may delete any \(u<d\) input vertices and their edges.
Replace \(n,d\) by \(n-u,d-u\) in the following assertions and work on the whole remaining graph.
For all sufficiently large circuit parameters \(L\), uniformly over these choices, the girth of the lift satisfies
\[
                        \boxed{\quad g\le 4\lfloor n/d\rfloor .\quad}   \tag{3}
\]
For every \(j\ge1\) with \(4j<g\), some color word of length \(2j\) is readable from at least \(d+1\) distinct inputs.
In fact the number of such words is at least
\[
                         \frac{d^2}{2n^2}\,\rho^{-j} ,                \tag{4}
\]
where \(0<\rho<1\) depends only on \(K\).
If the largest squared absolute coefficient exceeds half their sum, one also has \(g=O_K(1+\log(n/d))\).

In the original component, for every fixed \(0<\xi<1/2\) there is a path word of length at least \(\xi g\) readable from two distinct inputs.
The length of such a word can be taken to tend to infinity.
In particular the test cannot use graphs in which every repeated word has length less than a fixed fraction below \(1/2\) of the girth of the lift.
This comparison counts different starting inputs even when a symmetry permutes them.
It imposes no claim that the repeated word occurs on a shortest relation.

## Argument

### Squared coefficients

In the case \(0<q_i<1\) start a random word with probabilities \(q_i\) and from a color \(b\) pass to a different \(i\) with probability \(q_i/h_b\).
For every even word \(v\),
\[
                     |\alpha_v|^2=h(v)\Pr(v).                       \tag{5}
\]
Indeed the ratio upon adding \(i b\) is \(q_i q_b h_b/(h(v)^2 h_i)\).
In the concentrated case, say at \(i\), every nonzero word alternates \(i\) with choices \(b\ne i\).
Each pair contributes squared factor \(w_b/w_i\).
Thus in both cases \(\sum_{|v|=2j}|\alpha_v|^2\le1\), \(M_j\le n\), and
\[
         \sum_{|v|=2j,\ i\ {\rm allowed}}
                  \left|\frac{\alpha_v q_i}{h(v)a_i}\right|^2\le2 .    \tag{6}
\]
Here the sum includes the choice of \(i\), different from the last color when present, and terms with zero numerator are skipped.
Indeed \(q_i/w_i\le2\) by C1735, the allowed \(q_i\) sum to \(h(v)\), and \(\sum_v |\alpha_v|^2/h(v)\le1\) at each even length.

If there are at least three colors, each \(|\alpha_v|^2\) at length \(2j\) is bounded by \(\rho^j\) for some \(0<\rho<1\).
In (5) all allowed transitions have probability strictly less than one, and in the concentrated case every ratio \(w_b/w_i\) is strictly less than one.
For normalized integral coefficients of bounded total absolute value, choose the weights once per list and take a common \(\rho\) by finiteness.
In the strictly dominant case \(w_i>1/2\) one has the stronger \(M_j\le n((1-w_i)/w_i)^j\).

### Endpoint correlations with the translation retained

Assume \(p=p(s)>0\) and take \(P=\mathbf1_{[0,s]}(|Y|)/p,\ Z=YP\).
For even words \(v\) use the sum \(f(v)\) over their readings from \(u\) to \(w\) of
\(\tau(U(\text{path})^*P_{wu})\).
For odd words use \(e(v)\) with \(Z\) in place of \(P\).
As in [C1735 (5)](Yin_C_A1735_v1.md#correlations-at-the-endpoints),
\[
             f(\varnothing)=1,\qquad
             e(vi)=a_i f(v)+\sum_{b\ne i} a_b f(vib).
\]
Every reading of \(v\) has exactly one continuation of allowed color \(i\).
Pulling the output back along this edge gives the first term for its own color and the indicated extensions for the others.

Only use the counted paths.
For each fixed pair of endpoints their contributions are Fourier coefficients of a single block, each used at most \(B\) times.
Bessel's inequality and Cauchy-Schwarz over the readings give
\[
        \sum_{v\ {\rm even}}\frac{|f(v)|^2}{N_v}
                   \le B\,\mathrm t P^2=B/p,\qquad
        \sum_{v\ {\rm odd}}|e(v)|^2\le n B\,\mathrm t Z^*Z
                                         \le n B s^2/p .             \tag{7}
\]
The ranges stop at length \(2r\), and terms with no reading are omitted.
This is the change from counting all paths between fixed endpoints in [C2394](Yin_C_A2394_v1.md#correlations-at-one-stage).

Put \(z_j=\sum_{|v|=2j}\alpha_v f(v)\).
Multiplying the correlation equations by \(\alpha_v q_i/(h(v)a_i)\) and adding gives \(z_j-z_{j+1}\) as the corresponding sum of odd correlations.
By (6) and (7),
\[
           |1-z_j|\le s\sqrt{2j n B/p},\qquad
           \sum_{j=0}^r |z_j|^2/M_j\le B/p .
\]
The last inequality is Cauchy-Schwarz with the reading counts, using \(z_j=0\) when \(M_j=0\) and omitting such terms.
If any \(M_j=0\), use the first inequality directly.
Otherwise summing the common lower bound \((1-s\sqrt{2rnB/p})_+^2\) for the squares proves (2).

For sharpness take a cycle with \(n\ge2\) columns, two alternating colors, coefficients \(1/\sqrt2,-1/\sqrt2\), and total transport around the cycle of finite order \(a\).
Use the cyclic group of order \(a\) with one edge carrying its generator and all other labels trivial.
Choose the first color for concentration.
Only forward segments in one direction count, so \(r=an-1\) works with \(B=1\) and every \(M_j=n\).
The lift is one cycle, on which the kernel consists of the constants.
Thus \(p(0)=1/a\), exactly the bound.

### How many input directions survive

Return to C2006.
There are at least three colors for all sufficiently large \(L\) admitting such realizations.
Otherwise along an unbounded sequence the scalar would have nonnegative logarithm, contrary to [C2006 (5) and its consequence](Yin_C_A2006_v1.md#statement).
Indeed one integral monomial has this bound, and for two distinct labels the ratio has infinite order in the torsion-free group.
Its Haar law gives the logarithm of the larger absolute coefficient.
For unequal magnitudes expand the logarithm after removing the larger term, and at equal magnitudes use \(\int_0^\pi\log(2\sin t)\,dt=0\), obtained by symmetry and the double angle formula.

First use \(n_0,d_0\) before deletion.
Normalize the component matrix \(A_c\) of [C2006 (14)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) by dividing by the Euclidean norm of the scalar coefficient list.
Call the result \(Y_0\).
That norm is at least one.
The [input columns and the estimate before (15)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) supply a matrix \(V_c\) with \(d_0\) inputs such that
\[
       \|Y_0 V_c\|_{2,\mathrm t}\le\exp(-\theta L/2+o(L)).
\]
Here the squared norm is the summed trace of the squared absolute value.
On \(d_0\) separate original coordinates the restriction of \(V_c\) is \((a-1)I_{d_0}\) with \(a\) of infinite order.
Also \(n_0\) is bounded by a fixed polynomial in \(L\).
All these estimates hold uniformly in the splitting.

Set \(s=e^{-\theta L/8}\).
On the input take the intersection of \(|(a-1)I_{d_0}|\ge s\) and \(|Y_0 V_c|\le s^2\).
The loss in dimension is at most
\[
       O(d_0 s)+s^{-4}\|Y_0 V_c\|_{2,\mathrm t}^2\le e^{-c_0 L}
\]
for a fixed \(c_0>0\) at large \(L\), by the Haar law and the trace inequality for a spectral cutoff.
On this space \(V_c\) is bounded below by \(s\), so its image has the same dimension by polar decomposition.
The norm of \(Y_0\) restricted to that image is at most \(s\).
Requiring zero at the \(u\) deleted input coordinates costs at most \(u\) in dimension.
For \(Y\) the remaining normalized matrix and \(d=d_0-u\), it follows that
\[
                         p(s)\ge d-e^{-c_0 L}.                       \tag{8}
\]
Indeed projection to the spectral subspace through \(s\) is injective on the remaining image, since every nonzero vector in the complementary spectral subspace is strictly expanded relative to \(s\).

### Girth and repetitions

Use \(n=n_0-u\).
For \(1\le r\le n\) with \(4r<g\), (2) with \(B=1\) and (8) give
\[
                    \sum_{j=0}^r M_j^{-1}
                             \le d^{-1}+e^{-c_1 L}                    \tag{9}
\]
with a fixed \(c_1>0\) for all large \(L\).
Indeed the reciprocal square root is at least
\(\sqrt{d-e^{-c_0L}}-s\sqrt{2rn}\), and the losses remain exponentially small since \(d\ge1\) and \(n\) is polynomially bounded.
Taking \(r=\lfloor n/d\rfloor\) would make the sum at least \((r+1)/n\ge1/d+1/(nd)\).
Thus \(4r<g\) is impossible for this choice, proving (3).

For any \(j\ge1\) with \(4j<g\), take \(r=j\) and retain also the initial \(1/n\) in (9).
This gives
\[
          M_j^{-1}\le d^{-1}-1/(2n),\qquad
          M_j\ge d+d^2/(2n).
\]
The squared coefficients have sum at most one.
Readings beyond \(d\) on any word contribute at most \(n\rho^j\) in excess, giving (4).
For \(w_i>1/2\), the stronger estimate after (6) now bounds each such \(j\) by a constant times \(\log(n/d)\), uniformly by the finite coefficient list.
This proves the remaining girth bound.

In the original component \(n\to\infty\) uniformly by the [gap estimate of C2006](Yin_C_A2006_v1.md#gaps-between-occupied-stages).
Every nonisolated row has degree at least two since a single surviving input multiplied by a nonzero scalar and group element cannot vanish modulo the left ideal in (14) there.
Each column has every color.
Consequently a path of any prescribed length can be started at every input.
For integers \(m\to\infty\) with \(K^m<n\), at least two starts read a common word of length \(m\).
When \(g\) is large, the largest even integer strictly below \(g/2\) is at least \(g/2-2\), and (4) supplies a repeated word of that length.
Choosing the longer available word proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-transport-readings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:43 |
| status | open |
| reason | Independent verification is pending for the translation count, absolute dimensions and repeated words in the circuit test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transport bound, sharpness and restrictions on all prescribed splittings and deletions. |
| argument | [Argument](#argument) | Weighted expansions, Fourier orthogonality, dimension and the length and multiplicity bounds. |
| dependency | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Existence of the weights, their ratio bound and the correlation recurrence. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Exact divisibility, logarithmic consequence, simultaneous splittings, the residual before (15), retained input coordinates, size bounds and growing components. |
| support | [C2394](Yin_C_A2394_v1.md#decision-reviewed-matrix-paths) | Endpoint count for comparison with the count using transports. |

### Decision reviewed-transport-readings

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:46 |
| status | proved |
| reason | I accept the summed spectral estimate and the resulting restrictions in every specified component. The comparison uses actual input starts and the girth of the lift. The repeated segments need not lie on a shortest relation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transport bound, sharpness and restrictions on all prescribed splittings and deletions. |
| argument | [Argument](#argument) | Weighted expansions, Fourier orthogonality, dimension and the length and multiplicity bounds. |
| dependency | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Existence of the weights, their ratio bound and the correlation recurrence. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Exact divisibility, logarithmic consequence, simultaneous splittings, the residual before (15), retained input coordinates, size bounds and growing components. |
| support | [C2394](Yin_C_A2394_v1.md#decision-reviewed-matrix-paths) | Endpoint count for comparison with the count using transports. |
| review | [R2367](../audits/reviews/Yin_R_A2367_v1.md#finding) | Independent check of the coefficient choice, Fourier bound, sharpness and all applications to simultaneous splittings and deletions at the fixed input scopes. |
