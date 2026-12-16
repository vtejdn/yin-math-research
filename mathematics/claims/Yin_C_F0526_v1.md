---
author: Yin
---

# Almost-sure Brown convergence with discrete noise in a rank-one coefficient

<a id="statement"></a>
## Testing one input in each moving strict block

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc), with any coupling across sizes.
For color \(d\), write \(X=W_d^\circ\) for the matrix with the diagonal removed and define the deterministic number
\[
      e_{d,n}=\min_{|p_i|=1}\frac1n\mathbb E
       \|X^{\mathsf T}P+P X\|_{\rm HS}^2,\qquad P=\operatorname{diag}(p_i) .
\]
Take the [affine realization with injective free denominator](Yin_C_F0418_v6.md#statement)
\[
         R=D-CQ^{-1}B,\qquad L_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix}
\]
with its specified domain and free affiliated interpretation.
Allow an absent denominator.
Write \(P_n(z)=\det L_z(W)\), \(\mu=\mu_{R(s)}^{\rm Br}\).
Use [a strict algebraic flag](Yin_C_F0418_v6.md#generic) for \(L_z\).
In each noisy diagonal block \(I_n\otimes A_0+\sum_i W_i\otimes A_i\) require at least one of the following.

* There is a rank-one coefficient with uniformly positive energy, in the sense
\[
                  \liminf_n \max_{d:\,\operatorname{rank}A_d=1}
                                       e_{d,n}>0 .                     \tag{1}
\]
  An empty maximum counts as zero.
  The rank is over the given field.
* The tuple is equivalent by fixed invertible channel changes over the field on the two sides to one independent of the parameter.
* One active color meets the [sparse direction condition](Yin_C_F0515_v1.md#statement) with \(a_n=o(n)\), as in the [sparse determinant result](Yin_C_F0516_v1.md#statement).

Almost surely, along all sizes with \(P_n\) a nonzero polynomial, its root probability in degree \(mn\), counting missing roots at infinity, converges weakly on the sphere to \(\mu\).
On all sizes with \(Q(W)\) invertible, the empirical eigenvalue probability of \(R(W)\) converges weakly on the plane to \(\mu\).
These assertions allow rare success events.
For matrix polynomials with an everywhere exact realization meeting the tests, convergence holds through all sizes, also weakly for the mean probabilities.

The same limits hold through all sufficiently large sizes for either of the following evaluations.

1. Take \(W(t_n)=(W+t_n G)/\sqrt{1+t_n^2}\) for **any** deterministic \(t_n>0\), with independent normalized GUE input \(G\) at each size.
   These evaluations are eventually exact almost surely.
2. Take the [first nonzero homogeneous numerator Taylor form](Yin_C_F0418_v5.md#projective) at \(t=0\) in the input noise parameter, using its projective probability or the conditional mean of that probability given the size-\(n\) input.

For projective limits, any mass at infinity tends to zero and may be moved to zero to give planar weak convergence.
All the almost-sure weak limits include convergence of the centered potentials
\[
           V_\nu(z)=\int_{\mathbb C}
                           (\log|z-y|-\log^+|y|)\,d\nu(y)
\]
in every finite local \(L^v\), \(1\le v<\infty\), almost surely and in every finite positive moment of the disk norm errors, set to zero off the indicated events.
Ordinary potential convergence in any such mode is equivalent to convergence of the scalar positive log moments in that mode.
No such scalar bound is assumed under (D-trunc).

For the original exact or projective sizes alone, one can also use a noisy block of least active rank one satisfying the [projected skew hypothesis (1)](Yin_C_F0511_v1.md#statement) along those sizes.
With this option the assertions apply pathwise on the subsequences meeting the condition and the moment assertion requires the indicated events to be measurable with the path condition almost surely on those sizes.
No persistence of skew symmetry under input noise is required or asserted.

<a id="strict"></a>
## Removing the last projected logarithm

Here is the strict block result used for (1).
For a strictly expanding tuple with (1), almost surely on the sizes where the block \(M\) is invertible over the field, for real numbers \(c_n\) one has
\[
           \frac1n\log|\det M|-c_n\longrightarrow
                 q\,l(M(s))                                           \tag{2}
\]
in all the stated local norms using the maximum absolute error over the sheets.
Here \(q\) is the channel size, \(l\) the free log determinant with normalized channel trace, and the same \(c_n\) works across all levels and sheets.
It suffices to prove this on the sizes with \(e_{d,n}\ge\zeta\) for one fixed rank-one color and fixed \(0<\zeta<1/10\).
Indeed take a common sufficiently small \(\zeta\) for (1) and use finitely many colors.
Normalize that coefficient to \(e_1 e_1^{\mathsf T}\) by invertible left and right changes over the field.
The finite and free sides acquire the same log determinant of the basis factors per site by the [block identities](Yin_C_F0510_v1.md#comparison), or multiplicativity with the constant channel factors at each regular evaluation.
We keep the letter \(M\) for the normalized pencil.

Use [the strict comparison](Yin_C_F0509_v1.md#statement) with the ordinary sites \(O\), omitted sites \(T\) and cutoff \(p=1\).
Use its [auxiliary principal change](Yin_C_F0509_v1.md#ordinary) and write \(L\) for the resulting ordinary Schur complement.
Then almost surely eventually on sizes in use \(L\) exists and is invertible over the field and, outside a shrinking base area on bounded disks,
\[
                    \|L^{-1}-(M^{-1})_{O,O}\|\le1
\]
on every sheet.
We first show that level-independent ordinary spaces \(V,\widetilde V\) of total dimension \(o(n)\) can be chosen with
\[
    n^{-1}\log^+\|(1-\pi_V)L^{-1}(1-\pi_{\widetilde V})^{\mathsf T}\|
                                      \longrightarrow0                 \tag{3}
\]
in area measure on each bounded disk using all sheets.

Fix \(a>0,\ \tau=a/20\) and use the spaces of the [full projection estimates](Yin_C_F0524_v1.md#statement) and the [isolated first loss](Yin_C_F0525_v1.md#statement), in each orientation taking their sum.
At this stage allow an arbitrarily small fixed positive dimension fraction for both together.
Work on any compact region off their finite exceptional sets.
Write \(P=1-\pi_V,\ \widetilde P=1-\pi_{\widetilde V}\), and use \(\ell_j=\log^-s_j(L)\) with singular values in increasing order.
If \(\ell_1<2\ell_2+2an\), (3) of the full projection estimates gives
\[
          n^{-1}\log^+\|P L^{-1}\widetilde P^{\mathsf T}\|
                                                   \le 2a+o(1)
\]
outside a set of base area tending to zero.
Enlargement of the spaces can only decrease this norm.
Otherwise, as the deterministic energy excludes the phase alternative, (1) of the isolated estimate puts the leading term of this projected inverse at norm at most \(e^{2\tau n}\).
For \(2\le j\le h=\lceil400q^2\log n\rceil\), (2) of the full projection estimates bounds the projected singular term by \(e^{n/(\log n)^2}\) using just one side.
The remaining projected inverse tail has norm at most \(e^{O((\log n)^2)}\) by the [ordinary tail](Yin_C_F0502_v1.md#statement).
Thus the same \(2a+o(1)\) bound holds in both cases.

Take stages \(j\) with \(a=1/j\) and total dimension fraction \(1/j\).
At each stage use the closed disk of radius \(j\) with small open neighborhoods of the finite exclusions removed of total area less than \(1/j\).
Use regular compact chart coverings there, budgeting all required dimensions within that fraction.
On the intersection of these countably many almost-sure events, take stages increasing sufficiently slowly along the path that the norm bound divided in logarithmic scale by \(n\) is at most \(3/j\) off an additional area at most \(1/j\).
This proves (3).
It holds for \((M^{-1})_{O,O}\) as well, since adding one to a nonnegative norm increases its positive log by at most \(\log 2\).

In full coordinates take \(X\) containing the omitted axes and \(V\), and \(Y\) containing the omitted axes and \(\overline{\widetilde V}\).
Include the first additional space of the strict comparison in \(X\), with no other enlargements.
These level-independent spaces have total dimension \(o(n)\).
Its compressed inverse \(C=\pi_{X^\perp} M^{-1}|_{Y^\perp}\) then has
\(J_1(C)/n=n^{-1}\log^+\|C\|\to0\) in the same area measure by (3).
The conjugation accounts for the transpose projection on the right.
By the [centered exponential estimates (2)](Yin_C_F0506_v1.md#statement) with the constant projection and inclusion at this size and the [convergence criterion](Yin_C_F0506_v1.md#limit), convergence holds in every stated local norm.
The strict comparison with its scalar replacement of the prescribed minor logarithm gives (2).
This argument supplies no bound on \(c_n\) itself.

<a id="assembly"></a>
## Combining blocks and passing to input noises

For an equivalent constant tuple the difference in (2) before centering is independent of the level and sheet, by cancellation of the same two basis changes.
In the sparse case use (3) of the sparse determinant result, and in the optional skew case use (3) of the projected skew result.
For \(P_n\ne0\) all the blocks are invertible over the field.
Using the block identities gives real scalars \(\alpha_n\) with
\[
                     \frac1n\log|P_n|-m U_\mu-\alpha_n\to0
\]
in all the indicated norms, where \(U_\mu\) denotes the ordinary logarithmic potential.
The fixed free denominator log is finite and contributes only a scalar.
The [root comparison](Yin_C_F0517_v1.md#proof) now applies verbatim.
Factoring the nonzero polynomial uses its actual leading coefficient even when the degree drops.
The distributional Laplacian eliminates the remaining constants, so the finite parts of the root probabilities converge vaguely to a probability of total mass one.
This implies weak convergence on the sphere, or on the plane for exact evaluations where the finite Schur identity gives the eigenvalue probability.
For matrix polynomials exact at all sizes, bounded convergence yields the weak limit of the means.

For the normalized noisy input the energy at any fixed phase vector is the old energy plus \(t_n^2\) times the GUE energy, all divided by \(1+t_n^2\), by independence and centering.
The latter energy is \(2(n-1)/n\) for every phase vector since every strict-upper entry has zero second complex moment.
Thus (1) persists.
The [noise and Taylor argument](Yin_C_F0517_v1.md#perturbations) gives preservation of the sparse test and both array hypotheses, eventual exactness, the summably close Taylor approximation and the conditional mean conclusion.
Indeed the new exact limit holds for every deterministic positive noise sequence, hence also for the one chosen there to approximate the Taylor probability.
Use [the centered potential argument](Yin_C_F0517_v1.md#modes) for all stated modes, including the scalar criterion and the event convention.

<a id="examples"></a>
## Real, complex and sparse inputs

For a real symmetric strict upper in a color,
\[
   E_n(p)=\frac1{n^2}\sum_{i\ne j}|p_i+p_j|^2
                  =2-\frac4n+2\left|\frac1n\sum_i p_i\right|^2
\]
is its energy before minimization.
In particular every real symmetric color works, even with nonidentical discrete laws.
For general strict uppers write \(m_{il}=n\mathbb E W_{d,il}^2\) for \(i\ne l\).
The contribution of a single ordered pair is at least \(2(1-|m_{il}|)/n^2\) by expanding the squared modulus.
Thus a positive fraction with \(|m_{il}|\le1-c\) for some fixed \(c>0\) suffices, including mixtures of real and imaginary axes of uniform variance fractions.
Pure imaginary off-diagonal entries instead give \(e_{d,n}=0\) by taking all phases equal.

For example, at each strict upper independently take zero with probability \(1-\lambda_n/n\) and either sign of \(1/\sqrt{\lambda_n}\) with probability \(\lambda_n/(2n)\) each, for \(\lambda_n\to\infty,\ \lambda_n\le n\).
The second absolute moment is \(1/n\) and each fixed Lindeberg cutoff eventually sees no entries above it.
There is no lower growth requirement beyond divergence in this example.
Diagonals still use (D-trunc).
This proves a case of [the triangular array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) without a continuous component.
There is no conclusion here for a general moving block with only higher-rank coefficients or for all nearly skew inputs.

## Current assessment

[Selected decision](#decision-atomic-reviewed)

## Assessment history

### Decision atomic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:40 |
| status | open |
| reason | Positive minimum energy excludes the isolated first alternative. The two projections then eliminate the last logarithm in every finite disk norm. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown convergence](#statement) | Exact and projective events, noisy inputs, Taylor form, centered norms and block options. |
| argument | [Strict limit](#strict) | Proof starting with normalization, compression and scalar centering in every disk norm. |
| support | [Full pencil](#assembly) | Determinant identities, distributional Laplacian, regularizations and moments. |
| support | [Energy](#examples) | Real symmetric inputs, second complex moments, skew obstruction and sparse example. |
| support | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Law and normalization. |
| dependency | [Affine realization with injective free denominator](Yin_C_F0418_v6.md#statement) | Exact domain, affiliated model and projective events. |
| dependency | [A strict algebraic flag](Yin_C_F0418_v6.md#generic) | Algebraic diagonal blocks. |
| dependency | [Sparse direction condition](Yin_C_F0515_v1.md#statement) | Optional sparse hypothesis. |
| dependency | [Sparse determinant result](Yin_C_F0516_v1.md#statement) | Sparse block limit up to a scalar. |
| dependency | [First nonzero homogeneous numerator Taylor form](Yin_C_F0418_v5.md#projective) | Homogeneous Taylor probability. |
| dependency | [Projected skew hypothesis (1)](Yin_C_F0511_v1.md#statement) | Optional pathwise skew alternative. |
| dependency | [Block identities](Yin_C_F0510_v1.md#comparison) | Free and finite determinant identities with basis changes. |
| dependency | [The strict comparison](Yin_C_F0509_v1.md#statement) | Projected correction and comparison at one index. |
| dependency | [Auxiliary principal change](Yin_C_F0509_v1.md#ordinary) | Transfer of the changed Schur complement through a singular principal block. |
| dependency | [Full projection estimates](Yin_C_F0524_v1.md#statement) | Recovery of the singular subspaces and compression. |
| dependency | [Isolated first loss](Yin_C_F0525_v1.md#statement) | Half-exponent recovery when the energy excludes phase alignment. |
| dependency | [Ordinary tail](Yin_C_F0502_v1.md#statement) | Ordinary inverse tail. |
| dependency | [Centered exponential estimates (2)](Yin_C_F0506_v1.md#statement) | Centered exponential estimates for a constant projection of the inverse. |
| dependency | [Convergence criterion](Yin_C_F0506_v1.md#limit) | Norm convergence for the last projected loss. |
| dependency | [Root comparison](Yin_C_F0517_v1.md#proof) | Passage to the projective roots and exact laws. |
| dependency | [Noise and Taylor argument](Yin_C_F0517_v1.md#perturbations) | Sparse hypothesis after input noise and Taylor comparison. |
| dependency | [The centered potential argument](Yin_C_F0517_v1.md#modes) | Centered kernel, moments and scalar criterion. |
| support | [The triangular array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Range of the result. |

### Decision atomic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:46 |
| status | proved |
| reason | Positive minimum energy excludes the phase branch (2) of the isolated estimate and yields its two distance bounds (1). Together with the full projection estimate these give the strict limit up to a scalar. The inspection confirms the assembly and the separate scopes for deterministic noise sequences and skew subsequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Brown convergence](#statement) | Exact and projective events, noisy inputs, Taylor form, centered norms and block options. |
| argument | [Strict limit](#strict) | Proof starting with normalization, compression and scalar centering in every disk norm. |
| support | [Full pencil](#assembly) | Determinant identities, distributional Laplacian, regularizations and moments. |
| support | [Energy](#examples) | Real symmetric inputs, second complex moments, skew obstruction and sparse example. |
| support | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Law and normalization. |
| dependency | [Affine realization with injective free denominator](Yin_C_F0418_v6.md#statement) | Exact domain, affiliated model and projective events. |
| dependency | [A strict algebraic flag](Yin_C_F0418_v6.md#generic) | Algebraic diagonal blocks. |
| dependency | [Sparse direction condition](Yin_C_F0515_v1.md#statement) | Optional sparse hypothesis. |
| dependency | [Sparse determinant result](Yin_C_F0516_v1.md#statement) | Sparse block limit up to a scalar. |
| dependency | [First nonzero homogeneous numerator Taylor form](Yin_C_F0418_v5.md#projective) | Homogeneous Taylor probability. |
| dependency | [Projected skew hypothesis (1)](Yin_C_F0511_v1.md#statement) | Optional pathwise skew alternative. |
| dependency | [Block identities](Yin_C_F0510_v1.md#comparison) | Free and finite determinant identities with basis changes. |
| dependency | [The strict comparison](Yin_C_F0509_v1.md#statement) | Projected correction and comparison at one index. |
| dependency | [Auxiliary principal change](Yin_C_F0509_v1.md#ordinary) | Transfer of the changed Schur complement through a singular principal block. |
| dependency | [Full projection estimates](Yin_C_F0524_v1.md#statement) | Recovery of the singular subspaces and compression. |
| dependency | [Isolated first loss](Yin_C_F0525_v1.md#statement) | Half-exponent recovery when the energy excludes phase alignment. |
| dependency | [Ordinary tail](Yin_C_F0502_v1.md#statement) | Ordinary inverse tail. |
| dependency | [Centered exponential estimates (2)](Yin_C_F0506_v1.md#statement) | Centered exponential estimates for a constant projection of the inverse. |
| dependency | [Convergence criterion](Yin_C_F0506_v1.md#limit) | Norm convergence for the last projected loss. |
| dependency | [Root comparison](Yin_C_F0517_v1.md#proof) | Passage to the projective roots and exact laws. |
| dependency | [Noise and Taylor argument](Yin_C_F0517_v1.md#perturbations) | Sparse hypothesis after input noise and Taylor comparison. |
| dependency | [The centered potential argument](Yin_C_F0517_v1.md#modes) | Centered kernel, moments and scalar criterion. |
| support | [The triangular array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Range of the result. |
| review | [Independent review](../audits/reviews/Yin_R_F0530_v1.md#finding) | Strict limit and all asserted realizations, regularizations, centered potential modes, energy examples and scope of skew option. |
