---
author: Yin
---

# A rare edge cancels a prescribed diagonal logarithm on a vanishing fraction of sites

<a id="statement"></a>
## Which linear forms admit a universal diagonal offset?

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc) on the active colors.
For fixed complex \(c_j\) of squared moduli summing to one put
\[
 \begin{split}
       X&=\sum_j c_j W_j,\qquad x=\sum_j c_j s_j,\qquad
       d_n=\frac1n\sum_i\log^+|X_{ii}|,\\
       U_n(z)&=\frac1n\log|\det(X-zI)|,\qquad U(z)=\tau\log|x-z|
 \end{split}
\]
with free standard semicirculars.
Use simultaneous planar convergence in \(L^p_{\rm loc}(\mathbb C)\) for all \(1\le p<\infty\).

The following are equivalent.

* For every such array and coupling, \(U_n-d_n\longrightarrow U\) almost surely.
* The coefficients lie in a real line through zero.

For any coefficients outside this class and any fixed \(\ell>0\), there are arrays with centered diagonals, with nonzero diagonals permitted on only \(O(n/\log n)\) sites, for which \(d_n\to\ell\) almost surely under every coupling.
Even the diagonal logarithms truncated at \(\log n\) give the same limit.
Under every coupling the empirical eigenvalue probabilities tend weakly almost surely to the Brown probability of \(x\).
On each fixed disk the error in \(U_n\to U+\ell\) tends to zero in every positive finite moment of every indicated norm.
Yet for independent sizes, almost surely the subsequential limits of \(U_n\) are exactly \(U\) and \(U+\ell\).
In that coupling no offset given by the size, the laws and the current input diagonals alone can give almost-sure convergence to \(U\).
Another coupling with the same size laws gives \(U_n\to U+\ell\) almost surely.

