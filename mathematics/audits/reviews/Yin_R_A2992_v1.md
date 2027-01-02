---
author: Yin
---

# Independent review of the two-position distance and finite-copy tests

## Finding

On 2027-01-02T01:48 UTC an isolated agent working for Yin checked the full statement and argument of C2999 v1 and found no mathematical gap.
The reviewer had no role in developing the proof and received the fixed claim, the Task contract and the indicated mathematical sources without prior review findings, assessments or development discussion.
The review used upstream results at their stated interfaces.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) concerns omitted-zero logarithmic determinants with the summed matrix trace.
The present comparisons use probability traces and positive invertible inputs and decide neither lower-bound question.

### Mixed volumes

Every entry of \(p\) is positive for \(0<s<l^{-2}\), and each row and column sums to \((1/l-s)/(1-ls)=1/l\).
In [C2998 (3)](../../claims/Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments) the same congruence calculation works with \(P=A_K^{1/2}\otimes\overline{A_L^{1/2}}\).
Indeed the [trace differentiation in C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) gives the change \(2\tau\log P\) for the product trace, which after division by four gives \((v(A_K)+v(A_L))/2\).
All factors are boundedly invertible.

The normalized sums of the letters give \(0\le T\le l^2 I\), so the logarithm series for \(I-sT\) converges in norm.
The product trace of \(T^d\) pairs corresponding words in their original order with conjugation of the second moment.
It is real by positivity, and exchanging the two tuples conjugates it.
Consequently the scalar logarithm cancels in (1), and the minus sign from the series gives the squared differences.
Each degree-\(d\) moment vector has squared norm at most \(l^{2d}\) by the same calculation with equal tuples.
The triangle inequality yields the stated uniform tail, which together with strictly positive coordinate weights proves both directions of the convergence assertion and definiteness on moment lists.
For real moments, omitting conjugation leaves every power trace unchanged.
The four equally weighted sectors then give \((H_s(X,X)+2H_s(X,Y)+H_s(Y,Y))/4\), hence the divisor \(16\) in (2).

### The three integral triples

The absolute row sums of \(E\) are at most \(70\), so even the block containing both perturbations is at least \(10I\).
The off-diagonal terms in the determinant contribute \(-y^2(a^2(t-20x)+a^2(t+20x)+b^2t)+2a^2by^3\).
The two parameter choices give the same \(2a^2+b^2=2451\) and \(a^2b=1225\).
This proves equality of the spectra block by block for the scalar pencils and hence for the size-eighteen sums.
The common mean \(100I\) and tensor factorization give equal centered volumes for all product laws.

By the [commutator identity in C2998](../../claims/Yin_C_A2998_v1.md#determining-which-pairs-alternate), taking half the squared normalized commutator norm on the three equal blocks gives \(g=400(2a^2+4b^2)/(3\cdot100^4)\).
The parenthetical factor changes from \(9654\) to \(2454\), giving \(\Delta g=6/625\).
The scalar fourth moment gives \(4\Delta u+2\Delta v_0=0\), so the six words contribute \(4(\Delta u)^2+2(\Delta v_0)^2=4(\Delta g)^2/3\).
At \(s=1/12\) the diagonal and off-diagonal probabilities are \(1/27\) and \(4/27\).
Multiplying the six-word contribution by \(12^{-4}/64\) gives \(1/10\,800\,000\,000\), with all omitted terms nonnegative.
Duplication preserves normalized traces, and the common first-letter volume makes the change to [C2972's reference](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures) identical for all three triples.
Thus the three-choice extension of [C2973 (1)](../../claims/Yin_C_A2973_v1.md#conditional-weights) has zero one-position supremum and positive two-position supremum for at least one of the indicated comparisons.

### Shared matrix indices and ordered moments

The partition of unity and \(0<X_i\le lI\) give a positive contraction, bounded below for the fixed tuple by \(\min_i\|X_i^{-1}\|^{-1}/l\).
For each direction the weights \(v^*W_i v\) sum to one.
Writing \(S=\sum_i(v^*W_i v)X_i\), the Taylor coefficients of \(2F_1\) along the indicated segment recover every \(\tau((S-I)^d)\), determining the law of \(S\) on \([0,l]\) by polynomial approximation.
Scaling by \(1/l\) gives exactly the compression laws in [C2992 (2)–(3)](../../claims/Yin_C_A2992_v1.md#the-rate-and-the-kernel), each with zero mass at the origin.
This uses the [single shared matrix factor](../../claims/Yin_C_A2992_v1.md#repeated-copies) throughout.

Near the uniform partition all sufficiently small self-adjoint perturbations of the first \(l-1\) weights are allowed since the compensating last perturbation is also small.
Multiplication by \(l\) restores the identity as the constant term and adds \(\log l\) to the normalized trace logarithm.
The real analytic expansion is valid in a norm neighborhood, and passage from real and imaginary parts to \(z_j,\bar z_j\) is an invertible linear change of variables over \(\mathbb C\).
Even for repeated letters, the distinct variables label the directed edges separately.
Only the \(d\) cyclic starts survive for the forward monomial, canceling the normalized matrix trace divisor and leaving the logarithm coefficient \((-1)^{d-1}/d\).
For real variables the two orientations give conjugate contributions at \(d\ge3\).
At \(d=2\) the two orders of the common flip each give matrix trace one, and at \(d=1\) the entry is twice the real variable.
Thus the real test recovers twice the real part in every degree.

Assigning the \(d\) positions to tensor sites gives \((n)_r\) assignments for each partition into \(r\) fibers, with zero assignments for \(r>n\).
Commuting factors from distinct sites past each other preserves the order within each fiber.
The one-fiber coefficient \(n^{1-d}\) is nonzero even for \(n=1\), and every other term involves only shorter words.
Induction followed by the affine reconstruction of \(X_l\) therefore works through degree \(D\) with sizes at most \(D\).
In the examples the mixed direct sum averages the two distinct fourth-moment lists, so all three lists are distinct at finite order.

### Source coverage

I checked the cited project interfaces above and the [journal proof of de la Salle, Lemma 1.1, p. 270, PDF p. 6](../../literature/pdf/dlS10--journal.pdf#page=6).
The source gives the self-adjoint cyclic matrix units and the normalized forward coefficient.
The [logarithmic use in C832](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) uses a different pencil and a summed matrix trace.
C2999 derives its own coefficient, the real-variable cases and the finite-copy inversion locally.
I found no missing source for the new argument.
This finding covers applicability of the specified upstream mathematics without a separate full review of those proofs or their literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2999 v1 statement](../../claims/Yin_C_A2999_v1.md#statement) | All hypotheses and conclusions, including the metric, direct sums, integral separation, rates and finite-copy recovery. |
| [Finding](#finding) | [C2999 v1 argument](../../claims/Yin_C_A2999_v1.md#argument) | Entire proof, constants, trace conventions, limiting and finite-copy quantifiers, low degrees and cited interfaces. |
