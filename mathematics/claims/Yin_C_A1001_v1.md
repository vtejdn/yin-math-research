---
author: Yin
---

# Two integral matrices uniform in any fixed list of complex parameters

The tests use only the original entries on independent copies.
No extra free letters, bounds on moments, or rank continuity hypothesis are needed.
Only an alternating sum of the mixed nullities enters the comparison of two inputs.
For the canonical trace of a group this gives two fixed tests at the diagonal word on a single direct power.

## Statement

### The two tests

Let \(M\) have a faithful normal tracial state, set \(U=L^0(M)\) and let \(h\) be a central contraction.
Use the summed trace on matrix diagonals and let \(\nu_h\) denote the trace of the kernel projection weighted by \(h\).
Write
\[
  M[0]=M,\quad h[0]=h,\qquad
  M[j+1]=M[j]\bar\otimes M[j]^{\rm op},\qquad
  h[j+1]=h[j]\otimes(h[j]^*)^{\rm op}.
\]
Tensor products use the product trace and the opposite construction is complex linear.
Let \(P(z_1,\ldots,z_s)\), \(s\ge1\), be an \(a\times b\) matrix polynomial over \(U\) in commuting complex scalar variables, \(a,b\ge1\).
Put \(n_0=\max(a,b)\), let \(d\ge1\) bound the degree in each individual variable, and set
\[
                    n_{j+1}=8d^2 n_j^2,\qquad m=2^s.
\]

There are two square matrices \(F_s^+,F_s^-\) of the same size at most \(n_s\), over \(L^0(M[s])\), for which
\[
 \begin{split}
 D_s &= \nu_{h[s]}(F_s^+)-\nu_{h[s]}(F_s^-)\ \ge0,\\
 \sup_{z\in\mathbb C^s}\frac{|\nu_h(P(z))|}{n_0}
       &\le (16d)^{3/2}\left(\frac{D_s}{n_s}\right)^{1/3^s}.
 \end{split}                                                       \tag{1}
\]
The two matrices use only zero, signed identities and signed entries of the monomial coefficient matrices of \(P\), each taken on a single one of the \(m\) factors, possibly opposite.
They can be constructed formally without knowing \(h\), the values of any coefficients or any ranks.
Integral noncommutative polynomials in a tuple of affiliated operators give integral tests, using reversed products in opposite copies.
No adjoint needs to be introduced if the original polynomials have none.

In (1) the last scalar \(z_s\) can even be replaced by any \(q\times q\) affiliated matrix \(Z\), \(q\ge1\), in another independent tracial algebra \(N\).
Evaluate powers of \(Z\) on this separate factor, tensoring the constant term with \(I_q\).
Use \(\nu_{h\otimes k}/q\) on the left for any central contraction \(k\) of \(N\).
The right side is unchanged.
When \(\tau_M(h)=0\), weighted rank may equally be used on the left since rank and nullity then have opposite weighted values.

### Comparing two inputs

Let the coefficients be given by integral noncommutative polynomials in a tuple, with adjoints allowed if specified.
Use two tuples \(X_0,X_1\) in the affiliated algebras of two possibly different finite tracial algebras.
In the \(m\)-fold test let \(F_{s,\omega}^\pm\) use the tuple \(X_{\omega_i}\) in copy \(i\), with its prescribed ordinary or opposite convention and with product trace.
Define from ordinary unweighted nullities
\[
       D_s=2^{-m}\!\sum_{\omega\in\{0,1\}^m}(-1)^{\sum_i\omega_i}
                    \big(\nu(F_{s,\omega}^+)-\nu(F_{s,\omega}^-)\big).
                                                                    \tag{2}
\]
Then \(D_s\) is real and nonnegative and
\[
       \sup_z\frac{|\nu(P(X_0,z))-\nu(P(X_1,z))|}{n_0}
                     \le 2(16d)^{3/2}(D_s/n_s)^{1/3^s}.             \tag{3}
\]
The same estimate holds for rank, including with a common independent last matrix variable and the additional normalization by \(q\).
The errors in (2) need only be controlled in the displayed combination.
Testing the two pure assignments alone, even for **every** integral polynomial matrix in **every** number of copies, is insufficient in general.

### The diagonal of a group power