In particular the [almost-sure result for arbitrary coefficient directions](Yin_C_F0446_v1.md#statement) allowing arbitrarily large diagonal entries on \(o(n/\log n)\) sites with zeros elsewhere cannot generally be extended to \(O(n/\log n)\) sites with the same offset formula.
This addresses [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The example leaves the universal probability version of the offset formula and the almost-sure weak limit alone undecided.

<a id="proof"></a>
## The line case

Rotation makes \(X\) Hermitian and rotates the Brown and empirical measures correspondingly by the potential identity.
There is [almost-sure weak convergence for a real linear form](Yin_C_F0397_v1.md#exact).
The [positive singular logarithm comparison](Yin_C_F0398_v2.md#proof), formula (9), applies under the almost-sure truncated square negligibility of the combined diagonal.
The latter follows by concentration of the bounded independent truncated squares in each color and the fixed coefficient bound.
Since the matrix is normal, the normalized positive singular log at zero equals the empirical mean of \(\log^+|\lambda|\).
Formula (9) gives its convergence after subtracting \(d_n\) to the corresponding free mean.
Indeed although (9) is stated in disk norm, both shifted positive log functions after this adjustment are 1-Lipschitz in \(z\).
They integrate \(\log^+|\lambda-z|\) against probabilities, up to the constant.
Thus the convergence holds at zero as well, by averaging over arbitrarily small disks.
The [centered kernel argument](Yin_C_F0393_v1.md#kernel) gives the desired convergence.

<a id="polynomial"></a>
## Choosing the leaf diagonals

The construction comes from the strategy agent's proposal for Yin to amplify a star by one additional edge.
It uses independent centered edges in the place of the correlated perturbation in the [cyclic shift example](../ledger/Yin_L_F0080_v3.md#shift).
Suppose the coefficients are noncollinear.
Reorder and rotate so \(c_1>0,\ \Im c_2\ne0\).
Each prescribed complex diagonal is the sum of \(c_1,c_2\) times two real numbers of moduli bounded by a fixed constant times the prescribed modulus.

For all sufficiently large \(n\) put
\[
  R=n^{1/12},\quad k=3\left\lfloor\frac{\ell n}{3\log R}\right\rfloor,\quad
  m=\left\lfloor\frac{n}{(\log n)^2}\right\rfloor,\quad
  a=c_1^2/n,\qquad L=R^3/(ak).
\]
Thus \(L\asymp n^{1/4}\log n,\ k\log R/n\to\ell\) and \(k+m+1=o(n)\).
Set \(q_{-2}=q_{-1}=0,\ q_0=1\) and
\[
 q_{j+1}=\frac{q_{j-2}+a j q_j}{aL(j+1)}\quad(0\le j<k),\qquad
                P(z)=\sum_{j=0}^k i^j q_j z^j,\quad i=\sqrt{-1}.
\]
All \(q_j\) are nonnegative, \(q_1=q_2=0\), \(q_3=1/(3aL)\).
Taking the coefficient at degree \(j<k\) gives
\[
                   z^2P(z)-a(z+iL)P'(z)\in z^k\mathbb C[z].           \tag{1}
\]

For \(b_j=R^j q_j\),
\[
       \frac{k}{j+1} b_{j-2}\ \le\ b_{j+1}\
              \le\frac{k}{j+1}(b_{j-2}+b_j)
\]
since \(a j/R^2\le1\) eventually.
Retaining the first summand every third step gives \(b_k\ge1\).
Induction gives \(b_j\le (2k)^j/j!\) for \(0\le j\le k\), because this majorant increases on that range.
Thus \(R^{-k}\le q_k\le R^{-k}e^{2k}\).
Every root has modulus at most \(4L\) for large \(n\).
Indeed \(q_j\le 2Lq_{j+1}\) for \(3\le j<k\), and at \(|z|\ge4L\) the leading term exceeds the sum of the moduli of all terms of degrees 3 through \(k-1\) by at least \(q_3|z|^3>1\).

Write the \(k\) roots with multiplicities as \(D_1,\ldots,D_k\).
They satisfy
\[
                        \sum_{h=1}^k\log^+|D_h|=k\log R+O(k).           \tag{2}
\]
In fact the product of their moduli is \(1/q_k\), giving the lower bound.
For the upper bound the circle average of \(\log|P|\) equals \(\log q_k+\sum_h\log^+|D_h|\).
This follows by factoring and averaging the power series for the log inside the unit circle, factoring out the larger modulus.
At equality of moduli take the radial limit, dominated near angle zero by a constant plus \(|\log|\theta||\) using \(|1-r e^{i\theta}|^2=(1-r)^2+4r\sin^2(\theta/2)\) for \(r\ge1/2\).
The average is at most \(\log\sum_{j=0}^k q_j\le2k+\log(k+1)\), proving (2).

<a id="laws"></a>
## Independent entries of the star and the ordinary block

Use \(k\) leaf sites with prescribed combined diagonals \(D_h\), one central site with diagonal \(iL\), and \(m\) further sites with diagonal \(-iL\).
Give the other \(N=n-k-m-1\) sites diagonal zero.
For each of the prescribed real normalized diagonal components \(t\), independently use \(t\) with probability \(1-n^{-6}\) and \(-(n^6-1)t\) otherwise.
The means vanish.
Use zero on inactive diagonals.
On the strict upper triangle use the following independent laws for the already normalized entries of each \(W_j\), always with equally likely signs conditional on being nonzero.

* Within the \(N\) ordinary sites use \(\pm 1/\sqrt n\) in every color.
* In color one between the center and each leaf use \(\pm 1/\sqrt n\).
  Between the center and each of the \(m\) further sites use \(\pm L/c_1\) with total probability \(a/L^2\), and zero otherwise.
* In all remaining positions and colors use \(\pm n^2\) with total probability \(n^{-5}\), and zero otherwise.

Reflect to get Hermitian matrices.
All required second moments are \(1/n\).
In each color at most \(o(n^2)\) positions touch the exceptional sites, so (L-off) holds by this second moment and the ordinary bound.
The support of the diagonal gives (D-trunc).
Use ordinary signs and zero diagonals at any finitely many unused sizes.

The probability that some diagonal differs from the prescription or any entry of the third type is nonzero is \(O(n^{-3})\).
Outside this event the ordinary block splits off exactly.
The combined diagonal moduli are at most \(4L<n\), so (2) and \((m+1)\log L=o(n)\) prove both almost-sure diagonal assertions by summability.
Let \(J\) count the nonzero connections from the center to the \(m\) further sites in color one.
Its binomial mean is
\[
                    \lambda_n=ma/L^2\asymp n^{-1/2}(\log n)^{-4}.
\]
Then \(\mathbb P(J=1)\sim\lambda_n\) and \(\mathbb P(J\ge2)\le\lambda_n^2/2\).
The former probabilities have divergent sum and the latter are summable.

<a id="cancellation"></a>
## Two characteristic polynomials

Work on the event of the prescribed diagonals and vanishing third-type entries.
The isolated further sites contribute at most \(m\log L=o(n)\) to the total positive eigenvalue logarithm.
If \(J=0\), the center and leaves have characteristic polynomial
\[
             \frac{(z-iL)P(z)-aP'(z)}{i^k q_k}.
\]
Indeed eliminate the leaves, whose contribution to the scalar complement is \(a\sum_h(z-D_h)^{-1}=aP'/P\).
The constant numerator coefficient is \(-iL\).
The log of the product of the eigenvalue moduli is therefore \(\log L-\log q_k\), providing a lower bound for the positive log sum.
For the upper bound use the same circle average as in (2) and bound the numerator there by \((1+L+ak)\sum_j q_j\).
Hence the positive log sum is \(k\log R+o(n)\).

If \(J=1\), include the single connected further site in this block.
Eliminating the leaves gives characteristic polynomial
\[
          \frac{((z-iL)(z+iL)-L^2)P(z)-a(z+iL)P'(z)}{i^k q_k}.
\]
Both identities extend across the leaf values by polynomial equality.
By (1) at least \(k\) eigenvalues are zero.
The block has norm at most \(4L+\sqrt{ak}+L\), by the norms of the diagonal, the real symmetric leaf star and the one additional edge.
Thus the remaining at most two eigenvalues contribute only \(O(\log n)\) to the positive log sum.

For fixed \(p\) and a fixed disk, the centered kernel bound gives a uniform \(L^p\) norm bound per root after subtracting its positive log.
As the exceptional block has size \(o(n)\), its normalized contribution to \(U_n\) therefore differs by \(o(1)\) in this norm from \(\ell\mathbf1_{\{J=0\}}\) whenever the prescriptions hold and \(J\le1\).

<a id="limits"></a>
## The two couplings and the moment limits

The ordinary block multiplied by \(\sqrt{n/N}\) uses standard normalized signs and zero diagonals at size \(N\).
The almost-sure linear result gives weak Brown convergence and convergence of all the ordinary local potential norms on these blocks in every coupling.
For the repeated dimensions, split \(n\) by residues modulo ten.
On each class \(N\) increases strictly eventually, since the derivatives of the unfloored functions for \(k\) and \(m\) tend to zero and the two rounding errors together are at most four.
Fill the missing dimensions by independent sign matrices to apply the result.
The [moment transfer for polynomials](Yin_C_F0393_v1.md#statement) gives convergence of every positive finite moment of each fixed disk norm error on these blocks.
Scaling back by \(b=\sqrt{N/n}\to1\) and weighting by \(N/n\) preserves the limits.
Indeed for potentials use \((N/n)(\log b+U_{\rm block}(z/b))\), with the norm error controlled on a larger disk by change of variables and the limit continuous under dilation in local \(L^p\) by approximation by continuous functions.
For measures use tightness and uniform continuity on compact sets.

The exceptional block has vanishing weight, and the third-type and diagonal errors occur only finitely often almost surely.
This proves the weak assertion.
In each local norm, almost surely under any coupling,
\[
                    U_n-U-\ell\mathbf1_{\{J=0\}}\longrightarrow0.       \tag{3}
\]
Indeed \(J\ge2\) occurs only finitely often as well.
The same error tends to zero in every indicated moment.
On the events just discarded the full potential and ordinary contribution have norms \(O(1+\log n)\) by the centered kernel and deterministic polynomial bounds on all entries, while the probabilities are \(O(n^{-3}+\lambda_n^2)\).
On the other events use the uniform exceptional block estimates and the ordinary moment result.
Since \(\mathbb P(J>0)\to0\), this proves the stated moment assertion with the constant \(\ell\).

For independent sizes the second Borel–Cantelli lemma gives \(J=0\) and \(J=1\) each infinitely often almost surely, proving the two-limit assertion by (3).
Any offset determined by the current diagonals and laws is eventually the deterministic sequence obtained on the prescribed diagonals almost surely.
If it yielded almost-sure convergence to \(U\), that sequence would have to tend to \(\ell\) by the in-probability limit, which contradicts (3) at \(J=1\).

For the other coupling use the same uniform variable in \((0,1)\) for all the binomial quantiles, putting zero first.
Given the count choose the connected sites uniformly among subsets of this size and give them independent fair signs.
Every within-size law is preserved by taking the remaining variables independently of these choices.
Now \(J=0\) eventually almost surely, which gives the other conclusion.
Rotating the coefficient tuple back merely rotates the potential variable and the measures.

## Current assessment

[Selected decision](#decision-star-reviewed)

## Assessment history

### Decision star-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:59 |
| status | open |
| reason | An independent extra edge can force a high-order zero of a small characteristic polynomial. A normal linear combination recovers the offset by positive singular logs. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Universal diagonal recovery](#statement) | All coefficient tuples and the two couplings for every noncollinear one. |
| argument | [Line case and construction](#proof) | Full argument including the implication from normality. |
| support | [Choice of roots](#polynomial) | Recursion, disk bound and total positive log. |
| support | [Independent centered entries](#laws) | Variances, truncations and the binomial occurrence scale. |
| support | [Effect of an additional edge](#cancellation) | Collapse at zero versus the unmodified logarithm. |
| support | [Mean and sample behavior](#limits) | Ordinary blocks, repeated dimensions, coupled size laws and obstruction for offsets using only the diagonals. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular model with unrestricted centered diagonal magnitudes. |
| dependency | [Almost-sure result for arbitrary coefficient directions](Yin_C_F0446_v1.md#statement) | Ordinary block with zero diagonal and the comparison of permitted support sizes. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Combined diagonal and cross-dimension dependence. |
| dependency | [Almost-sure weak convergence for a real linear form](Yin_C_F0397_v1.md#exact) | Almost-sure weak convergence under the real linear form hypotheses. |
| dependency | [Positive singular logarithm comparison](Yin_C_F0398_v2.md#proof) | Formula (9) under truncated square negligibility alone. |
| dependency | [Centered kernel argument](Yin_C_F0393_v1.md#kernel) | Centered potential kernel, uniform bounds and weak transfer. |
| dependency | [Cyclic shift example](../ledger/Yin_L_F0080_v3.md#shift) | Motivation from a deterministic obstruction without the entry independence. |
| dependency | [Moment transfer for polynomials](Yin_C_F0393_v1.md#statement) | All positive finite moments of disk norm errors for the ordinary bounded sign model. |

### Decision star-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:06 |
| status | proved |
| reason | The independent review confirms the polynomial cancellation and both couplings. The example preserves weak convergence and refutes universal almost-sure recovery from the current diagonals for every noncollinear tuple. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Universal diagonal recovery](#statement) | All coefficient tuples and the two couplings for every noncollinear one. |
| argument | [Line case and construction](#proof) | Full argument including the implication from normality. |
| support | [Choice of roots](#polynomial) | Recursion, disk bound and total positive log. |
| support | [Independent centered entries](#laws) | Variances, truncations and the binomial occurrence scale. |
| support | [Effect of an additional edge](#cancellation) | Collapse at zero versus the unmodified logarithm. |
| support | [Mean and sample behavior](#limits) | Ordinary blocks, repeated dimensions, coupled size laws and obstruction for offsets using only the diagonals. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular model with unrestricted centered diagonal magnitudes. |
| dependency | [Almost-sure result for arbitrary coefficient directions](Yin_C_F0446_v1.md#statement) | Ordinary block with zero diagonal and the comparison of permitted support sizes. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Combined diagonal and cross-dimension dependence. |
| dependency | [Almost-sure weak convergence for a real linear form](Yin_C_F0397_v1.md#exact) | Almost-sure weak convergence under the real linear form hypotheses. |
| dependency | [Positive singular logarithm comparison](Yin_C_F0398_v2.md#proof) | Formula (9) under truncated square negligibility alone. |
| dependency | [Centered kernel argument](Yin_C_F0393_v1.md#kernel) | Centered potential kernel, uniform bounds and weak transfer. |
| dependency | [Cyclic shift example](../ledger/Yin_L_F0080_v3.md#shift) | Motivation from a deterministic obstruction without the entry independence. |
| dependency | [Moment transfer for polynomials](Yin_C_F0393_v1.md#statement) | All positive finite moments of disk norm errors for the ordinary bounded sign model. |
| review | [Independent review](../audits/reviews/Yin_R_F0451_v1.md#finding) | The coefficient classification, counts, all entry hypotheses, diagonal and spectral logarithms, probability and moment estimates, and limits under the two couplings. |
