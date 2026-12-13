---
author: Yin
---

# HS07-U001: Exact triangular determinants and monic block logarithms

<a id="hs07-u001"></a>
## Source and inspected scope

The [50-page author edition](readme.md#yin-author-edition) of HS07 states Proposition 2.24, equation (2.60), on printed/PDF p. 22 and proves it on pp. 22-23, including equations (2.61)-(2.62).
The original proposition treats a larger class of affiliated operators; only its bounded specialization is used here.
The statement, normalized corner traces and complete short proof of this proposition were read on 2026-12-06.
The bounded specialization is accepted as an established external input, with the determinant convention of [MS24-U001](../MS24/Yin_U001.md#determinant-convention) and the already inspected [bounded multiplicativity theorem](../FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The unbounded multiplicativity extension and the rest of HS07 are not re-audited.

<a id="bounded-triangular-factorization"></a>
## The bounded invariant-corner formula and its source proof

Let \((\mathcal N,\sigma)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(0<\pi<1\) be a projection with \(T\pi=\pi T\pi\) for \(T\in\mathcal N\).
Put \(\alpha=\sigma(\pi)\), \(\sigma_\pi=\alpha^{-1}\sigma|_{\pi\mathcal N\pi}\), and \(\sigma_{1-\pi}=(1-\alpha)^{-1}\sigma|_{(1-\pi)\mathcal N(1-\pi)}\).
Writing
\[
 T=\begin{pmatrix}A&B\\0&D\end{pmatrix}
\]
relative to \(\pi\oplus(1-\pi)\), equation (2.60) gives
\[
 \Delta_\sigma(T)
 =\Delta_{\sigma_\pi}(A)^\alpha
  \Delta_{\sigma_{1-\pi}}(D)^{1-\alpha}.
 \tag{1}
\]
The diagonal corners need not be injective or invertible, and their determinants may vanish.

For completeness, the following is the source's proof restricted to bounded operators, not a new project proof mechanism.
The exact factorization is
\[
 \begin{pmatrix}A&B\\0&D\end{pmatrix}
 =\begin{pmatrix}1&0\\0&D\end{pmatrix}
  \underbrace{\begin{pmatrix}1&B\\0&1\end{pmatrix}}_{V}
  \begin{pmatrix}A&0\\0&1\end{pmatrix}.
 \tag{2}
\]
Here each diagonal unit is the unit of its corner.
The bounded invertible operator \(V\) has inverse \(\begin{pmatrix}1&-B\\0&1\end{pmatrix}\), and the unitary \(J=\operatorname{diag}(1,-1)\) satisfies \(JVJ=V^{-1}\).
Unitary invariance gives \(\Delta_\sigma(V)=\Delta_\sigma(V^{-1})\), while multiplicativity gives \(\Delta_\sigma(V)\Delta_\sigma(V^{-1})=1\).
Both determinants are finite and positive, so \(\Delta_\sigma(V)=1\).
The direct-sum spectral formula gives
\[
 \Delta_\sigma(\operatorname{diag}(A,1))=\Delta_{\sigma_\pi}(A)^\alpha,
 \qquad
 \Delta_\sigma(\operatorname{diag}(1,D))=\Delta_{\sigma_{1-\pi}}(D)^{1-\alpha}.
\]
Multiplicativity in (2) proves (1), including zero determinants, without forming \(A^{-1}\) or \(D^{-1}\).
Taking logarithms yields an equality in \([-\infty,\infty)\); boundedness rules out \(+\infty\), so no undefined difference of infinities occurs.

<a id="block-trace-weights"></a>
## Several coordinate blocks and normalized traces

Let \((\mathcal M,\tau)\) be finite with faithful normal tracial state, and give \(M_q(\mathcal M)\) the state \(\sigma=\operatorname{tr}_q\otimes\tau\), where \(\operatorname{tr}_q=\operatorname{Tr}_q/q\).
If a bounded \(T\in M_q(\mathcal M)\) is block upper triangular with positive diagonal sizes \(j_1,\ldots,j_r\) summing to \(q\), the projection onto the first coordinate block is \(T\)-invariant.
Iterate (1) in the remaining corner.
The normalized corner trace on a block of size \(j_b\) is \(\operatorname{tr}_{j_b}\otimes\tau\), and its ambient trace weight is \(j_b/q\).
The successive remaining-corner weights telescope to these ambient weights, giving
\[
 \log\Delta_{\operatorname{tr}_q\otimes\tau}(T)
 =\sum_{b=1}^r\frac{j_b}{q}
   \log\Delta_{\operatorname{tr}_{j_b}\otimes\tau}(T_b),
\]
or, equivalently,
\[
 q\log\Delta_{\operatorname{tr}_q\otimes\tau}(T)
 =\sum_{b=1}^rj_b\log\Delta_{\operatorname{tr}_{j_b}\otimes\tau}(T_b).
 \tag{3}
\]
For one block this is immediate.
Every weight is positive; a zero diagonal determinant makes both sides of (3) equal to \(-\infty\).
No block-scaling limit, upper-semicontinuity argument or finite random-matrix approximation is needed.

<a id="monic-block-identity"></a>
## Direct specialization to a monic word linearization

Use the [word-chain construction](../../../ledger/Yin_L_F0058_v2.md#exact-linearization) and its [bounded determinant transfer](../../../ledger/Yin_L_F0061_v2.md#linearization-transfer), with the normalization used for the [monic constituents](../../../claims/Yin_C_F0186_v46.md#blocks).
Only their algebraic linearization and block construction are used here, not a random-matrix limit or Brown-measure convergence theorem.
Let \(P\) be a scalar noncommutative polynomial, let \(s=(s_1,\ldots,s_d)\) be a bounded tuple in \(\mathcal M\), and let
\[
 u(w):=\log\Delta_\tau(P(s)-w),\qquad
 M(w):=\operatorname{diag}(P(0)-w,I_{q-1}).
\]
The word-chain pencil has the form
\[
 L(w;s)=M(w)\otimes1+\sum_a A_a\otimes s_a,
 \qquad q\log\Delta_{\operatorname{tr}_q\otimes\tau}(L(w;s))=u(w).
\]
This transfer is algebraic: the auxiliary pivot and the two Schur elimination factors are unit triangular, hence have determinant one by the same triangular argument.
When \(q=1\), the auxiliary corner is absent and the transfer is immediate, without a trace on a zero-size matrix algebra.
For \(w\ne P(0)\), put \(B_a(w)=M(w)^{-1}A_a\) and \(K(w)=I_q\otimes1+\sum_aB_a(w)\otimes s_a\).
Suppose a unitary channel basis puts all \(B_a(w)\) into a common block upper triangular form, with diagonal tuples \(B^{(b)}(w)\) of sizes \(j_b\).
Define
\[
 \mathbf L^{(b)}(w):=I_{j_b}\otimes1+\sum_aB_a^{(b)}(w)\otimes s_a,
 \qquad
 f_b(w):=j_b\log\Delta_{\operatorname{tr}_{j_b}\otimes\tau}(\mathbf L^{(b)}(w)).
\]
Since \(L=(M\otimes1)K\), bounded multiplicativity and \(q\log\Delta(M\otimes1)=\log|P(0)-w|\) give
\[
 \begin{aligned}
 u(w)
 &=\log|P(0)-w|+q\log\Delta_{\operatorname{tr}_q\otimes\tau}(K(w))\\
 &=\log|P(0)-w|+\sum_{b=1}^r f_b(w).
 \end{aligned}
 \tag{4}
\]
Thus (4) holds at every such parameter, including the value \(-\infty\), not merely almost everywhere.
A zero coefficient tuple gives an identity diagonal block and contributes zero.
The factors \(j_b/q\) belong to the normalized whole-matrix formula; \(f_b\) already contains \(j_b\), and the outer factor \(q\) in the scalar determinant transfer cancels the denominator.
Neither irreducibility nor freeness of the bounded tuple is needed for this deterministic identity.
Only the constant matrix \(M(w)\) is inverted in this normalization; no evaluated diagonal pencil is inverted.
At \(w=P(0)\) this monic normalization is undefined, although the invariant-corner formula (1) remains valid for every bounded triangular operator.

## Inspection limits

The responding agent read the source proposition and its complete proof and checked the word pivot, the monic constant factor, the unitary change of basis, all trace weights and the extended-log case.
A separately organized source-and-normalization inspection, outside substantive proof development and without development dialogue or previous R conclusions, also checked source pp. 1, 3, 7 and 22-23 and the same algebraic specialization.
Both inspections use bounded multiplicativity as the already checked input; they do not re-audit the unbounded extension.
These are source-level inspections and a direct normalization check, not a formal review of a whole project proof.
This unit selects no new proof for a project Claim, changes no Task decision, and certifies no other part of a Brown-convergence argument.

<a id="affiliated-logarithms"></a>
## Positive logarithms of affiliated operators

For the group-ring determinant question the main agent for Yin separately inspected [the same author edition, pp. 3–7](../../../literature/pdf/HS07--author.pdf#page=3), on 13 December 2026 UTC.
This reading covers Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6, including the fraction calculation and the product and sum arguments at the scope used below.
It does not enlarge the scope of the earlier independent inspection of bounded triangular matrices.

Let \(M\) be finite with a faithful normal tracial state \(\tau\).
In its affiliated algebra write \(M^\Delta\) for the operators \(T\) with \(\tau\log^+|T|<\infty\), taking the positive part of the logarithm to vanish at zero.
Here the determinant \(\Delta(T)=\exp(\tau\log|T|)\) counts the entire kernel and can vanish.
In particular on a square unit of \(M^\Delta\) both logarithmic parts are integrable.
Indeed \(T\) and its affiliated inverse then have finite positive parts, and by polar decomposition the spectral law of the absolute value of the inverse is the reciprocal of the original law.
Conversely when \(T\in M^\Delta\) and \(\Delta(T)>0\), there is no kernel, the range is dense by finiteness, and the same calculation puts \(T^{-1}\) in \(M^\Delta\) with determinant \(\Delta(T)^{-1}\).
This is the use of [Lemma 2.3](../../../literature/pdf/HS07--author.pdf#page=4).

[Lemma 2.4](../../../literature/pdf/HS07--author.pdf#page=5) characterizes this class by bounded fractions \(T=AB^{-1}\), or equally \(T=C^{-1}D\), with positive denominator determinants.
For the right fraction one can take \(B=(1+|T|^2)^{-1/2}\), \(A=TB\).
Its denominator has finite logarithm since the integrand \(\log(1+t^2)\) is bounded by \(\log2+2\log^+t\).
Conversely take a positive denominator by polar decomposition.
The form bound on \(B^{-1}A^*AB^{-1}\) by \(\|A\|^2 B^{-2}\) and monotonicity of the logarithm give integrability.
In the last inequality for \(\tau(\log(1+B^{-2}))\) on [p. 6](../../../literature/pdf/HS07--author.pdf#page=6), the term printed as \(-2\Delta(B)\) must read \(-2\log\Delta(B)\), by the preceding equality with \(-2\tau(\log B)\).
This is finite by the denominator hypothesis.
Taking adjoints gives the other side.
The particular polar fraction gives \(\log\Delta(T)=\log\Delta(A)-\log\Delta(B)\) by scalar spectral integration.
For general choices \(CA=DB\), so [bounded multiplicativity](../FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) proves equality of the two ratios and independence of the fraction, even for zero numerator determinant.

[Propositions 2.5 and 2.6](../../../literature/pdf/HS07--author.pdf#page=7) therefore give a ring and multiplicativity on it.
For \(S=C^{-1}D,\ T=AB^{-1}\), first write \(DAB^{-1}=E^{-1}F\) by the fraction criterion, then \(ST=(EC)^{-1}F\).
The fraction ratios give \(\Delta(ST)=\Delta(S)\Delta(T)\).
For addition use \(S+T=C^{-1}(DB+CA)B^{-1}\).
As [R456](../../reviews/Yin_R_A0456_v1.md#finding) also observed, the proof of Proposition 2.6 on p. 7 prints \(S,T\in M\) at this step, where Lemma 2.4 gives the necessary fractions for \(S,T\in M^\Delta\).
The involution preserves the class by the common singular-value law of \(T\) and \(T^*\).
The same assertions hold with the matrix trace summed on the diagonal, by applying the normalized formula and raising the determinant to the matrix size.
Membership of a finite matrix is equivalent to membership of its entries, by cutting with matrix units in the ring and adding the corners back.
These statements use no convergence of formal Laurent series and no positive determinant bound for group-ring matrices.
