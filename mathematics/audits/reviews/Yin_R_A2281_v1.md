---
author: Yin
---

# Independent review of the coset bounds and spectral recovery in C2313

## Finding

At 2026-12-29T11:13 UTC I checked [C2313 v1](../../claims/Yin_C_A2313_v1.md#statement) through its initial decision, Git blob `5996d0f392737b340c8378b59e821138c718370d`.
The argument establishes the full statement under the stated hypotheses.
I reviewed it as an isolated agent with no role in developing the proof.
I read the proposal, then the required C2311 v1 construction and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without proposer discussion, defenses or prior review findings.

### Moving projections and both bounds

In C2311 (8), projecting onto \(LM\) commutes with the entries over \(L\), and translation by the selected \(z\in L\) identifies the retained form over \(L\cap M\).
This works for any positive contraction over \(K_m\), including \(1-q_m(s)\), whose final compression is \(1-Q\) by disjointness of the cosets.
All compressions here are contractions and the column choices are independent of \(s\).
Deleting whole coset components drops positive summands from \(E_M(W^*W)\).
The expectation of \((1+U_i)^2\) is \(1+U_i^2\) at the \(m-b\) steps with \(E_{K_i}U_i=0\), while direct restriction at \(H_0\) cannot increase the column norm, including when \(m=b=1\).

On \(1-q_{i+1}(t_{i+1})\) the defect \(A_{i+1}\) dominates \(e^{-t_{i+1}}\).
The link error in squared norm is therefore \(O((1+t_i)^{d-l})\), uniformly \(O(t^{-12})\) along the fixed finite chain.
The multiplier \(1+U_i\) has norm at most two on the positive cut and at most \(e^{-t_i}\) on the negative cut.
Splitting \(p_{i-1}\) by left multiplication with \(q_i\) and its complement needs only the triangle inequality and bounded columns.
This proves (5) for both terminal choices of \(P\).

The identity block gives \(P V^*V P\ge P\), hence the range has trace \(\tau P\) and its loss against \(1-Q\) is bounded by (5).
Each diagonal block contributes \(2F(s)\) with the common divisor \(k\).
For (7), the squared norm after testing the identity row is bounded using \(QVPV^*Q\le\|V\|^2Q^2\le\|V\|^2Q\).
The norm error is uniform over the test contractions.
Both stated tests satisfy \(E_J X\le a\) and recover \(\tau P=2^{1-b}F(t)\) up to \(O(e^{-t})\), giving the claimed minimum in (8).

### Iteration and recovery

The scaled losses \(h^{-j-1}(h v_j-v_{j+1})\) sum to \(O(\log(1+v))\).
Thus \(v_j\ge h^j v/2\) and the accumulated error is bounded by a constant times \(v^{-6}\sum_j h^{-5j}\).
The lower bound \(c/v\) absorbs this error, and injectivity with the common law gives \(F(\infty)=0\), excluding \(D'\le1\).
On \([v_j,v_{j+1}]\) the lower bound at \(v_{j+1}\) gives exponent \(\log_h D'\).
Condition (2) therefore forces \(D=h\) and (3).
Now (8) gives \(\liminf hF(s)/F(t)\ge1\), and a larger liminf would allow \(D'<h\).

Along the resulting sequence, \(2F(s)\sim\tau P/d_*\).
For \(Y=P-d_* E_J q\), testing (7) on the support of \(Y_+\) gives \(\tau Y_+=O(t^{-6})\), so \(\|Y\|_1=2\tau Y_+-\tau Y=o(F(t))\).
Contractivity of \(E_J\) then yields (9).
Cauchy–Schwarz gives \(\|QI_e\|_2^2\ge|\tau(I_e^*QVP)|^2/(d_*\tau P)\sim2F(s)\).
The matching upper bound and the cross term give the squared error \(o(F(t))\) against \(VP/d_*\).
The disjoint Fourier components thus exhaust the mass of \(q\) to this accuracy.
After replacing \(P\) by \(E_J P\), the right module property gives precisely the product order in (4).

### Support and scope

A scalar singleton contributes its squared modulus times the identity to the expected square, contradicting spectral infimum zero.
In every width \(E_JU_0\ne0\) supplies a surviving label.
Finite supports stabilize the two expectations on decreasing intersections for each starting index separately.
The surviving label at \(i+1\) lies outside \(K_{i+1}\supseteq J_i\), proving strict inclusion.
For \(g\) surviving at zero, \(\phi^{-1}g\in L\) while \(g\notin K_0\), proving the automorphism assertion.

I found no missing source input.
C2311 (1) is assumed here, so its examples deriving that estimate require no separate verification for this implication.
The finding gives no divergent matrix on the infinite intersection and no completion verdict for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2313_v1.md#statement) | Both choices of intersection, power and norm bounds, subsequential recovery and all support conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2313_v1.md#argument) | Whole proof including the moving projections, iteration, relative norms and passage to infinite intersections. |
| [Finding](#finding) | [C2311](../../claims/Yin_C_A2311_v1.md#decision-reviewed-one-sided-chain) | Hypotheses, prescribed restriction order, list, identity column and proof of (8) for positive compressions. |