For a discrete group \(G\), take \(P\) over \(\mathbb ZG\) with the indicated scalar slots.
For a matrix \(W\) over the complex group ring let
\[
    a_g(W)=\tau_G\!\left(g^{-1} E_{Z(M_G)}
                              (\operatorname{Tr}\pi_{\ker W})\right)
\]
in the left group algebra with its canonical trace and diagonal sum.
There are two fixed integral matrices \(F_s^\pm\) on \(G^m\) with the same size bound and with no increase of the word length or absolute coefficient sum in an entry beyond the maxima for the given monomial coefficients and the identity.
For **every** \(g\in G\) simultaneously, with \(\Delta_m g=(g,\ldots,g)\),
\[
 \begin{split}
 D_s(g)&=a_{\Delta_m g}(F_s^+)-a_{\Delta_m g}(F_s^-)\ge0,\\
 \sup_z |a_g(P(z))|
          &\le n_0(16d)^{3/2}(D_s(g)/n_s)^{1/3^s}.                 \tag{4}
 \end{split}
\]
Thus any nonzero coefficient at a nonidentity class for some specialization forces a nonzero real coefficient at that prescribed diagonal class for one of the two matrices.
This holds with or without torsion and preserves finite generation and finite presentation.
It gives no general vanishing of the integral tests.

## Argument

### Two tests after any number of steps

Start with the single matrix \(P\).
At level \(j<s\) each matrix on the list depends on \(z_1,\ldots,z_{s-j}\).
Use \(z=z_{s-j}\) for the next elimination.
The list has one member at level zero and two members \(F_j^+,F_j^-\) thereafter.
After fixing the earlier variables write \(D_0=|\nu_h(P)|\) at the given full parameter and \(D_j\) for the difference of the two nullities at level \(j\) with weight \(h[j]\) when \(j>0\).

