---
author: Yin
---

# Independent review of multiple orders, cyclic evaluation and prime erasure

## Finding

At 2026-12-14T00:53 UTC I concluded for Yin that the entire [C530 candidate](../../claims/Yin_C_A0530_v1.md#decision-initial) of 2026-12-14T00:50 UTC is proved at its stated scope.
The unfiltered working file had Git blob hash `127e6ab6bc5592cd06f2fd4a51c315560a1a5535`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and review assignment without development dialogue, author defenses or prior findings on C530.
I formed my findings from the complete candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the reviews of the supporting claims.

The argument establishes (1)–(8) including the rectangular cases of interpolation and cyclic evaluation, the logarithmic endpoints and both circuit restrictions.
The mass \(\delta\) discarded in (3) can carry uncontrolled logarithmic loss.
In (6) one translation may change under every erasure, and the required endomorphisms may fail to exist in an overgroup.
The estimates leave open unrestricted circuit size and both lower-bound questions of A0006 v2.

### Multiple orders

The regularized traces increase to the trace of the input support by normality, and polar decomposition identifies this trace with range rank.
Thus lower semicontinuity gives the upper bound \(dr\) at the limiting Jordan block even if the diagonalizing changes of coordinates have unbounded condition numbers.
For \(n=\sum_i d_i\) the input evaluation at \(n\) distinct points of rank greater than \(r-\eta\) is invertible, while evaluating the full output there can only decrease rank.
This gives the lower bound \(nr\) as \(\eta\) decreases to zero.
The alternative output coordinates have total length \(n+w\).
Vanishing of the top \(w\) coefficients leaves degree below \(n\), and the specified Taylor zeros then force the polynomial to vanish.
The coefficient of degree \(n+i\) from input degree \(n-1-j\) uses \(A_{1+i+j}\), giving rank at most \(b\) even for \(n<w\).
This proves (2) for finite lists, including \(w=0\), and nonnegativity permits arbitrary finite subsums.

For the enlarged pencil each set of rank drops at least \(1/j\), \(j\ge1\), is finite.
Consequently its supremal rank occurs in the neighborhood of zero in the resolvent domain, without any connectedness assumption on that domain.
The Schur complement has the plus sign in (1), and the state block contributes exactly \(dl\) to rank after reduction modulo \(x^d\), by its invertible diagonal.
If \(F\) has full column rank somewhere, the deficit in (2) equals the kernel dimension at each order.
The identity \(T_{d_i}(F,\lambda_i)T_{d_i}(V_i,0)=0\) puts the closure of the second range inside this kernel.
Projection of that closure to the first block has image dense in the closure of the range of \(V_i(0)\).
The kernel of the projection contains the closure of the range of the remaining columns.
Rank additivity for this restricted projection and induction give the required lower bound \(d_i\operatorname{rk}V_i(0)\) without a closed-range assumption on \(V_i(0)\).
Compression of (1) replaces \(B,C,D\) by \(PB,CP,PDP\) and retains the same state size.
Formal equality with \(z^dP\) gives rank \(\beta\) at small nonzero parameters by convergence near zero, so \(l\ge d\beta\).
The scalar chain has \(BJ^jC=0\) except at \(j=d-1\), where it equals one.
Equality at a single parameter does not prescribe that chain of coefficients.

### The cyclic cut and the logarithmic estimates

Fourier diagonalization gives a direct sum over the roots, with each summand of input trace \(k\).
For \(m>w\), reversing the columns of \(U-T\) gives \(A_{1+i+j}\) on \(i+j<m-1\), and all further entries vanish.
For (1), iterating \(v_{i+1}=Cx_i+Jv_i\) gives exactly the stated periodic initial state since all the factors of \(I-J^m\) are invertible.
The first output difference is \(Bv_0\) and every later one factors through \(Jv_0\).
This also gives the rank inequality for \(m=1\).

For \(0<c<a\le\operatorname{rk}F(0)\) the cutoff at \(c\) is positive.
Taking an interval fraction of a level projection in the diffuse extension preserves commutation with \(|F(0)|\).
The input compression and restricted polar adjoint therefore give invertible diagonal corners of trace \(c\).
In reversed order HS07 gives each diagonal weight \(1/m\), and multiplying by \(mc\) yields \(mJ_{F(0)}(c)\) for the trace of the logarithm of the absolute value.
Contraction of the output and isometric inclusion of the input give the asserted comparison of strict upper spectral masses by injectivity of the spectral projection.
Monotone convergence for \(\log M-\log\mu_t\) permits \(c\uparrow a\), including a possible infinite loss at the rank.

Intersecting the strict upper space for \(T\) with \(\ker(U-T)\) costs at most \(m\delta\) by rank of the restriction of \(U-T\).
The strict upper space for \(U\) therefore has at least the remaining dimension.
The shifted integral on the right of the singular value comparison runs from \(m\delta\) to \(ma\).
If \(J_{F(0)}(a)\) is finite then \(J_T(ma)\) and its shorter initial integral are finite by the preceding bound and boundedness above.
Otherwise the last inequality in (3) alone suffices.
There are at most \(m(k-h(u))\) units strictly above \(u\), giving the positive part in (4), also at an atom at \(u\).
For \(a<\delta\) that positive part vanishes.

With \(a\) the strict upper mass for \(F(0)\) at \(u\), its capped loss equals
\[
 a\log M-J_{F(0)}(a)+(k-a)\log(M/u).
\]
For \(a>\delta\), (3) bounds the normalized loss on the first \(m(a-\delta)\) units by the first two terms.
In that case the remaining normalized mass is \(k-a+\delta\).
When \(a\le\delta\), the bound \((k-a+\delta)\log(M/u)\) alone covers all \(k\) units.
This proves (5), and dividing by \(\log(M/u)\) gives bounded convergence to kernel masses.
For \(1-gz\) the cyclic regular representation gives exactly one zero per root in dimension \(m\), saturating the kernel bound.

### The two circuit tests

The character conjugation fixes the identity vector and the row and column phases are unitary.
Hence every root gives the same singular law.
The matrix of absolute coefficient sums has norm at most three by its row and column bounds, and an individual exponent \(e<m\) crosses the cut in exactly \(e\) coordinates.
Subadditivity proves (7).
For the perturbation variant, the small spectral space of the comparison matrix intersected with the kernel of the difference loses at most the perturbation rank at each root.
Averaging preserves this additive bound for \([0,u]\).

The copy construction of [C482](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) has at most \(2s+t\) copies and unit auxiliary pivots.
Its graph comparison exhausts the kernel at zero, so subtraction preserves the lower bound on positive mass.
Thus \(h(e^{-cN})\ge\alpha t\), and (4) at \(a=k\) gives (8) under the stated constant-coefficient hypothesis.
For \(s=o(tN)\) the error is \(o(t)\).
There are at most \(3k\) occupied integral terms, so bounded exponents with \(k=o(mt)\) contradict the resulting lower bound on \(b\).
For a deficient constant matrix the initial bound from C524 applies only on its covered interval.

The common kernel of the \(S'_p\) has dimension at least \(t-2t/N\), and \(|B_N|\) acts there by \(1/q\le e^{-N/2}\).
Erasing \(p\) fixes all other summands and replaces \(S'_p\) by its augmentation.
Copies and principal restriction preserve the modular identity before scaling, so the augmentation has determinant congruent to \(((q/p)^{-1})^t\ne0\bmod p\).
It has rank \(t\) over the common group algebra, whereas \(S'_p\) retains rank at most \(2t/p^4\) by right cosets.
The rank difference estimate uses the endomorphism only on finite group-ring expressions.
For a fixed prime each changed gate supplies one difference variable even when both incoming labels change.
All unchanged gates propagate these variables linearly, so repetitions, cancellation and changes at successive gates do not increase the factorization dimension.
Counting the pairs of primes and changed gates gives (6) since \(|\mathcal S|\log N\ge\log q\ge N/2\).

Including output translations costs at most \(t\) additional variables per prime.
The mean hypothesis gives \(s+t\ge c'tN/(\log N)^2\) for some \(c'>0\).
Thus \(n=2t+3s\) satisfies \(\log n\ge(\log N)/2\) eventually.
The lower bounds on the three factors \(D,2^m,M\) of C482 give \(H(n)\ge c''n(\log n)^2\log\log n\) for large \(n\) and some \(c''>0\).
Together with \(L(B_N)\le t\log q=O(tN)\) this gives the asserted vanishing ratio.

### Source coverage

I used the bounded specialization of HS07, Proposition 2.24, equation (2.60) on p. 22 of the author edition, at the scope of the source unit below.
I checked the trace and compression conventions against [R467](Yin_R_A0467_v1.md#finding), the circuit reduction against [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), and the prime inputs against [R427](Yin_R_A0427_v1.md#finding), [R419](Yin_R_A0419_v1.md#finding) and [R420](Yin_R_A0420_v1.md#scalar-determinant-loss).
I found no missing substantive source input.
I did not repeat the original external proof audits or assess novelty.
The comparisons in the last five bindings identify antecedents and limits only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0530_v1.md#decision-initial) | Fixed open proposal of 2026-12-14T00:50 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0530_v1.md#statement) | All orders, domain points, rectangular matrices, logarithmic endpoints and prime erasures. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0530_v1.md#argument) | Whole proof of (1)–(8), formal delay, sharpness, perturbations, circuit implications and limits. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and scope comparison only. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular formula with normalized corners and return to summed trace. |
| [Finding](#finding) | [C524 compression](../../claims/Yin_C_A0524_v1.md#a-triangular-restriction) | Cutting atoms, polar compression and singular value comparison. |
| [Finding](#finding) | [C524 initial interval](../../claims/Yin_C_A0524_v1.md#the-part-of-the-spectrum-covered-by-the-estimate) | Optional lower bound on the covered interval for nonzero integral matrices. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition, sparse reduction, positive mass under elimination and explicit size function. |
| [Finding](#finding) | [C485](../../claims/Yin_C_A0485_v1.md#integrality-and-spectral-bounds) | Direct product, congruences, rank per prime and common scalar on the kernel. |
| [Finding](#finding) | [C485 cost](../../claims/Yin_C_A0485_v1.md#cost-relative-to-the-logarithm) | Upper bound on the prime product logarithm, total loss and consequence for gate count. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes) | Central binomial estimate for sufficiently large even \(N\). |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Distinct-point interpolation for pencils. |
| [Finding](#finding) | [C458](../../claims/Yin_C_A0458_v1.md#reading-a-whole-chain-in-a-single-copy) | Chain kernels for the pencil case. |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-congruent-to-the-identity) | Powers at a single eigenvalue. |
| [Finding](#finding) | [C508](../../claims/Yin_C_A0508_v1.md#statement) | Conditional lamp laws and the order of the roots of unity. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Infinite cyclic comparison with the last row on the preceding kernel. |
