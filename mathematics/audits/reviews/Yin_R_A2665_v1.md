---
author: Yin
---

# Independent review of the Fourier estimate at distinct cosets

## Finding

On 2026-12-31T05:52 UTC an isolated agent for Yin, outside proof development, independently checked the entire statement and argument of C2682 v1.
The initial review used the fixed mathematical texts and contract identified below, with no development discussion, author defenses or earlier findings.
The estimate, both conclusions for shrinking thresholds and the application to the unitary family hold.
The counterexample implication for that family retains the preceding assumptions of torsion-free groups and a uniform bound on the sum of absolute coefficients.
The claim supplies a sufficient condition and leaves its realization open.

For subgroup compression the projection onto \(\ell^2(H)\) commutes with the left action of \(H\), so the compression respects both module actions and preserves the vector trace at the identity.
Distinct left cosets give \(E_H(w_x^{-1}w_y)=\delta_{xy}I\), whence \(0\le T\le I\) and \(\mathrm t T=Nq\).
In particular \(Q=I\) gives \(\|WR\|_2^2=\mathrm t(R^*R)=D\) with the summed trace.
With \(A=T-qI\), the error in the trace pairing is \(\mathrm t(A^*R)\) since \(A\) is self-adjoint.
Thus the two Fourier arrays are paired at the same indices even for marks that are asymmetric in \(x,y\).
Cyclicity places the coefficient at \(w_x h w_y^{-1}\), which equals the identity only for \(x=y,\ h=e\).
After centering, Parseval and the unmarked multiplicity give squared norm at most \(bq(1-q)\) on that part, paired with at most \(D\) in squared norm.
On the marked part \(T^2\le T\) gives the bound \(Nq(1-q)\) for the centered array and the row-pair maxima give \(aM(R)\) for the other array.
This proves (1), including \(q=0,1\).

In the shift convention of C2575, fixing \(p\) fixes \(p_y=p^{-1}p_x\) once \(x\) is chosen.
In the fiber each indexed set therefore has its own varying coordinate \(p_x\), even after arbitrary translations in the base.
A simple incidence cycle would change such a coordinate once and return to its initial value, which is impossible.
Rooting at points leaves at most the parent set unmarked at each point for \(p\ne e\).
For \(p=e\) distinct diagonal groups share only the identity.
This verifies the count without using any walk, output or injectivity hypothesis of the comparison.

The inequality \(Y^*Y\ge s^2(I-Q)\) controls the complementary squared norm by \(\epsilon D\), giving (2).
As \(s,\epsilon\to0\), consider a joint limit of \(q,B\) with \(B_*\) finite.
For \(q_*<1\), squaring and cancelling \(1-q_*\) gives \(1-q_*\le B_*^2 q_*\), also true at \(q_*=1\).
Bounded \(B\) therefore gives positive lower limiting mass.
If \(B\to0\), then \(q\to1\), contradicting the lower bound one on the second moment since the upper bound \(s^2q+\|Y\|_{\ell^1}^2(1-q)\) tends to zero regardless of torsion.

Right cosets preserve the regular law on passing to each support subgroup.
Integrality and the absolute sum bound leave finitely many collected coefficient lists.
After diagonal selection the eventually trivial words form a normal subgroup closed under taking roots because each group is torsion-free.
No two distinct support slots coalesce in the quotient.
Gram moments stabilize term by term, and continuous functions of singular values are uniformly approximable by polynomials in their squares on the common bounded interval.
Continuous majorants decreasing to the indicator of \([0,t]\) for fixed \(t>0\) give limiting mass there at least the subsequential limit of \(q\).
Continuity from above now gives positive nullity, strictly below one by faithfulness and the surviving nonzero scalar.
This nonintegral dimension violates complex strong Atiyah, precisely the hypothesis of the torsion-free matrix implication in C1114.
For the injective matrix supplied there, integrating the lower bound \(a t^{-1+\eta}\) at infinity gives an infinite negative part of the logarithmic integral, while boundedness controls the positive part.
The use of C1114 is at its stated implication, without a new audit of its underlying construction.

For the stack, the numerical factor is orthogonal and the diagonal factor unitary.
With the final column fixed, each positive word uniquely specifies its path, so the coefficient bound survives summation and extends by adjoints to negative powers.
The projection has trace \(D\).
For \(1\le l<d\), each of the \(2(d-l)\) ordered layer pairs at distance \(l\) contributes at most \(2D\) nonzero entries with Fourier coefficients bounded by \(d^{-1}(4/5)^l\).
Thus (3) holds with \(C=64/9\), including \(d=1\), and \(B\le\sqrt C+1/\sqrt D\) even if \(D/N\to0\).
Since \(V^*V=I_D\), the two outputs \(YWV\) and \(YWVV^*\) have the same product with their respective adjoints on the right, hence the same squared \(2\)-norm.
For output ratio \(\rho\), the proposed threshold gives \(\epsilon\le\sqrt\rho\), including zero.
On the enlarged list, an error \(Z\) over \(\mathcal N(H)\) contributes at most \(\|Y\|_{\ell^1}\|Z\|_2=o(\sqrt D)\) by the same coset isometry.
Deleting unused rows before counting preserves the original \(N=dD\).

The internal references suffice for these uses.
I found no missing substantive external input in C2682 and made no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2682 statement](../../claims/Yin_C_A2682_v1.md#statement) | All hypotheses, estimates, sequence assertions and applications. |
| [Finding](#finding) | [C2682 argument](../../claims/Yin_C_A2682_v1.md#argument) | Whole proof including the marking, limiting quotient, unitary family and perturbations. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Applicability of the torsion-free implication and its logarithmic consequence. |
| [Finding](#finding) | [C2575 full section](../../claims/Yin_C_A2575_v1.md#the-full-section) | Comparison of coordinates and shift convention only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero and the scope of the conditional individual counterexample. |