For each member \(W=\sum_{i=0}^d W_i z^i\), linearize in \(z\) using columns \(x_0,\ldots,x_{d-1}\), equations \(x_i=z x_{i-1}\) for \(1\le i<d\), and the last row of blocks
\[
                        \sum_{i=0}^{d-1} W_i x_i+z W_d x_{d-1}=0 .
\]
This gives a pencil of height and width at most \(dn_j\).
Projection onto \(x_0\) is bijective on solutions onto the original kernel and preserves the weighted dimension, also on every central cut.
Its inverse sends \(x_0\) to the indicated list of successive powers applied to \(x_0\).
For \(j=0\) and an independent last variable \(Z\) the same equations with identity amplification and \(Z\) give the same graph over the original kernel on the product.
Use its absolute weighted dimension divided by \(q\) for \(D_0\) in that case.
All statements about graph dimensions use the [affiliated columns of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Each entry of either coefficient matrix of the pencil is a signed identity, zero or a signed coefficient of one entry of \(W\).

Use [C1000, (1) and (3)](Yin_C_A1000_v1.md#all-independent-pairs) for each pencil, including the independent extension with first test arrow \(I_q\).
Take the direct sum of the plus matrices as the new plus matrix and the direct sum of the minus matrices as the new minus matrix.
Consequently \(D_{j+1}\) is nonnegative, the sum of the individual nonnegative quantities from (1) of C1000, regardless of the signs in the preceding difference.
The size at the new level is at most \(2(2dn_j)^2=n_{j+1}\).
Because the opposite map is complex linear, coefficient extraction still gives polynomials in the earlier parameters of the same degree bounds.
No summation of coefficients in any one entry occurs.
This proves the assertion about the final entries.
Expanding the successive opposite algebras gives \(m\) copies, each ordinary or opposite, since the opposite of a spatial product is the product of the opposite algebras with the same order of the legs.
This identification follows on elementary tensors and preserves the trace inner product and both multiplication actions with their indicated order.

The triangle inequality and C1000 give at each level
\[
          D_j\le6(2dn_j D_{j+1})^{1/3},
         \qquad
          \frac{D_j}{n_j}
             \le16d\left(\frac{D_{j+1}}{n_{j+1}}\right)^{1/3}.
\]
The second inequality uses \(6\sqrt[3]{16}\le16\).
All estimates hold at the same earlier parameter values, and the final difference is independent of every parameter.
Iteration and the sum of the geometric series give (1).

### Two inputs and pure assignments

Take \(M\) to be the direct sum of the two input algebras with half of each trace, and \(h=(I,-I)\).
The weighted kernel trace is half the signed difference.
The opposite operation preserves direct sums and the signs are real.
Inductively each summand of the tensor expansion therefore has the weight sign in (2) and trace factor \(2^{-m}\).
This gives (2) and (3), with the same conclusion for the independent substitution.
For ordinary rank the change of sign follows by subtracting nullity from the same input width, also for the independent substitution after weighting.

For the limitation take two distinct real transcendental numbers \(\alpha,\beta\) as scalar tuples.
In each pure assignment every integral polynomial matrix, with or without adjoints, becomes a matrix of integral polynomials in a single real transcendental evaluated there.
Its rank is determined by which polynomial minors are identically zero, so the two pure ranks coincide at every size and power.
The polynomial \(x-z\) separates the tuples at \(z=\alpha\).
This example concerns general tuples and makes no assertion about canonical marked groups.

### Identifying the opposite for groups

At an infinite conjugacy class the left side in (4) and both coefficients on the right vanish since central Fourier coefficients are constant on classes and square summable.
Otherwise take
\[
                        h=\frac1{|\operatorname{Cl}(g)|}
                                    \sum_{u\in\operatorname{Cl}(g)}u^{-1}.
\]
It is a central contraction and its kernel pairing is \(a_g\) by [the class calculation of C995](Yin_C_A0995_v1.md#from-tensor-weights-to-group-words).
This includes \(g=1\).
Identify the opposite group algebra with the original by sending \(u^{\rm op}\) to \(u^{-1}\) and extending **linearly**.
It is multiplicative in that order, preserves the involution, and extends to the trace algebras and affiliated operators by the unitary identification of the trace Hilbert spaces and spectral truncation.
Under this map \((h^*)^{\rm op}\) becomes \(h\) since the coefficients are real.
Inductively \(h[s]\) is exactly the normalized inverse-class average at \(\Delta_m g\), using product conjugacy classes.
On each final coefficient one either retains all group words or inverts them.
This proves the length and coefficient assertions, and (1) gives (4).

The integral tests have real kernel coefficients since conjugation in the group basis preserves the kernel and its orthogonal complement.
Averaging on a class retains reality.
The group assertions about direct powers follow from copies of the generating lists and presentations with cross commutators as in [C995](Yin_C_A0995_v1.md#from-tensor-weights-to-group-words).

### Scope of the comparison

[C450, (1)](Yin_C_A0450_v1.md#statement) already uses the diagonal on a product for central elements, with an additional growing list of sample parameters in that estimate.
[C453, (7)](Yin_C_A0453_v1.md#a-central-pairing-under-extension-of-the-coefficient-field) uses conjugate tensor weights on ordinary copies for a qualitative transfer.
The two matrices above have fixed sizes for every accuracy, work for unbounded inputs and all central contractions, and place the group test at the same diagonal even at a noncentral finite class.
Unlike a comparison based on one fixed input, (2) uses mixed products including repetitions.
There is no assertion that the integral nullities can be computed without further hypotheses.

## Current assessment

[Selected decision](#decision-reviewed-two-integral-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:02 |
| status | open |
| reason | Test if the uniform estimate can be iterated with no earlier scalar conjugations, no free products and a fixed number of integral matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two formal constructions and entry bounds, the independent last parameter, mixed comparisons and the diagonal class for all discrete groups. |
| argument | [Argument](#argument) | Successive linearizations, signs and sizes, opposite copies, explicit exponents, the pure-input obstruction and the simultaneous group Fourier calculation. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | The two fixed matrices and cube root estimate for arbitrary weights at scalar parameters and at the independent substitution with first arrow the identity. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Graphs on affiliated columns, kernel dimensions and coordinate isomorphisms. |
| dependency | [C995](Yin_C_A0995_v1.md#decision-reviewed-weighted-class) | Trace convention, the inverse-class average and powers of groups. The opposite factor here changes the resulting group word. |
| support | [C450](Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) | Earlier comparison at a central diagonal word using a list of ordinary samples. |
| support | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Qualitative weighted transfer on ordinary copies. |

### Decision reviewed-two-integral-tests

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:06 |
| status | proved |
| reason | The transposed opposite is linear in all previous slots. At each step the difference of two output nullities is nonnegative, so direct summation suffices and both test sizes are independent of accuracy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two formal constructions and entry bounds, the independent last parameter, mixed comparisons and the diagonal class for all discrete groups. |
| argument | [Argument](#argument) | Successive linearizations, signs and sizes, opposite copies, explicit exponents, the pure-input obstruction and the simultaneous group Fourier calculation. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | The two fixed matrices and cube root estimate for arbitrary weights at scalar parameters and at the independent substitution with first arrow the identity. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Graphs on affiliated columns, kernel dimensions and coordinate isomorphisms. |
| dependency | [C995](Yin_C_A0995_v1.md#decision-reviewed-weighted-class) | Trace convention, the inverse-class average and powers of groups. The opposite factor here changes the resulting group word. |
| support | [C450](Yin_C_A0450_v1.md#decision-reviewed-trace-pairing) | Earlier comparison at a central diagonal word using a list of ordinary samples. |
| support | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Qualitative weighted transfer on ordinary copies. |
| review | [R959](../audits/reviews/Yin_R_A0959_v1.md#finding) | All weighted, independent-variable, mixed tuple and diagonal class statements with the exact constants and limitations. |
