---
author: Yin
---
# Independent review of the two rank errors for singular systems

## Finding

At 2026-12-21T11:35 UTC I found that the [argument of C1076 v1](../../claims/Yin_C_A1076_v1.md#argument) proves its [statement](../../claims/Yin_C_A1076_v1.md#statement) with the meaning of substitution specified below.
I checked the working file with Git blob ID `649a415822005ac12057e526f7cbd1eae2cae08c`.
This finding covers C1076 alone.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the human objective, fixed input, applicable rules and scope without development dialogue, author defenses or prior verdicts.
I formed my findings from the mathematics before consulting the assessment tables or earlier reviews.
The intended scope of substitution was confirmed after I reported the distinction below.

### Affiliated columns and specialization

For \(Q\) a projection, the initial projection of \(XQ\) lies under \(Q\), and its complement in \(Q\) represents the kernel of the restriction.
The relative inverse takes every column on the final support back to the initial one.
Thus image and kernel are actual summands on affiliated columns, even when the Hilbert space image fails to be closed.
Taking \(Q\) to be the kernel projection of \(S\) gives (1), including zero summands.
Equality of projection ranges implies both absorption identities and hence equality by adjoints.
For triangular blocks the kernel of the last coordinate projection on the image contains the first diagonal image.
Dimension addition gives the lower rank bound, and image and kernel inclusion give the two product bounds.
Together with summed traces on direct sums and \(\tau(1)=1\) these give precisely the normalized rank of C1072.

In (3) the total at quadratic cost is \(I+2a^2(uS^*S+C^*C)\).
The numerator factor \(2a^2\) cancels the inverse scale of this total, giving \(v=(2a^2)^{-1}\).
At exact cost the additional zero rows and both nonzero row scalings leave the rank difference unchanged.
Both calculations hold after the same matrix substitution \((S,C)\mapsto(SX,CX)\) and commute with pullback by unital \(*\)-homomorphisms.
This is the sense in which specialization preserves changes of variables.
The comparison hypotheses themselves depend on the background.
For example over \(\mathbb C\), take \(S\) empty, \(T=D=1\) and \(C=X=1/2\) in C1072 (1).
Then \(C=DX\) and \(X^*(I+T^*T)X=1/2\le1\), yet the exact gains are \(1\) and \(0\) respectively.

### Trace norm at independent scales

Congruence by \(P^{-1/2}\) makes \(CP^{-1/2}\) a contraction.
Splitting the two directions at total \(P\) gives the trace of \(K_{u,v}\) and the contribution from the scaled equations.
Decreasing \(v\) from one cannot decrease the latter, while the sum is bounded by the rank of the stack.
The factor \((I+C^*C)^{-1/2}\) is invertible in \(U\), so the first deficit tends to zero by spectral calculus at unchanged rank.

The identities \(SH=0,\ CH=E,\ HE=H\) follow from \(JE\) lying in the final summand of \(D\).
Thus \(E+vH^*H\) vanishes off \(E\) and dominates the identity in that corner.
Compressing the final projection of \(P^{1/2}H\) gives precisely \(K_0\), below both \(E\) and \(K_{u,v}\).
Since \(JEJ^*\le I\), congruence by \(D^\dagger\) bounds \(HH^*\) by \((D^*D)^\dagger\).
Adjoint symmetry transfers the trace deficit to \(HH^*\), and comparison gives the integral of \(v/(\lambda+v)\) on the positive spectrum only.
This excludes the nullity even for a singular stack.
Adding the two positive differences from \(K_0\) explains the factor two in (2).
The uniform operator bound upgrades trace norm convergence to \(L^2\) convergence and then to strong convergence by density.

### Metrics and joint convergence

Factoring through \(P^{1/2}\) leaves \(YY^*=LK_{u,v}L^*\le\|L\|^2 I\).
Thus division by \(t\) in (4) leaves an integrand bounded at zero, and integration gives the stated trace logarithm.
Polar decomposition for \(LE\) transfers the logarithm to the corner without any contribution from its complement.
The resolvents in the difference identity contract on both sides, giving exactly the factor \(\|L\|^2/2\) in the error.
Rescaling uses the unnormalized corner mass, and invertible input substitution acts bijectively on affiliated columns.
For \(T\in M_p(\mathcal M)^\times\), the lower bound \(\|T^{-1}\|^{-1}\) on \(TE\) restricted to \(E\) identifies its closed image with the range of the affiliated final support.
The bounded corner calculation of C837 therefore gives (5) for this \(E\).

At fixed scales the stack \(Z=[\sqrt v I;\sqrt u S;C]\) has \(Z^*Z=P\).
The last diagonal block of \(ZP^{-1}Z^*\) belongs entrywise to the bounded algebra of C1074, which contains all mixed words at fixed scales.
Each deficit is eventually small at a suitable fixed scale by pointwise and rank convergence, and monotonicity keeps it small beyond that scale.
For each fixed word the trace norm bounds survive entry compression and adjoints.
Telescoping against contractions therefore permits both fixed approximations and replacements along the joint limit.
The spectrum of \(EGE+I-E\) stays between \(\min(1,\|G^{-1}\|^{-1})\) and \(\max(1,\|G\|)\), so polynomial approximation applies for each fixed scalar metric.
Conversely \(C=I_n\) recovers \(n-r(S)\) by summing diagonal entry traces.

### Evidence for the inputs

For C1072 and C1074, restoring the initial selector and omitting the later decision reproduced the reviewed blob IDs in [R1029](Yin_R_A1029_v1.md#finding) and [R1031](Yin_R_A1031_v1.md#finding).
C837 and [R791](Yin_R_A0791_v1.md#finding) match their files at commit `8fd94012`.
I checked the invoked arguments and their applicability, including the [exact comparison](../../claims/Yin_C_A1059_v1.md#exact-constraints) and the [positive trace derivative](../../claims/Yin_C_A0832_v1.md#relative-logarithms) used for the corner identity.
I used the recorded inspections of [Sylvester rank](../literature/JZLA20/Yin_U001.md#rank-and-closures), [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [AP18 tracial affiliated algebra](../literature/Miy26/Yin_U004.md#miy26-u004) at their stated scopes.
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1076 statement](../../claims/Yin_C_A1076_v1.md#statement) | All systems, (1)–(5), substitution in the stated sense, both scales, joint moments, scalar metrics and the rank criterion. |
| [Finding](#finding) | [C1076 argument](../../claims/Yin_C_A1076_v1.md#argument) | Whole proof, including both trace estimates, rank axioms, metric interpolation and both convergence implications. |
| [Finding](#finding) | [C1072](../../claims/Yin_C_A1072_v1.md#decision-reviewed-shares) | Exact rank characterization, normalization, splitting, comparison and rectangular adjoint symmetry. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated realization, observations, spectral rank, bounded graph entries and trace topology. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverses, affiliated column ranges and change of metric for bounded invertible maps on a projection range. |
