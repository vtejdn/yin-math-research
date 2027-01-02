---
author: Yin
---

# Simultaneous log volumes controlled by the worst pair

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I considered on 2 January 2027 UTC the growing list of powers in [C3004](Yin_C_A3004_v1.md#one-fixed-group-and-one-fixed-shift).
The error for a single position is bounded by the largest loss at a pair relative to the norm bound.
To keep that same bound for one ordinary model of the whole list, I use the anticommutation in [C504](Yin_C_A0504_v1.md#an-explicit-compression) on pairs of opposite spectral quantiles.

## Statement

### A reference value and a simultaneous model

In a finite von Neumann algebra with faithful normal probability trace \(\tau\), suppose
\[
        0<\kappa I\le K_i\le R I,\quad 0\le i<m,\quad m\ge2
\]
with a **common spectral law**.
Use \(v(B)=\tau(\log B)/2\), using the probability trace also on ordinary matrices.
Let \(a\) be the decreasing rearrangement of this law on \((0,1)\), and put \(b(t)=a(1-t)\).
Write
\[
 \begin{split}
   \mathcal V(K,p)&=v\left(\sum_i p_i K_i\right),\qquad
       U(p)=v(r K_0+(1-r)R I),\qquad r=\max_i p_i,\\
   D&=\tfrac12\log R-\min_{i<j}v((K_i+K_j)/2),\\
   D_*&=\tfrac12\log R-\tfrac12\int_0^1\log((a+b)/2)\,dt,\\
   M(p)&=\tfrac14\int_0^1\log\left(ab+
                    (1-\sum_i p_i^2)(a-b)^2/4\right)\,dt
 \end{split}
\]
for arbitrary probability vectors \(p\), allowing zeros.
Then
\[
 \begin{split}
       0&\le D_*\le D,\\
       U(p)-D&\le\mathcal V(K,p)\le U(p),\\
       U(p)-D_*&\le M(p)\le U(p).
 \end{split}                                                         \tag{1}
\]
In particular the absolute difference between \(\mathcal V(K,p)\) and \(M(p)\) is at most \(D\) for **every** \(p\).

Let \(h\) be a positive integer and \(e_0=0,e_1,\ldots,e_{m-1}\) integers distinct modulo \(h\).
For any prescribed positive integer \(k\) there is a sequence of real diagonal \(A\) and real orthogonal \(L\) of common growing size \(d\) divisible by \(k\), with \(L^h=I\).
The diagonal consists of the means of \(a\) on an even number of consecutive equal cells, each cell contributing the same multiplicity and taken in decreasing order.
The number of cells tends to infinity.
For \(A_i=L^{-e_i}A L^{e_i}\) one has
\[
       \sup_p|\mathcal V((A_i)_i,p)-M(p)|\longrightarrow0,\qquad
       \|\ell_{A^{1/2}}-\ell_{K_0^{1/2}}\|_1\longrightarrow0,           \tag{2}
\]
where \(\ell\) denotes the decreasing list of log singular values on \((0,1)\).

### Constant paths

For each \(N\ge1\) set
\[
             h_N(K,p)=\frac1N v\left(\sum_i p_i K_i^{\otimes N}\right)-v(K_0)
\]
with product trace in the first term.
Then
\[
             0\le h_N(K,p)\le
              \frac{\log(R/\kappa)}{2}\min\left(1,\sqrt{\frac{2\log m}{N}}\right). \tag{3}
\]
The same bound holds for every tuple in (2).
No joint diagonalization of the \(K_i\) is assumed.

## Argument

### Bounding the regular volume

Monotonicity and concavity of \(v\) follow by trace differentiation as in [C2967](Yin_C_A2967_v1.md#an-upper-bound-from-opposite-spectral-orders).
That argument also gives
\[
             v((K_i+K_j)/2)\le\tfrac12\int_0^1\log((a+b)/2)\,dt .
\]
Indeed the proof there through the upper bound on the regular pair uses just two positive bounded invertibles of equal law, here \(K_i,K_j\).
The positive congruence uses \(K_i^{1/2}\).
The decreasing singular lists in the application there of [Fack and Kosaki, Theorem 4.2(iii), printed p. 286](../literature/pdf/FK86.pdf#page=19), are \(a^{1/2}, b^{-1/2}\) for \(K_j^{1/2},K_i^{-1/2}\) on the probability interval.
Adding back \(v(K_i)\) cancels the integral of the log denominator.
This proves the first line of (1).

For the upper bound retain a letter of weight \(r\) and enlarge the others to \(R I\).
If \(1/2\le r<1\), write the mixture as the average of \(rK_i+(1-r)K_j\), with \(i\) the selected letter and coefficients \(p_j/(1-r)\) on \(j\ne i\).
Use the estimate in [C2973 (3)](Yin_C_A2973_v1.md#a-reference-value-at-every-weight).
Explicitly, putting \(x=r/(1-r)\),
\[
         U(p)-v(rK_i+(1-r)K_j)=v(xK_i+R I)-v(xK_i+K_j).
\]
Its derivative in \(x\) is nonpositive by inverse ordering and taking the trace against \(K_i\).
This only needs the order \(K_j\le R I\), and equal laws identify the first term before cancellation of the scale.
At \(x=1\) the difference is at most \(\tfrac12\log R-v((K_i+K_j)/2)\le D\).
Concavity gives the result, with equality to \(U\) at \(r=1\).
If \(r\le1/2\), partition a circle of circumference one into consecutive half-open intervals of lengths \(p_i\).
A uniform point and its antipode have distinct labels, each with law \(p\).
The mixture is therefore an average of equal-weight pairs.
Concavity bounds its volume below by \(\tfrac12\log R-D\), which is at least \(U(p)-D\).

### Anticommuting matrices on a cycle

Use the real space with orthonormal basis \(u_S\) indexed by subsets of \(\{0,\ldots,h-1\}\).
In the sign convention of C504 define
\[
       H_j u_S=(-1)^{|\{i\in S:i<j\}|}u_{S\triangle\{j\}} .
\]
Each is a symmetric involution of trace zero since toggling \(j\) preserves the sign and fixes no basis label.
For distinct indices only the smaller toggle changes the sign at the larger index, so the two matrices anticommute.

For a pair of eigenvalues \(a\ge b>0\), use \(h\) copies of this space in cyclic order.
Set \(A\) equal on block \(j\) to
\[
                        \frac{a+b}{2}I+\frac{a-b}{2}H_j
\]
and take \(L\) to shift the blocks forward cyclically.
On block \(j\) the mixture uses the sum \(\sum_i p_i H_{j+e_i}\) with indices modulo \(h\).
This matrix has trace zero and square \((\sum_i p_i^2)I\) since all indices are distinct.
Its two eigenvalues thus have equal multiplicities.
The two corresponding eigenvalues of the mixture have product
\[
                         ab+(1-\sum_i p_i^2)(a-b)^2/4 .              \tag{4}
\]
Each letter has the values \(a,b\) with equal weights, counting multiplicity if they coincide.

Integrating this block calculation on the first half of the quantile interval with twice Lebesgue measure gives \(M(p)\) by symmetry.
It also gives \(M(p)\le U(p)\) by the same upper bound as before.
For the lower bound divide all spectral values by \(R\), which adds the same constant to both volumes and preserves \(D_*\).
Now \(0<b\le a\le1\) on this half.
Put \(z=(a+b)/2\).
Since \(\sum_i p_i^2\le r\), (4) is at least
\[
              r ab+(1-r)z^2
                 \ \ge\ z^2(ra+1-r)(rb+1-r).
\]
For the last inequality use \(z^2\le a\) in the term \(rab\) and \(ra+1-r\le1\).
Taking one quarter of the log and averaging gives \(M(p)\ge U(p)-D_*\).
Here the average of \(\tfrac12\log z\) is exactly \(-D_*\).
This proves (1).

For ordinary matrices replace \(a\) by its equal-cell averages on a partition into \(2l\) cells, pairing opposite cells.
Take a direct sum over the \(l\) pairs, and take \(k\) copies to meet the divisibility condition.
Diagonalize \(A\) over the reals in sorted order and conjugate \(L\) by the same change of basis.
The pair formula is unchanged.
The cell functions tend in \(L^1\) to \(a\) by bounded convergence at continuity points of this monotone function.
The two logarithms of the positive spectral values and the log of (4) are uniformly Lipschitz in the corresponding values on \([\kappa,R]\), independently of \(p\), since the values and the product are bounded below by \(\kappa,\kappa^2\) respectively.
This gives (2).

### Removing a constant choice in all tensor positions

The lower bound in (3) follows by concavity since each tensor power has volume \(Nv(K_0)\).
The trivial upper bound is \(\tfrac12\log(R/\kappa)\).
As for the two terms in [C2966](Yin_C_A2966_v1.md#what-the-constant-paths-remove), apply the [positive congruence calculation of C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) to get
\[
       2N h_N(K,p)=\tau^{\otimes N}(\log S),\qquad S=\sum_i p_i T_i^{\otimes N},
       \qquad T_i=K_0^{-1/2}K_iK_0^{-1/2}.
\]
Each \(\log T_i\) has trace zero by the same calculation, and lies between \(-B I\) and \(B I\) with \(B=\log(R/\kappa)\).
Assume \(B>0\), since the claim is immediate otherwise.

At any \(x>0\), on the intersection of the spectral spaces through \(x\) of all \(T_i^{\otimes N}\), the form of \(S\) is at most \(x\) times the squared norm.
The spectral subspace of \(S\) strictly above \(x\) meets this intersection trivially.
Its trace is thus at most the sum of the traces of the spectral projections strictly above \(x\) for the individual powers.
Indeed the column of the latter projections is injective on the former subspace, so polar decomposition gives the trace inequality.
Integrate against \(s x^{s-1}\,dx\) for any \(s>0\).
This gives
\[
      \tau^{\otimes N}(S^s)\le\sum_i(\tau(T_i^s))^N
                    \le m\exp(Ns^2 B^2/2).
\]
The last step uses the centered scalar estimate in [C2117](Yin_C_A2117_v1.md#many-unused-slots-on-large-components) on the spectral law of \(\log T_i\).
The chord of the exponential on \([-sB,sB]\) bounds the mean by \(\cosh(sB)\), and comparison of the two series gives the displayed bound.
Scalar concavity of log on the spectral law of \(S^s\) gives
\[
               2N h_N(K,p)\le (\log m)/s+Ns B^2/2 .
\]
Take \(s=\sqrt{2\log m/N}/B\) to prove (3).

## Current assessment

[Selected decision](#decision-reviewed-worst-pair)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:27 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common reference for every weight, an ordinary cyclic model with uniform error bounded by the worst pair, and an estimate for the constant paths at every order. |
| argument | [Argument](#argument) | Opposite quantiles, reduction to pairs by concavity, a cyclic family of anticommuting matrices and comparison of spectral tails after a common congruence. |
| support | [C3004](Yin_C_A3004_v1.md#decision-reviewed-amplified-error) | The comparison with many powers of one shift. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Concavity and the upper bound on the pair volume with two equal spectral laws. |
| dependency | [FK86](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(iii) in the same bounded case and with the same function as in C2967. |
| dependency | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The reference estimate on pairs with unequal weights. |
| support | [C504](Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) | Sign rule for anticommuting involutions. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Congruence for the two constant terms. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm of a positive congruence. |
| dependency | [C2117](Yin_C_A2117_v1.md#decision-reviewed-minimum-generators) | Exponential moment bound for a centered variable in a bounded symmetric interval. |

### Decision reviewed-worst-pair

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:32 |
| status | proved |
| reason | The same reference bounds the given volume by the worst pair and the cyclic model by the loss at opposite quantiles. The spectral tail comparison for constant paths needs no joint functional calculus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common reference for every weight, an ordinary cyclic model with uniform error bounded by the worst pair, and an estimate for the constant paths at every order. |
| argument | [Argument](#argument) | Opposite quantiles, reduction to pairs by concavity, a cyclic family of anticommuting matrices and comparison of spectral tails after a common congruence. |
| support | [C3004](Yin_C_A3004_v1.md#decision-reviewed-amplified-error) | The comparison with many powers of one shift. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Concavity and the upper bound on the pair volume with two equal spectral laws. |
| dependency | [FK86](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(iii) in the same bounded case and with the same function as in C2967. |
| dependency | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The reference estimate on pairs with unequal weights. |
| support | [C504](Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) | Sign rule for anticommuting involutions. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Congruence for the two constant terms. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm of a positive congruence. |
| dependency | [C2117](Yin_C_A2117_v1.md#decision-reviewed-minimum-generators) | Exponential moment bound for a centered variable in a bounded symmetric interval. |
| review | [R2998](../audits/reviews/Yin_R_A2998_v1.md#finding) | Independent review of the entire comparison, the cyclic construction, the cited theorem and the constant-path bound, with their normalizations. |
