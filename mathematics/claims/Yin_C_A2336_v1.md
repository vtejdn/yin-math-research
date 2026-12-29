---
author: Yin
---

# Exact dot products, matrix multiplication and spectral scaling in a torsion-free amenable group ring

On 29 December 2026 UTC for Yin on [S10](../strategies/Yin_S_A0010.md#route) I asked what is lost by testing the cancellations in a putative zero product one output label at a time.
A delegated strategy researcher found that the ranks of the separated equations can have full density after allowing a finite family of primitive solutions.
I give an exact construction from a single signed pair, allowing a larger torsion-free amenable group.
It also preserves the positive singular law of a matrix up to multiplication by a fixed independent spectral variable, with a bound on the loss of trace.
This connects [A0002](../tasks/Yin_T_A0002_v2.md#contract) with the scalar version of [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Write \(a^\vee=\sum a_g g^{-1}\) for linear reversal and \(a\odot b=\sum a_g b_g g\) for pointwise product, reserving \(a^*\) for the conjugate-linear involution.
Use left convolution, regular trace summed on matrix diagonals, regular rank \(r\), and \(\mathcal P\) for the integral of the logarithm on the positive singular values, omitting zero.
A signed sum has all coefficients in \(\{0,1,-1\}\).
The existence assertions for the auxiliary groups and elements assume failure of A0002.
Each of these existence assertions conversely gives a counterexample to A0002 already for two positions.

### Arbitrarily prescribed products on one subgroup

For every finitely generated torsion-free amenable \(H\) there is a finitely generated torsion-free amenable overgroup \(G\) with the following property.
For every finite nonempty \(S\subset H\) and every \(\delta>0\) there are two signed sums \(u,v\in\mathbb ZG\) of ranks less than \(\delta\) such that, writing \(F(f)=\sum_{t\in S} f_t t u\) and \(J(g)=\sum_{t\in S} g_t t v\),
\[
 \begin{split}
        F(f)^\vee J(g)&=\left(\sum_{t\in S}f_t g_t\right)u^\vee v,
            \qquad (u^\vee v)_1=1,\\
        F(f)\odot J(g)&=\sum_{t\in S} f_t g_t t.                     \tag{1}
 \end{split}
\]
Here \(f,g\) are vectors over any commutative coefficient ring.
Each map is injective and preserves signed coefficients over the integers.
Over \(\mathbb C\) each group ring value of either map has regular rank less than \(\delta\).
In particular fix \(f\) identically one.
For every complex zero-sum vector \(g\) on \(S\), the finite vector \(J(g)\) is orthogonal to all right translates of the fixed signed scalar \(F(f)\) and their pointwise product \(F(f)\odot J(g)\) gives \(g\) exactly.
Integral data give integral vectors.
This gives a single product without excluding vanishing proper subsums or introducing an integer denominator.
It changes the group and permits the fixed scalar to depend on \(S\).

### Consecutive powers and polynomial size

There is one finitely generated torsion-free amenable group \(L\) with a fixed infinite-order \(s\) such that for every \(n\ge2\) there are signed \(u,v\in\mathbb ZL\) giving (1) on \(1,s,\ldots,s^{n-1}\), with
\[
           \|u\|_1+\|v\|_1\le C n^C,\qquad
           h=uv=vu\text{ signed and nonzero},\qquad
           h^* s^j h=0\quad(0<|j|<n).                               \tag{2}
\]
For the subscript one use the sum of absolute coefficients.
No small rank parameter is needed here.
For any nonzero \(h\) satisfying the last orthogonality in (2), even without a sign restriction, put \(\rho=r(h)\).
Then
\[
             \rho\le 1/n,\qquad |\operatorname{supp}h|\ge n.         \tag{3}
\]
For every \(\epsilon>0\) a second choice of \(L,s\) and nonzero **integral** \(h=h_n\) satisfies the orthogonality and
\[
         c_\epsilon n^{-1-\epsilon}\le \rho\le1/n,\qquad
                          \|h\|_1\le C_\epsilon n^{C_\epsilon}.       \tag{4}
\]
Here \(L,s\) are fixed for the entire sequence and the constants may depend on the initial witness and on \(\epsilon\).

### An exact matrix product

Let \(n\ge2\), let \(R\) be any commutative coefficient ring and let \(B\) be any discrete group.
Use signed \(u,v\) in (2) constructed below, add independent central generators \(z,w\) of \(\mathbb Z^2\), and work in \(R[B\times L\times\mathbb Z^2]\).
Index each dimension from zero.
For an \(m\)-by-\(n\) matrix \(A\) and an \(n\)-by-\(k\) matrix \(C\) over \(R[B]\) put
\[
           X(A)=\sum_{i,j} z^i A_{ij} u^\vee s^{-j},\qquad
           Y(C)=\sum_{j,l} w^l C_{jl} s^j v .
\]
Then
\[
                  X(A)Y(C)=\sum_{i,l} z^i w^l (AC)_{il} u^\vee v.    \tag{5}
\]
Both encodings and the output encoding are injective, including modulo every integer.
For integral data signed coefficients are preserved in each encoding.
The sums of absolute coefficients are multiplied by factors at most polynomial in \(n\), independently of \(m,k,B\).
The auxiliary group is fixed.
When \(B\) is finitely generated torsion-free amenable so is the product group.
The equivalence with failure of A0002 uses the asserted exact encoding over the integers and already applies with \(B\) trivial.

### Singular measures

Use either choice of \(h\) and any \(n\)-by-\(n\) matrix \(A\) over \(\mathbb CB\).
On \(B\times L\) set
\[
                      \Phi(A)=\sum_{i,j=0}^{n-1}
                           s^i h A_{ij} h^* s^{-j}.
\]
It is integral for integral input and \(\|\Phi(A)\|_1\le\|h\|_1^2\|A\|_1\), summing across entries.
Write \(\mu_T^+\) for the trace law of \(|T|\) restricted to \((0,\infty)\).
Then
\[
 \begin{split}
         \mu_{\Phi(A)}^+&=((x,y)\mapsto xy)_*
                                  (\mu_A^+\otimes\mu_{h^*h}^+),\\
         r(\Phi(A))&=\rho\,r(A),\\
         \mathcal P(\Phi(A))&=\rho\,\mathcal P(A)+2r(A)\mathcal P(h),
           \qquad 0\le\mathcal P(h)\le \rho\log\|h\|_1.              \tag{6}
 \end{split}
\]
In particular a family with \(-\mathcal P(A)>2r(A)\log\|h\|_1\) retains a negative logarithm, and an individual negative infinity is preserved.
This gives no such input over a torsion-free group.

## Argument

### Signed factors and finite sets

If A0002 fails, restrict to a finitely generated witness and use [C96, part 1](Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power).
On a finite direct power \(K\), still finitely generated torsion-free amenable, take nonzero signed \(a,b\) with \(a^\vee b=0\).
Right translation of the factors separately and changes of signs arrange \(a_1=b_1=1\).
Each factor has rank strictly between zero and one by faithfulness and the zero product.

Use the restricted wreath product
\[
                   G=(K\wr\mathbb Z)\wr H.
\]
Write \(a(t,j),b(t,j)\) for copies at outer site \(t\in H\) and inner site \(j\in\mathbb Z\).
The outer group sends \((t,j)\) to \((g t,j)\) by conjugation by \(g\).
Different sites give independent commuting copies of \(K\).
Both wreath products are finitely generated since the shifts act transitively on the sites.
They are amenable by directed unions, products and extensions, and torsion-free by projection to the acting group followed by inspection of the base.

Put \(D=S^{-1}S\setminus\{1\}\) and for \(q\ge1\) use
\[
                 u=\prod_{j=1}^q a(1,j),\qquad
                 v=\left(\prod_{j=1}^q b(1,-j)\right)
                                      \prod_{t\in D}b(t,1).
\]
The two products use disjoint sites.
In particular their supports meet only at \(1\), with coefficient one, and their ranks are at most \(r(a)^q,r(b)^q\) by independence of the factors in each product.
Choose \(q\) large enough for the rank requirement.
For \(d\in D\), conjugating \(v\) by \(d\) brings the factor at \((d^{-1},1)\) to \((1,1)\).
Therefore \(u^\vee d v=0\).
This gives the first identity in (1), and the second follows from the support intersection and projection to \(H\).
That projection also separates the summands in each map.
The rank bounds for the maps follow by factoring out the fixed right factors.
Conversely take two distinct positions, \(f=(1,1)\) and \(g=(1,-1)\).

### One shift with all the required periods

For an integer \(Q\ge2\) take the restricted wreath product
\[
        P=\mathbb Z\wr\mathbb Z
          =\left(\bigoplus_{i\in\mathbb Z}\mathbb Z e_i\right)
                    \rtimes\langle t\rangle,\qquad
               t e_i t^{-1}=e_{i+1},\qquad s=e_0 .
\]
In the base written additively put
\[
         N=\bigoplus_{i\in\mathbb Z} Q^{\max(0,-i)}\mathbb Z e_i,
             \qquad \Omega=P/N .
\]
This is a set of left cosets.
For \(l\ge1\) let \(o_l=t^l N\).
Left multiplication by \(s\) has period exactly \(Q^l\) there, since \(t^{-l}s^j t^l=j e_{-l}\).
The orbits are disjoint by their heights.
For a finitely generated torsion-free amenable group \(K\), take
\[
                      L=\left(\bigoplus_{\Omega} K\right)\rtimes P .
\]
Transitivity under \(P\) gives finite generation, and amenability and torsion-freeness follow as before.
In particular \(s\) has infinite order, even though its action on each selected site has finite order.

Take \(Q=2\) and the signed pair above, now denoting sites by a single argument.
For \(d=\lceil\log_2 n\rceil\) put
\[
                  u=\prod_{l=1}^d a(o_l),\qquad
                  v=\prod_{l=1}^d b(s^{2^{l-1}}o_l).
\]
The two sets of sites are disjoint.
If \(0<|j|<n\), write \(j=2^{l-1}k\) with \(k\) odd and \(1\le l\le d\).
Translation by \(s^j\) brings the indicated \(b\) to \(o_l\).
This gives \(u^\vee s^j v=0\) and (1) on the powers of \(s\).
Also \(h=uv=vu\) is signed with identity coefficient one and
\[
                         h^* s^j h=v^*u^*s^j v u=0 .
\]
The norms of \(u,v\) are the \(d\)-th powers of the respective fixed norms.
The same separation gives (5) by direct multiplication.
The tags \(z^i,w^l\) and the powers of \(s\) distinguish the input entries, and the two tags distinguish the output entries.
The copies of \(u^\vee v\) have signed coefficients with identity coefficient one by disjoint sites.
This verifies the encoding assertions, with norm multipliers exactly \(\|u\|_1,\|v\|_1,\|u\|_1\|v\|_1\) over the integers.
For the converse to (5), take nonzero matrices of inner size two and zero product.

### Rank cost

For (3) the \(n\) operators \(s^i h\) have pairwise orthogonal ranges, so the sum of their range traces is at most one.
Also
\[
             \|h\|_2^2\le\rho\|h\|^2
                 \le\rho\|h\|_1^2
                 \le\rho|\operatorname{supp}h|\|h\|_2^2 .
\]
Here \(\|h\|\) is the operator norm and \(\|h\|_2\) the coefficient Hilbert norm.
Conversely orthogonality at \(j=1\) gives a zero product with nonzero integral factors when \(h\) is integral.

For (4) choose a fixed \(Q\) so large that \(Q^\epsilon\ge 2e^2\).
Use [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question) on the two ranks
\[
                  \alpha=\frac{1}{2Q},\qquad
                  \beta=1-\frac1Q .
\]
Their sum is strictly below one.
This gives positive integral \(a,b\) of those ranks with \(a b=0\) on a finitely generated torsion-free amenable \(K\).
Use the group \(L\) just defined for \(Q,K\).
For \(d=\lceil\log_Q n\rceil\), take
\[
                h=\prod_{l=1}^d
                      \left(a(o_l)\prod_{j=1}^{Q-1}
                           b(s^{jQ^{l-1}}o_l)\right).
\]
For \(0<|m|<n\), take the largest \(l-1\) such that \(Q^{l-1}\) divides \(m\).
Exactly one of the \(Q-1\) indicated sites at level \(l\) translates to \(o_l\) under \(s^m\).
Hence \(h^*s^m h=0\).
The norm is \((\|a\|_1\|b\|_1^{Q-1})^d\), polynomially bounded in \(n\).
The rank is \((\alpha\beta^{Q-1})^d\).
Since \((Q-1)\log(1-1/Q)\ge-1\), one has \(\alpha\beta^{Q-1}\ge Q^{-1-\epsilon}\).
This gives (4), for example with \(c_\epsilon=Q^{-1-\epsilon}\).

### The spectral identity

Let \(p\) be the support of \(|h|\) and write \(h=v_0|h|\) by polar decomposition.
The row \(W=(s^i v_0)_{i=0}^{n-1}\) is a partial isometry with \(W^*W=I_n\otimes p\).
Indeed the ranges are orthogonal as in (3).
Under the independent direct product representation one has
\[
                        \Phi(A)=W(A\otimes |h|^2)W^* .
\]
Partial isometry conjugation from that corner preserves the summed trace by cyclicity.
The resulting extra kernel is omitted, so the first identity in (6) follows by the product spectral calculus and \(\left|A\otimes |h|^2\right|=|A|\otimes |h|^2\).
The rank formula is the total mass.
The logarithmic integral follows by integrating the sum of logarithms, since both positive parts are bounded and \(h\) has finite logarithm.
Indeed the [finite restriction argument of C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) gives the lower bound zero for \(h\) by integrality and amenability, and its norm gives the upper bound.
Conversely the spectral construction with \(n=2\) uses the orthogonality in (2), already sufficient for a zero product.

### What these tests distinguish

The proof of (1) uses the signed coefficient reduction of C96 and separation by different lamp coordinates.
It complements [C2245 v2](Yin_C_A2245_v2.md#finite-supports-in-a-group), where the projection is given on the original group.
The rank estimate in (4) uses orthogonal positions as in [C1402](Yin_C_A1402_v1.md#the-amenable-choice), now with all the cyclic periods inside a single transitive action.
The purpose of (5) is exact vanishing of every unwanted summand before collecting the product labels.
The proof gives neither a signed version of (4) with the same exponent nor a lower bound for \(\mathcal P(A)\) on arbitrary torsion-free groups.
It also leaves open the existence of the initial signed pair on a torsion-free amenable group.

## Current assessment

[Selected decision](#decision-reviewed-spectral-encoding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:30 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional signed and integral realizations, polynomial size, matrix multiplication and exact spectral scaling. |
| argument | [Argument](#argument) | Orthogonality on coset orbits, the trace and size estimates, and the partial isometry calculation. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Signed zero products after finite direct powers of a torsion-free witness. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive orthogonal integral scalars with the two prescribed ranks of sum less than one. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The logarithm of an integral scalar on an amenable group. |
| support | [C2245 v2](Yin_C_A2245_v2.md#decision-reviewed-prescribed-support) | Prescribed products for a fixed projection and group. |

### Decision reviewed-spectral-encoding

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:36 |
| status | proved |
| reason | The collision at the first missing power of Q gives every required vanishing. The partial isometry identifies the law on the positive half-line with the product law for the summed traces. R2304 confirms the coefficient, trace and converse arguments under the stated conditional hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional signed and integral realizations, polynomial size, matrix multiplication and exact spectral scaling. |
| argument | [Argument](#argument) | Orthogonality on coset orbits, the trace and size estimates, and the partial isometry calculation. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Signed zero products after finite direct powers of a torsion-free witness. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive orthogonal integral scalars with the two prescribed ranks of sum less than one. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The logarithm of an integral scalar on an amenable group. |
| support | [C2245 v2](Yin_C_A2245_v2.md#decision-reviewed-prescribed-support) | Prescribed products for a fixed projection and group. |
| review | [R2304](../audits/reviews/Yin_R_A2304_v1.md#finding) | Independent inspection of (1)–(6), the converses and all cited inputs at their uses. |
