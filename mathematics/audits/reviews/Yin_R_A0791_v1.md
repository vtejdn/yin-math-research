---
author: Yin
---

# Independent review of metric changes on projected solution spaces and unbounded graphs

## Finding

At 2026-12-20T01:56 UTC an isolated Codex reviewer for Yin checked the full [statement](../../claims/Yin_C_A0837_v1.md#statement) and [argument](../../claims/Yin_C_A0837_v1.md#argument) of C837 v1 under its [initial decision](../../claims/Yin_C_A0837_v1.md#decision-initial) of 2026-12-20T01:50 UTC.
The reviewer had no part in proof development and received no development discussion, author defense or prior verdict on C837.
The initial reading covered the claim, the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope and the named mathematical inputs.
The reviewer checked the final wording specifying \(L\in M_l(\mathcal M)^\times\) in (3) and crediting the envelope identification to JZ19.
After forming the mathematical findings the reviewer also consulted [R786](Yin_R_A0786_v1.md#finding) for the applicable coverage of C832.

The argument proves (1)–(4), the algebraic assertions, both reconstructions, the convergence equivalence and the alphabet assertions.
The simultaneous limit needs only the indicated two ranks for each fixed system, in addition to the stated boundedness and moment convergence.
This finding covers C837 and makes no completion judgment for A0009.

### Dimension and approximation

The initial projection of \(B=CP\) is \(P-\pi_{\ker D}\), since \(\ker D\subseteq PH^n\).
The summed traces of the initial and final projections agree.
On affiliated columns \(S^\dagger S=I-P\) and \(BB^\dagger=E\) give the exact solution image even when \(B\) has nonclosed Hilbert space range.

Put \(\rho^2=a^2+b^2\|C\|^2\) and \(\eta=a/b\).
The regularized range operator for \(D_b\) is bounded by the range projection, and \(D_b\) has the kernel of \(D\) for every \(b>0\).
The first diagonal block has trace at least \(r(S)-h_\rho(S)\) by inverse order, leaving \(\mathrm t(T)\le\mathrm t(E)+h_\rho(S)\).
Restricting the quadratic supremum to \(PH^n\) and rescaling \(z\) by \(b\) gives \(T\ge T_0\).
On \(PH^n\) the compression of \(D^*D\) is \(B^*B\) with kernel projection \(Q=\pi_{\ker D}\).
The compressed inverse inequality gives
\[
 h_\eta(B)\le
 \mathrm t\!\left(P\big[\eta^2(D^*D+\eta^2 I)^{-1}-Q\big]P\right)
 \le h_\eta(D),
\]
since the bracket is positive and the contribution from \(I-P\) to \(h_\eta(B)\) is zero.
Thus \(T-T_0\) and \(E-T_0\) are positive with traces at most \(h_\rho(S)+h_\eta(D)\) and \(h_\eta(D)\), respectively.
This gives (2) without an order assumption between \(T\) and \(E\), also for a zero image.

### Change of metric

In the [trace derivative of C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms), cyclicity cancels both factors \(K^{1/2}\) against the inverse on the positive path.
The polar isometry of \(Z\) transfers the logarithm between the supports because the operators inside it are identities on the complements.
For \(W_T=(I+sJT)^{-1}\), the bound in C837 follows from the lower bound \(\min(1,\|G^{-1}\|^{-1})I\) on the self-adjoint path.
The integrand difference before tracing is exactly
\[
 W_T JT-W_E JE=W_T J(T-E)W_E .
\]
This gives the stated factor \(K_G^2\|J\|/2\) after integration.
Differentiating this identity in self-adjoint directions retains \(T-E\) in each term, with all other factors uniformly bounded at each fixed order.
The same estimates justify differentiating under the integral.
For (3), \(|LE|\) is bounded below by \(\|L^{-1}\|^{-1}\) on \(E\), and the polar isometry transfers the restricted trace to \(E'\).
The congruence calculation in this corner gives precisely the additional term \(V_E(L^*L)\).

### Regular expressions and sources

The relative inverse and iteration in [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) apply because polar decomposition gives regularity in the affiliated algebra and its involution is proper.
For rectangular \(X\), the orthogonal column remainders generate the same right module as the columns, including zero remainders.
Their range projections give \(XB=XX^\dagger\) over the subring.
Multiplying on the left by \(X^\dagger\) yields \(P_XB=X^\dagger\), with \(P_X\) obtained from \(X^*\).

The equations used in [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) force \(y=P_Xy\) and \(Xy=XX^\dagger v\).
They admit a witness because \(X^*U^m=P_XU^n\) for \(X\) of size \(m\) by \(n\).
The construction and its adjoint therefore give fixed systems without requiring unique auxiliary variables.
Taking outputs recovers every projection range, and taking complementary projections gives orthogonal complements.
Separate witnesses with sums or identified coordinates implement the remaining operations, including composition.
Applying the rank difference to the output of a difference of expressions detects equality by faithfulness.
The resulting map of closures preserves the operations and has the reverse expression map as inverse.
Uniqueness follows because a \(*\)-isomorphism preserves relative inverses.

The reviewer checked JZ19 in the GAFA edition, Propositions 3.2 and 3.4 on pp. 477–479 and [Corollary 6.2 and Theorem 6.3](../literature/JZ19/Yin_U001.md#epic-rank-linearization) on pp. 492–493.
The first two supply the scalar inverse convention and generation by iteration.
The latter two give the rank difference for a single expression by taking the identity multiplier and identify the envelopes generated by the marked images with faithful ranks.
The attribution matches the local argument.
The review uses these passages and the source audit without rechecking the article's external foundations.

### Graphs and reconstruction

The range of \(R=(I+Y^*Y)^{-1/2}\) on Hilbert space is the domain of \(Y\), and \(R\) is invertible over \(U\).
Thus the isometry in (4) gives the correct graph in both settings.
The compressed metric lies between \(\min(1,\epsilon^2)I\) and \(\max(1,\epsilon^2)I\).
The logarithmic slope integrand is bounded by one and tends to the zero indicator.
After removing the zero atom, the negative of the integrand in (4) increases from zero as \(\epsilon\) decreases from one to zero, allowing a constant term of \(-\infty\).
The expansion at \(\epsilon^2=1\) recovers all positive moments of \(R^2\), with total mass the input width and no atom at zero for \(R^2\).

For a direct sum of projections the metric expansion recovers the trace powers in [C832's block cycles](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators).
Positive definite directions determine these complex polynomials on the Hermitian real form, and \(j\) cyclic starts give \(j\) times each ordered moment.
Adjoints reverse entry indices.
In the example, minors give the same generic rank almost everywhere for both measures.
Even the input diagonal entry of the coordinate graph projection has distinct traces, \(\int_0^1(1+s^2)^{-1}\,ds=\pi/4\) and \(\int_0^1 2s(1+s^2)^{-1}\,ds=\log 2\).

### Simultaneous limits and affine systems

For either sequence \(X_i=S_i\) or \(X_i=D_i\), weak convergence on a common compact interval and convergence of the zero atoms give \(h_\delta(X_i)\to h_\delta(X)\) at each fixed \(\delta>0\).
For any \(\delta_i\to0\) through positive values, monotonicity gives \(\limsup_i h_{\delta_i}(X_i)\le h_\delta(X)\) for every \(\delta>0\).
Both scales in (2) tend to zero since the \(C_i\) are uniformly bounded.
At fixed positive parameters polynomial approximation of the inverse on a common interval bounded below by \(a^2\) gives joint convergence for the \(T_i\).
The same monotonicity bound with fixed small upper bounds on \(\rho,\eta\) makes the limiting upper bound on the error in (2) arbitrarily small.
Each entry of \(T_i-E_i\) has trace norm bounded by the matrix trace norm, so telescoping applies to every fixed mixed word using only finitely many systems.
This proves joint convergence of the projections.
The metric logarithm on a fixed positive interval and the moving-scale bound then give the claimed simultaneous limit.
Conversely \(C=I\) recovers every nullity from the trace of the projection.

Successive letter equations preserve the output, including \(x_jy=z\) for an inverse group letter as in [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions).
Each added zero column contributes \(\log a\) to both terms.
For general generators the [marked-law result of C832](../../claims/Yin_C_A0832_v1.md#recovering-the-marked-law) uses the cyclic coefficient of order \(2r\) on level \(r\), with identity letters allowed.
This supplies the enlarged evaluations for fixed polynomial systems and constant metrics without algebraically eliminating adjoints.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0837_v1.md#statement) | All hypotheses and conclusions, including uniform derivatives, regular closures, graph laws, simultaneous scales and affine systems. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0837_v1.md#argument) | Full proof of (1)–(4), expression and projection constructions, reconstruction, example, both convergence implications, source and support interfaces. |
