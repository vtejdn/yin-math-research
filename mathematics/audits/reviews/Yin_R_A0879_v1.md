---
author: Yin
---

# Fixed sizes and linear growth of a one-sided Fox derivative

## Finding

At 2026-12-20T10:02 UTC I completed an initial independent review for Yin of the [statement](../../claims/Yin_C_A0921_v1.md#statement) and [argument](../../claims/Yin_C_A0921_v1.md#argument) in the revision registered at 2026-12-20T09:58 UTC.
I was given the open claim, the applicable rules and human scope, its mathematical inputs and the relevant Task contracts.
I worked in a separate context outside proof development, with no proposer discussion, defense or earlier review of this claim.
I checked the full argument and the dependencies at the uses below.

**The stated conclusions (1)–(4) hold.**
There is one ambiguity in the introduction to (5).
For arbitrary \(D\), “as in (2)” can refer only to the size, budget and zero augmentation of the inputs.
The proof gives (2) after the subsequent choice of \(D\) realizing the required rank.
Indeed if \(D=0\), (5) gives convergence to zero in measure.
For each \(j\) its normalized tails at \(1/j\) are then below \(1/j\) for all \(n\ge N_j\), with \(N_j\ge j^2\) strictly increasing.
Taking \(s_n=n/j\) on \([N_j,N_{j+1})\) precludes (2) whenever the proposed limit is positive.
Such data already occur for the trivial representation of \(\mathbb Z\) with the cocycle \(b(h)=h\).
This does not affect the existential assertion in (2).

### Column and limits

The [one-sided word rule](../../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) gives bounded relation rows on the weighted coordinates since every \(p(s)>0\).
The meet \(K\) of their kernels imposes precisely descent, including redundant inverse marks.
By the [inverse on supports](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the inner module is \(L_u U\) with projection \(L_uL_u^\dagger=K-P\).
Thus \(B=PB+L_uT\), and \(T=0\) for harmonic data.
The polar part of \(PB\) lies in \(P\) on the left and gives the weighted columns of \(a\), so \(\sum_s p(s)a(s)^*a(s)=q\).

Before evaluation \(L^*L=\sum_s p(s)(2I-s-s^*)\) has length at most one even for independent marks.
The bound \(\|L\|\le2\) permits the C920 polynomial of index \(n-1\) and \(\lambda=1/4\).
The length is at most \(n\) and \((n-1/2)2/(2n-1)=1\), also for \(n=1\).
Moving the polynomial to the left of \(L\) kills its derivative by augmentation.
Its value on \(P\) is the identity and its product with \(L_u\) intertwines the two polynomial arguments, proving (1).
The normalized inner error has norm at most \(\|T\|/n\) for bounded \(T\).
For affiliated \(T\) the same estimate on a fixed truncation leaves a remainder of arbitrarily small rank.
Even bounded \(B\) need not give bounded \(T\), but \(|f_{n-1}|\le1\) on \([0,1]\) bounds the normalized derivative by \(\|B\|\).
Splitting its difference from \(PB\) at any positive threshold thus works for every \(0<r<\infty\).
The squared modulus on the input side of the normalized **derivative** tends to \(B^*PB\) by continuity in measure.

### Multipliers, adjoints and ranks

Generation gives weak density in the matrix amplification.
Kaplansky approximation on the finitely many coordinate trace vectors gives a sequence converging in matrix \(L^2\) after rectangular compression.
A polynomial lift \(R\) can have large free norm.
The clipping multiplier is the identity on the represented spectrum of \(RR^*\), and the approximation error times \(\|R\|_{\rm full}\) is at most \(1/j\).
Division by \(1+1/j\) therefore gives free contractions with the same represented limit.
For \(r_{j(n)}=o(n)\), the two word lengths sum to at most \(n\) and \(h_n/n\to1\).
Zero augmentation removes the derivative of the multiplier, giving (5) for every fixed \(D\) simultaneously on all rows.

Since \(L_u^*L_u=2(I-A)\), the atom at one of \(u(h_{\rm alg})\) is precisely the common fixed projection.
Without that atom, the bounded polynomials multiplying \(\partial_b(L^*)\) in (6) tend to zero in measure, also at spectral value zero.
The factor \(\epsilon(D_j^*)\otimes I_d\) is contractive.
Writing \(\partial_K\) for the cocycle family with weighted columns \(K\), both \(r_j\) and \(\|\partial_K(D_j^*)\|\) are finite at each \(j\).
Delaying index \(j\) until both are at most \(n/j\) suffices.
The identity \(\partial_b(D_j^*)=\partial_K(D_j^*)(I_l\otimes B)\) passes the estimate to each fixed affiliated family.
Thus symmetrization halves the limit with no change in its support or increase in size.
For an infinite regular action the invariant functions in \(\ell^2(G)\) vanish, and \(d=1\) gives \(\tau(\min(1,\beta))=\tau(q)\).

With \(R_0=I_k\otimes PB\), polar equivalence gives \(r_Z(F)=k\beta\).
The residual corner in the maximal matching vanishes, hence the residual projections have disjoint central supports in the common amplification.
On each complementary cut this exhausts one side, giving the central minimum, including cuts where \(F=0\).
Since \(DR_0R_0^\dagger=DF=D\), the output support of \(DR_0\) is exactly \(DD^*\).
For \(s_n/n<\eta\), the normalized derivative tail at \(s_n/n\) dominates the limiting tail at \(2\eta\) minus the error tail at \(\eta\).
Letting \(\eta\downarrow0\) yields the full rank divided by \(k\).
Conversely, C917 (4) has harmonic input support under \(I_k\otimes q\) and two inner tails controlled by the tails of \(T\) at \(s_n/2\) with factors \(1,l/k\).
The [rank cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) therefore bound both suprema in (2), since quotient evaluation is contractive.

### Linear thresholds and simultaneous observations

The skew-adjoint path generators have norm at most \(p_*^{-1/2}\) by the weighted square identity.
The inverse letter contributes \(-u_s^*a(s)\) to the upper right derivative, so the first derivative descends even when the path itself does not.
After spectral rounding and time dilation the integer degree of each unit-vector pairing is at most \(\lfloor nj(p_*^{-1/2}+1/j)\rfloor\).
The scalar argument is valid at integer degree \(r\), since the \(2r\) disjoint intervals between alternating extrema each give a zero and contact at zero raises the total multiplicity.
Division by \(j\) and norm continuity of the derivative of each fixed word give (7).
The free norm controls all real times.
The proof supplies no conclusion about necessity of that hypothesis or failure of (3) for the larger quotient ball.

At threshold \(nt\) the two inner tails at \(n\delta/2\) vanish uniformly.
Clipping \(H\) at \(\sqrt{p_*}(t-\delta)\) leaves norm at most \(t-\delta\) after normalization and costs \(k\) copies of the discarded trace before division by \(k\).
The decreasing discarded projections include the endpoint in their limit.
For the universal column the tails of \(|PB|\) above \(t+\delta\) instead give the open lower endpoint by (1).
Monotonicity and finiteness of the trace give the superlinear conclusion.

Precomposition with \(P\) identifies each right module functional with a unique row \(C=CP\).
Bounded truncations on the right by spectral projections of \(|C|\) preserve this relation.
The bounded construction rescales by a real constant divided by \(n\), doubled after symmetrization.
At truncation \(j\) one can force norm at most \(1/j\) and error tail below \(1/j\) at threshold \(1/j\) on the single finite family \(K\).
Its limiting derivative is \(CPK=C\), so right multiplication by \(B\) proves (4) with one sequence for all rows.
Conversely the limits on the columns of \(K\) determine all limits by the same multiplication rule.
Inner cocycles have limit zero by norm convergence of both actions and multiplication with a fixed implementer, proving unique factorization through \(P U^m\).

### Sources and limits of coverage

I verified the [Fox formulas (1.2)′, (1.5)–(1.6)](../../literature/pdf/Fox53--journal.pdf#page=4) and [(2.1)–(2.2)](../../literature/pdf/Fox53--journal.pdf#page=5) in the journal edition at pp. 549–550.
The coefficients extend by linearity and act by \(u\) on the left.
In the AP18 draft I checked [Theorem 2.3.1](../../literature/pdf/AP18.pdf#page=40), [Theorem 9.1.2](../../literature/pdf/AP18.pdf#page=146) and [Propositions 9.1.6 and 9.1.8](../../literature/pdf/AP18.pdf#page=148) for density, the trace and comparison.
The maximal matching also reproduces the classical [comparison theorem, AP18 Theorem 2.4.8](../../literature/pdf/AP18.pdf#page=44) in the common square amplification.
I checked [QZ19 arXiv v1, Theorem 1.1](../../literature/pdf/QZ19--arxiv-v1.pdf#page=3) for the two-sided trigonometric frequency bound used in the local scalar proof.
I accept the density and trace inputs at statement and applicability depth and the finite tracial measure algebra properties from the cited FK86 source inspection in fixed matrix corners.
I did not re-audit the original source proofs.
No unresolved source premise was found for this argument.
This review covers the one-sided cohomology tests, with no completion assessment of [A0009](../../tasks/Yin_T_A0009_v1.md#contract) or the matrix integrality questions [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0921_v1.md#statement) | All four assertions, including the two norms, thresholds, invariant-vector hypothesis and simultaneous quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0921_v1.md#argument) | Whole argument with the arbitrary multiplier in (5) distinguished from the choice realizing (2). |
| [Finding](#finding) | [C920](../../claims/Yin_C_A0920_v1.md#decision-reviewed-ideal-graph) | Polynomial formula, uniform bound, differentiation and pointwise decay. |
| [Finding](#finding) | [C916 v2](../../claims/Yin_C_A0916_v2.md#decision-reviewed-cohomology-law) | Weighted cocycle module, harmonic quotient, polar representative and central trace normalization. |
| [Finding](#finding) | [C917](../../claims/Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs) | Rectangular formula (4), uniform tails and central rank bound at fixed sizes. |
| [Finding](#finding) | [C919](../../claims/Yin_C_A0919_v1.md#the-increments-of-ordinary-walk-energy) | Canonical implementer, walk operator and its fixed projection. |
| [Finding](#finding) | [AP18 U001](../literature/AP18/Yin_U001.md#ap18-u001) | Kaplansky density for the represented matrix algebra. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and continuous operations on affiliated matrices. |
| [Finding](#finding) | [QZ19](../literature/QZ19/readme.md#yin) | Attribution and scalar inequality at integer degree. |
