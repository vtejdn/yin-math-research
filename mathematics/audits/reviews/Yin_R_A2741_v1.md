---
author: Yin
---

# Small singular values under restriction to a finite index copy

## Finding

At 2026-12-31T14:34 UTC an isolated agent for Yin, outside proof development, independently checked the entire statement and argument of C2756 v1.
The reviewer first read the fixed proof and the A0006 v2 contract, then checked the indicated mathematical passages of the five Claims below.
No prior review, development discussion or author defense was used.
The conclusions follow under (1), including the error terms and the conditional scope of the counterexample.

The coset unitary intertwines each entry and hence the singular spectral projections.
For each matrix coordinate the \(d\) vectors at the new identity correspond to the old vectors at \(g_j\), all with equal diagonal expectation by right translation.
The summed trace therefore gives the factor \(d\) even at zero.
Both parities give \(Q_q(A)^*Q_q(A)=(A^*A)^q\).
The right multiplier identifies the kernels by a bounded isomorphism, so polar decomposition gives \(d\nu(A)=\nu(A)\).
Faithfulness gives injectivity.
In this finite algebra the polar isometry of an injective square matrix is unitary, so a gap above zero would give a bounded inverse.

If \(E\) is the spectral subspace for \(|X|\) through \(e^{-t-c_0}\), then \(R^{-1}E\) has the same dimension and on it
\[
 \|LXR\xi\|\le \|L\|\|R\| e^{-t-c_0}\|\xi\|\le e^{-t}\|\xi\|.
\]
The closed endpoint in C448 (4) gives the lower comparison, and the inverse pair gives the upper one.
After the invertible blocks disappear from these tails, iteration of (5) uses arguments \(t/q^j\pm c_0(1-q^{-j})/(q-1)\).
Choosing \(t_0-c_0/(q-1)\) above the validity threshold keeps every step in range.
Without an inverse the final lower bound is positive by faithfulness, and \(d^n\asymp t^\beta\) gives both sides of (2).

For (6) take \(X'=e^{-x}X,\ V'=e^{-y}V\) contractive with \(x,y\ge0\), and \(|V'|\ge e^{-h}\).
At \(S=T+x+y>h\), multiplication of C1327 (2) by the matrix size converts every trace to the summed convention.
The defect lies between zero and \(hF_{X'}(S-h)=hF_X(T+y-h)\) using the enlarged closed tail, in either product order.
Undoing the scaling gives the main terms \(p_{T+y}(X)+\mathcal P(V)\).
The shift costs at most \(y F_X(T)\), so a fixed threshold shift suffices even for a divergent logarithm.
As in C513, a shear is unitarily conjugate to its inverse and has zero logarithm by bounded invertible multiplicativity.
All other generators are unitary.
The intermediate product tail is bounded by the initial tail at a fixed shift, so both applications of (6) together cost \(O(T^{-\beta})\).
The power rescales the cutoff to \(T/q\), proving (7).

For \(0<s<t\), integration of the scalar cutoff difference gives \(p_s(A)-p_t(A)=\int_s^t F(u)\,du\), also for atomic laws.
Thus (2) decides integrability, and in finite cases (7) gives \((d-q)\mathcal P(A)=a\).
For \(q=d\), the integral from \(T/d\) to \(T\) tends to \(-a/d\) and stays bounded away from zero without an inverse.
When \(b=-a>0\), the integrals over \([T/d,T]\) and \([T,dT]\) bound \((1-1/d)TF(T)\) from above and \((d-1)TF(T)\) from below, respectively.
This gives precisely (3).

In (7) the constant cancels after subtraction of \(a/(d-q)\) when \(q\ne d\), or of \(a\log T/(d\log d)\) when \(q=d\).
In both cases the continuous rescaled remainder \(f\) has successive differences bounded by \(Cq^{-n-v}\) at \(T=q^{n+v}\), uniformly for \(0\le v\le1\).
The series tail is \(O(T^{-1})\), and shifting \(n\) by one identifies the endpoint limits.
Restoring the scale gives (4).
When \(A\) has no bounded inverse, integrating the lower bound in (2) from \(T\) to infinity for \(\beta>1\), or from a fixed threshold to \(T\) for \(\beta<1\), separates \(f\) uniformly from zero with the asserted sign.

For the separate block, C1222 (2)–(4) with \(f=\mathbf1_{(0,1]}\) gives \(-\mathcal P(B)/(DL)\to1\), so one sufficiently large scale suffices.
C2074 supplies the comparison via \(I\pm T_j\) exchanged by the sign character.
Neither observation realizes (1).
If a divergent example exists on a torsion-free group, right cosets preserve its law on the finitely generated support subgroup, and lifting the labels to free generators gives one fixed template with a divergent evaluation.
This refutes both universal bounds in that class, including the fixed-group bound, without deciding a specified template or establishing existence.
The cited project results suffice at the interfaces checked here.
The review does not re-audit their upstream sources or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2756 v1 statement](../../claims/Yin_C_A2756_v1.md#statement) | All hypotheses and conclusions, including (1)–(4) and the separate block. |
| [Finding](#finding) | [C2756 v1 argument](../../claims/Yin_C_A2756_v1.md#argument) | Whole proof, including (5)–(7), periodic asymptotics and the support subgroup. |
| [Finding](#finding) | [C448 v1 threshold comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Closed endpoint and dimension comparison in (4). |
| [Finding](#finding) | [C1327 v1 cutoff defect](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Both bounds of (2) for contractions, trace conversion and endpoint conventions. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Bounded invertible multiplicativity and shear conjugation. |
| [Finding](#finding) | [C1222 v1 statement](../../claims/Yin_C_A1222_v1.md#statement) | Specialization of (2)–(4) to a single negative block. |
| [Finding](#finding) | [C2074 v1 comparison](../../claims/Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) | Equal singular laws of the commuting factors as background. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and conditional implications for the two torsion-free questions only. |
