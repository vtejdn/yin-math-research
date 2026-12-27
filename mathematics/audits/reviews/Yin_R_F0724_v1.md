---
author: Yin
---

# Common directions and one Gaussian tuple at a fixed level

## Finding

At 2026-12-27T08:51 UTC a separate agent for Yin independently checked the full statement and argument of [the candidate](../../claims/Yin_C_F0720_v1.md#statement) dated 2026-12-27T08:47.
The reviewer had no part in development and received the fixed candidate, the scoped mathematical inputs and the review instructions, without development discussion or prior findings.

**Verdict.** The incidence assertion, the conditional derivative implication and the pointwise corner estimate hold at the stated scope.
I found no outstanding proof gap.
In condition 1, (1) is required on successful marks and (3) is an identity of the observations in the center and leaf indices.
In particular (3) must hold for the chosen \(i_0\) and every \(l\in J\), even without a successful edge between them.
An application establishing (3) only on successful marks would leave the passage from (2) to (7) unjustified.

### Simultaneous incidence and the menu

Freeze the allowed centers and vectors in the independent data.
After discarding the high degrees, at least \(3cnb_n/4\) successes remain, each leaf contributing at most \(4b_n\).
Discarding leaves with fewer than \(c_1 b_n\) successes costs at most \(c_1nb_n\), giving the asserted count for small \(c_1\).
For a proposed independent list of length \(j\) with \(|H_B|<c_2n\), conditioning on its distinct edges being marked leaves expected count at most \(c_2 b_n\) on the other edges from \(H_B\).
Summing the probabilities of the required marks over lists contributes at most \(n^j(b_n/n)^j=b_n^j\).
Choosing \((e-1)c_2<c_1/4\) leaves exponential decay in \(b_n\) even after summing through \(d\), including the empty list.
Markov's inequality controls the discarded leaf count before selecting any successful subgraph.

For each remaining leaf separately, the hit count has variance at most its mean, and taking \(Kc_1\) sufficiently large compared with \(m_0\) gives the claimed hit probability.
Conditional on the hit positions, fixing any \(j\) proposed basis entries leaves \(m_0-j\) independent draws.
A set covering less than half the successful centers contains these draws with probability at most \(2^{-m_0+j}\).
The union over positions thus allows selection by maximum volume, whose coefficient bound follows by replacing each basis column in the span.
Averaging the leaf count uses no independence across leaves.
If the common draw works on \(\gamma n\) leaves, there are at least \(\gamma c_2n^2\) incidences with allowed indices.
At least \(\gamma c_2n/2\) indices therefore occur on at least \(\gamma c_2n/2\) leaves each.

One can retain only the allowed centers among the draws.
The incident count cap follows by a union over at most \(2^n\) sets of mean incident count at most \((K+1)n\).
For \(u_{i_0}\ne0\) each basis is nonempty, so the subset of basis edges records both the leaves and their lists.
For \(u_{i_0}=0\) one may encode each selected leaf by any one incident hit and use \(Z=0\), including when the sampled span has rank zero.
Each coefficient column for a label and a replacement variable uses just the incident records and the fixed data.
The same span works for every label, with error at most \(dM\) per leaf.

### The derivative implication

In the [filter estimate used by the transfer](../../claims/Yin_C_F0639_v1.md#transfer), take one vector, a fixed number of real row parameters, singular index \(l_n\) and threshold \(e^{40g_0}\).
The restricted matrix is linear in those parameters and fixed as a family before probing.
The premise in (7) is stronger than the required image bound \(e^{38g_0}\).
The exceptional probability after the menu union is bounded by \(\exp(O(n)+(O(1)-l_n/2)g_0)\) apart from the Gaussian norm tail.
Here \(l_ng_0\ge n(\log n)^3\).
Removing at most \(l_n-1\) right singular directions and imposing the kernel of the component in \(Z\) gives the codimension required in (4).
For the cited sparse forcing example one needs its solution and translation hypotheses and \(k+1\le\min(m_n,|O_1|-\dim\mathcal E)\) for \(k=l_n+\dim Z\).
Its extra logarithmic cost is \(O((\log n)^2+(k+1)\log n)=o(g_0)\).

The distance for the proposed rows is at most \(d\sqrt n M/t\) by (2) and (3), hence at most \(e^{22g_0}\) for the stated choices of \(t\).
Equation (4) gives \(e^{50g_0}(n+e^{22g_0})\le e^{75g_0}\) at the tuple.
The common coefficients in condition 2 work inside the sum over occurrences, giving \(e^{76g_0}t\) for (5).
When \(\sigma_p=0\), \(M=0\) and the same event works for every \(t>0\).
Taking the infimum forces the value to vanish without assuming that any \(p_\alpha\) vanishes.

Block diagonality and the exchange matrix put one group of each orientation into every summand, with the remaining groups supplied once by \(p_\alpha\).
Fixing a largest coefficient and extracting one variable retains that coefficient in the remaining polynomial.
At each induction step the conditional disk has probability at most \(ne^{-2g_0/(2s)}\) outside the preceding exception.
The union for this step uses only the polynomially many preassigned scalar polynomials, since \(J,Z\) do not occur in (5).
Thus the coefficient estimate also excludes a nonzero polynomial when the right side is zero.
The factor \(n^{2s}\) on the unit balls fits the exponent.
Neither probability estimate conditions on comparison success.

The identity \(H^{\mathsf T}\mathcal J=\mathcal J\Phi(H)\) puts the multipliers in the stated order.
Active support on both sides restricts the two terms to \(X\) and \(X^{\mathsf T}\) by the real insertions.
Transposing the second scalar reverses the site units and gives \((C^-)^{\mathsf T}\).
The chain rule with fixed coefficients gives (6) after summing over sites, since coordinate tests bound \(\sigma_p\) by the norm.
Linearity permits imposing support on the sum, and polarization requires the same final direction for every part.

### Pointwise comparison and limits

Keep common inputs, coefficient values, masks and border width, with invertibility at the compared corners.
The changes at each primary center are supported in its channel rows and columns, giving the fixed rank bound even before restricting to Boolean parameters.
The coefficient of a rank-one addition in the determinant has the same degree bound in these parameters by column expansion.
Multiplication of \(s\) cofactors therefore gives the stated uniform degree for each coefficient of \(\Delta^s p_X\).
For a positive maximum \(A\) of their moduli the Fourier and box argument retains a grouped cube where one coefficient is at least \(A/C\) in modulus throughout.
The inverse polynomial lower bound in the group length dominates the coincidence loss.
Maximizing the determinant there gives \(A\le C|\Delta_{\rm base}|^s\sigma_{p,{\rm base}}\).
For \(A=0\) this holds on any grouping.
Polynomially bounded probes cost only a polynomial factor in the evaluation.
The finite choices allow a positive section with the same base and strings.

The [Boolean estimate underlying the derivative calculation](../../claims/Yin_C_F0570_v1.md#statement) is linear in the corner maximum on its prescribed directions.
In [(8) of the derivative calculation](../../claims/Yin_C_F0664_v1.md#derivative) both \(M_1\) and \(|p(N)|M_0\) are bounded by a polynomial times the base coefficient norm, including when both vanish.
The direction and division costs \(e^{o(g_0)}\) give the required relative bound under the stated prescriptions.
Vanishing on Boolean corners alone would give no such conclusion for unrestricted derivatives.

I checked the cited results at the interfaces below and found no missing source input for this implication.
Earlier results are used at their stated scopes without a new audit of their full proofs.
Verifying the operator hypotheses for a new array, obtaining an integrated area estimate and completing the Task lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0720_v1.md#statement) | All hypotheses, the common menu and the conditional conclusions at one prescribed level. |
| [Finding](#finding) | [Sampling the centers](../../claims/Yin_C_F0720_v1.md#direction) | Full argument for simultaneous incidence, basis selection, averaging, prediction and enumeration. |
| [Finding](#finding) | [Derivative statement and contraction](../../claims/Yin_C_F0720_v1.md#derivative) | Conditions 1–3, the scalar bound, active compression, linear combinations and polarization. |
| [Finding](#finding) | [One tuple](../../claims/Yin_C_F0720_v1.md#probe) | Complete proof of (7), the row substitutions, the zero norm case and scalar coefficient recovery. |
| [Finding](#finding) | [Primary corners](../../claims/Yin_C_F0720_v1.md#corner) | Full fixed-level argument through the relative Boolean derivative estimate. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations under Axis B as context only. |
| [Finding](#finding) | [Positive returns](../../claims/Yin_C_F0716_v1.md#statement) | Common replacement, count hypothesis and positive probability regime. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0716_v1.md#menus) | Incident records and common alternatives available before testing success. |
| [Finding](#finding) | [Mark bounds](../../claims/Yin_C_F0716_v1.md#argument) | High leaf degrees, exchange count and the incident cap with a larger fixed sampling constant. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0698_v1.md#inverse) | Actual border, active insertions, initial site coordinates and fixed derivative coefficients. |
| [Finding](#finding) | [Multilinear tests](../../claims/Yin_C_F0655_v1.md#polynomials) | Group identifications, occurrence derivatives and norm control by polarization. |
| [Finding](#finding) | [Sparse forcing](../../claims/Yin_C_F0718_v1.md#operator) | Hypotheses and losses of (5) for the example of (4). |
| [Finding](#finding) | [Paired insertion](../../claims/Yin_C_F0694_v1.md#bilinear) | Transpose and site order in (18) for the supported sum. |
| [Finding](#finding) | [Uniform transfer](../../claims/Yin_C_F0655_v1.md#transfer) | Single-tuple use of (13)–(14) with a fixed number of row parameters. |
| [Finding](#finding) | [Filter parameters](../../claims/Yin_C_F0639_v1.md#transfer) | Thresholds, unbounded weights and exceptional probability in the invoked filter. |
| [Finding](#finding) | [Positive primary cube](../../claims/Yin_C_F0664_v1.md#positive) | Common fixed-width comparisons, grouping across centers and section loss. |
| [Finding](#finding) | [Maximum grouping](../../claims/Yin_C_F0624_v1.md#selection) | Degree, lower density and determinant maximization for the coefficient list. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0664_v1.md#derivative) | Product rule in (8) and conversion of the prescribed leaf sum under the two-orientation identity. |
| [Finding](#finding) | [Boolean bound](../../claims/Yin_C_F0570_v1.md#statement) | Linearity of (1) for the admissible directions, including at a zero maximum. |
