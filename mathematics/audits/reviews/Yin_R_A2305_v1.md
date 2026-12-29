---
author: Yin
---

# Independent review of logarithmic losses on a spectral cut

## Finding

At 2026-12-29T13:34 UTC I found the full statement and argument of [C2337 v1 through its initial decision](../../claims/Yin_C_A2337_v1.md#decision-initial) valid at Git blob `d16103190cd7210a9733f1208ddf02a9582137bf`.
I reviewed the proposal for Yin as a separate agent with no role in its development.
I read the fixed proposal, the named inputs at the scopes below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for context, without proposer discussions or previous findings on this proposal.
The result gives necessary conditions for scaled products and leaves the torsion-free question open.

### The inequality and its strictness

Using \(R=I-\lambda(Y+\lambda I)^{-1}\) and \(\dot Y=(LY+YL)/2\) gives the displayed derivative.
The difference on the left of (6) reduces to \(\tau(QLR^2)-\tau(QRLR)\).
Inserting \(Q+(I-Q)\) between the two resolvents cancels the diagonal terms by cyclicity, and the two off-diagonal weights can both be shifted by \(d\).
This gives precisely the two positive contributions in (6).
For fixed regularization, uniform spectral bounds on \(Y\) give integrable majorants with respect to \(d\lambda/\lambda\).
Integrating the scalar resolvent difference gives the final logarithm minus the initial logarithm, while \(R(I-R)\) integrates to \(I\).

Finiteness makes the polar parts of the injective factors unitary, so the product and its adjoint are injective.
After alignment, contractivity gives \(D,E\ge P^2\).
In \(P(D+\epsilon I)^{-1}P\) the middle factor between \(B\) and \(B^*\) is \(A^*A(A^*A+\epsilon I)^{-1}\uparrow I\).
Normality gives trace norm convergence, and the omitted terms in \(Y(1)\) have combined norm at most \(2\sqrt\epsilon+\epsilon\).
At each fixed logarithmic floor the trace against \(Q\) converges by uniform polynomial approximation and the common norm bound.
Removing the floor yields an upper bound on the limsup of (7) by
\[
  \tau(Q\log E)+\tau(Q\log D)+2\tau(Ql).
\]
Here the second term follows by monotone convergence with a constant shift and the third by uniform convergence on \(Q\).
Both logarithmic terms are bounded above, so nonnegativity in (7) forces both to be finite and proves (1).

If \(Q\) fails to reduce \(D\), it also fails to reduce \((I+D)^{-1}\).
The projections \(\Pi\) with \(t<e^{-T}\) increase to \(I-Q\), so one has a nonzero off-diagonal block and a gap in \(L\) tending to \(2\log(e^{-T}/t)>0\).
Changing the two powers on a projection of trace \(\beta\) changes their sandwich by a sum of two terms of range trace at most \(\beta\) each.
The resolvent identity preserves the bound \(2\beta\) on the range trace of the difference of inverses.
Both inverses are contractions, so the error in \(L^2\) is at most \(2\sqrt{2\beta}\), uniformly even when the powers have large norm.
Injectivity makes \(\beta\) arbitrarily small, and with the cut fixed the modified powers converge uniformly to the identity.
This proves the joint limit at \((1,0,0)\), hence a fixed positive lower bound on \(\rho\|QR\Pi\|_2^2\) on a rectangle of positive measure for all small \(\epsilon\).
The same limsup bound therefore gives strict inequality.

If \(Q\) reduces \(D\), the increasing limit above shows that it reduces \(E\), and the reverse follows by exchanging the aligned factors.
On a nonzero corner \(Q\), the normalized restricted trace and the bounds \(D,E\ge e^{-2T}Q\) there allow the bounded FK52 formula on \(E=PD^{-1}P\), giving equality.
The zero corner is immediate.
The singular laws of \(A,B^*\) give the two factor depths, so C1327 (2) applies with its normalized trace and gives \(\delta_T\ge0\).
The difference \(B_T-\delta_T=\tau(Ql)-\tau(Q(h_T+k_T))\) preserves strictness and vanishes in the reducing case since neither depth is then clipped on \(Q\).
The closed upper cuts include the boundary atom and generate the spectral algebra of \(P\).

### Conditional losses and scales

The strict tails agree with the aligned projections in C2324 (3).
Rational levels decreasing to \(s\) give jointly measurable monotone versions by normality.
Integrating over the open lower cut and reversing the second split gives the signed identity in (3).
The positive part is bounded by each probability.
When \(D\) commutes with \(P\), the corner identities exhaust the support and give commuting depths with \(h+k=l\).
On \(l>T\) the two split events cover the space there, so their conditional probabilities sum to at least one almost everywhere for each split, sufficient by Fubini.
Conjugation by \(V\) takes \(P,D\) to \(|BA^*|,AA^*\) in the original notation, leaving the other test available directly from \(P,E\).

The layer-one product depth has law \(l+d\) with \(d=\log r\).
Its clipped increase is bounded by \(d\) and converges to \(d\) almost everywhere, so the two marginal loss assumptions give \(\delta_{0,T}-\delta_{1,T}\to d\).
This proves (4) using (2) in both layers.
The positive-part integral is at most \(2\int_0^{T/2}\min\{j(s),\nu(0,e^{-T})\}\,ds\), which would vanish for integrable \(j\).

With the stated tail bound, discarding the deep tail and then the points with \(w<2\gamma\) costs at most \((M/C+2\gamma M)/T\) in the signed integral.
Thus the retained mass is at least \(d/(4T)\), and monotonicity on the last \((1-\gamma)T\) forces excess at least \(\gamma/(1-\gamma)\) at \(\gamma T\) on that same set.
This gives both inequalities in (5) for every sufficiently large \(T\) and \(j(s)\ge\gamma^3/s\) upon setting \(s=\gamma T\).
In the C2324 example the even and odd numerators of \(p_n\) over \((n+a)(\lfloor n/2\rfloor+a)\) are \(a\) and \(a-1\).
The resulting tail is \(O(1/T)\), and subtraction gives \(p_{m-1}-p_m=2s_{2m}-s_m\), matching both positive marginal laws.
The product depths differ by one pointwise and \(s_n/p_n\le2/a\) bounds both layer-zero probabilities by \(1/2+1/a\), establishing the claimed optimality.

### Source scope

I found no missing substantive source input.
I used the recorded FK52 finite-tracial adaptation for bounded invertibles without reopening the original proof and checked the cited project results at their indicated interfaces.
C2327 compares each factor across layers and serves only as context.
This review covers no broader dependency proofs or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2337_v1.md#statement) | Both settings, (1) through (5), equality criteria, Gram formulation, rates and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2337_v1.md#argument) | Full proof including (6) and (7), regularization, uniform strictness, conditional integrals and shell estimates. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegative cutoff defect for the two contractions in each layer. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic multiplicativity for bounded invertibles in a nonzero finite tracial corner. |
| [Finding](#finding) | [C2324](../../claims/Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Scaled laws and loss assumptions, aligned conditional tails and commuting example. |
| [Finding](#finding) | [C2327](../../claims/Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Across-layer comparison in (5) there, for context only. |
