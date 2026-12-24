---
author: Yin
---
# Ordinary and invariant Bernoulli domination differ on every nonamenable group

Even a determinantal process with a finite propagation kernel bounded strictly between zero and one can be contained in an independent Bernoulli process in an ordinary coupling while no invariant coupling gives this inclusion.
For sparse kernels the difference between the two optimal densities has an exact second order coefficient.
It measures the weighted edge boundary of finite sets.
The proof of the obstruction counts occupied edges that must receive at least one new endpoint.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For the distinction between ordinary and invariant coupling see [Mester, Question 1.4 and Theorem 1.5](../audits/literature/Mes13/readme.md#unaudited-discovery-overview).
Here the upper process is independent and the lower one is determinantal, both on vertices of the group itself.
For the ordinary product threshold and the boundary quantity compare [Chen, Corollary 1.2 and Theorem 1.3](../audits/literature/Che26b/readme.md#unaudited-discovery-overview).
The invariant bound in [C1640](Yin_C_A1640_v1.md#statement) is optimal to second order.

## Statement

### Two densities and the minimum violation

Let \(K\) be a positive contraction on \(\ell^2(G)\) invariant under right translations, where \(G\) is any countable group.
Set
\[
   p=K_{oo},\qquad w=\sum_{g\ne o}|K_{go}|^2,\qquad
   \beta=\inf_{\varnothing\ne F\Subset G}
          \frac1{|F|}\sum_{i\in F,\ j\notin F}|K_{ji}|^2,
\]
where \(o\) denotes the group identity and \(F\Subset G\) means a finite subset.
Let \(X\) be determinantal with kernel \(tK\) for \(0<t<1\), and \(Y\) have independent Bernoulli bits of common probability \(q\).
Denote by \(q_*(t)\) and \(q_{\rm inv}(t)\) the smallest \(q\) allowing \(X\subseteq Y\) in an ordinary and in a jointly invariant coupling respectively.
Let \(v(t,q)\) be the minimum \(\mathbb P(o\in X\setminus Y)\) in any invariant coupling.

As \(t\downarrow0\),
\[
 \begin{split}
      q_*(t)&=pt+\tfrac12(w-\beta)t^2+O(t^3),\\
      q_{\rm inv}(t)&=pt+\tfrac12 w t^2+o(t^2),\\
      v(t,pt+\alpha t^2)&=(w/2-\alpha)_+\,t^2+o(t^2).               \tag{1}
 \end{split}
\]
The last comparison is uniform for bounded real \(\alpha\) giving probabilities in \([0,1]\).
For finite propagation both little-oh errors are \(O(t^3)\).
In particular even at the best ordinary threshold the minimum violation is \(\beta t^2/2+o(t^2)\).
Complementing gives corresponding examples with a product lower law.

For a countable group the following are equivalent.

* The group is amenable.
* Whenever a determinantal law on the group with invariant positive contraction kernel is contained in an independent Bernoulli law in some coupling, this can be done in an invariant coupling.
* The preceding assertion holds for all finite propagation kernels with a strictly positive spectral margin from both zero and one, allowed to depend on the kernel.

### An example on a torsion-free group

On the free group on two generators, let \(A\) be the adjacency operator for the two free generators and their two inverses, acting by left translation.
Take
\[
      K=\tfrac12 I+\tfrac1{16}A,\qquad
           t=10^{-5},\qquad q=t/2+3t^2/512.
\]
Then \(q_*(t)<q\), whereas
\[
                          v(t,q)\ge t^2/600 .                       \tag{2}
\]
The inclusion in an ordinary coupling holds even at a smaller density.

## Argument

### The two determinant comparisons

Couplings and the optimizing probabilities attain the stated extrema by compactness, since all cylinder marginal conditions, the inclusion conditions and translation invariance are closed.
The independent joining supplies an invariant coupling for the violation problem.
By [the ordinary criterion in C1651](Yin_C_A1651_v1.md#couplings) applied to the complements and the [invariant comparison in C1640](Yin_C_A1640_v1.md#statement),
\[
 \begin{split}
      q_*(t)&=1-\exp\left(\inf_{\varnothing\ne F\Subset G}
                  |F|^{-1}\log\det(I_F-tK[F,F])\right),\\
      q_{\rm inv}(t)&\le q_0(t):=1-\exp\big(\tau\log(I-tK)\big),     \tag{3}
 \end{split}
\]
where \(\tau\) is the group trace.
For any of the compressed kernels or the full kernel, in the corresponding trace normalized to mass one, put \(m_2\) equal to its second moment.
The first moment is \(p\).
Writing \(L\) for the kernel in question and \(a\) for the negative normalized logarithm of \(I-tL\), the logarithmic series gives
\[
             a=pt+m_2t^2/2+e,\qquad
                   0\le e\le 2t^3/3\qquad(0<t\le1/2).
\]
In this range \(pt\le a\le2t\) and \(a-pt\le t^2\).
Taylor's formula at zero therefore gives
\[
        \left|1-e^{-a}-pt-\tfrac12(m_2-p^2)t^2\right|\le 4t^3.       \tag{4}
\]
Indeed the error is at most \(2t^3/3+(a-pt)(a+pt)/2+a^3/6\).
The full second moment is \(p^2+w\).
For a compression one subtracts precisely the boundary sum divided by \(|F|\) in the definition of \(\beta\).
Taking the supremum of the compressed thresholds proves the first assertion of (1).
The full calculation bounds the invariant threshold from above.
Thinning or enlarging the independent upper process in this invariant comparison gives
\[
                           v(t,q)\le(q_0(t)-q)_+.                   \tag{5}
\]
For thinning only the bits removed can give new violations, and enlarging preserves inclusion.

### Edge counting

Fix a finite symmetric set \(S\subset G\setminus\{o\}\) of size \(d\).
Use the undirected graph of neighbors \(si\), \(s\in S\), at \(i\in G\).
Put \(w_S=\sum_{s\in S}|K_{so}|^2\).
In an invariant coupling attaining \(v=v(t,q)\), the probability of a new point \(o\in Y\setminus X\) is \(q-pt+v\).
Count the expected numbers per site of edges with both endpoints in \(Y\) and with both in \(X\), in each case summing at the root and dividing by two.
The difference by the pair inclusion probabilities is
\[
                    \tfrac12 d(q^2-p^2 t^2)+\tfrac12 w_S t^2 .
\]
This is at most the density of edges present for \(Y\) and absent for \(X\).
Each such edge has a new endpoint.
Thus this density is bounded by the expectation of the number of occupied \(Y\)-neighbors at the root multiplied inside the expectation by the indicator that the root is new.
Indeed the two endpoint contributions agree in the sums by translating and inverting \(s\).
If \(N\) is the number of these neighbors, use \(N\le 1+\binom{N}{2}\) and the upper bound \(\mathbf1_{\{o\in Y\}}\) on the indicator in the second term.
By independence the resulting bound is \(q-pt+v+\binom d2 q^3\).
Consequently
\[
       v(t,q)\ge pt-q+\tfrac12 d(q^2-p^2t^2)
                              +\tfrac12 w_S t^2-\binom d2 q^3 .     \tag{6}
\]

Take \(q=pt+\alpha t^2\).
For each fixed \(S\) the terms with factors \(d\) and \(\binom d2\) are \(O(t^3)\) uniformly over bounded \(\alpha\).
Exhaust the group off the identity to obtain the asserted lower comparison for \(v\), using also nonnegativity.
The upper comparison follows from (4) and (5).
Likewise \(pt\le q_{\rm inv}(t)\le q_0(t)\), so (6) at \(q_{\rm inv}(t)\) with \(v=0\) gives the claimed lower bound there.
For finite propagation take \(S\) to include the whole off-diagonal support in a column.
This proves all of (1).

### Amenability and the explicit gap

Use the Følner definition of amenability with right translates.
For an amenable group, average the translates of any ordinary monotone coupling over a right Følner sequence.
The fixed marginals and inclusion persist by invariance of the two marginals and the form of inclusion.
The boundary ratios tending to zero make any weak limit invariant.
This proves the second assertion of the equivalence, which implies the third.

For a nonamenable group take a finite symmetric set \(S\) off the identity with
\[
           \inf_{\varnothing\ne F\Subset G}
                 \frac{\sum_{s\in S}|sF\setminus F|}{|F|}>0 .
\]
This follows from failure of the Følner tests by inversion and adjoining inverses.
Let \(A\) be its adjacency operator and take \(K=I/2+A/(4d)\).
Since \(\|A\|\le d\), the kernel is between \(I/4\) and \(3I/4\).
The boundary ratio just displayed multiplied by \(1/(16d^2)\) gives \(\beta>0\).
Thus the finite propagation kernel \(tK\) violates the third assertion at small positive \(t\) by (1).

For the stated free group \(d=4\), \(w=1/64\), and \(\beta=1/128\).
Indeed the induced graph on any nonempty finite set is a forest with at most \(|F|-1\) edges.
A connected set has exactly that many, and connected sets can grow arbitrarily large.
The infimum of the number of outgoing edges per vertex is therefore two.
By (4), \(q_*(t)\le t/2+t^2/256+4t^3<q\).
In (6) use \(q\ge t/2\) and \(q\le t\).
This gives \(v(t,q)\ge t^2/512-6t^3\ge t^2/600\), proving (2).
The group is torsion-free since every nonidentity element is conjugate to a nonempty cyclically reduced word, whose positive powers stay reduced.

## Current assessment

[Selected decision](#decision-reviewed-invariant-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:22 |
| status | open |
| reason | The sparse comparison, violation probabilities and equivalence await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal ordinary and invariant densities to second order, minimum invariant violation, amenability equivalence and explicit torsion-free example. |
| argument | [Argument](#argument) | Finite and tracial determinant expansions, invariant counting of additional occupied edges and the free tree boundary. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Invariant Bernoulli upper comparison at the complementary determinant. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-initial) | Ordinary countable test on all finite compressions. |

### Decision reviewed-invariant-gap

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:25 |
| status | proved |
| reason | I accept the proof after independent inspection of the density expansions, endpoint counts, amenability equivalence and explicit numerical example. The comparison used from C1651 also passed its separate inspection R1611. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal ordinary and invariant densities to second order, minimum invariant violation, amenability equivalence and explicit torsion-free example. |
| argument | [Argument](#argument) | Finite and tracial determinant expansions, invariant counting of additional occupied edges and the free tree boundary. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Invariant Bernoulli upper comparison at the complementary determinant. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Ordinary countable test on all finite compressions. |
| review | [R1612](../audits/reviews/Yin_R_A1612_v1.md#finding) | Independent review of the statement and proof, using the ordinary test from the separately reviewed proposal of C1651. |
