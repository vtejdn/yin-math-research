---
author: Yin
---
# Equality and stability for the determinantal entropy bound

## Finding

At 2026-12-24T10:39 UTC I independently reviewed the whole [C1634 proposal](../../claims/Yin_C_A1634_v1.md#decision-initial) dated 2026-12-24T10:36 UTC for Yin.
I worked in a separate context and took no part in developing the proof.
I inspected the fixed statement and argument, the mathematical inputs at their cited scope and the applicable standards without proposer discussions, defenses or prior findings on the proposal.
The quantitative estimate and both directions of the equality characterization pass.
This finding covers C1634 only.

### Conditioning and trace

For \(r<1\), multiplying the observed block \(JLJ-N\) on the right by \(J-2N\) gives the pattern block on \(J\), within \(r/2\) of \(J/2\).
In a finite ratio the zero-column signs cancel, and block elimination gives precisely (2).
The conditional inclusion and exclusion probabilities supply all principal minors needed for positivity of both \(L'\) and \(I-L'\) off \(D\).
The determinant test in the proof works even with zero minors since the leading term after the scalar shift is strictly positive.
For finite exhaustions the compressed signs and projections converge strongly, and the geometric tail is uniform at fixed \(r\).
This proves convergence of the inverses extended by zero and hence of each further minor for every observed pattern.
The denominator for a further list \(B\) is at least \(((1-r)/2)^{|B|}\) by the finite one-bit bounds in C1631.
Consequently one may take limits after eliminating the external observations first, even on a null history for the reference law.

For the independent Bernoulli set, the two deletion terms \(JL\) and \(J'LJ\) and the correction in (2) each factor through \(J\).
Polar decomposition and subadditivity of the dimension of closed spans give the claimed bound \(3nt\) in the [finite root trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
For \(T=L'-L\) one has \(-I\le T\le I\) and \(|T_{xy}|^2\le |T|_{xx}|T|_{yy}\).
Stationarity bounds each expected diagonal by the summed root trace of \(|T|\), so Cauchy–Schwarz bounds the expected absolute entry by \(3nt\).
This use of stationarity precedes conditioning on missing \(F\), which costs at most a factor two since \((1-t)^{|F|}\ge 1-kt\).
Column telescoping uses at most \(k^2\) such entries because all other columns in each term have norm at most one.
This verifies (3) uniformly in \(r\).

### Prediction and the limit

The actual past together with the background and priorities is precisely the information used in C1631 (4).
Each nonnegative root summand bounds twice the corresponding expected squared prediction error by the stated curvature calculation, including \(p=0,1\) by continuity.
Translation gives the bound at any fixed site.
The event \(U\) is measurable in the priorities, and on \(U\) the past at \(x\) records all bits on \(B\).
Independence therefore justifies the conditional expectation for \(p(F)\), and conditioning the square bound costs the factor \(j/\gamma^j\le k/\gamma^k\) before taking the square root.
Given the priority \(t\) at \(x\) on \(U\), outside priorities still select independent sites of density \(t\) without biasing the original data.
Thus (3) applies to both minors before restricting to inclusion of \(B\).

On that inclusion event, \(d'(B)q_x=d'(F)\) and \(0\le q_x\le1\) give the asserted bound on \(d(B)|q_x-q_0|\).
Above the cutoff \(\sqrt\gamma\) this costs \(12nk^2\sqrt\gamma\) in expectation.
Below or at the cutoff the event has weight at most \(\sqrt\gamma+e_{j-1}\) after integrating \(p(B)\) over the corresponding backgrounds.
The last substitution costs at most another \(e_{j-1}\).
The recursion covers smaller sets as well, starting with the empty minor equal to one.

Iteration gives the multiplier \(2^k-1\).
C1631 (5) applies with the original bits fixed, and bounded convergence applies separately to each finite minor, so no interchange of a supremum and a limit is needed.
The specified choice of \(\gamma\) gives the exponent \(1/(2k+2)\) in both terms with room in the proposed constant.
For zero gap one takes \(r\uparrow1\) first, and the trivial bound covers gaps above one including infinity.
Countability makes the conditional inclusion identities simultaneous.
Conversely adjoining independent priorities preserves those identities given the enlarged background, as required by C1631 (1).
These checks include projections and do not require inverses at \(r=1\).

### Sources

I checked the finite pattern, predictor, entropy and limit interfaces against the cited C1631 argument.
The scalar curvature estimate is the Bernoulli case of Pinsker's inequality.
I verified the matching natural logarithms and constant in [Can22, arXiv v2, pp. 1–2, Lemma 2, equation (3)](https://arxiv.org/pdf/2202.07198v2#page=2).
This identifies the locally proved inequality for attribution only.
The proposal omits that identification, which can be added without changing its mathematical inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1634_v1.md#statement) | All prescribed finite sets for stationary competitors with independent uniform priorities, the stated uniform estimate and equivalence at zero gap. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1634_v1.md#argument) | Whole proof including infinite observations, trace rank, conditional minor estimates, recursion, constant and singular endpoints. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite pattern and predictor formulas, identity (4), fixed-sample limit from (5) and conditional equality in (1). |
