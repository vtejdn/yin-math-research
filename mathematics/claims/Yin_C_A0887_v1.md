---
author: Yin
---

# An analytic realization of the one-time free unitary Brownian laws

To apply a finite Taylor calculation at initial time we use \(z=\sqrt t\) on the real axis.
The model is entire in the norm of one fixed algebra.
At complex parameters close to zero it still has bounded dual operators, with a bound of order \(1/|z|\).

## Statement

There is a von Neumann algebra with a faithful normal tracial state, a standard semicircular element \(s\) and a norm entire function \(U(z)\) in this algebra such that

- \(U(0)=I,\ U'(0)=i s\), and \(U(z)^{-1}=U(\bar z)^*\) everywhere.
- For real \(h\) the unitary \(U(h)\) has the distribution of free unitary Brownian motion at time \(h^2\), in the [normalization of Voi99](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion).
- On the tracial Hilbert space, for all \(0<|z|<c\) there is a bounded \(D(z)\) with
  \[
                 [U(z),D(z)]=P_\Omega,\qquad
                                 \|D(z)\|\le C/|z|                  \tag{1}
  \]
  for numerical constants \(c,C>0\).

Only the individual time laws are asserted.
The construction imposes no process law at two distinct times.

The same dual estimate holds for the entire angular path \(U(z)=\exp(i z H_0)\), with \(H_0\) uniform on \((-\pi,\pi]\) in its commutative tracial algebra.
In a tracial free product of separate copies of either construction and any initial tracial algebra with unitaries \(v_i\), the tuple \(U_i(z)v_i\) has such a bounded dual system simultaneously, with constants independent of the initial marks and their number.
For the Brownian choice, at real \(h\) the joint law with the initial marks is the joint law obtained with independent free Brownian factors at the single time \(h^2\).

## Argument

### An entire product limit

Use the [tracial full Fock model](Yin_C_A0880_v1.md#realizing-a-hilbert-norm) over the complexification of real \(L^2[0,1]\).
Write \(s(f)=\ell(f)+\ell(f)^*\) for real \(f\) and \(s=s(\mathbf 1_{[0,1]})\).
The vacuum moments are the noncrossing pairings of the real inner products, so orthogonal unit vectors give a standard free semicircular family as in [Miy22](../audits/literature/Miy22/Yin_U001.md#miy22-u001).
For the \(N\) equal intervals in order write \(f_j\) for the indicator of interval \(j\), \(1\le j\le N\).
Take the product in decreasing index order
\[
           U_N(z)=e^{-z^2/2}\prod_{j=N}^{1}(I+i z s(f_j)).
\]

The coefficient of \((iz)^k\) in the product without the scalar factor is
\(\sum_{j_1>\cdots>j_k}s(f_{j_1})\cdots s(f_{j_k})\).
All adjacent left annihilation and creation pairs vanish because their labels are distinct orthogonal vectors.
Thus only the \(k+1\) splits with all creations to the left of all annihilations remain.
For each split the norm of this sum of split terms is at most the Hilbert tensor norm of
\[
                  F_{N,k}=\sum_{j_1>\cdots>j_k}
                                 f_{j_1}\otimes\cdots\otimes f_{j_k}.
\]
Indeed for \(l\) creations it acts on each tensor sector of length at least \(k-l\) by a map of the first \(k-l\) legs to \(l\) legs tensored with the identity.
That map is the flattening of the tensor with the contracted indices reversed, whose operator norm is at most its Hilbert–Schmidt norm.
On shorter sectors it is zero, and distinct input lengths go to distinct output lengths.
The estimate applies also to differences of these tensors by taking a common real basis.

The tensors are indicator functions converging in \(L^2([0,1]^k)\) to the indicator of the strictly decreasing simplex, by dominated convergence outside the coincidences.
Their norms are at most \(1/\sqrt{k!}\).
The same norm bound holds for every subproduct using consecutive factors and omitting the scalar factor, at each order before the \(k+1\) splits.
Hence \(U_N\) converges locally uniformly in operator norm to an entire function \(U\), by the summable majorants \((k+1)|z|^k/\sqrt{k!}\) for the unscaled product.
Its first two coefficients give \(U(0)=I\), \(U'(0)=i s\).
Moreover every unscaled consecutive subproduct is \(I+O(|z|)\) in operator norm near zero, uniformly in its length and \(N\).

### Identification at a real parameter

Fix \(h\in\mathbb R\) and let \(\delta=h^2/N\).
Write the products with the scalar divided equally among the factors.
Each approximating increment has the law of
\[
                     a=e^{-\delta/2}(I+i h S/\sqrt N)
\]
for a variance-one standard semicircular \(S\).
Compare it with an actual free unitary Brownian increment \(b\) at time \(\delta\).
The case \(h=0\) is immediate.
As \(\delta\to0\), their means are both \(m=e^{-\delta/2}\), and both centered variables have norm \(O(\sqrt\delta)\).
Here we use the [increment law and norm bound](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion).
Their centered second moments in every adjoint pattern agree up to \(O(\delta^{3/2})\).
For \(a-m\) they are \(\pm m^2\delta\), positive for opposite adjoint choices.
For \(b-m\) the opposite choices give \(1-m^2\).
Also \(b+b^*-2mI\) has norm \(O(\delta)\) since \(b+b^*-2I=-(b-I)^*(b-I)\).
Replacing an adjoint of the centered variable by its negative therefore gives the stated error for the two other choices.

Use freely independent copies for all increments and replace them one index at a time in a fixed star moment of the product.
The approximating factors have norm at most \(\sqrt{1+4\delta}\) by the semicircular norm bound, the Brownian factors norm one.
Thus all partial products in the replacements are bounded by \(e^{2h^2}\).
Expand every occurrence of the chosen increment into mean and centered part, doing the same for adjoints.
The terms with no centered occurrences agree and those with a single one vanish by freeness.
For two occurrences, the trace of the cyclic word \(x b_1 y b_2\) with the two centered letters from that increment and the other blocks from the remaining increments equals
\(\tau(x)\tau(y)\tau(b_1 b_2)\) by centering \(x,y\).
These terms differ by \(O(\delta^{3/2})\).
All higher terms are \(O(\delta^{3/2})\) in norm, with constants depending on the fixed word and \(h\).
The total error is \(O(N\delta^{3/2})\to0\).
The product of the actual increments has the law at time \(h^2\) by stationarity and free left increments.
This proves the star law by norm convergence of the approximants.
Faithfulness gives both unitary identities for \(U(h)\).
Since \(z\mapsto U(\bar z)^*\) is norm entire, the two inverse identities persist everywhere by analytic continuation.

### Correcting the vacuum commutator

For a bounded multiplier \(a\) let \(\rho(a)\) be right multiplication on the tracial space.
For bounded \(a,b\) the identity \(aP_\Omega b=\rho(a)P_\Omega\rho(b)\) follows by testing on a bounded vector \(y\), since the two results are \(a\tau(by)\) and \(a\tau(yb)\).
Let \(D_0\) be right creation by \(\mathbf 1_{[0,1]}\), so \([s(f_j),D_0]=P_\Omega/N\).
Writing \(L_j,R_j\) for the unscaled subproducts before and after the \(j\)-th factor, the product rule gives
\[
       [U_N(z),D_0]
                 =i z e^{-z^2/2}\,\mathcal T_N(P_\Omega),
     \qquad
       \mathcal T_N(K)=N^{-1}\sum_j \rho(L_j)K\rho(R_j).
\]
The endomorphism \(\mathcal T_N\) of \(B(H)\), where \(H\) is the tracial Hilbert space, is within \(O(|z|)\) of the identity in operator norm by the subproduct estimates.
It commutes with the map \(K\mapsto [U_N(z),K]\), since the latter uses left multiplication.
For sufficiently small nonzero \(z\) it has inverse of norm at most two by the Neumann series.
Hence
\[
                   D_N(z)=(i z e^{-z^2/2})^{-1}\mathcal T_N^{-1}(D_0)
\]
has commutator \(P_\Omega\) with \(U_N(z)\) in the stated order and norm at most \(C/|z|\).
For fixed \(z\) take a weak operator cluster point in this bounded ball.
Such points exist by compactness of the product of the bounded matrix-element disks and the closed sesquilinear norm constraint.
The convergence of \(U_N(z)\) in operator norm gives (1).

### Angular variables and the initial marks

For the uniform \(H_0\), the unitary \(e^{iH_0}\) is the coordinate on the Haar circle.
Take \(V\) with \([e^{iH_0},V]=P_\Omega\) and norm one from [C885](Yin_C_A0885_v1.md#a-dual-for-a-single-circle-density).
For any operator \(K\) on this Hilbert space, set
\[
               \mathcal L_z(K)=
                  \int_0^1 e^{i(1-s)z H_0} K e^{i s z H_0}\,ds .
\]
This is a norm integral.
The exponential commutator rule follows by differentiating the integrand in \(s\).
It gives
\([e^{i z H_0},K]=i z\mathcal L_z([H_0,K])\).
Consequently \(D_0'=i\mathcal L_1(V)\) satisfies \([H_0,D_0']=P_\Omega\), since \(\mathcal L_1\) commutes with taking the commutator with \(H_0\).
Also \(\mathcal L_z\) is within \(O(|z|)\) of the identity.
For small nonzero \(z\), take
\[
                         D(z)=(iz)^{-1}\mathcal L_z^{-1}(D_0').
\]
Commutation with the same commutator gives (1) for the angular path.

Finally extend each bounded dual by the [terminal-factor decomposition of C885](Yin_C_A0885_v1.md#extending-through-a-free-product), using the entire corresponding factor as the terminal space.
The proof of that decomposition uses only left multiplication in the factor and the single commutator identity there.
It applies to the present nonunitary complex evaluations too.
Other factors commute with the extension, and composition with right multiplication by \(v_i^*\) gives the desired system for \(U_i(z)v_i\).
The single-time joint laws on the real axis follow by freeness.

## Current assessment

[Selected decision](#decision-reviewed-analytic-brownian-laws)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:58 |
| status | open |
| reason | Check the norm-entire coupling of the marginal laws and the complex dual estimate, without assuming independent increments for the new model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common analytic realization of the time laws, both inverse identities, bounded duals on a punctured disk for two paths and arbitrary initial unitary marks. |
| argument | [Argument](#argument) | Fock tensor estimate, free replacement of individual increments, commutant correction by a norm-convergent inverse, angular integral and terminal extension. |
| dependency | [C880](Yin_C_A0880_v1.md#realizing-a-hilbert-norm) | Tracial full Fock construction for a general real Hilbert space. |
| dependency | [Miy22](../audits/literature/Miy22/Yin_U001.md#miy22-u001) | Free semicircular variance and right creation commutator conventions. |
| dependency | [Voi99](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) | Norm estimate, mean and multiplicative law of free increments. |
| dependency | [C885](Yin_C_A0885_v1.md#decision-reviewed-positive-time) | Circle dual and extension on terminal words, with right correction by the initial unitary. |

### Decision reviewed-analytic-brownian-laws

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:02 |
| status | proved |
| reason | The decreasing simplex tensors give uniform norm estimates and an entire product limit. The real laws follow by replacing the increments at one fixed time. The commutant correction gives the bounded dual on the whole punctured disk. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common analytic realization of the time laws, both inverse identities, bounded duals on a punctured disk for two paths and arbitrary initial unitary marks. |
| argument | [Argument](#argument) | Fock tensor estimate, free replacement of individual increments, commutant correction by a norm-convergent inverse, angular integral and terminal extension. |
| dependency | [C880](Yin_C_A0880_v1.md#realizing-a-hilbert-norm) | Tracial full Fock construction for a general real Hilbert space. |
| dependency | [Miy22](../audits/literature/Miy22/Yin_U001.md#miy22-u001) | Free semicircular variance and right creation commutator conventions. |
| dependency | [Voi99](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) | Norm estimate, mean and multiplicative law of free increments. |
| dependency | [C885](Yin_C_A0885_v1.md#decision-reviewed-positive-time) | Circle dual and extension on terminal words, with right correction by the initial unitary. |
| review | [R844](../audits/reviews/Yin_R_A0844_v1.md#finding) | Independent check of both constructions, the vacuum commutator, all tensor estimates and the restriction to one-time laws. |
