---
author: Yin
---

# Failure of the original matching after a one-rank change of the common mean direction

<a id="statement"></a>
<a id="one-rank"></a>
## Losing one rank on homogeneous centered inputs

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider two realizations on the **same arrays**, with all success probabilities identical even across letters, and both free denominators boundedly invertible.
In one case both [rank conditions (A)–(B)](Yin_C_F0801_v1.md#statement) hold and the almost sure conclusion there applies.
Changing one coefficient block leaves (B) intact, makes the left side in (A) larger by one, and obstructs the full first matching with probability tending to one.
In a version with a shorter triangular chain we also verify [spectral convergence despite this obstruction](#shear).
A development agent for Yin obtained the rank comparison, enlarged count and change of the border on 2026-12-27.
The obstruction concerns the same full unprojected columns, ordinary axes and first equations as [the centered matching failure](Yin_C_F0803_v1.md#obstruction), with the ordinary omission specified below.
It does not refute the spectral limit for either length of chain.

Take twenty-five independent real symmetric centered Bernoulli letters as in [the centered Bernoulli assertion](Yin_C_F0801_v1.md#statement), with
\[
           p_n=\frac{7\log n}{64 n},\qquad
           \Gamma=\operatorname{col}_{j=1}^4(W_{2j-1}-W_{2j}),\qquad
           A=\begin{pmatrix}0&\Gamma^*\\ \Gamma&I_4\end{pmatrix}.
\]
The column denotes the vertical stack.
Let \(E_0\) insert the first channel of \(A\).
With \(Z=W_3-W_4\) or \(Z=0\), and \(Y=\sum_{j=1}^{24} W_j-24 W_{25}\), take
\[
 Q=\begin{pmatrix}
       A&E_0 X&0&0\\
       0&I&Y&0\\
       0&0&I&Z\\
       0&0&0&I
    \end{pmatrix},\qquad
                X=W_1-W_2\ \ \text{or}\ \ X=W_1.
\]
Use \(D=W_9\), \(B=\operatorname{col}_{j=10}^{17}W_j\) and \(C=[W_{18}\ \cdots\ W_{25}]\).
By [the four-difference calculation](Yin_C_F0740_v1.md#pencil), \(A(s)\) is boundedly invertible and the kernel of \(A(W)\) is \(E_0\ker\Gamma\).
Thus the free denominators are boundedly invertible but their evaluations at zero are singular.

In either case the sum of the noise coefficients in letters five and six has just the term in the slot of \(Y\), with coefficient two.
Consequently the coefficient span in \(M_z\) contains all first row and first column units.
On a subspace with some vector nonzero in its first coordinate these give the whole output.
On a subspace supported on the denominator inputs they give the first output coordinate if the subspace is nonzero.
The remaining output projection has dimension at least that of the subspace, since the denominator admits an invertible scalar substitution by taking one difference nonzero and the others zero.
This proves strict expansion.
The first row and first column units again force every pair of invertible changes fixing the noises to be inverse scalars, so the numerator is nonconstant.

All sums of noise coefficients on the diagonal blocks of \(Q\) are zero, even on refining the block \(A\).
The full sum for \(Q\) is zero when \(X=W_1-W_2\), and has just the entry from \(E_0 X\), of rank one, when \(X=W_1\).
Hence the first choice gives the asserted positive result and the second gives the claimed rank discrepancy.

<a id="argument"></a>
<a id="parity"></a>
### The common kernel at logarithmic expected degree

Let \(K\) be the sites isolated in all four graphs of mismatches within the four pairs of indicators.
We verify, with failure probability tending to zero and summable over dyadic sizes, that
\[
                |K|\ge n^{1/8}/2,\qquad
                  \ker\Gamma=\mathbb C^K,\qquad
          \text{no first-letter success touches }K.                    \tag{20}
\]
The last assertion concerns the indicators before centering.
The [earlier parity argument](Yin_C_F0740_v1.md#pencil) treated a mean count \(u=o(\log n)\).
Here that mean grows as a power, so we modify the small-support count.

Put \(q'=2p_n(1-p_n)\) and \(u=n^{1/8}\).
The expectation of \(|K|\) is \(n(1-q')^{4(n-1)}\sim u\), with two-site isolation probability \((1-q')^{-4}\) times the square of the one-site probability.
Chebyshev's bound gives the required size with failure \(O(1/u+q')\).
Conditioned on isolation of one site, each incident first-letter indicator has success probability \(p_n^2/(1-q')\), since both indicators in that pair must agree.
The expected count of these incidences is \(O(u n p_n^2)\).
Both error bounds are summable on the dyadic sizes.

Scale the differences to integer entries and reduce modulo two, giving the adjacency matrices of the four independent graphs of edge probability \(q'\).
If the kernel over this field is larger than the coordinate space on \(K\), subtract all isolated coordinates of a witnessing vector.
Its nonempty support \(S\) of size \(s\) then has **every** vertex nonisolated.
For a fixed \(S\) the exterior parity test has probability \(r_s^{4(n-s)}\), where \(r_s=(1+(1-2q')^s)/2\).
For \(s\le n^{1/4}\) this equals \((u/n)^s e^{o(1)}\) uniformly by \(\log r_s=-sq'+O(s^2(q')^2)\).

Count all incidences at vertices of \(S\), using all graphs, and write \(J\) for the total, so internal edges count twice.
For \(t\ge1\) the conditional generating function of one exterior count \(H\), given its even parity, satisfies
\[
       \mathbb E[t^H\mid H\ {\rm even}]
           \le\sum_{j\ge0}\frac{(s q't/(1-q'))^{2j}}{(2j)!}
           \le\exp\left(\frac{s^2(q')^2 t^2}{2(1-q')^2}\right).
\]
Use the probability of zero to bound the normalizing denominator below and \((2j)!\ge 2^j j!\) for the last estimate.
Conditioning on the exterior parities preserves independence of the separate exterior counts and the internal edges.
The internal factors contribute at most \(\exp(2s^2q't^2)\).
Set \(t^2=n/(s(\log n)^2)\).
The product gives \(\mathbb E[t^J\mid\text{exterior parities}]\le e^{C_9 s}\).
Nonisolation on \(S\) requires \(J\ge s\).
After the union over \(S\) the total cost in this range is therefore bounded by
\[
               \sum_{1\le s\le n^{1/4}}
                   \left(\frac{C_{10}u\log n}{\sqrt{ns}}\right)^s
                                   =O(n^{-3/8}\log n).
\]

For \(n^{1/4}<s\le\epsilon/q'\) an exterior count has probability at least \(0.9s q'\) of being one, for sufficiently small fixed \(\epsilon>0\).
Thus the four-graph exterior probability is at most \(\exp(-0.77s\log n)\) eventually since \(4nq'\sim(7/8)\log n\).
This beats \(\binom ns\le(e n^{3/4})^s\).
For \(\epsilon/q'<s\le\eta n\), we have \(r_s\le(1+e^{-2\epsilon})/2\), so an exponentially small bound survives the support count for sufficiently small fixed \(\eta\).
For \(s>\eta n\) fix \(F'\subset S\) of size \(\lfloor s/2\rfloor\) and expose the graph edges except those from \(F'\) to its complement.
The parity equations on the complement have conditional probability at most \((1/2+o(1))^{4n/2}\) since each fresh count has largest parity mass \(r_{|F'|}=1/2+o(1)\).
This beats the count \(2^n\).
The resulting rank off \(K\) transfers to the real matrix by a minor nonzero modulo two, proving (20).

<a id="homogeneous"></a>
### Failure of the same matching with a bounded free inverse

The ordinary site construction already omits every site of \(K\).
Indeed if one were ordinary, take just that site in [the exterior test (4)](Yin_C_F0502_v1.md#ordinary), with the first two input columns its coordinate vector and its negative, and the rest zero.
The left side vanishes since the first difference kills the coordinate vector, while the right side is strictly positive.
The test holds eventually almost surely, and no advance specification of \(K\) is needed.

Now set \(X=W_1\) and let \(E\) insert the coordinates on \(K\).
On (20) a column basis of \(\ker Q^*\) is
\[
                  L=\operatorname{col}(E_0 E,-X E,Y X E,-Z Y X E).
\]
The right kernel is supported on \(E_0 E\) in the first block.
[The common value (12)](Yin_C_F0803_v1.md#isolated) holds for every site off \(K\), with \(v=\sqrt{p_n/(1-p_n)}\).
Thus [the force test for (13)](Yin_C_F0803_v1.md#obstruction) gives \(\mathbf 1^{\mathsf T}t\ne0\) at almost every regular level for the right Gaussian middle probe, by testing a force on the first scalar slot following the block \(A\).
In the matching argument the first two block equations for \(r'\) are now
\[
             A r'_1=0,\qquad X E_0^* r'_1+r'_2=0 ,
\]
since all first axes avoid \(K\).
They imply \(r'_1=E_0 E t'\) and \(r'_2=-X E t'\).
Vanishing at the primary centers again forces \(\mathbf 1^{\mathsf T}t'=0\), whereas matching in the next block requires \(\mathbf 1^{\mathsf T}t'=\xi_0\mathbf 1^{\mathsf T}t\) because every coefficient in \(Y\) is nonzero.
This proves failure of the first matching on every ordinary nonreserved comparison site.
Thus the obstruction persists with a bounded free inverse and identical laws on all the strict upper positions.
The positive result for the other choice of \(X\) uses the same growing kernel dimension and the same arrays.

<a id="shear"></a>
### Spectral convergence despite the matching failure

With \(X=W_1\) and \(Z=0\), the original matching fails under the preceding conditions and the actual spectral conclusion holds almost surely through all sizes.
We verify this by the [change of the smaller border](Yin_C_F0660_v1.md#statement).
In fact the border change works on every finite Hermitian tuple and gives the result for all the signed arrays allowed by that theorem.

Write \(B_A\) for the first five slots of \(B\), followed by \(B_6=W_{15}\), \(B_7=W_{16}\) and \(B_8=W_{17}\).
Take
\[
            N_L=\begin{pmatrix}A&0\\-X E_0^*& I\end{pmatrix},
               \qquad N_R=A,\qquad F_{RL}=0 .
\]
These two outer pencils have boundedly invertible free evaluations.
For each vector \(u\) of a basis of \(\ker A\), put \(a=X E_0^*u\).
Use the basis \((u,a)\) of \(\ker N_L\) and \(u\) of \(\ker N_R^*\).
The corresponding bases of the two embedded kernels in the middle are the columns
\[
                    D_L(u)=\operatorname{col}(0,u,-a,Ya,0),\qquad
                    D_K^*(u)=\operatorname{col}(0,u,0,0,0).
\]
Indeed triangular substitution gives the first one since \(Z=0\), and gives the second one because the last three diagonal slots are identities.
Use \(Z_R=0\) and take the column \(Z_L(u)=\operatorname{col}(a,0,0,0,0)\), supported on the output channel.
The image is independent of the level and has dimension at most \(\dim\ker A\).
Take \(F_R\) to read the five coordinates of the \(A\) block in the middle, so that \(D_K\) is its product on the left by the adjoint basis matrix for \(\ker N_R^*\).
On the whole input space of \(N_L\) use the affine map
\[
 F_L(u,a)=
  \operatorname{col}\big((z-D)a,\ u-B_A a,\ -a-B_6 a,\quad
                       (Y-B_7)a,\ -B_8 a\big).
\]
On each kernel vector it equals \(D_L(u)-M_z Z_L(u)\), and \(D_K Z_L=0\).
Thus the required block identity (1) of the border change holds.
Measurable bases can be chosen by a maximal nonsingular minor with a fixed tie rule and the corresponding kernel equations.

The marked letter sixteen has coefficient one in \(Y\) and in \(B_7\).
It disappears from \(F_L\) and occurs nowhere else outside \(M_z\) in the changed system.
Its physical coefficient has exactly the rank of its coefficient in the single nonconstant numerator.
Hence the signed alternative of the border theorem proves the almost sure conclusion, including the mean probabilities and the centered norm statements.
This does not need (20).
In particular this example shows that the sufficient condition (A) is not necessary.
With \(Z=W_3-W_4\), the fourth denominator group of \(D_L(u)\) includes \(-ZYa\), so the same \(F_L\) and shear do not establish that conclusion.

## Current assessment

[Selected decision](#decision-mean-rank-reviewed)

## Assessment history

### Decision mean-rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:06 |
| status | open |
| reason | The two proposed boundedly invertible free realizations differ in the rank of the common mean. The full matching obstruction and the conclusion for the shorter version need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One rank and two realizations](#statement) | Boundedly invertible free denominators, identical entry laws, the common-mean rank test and its failure. |
| argument | [Simultaneous kernel](#argument) | Isolation, large expected kernel, and the support counts in the parity test. |
| argument | [Why the matching fails](#homogeneous) | Full first equations and the ordinary restriction on the same homogeneous input laws. |
| argument | [A shorter chain](#shear) | Exact border identity at every finite tuple and almost sure spectral conclusion under the cited signed hypotheses. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples in the bounded free case. |
| dependency | [the centered Bernoulli assertion](Yin_C_F0801_v1.md#statement) | Positive limit when both common-mean rank equalities hold. |
| dependency | [the force test for (13)](Yin_C_F0803_v1.md#obstruction) | Original first equations and full force functional at a regular level. |
| dependency | [earlier parity argument](Yin_C_F0740_v1.md#pencil) | Free lower bound in the four-difference pencil, finite kernel, and the earlier parity method. |
| dependency | [the exterior test (4)](Yin_C_F0502_v1.md#ordinary) | Initial ordinary set excluding all common isolated sites. |
| dependency | [The common value (12)](Yin_C_F0803_v1.md#isolated) | Value of the centered first column off the kernel sites. |
| dependency | [change of the smaller border](Yin_C_F0660_v1.md#statement) | Exact border change, rank on the marked direction and signed comparison. |

### Decision mean-rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:19 |
| status | proved |
| reason | The independent review verifies the simultaneous kernel event, the rank difference and failure of the first matching on the same homogeneous arrays. The changed border gives the spectral limit for the shorter chain. The longer chain with one extra rank is outside that conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One rank and two realizations](#statement) | Boundedly invertible free denominators, identical entry laws, the common-mean rank test and its failure. |
| argument | [Simultaneous kernel](#argument) | Isolation, large expected kernel, and the support counts in the parity test. |
| argument | [Why the matching fails](#homogeneous) | Full first equations and the ordinary restriction on the same homogeneous input laws. |
| argument | [A shorter chain](#shear) | Exact border identity at every finite tuple and almost sure spectral conclusion under the cited signed hypotheses. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples in the bounded free case. |
| dependency | [the centered Bernoulli assertion](Yin_C_F0801_v1.md#statement) | Positive limit when both common-mean rank equalities hold. |
| dependency | [the force test for (13)](Yin_C_F0803_v1.md#obstruction) | Original first equations and full force functional at a regular level. |
| dependency | [earlier parity argument](Yin_C_F0740_v1.md#pencil) | Free lower bound in the four-difference pencil, finite kernel, and the earlier parity method. |
| dependency | [the exterior test (4)](Yin_C_F0502_v1.md#ordinary) | Initial ordinary set excluding all common isolated sites. |
| dependency | [The common value (12)](Yin_C_F0803_v1.md#isolated) | Value of the centered first column off the kernel sites. |
| dependency | [change of the smaller border](Yin_C_F0660_v1.md#statement) | Exact border change, rank on the marked direction and signed comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0808_v1.md#finding) | Independent review of the one-rank example, the parity count and the shorter border. |
