---
author: Yin
---

# Losses at a point from exceptional columns, sparse components and a skew kernel

<a id="statement"></a>
## Three scales for planar perturbations

Use one color in the [independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model).
Write \(\sigma\) for the standard semicircle probability,
\(u(z)=\int\log|x-z|\,d\sigma(x)\), and
\(U_n(z)=n^{-1}\log|\det(W^{(n)}-zI)|\).
In particular \(u(0)=-1/2\).
All examples have zero diagonal and centered independent upper entries of variance \(1/n\), satisfy (L-off), and obey the [planar perturbation condition](Yin_C_F0400_v1.md#statement) on **every** edge.
The absolute constant \(K\) below is any sufficiently large fixed number.
Set \(\epsilon_n=e^{-a_n}\) with \(a_n\ge K\log n\), and use \(\delta_n=n^{-11}\epsilon_n\) in that condition.
All pathwise conclusions hold almost surely under any coupling of sizes.

1. Given \(r_n=o(n)\) integers with \(r_n=0\) or \(r_n\ge2\), there are arrays for which
\[
                     U_n(0)=u(0)-r_n a_n/n+o(1).                       \tag{1}
\]
They have the [truncated column variance bound](Yin_C_F0399_v2.md#statement) with \(d_n=n/16\) off \(r_n\) columns and satisfy the [separated copies condition](Yin_C_F0399_v2.md#few).
Thus the product \(r_n a_n/n\to0\) is exactly the requirement for the ordinary limit in this class.
Even when \(a_n=o(n)\), an \(o(n)\) exceptional set alone cannot guarantee it.
The upper limit equals the free value exactly when \(\liminf r_n a_n/n=0\).

2. There are arrays with \(d_n=n/16\), no exceptional columns and separated copies such that
\[
                   U_n(0)=u(0)-\mathbf1_{\{n\ {\rm odd}\}}a_n/n+o(1).   \tag{2}
\]
Thus the scale \(o(n)\) for the logarithmic width cannot in general be increased even on dense arrays.
The symmetry is broken on every upper edge and the finite matrices are almost surely invertible for \(n\ge2\).

3. For \(a_n=K\log n\), there are arrays with identically distributed strict uppers within size, bounded by a deterministic sequence tending to zero, with separated copies and no exceptional columns, for which the following hold.
   * For any \(D_n\to\infty\) with \(D_n=O(\log\log n)\) the first construction has \(d_n=D_n/9\) and
\[
              U_n(0)\le u(0)-(K-1)(1-o(1)) e^{-D_n}\log n+o(1).          \tag{3}
\]
   In particular the ordinary limit fails for \(D_n\le\log\log n+O(1)\), and \(U_n(0)\to-\infty\) if \(\log\log n-D_n\to\infty\).
   Together with the singular estimates below this gives the order \(\log\log n\) of the sufficient lower bound for \(d_n\) in this setting, up to constants.
   * In a second construction \(U_n(3)\to-\infty\), although \(3\) lies outside the free spectrum.
   The exact inverses \((3I-W^{(n)})^{-1}\) have almost-sure weak convergence to the corresponding free inverse distribution but their potentials tend uniformly to \(+\infty\) on \(|w-i|\le1/2\).
   Every test \((\log^+|x|)^p,\ p>0\), has integral tending to \(+\infty\) against the inverse eigenvalue measures.

In every example the original eigenvalue laws tend weakly to \(\sigma\) and their potentials tend to \(u\) in every finite local \(L^q,\ q\ge1\).
In (1) and (2), convergence of \(\Delta_n(W^{(n)})\) to \(e^{u(0)}\) in any fixed positive absolute moment of the error is equivalent to vanishing of the specified correction.
Whenever \(U_n(z)\to-\infty\) in these examples the root determinants at \(z\) tend to zero in every positive absolute moment as well.
Thus even polynomially small continuous perturbations preserving all these upper-tail controls can leave prescribed determinant limits false on the even sizes.

<a id="proof"></a>
## Common facts and the exceptional columns

Use \(Z\) with independent real and imaginary parts uniform on \([-\sqrt{3/2},\sqrt{3/2}]\), so \(\mathbb E|Z|^2=1\).
A raw entry is either \(Z\) alone or
\[
                \sqrt{1-\epsilon_n^2}\,Y+\epsilon_n Z,                  \tag{4}
\]
with \(Y\) centered of second absolute moment one and independent of \(Z\).
Use all fresh variables per edge, divide by \(\sqrt n\), and reflect.
The coordinate density bound gives conditional interval probability at most \(C n^{1/2}\delta_n/\epsilon_n\le n^{-6}\) for the unit directions \(1,i\) at large \(n\).
Every determinant at a fixed level is nonzero almost surely for \(n\ge2\).
Indeed the off-diagonal coordinates have a density and the determinant polynomial is nonzero, as seen on scaled copies of the matrix of ones minus the identity.
Use \(Z\) for any unspecified initial sizes.

Under (L-off), [weak comparison](Yin_C_F0397_v1.md#weak) and the [positive tails and centered kernel](Yin_C_F0393_v1.md#statement) give the common assertions about the original matrices.
The semicircular element is selfadjoint, so its ordinary distribution gives its Brown potential by the spectral integral.
For the value at zero substitute \(x=2\cos\theta\), obtaining the mean of \(\log|2\cos\theta|\) against \((1-\cos(2\theta))\,d\theta/\pi\) on \((0,\pi)\).
The unweighted integral is zero by the sine double-angle identity and reflection, and integration by parts against \(\cos(2\theta)\) gives \(\pi/2\), using \(\sin(2\theta)\log|2\cos\theta|\to0\) at the middle point.
The [root moment estimate](Yin_C_F0385_v16.md#array) applies to every convergence in probability of the roots to a finite constant, and any moment convergence of the indicated errors implies convergence in probability.
For a deterministic nonnegative correction not tending to zero there is a subsequence on which it is bounded below positively, ruling out convergence in probability of the roots to \(e^{u(0)}\).

For (1) mark \(r=r_n\) sites, using (4) on every incident edge with
\[
             \mathbb P\{Y=n^3\}=\mathbb P\{Y=-n^3\}=\tfrac12 n^{-6},
             \qquad \mathbb P\{Y=0\}=1-n^{-6}.
\]
Use \(Z\) elsewhere.
Since only \(O(nr)=o(n^2)\) edges carry this extra variable, (L-off) and the separated copies condition hold.
For each unmarked column the other unmarked sites give truncated variance tending to two at the normalized cutoff \(4/\sqrt n\), since \(|Z-Z'|\le2\sqrt3\).
With summable failure no extra jump occurs.
On this event, multiplying the marked rows and columns by \(\epsilon_n^{-1/2}\) gives the matrix
\[
    H=\frac1{\sqrt n}
          \begin{pmatrix}
              A&\sqrt{\epsilon_n}B\\
              \sqrt{\epsilon_n}B^*&C
          \end{pmatrix}.                                                \tag{5}
\]
Here \(A,C\) are zero-diagonal Hermitian matrices of sizes \(n-r,r\) respectively with the raw \(Z\) law above the diagonal, and \(B\) has entries of that law.
The determinant modulus of the original matrix is \(\epsilon_n^r|\det H|\).

We give a bound valid even when the small block size does not grow.
For either nonempty diagonal block of (5), denoted by \(X\) including its normalization, almost surely eventually
\[
                               \|X^{-1}\|\le n^{20}.
\]
Indeed, along each real component of a normalized edge the determinant has degree at most two.
The probability of falling within \(n^{-8}\) of the real part of a root is \(O(n^{1/2-8})\) conditionally on the remaining variables, allowing both roots.
An identically zero conditional determinant is a null event by invertibility.
Outside summable failure for all \(O(n^2)\) components, the logarithmic derivatives have modulus at most \(2n^8\) by factorization.
They give twice the real and imaginary parts up to signs of the corresponding off-diagonal entries of \(G=X^{-1}\) by the determinant derivative identity.
All entries of \(X\) off the diagonal have modulus at least \(n^{-4}\) outside summable failure by the planar density bound \(Cn\) and a union bound.
For each \(i\) choose \(j\ne i\) within the block, possible since both nonempty block sizes are at least two eventually.
Then
\[
                       G_{ii}X_{ij}=-\sum_{a\ne i} G_{ia}X_{aj}
\]
bounds the diagonal as well, proving the claimed norm estimate.

Take \(K\ge60\).
The discarded cross part of (5) has norm at most \(C\sqrt{n\epsilon_n}\), hence its product with the block diagonal inverse tends to zero in norm.
All singular values of the corresponding identity plus error tend uniformly to one, so this changes the normalized log determinant by \(o(1)\).

For completeness, the repeated block sizes cause no coupling problem in evaluating the two remaining determinants.
The block \(A/\sqrt{n-r}\) has weak semicircle convergence almost surely, since expected convergence at size \(n-r\) and exponential row concentration apply with \(n-r\sim n\).
The [intermediate bound](Yin_C_F0399_v2.md#statement) with that block size, column parameter \((n-r)/16\), no exceptional columns and zero drift has summable failures and leaves \(O(\log n)\) values.
The norm estimate just proved costs at most \(O((\log n)^2/n)\) for those negative logs.
The positive tails vanish by the deterministic normalized second moment bound.
Hence the normalized log tends to \(u(0)\), also with normalization \(\sqrt n\) and trace denominator \(n\) since \(r=o(n)\).

When \(2\le r<\sqrt n\), the small block contributes \(O(r\log n/n)=o(1)\) in absolute value using the norm estimate and the entry bound.
For \(r\ge\sqrt n\) use the same intermediate bound at size \(r\), with failure \(O(r^{-4})\) summable in \(n\).
Its dyadic sum bounds the total negative logs of \(C/\sqrt r\) above the first \(O(\log r)\) indices by \(O(r)\), and the missing indices cost \(O((\log n)^2)\).
The positive logs are \(O(r)\).
Returning to normalization \(\sqrt n\) costs at most \(r\log(n/r)/(2n)=o(1)\) after division by \(n\).
The empty block needs no estimate.
This proves (1).

<a id="skew"></a>
## Exactly one odd-size loss

Use (4) everywhere with \(Y\) equally likely to be \(i,-i\).
All differences meet the column cutoff \(4/\sqrt n\) for large sizes, (L-off) holds and separated copies follow by taking opposite signs.
Let \(S\) be the purely imaginary skew input with entries \(Y/\sqrt n\), and \(V\) the input with entries \(Z/\sqrt n\).
Thus \(W=\sqrt{1-\epsilon_n^2}S+\epsilon_n V\) and \(\|V\|\le C\sqrt n\).
There is an absolute \(A\) such that almost surely eventually the smallest absolute eigenvalue of \(S\) at even sizes, and of its first \(n-1\) principal submatrix at odd sizes, is at least \(n^{-A}\).
This is the [fixed-law polynomial estimate](Yin_C_F0187_v33.md#statement) on even sizes, allowing the harmless change in normalization.
The same even dimension is used at most twice.
For odd \(n\), the eigenvalues come in opposite pairs with a zero, and Hermitian interlacing with that principal submatrix gives a simple zero and the same bound for the other absolute eigenvalues.
Indeed the positive eigenvalues of the whole matrix, listed from largest, dominate their counterparts in the even principal submatrix, and the negative side follows by symmetry.

The normalized sum of the logs of the nonzero absolute eigenvalues of \(S\) tends to \(u(0)\) through all sizes.
Use the [intermediate estimate for fixed laws](Yin_C_F0187_v32.md#statement), valid in either parity, to bound the logs above index \(C\log n\) by \(\log^+(Cn/i)\) on the negative side.
The remaining nonzero eigenvalues cost \(O((\log n)^2)\) in total negative logs.
Weak convergence and the bounded second moments give the assertion by clipping, omitting at most a mass \(1/n\) at zero.
Take \(K\ge 4A+100\) as well as the previous lower bound.
The perturbation has norm \(O(\epsilon_n\sqrt n)=o(n^{-A})\).
Thus replacing \(S\) on its nonzero spectral subspace by the restriction of the quadratic form of \(W\) to that subspace changes the normalized log modulus by \(o(1)\).
This proves the even part of (2).

For odd sizes take a real unit vector \(v\) in the kernel of \(S\), chosen from the signs.
Its largest coordinate has modulus at least \(n^{-1/2}\).
Its second largest has modulus at least \(n^{-1/2}/(n-2)\) since in an equation for a row other than the largest coordinate's index that largest term must be canceled by at most \(n-2\) others of the same coefficient modulus.
The variable \(v^*Vv\) therefore has one independent real uniform contribution with half-width at least \(c n^{-5/2}\), using the edge between the two largest coordinates.
Condition on \(S\) and all the other variations.
Except for probability \(O(n^{5/2-6})\) this gives \(|v^*Vv|\ge n^{-6}\).
The scalar Schur complement against the nonzero subspace equals
\[
                  \epsilon_n v^*Vv+O(\epsilon_n^2 n^{A+1}).
\]
Indeed the inverse on that subspace has norm at most \(2n^A\).
Hence its scalar complement has log modulus \(-a_n+O(\log n)\) eventually.
The determinant factorization proves (2).

<a id="sparse"></a>
## Sparse components after polynomial smoothing

Use (4) with \(a_n=K\log n\).
For the first model take \(Y\) equal to either sign of \(\sqrt{n/D_n}\) with probability \(D_n/(2n)\) each and zero otherwise.
The variance is one.
The normalized support shrinks, giving (L-off), and every symmetrized difference has modulus at most \(3/\sqrt{D_n}\) eventually, giving the asserted column condition.
Conditioning on \(Y,Y'\), the independent planar noise has density bounded by \(C n^{2K+1}\) after normalization and subtraction of copies.
This gives the separated copies property, for instance with \(A=K+2\) and \(\kappa=1/2\).
The same reasoning applies to the second sparse model below.

Before adding the planar noise let \(X_n\) be the number of isolated vertices in the graph of nonzero upper entries.
Then
\[
           \mathbb EX_n=n(1-D_n/n)^{n-1}=(1+o(1))n e^{-D_n}.
\]
The [component exposure estimate](Yin_C_F0392_v1.md#isolated-stars) applies since an edge changes the count by at most two.
In detail the martingale increments are \((I_e-p_e)b_e\) with predictable \(|b_e|\le2\), edge indicator \(I_e\) and probability \(p_e\).
Thus for \(|t|\le1\) their conditional exponential moments are bounded by \(\exp(Ct^2 p_e)\) by Taylor expansion.
Iteration and exponential Markov give for \(0<\alpha<1\)
\[
       \mathbb P\{|X_n-\mathbb EX_n|>\alpha\mathbb EX_n\}
          \le 2\exp\!\left(-\frac{c\alpha^2(\mathbb EX_n)^2}
                                      {\sum p_e+\mathbb EX_n}\right).
\]
Since \(\sum p_e=O(n D_n)\), this is summable even for \(\alpha=1/\log n\).
Thus almost surely \(X_n=(1+o(1))n e^{-D_n}\).

The isolated vertices give at least \(X_n\) zero eigenvalues before smoothing.
Adding the planar part moves each ordered eigenvalue by at most \(C n^{1/2-K}\le n^{1-K}\).
For a fixed lower log cutoff \(-L\), weak convergence and the positive logarithmic tails imply convergence of the clipped normalized log to \(\int\max(\log|x|,-L)\,d\sigma(x)\).
Removing the cutoff costs at least \(((K-1)\log n-L)X_n/n\).
Hence
\[
              \limsup_n\big(U_n(0)+(K-1)(X_n/n)\log n\big)\le u(0)
\]
by sending \(L\) to infinity and using \(X_n/n\to0\).
This is (3).
In the other direction, for arrays with these moment and edge bounds, \(r_n=0\) and \(d_n\ge C_*\log\log n\) with \(C_*\) sufficiently large, the column estimate controls the negative logs apart from \(O(n e^{-c d_n}+\log n)\) values.
At the origin the [least singular bound](Yin_C_F0400_v1.md#statement) costs \(O_K(\log n)\) per such value, giving \(o(n)\) in total for \(c C_*>1\).
This proves the asserted comparison in order, without identifying an optimal constant.

For the second model take \(k=\lfloor(\log\log n)^{1/3}\rfloor\) and let \(Y\) take either sign of \(3\sqrt{n/k}\) with probability \(k/(18n)\) each and zero otherwise.
Again \(Y\) has variance one, the normalized support shrinks and we can take \(d_n=k/64\) eventually.
Use the [isolated stars](Yin_C_F0392_v1.md#isolated-stars) with this slower \(k\).
For \(p=k/(9n)\) the expected number of components consisting of a center and \(k\) leaves is
\[
           n\binom{n-1}{k}p^k(1-p)^{(k+1)(n-k-1)+\binom{k}{2}}
                                           \ge n e^{-C k^2}.
\]
Indeed the product of the binomial coefficient and \(p^k\) is at least \(c^k\), and the absence probability is at least \(e^{-C k^2}\).
The same concentration argument applies to this count with \(\sum p_e=O(nk)\).
Almost surely eventually their number is at least \(n e^{-C' k^2}\).
Each gives a positive eigenvalue \(3\) before multiplying by \(\sqrt{1-\epsilon_n^2}\), since the signed edge-weight vector has length \(3\).
After this multiplication and planar smoothing there are at least that many eigenvalues within \(n^{1-K}\) of \(3\).
As \(e^{-C' k^2}(\log n)^p\to\infty\) for every \(p>0\), the bounded normalized positive log sum at \(3\) proves \(U_n(3)\to-\infty\).

The inverse is Hermitian.
Its weak limit follows by cutting out a neighborhood of \(3\) disjoint from the semicircle support before applying \(x\mapsto(3-x)^{-1}\).
The large inverse eigenvalues from the stars force the stated divergence of every positive logarithmic power.
On the indicated disk the scalar distance to any real eigenvalue is at least \(1/2\), and for the large ones the log distances are at least \((K-1)\log n-O(1)\) uniformly.
This proves the potential assertion.

## Current assessment

[Selected decision](#decision-widths-reviewed)

## Assessment history

### Decision widths-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:06 |
| status | open |
| reason | A simultaneous scaling of marked rows and columns, the odd kernel and the counts of sparse components give three different losses in the prescribed determinant. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Three scales](#statement) | Prescribed determinant losses, inverse tests, sharp orders, ordinary laws and root moments. |
| argument | [Scaling](#proof) | Full proof including the exceptional-column identity and the small block of repeated sizes. |
| support | [Odd loss](#skew) | Single skew kernel and a real uniform component on an incident pair. |
| support | [Sparse components](#sparse) | Isolated vertex threshold, stars, the gap shift and the exact inverse. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and truncation conventions. |
| dependency | [Mixed derivatives](Yin_C_F0400_v1.md#statement) | Edge hypotheses and the upper bound on the cost of the smallest values. |
| dependency | [Column estimate](Yin_C_F0399_v2.md#statement) | Column conditions, positive comparison in order and intermediate logs of repeated block sizes. |
| dependency | [Separated copies](Yin_C_F0399_v2.md#few) | Checking the separation condition for the models. |
| dependency | [Semicircle law](Yin_C_F0397_v1.md#weak) | Weak convergence and exponential concentration for bounded variation cutoffs. |
| dependency | [Planar norm](Yin_C_F0393_v1.md#statement) | Upper tails and local norms from weak convergence. |
| dependency | [Root moments](Yin_C_F0385_v16.md#array) | Transfer from convergence in probability. |
| dependency | [Polynomial bound](Yin_C_F0187_v33.md#statement) | Even-size skew matrices and even principal minors. |
| dependency | [Fixed-law middle](Yin_C_F0187_v32.md#statement) | Negative logs above logarithmic indices in both parities. |
| dependency | [Components](Yin_C_F0392_v1.md#isolated-stars) | Star count and exposure concentration with the new choice of growth rate. |

### Decision widths-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:13 |
| status | proved |
| reason | The scaling formula characterizes convergence to the free value in the marked construction. A nonzero constant correction gives a different ordinary limit. Independent inspection also verifies the odd loss, the order of the sparse threshold and the gap example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Three scales](#statement) | Prescribed determinant losses, inverse tests, sharp orders, ordinary laws and root moments. |
| argument | [Scaling](#proof) | Full proof including the exceptional-column identity and the small block of repeated sizes. |
| support | [Odd loss](#skew) | Single skew kernel and a real uniform component on an incident pair. |
| support | [Sparse components](#sparse) | Isolated vertex threshold, stars, the gap shift and the exact inverse. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and truncation conventions. |
| dependency | [Mixed derivatives](Yin_C_F0400_v1.md#statement) | Edge hypotheses and the upper bound on the cost of the smallest values. |
| dependency | [Column estimate](Yin_C_F0399_v2.md#statement) | Column conditions, positive comparison in order and intermediate logs of repeated block sizes. |
| dependency | [Separated copies](Yin_C_F0399_v2.md#few) | Checking the separation condition for the models. |
| dependency | [Semicircle law](Yin_C_F0397_v1.md#weak) | Weak convergence and exponential concentration for bounded variation cutoffs. |
| dependency | [Planar norm](Yin_C_F0393_v1.md#statement) | Upper tails and local norms from weak convergence. |
| dependency | [Root moments](Yin_C_F0385_v16.md#array) | Transfer from convergence in probability. |
| dependency | [Polynomial bound](Yin_C_F0187_v33.md#statement) | Even-size skew matrices and even principal minors. |
| dependency | [Fixed-law middle](Yin_C_F0187_v32.md#statement) | Negative logs above logarithmic indices in both parities. |
| dependency | [Components](Yin_C_F0392_v1.md#isolated-stars) | Star count and exposure concentration with the new choice of growth rate. |
| review | [Independent review](../audits/reviews/Yin_R_F0396_v2.md#finding) | Entire argument including the precision of the two corrections, polynomial perturbations in the sparse examples and the inverse measures. |
