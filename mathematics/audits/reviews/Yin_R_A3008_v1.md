---
author: Yin
---

# Independent review of C3014 at finite and infinite places

## Finding

At 2027-01-02T03:31 UTC an isolated agent for Yin independently checked the full statement and argument of C3014 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the relevant contract, the specified source passages and the applicable rules without prior assessments, reviews or development discussion.
The argument establishes all the stated conclusions with the indicated inputs.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) serves to check the quantifiers and normalization only.
This finding neither decides the remaining torsion-free question nor reviews the entire upstream chain for Task completion.

### Source and scope

I checked OpenAI, [Ope26k, 9 December 2026](../../literature/pdf/Ope26k.pdf#page=1), pp. 5–7, including the displayed statement of [Theorem A.1](../../literature/pdf/Ope26k.pdf#page=6).
I accept parts (1)–(4) as stated for this application.
The source identification and locators suffice for the external input used here.
I did not audit the existence proof or compare the local PDF with remote bytes.
The other fixed Claims supply the mathematical inputs specified below, with their applicability checked here.

The field \(\mathbb Q(\mathrm i)\) has one complex place of weight \(2/2=1\).
The coefficient spaces are finite and based, and the source allows grouping at coincident points and arbitrary extra legs in the definition of uniform increase.
The individual rules hold throughout each support, whereas the product inequality concerns expectations.
The application stays within these distinctions.

### Integral changes and geometric values

Even for zero input the prepared matrix has a nonzero last column, so the [power coefficient of C2935](../../claims/Yin_C_A2935_v1.md#a-single-positive-coefficient) applies with size \(h=k+1\), budget \(2b+3h\) and the stated \(m\).
In its [expansion (5)](../../claims/Yin_C_A2935_v1.md#independent-sites-and-a-change-of-weights) the compulsory step per site leaves \(N=n-q\).
Partial augmentation acts factor by factor in [C3012 (5)](../../claims/Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors).
The [leading heights of C3013](../../claims/Yin_C_A3013_v1.md#the-largest-height-at-each-length) give successive unit pivots at \(2d_i+4L(\ell-1)\) above the constant pivot at zero for every allowed \(S\).
The resulting integral basis, enlarged by unused coordinates if necessary, makes an entry of total length \(s\le N\) equal to \(m^{N-s}\).
Subtracting \(m\) times the next first-leg entry cancels precisely the entries with \(s<N\), leaving the tensor supported on \(s=N\).
It is primitive even for \(q=1\) or \(N=0\).
Across every permitted nontrivial cut the row total gives at most \(N+1\) nonzero row types and the two free indices give a minor of determinant \(\pm1\) of that size.
The changes on both sides are unimodular, proving the rank and Smith assertions.

Each integral change and its inverse are contractions for every finite maximum norm, including after grouping, and are geometric restrictions.
The same applies to the inclusion and projection used for padding.
For simultaneous tests the [finite lattices of C3013](../../claims/Yin_C_A3013_v1.md#finite-lattices) implement the common maps for each finite list, including the permitted right translates and projections.
This comparison does not require the first-leg difference operation to work simultaneously in \(m\).
Interpolation of the tensor polynomial of degree at most \(qN\) over \(\mathbb Q\) gives a restriction from a shared label of size \(qN+1\), with one vector per distinct point after grouping.
The direct sum rule on units gives exactly \(W(\mathcal A)\log(qN+1)\) for that label, including zero width.

### Archimedean comparison and the whole sum

For any nonzero rational tensor \(T\), adjoining a copy of \(T\) costs \(\mathscr H(T)\) by additivity.
Pairing corresponding coordinates pointwise then realizes \(L_T\) on the designated legs, leaving every extra leg untouched.
These are geometric restrictions even when the output vanishes.
This proves the required uniform bound in part (4).
Rationality gives both \(L_T T=F(T)^2>0\) and \(\|L_T\|_\infty=F(T)\) for the complex Euclidean norm.
The scalar rule therefore gives \(P_\infty(T)\ge\lambda\log F(T)-\mathscr H(T)\), and part (3) gives the upper bound.

Centering at one point gives \(W(\mathcal A)\le\sqrt{2\pi}D\sqrt{\mathbb E\|g\|^2}=2\sqrt\pi D\).
Since \(qN+1\le q^3\) for the dyadic series, the absolute logarithm of the ratio of corresponding summands is at most \(12\sqrt\pi D\log q/(\lambda q)\).
This bound tends to zero and is at most \(12\sqrt\pi D/(e\lambda)\) uniformly over the choices of functionals.
The normalization is \(F_{i,q}=m^{-N}F(T_{i,q})\).
Thus the [criterion of C3012](../../claims/Yin_C_A3012_v1.md#coefficients-and-their-norms) with the [single-column parameters of C3013](../../claims/Yin_C_A3013_v1.md#a-single-central-variable) transfers individual finiteness and whole-sum bounds at fixed \(k,b,m\), also for a fixed group or template.
The omitted-zero convention and summed matrix trace are unchanged.

### Norms, example and pairing

For the zero input the nonzero spectrum of \(X_0X_0^*\) comes from \(u^*u\ge hI\), since each trinomial has modulus at least one.
The multiplier vanishes at zero and is at most \(1/h\) on this band.
The [length estimates in the argument of C3012](../../claims/Yin_C_A3012_v1.md#argument) therefore give \(1\le F_{i,q}(0)^{2/q}\le C_0(k,b,m)\), with the lower bound valid for all inputs by positivity.
Consequently
\[
 A_q^2\le\sum_i F_{i,q}(B)^{2/q}\le h C_0 A_q^2.
\]
The general multiplier bound \(\sqrt{q/m}/2\) gives \(A_q^2=O_{k,b,m}(q)\).
A limsup of \(\log A_q/\log q\) strictly below \(1/2\) along the dyadic sequence would force summability by comparison with \(r2^{-2\epsilon r}\) for some \(\epsilon>0\), excluding infinite loss.
For a tensor product of site maps common to the rows, the product of their operator norms dominates every row ratio before taking the \(q\)-th root.
This gives both asserted norm bounds.

The [unconditional scalar of C1114](../../claims/Yin_C_A1114_v1.md#statement) has divergent negative log integral by its tail estimate.
Its [construction](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) includes a \(C_2\wr\mathbb Z\) factor, so an involution survives the [final embedding](../../claims/Yin_C_A1114_v1.md#spectral-type-and-presentation).
At the same positive budget the zero input has omitted-zero logarithm zero.
Thus equal geometric and finite-place data before pairing coexist with different convergence behavior.
For primitive integral tensors all finite deficits \(\mathscr H(T)-\mathbb E P_v(T)\) are nonnegative, and the convergent product inequality places their weighted sum on the lower-bound side for \(\mathbb E P_\infty(T)-\mathscr H(T)\).
For the integer group coefficients in C3014, the pairing gives the positive integer \(N(T)=F(T)^2\).
Its ordinary rational prime valuations recover \(\log N(T)\) exactly, including the empty sum at one, so (5) equals the original series term by term.
Agreement of all these valuations in the example would contradict the differing convergence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3014 v1 statement](../../claims/Yin_C_A3014_v1.md#statement) | All hypotheses and conclusions, including simultaneous comparisons, whole-series quantifiers, norm costs and paired valuations. |
| [Finding](#finding) | [C3014 v1 argument](../../claims/Yin_C_A3014_v1.md#argument) | Entire local proof, fixed upstream interfaces, Theorem A.1 applicability and the torsion example. |
